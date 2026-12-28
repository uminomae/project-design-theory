"""UML の印のうち、性質（attr）とつながりを、ページの見た目に出す（試し・2026-12-28）。

決まりは設計書 DESIGN-page-kinds.md §8.5「線の引き方」の 7、部品は docs/DESIGN-RULES.md §16「プロパティの印」。
- 段落の下：印の並びのすぐ後に、丸囲みの札「プロパティ」を一つ置く（p.uml-props）。押すと、その段落の名と中身が小窓で開く。
- 章：印のある章の終わりに小窓の中身を置く。章題の隣の同じ札は、章を畳むとき（build-reader-lp.py の fold_sections）に heading_mark が付ける。
印そのものは消さない（図を描くのに要る。消すのは concept_pages_markup.py）。印を足す・外すことはしない。
"""
import html
import re

PAGES = {"boundary-objects"}  # 当てるページ。見た目が決まるまで、一枚ずつ足す

RUN = re.compile(r"(?:^<!--UML:.*?-->[ \t]*\n?)+", re.M)
MARK = re.compile(r"<!--UML:(attr|assoc|part|distinct) (.*?)-->")
LINK = {"assoc", "part", "distinct"}


def marks(text):
    """（種類, 名か相手, 中身）の並び"""
    out = []
    for kind, body in MARK.findall(text):
        name, _, rest = (x.strip() for x in body.partition("|"))
        out.append((kind, name, rest.split("|")[0].strip()))
    return out


def label(kind, name):
    return html.escape(("→ " if kind in LINK else "") + name, quote=False)


def window(pid, title, found):
    """小窓の中身（読むのは reader-peek.js の data-peek）"""
    items = "\n".join(f"- {label(k, n)}" + (f"：{html.escape(v, quote=False)}" if v else "") for k, n, v in found)
    return f'<details id="{pid}" data-peek hidden><summary>{title}</summary>\n\n{items}\n\n</details>'


def badge(pid, name):
    """印（丸囲みの札「プロパティ」）。字は CSS で描き、目次・検索・抜き書きの本文に混ざらないようにする"""
    return f'<a class="uml-prop" href="#{pid}" aria-label="{html.escape(name, quote=True)}"></a>'


def expand(md, page):
    if page not in PAGES:
        return md
    parts = re.split(r"^(?=## )", md, flags=re.M)
    for i, part in enumerate(parts):
        found = marks(part)
        if not found:
            continue
        count = [0]

        def put(m):
            here = marks(m.group(0))
            if not here:
                return m.group(0)
            count[0] += 1
            pid = f"uml-props-{i}-{count[0]}"
            return m.group(0).rstrip("\n") + f'\n\n<p class="uml-props">{badge(pid, "この段落のプロパティ")}</p>\n\n{window(pid, "この段落のプロパティ", here)}\n\n'
        part = RUN.sub(put, part)
        if part.startswith("## "):
            title = html.escape(re.sub(r"<[^>]+>", "", part.split("\n", 1)[0][3:]).strip(), quote=False)
            part = part.rstrip("\n") + "\n\n" + window(f"uml-props-{i}", f"「{title}」のプロパティ", found) + "\n\n"
        parts[i] = part
    return "".join(parts)


def heading_mark(body):
    """章の中身に小窓の中身があれば、章題の隣に置く印を返す"""
    m = re.search(r'<details id="(uml-props-\d+)"', body)
    return badge(m.group(1), "この章のプロパティ") if m else ""
