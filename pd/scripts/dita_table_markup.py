"""DITA の型の表を、各ページの head の印から組む（2026-12-18）。build-reader-lp.py の build() が、pandoc の前に呼ぶ。

- 正本はページの head の印 <meta name="pd-dita-type">（主の型）と <meta name="pd-dita-note">（当たった根拠。従の型・内側の topic もこの文で持つ）。
  公開ページ site-dita の表は、ここで印から作り、手で書かない（DESIGN-page-kinds.md §6・§11）。
- <!--DITA-COUNT-->：型ごとの数の表。<!--DITA-TABLE-->：全ページの当てはめ（型ごとに畳む）。<!--DITA-FIGURE-->：元の型ごとに数を棒で並べた図。
- 数えるのは、git が追う公開の HTML のうち、印を持つ日本語のページ。英語版（-en.html）は日本語版と同じ型なので数えない（英語の原文だけの写しは数える）。雛形（*/scripts/）は数えない。
"""
import html
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
from page_marks import meta, page_is_en  # noqa: E402

# 型の並びと元の型（DESIGN-page-kinds.md §6）。ここに無い型の印があれば止める
TYPES = (
    ("pdGuideMap", "map"),
    ("pdSiteGuide", "map"),
    ("map", "—（その他）"),
    ("pdTerm", "concept"),
    ("pdInquiry", "concept"),
    ("pdRecord", "concept"),
    ("pdInteractiveModel", "concept"),
    ("pdSurvey", "concept"),
    ("pdExplainer", "concept"),
    ("glossgroup", "concept"),
    ("concept", "—（その他）"),
    ("pdPractice", "general task"),
    ("pdSelfCheck", "general task"),
    ("task", "—（その他）"),
    ("troubleshooting", "task"),
    ("pdTranslation", "reference"),
    ("pdCatalog", "reference"),
    ("pdFrameworkMap", "reference"),
    ("reference", "—（その他）"),
)
TYPE_NAMES = {t for t, _ in TYPES}
COUNT = "<!--DITA-COUNT-->"
TABLE = "<!--DITA-TABLE-->"
FIGURE = "<!--DITA-FIGURE-->"
# 図の四つの列：元の型・説明・その列に並べる型（元の型そのものは「その他」として最後に置く）
GROUPS = (
    ("map", "並べて束ねる", ("pdGuideMap", "pdSiteGuide")),
    ("concept", "語や考えを説明する", ("pdTerm", "pdInquiry", "pdSurvey", "pdExplainer", "pdRecord", "glossgroup", "pdInteractiveModel")),
    ("task", "手順", ("pdPractice", "pdSelfCheck", "troubleshooting")),
    ("reference", "調べる表や一覧", ("pdTranslation", "pdCatalog", "pdFrameworkMap")),
)
# 表を載せるページ（pd/reader/site-dita.html）から見たリンクの頭
HERE = "pd/reader"


def pages():
    """[(repo からの道, 型, 根拠)]。日本語の公開ページだけ。"""
    r = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.html"],
        cwd=REPO, capture_output=True, check=True,
    )
    out = []
    for rel in r.stdout.decode("utf-8").split("\0"):
        if not rel or "/scripts/" in rel or not (REPO / rel).exists():
            continue
        s = (REPO / rel).read_text(encoding="utf-8", errors="replace")
        if "pd-dita-type" not in s or (page_is_en(s) and rel.endswith("-en.html")):
            continue
        t = meta(s, "pd-dita-type")
        note = meta(s, "pd-dita-note")
        if t is None or note is None:
            sys.exit(f"ERROR: DITA の型の印か根拠の印が一つでない（{rel}）")
        if t not in TYPE_NAMES:
            sys.exit(f"ERROR: DITA の型の値が設計書 §6 に無い（{rel}：{t}）")
        out.append((rel, t, html.unescape(note)))
    return out


def name(rel):
    f = rel[:-5]
    for p in ("pd/reader/", "pd/"):
        if f.startswith(p):
            return f[len(p):]
    return f


def link(rel):
    return os.path.relpath(rel, HERE)


def count_table(ps):
    n = {t: 0 for t, _ in TYPES}
    for _, t, _ in ps:
        n[t] += 1
    rows = "".join(
        f"<tr><td><code>{t}</code></td><td>{base}</td><td>{n[t]}</td></tr>" for t, base in TYPES if n[t]
    )
    return (
        '<div class="tablefit ks-stack"><table><tr><th>型</th><th>元の型</th><th>ページ</th></tr>'
        f"{rows}<tr><td><b>計</b></td><td></td><td><b>{len(ps)}</b></td></tr></table></div>"
    )


def all_table(ps):
    out = []
    for t, _ in TYPES:
        rows = sorted((name(rel), rel, note) for rel, tt, note in ps if tt == t)
        if not rows:
            continue
        body = "".join(
            f'<tr><td><a href="{link(rel)}">{html.escape(nm)}</a></td><td>{html.escape(note)}</td></tr>'
            for nm, rel, note in rows
        )
        out.append(
            f"<details><summary><code>{t}</code>（{len(rows)} 枚）</summary>"
            '<div class="tablefit ks-stack"><table><tr><th>ページ</th><th>当たった根拠</th></tr>'
            f"{body}</table></div></details>"
        )
    return "".join(out)


def figure(ps):
    n = {}
    for _, t, _ in ps:
        n[t] = n.get(t, 0) + 1
    out = ['<svg viewBox="0 0 960 530" role="img" aria-label="DITA の四つの元の型（map・concept・task・reference）の下に、'
           '特殊化した pd の型とページの数を棒で並べた図" xmlns="http://www.w3.org/2000/svg" '
           'style="max-width:100%;height:auto;color:inherit;font-family:inherit">'
           '<defs><marker id="ahD" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>']
    for i, (base, desc, subs) in enumerate(GROUPS):
        x = 20 + 234 * i
        cx = x + 111
        rows = sorted(((t, n.get(t, 0)) for t in subs if n.get(t)), key=lambda r: -r[1])
        if n.get(base):
            rows.append(("その他", n[base]))
        total = sum(c for _, c in rows)
        out.append(f'<rect x="{x}" y="20" width="222" height="66" rx="6" style="fill:var(--gold)" fill-opacity=".14" stroke="currentColor" stroke-width="2.2"/>'
                   f'<text x="{cx}" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">{base}　{total}</text>'
                   f'<text x="{cx}" y="56" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[元の型]</text>'
                   f'<text x="{cx}" y="72" text-anchor="middle" font-size="11" fill="currentColor">{desc}</text>')
        for j, (t, c) in enumerate(rows):
            y = 120 + 44 * j
            out.append(f'<rect x="{x + 10}" y="{y}" width="{max(3, round(c * 4.4))}" height="22" rx="3" fill="currentColor" fill-opacity=".12" stroke="currentColor" stroke-width="1"/>'
                       f'<text x="{x + 10}" y="{y - 4}" text-anchor="start" font-size="11" fill="currentColor">{t}　{c}</text>')
        out.append(f'<path d="M{cx},86 L{cx},104" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahD)"/>')
    out.append('<text x="480" y="500" text-anchor="middle" font-size="11" fill="currentColor">棒の長さはページの数。元の型の下に、このサイト向けに特殊化した pd の型を並べた。その他は、どの足した型にも当たらない残り</text>'
               f'<text x="480" y="516" text-anchor="middle" font-size="10" fill="currentColor" opacity=".75">数は各ページの head の印から数えた、pd・cs・as・ks・blog の日本語の公開ページ {len(ps)} 枚</text></svg>')
    return "".join(out)


def expand(body_md):
    """印を表に置き換える。印が無ければそのまま返す。"""
    if COUNT not in body_md and TABLE not in body_md and FIGURE not in body_md:
        return body_md, []
    ps = pages()
    body_md = body_md.replace(COUNT, count_table(ps)).replace(TABLE, all_table(ps)).replace(FIGURE, figure(ps))
    return body_md, []
