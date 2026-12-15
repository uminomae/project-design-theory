#!/usr/bin/env python3
"""繰り返しの記録（docs/rules/records/）の表の行を、型ごとに数える。週のまとめで使う。

繰り返しの回数は、記録の表の行で数える（規約の見直しの手順 4 で決めた・2026-12-16）。
数えるのは corrections-repeats.md（型 A〜U）と corrections-k-repeats.md（K0〜K4）の表の行。
行の日は、二つ目の欄（繰り返した日）に出る日付のうち、いちばん新しいもの。

使い方：
  python3 -I scripts/count-repeats.py                       型ごとの行数と、いちばん新しい日
  python3 -I scripts/count-repeats.py --since 2026-12-09    その日から後に日がある行だけを数える
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    ROOT / "docs/rules/records/corrections-repeats.md",
    ROOT / "docs/rules/records/corrections-k-repeats.md",
]
DATE = re.compile(r"20\d\d-\d\d-\d\d")


def rows(path: Path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] in ("型", "節") or set(cells[0]) <= set("-: "):
            continue
        dates = DATE.findall(cells[1])
        yield cells[0], max(dates) if dates else ""


def main() -> int:
    since = ""
    if "--since" in sys.argv:
        since = sys.argv[sys.argv.index("--since") + 1]
    count: dict[str, int] = defaultdict(int)
    last: dict[str, str] = defaultdict(str)
    for f in FILES:
        if not f.is_file():
            print(f"   {f.relative_to(ROOT)} が無い")
            continue
        for kind, day in rows(f):
            if since and (not day or day < since):
                continue
            count[kind] += 1
            last[kind] = max(last[kind], day)
    head = f"繰り返しの記録の行（{since} から後）" if since else "繰り返しの記録の行"
    print(f"{head}：{sum(count.values())} 行")
    for kind in sorted(count, key=lambda k: (-count[k], k)):
        print(f"   {kind}\t{count[kind]} 行\t最後 {last[kind] or '日付なし'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
