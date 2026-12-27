#!/usr/bin/env python3
"""概念ページ・やり方のページの共有画像（og:image・1200×630）を、そのページの UML の図から作る（2026-12-25）。

リンクのカードには行き先の og:image が出る（linkcard_thumbs.py）。図をそのまま縮めると、カードの幅（200px）では
何のページか読めないので、上に語を大きく置き、下に図の全体を収める。

使い方：python3 -I pd/scripts/build-concept-ogp.py [ページの名 …]（省くと全部。rsvg-convert が要る）
ページを足すとき：PAGES に一行足し、雛形に og:image・twitter:image を書く。図を描き直したら、回し直す。
"""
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
    "blind-men-elephant": ("群盲象を評す", "concept-blind-men-elephant-definition"),
    "structural-similarity": ("構造類似", "concept-structural-similarity-definition"),
    "three-axes": ("三つの軸で照らす", "concept-three-axes-definition"),
    "design-patterns": ("デザインパターン", "concept-design-patterns-definition"),
    "metadesign": ("メタデザイン", "concept-metadesign-definition"),
    "metadesign-names": ("名前で読み分ける", "uml-metadesign-names"),
    "saintification": ("聖人化", "uml-saintification"),
    "decision-guide": ("意思決定のやり方", "uml-decision-guide"),
    "uml": ("UML", "concept-uml-definition"),
}
BOX = (40, 190, 1120, 420)  # 図を収める枠（x・y・幅・高さ）


def build(page: str) -> Path:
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
    out = PD / f"assets/ogp/{page}.png"
    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8") as tmp:
        tmp.write(page_svg)
        tmp.flush()
        subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", "-o", str(out), tmp.name], check=True)
    return out


if __name__ == "__main__":
    for name in sys.argv[1:] or PAGES:
        if name not in PAGES:
            sys.exit(f"{name}：PAGES に無い")
        print("書いた：" + str(build(name).relative_to(PD.parent)))
