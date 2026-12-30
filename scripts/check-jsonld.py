#!/usr/bin/env python3
"""pd の公開の HTML の JSON-LD を確かめる（決まりは docs/seo-pages.md の JSON-LD の行）。

- JSON として読めるか。
- ページの主の型があり、決まりの型（MAIN）の一つか。ナレッジタイプの印が outside のページは見ない。
- 頭の型（@graph の各項と、ブロックの頭）は決まりの一覧（ALLOWED）の中か。about などの入れ子の型は見ない。
- 概念ページの台帳（concept-pages.json）の type が concept のページは、mainEntity に DefinedTerm を持つか。

型はナレッジタイプの印（pd-knowledge-type）からは決めない。ナレッジタイプと検索の型は別の物差し（2026-12-16）。
"""
import glob
import json
import os
import subprocess
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git_known(root, *specs):
    """git が追うファイルと、まだ add していない新しいファイル（.gitignore で無視されたものは入れない）の絶対の道。"""
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *specs],
                       cwd=root, capture_output=True, check=True)
    return {os.path.normpath(os.path.join(root, f)) for f in r.stdout.decode("utf-8").split("\0") if f}
MAIN = {"Article", "ScholarlyArticle", "CollectionPage", "AboutPage"}
ALLOWED = MAIN | {"WebSite", "BreadcrumbList", "DefinedTerm", "DefinedTermSet",
                  "ImageObject", "ItemList", "FAQPage", "Person", "Organization"}
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
ROLE = re.compile(r'<meta name="pd-knowledge-type" content="([^"]*)"')


def top_items(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and "@graph" in data:
        return data["@graph"]
    return [data]


def main():
    concept = {p["html"] for p in json.load(open(ROOT / "pd/knowledge/research/concept-pages/concept-pages.json", encoding="utf-8"))["pages"] if p.get("type") == "concept"}
    known = git_known(ROOT, "pd/*.html")
    files = sorted(glob.glob(str(ROOT / "pd/reader/*.html")) + glob.glob(str(ROOT / "pd/ai-collab/*.html")) + glob.glob(str(ROOT / "pd/joushiki/*.html")) + glob.glob(str(ROOT / "pd/translations/*.html")) + [str(ROOT / "pd/index.html")])
    files = [f for f in files if os.path.normpath(f) in known]
    errs = []
    for f in files:
        rel = str(Path(f).relative_to(ROOT))
        s = open(f, encoding="utf-8").read()
        role = ROLE.search(s)
        if role and role.group(1) == "outside":
            continue
        blocks = LD.findall(s)
        if not blocks:
            errs.append(f"{rel}: JSON-LD が無い")
            continue
        mains, alltypes, defined = [], [], False
        for b in blocks:
            try:
                data = json.loads(b)
            except json.JSONDecodeError as e:
                errs.append(f"{rel}: JSON-LD が読めない（{e}）")
                continue
            for it in top_items(data):
                if not isinstance(it, dict):
                    continue
                t = it.get("@type")
                for x in (t if isinstance(t, list) else [t]):
                    alltypes.append(x)
                    if x in MAIN:
                        mains.append(x)
                me = it.get("mainEntity")
                if isinstance(me, dict) and me.get("@type") == "DefinedTerm":
                    defined = True
        bad = sorted(set(alltypes) - ALLOWED)
        if bad:
            errs.append(f"{rel}: 決まりに無い型 {', '.join(bad)}")
        if not mains:
            errs.append(f"{rel}: 主の型（{'・'.join(sorted(MAIN))}）が無い")
        if rel in concept and not defined:
            errs.append(f"{rel}: 概念ページなのに mainEntity に DefinedTerm が無い")
    for e in errs:
        print("  " + e)
    if errs:
        print(f"ERROR: JSON-LD の食い違い {len(errs)} 件（決まりは docs/seo-pages.md の JSON-LD の行）")
        return 1
    print(f"OK：{len(files)} ファイル")
    return 0


if __name__ == "__main__":
    sys.exit(main())
