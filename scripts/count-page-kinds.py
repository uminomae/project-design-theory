#!/usr/bin/env python3
"""ナレッジタイプの印から、種類ごとのページの数を出す（DESIGN-page-kinds.md §0・§4。2026-12-17）。

層 2 の数と、層 1 × 層 2 の組の数を出す。数は設計書に書かず、この出力を正本にする。公開ページの原稿は、出力の日付と範囲を添えて写す。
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

ORDER = ["map", "proc", "std-lib", "own-lib", "ext-lib", "adapter", "test", "log", "other", "outside"]
PLACE_ORDER = ["readme", "docs", "src", "vendor", "bin", "outside"]


def value(path):
    with open(path, encoding="utf-8") as fh:
        s = fh.read()
    r = cpk.roles(s)
    return (r[0] if len(r) == 1 else "?"), cpk.place(s)


def main():
    pd = [os.path.join("pd", f) for f in cpk.files()]
    other = cpk.other_files()
    os.chdir(cpk.REPO)
    rows = []
    for f in pd + other:
        top = f.split("/")[0]
        lang = "en" if os.path.basename(f)[:-5].endswith("-en") else "ja"
        v, pl = value(f)
        rows.append((top, lang, v, f, pl))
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
    print()
    print("# 置き場（層 1）× ナレッジタイプ（層 2）の組（英語版・cs・as・ks も入れた計）")
    vs = [v for v in ORDER if any(r[2] == v for r in rows)]
    print("| 置き場 | " + " | ".join(vs) + " | 計 |")
    print("|---" * (len(vs) + 2) + "|")
    pc = Counter((r[4], r[2]) for r in rows)
    for pl in PLACE_ORDER:
        n = [pc[(pl, v)] for v in vs]
        print(f"| {pl} | " + " | ".join(str(x) if x else "" for x in n) + f" | {sum(n)} |")
    print("空きの升は、その組が出てこないもの。")
    print()
    print("# JSON の項目に持つ種類（2026-12-18。ページでなく、正本の JSON の一項目が種類を持つもの）")
    print("| JSON | 値 | 項目の数 |")
    print("|---|---|---|")
    for j, v, n in json_items():
        print(f"| {j} | {v} | {n} |")


def json_items():
    """pd/knowledge/research/*/*.json の、kind を持つ項目を数える（項目のアダプタなど。目次のページが畳んで並べる）"""
    import glob
    import json
    out = []
    for j in sorted(glob.glob(os.path.join(cpk.REPO, "pd/knowledge/research/*/*.json"))):
        try:
            d = json.load(open(j, encoding="utf-8"))
        except ValueError:
            continue
        c = Counter()
        for v in (d.values() if isinstance(d, dict) else []):
            if isinstance(v, list):
                c.update(x["kind"] for x in v if isinstance(x, dict) and x.get("kind") in ORDER)
        out += [(os.path.relpath(j, cpk.REPO), k, n) for k, n in sorted(c.items())]
    return out


if __name__ == "__main__":
    main()
