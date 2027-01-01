#!/usr/bin/env python3
"""概念ページの UML の印を確かめる（設計書 pd/knowledge/research/site-about/DESIGN-page-kinds.md §8.5・2026-12-17）。

正本 md の <!--UML:…--> の印は、定義の図の正本になる（pd/scripts/uml_class_marks.py が描く）。
印が崩れても、組み立ては黙って古い図を残すか、図を描けずに止まる。ここで先に止める。

見ること：
1. 印の書き方：<!--UML: で始まる注が、知っている印の形（小文字の種類・空白・中身）になっているか。
   近い形（<!-- uml：…・<!--UML: class…・全角の ｜ で区切った欄）も止める（印の無いページも見る。2026-12-18）。
2. 印の中身：種類が決まりの中か。class の印がページに一つか。| で区切る欄の数が足りているか。
3. 図の件：印のあるページには、concept-figures.json に「（ページ）-definition」の件があり、from_uml を持ち、
   status が live で、ページに <!--FIGURE:（ページ）-definition--> の印があるか。
   逆に、from_uml の件のページに印が無ければ止める。
4. 図が今の印と合うか：置いてある SVG が、今の印から描いたものと同じか（違えば、組み立てを回し直す）。
   図の代替テキスト（alt）に「〜つの制約」と書いてあれば、制約の印の数と合うか。つながり・区別の相手の名が出ているか（2026-12-23。作り直すのは pd/scripts/uml_alt.py）。
5. やり方のページ（<!--UML:operations クラス-->・§8.6）：印がその一行だけか、目印（div の class「uml-ops」）の表に決まりの列があるか、決まりの列を持つ表に目印があるか、
   クラスを形にする概念ページがあるか。行う人・向ける相手（on）と、手順の動き（flow・out）は、章や節と一つずつそろうか（2026-12-23）。
6. アダプタ・テストコード・記録（§8.7）：印が一行か、表と章から読めるか。テストコードの確かめる場合が、
   アダプタの表の 1 列目と同じ並びか（二枚をまたぐ点検）。
7. 段 6：やり方・アダプタ・テストコード・記録のページは、図「（ページ）-uml」を開いて置き、置いた図が今の印と形から描いたものと同じか。
   アダプタの図の代替テキスト（alt）に、約束の名・操作・満たすものの名が出ているか（満たすものが六つまでの図だけ。2026-12-22）。
8. 公開の概念ページ（concept-pages.json の type が concept で、html を持つもの）は、どれも印を持つ（2026-12-17。印の無いページを残さない）。
   class の印のページは、class のほかの印（性質・下位・関連・制約など）を一つは持つ（2026-12-20。class だけは空の図）。
   noindex で章の見出しが 🚧 工事中のページは、止めずに知らせる。
9. 種類と形（§8.5・2026-12-18）：class の印に抽象（| abstract）を付けない。標準ライブラリ（std-lib）に
   下位の組（genset）が無ければ止める（並べる言い方が無いページは <!--UML:genset 該当無し | わけ--> を置く・2026-12-24。
   noindex で章の見出しが 🚧 工事中のページは知らせるだけ）。自作ライブラリの一般化・«区別» は
   要るときだけなので見ない（2026-12-19・設計書に合わせた）。
   種類はページの雛形（pd/scripts/reader-（ページ）-template.html）の head の pd-knowledge-type から読む。
10. 範囲（§8.1・§8.2・2026-12-19）：pd・cs・as・ks・blog の公開の HTML のうち、置き場が本体・設計の文書・説明（src・docs・readme）のページは、
   種類ごとの印（ライブラリ→class・やり方→operations・アダプタ→interface・テストコード→tests・記録→instances か results）を持つ。
   版のページ（-en・-hs・-summary・translations/）は元のページから受け、自分では持たない。
   0 になった種類（STOP）は止め、ほかは知らせる。原稿の一覧は pd/scripts/uml_pages.py（cs の原稿と、正本が HTML のページも入る）。
   blog の記事（一件だけの記録）は、印を持たない（2026-12-24）。
11. 知らせ（§8.2・2026-12-19）：class の印のページに、サイトの二つの «interface» の部品の印
   （<!--CP:five-stages-->・<!--CP:stage-reception-->）が無い。assoc・distinct の相手が、どのページの class の名でもない。
12. 目次（§8.3「目次の読み方」・2026-12-19）：ナレッジタイプが目次（map）のページを Package と読み、本文（main。nav・header・
   footer・aside を除く）からサイトのページへのリンクを中身とする（仮の読み方）。どの目次にも出ないページを知らせる。
   リンクの無い項目は欠けでないので、中身が 0 の目次は知らせない（2026-12-19）。
13. つながりの落ち（§8.6・2026-12-23）：章を操作として読むページは、関連をどこから読むか（本文のリンク・案内だけ）を必ず書く。
   「本文のリンク」のページで、概念ページのある語が本文に出るのに、どのリンクも無ければ止める
   （別の意味で使う語は <!--UML:nolink 語・語 | わけ--> に書く）。UML の図の中に空の行があれば止める（ページの中で図が切れる）。
14. フル版（<!--UML:system …-->・§8.6・2026-12-23）：図「（ページ）-uml-full」と対になっているか、描けるか。
   サイトのほかのページの直しで古くなるので、今の描き方と違うときは止めずに知らせる（組み立てのたびに描き直す）。
15. 論の幹（§8.10・2026-12-23）：ページをまたぐ流れのモデル（uml-trunk/trunk.json）の、根拠の章と言い回しが公開のページに
   あるか、番号と部品が欠けていないか、図と表が今のモデルから作ったものと同じか。« » の語が UML のキーワードか、
   宣言したステレオタイプ（site-about/uml-profile.json・§8.11）で、宣言した相手にだけ付いているか。
16. 図の字（2026-12-25）：道具が描いた図の字が、箱からはみ出すか、ほかの字と重なっていないか（pd/scripts/svg_text_fit.py）。

16. 図の箱のリンク（§8.11・2026-12-25）：やり方・アダプタ・テストコード・記録の図に、箱のリンクが一つも無ければ止める。
   公開のページに置いた図のリンク（a.uml-link）の行き先のページと、章の id が、実際にあるか。
17. UML全体図の、クラスと関連の線（2026-12-26）：データ（pd/src/content/page-relations.json）が今の関連の印と合い、手で直されていないか。
18. UML全体図（2026-12-27）：手で直す並べ方の JSON（pd/src/content/uml-overview.json）のクラスの名が合い、二度出ていないか。
   ページ（reader/uml-overview.html）の静的な一覧が、同じ JSON から作ったものか。引用が本文に無いときは、知らせるだけ。
19. HOME の章「言葉から探す」の文（2026-12-27）：データ（pd/src/content/home-words.json）が今のページと合い、文の無い言葉と、
   ひらがなの読み（pd/src/content/word-readings.json）の無い言葉が無いか。
20. メソッドの章（§8.5「メソッドの決め方」7・2026-12-28）：op の印のあるページに、章「やり方」か「Falling」か「働き」（段の並びが
   そのままやり方のページは「作り方の流れ」）があり、メソッドの名が全部出ているか。
21. クラス・プロパティ・メソッドの一覧（2026-12-29）：pd/knowledge/research/uml-map/CLASSES.md が今の印と合い、手で直されていないか。
22. 未完成のタグ（wip・§8.5・2026-12-29）：「名の無い線 N 本」と書いた数が、そのページの三つ目の欄の無い関連の数と合うか。タグの無いクラスに名の無い線があれば、止めずに知らせる。

見るのは uml_pages.files() の原稿（pd/knowledge/ の下の READER-*.md は、まだ add していない新しいものも）。
"""
import html
import importlib
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PD = REPO / "pd"
sys.path.insert(0, str(PD / "scripts"))
import howto_lib_markup  # noqa: E402
import svg_text_fit  # noqa: E402
import uml_class_list  # noqa: E402
import uml_class_marks  # noqa: E402
import uml_practice_marks  # noqa: E402
import uml_relations  # noqa: E402
import uml_form_marks  # noqa: E402
import uml_model  # noqa: E402
import uml_overview  # noqa: E402
home_words = importlib.import_module("build-home-words")  # noqa: E402
import uml_pages  # noqa: E402
import uml_refs  # noqa: E402
import uml_system_map  # noqa: E402
import uml_trunk  # noqa: E402

FIGURES = PD / "knowledge/research/concept-pages/concept-figures.json"
PAGES = PD / "knowledge/research/concept-pages/concept-pages.json"
ANY = re.compile(r"<!--UML:(.*?)-->", re.S)
KTYPE = re.compile(r'<meta name="pd-knowledge-type" content="([^"]+)"')
# 種類ごとの、| で区切る欄の数の最小と最大（設計書 §8.5 の印の一覧）。描く道具と同じ表を引く
FIELDS = uml_class_marks.FIELDS
FORM = ("interface", "tests", "results", "instances")


# メソッドの名を、段の見出しで言い換えているページ（段の並びがそのままやり方）
OPS_ELSEWHERE = {"asis-tobe-loops"}


def md_files():
    return uml_pages.files()


def main():
    errs = []
    notes = []  # 止めない知らせ
    figs = {f["id"]: f for f in json.loads(FIGURES.read_text(encoding="utf-8"))["figures"]}
    marked = {}
    practice = {}
    others = {}  # やり方・アダプタ・テストコード・記録のページの md（図を照らす）
    form = {k: {} for k in FORM}
    for p in md_files():
        md = uml_pages.text_of(p)
        rel = p.relative_to(REPO)
        # 近い形（空白・小文字・全角のコロン・全角の ｜）は、組み立てが黙って捨てるか欄をまとめるので止める（2026-12-18）
        near = uml_class_marks.near_marks(md)
        if near:
            errs += [f"{rel}：印の形が決まりと違う：{x}（<!--UML:種類 中身-->・欄は半角の |）" for x in near]
            continue
        if "<!--UML:" not in md:
            continue
        bad = False
        for body in ANY.findall(md):
            m = re.fullmatch(r"([a-z]+) (.+)", body, re.S)
            if not m or "\n" in body:
                errs.append(f"{rel}：印の形が崩れている：<!--UML:{body[:40]}-->（一行で「<!--UML:種類 中身-->」）")
                bad = True
                continue
            kind, rest = m.groups()
            if kind == "class" and [x.strip() for x in rest.split("|")][1:] == ["abstract"]:
                errs.append(f"{rel}：class の印に抽象（| abstract）がある。抽象は使わない（設計書 §8.5 の「種類と形」）")
                bad = True
                continue
            if kind not in FIELDS:
                errs.append(f"{rel}：知らない印の種類 {kind}（決まりは {'・'.join(FIELDS)}）")
                bad = True
                continue
            n = len([x for x in rest.split("|")])
            lo, hi = FIELDS[kind]
            if not lo <= n <= hi:
                errs.append(f"{rel}：{kind} の印の欄の数が {n}（{lo}〜{hi}）：<!--UML:{body[:40]}-->")
                bad = True
            if any(not x.strip() for x in rest.split("|")[:lo]):
                errs.append(f"{rel}：{kind} の印に空の欄がある：<!--UML:{body[:40]}-->")
                bad = True
        page = uml_pages.slug_of(p)
        if "<!--UML:operations " in md:
            # やり方のページ：印は operations の一行と、呼び出し元の印（caller）だけ。章と表から操作と線を読む
            if bad:
                continue
            if re.search(r"<!--UML:(?!operations |on |flow |out |frame |system |nolink |caller )", md):
                errs.append(f"{rel}：operations の印のあるページに、ほかの印がある（やり方のページは表から読む）")
                continue
            others[page] = (rel, md)
            try:
                pm = uml_practice_marks.parse(md)
                practice[page] = (rel, pm["class"], pm["own"])
            except ValueError as e:
                errs.append(f"{rel}：章と表から操作を読めない：{e}")
            continue
        kinds = [k for k in FORM if f"<!--UML:{k} " in md]
        if kinds:
            # アダプタ・テストコード・記録：印は一行（記録は slot も）。表と章から読む
            if bad:
                continue
            allowed = set(kinds) | ({"slot"} if "instances" in kinds else set()) | ({"until"} if {"instances", "tests", "results"} & set(kinds) else set())
            other = {k for k in re.findall(r"<!--UML:([a-z]+) ", md)} - allowed
            if len(kinds) != 1 or other:
                errs.append(f"{rel}：アダプタ・テストコード・記録の印と、ほかの印が混ざっている（{'・'.join(sorted(set(kinds) | other))}）")
                continue
            others[page] = (rel, md)
            try:
                form[kinds[0]][page] = (rel, getattr(uml_form_marks, kinds[0])(md))
            except ValueError as e:
                errs.append(f"{rel}：{kinds[0]} の印から読めない：{e}")
            continue
        if "<!--UML:slot " in md:
            errs.append(f"{rel}：slot の印は、記録のページ（instances の印）だけに置く")
            continue
        heads = md.count("<!--UML:class ") + md.count("<!--UML:define ")
        if heads != 1:
            errs.append(f"{rel}：class の印（か define の印）が {heads} 個（ページに一つ）")
            bad = True
        marked[page] = (rel, md, bad)
        # メソッドの章（20）
        ops = re.findall(r"<!--UML:op ([^|>]*?) *\|", md)
        if ops:
            sec = "\n".join(re.findall(r"^## (?:やり方|Falling|働き|作り方の流れ)[^\n]*\n(.*?)(?=^## |\Z)", md, re.M | re.S))
            sec = re.sub(r"<!--.*?-->", "", sec, flags=re.S)
            if not sec:
                errs.append(f"{rel}：メソッドの印（op）があるのに、章「やり方」（なってしまうことは「Falling」、環境の側の現象は「働き」）が無い（設計書 §8.5「メソッドの決め方」7）")
            elif gone := [o for o in ops if o not in sec and page not in OPS_ELSEWHERE]:
                errs.append(f"{rel}：章「やり方」に、メソッドの名が無い：{'・'.join(gone)}")
        # 中身の印（§8.5・2026-12-20）：class の一行だけでは、箱一つと «manifest» の矢の空の図になる。
        # 工事中のページ（noindex で、章の見出しが 🚧 工事中）は知らせるだけ
        html = PD / "reader" / f"{page}.html"
        wip = (re.search(r"^#+ 🚧", md, re.M) and html.exists()
               and '<meta name="robots" content="noindex">' in html.read_text(encoding="utf-8"))
        # 「該当無し」の印は、中身の印に数えない
        if not set(re.findall(r"<!--UML:([a-z]+) ", re.sub(r"<!--UML:genset 該当無し .*?-->", "", md))) - {"class", "define"}:
            msg = f"{rel}：class の印だけで、性質・下位・関連・制約の印が無い（図が空になる。設計書 §8.5「中身の印」）"
            (notes if wip else errs).append(msg + ("。工事中なので止めない" if wip else ""))
        # 種類と形（§8.5・2026-12-18）：種類から引く形は、§6 の書き方の決まりの写しだけ
        tp = REPO / "pd" / "scripts" / f"reader-{page}-template.html"
        km = KTYPE.search(tp.read_text(encoding="utf-8")) if tp.exists() else None
        kt = km.group(1) if km else None
        if kt == "std-lib" and "<!--UML:genset " not in md:
            msg = f"{rel}：標準ライブラリのページに、ほかの言い方と並べる下位の組（genset）が無い（並べる言い方が無いなら <!--UML:genset 該当無し | わけ-->。設計書 §8.5）"
            (notes if wip else errs).append(msg + ("。工事中なので止めない" if wip else ""))

    for page, (rel, md, bad) in marked.items():
        fid = f"{page}-definition"
        f = figs.get(fid)
        if not f:
            errs.append(f"{rel}：印があるのに、concept-figures.json に {fid} の件が無い")
            continue
        if not f.get("from_uml"):
            errs.append(f"{rel}：{fid} の件に from_uml が無い（印のあるページの定義の図は、印から描く）")
        if f.get("status") != "live":
            errs.append(f"{rel}：{fid} の件の status が {f.get('status')}（印から描く図は live）")
        if f"<!--FIGURE:{fid}-->" not in md:
            errs.append(f"{rel}：<!--FIGURE:{fid}--> の印が無い")
        if bad or not f.get("from_uml"):
            continue
        try:
            svg = uml_class_marks.render(md, f.get("page"))
        except ValueError as e:
            errs.append(f"{rel}：印から図を描けない：{e}")
            continue
        img = PD / f["image"].removeprefix("../")
        # 代替テキストの制約の数（2026-12-23）：印を足し引きしても alt は手書きなので古いまま残る。数を書いた alt だけを見る
        cm = re.search(r"(?:制約は)?([一二三四五六七八九十])つ(?:の制約|(?<=制約は.つ))", f.get("alt") or "")
        mk = uml_class_marks.parse(md)
        n = len(mk["constraint"])
        if cm and "一二三四五六七八九十".index(cm.group(1)) + 1 != n:
            errs.append(f"concept-figures.json：{fid} の alt は「{cm.group(0)}」だが、制約の印は {n} つ（直し方：python3 -I pd/scripts/uml_alt.py --write {page}）")
        if not n and "制約の注" in (f.get("alt") or ""):
            errs.append(f"concept-figures.json：{fid} の alt は制約の注があると書いているが、制約の印が無い（直し方：python3 -I pd/scripts/uml_alt.py --write {page}）")
        # つながり・区別の相手の名（2026-12-23）。性質は中身を文で言い表す alt があるので見ない
        gone = [x[0] for k in ("assoc", "distinct") for x in mk[k] if any(w not in (f.get("alt") or "") for w in x[0].split("・"))]
        if gone:
            errs.append(f"concept-figures.json：{fid} の alt に、つながり・区別の相手の名が無い：{'・'.join(gone)}（直し方：python3 -I pd/scripts/uml_alt.py --write {page}）")
        if not img.exists() or img.read_text(encoding="utf-8") != svg:
            errs.append(f"{rel}：{img.relative_to(REPO)} が今の印から描いた図と違う。直し方：python3 pd/scripts/build-reader-lp.py")

    # やり方・アダプタ・テストコード・記録の図（段 6・ページに開いて置く・「（ページ）-uml」）
    for page, (rel, md) in others.items():
        fid = f"{page}-uml"
        f = figs.get(fid)
        if not f or not f.get("from_uml") or f.get("status") != "live":
            errs.append(f"{rel}：concept-figures.json に、from_uml で live の {fid} の件が無い（印のあるページは図を開いて置く）")
            continue
        if f"<!--FIGURE:{fid}-->" not in md:
            errs.append(f"{rel}：<!--FIGURE:{fid}--> の印が無い")
        try:
            # 組み立てと同じに、小さなやり方の印（HOWTO）をリンクに開いてから描く。手順の中の印も、図の線になる（2026-12-31）
            svg = uml_form_marks.draw_page(howto_lib_markup.expand(md)[0], f.get("page"))
        except ValueError as e:
            errs.append(f"{rel}：印から図を描けない：{e}")
            continue
        img = PD / f["image"].removeprefix("../")
        if not img.exists() or img.read_text(encoding="utf-8") != svg:
            errs.append(f"{rel}：{img.relative_to(REPO)} が今の印と表・章から描いた図と違う。直し方：python3 pd/scripts/build-reader-lp.py")
        if 'class="uml-link"' not in svg:
            errs.append(f"{rel}：図 {fid} の箱に、リンクが一つも無い（§8.11）")

    # つながりの落ち（13）とフル版（14）
    concepts = {}
    for s, x in uml_model.page_meta().items():
        m = re.match(r"([^：—|（]+?)(?:（[^）]*）)?とは", x.get("title") or "")
        if m and not re.search(r"-(en|hs|summary)$", s):
            concepts.setdefault(m.group(1).strip(), set()).add(s)
    for page, (rel, md) in others.items():
        full, mark = f"{page}-uml-full", uml_system_map.MARK.search(md)
        f = figs.get(full)
        if bool(mark) != bool(f) or (f and (f"<!--FIGURE:{full}-->" not in md or not f.get("from_uml"))):
            errs.append(f"{rel}：system の印と、図 {full}（concept-figures.json の from_uml の件・ページの FIGURE の印）がそろっていない")
        elif mark:
            try:
                img = PD / f["image"].removeprefix("../")
                if not img.exists():
                    errs.append(f"{rel}：{img.relative_to(REPO)} が無い。直し方：python3 pd/scripts/build-reader-lp.py")
                elif img.read_text(encoding="utf-8") != uml_system_map.draw(md, page):
                    notes.append(f"{rel}：フル版の図が、今のサイトのつながりより古い（組み立てを回すと描き直す）")
                if mark.group(1).strip() != practice[page][1]:
                    errs.append(f"{rel}：system の印の名が、operations のクラスの名と違う")
            except (ValueError, KeyError) as e:
                errs.append(f"{rel}：フル版の図を描けない：{e}")
        if "| 本文のリンク-->" in md:
            linked = set(uml_system_map.LINK.findall(md))
            skip = {w.strip() for x in re.findall(r"<!--UML:nolink ([^|]+)\|", md) for w in x.split("・")}
            text = re.sub(r"<details><summary>出典.*?</details>|<!--.*?-->|<a\b[^>]*>.*?</a>|\[[^\]]*\]\([^)]*\)", "", re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S), flags=re.S)
            text = re.sub(r"<[^>]+>", "", text)
            gone = sorted(w for w, ss in concepts.items() if w in text and w not in skip and not ss & linked and page not in ss)
            if gone:
                errs.append(f"{rel}：概念ページのある語が本文に出るのに、リンクが無い：{'・'.join(gone)}（リンクするか、別の意味なら nolink の印に書く）")
    for img in sorted((PD / "assets/img").glob("uml-*.svg")):
        if "\n\n" in img.read_text(encoding="utf-8"):
            errs.append(f"{img.relative_to(REPO)}：図の中に空の行がある（ページの中で図が切れ、文字だけになる）")
    for img in sorted([*(PD / "assets/img").glob("uml-*.svg"), *(PD / "assets/img").glob("concept-*-definition.svg")]):
        errs += [f"{img.relative_to(REPO)}：図の{x}（直し方は pd/scripts/svg_text_fit.py の頭）" for x in svg_text_fit.faults(img.read_text(encoding="utf-8"))]

    for pg in json.loads(PAGES.read_text(encoding="utf-8"))["pages"]:
        stem = Path(pg["src"]).stem.removeprefix("READER-")
        # 台帳に載る「〜とは」のページでも、種類がアダプタなどで §8.7 の印を置いたものは、class の印を求めない（2026-12-18）
        if pg.get("type") == "concept" and pg.get("html") and stem not in marked and stem not in others:
            errs.append(f"{pg['src']}：公開の概念ページに UML の印が無い（§8.5 のとおり、class の印と定義の図を置く）")

    for fid, f in figs.items():
        if f.get("from_uml") and f.get("page") not in marked and f.get("page") not in others:
            errs.append(f"concept-figures.json：{fid} は from_uml だが、ページ {f.get('page')} に UML の印が無い")

    owners = {k: [] for k in ("class", "define")}
    for _, (rel, md, bad) in marked.items():
        if not bad:
            c = uml_class_marks.parse(md)
            owners["define" if c["define"] else "class"].append((c["class"], rel))
    classes = {n for n, _ in owners["class"]}
    for n, rel in owners["define"]:  # 定義のページは、クラスのページがあるときだけ立つ（§8.5・試し・2026-12-28）
        if n not in classes:
            errs.append(f"{rel}：define の印のクラス「{n}」を、どのページも <!--UML:class …--> で形にしていない")
    # 全体と部分（part・§8.5・2026-12-23）：同じ相手を部分と関連の両方に置かない。部分の向きは一方だけ
    parts = {}
    for _, (rel, md, bad) in marked.items():
        if not bad:
            c = uml_class_marks.parse(md)
            mine = {n for n, _ in c["part"]}
            parts[c["class"]] = (rel, mine | parts.get(c["class"], ("", set()))[1])
            both = mine & {n for k in ("general", "assoc", "distinct") for n, _ in c[k]}
            if both:
                errs.append(f"{rel}：部分（part）の相手を、一般化・関連・区別にも置いている（{'・'.join(sorted(both))}）")
    # 関連の読みは、概念どうしの関わり。ページの案内を書かない（2026-12-24・§8.5）
    for _, (rel, md, bad) in marked.items():
        if not bad:
            for n, v in uml_class_marks.parse(md)["assoc"]:
                if v.endswith(("ページ", "読み物")) or "元の読み物" in v:
                    errs.append(f"{rel}：関連（assoc）「{n}」の読み「{v}」が、ページの案内になっている（概念どうしがどう関わるかを書く）")
    # 接続の印（関連の三つ目の欄・2026-12-28・§8.5）：名指しした所が実際にあり、もう一方のクラスを参照している
    linked = [(rel, c["class"], to, ref) for rel, md, bad in marked.values() if not bad for c in [uml_class_marks.parse(md)] for to, ref in c["refs"]]
    if linked:
        site = uml_refs.site()
        errs += [f"{rel}：関連（assoc）「{to}」の接続の印：{why}" for rel, me, to, ref in linked for why in [uml_refs.fault(site, me, to, ref)] if why]
    # 未完成のタグ（wip・2026-12-29・§8.5）：書いた「名の無い線 N 本」が、今の印と合っているか
    errs += [f"{rel}：{why}" for rel, md, bad in marked.values() if not bad for why in [uml_class_marks.wip_fault(uml_class_marks.parse(md))] if why]
    # タグを外したあと（または新しいページ）に、名の無い線があるクラス。止めずに知らせる
    notes += [f"§8.5：{rel}：プロパティの未完成のタグが無いのに、名の無い線が {n} 本ある（接続の印を置くか、<!--UML:wip プロパティ | 名の無い線 {n} 本--> を戻す）"
              for rel, md, bad in marked.values() if not bad for c in [uml_class_marks.parse(md)]
              for n in [len(c["assoc"]) - len(c["refs"])] if n and "プロパティ" not in dict(c["wip"])]
    # 部分の側から全体へ、関連などを重ねて置かない（部分の側の図の線は、全体の側の part の印から道具が引く）
    for _, (rel, md, bad) in marked.items():
        if not bad:
            c = uml_class_marks.parse(md)
            again = {n for n, _ in uml_class_marks.wholes(c["class"])} & {n for k in ("general", "assoc", "distinct") for n, _ in c[k]}
            if again:
                errs.append(f"{rel}：全体の側に部分（part）の印があるのに、全体（{'・'.join(sorted(again))}）への一般化・関連・区別の印も置いている（部分の側の印を外す）")
    for whole, (rel, ps) in parts.items():
        for p in sorted(ps):
            if p == whole or whole in parts.get(p, ("", ()))[1]:
                errs.append(f"{rel}：「{whole}」と「{p}」が、互いの部分になっている（部分の向きは一方だけ。互いに形を作り合う対には part を使わない）")
    for page, (rel, cls, own) in practice.items():
        if own and (cls in classes or sum(c == cls and o for _, c, o in practice.values()) > 1):
            errs.append(f"{rel}：クラス「{cls}」を形にするページが、ほかにもある（「このページ」の欄は、概念ページが無いときだけ）")
        if cls not in classes and not own:
            errs.append(f"{rel}：操作の持ち主のクラス「{cls}」を、どの概念ページも <!--UML:class …--> で形にしていない")

    faces = {v["name"]: (rel, v) for rel, v in form["interface"].values()}
    for page, (rel, t) in form["tests"].items():
        if t["name"] not in faces:
            notes.append(f"{rel}：確かめる約束「{t['name']}」を置いたアダプタは、まだ無い（対の約束は後に置く）")
        elif t["cases"] not in faces[t["name"]][1]["tables"]:
            errs.append(f"{rel}：確かめる場合の表の 1 列目が、{faces[t['name']][0]} のどの表の 1 列目とも合わない（片方だけ増えたか、並びが違う）")

    # 束ねる約束（2026-12-18・§8.7）：アダプタの head の pd-adapts-hub（JSON の項目なら JSON の adapts.hub）は、約束の印の名と同じ
    for page, (rel, a) in form["interface"].items():
        tp = REPO / "pd" / "scripts" / f"reader-{page}-template.html"
        if not tp.exists():
            continue
        th = tp.read_text(encoding="utf-8")
        m = re.search(r'<meta name="pd-adapts-hub" content="([^"]*)">', th)
        j = re.search(r'<meta name="pd-adapts-items" content="([^"]*)">', th)
        hub = m.group(1) if m else (json.loads((REPO / j.group(1)).read_text(encoding="utf-8"))["adapts"]["hub"] if j else None)
        if hub is not None and hub != a["name"]:
            errs.append(f"{rel}：head の束ねる約束「{hub}」が、約束の印の名「{a['name']}」と違う")

    # 図の代替テキスト（2026-12-22・#273）：ほかのページの件を写して作ると、前のページの名が残る。約束の名・操作・満たすものが
    # 代替テキストに出ているかを見る。満たすものが七つ以上の図と、このサイトの枠を並べる表の図は、まとめて言い表すので見ない
    for page, (rel, a) in form["interface"].items():
        f = figs.get(f"{page}-uml")
        if not f or len(a["realizations"]) > 6 or any(o in uml_form_marks.SITE_COLS for o in a["ops"]):
            continue
        gone = [x for x in [a["name"], *a["ops"], *a["realizations"]] if x not in (f.get("alt") or "")]
        if gone:
            errs.append(f"concept-figures.json：{page}-uml の alt に、印と表の名が無い：{'・'.join(gone)}")

    old = uml_relations.behind()
    if old:
        errs.append(f"クラスと関連の線：{old}")
    old = uml_class_list.behind()
    if old:
        errs.append(old)
    old = uml_overview.behind()
    if old:
        errs.append(f"UML全体図：{old}")
    old = home_words.behind()
    if old:
        errs.append(f"HOME の「言葉から探す」：{old}")
    notes += ["UML全体図：" + x for x in uml_overview.missing(uml_overview.load()[0])]
    errs += ["論の幹：" + e for e in uml_trunk.problems(uml_trunk.load())]

    scope, lack = scope_notes(classes, marked)
    notes += scope
    errs += lack
    errs += dead_links()
    notes += map_notes()

    if errs:
        print("\n".join("NG：" + e for e in errs))
        return 1
    print(f"OK：UML の印のあるページ 概念 {len(marked)} 枚・やり方 {len(practice)} 枚・"
          f"アダプタ {len(form['interface'])} 枚・テストコード {len(form['tests'])} 枚・記録 {len(form['instances']) + len(form['results'])} 枚")
    for n in notes:
        print("知らせ：" + n)
    return 0


NEED = {"std-lib": "class か define", "own-lib": "class か define", "ext-lib": "class か define", "proc": "operations",
        "adapter": "interface", "test": "tests", "log": "instances か results"}
STOP = ("std-lib", "own-lib", "ext-lib", "proc", "adapter", "test", "log")  # pd の正本 md で、印の無いページが 0 になった種類（2026-12-24）。戻ったら止める
KPLACE = re.compile(r'<meta name="pd-knowledge-place" content="([^"]+)"')
COPY = re.compile(r"-(en|hs|summary)$")


def short(names, n=8):
    names = sorted(names)
    return "・".join(names[:n]) + (f" ほか {len(names) - n}" if len(names) > n else "")


def scope_notes(classes, marked):
    """§8.1・§8.2 の（知らせ, 止める誤り）。印の無いページは、0 になった種類（STOP）だけ止め、ほかは知らせる。"""
    out, lack = [], []
    ls = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                        cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    reader = {uml_pages.slug_of(p): p for p in uml_pages.files()}
    at = {out: k for k, (_, out) in uml_pages.SPECIAL.items()}
    missing, nosrc, copies = {}, [], []
    for x in ls:
        if not x.endswith(".html") or x.split("/")[0] not in ("pd", "cs", "as", "ks", "blog"):
            continue
        if x.endswith("-template.html") or "/_template/" in x:
            continue
        try:
            h = (REPO / x).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        km, pm = KTYPE.search(h), KPLACE.search(h)
        if not km or not pm or pm.group(1) not in ("src", "docs", "readme") or km.group(1) not in NEED:
            continue
        slug, kind = at.get(x, Path(x).stem), NEED[km.group(1)]
        if x.startswith("blog/posts/"):  # 一件だけの記録は、印も図も持たない（§8.1・2026-12-24）
            continue
        src = reader.get(slug)
        if "/translations/" in x or COPY.search(slug):
            if src and "<!--UML:" in src.read_text(encoding="utf-8"):
                copies.append(slug)
            continue
        if not src:
            nosrc.append(x)
            continue
        if not any(f"<!--UML:{k} " in src.read_text(encoding="utf-8") for k in kind.split(" か ")):
            missing.setdefault(km.group(1), []).append(slug)
    for kt in NEED:
        if missing.get(kt):
            (lack if kt in STOP else out).append(f"§8.1：{kt} のページに {NEED[kt]} の印が無い {len(missing[kt])} 枚：{short(missing[kt])}")
    if nosrc:
        lack.append(f"§8.1：印を読む原稿が分からないページ {len(nosrc)} 枚：{short(nosrc)}（pd/scripts/uml_pages.py の SPECIAL に原稿を足す）")
    if copies:
        out.append(f"§8.1：版のページが自分で印を持つ（元から受ける決まり）：{short(copies)}")
    noface = [p for p, (rel, md, bad) in marked.items()
              if "<!--CP:five-stages-->" not in md or "<!--CP:stage-reception-->" not in md]
    if noface:
        out.append(f"§8.5：サイトの二つの «interface» を実現する部品の印が無い class のページ {len(noface)} 枚：{short(noface)}")
    # «区別» の相手は、ページの無い外の語でもよい（2026-12-24・§8.5）ので数えない
    # 理由の分け方は、全ページの印を集めたモデル（pd/scripts/uml_model.py）と同じものを引く（2026-12-23）
    for k, ja in (("part", "部分"), ("assoc", "関連")):
        off = [e for e in uml_model.collect()["edges"] if e["kind"] == k and e.get("why")]
        if off:
            why = "・".join(f"{w} {n}" for w in uml_model.WHY if (n := sum(e["why"] == w for e in off)))
            out.append(f"§8.5：{ja}（{k}）の相手が、どのページの class の名でもない {len(off)} 本（{why}）："
                       + short({f"{e['page']}→{e['to']}" for e in off}))
    return out, lack


SITE = "https://uminomae.github.io/project-design-theory/"
TOPS = ("cs", "as", "ks", "blog")


def dead_links():
    """公開のページに置いた図の箱のリンク（a.uml-link）のうち、行き先のファイルか章の id が無いもの（16）"""
    ls = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.html"],
                        cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    ids, out = {}, []

    def has(p, a):
        if p not in ids:
            f = REPO / p
            ids[p] = set(re.findall(r'\bid="([^"]+)"', f.read_text(encoding="utf-8"))) if f.is_file() else None
        return ids[p] is not None and (not a or a in ids[p])
    for x in ls:
        if x.split("/")[0] not in ("pd",) + TOPS or x.endswith("-template.html") or not (REPO / x).is_file():
            continue
        h = (REPO / x).read_text(encoding="utf-8")
        base = x.removeprefix("pd/")
        for href in sorted(set(re.findall(r'<a class="uml-link" href="([^"]+)"', h))):
            to, _, a = html.unescape(href).partition("#")
            if to.startswith("http"):
                continue
            sp = posixpath.normpath(posixpath.join(posixpath.dirname(base), to)) + ("/" if to.endswith("/") or to in (".", "..") else "") if to else base
            if not has(_repo_path("" if sp in (".", "./") else sp), a):
                out.append(f"{x}：図の箱のリンク {html.unescape(href)} の行き先が無い（§8.11）")
    return out


def _repo_path(sp):
    """サイトの道（pd/ が根・cs・as・ks・blog はそのまま）を repo の道にする。"""
    sp = sp.lstrip("/")
    if sp == "" or sp.endswith("/"):
        sp += "index.html"
    return sp if sp.split("/")[0] in TOPS else "pd/" + sp


def map_notes():
    """§8.3 の目次の読み方の知らせ。目次は中身を取り込む Package（持ち主はサイト全体の Model）。"""
    ls = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                        cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    pages = {}
    for x in ls:
        if not x.endswith(".html") or x.split("/")[0] not in ("pd",) + TOPS:
            continue
        if x.endswith("-template.html") or "/_template/" in x:
            continue
        try:
            h = (REPO / x).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        km, pm = KTYPE.search(h), KPLACE.search(h)
        if km and pm:
            pages[x] = (km.group(1), pm.group(1), h)

    def own(x):  # 版のページでない
        return not COPY.search(Path(x).stem) and "/translations/" not in x

    def members(x, h):
        m = re.search(r"<main\b.*?</main>", h, re.S)
        b = m.group(0) if m else h
        # 画面のスクリプトが組む目次（cs）は、同じ一覧を static-nav に書き出している。HOME は上の帯の nav も目次と読む
        nav = "".join(re.findall(r"<!-- static-nav:start.*?static-nav:end -->", h, re.S))
        nav += "".join(re.findall(r"<nav\b.*?</nav>", h, re.S)) if x == "pd/index.html" else ""
        for t in ("nav", "footer", "header", "aside"):
            b = re.sub(rf"<{t}\b.*?</{t}>", "", b, flags=re.S)
        b += nav
        base = posixpath.dirname(x[3:] if x.startswith("pd/") else x)
        out = set()
        for href in re.findall(r'href="([^"#?]*)', b):
            if href.startswith(SITE):
                sp = href[len(SITE):]
            elif not href or href.startswith("//") or re.match(r"^[a-z]+:", href):
                continue
            else:
                sp = posixpath.normpath(posixpath.join(base, href)) + ("/" if href.endswith("/") else "")
            rp = _repo_path(sp)
            if rp in pages and rp != x:
                out.add(rp)
        return out

    # クラスと入口を兼ねるページ（§8.5・試し）も、案内の目次の型なら、中身を並べるものとして読む
    maps = [x for x, (k, pl, h) in pages.items() if (k == "map" or '<meta name="pd-dita-type" content="pdGuideMap">' in h) and pl != "outside" and own(x)]
    listed = set()
    for m in maps:
        listed |= members(m, pages[m][2])
    orphan = [x for x, (k, pl, h) in pages.items()
              if pl not in ("outside", "vendor") and own(x) and x != "pd/index.html" and x not in listed
              and not re.search(r'<meta name="robots" content="[^"]*noindex', h)]  # 検索に出さないページは、わざと目次に載せていない
    out = []
    if orphan:
        out.append(f"§8.3：どの目次の中身にも出ないページ {len(orphan)} 枚：{short(orphan)}")
    return out


if __name__ == "__main__":
    sys.exit(main())
