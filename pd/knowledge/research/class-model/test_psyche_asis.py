#!/usr/bin/env python3
"""五つの操作がつながっているか、本文と言葉がそろっているか、二つの物語の場面が通るかを見る。

使い方：python3 pd/knowledge/research/class-model/test_psyche_asis.py
"""
import inspect
import json
import re
import unittest
from pathlib import Path

import psyche_asis as m
from psyche_asis import 心の現状分析手法, 心の動きを見る, 状況, 釣り合い, 仮の分け方, 読めない, 正本を読む人

RESEARCH = Path(__file__).resolve().parents[1]
事例 = json.loads(m.正本.read_text(encoding="utf-8"))["事例"]
全場面 = [(物語, 場面) for 物語, 話 in 事例.items() for 場面 in 話["場面"]]


def 本文(名):
    return (RESEARCH / 名 / f"READER-{名}.md").read_text(encoding="utf-8")


class 答えを決めた人(m.分析する人):
    """やり方ごとに、試験用の印を答える。どの出力がどこへ渡ったかを追うため"""

    def __init__(self, **上書き):
        self.答え = {
            "心の動きを静める": "基準",
            "いつもの自分との、ずれに気づく": "ずれ",
            "相手の場面に、身を置いて想像する": "景色",
            "自分のものか、相手のものかを分ける": 仮の分け方("a", "b", "c"),
            "照らし合わせる": [状況("恐れ", "囚われ")],
            "内と外の要因に分ける": ("耐性", "圧", "支え"),
            "釣り合いを見る": 釣り合い("強い", "超える"),
            "値を選ぶ": "耐性",
            "先を考える": ("先一", "先二"),
            **上書き,
        }
        self.記録 = []

    def 行う(self, やり方, *手がかり):
        名 = やり方.split(".", 1)[1]
        self.記録.append((名, 手がかり))
        return self.答え[名]


class 本文と照らす(unittest.TestCase):
    def test_渡すものと確かめる問いは_手順の表と同じ(self):
        表 = 本文("psyche-asis").split('id="pa-steps"', 1)[1].split("<details>", 1)[0]
        行 = re.findall(r"^\| \d　\[(.+?)\]\(.*?\) \| .*? \| (.+?) \| (.+?) \|$", 表, re.M)
        self.assertEqual(len(行), 5)
        for 名, 渡す, 問い in 行:
            説明 = inspect.getdoc(getattr(心の現状分析手法, 名))
            self.assertIn(f"次へ渡すもの：{渡す}", 説明)
            self.assertIn(f"確かめる問い：{問い}", 説明)

    def test_四つの手順の名は_続きのページと同じ(self):
        名 = re.findall(r"^### \d　(.+?) — ", 本文("psyche-asis-loop"), re.M)
        self.assertEqual(名, ["受け取る", "釣り合いを見る", "値を選ぶ", "先を考える"])
        for x in 名:
            self.assertTrue(callable(getattr(心の動きを見る, x)))

    def test_呼ぶやり方は_サイトに実際にある(self):
        ページ = {"止観": "shikan", "共感": "empathy", "自他境界": "self-other-boundary"}
        小さなやり方 = {i["name"] for i in json.loads(
            (RESEARCH / "pjdhiro-howto-lib/pjdhiro-howto-lib.json").read_text(encoding="utf-8"))["items"]}
        呼び出し = re.findall(r'\.行う\("(.+?)\.(.+?)"', inspect.getsource(m))
        self.assertEqual(len(呼び出し), 9)
        for クラス, 名 in 呼び出し:
            with self.subTest(クラス=クラス, 名=名):
                if クラス in ページ:
                    self.assertRegex(本文(ページ[クラス]), rf"<!--UML:op {re.escape(名)}( \||-->)")
                else:
                    自分の = {"心の現状分析手法": 心の現状分析手法, "心の動きを見る": 心の動きを見る}[クラス]
                    self.assertTrue(名 in 小さなやり方 or hasattr(自分の, 名))

    def test_峠の下の続きは_本文にある言葉(self):
        文 = 本文("psyche-asis-loop")
        for _, 先 in m.本文の続き.values():
            for x in 先:
                self.assertIn(x, 文)


class つながり(unittest.TestCase):
    def test_相手を見る道(self):
        人 = 答えを決めた人()
        一つ, = 心の現状分析手法(人).分析する("出来事", "見る側の心", 相手="相手")
        self.assertEqual(人.記録[:6], [
            ("心の動きを静める", ("見る側の心",)),
            ("いつもの自分との、ずれに気づく", ("基準",)),
            ("相手の場面に、身を置いて想像する", ("相手",)),
            ("自分のものか、相手のものかを分ける", ("ずれ", "景色")),
            ("照らし合わせる", ("出来事", 仮の分け方("a", "b", "c"))),
            ("内と外の要因に分ける", ("出来事", 状況("恐れ", "囚われ"))),
        ])
        # 五つの値が、五つとも、それぞれの操作から届いている
        self.assertEqual(list(vars(一つ.状態).items()), [(x, x) for x in ("恐れ", "囚われ", "耐性", "圧", "支え")])
        self.assertEqual((一つ.状態の名前, 一つ.変わりうる値, 一つ.移りうる先), ("守っている", "耐性", ("先一", "先二")))

    def test_自分を見る道は_溶け込むを飛ばし_ずれが次へ渡る(self):
        人 = 答えを決めた人()
        心の現状分析手法(人).分析する("出来事", "見る側の心")
        名 = [x for x, _ in 人.記録]
        self.assertNotIn("相手の場面に、身を置いて想像する", 名)
        self.assertNotIn("自分のものか、相手のものかを分ける", 名)
        self.assertEqual(dict(人.記録)["照らし合わせる"], ("出来事", "ずれ"))

    def test_候補が二つなら_見立ても二つ(self):
        人 = 答えを決めた人(照らし合わせる=[状況("一", "強い"), 状況("二", "ゆるい")])
        結果 = 心の現状分析手法(人).分析する("出来事")
        self.assertEqual([x.状態.恐れ for x in 結果], ["一", "二"])


class 人が入れる所(unittest.TestCase):
    def test_何も答えなければ_すべて読めないまま残る(self):
        class 答えない人(m.分析する人):
            def 行う(self, やり方, *手がかり):
                return None
        一つ, = 心の現状分析手法(答えない人()).分析する("出来事", 相手="相手")
        self.assertEqual(set(vars(一つ.状態).values()), {読めない})
        self.assertEqual((一つ.状態の名前, 一つ.変わりうる値, 一つ.移りうる先), (読めない, 読めない, ()))

    def test_片方だけ読めても_状態の名前は出さない(self):
        for 読み in (釣り合い("強い", 読めない), 釣り合い(読めない, "小さい")):
            一つ, = 心の現状分析手法(答えを決めた人(釣り合いを見る=読み)).分析する("出来事")
            self.assertEqual(一つ.状態の名前, 読めない)

    def test_本文にまだ名前の無い組は_名前を作らない(self):
        一つ, = 心の現状分析手法(答えを決めた人(釣り合いを見る=釣り合い("中くらい", "超える"))).分析する("出来事")
        self.assertEqual(一つ.状態の名前, m.名前が無い)

    def test_五つに無い値は_選べない(self):
        with self.assertRaises(ValueError):
            心の現状分析手法(答えを決めた人(値を選ぶ="やる気")).分析する("出来事")


class 物語を通す(unittest.TestCase):
    def test_正本の全場面が_値を変えずに通る(self):
        self.assertEqual({物語 for 物語, _ in 全場面}, {"メロス", "フリーレン"})
        for 物語, 場面 in 全場面:
            with self.subTest(物語=物語, 場面=場面):
                値 = 事例[物語]["場面"][場面]
                一つ, = 心の現状分析手法(正本を読む人(物語, 場面)).分析する(場面, 相手=物語)
                self.assertEqual(vars(一つ.状態), {k: v for k, v in 値.items() if k != "判定"})
                self.assertIn(一つ.状態の名前, ("いつも通り", "揺れている", "守っている", "抱えている"))

    def test_状態の名前は_ページの表と同じ(self):
        文 = 本文("project-pattern-state")
        for 物語, 場面 in 全場面:
            with self.subTest(物語=物語, 場面=場面):
                行 = re.search(rf"<tr><td>{re.escape(場面)}</td><td>(いつも通り|揺れている|守っている|抱えている)</td>", 文)
                self.assertIsNotNone(行, "ページの表に、この場面の行が無い")
                一つ, = 心の現状分析手法(正本を読む人(物語, 場面)).分析する(場面, 相手=物語)
                self.assertEqual(一つ.状態の名前, 行[1])


if __name__ == "__main__":
    unittest.main()
