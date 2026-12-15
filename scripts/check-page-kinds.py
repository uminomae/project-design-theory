#!/usr/bin/env python3
"""公開の HTML の種類の印を確かめる（pd/knowledge/research/site-about/CLASSIFY-html.md の §4）。

- 公開される HTML のすべてに、<meta name="pd-page-kind"> が一つあり、値が決まりの中にある。
- 元のあるページの <meta name="pd-page-relation"> は、一つまでで、値が決まりの中にある。
- 転送（redirect）は refresh を持ち、refresh を持つものは転送。
- 翻訳（translation）は lang が ja でないか hreflang を持つ。種類が原典の訳（source-translation）のページは translations/ にあり、translations/ のページは原典の訳。
- JSON-LD の、そのページを指す型が、種類と合う。

対象は .github/workflows/pages.yml が本体として写す HTML（index・404・reader・translations・redirects/reader・src・content）。
pages.yml が出さない開発用の見本（src/ の HTML）としまったページ（reader/archive/）は除く。
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd")
KINDS = {"map", "concept", "pjdhiro-method", "reading", "source-translation", "reference", "tool", "site", "redirect", "system"}
RELATIONS = {"translation", "derived"}
# 種類ごとに、そのページを指す JSON-LD の型として許すもの。None は JSON-LD を持たなくてよい
TYPES = {
    "map": {"CollectionPage"},
    "concept": {"Article"},
    "pjdhiro-method": {"Article"},
    "reading": {"Article", "ScholarlyArticle"},
    "source-translation": {"Article"},
    "reference": {"Article"},
    "tool": {"Article"},
    "site": {"Article", "AboutPage"},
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


def main():
    errs = []
    for f in files():
        s = open(f, encoding="utf-8").read()
        kinds = re.findall(r'<meta name="pd-page-kind" content="([^"]*)">', s)
        rels = re.findall(r'<meta name="pd-page-relation" content="([^"]*)">', s)
        if len(kinds) != 1 or kinds[0] not in KINDS:
            errs.append(f"{f}：pd-page-kind が一つでないか、値が決まりの外（{kinds}）")
            continue
        k = kinds[0]
        if len(rels) > 1 or (rels and rels[0] not in RELATIONS):
            errs.append(f"{f}：pd-page-relation が二つ以上か、値が決まりの外（{rels}）")
        refresh = 'http-equiv="refresh"' in s
        if refresh != (k == "redirect"):
            errs.append(f"{f}：refresh と種類 redirect が食い違う")
        rel = rels[0] if rels else ""
        if rel == "translation" and not (re.search(r'<html[^>]*lang="(?!ja)', s) or "hreflang" in s):
            errs.append(f"{f}：翻訳なのに、lang も hreflang も元と分からない")
        if (k == "source-translation") != f.startswith("translations/"):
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
        if k == "concept":
            me = node.get("mainEntity")
            if not (isinstance(me, dict) and me.get("@type") == "DefinedTerm"):
                errs.append(f"{f}：概念ページなのに、mainEntity の DefinedTerm が無い")
    if errs:
        print("\n".join(errs))
        print(f"ERROR: ページの種類の印の食い違い {len(errs)} 件（決まりは pd/knowledge/research/site-about/CLASSIFY-html.md の §4）")
        sys.exit(1)
    print(f"OK：{len(files())} ファイル")


if __name__ == "__main__":
    main()
