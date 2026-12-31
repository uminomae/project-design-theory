"""本文の印 <!--STATE-FIGURE--> を、Claude に渡す文と見本の値に替える（2026-12-31）。画面の部品は雛形 reader-state-figure-template.html が持つ。
Claude に渡す文（ask-figure.txt）と見本の値（sample-*.json）は、READER と同じフォルダーの一か所が正本。動きは src/reader-state-figure.js、見た目は src/styles/state-figure.css。
"""
import html
import json
from pathlib import Path

MARK = "<!--STATE-FIGURE-->"
# ファイル・開いたときの題・小さな絵（24×24 の線。沈む日／杖／バスケットボール）。札の字は画面に出さない
SAMPLES = [("melos", "『走れメロス』", "M2 18H22M6 18A6 6 0 0 1 18 18M12 5V8M4 9L6.500 11M20 9L17.500 11"),
           ("frieren", "『葬送のフリーレン』アニメ第 2 話まで（内容に触れます）", "M5 21L14 10M17 2L18.300 5.700L22 7L18.300 8.300L17 12L15.700 8.300L12 7L15.700 5.700Z"),
           ("mitsui", "『SLAM DUNK』三井寿（内容に触れます）", "M12 3A9 9 0 1 0 12 21A9 9 0 1 0 12 3ZM12 3V21M3 12H21M5.500 5.800Q10 12 5.500 18.200M18.500 5.800Q14 12 18.500 18.200")]


def expand(body, src):
    if MARK not in body:
        return body, []
    here = Path(src).parent
    ask = here / "ask-figure.txt"
    files = [here / f"sample-{n}.json" for n, _, _ in SAMPLES]
    data = [{"title": t, "icon": i, "data": json.loads(f.read_text(encoding="utf-8"))} for f, (_, t, i) in zip(files, SAMPLES)]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tool = (f'<pre class="sf-prompt" id="sf-prompt">{html.escape(ask.read_text(encoding="utf-8").strip())}</pre>\n'
            f'<script type="application/json" id="sf-data">{payload}</script>')
    return body.replace(MARK, tool, 1), [ask, *files]
