"""段階の表を、一つの JSON（心の状態で言葉はどう誤解されるのか・#236）から正本 MD に差し込む。

正本 MD の <!--STAGE-TABLE:名前--> を、JSON の tables[名前] から組んだ GFM の表に置き換える。
表を包む <div class="tablefit ks-stack"> などは正本 MD の側に書く（印の前後）。

セルの組み方（items の列）：
- セルは {"items": [記述の id…], "text": "そのページの文"}。元を一つにするのは、どの記述をどの頁で引いたかの側だけで、
  文の言い方はページごとに持つ（ページごとの揺れ。pjdhiro 2026-12-02 の判断のページ q2）。
- text のセルは、文に出る頁（p.27・pp.36–37・オファロン p.30 の数）が、結んだ記述の頁と食い違えば止める。
- text の無いセル（id の並びだけ）と、まとめのページは、元の短い言い方を並べる。頁が同じ記述が続くときは、
  頁を終わりに一度だけ書く（「A。B（p.34）」）。原典の見出し（主な不安・抑うつ・おそれ）は、セルに付けない
  （見出しの違いは、表の前の畳みで一度だけ断る。q3）。
- 頁は「（p.27）」、範囲は「（pp.36–37）」。既定でない出典は、その短い名を添える（「（オファロン p.30）」）。
- 記述の無いセルは、段階の note（「原典は、この段階の主な不安を挙げていない」）を書く。
- 表の end（「。」か空）を、自動で組んだセルの終わりに付ける。
"""
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "knowledge/research/mind-state-words/mind-state-words.json"
MARK = re.compile(r"<!--STAGE-TABLE:([a-z0-9-]+)-->")


PAGE_REF = re.compile(r"pp?\.\s*([0-9][0-9–・,\s]*)")


def _pages(s):
    """「p.27」「pp.36–37」「pp.53・58–59」から頁の札の集まりを取る（範囲は一つの札のまま）"""
    out = set()
    for m in PAGE_REF.finditer(s):
        out |= {x.strip() for x in re.split(r"[・,]", m.group(1)) if x.strip()}
    return out


def _ids(cell):
    return cell["items"] if isinstance(cell, dict) else cell


def _span(tok):
    a, _, b = tok.partition("–")
    return int(a), int(b or a)


def _check_within(label, pages, where):
    spans = [_span(t) for t in _pages(label)]
    for p in pages:
        lo, hi = _span(p)
        if not any(a <= lo and hi <= b for a, b in spans):
            raise ValueError(f"{where}: 記述の頁 {p} が、段階の欄の頁 {label} の中に無い")


def _cell_items(cell, data, end, stage_note, where="", check_pages=True):
    items = {it["id"]: it for it in data["items"]}
    if isinstance(cell, dict):
        ids, text = cell["items"], cell.get("text")
    else:
        ids, text = cell, None
    for i in ids:
        if i not in items:
            raise KeyError(f"{where}: 無い記述の id {i}")
    if text is not None and not check_pages:
        return text
    if text is not None:
        want = {items[i]["page"] for i in ids}
        got = _pages(text)
        if got != want:
            raise ValueError(f"{where}: 文の頁 {sorted(got)} と、結んだ記述の頁 {sorted(want)} が食い違う：{text}")
        return text
    groups = []  # [(source, page, [texts])]
    for i in ids:
        it = items[i]
        key = (it["source"], it["page"])
        if groups and groups[-1][:2] == key:
            groups[-1][2].append(it["ja"])
        else:
            groups.append((*key, [it["ja"]]))
    if not groups:
        return (stage_note or "") + end
    parts = []
    for source, page, texts in groups:
        short = data["sources"][source]["short"]
        pp = "pp." if re.search(r"[–・,]", page) else "p."
        parts.append("。".join(texts) + f"（{short + ' ' if short else ''}{pp}{page}）")
    return "。".join(parts) + end


def table_md(name, data):
    spec = data["tables"][name]
    stages = {s["id"]: s for s in data["stages"]}
    readings = {r["id"]: r for r in data["readings"]}
    end = spec.get("end", "")
    lines = ["| " + " | ".join(c["head"] for c in spec["columns"]) + " |",
             "|" + "---|" * len(spec["columns"])]
    page = spec.get("page", name)
    check = spec.get("page_check", "cell")
    items = {it["id"]: it for it in data["items"]}
    for row in spec["rows"]:
        st = stages[row["stage"]]
        cells = []
        for col in spec["columns"]:
            where = f"{name} の {row['stage']} の {col.get('key', col['type'])}"
            if col["type"] == "stage":
                label = row.get("label", st["ja"])
                if check == "label":
                    # 段階の欄に頁を書く表（不安とは）：結んだ記述の頁が、欄の頁の中に入っているか
                    _check_within(label, [items[i]["page"] for c in spec["columns"] if c["type"] == "items"
                                          for i in _ids(row.get(c["key"], []))], where)
                cells.append(label)
            elif col["type"] == "items":
                note = st.get("note") if col["key"] == "fear" else None
                cells.append(_cell_items(row.get(col["key"], []), data, end, note, where,
                                         check_pages=(check == "cell")))
            elif col["type"] == "reading":
                r = readings[row[col.get("key", "reading")]]
                if r["page"] != page or r["stage"] != row["stage"]:
                    raise ValueError(f"reading {r['id']} は {name} の {row['stage']} の行のものではない")
                cells.append(r["ja"])
            elif col["type"] == "text":
                # まだ原典の記述に結んでいない列（組織・規則 など）。文だけをページごとに持つ
                cells.append(row[col["key"]])
            else:
                raise ValueError(f"unknown column type {col['type']!r}")
        for c in cells:
            if "|" in c or "\n" in c:
                raise ValueError(f"セルに | か改行がある：{c}")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


SUMMARY = "<!--MIND-STATE-SUMMARY-->"


def _page_title(page):
    """読み物の題は、正本 md の頭の「# 題」から取る（ここに題を写さない）"""
    p = DATA.parents[1] / page / f"READER-{page}.md"
    first = p.read_text(encoding="utf-8").split("\n", 1)[0]
    return first[2:].strip() if first.startswith("# ") else page


def summary_md(data):
    """まとめのページ：心の状態の札ごとに、原典の記述を段階の順に並べる。どれも畳んで出す（pjdhiro 2026-12-02）。
    段階は記述が原典のどこにあるかの印で、段階 × 札の升は作らない（札に記述の無い段階は行を出さない）。
    防衛の記述は、まだ札に結んでいないので出さない。"""
    order = [s["id"] for s in data["stages"]]
    stages = {s["id"]: s for s in data["stages"]}
    out = []
    for st in data["states"]:
        its = [it for it in data["items"] if it["aspect"] == "fear" and st["id"] in it["states"]]
        if not its:
            continue
        its.sort(key=lambda it: order.index(it["stage"]))
        rows = []
        for sid in order:
            ids = [it["id"] for it in its if it["stage"] == sid]
            if ids:
                # 見出しを付けないので、記述どうしが一つの文に読めないよう、一つずつ行を分け、頁もそれぞれに付ける
                cell = "<br>".join(_cell_items([i], data, "", None) for i in ids)
                rows.append(f"| {stages[sid]['ja']} | {cell} |")
        out += [f"<details><summary>{st['ja']}</summary>", "", '<div class="tablefit cols-2">', "",
                "| 段階 | 原典の記述 |", "|---|---|", *rows, "", "</div>", "", "</details>", ""]
    terms = []
    for r in data["readings"]:
        if r.get("lang", "ja") != "ja":
            continue  # 英語版の推測は、日本語のまとめに出さない
        if (r["page"], r["term"]) not in terms:
            terms.append((r["page"], r["term"]))
    for page, term in terms:
        rs = [r for r in data["readings"] if r["page"] == page and r["term"] == term]
        rows = [f"| {stages[r['stage']]['ja']} | {r['ja']} |" for r in rs]
        title = _page_title(page)
        head = rs[0].get("title") or f"「{term}」の受け取られ方（推測）"
        out += [f"<details><summary>{head}</summary>", "",
                f"「[{title}]({page}.html)」の段階の表の、推測の列です。推測の文の頭に、元にした原典の記述と頁を置いています。", "",
                '<div class="tablefit cols-2">', "", "| 段階 | 受け取られ方（推測） |", "|---|---|", *rows, "",
                "</div>", "", "</details>", ""]
    return "\n".join(out)


RENDERED = DATA.parent / "rendered"


def _keep(name, text, used):
    """組んだ表を rendered/<名前>.md に置く（中身が変わったときだけ書く）。
    ページの最終更新の日付は、JSON 全体でなく、このファイルの履歴から取る。JSON のほかのページの所を
    直しても、表の変わらないページの日付は進まない（stance 2-6・#236）。"""
    p = RENDERED / f"{name}.md"
    if not p.exists() or p.read_text(encoding="utf-8") != text + "\n":
        RENDERED.mkdir(exist_ok=True)
        p.write_text(text + "\n", encoding="utf-8")
    used.append(p)
    return text


def expand(md):
    """md の印を表に置き換える。戻り値は (md, 日付を取るファイルの並び)。印が無ければ空の並び。"""
    if not MARK.search(md) and SUMMARY not in md:
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    used = []
    if SUMMARY in md:
        md = md.replace(SUMMARY, _keep("summary", summary_md(data), used))
    return MARK.sub(lambda m: _keep(m.group(1), table_md(m.group(1), data), used), md), used
