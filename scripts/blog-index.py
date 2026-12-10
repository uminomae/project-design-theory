#!/usr/bin/env python3
"""blog/index.html の記事のカードを、blog/posts/*.html の頭の meta から作り直す。

  python3 -I scripts/blog-index.py           一覧のカードを書き換える
  python3 -I scripts/blog-index.py --check   書き換えずに、一覧が古い・記事の頭が欠けているときに 1 で終わる（check.sh が回す）

記事の正本は、記事の頭の meta だけ：
  og:title（題）・description（概要）・og:image（サムネイル。assets/thumbs/ の 1200×630 の .png・.jpg）
  article:published_time（記事を作った日時 YYYY-MM-DDTHH:MM+09:00。時刻の無い YYYY-MM-DD も読む）・article:tag（タグ。一つにつき一行）
  bl:status（状態。思いつき・推敲中・まとめ のどれか。日記など状態を持たない記事は書かない）
  article:modified_time（更新日 YYYY-MM-DD。直したときだけ）
カードは作った日時の新しい順（同じ日時はファイル名の逆順）に、index.html の
<!-- BLOG-CARDS:START --> と <!-- BLOG-CARDS:END --> のあいだへ置く。
一覧のページ（index.html）の頭の og（ブログ全体の一枚）も見る。
あわせて、記事の中で同じ値を二度書いている所（<title>・h1・og:description・本文の日付とタグ）が meta と合うかを見る。
Python の標準だけで書く。
"""
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BLOG = REPO / "blog"
POSTS = BLOG / "posts"
INDEX = BLOG / "index.html"
SITEMAP = REPO / "pd" / "sitemap.xml"
START = "<!-- BLOG-CARDS:START -->"
END = "<!-- BLOG-CARDS:END -->"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PUBLISHED = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}[+-]\d{2}:\d{2})?$")
BLOG_URL = "https://uminomae.github.io/project-design-theory/blog/"
STAGES = ("思いつき", "推敲中", "まとめ")


class Head(HTMLParser):
    """記事から meta・<title>・h1・本文の日付とタグを拾う。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta = {}
        self.tags = []
        self.title = ""
        self.h1 = ""
        self.body_tags = []
        self.body_time = None
        self.body_status = None
        self.body_updated = None
        self._in = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            key = a.get("property") or a.get("name")
            if key == "article:tag":
                self.tags.append((a.get("content") or "").strip())
            elif key:
                self.meta[key] = (a.get("content") or "").strip()
        elif tag == "title":
            self._in = "title"
        elif tag == "h1" and "bl-post__title" in (a.get("class") or ""):
            self._in = "h1"
        elif tag == "a" and "bl-tag" in (a.get("class") or "").split():
            self._in = "tag"
        elif tag == "span" and "bl-status" in (a.get("class") or "").split():
            self._in = "status"
            self.body_status = ""
        elif tag == "time" and "bl-post__updated" in (a.get("class") or "").split():
            self.body_updated = a.get("datetime")
        elif tag == "time" and self.body_time is None:
            self.body_time = a.get("datetime")

    def handle_endtag(self, tag):
        if tag in ("title", "h1", "a", "span"):
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "h1":
            self.h1 += data
        elif self._in == "status":
            self.body_status += data.strip()
        elif self._in == "tag":
            self.body_tags.append(data.strip().lstrip("#"))


OG_PREFIX = "https://uminomae.github.io/project-design-theory/blog/assets/thumbs/"
OG_EXT = (".png", ".jpg", ".jpeg")


# アクセス解析（Google Analytics）の id。サイトのほかのページ（pd/index.html ほか）と同じもの。
# 記事・一覧・雛形の <head> の頭に、手元（localhost）では読み込まない形で置く（2026-11-29・blog に無かった）
GA_ID = "G-X5WQCB3JYT"


def image_size(path):
    """PNG・JPG の幅と高さを、ファイルの頭から読む（標準だけで）。読めなければ None。"""
    data = path.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    return None


def check_image(image):
    """og:image が公開の形の URL で、手元の同じパスに 1200×630 の PNG・JPG があるか。直す所を返す。
    X・Facebook・Slack などは SVG の og:image を読まないことが多いので、PNG・JPG に限る。"""
    if not image.startswith(OG_PREFIX):
        return [f"og:image が {OG_PREFIX} で始まっていない（{image!r}）"]
    name = image[len(OG_PREFIX):]
    if not name.lower().endswith(OG_EXT):
        return [f"og:image が .png・.jpg でない（{name!r}）。bash scripts/blog-thumb.sh で書き出す"]
    path = BLOG / "assets" / "thumbs" / name
    if not path.is_file():
        return [f"og:image のサムネイルが blog/assets/thumbs/ に無い（{name!r}）"]
    if image_size(path) != (1200, 630):
        return [f"サムネイル {name} が 1200×630 でない（{image_size(path)}）。bash scripts/blog-thumb.sh で書き出す"]
    return []


def read_post(path, problems):
    text = path.read_text(encoding="utf-8")
    p = Head()
    p.feed(text)
    name = path.relative_to(REPO)
    title = p.meta.get("og:title", "")
    desc = p.meta.get("description", "")
    published = p.meta.get("article:published_time", "")
    date = published[:10]
    image = p.meta.get("og:image", "")
    stage = p.meta.get("bl:status", "")
    updated = p.meta.get("article:modified_time", "")
    thumb = image.rsplit("/assets/thumbs/", 1)[-1] if "/assets/thumbs/" in image else ""

    def bad(msg):
        problems.append(f"{name}: {msg}")

    if "{{" in text:
        bad("雛形の {{…}} が残っている")
    if GA_ID not in text:
        bad(f"アクセス解析のタグ（{GA_ID}）が無い。雛形の <head> の頭の <script> を写す")
    canonical = f'<link rel="canonical" href="{BLOG_URL}posts/{path.name}">'
    if canonical not in text:
        bad(f"canonical が無いか、ファイル名と違う。<head> に {canonical} を置く")
    loc = f"<loc>{BLOG_URL}posts/{path.name}</loc>"
    # sitemap は noindex の記事も持つ（公開する全ページ・2026-12-10）。手で足さず、生成で入れる
    if loc not in SITEMAP.read_text(encoding="utf-8"):
        bad(f"pd/sitemap.xml に無い。node scripts/build-sitemaps.mjs で作り直す")
    if not title:
        bad("og:title が無い")
    if not desc:
        bad("description が無い")
    if not PUBLISHED.match(published):
        bad(f"article:published_time が YYYY-MM-DDTHH:MM+09:00（か YYYY-MM-DD）でない（{published!r}）")
    if not p.tags or any(not t or re.search(r"\s", t) for t in p.tags):
        bad(f"article:tag が無いか、空白を含む（{p.tags}）")
    for msg in check_image(image):
        bad(msg)
    if stage and stage not in STAGES:
        bad(f"bl:status が {'・'.join(STAGES)} のどれでもない（{stage!r}）")
    if (p.body_status or "") != stage:
        bad(f"本文の状態の印（{p.body_status!r}）が bl:status（{stage!r}）と違う")
    if updated and (not DATE.match(updated) or updated < date):
        bad(f"article:modified_time が YYYY-MM-DD でないか、日付より前（{updated!r}）")
    if (p.body_updated or "") != updated:
        bad(f"本文の更新日（{p.body_updated!r}）が article:modified_time（{updated!r}）と違う")
    # 記事の中で二度書いている所
    if p.meta.get("og:description", desc) != desc:
        bad("og:description が description と違う")
    if not p.title.strip().startswith(title + " |"):
        bad(f"<title> が og:title で始まっていない（{p.title.strip()!r}）")
    if p.h1.strip() != title:
        bad(f"h1 が og:title と違う（{p.h1.strip()!r}）")
    if p.body_time != date:
        bad(f"本文の日付（{p.body_time}）が article:published_time の日付（{date}）と違う")
    if p.body_tags != p.tags:
        bad(f"本文のタグ {p.body_tags} が article:tag {p.tags} と違う")

    return {"file": path.name, "title": title, "desc": desc, "date": date, "published": published, "tags": p.tags, "thumb": thumb, "stage": stage, "updated": updated}


def card(post):
    e = lambda s: html.escape(s, quote=True)
    tags = "\n".join(
        f'            <li><a class="bl-tag" href="?tag={e(t)}">#{e(t)}</a></li>' for t in post["tags"]
    )
    stage = f'<span class="bl-status" data-status="{e(post["stage"])}">{e(post["stage"])}</span>\n            ' if post["stage"] else ""
    updated = f'\n            <span class="bl-card__updated">更新 <time datetime="{e(post["updated"])}">{e(post["updated"])}</time></span>' if post["updated"] else ""
    return f"""    <li data-date="{e(post['published'])}" data-stage="{e(post['stage'])}" data-tags="{e(' '.join(post['tags']))}" data-text="{e(post['title'] + ' ' + post['desc'])}">
      <article class="bl-card">
        <img class="bl-card__thumb" src="assets/thumbs/{e(post['thumb'])}" alt="" width="1200" height="630" loading="lazy">
        <div class="bl-card__body">
          <div class="bl-card__meta">
            {stage}<time class="bl-card__date" datetime="{e(post['date'])}">{e(post['date'])}</time>{updated}
          </div>
          <h2 class="bl-card__title"><a href="posts/{e(post['file'])}">{e(post['title'])}</a></h2>
          <p class="bl-card__lede">{e(post['desc'])}</p>
          <ul class="bl-tags" aria-label="タグ">
{tags}
          </ul>
        </div>
      </article>
    </li>
"""


def main():
    check = "--check" in sys.argv[1:]
    problems = []
    posts = [read_post(p, problems) for p in sorted(POSTS.glob("*.html"))]
    posts.sort(key=lambda x: (x["published"], x["file"]), reverse=True)

    index = INDEX.read_text(encoding="utf-8")
    if index.count(START) != 1 or index.count(END) != 1:
        problems.append(f"{INDEX.relative_to(REPO)}: 印 {START} と {END} が一つずつ無い")
    if GA_ID not in index:
        problems.append(f"{INDEX.relative_to(REPO)}: アクセス解析のタグ（{GA_ID}）が無い")
    ih = Head()
    ih.feed(index)
    for key in ("og:title", "og:description", "og:image"):
        if not ih.meta.get(key):
            problems.append(f"{INDEX.relative_to(REPO)}: {key} が無い（ブログ全体の一枚）")
    for msg in check_image(ih.meta.get("og:image", "")) if ih.meta.get("og:image") else []:
        problems.append(f"{INDEX.relative_to(REPO)}: {msg}")
    if problems:
        print("blog: 記事の頭を直す", *problems, sep="\n  ")
        return 1

    head, rest = index.split(START, 1)
    _, tail = rest.split(END, 1)
    new = head + START + "\n" + "".join(card(p) for p in posts) + END + tail

    if new == index:
        print(f"blog: 一覧は記事と合っている（{len(posts)} 本）")
        return 0
    if check:
        print("blog: 一覧が記事と合っていない。python3 -I scripts/blog-index.py で作り直す")
        return 1
    INDEX.write_text(new, encoding="utf-8")
    print(f"blog: 一覧を作り直した（{len(posts)} 本）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
