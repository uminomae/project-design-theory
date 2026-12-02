"""段階の表を、一つの JSON（心の状態で言葉はどう誤解されるのか・#236）から正本 MD に差し込む。

正本 MD の <!--STAGE-TABLE:名前--> を、JSON の tables[名前] から組んだ GFM の表に置き換える。
表を包む <div class="tablefit ks-stack"> などは正本 MD の側に書く（印の前後）。

セルの組み方（items の列）：
- 原典の記述を、表の指定の順に並べる。見出し（主な不安・抑うつ・おそれ など）と頁が同じ記述が続くときは、
  見出しを頭に一度だけ、頁を終わりに一度だけ書く（「主な不安：A。B（p.34）」）。
- 見出しの無い本文の記述（heading が null）は、見出しを付けずに書く。
- 頁は「（p.27）」、範囲は「（pp.36–37）」。既定でない出典は、その短い名を添える（「（オファロン p.30）」）。
- 記述の無いセルは、段階の note（「原典は、この段階の主な不安を挙げていない」）を書く。
- 表の end（「。」か空）を、セルの終わりに付ける。
"""
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "knowledge/research/mind-state-words/mind-state-words.json"
MARK = re.compile(r"<!--STAGE-TABLE:([a-z0-9-]+)-->")


def _cell_items(ids, data, end, stage_note):
    items = {it["id"]: it for it in data["items"]}
    groups = []  # [(heading, source, page, [texts])]
    for i in ids:
        it = items[i]  # 無い id は KeyError で止める
        key = (it["heading"], it["source"], it["page"])
        if groups and groups[-1][:3] == key:
            groups[-1][3].append(it["ja"])
        else:
            groups.append((*key, [it["ja"]]))
    if not groups:
        return (stage_note or "") + end
    parts = []
    for heading, source, page, texts in groups:
        short = data["sources"][source]["short"]
        pp = "pp." if re.search(r"[–・,]", page) else "p."
        ref = f"（{short + ' ' if short else ''}{pp}{page}）"
        body = "。".join(texts) + ref
        parts.append(f"{heading}：{body}" if heading else body)
    return "。".join(parts) + end


def table_md(name, data):
    spec = data["tables"][name]
    stages = {s["id"]: s for s in data["stages"]}
    readings = {r["id"]: r for r in data["readings"]}
    end = spec.get("end", "")
    lines = ["| " + " | ".join(c["head"] for c in spec["columns"]) + " |",
             "|" + "---|" * len(spec["columns"])]
    for row in spec["rows"]:
        st = stages[row["stage"]]
        cells = []
        for col in spec["columns"]:
            if col["type"] == "stage":
                cells.append(row.get("label", st["ja"]))
            elif col["type"] == "items":
                note = st.get("note") if col["key"] == "fear" else None
                cells.append(_cell_items(row.get(col["key"], []), data, end, note))
            elif col["type"] == "reading":
                r = readings[row["reading"]]
                if r["page"] != name or r["stage"] != row["stage"]:
                    raise ValueError(f"reading {r['id']} は {name} の {row['stage']} の行のものではない")
                cells.append(r["ja"])
            else:
                raise ValueError(f"unknown column type {col['type']!r}")
        for c in cells:
            if "|" in c or "\n" in c:
                raise ValueError(f"セルに | か改行がある：{c}")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def expand(md):
    """md の印を表に置き換える。戻り値は (md, 使ったか)。"""
    if not MARK.search(md):
        return md, False
    data = json.loads(DATA.read_text(encoding="utf-8"))
    return MARK.sub(lambda m: table_md(m.group(1), data), md), True
