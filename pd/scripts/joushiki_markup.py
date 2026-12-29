#!/usr/bin/env python3
"""シリーズ「私の常識を疑ってみる」（pd/joushiki/）の部品を、正本 md の印から組む（2026-12-29）。

決まりは docs/rules/joushiki.md、見た目は pd/src/styles/joushiki.css（表は pd/docs/DESIGN-RULES.md §16a）。印は四つ。

- <!--JO-ROLE:scene-->：章の役。章の `<!--OPEN-->` の次の行に置く。章題の上に、線のアイコンと言葉が出る。
  scene（場面）・study（研究）・view（見方）・fit（合う場面）・answer（今の答え）
- <!--JO-BRANCH:../reader/lack.html#id | 抜粋 | そこで読めること-->：出所の案内（枝）。
  題は行き先のページから読む。抜粋の文と章の id が行き先に無ければ、組むのを止める。
- <!--JO-DOTS:156 | 28 | 絵の説明 | 下の一文-->：全体の中の数を、点の数で見せる図。
- <!--JO-LAYERS:上 / 中 / 下 | 下の一文-->：重なる層の図。

使い方：build-reader-lp.py が、組むときに expand()（pandoc の前）と roles()（章を畳んだあと）を呼ぶ。
        python3 -I pd/scripts/joushiki_markup.py --check … 組んだあとに行き先の文が変わっていないかを見る
"""
import html
import re
import sys
import unicodedata
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
DIR = PD / "joushiki"

ROLES = {
    "scene": ("場面", '<path d="M12 3c1 4 6 6 6 11a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 1-3-1-5 1-9z"/>'),
    "study": ("研究", '<circle cx="10" cy="10" r="6"/><path d="M15 15l6 6"/>'),
    "view": ("見方", '<path d="M2 12s4-6 10-6 10 6 10 6-4 6-10 6S2 12 2 12z"/><circle cx="12" cy="12" r="2.5"/>'),
    "fit": ("合う場面", '<path d="M12 4v16M5 20h14M4 8h16M4 8l-2 6h5zM20 8l-3 6h5z"/>'),
    "answer": ("今の答え", '<path d="M4 5h16v11H11l-5 4v-4H4z"/>'),
}


def e(s: str) -> str:
    return html.escape(s, quote=True)


def plain(s: str) -> str:
    """照らすための字：タグと空白を外し、字の形をそろえる。"""
    s = re.sub(r"<(script|style)\b.*?</\1>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", s))


def target(href: str, quote: str) -> str:
    """行き先のページの題を返す。ページ・章・抜粋のどれかが無ければ、わけを添えて止める。"""
    name, _, anchor = href.partition("#")
    path = (DIR / name).resolve()
    if not path.exists():
        raise ValueError(f"枝の行き先が無い（{href}）")
    page = path.read_text(encoding="utf-8")
    if anchor and f'id="{anchor}"' not in page:
        raise ValueError(f"枝の行き先に、その章が無い（{href}）")
    if plain(quote) not in plain(page):
        raise ValueError(f"枝の抜粋が、行き先の文に無い（{href}・「{quote}」）")
    m = re.search(r'<meta property="og:title" content="([^"]+)"', page)
    if not m:
        raise ValueError(f"枝の行き先に og:title が無い（{href}）")
    return re.split(r" — |：", html.unescape(m.group(1)))[0].strip()


def parts(mark: str, n: int, what: str) -> "list[str]":
    p = [x.strip() for x in mark.split("|")]
    if len(p) != n or not all(p):
        sys.exit(f"ERROR: {what} の印は「|」で {n} つに分けて書く（{mark}）")
    return p


def branch(m: "re.Match") -> str:
    href, quote, note = parts(m.group(1), 3, "JO-BRANCH")
    try:
        title = target(href, quote)
    except ValueError as err:
        sys.exit(f"ERROR: {err}")
    return (f'<aside class="jo-branch" aria-label="このサイトの出所"><p class="jo-branch__quote">{e(quote)}</p>'
            f'<p class="jo-branch__to"><a href="{e(href)}">{e(title)}</a><span>{e(note)}</span></p></aside>')


def dots(m: "re.Match") -> str:
    total, on, alt, cap = parts(m.group(1), 4, "JO-DOTS")
    total, on, cols, step = int(total), int(on), 26, 10
    rows = -(-total // cols)

    def path(a: int, b: int) -> str:
        return "".join(f"M{i % cols * step + 4.5} {i // cols * step + 4.5}h0" for i in range(a, b))
    return (f'<figure class="jo-figure"><svg class="jo-dots" viewBox="0 0 {cols * step} {rows * step}" role="img" aria-label="{e(alt)}">'
            f'<path class="jo-dots__rest" d="{path(on, total)}"/><path class="jo-dots__on" d="{path(0, on)}"/></svg>'
            f"<figcaption>{e(cap)}</figcaption></figure>")


def layers(m: "re.Match") -> str:
    names, cap = parts(m.group(1), 2, "JO-LAYERS")
    rows = "".join(f"<li>{e(x.strip())}</li>" for x in names.split("/"))
    return f'<figure class="jo-figure"><ol class="jo-layers">{rows}</ol><figcaption>{e(cap)}</figcaption></figure>'


def expand(md: str) -> str:
    """pandoc に渡す前の本文で、枝と図の印を部品に替える。"""
    for name, make in (("BRANCH", branch), ("DOTS", dots), ("LAYERS", layers)):
        md = re.sub(rf"<!--JO-{name}:(.+?)-->", make, md, flags=re.S)
    return md


def roles(page: str) -> str:
    """章を畳んだあとの HTML で、章の役を章題の上に出す。目次には題を主に、役を添えて出す（data-title・data-sub）。"""
    def put(m: "re.Match") -> str:
        if m.group(3) not in ROLES:
            sys.exit(f"ERROR: 章の役は {'・'.join(ROLES)} のどれか（{m.group(3)}）")
        word, icon = ROLES[m.group(3)]
        title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        return (f'<summary data-title="{e(title)}" data-sub="{word}"><span class="jo-role">'
                f'<svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg>{word}</span>{m.group(1)}</summary>{m.group(2)}')
    page = re.sub(r'<summary>(<h2 class="sec-h2">.*?)</summary>(<div class="secbody">\s*)<!--JO-ROLE:(\w+)-->', put, page, flags=re.S)
    if "<!--JO-ROLE" in page:
        sys.exit("ERROR: 章の役の印 <!--JO-ROLE:…--> は、章の <!--OPEN--> の次の行に置く")
    return page


BRANCH = re.compile(r'<aside class="jo-branch"[^>]*><p class="jo-branch__quote">(.*?)</p><p class="jo-branch__to"><a href="([^"]+)">(.*?)</a>', re.S)


def branches(page: str) -> "list[tuple[str, str, str]]":
    """組んだページの枝を [(抜粋, 行き先, 題)] で返す。目次のカードも、これで「たどれるページ」を出す。"""
    return [tuple(html.unescape(x) for x in m) for m in BRANCH.findall(page)]


def check() -> int:
    bad = 0
    for path in sorted(DIR.glob("*.html")):
        for quote, href, title in branches(path.read_text(encoding="utf-8")):
            try:
                if target(href, quote) != title:
                    raise ValueError(f"枝の題が、行き先の今の題と違う（{href}・{title}）")
            except ValueError as err:
                print(f"NG: {path.name}：{err}")
                bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(check())
