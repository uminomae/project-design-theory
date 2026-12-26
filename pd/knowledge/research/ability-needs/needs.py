#!/usr/bin/env python3
"""能力の印と「要る」の線（needs.json）だけから、能力の上下を計算する（試し）。
    python3 -I pd/knowledge/research/ability-needs/needs.py
根拠の文が原稿に残っているか・クラスが実際にあるかを先に確かめ、無ければ止まる。
段：下に能力が無ければ 0、あれば、下の能力の段の最大に 1 を足す。
輪（互いに支え合う能力）は、ひとまとまりとして数える：段は同じにし、輪の中どうしは上にも下にも数えない。
土壌の候補：下に要るものがあり、上に能力が二つ以上（遡って届くものを含む）ある能力。"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "pd/scripts"))
import uml_model  # noqa: E402

D = json.loads((HERE / "needs.json").read_text(encoding="utf-8"))
M = uml_model.collect()
MD = {p["slug"]: ROOT / p["md"] for p in M["pages"] if p.get("md")}
plain = lambda s: re.sub(r"<!--.*?-->|<[^>]+>|\*\*", "", s, flags=re.S)


def check():
    bad = [f"クラスが無い：{x}" for x in D["狭い組"] + D["広い組に足す"] if x not in M["classes"]]
    for e in D["線"] + D["クラスの無い下"]:
        if e["ページ"] not in MD or e["根拠"] not in plain(MD[e["ページ"]].read_text(encoding="utf-8")):
            bad.append(f"根拠の文が無い：{e['上']}→{e['下']}（{e['ページ']}）")
    return bad


def reach(x, g):
    s, st = set(), [x]
    while st:
        for y in g.get(st.pop(), ()):
            if y not in s:
                s.add(y)
                st.append(y)
    return s


def solve(members, kinds, drop=None):
    down, up = {}, {}
    for i, e in enumerate(D["線"]):
        if i != drop and e["強さ"] in kinds and e["上"] in members and e["下"] in members:
            down.setdefault(e["上"], set()).add(e["下"])
            up.setdefault(e["下"], set()).add(e["上"])
    ring = lambda x: {x} | {y for y in reach(x, down) if x in reach(y, down)}
    below = lambda x: {z for y in ring(x) for z in down.get(y, ())} - ring(x)
    lv = lambda x: 1 + max(map(lv, below(x))) if below(x) else 0
    other = {e["上"] for e in D["クラスの無い下"] if e["強さ"] in kinds}
    rows = [(x, lv(x), len(up.get(x, set()) - ring(x)), len(reach(x, up) - ring(x)), bool(below(x) or ring(x) & other)) for x in set(down) | set(up)]
    loops = sorted({"・".join(sorted(ring(x))) for x in down if len(ring(x)) > 1})
    return sorted(rows, key=lambda r: (r[1], -r[3], r[0])), loops


if __name__ == "__main__":
    bad = check()
    if bad:
        raise SystemExit("\n".join(bad))
    narrow, wide = set(D["狭い組"]), set(D["狭い組"]) | set(D["広い組に足す"])
    sets = {"要るだけ": {"要る"}, "要る＋条件つき": {"要る", "条件つき"}, "＋土台": {"要る", "条件つき", "土台"}, "＋助け（全部）": {"要る", "条件つき", "土台", "助け"}}
    rows, loops = solve(wide, sets["＋助け（全部）"])
    print("能力｜段｜直に上｜届く上｜下に何かある")
    for r in rows:
        print("｜".join(map(str, r)))
    print("線の無い能力：", "・".join(sorted(wide - {r[0] for r in rows})))
    print("輪：", "／".join(loops) or "無い")
    tally, runs = {}, 0
    for who in (narrow, wide):
        for k in sets.values():
            runs += 1
            for r in solve(who, k)[0]:
                if r[3] >= 2:
                    tally.setdefault(r[0], [0, 0])[0] += 1
                    tally[r[0]][1] += r[4]
    print(f"\n{runs} 通りのうち、上に能力が二つ以上来た回数（うち、下にも何かある回数）")
    for x, (n, s) in sorted(tally.items(), key=lambda t: -t[1][0]):
        print(x, n, s)
    print("\n線を一本ずつ抜いたとき、上が二つ以上のまま残る回数（全部で", len(D["線"]), "）")
    c = {}
    for i in range(len(D["線"])):
        for r in solve(wide, sets["＋助け（全部）"], i)[0]:
            if r[3] >= 2:
                c[r[0]] = c.get(r[0], 0) + 1
    print(c)
