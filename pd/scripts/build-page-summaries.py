#!/usr/bin/env python3
"""ページの概要を JSON に取り出す（pd/src/content/page-summaries.json）。

決まり（2026-12-09）：どのページも、ほかのページのモーダルから呼ばれたときに出すのは、そのページの「概要」。
- 概要は、読み物の `<p class="reader-summary__title" id="overview">概要</p>` から、次の畳み（details）か章（h2）の手前まで。
  その中の段（問い・今の答え・短い段落）を、札（問い など）と本文の字に分けて取る。リンクの一覧の段（ほかの並びは〜）は取らない。
  部の見出し（reader-part）で止め、表と図は取らない（平らな字に崩れて、今の答えを押し出すため）。
- 概要の無いページ（兄弟の探究の頭など）は、meta description を一段だけ出す。
- 字だけを取り、HTML は持ち込まない。概要の段は切らずに全部取る（2026-12-22・#253。小窓の中でスクロールして読む）。description は 320 字で切る。
- 英語版（同じ場所の -en.html）があれば、その題と概要（Overview）を en に持つ（2026-12-22・#253）。
- 画像（2026-12-10）：小窓を目で見て分かるように、行き先のページの画像を一枚だけ image（サイトの根からの道）と alt（分かれば縦横の画素 w・h）で持つ。
  1. そのページが自分の og:image を持っていれば、それ（サイト共通の既定の og 画像 home.jpg は使わない）。alt は og:image:alt、無ければ題。
  2. 持っていなければ、頭（本文の始めから最初の章の手前まで）にある主な解説の図（hidden でない figure の中の静止画の img）。alt はその img の alt。
  3. どちらも無ければ持たない（小窓は文だけのまま）。図を見せるページ（design-flow.js の FIGURE_PAGES）も、小窓の側で画像を出さない。
使うところ：pd/src/ui/design-flow.js の図のリンク（モーダル）。ほかのページのモーダルも、この JSON を引けばよい。
対象（2026-12-22・#253）：部品表 pd/pages.json と同じ公開ページ（日本語）。訳・cs・ks の頁・blog も入る。
再生成：python3 -I pd/scripts/build-page-summaries.py（読み物を作り直したあとに回す。build-reader-lp.py の終わりでも回る）
点検：python3 -I pd/scripts/build-page-summaries.py --check（食い違えば 1。check.sh が回す）
"""
from __future__ import annotations

import html
import json
import posixpath
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parent.parent
REPO = PD.parent
OUT = PD / "src/content/page-summaries.json"
MAX_BLOCK = 320  # description で代えるときだけの上限
SITE_URL = "https://uminomae.github.io/project-design-theory/"
DEFAULT_OG = {"assets/ogp/home.jpg"}  # サイト共通の既定の og 画像（HOME のもの）は、ほかのページの小窓に出さない
SHARE_OG = PD / "knowledge/research/site-about/share-ogp.json"  # 種類ごとの形で描いた画像の控え（share_ogp.py）。小窓の題と同じ字なので出さない（2026-12-28）
STILL = re.compile(r"\.(?:png|jpe?g|webp|avif|svg)$", re.I)

# 兄弟の探究の頭（サイトの根からの道 → ファイル）
SIBLINGS = {"as/": REPO / "as/index.html", "cs/": REPO / "cs/index.html", "ks/": REPO / "ks/index.html"}


def text_of(fragment: str) -> str:
    fragment = re.sub(r"<(script|style)\b.*?</\1>", "", fragment, flags=re.S)
    fragment = re.sub(r"<br\s*/?>", " ", fragment)
    fragment = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


def clip(text: str) -> str:
    """概要の段は切らない（2026-12-22・#253：小窓の中でスクロールして全部読む）。description だけは長すぎれば切る。"""
    return text if len(text) <= MAX_BLOCK else text[: MAX_BLOCK - 1].rstrip() + "…"


def title_of(src: str) -> str:
    m = re.search(r"<h1[^>]*>(.*?)</h1>", src, re.S) or re.search(r"<title>(.*?)</title>", src, re.S)
    if not m:
        return ""
    # 題の隣の版番号（ver. 1.xxx）は題に入れない（2026-12-10）
    inner = re.sub(r'<span class="(?:reader|ldd)-version"[^>]*>.*?</span>', "", m.group(1), flags=re.S)
    return re.split(r"\s*[|｜]\s*", text_of(inner))[0].strip()


def description_of(src: str) -> str:
    m = re.search(r'<meta name="description" content="([^"]*)"', src)
    return html.unescape(m.group(1)).strip() if m else ""


def overview_blocks(src: str) -> list[dict]:
    m = re.search(r'<p class="reader-summary__title"[^>]*>\s*(?:概要|Overview)\s*</p>', src)
    if m:
        rest = src[m.end():]
    else:
        # 概要を畳み（<details><summary>概要</summary>）に入れたページ（AI協働のノート集）は、その畳みの中を概要とする（2026-12-22・#253）
        m = re.search(r'<details\b[^>]*>\s*<summary[^>]*>\s*(?:概要|Overview)\s*</summary>', src)
        if not m:
            return []
        end = src.find("</details>", m.end())
        rest = src[m.end(): end if end >= 0 else None]
    # 部の見出し（reader-part）と、概要と本文の区切り（reader-overview-end・2026-12-12）も概要の終わり。表と図は平らな字に崩れるので取らない（2026-12-09）
    # 図の題の i の小窓（data-peek の隠れた details）と図の題の段（fig-title）は、概要の終わりにも中身にもしない（2026-12-17）
    rest = re.sub(r'<details\b[^>]*\bdata-peek\b[^>]*>.*?</details>', "", rest, flags=re.S)
    rest = re.sub(r'<p class="fig-title">.*?</p>', "", rest, flags=re.S)
    stop = re.search(r'<details\b|<h2\b|<hr\b|<section\b|</section>|<div class="reader-(?:part|overview-end)', rest)
    body = rest[: stop.start()] if stop else rest[:6000]
    body = re.sub(r"<(table|figure)\b.*?</\1>", "", body, flags=re.S)
    blocks: list[dict] = []
    for bm in re.finditer(r"<(p|div)\b([^>]*)>(.*?)</\1>", body, re.S):
        inner = bm.group(3)
        label = ""
        lm = re.search(r'<span class="reader-lead__label">(.*?)</span>', inner, re.S)
        if lm:
            label = text_of(lm.group(1))
            inner = inner[: lm.start()] + inner[lm.end():]
        if not label and len(re.findall(r"<a\b", inner)) >= 2:
            continue  # リンクの一覧の段は取らない
        if not label and re.fullmatch(r"\s*<a\b[^>]*>.*?</a>\s*", inner, re.S):
            continue  # リンク一つだけの段（高校生向けの解説への案内など）は取らない
        text = text_of(inner)
        if not text:
            continue
        blocks.append({"label": label, "text": text} if label else {"text": text})
    return blocks


def site_path(path: Path) -> str:
    """ファイルの、サイトの根からの道（pd/ は根、cs/・as/・ks/ はそのまま）。"""
    rel = path.resolve().relative_to(REPO).as_posix()
    return rel[len("pd/"):] if rel.startswith("pd/") else rel


def site_file(rel: str) -> Path:
    return REPO / rel if rel.split("/")[0] in ("cs", "as", "ks") else PD / rel


def meta_property(src: str, name: str) -> str:
    m = re.search(rf'<meta property="{re.escape(name)}" content="([^"]*)"', src)
    return html.unescape(m.group(1)).strip() if m else ""


def attr(tag: str, name: str) -> str:
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return html.unescape(m.group(1)).strip() if m else ""


def sized(item: dict, width: str, height: str) -> dict:
    """縦横の画素（読み込む前に小窓の高さを取っておくため）。分かるときだけ足す。"""
    if width.isdigit() and height.isdigit():
        item["w"], item["h"] = int(width), int(height)
    return item


def image_of(path: Path, src: str, title: str) -> dict:
    """小窓に出す画像（決まりは頭のコメントの「画像」）。無ければ空。"""
    og = meta_property(src, "og:image")
    if og.startswith(SITE_URL):
        rel = og[len(SITE_URL):]
        drawn = {f"assets/ogp/{k}.png" for k in json.loads(SHARE_OG.read_text(encoding="utf-8"))}
        if rel not in DEFAULT_OG | drawn and STILL.search(rel) and site_file(rel).exists():
            return sized({"image": rel, "alt": meta_property(src, "og:image:alt") or title},
                         meta_property(src, "og:image:width"), meta_property(src, "og:image:height"))
    start = src.find("<article")
    if start < 0:
        start = src.find("<body")
    head = src[start:]
    chapter = re.search(r'<details\b[^>]*class="[^"]*\bsec\b|<h2\b', head)
    if chapter:
        head = head[: chapter.start()]
    base = posixpath.dirname(site_path(path))
    for fm in re.finditer(r"<figure\b([^>]*)>(.*?)</figure>", head, re.S):
        if re.search(r"\bhidden\b", fm.group(1)):
            continue
        im = re.search(r"<img\b[^>]*>", fm.group(2))
        if not im:
            continue
        img_src = attr(im.group(0), "src")
        if not img_src or re.match(r"[a-z]+:", img_src) or not STILL.search(img_src):
            continue
        rel = posixpath.normpath(posixpath.join(base, img_src))
        if site_file(rel).exists():
            return sized({"image": rel, "alt": attr(im.group(0), "alt") or title},
                         attr(im.group(0), "width"), attr(im.group(0), "height"))
    return {}


def texts(src: str) -> dict:
    """題と概要。概要が無ければ description の一段（from: description）。"""
    blocks = overview_blocks(src)
    item = {"title": title_of(src)}
    if blocks:
        item["overview"] = blocks
    else:
        item["overview"] = [{"text": clip(description_of(src))}]
        item["from"] = "description"
    return item


def entry(path: Path) -> dict:
    src = path.read_text(encoding="utf-8")
    item = texts(src)
    image = image_of(path, src, item["title"])
    out = {"title": item["title"], **image, **{k: v for k, v in item.items() if k != "title"}}
    # 英語版（同じ場所の -en.html）があれば、その題と概要を en に持つ（2026-12-22・#253）。英語の画面の小窓はこちらを出す
    en = path.with_name(path.stem + "-en.html")
    if en.exists() and 'http-equiv="refresh"' not in en.read_text(encoding="utf-8")[:4000]:
        out["en"] = texts(en.read_text(encoding="utf-8"))
    return out


def public_pages() -> list[Path]:
    """部品表（scripts/build-pages-json.py）と同じ公開ページ。種類の外（outside）・英語のページ・転送だけのページは除く（2026-12-22・#253）。"""
    import importlib.util
    import os
    spec = importlib.util.spec_from_file_location("check_page_kinds", REPO / "scripts" / "check-page-kinds.py")
    cpk = importlib.util.module_from_spec(spec)
    cwd = os.getcwd()
    spec.loader.exec_module(cpk)
    rels = ["pd/" + f for f in cpk.files()] + cpk.other_files()
    os.chdir(cwd)
    out = []
    for rel in rels:
        path = REPO / rel
        src = path.read_text(encoding="utf-8")
        kt = re.findall(r'<meta name="pd-knowledge-type" content="([^"]*)">', src)
        if len(kt) != 1 or kt[0] == "outside":
            continue
        lang = re.search(r'<html[^>]*(?<![\w-])lang="([^"]+)"', src)
        if lang and lang.group(1).startswith("en"):
            continue
        if 'http-equiv="refresh"' in src[:4000]:
            continue  # 転送だけのページは概要を持たない
        out.append(path)
    return out


def key_of(path: Path) -> str:
    """JSON の鍵：サイトの根からの道。兄弟の探究の頭（cs・as・ks の index.html）だけは「cs/」の形（design-flow.js の鍵に合わせる）。"""
    rel = site_path(path)
    for key in SIBLINGS:
        if rel == key + "index.html":
            return key
    return rel


def build() -> str:
    pages: dict[str, dict] = {}
    for path in sorted(public_pages(), key=key_of):
        pages[key_of(path)] = entry(path)
    data = {
        "_about": "ページの概要（モーダルで出す所）。生成物で、手で直さない。正本は各ページ、作るのは pd/scripts/build-page-summaries.py。",
        "pages": pages,
    }
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


def main() -> None:
    new = build()
    pages = json.loads(new)["pages"]
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    if "--check" in sys.argv[1:]:
        if new != old:
            print(f"OLD: {OUT.relative_to(REPO)} が今のページと食い違う。python3 -I pd/scripts/build-page-summaries.py で作り直す")
            sys.exit(1)
        print(f"OK: {OUT.relative_to(REPO)}（{len(pages)} ページ）")
        return
    if new != old:
        OUT.write_text(new, encoding="utf-8")
        print(f"WROTE: {OUT.relative_to(REPO)}（{len(pages)} ページ）")
    else:
        print(f"SAME: {OUT.relative_to(REPO)}（{len(pages)} ページ）")


if __name__ == "__main__":
    main()
