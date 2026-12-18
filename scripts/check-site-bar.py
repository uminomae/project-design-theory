#!/usr/bin/env python3
"""頭の部品（右上の 探す・Claude に質問する・☰・JA/EN）が、置くと決めたページに全部あるかを見る（2026-12-18）。

決まりは pd/docs/DESIGN-RULES.md §17a「頭の部品」。
- pd の読み物・訳（pd/reader/*.html。転送だけのページは除く）：src/reader-menu.js か src/site-bar.js を読む。
- HOME（pd/index.html）：.site-bar を持つ。
- pd の CSS を読まないページ（cs・as・ks のトップ・cs と ks の読み物・原典の台帳・ks の devlog・404）：src/site-bar.js を読み、
  その path が pd/src/site-bar.js に当たる（cs・as・ks は公開のときサイトの根の下に並ぶ）。
- cs・as・ks のトップには、外した字の大きさの部品（#font-size-down）と、帯のリンクの列（.navbar-toggler）が残っていない。
- 右の目次を作るページ（<html data-page-toc>）は、選択子が本文に当たる（ここでは、選択子の class か id が本文にあるかだけを見る）。
新しいページを足したら、下の SITE_BAR_PAGES に足す。
"""
from __future__ import annotations

import posixpath
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PD = REPO / "pd"

SITE_BAR_PAGES = [
    "cs/index.html", "as/index.html", "ks/index.html",
    "cs/sources.html", "ks/connection-stability.html", "ks/signal-layers.html", "ks/devlog.html",
    "pd/404.html",
] + sorted(p.relative_to(REPO).as_posix() for p in (REPO / "cs/reader").glob("*.html"))
TOPS = ["cs/index.html", "as/index.html", "ks/index.html"]


def site_path(rel: str) -> str:
    """repo の中の path を、公開のサイトの根からの path にする（pd/ は根、cs/・as/・ks/ はその下）。"""
    return rel[3:] if rel.startswith("pd/") else rel


def main() -> int:
    bad: list[str] = []
    for path in sorted((PD / "reader").glob("*.html")):
        s = path.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s[:4000]:
            continue
        if not re.search(r'src="[^"]*src/(reader-menu|site-bar)\.js"', s):
            bad.append(f"{path.relative_to(REPO)}：reader-menu.js も site-bar.js も読まない")
    if not re.search(r'class="[^"]*\bsite-bar\b', (PD / "index.html").read_text(encoding="utf-8")):
        bad.append("pd/index.html：.site-bar が無い")
    for rel in SITE_BAR_PAGES:
        path = REPO / rel
        if not path.exists():
            bad.append(f"{rel}：ファイルが無い")
            continue
        s = path.read_text(encoding="utf-8")
        m = re.search(r'<script[^>]*\bsrc="([^"]*site-bar\.js)"', s)
        if not m:
            bad.append(f"{rel}：site-bar.js を読まない")
            continue
        src = m.group(1)
        # 根からの path（/project-design-theory/…）は、公開の URL の頭を外して見る（404 は深さが決まらないのでこの形）
        target = (src[len("/project-design-theory/"):] if src.startswith("/project-design-theory/")
                  else posixpath.normpath(posixpath.join(posixpath.dirname(site_path(rel)), src)))
        if target != "src/site-bar.js":
            bad.append(f"{rel}：site-bar.js の path が根の src/site-bar.js に当たらない（{m.group(1)} → {target}）")
        toc = re.search(r'<html[^>]*\bdata-page-toc="([^"]+)"', s)
        if toc:
            names = re.findall(r"[.#]([\w-]+)", toc.group(1))
            if not names or not all(re.search(rf'(?:class="[^"]*\b{re.escape(n)}\b|id="{re.escape(n)}")', s) for n in names):
                bad.append(f"{rel}：data-page-toc の選択子（{toc.group(1)}）が本文に当たらない")
    for rel in TOPS:
        s = (REPO / rel).read_text(encoding="utf-8")
        for needle, what in (('id="font-size-down"', "字の大きさの部品"), ("navbar-toggler", "帯のリンクの列の三本線")):
            if needle in s:
                bad.append(f"{rel}：外した{what}が残っている")
    if bad:
        print("頭の部品が足りない・古い部品が残っている：")
        for b in bad:
            print("  " + b)
        print("決まり：pd/docs/DESIGN-RULES.md §17a")
        return 1
    print(f"OK：頭の部品（pd の読み物と、ほかの {len(SITE_BAR_PAGES)} ページ）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
