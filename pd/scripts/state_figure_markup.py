"""本文の印 <!--STATE-FIGURE--> を、Claude に渡す文と見本の値に替える（2026-12-31）。画面の部品は雛形 reader-state-figure-template.html が持つ。
Claude に渡す文（リンクに入れる英語 ask-figure-link.txt と、その元の日本語 ask-figure.txt。接点も読むときの英語 ask-touch-link.txt と、足した所の日本語 ask-touch.txt）と見本の値（sample-*.json）は、READER と同じフォルダーの一か所が正本。動きは src/reader-state-figure.js、見た目は src/styles/state-figure.css。
"""
import html
import json
from pathlib import Path

MARK = "<!--STATE-FIGURE-->"
# ファイル・ボタンと窓の題・重ねたときの表示
SAMPLES = [("melos", "見本：走れメロス", ""),
           ("ryouriten", "見本：注文の多い料理店", "結末に触れます"),
           ("frieren", "見本：葬送のフリーレン第１〜２話", "内容に触れます"),
           ("mitsui", "見本：スラダンの三井", "『SLAM DUNK』の三井寿。内容に触れます")]


def expand(body, src):
    if MARK not in body:
        return body, []
    here = Path(src).parent
    ask, link, touch, touch_ja = (here / f for f in ("ask-figure.txt", "ask-figure-link.txt", "ask-touch-link.txt", "ask-touch.txt"))
    show = lambda f: html.escape(f.read_text(encoding="utf-8").strip())
    samples = [s for s in SAMPLES if (here / f"sample-{s[0]}.json").exists()]   # 安定版のフォルダーは、その版にあった見本だけを持つ
    files = [here / f"sample-{n}.json" for n, _, _ in samples]
    data = [{"label": s, "title": t, "data": json.loads(f.read_text(encoding="utf-8"))} for f, (_, s, t) in zip(files, samples)]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tool = (f'<pre class="sf-prompt" id="sf-prompt">{show(link)}</pre>\n'
            f'<p>元の日本語の文です。</p>\n<pre class="sf-prompt">{show(ask)}</pre>\n'
            + (f'<p>「やりとり・接点も読む（CJML形式）」を選んだときは、次の文を渡します。</p>\n<pre class="sf-prompt" id="sf-prompt-touch">{show(touch)}</pre>\n'
            f'<p>元の日本語の文に、次を足したものです。</p>\n<pre class="sf-prompt">{show(touch_ja)}</pre>\n' if touch.exists() else '')
            + f'<script type="application/json" id="sf-data">{payload}</script>')
    return body.replace(MARK, tool, 1), [f for f in (ask, link, touch, touch_ja) if f.exists()] + files
