#!/usr/bin/env python3
"""STATE-parts.md と STATE-needs.md の「`ページの名`「本文の文」」が、本当に本文にあるかを照らす。

    python3 -I pd/knowledge/research/class-model/check_state_parts.py"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PD = HERE.parents[2]


def plain(t):
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"<[^>]+>|\*\*|\s", "", t)


def find(slug):
    hits = [*PD.glob(f"knowledge/research/*/READER-{slug}.md"), *PD.glob(f"content/experiments/{slug}.html"),
            *PD.glob(f"knowledge/research/*/{slug}.md")]
    return hits[0] if hits else None


def missing(pairs):
    bad = []
    for slug, quote in pairs:
        f = find(slug)
        if not f or plain(quote) not in plain(f.read_text(encoding="utf-8")):
            bad.append(f"{slug}：{quote}" + ("" if f else "（ページが無い）"))
    return bad


def main():
    pairs = re.findall(r"`([\w-]+)`「([^」]+)」", "".join((HERE / n).read_text(encoding="utf-8") for n in ("STATE-parts.md", "STATE-needs.md")))
    bad = missing(pairs)
    print(f"照らした文 {len(pairs)}、見つからない {len(bad)}")
    if bad or not pairs:
        raise SystemExit("\n".join(bad) or "照らす文が一つも無い")


if __name__ == "__main__":
    main()
