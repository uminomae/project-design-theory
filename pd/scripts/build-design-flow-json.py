#!/usr/bin/env python3
"""デザインフローの図の JSON（pd/src/content/design-flow.json）を、正本の md から作る。

  python3 -I pd/scripts/build-design-flow-json.py          # md から JSON を書き直す（下の FLOWS の全部）
  python3 -I pd/scripts/build-design-flow-json.py --check  # JSON が md と食い違えば 1 で終わる（scripts/check.sh）

図は二枚（2026-12-09）：プロジェクトデザインのフロー（DESIGN-FLOW.md → design-flow.json）と、
同じ骨格に pjdhiro の見方を置いた素朴体験の図（NAIVE-FLOW.md → design-flow-naive.json）。
素朴体験の図は、骨格（形・矢印・リンクでない文字・viewBox）を DESIGN-FLOW.md から取り、リンクだけを自分の md に書く
（図の設定の「骨格」。2026-12-10。二枚で違うのはリンクだけ）。

正本：pd/knowledge/research/home-flow-map/DESIGN-FLOW.md（2026-12-09。pjdhiro の判断で、git に入る md を正本にした）。
流れ：md → この script → design-flow.json → pd/scripts/build-design-flow-static.mjs（HOME・概論・独立ページの静的な写し）
      → pd/src/ui/design-flow.js（画面で描く）。手元の作業ページ dialogues/2026-12-09-flow-merge-map.html も JSON から作り直す。
md の書き方は、md の頭の「書き方」の節。表の列の名は下の COLS と同じにする。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# 図の説明文（読み上げ用の説明も）の正本は一つの JSON（2026-12-25）
NOTES = json.loads((ROOT / "src/content/figure-notes.json").read_text(encoding="utf-8"))
FLOWS = [
    (ROOT / "knowledge/research/home-flow-map/DESIGN-FLOW.md", ROOT / "src/content/design-flow.json"),
    (ROOT / "knowledge/research/home-flow-map/NAIVE-FLOW.md", ROOT / "src/content/design-flow-naive.json"),
]

ABOUT = ("デザインフローの図。正本は pd/knowledge/research/home-flow-map/{md} で、この JSON は "
         "pd/scripts/build-design-flow-json.py が作る（手で直さない）。描くのは pd/src/ui/design-flow.js。"
         "呼び方：<div data-design-flow{attr}></div> と <script type=\"module\" src=\"(site root)/src/ui/design-flow.js\"></script>。"
         "href はサイトの根（pd/）から見た行き先。hrefEn は英語の画面の行き先で、英語版（-en.html）があるページだけに付く。q は小窓に出す pjdhiro の言葉、ql はその札。")

# 表の列の名 → JSON の鍵。数の列は int にする。
SHAPE_COLS = {"形": "t", "役": "role", "x": "x", "y": "y", "w": "w", "h": "h", "rx": "rx", "cx": "cx", "cy": "cy", "r": "r"}
ARROW_COLS = {"道筋": "d", "太さ": "w", "注": "_"}
TEXT_COLS = {"x": "x", "xEn": "xEn", "y": "y", "字": "s", "英字": "sEn", "太さ": "w", "寄せ": "a", "淡さ": "o",
             "役": "role", "行き先": "href", "日本語": "ja", "英語": "en", "見出し": "ql", "言葉": "q", "鍵": "key"}
TEXT_ORDER = ["x", "xEn", "y", "s", "sEn", "w", "a", "o", "role", "key", "href", "hrefEn", "ja", "en", "ql", "q"]
SHAPE_ORDER = ["t", "role", "x", "y", "w", "h", "rx", "cx", "cy", "r"]
ARROW_ORDER = ["d", "w", "_"]
NUM = {"x", "y", "w", "h", "rx", "cx", "cy", "r", "xEn", "s", "sEn"}


def num(v):
    f = float(v)
    return int(f) if f.is_integer() else f


def tables(lines):
    """md の行から、表を一つずつ（見出し・行の辞書の並び）返す"""
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                rows.append(dict(zip(head, cells)))
                j += 1
            out.append((i, head, rows))
            i = j
        else:
            i += 1
    return out


def section(text, name):
    m = re.search(r"^## " + re.escape(name) + r"\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        sys.exit(f"build-design-flow-json: md に「## {name}」が無い")
    return m.group(1)


def href_en(href):
    """英語版のページがあれば、その行き先を返す。節の id が英語版に無ければ、ページの頭へ"""
    page, _, frag = href.partition("#")
    to = page[:-len(".html")] + "-en.html"
    en = (ROOT.parent if page.startswith("cs/") else ROOT) / to  # cs の読み物は repo の根の下にある
    if not page.endswith(".html") or page.endswith("-en.html") or not en.is_file():
        return None
    has = frag and f'id="{frag}"' in en.read_text(encoding="utf-8")
    return to + (f"#{frag}" if has else "")


def conv(row, cols, order, numeric_w):
    item = {}
    for col, key in cols.items():
        v = row.get(col, "")
        v = v.replace("`", "")
        if v == "":
            continue
        if key in NUM and not (key == "w" and not numeric_w):
            v = num(v)
        elif key == "w":
            v = num(v)
        elif key == "o":
            v = float(v)
        item[key] = v
    if "href" in item and href_en(item["href"]):
        item["hrefEn"] = href_en(item["href"])
    return {k: item[k] for k in order if k in item}


def build(md):
    text = md.read_text(encoding="utf-8")
    meta = {}
    for line in section(text, "図の設定").splitlines():
        m = re.match(r"^- (\S+)：(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    base = None
    if "骨格" in meta:
        # 骨格（形・矢印・リンクでない文字・viewBox）は別の md から取る。リンクだけをこの md に書く（2026-12-10）
        base, base_groups = build(md.parent / meta["骨格"])
        drop = {v.strip() for v in meta.get("骨格から外す文字", "").split("・") if v.strip()}
    data = {
        "_about": ABOUT.format(md=md.name, attr='="naive"' if "NAIVE" in md.name else ""),
        "viewBox": base["viewBox"] if base else [num(v) for v in meta["viewBox"].split()],
        "minWidth": base["minWidth"] if base else num(meta["minWidth"]),
        "title": {"ja": meta["題（日本語）"], "en": meta["題（英語）"]},
        "desc": NOTES["naive" if "NAIVE" in md.name else "flow"]["desc"],
        "shapes": [], "arrows": [], "texts": [],
    }
    if "下地の淡さ" in meta:
        # 前景と下地（2026-12-13）：骨格（形・矢印・リンクでない文字）を淡くし、リンクの札を前景の色で上に出す。
        # 書かない図（プロジェクトデザインのフロー）は今までどおりに描く
        data["focus"] = {"base": float(meta["下地の淡さ"]), "baseText": float(meta.get("下地の文字の淡さ", meta["下地の淡さ"]))}
    groups = []
    if base:
        data["shapes"], data["arrows"] = base["shapes"], base["arrows"]
        for g in base_groups:
            g = [o for o in g if "href" not in o and o["ja"] not in drop]
            if g:
                groups.append(g)
    else:
        for _, _, rows in tables(section(text, "形").splitlines()):
            data["shapes"] += [conv(r, SHAPE_COLS, SHAPE_ORDER, True) for r in rows]
        for _, _, rows in tables(section(text, "矢印").splitlines()):
            data["arrows"] += [conv(r, ARROW_COLS, ARROW_ORDER, True) for r in rows]
    for _, _, rows in tables(section(text, "文字とリンク").splitlines()):
        groups.append([conv(r, TEXT_COLS, TEXT_ORDER, True) for r in rows])
    return data, groups


def dump(data, groups):
    """今までの JSON と同じ形（一つの部品を一行、文字の組のあいだに空き行）で書く"""
    one = lambda o: json.dumps(o, ensure_ascii=False, separators=(", ", ": ")).replace("{", "{ ", 1)[:-1] + " }"
    L = ["{"]
    L.append('  "_about": ' + json.dumps(data["_about"], ensure_ascii=False) + ",")
    L.append('  "viewBox": ' + json.dumps(data["viewBox"], separators=(", ", ": ")) + ",")
    L.append('  "minWidth": ' + json.dumps(data["minWidth"]) + ",")
    L.append('  "title": ' + one(data["title"]) + ",")
    L.append('  "desc": {')
    L.append('    "ja": ' + json.dumps(data["desc"]["ja"], ensure_ascii=False) + ",")
    L.append('    "en": ' + json.dumps(data["desc"]["en"], ensure_ascii=False))
    L.append("  },")
    if "focus" in data:
        L.append('  "focus": ' + one(data["focus"]) + ",")
    for key in ("shapes", "arrows"):
        L.append(f'  "{key}": [')
        L += ["    " + one(o) + ("," if i < len(data[key]) - 1 else "") for i, o in enumerate(data[key])]
        L.append("  ],")
    L.append('  "texts": [')
    flat = [o for g in groups for o in g]
    n = 0
    for gi, g in enumerate(groups):
        if gi:
            L.append("")
        for o in g:
            n += 1
            L.append("    " + one(o) + ("," if n < len(flat) else ""))
    L.append("  ]")
    L.append("}")
    return "\n".join(L) + "\n"


def main():
    bad = False
    for md, out_path in FLOWS:
        data, groups = build(md)
        data["texts"] = [o for g in groups for o in g]
        out = dump(data, groups)
        json.loads(out)
        if "--check" in sys.argv:
            if not out_path.exists() or out_path.read_text(encoding="utf-8") != out:
                print(f"{out_path.name} が正本の {md.name}・figure-notes.json と食い違う：python3 -I pd/scripts/build-design-flow-json.py で作り直す")
                bad = True
            else:
                print(f"OK: {out_path.name} は {md.name}・figure-notes.json と合う")
            continue
        out_path.write_text(out, encoding="utf-8")
        print(f"WROTE: {out_path.relative_to(ROOT.parent)}（形 {len(data['shapes'])}・矢印 {len(data['arrows'])}・文字 {len(data['texts'])}）")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
