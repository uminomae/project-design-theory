#!/usr/bin/env python3
"""公開の HTML の種類の印を確かめる（pd/knowledge/research/site-about/CLASSIFY-html.md の §4）。

- 公開される HTML のすべてに、<meta name="pd-page-kind"> が一つあり、値が決まりの中にある。
  種類は DITA 1.3 の型（map・concept・reference・topic）と、concept を特殊化した term（概念ページ）、DITA の外の redirect・system（2026-12-16・MATCH-dita.md）。
- 属性の <meta name="pd-page-relation">（元との関係）・pd-page-subject（主題）・pd-page-form（形）は、それぞれ一つまでで、値が決まりの中にある。
- 転送（redirect）は refresh を持ち、refresh を持つものは転送。
- 翻訳（translation）は lang が ja でないか hreflang を持つ。元との関係が原典の訳（source-translation）のページは translations/ にあり、translations/ のページは原典の訳。
- 道具（form tool）は種類 topic。やり方の紹介（subject pjdhiro-method）は種類 concept。
- JSON-LD の、そのページを指す型が、種類と合う。
- 役の印 <meta name="pd-facet-role">（ソフトウェアのたとえの種類）が一つあり、値が決まりの中にある
  （値の定義と判断の仕方は pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§5。2026-12-16）。
  pd・cs・as・ks の全部で止める。値を決めていないページ（ROLE_PENDING）だけは、知らせるだけ。

対象は .github/workflows/pages.yml が本体として写す HTML（index・404・reader・translations・redirects/reader・src・content）。
pages.yml が出さない開発用の見本（src/ の HTML）としまったページ（reader/archive/）は除く。
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd")
KINDS = {"map", "concept", "term", "reference", "topic", "redirect", "system"}
ATTRS = {
    "relation": {"translation", "derived", "source-translation"},
    "subject": {"pjdhiro-method", "this-site"},
    "form": {"tool"},
}
# 役の値（DESIGN-page-kinds.md §4。outside は種類の外：転送・404・しまったもの・開発用の見本）
ROLES = {"readme", "map", "proc", "std-lib", "own-lib", "ext-lib", "adapter", "test", "app", "log", "other", "outside"}
# 役の印を見る束（pd のほかに。pages.yml はディレクトリごと出す）
ROLE_WARN_ROOTS = ("cs", "as", "ks")
# 値を決めていないページ。決めたら外す（2026-12-16：意識の構造はしまい、転送ページと archive の写しを outside にした）
ROLE_PENDING = set()
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# 種類ごとに、そのページを指す JSON-LD の型として許すもの。None は JSON-LD を持たなくてよい
TYPES = {
    "map": {"CollectionPage"},
    "concept": {"Article", "ScholarlyArticle", "AboutPage"},
    "term": {"Article"},
    "reference": {"Article"},
    "topic": {"Article"},
    "redirect": None,
    "system": None,
}


def files():
    os.chdir(ROOT)
    out = ["index.html", "404.html"]
    for pat in ("reader/**/*.html", "translations/*.html", "redirects/reader/*.html", "src/**/*.html", "content/**/*.html"):
        out += sorted(glob.glob(pat, recursive=True))
    hidden = ("reader/archive/", "src/backgrounds/", "src/shaders/diag.html")
    return [f for f in out if not f.startswith(hidden)]


def page_type(s):
    """canonical の URL を指す JSON-LD の節の型。canonical が無ければ、最初の節の型。"""
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    nodes = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            return "JSON が読めない"
        for d in data if isinstance(data, list) else [data]:
            nodes += d.get("@graph", [d])
    if not nodes:
        return None
    if canon:
        for n in nodes:
            if n.get("url") == canon.group(1) and n.get("@type") not in ("WebSite",):
                return n
    return nodes[0]


def roles(s):
    return re.findall(r'<meta name="pd-facet-role" content="([^"]*)">', s)


def role_err(f, s):
    r = roles(s)
    if len(r) != 1 or r[0] not in ROLES:
        return f"{f}：pd-facet-role が一つでないか、値が決まりの外（{r}）"
    return None


def other_files():
    """cs・as・ks の公開の HTML（pages.yml はディレクトリごと出す）。雛形（scripts/）は除く。"""
    out = []
    for d in ROLE_WARN_ROOTS:
        for f in sorted(glob.glob(os.path.join(REPO, d, "**", "*.html"), recursive=True)):
            rel = os.path.relpath(f, REPO)
            if "/node_modules/" in rel or "/scripts/" in rel:
                continue
            out.append(rel)
    return out


def design_roles():
    """設計図書 §4 の表の「印の値」の列を読む。検査の ROLES と食い違えば止める。"""
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd", "knowledge", "research", "site-about", "DESIGN-page-kinds.md")
    vs = set()
    on = False
    for line in open(d, encoding="utf-8"):
        if line.startswith("| 種類 | 印の値 |"):
            on = True
            continue
        if on:
            if not line.startswith("|"):
                break
            m = re.match(r"\|[^|]*\| `([a-z-]+)` \|", line)
            if m:
                vs.add(m.group(1))
    return vs


def main():
    errs = []
    dv = design_roles()
    if dv != ROLES:
        errs.append(f"役の値の一覧が、設計図書 §4 の表と食い違う（設計図書だけ：{sorted(dv - ROLES)}・検査だけ：{sorted(ROLES - dv)}）")
    warns = []
    for f in other_files():
        e = role_err(f, open(os.path.join(REPO, f), encoding="utf-8").read())
        if e:
            (warns if f in ROLE_PENDING else errs).append(e)
    for f in files():
        s = open(f, encoding="utf-8").read()
        e = role_err(f, s)
        if e:
            errs.append(e)
        kinds = re.findall(r'<meta name="pd-page-kind" content="([^"]*)">', s)
        attrs = {a: re.findall(rf'<meta name="pd-page-{a}" content="([^"]*)">', s) for a in ATTRS}
        if len(kinds) != 1 or kinds[0] not in KINDS:
            errs.append(f"{f}：pd-page-kind が一つでないか、値が決まりの外（{kinds}）")
            continue
        k = kinds[0]
        for a, vs in attrs.items():
            if len(vs) > 1 or (vs and vs[0] not in ATTRS[a]):
                errs.append(f"{f}：pd-page-{a} が二つ以上か、値が決まりの外（{vs}）")
        one = {a: (vs[0] if vs else "") for a, vs in attrs.items()}
        if one["form"] == "tool" and k != "topic":
            errs.append(f"{f}：道具なのに、種類が topic でない")
        if one["subject"] == "pjdhiro-method" and k != "concept":
            errs.append(f"{f}：やり方の紹介なのに、種類が concept でない")
        if one["subject"] == "pjdhiro-method" and 'data-page-subject="pjdhiro-method"' not in s:
            errs.append(f"{f}：やり方の紹介なのに、<body> に data-page-subject が無い")
        refresh = 'http-equiv="refresh"' in s
        if refresh != (k == "redirect"):
            errs.append(f"{f}：refresh と種類 redirect が食い違う")
        rel = one["relation"]
        if rel == "translation" and not (re.search(r'<html[^>]*lang="(?!ja)', s) or "hreflang" in s):
            errs.append(f"{f}：翻訳なのに、lang も hreflang も元と分からない")
        if (rel == "source-translation") != f.startswith("translations/"):
            errs.append(f"{f}：種類の原典の訳と、translations/ の置き場が食い違う")
        want = TYPES[k]
        if want is None:
            continue
        node = page_type(s)
        # 検索に出さないページ（noindex）は、JSON-LD を持たなくてよい。持つなら型を見る
        if node is None and re.search(r'<meta name="robots" content="[^"]*noindex', s):
            continue
        if node is None or isinstance(node, str):
            errs.append(f"{f}：種類 {k} なのに、JSON-LD が無いか読めない")
            continue
        t = node.get("@type")
        if t not in want:
            errs.append(f"{f}：種類 {k} の JSON-LD の型は {sorted(want)} のどれか（今は {t}）")
        if k == "term":
            me = node.get("mainEntity")
            if not (isinstance(me, dict) and me.get("@type") == "DefinedTerm"):
                errs.append(f"{f}：概念ページなのに、mainEntity の DefinedTerm が無い")
    if warns:
        print(f"知らせ：値を決めていないページの役の印（pd-facet-role）が無い {len(warns)} 件（ROLE_PENDING。止めない）")
    if errs:
        print("\n".join(errs))
        print(f"ERROR: ページの種類の印の食い違い {len(errs)} 件（決まりは pd/knowledge/research/site-about/CLASSIFY-html.md の §4、役の印は DESIGN-page-kinds.md の §4・§5）")
        sys.exit(1)
    print(f"OK：{len(files())} ファイル")


if __name__ == "__main__":
    main()
