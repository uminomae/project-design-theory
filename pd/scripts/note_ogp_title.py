#!/usr/bin/env python3
"""手で描いた共有画像（AI 協働のノートと、同じ作りの読み物）の、題と副題だけを描き直す（2026-12-29）。

作りの決まりの正本は docs/rules/ai-collab.md §4-1。題は明朝の W6、副題は明朝の W3。図・図の中の字・脚は触らない。
もとの SVG が残っていない絵が多いので、今の PNG の題の帯（y 50〜215）を地の色で塗り、その上に字を描く。
題が変わったら、下の表を直して回す。新しいノートは、はじめから SVG を §4-1 の字で描く。

使い方：python3 -I pd/scripts/note_ogp_title.py <画像の名前…>（全部なら --all）
"""
import base64
import html
import subprocess
import sys
import tempfile
from pathlib import Path

DIR = Path(__file__).resolve().parents[1] / "assets/ogp"
# 画像の名前：（題の行, 副題）
WORDS = {
    "ai-10x-2027": (["AI 協働状況のテスト"], "Claude Code と一人の repo を、Gil の 2027 年の見立てに照らす"),
    "ai-42days-1": (["AI 協働 42 日の記録"], "「プロジェクトをデザインする方法」をデザインする"),
    "ai-42days-2": (["AI 協働 42 日の進め方"], "AI の弱点を使い、コアは自分で書く"),
    "ai-42days-3": (["AI 協働 42 日をデザインフローに照らす"], "論の主張を跡でテストし、ほかの視点で見直す"),
    "ai-cherny-12": (["AI 協働状況のテスト"], "一人の repo の作業を、Boris Cherny の 12 項目に照らす"),
    "ai-collab": (["AI協働の進め方"], "pjdhiro と Claude が、このサイトを書くやり方"),
    "ai-collab-en": (["How the Collaboration with AI Proceeds"], "How pjdhiro and Claude write this site"),
    "ai-comprehension-debt": (["AI と理解負債"], "どこで借りて、どこで返すかを、全体で見る"),
    "ai-kabeuchi": (["AI 壁打ちを調査に使う"], "群盲象を評す：一面ずつの論を重ねて、全体の形を見る"),
    "ai-kabeuchi-en": (["An AI Sounding Board for Research"], "The blind men and the elephant: layer one-sided theories to see the whole"),
    "ai-kabeuchi-self": (["AI 壁打ちで自己分析"], "AI の平凡な読みを、自分を読む見本にする"),
    "ai-kabeuchi-self-en": (["An AI Sounding Board for Self-Analysis"], "Use the AI’s ordinary reading as a sample"),
    "shelf-ai-collab": (["AI協働のやり方の目次"], "調べること・知ることに AI を使うノートの一覧"),
    "shelf-ai-collab-en": (["Ways of Collaborating with AI"], "A collection of notes on concrete practices"),
    "site-history": (["このサイトの歩み"], "一つにまとめてからの一か月"),
    "site-history-2": (["このサイトの歩み"], "12 月 7 日から"),
    "love-trajectory": (["私というアプリを、", "読めるようにした一年"], "AI と、自分のやり方を言葉にする"),
    "reading-directions": (["Claude から LLM への申し送り"], "最初に取りやすい読みを残したまま、別の面を足す"),
}


def draw(name: str) -> None:
    png = DIR / f"{name}.png"
    titles, sub = WORDS[name]
    paper = "#faf9f6" if name == "ai-comprehension-debt" else "#fbfaf7"
    first, sub_y = (130, 182) if len(titles) == 1 else (100, 209)

    def text(y: int, size: int, weight: int, color: str, s: str) -> str:
        return f'<text x="600" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{html.escape(s)}</text>'
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" font-family="Hiragino Mincho ProN" text-anchor="middle">'
           f'<image width="1200" height="630" href="data:image/png;base64,{base64.b64encode(png.read_bytes()).decode()}"/>'
           f'<rect y="50" width="1200" height="165" fill="{paper}"/>'
           + "".join(text(first + i * 60, 50, 600, "#1f2a44", s) for i, s in enumerate(titles)) + text(sub_y, 24, 300, "#5b6475", sub) + "</svg>")
    with tempfile.TemporaryDirectory() as tmp:
        src, out = Path(tmp) / "a.svg", Path(tmp) / "a.png"
        src.write_text(svg, encoding="utf-8")
        subprocess.run(["rsvg-convert", "--unlimited", "-w", "1200", "-h", "630", "-o", str(out), str(src)], check=True)
        png.write_bytes(out.read_bytes())
    print(f"共有画像の題：{name}")


if __name__ == "__main__":
    names = list(WORDS) if sys.argv[1:] == ["--all"] else sys.argv[1:]
    if not names or set(names) - set(WORDS):
        sys.exit(__doc__)
    for n in names:
        draw(n)
