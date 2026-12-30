"""概念ページの UML の印から、その概念の Class の図（クラス図の SVG）を描く（試し・枝 claude/uml-model・2026-12-17）。

概念ページを一つの Class と見て、正本 md に置いた印から、定義の図を機械で描く。手で図を頼む代わりに、印が図の正本になる。
印は一行の HTML の注で、組み立て（concept_pages_markup）がページから消す。

- <!--UML:class 名前-->：このページが形にする Class（«manifest»）。ページに一つ。
  抽象（| abstract）は付けない（設計書 §8.5 の「種類と形」・2026-12-18）。
- <!--UML:define 名前-->（試し・2026-12-28）：このページは、ほかのページが形にするクラスの、章「定義」の中身を書く。class の代わりに置く。
  このページの性質・関連・制約は、そのクラスのものとして読む（設計書 §8.5「入口と定義が分かれたクラス」）。
- <!--UML:general 一般の語 | 読み-->：Generalization。この Class は、何の一種か。
- <!--UML:individual 型 | 読み-->：このページの物は、型の一つ（実例）（試し・網とモデルの二つの層・2026-12-19）。
  一つの経典・一つの本のように、個体がはっきりしたものに置く。general とは並べない。
  図では、真ん中の箱を「名 : 型」に下線を引いた実例（モデルの層）にし、属性を「枠 = 値」で書く。
  下位の組（genset）は、実例の下位クラスにはできないので、網の層の「読みの並び」として、三角の無い点線でつなぐ。
- <!--UML:attr 名 | 中身 | 種類-->：属性。種類（任意）は «» に入れて添える（たとえば、教科書の事実・模式図の約束・たとえ）。
- <!--UML:op 名 | 中身-->：操作（メソッド・2026-12-28）。クラスのすること。名は「〜する」。図では、性質の下の段に「名()」と書く。中身は図に書かない。
  中身の無い <!--UML:op 名--> は、やり方の正本 pjdhiro-howto-lib.json の一件（名は JSON と同じ。howto_lib_markup.py が見る）。
- <!--UML:wip プロパティ | 足りないもの-->・<!--UML:wip メソッド | 足りないもの-->（2026-12-29）：未完成のタグ。クラスのページに、欄ごとに一つまで。
  図では、クラスの箱の、その欄の下に黄色の帯で描く。UML全体図の説明の欄（uml_relations.py）と一覧（uml_class_list.py）にも出す。
- <!--UML:caller サイト-->・<!--UML:caller プロジェクトデザイン-->（2026-12-30）：どちらの側から呼び出せるクラスか。両方なら二行置く。
  印の無いクラスは、プロジェクトデザインの側。ai-collab/ と joushiki/ のページは、ディレクトリごとサイトの側なので置かない。
  クラス図には描かない。UML全体図で、選んだ側から呼び出せるクラスだけを見せるのに使う（uml_relations.py）。やり方のページにも置ける。
- <!--UML:assoc 相手 | 中身-->：Association。サイトの論の、ほかの Class とのつながり。
- <!--UML:part 相手 | 読み-->：全体と部分（集約）。全体の側のページにだけ置く。部分の側の図には、道具がこの印を逆から引いて、
  全体の箱とひし形を描く（wholes()・2026-12-23）。部分の側に関連の印を重ねて置かない。
- <!--UML:distinct 相手 | 中身-->：取り違えやすい隣の語との区別（«区別» はこのサイトで宣言した拡張・設計書 §8.11）。
- <!--UML:constraint 文-->：Constraint。図では { } に入れて注の箱に並べる。
- <!--UML:genset 集合の名 | 下位1・下位2・… | 強める下位-->：GeneralizationSet。下位の分け方。既定は {incomplete, overlapping}
  （分類には収まらない所が必ず出る・分けた数を前もって決めない）。
- <!--UML:genset 該当無し | わけ-->：並べる言い方が無い標準ライブラリのページに、わけを添えて置く（2026-12-24）。
  図では、下位の組の代わりに、クラスに付く注釈で「言い方の組：該当無し（わけ）」と描く。ほかの genset の印と並べない。
- <!--UML:instance 名 | 枠=値・枠=値 | 種類-->：InstanceSpecification。この Class の実例。図では下の段に、名に下線を引いて並べる。
- <!--UML:sides 箱の側の題 | 左の列の側の題-->：一般の定義と、このサイトでの使い方が、一枚の図に並ぶときに置く。図では、クラスの箱の上に
  一つ目の題を書き、左の列のうち部分と関連を薄い枠で囲んで二つ目の題を付ける。枠は見る人への区切りで、UML の要素ではない（2026-12-25）。
- 部品の印 <!--CP:five-stages--> と <!--CP:stage-reception--> があれば、サイト共通の二つの «interface» を実現する、と描く。
  印のすぐ下が「🚧」なら工事中、「該当無し」なら該当無し、最初の文が保留を言うなら保留と、箱の下に添える（実現の線は、どれでも描く）。

箱のリンク（2026-12-19）：page（サイトの根からのパス reader/falling.html、または reader/ の名 falling）を渡すと、箱を SVG の <a> で包む（links()）。
- 一般の語・関連・区別の相手：相手の概念ページへ。名は、クラスの名か、公開ページの題の頭（「とは」を除く）に一字ずつ合うものだけを引く。
  近い名を寄せない（uml_model.py と同じ）。二つに当たる名と、当たらない名は包まない。
- 性質（attr）：印を置いた章へ（印は、それを言う本文がある所に置く・concept-pages.md）。冒頭（章の前）の印は、題に名を一つの語として含む章へ（name_rank の順位の上から。「の」の後と括弧の中の決まりもそこ）。
  それも無ければ、定義の章（部品の印 definition の章）へ。
- 下位の組の一つずつ：題に名を一つの語として含む章へ。無ければ genset の印を置いた章へ。
- 二つの «interface»：その部品の章へ。「このページ」の箱は包まない。

使い方：python3 -I pd/scripts/uml_class_marks.py pd/knowledge/research/<page>/READER-<page>.md <出力の svg> [サイトの根からのパスかページの名]
"""
import functools
import html
import json
import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

MARK = re.compile(r"<!--UML:([a-z]+) (.*?)-->")
# 印の近い形（2026-12-18）：<!-- と UML のあいだの空白・小文字の uml・全角のコロン・種類の大文字・種類のあとの空白の欠け。
# 決まりの形（MARK）に合わないと、組み立ては黙って印を捨てるので、見つけたら止める
NEAR = re.compile(r"<!--\s*uml\s*[:：]\s*[^\s>]*", re.I)
STRICT_HEAD = re.compile(r"<!--UML:[a-z]+ ")
# 種類ごとの、| で区切る欄の数の最小と最大（設計書 §8.5 の印の一覧。scripts/check-uml-marks.py もここを引く）
FIELDS = {"class": (1, 1), "define": (1, 1), "general": (1, 2), "individual": (1, 2), "attr": (2, 3), "op": (1, 2), "wip": (2, 2), "caller": (1, 1), "assoc": (1, 3), "distinct": (1, 2),
          "part": (1, 2),  # 全体と部分（試し 8・§8.5）
          "constraint": (1, 1), "genset": (2, 3), "instance": (2, 3), "sides": (2, 2),
          "operations": (1, 5), "on": (1, 2),  # やり方のページの印（§8.6。二つ目の欄と on は試し 6・三つ目の欄は試し 9・四つ目の欄は試し 10・五つ目の欄は試し 13）
          "system": (1, 1), "nolink": (2, 2), "frame": (1, 1),  # つながりの全部をたどるフル版の図と、リンクしない語（試し 14・§8.6）
          "flow": (1, 3), "out": (1, 3),  # やり方のページの動き（試し 7）
          "interface": (1, 1), "tests": (1, 2), "results": (2, 2), "instances": (1, 4), "slot": (1, 1), "until": (1, 1)}  # アダプタ・テストコード・記録（§8.7）
NO_GENSET = "該当無し"  # genset の一つ目の欄がこの語なら、並べる言い方が無い。二つ目の欄は、そのわけ
WIP = ("プロパティ", "メソッド")  # 未完成のタグ（wip）を付ける欄
CALLERS = ("プロジェクトデザイン", "サイト")  # 呼び出し元の印（caller）に書ける名
CALLER = re.compile(r"<!--UML:caller (.*?)-->")
UNNAMED = re.compile(r"名の無い線 (\d+) 本")
INTERFACES = [("five-stages", "創造の5段階"), ("stage-reception", "段階の受け取られ方")]

INK = "#0f172a"
MID = "#334155"
MUTE = "#94a3b8"
NAVY = "#2e3a6e"
# 線の色（決めた・2026-12-23・§8.6）。UML の図は（フル版を除いて）、線の両端のうち数の少ない側の一つずつに、この順で色を当てる。
# 多い側に当てると、色が足りずに繰り返し、見分けられない。どれも白い地で読める濃さ
LINES = ("#1d4ed8", "#c2410c", "#15803d", "#a21caf", "#0e7490", "#b91c1c", "#6d28d9", "#a16207", "#475569", "#be185d")
# クラス図は線がどれも一つのクラスに集まるので、線のまとまりごとに一色。どのページでも同じ色にする
HUE = {"general": LINES[0], "assoc": LINES[1], "part": LINES[2], "distinct": LINES[3], "iface": LINES[4], "sub": (LINES[6], LINES[7], LINES[9])}
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"


def near_marks(md):
    """決まりの形に合わない、近い形の印を返す（見本の文字の並び）。全角の ｜ で区切った欄も、一つの欄にまとまってしまうので返す。"""
    out = []
    for x in NEAR.finditer(md):
        if not STRICT_HEAD.match(md, x.start()):
            out.append(md[x.start():x.start() + 40].split("\n")[0])
    for body in re.findall(r"<!--UML:(.*?)-->", md, re.S):
        if "｜" in body:
            out.append(f"<!--UML:{body[:40]}-->（全角の ｜ で区切っている）")
    return out


def check_near(md):
    near = near_marks(md)
    if near:
        raise ValueError("UML の印の形が決まりと違う（<!--UML:種類 中身-->・種類は小文字・欄は半角の | で区切る）：" + "・".join(near))


def callers(md):
    """呼び出し元の印（caller）。概念ページと、やり方のページの両方で使う。並びは CALLERS の順"""
    got = [x.strip() for x in CALLER.findall(md)]
    if len(set(got)) != len(got) or set(got) - set(CALLERS):
        raise ValueError(f"<!--UML:caller …--> に書けるのは「{'」と「'.join(CALLERS)}」で、ページに一つずつ")
    return [x for x in CALLERS if x in got]


def parse(md):
    check_near(md)
    m = {"class": None, "define": False, "general": [], "individual": [], "attr": [], "op": [], "wip": [], "caller": callers(md), "part": [], "assoc": [], "distinct": [], "constraint": [], "genset": [], "genset_none": None, "instance": [], "sides": []}
    refs = []  # 接続の印（関連の三つ目の欄・§8.5）：（相手, 参照している所の名）。確かめるのは uml_refs.py
    named = {}
    for kind, body in MARK.findall(md):
        if kind not in m or kind not in FIELDS:
            raise ValueError(f"<!--UML:{kind} …--> は知らない印")
        if kind == "caller":
            continue  # callers() が読む
        parts = [x.strip() for x in body.split("|")]
        lo = FIELDS[kind][0]
        if len(parts) < lo or not all(parts[:lo]):
            raise ValueError(f"<!--UML:{kind} {body.strip()[:40]}--> の欄が足りない（| で区切る欄が {lo} つは要る）")
        if kind in ("class", "define"):
            if m["class"]:
                raise ValueError("<!--UML:class …--> か <!--UML:define …--> がページに二つある")
            m["class"], m["define"] = parts[0], kind == "define"
        elif kind == "constraint":
            m["constraint"].append(parts[0])
        elif kind == "attr":
            m["attr"].append((parts[0], parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""))
        elif kind == "wip":
            if parts[0] not in WIP or parts[0] in dict(m["wip"]):
                raise ValueError(f"<!--UML:wip …--> の一つ目の欄は「{'」か「'.join(WIP)}」で、ページに一つずつ")
            m["wip"].append((parts[0], parts[1]))
        elif kind == "instance":
            m["instance"].append((parts[0], [x.strip() for x in parts[1].split("・")] if len(parts) > 1 else [], parts[2] if len(parts) > 2 else ""))
        elif kind == "genset" and parts[0] == NO_GENSET:
            if len(parts) > 2 or m["genset_none"]:
                raise ValueError("<!--UML:genset 該当無し | わけ--> は、ページに一つ・欄は二つ")
            m["genset_none"] = parts[1]
        elif kind == "genset":
            m["genset"].append((parts[0], [x.strip() for x in parts[1].split("・")], parts[2] if len(parts) > 2 else ""))
        else:
            m[kind].append((parts[0], parts[1] if len(parts) > 1 else ""))
            if kind == "assoc" and len(parts) > 2:
                refs.append((parts[0], parts[2]))
                named[(parts[0], parts[1])] = parts[2]
    m["refs"] = refs
    m["named"] = named  # （相手, 読み）→ 接続の印。同じ相手へ線が二本あるとき、名を取り違えないため（2026-12-30）
    m["interfaces"] = [(ja, state(md, cid)) for cid, ja in INTERFACES if f"<!--CP:{cid}-->" in md]
    if not m["class"]:
        raise ValueError("<!--UML:class …-->（か <!--UML:define …-->）が無い")
    if m["genset_none"] and m["genset"]:
        raise ValueError("genset の「該当無し」と、下位の組を、同じページに並べない")
    if len(m["sides"]) > 1 or (m["sides"] and (m["individual"] or not (m["part"] or m["assoc"]))):
        raise ValueError("<!--UML:sides …--> は、部分か関連の印があるページに一つだけ置く（individual とは並べない）")
    if len(m["individual"]) > 1:
        raise ValueError("<!--UML:individual …--> がページに二つある")
    if m["individual"] and m["general"]:
        raise ValueError("individual と general の印を、同じページに並べない（一つの物は、何かの一種でなく、何かの一つ）")
    return m


def wip_note(m):
    """図の代わりの文（alt）に足す一文。タグが無ければ空"""
    return "未完成の印が、" + "、".join(f"{k}の欄（{v}）" for k, v in m["wip"]) + "に付いています。" if m["wip"] else ""


def wip_fault(m):
    """未完成のタグに書いた、名の無い線の数の誤り。合っていれば None"""
    now = len(m["assoc"]) - len(m["refs"])
    for name, why in m["wip"]:
        x = UNNAMED.search(why)
        if x and int(x.group(1)) != now:
            return f"wip の印（{name}）の「{x.group(0)}」が、今の数 {now} と違う"
    return None


def state(md, cid):
    """部品の印のすぐ下の段から、章の状態を読む：工事中（🚧）・該当無し・中身あり（空の文字列）"""
    rest = md.split(f"<!--CP:{cid}-->", 1)[1]
    for ln in rest.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("<!--"):
            continue
        if ln.startswith("🚧"):
            return "工事中"
        if ln.startswith("該当無し"):
            return "該当無し"
        if "保留" in ln.split("。")[0]:  # 材料を置き、当てはめを保留している（最初の文で言う）
            return "保留"
        return ""
    return ""


ROOT = Path(__file__).resolve().parents[2]
FIVE_SEC_ID = "創造の5段階"  # concept_pages_markup.FIVE_SEC_ID（章の題を変える前の id を保つ）
HEAD = re.compile(r"^(#{2,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")


def gfm_id(t):
    """pandoc の gfm の見出しの id（小文字・字と数と空白と - _ だけを残し、空白を - に）。インラインの書式は外す"""
    t = re.sub(r"\s", " ", plain_title(t).lower())  # 全角の空白も - になる
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def sections(md):
    """見出し（## 以下）の並び：(行の番号, 題, id)。同じ id は pandoc のとおり -1・-2 を付ける。コードの囲みの中は見ない"""
    out, seen, fence = [], {}, False
    for i, ln in enumerate(md.splitlines()):
        if ln.lstrip().startswith("```"):
            fence = not fence
            continue
        m = None if fence else HEAD.match(ln)
        if not m:
            continue
        own = re.search(r"\s*\{#([^{}]+)\}$", m.group(2))
        if own:  # 正本が HTML のページは、その HTML の id をそのまま使う（uml_pages.as_md・2026-12-24）
            out.append((i, m.group(2)[:own.start()], own.group(1)))
            continue
        base = gfm_id(m.group(2))
        if base == gfm_id("創造の5段階にあてはめると"):
            base = FIVE_SEC_ID  # 章の id は前の題のまま保たれる（concept_pages_markup.keep_ids・2026-12-21）
        n = seen.get(base, 0)
        seen[base] = n + 1
        out.append((i, m.group(2), base if n == 0 else f"{base}-{n}"))
    return out


BASE = "https://uminomae.github.io/project-design-theory/"


def site_path(page):
    """ページの指し方を、サイトの根からのパス（reader/falling.html・cs/index.html）にそろえる。
    / を含まない名（concept-figures.json の page）は、概念ページの置き場 reader/ の名と読む"""
    import uml_pages
    page = str(page).removeprefix("pd/")
    page = uml_pages.SITE.get(page, page)
    return page if "/" in page else f"reader/{page}.html"


def _title(path):
    m = re.search(r"<title>(.*?)</title>", Path(path).read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1)).strip() if m else ""


@functools.lru_cache(maxsize=1)
def page_index():
    """名 → 公開の URL と、サイトの根からのパス → 公開の URL。
    クラスの名（正本 md の class の印）を先に、次に公開ページの題の頭。二つに当たる名は None。
    索引は、生成済みの pd/pages.json と、組み立ての表（build-reader-lp.py の PAGES）の両方から作る。
    表のページは雛形の題を使うので、まだ一度も組み立てていない新しい概念ページも 1 回目からリンクになる（2026-12-19）。
    鍵はファイル名の幹でなく、サイトの根からのパス（pd・cs・as・ks の index を一つにつぶさないため）"""
    import importlib.util
    pages = [(p["path"].removeprefix("pd/"), p["url"], p.get("title") or "")
             for p in json.loads((ROOT / "pd/pages.json").read_text(encoding="utf-8"))["pages"]
             if p.get("lang") == "ja" and not p.get("path", "").startswith("blog/") and p.get("url")]
    spec = importlib.util.spec_from_file_location("_build_reader_lp", ROOT / "pd/scripts/build-reader-lp.py")
    blp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(blp)
    marks = {}  # サイトの根からのパス → クラスの名
    for src, tpl, out, _ in blp.PAGES:
        sp = out.relative_to(ROOT / "pd").as_posix()
        if not any(x[0] == sp for x in pages):
            t = tpl if not out.exists() else out
            if re.search(r'<html lang="ja"', Path(t).read_text(encoding="utf-8")):
                pages.append((sp, BASE + sp, _title(t)))
        m = src.exists() and re.search(r"<!--UML:class (.*?)-->", src.read_text(encoding="utf-8"))
        # 概念ページが無く、やり方のページ自身がクラスを形にするもの（operations の三つ目の欄「このページ」）も引く
        m = m or (src.exists() and re.search(r"<!--UML:operations ([^|>]*?) *\|[^|>]*\| *このページ *(?:\|[^>]*)?-->", src.read_text(encoding="utf-8")))
        if m:
            marks[sp] = m.group(1).strip()
    import uml_pages
    for k, (src, _) in uml_pages.SPECIAL.items():  # cs・ks と、正本が HTML のページ（2026-12-24）
        m = re.search(r"<!--UML:class (.*?)-->", uml_pages.text_of(ROOT / src))
        if m:
            marks[uml_pages.SITE[k]] = m.group(1).strip()
    url_of = {}
    full, head = {}, {}  # 題の全体（副題の無い題）と、題の頭（「：」「 — 」の前）
    for sp, url, title in pages:
        url_of.setdefault(sp, url)
        main = title.split(" | ")[0].strip()
        for d, k in ((full, main), (head, re.split(r"：| — ", main)[0].strip())):
            for k2 in {k, re.sub(r"(とは|の定義)$", "", k)} - {""}:
                d.setdefault(k2, set()).add(url)
    idx = {k: (next(iter(v)) if len(v) == 1 else None) for k, v in head.items()}
    idx.update({k: next(iter(v)) for k, v in full.items() if len(v) == 1})
    idx.update({n: url_of[sp] for sp, n in marks.items() if sp in url_of})
    return idx, url_of


@functools.lru_cache(maxsize=1)
def _whole_index():
    out = {}
    for p in sorted((ROOT / "pd/knowledge/research").glob("*/READER-*.md")):
        t = p.read_text(encoding="utf-8")
        c = re.search(r"<!--UML:class (.*?)-->", t)
        for body in re.findall(r"<!--UML:part (.*?)-->", t) if c else []:
            a, _, b = (x.strip() for x in body.partition("|"))
            out.setdefault(a, []).append((c.group(1).strip(), b))
    return out


def wholes(name):
    """この概念を部分に持つ全体：[(全体の名, 読み)]。全体の側の part の印から引く"""
    return _whole_index().get(name, [])


def rel_url(frm, to):
    """公開の URL から、ページから見た相対のリンクを作る"""
    a, b = urlparse(frm).path, urlparse(to).path
    r = posixpath.relpath(b if not b.endswith("/") else b + "index.html", posixpath.dirname(a))
    return r.removesuffix("index.html") or "./"


# 題の中で名が一つの語として立つか（2026-12-19）。一字ずつ含むだけでは当てない
# （「差」が「新しい差なのか」に、「視点」が「教育の視点で見る」に当たらないように）。当たり方に順位を付け、
# 上の順位の章を先に取る（同じ順位ならページの先の章）：
# 0 題が名そのもの／1 題が名で始まる／2 前が区切り・「と」「や」、後が題の終わり・区切り・助詞
# ／3 「の」の後で、題の終わりか「は」の前（その章の主題。「オイラーの式」「六つの面は」）
# ／4 括弧の頭の二字以上の名で、すぐ後が助詞でない（「（森田正馬）」の「森田」。「（型の中の…）」の「型」は当てない）
OPEN = re.escape("「『（(〈《【［[“")
CLOSE = re.escape("」』）)〉》】］]”")
SEP = r"\s・、，,。：:—–\-／/？?！!"
PARTICLE = "はがをのとにでもへやなか"
NAME_PRE = rf"(?:^|(?<=[{OPEN}{SEP}])|(?<=[とや]))"
NAME_POST = rf"(?=$|[{CLOSE}{SEP}]|として|から|まで|[{PARTICLE}])"


def plain_title(title):
    """題からインラインの書式（HTML のタグ・リンク・コード・強調）と文字参照を外す。gfm_id もこれで外す"""
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
    t = re.sub(r"<[^>]+>", "", t).replace("`", "").replace("*", "")
    return html.unescape(t).strip()


def name_rank(n, title):
    """題の中で名がどう立つかの順位（上の決まりの 0〜4）。立たなければ None"""
    n = (n or "").replace("`", "").replace("*", "").strip()
    if not n:
        return None
    t, e = plain_title(title), re.escape(n)
    pats = (
        rf"^{e}$",
        rf"^{e}{NAME_POST}",
        NAME_PRE + e + NAME_POST,
        rf"(?<=の){e}(?=$|[{CLOSE}]|は)",
        rf"[（(]{e}(?![{PARTICLE}])[^（()）]*[）)]" if len(n) >= 2 else None,
    )
    return next((r for r, x in enumerate(pats) if x and re.search(x, t)), None)


def names_in(n, title):
    """題の中に、名が一つの語として立っていれば真"""
    return name_rank(n, title) is not None


class Chapters:
    """図の箱から、同じページの章へ飛ぶ行き先を引く（やり方・アダプタ・テストコード・記録の図・2026-12-25）。
    章の id は sections() と同じもの。題は、頭の番号・リンク・強調を外して照らす"""

    def __init__(self, md):
        self.secs = [(i, self.norm(t), k) for i, t, k in sections(md)]
        self.lines = md.splitlines()

    @staticmethod
    def norm(t):
        return re.sub(r"^[0-9]+　", "", plain_title(re.sub(r"\s*\{#[^{}]+\}$", "", t))).strip()

    def line(self, mark):
        """印（文字列）のある行の番号"""
        return next((i for i, ln in enumerate(self.lines) if mark in ln), 0)

    def at(self, i):
        """i 行目を持つ章。冒頭（どの章よりも前）なら None"""
        h = [k for j, _, k in self.secs if j < i]
        return "#" + h[-1] if h else None

    def holds(self, text, start=0):
        """start 行目からあとで、text を含む最初の行の章。無ければ None"""
        i = next((j for j, ln in enumerate(self.lines) if j >= start and text in ln), None)
        return None if i is None else self.at(i)

    def named(self, title, start=0, heads=()):
        """start 行目からあとで、題が title そのものか、title に heads のどれかが続く章 (行, 行き先)。無ければ (start, None)"""
        t = self.norm(title)
        ok = lambda x: x == t or any(x.startswith(t + h) for h in heads)
        return next(((j, "#" + k) for j, x, k in self.secs if j >= start and ok(x)), (start, None))


def here_url(page):
    """ページの公開の URL。/ を含まない名は reader/ を先に、無ければ同じ名のページが一つだけならそれ（AI 協働の棚など）"""
    _, url_of = page_index()
    sp = site_path(page)
    same = [u for k, u in url_of.items() if posixpath.basename(k) == posixpath.basename(sp)]
    return url_of.get(sp) or (same[0] if len(same) == 1 else None)


@functools.lru_cache(maxsize=1)
def _interface_index():
    import uml_pages
    out = {}
    for p in uml_pages.files():
        m = re.search(r"<!--UML:interface (.+?)-->", uml_pages.text_of(p))
        if m:
            out.setdefault(m[1].strip(), []).append(uml_pages.slug_of(p))
    return out


def interface_page(name, page):
    """約束の名を置いたアダプタのページへの道。二枚以上か、無ければ None"""
    at = _interface_index().get(name, [])
    return page_rel(page, here_url(at[0])) if len(at) == 1 else None


def class_page(name, page):
    """クラスの名を形にするページへの道。自分自身か、無ければ None"""
    return page_rel(page, page_index()[0].get(name))


def page_rel(page, url):
    here = here_url(page) if page else None
    return rel_url(here, url) if here and url and url != here else None


def links(md, page):
    """箱ごとの行き先。{"page": {名: href}, "attr": {名: #id}, "sub": {名: #id}, "iface": {名: #id}, "miss": [名…]}"""
    idx, url_of = page_index()
    here = url_of.get(site_path(page))
    secs = sections(md)
    lines = md.splitlines()

    def sec_at(i):
        h = [s for s in secs if s[0] < i]
        return h[-1][2] if h else None

    def sec_named(n):
        h = [(r, k, s[2]) for k, s in enumerate(secs) if (r := name_rank(n, s[1])) is not None]
        return min(h)[2] if h else None

    # 冒頭の性質の印で、題に名を含む章も無いものは、定義の章（部品の印 definition の章）へ
    defn = next((sec_at(i) for i, ln in enumerate(lines) if "<!--CP:definition-->" in ln), None)
    out = {"page": {}, "attr": {}, "op": {}, "sub": {}, "iface": {}, "miss": []}
    for i, ln in enumerate(lines):
        for kind, body in MARK.findall(ln):
            parts = [x.strip() for x in body.split("|")]
            if kind in ("general", "part", "assoc", "distinct"):
                u = idx.get(parts[0])
                if u and here and u != here:
                    out["page"][parts[0]] = rel_url(here, u)
                elif u != here or not here:
                    out["miss"].append(parts[0])
            elif kind in ("attr", "op"):
                t = sec_at(i) or sec_named(parts[0]) or defn
                if t:
                    out[kind][parts[0]] = "#" + t
                else:
                    out["miss"].append(parts[0])
            elif kind == "genset" and parts[0] != NO_GENSET:
                for sub in (x.strip() for x in parts[1].split("・")):
                    t = sec_named(sub) or sec_at(i)
                    if t:
                        out["sub"][sub] = "#" + t
                    else:
                        out["miss"].append(sub)
    c = re.search(r"<!--UML:(?:class|define) (.*?)-->", md)
    for w, _ in wholes(c.group(1).strip()) if c else []:
        if here and idx.get(w):
            out["page"][w] = rel_url(here, idx[w])
        else:
            out["miss"].append(w)
    for cid, ja in INTERFACES:
        if f"<!--CP:{cid}-->" in md:
            if cid == "five-stages":
                out["iface"][ja] = "#" + FIVE_SEC_ID
            else:
                t = sec_at(next(i for i, ln in enumerate(lines) if f"<!--CP:{cid}-->" in ln))
                if t:
                    out["iface"][ja] = "#" + t
    return out


LONG = 10  # 名に続く字は、この字数から青くしない（箱の中が青ばかりになるため・2026-12-25）


def blue(text, n, name=1):
    """青くする字の番号の並び。名（name 番目）はいつも。それに続く n 行の字 text は、LONG 字より短いときだけ"""
    return [name, *range(name + 1, name + 1 + n)] if len(text) < LONG else [name]


def wrap(href, label, parts, name=1):
    """箱を <a> で包む。label は読み上げと hover の題（<title>）。parts の name 番目（いくつかあれば並び）の text に、リンクの字の色の印を付ける（下線は実例の書き方なので使わない）"""
    if not href:
        return parts
    parts = list(parts)
    for n in (name,) if isinstance(name, int) else name:
        parts[n] = parts[n].replace("<text ", '<text class="uml-link__name" ', 1)
    return [f'<a class="uml-link" href="{esc(href)}" aria-label="{esc(label)}"><title>{esc(label)}</title>'] + parts + ["</a>"]


def page_mark(x, y):
    """別のページへ飛ぶ箱の右上に置く、紙の印（link-mark.css の --link-mark-page と同じ線画・DESIGN-RULES §13）"""
    return (f'<path transform="translate({x} {y}) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" '
            f'fill="none" stroke="{MID}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>')


def esc(s):
    return html.escape(s, quote=True)


def text(x, y, s, size=22, anchor="middle", weight=None, fill=INK):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}>{esc(s)}</text>'


def ems(s, half=0.6):
    """字の幅の見積もり（全角を 1、半角を half 字とする字数）。小数を一字ずつ足すと、Python 3.12 から sum() の足し方が
    変わったので末尾の差が出て、字の大きさの境目をまたぐ。字を数えてから一度だけ掛ける（2026-12-23）"""
    k = sum(1 for c in s if ord(c) < 0x2E80)
    return (len(s) - k) + k * half


def fit_size(s, size, room):
    """箱の幅 room に収まるよう、字の大きさを下げる（全角を 1、半角を 0.6 字と見積もる。0.55 では、半角の混じる行が箱を 2 ほど越えた・2026-12-22）"""
    em = ems(s)
    return size if em * size <= room else max(11, int(room / em))


def em_width(s, size):
    """字の幅の見積もり（全角を 1、半角を 0.6 字。折り返しははみ出さない側に見積もる）"""
    return ems(s) * size


# 行の頭に置かない字と、そこで切ってよい字（後ろで切る）
NO_HEAD = set("、。，．・）」』】〕：！？ー")
BREAK_AFTER = set("、。，・）」』 ")


def wrap_text(s, size, room, room_rest=None):
    """s を、一行目は room、二行目からは room_rest（無ければ room）に収まる行に折る。
    箱の幅は左右の列に挟まれて広げられないので、長い性質の行は箱の中で折り返す（2026-12-22。前は箱を 600 で止め、行が右にはみ出した）。
    切る所は、はみ出す手前の 8 字のうちの読点・中黒・閉じ括弧の後を選び、無ければ字の境で切る。行の頭に句読点を置かない"""
    room_rest = room if room_rest is None else room_rest
    lines, cur = [], ""
    for ch in s:
        r = room if not lines else room_rest
        if cur and em_width(cur + ch, size) > r:
            cut = next((i + 1 for i in range(len(cur) - 1, max(0, len(cur) - 8) - 1, -1) if cur[i] in BREAK_AFTER), None)
            if not (cut and cut < len(cur)):
                cut = len(cur) - 1 if ch in NO_HEAD and len(cur) > 1 else len(cur)  # 句読点を頭に置かないよう、一字前で切る
            lines.append(cur[:cut].rstrip())
            cur = cur[cut:]
        cur += ch
    lines.append(cur)
    return [ln for ln in lines if ln] or [""]


def box(x, y, w, h, fill="#ffffff", stroke=MID, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'  # クラスの箱は四角（UML 2.5.1 §9.2.4。角の丸い四角は動き）


def note(x, y, w, h, stroke=MUTE):
    """注釈：右上の角を折った四角（UML 2.5.1 §7.2.4）。付く相手とは、矢じりの無い破線で結ぶ"""
    k = 12
    return (f'<path class="uml-link__edge" d="M{x} {y}H{x + w - k}L{x + w} {y + k}V{y + h}H{x}Z" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
            f'<path d="M{x + w - k} {y}V{y + k}H{x + w}" fill="none" stroke="{stroke}" stroke-width="2"/>')


def line(pts, marker=None, dash=None, stroke=MID):
    """折れ線。矢印の先は marker でなく path で描く（小窓・拡大は写しから id を外すので、marker は消える）"""
    import math
    d = f' stroke-dasharray="{dash}"' if dash else ""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    L, Wd = 16, 8
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a)
    px, py = -math.sin(a) * Wd, math.cos(a) * Wd
    pts2 = list(pts)
    if marker == "tri":
        pts2[-1] = (round(bx, 1), round(by, 1))  # 白抜きの三角の中に線を入れない
    p = " ".join(f"{x},{y}" for x, y in pts2)
    out = f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="2"{d}/>'
    tip = f"{x2},{y2}"
    l1 = f"{bx + px:.1f},{by + py:.1f}"
    r1 = f"{bx - px:.1f},{by - py:.1f}"
    if marker == "tri":
        out += f'<path d="M{tip} L{l1} L{r1} Z" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
    elif marker == "open":
        out += f'<path d="M{l1} L{tip} L{r1}" fill="none" stroke="{stroke}" stroke-width="2"/>'
    return out


def draw(m, L=None):
    """L は links() の行き先（無ければ、箱を包まない）"""
    L = L or {"page": {}, "attr": {}, "op": {}, "sub": {}, "iface": {}}
    # 左につながりの列がある図は、線のそばに読みを書く分だけ、真ん中と右を SH ずらす（読みは、箱の中でなく線のそばに置く・§8.11）
    SH = 240 if m["part"] or m["assoc"] or m["distinct"] or wholes(m["class"]) else 0
    W = 1200 + SH
    out = []
    # 中央：一般の語 → Class
    cx, cw = 600 + SH, 380
    top = 30
    if m["general"]:
        g, gread = m["general"][0]
        gh = L["page"].get(g)
        out += wrap(gh, f"{g}のページへ", [box(cx - 130, top, 260, 60), text(cx, top + 38, g, fit_size(g, 22, 220))]
                    + ([page_mark(cx + 112, top + 4)] if gh else []))
        out.append(text(cx + 142, top + 22, "一般の語", 15, anchor="start", fill=MID))
        gy = top + 60
        top += 160  # 一般の語の箱と Class の箱のあいだに、「このページ」の箱を置く間（判断 j6・2026-12-18）
    else:
        top += 80  # Class の箱の上に「このページ」の箱を置く間（判断 j6・2026-12-18）
    attrs = m["attr"]
    # 性質の行の間。行が章へのリンクなら 56 に広げ、押せる帯を行の間いっぱいに敷く。スマホの拡大は 1 単位 0.9px 以上で
    # 出す（reader-flow.css）ので、帯は 44px を超える（DESIGN-RULES のタッチターゲット・2026-12-19）
    ap = 56 if any(L["attr"].get(a) for a, _, _ in attrs) else 34
    # 性質は「名 = 中身」。「：」の後ろは型と読まれる（UML 2.5.1 §9.5.4）。記述の種類（ステレオタイプ）は名の前に置く（§12.3.4）
    row_of = lambda a, v, k: (f"«{k}» " if k else "") + (f"{a} = {v}" if v else a)
    longest = max([len(m["class"]) * 26 + 36] + [em_width(row_of(*x), 19) + 40 for x in attrs] + [em_width(n + "()", 19) + 40 for n, _ in m["op"]])
    cw = min(max(380, longest), 600)
    # 性質の行は、箱（幅 600 まで）に収まらなければ折り返す。行が増えた分（一行 24）だけ、その性質の段を高くする
    ind = m["individual"][0] if m["individual"] else None
    LH = 24
    rows_txt = []
    for a, v, k in attrs:
        rows_txt.append(wrap_text(row_of(a, v, k), 19, cw - 32))
    row_h = [ap + LH * (len(t) - 1) for t in rows_txt]
    ch = 78 + (sum(row_h) if attrs else ap)
    # 操作の区画（2026-12-28）：性質の下に線を引いて、やり方の名を並べる
    LO = L.get("op", {})
    op_txt = [wrap_text(o + "()", 19, cw - 32) for o, _ in m["op"]]
    op_h = [(56 if LO.get(o) else 34) + LH * (len(t) - 1) for (o, _), t in zip(m["op"], op_txt)]
    # 未完成のタグ（wip・2026-12-29）：欄の下に、黄色の帯で足りないものを書く
    wip = {k: wrap_text(f"🚧 未完成：{v}", 17, cw - 32) for k, v in m["wip"]}
    wip_h = {k: 36 + LH * (len(t) - 1) for k, t in wip.items()}
    ch += wip_h.get("プロパティ", 0)
    attr_bot = ch
    ch += (13 + sum(op_h) if m["op"] else 0) + wip_h.get("メソッド", 0)
    whole = wholes(m["class"])
    nleft = len(whole) + len(m["part"]) + len(m["assoc"]) + len(m["distinct"])
    if nleft > 5:  # 左の列が長いときは、クラスの箱を列の中ほどへ下げて、線を広げる
        top = max(top, 40 + nleft * 60 / 2 - ch / 2)
    out.append(box(cx - cw / 2, top, cw, ch, fill="#eef0f7", stroke=NAVY, sw=3))
    # «manifest» は箱の頭に書かず、「このページ」から Class への点線の矢に付ける（判断 j6・2026-12-18。下の右の列で描く）
    if ind:
        # モデルの層：このページの物は、型の一つ（実例）。名に下線を引く（UML §9.8.4 の記法）
        lab = f"{m['class']} : {ind[0]}"
        out.append(text(cx, top + 44, lab, 26, weight="700"))
        tw = ems(lab, 0.55) * 26
        out.append(f'<line x1="{cx - tw / 2:.0f}" y1="{top + 52}" x2="{cx + tw / 2:.0f}" y2="{top + 52}" stroke="{INK}" stroke-width="2"/>')
        out.append(text(cx + cw / 2, top - 10, "モデルの層：一つの物（実例）", 15, anchor="end", fill=NAVY))
        if ind[1]:
            out.append(text(cx + 12, top + ch + 24, ind[1], 15, anchor="start", fill=MID))
    else:
        out.append(text(cx, top + 44, m["class"], 26, weight="700"))
    # このページ（成果物）が Class を形にする：「このページ」の箱から、箱の上の辺へ «manifest» の点線の矢（判断 j6・2026-12-18）。
    # 置くのは Class の箱の左上。上の一般の語の箱と汎化の矢より左、左の列からの線より右で、どの図でも空いている
    px = cx - cw / 2
    out.append(box(px, top - 86, 150, 46, stroke=MID))
    out.append(text(px + 75, top - 69, "«artifact»", 13, fill=MID))
    out.append(text(px + 75, top - 49, "このページ", 16))
    out.append(line([(px + 75, top - 40), (px + 75, top)], marker="open", dash="6 5"))
    out.append(text(px + 85, top - 16, "«manifest»", 14, anchor="start", fill=MID))
    out.append(f'<line x1="{cx - cw / 2}" y1="{top + 68}" x2="{cx + cw / 2}" y2="{top + 68}" stroke="{NAVY}" stroke-width="2"/>')
    def wip_band(k, bottom):
        yb = bottom - wip_h[k]
        out.append(f'<rect x="{cx - cw / 2 + 1.5}" y="{yb}" width="{cw - 3}" height="{wip_h[k] - 1.5}" fill="#fff1c2"/>')
        out.extend(text(cx - cw / 2 + 18, yb + 24 + LH * j, t, 17, anchor="start") for j, t in enumerate(wip[k]))

    if "プロパティ" in wip:
        wip_band("プロパティ", top + attr_bot)
    if "メソッド" in wip:
        wip_band("メソッド", top + ch)
    y0 = top + 81
    for i, (a, v, k) in enumerate(attrs):
        ay = y0 + ap // 2
        ah = L["attr"].get(a)
        row = [text(cx - cw / 2 + 18, ay + LH * j, t, 19, anchor="start") for j, t in enumerate(rows_txt[i])]
        if ah:  # 折り返した二行目からも、一行目（wrap が印を付ける）と同じ色にする
            row[1:len(rows_txt[i])] = [r.replace("<text ", '<text class="uml-link__name" ', 1) for r in row[1:len(rows_txt[i])]]
        if ah:  # 性質は箱でなく行なので、押せる広さの透明な帯を敷く
            row.insert(0, f'<rect class="uml-link__hit" x="{cx - cw / 2 + 6}" y="{y0 - 6}" width="{cw - 12}" height="{row_h[i] - 2}" rx="4" fill="#ffffff" fill-opacity="0"/>')
        out += wrap(ah, f"性質「{a}」の章へ", row, name=1 if ah else 0)
        y0 += row_h[i]
    if m["op"] or "メソッド" in wip:
        oy = top + attr_bot
        out.append(f'<line x1="{cx - cw / 2}" y1="{oy}" x2="{cx + cw / 2}" y2="{oy}" stroke="{NAVY}" stroke-width="2"/>')
        oy += 13
        for (o, _), t, h in zip(m["op"], op_txt, op_h):
            oh = LO.get(o)
            row = [text(cx - cw / 2 + 18, oy + (h - LH * (len(t) - 1)) // 2 + LH * j, x, 19, anchor="start") for j, x in enumerate(t)]
            if oh:
                row[1:] = [r.replace("<text ", '<text class="uml-link__name" ', 1) for r in row[1:]]
                row.insert(0, f'<rect class="uml-link__hit" x="{cx - cw / 2 + 6}" y="{oy - 6}" width="{cw - 12}" height="{h - 2}" rx="4" fill="#ffffff" fill-opacity="0"/>')
            out += wrap(oh, f"メソッド「{o}」の章へ", row, name=1 if oh else 0)
            oy += h
    if m["general"]:
        out.append(line([(cx, top), (cx, gy)], marker="tri", stroke=HUE["general"]))
        # 読みの文は矢印の右に置く。右の実現の線に届くなら、その手前で折り返す
        room = (max(890 + SH, cx + cw / 2 + 15) - 12 - (cx + 16)) if m["interfaces"] else (W - 20 - (cx + 16))
        n = max(8, int(room // 16))
        rows = [gread[i:i + n] for i in range(0, len(gread), n)]
        for i, r in enumerate(rows):
            out.append(text(cx + 16, gy + 58 - 10 * (len(rows) - 1) + 20 * i, r, 16, anchor="start", fill=HUE["general"]))
    cls_top, cls_bot = top, top + ch
    cls_mid = top + ch / 2

    # 左：つながり（assoc）と区別（distinct）
    ly = 40
    if ind and (m["assoc"] or m["distinct"]):
        out.append(text(20, 26, "網の層：語と概念のつながり", 15, anchor="start", fill=MID))
    if m["sides"]:
        out.append(text(cx + cw / 2, top - 10, m["sides"][0][0], 15, anchor="end", weight="700", fill=NAVY))
        out.append(text(20, 26, m["sides"][0][1], 15, anchor="start", weight="700", fill=NAVY))
    elif m["part"] and not ind:
        out.append(text(20, 26, f"{m['class']}の部分", 15, anchor="start", fill=MID))
    left = [(n, v, "part") for n, v in m["part"]] + [(n, f"{v}として持つ" if v else "部分として持つ", "whole") for n, v in whole] + [(n, v, "assoc") for n, v in m["assoc"]] + [(n, v, "distinct") for n, v in m["distinct"]]
    tight = len(left) > 5  # 多いときは箱を詰める
    bh, step = (44, 60) if tight else (52, 84)
    bx1, stub = 230, 476  # 箱の右の端と、読みを上に書く横の線の終わり
    if whole and not m["part"]:  # 全体の箱（列の頭）からのひし形の線が、折れずにクラスの箱へ入る高さまで、列を下げる（2026-12-23）
        ly = max(ly, cls_top + 14 - bh / 2)
    if m["part"]:
        # 全体と部分（集約）：部分の線を一本の背骨にまとめ、全体の側に白抜きのひし形を一つ置く（試し 8・2026-12-23）
        mids = [ly + bh / 2 + step * i for i in range(len(m["part"]))]
        edge = cx - cw / 2
        sx, py = stub + max(4, (edge - 24 - stub) / 2), min(max(sum(mids) / len(mids), cls_top + 14), cls_bot - 14)
        out += [f'<polyline points="{bx1},{my} {sx},{my}" fill="none" stroke="{HUE["part"]}" stroke-width="2"/>' for my in mids]
        out.append(f'<polyline points="{sx},{min(mids + [py])} {sx},{max(mids + [py])}" fill="none" stroke="{HUE["part"]}" stroke-width="2"/>'
                   f'<polyline points="{sx},{py} {edge - 24},{py}" fill="none" stroke="{HUE["part"]}" stroke-width="2"/>'
                   f'<path d="M{edge},{py} L{edge - 12},{py - 8} L{edge - 24},{py} L{edge - 12},{py + 8} Z" fill="#ffffff" stroke="{HUE["part"]}" stroke-width="2"/>')
    if m["sides"]:  # 部分と関連の箱だけを囲む。区別の相手は、枠の外に置く
        k_in = len(m["part"]) + len(whole) + len(m["assoc"])
        out.append(f'<rect x="8" y="{ly - 7}" width="{bx1 - 3}" height="{step * k_in - (step - bh) + 14}" rx="8" fill="none" stroke="{MUTE}" stroke-width="2"/>')
    for n, v, k in left:
        tag = "«区別» " if k == "distinct" else "«つながり» " if k == "assoc" and ind else ""
        sub, nh, my, room = tag + v, L["page"].get(n), ly + bh / 2, stub - bx1 - 14
        pad = 26 if k == "whole" or tag else 8  # 矢じり・ひし形に字が触れない間
        room -= pad - 8
        ss = fit_size(sub, 15, room)
        two = [sub]
        if em_width(sub, ss) > room:  # いちばん小さい字でも収まらない読みは、二行か三行に折る
            ss = 13
            two = wrap_text(sub, ss, room)
            while len(two) > (2 if ss > 11 else 3) and ss > 8:  # 11 の字でも二行に収まらなければ、三行まで折る
                ss -= 1
                two = wrap_text(sub, ss, room)
        nroom = bx1 - 20 - (48 if nh else 16)
        ns = fit_size(n, 18 if tight else 20, nroom)
        nl = [n] if ns >= 14 else wrap_text(n, 14, nroom)  # 14 より小さくなる長い名は、二行に折る
        if len(nl) > 2 or (len(nl) == 2 and len(nl[1]) < 3 and ns >= 11):  # 一、二字だけ残る折り返しはしない
            nl = [n]
            for s in (13, 12, 11):  # 一行でもはみ出す名は、二行に収まる字の大きさまで下げて折る（2026-12-28）
                if em_width(n, ns) > nroom and len(wrap_text(n, s, nroom)) == 2:
                    nl, ns = wrap_text(n, s, nroom), s
                    break
        elif len(nl) == 2:
            ns = 14
        name_t = [text((20 + bx1) / 2, my + 7 + (17 * j - 10 if len(nl) == 2 else 0), t, ns) for j, t in enumerate(nl)]
        if nh and len(name_t) == 2:  # 二行目の名にも、リンクの色を付ける
            name_t[1] = name_t[1].replace("<text ", '<text class="uml-link__name" ', 1)
        out += wrap(nh, f"{n}のページへ", [box(20, ly, bx1 - 20, bh),
                                        *name_t]
                    + ([page_mark(bx1 - 20, ly + 4)] if nh else []))
        if sub:  # 読みと印は、線の上に書く（関連の名は §11.5.4、依存の印は §7.7.4）
            out += [text(bx1 + pad, my - 7 - (ss + 2) * (len(two) - 1 - j), t, ss, anchor="start", fill=MID) for j, t in enumerate(two)]
        ey = min(max(my, cls_top + 14), cls_bot - 14)
        edge = cx - cw / 2
        if k == "whole":
            # この概念は、左の全体の部分（集約）：白抜きのひし形は、全体の箱の側に置く（2026-12-23）
            out.append(f'<polyline points="{bx1 + 24},{my} {stub},{my} {edge},{ey}" fill="none" stroke="{HUE["part"]}" stroke-width="2"/>'
                       f'<path d="M{bx1},{my} L{bx1 + 12},{my - 8} L{bx1 + 24},{my} L{bx1 + 12},{my + 8} Z" fill="#ffffff" stroke="{HUE["part"]}" stroke-width="2"/>')
        elif k == "assoc" and not ind:
            out.append(line([(bx1, my), (stub, my), (edge, ey)], stroke=HUE["assoc"]))
        elif k in ("assoc", "distinct"):  # 実例からは関連を引けない（§11.5.4）ので、宣言した依存 «つながり» で書く
            out.append(line([(edge, ey), (stub, my), (bx1, my)], marker="open", dash="8 6", stroke=HUE[k]))
        ly += step

    # 右：二つの interface と、制約の注
    ry = 40
    elbow = max(890 + SH, cx + cw / 2 + 15)
    ix = max(930 + SH, elbow + 40)
    iw = W - 20 - ix
    icx = ix + iw // 2
    for ja, st in m["interfaces"]:
        if st:  # 満たしていない間は、「満たす」線（実現）を描かず、クラスに付く注釈に状態を書く（pjdhiro・2026-12-23）
            lab = f"{ja}：" + ("🚧 " if st == "工事中" else "") + st
            out += wrap(L["iface"].get(ja), f"「{ja}」の章へ", [note(ix, ry, iw, 44), text(icx, ry + 28, lab, fit_size(lab, 16, iw - 28), fill=MID)])
            out.append(line([(cx + cw / 2, cls_top + 44), (elbow + 14, cls_top + 44), (elbow + 14, ry + 22), (ix, ry + 22)], dash="3 4", stroke=MUTE))
            ry += 60
            continue
        out += wrap(L["iface"].get(ja), f"「{ja}」の章へ", [box(ix, ry, iw, 56), text(icx, ry + 22, "«interface»", 14, fill=MID), text(icx, ry + 45, ja, 19)], name=2)
        out.append(line([(cx + cw / 2, cls_top + 24), (elbow, cls_top + 24), (elbow, ry + 28), (ix, ry + 28)], marker="tri", dash="8 6", stroke=HUE["iface"]))
        ry += 80
    # 中央の箱が広いか、制約の文が右の注の箱（幅 360）に収まらないときは、注を図の下の段に置く
    wide = cx + cw / 2 + 30 > 820 + SH or any((len(c) + 2) * 17 + 32 > 360 for c in m["constraint"])
    if m["constraint"] and not wide:
        ny = ry + 10
        nh = 24 + 32 * len(m["constraint"])
        out.append(note(820 + SH, ny, 360, nh))
        for i, c in enumerate(m["constraint"]):
            out.append(text(836 + SH, ny + 34 + 32 * i, "{" + c + "}", 17, anchor="start"))
        out.append(line([(cx + cw / 2, cls_bot - 20), (820 + SH, ny + nh / 2)], dash="3 4", stroke=MUTE))
        bottom = ny + nh
    else:
        bottom = cls_bot

    # 下：下位の分け方（GeneralizationSet）
    y = max(cls_bot + (96 if ind and ind[1] else 70), ly + 50, bottom + 60)
    for g, (name, subs, strong) in enumerate(m["genset"]):
        ink = HUE["sub"][g % len(HUE["sub"])]  # 下位の組ごとに一色
        per = 4  # 一段に四つまで。多ければ折り返し、左の背骨でつなぐ
        rows = [subs[i:i + per] for i in range(0, len(subs), per)]
        bw = 240 if len(subs) <= 4 else 260
        gap = 30
        hub0 = y - 34
        if ind:
            # 網の層：実例は下位クラスを持てないので、読みの並びとして三角の無い点線でつなぐ
            out.append(f'<line x1="{cx}" y1="{hub0}" x2="{cx}" y2="{cls_bot}" stroke="{ink}" stroke-width="2" stroke-dasharray="6 5"/>')
            out.append(text(cx + 12, hub0 - 8, "網の層：" + name + "（読みの並びを注釈で添える。下位クラスではない）", 16, anchor="start", fill=ink))
        elif g == 0:
            out.append(line([(cx, hub0), (cx, cls_bot)], marker="tri", stroke=ink))
            out.append(text(cx + 12, hub0 - 8, "{incomplete, overlapping} " + name, 16, anchor="start", fill=ink))
        else:
            # 二つ目からの組は、真ん中を上がると一つ目の組の箱を貫く。図の右の端の背骨で上げ、
            # 上位の箱の右の辺に入れる（2026-12-22。前は「心理学」の箱を線が貫き、題が箱に重なった）。
            # 右の端 1192 と箱の辺の cls_bot - 20 は、注（制約）への点線が使うので、内側の 1176 を通し、入る高さもずらす
            rx, ey = W - 24, cls_bot - 52 - 26 * (g - 1)
            out.append(line([(cx, hub0), (rx, hub0), (rx, ey), (cx + cw / 2, ey)], marker="tri", stroke=ink))
            out.append(text(cx + 12, hub0 - 8, "{incomplete, overlapping} " + name, 16, anchor="start", fill=ink))
        spine = 12
        dash = ' stroke-dasharray="6 5"' if ind else ""  # 読みの並びは注釈なので、つなぎも破線
        for r, row in enumerate(rows):
            n = len(row)
            total = n * bw + (n - 1) * gap
            x0 = cx - total / 2
            hub = y - 34
            xs = [x0 + i * (bw + gap) + bw / 2 for i in range(n)]
            a = min(xs + [cx]) if r == 0 else spine
            if len(rows) > 1 and r == 0:
                a = spine
            out.append(f'<line x1="{a}" y1="{hub}" x2="{max(xs + [cx])}" y2="{hub}" stroke="{ink}" stroke-width="2"{dash}/>')
            if r > 0:
                out.append(f'<line x1="{spine}" y1="{hub0}" x2="{spine}" y2="{hub}" stroke="{ink}" stroke-width="2"{dash}/>')
            for i, sub in enumerate(row):
                bx = x0 + i * (bw + gap)
                out.append(f'<line x1="{bx + bw / 2}" y1="{hub}" x2="{bx + bw / 2}" y2="{y}" stroke="{ink}" stroke-width="2"{dash}/>')
                hi = sub == strong
                out += wrap(L["sub"].get(sub), f"「{sub}」の章へ",
                            [note(bx, y, bw, 56, stroke=MID) if ind else box(bx, y, bw, 56, fill="#eef0f7" if hi else "#ffffff", stroke=NAVY if hi else MID, sw=3 if hi else 2),
                             text(bx + bw / 2, y + 35, sub, fit_size(sub, 17, bw - 20), weight="700" if hi else None)])
            y += 100
        # 次の組があれば、この組の最後の段の箱の下に、次の組の題の一行ぶんを空ける
        y += 26 if g < len(m["genset"]) - 1 else (4 if m["instance"] else -20)  # 実例の見出しの一行ぶん
    if m["genset_none"]:
        # 並べる言い方が無いことと、そのわけを、クラスに付く注釈に書く（下位の組の代わり・2026-12-24）
        rows = wrap_text(f"言い方の組：該当無し（{m['genset_none']}）", 16, 820)
        nh, ny = 20 + 24 * len(rows), y - 20
        out.append(line([(cx, cls_bot), (cx, ny)], dash="3 4", stroke=MUTE))
        out.append(note(cx - 430, ny, 860, nh))
        out += [text(cx - 414, ny + 26 + 24 * i, t, 16, anchor="start", fill=MID) for i, t in enumerate(rows)]
        y = ny + nh + (46 if m["instance"] else 20)
    # 下：実例（InstanceSpecification）
    if m["instance"]:
        n = len(m["instance"])
        bw = 330
        gap = 40
        total = n * bw + (n - 1) * gap
        x0 = cx - total / 2
        y = max(y, cls_bot + 60)  # 実例の線は描かないので、間は字の一行ぶん
        # 実例の名は「名 : Class」に下線を引いて書く。«instanceOf» の印と線は描かない（判断 j2・2026-12-18。下線の記法で足りる）
        out.append(text(x0, y - 14, "実例", 16, anchor="start", fill=MID))
        maxh = 0
        for i, (name, slots, k) in enumerate(m["instance"]):
            bx = x0 + i * (bw + gap)
            # 枠と値の行は、箱（幅 330）に収まらなければ折り返す（2026-12-22。前は箱の右にはみ出した）
            slot_lines = [wrap_text(sl.replace("=", " = "), 17, bw - 36) for sl in slots]
            bh = 52 + 30 * len(slots) + 24 * sum(len(t) - 1 for t in slot_lines) + (22 if k else 0)
            maxh = max(maxh, bh)
            out.append(box(bx, y, bw, bh))
            label = f"{name} : {m['class']}"
            ls = fit_size(label, 19, bw - 24)
            if k:  # 記述の種類は、名の上に置く（§12.3.4）
                out.append(text(bx + bw / 2, y + 20, f"«{k}»", 14, fill=MID))
                y += 18
            out.append(text(bx + bw / 2, y + 32, label, ls))
            tw = min(len(label) * 17 * ls / 19, bw - 24)
            out.append(f'<line x1="{bx + bw / 2 - tw / 2:.0f}" y1="{y + 38}" x2="{bx + bw / 2 + tw / 2:.0f}" y2="{y + 38}" stroke="{INK}" stroke-width="1.5"/>')
            sy = y + 70
            for t in slot_lines:
                for ln in t:
                    out.append(text(bx + 18, sy, ln, 17, anchor="start"))
                    sy += 24
                sy += 6
            if k:
                y -= 18
        y += maxh + 30
    if m["constraint"] and wide:
        nh = 24 + 32 * len(m["constraint"])
        y += 10
        out.append(note(20, y, W - 40, nh))
        for i, c in enumerate(m["constraint"]):
            out.append(text(36, y + 34 + 32 * i, "{" + c + "}", 17, anchor="start"))
        out.append(line([(cx + cw / 2, cls_bot - 20), (W - 8, cls_bot - 20), (W - 8, y + nh / 2), (W - 20, y + nh / 2)], dash="3 4", stroke=MUTE))
        y += nh + 20
    H = int(max(y, bottom + 30, ly + 10))
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img">\n'
            '<!-- pd/scripts/uml_class_marks.py が、正本 md の UML の印から作る。手で直さない。 -->\n')
    return head + f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n' + "\n".join(out) + "\n</svg>\n"


def render(md, page=None):
    """印から図を描く。page（サイトの根からのパスかページの名）があれば、箱をリンクで包む"""
    return draw(parse(md), links(md, page) if page else None)


def build(md_path, svg_path, page=None):
    md = Path(md_path).read_text(encoding="utf-8")
    svg = render(md, page)
    p = Path(svg_path)
    if not p.exists() or p.read_text(encoding="utf-8") != svg:
        p.write_text(svg, encoding="utf-8")
    return svg


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
