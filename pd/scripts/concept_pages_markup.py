"""概念ページの印を組む（#248・2026-12-07）。build-reader-lp.py の build() が、pandoc の前に呼ぶ。

- <!--CP:部品の id-->：部品の印。正本 md の見出しの直後に置き、穴の表（concept-pages.json）を機械で作る手がかりにする。
  公開の html には出さないので、ここで行ごと消す。
- <!--FIGURE:id-->：図を入れる所の印。図の頼む文と状態は concept-figures.json が正本（md には印だけ）。
  status が live の図だけを、ここで figure に組んで差し込み、none・draft・stale の印は消す（古い図を隠すのは JSON の
  status を stale にするだけ）。JSON に無い id は止める。
- 組んだ図は rendered/fig-<id>.md に置き、ページの最終更新の日付はその写しの履歴から取る（stage_table_markup と同じ。
  隠した図も空の写しを置くので、出す・隠すの切り替えでも日付が進む。stance 2-6）。
決まりの文は docs/rules/concept-pages.md。
"""
import html
import json
import re
from pathlib import Path

DIR = Path(__file__).resolve().parents[1] / "knowledge/research/concept-pages"
FIGURES = DIR / "concept-figures.json"
RENDERED = DIR / "rendered"
CP = re.compile(r"^[ \t]*<!--CP:[a-z0-9-]+-->[ \t]*\n?|<!--CP:[a-z0-9-]+-->", re.M)
FIGURE = re.compile(r"<!--FIGURE:([a-z0-9-]+)-->")
STATUSES = {"none", "draft", "live", "stale"}


def figure_md(f):
    """live の図を figure に組む。live でなければ空（印ごと消える）"""
    st = f.get("status")
    if st not in STATUSES:
        raise ValueError(f"図 {f['id']} の status {st!r} は none・draft・live・stale のどれでもない")
    if st != "live":
        return ""
    for k in ("image", "alt"):
        if not f.get(k):
            raise ValueError(f"図 {f['id']} は live なのに {k} が無い")
    out = [f'<figure class="glow-card reader-figure concept-figure" id="fig-{f["id"]}">',
           f'<img src="{html.escape(f["image"], quote=True)}" alt="{html.escape(f["alt"], quote=True)}" loading="lazy">']
    if f.get("caption"):
        out.append(f"<figcaption>{f['caption']}</figcaption>")
    out.append("</figure>")
    text = "\n".join(out)
    if f.get("reading"):
        text += f"\n\n<details><summary>図の読み方</summary>\n\n{f['reading']}\n\n</details>"
    return text


def _keep(name, text, used):
    p = RENDERED / f"{name}.md"
    if not p.exists() or p.read_text(encoding="utf-8") != text + "\n":
        RENDERED.mkdir(exist_ok=True)
        p.write_text(text + "\n", encoding="utf-8")
    used.append(p)
    return text


def expand(md):
    """印を組む。戻り値は (md, 日付を取るファイルの並び)。印が無ければ何もしない。"""
    if "<!--CP:" not in md and "<!--FIGURE:" not in md:
        return md, []
    md = CP.sub("", md)
    used = []
    if FIGURE.search(md):
        figs = {f["id"]: f for f in json.loads(FIGURES.read_text(encoding="utf-8"))["figures"]}

        def rep(m):
            fid = m.group(1)
            if fid not in figs:
                raise KeyError(f"<!--FIGURE:{fid}--> の id が concept-figures.json に無い")
            return _keep("fig-" + fid, figure_md(figs[fid]), used)

        md = FIGURE.sub(rep, md)
    return md, used
