"""やり方のページの章と表から、クラスの操作と、ほかのページへの線を読む（設計書 DESIGN-page-kinds.md §8.6・2026-12-17）。

形のある所は形から読み、手の印は形から読めない意味だけに使う。
- ページに置く印は一行：<!--UML:operations クラスの名-->。このページの章は、そのクラスの操作（Operation）の中身を書く。
  クラスの定義は、別の概念ページが <!--UML:class クラスの名--> で形にする。
- 行う人と、向ける相手（試し 6・2026-12-23。印のあるページだけに効く）：<!--UML:operations クラスの名 | 行う人-->。
  操作になる章の中に <!--UML:on 向ける相手--> を置く。行う人と相手が同じ章は <!--UML:on 相手 | 見る人と同じ--> のように
  二つ目の欄に書き、図ではクラスに付く注釈に書く。どちらの語も、ページの本文にある言葉を使う。
  図では、相手を操作の引数として、名の後ろの括弧に書く（2026-12-23）。
  番号の節の手順では、行う人だけを書く（on は置かない。箱の上に人の形を描く・2026-12-23）。
- 動き（試し 7・2026-12-23。印のあるページだけに効く）：章「## 手順」に <!--UML:flow 一巡の言い方-->、番号の節ごとに
  <!--UML:out 次へ渡すもの--> か <!--UML:out 次へ渡すもの | 脇に置くもの | その扱い--> を置く。クラスの箱の中に、
  操作を順に行う流れ（Activity）を描く。流れは操作の中身なので、別の図にしない。語は本文にあるものを使う。
  手順が四つ以上なら、二つごとに次の段へ折り返す（脇に置くものか、途中へ戻る線があるページは、今までどおり横一列・2026-12-28）。
  始めでなく途中の手順へも戻るページは、flow に二つの欄を足す：<!--UML:flow 1 へ戻る条件 | 途中へ戻る条件 | 戻る手順の番号-->（2026-12-24）。
- 章（## の見出し）のうち、目印の表を持つものが一つの操作。名は見出しの「 — 」の前。表の行（問い）が操作の中身。
  目印は、表を包む div の class「uml-ops」（例：<div class="tablefit ks-stack uml-ops">）。目印の無い表
  （段階ごとの読まれ方の表など）は読まない。決まりの列を持つのに目印の無い表は、誤りとして止める（2026-12-21）。
- 表は、表から描けるときに使う一つの形でしかない（pjdhiro・2026-12-21）。表を持つ章が無いページは、
  章「## 手順」（「三つの手順」のように「手順」で終わる章題も）の中の「### N　名 — …」の節を、順のある操作として読む。問いは、節の中の「確かめる問い」に
  続く箇条。節の中のリンクは、どの列かが無いので関連として読む。
- 章を操作として読む形（試し 9・2026-12-23）：問いの表が一つも無いページで、章に on の印を置くと、その章の一つずつが操作になる。
  重ねて使う見方が並ぶページに使う。便宜上、章の順に進むものとして番号を付ける。問いの数は描かない。名は見出しの「 — 」の前（頭の「pjdhiro は、」は除く）。
  関連として読むのは、章の案内のカード（reader-linkcard）の行き先。本文の途中のリンクは、語の出どころなども混ざるので読まない。
- 三つ目の欄「このページ」（試し 9）：<!--UML:operations クラスの名 | 行う人 | このページ-->。クラスを形にする概念ページが無く、
  このページ自身が形にする、と言う。
- 四つ目の欄「順なし」（試し 10・2026-12-23）：章を操作として読む形で、章の並びが行う順でないページに書く。番号を付けない。
- 行う人が二人（試し 12・2026-12-23）：行う人の欄に「、」で区切って書く。箱の上に人の形を並べ、それぞれから箱へ線を引く。
- 向ける先がいくつもある操作（試し 13・2026-12-23）：<!--UML:on 先 / 先 / 先--> と「 / 」で区切る。図では「, 」で並べた引数になる。
- 五つ目の欄「本文のリンク」（試し 13 の続き・2026-12-23）：章を操作として読む形で、章の案内だけでなく、本文の中のリンクも関連として読む。
  操作でない章のリンクは、クラスの名の行から結ぶ（操作がすでに結んでいるページは除く）。
  表の形のページにも書ける（表の章では、表の外のリンクも関連に足す・試し 17）。
  章の案内だけを読むページは「案内だけ」と書く。どちらかを必ず書く（黙って落とさないため・試し 14）。
- 小見出しの操作（試し 11・2026-12-23）：章を操作として読む形で、on を小見出し（###）の中に置くと、その小見出しが操作になる。
  章の見出しが操作の名でなく、中の小見出しが一つずつ操作を書いている章に使う。同じ章で、章と小見出しの両方には置けない。
- 枠（2026-12-26。印のあるページだけに効く）：番号の節を、大きな枠（入力・処理・出力など）の章に分けて書くページは、枠になる章に
  <!--UML:frame 枠の名--> を置く。枠の章の中の「### N　名 — …」を、章をまたいで順に読む。番号は枠をまたいで続ける。
  図では、操作の区画の中に、枠の名を見出しとして書く。枠のあるページでは、節の表の「やり方」の列は «use»、「概念」の列は «つながり» として読み、
  列の無いリンクは今までどおり関連として読む。
- 表の列と線の種類の対応は、ここで一度だけ決める（COLUMNS）。ページごとには書かない。
  やり方を書いたページ → «use»（その操作をするとき頼るやり方）
  考え方を書いたページ → 依存 «つながり»（操作からは関連を引けない・設計書 §8.6）

使い方：python3 -I pd/scripts/uml_practice_marks.py pd/knowledge/research/<page>/READER-<page>.md <出力の svg>
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uml_class_marks import LINES, Chapters, class_page, ems, page_mark, wrap  # noqa: E402  線の色・リンクの部品は、どの図も一か所から取る

MARK = re.compile(r"<!--UML:operations (.+?)-->")
ON = re.compile(r"<!--UML:on (.+?)-->")
FLOW = re.compile(r"<!--UML:flow (.+?)-->")
OUT = re.compile(r"<!--UML:out (.+?)-->")
FRAME = re.compile(r"<!--UML:frame (.+?)-->")
UML_OPS = re.compile(r'<div class="[^"]*\buml-ops\b[^"]*">(.*?)</div>', re.S)
COLUMNS = {"やり方を書いたページ": "use", "考え方を書いたページ": "assoc"}
# 同じ置き場のページ（名.html）も、ほかの置き場のページ（../reader/名.html）も、名で読む（2026-12-20）
LINK = re.compile(r"\]\((?:\.\./[a-z0-9-]+/)?([a-z0-9-]+)\.html")
# 「手順 N」の章は、ほかの置き場の下のページ（../cs/reader/名.html）も名で読む（2026-12-21）
DEEP = re.compile(r"\]\((?:\.\./(?:[a-z0-9-]+/)+)?([a-z0-9-]+)\.html")
# 小窓で呼ぶリンク（<a href="名.html#…" data-import=…>）も、手順の節の関連として読む（2026-12-21）
HREF = re.compile(r'<a href="(?:\.\./(?:[a-z0-9-]+/)+)?([a-z0-9-]+)\.html')
# 案内のカード（行き先のページと題）。章を操作として読む形の関連（2026-12-23）
CARD = re.compile(r'<a class="reader-linkcard[^"]*" href="(?:\.\./(?:[a-z0-9-]+/)+)?([a-z0-9-]+)\.html[^>]*>.*?__title">([^<]+)<', re.S)
# 「詳しく見るページ：「題」」の行も、章の案内として読む（試し 13）
SEE = re.compile(r'詳しく見るページ：「<a href="(?:\.\./(?:[a-z0-9-]+/)+)?([a-z0-9-]+)\.html[^>]*>([^<]+)<')
ROOT = Path(__file__).resolve().parents[2]
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"


def cells(line):
    return [re.sub(r"<a class=\"info-i\"[^>]*></a>", "", c).strip() for c in line.strip().strip("|").split(" | ")]


def parse(md):
    """戻り値 {"class": 名, "ops": [(名, 問いの数, {"use": set, "assoc": set})], "titles": {ページ: 題}}"""
    m = MARK.findall(md)
    if len(m) != 1:
        raise ValueError(f"<!--UML:operations …--> が {len(m)} 個（ページに一つ）")
    # 箱の題は、ページそのものを指すリンクの字を先に取り、章（#）を指すリンクの字は無いときだけ使う。
    # 小窓で呼ぶ <a href="名.html#…" data-import=…> の形も読む（2026-12-21）
    found = []
    for mm in re.finditer(r"\[([^\]]+?)\]\((?:\.\./(?:[a-z0-9-]+/)+)?([a-z0-9-]+)\.html(#?)", md):
        found.append((mm.start(), mm.group(3) == "#", mm.group(2), mm.group(1)))
    for mm in re.finditer(r'<a href="(?:\.\./(?:[a-z0-9-]+/)+)?([a-z0-9-]+)\.html(#?)[^"]*"[^>]*>([^<]+)</a>', md):
        found.append((mm.start(), mm.group(2) == "#", mm.group(1), mm.group(3)))
    owner, who, own, free, wide = ([x.strip() for x in m[0].split("|")] + ["", "", "", ""])[:5]
    if wide not in ("", "本文のリンク", "案内だけ"):
        raise ValueError(f"operations の印の五つ目の欄が「{wide}」（書けるのは「本文のリンク」か「案内だけ」）")
    told, wide = bool(wide), wide == "本文のリンク"
    if free not in ("", "順なし"):
        raise ValueError(f"operations の印の四つ目の欄が「{free}」（書けるのは「順なし」だけ）")
    if own not in ("", "このページ"):
        raise ValueError(f"operations の印の三つ目の欄が「{own}」（書けるのは「このページ」だけ）")
    by_head = not UML_OPS.search(md)  # 問いの表が一つも無いページ：on のある章を操作として読む（試し 9）
    titles = {}
    for _, sect, p, t in sorted(found, key=lambda x: (x[1], x[0])):
        titles.setdefault(p, t.split("：")[0])
    # 関連の箱がクラスの名と同じ字になって行き先が読めないときは、行き先のページの題を使う（2026-12-21）
    for p, t in list(titles.items()):
        if t.strip() == owner:
            page = ROOT / "pd" / "reader" / f"{p}.html"
            if page.exists():
                tt = re.search(r"<title>([^<|]+)", page.read_text(encoding="utf-8"))
                if tt:
                    titles[p] = tt.group(1).strip()
    ops, on, heads = [], {}, {}  # heads：操作の名 → 章の見出し
    whole = set()
    secs = []
    for sec in re.split(r"\n## ", md)[1:]:
        subs = re.split(r"\n### ", sec)
        if by_head and any(ON.search(s) for s in subs[1:]):  # on が小見出しの中にある章は、小見出しを操作として読む（試し 11）
            if ON.search(subs[0]):
                raise ValueError(f"章「{subs[0].split(chr(10), 1)[0]}」の頭と小見出しの両方に on の印がある（どちらか）")
            secs += subs[1:]
        else:
            secs.append(sec)
    for sec in secs:
        head = sec.split("\n", 1)[0]
        o = ON.findall(sec)
        # 読むのは、目印の class「uml-ops」を持つ div の中の表だけ（2026-12-21）
        marked = "\n".join(UML_OPS.findall(sec))
        lines = [ln for ln in marked.split("\n") if ln.startswith("| ")]
        rest = UML_OPS.sub("", sec)
        stray = [ln for ln in rest.split("\n") if ln.startswith("| ") and any(n in ln for n in COLUMNS)]
        if stray:
            raise ValueError(f"章「{head}」に、決まりの列を持つのに目印（div の class「uml-ops」）の無い表がある")
        if not lines:
            if o and not by_head:
                raise ValueError(f"章「{head}」に on の印があるのに、操作になる表が無い")
            if not o:
                if wide:
                    whole |= set(LINK.findall(sec)) | set(HREF.findall(sec))
                continue
        if len(o) > 1:
            raise ValueError(f"章「{head}」に on の印が {len(o)} 個（章に一つ）")
        if not lines:
            name = ("" if free else f"{len(ops) + 1}. ") + re.sub(r"^pjdhiro は、", "", head.split(" — ")[0].strip())
            guide = CARD.findall(sec) + SEE.findall(sec)
            ops.append((name, 0, {"use": set(), "assoc": {p for p, _ in guide} | (set(LINK.findall(sec)) | set(HREF.findall(sec)) if wide else set())}))
            heads[name] = head
            titles.update((p, re.split(r" — |：", t)[0].strip()) for p, t in guide)
            a, _, b = (x.strip() for x in o[0].partition("|"))
            on[name] = (a, b)
            continue
        cols = cells(lines[0])
        where = {kind: cols.index(name) for name, kind in COLUMNS.items() if name in cols}
        if len(where) != len(COLUMNS):
            raise ValueError(f"章「{head}」の表に、列 {'・'.join(n for n in COLUMNS if n not in cols)} が無い")
        rows = [cells(ln) for ln in lines[1:] if not re.fullmatch(r"\|[-| :]+\|?", ln.strip())]
        links = {kind: set() for kind in COLUMNS.values()}
        for r in rows:
            for kind, i in where.items():
                if i < len(r):
                    links[kind] |= set(LINK.findall(r[i]))
        if wide:  # 表の形でも、章の本文のリンクを関連として読む（試し 17）。頼るやり方のページは重ねない
            links["assoc"] |= (set(LINK.findall(sec)) | set(HREF.findall(sec))) - links["use"]
        # 章の番号（「1　」）は操作の名に入れない（2026-12-20）
        ops.append((re.sub(r"^\d+[　 ]+", "", head.split(" — ")[0].strip()), len(rows), links))
        heads[ops[-1][0]] = head
        if o:
            a, _, b = (x.strip() for x in o[0].partition("|"))
            on[ops[-1][0]] = (a, b)
    if ops and (bool(who) != bool(on) or (on and len(on) != len(ops))):
        raise ValueError("行う人を書くなら、操作になる表の章のすべてに on の印が要る（on だけも置けない）")
    if not ops:
        ops = steps(md, heads)  # 番号の節の手順：行う人だけを書ける（on のある章は、上で操作として読まれている）
    if not ops:
        raise ValueError("表を持つ章も、章「手順」の番号の節も無い")
    frames = framing(md, ops)
    by_head = by_head and bool(on)
    if free and not by_head:
        raise ValueError("「順なし」は、章を操作として読む形だけに書く")
    if wide and not (by_head or UML_OPS.search(md)):
        raise ValueError("「本文のリンク」は、章を操作として読む形か、表の形だけに書く")
    if by_head and not told:  # 図に出さないリンクを、黙って落とさない（試し 14）
        raise ValueError("章を操作として読む形は、五つ目の欄に、関連をどこから読むかを書く（「本文のリンク」か「案内だけ」）")
    if wide:  # 本文のリンクは語に付くので（「計画」など）、箱にはページの題を書く
        for p in whole | {p for _, _, ln in ops for p in ln["assoc"]}:
            page = ROOT / "pd" / "reader" / f"{p}.html"
            tt = page.exists() and re.search(r"<title>([^<|]+)", page.read_text(encoding="utf-8"))
            if tt:
                titles[p] = tt.group(1).split(" — ")[0].strip()
    whole -= {p for _, _, ln in ops for p in ln["assoc"] | ln["use"]}
    if len(actors(who)) > 2:
        raise ValueError(f"行う人が {len(actors(who))} 人（二人まで）")
    if len(actors(who)) > 1 and any(b for _, b in on.values()):
        raise ValueError("行う人が二人のページでは、on の二つ目の欄（見る人と同じ）を書けない")
    flow, back, outs = flow_marks(md, ops)
    return {"class": owner, "own": bool(own), "by_head": by_head, "free": bool(free), "wide": bool(wide), "whole": sorted(whole), "ops": ops, "titles": titles, "who": who, "on": on, "flow": flow, "back": back, "out": outs, "heads": heads, "frames": frames}


def places(md, page=None):
    """図の箱の行き先（2026-12-25）：{"ops": {操作の名: 章}, "pages": {ページの名: 道}, "class": クラスを形にするページ}"""
    m, c = parse(md), Chapters(md)
    pages = {}
    for href, p in re.findall(r"""(?:\]\(|<a [^>]*href=")((?:\.\./(?:[a-z0-9-]+/)*)?([a-z0-9-]+)\.html)""", md):
        pages.setdefault(p, href)
    return {"ops": {n: c.named(h)[1] for n, h in m["heads"].items()}, "pages": pages,
            "class": None if m["own"] else class_page(m["class"], page)}


def actors(who):
    """行う人の欄を、一人ずつに分ける"""
    return [x.strip() for x in who.split("、") if x.strip()]


def flow_marks(md, ops):
    """動きの印（flow・out）を読む。戻り値 (一巡の言い方, 途中へ戻る (条件, 番号) か None, {操作の名: (渡すもの, 脇に置くもの, その扱い)})。無ければ ("", None, {})"""
    f, total = FLOW.findall(md), len(OUT.findall(md))
    if not f and not total:
        return "", None, {}
    if len(f) != 1:
        raise ValueError(f"flow の印が {len(f)} 個（out を置くなら、章「手順」に一つ）")
    sec = next((s for s in re.split(r"\n## ", md)[1:] if s.split("\n", 1)[0].strip().endswith("手順")), "")
    if not FLOW.search(sec):
        raise ValueError("flow の印は、章「手順」の中に置く")
    outs = {}
    for sub in re.split(r"\n### ", sec)[1:]:
        h = re.match(r"(\d+)[　 ]+(.+)", sub.split("\n", 1)[0])
        o = OUT.findall(sub)
        if not h:
            continue
        if len(o) != 1:
            raise ValueError(f"手順「{h.group(2)}」に out の印が {len(o)} 個（節に一つ）")
        c = [x.strip() for x in o[0].split("|")]
        if len(c) not in (1, 3):
            raise ValueError(f"手順「{h.group(2)}」の out の印の欄が {len(c)}（渡すもの、または 渡すもの | 脇に置くもの | その扱い）")
        outs[f"{h.group(1)}. " + h.group(2).split(" — ")[0].strip()] = tuple(c + ["", ""])[:3]
    if list(outs) != [n for n, _, _ in ops] or total != len(outs):
        raise ValueError("out の印が、番号の節の操作と一つずつ合わない")
    c = [x.strip() for x in f[0].split("|")]
    if len(c) not in (1, 3) or not all(c):
        raise ValueError(f"flow の印の欄が {len(c)}（一巡の言い方、または 1 へ戻る条件 | 途中へ戻る条件 | 戻る手順の番号）")
    if len(c) == 3 and not (c[2].isdecimal() and 2 <= int(c[2]) <= len(ops)):
        raise ValueError(f"flow の印の戻る手順の番号が「{c[2]}」（2 から {len(ops)} まで）")
    return c[0], (c[1], int(c[2])) if len(c) == 3 else None, outs


def framing(md, ops):
    """枠の印（frame）を読む。戻り値 {枠の始めの操作の名: 枠の名}。無ければ {}"""
    out = {}
    for sec in re.split(r"\n## ", md)[1:]:
        f = FRAME.findall(sec)
        if not f:
            continue
        nums = re.findall(r"\n### (\d+)[　 ]", sec)
        if len(f) != 1 or not nums:
            raise ValueError(f"章「{sec.split(chr(10), 1)[0]}」の frame の印が {len(f)} 個・番号の節が {len(nums)} 個（印は章に一つ、節は一つから）")
        first = next((n for n, _, _ in ops if n.startswith(nums[0] + ". ")), None)
        if first is None:
            raise ValueError("frame の印は、番号の節を操作として読むページだけに置く")
        out[first] = f[0].strip()
    return out


def steps(md, heads):
    """表の無いやり方のページ：章「## 手順」の中の「### N　名 — …」を、順のある操作として読む（2026-12-21）"""
    ops = []
    secs = re.split(r"\n## ", md)[1:]
    framed = [s for s in secs if FRAME.search(s)]
    sec = next((s for s in secs if s.split("\n", 1)[0].strip().endswith("手順")), None)
    if not framed and sec is None:
        return ops
    for sub in [x for s in framed or [sec] for x in re.split(r"\n### ", s)[1:]]:
        head = sub.split("\n", 1)[0]
        h = re.match(r"(\d+)[　 ]+(.+)", head)
        if not h:
            continue
        k, seen = 0, False
        for ln in sub.split("\n"):
            if "確かめる問い" in ln:
                seen, k = True, 0
                continue
            if seen:
                if ln.startswith("- "):
                    k += 1
                elif ln.strip() and k:
                    break
        links = {"use": set(), "assoc": set(DEEP.findall(sub)) | set(HREF.findall(sub))}
        if framed:
            if int(h.group(1)) != len(ops) + 1:
                raise ValueError(f"枠の中の番号が続いていない：「{head}」（次は {len(ops) + 1}）")
            table = [cells(ln) for ln in sub.split("\n") if ln.startswith("| ")]
            if table and "やり方" in table[0]:
                i = table[0].index("やり方")
                links["use"] = {p for r in table[1:] if i < len(r) for p in DEEP.findall(r[i])}
                links["assoc"] = {p for r in table[1:] for j, c in enumerate(r) if j != i for p in DEEP.findall(c)} - links["use"]
        ops.append((f"{h.group(1)}. " + h.group(2).split(" — ")[0].strip(), k, links))
        heads[ops[-1][0]] = head
    return ops


def _em(s):
    """字の幅の見積もり（全角を 1、半角を 0.6 字）"""
    return ems(s)


def _two_lines(t, fs, room):
    """t を二行に折る。一行目は room に収まる所までの、読点・中黒・ダッシュの後で切り、無ければ字の境で切る。
    二行目の頭に句読点を置かない"""
    fit = max((i for i in range(1, len(t) + 1) if _em(t[:i]) * fs <= room), default=1)
    cut = next((i + 1 for i in range(fit - 1, max(0, fit - 12), -1) if t[i] in "、・—） "), None) if fit < len(t) else fit
    if not cut:
        cut = fit
        while 1 < cut < len(t) and t[cut] in "、。・）」":
            cut -= 1
    return [t[:cut].rstrip(), t[cut:].strip()]


def box_words(o, t, x, w, cy, fs, **k):
    """箱の幅 w に収まるように、字を小さくするか折って、o に足す"""
    room = w - 16
    while fs > 15 and _em(t) * fs > room and _em(t) * 15 <= room:
        fs -= 1  # 少し小さくすれば一行に収まるなら、折らない
    ls = [t] if _em(t) * fs <= room else _two_lines(t, fs, room)
    while fs > 11 and max(_em(s) for s in ls) * fs > room:
        fs -= 1
        ls = [t] if _em(t) * fs <= room else _two_lines(t, fs, room)
    while _em(ls[-1]) * fs > w:  # いちばん小さくしても、二行では箱からはみ出す長い名は、行を足して折る
        ls[-1:] = _two_lines(ls[-1], fs, room)
    at = "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items())
    for j, s in enumerate(ls):
        o.append(f'<text x="{x + w / 2:.1f}" y="{cy + fs * 0.36 + (j - (len(ls) - 1) / 2) * fs * 1.3:.1f}" font-size="{fs}" text-anchor="middle"{at}>{html.escape(s)}</text>')


def draw_flow(m, L):
    """クラスの箱の中に、操作を順に行う流れ（Activity）を描く（試し 7）。角の丸い箱が操作、角のある箱が渡すもの・脇に置くもの。
    矢はどれも実線（UML 2.5.1 §15.2.4）。一巡は、終わりの前の分岐から、始めの前の合流へ戻す（ひし形・§15.3.4）。
    途中の手順へも戻るときは、その手順の前にも合流を置き、同じ分岐の下から箱の下を通して戻す"""
    e, navy, teal, red = html.escape, "#2e3a6e", "#0f766e", "#c2410c"
    n = len(m["ops"])
    W, y, ah, oh, gap, end = 1500, 236, 92, 64, 26, 108
    back = m["back"]
    unit = (W - 60 - end - 155 - (2 * n + 1) * gap - (34 + gap if back else 0)) / (n * 1.65)
    aw, ow = unit, unit * 0.65
    side = any(m["out"][k][1] for k, _, _ in m["ops"])
    H = 480 if side else 380 if back else 350
    title = f'<text x="{W / 2}" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(m["class"])}</text>'
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img">', '<rect width="100%" height="100%" fill="#ffffff"/>',
         f'<rect x="20" y="16" width="{W - 40}" height="{H - 32}" fill="#ffffff" stroke="#334155" stroke-width="2"/>',
         *(wrap(L["class"], f"「{m['class']}」のページへ",
                [f'<rect class="uml-link__hit" x="26" y="19" width="{W - 52}" height="46" rx="4" fill="#ffffff" fill-opacity="0"/>', title, page_mark(W - 44, 22)]) if L["class"] else [title]),
         f'<line x1="20" y1="68" x2="{W - 20}" y2="68" stroke="#334155" stroke-width="2"/>']

    words = lambda *a, **k: box_words(o, *a, **k)

    def arrow(x1, x2):
        o.append(f'<path d="M{x1:.1f},{y} H{x2 - 2:.1f} M{x2 - 11:.1f},{y - 6} L{x2 - 2:.1f},{y} L{x2 - 11:.1f},{y + 6}" fill="none" stroke="#334155" stroke-width="2"/>')
    x = 30 + end
    o.append(f'<circle cx="{x - 70}" cy="{y}" r="13" fill="#0f172a"/>')
    x -= 9
    dia = lambda c: f'<path d="M{c - 17:.1f},{y} L{c:.1f},{y - 17} L{c + 17:.1f},{y} L{c:.1f},{y + 17} Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>'
    arrow(x - 48, x - 14)
    first = x + 3  # 合流：始まりか、一巡して戻ったものの、どちらかが来れば進む
    o.append(dia(first))
    x += 20
    for i, (name, k, _) in enumerate(m["ops"], 1):
        out, aside, how = m["out"][name]
        if back and i == back[1]:
            arrow(x, x + gap)
            again = x + gap + 17  # 合流：前の手順から来たものか、途中へ戻ったものの、どちらかが来れば進む
            o.append(dia(again))
            x += gap + 34
        arrow(x, x + gap)
        x += gap
        at = len(o)
        o.append(f'<rect x="{x:.1f}" y="{y - ah / 2}" width="{aw:.1f}" height="{ah}" rx="22" fill="#f8fafc" stroke="{navy}" stroke-width="2.2"/>')
        words(name + "()", x, aw, y - 12 if k else y, 21, fill="#0f172a", font_weight="bold")
        last = len(o)
        if k:  # 確かめる問いの無い動きには、数を出さない
            words(f"問い {k}", x, aw, y + 24, 16, fill="#64748b")
        o[at:] = wrap(L["ops"].get(name), f"「{name}」の章へ", o[at:], name=range(1, last - at))
        if aside:
            ax, by = x + aw / 2, y + ah / 2
            o.append(f'<path d="M{ax:.1f},{by} V{by + 46} M{ax - 6:.1f},{by + 36} L{ax:.1f},{by + 46} L{ax + 6:.1f},{by + 36}" fill="none" stroke="#334155" stroke-width="2"/>'
                     f'<rect x="{x - 10:.1f}" y="{by + 48}" width="{aw + 20:.1f}" height="72" fill="#f0fdfa" stroke="{teal}" stroke-width="1.8"/>')
            words(aside, x - 10, aw + 20, by + 70, 18, fill="#0f172a")
            words(how, x - 10, aw + 20, by + 99, 16, fill="#64748b")
        x += aw
        arrow(x, x + gap)
        x += gap
        o.append(f'<rect x="{x:.1f}" y="{y - oh / 2}" width="{ow:.1f}" height="{oh}" fill="#f0fdfa" stroke="{teal}" stroke-width="1.8"/>')
        words(out, x, ow, y, 18, fill="#0f172a")
        x += ow
    arrow(x, x + gap)
    fork = x + gap + 17  # 分岐：一巡するか、終わるか
    o.append(dia(fork) + f'<text x="{fork + 19:.1f}" y="{y - 12}" font-size="16" fill="#334155">[else]</text>')
    arrow(fork + 17, fork + 70)
    cx = fork + 85
    o.append(f'<circle cx="{cx:.1f}" cy="{y}" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="{cx:.1f}" cy="{y}" r="9" fill="#0f172a"/>')
    lx, up = fork, 122
    o.append(f'<path d="M{lx:.1f},{y - 17} V{up} H{first:.1f} V{y - 19} M{first - 6:.1f},{y - 30} L{first:.1f},{y - 19} L{first + 6:.1f},{y - 30}" fill="none" stroke="{red}" stroke-width="2"/>'
             f'<text x="{(lx + first) / 2:.1f}" y="{up - 12}" font-size="18" text-anchor="middle" fill="{red}">[{e(m["flow"])}]</text>')
    if back:
        low = H - 44
        o.append(f'<path d="M{lx:.1f},{y + 17} V{low} H{again:.1f} V{y + 19} M{again - 6:.1f},{y + 30} L{again:.1f},{y + 19} L{again + 6:.1f},{y + 30}" fill="none" stroke="{LINES[0]}" stroke-width="2"/>'
                 f'<text x="{(lx + again) / 2:.1f}" y="{low - 12}" font-size="18" text-anchor="middle" fill="{LINES[0]}">[{e(back[0])}]</text>')
    if m["who"]:  # 行う人を箱の上に置き、その分だけ図を下げる（2026-12-23）
        up = 130
        o[0] = o[0].replace(f'viewBox="0 0 {W} {H}"', f'viewBox="0 0 {W} {H + up}"')
        o[2:] = [f'<g transform="translate(0 {up})">'] + o[2:] + ["</g>"] + people(m, 20, W - 40, 16 + up)
    o.append("</svg>")
    # 空の行を入れない。ページの中に置いた図が、空の行の所で切れて文字だけになる（試し 12）
    return "\n".join(x for x in o if x) + "\n"

ROW = 2  # 折り返す図の、一段に並べる手順の数


def draw_flow_rows(m, L):
    """動きを、手順二つごとに次の段へ折り返して描く（2026-12-28）。横に並べるほど、同じ幅に収めた字が小さくなるため。
    部品と意味は draw_flow と同じ（アクティビティ図の並べる向きは、UML では決まっていない）。一巡の線は、箱の下と左を回して始めの合流へ戻す"""
    e, navy, teal, red, ink = html.escape, "#2e3a6e", "#0f766e", "#c2410c", "#334155"
    W, y0, pitch, ah, oh, gap, left = 900, 200, 182, 118, 64, 22, 84
    ops, last = m["ops"], (len(m["ops"]) - 1) // ROW
    aw = (W - 40 - 130 - left - 17 - 2 * ROW * gap) / (ROW * 1.55)
    ow, ylast = aw * 0.55, y0 + last * pitch
    low = ylast + 104
    H, up = low + 42, 130 if m["who"] else 0
    title = f'<text x="{W / 2}" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(m["class"])}</text>'
    o = [f'<rect x="20" y="16" width="{W - 40}" height="{H - 32}" fill="#ffffff" stroke="{ink}" stroke-width="2"/>',
         *(wrap(L["class"], f"「{m['class']}」のページへ",
                [f'<rect class="uml-link__hit" x="26" y="19" width="{W - 52}" height="46" rx="4" fill="#ffffff" fill-opacity="0"/>', title, page_mark(W - 44, 22)]) if L["class"] else [title]),
         f'<line x1="20" y1="68" x2="{W - 20}" y2="68" stroke="{ink}" stroke-width="2"/>']
    dia = lambda c, y: f'<path d="M{c - 17:.1f},{y} L{c:.1f},{y - 17} L{c + 17:.1f},{y} L{c:.1f},{y + 17} Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>'

    def arrow(path, x, y, color=ink):
        """path の線を引き、(x, y) に右向きの矢じりを付ける"""
        o.append(f'<path d="{path} H{x - 2:.1f} M{x - 11:.1f},{y - 6} L{x - 2:.1f},{y} L{x - 11:.1f},{y + 6}" fill="none" stroke="{color}" stroke-width="2"/>')
    o.append(f'<circle cx="{left}" cy="{y0 - 78}" r="13" fill="#0f172a"/>'
             f'<path d="M{left},{y0 - 65} V{y0 - 19} M{left - 6},{y0 - 28} L{left},{y0 - 19} L{left + 6},{y0 - 28}" fill="none" stroke="{ink}" stroke-width="2"/>' + dia(left, y0))
    x = left + 17
    for i, (name, k, _) in enumerate(ops):
        y = y0 + i // ROW * pitch
        start = f"M{x:.1f},{y}"
        if i and i % ROW == 0:  # 前の段の右端から、段のあいだを通って、次の段の左端へ
            start, x = f"M{x:.1f},{y - pitch} H{x + gap:.1f} V{y - pitch / 2} H{left} V{y}", left + 17
        arrow(start, x + gap, y)
        x += gap
        at = len(o)
        o.append(f'<rect x="{x:.1f}" y="{y - ah / 2}" width="{aw:.1f}" height="{ah}" rx="22" fill="#f8fafc" stroke="{navy}" stroke-width="2.2"/>')
        fs = 17  # 手順の名は、字を小さくせずに行を足す。三行に収まらない長い名だけ、小さくする
        while len(ls := fold(name + "()", fs, aw - 12)) > 3 and fs > 12:
            fs -= 1
        o += [f'<text x="{x + aw / 2:.1f}" y="{y - (13 if k else 0) + fs * 0.36 + (j - (len(ls) - 1) / 2) * fs * 1.3:.1f}" font-size="{fs}" text-anchor="middle" fill="#0f172a" font-weight="bold">{e(s)}</text>'
              for j, s in enumerate(ls)]
        end = len(o)
        if k:
            box_words(o, f"問い {k}", x, aw, y + 42, 16, fill="#64748b")
        o[at:] = wrap(L["ops"].get(name), f"「{name}」の章へ", o[at:], name=range(1, end - at))
        x += aw
        arrow(f"M{x:.1f},{y}", x + gap, y)
        x += gap
        o.append(f'<rect x="{x:.1f}" y="{y - oh / 2}" width="{ow:.1f}" height="{oh}" fill="#f0fdfa" stroke="{teal}" stroke-width="1.8"/>')
        box_words(o, m["out"][name][0], x, ow, y, 18, fill="#0f172a")
        x += ow
    y = ylast
    arrow(f"M{x:.1f},{y}", x + gap, y)
    fork = x + gap + 17  # 分岐：一巡するか、終わるか
    o.append(dia(fork, y) + f'<text x="{fork + 15:.1f}" y="{y - 14}" font-size="16" fill="{ink}">[else]</text>')
    arrow(f"M{fork + 17:.1f},{y}", fork + 56, y)
    o.append(f'<circle cx="{fork + 71:.1f}" cy="{y}" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="{fork + 71:.1f}" cy="{y}" r="9" fill="#0f172a"/>')
    arrow(f"M{fork:.1f},{y + 17} V{low} H44 V{y0}", left - 17, y0, red)
    o.append(f'<text x="{(fork + 44) / 2:.1f}" y="{low - 12}" font-size="18" text-anchor="middle" fill="{red}">[{e(m["flow"])}]</text>')
    if up:
        o = [f'<g transform="translate(0 {up})">'] + o + ["</g>"] + people(m, 20, W - 40, 16 + up)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + up}" font-family="{FONT}" role="img">', '<rect width="100%" height="100%" fill="#ffffff"/>'] + o + ["</svg>"]
    return "\n".join(x for x in o if x) + "\n"


def paint(pages, ink):
    """行き先のページに色を当てる。左右の両方にあるページは同じ色のまま、ほかは続きの色を、上下の箱と重ならないように取る"""
    k = len(ink)
    for j, p in enumerate(pages):
        if p in ink:
            continue
        near = {ink.get(q) for q in pages[max(0, j - 1):j + 2]}
        while LINES[k % len(LINES)] in near:
            k += 1
        ink[p], k = LINES[k % len(LINES)], k + 1


def people(m, cx, cw, cy):
    """行う人（箱の上の人の形）。二人なら左右に並べる（試し 12）"""
    e, c, mid, names, o = html.escape, "#0f766e", cx + cw / 2, actors(m["who"]), []
    for i, name in enumerate(names):
        ax = mid + (i - (len(names) - 1) / 2) * 200
        o += [f'<g fill="none" stroke="{c}" stroke-width="2.2"><circle cx="{ax}" cy="24" r="11"/>'
              f'<path d="M{ax},35 V64 M{ax - 20},46 H{ax + 20} M{ax},64 L{ax - 15},86 M{ax},64 L{ax + 15},86"/></g>',
              f'<text x="{ax}" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(name)}</text>',
              f'<path d="M{ax},120 V{cy - 2} M{ax - 6},{cy - 13} L{ax},{cy - 2} L{ax + 6},{cy - 13}" fill="none" stroke="{c}" stroke-width="1.6"/>',
              f'<text x="{ax + 14}" y="{(120 + cy) / 2 + 6}" font-size="15" fill="{c}">行う</text>']
    return o


def fold(s, fs, room):
    """s を room に収まる行に折る（読点・中黒・閉じ括弧・空白の後を選ぶ）"""
    out = []
    while _em(s) * fs > room:
        a, b = _two_lines(s, fs, room)
        if not b:
            break
        out.append(a)
        s = b
    return out + [s]


def draw(m, L=None):
    """中にクラスと操作、左に考え方のページ、右に頼るやり方のページを並べる。
    操作からは関連を引けない（UML 2.5.1 §11.5.4）ので、依存（破線の矢・§7.7.4）で書く。向ける相手は、操作の引数（§9.6.4）にする（2026-12-23）"""
    L = L or {"ops": {}, "pages": {}, "class": None}
    if m["flow"]:
        rows = len(m["ops"]) > ROW + 1 and not m["back"] and not any(a for _, a, _ in m["out"].values())
        return draw_flow_rows(m, L) if rows else draw_flow(m, L)
    e = html.escape
    def order(kind):
        pages = {p for _, _, ln in m["ops"] for p in ln[kind]}
        return sorted(pages, key=lambda p: (-sum(p in ln[kind] for _, _, ln in m["ops"]), p))
    up, ap = order("use"), order("assoc")
    idx = {p: [i for i, (_, _, ln) in enumerate(m["ops"]) if p in ln["assoc"]] for p in ap + m["whole"]}
    ap += m["whole"]  # 操作でない章が指すページ（クラスの箱から結ぶ）
    if m["frames"]:  # 枠のあるページは、左右とも段の順に並べる
        at = lambda kind: lambda p: (sum(x := [i for i, (_, _, ln) in enumerate(m["ops"]) if p in ln[kind]]) / len(x) if any(p in ln[kind] for _, _, ln in m["ops"]) else -1, p)
        ap.sort(key=at("assoc"))
        up.sort(key=at("use"))
    if m["by_head"]:
        ap.sort(key=lambda p: (sum(idx[p]) / len(idx[p]) if idx[p] else -1, p))  # 線が交わりにくいように、操作の順に並べる
    W, top, ph, gap = 1500, 190 if m["who"] else 80, 46, 8  # 箱の高さは、拡大の中で 44px になる大きさ
    lw, tag = 330, 112  # 左の箱の右の端と、«つながり» を書く横の線の長さ
    cx = 600 if ap else 330
    cw = (360 if up else 640) if ap else (640 if up else 840)
    room = cw - 32
    rows, oh = {}, {}
    for n, k, _ in m["ops"]:
        to = ", ".join(m["on"][n][0].split(" / ")) if n in m["on"] else ""
        s, fs = f"{n}({to})", 18
        while fs > 15 and _em(s) * fs + 70 * bool(k) > room:
            fs -= 1
        ls = fold(s, fs, room)
        if k:
            if len(ls) > 1 or _em(ls[-1]) * fs + 70 > room:
                ls.append("")
        rows[n] = (ls, fs, k)
        oh[n] = 24 + 23 * len(ls)
    frames, fh = m["frames"], 40  # 枠の見出しの高さ
    same = [f"{m['on'][n][0]}：{m['on'][n][1]}" for n, _, _ in m["ops"] if n in m["on"] and m["on"][n][1]]
    bh = 62 + sum(oh.values()) + fh * len(frames)
    H = max(max(len(up), len(ap)) * (ph + gap) + top + 40, top + bh + 40 + 70 * len(same))
    cy = top + max(0, (H - top - 40 - bh - 70 * len(same)) / 2)
    by_op = len(m["ops"]) <= len(set(ap) | set(up))
    ink = {}
    for part in ([[n for n, _, _ in m["ops"]]] if by_op else [ap, up]):
        paint(part, ink)

    def hue(op, to):
        """操作 op から行き先 to への線の色"""
        return ink[op if by_op else to]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" font-family="{FONT}" role="img">', '<rect width="100%" height="100%" fill="#ffffff"/>',
         f'<text x="30" y="{top - 16}" font-size="17" fill="#64748b">{"本文が指す" if m["wide"] else "各章が案内する" if m["by_head"] else "概念の" if m["frames"] else "考え方を書いた"}ページ {len(ap)} 枚</text>' if ap else "",
         f'<text x="1470" y="{top - 16}" font-size="17" text-anchor="end" fill="#64748b">{"やり方の" if m["frames"] else "やり方を書いた"}ページ {len(up)} 枚</text>' if up else ""]

    def col(pages, x, w):
        pos = {}
        for j, p in enumerate(pages):
            y = top + j * (ph + gap)
            pos[p] = y + ph / 2
            at = len(o)
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{ph}" fill="#f8fafc" stroke="{"#2e3a6e" if by_op else ink[p]}" stroke-width="{1.3 if by_op else 1.6}"/>')
            t, rm, fs = m["titles"].get(p, p), w - 40, 15  # 題は切らない。一行に収まらなければ二行に折る（2026-12-22）
            ls = [t]
            if _em(t) * fs > rm:
                fs = 13
                ls = [s for s in _two_lines(t, fs, rm) if s]
                while fs > 10 and max(_em(s) for s in ls) * fs > rm:
                    fs -= 1
                    ls = [s for s in _two_lines(t, fs, rm) if s]
            for i, s in enumerate(ls):
                o.append(f'<text x="{x + 10}" y="{y + (29 if len(ls) == 1 else 20 + 16 * i)}" font-size="{fs}" fill="#0f172a">{e(s)}</text>')
            o.append(page_mark(x + w - 20, y + 4))
            o[at:] = wrap(L["pages"].get(p), f"「{t}」のページへ", o[at:], name=range(1, len(o) - at - 1))
        return pos
    lp, rp = col(ap, 30, lw - 30), col(up, 1170, 300)
    oy, acc = {}, cy + 56
    for n, _, _ in m["ops"]:
        acc += fh if n in frames else 0
        oy[n] = acc + 21
        acc += oh[n]
    # 同じ印の依存で行き先が同じものは、点で一つにまとめ、矢じりと印を一度だけ書く（§7.7.4 の、たくさんの元を持つ依存）
    for kind, pos, word in (("assoc", lp, "«つながり»"), ("use", rp, "«use»")):
        for p, y in pos.items():
            src = [n for n, _, ln in m["ops"] if p in ln[kind]]
            if not src:
                continue
            left = kind == "assoc"
            end, jx, d = (lw, lw + tag, -1) if left else (1170, 1170 - 74, 1)
            c = hue(src[0], p) if len(src) == 1 or not by_op else "#475569"
            for n in src:
                x1 = cx if left else cx + cw
                bend = min(110, abs(jx - x1) * .6)
                o.append(f'<path d="M{x1},{oy[n]} C{x1 + d * bend:.0f},{oy[n]} {jx - d * bend:.0f},{y} {jx},{y}" fill="none" stroke="{hue(n, p)}" stroke-width="1.5" stroke-dasharray="6 4"/>')
            o.append(f'<path d="M{jx},{y} H{end}" fill="none" stroke="{c}" stroke-width="1.5" stroke-dasharray="6 4"/>'
                     f'<path d="M{end - d * 12},{y - 5} L{end},{y} L{end - d * 12},{y + 5}" fill="none" stroke="{c}" stroke-width="1.5"/>'
                     + (f'<circle cx="{jx}" cy="{y}" r="3.5" fill="{c}"/>' if len(src) > 1 else "")
                     + f'<text x="{(end + jx) / 2 - d * 4}" y="{y - 5}" font-size="13" text-anchor="middle" fill="#334155">{word}</text>')
    for p in m["whole"]:  # クラスからページへは、関連（実線）を引ける
        o.append(f'<path d="M{cx},{cy + 28} C{cx - 110},{cy + 28} {lw + tag + 60},{lp[p]} {lw + tag},{lp[p]} H{lw}" fill="none" stroke="{"#64748b" if by_op else ink[p]}" stroke-width="1.4"/>')
    o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{bh}" fill="#ffffff" stroke="#334155" stroke-width="2"/>')
    fs = next((f for f in range(22, 13, -1) if _em(m["class"]) * f <= room), 14)
    top_box = [f'<rect class="uml-link__hit" x="{cx + 4}" y="{cy + 3}" width="{cw - 8}" height="46" rx="4" fill="#ffffff" fill-opacity="0"/>',
               f'<text x="{cx + cw / 2}" y="{cy + 36}" font-size="{fs}" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(m["class"])}</text>']
    o += wrap(L["class"], f"「{m['class']}」のページへ", top_box + [page_mark(cx + cw - 22, cy + 5)]) if L["class"] else top_box[1:]
    o.append(f'<line x1="{cx}" y1="{cy + 52}" x2="{cx + cw}" y2="{cy + 52}" stroke="#334155" stroke-width="2"/>')
    for n, k, ln in m["ops"]:
        ls, fs, _ = rows[n]
        if n in frames:
            y = oy[n] - 21 - fh
            o.append(f'<rect x="{cx + 1}" y="{y + 4}" width="{cw - 2}" height="{fh - 8}" fill="#eef2f7"/>'
                     f'<text x="{cx + 16}" y="{y + 26}" font-size="17" font-weight="bold" fill="#2e3a6e">{e(frames[n])}</text>')
        for x, out in ((cx, ln["assoc"]), (cx + cw - 6, ln["use"])):
            if by_op and out:  # 線の出どころに、操作の色の印を置く
                o.append(f'<rect x="{x}" y="{oy[n] - 11}" width="6" height="22" fill="{ink[n]}"/>')
        at = len(o)
        if L["ops"].get(n):
            o.append(f'<rect class="uml-link__hit" x="{cx + 7}" y="{oy[n] - 21}" width="{cw - 14}" height="{oh[n] - 1}" rx="4" fill="#ffffff" fill-opacity="0"/>')
        for j, line in enumerate(ls):
            tail = f'<tspan fill="#64748b" font-size="15"{" dx=" + chr(34) + "12" + chr(34) if line else ""}>問い {k}</tspan>' if k and j == len(ls) - 1 else ""
            o.append(f'<text x="{cx + 16 + (18 if j else 0)}" y="{oy[n] + 6 + 23 * j}" font-size="{fs}" fill="#0f172a">{e(line)}{tail}</text>')
        o[at:] = wrap(L["ops"].get(n), f"「{n}」の章へ", o[at:], name=range(1, len(o) - at))
    if m["who"]:
        o += people(m, cx, cw, cy)
    for i, s in enumerate(same):  # 行う人と相手が同じことは、クラスに付く注釈で言う（§7.2.4）
        nw, y = min(cw, _em(s) * 16 + 44), cy + bh + 26 + 70 * i
        x = cx + (cw - nw) / 2
        o.append(f'<path d="M{cx + cw / 2},{cy + bh} V{y}" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>'
                 f'<path d="M{x},{y} H{x + nw - 12} L{x + nw},{y + 12} V{y + 42} H{x} Z M{x + nw - 12},{y} V{y + 12} H{x + nw}" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>'
                 f'<text x="{x + nw / 2 - 4}" y="{y + 27}" font-size="16" text-anchor="middle" fill="#0f172a">{e(s)}</text>')
    o.append("</svg>")
    # 空の行を入れない。ページの中に置いた図が、空の行の所で切れて文字だけになる（試し 12）
    return "\n".join(x for x in o if x) + "\n"


if __name__ == "__main__":
    svg = draw(parse(Path(sys.argv[1]).read_text(encoding="utf-8")))
    Path(sys.argv[2]).write_text(svg, encoding="utf-8")
