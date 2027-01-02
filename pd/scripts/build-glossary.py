#!/usr/bin/env python3
"""用語集のページの正本（knowledge/research/concept-pages/READER-glossary.md）を、概念ページから作る。

概念ページ（JSON-LD の mainEntity が DefinedTerm の日本語のページ）を、概念ページの台帳（concept-pages.json）の順に並べ、
語の名（JSON-LD の DefinedTerm）と、ページの「一旦の定義」の一文目までを置く。一旦の定義の無いページは「🚧 工事中」。
schema.org の DefinedTermSet の行き先に当たる（2026-12-16）。
生成物の reader/*.html から読むので、build-reader-lp.py が概念ページを作ったあとに回す（build-reader-lp.py の main が回す）。
--check：正本が今の概念ページと合っているかだけを見る（check.sh）。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "knowledge/research/concept-pages/concept-pages.json"
OUT = ROOT / "knowledge/research/concept-pages/READER-glossary.md"


def term_name(s: str) -> "str | None":
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        data = json.loads(block)
        for n in data.get("@graph", [data]) if isinstance(data, dict) else data:
            me = n.get("mainEntity")
            if isinstance(me, dict) and me.get("@type") == "DefinedTerm":
                return me["name"]
    return None


def definition(s: str, name: str, md: str = "") -> "str | None":
    """頭のリードの一旦の定義は一文目を引く。定義が章にあるページは、文を抜き出さず、その章へのリンクにする
    （章の中の定義の形はページごとに違い、機械で一文を選ぶと別の文を拾うため）。どちらも無ければ None。"""
    m = re.search(r'<span class="reader-lead__label">(?:pjdhiro の)?一旦の定義[^<]*</span>(.*?)</p>', s, re.S)
    if not m:
        c = re.search(r'<details class="sec" id="([^"]+)"[^>]*><summary><h2 class="sec-h2">([^<]*一旦[^<]*定義[^<]*)</h2>', s)
        mark = re.search(r"^## (.+)\n+<!--CP:definition-->", md, re.M)  # 題が違っても、定義の章の印があれば、その章
        if not c and mark:
            c = re.search(r'<details class="sec" id="([^"]+)"[^>]*><summary><h2 class="sec-h2">(' + re.escape(mark.group(1)) + r')</h2>', s)
        if c and re.sub(r"<[^>]+>|\s+", "", s[c.end():c.end() + 400]).startswith("🚧"):
            return None  # 章はあるが、定義はまだ置いていない
        if c:
            return f"一旦の定義は、章「[{c.group(2)}]({name}#{c.group(1)})」にあります。"
        return None
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip()
    # 一文目まで（。で切る。括弧の中の。では切らない）
    depth, out = 0, []
    for ch in text:
        out.append(ch)
        depth += ch in "（「『(" ; depth -= ch in "）」』)"
        if ch == "。" and depth <= 0:
            break
    return "".join(out) or None


def render() -> str:
    pages = json.loads(LEDGER.read_text(encoding="utf-8"))["pages"]
    rows = []
    for p in pages:
        if not p.get("html"):  # まだページの無い語
            continue
        html = ROOT.parent / p["html"]
        s = html.read_text(encoding="utf-8")
        # 概念ページ：JSON-LD の mainEntity が DefinedTerm
        if not term_name(s) or not re.search(r'<html[^>]*\blang="ja"', s):
            continue
        name = (term_name(s) or "").strip()
        if not name:
            sys.exit(f"ERROR: {p['html']} に DefinedTerm の名が無い")
        d = definition(s, html.name, (ROOT.parent / p["src"]).read_text(encoding="utf-8"))
        rows.append(f"- **[{name}]({html.name})**：" + (d if d else "🚧 一旦の定義は工事中"))
    n_def = sum("🚧" not in r for r in rows)
    head = f"""<!-- 生成物：pd/scripts/build-glossary.py が概念ページから作る。手で直さない -->

# 用語集 - 目次

<div class="reader-lead glow-card" id="gl-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、このサイトで「〇〇とは」と題して定義している語を集めて並べ、語ごとに一旦の定義を置いています。</p>
<p>骨格：語の並びから気になる語を引いて一旦の定義を読み、くわしい定義と語の来歴は、それぞれの語のページへ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">このページ</span>このサイトの概念ページで定義している語を、一つの並びにしたページです。語ごとに、概念ページの「一旦の定義」を置きます。定義がページの頭にある語は、その一文目を引きます。定義が章にある語は、その章へのリンクを置きます。くわしい定義と、その語がこれまでどう言われてきたかは、それぞれの概念ページにあります。</p>

いまは {len(rows)} 語のうち {n_def} 語に、一旦の定義があります。まだ無い語は「🚧 工事中」としています。

## 語と、一旦の定義

<!--OPEN-->

"""
    return head + "\n".join(rows) + "\n"


def main() -> None:
    text = render()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.exit("ERROR: 用語集の正本が概念ページと合わない。python3 pd/scripts/build-reader-lp.py で作り直す")
        print("OK：用語集")
        return
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        OUT.write_text(text, encoding="utf-8")
        print(f"OK: {OUT.relative_to(ROOT)} を書いた")


if __name__ == "__main__":
    main()
