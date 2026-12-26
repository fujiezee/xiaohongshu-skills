#!/usr/bin/env python3
"""The full loop on a made-up account, with a simulated clock. All data is synthetic.

  python3 examples/demo.py
"""
import contextlib
import datetime as dt
import io
import json
import os
import random
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared" / "scripts"))
import xhsloop  # noqa: E402

DAY = dt.timedelta(days=1)
clock = dt.datetime(2026, 3, 2, 20, tzinfo=xhsloop.LOCAL)
xhsloop.now = lambda: clock
rng = random.Random(11)
STORY = "阳台改书房花了1800块，前后两周。最后悔的是没先量插座位置，拉了一根五米的插线板。"
DRAFT = "阳台改书房，最后悔没量插座\n前后两周，花了1800块，省了3000块。\n#阳台改造"


def run(*args, stdin=""):
    out, sys.stdin = io.StringIO(), io.StringIO(stdin)
    with contextlib.redirect_stdout(out):
        if xhsloop.main([str(a) for a in args]):
            raise SystemExit("demo failed")
    return json.loads(out.getvalue())


def export(title, posted, views):
    run("import", "-", "--as-of", xhsloop.iso(posted + 8 * DAY), stdin=json.dumps(
        [{"title": title, "posted_at": xhsloop.iso(posted), "views": int(views)}]))


with tempfile.TemporaryDirectory() as folder:
    os.environ["XHS_SKILLS_HOME"] = folder
    sys.stdout.reconfigure(encoding="utf-8")
    print("SYNTHETIC DATA: made-up account, simulated clock\n")
    print(f"Story     {run('story-save', '-', '--topic', '阳台书房', stdin=STORY)['id']}  {STORY}")
    bad = run("draft-check", "-", "--story", "S1", stdin=DRAFT)["numbers_not_in_story"]
    print(f"Check     not in the story: {', '.join(bad)} (removed from the draft)\n")
    for i in range(16):
        export(f"旧笔记{i + 1}", clock - (30 - i) * DAY, rng.lognormvariate(6.6, 0.5))
    b = run("baseline")["baselines"][0]
    print(f"Baseline  {b['notes']} past notes, median {b['median']:.0f} views 6 to 14 days after publishing")
    print(f"Rule R1   {run('rule-add', 'Put the regret in the title')['text']} (testing)\n")
    for i in range(16):
        title = f"新笔记{i + 1}"
        p = run("predict", "--text-file", "-", "--hypothesis", "regret in the title beats my usual",
                "--rule", "R1", "--probability", "0.7", stdin=title)["id"]
        clock += dt.timedelta(minutes=30)
        posted = clock
        run("publish", p)
        clock += 8 * DAY
        export(title, posted, rng.lognormvariate(7.0, 0.5))
        r = run("review")["predictions"][-1]
        print(f"{p:<4} said 70%   {r['value']:>5} vs {r['baseline']:>5.0f}   {r['result']}")
        found = run("review")["rules"][0]
        if found["proposal"]:
            break
    print(f"\nReview    {found['hits']} of {found['results']} beat the median; proposal: {found['proposal']}")
    if found["proposal"] == "supported":
        run("rule-set", "R1", "supported", "--approved")
        print("Approved  R1 is now in the playbook as supported, and its count starts again")
    acc = run("review")["accuracy"]
    print(f"Accuracy  Brier {acc['brier']} (0.25 is what guessing 50% scores; lower is better)")
