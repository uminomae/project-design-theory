#!/usr/bin/env python3
"""読み物「このサイトのページの種類」の図を、魔導書とゲームワールドモデルの名前に読み替えた図を作る。

読み替えた図と辞書は、2026-12-19 に二枚のアダプタ（site-grimoire・site-game-world）へ分けた。辞書と読み替えた図は、
それぞれのページ（TARGETS）にある。元の図は、2026-12-21 に「このサイトのページの種類」を目次だけにしたとき、
四つの見方の当てはめのページ（SOURCES）へ任せた。DITA の元の図は、どのページの原稿にも書かず、印から作る。

元の図（当てはめのページの原稿の SVG）の箱の名前を、おまけの章の辞書の表で置き換えるだけ。
図の形・数・説明の文は変えない。辞書に無い名前は、元の名前のまま残す。
元の図は四枚（ナレッジタイプ・container・UML・DITA）。図ごとに辞書と印が一組ある。
DITA の元の図は、手で書かず、各ページの head の印から dita_table_markup が作る（2026-12-18）。
ナレッジタイプの図は、ゲームワールドモデルの辞書（key は world）でも、もう一枚に読み替える（2026-12-17）。

  python3 -I pd/scripts/build-grimoire-figure.py

原稿の印の間を書き換える（key は空・c4・uml・dita・world）：
  <!-- grimoire-dict{-key}:start --> … <!-- grimoire-dict{-key}:end -->      辞書の表（正本。手で直す）
  <!-- grimoire-figure{-key}:start --> … <!-- grimoire-figure{-key}:end -->  図（この道具が書く）
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SA = ROOT / "knowledge/research/site-about"
# key：元の図を持つ原稿（None は DITA。印から作る）
SOURCES = {"": SA / "READER-site-knowledge-type.md", "c4": SA / "READER-site-c4.md",
           "uml": SA / "READER-site-uml.md", "dita": None, "world": SA / "READER-site-knowledge-type.md"}
TARGETS = [ROOT / "knowledge/research/site-about/READER-site-grimoire.md",
           ROOT / "knowledge/research/site-about/READER-site-game-world.md"]
SEP = "　"  # 図の箱の題の、名前と数の間の全角の空き
HEADERS = {"ページの種類", "元の箱"}

# key：(元の図の題, 読み替えた図の題, 元の図の id を分ける後ろの字, 元の種類を [ ] に出すか, 読み替えた名前の呼び方)
FIGURES = {
    "": ("ナレッジタイプの図", "魔導書の図", "G", True, "魔導書での名前"),
    "c4": ("container の図", "魔導書の container の図", "G", False, "魔導書での名前"),
    "uml": ("論の概念の UML の図", "魔導書の UML の図", "G", False, "魔導書での名前"),
    "dita": ("DITA の図", "魔導書の DITA の図", "G", False, "魔導書での名前"),
    "world": ("ナレッジタイプの図", "ゲームワールドモデルの図", "W", True, "ゲームワールドモデルでの名前"),
}


def mark(kind: str, key: str) -> str:
    return f"grimoire-{kind}" + (f"-{key}" if key else "")


def read_dict(md: str, key: str) -> dict:
    name = mark("dict", key)
    m = re.search(rf"<!-- {name}:start -->(.*?)<!-- {name}:end -->", md, re.S)
    if not m:
        sys.exit(f"ERROR: 辞書の印 {name} が無い")
    d = {}
    for line in m.group(1).splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not cells[0] or cells[0] in HEADERS or set(cells[0]) <= set("-: "):
            continue
        d[cells[0]] = cells[1]
    if not d:
        sys.exit(f"ERROR: 辞書の表 {name} が空")
    return d


def convert(svg: str, d: dict, key: str, src_title: str) -> str:
    texts = list(re.finditer(r"(<text[^>]*>)([^<]*)(</text>)", svg))
    repl = {}
    used = set()
    show_kind = FIGURES[key][3]
    for i, t in enumerate(texts):
        s = t.group(2)
        # 名前だけの行、名前の後に全角の空きと数が続く行、名前の後に [印] が続く行を拾う
        head = next((k for k in d if s == k or s.startswith(k + SEP) or s.startswith(k + " [")), None)
        if head is None:
            continue
        repl[i] = d[head] + s[len(head):]
        used.add(head)
        # すぐ後の [印] の行は、右を元の種類の名前にして、何を置き換えたかを見せる
        if show_kind and i + 1 < len(texts) and texts[i + 1].group(2).startswith("["):
            tag = texts[i + 1].group(2).partition(SEP)[0]
            repl[i + 1] = tag + SEP + head
    missing = set(d) - used
    if missing:
        sys.exit(f"ERROR: {src_title}に無い名前が辞書にある：" + "・".join(sorted(missing)))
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
    # 同じページに二枚あるので、id を分ける
    for ident in set(re.findall(r'id="([^"]+)"', svg)):
        new = ident + FIGURES[key][2]
        svg = svg.replace(f'id="{ident}"', f'id="{new}"').replace(f"url(#{ident})", f"url(#{new})")
    svg = re.sub(r'aria-label="[^"]*"',
                 f'aria-label="{src_title}の箱の名前を、{FIGURES[key][4]}に置き換えた図。'
                 + "・".join(f"{k}は{v}" for k, v in d.items()) + '"', svg, count=1)
    return svg


def source_svg(key: str, src_title: str) -> str:
    """元の図の SVG。DITA は、各ページの head の印から作る（site-dita と同じ道具。DESIGN-page-kinds.md §6・2026-12-18）。
    手で写した図は、ページが増えると数がずれるため。"""
    if SOURCES[key] is None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import dita_table_markup
        return dita_table_markup.figure(dita_table_markup.pages())
    md = SOURCES[key].read_text(encoding="utf-8")
    m = re.findall(rf'<figure data-zoom data-zoom-title="{re.escape(src_title)}">(<svg.*?</svg>)', md, re.S)
    if len(m) != 1:
        sys.exit(f"ERROR: {SOURCES[key].name} に{src_title}が一枚でない（{len(m)}）")
    return m[0]


def main() -> None:
    pages = {t: t.read_text(encoding="utf-8") for t in TARGETS}
    out = dict(pages)
    for key, (src_title, title, *_) in FIGURES.items():
        hit = [t for t, txt in out.items() if f"<!-- {mark('dict', key)}:start -->" in txt]
        if len(hit) != 1:
            sys.exit(f"ERROR: 辞書の印 {mark('dict', key)} が {len(hit)} 枚のページにある（一枚に一組）")
        t = hit[0]
        d = read_dict(out[t], key)
        fig = (f'<div><figure data-zoom data-zoom-title="{title}">'
               + convert(source_svg(key, src_title), d, key, src_title) + "</figure></div>")
        name = mark("figure", key)
        out[t], n = re.subn(rf"(<!-- {name}:start -->\n)(?:.*?\n)?(<!-- {name}:end -->)",
                            lambda x: x.group(1) + fig + "\n" + x.group(2), out[t], flags=re.S)
        if n != 1:
            sys.exit(f"ERROR: 図の印 {name} が一組でない")
    for t in TARGETS:
        if out[t] != pages[t]:
            t.write_text(out[t], encoding="utf-8")
            print(f"{t.name} の図を書き換えた")


if __name__ == "__main__":
    main()
