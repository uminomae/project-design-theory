"""段階の表を、一つの JSON（心の状態で言葉はどう誤解されるのか・#236）から正本 MD に差し込む。

印は三つ（2026-12-05・pjdhiro「JSON で集中的に管理したい」）：
- <!--WORD-TABLE:id-->：言葉ごとの表（words[id]）。「段階 | 根拠にした原典の記述 | 受け取られ方（推測）」の三列で、
  行ごとに根拠と推測を一対にする。表を包む div と、特記事項（notes）の畳みも、ここで組む。
- <!--STAGE-FEATURES-->：段階の特徴の表（features）。本文に置くのは発達段階とはの一か所だけで、ほかからは
  小窓（developmental-stages.html#stage-features）で呼ぶ。
- <!--MIND-STATE-SUMMARY-->：まとめのページ。日本語の言葉の表を、言葉ごとに畳んで並べる（表と特記事項）。
- <!--STAGE-TABLE:名前-->：推測の無い段階の表（tables[名前]）。表を包む div は正本 MD の側に書く。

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
    text = p.read_text(encoding="utf-8")
    m = re.search(r"^# (.+)$", text, re.M) if not text.startswith("---") else re.search(r"^title: (.+?)(?: — 読み物)?$", text, re.M)
    return m.group(1).strip() if m else page


FEATURES = "<!--STAGE-FEATURES-->"
WORD = re.compile(r"<!--WORD-TABLE:([a-z0-9-]+)-->")
FEATURES_URL = "developmental-stages.html#stage-features"

TXT = {
    "ja": {"stage": "段階", "notes": "詳しく — {title}の表について", "page": "「[{t}]({p}.html)」の表です。",
           "features": '段階ごとの特徴（自分と他人・先の時間・規則や正しさ・統制と不確かさ・不安とおそれ・防衛）は、'
                       '「<a href="{u}" data-peek-remote>段階の特徴</a>」の表にまとめています。'},
    "en": {"stage": "Stage", "notes": "More — about the table of {title}", "page": "The table on [{t}]({p}.html).",
           "features": None},
}


def _row(cells):
    for c in cells:
        if "|" in c or "\n" in c:
            raise ValueError(f"セルに | か改行がある：{c}")
    return "| " + " | ".join(cells) + " |"


def _stage_label(row, st, lang):
    return row.get("label") or st.get(lang) or st["ja"]


def word_table_md(wid, data):
    """言葉の表（三列）。行ごとに、根拠にした原典の記述と推測を一対にする"""
    w = {x["id"]: x for x in data["words"]}[wid]
    lang = w["lang"]
    stages = {s["id"]: s for s in data["stages"]}
    readings = {r["id"]: r for r in data["readings"]}
    lines = [_row([TXT[lang]["stage"], w["heads"]["basis"], w["heads"]["reading"]]), "|---|---|---|"]
    for row in w["rows"]:
        r = readings[row["reading"]]
        if r["word"] != wid or r["stage"] != row["stage"]:
            raise ValueError(f"reading {r['id']} は {wid} の {row['stage']} の行のものではない")
        where = f"{wid} の {row['stage']} の根拠"
        lines.append(_row([_stage_label(row, stages[row["stage"]], lang),
                           _cell_items(r["basis"], data, "", None, where), r["text"]]))
    return "\n".join(lines)


def _notes(w):
    out = list(w.get("notes", []))
    f = TXT[w["lang"]]["features"]
    if f:
        out.append(f.format(u=FEATURES_URL))
    return out


def word_md(wid, data):
    """各ページ：表を開いて置き、特記事項はすぐ下の畳みに置く"""
    w = {x["id"]: x for x in data["words"]}[wid]
    out = ['<div class="tablefit ks-stack">', "", word_table_md(wid, data), "", "</div>", ""]
    notes = _notes(w)
    if notes:
        out += [f"<details><summary>{TXT[w['lang']]['notes'].format(title=w['title'])}</summary>", ""]
        for n in notes:
            out += [n, ""]
        out += ["</details>"]
    return "\n".join(out)


def features_md(data):
    """段階の特徴の表。小窓で呼べるよう、id と data-peek-title を持つ囲みに入れる"""
    spec = data["features"]
    stages = {s["id"]: s for s in data["stages"]}
    lines = [_row([c["head"] for c in spec["columns"]]), "|" + "---|" * len(spec["columns"])]
    for row in spec["rows"]:
        st = stages[row["stage"]]
        cells = []
        for c in spec["columns"]:
            if c.get("type") == "stage":
                cells.append(_stage_label(row, st, "ja"))
            elif row.get(c["key"]):
                cells.append(_cell_items(row[c["key"]], data, "", None, f"段階の特徴の {row['stage']} の {c['key']}"))
            else:
                cells.append(st.get("note", "—") if c["key"] == "fear" else "—")
        lines.append(_row(cells))
    return "\n".join([f'<div id="stage-features" data-peek-title="{spec["title"]}">', "",
                      '<div class="tablefit ks-stack">', "", *lines, "", "</div>", "", "</div>"])


def summary_md(data):
    """まとめのページ：日本語の言葉の表を、言葉ごとに畳んで並べる（表と特記事項。各ページと同じ形）"""
    out = []
    for w in data["words"]:
        if w["lang"] != "ja":
            continue  # 英語版の表は、日本語のまとめに出さない
        out += [f"<details><summary>{w['title']}</summary>", "",
                TXT["ja"]["page"].format(t=_page_title(w["page"]), p=w["page"]), "",
                '<div class="tablefit ks-stack">', "", word_table_md(w["id"], data), "", "</div>", ""]
        for n in _notes(w):
            out += [n, ""]
        out += ["</details>", ""]
    out += items_md(data)
    return "\n".join(out)


ASPECT_JA = [("other", "自分と他人"), ("emotion", "感情"), ("time", "先の時間"), ("rules", "規則や正しさ"), ("control", "統制と不確かさ"),
             ("fear", "不安とおそれ"), ("defense", "防衛"), ("org", "組織")]
OTHER_TABLES = ["anxiety", "intrinsic-motivation", "love-driven-dev"]  # 推測の無い表を持つ日本語のページ


def items_md(data):
    """まとめのページの終わり：JSON の原典の記述を全部、段階ごとに面と頁を添えて並べる（2026-12-05）。
    言葉の表に使っていない記述も、ここには必ず出る"""
    order = {k: n for n, (k, _) in enumerate(ASPECT_JA)}
    label = dict(ASPECT_JA)
    out = ['<details id="msw-items"><summary>原典の記述の一覧</summary>', "",
           "このページの表の元に入れた原典の記述を、言葉の表に使っていないものも含めて、段階ごとに全部並べたものです。"
           "記述は、原典の本文をこのページが日本語に縮めたもので、面の名は、"
           f'「<a href="{FEATURES_URL}" data-peek-remote>段階の特徴</a>」の表の列と同じです。'
           "推測の無い段階の表は、" + "・".join(
               f"「[{_page_title(p)}]({p}.html)」" for p in OTHER_TABLES) + "にあります。", ""]
    n = 0
    for st in data["stages"]:
        its = [i for i in data["items"] if i["stage"] == st["id"]]
        if not its:
            continue
        its.sort(key=lambda i: (order[i["aspect"]], int(i["page"].split("–")[0])))
        out += [f"**{st['ja']}**", "", '<div class="tablefit ks-stack">', "",
                _row(["面", "記述", "頁"]), "|---|---|---|"]
        for i in its:
            short = data["sources"][i["source"]]["short"]
            pp = ("pp." if "–" in i["page"] else "p.") + i["page"]
            out.append(_row([label[i["aspect"]], i["ja"], (short + " " if short else "") + pp]))
            n += 1
        out += ["", "</div>", ""]
    if n != len(data["items"]):
        raise ValueError(f"一覧の記述の数 {n} が、JSON の記述の数 {len(data['items'])} と合わない")
    out += ["</details>", ""]
    return out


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
    if not MARK.search(md) and not WORD.search(md) and SUMMARY not in md and FEATURES not in md:
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    used = []
    if SUMMARY in md:
        md = md.replace(SUMMARY, _keep("summary", summary_md(data), used))
    if FEATURES in md:
        md = md.replace(FEATURES, _keep("stage-features", features_md(data), used))
    md = WORD.sub(lambda m: _keep("word-" + m.group(1), word_md(m.group(1), data), used), md)
    return MARK.sub(lambda m: _keep(m.group(1), table_md(m.group(1), data), used), md), used
