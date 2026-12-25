"""一つのやり方のページから、サイト全体へのつながりを階層にたどった「フル版」の図を描く（試し 14・2026-12-23）。

印：<!--UML:system 始まりのクラスの名-->。operations の印のあるページに置き、図「（ページ）-uml-full」が受ける。
概略版（「（ページ）-uml」）はそのページの第一の階だけを描く。フル版は、同じ始まりから、つながりの全部をたどる。

- 集めるもの：公開の一覧（pd/pages.json）に載る読み物の正本 md の全部と、その UML の線（uml_model.collect）・本文のリンク。手で並べない。
  UML の印がまだ無いページも入れる。版のページ（-en・-hs・-summary）は元のページに含めて、別に数えない。
- 階：始まりのページから、リンクを何回たどると届くか（向きは問わない）。一枚は、いちばん近い階に一度だけ出す。
- 親：前の階のページのうち、UML の線（印）で結ばれたものを先に、次に本文のリンクの数の多いものを取る。残りの線は、数だけ書く。
- 第一の階は、始まりのページの操作ごとに分ける。操作の向ける先と、本文が小窓で呼ぶ手法も並べる。
- 届かないページは、下に名を並べる。隠さない。
"""
import collections
import html
import json
import posixpath
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://uminomae.github.io/project-design-theory/"
LINK = re.compile(r'(?:href="|\]\()(?:\.\./)*(?:[a-z0-9-]+/)*([a-z0-9-]+)\.html')
MARK = re.compile(r"<!--UML:system (.+?)-->")
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"
KINDS = {"std-lib": ("標準ライブラリ", "#1d4ed8"), "own-lib": ("自作ライブラリ", "#b45309"), "ext-lib": ("外部ライブラリ", "#0891b2"),
         "adapter": ("アダプタ", "#7c3aed"), "proc": ("やり方", "#0f766e"), "test": ("テストコード", "#be123c"), "log": ("記録", "#4d7c0f"),
         "map": ("目次", "#475569")}


from uml_class_marks import wrap  # noqa: E402

def _names(pages):
    """箱に書く題。副題を落とし、落とすと同じになる題どうしは、副題を残す"""
    full = {s: re.split(r" \| ", p["title"] or s)[0].strip() for s, p in pages.items()}
    short = {s: re.split(r" — |：", t)[0].strip() for s, t in full.items()}
    n = collections.Counter(short.values())
    return {s: t if n[short[s]] > 1 else short[s] for s, t in full.items()}


def graph():
    """(ページ, 本文のリンクの数 {(から, へ): 数}, UML の線 {frozenset})"""
    import uml_model
    m = uml_model.collect()
    meta, marked = uml_model.page_meta(), {p["slug"]: p for p in m["pages"]}
    pages = {}
    for f in uml_model.md_files():
        s = uml_model.slug(f)
        if s in meta and not re.search(r"-(en|hs|summary)$", s):
            pages[s] = {**marked.get(s, {}), "slug": s, "md": str(f.relative_to(uml_model.REPO)), "url": meta[s].get("url"),
                        "title": meta[s].get("title"), "knowledgeType": meta[s].get("knowledgeType")}
    n = collections.Counter()
    for s, p in pages.items():
        for q in LINK.findall((uml_model.REPO / p["md"]).read_text(encoding="utf-8")):
            if q in pages and q != s:
                n[(s, q)] += 1
    at = {p["class"]["name"]: s for s, p in pages.items() if p.get("class")}
    uml = set()
    for e in m["edges"]:
        if e.get("resolved"):
            b = e["to"] if e.get("toPage") else at.get(e["to"])
            if b in pages and e["page"] in pages and b != e["page"]:
                uml.add(frozenset((e["page"], b)))
    return pages, n, uml


def tree(start):
    pages, n, uml = graph()
    near = collections.defaultdict(set)
    for a, b in list(n) + [tuple(x) for x in uml]:
        near[a].add(b)
        near[b].add(a)
    level, layers = {start: 0}, [[start]]
    while layers[-1]:
        nxt = sorted({q for s in layers[-1] for q in near[s]} - set(level))
        level.update((q, len(layers)) for q in nxt)
        layers.append(nxt)
    layers.pop()
    kids = collections.defaultdict(list)
    for layer in layers[1:]:
        for q in layer:
            up = [s for s in near[q] if level[s] == level[q] - 1]
            kids[min(up, key=lambda s: (frozenset((s, q)) not in uml, -n[(s, q)] - n[(q, s)], s))].append(q)
    pairs = {frozenset(x) for x in n} | uml
    return pages, kids, layers, uml, len(pairs), sorted(set(pages) - set(level))


def _methods(md):
    """本文が小窓で呼ぶ手法の名（プロジェクト手法の適用条件の一件）"""
    d = json.loads((ROOT / "knowledge/research/method-conditions/method-conditions.json").read_text(encoding="utf-8"))["methods"]
    used = set(re.findall(r"method-conditions\.html#md-([a-z0-9]+)", md))
    return [x["name"] for x in d if x["id"] in used]


def _model(md, start):
    import uml_practice_marks
    pages, kids, layers, uml, pairs, out = tree(start)
    p = uml_practice_marks.parse(md)
    names = _names(pages)

    def node(s):
        ch = [node(q) for q in sorted(kids[s], key=lambda q: (-size(q), q))]
        if s == "method-conditions":
            ch = [("手法", x, None, []) for x in _methods(md)] + ch
        return ("page", names[s], s, ch)

    def size(s):
        return 1 + sum(size(q) for q in kids[s])
    left, groups = set(kids[start]), []
    for name, _, ln in p["ops"]:
        mine = sorted((ln["assoc"] | ln["use"]) & left)
        left -= set(mine)
        groups.append(("操作", name + "()", None, [("先", x, None, []) for x in p["on"].get(name, ("", ""))[0].split(" / ") if x] + [node(q) for q in mine]))
    mine = sorted(set(p["whole"]) & left)
    groups.append(("組", "操作でない章が指すページ", None, [node(q) for q in mine]))
    groups.append(("組", "このページを指すページ", None, [node(q) for q in sorted(left - set(mine))]))
    return pages, [g for g in groups if g[3]], layers, uml, pairs, out, p


def props(md, start):
    pages, _, layers, _, pairs, out, p = _model(md, start)
    names = _names(pages)
    return ["図の種類：つながりの地図（UML の図ではない。ページの UML の印と本文のリンクを、一つのページから階層にたどったもの・フル版）", f"始まり：「{p['class']}」",
            f"読み物：{len(pages)} 枚（うち UML の印を持つもの {sum(bool(x.get('form')) for x in pages.values())} 枚）。届くもの：{sum(map(len, layers)) - 1} 枚（始まりのページを除く）",
            "たどる回数ごとの枚数：" + "・".join(f"{i} 回 {len(x)} 枚" for i, x in enumerate(layers) if i),
            f"ページどうしのつながり：{pairs} 組。図に描く線は、いちばん近い道だけ",
            "どこからも辿れないページ：" + ("・".join(f"「{names[s]}」" for s in out) or "無し"),
            "読み取りの出どころ：system の印と、読み物の正本の印・本文のリンク（pd/scripts/uml_system_map.py が組み立てのたびに描き直す）"]


def draw(md, start):
    pages, groups, layers, uml, pairs, out, p = _model(md, start)
    names = _names(pages)
    e = html.escape
    rh, fs, colw, bw, top = 21, 13, 330, 262, 190
    x0 = 20
    o, y = [], [top]

    def em(s):
        k = sum(1 for c in s if ord(c) < 0x2E80)  # 小数を一字ずつ足さない（uml_class_marks.ems と同じわけ）
        return (len(s) - k) + k * 0.6

    def text(x, yy, s, size=fs, **k):
        at = "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items())
        o.append(f'<text x="{x}" y="{yy:.1f}" font-size="{size:g}"{at}>{e(s)}</text>')

    def place(nd, depth, up=None):
        kind, name, s, ch = nd
        mid = [place(c, depth + 1, s) for c in ch]
        if mid:
            yy = (mid[0][0] + mid[-1][0]) / 2
        else:
            yy, y[0] = y[0], y[0] + rh
        x = x0 + depth * colw
        for cy, strong, c in mid:
            o.append(f'<path d="M{x + bw},{yy:.1f} C{x + bw + 34},{yy:.1f} {x + colw - 34},{cy:.1f} {x + colw},{cy:.1f}" fill="none" stroke="{c}"'
                     + (' stroke-width="1.5"/>' if strong else ' stroke-width="1" stroke-opacity=".55" stroke-dasharray="4 3"/>'))
        color = KINDS.get(pages[s]["knowledgeType"], ("", "#475569"))[1] if s else "#0f766e" if kind == "先" else "#334155"
        big = kind in ("操作", "組")
        h = 30 if big else 17
        while em(name) * 9 > bw - 14:  # 9 の字でも収まらない題は、終わりを「…」にする
            name = name.rstrip("…")[:-1] + "…"
        size = min(16 if big else fs, (bw - 14) / max(em(name), 1))
        if s:
            url = pages[s]["url"] or ""  # cs・ks などのページへも、置いてある所からの道で飛ばす（2026-12-24）
            dst = url.removeprefix(BASE) if url.startswith(BASE) else f"reader/{s}.html"
            href = posixpath.relpath(dst, "reader")
            at = len(o)
        o.append(f'<rect x="{x}" y="{yy - h / 2:.1f}" width="{bw}" height="{h}" rx="{0 if kind == "手法" else 4}" fill="{"#f0fdfa" if kind == "先" else "#ffffff"}" stroke="{color}" stroke-width="{1.8 if big else 1.1}"/>')
        text(x + 7, yy + size * 0.36, name, round(size, 1), fill="#0f172a", **({"font_weight": "bold"} if big else {}))
        if s:
            o[at:] = wrap(href, f"「{names[s]}」のページへ", o[at:])
        return yy, kind in ("操作", "先") or bool(s and (up is None or frozenset((up, s)) in uml)), color
    mids = []
    for g in groups:
        mids.append(place(g, 1))
        y[0] += 16
    H0 = y[0]
    cy = (mids[0][0] + mids[-1][0]) / 2
    for m, _, _ in mids:
        o.append(f'<path d="M{x0 + bw},{cy:.1f} C{x0 + bw + 40},{cy:.1f} {x0 + colw - 40},{m:.1f} {x0 + colw},{m:.1f}" fill="none" stroke="#334155" stroke-width="2"/>')
    o.append(f'<rect x="{x0}" y="{cy - 44:.1f}" width="{bw}" height="88" rx="6" fill="#fff7ed" stroke="#334155" stroke-width="3"/>')
    text(x0 + bw / 2, cy - 4, p["class"], 24, text_anchor="middle", font_weight="bold", fill="#0f172a")
    text(x0 + bw / 2, cy + 24, f"行う人：{p['who']}", 13, text_anchor="middle", fill="#475569")
    depth = len(layers)
    W = x0 + (depth + 1) * colw - (colw - bw) + 20
    reach = sum(map(len, layers)) - 1
    where = f"{reach} 枚" if out else f"ほかの {reach} 枚の全部"
    head = []
    keep, o = o, head
    text(x0, 40, f"「{p['class']}」から、サイト全体へのつながりの地図", 28, font_weight="bold", fill="#0f172a")
    text(x0, 74, f"このサイトの読み物 {len(pages)} 枚のうち、このページからリンクをたどって、{where}に届く。つながりは全部で {pairs} 組あり、線はいちばん近い道だけを描いている。UML の図ではない。", 17, fill="#334155")
    x = x0
    for name, c in KINDS.values():
        o.append(f'<rect x="{x}" y="96" width="18" height="14" rx="3" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
        text(x + 24, 108, name, 14, fill="#334155")
        x += 24 + em(name) * 14 + 24
    o.append(f'<path d="M{x},103 h34" stroke="#334155" stroke-width="1.8"/>')
    text(x + 40, 108, "UML の印で結ぶ線", 14, fill="#334155")
    o.append(f'<path d="M{x + 180},103 h34" stroke="#334155" stroke-width="1.2" stroke-dasharray="4 3"/>')
    text(x + 220, 108, "本文のリンク", 14, fill="#334155")
    for i, layer in enumerate(layers):
        if i:
            text(x0 + (i + 1) * colw + bw / 2, 156, f"{i} 回たどる：{len(layer)} 枚", 16, text_anchor="middle", font_weight="bold", fill="#64748b")
    H = H0 + 20
    if out:
        text(x0, H0 + 30, f"まだ、どこからも辿れないページ {len(out)} 枚：" + "・".join(names[s] for s in out), 15, fill="#c2410c")
        H = H0 + 56
    body = [f'<svg xmlns="http://www.w3.org/2000/svg" class="uml-system" viewBox="0 0 {W} {H:.0f}" font-family="{FONT}" role="img">',
            '<rect width="100%" height="100%" fill="#ffffff"/>'] + head + keep + ["</svg>"]
    return "\n".join(body) + "\n"
