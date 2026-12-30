#!/usr/bin/env python3
"""四つの見方の図を、魔導書とゲームワールドモデルの名前に読み替えた図を作る。build-reader-lp.py の build() が、pandoc の前に expand() を呼ぶ。

元の図の箱の名前を、二枚のアダプタ（site-grimoire・site-game-world）の原稿にある辞書の表で置き換えるだけ。
図の形・数・説明の文は変えない。辞書に無い名前は、元の名前のまま残す。
元の図は四枚（ナレッジタイプ・container・UML・DITA）。図ごとに辞書と印が一組ある。ナレッジタイプの図は、二つの辞書で二枚に読み替える。
ナレッジタイプと DITA の元の図は、各ページの head の印から kind_count_markup・dita_table_markup が作る。C4 と UML の元の図は、当てはめのページの原稿から取る。
読み替えた図は原稿に写さず、組み立てのたびに作る（2026-12-23。写しを置くと、元の図の数が変わったときに古くなる）。

  python3 -I pd/scripts/build-grimoire-figure.py   # 図が作れるかだけを確かめる（書き換えない）

原稿の印（key は空・c4・uml・dita・world）：
  <!-- grimoire-dict{-key}:start --> … <!-- grimoire-dict{-key}:end -->      辞書の表（正本。手で直す）
  <!-- grimoire-figure{-key} -->                                             図を置く所（組み立てが図に替える）
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SA = ROOT / "knowledge/research/site-about"
# 元の図を原稿の SVG から取るもの。ほかは印から作る
SOURCES = {"c4": SA / "READER-site-c4.md", "uml": SA / "READER-site-uml.md"}
TARGETS = [ROOT / "knowledge/research/site-about/READER-site-grimoire.md",
           ROOT / "knowledge/research/site-about/READER-site-game-world.md"]
SEP = "　"  # 図の箱の題の、名前と数の間の全角の空き
HEADERS = {"ページの種類", "元の箱", "Type of page", "Original box"}
EN = SA / "grimoire-figure-en.json"  # 英語版の図の字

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


def to_en(svg: str, table: dict) -> str:
    """読み替えの前に、元の図の字を英語にする（# は数）。英語の無い字があれば止める。"""
    def one(m):
        t = m[2]
        v = table.get(t) or table.get(re.sub(r"\d+", "#", t))
        if v is None:
            if re.search(r"[ぁ-んァ-ヶ一-龥]", t):
                sys.exit(f"ERROR: {EN.name} に英語の無い字：{t}")
            return m[0]
        for n in ([] if t in table else re.findall(r"\d+", t)):
            v = v.replace("#", n, 1)
        return m[1] + v + m[3]
    return re.sub(r"(<text[^>]*>)([^<]*)(</text>)", one, svg)


def fit(svg: str) -> str:
    """箱の中の英語の字が幅を越えるときだけ、字を小さくする。"""
    num = lambda a, tag: re.search(rf'\b{a}="([\d.]+)"', tag)
    rects = [tuple(float(num(a, r)[1]) for a in ("x", "y", "width", "height"))
             for r in re.findall(r"<rect[^>]*>", svg) if all(num(a, r) for a in ("x", "y", "width", "height"))]

    def one(m):
        tag, t = m[1], m[2]
        if 'text-anchor="middle"' not in tag or not all(num(a, tag) for a in ("x", "y", "font-size")):
            return m[0]
        x, y, fs = (float(num(a, tag)[1]) for a in ("x", "y", "font-size"))
        inside = [w for a, b, w, h in rects if a <= x <= a + w and b <= y <= b + h + 2]
        em = .6 if 'font-weight="700"' in tag else .54
        need = sum(1 if ord(c) > 0x2FFF else em for c in t) * fs
        if not inside or need <= min(inside) - 10:
            return m[0]
        new = max(8.5, round(fs * (min(inside) - 10) / need, 1))
        return tag.replace(num("font-size", tag)[0], f'font-size="{new}"') + t + "</text>"
    return re.sub(r"(<text[^>]*>)([^<]*)</text>", one, svg)


def figure_en(md: str, key: str, src_title: str) -> tuple:
    en = json.loads(EN.read_text(encoding="utf-8"))
    f, d = en["figures"][key], read_dict(md, key)
    svg = convert(to_en(source_svg(key, src_title), en["texts"][key]), d, key, f["source_title"])
    label = (f'The {f["source_title"]} with the names of its boxes replaced by their {f["name_in"]}. '
             + "; ".join(f"{k} is {v}" for k, v in d.items()))
    return f["title"], fit(re.sub(r'aria-label="[^"]*"', lambda _: f'aria-label="{label}"', svg, count=1))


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
            # UML の書き方で名前に付くもの：制約の { }、性質の {abstract}、実例の「名 : 型」
            m = re.fullmatch(r"(\{?)([^{}:]+?)( \{abstract\}|\}| : )([^:]*)", s)
            if m and m.group(2) in d:
                repl[i] = m.group(1) + d[m.group(2)] + m.group(3) + d.get(m.group(4), m.group(4))
                used.add(m.group(2))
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
    """元の図の SVG。ナレッジタイプと DITA は、元のページと同じ道具で、各ページの head の印から作る。"""
    if key not in SOURCES:
        sys.path.insert(0, str(ROOT / "scripts"))
        if key == "dita":
            import dita_table_markup
            return dita_table_markup.figure(dita_table_markup.pages())
        import kind_count_markup
        return kind_count_markup.figure()
    md = SOURCES[key].read_text(encoding="utf-8")
    m = re.findall(rf'<figure data-zoom data-zoom-title="{re.escape(src_title)}">(<svg.*?</svg>)', md, re.S)
    if len(m) != 1:
        sys.exit(f"ERROR: {SOURCES[key].name} に{src_title}が一枚でない（{len(m)}）")
    sys.path.insert(0, str(ROOT / "scripts"))
    import site_shape_markup
    return site_shape_markup.expand(m[0])


def expand(md: str, en: bool = False) -> str:
    """図を置く印を、同じ原稿の辞書で読み替えた図に替える。印が無ければそのまま返す。"""
    for key, (src_title, title, *_) in FIGURES.items():
        name = f"<!-- {mark('figure', key)} -->"
        if name not in md:
            continue
        if md.count(name) != 1:
            sys.exit(f"ERROR: 図の印 {name} が一つでない")
        if en:
            title, svg = figure_en(md, key, src_title)
        else:
            svg = convert(source_svg(key, src_title), read_dict(md, key), key, src_title)
        fig = f'<div><figure data-zoom data-zoom-title="{title}">{svg}</figure></div>'
        md = md.replace(name, fig)
    return md


def main() -> None:
    texts = [t.read_text(encoding="utf-8") for t in TARGETS]
    for key in FIGURES:
        for kind, m in (("dict", f"<!-- {mark('dict', key)}:start -->"), ("figure", f"<!-- {mark('figure', key)} -->")):
            if sum(m in s for s in texts) != 1:
                sys.exit(f"ERROR: 印 {m} が、ちょうど一枚のページに無い")
    for s in texts:
        expand(s)
    print(f"読み替えた図 {len(FIGURES)} 枚を作れる")


if __name__ == "__main__":
    main()
