# -*- coding: utf-8 -*-
"""check-lang-toggle.py — 英語版のあるページに JA/EN があるかを見る（2026-12-19・DESIGN-RULES §17a）。

英語版があるかは、ページの head のメタデータ <link rel="alternate" hreflang="ja|en"> が持つ（正本）。
頭の部品（pd/src/site-bar.js）は、このメタデータから JA/EN を作る。ここでは次の三つを止める。

1. 英語版のファイル（X-en.html）があるのに、日英の対の両方に、相手を指す alternate が無い
2. 雛形に書いた JA/EN（.lang-toggle のリンク）の行き先が、alternate と食い違う
3. alternate を持つのに、JA/EN が出ない（静的な JA/EN も、頭の部品の JS も、ページの中で言語を替える印も無い）

使い方：python3 -I scripts/check-lang-toggle.py   （食い違いがあれば終了コード 1）
"""
import os
import re
import sys

ROOTS = ("pd", "cs", "as", "ks")
SKIP = ("/redirects", "/wiki", "/archive", "/scripts", "/.cache", "node_modules", "/knowledge", "/docs", "/tests", "/test")
ALT = re.compile(r'<link rel="alternate" hreflang="(ja|en)" href="([^"]+)"')
TOGGLE = re.compile(r'<div class="lang-toggle"[^>]*>(.*?)</div>', re.S)
HREF = re.compile(r'<a[^>]*href="([^"]+)"[^>]*hreflang="(ja|en)"|<a[^>]*hreflang="(ja|en)"[^>]*href="([^"]+)"')
LOADS_BAR = ("reader-menu.js", "site-bar.js")


def pages():
    for root in ROOTS:
        for d, _, fs in os.walk(root):
            if any(x in d + "/" for x in (s + "/" for s in SKIP)):
                continue
            for f in fs:
                if f.endswith(".html"):
                    p = os.path.join(d, f)
                    s = open(p, encoding="utf-8", errors="ignore").read()
                    if 'http-equiv="refresh"' in s:
                        continue
                    yield p, s


def name(href):
    return href.split("?")[0].split("#")[0].rstrip("/").split("/")[-1]


def main():
    errs = []
    got = dict(pages())
    for p, s in got.items():
        alts = dict(ALT.findall(s))
        d, f = os.path.split(p)
        # 1：英語版のファイルがあれば、対の両方に相手を指す alternate を置く
        if f.endswith("-en.html"):
            ja = os.path.join(d, f[: -len("-en.html")] + ".html")
            if ja in got:
                ja_alts = dict(ALT.findall(got[ja]))
                if name(ja_alts.get("en", "")) != f:
                    errs.append(f"{ja}: 英語版 {f} があるのに、head に hreflang=\"en\" の alternate が無いか、別の所を指す")
                if name(alts.get("ja", "")) != os.path.basename(ja):
                    errs.append(f"{p}: 日本語版 {os.path.basename(ja)} があるのに、head に hreflang=\"ja\" の alternate が無いか、別の所を指す")
        if not ("ja" in alts and "en" in alts):
            continue
        query = "?lang=" in alts["en"] or 'data-site-bar-lang="query"' in s
        m = TOGGLE.search(s)
        if m and not query:
            # 2：雛形に書いた JA/EN は、alternate と同じ所を指す
            for h1, l1, l2, h2 in HREF.findall(m.group(1)):
                href, code = (h1, l1) if h1 else (h2, l2)
                if name(href) != name(alts[code]):
                    errs.append(f"{p}: JA/EN の {code.upper()} が {href} を指し、alternate の {name(alts[code])} と食い違う")
        elif not m:
            # 3：JA/EN が出るか
            own = 'id="lang-toggle"' in s
            if not (any(x in s for x in LOADS_BAR) or own):
                errs.append(f"{p}: alternate で英語版があると言うのに、JA/EN が出ない（.lang-toggle も、頭の部品の JS も無い）")
            elif query and not ('data-site-bar-lang="query"' in s or own):
                errs.append(f"{p}: 英語版が ?lang=en なのに、<html data-site-bar-lang=\"query\"> が無い")
    for e in errs:
        print("  " + e)
    if errs:
        print(f"食い違い {len(errs)} 件")
        return 1
    print("英語版のあるページは、どれも head の alternate と JA/EN が合っている")
    return 0


if __name__ == "__main__":
    sys.exit(main())
