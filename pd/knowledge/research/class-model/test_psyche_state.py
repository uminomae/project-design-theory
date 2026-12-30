#!/usr/bin/env python3
"""心の状態のコメントが、定義の表とずれていないかを見る。

使い方：python3 pd/knowledge/research/class-model/test_psyche_state.py
"""
import re
import unittest
from dataclasses import fields
from pathlib import Path

from psyche_state import 心の状態

HERE = Path(__file__).resolve().parent
TABLE = HERE.parents[2] / "reader" / "psyche-asis-loop.html"  # 公開ページを、仕様書として読む


def defined():
    """定義の表から、プロパティの名と「何を見るか」を、並びのまま取り出す"""
    body = TABLE.read_text(encoding="utf-8").split('id="pal-core"', 1)[1].split("</table>", 1)[0]
    return dict(re.findall(r"<tr><td[^>]*><b>(.+?)</b>.*?</td><td[^>]*>(.+?)</td>", body))


def commented():
    """クラスのコメントから、「」の中の定義を取り出す"""
    src = (HERE / "psyche_state.py").read_text(encoding="utf-8")
    return dict(re.findall(r"^    (\S+): str\s+# 「(.+?)」", src, re.M))


class 定義と照らす(unittest.TestCase):
    def test_プロパティは定義の五つと同じ(self):
        self.assertEqual([f.name for f in fields(心の状態)], list(defined()))

    def test_コメントは定義の言葉と同じ(self):
        self.assertEqual(commented(), defined())


if __name__ == "__main__":
    unittest.main()
