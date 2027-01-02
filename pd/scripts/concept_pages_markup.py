"""概念ページの印を組む（#248・2026-12-07）。build-reader-lp.py の build() が、pandoc の前に呼ぶ。

- <!--CP:部品の id-->：部品の印。正本 md の見出しの直後に置き、穴の表（concept-pages.json）を機械で作る手がかりにする。
  公開の html には出さないので、ここで行ごと消す。
- <!--FIGURE:id-->：図を入れる所の印。図の頼む文と状態は concept-figures.json が正本（md には印だけ）。
  status が live の図だけを、ここで figure に組んで差し込み、none・draft・stale の印は消す（古い図を隠すのは JSON の
  status を stale にするだけ）。JSON に無い id は止める。
- <!--CP:five-stages-->：創造の5段階の章（題は「創造の5段階にあてはめると」）の印。消す代わりに、見出しのすぐ下に、
  創造の五段階の図を小窓で開くボタン「創造の5段階の図」を置き（図の alt も、本文とボタンにそろえて「創造の5段階の図」で始め、
  図の中の題「創造の五段階：構造とプロセス」は、図の字のまま引く・2026-12-22）、図そのものは hidden の figure（data-peek）として章に置く。
  創造の探索（cs）へのリンクは、ボタンでなく、小窓の中の図のキャプションに置く。小窓は reader-peek.js の図の小窓
  （新しく作らない）。図は Love駆動開発と同じ Ver.1.4。どの概念ページも、印さえあれば同じ形になる（2026-12-09）。
  章の id は、題を変える前の「創造の5段階」を保つ（keep_ids。ほかから張ったリンクを切らない）。
- 組んだ図は rendered/fig-<id>.md に置き、ページの最終更新の日付はその写しの履歴から取る（stage_table_markup と同じ。
  隠した図も空の写しを置くので、出す・隠すの切り替えでも日付が進む。stance 2-6）。
決まりの文は docs/rules/concept-pages.md。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "knowledge/research/concept-pages"
FIGURES = DIR / "concept-figures.json"
RENDERED = DIR / "rendered"
CP = re.compile(r"^[ \t]*<!--CP:[a-z0-9-]+-->[ \t]*\n?|<!--CP:[a-z0-9-]+-->", re.M)
FIGURE = re.compile(r"<!--FIGURE:([a-z0-9-]+)-->")
# UML の印（uml_class_marks.py・試し・2026-12-17）。図の正本で、公開の html には出さない
UML = re.compile(r"^[ \t]*<!--UML:[a-z]+ .*?-->[ \t]*\n?", re.M)
STATUSES = {"none", "draft", "live", "stale"}
# 創造の5段階の章（<!--CP:five-stages-->）。<!--OPEN--> が続くときは、章を開く印の後に置く（OPEN の判定を崩さない）
FIVE = re.compile(r"^[ \t]*<!--CP:five-stages-->[ \t]*\n(?:[ \t]*\n)*([ \t]*<!--OPEN-->[ \t]*\n)?", re.M)
FIVE_FIG_ID = "cp-five-stages-fig"
FIVE_TOOLS = (
    '<div class="cp-stage-tools">\n'
    f'<a class="cp-stage-tools__btn" href="#{FIVE_FIG_ID}">創造の5段階の図</a>\n'
    '</div>\n\n'
    f'<figure class="glow-card reader-figure" id="{FIVE_FIG_ID}" data-peek data-peek-title="創造の5段階" hidden>'
    '<img src="../assets/img/creation-five-stages-v1-4.jpg" alt="創造の5段階の図。図の題は「創造の五段階：構造とプロセス（Five Stages of Creation）」。'
    '場（Field：波が立つ前の、安定した海のような状態。理屈の上での出発点）、波（Wave：場の中に差が生まれ、揺れとして立ち上がる。'
    '状況が変わり、差が分かれて向かい合う）、縁（Edge：異質なものが出会い、ぶつかる境目。そこで新しい関係や法則が生まれる）、'
    '渦（Vortex：ひとつのまとまりとして立ち上がる。二つが見分けられるのに、一つであるかのよう）、'
    '束（Bundle：場が揺らぎ、同じ時代に現れた、いくつもの渦の集まり。影響し合い、新しい形として残ると、次の場になる）。'
    '下の表は、構造とプロセスを、場＝無（認知しづらい）と漂う、波＝ゆれ・対立と分離、縁＝境界・関係と出会い・衝突、'
    '渦＝個・立ち上がりと包摂、束＝方向と集合、と対応させている。五つの段は、段階を踏んでいるようにも、同時に起きているようにも見える。" '
    'width="2048" height="1152" loading="lazy"><figcaption>創造の五段階 — 構造とプロセス（Ver.1.4）'
    '<br><a href="../cs/">創造の探索</a></figcaption></figure>\n\n'
)
# 章の題は「創造の5段階にあてはめると」（2026-12-09）。id は前の題のまま保つ
FIVE_SEC_ID = "創造の5段階"
FIVE_SEC_TITLE = "創造の5段階にあてはめると"


def keep_ids(html_text):
    """pandoc が新しい題から作る章の id を、前の題の id に戻す（#創造の5段階 へのリンクを切らない）"""
    return html_text.replace(f'<h2 id="{FIVE_SEC_TITLE}">', f'<h2 id="{FIVE_SEC_ID}">')


def figure_md(f):
    """live の図を figure に組む。live でなければ空（印ごと消える）"""
    st = f.get("status")
    if st not in STATUSES:
        raise ValueError(f"図 {f['id']} の status {st!r} は none・draft・live・stale のどれでもない")
    if st != "live":
        return ""
    for k in ("image", "alt"):
        if not f.get(k):
            raise ValueError(f"図 {f['id']} は live なのに {k} が無い")
    # 図にはいつも「拡大する」ボタンを置く（reader-peek.js の 3。DESIGN-RULES §16・2026-12-19）。題は zoom_title、無ければ caption
    zt = f.get("zoom_title") or f.get("caption") or ""
    zoom = f' data-zoom data-zoom-title="{html.escape(zt, quote=True)}"' if zt else " data-zoom"
    if f.get("inline"):
        # inline：図の中のリンクが押せるよう、SVG をページに直に置く（心の現状分析手法の関係の図・2026-12-12）。拡大は SVG を写して開く
        svg = (ROOT / f["image"].removeprefix("../")).read_text(encoding="utf-8")
        svg = re.sub(r"<!--.*?-->\n?", "", svg).strip()
        svg = svg.replace(' width="1200" height="630"', "", 1).replace(' role="img">', f' role="group" aria-label="{html.escape(f["alt"], quote=True)}">', 1)
        out = [f'<figure class="glow-card reader-figure concept-figure" id="fig-{f["id"]}"{zoom}>', svg]
    else:
        out = [f'<figure class="glow-card reader-figure concept-figure" id="fig-{f["id"]}"{zoom}>',
               f'<img src="{html.escape(f["image"], quote=True)}" alt="{html.escape(f["alt"], quote=True)}" loading="lazy">']
    if f.get("title"):
        # title：図の題を枠の中の頭に置く。title_peek は、読み方の小窓（ページの details の id）を開く i の印（DESIGN-RULES §16・2026-12-27）
        tt, peek = html.escape(f["title"], quote=True), f.get("title_peek")
        info = f' <a class="info-i" href="#{peek}" aria-label="{tt}の読み方"></a>' if peek else ""
        out.insert(1, f'<p class="fig-title"><b>{tt}</b>{info}</p>')
    if f.get("caption"):
        out.append(f"<figcaption>{f['caption']}</figcaption>")
    out.append("</figure>")
    text = "\n".join(out)
    if f.get("explain"):
        # explain：図の下の畳み「図の解説」。図の読み方を短く箇条で（2026-12-12・心の現状分析手法）
        # explain_open：解説の畳みを開いて置く（心の現状分析手法の関係の図・2026-12-13）
        op = " open" if f.get("explain_open") else ""
        text += f"\n\n<details{op}><summary>図の解説</summary>\n\n{f['explain']}\n\n</details>"
    if f.get("reading"):
        text += f"\n\n<details><summary>図の読み方</summary>\n\n{f['reading']}\n\n</details>"
    return text


def uml_head(f, props):
    """UML の図の前に置く、図の題と i の小窓（図は前面に出し、プロパティだけを小窓に入れる・2026-12-17）"""
    title = f.get("zoom_title") or f.get("caption") or f["id"]
    pid = f"fig-{f['id']}-props"
    items = "\n".join(f"- {html.escape(x, quote=False)}" for x in props)
    return (f'<details id="{pid}" data-peek hidden><summary>{html.escape(title)}のプロパティ</summary>\n\n{items}\n\n</details>\n\n'
            f'<p class="fig-title"><b>{html.escape(title)}</b> <a class="info-i" href="#{pid}" '
            f'aria-label="{html.escape(title, quote=True)}のプロパティ"></a></p>\n\n')


def _keep(name, text, used):
    p = RENDERED / f"{name}.md"
    if not p.exists() or p.read_text(encoding="utf-8") != text + "\n":
        RENDERED.mkdir(exist_ok=True)
        p.write_text(text + "\n", encoding="utf-8")
    used.append(p)
    return text


def expand(md, ktype=None, here=None):
    """印を組む。戻り値は (md, 日付を取るファイルの並び)。印が無ければ何もしない。
    ktype はページの head のナレッジタイプの印の値（図のプロパティのページの種類の欄に出す・2026-12-18）。
    here は組み立てるページのサイトの根からのパス（reader/falling.html）。図の箱のリンクの起点にする（2026-12-19）。"""
    if "<!--CP:" not in md and "<!--FIGURE:" not in md:
        # やり方のページの印（uml_practice_marks.py）も、公開の html には出さない
        return UML.sub("", md), []
    figs = None
    props, notes = {}, {}
    if "<!--UML:" in md:
        # from_uml の図は、印からその場で描き直す（印が図の正本。手で頼む図の代わり）。印の種類ごとの描き方は uml_form_marks.draw_page
        import svg_text_fit
        import uml_form_marks
        figs = {f["id"]: f for f in json.loads(FIGURES.read_text(encoding="utf-8"))["figures"]}
        for fid in FIGURE.findall(md):
            f = figs.get(fid) or {}
            if f.get("from_uml"):
                if fid.endswith("-uml-full"):  # つながりの全部をたどるフル版（<!--UML:system …-->・試し 14）
                    import uml_system_map
                    (ROOT / f["image"].removeprefix("../")).write_text(svg_text_fit.must_fit(uml_system_map.draw(md, f["page"]), fid), encoding="utf-8")
                    props[fid] = uml_system_map.props(md, f["page"])
                    continue
                (ROOT / f["image"].removeprefix("../")).write_text(svg_text_fit.must_fit(uml_form_marks.draw_page(md, here or f.get("page")), fid), encoding="utf-8")
                # 図の題と、題の i の小窓に置くプロパティ（2026-12-17）。プロパティは印から作るので、手で書かない
                props[fid] = uml_form_marks.props(md, ktype)
                if "<!--UML:wip " in md:  # 未完成のタグは外れていくので、alt の正本には書かず、組むときに足す（2026-12-29）
                    import uml_class_marks
                    notes[fid] = uml_class_marks.wip_note(uml_class_marks.parse(md))
    md = UML.sub("", md)  # どの種類のページの印も、公開の html には出さない
    md = FIVE.sub(lambda m: "\n" + (m.group(1) or "") + "\n" + FIVE_TOOLS, md, count=1)
    md = CP.sub("", md)
    used = []
    if FIGURE.search(md):
        figs = {f["id"]: f for f in json.loads(FIGURES.read_text(encoding="utf-8"))["figures"]}

        def rep(m):
            fid = m.group(1)
            if fid not in figs:
                raise KeyError(f"<!--FIGURE:{fid}--> の id が concept-figures.json に無い")
            f = figs[fid]
            text = figure_md({**f, "alt": f["alt"] + notes[fid]} if f.get("alt") and notes.get(fid) else f)
            if text and f.get("from_uml") and props.get(fid):
                text = uml_head(f, props[fid]) + text
            return _keep("fig-" + fid, text, used)

        md = FIGURE.sub(rep, md)
    return md, used
