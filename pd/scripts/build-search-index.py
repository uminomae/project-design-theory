#!/usr/bin/env python3
"""サイト内検索の索引を作る（pd/src/content/search-index.json）。

決まり（2026-12-10）：HOME の「サイト内を探す」の窓（pd/src/ui/site-find.js）が、この索引をブラウザで部分一致で引く。
- 土台はページの概要（pd/scripts/build-page-summaries.py と同じ取り出し）。題と概要に、章と節の見出しを足す。
- 見出しは、読み物の章（details.sec の summary）と、id の付いた h2・h3。id があれば、結果からその見出しへ飛べる。
  機械向けの要約（#llm-summary）と、出典・詳しくの畳み（details.acc）は入れない。
- 日本語のページ（reader/*.html）と兄弟の探究の頭（as/・cs/・ks/）は lang "ja"、英語のページ（reader/*-en.html）は lang "en"。
- 字だけを取り、HTML は持ち込まない。手で直さない。
再生成：python3 -I pd/scripts/build-search-index.py（pd/scripts/build-reader-lp.py の終わりでも回る。新しいページは自動で入る）
確かめ：python3 -I pd/scripts/build-search-index.py --check（scripts/check.sh。今のページと食い違えば 1 で終わる）
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parent.parent
REPO = PD.parent
OUT = PD / "src/content/search-index.json"
MAX_HEADINGS = 60
MAX_HEADING = 80
MAX_TEXT = 400

_spec = importlib.util.spec_from_file_location("build_page_summaries", PD / "scripts/build-page-summaries.py")
bps = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bps)


def headings_of(src: str) -> list[list[str]]:
    """章と節の見出しを [字, id] で出す。同じ字は一度だけ。"""
    src = re.sub(r'<div id="llm-summary".*?</div>', "", src, flags=re.S)
    src = re.sub(r"<(script|style|noscript)\b.*?</\1>", "", src, flags=re.S)
    found: list[list[str]] = []
    seen: set[str] = set()
    pat = re.compile(
        r'<details\b(?=[^>]*\bclass="[^"]*\bsec\b)[^>]*\bid="([^"]+)"[^>]*>\s*<summary[^>]*>(.*?)</summary>'
        r'|<h([23])\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\3>',
        re.S,
    )
    for m in pat.finditer(src):
        hid, raw = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(5))
        text = bps.text_of(raw)
        if not text or text in seen:
            continue
        seen.add(text)
        if len(text) > MAX_HEADING:
            text = text[: MAX_HEADING - 1].rstrip() + "…"
        found.append([text, hid])
        if len(found) >= MAX_HEADINGS:
            break
    return found


def item(key: str, path: Path, lang: str) -> dict:
    src = path.read_text(encoding="utf-8")
    summary = bps.entry(path)
    # 問いの段があれば先頭に置く（結果の一文の概要は、この字の最初の一文。site-find.js が切る）
    blocks = sorted(summary["overview"], key=lambda b: b.get("label") not in ("問い", "Question"))
    body = " ".join(b["text"] for b in blocks if b.get("text"))
    if len(body) > MAX_TEXT:
        body = body[: MAX_TEXT - 1].rstrip() + "…"
    return {
        "u": key,
        "l": lang,
        "t": re.sub(r"\s*ver\.\s*[0-9.]+.*$", "", summary["title"]),  # 題の隣の版番号は入れない
        "x": body,
        "h": headings_of(src),
    }


def collect() -> list[dict]:
    items: list[dict] = []
    for path in sorted((PD / "reader").glob("*.html")):
        if 'http-equiv="refresh"' in path.read_text(encoding="utf-8")[:4000]:
            continue  # 転送だけのページは入れない
        lang = "en" if path.name.endswith("-en.html") else "ja"
        items.append(item(f"reader/{path.name}", path, lang))
    for key, path in bps.SIBLINGS.items():
        if path.exists():
            items.append(item(key, path, "ja"))
    return [i for i in items if i["t"]]


def render() -> str:
    data = {
        "_about": "サイト内検索の索引。生成物で、手で直さない。作るのは pd/scripts/build-search-index.py。"
        " u=ページ（サイトの根から）・l=言語・t=題・x=概要（最初の一文を結果に出す）・h=見出しと id。",
        "pages": collect(),
    }
    # 一行に一ページ（差分が読めるように）。中は詰めて小さくする
    rows = ",\n".join(json.dumps(p, ensure_ascii=False, separators=(",", ":")) for p in data["pages"])
    about = json.dumps(data["_about"], ensure_ascii=False)
    return f'{{"_about":{about},\n"pages":[\n{rows}\n]}}\n'


def main() -> None:
    check = "--check" in sys.argv[1:]
    new = render()
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    count = new.count('{"u":')
    if check:
        if new != old:
            print(f"索引が今のページと食い違う：python3 -I pd/scripts/build-search-index.py で作り直す（{OUT.relative_to(REPO)}）")
            sys.exit(1)
        print(f"SAME: {OUT.relative_to(REPO)}（{count} ページ）")
        return
    if new != old:
        OUT.write_text(new, encoding="utf-8")
        print(f"WROTE: {OUT.relative_to(REPO)}（{count} ページ・{len(new.encode('utf-8')):,} bytes）")
    else:
        print(f"SAME: {OUT.relative_to(REPO)}（{count} ページ）")


if __name__ == "__main__":
    main()
