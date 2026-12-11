#!/usr/bin/env python3
"""リンクのカード（reader-linkcard）の絵を、行き先のページの og:image に揃える。

カードの絵は、行き先の og:image を正本にする。カードの中に手で絵を書くと、
行き先の og を作り直したり、あとから og を付けたりしたときに、カードだけが古いまま残る
（2026-12-11・心の現状分析手法から感情の球へのカードに、付けたばかりの og が出なかった。
ほかにも、og のあるページへのカードに昔の HOME の画面が残っていた）。

- fill(page, out_path)：build-reader-lp.py が書き出す前に呼ぶ。行き先に og:image があれば、
  カードの絵をそれに替える（絵が無ければ足す）。行き先に og:image が無ければ触らない。
- python3 -I pd/scripts/linkcard_thumbs.py --check：pd/ の公開ページの全カードを見て、
  行き先の og:image と絵が違うカードを挙げ、一つでもあれば 1 で終わる（check.sh が呼ぶ）。
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
SITE = "https://uminomae.github.io/project-design-theory/"

CARD = re.compile(r'(<a class="reader-linkcard[^"]*" href=")([^"]+)(">)(.*?)(</a>)', re.S)
THUMB = re.compile(r'<img class="reader-linkcard__thumb"[^>]*>\n?')
OG = re.compile(r'<meta property="og:image" content="([^"]+)"')
OG_W = re.compile(r'<meta property="og:image:width" content="(\d+)"')
OG_H = re.compile(r'<meta property="og:image:height" content="(\d+)"')


def _target(out_path: Path, href: str) -> Path | None:
    if re.match(r"^[a-z]+:", href) or href.startswith("//"):
        return None
    path = href.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return None
    t = (out_path.parent / path).resolve()
    if t.is_dir():
        t = t / "index.html"
    return t if t.suffix == ".html" and t.exists() else None


def _og(target: Path):
    text = target.read_text(encoding="utf-8")
    m = OG.search(text)
    if not m or not m.group(1).startswith(SITE):
        return None
    img = PD / m.group(1)[len(SITE):]
    if not img.exists():
        return None
    w = OG_W.search(text)
    h = OG_H.search(text)
    return img, (w.group(1) if w else "1200"), (h.group(1) if h else "630")


def _tag(out_path: Path, og) -> str:
    img, w, h = og
    src = os.path.relpath(img, out_path.parent).replace(os.sep, "/")
    return f'<img class="reader-linkcard__thumb" src="{src}" alt="" width="{w}" height="{h}" loading="lazy">\n'


def fill(page: str, out_path: Path) -> str:
    out_path = Path(out_path).resolve()

    def repl(m: re.Match) -> str:
        target = _target(out_path, m.group(2))
        og = _og(target) if target else None
        if not og:
            return m.group(0)
        body = THUMB.sub("", m.group(4), count=1)
        body = body.lstrip("\n")
        return m.group(1) + m.group(2) + m.group(3) + "\n" + _tag(out_path, og) + body + m.group(5)

    return CARD.sub(repl, page)


def check() -> int:
    pages = sorted(PD.glob("reader/*.html")) + [PD / "index.html"] + sorted(PD.glob("content/**/*.html"))
    bad = []
    for p in pages:
        text = p.read_text(encoding="utf-8")
        for m in CARD.finditer(text):
            target = _target(p.resolve(), m.group(2))
            og = _og(target) if target else None
            if not og:
                continue
            th = re.search(r'reader-linkcard__thumb" src="([^"]+)"', m.group(4))
            want = os.path.relpath(og[0], p.parent).replace(os.sep, "/")
            if not th or th.group(1) != want:
                bad.append(f"{p.relative_to(PD)} → {m.group(2)}：絵 {th.group(1) if th else '無し'}／行き先の og {want}")
    for b in bad:
        print("   " + b)
    if bad:
        print("   カードの絵は行き先の og:image に揃える。読み物は build-reader-lp.py を回せば揃う。手で書いたページは直す")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    sys.exit("使い方: python3 -I pd/scripts/linkcard_thumbs.py --check")
