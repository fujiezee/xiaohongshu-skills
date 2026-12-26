import datetime as dt
import io
import json
import os
import re
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "shared" / "scripts"), str(ROOT / "tools")]
import sync  # noqa: E402
import xhsloop as x  # noqa: E402

T0 = dt.datetime(2026, 6, 1, 12, tzinfo=x.LOCAL)
DAY = dt.timedelta(days=1)
STORY = "我花了三个月，从 82 公斤减到 74 公斤。\n第一周天天吃沙拉，第八天半夜吃了两包泡面。"


def xlsx(rows, shared=True):
    """A minimal workbook, shaped the way common writers do it."""
    strings, body = [], ""
    esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;")
    for r, row in enumerate(rows, 1):
        body += f'<row r="{r}">'
        for c, v in enumerate(row):
            ref = f"{chr(65 + c)}{r}"
            if v is None:
                continue
            if isinstance(v, (int, float)):
                body += f'<c r="{ref}"><v>{v}</v></c>'
            elif shared:
                strings.append(v)
                body += f'<c r="{ref}" t="s"><v>{len(strings) - 1}</v></c>'
            else:
                body += f'<c r="{ref}" t="inlineStr"><is><t>{esc(v)}</t></is></c>'
        body += "</row>"
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        z.writestr("xl/worksheets/sheet1.xml", f"<worksheet {ns}><sheetData>{body}</sheetData></worksheet>")
        if shared:
            z.writestr("xl/sharedStrings.xml", f"<sst {ns}>" + "".join(f"<si><t>{esc(s)}</t></si>" for s in strings) + "</sst>")
    return out.getvalue()


class Loop(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder, self.clock, self.n = Path(self.tmp.name), T0, 0
        for p in (mock.patch.dict(os.environ, {"XHS_SKILLS_HOME": self.tmp.name}),
                  mock.patch.object(x, "now", lambda: self.clock)):
            p.start()
            self.addCleanup(p.stop)

    def run_(self, *args, ok=True, stdin="标题\n正文"):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err), mock.patch("sys.stdin", io.StringIO(stdin)):
            code = x.main([str(a) for a in args])
        self.assertEqual(code, 0 if ok else 2, err.getvalue() or out.getvalue())
        return json.loads(out.getvalue()) if ok else err.getvalue()

    def load(self, rows, as_of=None):
        return self.run_("import", "-", *(["--as-of", x.iso(as_of)] if as_of else []), stdin=json.dumps(rows))

    def seed(self, n=12, age=8 * DAY, start=None):
        start = start or T0 - 40 * DAY
        return self.load([{"title": f"旧笔记{i}", "posted_at": x.iso(start + i * DAY), "views": 100 + i,
                           "observed_at": x.iso(start + i * DAY + age)} for i in range(n)])

    def predict(self, *extra, p=0.6, ok=True, title=None):
        self.n += 1
        return self.run_("predict", "--text-file", "-", "--hypothesis", "h", "--probability", p, *extra,
                         stdin=f"{title or f'新笔记{self.n}'}\n正文", ok=ok)

    def note(self, pred, title, views=None, after=8 * DAY):
        self.clock += dt.timedelta(minutes=10)
        posted = self.clock
        self.run_("publish", pred)
        if views is not None:
            self.clock = posted + after
            self.load([{"title": title, "posted_at": x.iso(posted), "views": views}])
        return posted

    def results(self):
        return {r["prediction"]: r for r in self.run_("review")["predictions"]}

    def test_story_and_quotes(self):
        self.assertEqual(self.run_("story-save", "-", "--topic", "减肥", stdin=STORY)["id"], "S1")
        self.run_("story-save", "-", "--add-to", "S1", stdin="现在每周跑 3 次。")
        self.assertEqual(len(self.run_("story", "S1")["answers"]), 2)
        out = self.run_("quote-check", "S1", "-", stdin="第八天半夜吃了两包泡面\n每周跑３次\n我瘦了 20 斤")
        self.assertEqual([q["in_story"] for q in out], [True, True, False])
        self.run_("story", "S9", ok=False)
        self.run_("story-save", "-", ok=False)

    def test_draft_check_finds_new_numbers(self):
        self.run_("story-save", "-", "--topic", "减肥", stdin=STORY)
        out = self.run_("draft-check", "-", "--story", "S1",
                        stdin="3个月减了8公斤\n从82到74，第8天吃了2包泡面。瘦了20斤，花了1.5万。\n#减肥 #真实经历")
        self.assertEqual(out["numbers_not_in_story"], ["20", "1.5万"])
        self.assertEqual(out["topics"], ["减肥", "真实经历"])

    def test_draft_check_lengths_and_links(self):
        out = self.run_("draft-check", "-", stdin="字" * 20 + "\n" + "文" * 1001 + "[价格]")
        self.assertEqual((out["title_fits"], out["body_fits"], out["gaps"]), (True, False, ["[价格]"]))
        out = self.run_("draft-check", "-", stdin="字" * 20 + "ab\n加我 13800138000 或 https://a.example/x")
        self.assertEqual((out["title_length"], out["title_fits"]), (21, False))
        self.assertEqual(out["links_or_phones"], ["13800138000", "https://a.example/x"])

    def test_chinese_numbers(self):
        for s, n in (("十", 10), ("二十三", 23), ("三百零五", 305), ("一万二千", 12000), ("两", 2)):
            self.assertEqual(x.chinese_number(s), n, s)

    def test_full_loop(self):
        self.seed()
        b = self.predict()["baseline"]
        self.assertEqual((b["window"], b["median"]), ("7d", 105.5))
        self.note("P1", "新笔记1", 200)
        r = self.results()["P1"]
        self.assertEqual((r["result"], r["value"]), ("hit", 200))

    def test_changed_or_removed_entry_is_detected(self):
        self.seed(); self.predict(); self.predict()
        f = self.folder / "ledger.jsonl"
        good = f.read_text(encoding="utf-8")
        f.write_text(good.replace("0.6", "0.9", 1), encoding="utf-8")
        self.assertIn("was changed", self.run_("review", ok=False))
        f.write_text(good.splitlines(True)[1], encoding="utf-8")
        self.assertIn("was changed", self.run_("review", ok=False))

    def test_supersede_only_before_publishing(self):
        self.seed(); self.predict(); self.predict("--supersedes", "P1")
        self.assertEqual(list(self.results()), ["P2"])
        self.note("P2", "")
        self.predict("--supersedes", "P2", ok=False)

    def test_prediction_must_come_first(self):
        self.seed(); self.predict()
        self.assertIn("before the prediction", self.run_("publish", "P1", "--at", "2026-05-31 09:00", ok=False))
        self.assertIn("future", self.run_("publish", "P1", "--at", "2026-07-01", ok=False))
        self.run_("publish", "P1")
        # The user's stated time was wrong: the export shows an earlier one.
        self.clock += 8 * DAY
        self.load([{"title": "新笔记1", "posted_at": x.iso(T0 - DAY), "views": 9999}])
        self.assertEqual(self.results()["P1"]["result"], "unscored")

    def test_same_title_belongs_to_one_prediction(self):
        self.seed(); self.predict(title="重复"); self.predict(title="重复")
        self.run_("publish", "P1")
        self.run_("publish", "P2", ok=False)
        self.run_("publish", "P2", "--title", "重复（二）")

    def test_waiting_due_missed(self):
        self.seed(); self.predict(); self.note("P1", "")
        self.assertEqual(self.results()["P1"]["result"], "waiting")
        self.clock += 7 * DAY
        self.assertEqual(self.results()["P1"]["reason"], "no imported note has this title")
        self.clock += 8 * DAY
        self.assertEqual(self.results()["P1"]["result"], "missed")

    def test_wrong_age_and_later_numbers_do_not_count(self):
        self.seed(); self.predict()
        posted = self.note("P1", "新笔记1", 9999, after=2 * DAY)
        self.assertEqual(self.results()["P1"]["result"], "waiting")
        for days, views in ((7, 50), (12, 9999)):
            self.clock = posted + days * DAY
            self.load([{"title": "新笔记1", "posted_at": x.iso(posted), "views": views}])
        self.assertEqual(self.results()["P1"]["result"], "miss")

    def test_old_export_uses_30_day_window(self):
        self.seed(age=60 * DAY, start=T0 - 90 * DAY)
        self.assertEqual(self.predict()["baseline"]["window"], "30d")

    def test_too_few_notes_is_unscored(self):
        self.seed(n=9)
        self.assertIn("warning", self.predict())
        self.note("P1", "新笔记1", 9999)
        self.assertEqual(self.results()["P1"]["result"], "unscored")

    def run_rule(self, outcomes):
        for hit in outcomes:
            p = self.predict("--rule", "R1")["id"]
            self.note(p, f"新笔记{self.n}", 10_000 if hit else 1)

    def test_rule_needs_eight_results_and_approval(self):
        self.seed(); self.run_("rule-add", "封面写数字")
        self.assertEqual(self.run_("review")["rules"][0]["next_check_at"], 8)
        self.run_rule([True] * 7)
        rule = self.run_("review")["rules"][0]
        self.assertEqual((rule["proposal"], rule["next_check_at"]), (None, 8))
        self.run_("rule-set", "R1", "supported", "--approved", ok=False)
        self.run_rule([True])
        self.assertEqual(self.run_("review")["rules"][0]["proposal"], "supported")
        self.run_("rule-set", "R1", "supported", ok=False)
        self.run_("rule-set", "R1", "supported", "--approved")
        self.assertEqual(self.run_("playbook")["supported"][0]["id"], "R1")
        self.assertEqual(self.run_("review")["rules"][0]["results"], 0)

    def test_judge(self):
        self.assertIsNone(x.judge([True, False] * 7)["proposal"])
        self.assertEqual(x.judge([True, False] * 12)["reason"], "no clear effect")
        self.assertEqual(x.judge([False] * 8)["reason"], "did worse than usual")

    def test_growing_account_does_not_flatter_a_rule(self):
        self.seed(); self.run_("rule-add", "x")
        start = self.clock
        self.run_rule([True] * 8)
        self.load([{"title": f"其他{i}", "posted_at": x.iso(start + (i + 1) * 6 * DAY), "views": 20_000 * (i + 1),
                    "observed_at": x.iso(start + (i + 1) * 6 * DAY + 8 * DAY)} for i in range(9)])
        rule = self.run_("review")["rules"][0]
        self.assertGreater(rule["comparison"]["used"], 0.8)
        self.assertIsNone(rule["proposal"])

    def test_excel_export(self):
        head = ["笔记标题", "首次发布时间", "体裁", "曝光", "观看量", "封面点击率", "点赞", "评论", "收藏", "涨粉", "分享", "人均观看时长"]
        rows = [["最多导出排序后前1000条笔记"], head,
                ["A & B", "2026年05月10日12时30分00秒", "图文", 1200, "1.2万", 0.125, 3, None, 5, 0, 1, 14.5],
                [None, "2026年05月11日12时30分00秒", "图文", 1]]
        for shared in (True, False):
            f = self.folder / f"e{shared}.xlsx"
            f.write_bytes(xlsx(rows, shared))
            out = self.run_("import", f, "--as-of", "2026-05-20 10:00")
            self.assertEqual((out["imported"], out["already_known"], len(out["skipped"])), (1, 0, 1) if shared else (0, 1, 1))
        n = next(iter(x.load_notes().values()))
        self.assertEqual((n["title"], n["posted_at"]), ("A & B", "2026-05-10T12:30:00+08:00"))
        self.assertEqual(n["snapshots"][0]["metrics"], {"impressions": 1200, "views": 12000, "cover_click_rate": 0.125,
                         "likes": 3, "saves": 5, "new_followers": 0, "shares": 1, "watch_seconds": 14.5})

    def test_bad_excel_is_explained(self):
        f = self.folder / "bad.xlsx"
        f.write_bytes(b"PKnope")
        self.assertIn("cannot read this Excel", self.run_("import", f, ok=False))
        with zipfile.ZipFile(f, "w") as z:
            z.writestr("xl/worksheets/sheet1.xml", '<!DOCTYPE a [<!ENTITY b "c">]><a>&b;</a>')
        self.assertIn("unexpected definitions", self.run_("import", f, ok=False))

    def test_csv(self):
        text = "笔记标题,发布时间,观看量\n\"两行\n标题\",2026/5/10 9:05,\"1,234\"\n"
        f = self.folder / "e.csv"
        for enc in ("utf-8-sig", "gb18030"):
            f.write_bytes(text.encode(enc))
            self.run_("import", f, "--as-of", "2026-05-20 10:00")
        self.assertEqual(len(x.load_notes()), 1)
        self.assertIn("no column named", self.run_("import", "-", stdin="a,b\n1,2", ok=False))

    def test_values(self):
        self.assertEqual([x.number(v, "watch_seconds") for v in ("1分20秒", "15s", "8.5", "")], [80, 15, 8.5, None])
        self.assertEqual([x.number(v, "cover_click_rate") for v in ("12.5%", "0.125", "12.5")], [0.125] * 3)
        self.assertEqual(x.parse_time("2026-05-10T04:30:00Z"), x.parse_time("2026年5月10日 12时30分"))
        self.assertEqual(x.parse_time("46152.5").hour, 12)


class Repository(unittest.TestCase):
    def test_no_network(self):
        text = (ROOT / "shared/scripts/xhsloop.py").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"import (urllib|http|socket|requests|subprocess)")

    def test_shared_files_are_synced(self):
        with mock.patch.object(sys, "argv", ["sync", "--check"]), redirect_stdout(io.StringIO()):
            self.assertEqual(sync.main(), 0)

    def test_skill_files(self):
        files = list(ROOT.glob("skills/*/SKILL.md"))
        self.assertEqual(len(files), 4)
        for f in files:
            text = f.read_text(encoding="utf-8")
            self.assertTrue(text.startswith(f"---\nname: {f.parent.name}\n"))
            self.assertLessEqual(len(re.search(r'description: "(.*)"\n', text)[1]), 1024)
            for ref in re.findall(r"references/[\w-]+\.md", text):
                self.assertTrue((f.parent / ref).exists(), f"{f}: {ref}")
            self.assertTrue((f.parent / "scripts/xhsloop.py").exists())

    def test_versions_match(self):
        read = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
        versions = {read(".claude-plugin/plugin.json")["version"], read(".codex-plugin/plugin.json")["version"],
                    read(".claude-plugin/marketplace.json")["plugins"][0]["version"]}
        self.assertEqual(len(versions), 1)


if __name__ == "__main__":
    unittest.main()
