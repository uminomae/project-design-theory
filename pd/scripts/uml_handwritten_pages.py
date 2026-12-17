#!/usr/bin/env python3
"""手書きの HTML のページ（md の正本が無いページ）の UML の印から、図を組む（2026-12-17）。

pd/content の下の HTML で <!--UML:…--> の印を持つものを探し、concept-figures.json の from_uml の件ごとに、
SVG を印と表・章から描き直し、<!--FIGURE:id--> と <!--/FIGURE:id--> の間を、図と題とプロパティで置き換える。
印の読み方は uml_form_marks.py（md のページと同じ）。build-reader-lp.py の main が呼ぶ。check-uml-marks.py が照らす。
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I で呼ばれても、同じ所の道具を読む
import uml_form_marks  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
FIGURES = ROOT / "knowledge/research/concept-pages/concept-figures.json"


def pages():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "pd/content"],
                         cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    return [REPO / p for p in out if p.endswith(".html") and "<!--UML:" in (REPO / p).read_text(encoding="utf-8")]


def block(f, props):
    title = f.get("zoom_title") or f.get("caption") or f["id"]
    items = "".join(f"<li>{html.escape(x, quote=False)}</li>" for x in props)
    return "\n".join([
        f'<details class="fig-props"><summary>{html.escape(title)}のプロパティ</summary><ul>{items}</ul></details>',
        f'<figure class="glow-card reader-figure concept-figure" id="fig-{f["id"]}">',
        f'<img src="{html.escape("../../" + f["image"].removeprefix("../"), quote=True)}" alt="{html.escape(f["alt"], quote=True)}" loading="lazy">',
        f"<figcaption>{f['caption']}</figcaption>" if f.get("caption") else "",
        "</figure>"])


def build(p):
    """一枚を組む。中身が変われば書き、True を返す"""
    text = p.read_text(encoding="utf-8")
    figs = {f["id"]: f for f in json.loads(FIGURES.read_text(encoding="utf-8"))["figures"]}
    new = text
    for fid in re.findall(r"<!--FIGURE:([a-z0-9-]+)-->", text):
        f = figs.get(fid) or {}
        if not f.get("from_uml"):
            continue
        img = ROOT / f["image"].removeprefix("../")
        svg = uml_form_marks.draw_page(text)
        if not img.exists() or img.read_text(encoding="utf-8") != svg:
            img.write_text(svg, encoding="utf-8")
        new = re.sub(rf"(<!--FIGURE:{fid}-->).*?(<!--/FIGURE:{fid}-->)",
                     lambda m: m.group(1) + "\n" + block(f, uml_form_marks.props(text)) + "\n" + m.group(2), new, flags=re.S)
    if new != text:
        p.write_text(new, encoding="utf-8")
        return True
    return False


def main():
    for p in pages():
        if build(p):
            print(f"UPDATED: {p.relative_to(REPO)}")


if __name__ == "__main__":
    main()
