#!/usr/bin/env python3
"""読み物「このサイトのページの種類」の、おまけの章の魔導書の図を作る。

ナレッジタイプの図（同じ原稿の SVG）の箱の名前を、おまけの章の辞書の表
（ページの種類 → 魔導書の名前）で置き換えるだけ。図の形・数・説明の文は変えない。
辞書に無い名前（本体・外・種類の外）は、元の名前のまま残す。

  python3 -I pd/scripts/build-grimoire-figure.py

原稿の二つの印の間を書き換える：
  <!-- grimoire-dict:start --> … <!-- grimoire-dict:end -->      辞書の表（正本。手で直す）
  <!-- grimoire-figure:start --> … <!-- grimoire-figure:end -->  図（この道具が書く）
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "knowledge/research/site-about/READER-site-architecture.md"
SEP = "　"  # 図の箱の題の、名前と数の間の全角の空き


def read_dict(md: str) -> dict:
    m = re.search(r"<!-- grimoire-dict:start -->(.*?)<!-- grimoire-dict:end -->", md, re.S)
    if not m:
        sys.exit("ERROR: 辞書の印 grimoire-dict が無い")
    d = {}
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[0] or cells[0] == "ページの種類" or set(cells[0]) <= set("-: "):
            continue
        d[cells[0]] = cells[1]
    if not d:
        sys.exit("ERROR: 辞書の表が空")
    return d


def convert(svg: str, d: dict) -> str:
    texts = list(re.finditer(r"(<text[^>]*>)([^<]*)(</text>)", svg))
    repl = {}
    used = set()
    for i, t in enumerate(texts):
        s = t.group(2)
        head, sep, rest = s.partition(SEP)
        if not sep or head not in d:
            continue
        repl[i] = d[head] + SEP + rest
        used.add(head)
        # すぐ後の [印] の行は、右を元の種類の名前にして、何を置き換えたかを見せる
        if i + 1 < len(texts) and texts[i + 1].group(2).startswith("["):
            tag = texts[i + 1].group(2).partition(SEP)[0]
            repl[i + 1] = tag + SEP + head
    missing = set(d) - used
    if missing:
        sys.exit("ERROR: 図に無い種類が辞書にある：" + "・".join(sorted(missing)))
    out, pos = [], 0
    for i, t in enumerate(texts):
        if i in repl:
            out.append(svg[pos:t.start(2)])
            out.append(repl[i])
            pos = t.end(2)
    out.append(svg[pos:])
    svg = "".join(out)
    svg = svg.replace("[ ] の右は、repo の置き場でいえばどこか（イメージのためのたとえ）",
                      "[ ] の右は、置き換える前のページの種類")
    # 同じページに二枚あるので、矢の印の id を分ける
    svg = svg.replace('id="ahK"', 'id="ahG"').replace("url(#ahK)", "url(#ahG)")
    svg = re.sub(r'aria-label="[^"]*"',
                 'aria-label="ナレッジタイプの図の箱の名前を、魔導書の名前に置き換えた図。'
                 + "・".join(f"{k}は{v}" for k, v in d.items()) + '"', svg, count=1)
    return svg


def main() -> None:
    md = SRC.read_text(encoding="utf-8")
    d = read_dict(md)
    m = re.search(r'<figure data-zoom data-zoom-title="ナレッジタイプの図">(<svg.*?</svg>)</figure>', md, re.S)
    if not m:
        sys.exit("ERROR: ナレッジタイプの図が無い")
    fig = ('<div><figure data-zoom data-zoom-title="魔導書の図">'
           + convert(m.group(1), d) + "</figure></div>")
    new, n = re.subn(r"(<!-- grimoire-figure:start -->\n)(?:.*?\n)?(<!-- grimoire-figure:end -->)",
                     lambda x: x.group(1) + fig + "\n" + x.group(2), md, flags=re.S)
    if n != 1:
        sys.exit("ERROR: 図の印 grimoire-figure が一組でない")
    if new != md:
        SRC.write_text(new, encoding="utf-8")
        print("魔導書の図を書き換えた")
    else:
        print("魔導書の図は変わりなし")


if __name__ == "__main__":
    main()
