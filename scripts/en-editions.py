#!/usr/bin/env python3
"""英語版を作る・見比べる道具（#296・使い方と決まりは docs/en-editions/README.md）。

  python3 scripts/en-editions.py new <ページ> <下書きの置き場>   英語版の正本・ひな形・登録・相互リンクを作る（下書き：<ページ>.json と <ページ>.md）
  python3 scripts/en-editions.py relink <ページ> ['{"日本語のアンカー": "en-anchor"}']   ほかの英語版の「(in Japanese)」のリンクを、この英語版へ向け直す
  python3 scripts/en-editions.py entry <ページ>                 HOME の英語の棚と llms.txt・llms-full.txt に、英語版への道を足す
  python3 scripts/en-editions.py build <ページ> …              そのページだけを組み、索引を作り直す（全部組むのは build-reader-lp.py）
  python3 scripts/en-editions.py stamp <ページ> [--note 文]      今の日本語の正本から訳した、と記録する
  python3 scripts/en-editions.py list                          英語版が無いページと、日本語版より古い英語版の一覧
  python3 scripts/en-editions.py check [<ページ> …]             日英の構造の比べ（知らせるだけ。止めない）

どの日本語版から訳したかは docs/en-editions/translated-from.tsv の一か所に置く。日本語の正本 md の blob の番号で持つので、
枝を載せ直しても切れない。古さは、その blob と今の正本の差の行（コメントは数えない）で測る。
"""
from __future__ import annotations

import difflib
import functools
import html
import importlib.util
import json
import re
import subprocess
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PD = ROOT / "pd"
TSV = ROOT / "docs/en-editions/translated-from.tsv"
SITE = "https://uminomae.github.io/project-design-theory/reader/"
JA = re.compile(r"[ぁ-んァ-ヶ一-龠]")
sys.path[:0] = [str(PD / "scripts"), str(ROOT / "scripts")]


@functools.lru_cache(maxsize=None)
def builder():
    spec = importlib.util.spec_from_file_location("build_reader_lp_enx", PD / "scripts/build-reader-lp.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@functools.lru_cache(maxsize=None)
def pages() -> dict:
    """公開の読み物：名前 → (正本, ひな形, 生成物)。原典の訳は入れない。手書きのページは、HTML そのものが正本。"""
    out = {o.stem: (Path(s), Path(t), Path(o)) for s, t, o, _ in builder().PAGES if o.parent.name in ("reader", "ai-collab")}
    for p in sorted([*(PD / "reader").glob("*.html"), *(PD / "reader/archive").glob("*.html")]):
        if p.stem not in out and "http-equiv=\"refresh\"" not in p.read_text(encoding="utf-8")[:4000]:
            out[p.stem] = (p, p, p)
    return out


def git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout


def rel(p: Path) -> str:
    return p.resolve().relative_to(ROOT).as_posix()


# ---- どの日本語版から訳したか ----

def read_tsv() -> dict:
    rows = {}
    for line in TSV.read_text(encoding="utf-8").splitlines() if TSV.exists() else []:
        if line.strip() and not line.startswith("#"):
            c = (line.split("\t") + [""] * 5)[:5]
            rows[c[0]] = c[1:]
    return rows


def write_row(page: str, blob: str, ver: str, day: str, note: str) -> None:
    head = [x for x in TSV.read_text(encoding="utf-8").splitlines() if x.startswith("#")]
    rows = read_tsv()
    rows[page] = [blob, ver, day, note]
    TSV.write_text("\n".join(head + ["\t".join([k, *v]).rstrip("\t") for k, v in sorted(rows.items())]) + "\n", encoding="utf-8")


def bare(text: str) -> list:
    """比べる行：コメントと空の行を除く（印だけの直しは、訳し直しに当たらない）。HTML の正本は本文（article）だけ"""
    if text.lstrip().startswith("<!DOCTYPE"):
        text = re.sub(r'<figure class="reader-og">.*?</figure>', "", text[text.find("<article"):text.rfind("</article>")], flags=re.S)
    return [x.strip() for x in re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines() if x.strip()]


def drift(page: str, blob: str) -> "int | None":
    """記録した日本語の正本から、今の正本までに変わった行の数。記録の blob が無ければ None。"""
    old = subprocess.run(["git", "cat-file", "blob", blob], cwd=ROOT, capture_output=True, text=True)
    if old.returncode:
        return None
    a, b = bare(old.stdout), bare(pages()[page][0].read_text(encoding="utf-8"))
    return sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != "equal")


def english(page: str) -> "tuple[str, int | None] | None":
    """英語版の有無と古さ：無ければ None。あれば (元の版, 変わった行の数)。記録が無ければ ("?", None)。"""
    if f"{page}-en" not in pages():
        return None
    row = read_tsv().get(page)
    return (row[1], drift(page, row[0])) if row else ("?", None)


def cell(page: str) -> str:
    """ページの台帳の「英語」の欄"""
    e = english(page)
    return "-" if e is None else "?" if e[1] is None else "○" if e[1] == 0 else f"{e[1]} 行"


def stamp(page: str, note: str = "") -> None:
    import reader_version
    src = pages()[page][0]
    blob = git("hash-object", "-w", str(src)).strip()
    ver = reader_version.version(f"{page}.html") if f"{page}.html" in reader_version.pages() else "-"
    write_row(page, blob, ver, date.today().isoformat(), note)
    print(f"記録した：{page}\t{blob[:9]}")


def show_list() -> None:
    ja = [p for p in pages() if not p.endswith("-en")]
    # cs の読み物は build-reader-lp.py の外にある。五段階の日英の古さは cs/scripts/build-five-stages.py --check が見る
    cs = sorted(p.stem for p in (ROOT / "cs/reader").glob("*.html"))
    none = [p for p in ja if english(p) is None] + [f"cs/{p}" for p in cs if not p.endswith("-en") and f"{p}-en" not in cs]
    print(f"英語版が無いページ（{len(none)}）\n  " + "・".join(none))
    have = [(p, *english(p)) for p in ja if english(p)]
    old = sorted((x for x in have if x[2]), key=lambda x: -x[2])
    print(f"\n英語版があるページ {len(have)}。日本語版より古いもの（{len(old)}。元の版のあと、日本語の正本で変わった行の数）")
    for p, ver, n in old:
        print(f"  {n:5} 行  {p}（元の版 {ver}）")
    for p, _, n in have:
        if n is None:
            print(f"     ?     {p}（記録が無いか、記録の版が見つからない。stamp で足す）")


# ---- 日英の構造の比べ ----

class Shape(HTMLParser):
    """本文（article）の中の、見出し・行・カード・リンク・アンカーを数える。UML の図は日本語版だけなので除く。"""

    def __init__(self) -> None:
        super().__init__()
        self.on, self.skip, self.stack = False, 0, []
        self.n: dict = {}
        self.ids: set = set()
        self.urls: set = set()

    def handle_starttag(self, tag: str, attrs: list) -> None:
        a = {k: v or "" for k, v in attrs}
        cls = a.get("class", "").split()
        if tag == "article":
            self.on = True
        if not self.on:
            return
        if tag not in ("br", "img", "hr", "input", "source", "wbr", "path", "rect", "circle", "line", "polyline", "polygon", "use"):
            uml = bool(re.match(r"(fig-.*uml|.*-definition$|fig-)", a.get("id", ""))) and tag in ("figure", "details", "div")
            self.stack.append((tag, uml))
            self.skip += uml
        if self.skip:
            return
        for name, hit in (("h2", tag == "h2"), ("h3", tag == "h3"), ("表の行", tag == "tr"), ("箇条", tag == "li"), ("段落", tag == "p"),
                          ("畳み", tag == "details"), ("引用カード", "reader-request" in cls), ("題辞", "reader-epigraph" in cls),
                          ("リンクのカード", tag == "a" and "reader-linkcard" in cls), ("図", tag == "figure" and "reader-og" not in cls)):
            if hit:
                self.n[name] = self.n.get(name, 0) + 1
        if a.get("id") and not JA.search(a["id"]) and (tag != "details" or "sec" not in cls) and not re.match(r"h[1-6]$", tag):
            self.ids.add(a["id"])
        if tag == "a" and a.get("href", "").startswith("http"):
            self.urls.add(a["href"].replace("?lang=en", ""))

    def handle_endtag(self, tag: str) -> None:
        while self.on and any(t == tag for t, _ in self.stack):
            t, uml = self.stack.pop()
            self.skip -= uml
            if t == tag:
                break
        if tag == "article":
            self.on = False


def shape(path: Path) -> Shape:
    s = Shape()
    s.feed(path.read_text(encoding="utf-8"))
    return s


def check(names: list) -> None:
    clean = 0
    for p in names or [p for p in pages() if f"{p}-en" in pages()]:
        a, b = shape(pages()[p][2]), shape(pages()[f"{p}-en"][2])
        out = [f"{k} {a.n.get(k, 0)}→{b.n.get(k, 0)}" for k in {**a.n, **b.n} if a.n.get(k, 0) != b.n.get(k, 0)]
        for name, x, y in (("アンカー", a.ids, b.ids), ("外へのリンク", a.urls, b.urls)):
            out += [f"{name}が英語版に無い：{'・'.join(sorted(x - y)[:6])}{'…' if len(x - y) > 6 else ''}（{len(x - y)}）"] if x - y else []
            out += [f"{name}が英語版だけ：{'・'.join(sorted(y - x)[:6])}{'…' if len(y - x) > 6 else ''}（{len(y - x)}）"] if y - x else []
        clean += not out
        print(f"{p}：" + ("そろっている" if not out else "\n    " + "\n    ".join(out)))
    print(f"（日本語→英語。ずれは候補で、わざと変えた所も入る。そろっているもの {clean}）")


# ---- 作る ----

def sub1(t: str, a: str, b: str) -> str:
    if a not in t:
        sys.exit(f"ERROR: 置き換える所が無い：{a[:90]}")
    return t.replace(a, b, 1)


def new(k: str, draft: Path) -> None:
    """下書きの JSON の鍵：title・subtitle・h1（題と違うとき）・ja_title・desc・orient・keywords・about・foot、
    要るときだけ term・contrib・note・meta・og（{file, alt}。専用の共有画像があるとき）"""
    c = json.loads((draft / f"{k}.json").read_text(encoding="utf-8"))
    src, jt, out = pages()[k]
    if src == out:
        sys.exit("ERROR: いまは build-reader-lp.py で組むページだけ")
    d = out.parent.name  # reader か ai-collab
    base = SITE.replace("reader/", d + "/")
    today, j = date.today().isoformat(), jt.read_text(encoding="utf-8")
    ja_date = re.search(r"最終更新：(\d{4}-\d\d-\d\d)", out.read_text(encoding="utf-8")).group(1)
    status = re.search(r'pd-page-status" content="(\w+)"', j).group(1)
    word = {"draft": "under construction", "polish": "polishing, content settled", "beta": "updated over time, beta"}[status]
    en_src, en_tpl = src.with_name(src.stem + "-en.md"), jt.with_name(f"reader-{k}-en-template.html")
    en_src.write_text(f"""---
title: {json.dumps(c['title'], ensure_ascii=False)}
status: English edition of {src.name}, translated by Claude ({today}) from the Japanese version last updated on {ja_date}. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: {today}
---

""" + (draft / f"{k}.md").read_text(encoding="utf-8").strip() + "\n", encoding="utf-8")

    # ひな形
    t, desc = j, c["desc"]
    hd, h1 = html.escape(desc, quote=True), c.get("h1", c["title"])
    t = re.sub(r"<!--\n  ⚠️.*?-->", lambda m: f"""<!--
  ⚠️ This is the template of a generated file. Do not edit {d}/{k}-en.html directly.
  Source: {en_src.relative_to(PD).as_posix()}
  Rebuild: python3 scripts/build-reader-lp.py
  - English edition of {k}.html (translated by Claude, {today}). Kept out of search (noindex) until pjdhiro decides. When the Japanese page changes, change this page in the same piece of work.
-->""", t, count=1, flags=re.S)
    summ = f'This is the English edition ({word}; Japanese original: {k}.html, "{c["ja_title"]}") of "{c["title"]}". {desc}'
    t = re.sub(r"<!--\n(?:  =+\n)?  LLM READER.*?-->", lambda m: f"""<!--
  ============================================================================
  LLM READER ORIENTATION (for an LLM with no context; hidden from human readers)
  ============================================================================
  {summ}
  {c["orient"]}
  Claude is responsible for the text and the translation.
  ============================================================================
-->""", t, count=1, flags=re.S)
    t = sub1(t, '<html lang="ja">', '<html lang="en">').replace(f"{base}{k}.html", f"{base}{k}-en.html")
    t = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(c['title'], quote=False)} | Project Design</title>", t)
    alt = (f'\n    <link rel="alternate" hreflang="ja" href="{base}{k}.html">'
           f'\n    <link rel="alternate" hreflang="en" href="{base}{k}-en.html">')
    can = f'<link rel="canonical" href="{base}{k}-en.html">'
    t = sub1(re.sub(r'\n    <link rel="alternate" hreflang=[^>]*>', "", t), can, can + alt)
    if 'name="robots"' not in t:
        vp = '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
        t = sub1(t, vp, vp + '\n    <meta name="robots" content="noindex" data-scope="search-out">')
    for n in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        t = re.sub(rf'<meta {n} content="[^"]*">', lambda m: f'<meta {n} content="{hd}">', t)
    for n in ('property="og:title"', 'name="twitter:title"'):
        t = re.sub(rf'<meta {n} content="[^"]*">', lambda m: f'<meta {n} content="{html.escape(c["title"], quote=True)}">', t)
    # 共有画像：専用の絵があればそれを、無ければ組み立て（share_ogp.py）が種類ごとの形で描く
    t = re.sub(r'[ \t]*<meta (?:property="og:image[^"]*"|name="twitter:image")[^>]*>\n', "", t)
    t = re.sub(r'\n *"image": "[^"]*",', "", t)
    if c.get("og"):
        url = SITE.replace("reader/", "assets/ogp/") + c["og"]["file"]
        t = re.sub(r'[ \t]*<meta name="twitter:card"[^>]*>\n', "", t)
        name = '    <meta property="og:site_name" content="Project Design - pjdhiro">\n'
        t = sub1(t, name, name + f'''    <meta property="og:image" content="{url}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{html.escape(c["og"]["alt"], quote=True)}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:image" content="{url}">
''')
    t = sub1(t, 'content="ja_JP"', 'content="en_US"')
    t = re.sub(r'(article:published_time" content=")[^"]*', rf"\g<1>{today}", t)
    t = re.sub(r'"headline": "[^"]*"', lambda m: '"headline": ' + json.dumps(c["title"], ensure_ascii=False), t, count=1)
    t = re.sub(r'(\n          )"description": "(?:[^"\\]|\\.)*"', lambda m: m[1] + '"description": ' + json.dumps(desc, ensure_ascii=False), t, count=1)
    t = re.sub(r'"keywords": "[^"]*"', lambda m: '"keywords": ' + json.dumps(c["keywords"], ensure_ascii=False), t, count=1)
    t = sub1(t, '"inLanguage": "ja"', '"inLanguage": "en"')
    t = re.sub(r'"datePublished": "[^"]*"', f'"datePublished": "{today}"', t)
    t = re.sub(r'\n( *)"about": \[.*?\],\n', lambda m: "\n" + m[1] + '"about": ' + json.dumps(c["about"], ensure_ascii=False) + ",\n", t, count=1)
    if c.get("term"):
        t = re.sub(r'\n( *)"mainEntity": \{.*?\},\n', lambda m: "\n" + m[1] + '"mainEntity": ' + json.dumps(c["term"], ensure_ascii=False) + ",\n", t, count=1)
    t = re.sub(r'"author": \{[^}]*\}', '"author": {"@type": "Person", "name": "Claude", "description": "Anthropic\'s AI. Responsible for the text and the translation"}', t, count=1)
    if c.get("alt_headline"):
        t = re.sub(r'"alternativeHeadline": "[^"]*"', lambda m: '"alternativeHeadline": ' + json.dumps(c["alt_headline"], ensure_ascii=False), t, count=1)
    # 章の名（hasPart）・パンくずの名は、日本語→英語の組で渡す
    for a, b in {"プロジェクトデザイン": "Project Design", "プロジェクトデザイン論": "Project Design Theory", c["ja_title"]: c["title"], **c.get("names", {})}.items():
        t = t.replace(f'"name": {json.dumps(a, ensure_ascii=False)}', f'"name": {json.dumps(b, ensure_ascii=False)}')
    if c.get("contrib"):
        t = re.sub(r'"contributor": \{[^}]*\}', lambda m: '"contributor": ' + json.dumps({"@type": "Person", "name": "pjdhiro", "description": c["contrib"]}), t, count=1)
    t = re.sub(r'\n *"isPartOf"', lambda m: f'\n          "isBasedOn": "{base}{k}.html",\n          "isPartOf"', t, count=1)
    for a, b in c.get("meta", {}).items():
        t = re.sub(rf'<meta name="{a}" content="[^"]*">', lambda m: f'<meta name="{a}" content="{b}">', t)
    t = re.sub(r"<!-- トップと同じ Menu.*?-->", "<!-- Same Menu as the top page (items: src/content/site-data.mjs getMenuItems; drawn by src/reader-menu.js, which follows <html lang>) -->", t)
    t = sub1(t, 'aria-label="サイト操作"', 'aria-label="Site controls"')
    btn = 'aria-controls="site-menu">Menu</button>\n'

    def toggle(label: str, on: str) -> str:
        cells = [f'            <a {"class=" + chr(34) + "active" + chr(34) + " " if x == on else ""}href="{k}{"-en" if x == "en" else ""}.html" hreflang="{x}" lang="{x}"'
                 f'{" aria-current=" + chr(34) + "page" + chr(34) if x == on else ""}>{x.upper()}</a>\n' for x in ("ja", "en")]
        return f'        <div class="lang-toggle" aria-label="{label}">\n{"".join(cells)}        </div>\n'
    t = re.sub(r' *<div class="lang-toggle".*?</div>\n', "", t, flags=re.S)
    t = sub1(t, btn, btn + toggle("Language switcher", "en"))
    t = re.sub(r'(<div id="llm-summary"[^>]*>)\n.*?\n *</div>', lambda m: m[1] + '\n        <h2>Machine-readable summary of this page (for an LLM with no context; hidden from human readers)</h2>'
               f'\n        <p>{html.escape(summ, quote=False)} {html.escape(c["orient"], quote=False)} Translated by Claude.</p>\n    </div>', t, count=1, flags=re.S)
    note = c["note"].strip() + " " if c.get("note") else ""
    t = re.sub(r'<div class="draft-banner">.*?</div>', lambda m: f'''<div class="draft-banner">
                <b>This article is researched, judged and written by an AI (<!--MODEL-->), and translated from the Japanese original by Claude.</b> Last updated: <!--UPDATED--><br>
                <!--LAST-REVIEW--><br>
                <!--STATUS--><br>
                <!--SOURCE--><br>
                Note: {note}<b>Translated by Claude on {today} from the Japanese version last updated on {ja_date}.</b> The original is <a href="{k}.html" hreflang="ja" lang="ja">in Japanese</a>.
            </div>''', t, count=1, flags=re.S)
    t = re.sub(r"<h1>.*?</h1>", lambda m: f"<h1>{h1}</h1>", t, count=1, flags=re.S)
    t = re.sub(r'(<p class="reader-subtitle">).*?</p>', lambda m: m[1] + c["subtitle"] + "</p>", t, count=1, flags=re.S)
    t = re.sub(r'<footer class="reader-footer">.*?</footer>', lambda m: '<footer class="reader-footer">\n                <a href="../index.html?lang=en">Project Design Theory</a> ・\n'
               + "".join(f"                {x} ・\n" for x in c["foot"]) + f'                <a href="{k}.html" hreflang="ja" lang="ja">日本語版</a> ・\n'
               '                <a href="https://github.com/uminomae/project-design-theory">GitHub</a>\n            </footer>', t, count=1, flags=re.S)
    left = [x.strip()[:120] for x in t.splitlines() if JA.search(x) and "pd-dita-note" not in x and c["ja_title"] not in x and "日本語版" not in x]
    print("ひな形に残った日本語：", left or "無し")
    en_tpl.write_text(t, encoding="utf-8")

    # 日本語版のひな形：hreflang の対と JA/EN のボタン
    if "lang-toggle" not in j:
        jc = f'<link rel="canonical" href="{base}{k}.html">'
        j = sub1(sub1(j, jc, jc + alt), btn, btn + toggle("言語の切り替え", "ja"))
        j = sub1(j, "\n-->", f"\n  - 英語版 {k}-en.html（Claude の訳・{today}・noindex）と hreflang で結ぶ。直したら、同じ作業で英語版も合わせる\n-->")
        jt.write_text(j, encoding="utf-8")

    # 登録（組み立ての一覧・科研の区分・読み物の一覧）
    p = PD / "scripts/build-reader-lp.py"
    s = p.read_text(encoding="utf-8")
    if f"{d}/{k}-en.html" not in s:
        m = re.search(rf'        ROOT / "{d}/{re.escape(k)}\.html",\n        "flow",.*\n    \),\n', s)
        s = s[:m.end()] + f'''    (
        # {c["ja_title"]}の英語版（{today}・Claude の訳・noindex）
        ROOT / "{en_src.relative_to(PD).as_posix()}",
        ROOT / "{en_tpl.relative_to(PD).as_posix()}",
        ROOT / "{d}/{k}-en.html",
        "flow",
    ),
''' + s[m.end():]
        p.write_text(s, encoding="utf-8")
    for p, line, row in (
            (ROOT / "docs/release-stages/kaken-assign.tsv", rf"^page\t{re.escape(k)}\t.*\n", f"page\t{k}-en\t-\t{d}/{k}-en.html\t英語版\n"),
            (PD / "reader/README.md", rf"^\| `{re.escape(k)}\.html` \|.*\n",
             f"| `{k}-en.html` | `{en_src.relative_to(PD).as_posix()}`（英語版・{today}。Claude の全訳。日本語版を直したら同じ作業で合わせる） | "
             f"flow（{'**工事中＝noindex**' if status == 'draft' else 'noindex。検索に出すかは pjdhiro の判定'}） |\n")):
        s = p.read_text(encoding="utf-8")
        if f"{d}/{k}-en.html" not in s and f"`{k}-en.html`" not in s:
            m = re.search(line, s, re.M)
            if m:
                at = m.end()
            else:  # 日本語版の行が無いときは、表のいちばん下
                at = s.index("\n", s.rindex("\n| `") + 1) + 1
                print(f"{rel(p)} に日本語版 {k} の行が無い。英語版の行は表のいちばん下に足した")
            p.write_text(s[:at] + row + s[at:], encoding="utf-8")
    builder.cache_clear()
    pages.cache_clear()
    stamp(k)


def relink(k: str, anchors: dict) -> None:
    title = re.search(r"^# (.+)$", pages()[f"{k}-en"][0].read_text(encoding="utf-8"), re.M)[1].strip()
    pat = re.compile(r"\[(?P<l>[^\]]*)\]\((?P<d>(?:\.\./(?:reader|ai-collab)/)?)" + re.escape(k) + r"\.html(?P<a>#[^)]*)?\)(?P<q>[\"”]?)"
                     r"(?P<j> \(in Japanese(?:; under construction)?\)|, in Japanese)?")
    for f in sorted({x[i] for n, x in pages().items() if n.endswith("-en") and n != f"{k}-en" for i in (0, 1)}):
        old = f.read_text(encoding="utf-8")

        def one(m: re.Match) -> str:
            a = (m["a"] or "")[1:]
            if JA.search(a) and a not in anchors:
                sys.exit(f"ERROR: {rel(f)} のアンカー #{a} に当たる英語のアンカーを渡す")
            label = m["l"].replace(" (in Japanese)", "")
            return f"[{label}]({m['d']}{k}-en.html{'#' + anchors.get(a, a) if a else ''}){m['q']}"
        t = pat.sub(one, old)

        def tag(m: re.Match) -> str:  # HTML で書いたリンクと、リンクカード（カードの題は英語版の題に合わせる）
            a = (m["a"] or "")[1:]
            if JA.search(a) and a not in anchors:
                sys.exit(f"ERROR: {rel(f)} のアンカー #{a} に当たる英語のアンカーを渡す")
            head = re.sub(r' hreflang="ja"', "", m["h"] + m["d"] + k + "-en.html" + ("#" + anchors.get(a, a) if a else "") + '"' + m["r"])
            label = re.sub(r" \(in Japanese[^)]*\)", "", m["l"])
            if "linkcard" in m["h"]:
                label = re.sub(r'(linkcard__title">)[^<]*', lambda x: x[1] + html.escape(title, quote=False), label)
                label = label.replace(f"/{k}.html", f"/{k}-en.html")
            elif re.sub(r"<[^>]+>", "", label).strip() != title:
                print(f"リンクの字が題と違う（わざとなら、そのまま）：{rel(f)}  {label[:80]}")
            return f"{head}{label}</a>{m['q']}"
        t = re.sub(r'(?P<h><a\b[^>]*href=")(?P<d>(?:\.\./(?:reader|ai-collab)/|\./)?)' + re.escape(k) + r'\.html(?P<a>#[^"]*)?"(?P<r>[^>]*>)(?P<l>.*?)</a>'
                   r'(?P<q>["”]?)(?: \(in Japanese(?:; under construction)?\)|, in Japanese)?', tag, t, flags=re.S)
        if t != old:
            f.write_text(t, encoding="utf-8")
            print("直した：", rel(f))
        for i, x in enumerate(t.splitlines(), 1):
            if re.search(rf"(?<![\w-]){re.escape(k)}\.html", x):
                print(f"手で見る：{rel(f)}:{i}  {x.strip()[:200]}")


def entry(k: str) -> None:
    title = html.unescape(re.search(r'og:title" content="([^"]*)', pages()[f"{k}-en"][1].read_text(encoding="utf-8")).group(1))
    # 日本語版のひな形の頭に「英語版は無い」とあれば、英語版の名に替える
    tpl = PD / f"scripts/reader-{k}-template.html"
    if tpl.is_file():
        old = tpl.read_text(encoding="utf-8")
        new_ = re.sub(r"英語版は無い(?:（\d{4}-\d{2}-\d{2}）)?", f"英語版は {k}-en.html（{date.today()}）", old, count=1)
        if new_ != old:
            tpl.write_text(new_, encoding="utf-8")
    index, data = PD / "index.html", PD / "src/content/site-data.mjs"
    base = SITE.replace("reader/", pages()[k][2].parent.name + "/")
    h, d = index.read_text(encoding="utf-8"), data.read_text(encoding="utf-8")
    m = re.search(rf'href="\./reader/{re.escape(k)}\.html" data-i18n-key="(shelfItem\.\w+)">', h)
    if m and f"reader/{k}-en.html" not in d:
        key = m[1]
        h = h.replace(m[0], m[0][:-1] + f' data-i18n-href-key="{key}.href">')
        spots = list(re.finditer(rf'^( *)"{re.escape(key)}": "(?:[^"\\]|\\.)*",\n', d, re.M))
        if len(spots) != 2:
            sys.exit(f"ERROR: site-data.mjs の {key} が日英の二つでない")
        ja, en = spots
        d = (d[:ja.end()] + f'{ja[1]}"{key}.href": "./reader/{k}.html",\n' + d[ja.end():en.start()]
             + f'{en[1]}"{key}": {json.dumps(title, ensure_ascii=False)},\n{en[1]}"{key}.href": "./reader/{k}-en.html",\n' + d[en.end():])
        index.write_text(h, encoding="utf-8")
        data.write_text(d, encoding="utf-8")
        print(f"HOME の棚：{key}")
    elif base != SITE:  # AI 協働のノートは、棚の行が英語の題とリンクごと書いてある
        n = re.search(rf'("shelfItem\.\w+": "<a href=\\"\./ai-collab/{re.escape(k)})\.html\\">([^"\\]*) \(in Japanese\)</a>"', d)
        if n:
            d = d.replace(n[0], f'{n[1]}-en.html\\" hreflang=\\"en\\">{html.escape(title, quote=False)}</a>"')
            data.write_text(d, encoding="utf-8")
            print("HOME の棚（AI 協働）")
        else:
            print("手で見る：HOME の英語の棚に、決まった形の行が無い")
        arts = PD / "knowledge/research/reader-shelves/ai-collab-articles.json"
        a = arts.read_text(encoding="utf-8")
        one = f'      "ja": "{k}.html"\n'
        if one in a:
            arts.write_text(a.replace(one, f'      "ja": "{k}.html",\n      "en": "{k}-en.html"\n'), encoding="utf-8")
            print("カードの一覧：ai-collab-articles.json")
    elif not m:
        print("手で見る：HOME の棚に、決まった形の行が無い")
    say = f'"{title}", translated by Claude ({date.today().isoformat()}). The Japanese page may be newer.'
    for name, pat, line in (("llms.txt", rf"- URL: {base}{re.escape(k)}\.html\n(?:- .*\n)+", f"- English version: {base}{k}-en.html — {say}\n"),
                            ("llms-full.txt", rf"(?:URL|Page): {base}{re.escape(k)}\.html\n\n.*", f" English version: {base}{k}-en.html — {say}")):
        p = PD / name
        t = p.read_text(encoding="utf-8")
        m = re.search(pat, t)
        if m and f"{k}-en.html" not in t:
            p.write_text(t[:m.end()] + line + t[m.end():], encoding="utf-8")
            print("足した：", name)
        elif not m:
            print(f"手で見る：{name} に {k} の節が無い")


def build(names: list) -> None:
    b = builder()
    for s, t, o, style in b.PAGES:
        if o.stem in names or o.stem in {f"{n}-en" for n in names}:
            b.build(s, t, o, style)

    def run(*a: str) -> None:
        cmd = ["node", *a] if a[0].endswith(".mjs") else [sys.executable, *a]
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"ERROR: {a[0]}\n{(r.stdout + r.stderr)[-1500:]}")
    for a in (("scripts/release-maps.py",), ("pd/scripts/build-page-summaries.py",), ("pd/scripts/build-search-index.py",), ("pd/scripts/build-home-words.py",),
              ("scripts/build-pages-json.py",), ("scripts/llms-drafts.mjs",), ("scripts/build-sitemaps.mjs",)):
        run(*a)
    print("索引を作り直した。ページの台帳は、終わりに一度 python3 scripts/page-ledger.py")


def main() -> None:
    a = sys.argv[1:]
    if not a or a[0] not in ("new", "relink", "entry", "build", "stamp", "list", "check"):
        sys.exit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == "list":
        return show_list()
    note = rest[rest.index("--note") + 1] if "--note" in rest else ""
    names = [x for x in (rest[:1] if cmd in ("new", "relink", "entry", "stamp") else rest)]
    bad = [n for n in names if n not in pages()]
    if bad or (cmd not in ("check",) and not names):
        sys.exit(f"ERROR: ページの名（拡張子なし）を書く：{'・'.join(bad)}")
    if cmd == "new":
        new(names[0], Path(rest[1]))
    elif cmd == "relink":
        relink(names[0], json.loads(rest[1]) if len(rest) > 1 else {})
    elif cmd == "entry":
        entry(names[0])
    elif cmd == "stamp":
        stamp(names[0], note)
    elif cmd == "build":
        build(names)
    else:
        check(names)


if __name__ == "__main__":
    main()
