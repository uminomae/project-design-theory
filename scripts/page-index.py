#!/usr/bin/env python3
"""公開ページ（pd/reader/*.html の日本語のページ）の題・一行の説明・節の id と見出しの一覧を出す。

外の枠組み・報告・他者の仕様にこのサイトのページを当てるとき、読み役（前の判定を渡さない
サブエージェント）に「今の公開ページの全部」を渡すための一覧（docs/rules/review.md の⑦）。
節の本文は scripts/page-section.py で id から取り出す。

使い方:
  python3 scripts/page-index.py                 # Markdown（題・説明・節）
  python3 scripts/page-index.py --json          # JSON
  python3 scripts/page-index.py --no-sections   # 題と説明だけ（短い一覧）
  python3 scripts/page-index.py --include-maps  # 当てた表のページも入れる

除くもの: 英語のページ（-en.html）・転送だけのページ・当てた表そのもののページ（MAP_PAGES）。
説明は各ページの meta description。無ければ pd/src/content/page-summaries.json の概要の初めの文。
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READER = ROOT / "pd" / "reader"
SUMMARIES = ROOT / "pd" / "src" / "content" / "page-summaries.json"

# 外の枠組み・報告・他者の仕様に、このサイトのページを当てた表そのもののページ。
# 当てる先に自分を含めないために除く。当てた表のページを足したら、ここにも足す。
MAP_PAGES = {
    "competency-frameworks.html",  # 公的な能力の枠組みで測った、このサイトの範囲
    "wef-2027-skills.html",        # 2032 年に求められるスキルと、このサイトの読み物
    "kaken-map.html",              # 科研費の審査区分で測った、このサイトの範囲
    "talent-management.html",      # 人材管理と、このサイトの読み物（O*NET）
    "site-evaluation.html",        # このサイトの評価（上の結果を並べるページ）
}

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr"}
SKIP_TEXT = {"script", "style", "template", "noscript", "svg"}
HEADINGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}
BLOCK = {"p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section", "details",
         "summary", "blockquote", "figure", "figcaption", "table", "ul", "ol", "dl", "dt",
         "dd", "br", "article", "aside", "header", "footer", "pre"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = attrs
        self.children = []
        self.parent = parent

    def cls(self):
        return (self.attrs.get("class") or "").split()


class TreeBuilder(HTMLParser):
    """壊れた入れ子に強い、小さな木。閉じ忘れは、開いている同じ名前の要素まで戻して閉じる。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k: (v or "") for k, v in attrs}, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, {k: (v or "") for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(path):
    b = TreeBuilder()
    b.feed(Path(path).read_text(encoding="utf-8"))
    b.close()
    return b.root


def walk(node):
    yield node
    for c in node.children:
        if isinstance(c, Node):
            yield from walk(c)


def hidden(node):
    """機械向けの要約（#llm-summary）など、人に見えない所の中か。"""
    n = node
    while n is not None:
        if isinstance(n, Node) and (n.attrs.get("id") == "llm-summary"
                                    or "visually-hidden" in n.cls()
                                    or "hidden" in n.attrs or n.attrs.get("aria-hidden") == "true"):
            return True
        n = n.parent
    return False


def text_of(node, out=None):
    """平文。ブロックの境で改行し、空白をまとめる。"""
    top = out is None
    if top:
        out = []
    for c in node.children:
        if isinstance(c, str):
            out.append(c)
        elif c.tag in SKIP_TEXT or (isinstance(c, Node) and hidden_self(c)):
            continue
        else:
            if c.tag in BLOCK:
                out.append("\n")
            text_of(c, out)
            if c.tag in BLOCK:
                out.append("\n")
    if not top:
        return None
    return tidy("".join(out))


def hidden_self(n):
    return (n.attrs.get("id") == "llm-summary" or "visually-hidden" in n.cls()
            or "hidden" in n.attrs or n.attrs.get("aria-hidden") == "true")


def tidy(s):
    lines = [re.sub(r"[ \t　\r\f\v]+", " ", ln).strip() for ln in s.split("\n")]
    out, blank = [], False
    for ln in lines:
        if ln:
            out.append(ln)
            blank = False
        elif not blank and out:
            out.append("")
            blank = True
    return "\n".join(out).strip()


def one_line(s):
    return re.sub(r"\s+", " ", s).strip()


def first_heading(node):
    for n in walk(node):
        if n is not node and n.tag in HEADINGS:
            return n
    return None


def sections(root):
    """節の一覧: [(id, 段, 見出し)]。

    id を持つ見出し（h2〜h4）と、id を持ち見出しで始まる入れ物（details.sec・section）を拾う。
    入れ物の見出しに id が無いとき（details.sec > summary > h2）は、入れ物の id を使う。
    """
    out, seen = [], set()
    for n in walk(root):
        nid = n.attrs.get("id") if isinstance(n, Node) else None
        if not nid or nid in seen or hidden(n):
            continue
        if n.tag in ("h2", "h3", "h4"):
            out.append((nid, HEADINGS[n.tag], one_line(text_of(n))))
            seen.add(nid)
        elif n.tag in ("details", "section") and ("sec" in n.cls() or n.tag == "section"):
            h = first_heading(n)
            if h is None or h.attrs.get("id"):
                continue
            out.append((nid, HEADINGS[h.tag], one_line(text_of(h))))
            seen.add(nid)
    return [s for s in out if s[2]]


def meta(root, name):
    for n in walk(root):
        if n.tag == "meta" and n.attrs.get("name") == name:
            return n.attrs.get("content", "")
    return ""


def title_of(root):
    for n in walk(root):
        if n.tag == "title":
            t = one_line(text_of(n))
            return re.sub(r"\s*\|\s*(Project Design|プロジェクトデザイン|pjdhiro)\s*$", "", t)
    return ""


def load_summaries():
    try:
        return json.loads(SUMMARIES.read_text(encoding="utf-8")).get("pages", {})
    except (OSError, ValueError):
        return {}


def is_redirect(path):
    """別のページへ送るだけの転送のページか（meta refresh）。"""
    head = path.read_text(encoding="utf-8")[:4000].lower()
    return 'http-equiv="refresh"' in head


def pages(include_maps=False):
    files = sorted(p for p in READER.glob("*.html")
                   if not p.name.endswith("-en.html") and not is_redirect(p))
    if not include_maps:
        files = [p for p in files if p.name not in MAP_PAGES]
    return files


def describe(path, summaries, with_sections=True):
    root = parse(path)
    rel = f"reader/{path.name}"
    desc = meta(root, "description")
    if not desc:
        ov = summaries.get(rel, {}).get("overview") or []
        desc = ov[0].get("text", "") if ov else ""
    rec = {
        "file": f"pd/reader/{path.name}",
        "title": title_of(root) or summaries.get(rel, {}).get("title", ""),
        "description": one_line(desc),
        "noindex": "noindex" in meta(root, "robots"),
    }
    if with_sections:
        rec["sections"] = [{"id": i, "level": lv, "heading": h} for i, lv, h in sections(root)]
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json", action="store_true", help="JSON で出す")
    ap.add_argument("--no-sections", action="store_true", help="節を出さない")
    ap.add_argument("--include-maps", action="store_true", help="当てた表のページも入れる")
    a = ap.parse_args()

    summaries = load_summaries()
    recs = [describe(p, summaries, not a.no_sections) for p in pages(a.include_maps)]

    if a.json:
        json.dump({"pages": recs}, sys.stdout, ensure_ascii=False, indent=1)
        print()
        return
    print(f"# 公開ページの一覧（pd/reader の日本語のページ {len(recs)} 本）\n")
    if not a.include_maps:
        print("当てた表そのもののページ（" + "・".join(sorted(MAP_PAGES)) + "）と、英語・転送だけのページは除いた。"
              "〔工事中〕は noindex のページ。節の本文は "
              "`python3 scripts/page-section.py <ページ> <id> [字数]` で取り出す。\n")
    for r in recs:
        mark = "〔工事中〕" if r["noindex"] else ""
        print(f"## {r['title']}{mark}\n")
        print(f"- ファイル: `{r['file']}`")
        print(f"- 説明: {r['description']}")
        if not a.no_sections and r["sections"]:
            print("- 節:")
            for s in r["sections"]:
                print(f"  {'  ' * max(0, s['level'] - 2)}- `{s['id']}` {s['heading']}")
        print()


if __name__ == "__main__":
    main()
