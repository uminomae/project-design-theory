#!/usr/bin/env python3
"""試み 7：試み 6 に、重い時期に形が組み替わることを足す（Claude の下書き・2026-12-26）。

    python3 -I pd/knowledge/research/class-model/state_becoming.py

重い時期は、減るだけの時期でなく、過去とは違うものになっていく時期でもある、と置いた。
変化に点数を付けない。成長と老いは、同じ変化を、加わったものから読むか、離れたものから読むかの違いとして書く。
人を判定する道具ではない。くじの割合と、形の持ちものの数は、置いただけの値。"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import state_pattern as sp  # noqa: E402
import state_slow as ss  # noqa: E402

sp.SOURCES.update({
    "過去とは違うものになる": ("love-driven-dev", "なぜ、過去とは違うものになろうとするのか"),
    "ほどける：重なりを手放して進む": ("developmental-stages", "次の段へ進むには、その重なりを手放す"),
    "悪く見える時期も要る": ("emotional-processing", "悪いとされるふるまいも、心の発達に必要なものだ"),
    "前の形のままでは進めない": ("comprehension-debt", "人生の午後を、午前の計画で生きることはできない"),
    "若さと老いは同じものの移り合い": ("life-drivers", "若さと老いは、内の同じものが移り合ったもの"),
})
割合 = {"重いときにほどける": 0.5, "ふだんほどける": 0.05, "組み上がる": 0.25, "体力が戻らなくなる": 0.02}
持ちもの = 6        # 形を作るものの数。中身は書けないので、名は番号だけ
サナギの境 = 3      # これだけほどけたら、前の形ではいられない


class 人(ss.人):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.形 = frozenset(f"前{i}" for i in range(持ちもの))
        self.ほどけた, self.回, self.戻らない = set(), 0, set()

    @property
    def サナギ(self):
        return len(self.ほどけた) >= サナギの境


def 形が動く(p, e, 重い, くじ):
    """「組み替わる」という操作は無い。ほどけることも、組み上がることも、くじの側にある。"""
    if p.サナギ:
        if くじ.random() < 割合["組み上がる"]:
            p.回 += 1
            p.形 = (p.形 - p.ほどけた) | {f"{p.回}回め{i}" for i in range(len(p.ほどけた))}
            p.ほどけた = set()
            if "共感" not in e.支え and くじ.random() < 0.5:    # 前の形を、包まずに切り離して進む
                所 = min(p.状態.順, 3)
                p.残し[所] = min(p.残し.get(所, 0) + 1, 3)
    elif くじ.random() < 割合["重いときにほどける" if 重い else "ふだんほどける"]:
        p.ほどけた.add(くじ.choice(sorted(p.形 - p.ほどけた)))
    if くじ.random() < 割合["体力が戻らなくなる"]:              # 年を取ること。形の動きとは別に進む
        p.戻らない.add("体力や体調")


def 変わったこと(前, 今):
    return {"離れたもの": 前 - 今, "加わったもの": 今 - 前}


def 言い方(変化):
    """同じ一つの変化への、二つの言い方。どちらかを選ばない。"""
    return {"成長": len(変化["加わったもの"]), "老い": len(変化["離れたもの"])}


def 暮らす(p, 時期, くじ):
    out, 初め = [], (p.形, frozenset(p.耐性))
    for e, 回, すること in 時期:
        p.すること, 記, 蛹 = set(すること), [], 0
        for _ in range(回):
            重い, いた所 = len(e.圧) > len(p.耐性), []
            for _ in range(ss.季節):
                p.状態 = sp.並び[くじ.choice([p.状態.順] + [t for _, _, t in ss.移りやすさ(p, e)])]
                いた所.append(p.状態.順)
            ss.季節が過ぎる(p, e, いた所, くじ)
            形が動く(p, e, 重い, くじ)
            p.耐性 -= p.戻らない
            記 += いた所
            蛹 += p.サナギ
        out.append((sum(記) / len(記), 蛹 / 回))
    変化 = 変わったこと(初め[0] | 初め[1], p.形 | frozenset(p.耐性))
    return out, 言い方(変化)


筋 = {
    "ふつうの暮らしだけ": ({0: 1}, [(ss.ふつう, 1, ()), (ss.ふつう, 6, ()), (ss.ふつう, 12, ())]),
    "重い時期。支えは無い": ({0: 1}, [(ss.ふつう, 1, ()), (ss.重い, 6, ()), (ss.ふつう, 12, ())]),
    "重い時期。あとから共感と休息、指さす": ({0: 1}, [(ss.ふつう, 1, ()), (ss.重い, 6, ()), (ss.安全, 12, ("指さす",))]),
    "固着の強い所から始まる回復の過程": ({0: 3, 1: 2}, [(ss.重い, 1, ()), (ss.重い, 6, ()), (ss.安全, 12, ("指さす",))]),
}


def 動かす(人数=400):
    結果 = {}
    for name, (固着, 時期) in 筋.items():
        合 = dict.fromkeys(["重い時期の居場所", "重い時期にサナギ", "あとの居場所", "組み替わった人", "今もサナギの人", "加わった", "離れた", "固着"], 0)
        for seed in range(人数):
            p = 人(sp.並び[2], ss.穴, ss.減るもの, 固着)
            r, 言 = 暮らす(p, 時期, random.Random(seed))
            for k, v in zip(合, (r[1][0], r[1][1], r[2][0], p.回 > 0, p.サナギ, 言["成長"], 言["老い"], sum(p.残し.values()))):
                合[k] += v / 人数
        結果[name] = 合
    return 結果


def main():
    bad = sp.照らす()
    if bad:
        raise SystemExit("\n".join(bad))
    print("どれも 400 人の平均で、数の大きさに意味は無い")
    for name, 合 in 動かす().items():
        print(f"\n{name}\n  " + "・".join(f"{k} {v:.2f}" for k, v in 合.items()))


if __name__ == "__main__":
    main()
