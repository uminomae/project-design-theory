"""段階の表を、一つの JSON（心の状態で言葉はどう誤解されるのか・#236）から正本 MD に差し込む。

印は三つ（2026-12-05・pjdhiro「JSON で集中的に管理したい」）：
- <!--WORD-TABLE:id-->：言葉ごとの表（words[id]）。「段階 | 根拠にした原典の記述 | 受け取られ方（推測）」の三列で、
  行ごとに根拠と推測を一対にする。表を包む div と、特記事項（notes）の畳みも、ここで組む。
- <!--STAGE-FEATURES-->：段階の特徴（features。段階ごとに面の箇条で並べる）。本文に置くのはまとめのページの一か所だけで、ほかからは
  小窓（mind-state-words.html#stage-features）で呼ぶ。
- <!--MIND-STATE-SUMMARY-->：まとめのページ。日本語の言葉の表を、言葉ごとに畳んで並べる（表と特記事項）。
- <!--STAGE-TABLE:名前-->：推測の無い段階の表（tables[名前]）。表を包む div は正本 MD の側に書く。

セルの組み方（2026-12-05・pjdhiro「記述の文に一つにする」）：
- 段階の特徴と、言葉の表の根拠の列は、items の記述の文（ja・en）だけから組む。セルに文を持たない。
  同じ原典の記述は、どこで見ても同じ文になる。段階の特徴は、記述を段階と面ごとに全部並べ、数が合わなければ止める。
- 面の並びと名は ASPECTS。根拠の列は、結んだ記述を面ごとに分け、面の名を添える。
- 頁が同じ記述が続くときは、頁を終わりに一度だけ書く（「A。B（p.34）」）。
- 推測の無い表（tables）は、これまでの組み方（_cell_items）のまま。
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
FEATURES_URL = "mind-state-words.html#stage-features"

TXT = {
    "ja": {"stage": "段階", "notes": "詳しく — {title}の表について", "page": "「[{t}]({p}.html)」の表です。",
           "features": '段階ごとの特徴（自分と他人・感情・先の時間・規則や正しさ・統制と不確かさ・不安・おそれ・防衛・組織）は、'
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
    """言葉の表。行ごとに、根拠にした原典の記述と推測を一対にする（三列）。
    basis_ref のある表は、根拠を別の言葉の表の同じ行に任せ、二列にする（2026-12-05・pjdhiro・概論の転の表）。"""
    return word_block(wid, data)[1]


def word_block(wid, data):
    """(表の前の文, 表, 表の後の文) を返す"""
    words = {x["id"]: x for x in data["words"]}
    w = words[wid]
    lang = w["lang"]
    stages = {s["id"]: s for s in data["stages"]}
    readings = {r["id"]: r for r in data["readings"]}
    ref = w.get("basis_ref")
    ref_basis = {}
    if ref:
        ref_basis = {row["stage"]: set(readings[row["reading"]]["basis"]["items"]) for row in words[ref]["rows"]}
        lines = [_row([TXT[lang]["stage"], w["heads"]["reading"]]), "|---|---|"]
    else:
        lines = [_row([TXT[lang]["stage"], w["heads"]["basis"], w["heads"]["reading"]]), "|---|---|---|"]
    extra = []
    for row in w["rows"]:
        r = readings[row["reading"]]
        if r["word"] != wid or r["stage"] != row["stage"]:
            raise ValueError(f"reading {r['id']} は {wid} の {row['stage']} の行のものではない")
        label = _stage_label(row, stages[row["stage"]], lang)
        ids = r["basis"]["items"]
        if ref:
            lines.append(_row([label, r["text"]]))
            if not set(ids) <= ref_basis.get(row["stage"], set()):
                # 根拠の表の同じ行に無い記述から推した行は、根拠を表の下に書き出す
                extra.append(f"- {label}：{basis_cell(ids, data, lang)}")
        else:
            lines.append(_row([label, basis_cell(ids, data, lang), r["text"]]))
    lead = ""
    if ref:
        rw = words[ref]
        lead = (f'根拠は、「<a href="mind-state-words.html#msw-word-{ref}" data-peek-remote>{rw["title"]}</a>」'
                "の表の、同じ段階の行の記述です。")
        if extra:
            extra = ["次の段階の行は、その表の同じ行と違う記述も根拠にしています。", ""] + extra
    return lead, "\n".join(lines), "\n".join(extra)


def _notes(w):
    out = list(w.get("notes", []))
    f = TXT[w["lang"]]["features"]
    if f:
        out.append(f.format(u=FEATURES_URL))
    return out


def word_md(wid, data):
    """各ページ：表を開いて置き、特記事項はすぐ下の畳みに置く"""
    w = {x["id"]: x for x in data["words"]}[wid]
    lead, table, extra = word_block(wid, data)
    out = ([lead, ""] if lead else []) + ['<div class="tablefit ks-stack">', "", table, "", "</div>", ""]
    if extra:
        out += [extra, ""]
    notes = _notes(w)
    if notes:
        out += [f"<details><summary>{TXT[w['lang']]['notes'].format(title=w['title'])}</summary>", ""]
        for n in notes:
            out += [n, ""]
        out += ["</details>"]
    return "\n".join(out)


ASPECTS = [("other", "自分と他人", "Self and others"), ("emotion", "感情", "Feelings"),
           ("time", "先の時間", "Time"), ("rules", "規則や正しさ", "Rules and rightness"),
           ("control", "統制と不確かさ", "Control and uncertainty"), ("fear", "不安・おそれ", "Anxiety and fear"),
           ("defense", "防衛", "Defenses"), ("org", "組織", "Organizations")]


def _pp(page):
    return ("pp." if re.search(r"[–・,]", page) else "p.") + page


def _compose(ids, data, lang):
    """記述の文だけから組む。頁が同じ記述が続くときは、頁を終わりに一度だけ書く"""
    items = {it["id"]: it for it in data["items"]}
    sep = "。" if lang == "ja" else ". "
    groups = []
    for i in ids:
        it = items[i]
        text = it.get(lang)
        if not text:
            raise ValueError(f"記述 {i} に {lang} の文が無い")
        key = (it["source"], it["page"])
        if groups and groups[-1][:2] == key:
            groups[-1][2].append(text)
        else:
            groups.append((*key, [text]))
    parts = []
    for source, page, texts in groups:
        short = data["sources"][source]["short"] if lang == "ja" else data["sources"][source].get("short_en", "")
        ref = (short + " " if short else "") + _pp(page)
        parts.append(sep.join(texts) + (f"（{ref}）" if lang == "ja" else f" ({ref})"))
    return sep.join(parts)


def _aspect(i, items):
    a = items[i]["aspect"]
    if a not in {k for k, _, _ in ASPECTS}:
        raise ValueError(f"記述 {i} の面 {a} が ASPECTS に無い")
    return a


def basis_cell(ids, data, lang):
    """根拠の列：結んだ記述を面ごとに分け、面の名を添えて、記述の文だけで組む（段階の特徴と同じ文）"""
    items = {it["id"]: it for it in data["items"]}
    out = []
    for key, ja, en in ASPECTS:
        g = [i for i in ids if _aspect(i, items) == key]
        if g:
            out.append((ja if lang == "ja" else en) + ("：" if lang == "ja" else ": ") + _compose(g, data, lang))
    return ("。" if lang == "ja" else ". ").join(out)


def features_md(data):
    """段階の特徴。記述（items）を段階ごとに、面ごとの箇条で全部並べる。表にしない（面が八つあり、
    表では列が細くて読みにくい。2026-12-05・pjdhiro）。小窓で呼べるよう id を持つ囲みに入れる"""
    items = data["items"]
    out = []
    n = 0
    for st in data["stages"]:
        out += [f'<p class="stage-features__stage"><strong>{st["ja"]}</strong></p>', ""]
        for key, ja, _ in ASPECTS:
            g = sorted([i for i in items if i["stage"] == st["id"] and i["aspect"] == key],
                       key=lambda i: int(re.split(r"[–・,]", i["page"])[0]))
            n += len(g)
            if g:
                out.append(f"- {ja}：{_compose([i['id'] for i in g], data, 'ja')}")
            elif key == "fear" and st.get("note"):
                out.append(f"- {ja}：{st['note']}")
        out.append("")
    if n != len(items):
        raise ValueError(f"段階の特徴の記述の数 {n} が、JSON の記述の数 {len(items)} と合わない")
    return "\n".join([f'<div id="stage-features" data-peek-title="{data["features"]["title"]}">', "",
                      *out, "</div>"])


def summary_md(data):
    """まとめのページ：日本語の言葉の表を、言葉ごとに畳んで並べる（表と特記事項。各ページと同じ形）"""
    out = []
    for w in data["words"]:
        if w["lang"] != "ja" or w.get("summary") is False:
            continue  # 英語版の表と、言葉でない表（進め方の部品の組み方。summary: false）は、まとめに出さない
        out += [f"<details><summary>{w['title']}</summary>", "",
                f'<div id="msw-word-{w["id"]}" data-peek-title="{w["title"]}">', "",
                TXT["ja"]["page"].format(t=_page_title(w["page"]), p=w["page"]), ""]
        lead, table, extra = word_block(w["id"], data)
        out += ([lead, ""] if lead else []) + ['<div class="tablefit ks-stack">', "", table, "", "</div>", ""]
        if extra:
            out += [extra, ""]
        for n in _notes(w):
            out += [n, ""]
        out += ["</div>", "", "</details>", ""]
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
