#!/usr/bin/env python3
"""試み 8：プロジェクトの環境と、人が出せるもの（Claude の下書き・2026-12-26）。

    python3 -I pd/knowledge/research/class-model/state_resource.py [run 数]

試み 5〜7 の人を五人集め、仕事の中に置く。プロジェクトの側の手は、環境の条件だけを変える。
人を判定する道具でも、打ち手の効き目を見積もる道具でもない。仕事の量・割合・境の値は、置いただけの値。"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import state_becoming as sb  # noqa: E402
import state_pattern as sp  # noqa: E402
import state_slow as ss  # noqa: E402

sp.SOURCES.update({
    "人と環境の両方を見る": ("method-design", "環境と人の両方から見立て"),
    "人は持ち物でない": ("management-drivers", "その人が離れれば資源も離れる"),
    "後に回した分は、余裕の無いときに表に出る": ("shape-of-debt", "余裕の無い場面で表に出ます"),
    "責められると、言い出せない": ("psychological-safety", "無能に見え"),
    "仲間の気持ちが移る": ("emotional-contagion", "自然に別の人へ移ること"),
    "支えになる環境や関係": ("holding", "支えになる環境や関係が要り"),
})

# 状態ごとに、今出せるもの。点数でなく、何ができるかの集まりで持つ。本文の「続くとどうなるか」から当てた
出せるもの = {
    0: set(),                              # 手を打てない
    1: set(),                              # 先送りが重なる
    2: {"必要なこと"},                       # 必要なことはできるが、引きずる
    3: {"必要なこと", "支え合い"},             # 「支え合い」は本文に無い。Claude の当て方
    4: {"必要なこと", "支え合い"},
}
置き = {"一季に来る仕事": 78, "山の仕事": 150, "圧の刻み": 60, "離れる": 0.15}


class プロジェクト:
    """状態を直に変える操作を持たない。持つのは、仕事の量と、場の条件。"""

    def __init__(self, くじ, 人数=5):
        self.くじ, self.残り, self.離れた = くじ, 0.0, 0
        self.班 = [self.迎える() for _ in range(人数)]

    def 迎える(self):
        p = sb.人(sp.並び[2], ss.穴, ss.減るもの, {0: 1})
        p.続けて守り = 0
        return p

    def 環境を作る(self, 手):
        """環境は外から与えられず、残った仕事と、仲間の今と、手から、毎季できてくる。"""
        圧 = {"締め切り"} | {f"溜まった仕事{i}" for i in range(min(int(self.残り // 置き["圧の刻み"]), 4))}
        支え = set()
        if ("休みを守る" in 手) or (len(圧) <= 2 and "急がせる" not in 手):
            支え.add("休息")
        支える人 = sum("支え合い" in 出せるもの[p.状態.順] for p in self.班)
        if "話を聞く場" in 手 or 支える人 * 2 > len(self.班):
            支え.add("共感")
        if "急がせる" in 手:
            圧.add("急がされること")
        触れる = ss.穴 if len(圧) >= 3 and "責めない" not in 手 else ""
        return sp.環境(圧, 支え, 触れる)

    def 一季(self, 来る仕事, 手):
        e = self.環境を作る(手)
        self.残り += 来る仕事 * (0.6 if "仕事を減らす" in 手 else 1)
        力 = 1.3 if "急がせる" in 手 else 0.85 if "休みを守る" in 手 else 1
        できた = 0
        for p in self.班:
            重い, いた所 = len(e.圧) > len(p.耐性), []
            for _ in range(ss.季節):
                p.状態 = sp.並び[self.くじ.choice([p.状態.順] + [t for _, _, t in ss.移りやすさ(p, e)])]
                いた所.append(p.状態.順)
                できた += 力 * ("必要なこと" in 出せるもの[p.状態.順])
            ss.季節が過ぎる(p, e, いた所, self.くじ)
            sb.形が動く(p, e, 重い, self.くじ)
            p.耐性 -= p.戻らない
            p.続けて守り = p.続けて守り + 1 if sum(いた所) / len(いた所) < 1.5 else 0
        離れる人 = [p for p in self.班 if p.続けて守り >= 3 and self.くじ.random() < 置き["離れる"]]
        self.離れた += len(離れる人)
        self.班 = [p for p in self.班 if p not in 離れる人]
        できた = min(できた, self.残り)
        self.残り -= できた
        return できた


手の並び = {
    "何もしない": set(),
    "急がせる": {"急がせる"},
    "一季だけ急がせる": {"急がせる", "一季だけ"},
    "人を足す": {"人を足す"},
    "仕事を減らす": {"仕事を減らす"},
    "休みを守り、責めず、話を聞く場を置く": {"休みを守る", "責めない", "話を聞く場"},
    "仕事を減らし、休み・責めない・聞く場も置く": {"仕事を減らす", "休みを守る", "責めない", "話を聞く場"},
}


def 通す(手, seed):
    """3・4 季めに仕事の山が来る。手は 5〜8 季め（「一季だけ」は 5 季め）に打ち、あとは元の条件に戻して 16 季まで見る。"""
    くじ = random.Random(seed)
    pj, でき = プロジェクト(くじ), []
    for t in range(1, 17):
        今 = 手 if 5 <= t <= (5 if "一季だけ" in 手 else 8) else set()
        if t == 5 and "人を足す" in 手:
            pj.班 += [pj.迎える() for _ in range(2)]
        でき.append(pj.一季(置き["山の仕事"] if t in (3, 4) else 置き["一季に来る仕事"], 今))
    n = max(len(pj.班), 1)
    return {"打った季のでき": でき[4], "終わりのでき": sum(でき[-3:]) / 3, "残った仕事": pj.残り, "離れた人": pj.離れた,
            "一人の固着": sum(sum(p.残し.values()) for p in pj.班) / n, "組み替わり": sum(p.回 > 0 for p in pj.班) / n}


def 動かす(回=100):
    out = {}
    for name, 手 in 手の並び.items():
        rs = [通す(手, s) for s in range(回)]
        out[name] = {k: sum(r[k] for r in rs) / 回 for k in rs[0]}
    return out


def main():
    bad = sp.照らす()
    if bad:
        raise SystemExit("\n".join(bad))
    回 = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    print(f"どれも {回} 回の平均で、数の大きさに意味は無い")
    for name, r in 動かす(回).items():
        print(f"\n{name}\n  " + "・".join(f"{k} {v:.1f}" for k, v in r.items()))


if __name__ == "__main__":
    main()
