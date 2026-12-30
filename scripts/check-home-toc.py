#!/usr/bin/env python3
"""HOME の棚の木と、その親のページ（目次。UML では Package と読む）の中身がそろっているかを知らせる。

HOME の棚は、見出しのリンク先を親、その下の行を子とし、行の下に入れ子の行があれば、その行を親とする。
子が、親のページの本文（main）のリンクに無ければ知らせる（目次の読み方は DESIGN-page-kinds.md §8.3「目次の読み方」）。
親がリンクする別の目次に子が並ぶときは、一段先で届くので、どの目次かを添えて行を分ける。
親のページに UML の図があるときは、図も開いて見るように添える。わざと並べていないものもあるので、止めない。

使い方：python3 -I scripts/check-home-toc.py         commit しようとしている中身に関わる組だけ
          （触った親のページの組と、HOME で足した・移した組。HOME から外した組は、親のページに残っていれば出す）
        python3 -I scripts/check-home-toc.py --all   全部の組
終了コード：0 知らせ無し・3 知らせあり（scripts/check-leftovers.py と同じ）
"""
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = "pd/index.html"
PAGE = re.compile(r"^(?:\./|\.\./)*((?:reader|ai-collab|joushiki)/)?([\w-]+\.html)(?:[?#].*)?$")
MAP = re.compile(r'<meta name="pd-knowledge-type" content="map"')


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


class Shelf(HTMLParser):
    """HOME の章の棚から（親, 子）を読む。"""

    def __init__(self):
        super().__init__()
        self.lists, self.pairs, self.title, self.in_title = [], [], None, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        if tag == "section":
            self.title = None
        elif tag in ("h3", "h4") and re.search(r"shelf-group__title|card-sub__title", cls):
            self.in_title, self.title = True, None
        elif tag == "ul":
            self.lists.append(None)
        elif tag == "li" and self.lists:
            self.lists[-1] = None
        elif tag == "a":
            m = re.match(r"\./((?:reader|ai-collab|joushiki)/[\w-]+\.html)", a.get("href") or "")
            if not m:
                return
            if self.in_title:
                self.title = m[1]
            elif self.lists and self.lists[-1] is None:
                self.lists[-1] = m[1]
                parent = self.lists[-2] if len(self.lists) > 1 else self.title
                if parent:
                    self.pairs.append((parent, m[1]))

    def handle_endtag(self, tag):
        if tag in ("h3", "h4"):
            self.in_title = False
        elif tag == "ul" and self.lists:
            self.lists.pop()


def pairs(html):
    body = html[html.find('<section class="content-section'):html.find("</main>")]
    body = re.sub(r"<!--design-flow:(\w+)-->.*?<!--/design-flow:\1-->", "", body, flags=re.S)
    p = Shelf()
    p.feed(body)
    return p.pairs


_cache = {}


def page(path):
    """（目次か・本文のリンク先・UML の図があるか）"""
    if path not in _cache:
        f = ROOT / "pd" / path
        h = f.read_text(encoding="utf-8") if f.is_file() else ""
        m = re.search(r"<main\b.*?</main>", h, re.S)
        body = re.sub(r"<!--.*?-->", "", m[0] if m else h, flags=re.S)
        links = set()
        for href in re.findall(r'<a\b[^>]*?href="([^"]+)"', body):
            k = PAGE.match(href)
            if k:
                links.add((k[1] or path.split("/")[0] + "/") + k[2])
        _cache[path] = (bool(MAP.search(h)), links, bool(re.search(r'id="fig-[\w-]+-uml(?:-full)?"', body)))
    return _cache[path]


def via(parent, child):
    """親がリンクする目次のうち、子が並ぶもの"""
    return sorted(x for x in page(parent)[1] if x != parent and page(x)[0] and child in page(x)[1])


def main():
    now = pairs((ROOT / HOME).read_text(encoding="utf-8"))
    if len(now) < 50:
        sys.exit(f"HOME の棚の組が {len(now)} しか読めない。棚の HTML の形が変わっていないかを見る")
    gone = []
    if "--all" in sys.argv[1:]:
        look = now
    else:
        touched = {x.removeprefix("pd/") for x in git("diff", "--cached", "--name-only").splitlines()}
        before = pairs(git("show", f"HEAD:{HOME}")) if "index.html" in touched else now
        look = [p for p in now if p[0] in touched or p not in before]
        gone = [p for p in before if p not in now and p[1] in page(p[0])[1]]
    miss = {}
    for parent, child in look:
        if child not in page(parent)[1]:
            miss.setdefault(parent, []).append(child)
    if not miss and not gone:
        print("HOME の棚と目次のずれの知らせ：無し（scripts/check-home-toc.py）")
        return 0
    print(f"## HOME の棚と、その親のページ（目次）のずれ：{sum(map(len, miss.values())) + len(gone)} 件（links.md の 4-19）")
    for parent, kids in miss.items():
        kind = "目次" if page(parent)[0] else "目次でない親"
        fig = "・UML の図あり（図も見る）" if page(parent)[2] else ""
        print(f"  pd/{parent}（{kind}{fig}）の本文に無い子")
        none = [k for k in kids if not via(parent, k)]
        if none:
            print("    一段先の目次にも無い：" + "・".join(k.split("/")[1] for k in none))
        far = {}
        for k in kids:
            if via(parent, k):
                far.setdefault("・".join(x.split("/")[1] for x in via(parent, k)), []).append(k.split("/")[1])
        for where, names in far.items():
            print(f"    一段先の目次 {where} にはある：" + "・".join(names))
    for parent, child in gone:
        print(f"  HOME では pd/{parent} の下から外したが、そのページの本文には残る：{child.split('/')[1]}")
    return 3


if __name__ == "__main__":
    sys.exit(main())
