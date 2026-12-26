#!/usr/bin/env python3
"""試み 5：受容のグラデーションを、ステートパターンで書く（Claude の下書き・2026-12-26）。

    python3 -I pd/knowledge/research/class-model/state_pattern.py

動き方を眺めるためのモデルで、人を判定する道具ではない。いつ移るかは書かず、くじで残す。
くじの重みは「理由一つにつき一票、留まるに一票」と置いただけで、測った値ではない。"""
import random
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]

# 部品の出どころ（正本の md, そこにある文）。実行のたびに照らす
SOURCES = {
    "状態の並びと、続くとどうなるか": ("acceptance-names", "必要なことはできるが、引きずる"),
    "耐性に重なるもの": ("psyche-asis", "負荷を外へ逃がす力"),
    "守る側へ：圧が耐性を超える": ("psyche-asis", "圧が耐性を超えていれば"),
    "守る側へ：穴に触れる": ("psyche-asis", "その人が守っている穴を刺激する言葉は"),
    "戻る先：固着": ("developmental-stages", "途中の宿場に住みつきます"),
    "ゆるむ側へ：支え・共感・休息": ("defense-mechanisms", "共感によって不安と孤独を和らげること、食事と休息"),
    "ゆるむ側へ：感じる・指さす・経験・支え": ("acceptance-names", "感じること、湧いたものを指さすこと、重ねてきた経験、支えになる環境や関係の四つが要る"),
}


# ---- 状態（State）。同じ出来事への振る舞いが、ここで変わる ----
class 状態:
    順 = -1
    言葉 = ""       # 受容のページの「言葉の例」
    続くと = ""     # 受容のページの「続くとどうなるか」。プロジェクトから見ると、その人が今出せるもの

    def 受け取る(self):
        return self.言葉


class 否認(状態):
    順, 言葉, 続くと = 0, "落ちたはずがない。何かの間違いだ", "現実とのつながりが失われ、手を打てない"


class 現実逃避(状態):
    順, 言葉, 続くと = 1, "その話は、いい", "先送りが重なり、あとで大きくなる"


class 仕方なく認める(状態):
    順, 言葉, 続くと = 2, "仕方ない。でも納得できない", "必要なことはできるが、引きずる"


class 感情が動いている(状態):
    順, 言葉, 続くと = 3, "悔しい。でも、そうだったんだな", "感じることを通って、少しずつ落ちていく"


class 腹に落ちている(状態):
    順, 言葉, 続くと = 4, "それでいい", "言い聞かせなくても、そうなっている"


並び = [否認(), 現実逃避(), 仕方なく認める(), 感情が動いている(), 腹に落ちている()]


# ---- 持ち主（Context）と環境。どちらも条件を持つだけで、状態を直に変える操作を持たない ----
@dataclass
class 人:
    状態: 状態
    穴: str = ""                                  # 心が無意識に守ろうとする弱いところ
    固着: int = 0                                 # 大きな困難のときに戻りやすい所（並びの番号）
    耐性: set = field(default_factory=set)        # 一つの値でなく、重なったもの
    すること: set = field(default_factory=set)    # 感じる・指さす・経験を重ねる


@dataclass
class 環境:
    圧: set = field(default_factory=set)          # 外からの負荷
    支え: set = field(default_factory=set)        # 支えてくれる仲間・共感・休息
    触れる所: str = ""                            # 出来事や言葉が触れる所


# ---- 移る。人の中にも環境の中にも置かず、二つの関係に置く ----
def 移りやすさ(p, e):
    """（どちらへ, 理由, 行き先の番号）の並び。いつ移るかは返さない。"""
    i = p.状態.順
    # 見えている理由だけで動かすと、必ず落ちるか、まったく動かないかになる。見えない理由を、両向きに一つずつ残す
    out = [("守る側", "見えない理由", max(i - 1, 0)), ("ゆるむ側", "見えない理由", min(i + 1, len(並び) - 1))]
    if p.穴 and e.触れる所 == p.穴:
        out.append(("守る側", "穴に触れた", max(i - 1, 0)))
    if len(e.圧) > len(p.耐性):                   # 数で比べるのは、書くための単純化
        out.append(("守る側", "圧が耐性を超えた", min(i, p.固着)))
    for r in sorted(p.すること) + sorted(e.支え):
        out.append(("ゆるむ側", r, min(i + 1, len(並び) - 1)))
    return out


def 時が過ぎる(p, e, くじ):
    i = p.状態.順
    先 = くじ.choice([i] + [t for _, _, t in 移りやすさ(p, e)])
    p.状態 = 並び[先]
    return 先


def 照らす():
    bad = []
    for name, (slug, phrase) in SOURCES.items():
        md = next((ROOT / "pd/knowledge/research").glob(f"*/READER-{slug}.md"), None)
        text = re.sub(r"<!--.*?-->|<[^>]+>|\*\*", "", md.read_text(encoding="utf-8"), flags=re.S) if md else ""
        if phrase not in text:
            bad.append(f"出どころの文が無い：{name}（{slug}）")
    return bad


場面 = {
    "圧だけが高い": (dict(耐性={"体力や体調"}), 環境(圧={"締め切り", "人手不足"}, 触れる所="値打ちが無いと見られる")),
    "圧は同じで、支えと休息がある": (dict(耐性={"体力や体調"}), 環境({"締め切り", "人手不足"}, {"共感", "休息"}, "値打ちが無いと見られる")),
    "圧が下がっただけ": (dict(耐性={"体力や体調"}), 環境()),
    "圧が下がり、支えがあり、感じて指さしている": (dict(耐性={"体力や体調"}, すること={"感じる", "指さす"}), 環境(支え={"共感", "休息"})),
}


def main():
    bad = 照らす()
    if bad:
        raise SystemExit("\n".join(bad))
    print("同じ出来事「企画が落ちた」への、状態ごとの振る舞い")
    for s in 並び:
        print(f"  {type(s).__name__}：「{s.受け取る()}」／{s.続くと}")
    for name, (props, env) in 場面.items():
        終わり, 初めて = Counter(), []
        for seed in range(1000):
            くじ = random.Random(seed)
            p = 人(状態=並び[2], 穴="値打ちが無いと見られる", 固着=0, **props)
            t0 = None
            for t in range(1, 21):
                if 時が過ぎる(p, env, くじ) == 4 and t0 is None:
                    t0 = t
            終わり[type(p.状態).__name__] += 1
            if t0:
                初めて.append(t0)
        p = 人(状態=並び[2], 穴="値打ちが無いと見られる", **props)
        print(f"\n{name}\n  仕方なく認める所からの理由：" + ("・".join(f"{r}（{d}）" for d, r, _ in 移りやすさ(p, env)) or "無い"))
        print("  20 回あと、1000 人の居場所：" + "・".join(f"{type(s).__name__} {終わり[type(s).__name__]}" for s in 並び))
        print(f"  腹に落ちたことがある人 {len(初めて)}" + (f"。初めての回は {min(初めて)}〜{max(初めて)} とばらつく" if 初めて else ""))


if __name__ == "__main__":
    main()
