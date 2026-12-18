"""DITA の型の表を、各ページの head の印から組む（2026-12-18）。build-reader-lp.py の build() が、pandoc の前に呼ぶ。

- 正本はページの head の印 <meta name="pd-dita-type">（主の型）と <meta name="pd-dita-note">（当たった根拠。従の型・内側の topic もこの文で持つ）。
  公開ページ site-dita の表は、ここで印から作り、手で書かない（DESIGN-page-kinds.md §6・§11）。
- <!--DITA-COUNT-->：型ごとの数の表。<!--DITA-TABLE-->：全ページの当てはめ（型ごとに畳む）。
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


def expand(body_md):
    """印を表に置き換える。印が無ければそのまま返す。"""
    if COUNT not in body_md and TABLE not in body_md:
        return body_md, []
    ps = pages()
    body_md = body_md.replace(COUNT, count_table(ps)).replace(TABLE, all_table(ps))
    return body_md, []
