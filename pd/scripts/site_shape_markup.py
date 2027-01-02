"""C4 と UML の見方のページの数・図・一覧を、公開の HTML から組む（2026-12-23）。build-reader-lp.py の build() が、pandoc の前に呼ぶ。

- 範囲は HOME・読み物・AI協働のノート・原典の訳の公開の HTML（日本語と英語版。読み物の中に残した転送を含む）。
- 種類は head の印 pd-knowledge-type、部品は読み込む JavaScript、原稿から作るかは帯の「正本」のリンク先、リンクは <body> の中の .html への href から読む。
- 分類の決め手は設計書 DESIGN-page-kinds.md §3（C4）・§8.3（UML）。
- 印は <!--C4-…--> と <!--UMLN-…-->。印と中身の対応は expand() の表にある。
- claims()：原稿の地の文が言葉で言っていることが、今の中身でも成り立つか。scripts/check-page-kinds.py が知らせる。
"""
import html
import importlib.util
import json
import os
import posixpath
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from unlinked_pages import UNLINKED  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
KINDS = (("目次", "map"), ("やり方", "proc"), ("標準ライブラリ", "std-lib"), ("自作ライブラリ", "own-lib"),
         ("外部ライブラリ", "ext-lib"), ("アダプタ", "adapter"), ("テストコード", "test"), ("記録", "log"),
         ("その他", "other"), ("種類の外", "outside"))
KIND_NAME = {v: n for n, v in KINDS}
# どのページも読み込む共通の部品（目次・検索・流れ・小窓・中身の呼び出し）と、HOME の土台
COMMON = {"reader-menu", "reader-app", "reader-flow", "reader-peek", "reader-import", "app"}
RUN = {"reader-microworlds", "reader-run", "reader-quiz", "reader-gravity-love"}
SCREEN = {"reader-screener"}
PICK = {"article-cards", "entry-filter", "skill-finder", "reader-release-map"}
# 入口は設計書 §8.3 が決めた一覧
ENTRY = ("index.html", "reader/about.html", "reader/glossary.html", "reader/susumekata.html", "reader/psyche-asis-summary.html")
FACES = (("ファイル", ("derive", "run", "draw", "redirect")), ("使われ方", ("package", "entry", "measure", "pick")),
         ("ページどうし", ("import", "depend", "en", "tr", "refine")))
LABEL = {
    "derive": "Artifact «Document» ＋ «Derive»：正本の原稿から作る文書", "run": "Usage → «Script»：動かして確かめる",
    "draw": "Usage → «Script»：図を描く", "redirect": "Deployment の転送", "package": "Package（目次）",
    "entry": "UseCase の起点（入口）", "measure": "UseCase「自分を測る」", "pick": "UseCase「束から選ぶ」",
    "import": "Usage：中身を呼んで組む", "depend": "Dependency の行き先", "en": "Abstraction «Trace»：英語版",
    "tr": "Abstraction «Trace»：訳", "refine": "Abstraction «Refine»：やさしく読む・まとめ"}
HOW = {
    "derive": "正本の原稿と雛形から作る", "run": "触る・動かすコードを読み込む", "draw": "ページだけの図のコードを読み込む",
    "redirect": "今までの URL から送る", "package": "ナレッジタイプが目次のページ",
    "entry": "HOME・このサイトについて・用語集・概論・心の現状分析手法のまとめ（＋llms.txt）", "measure": "スクリーナー",
    "pick": "カードや升目を絞り込む", "import": "小窓で呼ぶ側", "depend": "ほかのページが語の意味を頼る概念ページ", "en": "<code>-en</code>",
    "tr": "<code>translations/</code>", "refine": "<code>-hs</code>・<code>-summary</code>"}
MARKS = ("class", "operations", "interface", "tests", "results", "instances")  # 論の概念の UML の印（設計書 §8.1）
# component の図の矢：(から, へ): (線, 数の字の x, y, 寄せ)。箱の位置は READER-site-c4.md の SVG にある
ARROWS = {
    ("map", "std-lib"): ("465,128 465,240", 455, 190, "end"), ("std-lib", "map"): ("515,240 515,128", 525, 190, "start"),
    ("test", "std-lib"): ("700,280 580,280", 640, 272, "middle"), ("adapter", "std-lib"): ("480,410 480,318", 490, 370, "start"),
    ("own-lib", "std-lib"): ("730,128 560,240", 640, 178, "end"), ("std-lib", "own-lib"): ("590,240 760,128", 690, 196, "start"),
    ("map", "ext-lib"): ("380,78 260,78", 320, 70, "middle"), ("ext-lib", "map"): ("260,108 380,108", 320, 124, "middle"),
    ("map", "own-lib"): ("580,78 700,78", 640, 70, "middle"), ("own-lib", "map"): ("700,108 580,108", 640, 124, "middle"),
    ("proc", "std-lib"): ("260,280 380,280", 320, 272, "middle"), ("proc", "map"): ("230,240 410,128", 314, 180, "end"),
    ("test", "own-lib"): ("800,240 800,128", 810, 190, "start"),
    ("proc", "own-lib"): ("160,240 160,150 770,150 770,128", 320, 144, "middle"),
    ("log", "std-lib"): ("135,410 135,350 420,350 420,318", 280, 344, "middle"),
    ("adapter", "map"): ("450,410 450,365 345,365 345,185 420,185 420,128", 339, 222, "end"),
    ("adapter", "own-lib"): ("545,410 545,350 660,350 660,218 800,218 800,128", 666, 305, "start")}
TOP = 10  # 多い順に描く矢の数
_P = None


def load(repo=REPO):
    """{pd からの道: {kind, js, derived, title, links}}"""
    spec = importlib.util.spec_from_file_location("cpk", REPO / "scripts/check-page-kinds.py")
    cpk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cpk)
    if repo == REPO:
        cwd = os.getcwd()
        fs = cpk.files()  # 中で pd へ移るので、あとで戻す
        os.chdir(cwd)
    else:
        fs = [str(p.relative_to(repo / "pd")) for p in sorted((repo / "pd").rglob("*.html"))]
    fs = [f for f in fs if (f == "index.html" or f.split("/")[0] in ("reader", "ai-collab", "joushiki", "translations")) and "/archive/" not in f]
    pages = {}
    for f in fs:
        s = (repo / "pd" / f).read_text(encoding="utf-8")
        body = re.sub(r"<!--.*?-->", "", re.sub(r"<head\b.*?</head>", "", s, flags=re.S), flags=re.S)
        links = set()
        for h in re.findall(r'<a\b[^>]*?\shref="([^"#?]+\.html)', body):
            h = h.replace("https://uminomae.github.io/project-design-theory/", "/")
            if "://" in h:
                continue
            links.add(h[1:] if h.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(f), h)))
        k = cpk.roles(s)
        t = re.search(r"<title>(.*?)</title>", s, re.S)
        pages[f] = {"kind": k[0] if len(k) == 1 else "?", "title": html.unescape(re.sub(r"\s*\|\s*(Project Design|プロジェクトデザイン|pjdhiro)\s*$", "", t[1].strip())) if t else f,
                    "js": sorted(set(re.findall(r'<script[^>]*\bsrc="[^"]*?([\w-]+)\.m?js', s))), "links": links - {f}, "src": s}
    return pages


def pages():
    global _P
    if _P is None:
        _P = load()
    return _P


def source(p):
    """帯の「正本」のリンク先。無ければ空。"""
    m = re.search(r'(?:正本：|Source:\s*)<a href="https://github\.com/uminomae/project-design-theory/blob/[^/"]+/([^"#?]+)"', p["src"])
    return m[1] if m else ""


def derived(f, p):
    return source(p) not in ("", "pd/" + f)


def own_js(p):
    return [j for j in p["js"] if j not in COMMON]


def links():
    P = pages()
    return Counter((p["kind"], P[t]["kind"]) for p in P.values() for t in p["links"] if t in P)


def across():
    """種類をまたぐリンクを、多い順に。"""
    return sorted(((n, a, b) for (a, b), n in links().items() if a != b), key=lambda x: (-x[0], x[1], x[2]))


def drawn():
    return [(n, a, b) for n, a, b in across()[:TOP] if (a, b) in ARROWS]


def concepts():
    out = set()

    def walk(o):
        if isinstance(o, dict):
            if o.get("type") == "concept" and o.get("html"):
                out.add(re.sub(r"^pd/", "", o["html"]))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(json.loads((REPO / "pd/knowledge/research/concept-pages/concept-pages.json").read_text(encoding="utf-8")))
    return out


def faces():
    """{道: 当たる分類の列}（設計書 §8.3 の決め手）"""
    con, out = concepts(), {}
    for f, p in pages().items():
        js, stem = set(p["js"]), f[:-5]
        hit = {"derive": derived(f, p), "run": js & RUN, "draw": set(own_js(p)) - RUN - SCREEN - PICK, "redirect": p["kind"] == "outside",
               "package": p["kind"] == "map", "entry": f in ENTRY, "measure": js & SCREEN, "pick": js & PICK,
               "import": "reader-import" in js, "depend": f in con, "en": stem.endswith("-en"), "tr": f.startswith("translations/"),
               "refine": stem.endswith(("-hs", "-summary"))}
        out[f] = [k for k in LABEL if hit[k]]
    return out


def marked():
    """{UML の印の種類: 日本語のページ}。印は正本の md にある。"""
    out = {k: [] for k in MARKS}
    for f, p in pages().items():
        src = source(p)
        if not src.endswith(".md") or f.endswith("-en.html") or not (REPO / src).exists():
            continue
        t = (REPO / src).read_text(encoding="utf-8")
        for k in MARKS:
            if re.search(rf"<!--\s*UML:{k}\b", t):
                out[k].append(f)
    return out


def esc(s):
    return html.escape(s, quote=False)


def stem(f):
    return f"<code>{posixpath.basename(f)[:-5]}</code>"


def table(head, rows):
    return ('<div class="tablefit ks-stack"><table><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")


def scope():
    P = pages()
    en = sum(f.endswith("-en.html") for f in P)
    return (f"数は、この HTML を作ったときのファイルから数えています。範囲は、HOME・読み物・AI協働のノート・原典の訳の公開の HTML {len(P)} 枚"
            f"（日本語 {len(P) - en} 枚・英語版 {en} 枚。転送の {sum(p['kind'] == 'outside' for p in P.values())} 枚を含み、しまったページと cs・as・ks・blog は入れない）です。")


# ---- C4 ----
def c4_arrows():
    return "".join(
        f'<polyline points="{ARROWS[a, b][0]}" fill="none" stroke="currentColor" stroke-width="{0.95 + n * .006:.1f}" marker-end="url(#ah3)"/>'
        f'<text x="{ARROWS[a, b][1]}" y="{ARROWS[a, b][2]}" text-anchor="{ARROWS[a, b][3]}" font-size="11" fill="currentColor">{n}</text>'
        for n, a, b in drawn())


def c4_matrix():
    # 行の頭も td にする。th にすると、スマホで縦に積むとき、列の名が一つずつずれて付く
    m = links()
    return table(["から＼へ"] + [n for n, _ in KINDS], [[f"<b>{n}</b>"] + [m[a, b] or "" for _, b in KINDS] for n, a in KINDS])


def c4_rest():
    """ブラウザのアプリ・作る script に当たらないページ。"""
    P = pages()
    names = lambda fs: "・".join("HOME" if f == "index.html" else stem(f) for f in fs)
    noapp = [f for f, p in P.items() if not p["js"]]
    hand = [f for f, p in P.items() if not derived(f, p) and p["kind"] != "outside"]
    red = [f for f, p in P.items() if not derived(f, p) and p["kind"] == "outside"]
    return (f"<p>ブラウザのアプリに当たらないページは {len(noapp)} 枚です（{names(noapp)}）。作る script に当たらないページは、"
            f"HTML を手で書いた {len(hand)} 枚（{names(hand)}）と、転送だけの {len(red)} 枚（{names(red)}）です。</p>")


def c4_js():
    return table(("ページ", "題", "部品", "知識ベースの中の種類"),
                 [(stem(f), esc(p["title"]), "・".join(j + ".js" for j in own_js(p)), KIND_NAME[p["kind"]]) for f, p in pages().items() if own_js(p)])


def c4_all():
    return table(("ページ", "container", "component"),
                 [(f"<code>{f}</code>", "知識ベース" + ("・ブラウザのアプリ" if p["js"] else "") + ("・作る script が作る" if derived(f, p) else ""),
                   "種類：" + KIND_NAME[p["kind"]] + ("・ページだけの部品" if own_js(p) else "")) for f, p in pages().items()])


# ---- UML ----
def uml_count(k):
    return sum(k in v for v in faces().values())


def moved():
    return len(list((REPO / "pd/redirects/reader").glob("*.html")))


def uml_n(k):
    n = uml_count(k)
    return {"redirect": f"{n} ＋ 今までの URL の転送ページ {moved()} 枚（一群）", "entry": f"{n} ＋ llms.txt"}.get(k, str(n))


def uml_counts():
    rows = [(face, LABEL[k], HOW[k], uml_n(k)) for face, ks in FACES for k in ks]
    return table(("面", "分類", "当たるページ", "数"), rows + [("ページどうし", "Abstraction «Refine»：wiki", "wiki の一群", "1 群")])


def uml_overlap():
    F = faces()
    n = Counter(1 + any(k in v for k in FACES[1][1]) + any(k in v for k in FACES[2][1]) for v in F.values())
    groups = {}
    for f, v in F.items():
        for _, ks in FACES:
            hit = tuple(k for k in ks if k in v and k != "derive")
            if len(hit) > 1:
                groups.setdefault(hit, []).append("HOME" if f == "index.html" else stem(f))
    return (f"<p>公開の HTML は全部が «Document»（人が読むファイル）です。そのうえで、一枚に何面から分類が当たるかを数えました。一つの面だけ：{n[1]} 枚。二つの面：{n[2]} 枚。三つの面：{n[3]} 枚。"
            "面をまたぐ重なりは、同じページを別の向きから見たものです。</p><p>同じ面の中で二つ以上に当たったページ（«Derive» を除く）：</p>"
            + table(("重なった分類", "ページ"), [("<br>".join(LABEL[k] for k in g), "・".join(fs)) for g, fs in groups.items()])
            + "<p>どれも別の働きを同じページが持つもので、両方を残します。</p>")


def uml_lists():
    P, F = pages(), faces()
    out = []
    for k in LABEL:
        if k == "derive":
            hand = [f for f, v in F.items() if k not in v]
            body = f"<p>当たらないページ：{'、'.join(stem(f) for f in hand)}</p><p>正本の原稿が無く、HTML を手で書いたものと、転送だけのページです。</p>"
        else:
            body = table(("ページ", "題", "ほかに当たる分類"),
                         [(stem(f), esc(P[f]["title"]), "・".join(LABEL[x] for x in v if x not in (k, "derive"))) for f, v in F.items() if k in v])
        out.append(f"<details><summary>{LABEL[k]}（{uml_n(k)}）</summary>{body}</details>")
    return "".join(out)


def uml_all():
    return table(("ページ", "当たる分類"), [(f"<code>{f}</code>", "・".join(LABEL[k] for k in v)) for f, v in faces().items()])


def uml_pages(mark, kind):
    """その印の図のあるページへのリンク。"""
    out = []
    for f in marked()[mark]:
        p, name = pages()[f], posixpath.basename(f)[:-5]
        if p["kind"] != kind:
            continue
        if f == "reader/site-uml.html":
            out.append("このページ（下の「使う標準の印」）")
            continue
        if name in UNLINKED:
            out.append(esc(p["title"]))
            continue
        at = f"#fig-{name}-uml" if f'id="fig-{name}-uml"' in p["src"] else ""
        out.append(f'<a href="{posixpath.relpath(f, "reader")}{at}">{esc(p["title"])}</a>')
    return "・".join(out)


def claims():
    """原稿が言葉で言っていることのうち、今の中身では成り立たないもの。"""
    P, out = pages(), []
    if sum(bool(p["js"]) for p in P.values()) < len(P) * .95:
        out.append("「ブラウザで動く部分は、ほぼ全部のページが持つ」：95% を切った")
    if sum(derived(f, p) for f, p in P.items()) < len(P) * .95:
        out.append("「ほぼ全部のページが、正本の原稿から作られる」：95% を切った")
    into = Counter()
    for n, _, b in across():
        into[b] += n
    if into.most_common(1)[0][0] != "std-lib":
        out.append("「標準ライブラリが真ん中にある」：いちばんリンクを受けるのが別の種類になった")
    lost = [f"{KIND_NAME[a]}→{KIND_NAME[b]}" for _, a, b in across()[:TOP] if (a, b) not in ARROWS]
    if lost:
        out.append("component の図に線の道筋が無い組が、多い順の上位に入った：" + "・".join(lost) + "（site_shape_markup.py の ARROWS に足す）")
    return out


def uml_trunk():
    """論の幹の活動図（uml-trunk/trunk.svg）と、線ごとの根拠の表。正本は trunk.json（設計書 §8.10）"""
    spec = importlib.util.spec_from_file_location("uml_trunk", REPO / "pd/scripts/uml_trunk.py")
    ut = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ut)
    t = ut.load()
    svg = (ut.DIR / "trunk.svg").read_text(encoding="utf-8").replace(ut.SITE, "").replace(' target="_blank" rel="noopener"', ' style="text-decoration:none"')  # 下線は実例と読まれる（§8.11）
    svg = re.sub(r">\s*\n\s*<", "><", svg).strip()
    names = {x["id"]: x["名"] for x in t["部品"]}
    rows = []
    for e in sorted((x for x in [t["全体"], *t["見方"], *t["線"]] if x.get("番号")), key=lambda x: x["番号"]):
        if "から" in e:
            what = f"{names[e['から']]} → {names[e['へ']]}" + (f"：{e['名']}" if e.get("名") else "")
        else:
            what = e["名"]
        src = "<br>".join(f'<a href="{g["page"]}.html#{g["章"]}">{esc(pages()["reader/" + g["page"] + ".html"]["title"])}</a>「{esc(g["語"])}」' for g in e["根拠"])
        if e.get("読みの分"):
            src += f"<br>«{e['固さ']}»：{esc(e['読みの分'])}"
        rows.append((f"{ut.num(e)} {esc(what)}", src))
    return ('<figure id="fig-site-uml-trunk" data-zoom data-zoom-title="論の流れの UML の図" style="max-width:640px;margin-inline:auto">'
            f"{svg}</figure>\n\n<details><summary>詳しく — 線の一本ずつの根拠</summary>{table(('線・見方', '本文の言い回し'), rows)}</details>")


def expand(md):
    """印を数・図・一覧に置き換える。印が無ければそのまま返す。"""
    from markup_en import english  # 英語版の印（-EN）
    md = english(md, "UMLN", expand)
    if not re.search(r"<!--(C4|UMLN)-", md):
        return md
    from markup_en import english  # 英語版の印（-EN）
    md = english(md, "C4", expand)
    P = pages()

    def value(m):
        name, arg = m[1], m[2] or ""
        fixed = {"C4-SCOPE": scope, "C4-ARROWS": c4_arrows, "C4-MATRIX": c4_matrix, "C4-REST": c4_rest, "C4-JS": c4_js, "C4-ALL": c4_all,
                 "C4-N": lambda: len(P), "C4-APP": lambda: sum(bool(p["js"]) for p in P.values()),
                 "C4-OWN": lambda: sum(bool(own_js(p)) for p in P.values()), "C4-SCRIPT": lambda: sum(derived(f, p) for f, p in P.items()),
                 "C4-DRAWN": lambda: len(drawn()), "C4-LEAST": lambda: drawn()[-1][0],
                 "C4-TOP": lambda: "{1}から{2}へが {0} 本".format(across()[0][0], *(KIND_NAME[x] for x in across()[0][1:])),
                 "C4-KINDS": lambda: table(("種類（ナレッジタイプ）", "印", "数"),
                                           [(n, f"<code>{v}</code>", sum(p["kind"] == v for p in P.values())) for n, v in KINDS]),
                 "UMLN-SCOPE": scope, "UMLN-N": lambda: len(P), "UMLN-COUNTS": uml_counts, "UMLN-OVERLAP": uml_overlap,
                 "UMLN-TRUNK": uml_trunk, "UMLN-LISTS": uml_lists, "UMLN-ALL": uml_all,
                 "UMLN-PROC": lambda: sum(p["kind"] == "proc" and not f.endswith("-en.html") for f, p in P.items())}
        if name in fixed and not arg:
            return str(fixed[name]())
        if name == "C4-BOX" and arg in KIND_NAME:
            return f"{sum(p['kind'] == arg for p in P.values())} 枚・同じ種類の中で {links()[arg, arg]} 本"
        if name == "UMLN-FACE" and arg in LABEL:
            return str(uml_count(arg))
        if name == "UMLN-MARK" and arg in MARKS:
            return str(len(marked()[arg]))
        if name == "UMLN-PAGES" and arg.count("/") == 1:
            return uml_pages(*arg.split("/"))
        raise SystemExit(f"ERROR: 知らない印 {m[0]}（site_shape_markup.py）")
    return re.sub(r"<!--((?:C4|UMLN)-[A-Z]+)(?::([\w/-]+))?-->", value, md)
