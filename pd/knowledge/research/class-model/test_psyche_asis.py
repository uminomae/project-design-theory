#!/usr/bin/env python3
"""公開ページの文章を仕様書として、コードが矛盾しないかを見る。

使い方：python3 pd/knowledge/research/class-model/test_psyche_asis.py

どの試験も、先にページの文を引き（文が変わったら落ちる）、次にコードがそのとおりかを見る。
値は、ページと正本にあるサンプル（メロスとフリーレンの場面）を使う。端の場合は、まだ見ない。
"""
import html
import inspect
import json
import re
import unittest

import psyche_asis as m
from psyche_asis import 心の現状分析手法, 心の動きを見る, 正本を読む人

事例 = json.loads(m.正本.read_text(encoding="utf-8"))["事例"]
サンプル = ("メロス", "峠の下で、投げ出す")
囚われ, 手立て, 信号 = "守りへの囚われの力動", "守る手立ての力動", "二つの信号の力動"


def ページ(名):
    return (m.PD / "reader" / f"{名}.html").read_text(encoding="utf-8")


def 文字だけ(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


手法, 続き = ページ("psyche-asis"), ページ("psyche-asis-loop")
手法の文, 続きの文 = 文字だけ(手法), 文字だけ(続き)


class 印を答える人(正本を読む人):
    """サンプルの値に、物語には無いはじめの二つの答えを、印として足した人。受け渡しを追うため"""

    def __init__(self):
        super().__init__(*サンプル)
        self.答え.update({
            "止観.心の動きを静める": "基準",
            "止観.いつもの自分との、ずれに気づく": "ずれ",
            "共感.相手の場面に、身を置いて想像する": "景色",
            "自他境界.自分のものか、相手のものかを分ける": ("一", "二", "三"),
        })

    def 受け取ったもの(self):
        return {やり方.split(".", 1)[1]: 手がかり for やり方, 手がかり, _ in self.記録}


class 手法のページと(unittest.TestCase):
    def 仕様(self, 文):
        self.assertIn(文, 手法の文, "ページの文が変わった。コードも見直す")

    def 通す(self, **引数):
        人 = 印を答える人()
        return 心の現状分析手法(人).分析する("出来事", "見る側の心", **引数), 人.受け取ったもの()

    def test_手順の表の_名と順と渡すものと問い(self):
        表 = 手法.split('id="pa-steps"', 1)[1].split("</table>", 1)[0]
        行 = [[文字だけ(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", y, re.S)] for y in re.findall(r"<tr>(.*?)</tr>", 表, re.S)]
        行 = [x for x in 行 if x]
        操作 = [名 for 名, f in vars(心の現状分析手法).items() if inspect.isfunction(f) and "次へ渡すもの" in (f.__doc__ or "")]
        self.assertEqual([x[0].split("　")[1] for x in 行], 操作)
        for (_, _, 渡す, 問い), 名 in zip(行, 操作):
            説明 = getattr(心の現状分析手法, 名).__doc__
            self.assertIn(f"次へ渡すもの：{渡す}", 説明)
            self.assertIn(f"確かめる問い：{問い}", 説明)

    def test_クラス図の_行う人と向ける先(self):
        self.assertTrue(inspect.isclass(m.分析する人))
        self.仕様("行う人：「分析する人」")
        for 図の操作, 名 in (("見る側の心を初期化する", "初期化する"), ("相手に溶け込む", "溶け込む"),
                             ("出来事を、性格と発達に照らし合わせる", "照らし合わせる"),
                             ("現象を内部要因と外部要因に分ける", "要因に分ける")):
            先 = re.search(rf"\d\. {re.escape(図の操作)}\((.+?)\)", 手法の文)[1]
            引数 = list(inspect.signature(getattr(心の現状分析手法, 名)).parameters)[1]
            self.assertTrue(先.endswith(引数), f"{名}：図は {先}、コードは {引数}")
        # 五つめの向ける先は「心の動き」。コードが受け取るのは、手順の表のとおり、4 で分けた要因
        self.仕様("5. 力動で見る(心の動き)")

    def test_相手を見るとき_湧いたものは仮の分け方として渡る(self):
        self.仕様("相手の心を見るときは、溶け込んで感じ、分けて見たものを、次の章の表と照らし合わせます。")
        _, 受 = self.通す(相手="相手")
        self.assertEqual(受["心の動きを静める"], ("見る側の心",))
        self.assertEqual(受["いつもの自分との、ずれに気づく"], ("基準",))
        self.assertEqual(受["相手の場面に、身を置いて想像する"], ("相手",))
        self.assertEqual(受["自分のものか、相手のものかを分ける"], ("ずれ", "景色"))
        self.assertEqual(受["照らし合わせる"], ("出来事", ("一", "二", "三")))

    def test_自分の心を見るとき_溶け込むを飛ばす(self):
        self.仕様("自分の心を見るときは、2 を飛ばします。")
        _, 受 = self.通す()
        self.assertNotIn("相手の場面に、身を置いて想像する", 受)
        self.assertNotIn("自分のものか、相手のものかを分ける", 受)
        self.assertIn("照らし合わせる", 受)

    def test_恐れと囚われの読みを_要因に分けるへ渡す(self):
        self.仕様("どの恐れが、どのくらいの囚われの強さで出ているか、として読めます。次の章は、その読みを内と外の要因に分けます。")
        _, 受 = self.通す(相手="相手")
        値 = 事例[サンプル[0]]["場面"][サンプル[1]]
        self.assertEqual(受["内と外の要因に分ける"][1:], (値["恐れ"], 値["囚われ"]))

    def test_力動で見るには_分けた要因が先に要る(self):
        self.仕様("4 が先に要る")
        self.仕様("前の章で分けた要因に力がかかったとき、心がどう動くかを見ます。")
        (出た,), _ = self.通す(相手="相手")
        値 = 事例[サンプル[0]]["場面"][サンプル[1]]
        状態 = 出た[囚われ][0]
        self.assertEqual((状態.耐性, 状態.圧, 状態.支え), (値["耐性"], 値["圧"], 値["支え"]))

    def test_三つの力動の_名と順(self):
        表 = [文字だけ(x) for x in re.findall(r'data-label="何の力動か"[^>]*>(.*?)</td>', 手法)]
        (出た,), _ = self.通す(相手="相手")
        self.assertEqual(list(出た), 表)
        self.仕様("三つは、同じ心の動きを違う因子で見たもので、切り離せるものではありません。")

    def test_守りへの囚われは_状態の移り変わりで見る(self):
        self.仕様("一つめの力動を、状態の移り変わりとして見るのは、pjdhiro の場合の一つの例です。")
        self.仕様("何が変わると、どの状態へ移りうるのかは、次のページで見ています。")
        self.assertIsInstance(self.通す(相手="相手")[0][0][囚われ][0], m.心の状態)

    def test_守る手立ては_三つの軸で見る(self):
        self.仕様("二つめは、守りたい穴を、どう守り、どこへ向けるかを見ます。因子は、「悪と弱」「防衛と制御」「自と他」の三つの軸です。")
        self.仕様("悪と弱は、守りたい穴です。それが守れないことを、恐れと見ます。")
        for (物語, 場面), 穴 in ((サンプル, "悪"), (("フリーレン", "ヒンメルの葬儀"), "弱")):
            出た, = 心の現状分析手法(正本を読む人(物語, 場面)).分析する(場面, 相手=物語)
            self.assertEqual(出た[手立て], (穴, m.読めない, m.読めない))
            self.assertIn(f"（{穴}）を、守れないこと", 出た[囚われ][0].恐れ)

    def test_二つの信号は_二つとも返す(self):
        self.仕様("生存の信号と、信頼の信号の、二つのスイッチの組み合わせで見ます。")
        self.仕様("同時に働き、取り違えられる")
        例 = "お金を追っていたつもり", "人との間での自分の位置を気にしていた"
        self.assertRegex(文字だけ(ページ("survival-trust-signals")), "が、.*".join(例))
        人 = 印を答える人()
        人.答え["心の現状分析手法.二つのスイッチで見る"] = 例
        出た, = 心の現状分析手法(人).分析する("出来事")
        self.assertEqual(出た[信号], 例)

    def test_近い状況は_一つに限らない(self):
        self.仕様("近い状況は、一つに限りません。")
        人 = 印を答える人()
        人.答え["心の現状分析手法.照らし合わせる"] = [("一", "強い"), ("二", "強い")]
        self.assertEqual([x[囚われ][0].恐れ for x in 心の現状分析手法(人).分析する("出来事")], ["一", "二"])

    def test_呼ぶやり方は_それぞれのページにある(self):
        ある所 = {"止観": "shikan", "共感": "empathy", "自他境界": "self-other-boundary", "心の現状分析手法": "psyche-asis", "心の動きを見る": "psyche-asis-loop"}
        呼び出し = re.findall(r'\.行う\("(.+?)\.(.+?)"', inspect.getsource(m))
        self.assertEqual(len(呼び出し), 11)
        for クラス, 名 in 呼び出し:
            self.assertIn(名, 文字だけ(ページ(ある所[クラス])), クラス)


class 続きのページと(unittest.TestCase):
    def 仕様(self, 文):
        self.assertIn(文, 続きの文, "ページの文が変わった。コードも見直す")

    def test_一つめの力動の続きとして_はじめの四つのあとに呼ばれる(self):
        self.仕様("手法の五つめの見方「力動で見る」の続きとして使います。")
        self.仕様("一つめの「守りへの囚われの力動」から、このページの手順は続きます。")
        人 = 印を答える人()
        心の現状分析手法(人).分析する("出来事", 相手="相手")
        self.assertEqual([x.split(".")[0] == "心の動きを見る" for x, _, _ in 人.記録], [False] * 6 + [True] * 3 + [False] * 2)

    def test_四つの手順の_名と順と渡すもの(self):
        self.仕様("操作：「1. 受け取る」「2. 釣り合いを見る」「3. 値を選ぶ」「4. 先を考える」")
        手順 = [x for x in vars(心の動きを見る) if not x.startswith("_") and x != "見る"]
        self.assertEqual(手順, ["受け取る", "釣り合いを見る", "値を選ぶ", "先を考える"])
        self.仕様("順に渡すもの：「五つの値」→「いまの状態」→「変わりうる値」→「移りうる先」")
        self.assertIn("順に渡すもの：五つの値 → いまの状態 → 変わりうる値 → 移りうる先", 心の動きを見る.__doc__)

    def test_五つの値は_表に書かれた見方から受け取る(self):
        表 = 続き.split('id="pal-core"', 1)[1].split("</table>", 1)[0]
        行 = [[文字だけ(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", y, re.S)] for y in re.findall(r"<tr>(.*?)</tr>", 表, re.S)]
        どこで = {x[0].split("（")[0]: x[2] for x in 行 if x}
        self.assertEqual(list(どこで), list(m.心の状態.__dataclass_fields__))
        self.仕様("残りの、守る手立て（防衛と制御、自と他）と、二つの信号は、五つの値には入れていません。")
        # 照らし合わせるが読むのは、恐れと囚われの二つ。要因に分けるは、それを受け取って、残りを足す
        受け取る = list(inspect.signature(心の現状分析手法.要因に分ける).parameters)[2:]
        self.assertEqual([x for x in どこで if "照らし合わせる" in どこで[x]], 受け取る)

    def test_メロスの峠の下は_ページの例のとおりに通る(self):
        self.仕様("いまの状態は「守っている」です。")
        self.仕様("眠りと水があれば、「耐性」は戻りそうです。")
        for 文 in m.本文の答え[サンプル]["心の動きを見る.先を考える"]:
            self.仕様(文)
        人 = 正本を読む人(*サンプル)
        出た, = 心の現状分析手法(人).分析する(サンプル[1], 相手=サンプル[0])
        _, 名前, 値, 先 = 出た[囚われ]
        self.assertEqual((名前, 値, len(先)), ("守っている", "耐性", 2))


class 物語のページと(unittest.TestCase):
    def test_二つの物語の_値と状態の名前が_ページの表と同じ(self):
        文 = ページ("state-loop-cases")
        行 = [tuple(文字だけ(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", y, re.S)) for y in re.findall(r"<tr>(.*?)</tr>", 文, re.S)]
        for 物語, 話 in 事例.items():
            for 場面 in 話["場面"]:
                with self.subTest(物語=物語, 場面=場面):
                    人 = 正本を読む人(物語, 場面)
                    出た, = 心の現状分析手法(人).分析する(場面, 相手=物語)
                    値, 名前 = 出た[囚われ][:2]
                    self.assertIn((場面, 名前, 値.囚われ, 値.耐性, 値.圧, 値.支え), 行)


if __name__ == "__main__":
    unittest.main()
