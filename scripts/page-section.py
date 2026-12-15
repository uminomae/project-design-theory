#!/usr/bin/env python3
"""公開ページの節の本文を、id から平文で取り出す。

読み役（docs/rules/review.md の⑦）に、引いた節の本文だけを渡すための道具。
節の id の一覧は scripts/page-index.py が出す。

使い方:
  python3 scripts/page-section.py <ページ> <id> [字数]
    <ページ>  pd/reader/debt.html か、debt.html・debt のような短い名前
    <id>      節の id（見出し・details.sec・section の id）
    [字数]    出す字数の上限（既定 4000。0 で全部）。切ったときは末尾に〔以下略〕を付ける

id を持つ入れ物（details.sec・section ほか）は、その中の全部を出す。
id を持つ見出し（h2〜h4）は、その見出しから、同じ親の中で同じ段か上の段の次の見出しの前までを出す。
人に見えない所（機械向けの要約ほか）と script・style・svg は出さない。
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("page_index", HERE / "page-index.py")
pi = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pi)


def resolve(name):
    p = Path(name)
    if p.exists():
        return p
    stem = p.name if p.name.endswith(".html") else p.name + ".html"
    q = pi.READER / stem
    if q.exists():
        return q
    sys.exit(f"ページが見つからない: {name}")


def find_id(root, nid):
    for n in pi.walk(root):
        if n.attrs.get("id") == nid and not pi.hidden(n):
            return n
    return None


def section_text(node):
    if node.tag not in pi.HEADINGS:
        return pi.text_of(node)
    level = pi.HEADINGS[node.tag]
    sibs = node.parent.children
    i = sibs.index(node)
    holder = pi.Node("#section", {}, None)
    for c in sibs[i:]:
        if c is not node and isinstance(c, pi.Node):
            h = c if c.tag in pi.HEADINGS else None
            if h is not None and pi.HEADINGS[h.tag] <= level:
                break
        holder.children.append(c)
    # 見出しのあとで改行させるため、見出しはブロックとして text_of に渡す
    return pi.text_of(holder)


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__.strip().split("\n\n")[1])
    path = resolve(sys.argv[1])
    nid = sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) == 4 else 4000
    node = find_id(pi.parse(path), nid)
    if node is None:
        sys.exit(f"id が見つからない: {nid}（{path.name}。一覧は python3 scripts/page-index.py）")
    text = section_text(node)
    if limit and len(text) > limit:
        text = text[:limit].rstrip() + "〔以下略〕"
    print(text)


if __name__ == "__main__":
    main()
