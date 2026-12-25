"""UML の印を持つ原稿の一覧（2026-12-24）。どの道具も、印のある原稿をここから引く。

原稿の置き方は三つある。印の書き方（<!--UML:…-->・設計書 §8.5〜§8.7）はどれも同じ。
1. pd/knowledge の下の READER-（ページの名）.md：今までどおり。原稿の名とページの名が違うものは SPECIAL に書く。
2. cs の原稿の md：cs の組み立て器（build-reader-th.py・build-five-stages.py）が、図の所で figure() を呼ぶ。
3. 正本が HTML のページ：印を、その HTML の、それを言う本文の近くに置く。図は
   <!--FIGURE:（件の id）--> と <!--/FIGURE--> のあいだに、refresh() が今の印から描き入れる（あいだは手で直さない）。

一件だけの記録（blog の記事）は、印も図も持たない（設計書 §8.1）。並べる姿が一つで、図にすると箱一つになるため。

使い方：python3 -I pd/scripts/uml_pages.py   3 の図を描き直す（build-reader-lp.py が組み立ての中で呼ぶ）
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PD = REPO / "pd"
sys.path.insert(0, str(PD / "scripts"))
FIGURES = PD / "knowledge/research/concept-pages/concept-figures.json"

# ページの名 →（原稿・公開の HTML。どちらも repo の根からの道）
SPECIAL = {
    "three-and-seven": ("pd/knowledge/research/two-axis-closure/READER-division-algebra-consciousness-organization.md", "pd/reader/three-and-seven.html"),
    "wave-vortex": ("cs/evidence/themes/TH-001-wave-vortex-ontology/READER-wave-vortex.md", "cs/reader/wave-vortex.html"),
    "research-history": ("cs/evidence/themes/TH-002-research-history/READER-research-history.md", "cs/reader/research-history.html"),
    "creative-drivers": ("cs/evidence/themes/TH-003-creative-drivers/READER-creative-drivers.md", "cs/reader/creative-drivers.html"),
    "five-stages": ("cs/knowledge/schema/five-stages.md", "cs/reader/five-stages.html"),
    "gravity-love": ("pd/reader/gravity-love.html", "pd/reader/gravity-love.html"),
    "emotion-sphere": ("pd/content/experiments/emotion-sphere.html", "pd/content/experiments/emotion-sphere.html"),
    "connection-stability": ("ks/connection-stability.html", "ks/connection-stability.html"),
    "signal-layers": ("ks/signal-layers.html", "ks/signal-layers.html"),
}
SITE = {k: out.removeprefix("pd/") for k, (_, out) in SPECIAL.items()}  # サイトの根からの道
_SLUG = {REPO / src: k for k, (src, _) in SPECIAL.items()}
REGION = r"<!--FIGURE:{fid}-->.*?<!--/FIGURE-->"


def slug_of(p):
    return _SLUG.get(Path(p)) or Path(p).stem.removeprefix("READER-")


def as_md(s):
    """HTML の原稿を、印を読む道具が読める形にする：章の見出しを「## 題 {#id}」に。ほかのタグ・表・印はそのまま。
    日英が一枚のページは、日本語の側だけを読む"""
    s = s[s.find("<body"):]
    s = re.split(r'<div[^>]*data-reading-lang="en"', s, maxsplit=1)[0]
    s = re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S)
    s = re.sub(r"(<!--FIGURE:[a-z0-9-]+-->).*?<!--/FIGURE-->", r"\1", s, flags=re.S)
    plain = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()
    # 章の畳み（<details class="sec" id>）と、章の包み（<section id>）の id を、題に付ける
    s = re.sub(r'<details class="sec" id="([^"]+)"[^>]*>\s*<summary>(.*?)</summary>', lambda m: f"\n## {plain(m[2])} {{#{m[1]}}}\n", s, flags=re.S)
    s = re.sub(r'<section[^>]*\bid="([^"]+)"[^>]*>\s*<h2(?![^>]*\bid=)[^>]*>(.*?)</h2>', lambda m: f"\n## {plain(m[2])} {{#{m[1]}}}\n", s, flags=re.S)

    def head(m):
        i = re.search(r'\bid="([^"]+)"', m[2])
        return f"\n{'#' * int(m[1])} {plain(m[3])}" + (f" {{#{i[1]}}}" if i else "") + "\n"
    s = re.sub(r"<h([23])\b([^>]*)>(.*?)</h\1>", head, s, flags=re.S)
    return re.sub(r"^[ \t]+", "", s, flags=re.M)


def text_of(p):
    """印を読むための本文"""
    p = Path(p)
    s = p.read_text(encoding="utf-8")
    if p.suffix == ".html":
        return as_md(s)
    if slug_of(p) == "five-stages":  # 章は組み立てのときに抜き出すので、章の id は公開の HTML から読む
        out = REPO / SPECIAL["five-stages"][1]
        marks = "\n".join(re.findall(r"<!--(?:UML:.+?|FIGURE:[a-z0-9-]+)-->", s))
        return marks + "\n" + (as_md(out.read_text(encoding="utf-8")) if out.exists() else "")
    return s


def files():
    """印を持てる原稿：pd/knowledge の下の READER-*.md（add 前の新しいものも）と、SPECIAL"""
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "pd/knowledge"],
                         cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    return sorted({REPO / p for p in out if Path(p).name.startswith("READER-") and p.endswith(".md")} | set(_SLUG))


def figure(fid, ktype=None):
    """図を今の印から描き、ページに直に置く HTML を返す（cs の組み立て器と、正本が HTML のページが使う）"""
    import uml_form_marks
    f = next(x for x in json.loads(FIGURES.read_text(encoding="utf-8"))["figures"] if x["id"] == fid)
    src, out = SPECIAL[f["page"]]
    md = text_of(REPO / src)
    svg = uml_form_marks.draw_page(md, f["page"])
    (PD / f["image"].removeprefix("../")).write_text(svg, encoding="utf-8")
    if ktype is None:
        m = re.search(r'<meta name="pd-knowledge-type" content="([^"]+)"', (REPO / out).read_text(encoding="utf-8"))
        ktype = m and m[1]
    esc = lambda t: html.escape(t, quote=True)
    svg = svg.replace(' role="img">', f' role="group" aria-label="{esc(f["alt"])}">', 1).strip()
    items = "".join(f"<li>{esc(x)}</li>" for x in uml_form_marks.props(md, ktype))
    return (f'<figure class="uml-figure" id="fig-{fid}" data-zoom data-zoom-title="{esc(f["zoom_title"])}">\n{svg}\n'
            f'<figcaption>{esc(f["caption"])}</figcaption>\n</figure>\n'
            f'<details class="uml-figure-props"><summary>{esc(f["zoom_title"])}のプロパティ</summary><ul>{items}</ul></details>')


def refresh():
    """正本が HTML のページの、図の所を描き直す"""
    for slug, (src, out) in SPECIAL.items():
        if not src.endswith(".html"):
            continue
        p = REPO / src
        s = p.read_text(encoding="utf-8")
        new = re.sub(REGION.format(fid=r"([a-z0-9-]+)"), lambda m: f"<!--FIGURE:{m[1]}-->\n{figure(m[1])}\n<!--/FIGURE-->", s, flags=re.S)
        if new != s:
            p.write_text(new, encoding="utf-8")
            print(f"図を描き直した：{src}")


if __name__ == "__main__":
    refresh()
