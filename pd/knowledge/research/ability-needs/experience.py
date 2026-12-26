#!/usr/bin/env python3
"""経験の言葉どうしの線（experience.json）から、下に来るものを計算する（試し）。
    python3 -I pd/knowledge/research/ability-needs/experience.py
根拠の照合・段・輪の数え方は needs.py と同じ。順（前の段）は、入れる場合と入れない場合を分けて出す。"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import needs  # noqa: E402

E = json.loads((HERE / "experience.json").read_text(encoding="utf-8"))
W = E["言葉"]
needs.D = {"狭い組": sorted({c for w in W.values() for c in w["近いクラス"]}), "広い組に足す": [], "線": E["線"], "クラスの無い下": []}
KINDS = ("要る", "条件つき", "土台", "助け", "順")

if __name__ == "__main__":
    bad = needs.check() + [f"根拠の文が無い：{e['問い']}（どうやって）" for e in E["どうやって"] if e["根拠"] not in needs.plain(needs.MD[e["ページ"]].read_text(encoding="utf-8"))] + [f"言葉が無い：{x}" for e in E["線"] for x in (e["上"], e["下"]) if x not in W]
    if bad:
        raise SystemExit("\n".join(bad))
    how = {e["問い"]: e["答え"] for e in E["どうやって"]}
    print("## どうやって、と聞いて降りる")
    for x in sorted(set(how) - set(how.values())):
        chain = [x]
        while chain[-1] in how:
            chain.append(how[chain[-1]])
        print(" → ".join(chain))
    for e in E["どうやっての案"]:
        print(f"案（計算に入れない）：{e['問い']} → {'／'.join(e['すること'])} → {e['降りる先']}")
    print("本文に答えがまだ見つからない、すること・なること：", "・".join(x for x in W if W[x]["種類"] != "あること" and x not in how and x not in how.values()))
    for name, kinds in (("順を入れない", set(KINDS[:4])), ("順も入れる", set(KINDS))):
        rows, loops = needs.solve(set(W), kinds)
        print(f"\n## {name}\n言葉｜種類｜段｜直に上｜届く上")
        for r in rows:
            print("｜".join(map(str, (r[0], W[r[0]]["種類"], *r[1:4]))))
        print("線の無い言葉：", "・".join(sorted(set(W) - {r[0] for r in rows})) or "無い")
        print("輪：", "／".join(loops) or "無い")
        idx = [i for i, e in enumerate(E["線"]) if e["強さ"] in kinds]
        c = {r[0]: 0 for r in rows if r[3] >= 2}
        for i in idx:
            for r in needs.solve(set(W), kinds, i)[0]:
                if r[3] >= 2:
                    c[r[0]] = c.get(r[0], 0) + 1
        print(f"一本ずつ抜いて、上が二つ以上のまま残る回数（全部で {len(idx)}）：", c)
