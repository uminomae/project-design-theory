#!/usr/bin/env python3
"""定義の図の代替テキスト（concept-figures.json の alt）を、正本 md の UML の印から作る（2026-12-23）。

印を直しても alt は手書きなので古いまま残る。印から作れば、図に描いてある名と読みが
そのまま入る。人が文で書いた alt を勝手に置き換えないよう、名指ししたページだけを書く。

使い方：python3 -I pd/scripts/uml_alt.py ページの名…          作った alt を見せるだけ
        python3 -I pd/scripts/uml_alt.py --write ページの名…  concept-figures.json に書く（続けて build-reader-lp.py）
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uml_class_marks  # noqa: E402

PD = Path(__file__).resolve().parents[1]
FIGS = PD / "knowledge/research/concept-pages/concept-figures.json"
KANJI = "一二三四五六七八九十"


def count(n):
    return KANJI[n - 1] + "つ" if n < 10 else f"{n} 個"


def names(xs):
    return "".join(f"「{x}」" for x in xs)


def noted(rows):
    """名と、図に添えてある読み（性質の中身・つながりの読み・工事中など）"""
    return "、".join(f"「{r[0]}」" + (f"（{r[1]}）" if len(r) > 1 and r[1] else "") for r in rows)


def alt(m):
    out = [f"中央に「{m['class']}」のクラスがあります"]
    if m["general"]:
        out.append(f"一般の語{names(x[0] for x in m['general'])}の下位に立ちます")
    if m["individual"]:
        out.append(f"{names(x[0] for x in m['individual'])}の実例として描きます")
    if m["attr"]:
        out.append(f"性質は、{noted(m['attr'])}です")
    if m["op"]:
        out.append(f"操作（やり方）は、{names(m['op'])}です")
    for name, subs, strong in m["genset"]:
        out.append(f"下位の組「{name}」に、{names(subs)}が並びます" + (f"（「{strong}」を強めて描きます）" if strong else ""))
    if m["genset_none"]:
        out.append(f"言い方の組は該当無しで、注釈にわけを書いています（{m['genset_none']}）")
    if m["assoc"]:
        out.append(f"つながりの線が、{noted(m['assoc'])}へ伸びます")
    if m["sides"]:
        out.append(f"クラスの箱には「{m['sides'][0][0]}」、部分とつながりの箱を囲む枠には「{m['sides'][0][1]}」の題が付きます")
    if m["distinct"]:
        out.append(f"区別の線が、{noted(m['distinct'])}へ伸びます")
    if m["instance"]:
        out.append(f"実例は{names(x[0] for x in m['instance'])}です")
    done = [x for x in m["interfaces"] if not x[1]]  # 中身のある章だけに実現の線がある（設計書 §8.5・2026-12-23）
    wait = [x for x in m["interfaces"] if x[1]]
    if done:
        out.append(f"満たす約束の interface は、{noted(done)}です")
    if wait:
        out.append(f"{'と'.join(f'{n}（{s}）' for n, s in wait)}は、注釈に状態を書いています")
    if m["constraint"]:
        out.append(f"読み違えを止める{count(len(m['constraint']))}の制約の注があります：{names(m['constraint'])}")
    return "。".join(out) + "。"


def main(argv):
    write = "--write" in argv
    pages = [a for a in argv if a != "--write"]
    if not pages:
        print(__doc__)
        return 1
    s = FIGS.read_text(encoding="utf-8")
    for page in pages:
        src = list((PD / "knowledge").rglob(f"READER-{page}.md"))
        if len(src) != 1:
            print(f"NG：READER-{page}.md が {len(src)} 個")
            return 1
        new = alt(uml_class_marks.parse(src[0].read_text(encoding="utf-8")))
        print(f"{page}：{new}")
        pat = re.compile(r'("id": "' + re.escape(page) + r'-definition",(?:(?!"id": ").)*?"alt": )"(?:[^"\\]|\\.)*"', re.S)
        s, n = pat.subn(lambda x: x.group(1) + json.dumps(new, ensure_ascii=False), s)
        if n != 1:
            print(f"NG：concept-figures.json に {page}-definition の alt が {n} 個")
            return 1
    if write:
        json.loads(s)
        FIGS.write_text(s, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
