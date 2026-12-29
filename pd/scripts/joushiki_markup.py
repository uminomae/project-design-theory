#!/usr/bin/env python3
"""シリーズ「私の常識を疑ってみる」（pd/joushiki/）の部品を、正本 md の印から組む（2026-12-29）。

決まりは docs/rules/joushiki.md、見た目は pd/src/styles/joushiki.css（表は pd/docs/DESIGN-RULES.md §16a）。印は五つ。

- <!--JO-ROLE:scene-->：章の役。章の `<!--OPEN-->` の次の行に置く。章題の上に、線のアイコンと言葉が出る。
  scene（場面）・study（研究）・view（見方）・fit（合う場面）・answer（今の答え）
- <!--JO-BRANCH:../reader/lack.html#id | 抜粋 | そこで読めること-->：出所の案内（枝）。
  ページの題と章の題は、行き先から読む。抜粋の文と章の id が行き先に無ければ、組むのを止める。
  近い所がほかにもあれば、「 | 行き先#id | そこで読めること」を後ろに足す（二つまで）。
- <!--JO-DOTS:156 | 28 | 絵の説明 | 下の一文-->：全体の中の数を、点の数で見せる図。
  同じ全体で二つの組を比べるときは <!--JO-DOTS:100 | 14 | 一つめの札 | 2 | 二つめの札 | 下の一文-->。
- <!--JO-LAYERS:上 / 中 / 下 | 下の一文-->：重なる層の図。
- <!--JO-WELL:絵の説明 | 下の一文-->：動かない中心がくぼみをつくり、まわりのものがその形に沿って回る図。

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


def chapter(page: str, anchor: str) -> str:
    """id の指す章の題。id が見出し・畳み・章の枠ならその題、段落の中の印なら、その段落が入っている章の題。"""
    def text(s: str) -> str:
        return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
    m = re.search(rf'<(\w+)\b[^>]*\bid="{re.escape(anchor)}"', page)
    head = r"<(h[1-4])\b[^>]*>(.*?)</\1>"
    if m.group(1) == "details":
        return text(re.search(r"<summary\b[^>]*>(.*?)</summary>", page[m.start():], re.S).group(1))
    if m.group(1) in ("section", "h1", "h2", "h3", "h4"):
        return text(re.search(head, page[m.start():], re.S).group(2))
    return text(re.findall(head, page[:m.start()], re.S)[-1][1])


def target(href: str, quote: str = "") -> "tuple[str, str]":
    """行き先の（ページの題, 章の題）を返す。ページ・章・抜粋のどれかが無ければ、わけを添えて止める。"""
    name, _, anchor = href.partition("#")
    path = ((PD.parent if name.startswith("../ks/") else DIR) / (name[3:] if name.startswith("../ks/") else name)).resolve()
    if not path.exists():
        raise ValueError(f"枝の行き先が無い（{href}）")
    page = path.read_text(encoding="utf-8")
    if not anchor:
        raise ValueError(f"枝の行き先は、章の id まで書く（{href}）")
    if f'id="{anchor}"' not in page:
        raise ValueError(f"枝の行き先に、その章が無い（{href}）")
    if plain(quote) not in plain(page):
        raise ValueError(f"枝の抜粋が、行き先の文に無い（{href}・「{quote}」）")
    m = re.search(r'<meta property="og:title" content="([^"]+)"', page)
    if not m:
        raise ValueError(f"枝の行き先に og:title が無い（{href}）")
    return re.split(r" — |(?<!^Love駆動開発)：", html.unescape(m.group(1)))[0].strip(), re.sub(r"(?<=.{4}) — .*", "", chapter(page, anchor))


def parts(mark: str, n: int, what: str) -> "list[str]":
    p = [x.strip() for x in mark.split("|")]
    if len(p) != n or not all(p):
        sys.exit(f"ERROR: {what} の印は「|」で {n} つに分けて書く（{mark}）")
    return p


def branch(m: "re.Match") -> str:
    n = m.group(1).count("|") + 1
    if n not in (3, 5, 7):
        sys.exit(f"ERROR: JO-BRANCH の印は、行き先・抜粋・一行の三つと、足す行き先と一行の組（二つまで）で書く（{m.group(1)}）")
    href, quote, note, *more = parts(m.group(1), n, "JO-BRANCH")
    try:
        page, title = target(href, quote)
        rows = [(h, x, *target(h)) for h, x in zip(more[::2], more[1::2])]
    except ValueError as err:
        sys.exit(f"ERROR: {err}")
    out = (f'<aside class="jo-branch" aria-label="このサイトの出所"><p class="jo-branch__quote">{e(quote)}</p>'
           f'<p class="jo-branch__to"><b>{e(page)}</b><a href="{e(href)}">{e(title)}</a><span>{e(note)}</span></p>')
    if rows:
        out += '<ul class="jo-branch__more">' + "".join(
            f'<li><b>{e(p)}</b><a href="{e(h)}">{e(t)}</a><span>{e(x)}</span></li>' for h, x, p, t in rows) + "</ul>"
    return out + "</aside>"


def dots(m: "re.Match") -> str:
    pair = m.group(1).count("|") == 5
    total, *sets, cap = parts(m.group(1), 6 if pair else 4, "JO-DOTS")
    total, cols, step = int(total), 25 if int(total) % 25 == 0 else 26, 10
    rows = -(-total // cols)

    def path(a: int, b: int) -> str:
        return "".join(f"M{i % cols * step + 4.5} {i // cols * step + 4.5}h0" for i in range(a, b))
    body = "".join(
        (f'<p class="jo-dots__name">{e(name)}</p>' if pair else "")
        + f'<svg class="jo-dots" viewBox="0 0 {cols * step} {rows * step}" role="img" aria-label="{e(name)}">'
        f'<path class="jo-dots__rest" d="{path(int(on), total)}"/><path class="jo-dots__on" d="{path(0, int(on))}"/></svg>'
        for on, name in zip(sets[::2], sets[1::2]))
    return f'<figure class="jo-figure">{body}<figcaption>{e(cap)}</figcaption></figure>'


def layers(m: "re.Match") -> str:
    names, cap = parts(m.group(1), 2, "JO-LAYERS")
    rows = "".join(f"<li>{e(x.strip())}</li>" for x in names.split("/"))
    return f'<figure class="jo-figure"><ol class="jo-layers">{rows}</ol><figcaption>{e(cap)}</figcaption></figure>'


# くぼみの線。共有画像（share_ogp.py）も、同じ線を大きくして描く
WELL = "M4 16C92 18 130 34 146 80Q160 106 174 80C190 34 228 18 316 16"


def well(m: "re.Match") -> str:
    alt, cap = parts(m.group(1), 2, "JO-WELL")
    return (f'<figure class="jo-figure"><svg class="jo-well" viewBox="0 0 320 104" role="img" aria-label="{e(alt)}">'
            f'<path class="jo-well__line" d="{WELL}"/><ellipse class="jo-well__orbit" cx="160" cy="30" rx="58" ry="9"/>'
            '<circle class="jo-well__center" cx="160" cy="80" r="9"/>'
            '<circle class="jo-well__body" cx="102" cy="30" r="4"/><circle class="jo-well__body" cx="196" cy="37" r="4"/></svg>'
            f"<figcaption>{e(cap)}</figcaption></figure>")


def expand(md: str) -> str:
    """pandoc に渡す前の本文で、枝と図の印を部品に替える。"""
    for name, make in (("BRANCH", branch), ("DOTS", dots), ("LAYERS", layers), ("WELL", well)):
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


BRANCH = re.compile(r'<aside class="jo-branch"[^>]*><p class="jo-branch__quote">(.*?)</p><p class="jo-branch__to"><b>(.*?)</b><a href="([^"]+)">(.*?)</a>', re.S)
MORE = re.compile(r'<li><b>(.*?)</b><a href="([^"]+)">(.*?)</a>', re.S)


def branches(page: str) -> "list[tuple[str, str, str]]":
    """組んだページの枝を [(抜粋, 行き先, ページの題, 章の題)] で返す。足した行き先の抜粋は空。目次のカードも、これで「たどれるページ」を出す。"""
    out = []
    for aside in re.findall(r'<aside class="jo-branch".*?</aside>', page, re.S):
        out += [(q, h, p, t) for q, p, h, t in BRANCH.findall(aside)] + [("", h, p, t) for p, h, t in MORE.findall(aside)]
    return [tuple(html.unescape(x) for x in r) for r in out]


def check() -> int:
    bad = 0
    for path in sorted(DIR.glob("*.html")):
        for quote, href, page, title in branches(path.read_text(encoding="utf-8")):
            try:
                if target(href, quote) != (page, title):
                    raise ValueError(f"枝の題が、行き先の今の題と違う（{href}・{title}）")
            except ValueError as err:
                print(f"NG: {path.name}：{err}")
                bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(check())
