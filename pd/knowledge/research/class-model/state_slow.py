#!/usr/bin/env python3
"""試み 6：試み 5 に、遅く動く耐性と固着を足す（Claude の下書き・2026-12-26）。

    python3 -I pd/knowledge/research/class-model/state_slow.py

速い時計で状態が移り、遅い時計（20 回に一度。季節と呼ぶ）で耐性と固着が動く。
人を判定する道具ではない。季節の長さ・くじの割合・一度に動く量は、置いただけの値。"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import state_pattern as sp  # noqa: E402

sp.SOURCES.update({
    "耐性が減る：回復が足りないまま続く": ("psyche-asis", "負荷のあとの回復が不完全なまま続くことが"),
    "耐性が育つ：止観": ("psyche-asis", "この力は止観で鍛えられ"),
    "固着が強いほど戻りやすい": ("developmental-stages", "途中に多く残してきたほど、負けやすくなる"),
    "固着が残る：次の一歩で挫かれる": ("debt-shapes", "そこに固着するか、戻ります"),
    "固着がゆるむ：指差しと、防衛が要らない状況": ("defense-mechanisms", "防衛を解くような状況にあることの 2 点が精神成長に大切"),
    "手放しても、所は残る": ("developmental-stages", "梯子の段として残り"),
})
減るもの = ["体力や体調", "負荷を外へ逃がす力", "回復の機会"]   # 休めば戻る
育つもの = ["止観", "自分と他人の境"]                          # 続けて育つ
季節 = 20


class 人(sp.人):
    """固着を、一つの番号でなく「所 → 残してきた強さ」で持つ。"""

    def __init__(self, 状態, 穴, 耐性, 固着, すること=()):
        super().__init__(状態=状態, 穴=穴, 耐性=set(耐性), すること=set(すること))
        self.残し = dict(固着)


def 移りやすさ(p, e):
    out = [x for x in sp.移りやすさ(p, e) if x[1] != "圧が耐性を超えた"]
    if len(e.圧) > len(p.耐性):
        戻る先 = [(所, 強さ) for 所, 強さ in p.残し.items() if 強さ and 所 < p.状態.順]
        for 所, 強さ in 戻る先:
            out += [("守る側", "圧が耐性を超え、固着の所へ", 所)] * 強さ
        if not 戻る先:
            out.append(("守る側", "圧が耐性を超えた", max(p.状態.順 - 1, 0)))
    return out


def 季節が過ぎる(p, e, いた所, くじ):
    # 耐性：圧が続いて休めないと一つ減り、休めると一つ戻る
    if e.圧 and "休息" not in e.支え:
        残り = [x for x in 減るもの if x in p.耐性]
        if 残り:
            p.耐性.discard(くじ.choice(残り))
    elif "休息" in e.支え or not e.圧:
        無い = [x for x in 減るもの if x not in p.耐性]
        if 無い:
            p.耐性.add(くじ.choice(無い))
    if "指さす" in p.すること and くじ.random() < 0.2:
        p.耐性.update([x for x in 育つもの if x not in p.耐性][:1])
    # 固着：守る側に長くいて共感が無いと残り、指差しと安全な状況がそろうとゆるみうる。どちらも、いつとは書けない
    よくいた所 = max(set(いた所), key=いた所.count)
    if よくいた所 <= 1 and "共感" not in e.支え and くじ.random() < 0.3:
        p.残し[よくいた所] = min(p.残し.get(よくいた所, 0) + 1, 3)
    そろう = "指さす" in p.すること and "共感" in e.支え
    if any(p.残し.values()) and くじ.random() < (0.3 if そろう else 0.03):
        所 = くじ.choice([k for k, v in p.残し.items() if v])
        p.残し[所] -= 1                          # 0 になっても、所そのものは残る


def 暮らす(p, 時期, くじ):
    """時期ごとに、（よくいた所の平均, 耐性の数, 固着の強さの合計）を返す。"""
    out = []
    for e, 回, すること in 時期:
        p.すること, 記 = set(すること), []
        for _ in range(回):
            いた所 = []
            for _ in range(季節):
                p.状態 = sp.並び[くじ.choice([p.状態.順] + [t for _, _, t in 移りやすさ(p, e)])]
                いた所.append(p.状態.順)
            季節が過ぎる(p, e, いた所, くじ)
            記 += いた所
        out.append((sum(記) / len(記), len(p.耐性), sum(p.残し.values())))
    return out


穴 = "値打ちが無いと見られる"
ふつう = sp.環境({"締め切り"}, {"休息"}, "")          # ふつうの暮らしには休みがある
重い = sp.環境({"締め切り", "人手不足", "評価", "長時間"}, set(), 穴)
重いが支え = sp.環境({"締め切り", "人手不足", "評価", "長時間"}, {"共感", "休息"}, 穴)
安全 = sp.環境({"締め切り"}, {"共感", "休息"}, "")
筋 = {
    "A 重い時期に支えが無く、あとは元の環境に戻すだけ": [(ふつう, 1, ()), (重い, 6, ()), (ふつう, 6, ())],
    "B 重い時期に、共感と休息がある": [(ふつう, 1, ()), (重いが支え, 6, ()), (ふつう, 6, ())],
    "C A のあと、共感と休息のある環境": [(ふつう, 1, ()), (重い, 6, ()), (安全, 6, ())],
    "D A のあと、共感と休息があり、指さしてもいる": [(ふつう, 1, ()), (重い, 6, ()), (安全, 6, ("指さす",))],
}


def main():
    bad = sp.照らす()
    if bad:
        raise SystemExit("\n".join(bad))
    print("居場所は 0＝否認〜4＝腹に落ちている。どれも 500 人の平均で、数の大きさに意味は無い")
    for name, 時期 in 筋.items():
        合 = [[0, 0, 0] for _ in 時期]
        for seed in range(500):
            p = 人(sp.並び[2], 穴, 減るもの, {0: 1})
            for i, r in enumerate(暮らす(p, 時期, random.Random(seed))):
                合[i] = [a + b for a, b in zip(合[i], r)]
        print(f"\n{name}")
        for 名, r in zip(("前", "重い時期", "あと"), 合):
            print(f"  {名}：居場所 {r[0] / 500:.1f}・耐性 {r[1] / 500:.1f}・固着 {r[2] / 500:.1f}")


def もう一度():
    """A と D のあと、同じ重い時期がもう一度来たとき。はじめの崩れ方と比べる。"""
    print("\n同じ重い時期が、もう一度来たとき（居場所の平均）")
    for name in ("A 重い時期に支えが無く、あとは元の環境に戻すだけ", "D A のあと、共感と休息があり、指さしてもいる"):
        二 = [0, 0]
        for seed in range(500):
            p = 人(sp.並び[2], 穴, 減るもの, {0: 1})
            r = 暮らす(p, 筋[name] + [(重い, 6, ())], random.Random(seed))
            二[0] += r[1][0]
            二[1] += r[3][0]
        print(f"  {name[0]}：一度め {二[0] / 500:.2f} → 二度め {二[1] / 500:.2f}")


if __name__ == "__main__":
    main()
    もう一度()
