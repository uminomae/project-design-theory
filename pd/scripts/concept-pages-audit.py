"""概念ページの穴の表（concept-pages.json）の auto を、正本 md から作り直す・数える（#248・2026-12-07）。

部品の正本は concept-page-format.json。部品ごとに、正本 md の <!--CP:部品の id--> を先に見て（印のすぐ下が「該当無し」なら na）、
無ければ detect（label・畳みの題・見出し・今ある印）で拾う。拾えれば yes、拾えなければ no。detect は目安で、部分的（partial）や
該当無し（na）の判断は override に手で書く（override が auto より先）。type が concept のページだけを見る。

  python3 -I pd/scripts/concept-pages-audit.py            # ページごとの穴（必ず置く部品が無い・部分的）と、食い違いの一覧
  python3 -I pd/scripts/concept-pages-audit.py --write    # auto を作り直して concept-pages.json に書く
  python3 -I pd/scripts/concept-pages-audit.py --count    # 一行で数だけ（check.sh の知らせ。止めない）
  python3 -I pd/scripts/concept-pages-audit.py --check    # auto が古い・食い違いがあれば 1 で終わる（手で回す）

食い違いとして見るもの：words の語が mind-state-words.json に無い・その語の page がこのページでない・md の WORD-TABLE の語が
words に無い・<!--FIGURE:id--> が concept-figures.json に無いか別のページの図・override の部品や値が様式に無い。
必ず置くかは部品の required で決め、required_by_kind があれば、ページのナレッジタイプ（html の pd-knowledge-type）の値で上書きする（自作ライブラリの「これまでどう言われてきたか」は要るときだけ。設計書 DESIGN-page-kinds.md §8.5・2026-12-17）。
定義の置き場：一旦の定義の章が、本論のほかの部品より前にあるかを見て、前に無いページを知らせる（concept-pages.md §3・2026-12-26。止めない）。
"""
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
ROOT = PD.parent
DIR = PD / "knowledge/research/concept-pages"
FORMAT = DIR / "concept-page-format.json"
PAGES = DIR / "concept-pages.json"
FIGURES = DIR / "concept-figures.json"
WORDS = PD / "knowledge/research/mind-state-words/mind-state-words.json"
VALUES = {"yes", "partial", "no", "na"}


def _load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def detect(md, part):
    """部品が md にあるか：yes・no・na（印の下に「該当無し」）"""
    m = re.search(r"<!--CP:" + re.escape(part["id"]) + r"-->", md)
    if m:
        after = md[m.end():]
        nxt = re.search(r"^#{1,3} ", after, re.M)
        chunk = after[: nxt.start()] if nxt else after
        chunk = re.sub(r"<!--.*?-->", "", chunk, flags=re.S).strip()
        return "na" if chunk.startswith("該当無し") or chunk.startswith("<p>該当無し") else "yes"
    d = part.get("detect", {})
    for lab in d.get("label", []):
        if re.search(r'reader-lead__label">' + re.escape(lab) + r"</span>", md):
            return "yes"
    sums = re.findall(r"<summary>(.*?)</summary>", md, flags=re.S)
    for rx in d.get("summary", []):
        if any(re.search(rx, re.sub(r"<[^>]+>", "", s).strip()) for s in sums):
            return "yes"
    heads = re.findall(r"^#{2,3} (.+)$", md, flags=re.M)
    for rx in d.get("heading", []):
        if any(re.search(rx, h) for h in heads):
            return "yes"
    for rx in d.get("marker", []):
        if re.search(rx, md):
            return "yes"
    for rx in d.get("line", []):
        if re.search(rx, md, flags=re.M):
            return "yes"
    return "no"


def before_definition(md, parts):
    """一旦の定義より前に置かれている、本論の部品の名（CP の印で見る）。定義は、印が無ければ、冒頭の札か見出しの所で拾う。拾えなければ None"""
    d = next(p for p in parts if p["id"] == "definition")
    m = re.search(r"<!--CP:definition-->", md)
    if not m:
        rx = [r'reader-lead__label">' + re.escape(x) + r"</span>" for x in d["detect"].get("label", [])]
        rx += [r"^#{2,3} .*(?:" + x + ")" for x in d["detect"].get("heading", [])]
        found = [f for f in (re.search(x, md, re.M) for x in rx) if f]
        if not found:
            return None
        m = min(found, key=lambda f: f.start())
    ids = re.findall(r"<!--CP:([a-z0-9-]+)-->", md[: m.start()])
    return [p["ja"] for p in parts if p["section"] == "body" and p["id"] in ids]


def _kind(pg):
    """ページのナレッジタイプ（公開の html の pd-knowledge-type）。部品の required_by_kind で、必ず置くかを種類ごとに変える"""
    if not pg.get("html"):
        return None
    html = ROOT / pg["html"]
    if not html.is_file():
        return None
    m = re.search(r'<meta name="pd-knowledge-type" content="([^"]+)"', html.read_text(encoding="utf-8"))
    return m.group(1) if m else None


def audit():
    fmt, data, figs, words = _load(FORMAT), _load(PAGES), _load(FIGURES), _load(WORDS)
    parts = sorted(fmt["parts"], key=lambda p: p["order"])
    part_ids = {p["id"] for p in parts}
    word_page = {w["id"]: w["page"] for w in words["words"]}
    fig_page = {f["id"]: f.get("page") for f in figs["figures"]}
    rows, stale, problems, late = [], [], [], []
    for pg in data["pages"]:
        pid = pg["id"]
        for k, v in pg.get("override", {}).items():
            if k not in part_ids:
                problems.append(f"{pid}：override の部品 {k} が様式に無い")
            elif v.get("value") not in VALUES:
                problems.append(f"{pid}：override の {k} の値 {v.get('value')!r} は yes・partial・no・na のどれでもない")
        if pg.get("type") != "concept":
            continue
        src = ROOT / pg["src"]
        if not src.exists():
            problems.append(f"{pid}：正本 {pg['src']} が無い")
            continue
        md = src.read_text(encoding="utf-8")
        auto = {p["id"]: detect(md, p) for p in parts}
        if auto != pg.get("auto"):
            stale.append(pid)
        pg["_auto"] = auto
        for w in pg.get("words", []):
            if w not in word_page:
                problems.append(f"{pid}：words の {w} が mind-state-words.json に無い")
            elif word_page[w] != pid:
                problems.append(f"{pid}：words の {w} は {word_page[w]} のページの表")
        for w in re.findall(r"<!--WORD-TABLE:([a-z0-9-]+)-->", md):
            if w not in pg.get("words", []):
                problems.append(f"{pid}：md の WORD-TABLE:{w} が words に無い")
        for f in re.findall(r"<!--FIGURE:([a-z0-9-]+)-->", md):
            if f not in fig_page:
                problems.append(f"{pid}：md の FIGURE:{f} が concept-figures.json に無い")
            elif fig_page[f] != pid:
                problems.append(f"{pid}：md の FIGURE:{f} は {fig_page[f]} のページの図")
        front = before_definition(md, parts)
        if front:
            late.append((pg["title"], front))
        eff = {k: pg.get("override", {}).get(k, {}).get("value", v) for k, v in auto.items()}
        kind = _kind(pg)
        if kind is None and pg.get("html"):
            problems.append(f"{pid}：{pg.get('html')} にナレッジタイプの印が無い")
        must = [p for p in parts if p.get("required_by_kind", {}).get(kind, p["required"]) == "must"]
        missing = [p["ja"] for p in must if eff[p["id"]] == "no"]
        partial = [p["ja"] for p in must if eff[p["id"]] == "partial"]
        rows.append((pg["title"], missing, partial))
    # 穴の表にまだ足していないページ（Love駆動開発の子のページなど）も、定義の章の印を持てば順だけは見る
    known = {pg["src"] for pg in data["pages"]}
    for src in sorted((PD / "knowledge/research").glob("**/READER-*.md")):
        md = src.read_text(encoding="utf-8")
        if str(src.relative_to(ROOT)) in known or "<!--CP:definition-->" not in md:
            continue
        front = before_definition(md, parts)
        if front:
            late.append((f"{src.name}（穴の表に無いページ）", front))
    return data, rows, stale, problems, late


def _dump(data):
    """ページ一つを数行に収めて書く（auto は一行、override は部品ごとに一行）"""
    j = lambda x: json.dumps(x, ensure_ascii=False)
    head = {k: v for k, v in data.items() if k != "pages"}
    out = ["{"]
    for k, v in head.items():
        out.append(f"  {j(k)}: {j(v)},")
    out.append('  "pages": [')
    pages = []
    for pg in data["pages"]:
        lines = ["    {"]
        fields = []
        for k, v in pg.items():
            if k.startswith("_"):
                continue
            if k == "override" and v:
                inner = ",\n".join(f"        {j(pk)}: {j(pv)}" for pk, pv in v.items())
                fields.append(f'      "override": {{\n{inner}\n      }}')
            else:
                fields.append(f"      {j(k)}: {j(v)}")
        lines.append(",\n".join(fields))
        lines.append("    }")
        pages.append("\n".join(lines))
    out.append(",\n".join(pages))
    out += ["  ]", "}"]
    return "\n".join(out) + "\n"


def main():
    data, rows, stale, problems, late = audit()
    holes = sum(len(m) for _, m, _ in rows)
    parts_n = sum(len(p) for _, _, p in rows)
    if "--write" in sys.argv:
        for pg in data["pages"]:
            if "_auto" in pg:
                pg["auto"] = pg.pop("_auto")
        PAGES.write_text(_dump(data), encoding="utf-8")
        print(f"auto を作り直した（{len(rows)} ページ）")
        stale = []
    if "--count" in sys.argv:
        print(f"必ず置く部品の穴 {holes} か所・部分的 {parts_n} か所（{len(rows)} ページ）。"
              f"定義が本論の頭に無いページ {len(late)}・auto が古いページ {len(stale)}・食い違い {len(problems)}"
              + ("（auto の作り直し：python3 -I pd/scripts/concept-pages-audit.py --write）" if stale else ""))
        return 0
    if "--write" not in sys.argv:
        for title, missing, partial in rows:
            if missing or partial:
                print(f"{title}：無い {len(missing)}（{'・'.join(missing)}）" + (f"／部分的 {'・'.join(partial)}" if partial else ""))
        print(f"\n必ず置く部品の穴 {holes} か所・部分的 {parts_n} か所（{len(rows)} ページ）")
    for title, front in late:
        print(f"定義が本論の頭に無い：{title}（前にある章：{'・'.join(front)}）")
    if stale:
        print(f"auto が古いページ：{'・'.join(stale)}（--write で作り直す）")
    for p in problems:
        print(f"食い違い：{p}")
    return 1 if "--check" in sys.argv and (stale or problems) else 0


if __name__ == "__main__":
    sys.exit(main())
