#!/usr/bin/env python3
"""ナレッジタイプの印から、種類ごとのページの数を出す（DESIGN-page-kinds.md §0・§4。2026-12-17）。

数は設計書に書かず、この出力を正本にする。公開ページの原稿は、出力の日付と範囲を添えて写す。
対象のファイルは scripts/check-page-kinds.py と同じ（git が追う公開の HTML）。

  python3 scripts/count-page-kinds.py            # pd（日本語・英語の別）と、cs・as・ks
  python3 scripts/count-page-kinds.py --list map # その値のページの一覧
"""
import datetime
import importlib.util
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("cpk", os.path.join(HERE, "check-page-kinds.py"))
cpk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cpk)

ORDER = ["readme", "map", "proc", "std-lib", "own-lib", "ext-lib", "adapter", "test", "app", "log", "other", "outside"]


def value(path):
    with open(path, encoding="utf-8") as fh:
        r = cpk.roles(fh.read())
    return r[0] if len(r) == 1 else "?"


def main():
    pd = [os.path.join("pd", f) for f in cpk.files()]
    other = cpk.other_files()
    os.chdir(cpk.REPO)
    rows = []
    for f in pd + other:
        top = f.split("/")[0]
        lang = "en" if os.path.basename(f)[:-5].endswith("-en") else "ja"
        rows.append((top, lang, value(f), f))
    if len(sys.argv) == 3 and sys.argv[1] == "--list":
        for r in sorted(x for x in rows if x[2] == sys.argv[2]):
            print(r[3])
        return
    print(f"# ナレッジタイプの数（{datetime.date.today().isoformat()}・git が追う公開の HTML）")
    print("| 値 | pd 日本語 | pd 英語 | cs・as・ks | 計 |")
    print("|---|---|---|---|---|")
    c = Counter((r[0] == "pd", r[1], r[2]) for r in rows)
    tot = Counter()
    for v in ORDER + sorted({r[2] for r in rows} - set(ORDER)):
        a, b = c[(True, "ja", v)], c[(True, "en", v)]
        d = c[(False, "ja", v)] + c[(False, "en", v)]
        tot.update({"a": a, "b": b, "d": d})
        print(f"| {v} | {a} | {b} | {d} | {a + b + d} |")
    print(f"| 計 | {tot['a']} | {tot['b']} | {tot['d']} | {sum(tot.values())} |")
    print("英語版は名前が -en のページ。種類の外（outside）は転送・404・しまったもの・開発用の見本。")


if __name__ == "__main__":
    main()
