"""UML の印のうち、性質（attr）を、ページの見た目に出す（試し・2026-12-28）。

決まりは設計書 DESIGN-page-kinds.md §8.5「プロパティの決め方」、部品は docs/DESIGN-RULES.md §16「プロパティの印」。
- 段落の下：印の並びのすぐ後に、丸囲みの札「プロパティ」を一つ置き、脇に名を書く（p.uml-props）。押すと、その段落の名と中身が小窓で開く。
- 接続の印（assoc の三つ目の欄）：段落の下（章題のすぐ下の印は、章の初めの段落の下）に札「接続」を置き、脇に、参照している所の名と相手を書く。小窓は開かない。決まりは §8.5「接続の印」。
- 章：印のある章の終わりに小窓の中身を置く。章題の隣の i は、章を畳むとき（build-reader-lp.py の fold_sections）に heading_mark が付ける。
印そのものは消さない（図を描くのに要る。消すのは concept_pages_markup.py）。印を足す・外すことはしない。
"""
import html
import re

import uml_refs

PAGES = {"boundary-objects"}  # 当てるページ。見た目が決まるまで、一枚ずつ足す

RUN = re.compile(r"(?:^<!--UML:.*?-->[ \t]*\n?)+", re.M)
MARK = re.compile(r"<!--UML:attr (.*?)-->")
JOINT = re.compile(r"<!--UML:assoc (.*?)-->")


def marks(text):
    """性質（attr）の（名, 中身）の並び。ほかのクラスへの線はプロパティでないので入れない"""
    out = []
    for body in MARK.findall(text):
        name, _, rest = (html.escape(x.strip(), quote=False) for x in body.partition("|"))
        out.append((name, rest.split("|")[0].strip()))
    return out


def window(pid, title, found):
    """小窓の中身（読むのは reader-peek.js の data-peek）"""
    items = "\n".join(f"- {n}" + (f"：{v}" if v else "") for n, v in found)
    return f'<details id="{pid}" data-peek hidden><summary>{title}</summary>\n\n{items}\n\n</details>'


def badge(pid, title):
    """印（丸囲みの札「プロパティ」）。札の字は CSS で描き、目次・検索・抜き書きの本文に混ざらないようにする"""
    return f'<a class="uml-prop" href="#{pid}" aria-label="{title}を開く"></a>'


def joints(text, me):
    """接続の印（関連の三つ目の欄）の（参照している所, もう一方のクラス）の並び。自分のクラスの名は書かない"""
    out = []
    for body in JOINT.findall(text):
        parts = [html.escape(x.strip(), quote=False) for x in body.split("|")]
        if len(parts) > 2:
            if parts[2].startswith(uml_refs.ADAPTER):
                name = html.escape(uml_refs.adapter_name(parts[2].removeprefix(uml_refs.ADAPTER).strip()), quote=False)
                out.append((f"アダプタ「{name}」", parts[0]))
                continue
            mine = parts[2].startswith(me + ".")
            out.append((parts[2].removeprefix(me + "."), parts[0] if mine else me))
    return out


def joint_rows(found):
    """段落の下の行：札「接続」と、その脇に、参照している所 → 相手"""
    return "\n\n".join(f'<p class="uml-props"><span class="uml-joint"></span><span class="uml-props__names">{a} → {b}</span></p>' for a, b in found)


def under_first(part, rows):
    """章題のすぐ下に置いた接続の印の札を、章の初めの段落の下に置く。段落が無ければ、章の終わり"""
    blocks = re.split(r"\n{2,}", part.rstrip("\n"))
    for k, b in enumerate(blocks):
        text = [ln for ln in b.split("\n") if ln.strip() and not ln.startswith(("<!--", "#"))]
        if text and not re.match(r"<(?:div|details|table|figure|ul|ol|/)|[|>]", text[0]):
            return "\n\n".join(blocks[:k + 1] + [rows] + blocks[k + 1:]) + "\n\n"
    return "\n\n".join(blocks + [rows]) + "\n\n"


def row(pid, title, found):
    """段落の下の行：札と、その脇に名"""
    names = "・".join(n for n, _ in found)
    return f'<p class="uml-props">{badge(pid, title)}<span class="uml-props__names">{names}</span></p>'


def expand(md, page):
    """性質の札は PAGES のページだけ、接続の札は接続の印のあるページに出す"""
    cls = re.search(r"<!--UML:class ([^|]*?) *(?:[|].*?)?-->", md)
    shown = page in PAGES
    if not cls or not (shown or any(body.count("|") > 1 for body in JOINT.findall(md))):
        return md
    me = html.escape(cls.group(1), quote=False)
    # プロパティを持つのはクラス。段落や章は、それが書いてある所なので、小窓の題はクラスの名で書く
    title = f"「{html.escape(cls.group(1))}」のプロパティ"
    parts = re.split(r"^(?=## )", md, flags=re.M)
    for i, part in enumerate(parts):
        found = marks(part) if shown else []
        count, held = [0], []

        def put(m):
            out = [m.group(0).rstrip("\n")]
            here = marks(m.group(0)) if shown else []
            if here:
                count[0] += 1
                pid = f"uml-props-{i}-{count[0]}"
                out += [row(pid, title, here), window(pid, title, here)]
            linked = joints(m.group(0), me)
            if linked and not re.sub(r"^#.*$|<!--.*?-->|\s", "", part[:m.start()], flags=re.M):
                held.extend(linked)
            elif linked:
                out.append(joint_rows(linked))
            return "\n\n".join(out) + "\n\n" if len(out) > 1 else m.group(0)
        part = RUN.sub(put, part)
        if held:
            part = under_first(part, joint_rows(held))
        if found and part.startswith("## "):
            part = part.rstrip("\n") + "\n\n" + window(f"uml-props-{i}", title, found) + "\n\n"
        parts[i] = part
    return "".join(parts)


def heading_mark(body):
    """章の中身に小窓の中身があれば、章題の隣に置く i を返す"""
    m = re.search(r'<details id="(uml-props-\d+)"[^>]*><summary>(.*?)</summary>', body)
    return f'<a class="info-i uml-props-i" href="#{m.group(1)}" aria-label="{m.group(2)}を開く"></a>' if m else ""
