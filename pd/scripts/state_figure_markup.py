"""本文の印 <!--STATE-FIGURE--> を、Claude に渡す文と見本の値に替える（2026-12-31）。画面の部品は雛形 reader-state-figure-template.html が持つ。
Claude に渡す文（リンクに入れる英語 ask-figure-link.txt と、その元の日本語 ask-figure.txt）と見本の値（sample-*.json）は、READER と同じフォルダーの一か所が正本。動きは src/reader-state-figure.js、見た目は src/styles/state-figure.css。
"""
import html
import json
from pathlib import Path

MARK = "<!--STATE-FIGURE-->"
# ファイル・ボタンと窓の題・重ねたときの表示
SAMPLES = [("melos", "見本：走れメロス", ""),
           ("frieren", "見本：葬送のフリーレン第１〜２話", "内容に触れます"),
           ("mitsui", "見本：スラダンの三井", "『SLAM DUNK』の三井寿。内容に触れます")]


def expand(body, src):
    if MARK not in body:
        return body, []
    here = Path(src).parent
    ask, link = here / "ask-figure.txt", here / "ask-figure-link.txt"
    show = lambda f: html.escape(f.read_text(encoding="utf-8").strip())
    files = [here / f"sample-{n}.json" for n, _, _ in SAMPLES]
    data = [{"label": s, "title": t, "data": json.loads(f.read_text(encoding="utf-8"))} for f, (_, s, t) in zip(files, SAMPLES)]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tool = (f'<pre class="sf-prompt" id="sf-prompt">{show(link)}</pre>\n'
            f'<p>元の日本語の文です。</p>\n<pre class="sf-prompt">{show(ask)}</pre>\n'
            f'<script type="application/json" id="sf-data">{payload}</script>')
    return body.replace(MARK, tool, 1), [ask, link, *files]
