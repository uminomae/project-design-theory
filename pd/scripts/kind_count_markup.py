"""ナレッジタイプの数・図・表を、各ページの head の印から組む（2026-12-23）。build-reader-lp.py の build() が、pandoc の前に呼ぶ。

- 正本はページの head の印 pd-knowledge-type（層 2 の働き）と pd-knowledge-place（層 1 の置き場）。原稿に数を手で書くと、ページが増えたり分かれたりするたびに古くなる。
- <!--KIND-LEAD-->：今の答えの数。<!--KIND-FIGURE-->：図。<!--KIND-PLACES-->・<!--KIND-ROLES-->：層ごとの表。<!--KIND-TOTAL-->・<!--KIND-OUTSIDE-->・<!--KIND-OTHER-->：枚数だけ。
- <!--KIND-CROSS-->（英語版は <!--KIND-CROSS-EN-->）：ナレッジタイプと DITA を重ねた数の一行（site-multiview）。範囲は dita_table_markup と同じ、pd・cs・as・ks・blog の日本語の公開ページ。
- ほかの印が数えるのは pd の日本語の公開ページ。対象のファイルは scripts/check-page-kinds.py と同じ。種類の外（転送・404 など）は分けて数え、英語版は日本語版と同じ種類なので数えない。
- 読み替えた図（site-grimoire・site-game-world）も、build-grimoire-figure.py がここの figure() から作る。
- claims()：原稿の地の文が数の言葉（いちばん多い・一割より少ない）で言っていることが、今の印でも成り立つか。scripts/check-page-kinds.py が知らせる。
"""
import importlib.util
import os
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from unlinked_pages import is_held  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
# 層 1（置き場）と層 2（働き）の呼び名と並び（DESIGN-page-kinds.md §4・§4.0）
PLACES = (("説明", "readme"), ("設計の文書", "docs"), ("本体", "src"), ("原典", "vendor"), ("道具", "bin"), ("外", "outside"))
ROLES = (("目次", "map"), ("やり方", "proc"), ("標準ライブラリ", "std-lib"), ("自作ライブラリ", "own-lib"),
         ("外部ライブラリ", "ext-lib"), ("アダプタ", "adapter"), ("テストコード", "test"), ("記録", "log"),
         ("その他", "other"), ("種類の外", "outside"))
LIBS = ("std-lib", "own-lib", "ext-lib")
_N = None
_X = None


def counts():
    """(働きごとの数, 置き場ごとの数, 種類の外を除いた計)"""
    global _N
    if _N is None:
        spec = importlib.util.spec_from_file_location("cpk", REPO / "scripts/check-page-kinds.py")
        cpk = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cpk)
        cwd = os.getcwd()
        fs = cpk.files()  # 中で pd へ移るので、あとで戻す
        os.chdir(cwd)
        k, p = Counter(), Counter()
        for f in fs:
            if f.endswith("-en.html") or is_held("pd/" + f):
                continue
            s = (REPO / "pd" / f).read_text(encoding="utf-8")
            r = cpk.roles(s)
            k[r[0] if len(r) == 1 else "?"] += 1
            p[cpk.place(s)] += 1
        _N = k, p, sum(k.values()) - k["outside"]
    return _N


def libraries():
    k, _, _ = counts()
    return sum(k[x] for x in LIBS)


def lead():
    k, _, total = counts()
    return (f"各ページの印で数えた pd の日本語の公開ページ {total} 枚のうち、ライブラリ〔標準・自作・外部〕は {libraries()} 枚、"
            f"それをつなぐアダプタは {k['adapter']} 枚、やり方は {k['proc']} 枚")


def cross():
    """[(ナレッジタイプ, DITA の型, 中に別の型の節があるか)]。範囲は site-dita と同じ。"""
    global _X
    if _X is None:
        if str(REPO / "pd/scripts") not in sys.path:
            sys.path.insert(0, str(REPO / "pd/scripts"))
        import dita_table_markup
        from page_marks import meta
        _X = [(meta((REPO / rel).read_text(encoding="utf-8"), "pd-knowledge-type"), t, "内側の topic：" in note)
              for rel, t, note in dita_table_markup.pages()]
    return _X


def cross_line():
    x = cross()
    libs = sum(r in LIBS for r, _, _ in x)
    ad = [t for r, t, _ in x if r == "adapter"]

    def part(name, t):
        rs = [r for r, tt, _ in x if tt == t]
        n = sum(r in LIBS for r in rs)
        return f"{name}の {len(rs)} 枚は、{'全部が' if n == len(rs) else f'{n} 枚が'}ライブラリに入ります。"
    return (f"<p>枚数：このサイトの日本語の公開ページ {len(x)} 枚（転送などの種類の外を除く）の印から数えました。ライブラリは {libs} 枚です。"
            f"{part('語の説明', 'pdTerm')}{part('原典の訳', 'pdTranslation')}"
            f"アダプタ {len(ad)} 枚は、DITA では {len(set(ad))} 種類の型に分かれます。中に別の型の節を持つページは {sum(i for *_, i in x)} 枚です。</p>")


def cross_line_en():
    """cross_line() の英語（site-multiview-en）。数えるのは同じ、日本語の公開ページ"""
    x = cross()
    ad = [t for r, t, _ in x if r == "adapter"]

    def part(name, t):
        rs = [r in LIBS for r, tt, _ in x if tt == t]
        return ("Of the {n} pages that are {name}, all are libraries." if all(rs) else "Of the {n} pages that are {name}, {m} are libraries.").format(name=name, n=len(rs), m=sum(rs))
    return "<p>Number of pages: counted from the marks on the {total} public Japanese pages of this site (leaving out what is outside the kinds, such as redirects). There are {libs} library pages, not counting adapters. {part_pdTerm} {part_pdTranslation} The {adapters} adapter pages divide into {types} types in DITA. {inner} pages have sections of another type inside them.</p>".format(
        total=len(x), libs=sum(r in LIBS for r, _, _ in x), part_pdTerm=part("explanations of terms", "pdTerm"),
        part_pdTranslation=part("translations of original texts", "pdTranslation"),
        adapters=len(ad), types=len(set(ad)), inner=sum(i for *_, i in x))


def table(head, rows, n):
    return ('<div class="tablefit ks-stack"><table><tr><th>' + head + "</th><th>印の値</th><th>数</th></tr>"
            + "".join(f"<tr><td>{name}</td><td><code>{v}</code></td><td>{n[v]}</td></tr>" for name, v in rows) + "</table></div>")


def figure():
    k, p, total = counts()
    layer1, layer2 = SVG.split("<!--層 2-->")
    for v in p:
        layer1 = layer1.replace(f"@{v}@", str(p[v]))
    s = layer1 + layer2
    for v, n in {**{v: k[v] for _, v in ROLES}, "libs": libraries() + k["adapter"], "total": total}.items():
        s = s.replace(f"@{v}@", str(n))
    if "@" in s:
        raise SystemExit("ERROR: ナレッジタイプの図に、数の入らない目印が残った（kind_count_markup.py）")
    return s.replace(">\n<", "><").strip()


def claims():
    """原稿が言葉で言っていることのうち、今の印では成り立たないもの。"""
    k, _, total = counts()
    out = []
    if libraries() * 2 <= total:
        out.append(f"「ライブラリがいちばん多い」：ライブラリが半分を超えない（{libraries()}／{total} 枚）")
    if k["proc"] * 10 >= total:
        out.append(f"「やり方は一割より少ない」：やり方が一割に届いた（{k['proc']}／{total} 枚）")
    x = cross()
    for name, t in (("語の説明", "pdTerm"), ("原典の訳", "pdTranslation")):
        n = sum(tt == t and r not in LIBS for r, tt, _ in x)
        if n:
            out.append(f"「{name}に当たるページは、ライブラリに入る」：ライブラリでないものが {n} 枚")
    top = {t for t, _ in Counter(t for _, t, _ in x).most_common(3)}
    if top != {"pdTerm", "pdTranslation", "pdInquiry"}:
        out.append("「語の説明・原典の訳・問いを立てて探る型が多い」：多い三つの型が " + "・".join(sorted(top)))
    if len({t for r, t, _ in x if r == "adapter"}) < 3:
        out.append("「アダプタは DITA ではいくつもの型に分かれる」：二つ以下になった")
    return out


def expand(body_md):
    """印を数・図・表に置き換える。印が無ければそのまま返す。"""
    if "<!--KIND-" not in body_md:
        return body_md
    from markup_en import english  # 英語版の印（-EN）
    body_md = english(body_md, "KIND", expand)
    k, p, total = counts()
    for name, value in (("LEAD", lead), ("FIGURE", figure), ("PLACES", lambda: table("置き場", PLACES, p)),
                        ("ROLES", lambda: table("ナレッジタイプ", ROLES, k)), ("TOTAL", lambda: str(total)),
                        ("OUTSIDE", lambda: str(k["outside"])), ("OTHER", lambda: str(k["other"])), ("CROSS", cross_line), ("CROSS-EN", cross_line_en)):
        if f"<!--KIND-{name}-->" in body_md:
            body_md = body_md.replace(f"<!--KIND-{name}-->", value())
    if "<!--KIND-" in body_md:
        raise SystemExit("ERROR: 知らない KIND の印がある（kind_count_markup.py）")
    return body_md


# 図の形。@印の値@ に数が入る。層 1 と層 2 は同じ値の名（outside）を持つので、<!--層 2--> で分ける
SVG = """<svg viewBox="0 0 960 665" role="img" aria-label="ナレッジタイプの二つの層。層 1 は置き場（説明・設計の文書・本体・原典・道具・外）、層 2 は働き。やり方 @proc@ 枚が、標準・自作・外部・アダプタのライブラリ @libs@ 枚を呼ぶ形を描いた図" xmlns="http://www.w3.org/2000/svg" style="max-width:100%;height:auto;color:inherit;font-family:inherit">
<defs>
<marker id="ahK" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L10,5 L0,10 z" fill="currentColor"/>
</marker>
</defs>
<text x="30" y="34" text-anchor="start" font-size="12" fill="currentColor" font-weight="700">層 1　置き場：サイトのどの部分か</text>
<rect x="30.0" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="101.0" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">説明　@readme@</text>
<text x="101.0" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[readme]　README</text>
<rect x="181.6" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="252.6" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">設計の文書　@docs@</text>
<text x="252.6" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[docs]　docs/</text>
<rect x="333.2" y="44" width="142" height="48" rx="6" style="fill:var(--gold)" fill-opacity=".14" stroke="currentColor" stroke-width="2.2"/>
<text x="404.2" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">本体　@src@</text>
<text x="404.2" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[src]　src/</text>
<rect x="484.8" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="555.8" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">原典　@vendor@</text>
<text x="555.8" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[vendor]　vendor/</text>
<rect x="636.4" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="707.4" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">道具　@bin@</text>
<text x="707.4" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[bin]　bin/</text>
<rect x="788.0" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4" stroke-dasharray="6 4"/>
<text x="859.0" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">外　@outside@</text>
<text x="859.0" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[outside]　転送</text>
<!--層 2--><text x="30" y="130" text-anchor="start" font-size="12" fill="currentColor" font-weight="700">層 2　働き：その置き場の中で、何をするか（数は、どの置き場のページも入れた計）</text>
<rect x="355" y="142" width="250" height="66" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="480.0" y="162" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">目次　@map@</text>
<text x="480.0" y="178" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[map]　index</text>
<text x="480.0" y="194" text-anchor="middle" font-size="11" fill="currentColor">中の部品をまとめて見せる窓口</text>
<rect x="355" y="248" width="250" height="66" rx="6" style="fill:var(--gold)" fill-opacity=".14" stroke="currentColor" stroke-width="2.2"/>
<text x="480.0" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">やり方　@proc@</text>
<text x="480.0" y="284" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[proc]　src/ の関数</text>
<text x="480.0" y="300" text-anchor="middle" font-size="11" fill="currentColor">手順が書いてある</text>
<path d="M480,208 L480,246" fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahK)"/>
<text x="520" y="232" text-anchor="middle" font-size="10" fill="currentColor">案内する</text>
<path d="M480,314 L480,346" fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahK)"/>
<text x="505" y="334" text-anchor="middle" font-size="10" fill="currentColor">呼ぶ</text>
<rect x="30" y="350" width="900" height="150" rx="10" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/>
<text x="50" y="370" text-anchor="start" font-size="12" fill="currentColor" font-weight="700">ライブラリ　@libs@（語の意味を書く。手順は書かない）</text>
<rect x="50" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="150.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">標準　@std-lib@</text>
<text x="150.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[std-lib]　標準ライブラリ</text>
<text x="150.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">一般の語の意味</text>
<rect x="270" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="370.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">自作　@own-lib@</text>
<text x="370.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[own-lib]　lib/</text>
<text x="370.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">このサイトが立てた語・</text>
<text x="370.0" y="453" text-anchor="middle" font-size="11" fill="currentColor">見立て・仮説</text>
<rect x="490" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="590.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">外部　@ext-lib@</text>
<text x="590.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[ext-lib]　サードパーティ</text>
<text x="590.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">外の論の訳・写しと、</text>
<text x="590.0" y="453" text-anchor="middle" font-size="11" fill="currentColor">外の論の語の概念ページ</text>
<rect x="710" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="810.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">アダプタ　@adapter@</text>
<text x="810.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[adapter]　adapters/</text>
<text x="810.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">外の論や一般の語を、</text>
<text x="810.0" y="453" text-anchor="middle" font-size="11" fill="currentColor">このサイトの切り口へつなぐ</text>
<rect x="40" y="535" width="250" height="52" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="165.0" y="555" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">テストコード　@test@</text>
<text x="165.0" y="571" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[test]　tests/</text>
<rect x="355" y="535" width="250" height="52" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/>
<text x="480.0" y="555" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">記録　@log@</text>
<text x="480.0" y="571" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[log]　logs/</text>
<rect x="670" y="535" width="250" height="52" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4" stroke-dasharray="6 4"/>
<text x="795.0" y="555" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">種類の外　@outside@</text>
<text x="795.0" y="571" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[outside]　転送</text>
<text x="165" y="603" text-anchor="middle" font-size="10" fill="currentColor">使う前の条件・当てる問い・取り違え</text>
<text x="480" y="603" text-anchor="middle" font-size="10" fill="currentColor">体験・作業・読書のログ</text>
<text x="795" y="603" text-anchor="middle" font-size="10" fill="currentColor">転送・404 など（層 1 の外と組）</text>
<text x="480" y="632" text-anchor="middle" font-size="10" fill="currentColor" opacity=".75">数は各ページの head の印から数えた、pd の日本語の公開ページ @total@ 枚。ほかに種類の外が @outside@ 枚。その他は @other@ 枚</text>
<text x="480" y="652" text-anchor="middle" font-size="10" fill="currentColor" opacity=".75">[ ] の右は、repo の置き場でいえばどこか（イメージのためのたとえ）</text>
</svg>"""
