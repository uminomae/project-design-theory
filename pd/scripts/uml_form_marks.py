"""アダプタ・テストコード・記録のページを、形から読む（設計書 DESIGN-page-kinds.md §8.7・2026-12-17）。

形のある所は形から読み、手の印は形から読めない意味だけに使う（§8.6 と同じ見方）。どのページも、印は一行で始まる。
- アダプタ <!--UML:interface 約束の名-->：印のすぐ後の表を読む。2 列目からの見出し＝«interface» の操作、
  1 列目の行＝約束を満たす見方（Realization）。見方ごとに「（見方）では…」で始まる章か、見方の名だけの章・小見出し（## か ###）が、その実現の中身。
- テストコード <!--UML:tests 約束の名-->：何を確かめるページか。印のあとの最初の章の見出し＝使う前の制約（Constraint）、
  （章の形 <!--UML:tests 約束の名 | 制約の一文-->：制約は印の一文、確かめる場合は ### の見出し、条件は ### ごとの表に共通の 1 列目の行）
  太字で始まる箇条（- **…**）＝使うときの条件、ページの表の 1 列目の行＝確かめる場合（テストの件）。
  確かめる場合を JSON の正本から組むページは、その一覧の印（JSON_CASES）から JSON の名を読む。
  約束を置いたアダプタがあれば、確かめる場合は、そのページのどれかの表の 1 列目と同じ並びでなければならない（片方だけ増えたら止める）。
  まだ無ければ止めず、対の約束が無いと知らせる。
- 記録（当ててみた結果） <!--UML:results 約束の名 | 制約の一文-->：形はテストコードと同じに読む。場合は、もう確かめたもの（2026-12-24）
- 記録 <!--UML:instances 型の名-->：印のあとの章（「このページ」で始まる章の手前まで）＝同じ型の、時ごとの姿
  （InstanceSpecification）。並び＝時の順。枠の値は見出しから読めないので、要る章にだけ <!--UML:slot 枠 = 値--> を手で置く。
"""
import html
import re

SEP = re.compile(r"^\|[-| :]+\|?\s*$")


def cells(line):
    return [re.sub(r"<a class=\"info-i\"[^>]*></a>", "", c).strip() for c in line.strip().strip("|").split(" | ")]


def tables(md):
    """md の表を、上から順に [(見出しの列, [行の列])] で返す"""
    out, cur = [], []
    for ln in md.split("\n") + [""]:
        if ln.startswith("|"):
            cur.append(ln)
            continue
        if cur:
            body = [cells(x) for x in cur[1:] if not SEP.match(x.strip())]
            out.append((cells(cur[0]), body))
            cur = []
    return out


def one(md, kind):
    m = re.findall(rf"<!--UML:{kind} (.+?)-->", md)
    if len(m) != 1:
        raise ValueError(f"<!--UML:{kind} …--> が {len(m)} 個（ページに一つ）")
    return m[0].strip()


def after(md, kind):
    """印のあとの本文。印の中の末尾の空白があっても切れるように、印を探し直さずに、見つけた所の後ろを返す（2026-12-18）"""
    return md[re.search(rf"<!--UML:{kind} .+?-->", md).end():]


def html_table(text):
    """HTML の表（<table>…</table>）を (見出しの列, [行の列]) で返す。セルのタグは外す"""
    rows = re.findall(r"<tr>(.*?)</tr>", text, re.S)
    def cs(r):
        return [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
    return cs(rows[0]), [cs(r) for r in rows[1:]]


# 行ごとに、このサイトの側の読みを書いた列。この列があれば、表の行そのものが実現の中身で、見方ごとの章は求めない
# （外の枠をこのサイトに当てる向きのアダプタ。C4・UML・DITA の三枚・2026-12-17。
#  授業の回に読み物を当てる表も同じ形。事業構想の授業の案・2026-12-24。
#  手法で見た所から値を受け取る表も同じ形。現状分析を心の状態遷移につなぐページ・2026-12-28。
#  元の箱を、たとえの名前に置き換える辞書の表も同じ形。魔導書・ゲームワールドモデルの二枚・2026-12-19）
SITE_COLS = ("このサイトで", "① コンテンツの整理", "元の型", "魔導書での名前", "ゲームワールドモデルでの名前", "読み物の対応", "手法の、どこで見るか")


# 項目のテストコード（2026-12-24。12-18 からはアダプタ）：md のページでなく JSON の一項目に持ち、目次のページが畳んで並べるもの。
# 印の後にその目次の入れ物があれば、確かめる場合を JSON の項目から読む。表をページに足さない。
def _msw_items():
    import json
    from pathlib import Path
    p = Path(__file__).resolve().parent.parent / "knowledge/research/mind-state-words/mind-state-words.json"
    ws = [w for w in json.loads(p.read_text(encoding="utf-8"))["words"] if w["lang"] == "ja" and w.get("kind") == "test"]
    return {"conditions": ["根拠にした原典の記述", "受け取られ方（推測）"],
            "cases": [re.sub(r"（[^（）]*）」$", "」", w["title"].removesuffix("の受け取られ方")) for w in ws]}


JSON_ITEMS = {'id="msw-body"': _msw_items}


def unlink(cell):
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)


def interface(md):
    name = one(md, "interface")
    rest = after(md, "interface")
    t = tables(rest)
    # 印のすぐ後が HTML の表なら、それを読む（設計の文書のページは HTML の表で書いてある）
    hm = re.search(r"<table>(.*?)</table>", rest, re.S)
    first_pipe = min([rest.find("\n|")] if rest.find("\n|") >= 0 else [len(rest)])
    if hm and hm.start() < first_pipe:
        t = [html_table(hm.group(1))]
    # 説明書の形（2026-12-18）：印のあとに説明書の部品（<pre class="help-doc">）があれば、印のすぐ後の表は形の約束で、
    # その 1 列目＝操作（見出し）、説明書の名（最初の <b>）＝約束を満たすもの。道具のために、ページへ一覧の表を足さない
    docs = re.findall(r'<pre class="help-doc"[^>]*><b>(.*?)</b>', rest)
    if docs and t:
        return {"name": name, "ops": [re.sub(r"（[^（）]*）$", "", r[0]).strip() for r in t[0][1] if r],
                "realizations": [html.unescape(d).strip() for d in docs], "tables": [], "from_docs": True}
    # 章の形（2026-12-18）：最初の表より先に ### の章が来るなら、### の見出し＝約束を満たすもの、
    # ### ごとの表の 1 列目に、どれにも出る行＝操作。道具のために、ページへ一覧の表を足さない
    fh = re.search(r"^### ", rest, re.M)
    if fh and fh.start() < min(first_pipe, hm.start() if hm else len(rest)):
        body = rest[fh.start():]
        nx = re.search(r"^## ", body, re.M)
        body = body[:nx.start()] if nx else body
        chs = re.split(r"^### (.+)$", body, flags=re.M)[1:]
        real = [h.strip() for h in chs[0::2]]
        firsts = [[r[0] for r in tables(c)[0][1] if r] for c in chs[1::2] if tables(c)]
        ops = [c for c in firsts[0] if all(c in f for f in firsts)] if firsts and len(firsts) == len(real) else []
        if not firsts:  # 章に表が無ければ、どの章にも出る、段の頭の太字の札＝操作（感情は何に駆られて動くのか・2026-12-24）
            tags = [re.findall(r"<p[^>]*><strong>([^<]+)</strong>", c) for c in chs[1::2]]
            ops = [t for t in tags[0] if all(t in x for x in tags)] if tags else []
        # 見出しの頭の目次の印（<span class="toc-sec"></span>）は、名に入れない（2026-12-29）
        real = [re.sub(r"<[^>]+>", "", re.sub(r"\s*\{#[^{}]+\}$", "", r)).strip() for r in real]
        if not ops:
            raise ValueError("interface の印（章の形）のあとの ### の章に、どれにも出る行を持つ表が無い")
        return {"name": name, "ops": ops, "realizations": real, "tables": [[r[0] for r in b if r] for _, b in tables(md)],
                "from_heads": True}
    if not t:
        raise ValueError("interface の印のあとに表が無い")
    head, rows = t[0]
    if rows and all(r and r[0].isdigit() for r in rows):  # 1 列目が番号だけの表は、2 列目を名として読む（2026-12-24）
        head, rows = head[1:], [r[1:] for r in rows]
    # 見方の名は、行の末尾の括弧書き（「（のちの呼び名はパワー）」など）を除いて読む
    # 行の名を章へのリンクにしてあれば、その文字だけを読む（2026-12-23）
    real = [re.sub(r"（[^（）]*）$", "", unlink(r[0])).strip() for r in rows if r and r[0]]
    # 中身の章は「## （見方）では…」か、見方の名だけの章か小見出し「## （見方）」「### （見方）」（2026-12-17）
    heads = re.findall(r"^## (.+)$", md, re.M)
    subs = [h.strip() for h in re.findall(r"^#{2,3} (.+)$", md, re.M)]
    if any(h in SITE_COLS for h in head[1:]):
        heads, subs = [r + "では" for r in real], real
    missing = [r for r in real if not any(h.startswith(r + "では") for h in heads) and r not in subs]
    if missing:
        raise ValueError(f"見方 {'・'.join(missing)} の章（「## （見方）では…」か、名だけの「## （見方）」「### （見方）」）が無い")
    return {"name": name, "ops": head[1:], "realizations": real, "tables": [[unlink(r[0]) for r in b if r] for _, b in tables(md)],
            "from_rows": any(h in SITE_COLS for h in head[1:])}


# 確かめる場合を md の表でなく JSON の正本から組むページの印 → その JSON から名を読む関数（2026-12-17）
# ページには、同じ JSON から組んだ一覧がもう出ている。表を二つ置かず、正本を一つに保つ
def _method_names():
    import json
    from pathlib import Path
    p = Path(__file__).resolve().parent.parent / "knowledge/research/method-conditions/method-conditions.json"
    return [m["name"] for m in json.loads(p.read_text(encoding="utf-8"))["methods"]]


# 組み立ての中では、印が先に一覧の HTML（id="mc-index"）に置き換わっていることがある。どちらでも読む
JSON_CASES = {"<!--METHOD-INDEX-->": _method_names, 'id="mc-index"': _method_names}


# 数や地図を正本から組むページの印 → 確かめる場合の名（2026-12-24）。制約は印の一文に書く
def _kaken_names():
    import json
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / "docs/release-stages/kaken-map.json"
    return [f"大区分 {d['id']}（中区分 {len(d['chu'])}）" for d in json.loads(p.read_text(encoding="utf-8"))["dai"]]


def _kind_names():
    import kind_count_markup
    return [n for n, v in kind_count_markup.ROLES if v != "outside"]


SAID_CASES = {"<!--RELEASE-MAP-->": _kaken_names, "<!--KIND-ROLES-->": _kind_names,
              "<th>ナレッジタイプ</th><th>印の値</th>": _kind_names}  # 二つ目は、表に置き換わったあとの形


def plain(cell):
    """表の 1 列目から、名だけを読む：改行（<br>）の後ろ・リンク・強調・頭の ● を除く（2026-12-24）"""
    c = re.split(r"<br\s*/?>", unlink(cell))[0]
    return re.sub(r"^●\s*", "", html.unescape(re.sub(r"<[^>]+>|\*\*", "", c)).strip())


def next_table(rest):
    """印のすぐ後（包みの div・コメント・図の印だけを挟む）の表を、md でも HTML でも (見出し, 行) で返す。無ければ None（2026-12-24）"""
    gap = r"(?:\s|<!--(?:(?!-->).)*-->|<div[^>]*>|<figure.*?</figure>)*"  # コメントは一つずつ読む（二つのコメントに挟まれた章の見出しを飛ばさない）
    m = re.match(gap + r"<table[^>]*>(.*?)</table>", rest, re.S)
    if m:
        return html_table(m.group(1))
    m = re.match(gap + r"(?=\|)", rest, re.S)
    return tables(rest[m.end():])[0] if m else None


def table_groups(body):
    """見出しの列が同じ表を持つ章（## か ###）が二つ以上並ぶとき、章ごとの組 [(章の名, [1 列目])] を返す（2026-12-24）"""
    out, first = [], None
    for chap in re.split(r"^#{2,3} ", body, flags=re.M)[1:]:
        for head, rows in tables(chap):
            first = first or head
            if head == first:
                out.append((plain(chap.split("\n", 1)[0]), [plain(r[0]) for r in rows if r and r[0]]))
    return (first, out) if len(out) > 1 else None


def tests(md):
    kind = "results" if "<!--UML:results " in md else "tests"  # 当ててみた結果（記録・2026-12-24）も、同じ形で読む
    raw = one(md, kind)
    rest = re.split(r"<!--UML:until .+?-->", after(md, kind), maxsplit=1)[0]  # 確かめる場合を読む終わり（2026-12-24）
    name, _, said = (x.strip() for x in raw.partition("|"))
    if said:
        src = next((f for k, f in JSON_ITEMS.items() if k in rest), None)
        if src:  # 項目の形（2026-12-24）：目次のページが畳んで並べる JSON の項目の一つずつが、確かめる場合
            return {"name": name, "constraint": said, **src(), "from_json": False, "from_table": True, "from_words": True}
        # 章の形（2026-12-18）：制約は印に書いた一文（頭の文にあり、形からは読めない）。確かめる場合は印のあとの ### の見出し、
        # 使うときの条件は ### ごとの表の 1 列目に、どれにも出る行。道具のために、ページへ章や一覧の表を足さない
        src = next((f for k, f in SAID_CASES.items() if k in md), None)
        if src:  # 正本の形（2026-12-24）：数や地図を正本から組むページ
            return {"name": name, "constraint": said, "conditions": [], "cases": src(), "from_json": False, "from_source": True}
        body = rest.split("\n## このページ", 1)[0]
        near = next_table(rest)  # 1 列目が番号だけの表は、2 列目を名に足して読む
        if near:  # 印のすぐ後の表（2026-12-24）：あとの章に ### があっても、この表を読む
            return {"name": name, "constraint": said, "conditions": [plain(h) for h in near[0][2 if near[1] and plain(near[1][0][0]).isdigit() else 1:]],
                    "cases": [f"{plain(r[0])}　{plain(r[1])}" if plain(r[0]).isdigit() else plain(r[0]) for r in near[1] if r and r[0]], "from_json": False, "from_table": True}
        cases = [h.strip() for h in re.findall(r"^### (.+)$", body, re.M)]
        ch = re.split(r"^## ", rest, maxsplit=1, flags=re.M)[0]
        if not cases and tables(ch):
            # 表の形（2026-12-18）：印のあと次の章までの表の 1 列目＝確かめる場合、2 列目からの見出し＝問いごとに見るもの（条件）
            head, rows = tables(ch)[0]
            return {"name": name, "constraint": said, "conditions": head[1:], "cases": [r[0] for r in rows if r],
                    "from_json": False, "from_table": True}
        items = re.findall(r"^\d+\. (.+)$", ch, re.M)
        if not cases and items:
            # 番号の箇条の形（2026-12-18）：番号付きの箇条＝確かめる場合。図には、括弧書きを除き、長ければ切って描く
            def short(x):
                x = re.sub(r"（[^（）]*）", "", x).strip().rstrip("。")
                return x if len(x) <= 30 else x[:29] + "…"
            return {"name": name, "constraint": said, "conditions": [], "cases": [short(x) for x in items],
                    "from_json": False, "from_list": True}
        if cases and not tables(body):
            # 差分テストの章の形（2026-12-18）：表が無く、印のあとの章ごとに ### が並ぶ。章の名で組に分け、重なる所と違う所を両方描く
            groups = []
            for chap in re.split(r"^## ", "## " + body.lstrip("\n") if not body.lstrip("\n").startswith("## ") else body.lstrip("\n"), flags=re.M):
                hs = [h.strip() for h in re.findall(r"^### (.+)$", chap, re.M)]
                if hs:
                    groups.append((chap.split("\n", 1)[0].strip(), hs))
            return {"name": name, "constraint": said, "conditions": [], "cases": cases, "groups": groups,
                    "from_json": False, "from_groups": True}
        firsts = [[r[0] for r in b if r] for _, b in tables(body)]
        conds = [c for c in firsts[0] if all(c in f for f in firsts)] if firsts else []
        tg = None if conds and cases else table_groups(body)
        if tg:  # 章ごとの表の形（2026-12-24）：同じ見出しの列の表が章ごとにある。1 列目＝確かめる場合、章の名＝組
            return {"name": name, "constraint": said, "conditions": [plain(h) for h in tg[0][1:]],
                    "cases": [c for _, g in tg[1] for c in g], "groups": tg[1], "from_json": False, "from_table": True}
        if not cases or not conds:
            raise ValueError("tests の印（章の形）のあとに、### の章か、どの章の表にも出る行が無い")
        return {"name": name, "constraint": said, "conditions": conds, "cases": cases, "from_json": False, "from_heads": True}
    # 箇条の形（2026-12-18）：印のあと、次の章までに太字の箇条「気をつけること」があれば、制約＝その初めの一文、
    # 条件＝ほかの太字の箇条、確かめる場合＝そのあとの表の 1 列目（表が無ければ「〜：」で始まる太字でない箇条の、「：」の前）。道具のために、ページへ表を足さない
    ch = re.split(r"^## ", rest, maxsplit=1, flags=re.M)[0]
    care = re.search(r"^- \*\*気をつけること\*\*：(.+?。)", ch, re.M)
    if care:
        conds = [c for c in re.findall(r"^- \*\*(.+?)\*\*", ch, re.M) if c != "気をつけること"]
        tb = tables(ch[care.end():])
        cases = ([r[0] for r in tb[0][1] if r] if tb
                 else re.findall(r"^- (?!\*\*)([^：\n]+)：", ch[care.end():], re.M))
        if not cases:
            raise ValueError("tests の印（箇条の形）のあとに、「〜：」で始まる確かめる場合の箇条が無い")
        return {"name": name, "constraint": care.group(1).rstrip("。"), "conditions": conds, "cases": cases,
                "from_json": False, "from_items": True}
    h = re.search(r"^## (.+)$", rest, re.M)
    if not h:
        raise ValueError("tests の印のあとに章が無い")
    t = tables(rest)
    src = next((f for k, f in JSON_CASES.items() if k in rest), None)
    if src:
        cases = src()
    elif t:
        cases = [r[0] for r in t[0][1] if r]
    else:
        raise ValueError("tests の印のあとに、確かめる場合の表が無い")
    return {"name": name, "constraint": h.group(1).strip(),
            "conditions": re.findall(r"^- \*\*(.+?)\*\*", rest, re.M),
            "cases": cases, "from_json": bool(src)}


def instances(md):
    raw = one(md, "instances")
    rest = after(md, "instances")
    # 二つ目の欄（2026-12-18）：章が時の順でないときの並びの説明。無ければ時の順
    # 三つ目・四つ目の欄（試し・網とモデルの二つの層・2026-12-19）：型が、ある種類（kind）の役（role）であるとき、
    # その種類と、役を決める関わり。図には描かず、図のプロパティ（LLM が読む）と uml-model.json にだけ出す
    # （題から明らかなことを図に描くと、人が読むものにならない。pjdhiro・2026-12-19）。たとえば「影響を受けた本 | 上から読む順 | 本 | pjdhiro が影響を受けてきた」
    parts = [x.strip() for x in raw.split("|")] + ["", "", ""]
    name, order, kind, via = parts[:4]
    # 時ごとの章の終わり（2026-12-24）：時の順でない章があとに続くとき、<!--UML:until 次の章--> までを読む
    rest = re.split(r"<!--UML:until .+?-->", rest, maxsplit=1)[0]
    # 日付の箇条の形（2026-12-24）：印のすぐ後に「- **いつ**：したこと」が並ぶ。一つの箇条が一つの姿
    m = re.match(r"(?:\s|<!--.*?-->)*((?:- \*\*.+?\*\*：.+(?:\n|$))+)", rest)
    if m:
        items = re.findall(r"^- \*\*(.+?)\*\*：(.+)$", m.group(1), re.M)
        return {"name": name, "instances": [(f"{a}：{plain(b).split('。')[0]}", []) for a, b in items], "order": order,
                "kind": kind, "via": via, "from_items": True}
    out = []
    for sec in re.split(r"^## ", rest, flags=re.M)[1:]:
        head = sec.split("\n", 1)[0].strip()
        if head.startswith("このページ"):
            break
        slots = []
        for s in re.findall(r"<!--UML:slot (.+?)-->", sec):
            if "=" not in s:
                raise ValueError(f"slot の印に「=」が無い：{s}")
            k, v = (x.strip() for x in s.split("=", 1))
            slots.append((k, v))
        out.append((re.sub(r"^[0-9]+　", "", head), slots))  # 章の番号は、図の番号（時の順）と二重になるので除く
    if not out:
        raise ValueError("instances の印のあとに章が無い")
    # 分野ごとの形（2026-12-18・influences）：章の下に ### が並ぶとき、### が実例、章はその組
    groups, every = [], True
    for sec in re.split(r"^## ", rest, flags=re.M)[1:]:
        head = sec.split("\n", 1)[0].strip()
        if head.startswith("このページ"):
            break
        parts = re.split(r"^### ", sec, flags=re.M)[1:]
        every = every and bool(parts)
        if parts:
            groups.append((head, [(x.split("\n", 1)[0].strip(),
                                   [tuple(y.strip() for y in z.split("=", 1)) for z in re.findall(r"<!--UML:slot (.+?)-->", x)])
                                  for x in parts]))
    if groups and every:  # どの章にも ### があるときだけ（章の終わりの「まだ分からないこと」の ### では組にしない）
        return {"name": name, "instances": [i for _, g in groups for i in g], "groups": groups, "order": order,
                "kind": kind, "via": via}
    return {"name": name, "instances": out, "order": order, "kind": kind, "via": via}


# ── 図（段 6・2026-12-17）。どれも印と表・章から描く。ページに開いて置く（concept-figures.json の from_uml）
import html as _html

FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"
INK, MID, MUTE, WARM = "#0f172a", "#334155", "#64748b", "#c2410c"


def _svg(W, H, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img">\n'
            '<rect width="100%" height="100%" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def _box(x, y, w, h, fill="#ffffff", sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{MID}" stroke-width="{sw}"/>'


def _t(x, y, s, size=18, anchor="middle", fill=INK, weight=None, deco=None):
    w = f' font-weight="{weight}"' if weight else ""
    d = f' text-decoration="{deco}"' if deco else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}{d}>{_html.escape(s)}</text>'


def _row(x, y, w, h, parts):
    """箱でない行（組の名など）を押せるようにする、透明な帯を敷く（uml_class_marks の性質の行と同じ）"""
    return [f'<rect class="uml-link__hit" x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#ffffff" fill-opacity="0"/>', *parts]


def cell_links(rest):
    """表の 1 列目（番号だけの列なら 2 列目）の名 → その行に付いたリンク。md の表と HTML の表の両方を読む（2026-12-25）"""
    out = {}
    rows = [cells(ln) for ln in rest.split("\n") if ln.startswith("|") and not SEP.match(ln.strip())]
    rows += [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S) for r in re.findall(r"<tr>(.*?)</tr>", rest, re.S)]
    for r in rows:
        c = next((x for x in r if not plain(x).isdigit()), "")
        m = re.search(r'\]\(([^)\s]+)\)|<a (?![^>]*class="info-i")[^>]*href="([^"]+)"', c)
        if m:
            out.setdefault(re.sub(r"（[^（）]*）$", "", plain(c)).strip(), m[1] or m[2])
    return out


def places(md, page=None):
    """アダプタ・テストコード・記録の図の、箱ごとの行き先（2026-12-25）。
    {"top": 約束の箱, "items": [箱か行ごと], "groups": [組ごと], "note": 制約, "conds": 条件, "all": 場合の注釈の全体, "far": top が別のページか}。
    行き先は、箱の中身を書いた章。章が無ければ、読み取った表のある章。行の名がリンクなら、その行き先"""
    from uml_class_marks import Chapters, interface_page
    c = Chapters(md)
    kind = next(k for k in ("interface", "tests", "results", "instances") if f"<!--UML:{k} " in md)
    i = c.line(f"<!--UML:{kind} ")
    out = {"top": None, "items": [], "groups": [], "note": None, "conds": None, "all": None, "far": False}
    if kind == "interface":
        a, here = interface(md), c.at(i)
        own = cell_links(after(md, "interface")) if not a.get("from_docs") else {}
        out["top"] = here
        # 見方の章があればそこへ。無ければ（表の一行がそのまま中身）行のリンクか、その表のある章へ
        out["items"] = [c.named(x, heads=("では",))[1] or own.get(x) or c.holds(f"<b>{_html.escape(x)}</b>", i) or here for x in a["realizations"]]
        return out
    if kind == "instances":
        a = instances(md)
        if a.get("from_items"):
            out["items"] = [c.at(i)] * len(a["instances"])
            return out
        for g, hs in a.get("groups") or [(None, a["instances"])]:
            if g:
                i, to = c.named(g, i)
                out["groups"].append(to)
            for h, _ in hs:
                j, to = c.named(h, i)
                i = j + 1 if to else i
                out["items"].append(to)
        return out
    a, rest = globals()[kind](md), after(md, kind)
    out["top"] = interface_page(a["name"], page)
    out["far"] = bool(out["top"])
    said = "|" in one(md, kind)
    first = next((j for j, ln in enumerate(c.lines) if j > i and (ln.startswith("|") or "<table" in ln)), None)
    table = c.at(first) if first is not None else c.at(i)
    out["note"] = c.at(i) if said else c.at(c.line("- **気をつけること**")) if a.get("from_items") else c.named(a["constraint"], i)[1]
    bullet = next((j for j, ln in enumerate(c.lines) if j > i and ln.startswith("- **")), i)
    out["conds"] = c.at(bullet) if not said else table
    base = c.at(i) if a.get("from_list") or a.get("from_source") or a.get("from_words") else table
    if a.get("from_json") or a.get("from_words"):
        out["items"] = _json_ids(a.get("from_words"))
    elif a.get("groups"):
        for g, hs in a["groups"]:
            j, to = c.named(g, i)
            out["groups"].append(to)
            out["items"] += [c.named(h, j)[1] if a.get("from_groups") else None for h in hs]
    elif a.get("from_heads"):
        out["items"] = [c.named(x, i)[1] for x in a["cases"]]
    else:
        own = cell_links(rest)
        got = [own.get(re.sub(r"（[^（）]*）$", "", x.split("　", 1)[-1]).strip()) for x in a["cases"]]
        out["items"] = [x or base for x in got] if any(got) else []
    if not any(out["items"]) and not any(out["groups"]):  # どの行も同じ章に書いてあるなら、注釈の全体を一つのリンクにする
        out["all"], out["items"] = base, []
    return out


def _json_ids(words):
    """正本の JSON から組む一覧の、項目ごとの id（mind-state-words の言葉・method-conditions の手法）"""
    import json
    from pathlib import Path
    d = Path(__file__).resolve().parent.parent / "knowledge/research"
    if words:
        ws = json.loads((d / "mind-state-words/mind-state-words.json").read_text(encoding="utf-8"))["words"]
        # まとめのページに載せない言葉（summary が false）は、その言葉を扱うページへ
        return [f"{w['page']}.html" if w.get("summary") is False else "#msw-word-" + w["id"] for w in ws if w["lang"] == "ja" and w.get("kind") == "test"]
    return ["#md-" + m["id"] for m in json.loads((d / "method-conditions/method-conditions.json").read_text(encoding="utf-8"))["methods"]]


def _w(s, size=18):
    """名の見た目の幅の目安（全角は字の大きさ、半角はその半分強）"""
    k = sum(1 for ch in s if ord(ch) <= 255)  # 小数を一字ずつ足さない（uml_class_marks.ems と同じわけ）
    return (len(s) - k) * (size + 2) + k * size * 0.6


def draw_interface(a, L=None):
    """約束（«interface»）と、それを満たす見方（Realization）。L は places() の行き先（無ければ、箱を包まない）"""
    from uml_class_marks import wrap
    L = L or {"top": None, "items": [None] * len(a["realizations"])}
    W, ix, iw = 1200, 380, 440
    tall = len(a["realizations"]) > 4 or max(_w(r) for r in a["realizations"]) + 30 > 250  # 一段の箱（幅 250）に収まらない名があるときも二列
    if tall:  # 二列のとき、いちばん長い名の箱が収まる幅にする
        W = max(W, 2 * (max(320, max(_w(r) for r in a["realizations"]) + 30) + 80))
        ix = W // 2 - iw // 2
    top = 96 + 36 * len(a["ops"])
    b = [_box(ix, 20, iw, top - 20), _t(ix + iw / 2, 46, "«interface»", 15, fill=MUTE),
         _t(ix + iw / 2, 72, a["name"], 21, weight="bold"),
         f'<line x1="{ix}" y1="86" x2="{ix + iw}" y2="86" stroke="{MID}" stroke-width="2"/>']
    b += [_t(ix + 18, 116 + 36 * i, o + "()", 18, "start") for i, o in enumerate(a["ops"])]
    b = wrap(L["top"], f"約束「{a['name']}」の章へ", b, name=2)
    n, rw = len(a["realizations"]), 250
    if tall:
        return _draw_interface_tall(a, W, ix, iw, top, b, L)
    gap, ry = (W - n * rw) / (n + 1), top + 130
    for i, r in enumerate(a["realizations"]):
        x = gap + i * (rw + gap)
        b += [f'<path d="M{x + rw / 2},{ry} L{ix + iw / 2},{top + 16}" fill="none" stroke="{MID}" stroke-width="1.5" stroke-dasharray="7 5"/>',
              *wrap(L["items"][i], f"「{r}」の章へ", [_box(x, ry, rw, 56), _t(x + rw / 2, ry + 35, r, 18)])]
    c = ix + iw / 2
    b.append(f'<path d="M{c - 10},{top + 16} L{c},{top} L{c + 10},{top + 16} Z" fill="#ffffff" stroke="{MID}" stroke-width="1.5"/>')
    b.append(_t(W / 2, ry + 100, "点線と白い三角：約束を満たす（Realization）。下の箱は、それぞれの"
                + ("説明書" if a.get("from_docs") else "見方の章"), 15, fill=MUTE))
    return _svg(W, ry + 120, b)


def _draw_interface_tall(a, W, ix, iw, top, b, L):
    """見方が五つ以上のとき：中央の点線の幹に、左右二列の見方をつなぐ（線が箱を横切らない）"""
    from uml_class_marks import wrap
    rs = a["realizations"]
    c, rw, rh, step = ix + iw / 2, max(320, max(_w(r) for r in rs) + 30), 56, 80
    rows = (len(rs) + 1) // 2
    y0 = top + 70
    last = y0 + (rows - 1) * step + rh / 2
    b.append(f'<path d="M{c},{top + 16} L{c},{last}" fill="none" stroke="{MID}" stroke-width="1.5" stroke-dasharray="7 5"/>')
    for i, r in enumerate(rs):
        y = y0 + (i // 2) * step
        x = c - 60 - rw if i % 2 == 0 else c + 60
        ex = x + rw if i % 2 == 0 else x
        b += [f'<path d="M{ex},{y + rh / 2} L{c},{y + rh / 2}" fill="none" stroke="{MID}" stroke-width="1.5" stroke-dasharray="7 5"/>',
              *wrap(L["items"][i], f"「{r}」の章へ", [_box(x, y, rw, rh), _t(x + rw / 2, y + 35, r, 18)])]
    b.append(f'<path d="M{c - 10},{top + 16} L{c},{top} L{c + 10},{top + 16} Z" fill="#ffffff" stroke="{MID}" stroke-width="1.5"/>')
    ry = y0 + (rows - 1) * step + rh
    note = "左右の箱は、表の一行ずつ" if a.get("from_rows") else "左右の箱は、それぞれの見方の章"
    b.append(_t(W / 2, ry + 44, "点線と白い三角：約束を満たす（Realization）。" + note, 15, fill=MUTE))
    return _svg(W, ry + 64, b)


def _note(x, y, w, h, fill="#ffffff"):
    """注釈：右上の角を折った四角（UML 2.5.1 §7.2.4）"""
    return (f'<path class="uml-link__edge" d="M{x},{y} H{x + w - 14} L{x + w},{y + 14} V{y + h} H{x} Z M{x + w - 14},{y} V{y + 14} H{x + w}" '
            f'fill="{fill}" stroke="{MID}" stroke-width="1.6"/>')


def results(md):
    """当ててみた結果（記録）。読む形はテストコードと同じで、場合は、もう確かめたもの（2026-12-24）"""
    return {**tests(md), "ran": True}


def draw_tests(t, L=None):
    """使う前の制約・使うときの条件・確かめる場合。三つとも、約束（«interface»）に付く注釈に書く（UML 2.5.1 §7.2.4・§7.6.4・2026-12-23）"""
    from uml_class_marks import blue, page_mark, wrap
    L = L or {"top": None, "items": [], "groups": [], "note": None, "conds": None, "all": None, "far": False}
    W, x0, w0, x1, w1 = 1200, 20, 540, 640, 540
    link = lambda d: f'<path d="{d}" fill="none" stroke="{MID}" stroke-width="1.5" stroke-dasharray="4 4"/>'
    fit = lambda s, size, room: next((f for f in range(size, 10, -1) if _w(s, f) <= room), 11)
    con = "{" + t["constraint"] + "}"
    k = con.find("、", len(con) // 3) + 1
    if fit(con, 17, w0 - 40) < 14 and k:  # 小さくなりすぎる長い制約は、読点の後で二行に折る
        con_t = [_t(x0 + w0 / 2, 42 + 19 * i, c, fit(c, 15, w0 - 40)) for i, c in enumerate((con[:k], con[k:]))]
    else:
        con_t = [_t(x0 + w0 / 2, 52, con, fit(con, 17, w0 - 40))]
    lab = "読むときの制約" if t.get("ran") else "使う前の制約"
    b = [*wrap(L["note"], f"{lab}を書いた章へ", [_note(x0, 20, w0, 76, "#fffbea"), _t(x0 + w0 / 2, 82, lab, 14, fill=MUTE), *con_t], name=blue(t["constraint"], len(con_t))),
         link(f"M{x0 + w0},58 H{x1}"),
         *wrap(L["top"], f"約束「{t['name']}」のページへ",
               [_box(x1, 20, w1, 76), _t(x1 + w1 / 2, 46, "«interface»", 15, fill=MUTE), _t(x1 + w1 / 2, 76, t["name"], fit(t["name"], 20, w1 - 30), weight="bold")]
               + ([page_mark(x1 + w1 - 20, 24)] if L["far"] else []), name=2)]
    end = 96
    if t["conditions"]:  # 番号の箇条の形には条件が無い。空の注釈は描かない
        h = 50 + 30 * len(t["conditions"])
        cb = [_note(x0, 126, w0, h), _t(x0 + 18, 154, "問いごとに見るもの（表の列）" if t.get("from_table") else "使うときの条件", 16, "start", weight="bold")]
        cb += [_t(x0 + 18, 184 + 30 * i, "・" + c.rstrip("。"), fit("・" + c, 15, w0 - 30), "start") for i, c in enumerate(t["conditions"])]
        b += wrap(L["conds"], "見るもの・条件を書いた章へ", cb)
        b.append(link(f"M{x0 + w0},146 H600 V78 H{x1}"))
        end = 126 + h
    y, rows = 154, []
    note = "正本の JSON の項目から" if t.get("from_words") else "手法の一覧（正本の JSON）から" if t.get("from_json") else ("ページの ### の章から" if t.get("from_heads") else "ページの箇条の後の表から" if t.get("from_items")
                                                                 else "ページの番号の箇条から（長いものは切った）" if t.get("from_list")
                                                                 else "ページの章ごとの ### から" if t.get("from_groups")
                                                                 else "数や地図の正本から" if t.get("from_source") else "ページの表から")
    rows.append(_t(x1 + 18, y, f"確かめ{'た' if t.get('ran') else 'る'}場合 {len(t['cases'])}", 16, "start", weight="bold"))
    rows.append(_t(x1 + w1 - 24, y, note, 13, "end", fill=MUTE))
    items = L["items"] or [None] * len(t["cases"])
    if t.get("groups"):  # 差分テスト：章ごとの組。組の名の下に ### を並べる
        k = 0
        for gi, (g, hs) in enumerate(t["groups"]):
            to = L["groups"][gi] if L["groups"] else None
            y += 40 if to else 32
            row = _t(x1 + 18, y, g + f"（{len(hs)}）", 14, "start", fill=MUTE, weight="bold")
            rows += wrap(to, f"「{g}」の章へ", _row(x1 + 8, y - 24, w1 - 16, 36, [row])) if to else [row]
            for c in hs:
                to = items[k]
                k += 1
                y += 37 if to else 27
                row = _t(x1 + 30, y, "・" + c, fit("・" + c, 15, w1 - 44), "start")
                rows += wrap(to, f"「{c}」の章へ", _row(x1 + 8, y - 24, w1 - 16, 36, [row])) if to else [row]
    else:
        cols = 1 if max((len(c) for c in t["cases"]), default=0) > 14 else 2  # 長い名は一列に（はみ出さない）
        cw, st = (w1 - 30) / cols, 37 if any(items) else 28  # 押せる行は、拡大の中で 44px になる間を取る
        for i, c in enumerate(t["cases"]):
            cx, cy = x1 + 18 + (i % cols) * cw, y + 30 + (i // cols) * st
            row = _t(cx, cy, "・" + c, fit("・" + c, 15, cw - 6), "start")
            far = items[i] and not items[i].startswith("#")
            rows += wrap(items[i], f"「{c}」の" + ("ページへ" if far else "項目へ"), _row(cx - 8, cy - 24, cw - 4, st - 1, [row])) if items[i] else [row]
        y += 2 + st * ((len(t["cases"]) + cols - 1) // cols)
    b += [link(f"M{x1 + w1 / 2},96 V126")] + wrap(L["all"], "確かめる場合を書いた章へ", [_note(x1, 126, w1, y + 22 - 126)] + rows)
    return _svg(W, max(end, y + 22) + 24, b)


def draw_instance_groups(r, L=None):
    """分野ごとの組：組を左から詰めて並べ（入らなければ次の段）、組の名をその上に置く。組の中は左から読む順"""
    from uml_class_marks import blue, wrap as link
    L = L or {"items": [None] * len(r["instances"]), "groups": [None] * len(r["groups"])}
    W, cols, bw, bh, gap = 1200, 5, 220, 124, 15
    wrap = lambda x, w: [x[j:j + w] for j in range(0, len(x), w)]
    b = [_t(W / 2, 34, f"名前に下線：実例（同じ型「{r['name']}」の姿）。分野ごとに組にし、番号は{r.get('order') or '読む順'}", 15, fill=MUTE)]
    y, col, k = 56, 0, 0
    for gi, (g, items) in enumerate(r["groups"]):
        n = len(items)
        if col and col + n > cols:
            y, col = y + 30 + bh + 24, 0
        gx, gt = 20 + col * (bw + gap), _t(20 + col * (bw + gap) + 4, y + 18, g + f"（{n}）", 15, "start", fill=MID, weight="bold")
        to = L["groups"][gi]
        b += link(to, f"「{g}」の章へ", _row(gx, y - 10, bw, 38, [gt]) if to else [gt])
        for i, (h, sl) in enumerate(items):
            k += 1
            c = col + i
            if c >= cols:  # 一段に入らない組は、次の段へ折り返す
                y, col, c = y + bh + 20, -i, 0
            x, yy = 20 + c * (bw + gap), y + 30
            box = [_box(x, yy, bw, bh, fill="#ffffff" if sl else "#f8fafc", sw=2 if sl else 1.2),
                   _t(x + bw / 2, yy + 24, f"{k} : {r['name']}", 14, weight="bold", deco="underline")]
            box += [_t(x + bw / 2, yy + 48 + j * 19, ln, 13, fill="#475569") for j, ln in enumerate(wrap(h, 15)[:4])]
            b += link(L["items"][k - 1], f"「{h}」の章へ", box, name=blue(h, len(box) - 2))
        col = cols if n > cols else col + n  # 折り返した組のあとは、次の段から（組の名の場所を空ける）
    return _svg(W, y + 30 + bh + 20, b)


def draw_instances(r, L=None):
    """同じ型の、時ごとの姿（左から時の順。手で置いた枠の値を添える）。章が時の順でなければ、印の二つ目の欄の並び"""
    from uml_class_marks import blue, wrap as link
    n = len(r["instances"])
    # 箱の幅は型の名の長さに合わせる（16px の太字）。短い名は 220 のまま（2026-12-30）
    ems = max(sum(0.55 if ord(c) < 0x2E80 else 1 for c in f"{i + 1} : {r['name']}") for i in range(n))
    W, bw = 1200, max(220, int(ems * 16) + 20)
    cols, tw = min(5, (W - 25) // (bw + 15)), (bw - 24) // 14
    L = L or {"items": [None] * n}
    rows = (n + cols - 1) // cols
    wrap = lambda x, w: [x[j:j + w] for j in range(0, len(x), w)]
    body = [wrap(h, 13)[:8 if r.get("from_items") else 3] for h, _ in r["instances"]]
    slots = [[ln for a, v in sl for ln in wrap(f"{a} = {v}", tw)] for _, sl in r["instances"]]
    top = 50 + 20 * max(len(x) for x in body) + 8
    o = r.get("order")
    new = bool(o) or bool(r.get("from_items")) or any(len(f"{a} = {v}") > tw for _, sl in r["instances"] for a, v in sl)
    bh = max(120, top + 20 * max((len(x) for x in slots), default=0) + 4) if new else 120
    head = (f"名前に下線：実例（同じ型「{r['name']}」の姿）。番号は{o}。橙の「=」は枠の値" if o
            else f"名前に下線：実例（同じ型「{r['name']}」の時ごとの姿）。番号は時の順。橙の「=」は枠の値")
    b = [_t(W / 2, 34, head, 15, fill=MUTE)]
    for i, (h, sl) in enumerate(r["instances"]):
        x, y = 20 + (i % cols) * (bw + 15), 60 + (i // cols) * (bh + 60)
        box = [_box(x, y, bw, bh, fill="#ffffff" if sl else "#f8fafc", sw=2 if sl else 1.2),
               _t(x + bw / 2, y + 26, f"{i + 1} : {r['name']}", 16, weight="bold", deco="underline")]
        box += [_t(x + bw / 2, y + 50 + k * 20, ln, 13, fill="#475569") for k, ln in enumerate(body[i])]
        names = blue(h, len(box) - 2)
        if new:
            box += [_t(x + 12, y + top + 12 + k * 20, ln, 14, "start", fill=WARM) for k, ln in enumerate(slots[i])]
        else:  # 今までの図（時の順・短い値）は、今までどおり下から置く
            box += [_t(x + 12, y + bh - 12 - k * 20, f"{a} = {v}", 14, "start", fill=WARM) for k, (a, v) in enumerate(sl)]
        b += link(L["items"][i], f"「{h}」の章へ", box, name=names)
    return _svg(W, 60 + rows * (bh + 60), b)


def draw_page(md, page=None):
    """ページの印の種類を見て、そのページの図を描く（概念・やり方・アダプタ・テストコード・記録）。
    箱はリンクで包む（uml_class_marks.links・places・2026-12-25）。page（ページの名）は、別のページへの道の起点"""
    import uml_class_marks
    uml_class_marks.check_near(md)
    if "<!--UML:class " in md or "<!--UML:define " in md:
        return uml_class_marks.render(md, page)
    if "<!--UML:operations " in md:
        import uml_practice_marks
        return uml_practice_marks.draw(uml_practice_marks.parse(md), uml_practice_marks.places(md, page))
    if "<!--UML:interface " in md:
        return draw_interface(interface(md), places(md))
    if "<!--UML:tests " in md:
        return draw_tests(tests(md), places(md, page))
    if "<!--UML:results " in md:
        return draw_tests(results(md), places(md, page))
    if "<!--UML:instances " in md:
        r = instances(md)
        return draw_instance_groups(r, places(md)) if r.get("groups") else draw_instances(r, places(md))
    raise ValueError("UML の印が無い")


def _q(xs):
    return "".join(f"「{x}」" for x in xs)


# ナレッジタイプの印の値の名（DESIGN-page-kinds.md §4 の表。値の一覧は scripts/check-page-kinds.py が表と照らす）
KIND_NAMES = {"map": "目次", "proc": "やり方", "std-lib": "標準ライブラリ", "own-lib": "自作ライブラリ", "ext-lib": "外部ライブラリ",
              "adapter": "アダプタ", "test": "テストコード", "log": "記録", "other": "その他", "outside": "種類の外"}


def props(md, ktype=None):
    """図のプロパティ（図の題の i の小窓に置く。LLM が読むためのもの・2026-12-17）。印と表・章から作る箇条の並び。
    ktype はページの head のナレッジタイプの印 pd-knowledge-type の値。渡されれば、ページの種類の欄はその値を出す（2026-12-18）"""
    check_kind = f"ページの種類（ナレッジタイプ）：{KIND_NAMES.get(ktype, ktype)}（{ktype}）" if ktype else None
    import uml_class_marks
    uml_class_marks.check_near(md)
    if "<!--UML:class " in md or "<!--UML:define " in md:
        c = uml_class_marks.parse(md)
        out = ["図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）",
               check_kind or "ページの種類（ナレッジタイプ）：概念ページ（class の印）",
               f"クラス：「{c['class']}」" + ("（このページは、このクラスの「定義」の中身を書く）" if c["define"] else "")]
        if c["general"]:
            out.append("何の一種か（汎化）：" + _q(g if isinstance(g, str) else g[0] for g in c["general"]))
        if c.get("individual"):
            out.append("何の一つか（実例・モデルの層）：" + _q(g[0] for g in c["individual"]))
            out.append("二つの層（試し）：真ん中の箱は一つの物（実例）。つながり・区別・読みの並びは、語と概念の網の層で、下位クラスではない")
        if c["attr"]:
            out.append("性質（属性）：" + _q(a[0] for a in c["attr"]))
        if c["op"]:
            out.append("メソッド：" + _q(n for n, _ in c["op"]))
        if c["part"]:
            out.append("部分（集約。部分は、それだけでも成り立つ）：" + _q(a[0] for a in c["part"]))
        whole = uml_class_marks.wholes(c["class"])
        if whole:
            out.append("この概念を部分に持つもの（集約の全体）：" + "・".join(f"「{a}」（{b}）" for a, b in whole))
        if c["assoc"]:
            out.append("つながり（関連）：" + _q(a[0] for a in c["assoc"]))
        if c["distinct"]:
            out.append("区別するもの：" + _q(d[0] for d in c["distinct"]))
        if c["constraint"]:
            out.append("制約：" + _q(c["constraint"]))
        if c["genset_none"]:
            out.append(f"言い方の組：該当無し（{c['genset_none']}）")
        for g in c["genset"]:
            out.append(f"下位の組（{g[0]}）：" + _q(g[1]))
        if c["instance"]:
            out.append("実例：" + _q(i if isinstance(i, str) else i[0] for i in c["instance"]))
        if c.get("interfaces"):
            out.append("満たす約束（«interface»）：" + _q(i[0] for i in c["interfaces"]))
        src = "ページに置いた " + ("define" if c["define"] else "class") + " の印"
    elif "<!--UML:operations " in md:
        import uml_practice_marks
        p = uml_practice_marks.parse(md)
        out = ["図の種類：UML のクラス図（クラスの操作と、操作が頼るページ）",
               check_kind or "ページの種類（ナレッジタイプ）：やり方（operations の印）",
               f"クラス：「{p['class']}」", "操作：" + _q(o[0] for o in p["ops"])]
        if p["own"]:
            out.append("クラスを形にするページ：このページ（概念ページは無い）")
        if p["free"]:
            out.append("操作の並び：章の並び。行う順番ではない")
        if p["who"]:
            out.append(f"行う人：「{p['who']}」" + ("。向ける相手：" if p["on"] else "") + "・".join("・".join(f"「{x}」" for x in a.split(" / ")) + (f"（{b}）" if b else "") for a, b in p["on"].values()))
        if p["flow"]:
            out[0] = "図の種類：UML のクラスの箱の中に、操作を順に行う流れ（アクティビティ図）を描いたもの"
            out.append("順に渡すもの：" + "→".join(f"「{a}」" for a, _, _ in p["out"].values()) + (f"。戻る線：［{p['flow']}］なら 1 へ、［{p['back'][0]}］なら {p['back'][1]} へ" if p["back"] else f"。一巡：{p['flow']}"))
            aside = [f"「{b}」（{c}）" for _, b, c in p["out"].values() if b]
            if aside:
                out.append("脇に置くもの：" + "・".join(aside))
        src = "operations の印と、章・表"
    elif "<!--UML:interface " in md:
        a = interface(md)
        out = ["図の種類：UML のクラス図（«interface» と、それを満たす Realization）",
               check_kind or "ページの種類（ナレッジタイプ）：アダプタ（interface の印）",
               f"約束（«interface»）の名：「{a['name']}」", "操作：" + _q(a["ops"]),
               "約束を満たすもの：" + _q(a["realizations"])]
        src = ("interface の印のあとの ### の章と、章ごとの表に共通の行" if a.get("from_heads")
               else "interface の印のすぐ後の形の約束の表（1 列目）と、説明書（help-doc）の名" if a.get("from_docs")
               else "interface の印のすぐ後の表（列と行）と、見方ごとの章か小見出し")
    elif "<!--UML:tests " in md or "<!--UML:results " in md:
        ran = "<!--UML:results " in md
        t = results(md) if ran else tests(md)
        out = ["図の種類：UML のクラス図（約束に当て" + ("た結果。読むときの制約・見たもの・確かめた場合）" if ran else "る、使う前の制約・使うときの条件・確かめる場合）"),
               check_kind or ("ページの種類（ナレッジタイプ）：記録（results の印）" if ran else "ページの種類（ナレッジタイプ）：テストコード（tests の印）"),
               f"確かめ{'た' if ran else 'る'}約束：「{t['name']}」", f"{'読むとき' if ran else '使う前'}の制約：「{t['constraint']}」",
               f"{'見たもの' if ran else '使うときの条件'}：{len(t['conditions'])} 件", ("確かめた場合：" if ran else "確かめる場合：") + _q(t["cases"])]
        src = ("tests の印の一文（制約）・正本の JSON の項目（場合。一つずつが、目次のページが畳んで並べるテストコード）" if t.get("from_words")
               else "tests の印の一文（制約）・数や地図の正本（場合）" if t.get("from_source")
               else "tests の印の一文（制約）・章ごとの同じ形の表（1 列目が場合、2 列目からの見出しが条件。章の名で組に分ける）" if t.get("from_table") and t.get("groups")
               else "tests の印の一文（制約）・印のあとの表の 2 列目からの見出し（条件）・表の 1 列目（場合）" if t.get("from_table")
               else "tests の印の一文（制約）・印のあとの番号付きの箇条（場合）" if t.get("from_list")
               else "tests の印の一文（制約）・印のあとの章ごとの ### の見出し（場合。章の名で組に分ける）" if t.get("from_groups")
               else "tests の印のあとの「気をつけること」の箇条（制約）・ほかの太字の箇条（条件）・そのあとの表の 1 列目（場合）"
               if t.get("from_items") else "tests の印のあとの最初の章の見出し・太字で始まる箇条・表の 1 列目")
        if ran:
            src = src.replace("tests の印", "results の印")
    elif "<!--UML:instances " in md:
        r = instances(md)
        o = r.get("order") or ("読む順" if r.get("groups") else "時の順")
        out = ["図の種類：UML のオブジェクト図（同じ型の、" + ("時ごとの姿）" if o == "時の順" else f"姿を{o}に並べる）"),
               check_kind or "ページの種類（ナレッジタイプ）：記録（instances の印）",
               f"型：「{r['name']}」", f"姿（{o}）：" + _q(i[0] for i in r["instances"])]
        if r.get("kind"):
            out.append(f"二つの層（試し）：型「{r['name']}」は、種類「{r['kind']}」の役（role）。一つずつは一つの{r['kind']}（実例・モデルの層）"
                       + (f"で、役は関わり「{r['via']}」で決まる" if r.get("via") else "")
                       + "。分野の組は網の層で、下位クラスではない")
        slots = [f"{k} = {v}" for _, s in r["instances"] for k, v in s]
        if slots:
            out.append("枠の値：" + _q(slots))
        if r.get("groups"):
            out.append("組（分野）：" + _q(f"{g}（{len(i)}）" for g, i in r["groups"]))
        src = "instances の印のあとの、日付の箇条" if r.get("from_items") else "instances の印のあとの章の ### と、章の名（組）" if r.get("groups") else "instances の印のあとの章と、slot の印"
    else:
        raise ValueError("UML の印が無い")
    out += [f"読み取り元：{src}", "描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す"]
    return out
