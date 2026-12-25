#!/usr/bin/env python3
"""毎回読む芯（docs/rules/core.md）と CLAUDE.md が、字数の上限の中かを見る。

規約の見直し（docs/rules-rework/PLAN.md）の決めたこと 3：芯には量の上限を置き、超えたら足す前に削る。
上限は手順 4 で決めた（CLAUDE.md 4,000 字・2026-12-16）。
core.md は、要約のあとに芯を入れ直す hook（.claude/hooks/core-after-compact.sh）が全文を入れられる
9,500 字にそろえる（2026-12-22・#281）。hook の数を変えるときは、ここも変える。
字数は、ファイルの文字の数（空白・改行も数える。Python の len）。

使い方：python3 -I scripts/check-core-size.py   超えていれば 1 で終わる
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = [
    ("docs/rules/core.md", 9500),
    ("CLAUDE.md", 4000),
]


def main() -> int:
    bad = False
    for rel, limit in LIMITS:
        path = ROOT / rel
        if not path.is_file():
            print(f"   {rel} が無い")
            bad = True
            continue
        n = len(path.read_text(encoding="utf-8"))
        mark = "超えている。足す前に削る" if n > limit else "中"
        print(f"   {rel}：{n:,} 字（上限 {limit:,} 字）　{mark}")
        bad |= n > limit
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
