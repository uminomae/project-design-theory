#!/usr/bin/env python3
"""概念ページ・やり方のページの共有画像（og:image・1200×630）を、そのページの UML の図から作る（2026-12-25）。

リンクのカードには行き先の og:image が出る（linkcard_thumbs.py）。図をそのまま縮めると、カードの幅（200px）では
何のページか読めないので、上に語を大きく置き、下に図の全体を収める。

概念ページ（BOX_PAGES）は、図の全体でなく、語・副題と、定義の図のクラスの箱の言葉だけを大きく置く（2026-12-27）。
図は本文にもあり、縮めると字が読めないため。雛形の head の og:image の行も、この道具が書く。

使い方：python3 -I pd/scripts/build-concept-ogp.py [ページの名 …]（省くと全部。rsvg-convert が要る）
ページを足すとき：概念ページは名を付けて回すだけ。やり方のページなどは PAGES に一行足し、雛形に og:image・twitter:image を書く。図を描き直したら、回し直す。
絵を新しく足したときは、build-reader-lp.py を二度回す（一度目では、行き先より先に組まれたページのカードが絵を拾えない）。
"""
import html
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
# ページの名: (大きく置く語, 図の svg)
PAGES = {
    "project-pattern-facade": ("ファサード", "uml-project-pattern-facade"),
    "project-pattern-state": ("ステート", "uml-project-pattern-state"),
    "project-pattern-adapter": ("アダプター", "uml-project-pattern-adapter"),
    "metadesign-names": ("名前で読み分ける", "uml-metadesign-names"),
    "saintification": ("聖人化", "uml-saintification"),
    "decision-guide": ("意思決定のやり方", "uml-decision-guide"),
}
# 語と定義の箱だけで作る概念ページ：台帳 concept-pages.json の concept のうち、次の二つを除いた全部（語は題から取る）
OWN_PICTURE = {"creation-framework", "emotional-processing", "gravity-well"}  # 自作ライブラリで、自分の図か、ほかのページの絵を使うもの。標準・外部ライブラリは入れない
NOT_YET = {"interpretation"}  # 定義の箱が工事中。書けたら外す
BOX_PAGES = [
    p["id"]
    for p in json.loads((PD / "knowledge/research/concept-pages/concept-pages.json").read_text(encoding="utf-8"))["pages"]
    if p["type"] == "concept" and p["html"] and p["id"] not in OWN_PICTURE | NOT_YET
]
BOX_LINES = 5  # 箱に置く行の上限。入らない性質は「ほか N つ」とまとめる
BOX_SIZE = 34  # 箱の字の大きさの下限。これで一行に入らなければ二行に折る
BOX = (40, 190, 1120, 420)  # 図を収める枠（x・y・幅・高さ）


def text_width(s: str) -> float:
    """字の大きさを 1 としたときの、おおよその幅。"""
    return sum(0.55 if ord(c) < 256 else 1 for c in s)


def box_lines(svg: str) -> list:
    """定義の図の真ん中のクラスの箱から、性質の行を上から順に取る。出どころの印（«…»）は外す。"""
    m = re.search(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="#eef0f7"[^>]*stroke-width="3"', svg)
    if not m:
        return []
    x, y, w, h = map(float, m.groups())
    rows = []
    for t in re.finditer(r"<text\b([^>]*)>([^<]*)</text>", svg):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', t.group(1)))
        tx, ty = float(a["x"]), float(a["y"])
        if a.get("text-anchor") == "start" and x <= tx <= x + w and y <= ty <= y + h:
            rows.append((ty, re.sub(r"«[^»]*»\s*", "", html.unescape(t.group(2))).strip()))
    out: list = []
    prev = None
    for y0, s in sorted(rows):
        # 図の箱の中で折り返した続き（行の間が 24。uml_class_marks.py）は、前の行につなぐ
        if out and prev is not None and y0 - prev < 28:
            out[-1] += s
        else:
            out.append(s)
        prev = y0
    return out


def fold(s: str, room: float) -> list:
    """幅 room（字の数）に入らない行を二行に折る。読点・中黒・閉じ括弧・「=」の後ろを先に選ぶ。"""
    if text_width(s) <= room:
        return [s]
    fits = [i for i in range(1, len(s)) if text_width(s[:i]) <= room and text_width(s[i:]) <= room]
    if not fits:
        sys.exit(f"二行に収まらない：{s}")
    good = [i for i in fits if s[i - 1] in "、・）」=" and s[i] not in "、・）」。"]
    i = max(good or [i for i in fits if s[i] not in "、・）」。ー"])
    return [s[:i].strip(), "　" + s[i:].strip()]


def write_head(page: str, alt: str) -> None:
    """雛形の head に、og:image と twitter の行を書く。もうあれば書き直す。"""
    path = PD / f"scripts/reader-{page}-template.html"
    s = path.read_text(encoding="utf-8")
    s = re.sub(r' *<meta (?:property="og:image[^"]*"|name="twitter:(?:card|image)") [^>]*>\n', "", s)
    url = f"https://uminomae.github.io/project-design-theory/assets/ogp/{page}.png"
    rows = [
        f'<meta property="og:image" content="{url}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{html.escape(alt)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:image" content="{url}">',
    ]
    s, n = re.subn(r'( *)(<meta property="og:site_name"[^>]*>\n)', lambda m: m.group(0) + "".join(m.group(1) + r + "\n" for r in rows), s, count=1)
    if n != 1:
        sys.exit(f"{path.name}：og:site_name の行が無い")
    path.write_text(s, encoding="utf-8")


def render(svg: str, page: str) -> Path:
    out = PD / f"assets/ogp/{page}.png"
    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8") as tmp:
        tmp.write(svg)
        tmp.flush()
        subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", "-o", str(out), tmp.name], check=True)
    return out


def build_box(page: str) -> Path:
    src = (PD / f"reader/{page}.html").read_text(encoding="utf-8")
    title = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)(?: <span|</h1>)", src, re.S).group(1))).strip()
    word = re.sub(r"\s*とは$", "", title)
    m = re.search(r'<p class="reader-subtitle">(.*?)</p>', src, re.S)
    sub = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""
    attrs = box_lines((PD / f"assets/img/concept-{page}-definition.svg").read_text(encoding="utf-8"))
    if not attrs:
        sys.exit(f"{page}：定義の図に、性質の行のある箱が無い")
    lines: list = []
    shown = 0
    for k, a in enumerate(attrs):
        rows = fold(a, 1000 / BOX_SIZE)
        rest = 0 if k == len(attrs) - 1 else 1  # 残りがあれば「ほか N つ」の一行を空けておく
        if len(lines) + len(rows) + rest > BOX_LINES:
            break
        lines += rows
        shown += 1
    if shown < len(attrs):
        lines.append(f"ほか {len(attrs) - shown} つ")
    e = html.escape
    step = 62 if len(lines) <= 4 else 54
    size = min(38, 1000 / max(map(text_width, lines)))
    height = step * len(lines) + 34
    top = 235 + (325 - height) / 2 if sub else 195 + (365 - height) / 2
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"'
        ' font-family="Hiragino Sans, Hiragino Kaku Gothic ProN, sans-serif"><rect width="1200" height="630" fill="#ffffff"/>',
        f'<text x="600" y="140" text-anchor="middle" font-size="{min(104, 1080 / text_width(word)):.1f}" font-weight="600" fill="#2e3a6e">{e(word)}</text>',
    ]
    if sub:
        parts.append(f'<text x="600" y="208" text-anchor="middle" font-size="{min(38, 1080 / text_width(sub)):.1f}" fill="#4a5368">{e(sub)}</text>')
    parts.append(f'<rect x="60" y="{top:.1f}" width="1080" height="{height}" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>')
    for i, line in enumerate(lines):
        cont = line.startswith("　")  # 折り返した続きは一字下げる
        parts.append(f'<text x="{100 + size * cont:.1f}" y="{top + 17 + step * (i + 0.5) + size * 0.36:.1f}" font-size="{size:.1f}" fill="#1f2a44">{e(line.strip("　"))}</text>')
    parts.append('<text x="600" y="605" text-anchor="middle" font-size="24" fill="#5b6475">Project Design - pjdhiro</text></svg>')
    write_head(page, f"{word}：{'／'.join(attrs)}")
    return render("".join(parts), page)


def build(page: str) -> Path:
    if page in BOX_PAGES:
        return build_box(page)
    word, fig = PAGES[page]
    svg = (PD / f"assets/img/{fig}.svg").read_text(encoding="utf-8")
    svg = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    if not m:
        sys.exit(f"{fig}.svg：viewBox が読めない")
    vw, vh = float(m.group(1)), float(m.group(2))
    x, y, w, h = BOX
    k = min(w / vw, h / vh)
    fw, fh = vw * k, vh * k
    head = re.match(r"<svg\b[^>]*>", svg).group()
    clean = re.sub(r'\s(?:x|y|width|height)="[^"]*"', "", head)
    placed = clean.replace("<svg", f'<svg x="{x + (w - fw) / 2:.1f}" y="{y + (h - fh) / 2:.1f}" width="{fw:.1f}" height="{fh:.1f}"', 1)
    page_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630" viewBox="0 0 1200 630"'
        ' font-family="Hiragino Sans, Hiragino Kaku Gothic ProN, sans-serif"><rect width="1200" height="630" fill="#ffffff"/>'
        f'<text x="600" y="145" text-anchor="middle" font-size="116" font-weight="600" fill="#2e3a6e">{word}</text>'
        + placed + svg[len(head):] + "</svg>"
    )
    return render(page_svg, page)


if __name__ == "__main__":
    for name in sys.argv[1:] or [*PAGES, *BOX_PAGES]:
        if name not in PAGES and name not in BOX_PAGES:
            sys.exit(f"{name}：PAGES にも BOX_PAGES にも無い")
        print("書いた：" + str(build(name).relative_to(PD.parent)))
