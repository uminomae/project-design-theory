"""やり方のページの章と表から、クラスの操作と、ほかのページへの線を読む（設計書 DESIGN-page-kinds.md §8.6・2026-12-17）。

形のある所は形から読み、手の印は形から読めない意味だけに使う。
- ページに置く印は一行：<!--UML:operations クラスの名-->。このページの章は、そのクラスの操作（Operation）の中身を書く。
  クラスの定義は、別の概念ページが <!--UML:class クラスの名--> で形にする。
- 行う人と、向ける相手（試し 6・2026-12-23。印のあるページだけに効く）：<!--UML:operations クラスの名 | 行う人-->。
  操作になる章の中に <!--UML:on 向ける相手--> を置く。行う人と相手が同じ章は <!--UML:on 相手 | 見る人と同じ--> のように
  二つ目の欄に書き、図では行う人へ破線で結ぶ。どちらの語も、ページの本文にある言葉を使う。
  頼るやり方のページがある図は、右がふさがるので、相手を操作の名の下の行に書く。
  番号の節の手順では、行う人だけを書く（on は置かない。箱の上に人の形を描く・2026-12-23）。
- 動き（試し 7・2026-12-23。印のあるページだけに効く）：章「## 手順」に <!--UML:flow 一巡の言い方-->、番号の節ごとに
  <!--UML:out 次へ渡すもの--> か <!--UML:out 次へ渡すもの | 脇に置くもの | その扱い--> を置く。クラスの箱の中に、
  操作を順に行う流れ（Activity）を描く。流れは操作の中身なので、別の図にしない。語は本文にあるものを使う。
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
- 向ける先がいくつもある操作（試し 13・2026-12-23）：<!--UML:on 先 / 先 / 先--> と「 / 」で区切る。右の箱を縦に並べ、一つずつへ線を引く。
- 五つ目の欄「本文のリンク」（試し 13 の続き・2026-12-23）：章を操作として読む形で、章の案内だけでなく、本文の中のリンクも関連として読む。
  操作でない章のリンクは、クラスの名の行から結ぶ（操作がすでに結んでいるページは除く）。
  表の形のページにも書ける（表の章では、表の外のリンクも関連に足す・試し 17）。
  章の案内だけを読むページは「案内だけ」と書く。どちらかを必ず書く（黙って落とさないため・試し 14）。
- 小見出しの操作（試し 11・2026-12-23）：章を操作として読む形で、on を小見出し（###）の中に置くと、その小見出しが操作になる。
  章の見出しが操作の名でなく、中の小見出しが一つずつ操作を書いている章に使う。同じ章で、章と小見出しの両方には置けない。
- 表の列と線の種類の対応は、ここで一度だけ決める（COLUMNS）。ページごとには書かない。
  やり方を書いたページ → «use»（その操作をするとき頼るやり方）
  考え方を書いたページ → 関連（Association）

使い方：python3 -I pd/scripts/uml_practice_marks.py pd/knowledge/research/<page>/READER-<page>.md <出力の svg>
"""
import html
import re
import sys
from pathlib import Path

MARK = re.compile(r"<!--UML:operations (.+?)-->")
ON = re.compile(r"<!--UML:on (.+?)-->")
FLOW = re.compile(r"<!--UML:flow (.+?)-->")
OUT = re.compile(r"<!--UML:out (.+?)-->")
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
    ops, on = [], {}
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
        if o:
            a, _, b = (x.strip() for x in o[0].partition("|"))
            on[ops[-1][0]] = (a, b)
    if ops and (bool(who) != bool(on) or (on and len(on) != len(ops))):
        raise ValueError("行う人を書くなら、操作になる表の章のすべてに on の印が要る（on だけも置けない）")
    if not ops:
        ops = steps(md)  # 番号の節の手順：行う人だけを書ける（on のある章は、上で操作として読まれている）
    if not ops:
        raise ValueError("表を持つ章も、章「手順」の番号の節も無い")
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
    flow, outs = flow_marks(md, ops)
    return {"class": owner, "own": bool(own), "by_head": by_head, "free": bool(free), "wide": bool(wide), "whole": sorted(whole), "ops": ops, "titles": titles, "who": who, "on": on, "flow": flow, "out": outs}


def actors(who):
    """行う人の欄を、一人ずつに分ける"""
    return [x.strip() for x in who.split("、") if x.strip()]


def flow_marks(md, ops):
    """動きの印（flow・out）を読む。戻り値 (一巡の言い方, {操作の名: (渡すもの, 脇に置くもの, その扱い)})。無ければ ("", {})"""
    f, total = FLOW.findall(md), len(OUT.findall(md))
    if not f and not total:
        return "", {}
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
    return f[0].strip(), outs


def steps(md):
    """表の無いやり方のページ：章「## 手順」の中の「### N　名 — …」を、順のある操作として読む（2026-12-21）"""
    ops = []
    sec = next((s for s in re.split(r"\n## ", md)[1:] if s.split("\n", 1)[0].strip().endswith("手順")), None)
    if sec is None:
        return ops
    for sub in re.split(r"\n### ", sec)[1:]:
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
        ops.append((f"{h.group(1)}. " + h.group(2).split(" — ")[0].strip(), k, links))
    return ops


def _em(s):
    """字の幅の見積もり（全角を 1、半角を 0.6 字）"""
    return sum(0.6 if ord(c) < 0x2E80 else 1.0 for c in s)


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


def draw_flow(m):
    """クラスの箱の中に、操作を順に行う流れ（Activity）を描く（試し 7）。角の丸い箱が操作、角のある箱が渡すもの、
    下の破線の箱が脇に置くもの、上へ戻る破線が一巡"""
    e, navy, teal, red = html.escape, "#2e3a6e", "#0f766e", "#c2410c"
    n = len(m["ops"])
    W, y, ah, oh, gap, end = 1500, 236, 92, 64, 26, 60
    unit = (W - 60 - 2 * end - (2 * n + 1) * gap) / (n * 1.65)
    aw, ow = unit, unit * 0.65
    side = any(m["out"][k][1] for k, _, _ in m["ops"])
    H = 480 if side else 350
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img">', '<rect width="100%" height="100%" fill="#ffffff"/>',
         f'<rect x="20" y="16" width="{W - 40}" height="{H - 32}" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>',
         f'<text x="{W / 2}" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(m["class"])}</text>',
         f'<line x1="20" y1="68" x2="{W - 20}" y2="68" stroke="#334155" stroke-width="2"/>']

    def words(t, x, w, cy, fs, **k):
        room = w - 16
        while fs > 17 and _em(t) * fs > room and _em(t) * 17 <= room:
            fs -= 1  # 少し小さくすれば一行に収まるなら、折らない
        ls = [t] if _em(t) * fs <= room else _two_lines(t, fs, room)
        while fs > 11 and max(_em(s) for s in ls) * fs > room:
            fs -= 1
            ls = [t] if _em(t) * fs <= room else _two_lines(t, fs, room)
        at = "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items())
        for j, s in enumerate(ls):
            o.append(f'<text x="{x + w / 2:.1f}" y="{cy + fs * 0.36 + (j - (len(ls) - 1) / 2) * fs * 1.3:.1f}" font-size="{fs}" text-anchor="middle"{at}>{e(s)}</text>')

    def arrow(x1, x2):
        o.append(f'<path d="M{x1:.1f},{y} H{x2 - 2:.1f} M{x2 - 11:.1f},{y - 6} L{x2 - 2:.1f},{y} L{x2 - 11:.1f},{y + 6}" fill="none" stroke="#334155" stroke-width="2"/>')
    x = 30 + end
    o.append(f'<circle cx="{x - 22}" cy="{y}" r="13" fill="#0f172a"/>')
    x -= 9
    first = None
    for name, k, _ in m["ops"]:
        out, aside, how = m["out"][name]
        arrow(x, x + gap)
        x += gap
        first = first or x + aw / 2
        o.append(f'<rect x="{x:.1f}" y="{y - ah / 2}" width="{aw:.1f}" height="{ah}" rx="22" fill="#f8fafc" stroke="{navy}" stroke-width="2.2"/>')
        words(name + "()", x, aw, y - 12, 21, fill="#0f172a", font_weight="bold")
        words(f"問い {k}", x, aw, y + 24, 16, fill="#64748b")
        if aside:
            ax, by = x + aw / 2, y + ah / 2
            o.append(f'<path d="M{ax:.1f},{by} V{by + 46} M{ax - 6:.1f},{by + 36} L{ax:.1f},{by + 46} L{ax + 6:.1f},{by + 36}" fill="none" stroke="#64748b" stroke-width="1.8" stroke-dasharray="6 4"/>'
                     f'<rect x="{x - 10:.1f}" y="{by + 48}" width="{aw + 20:.1f}" height="72" fill="#ffffff" stroke="#64748b" stroke-width="1.6" stroke-dasharray="7 5"/>')
            words(aside, x - 10, aw + 20, by + 70, 18, fill="#0f172a")
            words(how, x - 10, aw + 20, by + 99, 16, fill="#64748b")
        x += aw
        arrow(x, x + gap)
        x += gap
        o.append(f'<rect x="{x:.1f}" y="{y - oh / 2}" width="{ow:.1f}" height="{oh}" fill="#f0fdfa" stroke="{teal}" stroke-width="1.8"/>')
        words(out, x, ow, y, 18, fill="#0f172a")
        x += ow
    arrow(x, x + gap)
    cx = x + gap + 15
    o.append(f'<circle cx="{cx:.1f}" cy="{y}" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="{cx:.1f}" cy="{y}" r="9" fill="#0f172a"/>')
    lx, up = x - ow / 2, 122
    o.append(f'<path d="M{lx:.1f},{y - oh / 2} V{up} H{first:.1f} V{y - ah / 2 - 2} M{first - 6:.1f},{y - ah / 2 - 13} L{first:.1f},{y - ah / 2 - 2} L{first + 6:.1f},{y - ah / 2 - 13}" fill="none" stroke="{red}" stroke-width="1.8" stroke-dasharray="7 5"/>'
             f'<text x="{(lx + first) / 2:.1f}" y="{up - 12}" font-size="18" text-anchor="middle" fill="{red}">{e(m["flow"])}</text>')
    if m["who"]:  # 行う人を箱の上に置き、その分だけ図を下げる（2026-12-23）
        up = 130
        o[0] = o[0].replace(f'viewBox="0 0 {W} {H}"', f'viewBox="0 0 {W} {H + up}"')
        o[2:] = [f'<g transform="translate(0 {up})">'] + o[2:] + ["</g>"] + people(m, 20, W - 40, 16 + up, {}, False)
    o.append("</svg>")
    # 空の行を入れない。ページの中に置いた図が、空の行の所で切れて文字だけになる（試し 12）
    return "\n".join(x for x in o if x) + "\n"


# 線の色（試し 19・20）。線の両端のうち、数の少ない側（ふつうは操作、行き先のほうが少なければ行き先）の一つずつに色を当て、
# その側の要素にも同じ色の印を付ける。多い側に当てると、色が足りずに繰り返し、見分けられなかった。どれも白い地で読める濃さ
LINES = ("#1d4ed8", "#c2410c", "#15803d", "#a21caf", "#0e7490", "#b91c1c", "#6d28d9", "#a16207", "#475569", "#be185d")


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


def people(m, cx, cw, cy, oy, targets=True, hue=None):
    """行う人（箱の上の人の形）と、操作ごとの向ける相手（右の箱）。相手が行う人と同じ章は、破線で結ぶ（試し 6）"""
    e, c = html.escape, "#0f766e"
    ax, x, w, h = cx + cw / 2, 1050, 260, 34

    def arrow(d, c=c):
        return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.6"/>'
    o, names, mid = [], actors(m["who"]), cx + cw / 2
    for i, name in enumerate(names):
        ax = mid + (i - (len(names) - 1) / 2) * 200  # 二人なら、箱の上に左右に並べる（試し 12）
        o += [f'<g fill="none" stroke="{c}" stroke-width="2.2"><circle cx="{ax}" cy="24" r="11"/>'
              f'<path d="M{ax},35 V64 M{ax - 20},46 H{ax + 20} M{ax},64 L{ax - 15},86 M{ax},64 L{ax + 15},86"/></g>',
              f'<text x="{ax}" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(name)}</text>',
              arrow(f"M{ax},120 V{cy - 2} M{ax - 6},{cy - 13} L{ax},{cy - 2} L{ax + 6},{cy - 13}"),
              f'<text x="{ax + 14}" y="{(120 + cy) / 2 + 6}" font-size="15" fill="{c}">行う</text>']
    for n, _, _ in m["ops"] if targets else ():
        (t, same), y = m["on"][n], oy[n]
        for j, one in enumerate(t.split(" / ")):
            fs, ty = next((f for f in range(17, 9, -1) if _em(one) * f <= w - 20), 10), y + 40 * j
            way = f"H{x - 2}" if not j else f"C{cx + cw + 40},{y} {x - 50},{ty} {x - 2},{ty}"
            tc = hue(n, (n, one))
            o.append(arrow(f"M{cx + cw},{y} {way} M{x - 13},{ty - 6} L{x - 2},{ty} L{x - 13},{ty + 6}", tc))
            o.append(f'<rect x="{x}" y="{ty - h / 2}" width="{w}" height="{h}" rx="6" fill="#f0fdfa" stroke="{tc}" stroke-width="1.5"/>'
                     f'<text x="{x + w / 2}" y="{ty + 6}" font-size="{fs}" text-anchor="middle" fill="#0f172a">{e(one)}</text>')
        if same:
            rx = x + w + 60
            o.append(f'<path d="M{x + w},{y} H{rx} V52 H{ax + 34}" fill="none" stroke="{tc}" stroke-width="1.8" stroke-dasharray="7 5"/>'
                     f'<text x="{(ax + rx) / 2}" y="42" font-size="17" text-anchor="middle" fill="{tc}">{e(same)}</text>')
    return o


def draw(m):
    """中にクラスと操作、左に関連のページ、右に «use» のページを並べる（試し）"""
    if m["flow"]:
        return draw_flow(m)
    e = html.escape
    def order(kind):
        pages = {p for _, _, ln in m["ops"] for p in ln[kind]}
        return sorted(pages, key=lambda p: (-sum(p in ln[kind] for _, _, ln in m["ops"]), p))
    up, ap = order("use"), order("assoc")
    ap += m["whole"]  # 操作でない章が指すページ（クラスの名の行から結ぶ）
    W, top, ph, gap, rh = 1500, 80, 34, 6, 44
    if m["who"]:
        top = 190  # 行う人を、箱の上に置く分
    H = max(len(up), len(ap), 4) * (ph + gap) + top + 40
    cx, cw = 570, 360
    plain = m["by_head"]  # 章を操作として読む形（試し 9）： 問いの数を書かない図は、箱を広げて名を一行に収める
    if plain:
        cx, cw = 530, 440
        idx = {p: [i for i, (_, _, ln) in enumerate(m["ops"]) if p in ln["assoc"]] for p in ap}
        ap.sort(key=lambda p: (sum(idx[p]) / len(idx[p]) if idx[p] else -1, p))  # 線が交わりにくいように、操作の順に並べる
    # 操作の行：名と「()」が箱に収まらなければ、二行に折る。終わりの行の後ろに「問い k」を置くので、
    # 一行目も終わりの行も、その分を空けて折る。行の高さは行の数で決める（2026-12-22。前は一行のまま箱を越えた）
    room, tag = cw - 32, 0 if plain else 15 * 4.4
    op_l, op_fs = {}, {}
    for n, _, _ in m["ops"]:
        fs = 19 if len(n) <= 13 or plain else 16  # 長い名は小さくする（2026-12-20）
        t = n + "()"
        while fs > 14 and _em(t) * fs + tag > room:
            fs -= 1  # 14 の字までは、一行のまま小さくする
        if _em(t) * fs + tag <= room:
            op_l[n] = [t]
        else:
            fs = 16
            op_l[n] = _two_lines(t, fs, room - tag)
            while fs > 12 and max(_em(x) for x in op_l[n]) * fs + tag > room:
                fs -= 1
                op_l[n] = _two_lines(t, fs, room - tag)
            op_l[n] = [x for x in op_l[n] if x]
        op_fs[n] = fs
    under = bool(m["on"] and up)  # 右に頼るやり方のページが並ぶ図は、向ける相手を操作の名の下の行に書く
    op_h = {n: rh + 22 * (len(op_l[n]) - 1 + under) for n, _, _ in m["ops"]}
    many = {n: 0 if under or n not in m["on"] else (len(m["on"][n][0].split(" / ")) - 1) * 40 for n in op_h}
    op_h = {n: h + many[n] for n, h in op_h.items()}  # 向ける先がいくつもある操作は、その分だけ行を高くする（試し 13）
    bh = 60 + sum(op_h.values())
    H = max(H, top + bh + 40)  # 操作が多いと、箱が図の下の端を越えていた（2026-12-22）
    cy = top + max(0, (H - top - 40 - bh) / 2)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img">', '<rect width="100%" height="100%" fill="#ffffff"/>',
         "" if plain and not ap else  # 章が案内するページが無ければ、左の見出しも書かない（試し 12）
         f'<text x="180" y="{top - 40}" font-size="17" text-anchor="middle" fill="#64748b">関連（{"本文が指す" if m["wide"] else "各章が案内する" if plain else "考え方を書いた"}ページ）{len(ap)} 枚</text>',
         f'<text x="1320" y="{top - 40}" font-size="17" text-anchor="middle" fill="#64748b">«use»（やり方を書いたページ）{len(up)} 枚</text>' if not m["on"] or under else
         f'<text x="1180" y="{top - 40}" font-size="17" text-anchor="middle" fill="#64748b">誰に・何に向けるか</text>']

    aims = [(n, one) for n in m["on"] for one in m["on"][n][0].split(" / ")] if not under else []
    ink, by_op = {}, len(m["ops"]) <= len(set(ap) | set(up)) + len(aims)
    for part in ([[n for n, _, _ in m["ops"]]] if by_op else [ap, up, aims]):
        paint(part, ink)

    def hue(op, to):
        """操作 op から行き先 to への線の色"""
        return ink[op if by_op else to]

    def col(pages, x, w):
        pos = {}
        for j, p in enumerate(pages):
            y = top + j * (ph + gap)
            pos[p] = y + ph / 2
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{ph}" rx="6" fill="#f8fafc" stroke="{"#2e3a6e" if by_op else ink[p]}" stroke-width="{1.3 if by_op else 1.6}"/>')
            # 題は切らない（2026-12-22。前は 17 字で切り、末尾が欠けた）。一行に収まらなければ 13 の字で二行に折り、
            # それでも収まらなければ二行のまま字を小さくする
            t = m["titles"].get(p, p)
            room = w - 20
            if _em(t) * 15 <= room:
                o.append(f'<text x="{x + 10}" y="{y + 23}" font-size="15" fill="#0f172a">{e(t)}</text>')
            else:
                fs = 13
                lines = _two_lines(t, fs, room)
                if not lines[1]:  # 13 の字なら一行に収まる題は、箱の真ん中に置く
                    o.append(f'<text x="{x + 10}" y="{y + 22}" font-size="{fs}" fill="#0f172a">{e(t)}</text>')
                    continue
                while fs > 10 and max(_em(s) for s in lines) * fs > room:
                    fs -= 1
                    lines = _two_lines(t, fs, room)
                o.append(f'<text x="{x + 10}" y="{y + 15}" font-size="{fs}" fill="#0f172a">{e(lines[0])}</text>'
                         f'<text x="{x + 10}" y="{y + 30}" font-size="{fs}" fill="#0f172a">{e(lines[1])}</text>')
        return pos
    lp, rp = col(ap, 30, 300), col(up, 1170, 300)
    oy, acc = {}, cy + 52
    for n, _, _ in m["ops"]:
        oy[n] = acc + op_h[n] - many[n] - 20 - 22 * (len(op_l[n]) - 1 + under)  # 一行目の高さ（線の出どころ）
        acc += op_h[n]
    for n, _, ln in m["ops"]:
        for p in sorted(ln["assoc"]):
            x1, y1, x2, y2 = cx, oy[n], 330, lp[p]
            o.append(f'<path d="M{x1},{y1} C{x1 - 140},{y1} {x2 + 140},{y2} {x2},{y2}" fill="none" stroke="{hue(n, p)}" stroke-opacity=".8" stroke-width="1.4"/>')
        for p in sorted(ln["use"]):
            x1, y1, x2, y2 = cx + cw, oy[n], 1170, rp[p]
            o.append(f'<path d="M{x1},{y1} C{x1 + 140},{y1} {x2 - 140},{y2} {x2 - 10},{y2}" fill="none" stroke="{hue(n, p)}" stroke-width="1.5" stroke-dasharray="6 4"/>'
                     f'<path d="M{x2 - 14},{y2 - 5} L{x2},{y2} L{x2 - 14},{y2 + 5}" fill="none" stroke="{hue(n, p)}" stroke-width="1.5"/>')
    for p in m["whole"]:
        o.append(f'<path d="M{cx},{cy + 28} C{cx - 100},{cy + 28} 430,{lp[p]} 330,{lp[p]}" fill="none" stroke="{"#64748b" if by_op else ink[p]}" stroke-opacity=".8" stroke-width="1.4"/>')
    o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{bh}" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>')
    o.append(f'<text x="{cx + cw / 2}" y="{cy + 36}" font-size="22" text-anchor="middle" font-weight="bold" fill="#0f172a">{e(m["class"])}</text>'
             f'<line x1="{cx}" y1="{cy + 52}" x2="{cx + cw}" y2="{cy + 52}" stroke="#334155" stroke-width="2"/>')
    for n, k, ln in m["ops"]:
        ls, fs = op_l[n], op_fs[n]
        for x, out in ((cx, ln["assoc"]), (cx + cw - 6, ln["use"] or (m["on"] and not under))):
            if by_op and out:  # 線の出どころに、操作の色の印を置く
                o.append(f'<rect x="{x}" y="{oy[n] - 11}" width="6" height="22" fill="{ink[n]}"/>')
        for j, line in enumerate(ls):
            tail = f'  <tspan fill="#94a3b8" font-size="15">問い {k}</tspan>' if k and j == len(ls) - 1 else ""
            o.append(f'<text x="{cx + 16}" y="{oy[n] + 6 + 22 * j}" font-size="{fs}" fill="#0f172a">{e(line)}{tail}</text>')
    if m["who"]:
        o += people(m, cx, cw, cy, oy, bool(m["on"]) and not under, hue)
        for n, _, _ in m["ops"] if under else ():
            t = "→ " + m["on"][n][0] + (f"（{m['on'][n][1]}）" if m["on"][n][1] else "")
            fs = next((f for f in range(15, 9, -1) if _em(t) * f <= cw - 48), 10)
            o.append(f'<text x="{cx + 32}" y="{oy[n] + 6 + 22 * len(op_l[n])}" font-size="{fs}" fill="{ink[n] if by_op else "#0f766e"}">{e(t)}</text>')
    o.append("</svg>")
    # 空の行を入れない。ページの中に置いた図が、空の行の所で切れて文字だけになる（試し 12）
    return "\n".join(x for x in o if x) + "\n"


if __name__ == "__main__":
    svg = draw(parse(Path(sys.argv[1]).read_text(encoding="utf-8")))
    Path(sys.argv[2]).write_text(svg, encoding="utf-8")
