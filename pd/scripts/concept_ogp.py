#!/usr/bin/env python3
"""標準ライブラリの概念ページ（「〇〇とは」「〇〇の定義」）の共有画像（og:image・1200×630）を、UML の印から作る（2026-12-27）。

決まりの正本は docs/rules/concept-pages.md §8-1。クラスの箱に、概念名（class の印）と、性質の名（attr の印の初めの三つ）だけを入れる。
build-reader-lp.py が、ページを組むたびに head() を呼ぶ。印の名が変わったときだけ、画像を作り直す（rsvg-convert が要る）。
画像に入れた字は knowledge/research/concept-pages/concept-ogp.json に控え、今の印と比べる。どちらも手で書かない。

使い方：python3 -I pd/scripts/concept_ogp.py --all（描き方を変えたあと、控えにある全部を描き直す）
"""
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PD / "scripts"))
import uml_class_marks  # noqa: E402

SITE = "https://uminomae.github.io/project-design-theory/"
DIR = "assets/ogp/concept/"  # この下の画像は、概要の小窓には出さない（build-page-summaries.py）
WORDS = PD / "knowledge/research/concept-pages/concept-ogp.json"
NAVY, FACE, MUTE = "#2e3a6e", "#eef0f7", "#5b6475"
X, Y, W, H, HEAD = 130, 45, 940, 505, 220  # 箱の左・上・幅・高さと、名の段の高さ
ROOM = 850  # 字を置ける幅

HEAD_TAGS = re.compile(r'[ \t]*<meta (?:property="og:image[^"]*"|name="twitter:(?:image|card)")[^>]*>\n')


def is_target(tpl: str) -> bool:
    """標準ライブラリの、日本語の「〇〇とは」「〇〇の定義」のページか。"""
    title = re.search(r'<meta property="og:title" content="([^"]*)"', tpl)
    return bool('<html lang="ja"' in tpl and title and re.search(r"とは|の定義$", title.group(1))
                and '<meta name="pd-knowledge-type" content="std-lib">' in tpl
                and '<meta name="pd-knowledge-place" content="src">' in tpl)


def _name_lines(name: str) -> list[str]:
    """14 字を超える名は、区切り（・）のうち、二行の長さがいちばん近くなる所で分ける。"""
    em = uml_class_marks.ems
    cuts = [i + 1 for i, c in enumerate(name[:-1]) if c == "・"]
    if em(name) <= 14 or not cuts:
        return [name]
    i = min(cuts, key=lambda c: abs(em(name[:c]) - em(name[c:])))
    return [name[:i], name[i:]]


def svg(name: str, attrs: list[str]) -> str:
    em, esc = uml_class_marks.ems, html.escape
    lines = _name_lines(name)
    size = min([130 if len(lines) == 1 else 76] + [ROOM / em(s) for s in lines])
    mid = Y + HEAD / 2
    out = [f'<rect x="{X}" y="{Y}" width="{W}" height="{H}" fill="{FACE}" stroke="{NAVY}" stroke-width="5"/>',
           f'<line x1="{X}" y1="{Y + HEAD}" x2="{X + W}" y2="{Y + HEAD}" stroke="{NAVY}" stroke-width="5"/>']
    for i, s in enumerate(lines):
        y = mid + (i - (len(lines) - 1) / 2) * size * 1.2 + size * 0.36
        out.append(f'<text x="600" y="{y:.0f}" text-anchor="middle" font-size="{size:.0f}" font-weight="600" fill="{NAVY}">{esc(s)}</text>')
    for i, s in enumerate(attrs):
        out.append(f'<text x="{X + 45}" y="{Y + HEAD + 78 + i * 82}" font-size="{min(52, ROOM / em(s)):.0f}" fill="{NAVY}">{esc(s)}</text>')
    out.append(f'<text x="600" y="600" text-anchor="middle" font-size="22" fill="{MUTE}">Project Design - pjdhiro</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" '
            'font-family="Hiragino Sans, Hiragino Kaku Gothic ProN, sans-serif"><rect width="1200" height="630" fill="#ffffff"/>'
            + "".join(out) + "</svg>")


def draw(page: str, name: str, attrs: list[str]) -> None:
    out = PD / DIR / f"{page}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8") as tmp:
        tmp.write(svg(name, attrs))
        tmp.flush()
        try:
            subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", "-o", str(out), tmp.name], check=True)
        except FileNotFoundError:
            sys.exit("ERROR: 概念ページの共有画像を作る rsvg-convert が無い（brew install librsvg）")
    print(f"共有画像：{out.relative_to(PD.parent)}")


def _words() -> dict:
    return json.loads(WORDS.read_text(encoding="utf-8")) if WORDS.exists() else {}


def head(page_html: str, md: str, page: str) -> str:
    """対象のページなら、画像を今の印にそろえ、head に共有画像の印を入れて返す。対象でなければ、そのまま返す。"""
    if not is_target(page_html):
        return page_html
    m = uml_class_marks.parse(md)
    now = [m["class"], [a[0] for a in m["attr"][:3]]]
    words = _words()
    if words.get(page) != now or not (PD / DIR / f"{page}.png").exists():
        draw(page, *now)
        words[page] = now
        WORDS.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(words.items())) + "\n}\n",
                         encoding="utf-8")
    url = f"{SITE}{DIR}{page}.png"
    alt = f"「{now[0]}」のクラスの箱" + (f"。性質の名は、{'・'.join(now[1])}" if now[1] else "")
    tags = "".join(f"    <meta {t}>\n" for t in (
        f'property="og:image" content="{url}"', 'property="og:image:width" content="1200"', 'property="og:image:height" content="630"',
        f'property="og:image:alt" content="{html.escape(alt)}"', 'name="twitter:card" content="summary_large_image"',
        f'name="twitter:image" content="{url}"'))
    page_html = HEAD_TAGS.sub("", page_html)
    site = re.search(r'[ \t]*<meta property="og:site_name"[^>]*>\n', page_html)
    if not site:
        sys.exit(f"ERROR: 共有画像の印を入れる所（og:site_name）が雛形に無い（{page}）")
    return page_html[:site.end()] + tags + page_html[site.end():]


if __name__ == "__main__":
    if sys.argv[1:] != ["--all"]:
        sys.exit(__doc__)
    for k, v in _words().items():
        draw(k, *v)
