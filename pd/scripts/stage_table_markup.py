"""段階の表を、一つの JSON（心の状態で言葉はどう誤解されるのか・#236）から正本 MD に差し込む。

印は三つ（2026-12-05・pjdhiro「JSON で集中的に管理したい」）：
- <!--WORD-TABLE:id-->：言葉ごとの表（words[id]）。「段階 | 根拠にした原典の記述 | 受け取られ方（推測）」の三列で、
  行ごとに根拠と推測を一対にする。表を包む div と、特記事項（notes）の畳みも、ここで組む。
- <!--STAGE-FEATURES-->：段階の特徴（features。段階ごとに面の箇条で並べ、段階ごとに閉じた畳みにする）。本文に置くのはまとめのページの
  一か所だけで、ほかからは小窓（stage-descriptions.html#stage-features。2026-12-19 に心の状態の言葉から一枚に分けた）で呼ぶ。段階へは #stage-features-<段階の id> で跳べる。
- <!--MIND-STATE-SUMMARY-->：まとめのページ。日本語の言葉の表を、言葉ごとに畳んで並べる（表と特記事項）。
  英語版は <!--MIND-STATE-SUMMARY-EN-->。英語版の表のある言葉だけを並べ、畳みの id は日本語版と同じにする（2027-01-01）。
- <!--STAGE-TABLE:名前-->：推測の無い段階の表（tables[名前]）。表を包む div は正本 MD の側に書く。
  やり方のページの「どう読まれるか」の表（tables[method-…]・列は推測）も同じ印で置く（2026-12-23）。
- <!--WORD-PEEK:id-->・<!--WORD-PEEKS:id,id-->（2026-12-07・Love駆動開発）：まとめのページの言葉の表を小窓で開くリンク。
  PEEKS は箇条にして、まとめのページへのリンクを添える。題は JSON の title から取る。
- 段階の受け取られ方の章（日本語の言葉の表、または <!--CP:stage-reception-->）には、章ごとに一度、一覧（まとめのページ）へ
  飛ぶ一文を組む（LIST_LINK・2026-12-10）。正本 md に手で書かない。
まとめのページの並べ替え（2026-12-07）：畳みに読み（yomi）・最終更新（rendered/word-<id>.md の git の履歴）・載っているページ
（WORD-TABLE と WORD-PEEK の印を正本 md から拾う）・概念ページ（concept-pages.json の words）を持たせる。

セルの組み方（2026-12-05・pjdhiro「記述の文に一つにする」）：
- 段階の特徴と、言葉の表の根拠の列は、items の番号・見出し（label・label_en）・頁だけから組む。原典の記述の訳文や写しは
  載せない（原典の表紙に、許可なく配布・翻訳しないとあるため・2026-12-25）。段階の特徴は、段階ごとに Claude の文の
  短い要約（stages の summary）を置き、見出しと頁を面ごとに全部並べ、数が合わなければ止める。
- 面の並びと名は ASPECTS。根拠の列は、結んだ記述を面ごとに分け、面の名を添える。
- 頁が同じ記述が続くときは、頁を終わりに一度だけ書く（「A、B（p.34）」）。
- 推測の無い表（tables）は、これまでの組み方（_cell_items）のまま。
"""
import html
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


def _cell_items(cell, data, end, stage_note, where="", check_pages=True, lang="ja"):
    label = "label" if lang == "ja" else "label_en"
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
            groups[-1][2].append(it[label])
        else:
            groups.append((*key, [it[label]]))
    if not groups:
        return (stage_note or "") + end
    parts = []
    for source, page, texts in groups:
        short = data["sources"][source]["short"]
        pp = "pp." if re.search(r"[–・,]", page) else "p."
        if lang == "ja":
            parts.append("、".join(texts) + f"（{short + ' ' if short else ''}{pp}{page}）")
        else:
            parts.append("; ".join(texts) + f" ({pp}{page})")
    return ("、" if lang == "ja" else "; ").join(parts) + end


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
                if col.get("form") == "no":  # 番号を添えた短い名（「専門家（3/4）」）。やり方のページの表
                    label = f'{st.get("short", st["ja"])}（{st["no"]}）'
                if check == "label":
                    # 段階の欄に頁を書く表（不安とは）：結んだ記述の頁が、欄の頁の中に入っているか
                    _check_within(label, [items[i]["page"] for c in spec["columns"] if c["type"] == "items"
                                          for i in _ids(row.get(c["key"], []))], where)
                cells.append(label)
            elif col["type"] == "items":
                note = st.get("note") if col["key"] == "fear" else None
                cells.append(_cell_items(row.get(col["key"], []), data, end, note, where,
                                         check_pages=(check == "cell"), lang="en" if name.endswith("-en") else "ja"))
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
SUMMARY_EN = "<!--MIND-STATE-SUMMARY-EN-->"  # 英語版（2027-01-01）


def _unquote(t):
    """頭の title: を "…" で包んだ正本の、包みだけを外す"""
    return t[1:-1].replace('\\"', '"') if len(t) > 1 and t[0] == t[-1] == '"' else t


def _page_title(page):
    """読み物の題は、正本 md の頭の「# 題」から取る（ここに題を写さない）"""
    p = DATA.parents[1] / page / f"READER-{page}.md"
    if not p.exists():
        # 正本の名がフォルダの名と違うページ（内発的動機の誤解など）
        p = next(DATA.parents[1].glob(f"*/READER-{page}.md"), p)
    text = p.read_text(encoding="utf-8")
    m = re.search(r"^# (.+)$", text, re.M) if not text.startswith("---") else re.search(r"^title: (.+?)(?: — 読み物)?$", text, re.M)
    return _unquote(m.group(1).strip()) if m else page


FEATURES = "<!--STAGE-FEATURES-->"
FEATURES_EN = "<!--STAGE-FEATURES-EN-->"  # 英語版（2026-12-29）
WORD = re.compile(r"<!--WORD-TABLE:([a-z0-9-]+)-->")
FEATURES_URL = "stage-descriptions.html#stage-features"
COMMON_NOTE = "段階の上下は、優劣ではありません"
COMMON_NOTE_EN = "The order of the stages is not a ranking of better and worse"

TXT = {
    "ja": {"stage": "段階", "notes": "詳しく — {title}の表について", "page": "「[{t}]({p}.html)」の表です。",
           "compact_reading": ("（推測）", "と例（推測）"), "page_ref": "（{}）", "example": "。<br>例：", "stages": "stage-descriptions.html",
           "compact_note": "根拠の列は、記述に付けた見出しと、原典の頁です。押すと、その段階の短い要約と見出しの一覧が小窓で開きます。例は、場面を思い描くために Claude が作ったもので、これも推測です。",
           "features": '段階ごとの特徴（自分と他人・感情・先の時間・規則や正しさ・統制と不確かさ・不安・おそれ・防衛・組織）は、'
                       '「<a href="{u}" data-peek-remote>段階の特徴</a>」の表にまとめています。'},
    "en": {"stage": "Stage", "notes": "More — about the table of {title}", "page": "The table on [{t}]({p}.html).",
           "compact_reading": (" (inference)", ", with examples (inference)"), "page_ref": " ({})", "example": ".<br>Example: ", "stages": "stage-descriptions-en.html",
           "compact_note": "The basis column shows the headings given to the statements and the pages of the original source. Pressing one opens, in a small window, a short summary of that stage and the list of its headings. The examples were made up by Claude to help picture the scene, and they too are inference.",
           "features": None},
}


def reading_cell(text, lang):
    """推測の列：一行に二つ以上の文があれば、文を消さずにセルの中の箇条に割る（2026-12-11・pjdhiro・まとめのページの組み直し）"""
    if lang != "ja":
        return text
    parts = [x.strip() for x in re.split(r"。", text) if x.strip()]
    if len(parts) < 2:
        return text
    return '<ul class="cell-list">' + "".join(f"<li>{html.escape(x, quote=False)}</li>" for x in parts) + "</ul>"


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


def word_block(wid, data, short=False):
    """(表の前の文, 表, 表の後の文) を返す。
    short（まとめのページ）：根拠の列を面の名と頁に縮め、押すと段階の特徴のその段階を小窓で開く。
    同じページの上に段階の特徴が全文あるので、同じ記述を二度全文で出さない（2026-12-11・pjdhiro）"""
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
        bh = w["heads"]["basis"] + ("（番号と見出し）" if lang == "ja" else " (number and heading)" if short else " (short headings and pages)")
        lines = [_row([TXT[lang]["stage"], bh, w["heads"]["reading"]]), "|---|---|---|"]
    extra = []
    for row in w["rows"]:
        r = readings[row["reading"]]
        if r["word"] != wid or r["stage"] != row["stage"]:
            raise ValueError(f"reading {r['id']} は {wid} の {row['stage']} の行のものではない")
        label = _stage_label(row, stages[row["stage"]], lang)
        ids = r["basis"]["items"]
        if ref:
            lines.append(_row([label, reading_cell(r["text"], lang)]))
            if not set(ids) <= ref_basis.get(row["stage"], set()):
                # 根拠の表の同じ行に無い記述から推測した行は、根拠を表の下に書き出す
                extra.append(f"- {label}：{basis_cell(ids, data, lang)}")
        else:
            basis = basis_ref_cell(ids, row["stage"], data, lang) if lang == "ja" or short else basis_cell(ids, data, lang)
            lines.append(_row([label, basis, reading_cell(r["text"], lang)]))
    lead = ""
    if ref:
        rw = words[ref]
        lead = (f'根拠は、「<a href="mind-state-words.html#msw-word-{ref}" data-peek-remote>{rw["title"]}</a>」'
                "の表の、同じ段階の行の記述です。")
        if extra:
            extra = ["次の段階の行は、その表の同じ行と違う記述も根拠にしています。", ""] + extra
    return lead, "\n".join(lines), "\n".join(extra)


def compact_table(w, data):
    """事例の入った短い表（words[].compact。デザインパターンとは・2026-12-24）：段階 | 受け取られ方と例（推測） | 根拠。
    根拠は見出しと頁で出し、押すと、その段階の要約と見出しを小窓で開く。段階の名は、段階の特徴のその段階へ張る。
    まとめのページ（一覧）は、ほかの言葉と同じ三列のまま"""
    stages = {s["id"]: s for s in data["stages"]}
    readings = {r["id"]: r for r in data["readings"]}
    items = {it["id"]: it for it in data["items"]}
    t = TXT[w["lang"]]
    lines = [_row([t["stage"], w["heads"]["reading"].replace(*t["compact_reading"]), w["heads"]["basis"]]),
             "|---|---|---|"]
    for row in w["rows"]:
        r, sid = readings[row["reading"]], row["stage"]
        if r["word"] != w["id"] or r["stage"] != sid:
            raise ValueError(f"reading {r['id']} は {w['id']} の {sid} の行のものではない")
        basis = []
        for i in r["basis"]["items"]:
            page = items[i]["page"]
            pp = "pp." if re.search(r"[–・,]", page) else "p."
            basis.append(f'<a href="{t["stages"]}#stage-features-{sid}" data-peek-remote '
                         f'data-peek-mark="sf-{i}">{items[i]["label_en" if w["lang"] == "en" else "label"]}</a>{t["page_ref"].format(pp + page)}')
        # words[].lines：語の部分ごとに一文ずつ書いた推測は、文ごとに行を分ける（創造的心理・2026-12-28）
        text = r["text"].replace("。", "。<br>") if w.get("lines") else r["text"]
        label = _stage_label(row, stages[sid], w["lang"])
        lines.append(_row([f'<a href="{t["stages"]}#stage-features-{sid}" data-peek-remote>{label}</a>',
                           f'{text}{t["example"]}{html.escape(r["example"], quote=False)}', "<br>".join(basis)]))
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
    lead, table, extra = word_block(wid, data)
    cls = "tablefit ks-stack"
    if w.get("compact"):
        table, cls = compact_table(w, data), cls + " cases even"
    out = ([lead, ""] if lead else []) + [f'<div class="{cls}">', "", table, "", "</div>", ""]
    if extra:
        out += [extra, ""]
    notes = _notes(w)
    if w.get("compact"):
        notes.insert(0, TXT[w["lang"]]["compact_note"])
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
    return ("、" if lang == "ja" else "; ").join(_compose_parts(ids, data, lang))


def _compose_parts(ids, data, lang):
    """_compose の部品：頁ごとに、記述の文と頁を一つの句にして並べる（段階の特徴の小箇条に使う・2026-12-11）"""
    items = {it["id"]: it for it in data["items"]}
    sep = "、" if lang == "ja" else "; "
    groups = []
    for i in ids:
        it = items[i]
        text = it.get("label" if lang == "ja" else "label_en")
        if not text:
            raise ValueError(f"記述 {i} に {lang} の見出しが無い")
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
    return parts


def _aspect(i, items):
    a = items[i]["aspect"]
    if a not in {k for k, _, _ in ASPECTS}:
        raise ValueError(f"記述 {i} の面 {a} が ASPECTS に無い")
    return a


def basis_cell(ids, data, lang):
    """根拠の列：結んだ記述を面ごとに分け、面の名を添えて、見出しと頁だけで組む（段階の特徴と同じ見出し）"""
    items = {it["id"]: it for it in data["items"]}
    out = []
    for key, ja, en in ASPECTS:
        g = [i for i in ids if _aspect(i, items) == key]
        if g:
            out.append((ja if lang == "ja" else en) + ("：" if lang == "ja" else ": ") + _compose(g, data, lang))
    return ("。" if lang == "ja" else ". ").join(out)


def _stage_items(data, stage):
    """段階の特徴に並べる順（面の順、面の中は頁の順）の記述"""
    out = []
    for key, _, _ in ASPECTS:
        out += sorted([i for i in data["items"] if i["stage"] == stage and i["aspect"] == key],
                      key=lambda i: int(re.split(r"[–・,]", i["page"])[0]))
    return out


def item_numbers(data):
    """記述の番号：段階ごとに、段階の特徴に並べる順で 1 から振る（2026-12-11・pjdhiro）"""
    nums = {}
    for st in data["stages"]:
        for n, it in enumerate(_stage_items(data, st["id"]), 1):
            nums[it["id"]] = n
    return nums


def basis_ref_cell(ids, stage, data, lang):
    """まとめのページの根拠の列：記述を番号と見出しで指し、押すとその記述だけを小窓で開く。面ごとに一行
    （頁では小窓の中で探しにくいため・2026-12-11・pjdhiro）"""
    items = {it["id"]: it for it in data["items"]}
    nums = item_numbers(data)
    lis = []
    for key, ja, en in ASPECTS:
        g = sorted([i for i in ids if _aspect(i, items) == key], key=lambda i: nums[i])
        if not g:
            continue
        # 小窓には、その段階の要約と見出しの全部を出し、指した見出しに印を付ける（data-peek-mark・2026-12-25）
        ref = lambda it: " ".join(x for x in (data["sources"][it["source"]].get("short" if lang == "ja" else "short_en", ""), _pp(it["page"])) if x)
        par = "（{}）" if lang == "ja" else " ({})"
        links = ("・" if lang == "ja" else "; ").join(
            f'<a href="{TXT[lang]["stages"]}#stage-features-{stage}" data-peek-remote data-peek-mark="sf-{i}">'
            f'{nums[i]} {items[i]["label" if lang == "ja" else "label_en"]}</a>{par.format(ref(items[i]))}' for i in g)
        lis.append(f'<li><span class="cell-list__k">{ja if lang == "ja" else en}</span>{links}</li>')
    return '<ul class="cell-list cell-list--basis">' + "".join(lis) + "</ul>"


def features_md(data, lang="ja"):
    """段階の特徴。記述（items）を段階ごとに、面ごとの箇条で全部並べる。表にしない（面が八つあり、
    表では列が細くて読みにくい。2026-12-05・pjdhiro）。小窓で呼べるよう id を持つ囲みに入れる。
    段階ごとに閉じた畳み（details.acc）にし、読む人は見たい段階だけを開く（2026-12-08。開くと長すぎたため）。
    畳みの id は stage-features-<段階の id>（JSON の stages の id）で、段階へ直に跳べる。
    英語版（lang="en"・2026-12-29）も id と番号は同じで、label_en・summary_en・note_en を使う"""
    en = lang == "en"
    items = data["items"]
    out = []
    n = 0
    nums = item_numbers(data)
    for st in data["stages"]:
        prov = st["id"] in data["features"].get("provisional", {}).get("stages", [])
        tag = f' <span class="msw-tag">{"provisional" if en else "暫定"}</span>' if prov else ""
        name = st[lang]
        out += [f'<details class="acc stage-features__fold" id="stage-features-{st["id"]}" data-peek-title="{name}">'
                f'<summary>{name}{tag}</summary>', ""]
        out += [f'{st["summary_en"]} ({st["summary_pages"]})' if en else f'{st["summary"]}（{st["summary_pages"]}）', ""]
        if prov:
            out += [data["features"]["provisional"]["note_en" if en else "note"], ""]
        # 面を太字の頭にし、記述を一つずつ、番号と見出しを付けた小箇条にする。
        # 面ごとに id を持つ囲み（#sf-<段階>-<面>）に入れ、言葉の表の根拠の列は、その面の全部を小窓で開く（2026-12-11・pjdhiro）
        for key, ja, aspect_en in ASPECTS:
            label = aspect_en if en else ja
            g = [i for i in _stage_items(data, st["id"]) if i["aspect"] == key]
            n += len(g)
            if g or (key == "fear" and st.get("note")):
                out += [f'<div class="sf-aspect" id="sf-{st["id"]}-{key}" data-peek-title="{name} › {label}">', "",
                        f"- **{label}**"]
                for i in g:
                    no = nums[i["id"]]
                    text = _compose([i["id"]], data, lang)
                    text = text.replace("・", ", ") if en else text
                    out.append(f'    - <span class="sf-item" id="sf-{i["id"]}">'
                               f'<span class="sf-no">{no}</span>{text}</span>')
                if not g:
                    out.append(f"    - {st['note_en' if en else 'note']}")
                out += ["", "</div>", ""]
        out += ["", "</details>", ""]
    if n != len(items):
        raise ValueError(f"段階の特徴の記述の数 {n} が、JSON の記述の数 {len(items)} と合わない")
    return "\n".join([f'<div id="stage-features" data-peek-title="{data["features"]["title_en" if en else "title"]}">', "",
                      *out, "</div>"])


PEEK = re.compile(r"<!--WORD-PEEK:([a-z0-9-]+)-->")
PEEKS = re.compile(r"<!--WORD-PEEKS:([a-z0-9,-]+)-->")
CONCEPTS = DATA.parents[1] / "concept-pages/concept-pages.json"


def _readers():
    """正本 md（research/*/READER-<名前>.md）を、(名前, 中身) で返す。名前は公開の html の名と同じ"""
    for p in sorted(DATA.parents[1].glob("*/READER-*.md")):
        yield p.stem[len("READER-"):], p.read_text(encoding="utf-8")


def _title_of(text, name):
    m = re.search(r"^title: (.+?)(?: — 読み物)?$", text, re.M) if text.startswith("---") else None
    m = m or re.search(r"^# (.+)$", text, re.M)
    return _unquote(m.group(1).strip()) if m else name


def _where(data):
    """言葉ごとに、表を載せているページ（WORD-TABLE）と、小窓で呼んでいるページ（WORD-PEEK・WORD-PEEKS）を拾う。
    並びは名前の順。まとめのページ自身は数えない"""
    tables, peeks, titles = {}, {}, {}
    for name, text in _readers():
        if name == "mind-state-words":
            continue
        titles[name] = _title_of(text, name)
        for wid in WORD.findall(text):
            tables.setdefault(wid, []).append(name)
        found = PEEK.findall(text) + [x for m in PEEKS.findall(text) for x in m.split(",") if x]
        for wid in found:
            if name not in peeks.setdefault(wid, []):
                peeks[wid].append(name)
    return tables, peeks, titles


def _concepts():
    """言葉の id → 概念ページ（名前・題）。concept-pages.json の words から引く"""
    if not CONCEPTS.exists():
        return {}
    out = {}
    for p in json.loads(CONCEPTS.read_text(encoding="utf-8"))["pages"]:
        if p.get("type") != "concept" or not p.get("html"):
            continue
        for wid in p.get("words", []):
            out[wid] = (Path(p["html"]).stem, p["title"])
    return out


def _updated(path):
    """組んだ写しの最終更新の日付。未コミットの直しがあれば今日、無ければ git の最後の commit の日（build-reader-lp.py と同じ取り方）"""
    import subprocess
    from datetime import date
    root = DATA.parents[3]
    dirty = subprocess.run(["git", "status", "--porcelain", "--", str(path)], cwd=root,
                           capture_output=True, text=True, check=True).stdout.strip()
    if dirty:
        return date.today().isoformat()
    got = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=format:%Y-%m-%d", "--", str(path)], cwd=root,
                         capture_output=True, text=True, check=True).stdout.strip()
    return got or date.today().isoformat()


def _link(name, titles, lang="ja"):
    a = f"[{titles.get(name, name)}]({name}.html)"
    return f"「{a}」" if lang == "ja" else a


# まとめのページの決まった字（言語ごと）
MSW = {
    "ja": {"meta": "{host}・{n} 段階・最終更新 {d}", "on": "載っている", "concept": "概念ページ", "mark": "（概念ページ）",
           "peek": "小窓", "and": "・", "sep": "｜", "notes": "この表について", "common": COMMON_NOTE},
    "en": {"meta": "{host} · {n} stages · last updated {d}", "on": "On the page", "concept": "Concept page", "mark": "",
           "peek": "Small window", "and": ", ", "sep": " | ", "notes": "About this table", "common": COMMON_NOTE_EN},
}


def _yomi(w):
    """並べ替えの読み。英語は、題でなく言葉そのものの綴り"""
    return w.get("yomi") if w["lang"] == "ja" else re.sub(r"[^a-z0-9 ]", "", w["term"].lower()).strip()


def summary_md(data, used=None, lang="ja"):
    """まとめのページ：日本語の言葉の表を、言葉ごとに畳んで並べる（表と特記事項。各ページと同じ形）。
    並べ替え（2026-12-07）のために、畳みごとに読み・最終更新・載っているページ・段階の行の数・根拠の記述の数を
    data- の属性に持たせる。既定の並び（JS が無いときも）は、最終更新の新しい順。日付は rendered/word-<id>.md の履歴から取る"""
    used = [] if used is None else used
    tables, peeks, titles = _where(data)
    concepts = _concepts()
    readings = {r["id"]: r for r in data["readings"]}
    page_order = []
    entries = []
    t = MSW[lang]
    ja = {w["id"]: w for w in data["words"] if w["lang"] == "ja"}
    for w in data["words"]:
        base = w if lang == "ja" else ja.get(w["id"].removesuffix("-en"), {})
        if w["lang"] != lang or not base or base.get("summary") is False:
            continue  # ほかの言語の表と、言葉でない表（進め方の部品の組み方。summary: false）は、まとめに出さない
        if not _yomi(w):
            raise ValueError(f"言葉 {w['id']} に yomi（五十音順に使う読み）が無い")
        wid = w["id"]
        # 言葉の表の写し（各ページの WORD-TABLE と同じ中身）を置き、その履歴から最終更新の日付を取る
        _keep("word-" + wid, word_md(wid, data), used)
        updated = _updated(RENDERED / f"word-{wid}.md")
        if w["page"] not in page_order:
            page_order.append(w["page"])
        # 表を本文に載せているページ。元のページ（JSON の page）が表を載せず小窓で呼ぶだけなら、小窓の側に数える
        on = tables.get(wid, [])
        if w["page"] not in on and w["page"] not in peeks.get(wid, []):
            on = [w["page"]] + on
        basis = {i for row in w["rows"] for i in readings[row["reading"]]["basis"]["items"]}
        entries.append((updated, w, on, len(w["rows"]), len(basis)))
    # 既定は最終更新の新しい順。同じ日は五十音順
    entries.sort(key=lambda e: _yomi(e[1]))
    entries.sort(key=lambda e: e[0], reverse=True)
    out = []
    for updated, w, on, nrows, nbasis in entries:
        wid = w["id"]
        mid = wid if lang == "ja" else wid.removesuffix("-en")  # 畳みの id は、両方の言語で同じ
        host = titles.get(w["page"], _page_title(w["page"]))
        titles.setdefault(w["page"], host)
        attrs = (f'class="msw-word" data-yomi="{_yomi(w)}" data-updated="{updated}" '
                 f'data-page="{page_order.index(w["page"])}" data-page-title="{html.escape(host)}" '
                 f'data-rows="{nrows}" data-basis="{nbasis}"')
        out += [f'<details {attrs}><summary><span class="msw-head">{w["title"]}'
                f'<span class="msw-meta">{t["meta"].format(host=host, n=nrows, d=updated)}</span></span></summary>', "",
                f'<div id="msw-word-{mid}" data-peek-title="{html.escape(w["title"])}">', ""]
        # 載っているページ・小窓で開いているページを、ラベル付きの一行に（最終更新は見出しにあるので置かない・2026-12-11）
        meta = []
        concept = concepts.get(wid)
        pk = [p for p in peeks.get(wid, []) if p not in on]
        if on:
            here = t["and"].join(_link(p, titles, lang) + (t["mark"] if concept and concept[0] == p else "") for p in on)
            meta.append(f'<span class="msw-where__k">{t["on"]}</span>{here}')
        if concept and concept[0] not in on:
            meta.append(f'<span class="msw-where__k">{t["concept"]}</span>{_link(concept[0], {concept[0]: concept[1]}, lang)}')
        if pk:
            meta.append(f'<span class="msw-where__k">{t["peek"]}</span>' + t["and"].join(_link(p, titles, lang) for p in pk))
        if meta:
            out += ['<p class="msw-where">' + t["sep"].join(_md_links(m) for m in meta) + "</p>", ""]
        lead, table, extra = word_block(wid, data, short=True)
        out += ([lead, ""] if lead else []) + ['<div class="tablefit ks-stack">', "", table, "", "</div>", ""]
        if extra:
            out += [extra, ""]
        # 特記事項は閉じた畳みに。どの言葉にも出る断り（優劣でない・段階の特徴への案内）は、ページの頭に一度だけ置くので外す（2026-12-11）
        notes = [n for n in w.get("notes", []) if not n.startswith(t["common"])]
        if notes:
            out += [f'<details class="msw-notes"><summary>{t["notes"]}</summary>', ""]
            for n in notes:
                out += [n, ""]
            out += ["</details>", ""]
        out += ["</div>", "", "</details>", ""]
    return "\n".join(out)


def _md_links(s):
    """raw HTML の段落の中では md のリンクが組まれないので、[題](先) を <a> に直す"""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)


def peek_link(wid, data):
    """ほかのページから、まとめのページの言葉の表を小窓で開くリンク（題は JSON の title）"""
    w = {x["id"]: x for x in data["words"]}.get(wid)
    if not w or w["lang"] != "ja" or w.get("summary") is False:
        raise KeyError(f"小窓で開ける言葉の表が無い：{wid}（まとめのページに出る日本語の言葉だけ）")
    return f'<a href="mind-state-words.html#msw-word-{wid}" data-peek-remote>{w["title"]}</a>'


def peeks_md(ids, data):
    """WORD-PEEKS：言葉の表を小窓で開くリンクの箇条と、まとめのページへのリンク"""
    out = [f"- {peek_link(i, data)}" for i in ids.split(",") if i]
    out += ["", '同じ形の表は、ほかの言葉の分も「<a href="mind-state-words.html">心の状態で誤解される言葉の目次</a>」に'
            "まとめていて、最終更新の日付や五十音の順などで並べ替えて見られます。"]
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


# 段階の受け取られ方の章から、まとめのページ（一覧）へ飛ぶ一文（2026-12-10・pjdhiro「一覧を見たいときにすぐ飛べるように」）。
# 章ごとに一度だけ、章の最後の言葉の表のすぐ後に置く。表の無い章（工事中）は、<!--CP:stage-reception--> を手がかりに章の終わりに置く。
# 一覧に出る言葉なら、その言葉の畳み（#msw-word-<id>）へ張る。写し（rendered/word-<id>.md）には入れない（日付を進めない）。
LIST_LINK = "他の単語は、[心の状態で誤解される言葉の目次](mind-state-words.html{anchor})で見られます。"
LIST_MARK = re.compile(r"<!--MSW-LIST-LINK:([a-z0-9-]*)-->")
STAGE_CP = "<!--CP:stage-reception-->"
STAGE_HEADS = ("受け取られ", "段階によって", "段階ごと")
HEADING = re.compile(r"^(#{1,6}) +(.+)$", re.M)
SECTION = re.compile(r"^#{1,2} +", re.M)
TAIL = re.compile(r"(?:\s*<!--PART:[^>]*-->)*\s*\Z")


def _listed(w):
    return w["lang"] == "ja" and w.get("summary") is not False


def _place_list_links(md, data):
    """章（# と ## の見出しで切る）ごとに、一覧へ飛ぶ一文の印を置く。英語の表と、受け取られ方でない表
    （まとめに出さず、見出しにも受け取られ方の語が無いもの。進め方の部品の組み方など）には置かない"""
    words = {x["id"]: x for x in data["words"]}
    starts = [m.start() for m in SECTION.finditer(md)]
    bounds = list(zip([0] + starts, starts + [len(md)]))
    out = []
    for a, b in bounds:
        sec = md[a:b]
        hits = []
        for m in WORD.finditer(sec):
            w = words.get(m.group(1))
            if not w or w["lang"] != "ja":
                continue
            heads = [h.group(2) for h in HEADING.finditer(sec, 0, m.start())]
            if _listed(w) or (heads and any(k in heads[-1] or k in heads[0] for k in STAGE_HEADS)):
                hits.append(m)
        if hits:
            first = next((m.group(1) for m in hits if _listed(words[m.group(1)])), "")
            end = hits[-1].end()
            sec = sec[:end] + f"\n\n<!--MSW-LIST-LINK:{first}-->" + sec[end:]
        elif STAGE_CP in sec:
            t = TAIL.search(sec)
            sec = sec[:t.start()] + "\n\n<!--MSW-LIST-LINK:-->" + sec[t.start():]
        out.append(sec)
    return "".join(out)


def list_link(wid):
    return LIST_LINK.format(anchor=f"#msw-word-{wid}" if wid else "")


def expand(md):
    """md の印を表に置き換える。戻り値は (md, 日付を取るファイルの並び)。印が無ければ空の並び。"""
    if (not MARK.search(md) and not WORD.search(md) and SUMMARY not in md and SUMMARY_EN not in md and FEATURES not in md and FEATURES_EN not in md
            and not PEEK.search(md) and not PEEKS.search(md) and STAGE_CP not in md):
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    used = []
    md = _place_list_links(md, data)
    md = LIST_MARK.sub(lambda m: list_link(m.group(1)), md)
    if SUMMARY in md:
        md = md.replace(SUMMARY, _keep("summary", summary_md(data, used), used))
    if SUMMARY_EN in md:
        md = md.replace(SUMMARY_EN, _keep("summary-en", summary_md(data, used, "en"), used))
    # 小窓で開くリンク（2026-12-07・Love駆動開発）。中身は まとめのページにあるので、日付を取る写しは持たない
    md = PEEKS.sub(lambda m: peeks_md(m.group(1), data), md)
    md = PEEK.sub(lambda m: peek_link(m.group(1), data), md)
    if FEATURES in md:
        md = md.replace(FEATURES, _keep("stage-features", features_md(data), used))
    if FEATURES_EN in md:
        md = md.replace(FEATURES_EN, _keep("stage-features-en", features_md(data, "en"), used))
    md = WORD.sub(lambda m: _keep("word-" + m.group(1), word_md(m.group(1), data), used), md)
    return MARK.sub(lambda m: _keep(m.group(1), table_md(m.group(1), data), used), md), used
