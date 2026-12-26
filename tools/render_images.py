#!/usr/bin/env python3
"""Draw the README images in English and Chinese. Needs Google Chrome.

Numbers come from examples/demo-output.txt.

  python3 tools/render_images.py [--chrome <path>]
"""
import argparse
import concurrent.futures as cf
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = (ROOT / "examples/demo-output.txt").read_text(encoding="utf-8")
NOTES = [(int(v), int(b)) for v, b in re.findall(r"^P\d+\s+said 70%\s+(\d+) vs\s+(\d+)", DEMO, re.M)]
HITS, ALL = sum(v > b for v, b in NOTES), len(NOTES)
INVENTED = re.search(r"not in the story: (\d+)", DEMO)[1]
assert "proposal: supported" in DEMO
THEMES = {
    "light": dict(bg="#F7F4F5", ink="#191215", soft="#6B5F64", line="#DCD2D6", hit="#B3184E", mark="#F9CFDD"),
    "dark": dict(bg="#131012", ink="#F5EFF1", soft="#A79BA0", line="#3A3236", hit="#FF6F9C", mark="#6A1E3B"),
}
WORDS = {
    "en": dict(
        head=("Your story first.", "Your numbers", "after."), sub=("Agent skills for Xiaohongshu notes", "you can stand behind."),
        ask="“What would you not do again?”", answer="Not measuring the sockets first.", mark=486,
        title_label="Title", title="Balcony to study: I forgot the sockets",
        cut_label="Cut", cut=f"“saved {INVENTED} yuan”", why="not in your story",
        result=f"{HITS} of {ALL} notes beat the usual views", synthetic="Synthetic demo data",
        steps=(("Tell", "You", "answer a few questions", "nothing is made up"),
               ("Write", "Facts", "only the ones you gave", "gaps stay visible"),
               ("Publish", "You", "post it yourself", "the skills never post"),
               ("Learn", f"{HITS}/{ALL}", "beat the usual views", "rules need your yes")),
        back="the next note starts from what held up"),
    "zh": dict(
        head=("先有真实经历，", "再写笔记，", "最后看数据。"), sub=("小红书 Agent Skills：", "写你站得住脚的笔记"),
        ask="“有什么是你不会再做的？”", answer="最后悔的是没先量插座位置", mark=388,
        title_label="标题", title="阳台改书房，最后悔没量插座",
        cut_label="删掉", cut=f"“省了 {INVENTED} 块”", why="你没说过",
        result=f"{ALL} 篇里有 {HITS} 篇超过平时的观看量", synthetic="模拟数据",
        steps=(("讲", "你", "回答几个问题", "不编任何内容"), ("写", "原话", "只用你说过的事实", "缺的地方留空"),
               ("发", "你", "自己发布", "skill 不会代发"), ("学", f"{HITS}/{ALL}", "超过平时的观看量", "打法由你批准")),
        back="下一篇从验证过的打法开始"),
}


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    space = -size * 0.03 if size > 40 and s.isascii() else 0
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="Helvetica Neue, Arial, PingFang SC, Noto Sans CJK SC, sans-serif" letter-spacing="{space:.2f}" {extra}>{s}</text>')


def hero(c, w):
    left, right = 640, 1216
    out = [text(64, 104, "xiaohongshu-skills", 26, c["soft"], 700)]
    for i, line in enumerate(w["head"]):
        out.append(text(64, 236 + i * 74, line, 62, c["hit"] if i == 2 else c["ink"], 700))
    out += [text(64, 460 + i * 34, line, 25, c["soft"]) for i, line in enumerate(w["sub"])]
    out += [text(left, 104, w["ask"], 22, c["soft"]),
            f'<rect x="{left - 8}" y="126" width="{w["mark"]}" height="44" fill="{c["mark"]}"/>',
            text(left, 159, w["answer"], 30, c["ink"], 700),
            f'<line x1="{left}" x2="{right}" y1="208" y2="208" stroke="{c["line"]}" stroke-width="2"/>',
            text(left, 258, w["title_label"], 20, c["soft"]), text(left + 76, 258, w["title"], 25, c["ink"], 700),
            text(left, 308, w["cut_label"], 20, c["soft"]),
            text(left + 76, 308, w["cut"], 25, c["soft"], extra='text-decoration="line-through"'),
            text(right, 308, w["why"], 20, c["hit"], 700, "end"),
            f'<line x1="{left}" x2="{right}" y1="346" y2="346" stroke="{c["line"]}" stroke-width="2"/>']
    top, bottom, step = 376, 510, (right - left - 24) / (ALL - 1)
    y = lambda v: bottom - v / max(v for v, _ in NOTES) * (bottom - top)
    line = " ".join(f"{'M' if i == 0 else 'L'}{left + 12 + (i - .5) * step if i else left:.1f} {y(b):.1f} "
                    f"H{min(left + 12 + (i + .5) * step, right):.1f}" for i, (_, b) in enumerate(NOTES))
    out.append(f'<path d="{line}" fill="none" stroke="{c["ink"]}" stroke-width="2.5"/>')
    for i, (v, b) in enumerate(NOTES):
        x, color = left + 12 + i * step, c["hit"] if v > b else c["soft"]
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y(b):.1f}" y2="{y(v):.1f}" stroke="{color}" stroke-width="3"/>'
                   f'<circle cx="{x:.1f}" cy="{y(v):.1f}" r="9" fill="{color if v > b else c["bg"]}" stroke="{color}" stroke-width="3"/>')
    out += [text(left, 560, w["result"], 24, c["ink"], 700), text(right, 604, w["synthetic"], 16, c["soft"], anchor="end")]
    return 1280, 640, "".join(out)


def loop(c, w):
    out = []
    for i, (name, big, note, when) in enumerate(w["steps"]):
        x = 64 + i * 310
        out += [f'<circle cx="{x + 8}" cy="64" r="8" fill="{c["hit"]}"/>', text(x, 114, name, 26, c["ink"], 700),
                text(x, 196, big, 62, c["hit"] if i == 3 else c["ink"], 700),
                text(x, 238, note, 22, c["ink"]), text(x, 270, when, 20, c["soft"])]
        if i < 3:
            out.append(f'<path d="M{x + 28} 64 H{x + 296}" stroke="{c["line"]}" stroke-width="3"/>'
                       f'<path d="M{x + 286} 56 l10 8 l-10 8" fill="none" stroke="{c["soft"]}" stroke-width="3"/>')
    out.append(f'<path d="M1190 300 V322 Q1190 340 1172 340 H90 Q72 340 72 322 V304" fill="none" stroke="{c["line"]}" stroke-width="3"/>'
               f'<path d="M64 312 l8 -10 l8 10" fill="none" stroke="{c["soft"]}" stroke-width="3"/>'
               f'<rect x="441" y="322" width="380" height="36" fill="{c["bg"]}"/>')
    out += [text(631, 347, w["back"], 20, c["soft"], anchor="middle"), text(1216, 384, w["synthetic"], 16, c["soft"], anchor="end")]
    return 1280, 408, "".join(out)


def render(chrome, name, drawing, c, scale=2):
    w, h, body = drawing
    page = (f'<!DOCTYPE html><meta charset="utf-8"><style>*{{margin:0}}svg{{display:block}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        f"--screenshot={ROOT / 'assets' / name}", src.as_uri()],
                       check=True, capture_output=True, timeout=60)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    chrome = ap.parse_args().chrome
    (ROOT / "assets").mkdir(exist_ok=True)
    jobs = [("social-preview.png", hero(THEMES["dark"], WORDS["en"]), THEMES["dark"], 1)]
    for theme, colors in THEMES.items():
        for lang, words in WORDS.items():
            suffix = f"{theme}.png" if lang == "en" else f"zh-{theme}.png"
            jobs += [(f"hero-{suffix}", hero(colors, words), colors, 2), (f"loop-{suffix}", loop(colors, words), colors, 2)]
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda j: render(chrome, *j), jobs))
