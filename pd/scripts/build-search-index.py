#!/usr/bin/env python3
"""サイト内検索の索引を作る（pd/src/content/search-index.json と pd/src/content/search-body/*.json）。

決まり（2026-12-10）：HOME の「サイト内を探す」の窓（pd/src/ui/site-find.js）が、この索引をブラウザで部分一致で引く。
- 土台はページの概要（pd/scripts/build-page-summaries.py と同じ取り出し）。題と概要に、章と節の見出しを足す。
- 見出しは、読み物の章（details.sec の summary）と、id の付いた h2・h3。id があれば、結果からその見出しへ飛べる。
  機械向けの要約（#llm-summary）と、出典・詳しくの畳み（details.acc）は入れない。
- 日本語のページ（reader/*.html）と兄弟の探究の頭（as/・cs/・ks/）は lang "ja"、英語のページ（reader/*-en.html）は lang "en"。
- 兄弟の探究の読み物（cs/reader/*.html・ks の読み物 2 枚。2026-12-18）も入れる。-en.html は lang "en"。
- 字だけを取り、HTML は持ち込まない。手で直さない。

本文の索引（2026-12-10。pjdhiro の決め：本文にだけ出る言葉〔人名・論の名・たとえ〕も引けるようにする。外のサービスは使わない）：
- ページごとに一つのファイル pd/src/content/search-body/<b>.json に、本文を節（見出しの id）ごとに置く。
  索引の各ページの "b" がそのファイルの名。窓は、欄に字が入ってから、要るページの分だけ順に読む（HOME の初めの読み込みは重くしない）。
- 拾うのは本文の枠（読み物は article.reader-article、兄弟の探究の頭は main か、無ければ article の全部）の中だけ。
  外すもの：script・style・noscript・template・svg・button・select・textarea・nav・header・footer・aside（「あわせて聴く」の枠など）、
  hidden・aria-hidden="true" の要素、機械向けの要約（#llm-summary）、出典の一覧（ul.reader-refs・div.refs・details.mc-src、
  題が「出典」「Sources」「References」「原典と、読む順」「リンク集」「Links」で始まる畳みと章〔巻末の「出典と参照」も〕、
  「出典：」「Sources:」で始まる段）、HTML のコメント。
- 節の区切りは、題・見出しの索引と同じ印（details.sec の id、id の付いた h2・h3）と、id の付いた入れ子の article（手法の一覧の一件）。
  最初の印より前の字は、id の無い節（ページの頭へ飛ぶ）に入れる。見出しの字そのものは題・見出しの索引にあるので、本文には入れない。

再生成：python3 -I pd/scripts/build-search-index.py（pd/scripts/build-reader-lp.py の終わりでも回る。新しいページは自動で入り、無くなったページの本文の索引は消す）
確かめ：python3 -I pd/scripts/build-search-index.py --check（scripts/check.sh。今のページと食い違えば 1 で終わる。本文の索引も見る）
"""
from __future__ import annotations

import html
import importlib.util
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parent.parent
REPO = PD.parent
OUT = PD / "src/content/search-index.json"
BODY_DIR = PD / "src/content/search-body"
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


# ---- 本文の索引 ----------------------------------------------------------------

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "button", "select", "textarea", "nav", "header", "footer", "aside"}
SKIP_SUMMARY = re.compile(r"^(出典|Sources?\b|References\b|原典と、読む順|リンク集|Links\b)")
SKIP_PARA = re.compile(r"^(出典|Sources?|References)\s*[：:]")
SKIP_CLASS = {"reader-refs", "refs", "mc-src", "reader-overview-end"}  # 概要と本文の区切りの札は本文でない（2026-12-12）
OPEN_TAG = re.compile(r"<([a-zA-Z][\w-]*)\b([^>]*)>")
ARTICLE_TAG = re.compile(r"<article\b[^>]*>")


def _attr(attrs: str, name: str) -> str | None:
    m = re.search(r"(?:^|\s)" + name + r"""(?:\s*=\s*"([^"]*)"|\s*=\s*'([^']*)'|(?=[\s/>]|$))""", attrs)
    if not m:
        return None
    return m.group(1) if m.group(1) is not None else (m.group(2) or "")


def _close_of(src: str, tag: str, pos: int) -> int:
    """pos（開きタグの直後）から、同じ名前の入れ子を数えて、対になる閉じタグの終わりを返す。無ければ文の終わり。"""
    pat = re.compile(r"<(/?)" + re.escape(tag) + r"\b[^>]*>", re.I)
    depth = 1
    for m in pat.finditer(src, pos):
        if m.group(0).endswith("/>"):
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    return len(src)


def _skip(tag: str, attrs: str, src: str, after: int) -> bool:
    if tag in SKIP_TAGS:
        return True
    if _attr(attrs, "hidden") is not None or _attr(attrs, "aria-hidden") == "true":
        return True
    if _attr(attrs, "id") == "llm-summary":
        return True
    if set((_attr(attrs, "class") or "").split()) & SKIP_CLASS:
        return True
    if tag == "details":
        m = re.match(r"\s*<summary[^>]*>(.*?)</summary>", src[after:after + 4000], re.S)
        if m and SKIP_SUMMARY.match(bps.text_of(m.group(1))):
            return True
    if tag == "p" and SKIP_PARA.match(re.sub(r"<[^>]+>", "", src[after:after + 300]).lstrip()):
        return True  # 本文の途中に置いた出典の段（「出典：…」「Sources: …」）
    return False


def _strip(src: str) -> str:
    """本文でない要素を、入れ子ごと外す。"""
    out: list[str] = []
    pos = 0
    while True:
        m = OPEN_TAG.search(src, pos)
        if not m:
            out.append(src[pos:])
            break
        tag = m.group(1).lower()
        if tag not in VOID and not m.group(0).endswith("/>") and _skip(tag, m.group(2), src, m.end()):
            out.append(src[pos:m.start()])
            out.append(" ")
            pos = _close_of(src, tag, m.end())
            continue
        out.append(src[pos:m.end()])
        pos = m.end()
    return "".join(out)


def _main_region(src: str) -> str:
    """本文の枠。読み物は最初の article.reader-article、無ければ main、それも無ければ入れ子でない article の全部。"""
    m = re.search(r'<article\b[^>]*\bclass="[^"]*\breader-article\b[^"]*"[^>]*>', src)
    if m:
        return src[m.end():_close_of(src, "article", m.end())]
    m = re.search(r"<main\b[^>]*>", src)
    if m:
        return src[m.end():_close_of(src, "main", m.end())]
    parts = []
    pos = 0
    while True:
        m = ARTICLE_TAG.search(src, pos)
        if not m:
            break
        end = _close_of(src, "article", m.end())
        parts.append(src[m.end():end])
        pos = end
    return "\n".join(parts)


MARK = re.compile(
    r'<details\b(?=[^>]*\bclass="[^"]*\bsec\b)[^>]*\bid="([^"]+)"[^>]*>\s*<summary[^>]*>(.*?)</summary>'
    r'|<h([23])\b[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\3>'
    r'|<article\b([^>]*\bid="([^"]+)"[^>]*)>',
    re.S,
)
BLOCK_END = re.compile(r"<br\s*/?>|</(p|li|dt|dd|td|th|tr|h[1-6]|div|summary|blockquote|figcaption|caption|pre)>", re.I)


def _text(fragment: str) -> str:
    fragment = BLOCK_END.sub(" ", fragment)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


def body_sections(path: Path) -> list[list[str]]:
    """本文を節ごとに [id, 見出し, 字] で出す。字の無い節は入れない。"""
    src = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    region = _strip(_main_region(src))
    sections: list[list[str]] = []
    cur_id, cur_head, last = "", "", 0

    def flush(end: int) -> None:
        text = _text(region[last:end])
        if text:
            sections.append([cur_id, cur_head, text])

    for m in MARK.finditer(region):
        flush(m.start())
        if m.group(1):
            cur_id, cur_head = m.group(1), bps.text_of(m.group(2))
        elif m.group(4):
            cur_id, cur_head = m.group(4), bps.text_of(m.group(5))
        else:
            cur_id = m.group(7)
            cur_head = html.unescape(_attr(m.group(6), "data-peek-title") or "")
        if len(cur_head) > MAX_HEADING:
            cur_head = cur_head[: MAX_HEADING - 1].rstrip() + "…"
        last = m.end()
    flush(len(region))
    return sections


def body_name(key: str) -> str:
    """索引の u から本文の索引のファイル名を作る（reader/love-driven-dev.html → reader_love-driven-dev）。"""
    return re.sub(r"[^A-Za-z0-9_-]+", "_", re.sub(r"\.html$", "", key).strip("/"))


def render_body(key: str, path: Path) -> str:
    # 一行に一節（差分が読めるように）
    rows = ",\n".join(json.dumps(s, ensure_ascii=False, separators=(",", ":")) for s in body_sections(path))
    return f'{{"u":{json.dumps(key)},\n"s":[\n{rows}\n]}}\n'


# ---- 題・見出し・概要の索引 ----------------------------------------------------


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
        "b": body_name(key),
    }


def sources() -> list[tuple[str, Path, str]]:
    found: list[tuple[str, Path, str]] = []
    # AI協働のノートは ai-collab/ にある（2026-12-18）。「私の常識を疑ってみる」は joushiki/（2026-12-29）
    for path in sorted((PD / "reader").glob("*.html")) + sorted((PD / "ai-collab").glob("*.html")) + sorted((PD / "joushiki").glob("*.html")):
        if 'http-equiv="refresh"' in path.read_text(encoding="utf-8")[:4000]:
            continue  # 転送だけのページは入れない
        lang = "en" if path.name.endswith("-en.html") else "ja"
        found.append((f"{path.parent.name}/{path.name}", path, lang))
    for key, path in bps.SIBLINGS.items():
        if path.exists():
            found.append((key, path, "ja"))
    # 兄弟の探究の読み物（cs の読み物・ks の読み物。2026-12-18・頭の部品をそろえたときに足した）
    repo = PD.parent
    for path in sorted((repo / "cs/reader").glob("*.html")) + [repo / "ks/connection-stability.html", repo / "ks/signal-layers.html"]:
        if path.exists():
            found.append((path.relative_to(repo).as_posix(), path, "en" if path.name.endswith("-en.html") else "ja"))
    return found


def collect() -> list[tuple[dict, Path]]:
    items = [(item(key, path, lang), path) for key, path, lang in sources()]
    return [(i, p) for i, p in items if i["t"]]


def render() -> dict[Path, str]:
    """作るファイルと中身。索引と、ページごとの本文の索引。"""
    pages = collect()
    data = {
        "_about": "サイト内検索の索引。生成物で、手で直さない。作るのは pd/scripts/build-search-index.py。"
        " u=ページ（サイトの根から）・l=言語・t=題・x=概要（最初の一文を結果に出す）・h=見出しと id・"
        "b=本文の索引のファイル（src/content/search-body/<b>.json。s=節ごとの [id, 見出し, 本文]）。",
        "pages": [p for p, _ in pages],
    }
    # 一行に一ページ（差分が読めるように）。中は詰めて小さくする
    rows = ",\n".join(json.dumps(p, ensure_ascii=False, separators=(",", ":")) for p in data["pages"])
    about = json.dumps(data["_about"], ensure_ascii=False)
    files = {OUT: f'{{"_about":{about},\n"pages":[\n{rows}\n]}}\n'}
    for p, path in pages:
        files[BODY_DIR / f'{p["b"]}.json'] = render_body(p["u"], path)
    return files


def main() -> None:
    check = "--check" in sys.argv[1:]
    files = render()
    count = files[OUT].count('{"u":')
    extra = sorted(set(BODY_DIR.glob("*.json")) - set(files)) if BODY_DIR.exists() else []
    changed = [p for p, new in files.items() if not p.exists() or p.read_text(encoding="utf-8") != new]
    body_bytes = sum(len(v.encode("utf-8")) for p, v in files.items() if p != OUT)
    if check:
        if changed or extra:
            names = "・".join(str(p.relative_to(REPO)) for p in (changed + extra)[:5])
            more = "ほか" if len(changed) + len(extra) > 5 else ""
            print(f"索引が今のページと食い違う：python3 -I pd/scripts/build-search-index.py で作り直す（{names}{more}）")
            sys.exit(1)
        print(f"SAME: {OUT.relative_to(REPO)}（{count} ページ）と本文の索引 {len(files) - 1} ファイル")
        return
    BODY_DIR.mkdir(parents=True, exist_ok=True)
    for p in changed:
        p.write_text(files[p], encoding="utf-8")
    for p in extra:
        p.unlink()  # もう無いページの本文の索引（生成物）
    state = "WROTE" if changed or extra else "SAME"
    print(
        f"{state}: {OUT.relative_to(REPO)}（{count} ページ・{len(files[OUT].encode('utf-8')):,} bytes）"
        f"・本文の索引 {len(files) - 1} ファイル・{body_bytes:,} bytes（書いた {len(changed)}・消した {len(extra)}）"
    )


if __name__ == "__main__":
    main()
