#!/usr/bin/env python3
"""READER (evidence/themes/ の MD 正本) から読み物のページ HTML を生成する。

ページの表は下の PAGES（出力 reader/{slug}.html と正本の組）。
ページごとの題・説明・見出しは、正本の front matter の page: に書き、
テンプレートの PAGE_ の差し込み口に入れる。
使い方: python3 scripts/build-reader-th.py            # PAGES の全部
        python3 scripts/build-reader-th.py --page research-history
        python3 scripts/build-reader-th.py --src PATH --out PATH   # 試し（fixture など）

READER を更新したら本スクリプトを再実行してページを追随させる。
pd の scripts/build-reader-lp.py の cs 移植（cs#259）。

デザイン制約:
- 生成ページは cs の VI を継承する（dashboard.html 方式: tokens.css + cosmic ambient。WebGL なし）
- クラス名は cs 用に新設（reader-heading / reader-card / reader-callout / reader-table）。
  pd の glow-* 体系は cs に存在しないため持ち込まない
- 色・面はテンプレート側で token 変数経由で定義する（本スクリプトは構造フックのみ付与）
"""
import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TPL = ROOT / "scripts/reader-th-template.html"

# 出力 reader/{slug}.html → 正本
PAGES = {
    "wave-vortex": "evidence/themes/TH-001-wave-vortex-ontology/READER-wave-vortex.md",
    "research-history": "evidence/themes/TH-002-research-history/READER-research-history.md",
    "creative-drivers": "evidence/themes/TH-003-creative-drivers/READER-creative-drivers.md",
    # 英語版（#296）。名は日本語版の名に -en を付ける。組があるページだけ、日英の行き来を出す
    "wave-vortex-en": "evidence/themes/TH-001-wave-vortex-ontology/READER-wave-vortex-en.md",
    "research-history-en": "evidence/themes/TH-002-research-history/READER-research-history-en.md",
    "creative-drivers-en": "evidence/themes/TH-003-creative-drivers/READER-creative-drivers-en.md",
}
PAGE_KEYS = ["title", "description", "h1", "subtitle", "issue", "banner", "footer", "role", "dita_type", "dita_note"]

GITHUB = "https://github.com/uminomae/project-design-theory"
# ページの枠の文（日英）。正本の page: に lang: en があれば英語（無ければ日本語）
CHROME = {
    "ja": {
        "site": "創造の探索", "site_query": "", "locale": "ja_JP", "quiz": "たしかめ",
        "draft": "状態：🚧 <b>工事中</b>です。", "beta": "状態：<b>随時更新中（ベータ版）</b>です。",
        "source": '正本：<a href="{url}">GitHub の原稿</a>',
        "author": "Anthropic の AI。本文の文責", "contributor": "問いを出した。帰属を付けて書いた見方",
        "other": '<a href="./{slug}.html" hreflang="en" lang="en">English</a>',
        "ledger": "原典の台帳",
    },
    "en": {
        "site": "Exploring Creation", "site_query": "?lang=en", "locale": "en_US", "quiz": "Check",
        "draft": "Status: 🚧 <b>Under construction</b>.", "beta": "Status: <b>Updated over time (beta)</b>.",
        "source": 'Source: <a href="{url}">the English manuscript on GitHub</a>',
        "author": "Anthropic's AI. Responsible for the text and the translation",
        "contributor": "Raised the question. The views written with attribution (translated by Claude)",
        "other": '<a href="./{slug}.html" hreflang="ja" lang="ja">日本語</a>',
        "ledger": "Source ledger (in Japanese)",
    },
}

# 信頼度バッジ: 正本 MD 内の表記をテンプレート定義のバッジ span に変換する
# 目次挿入位置マーカー（正本 MD 側に置く）と、pandoc 変換を生き延びる placeholder
TOC_MARKER = "<!--TOC-->"
TOC_PLACEHOLDER = "CSREADERTOCPLACEHOLDER9f2b"

BADGES = [
    ("実証済み [P]", "badge-p"),
    ("解釈 [M]", "badge-m"),
    ("推測 [S]", "badge-s"),
    ("Verified [P]", "badge-p"),
    ("Interpretation [M]", "badge-m"),
    ("Conjecture [S]", "badge-s"),
]


def convert_md(body_md: str) -> tuple[str, str]:
    """GFM → HTML。pandoc を優先し、無ければ npx marked にフォールバックする。

    戻り値: (html, 使用したコンバータ名)
    """
    try:
        r = subprocess.run(
            ["pandoc", "-f", "gfm", "-t", "html", "--wrap=none"],
            input=body_md, capture_output=True, text=True, check=True,
        )
        return r.stdout, "pandoc"
    except FileNotFoundError:
        pass  # pandoc 不在 → marked へ
    # フォールバック: npx marked --gfm（cs は marked を UI 側でも使用）
    r = subprocess.run(
        ["npx", "--yes", "marked", "--gfm"],
        input=body_md, capture_output=True, text=True,
    )
    if r.returncode != 0:
        sys.exit(f"ERROR: pandoc not found and npx marked failed:\n{r.stderr}")
    html = r.stdout
    # marked は見出しに id を付けないため、TOC 用に h2 へ id を補う
    counter = [0]

    def add_id(m: re.Match) -> str:
        counter[0] += 1
        return f'<h2 id="sec-{counter[0]}">'

    html = re.sub(r"<h2>", add_id, html)
    return html, "npx marked (fallback)"


def main() -> None:
    ap = argparse.ArgumentParser(description="READER MD から読み物の HTML を生成する")
    ap.add_argument("--page", choices=sorted(PAGES), help="PAGES の一つだけを作る")
    ap.add_argument("--src", type=Path, help="正本 MD のパス（試し用。--out と組む）")
    ap.add_argument("--out", type=Path, help="出力 HTML のパス（試し用）")
    args = ap.parse_args()
    if args.src or args.out:
        if not (args.src and args.out):
            sys.exit("ERROR: --src と --out は組で使う")
        build(args.src, args.out)
        return
    for slug in [args.page] if args.page else PAGES:
        build(ROOT / PAGES[slug], ROOT / "reader" / f"{slug}.html")


def page_fields(fm_text: str, src: Path, out: Path) -> dict:
    """front matter の page: から差し込む値を取る。"""
    fm = yaml.safe_load(fm_text) or {}
    page = fm.get("page") or {}
    missing = [k for k in PAGE_KEYS if k not in page]
    if missing:
        sys.exit(f"ERROR: front matter の page: に {missing} が無い: {src}")
    try:
        rel = src.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        rel = src.as_posix()
    # noindex: true は工事中。noindex: search-out は、随時更新中のまま検索の対象の外に置く（英語版。pd と同じ印）
    noindex = page.get("noindex") is True
    search_out = page.get("noindex") == "search-out"
    lang = str(page.get("lang", "ja"))
    c = CHROME[lang]
    home = f'<a href="../index.html{c["site_query"]}">{c["site"]}</a>'
    pair = lang_pair(out.stem)
    alt = [f'<link rel="alternate" hreflang="{k}" href="{SITE_URL}reader/{v}.html">' for k, v in pair.items()]
    other = {"ja": "en", "en": "ja"}[lang]
    to_other = c["other"].format(slug=pair[other]) + " ・ " if pair else ""
    robots = '<meta name="robots" content="noindex"' + (' data-scope="search-out"' if search_out else "") + ">\n"
    return {
        "LANG": lang,
        "SITE": c["site"],
        "LOCALE": c["locale"],
        "LOCALE_ALT": f'<meta property="og:locale:alternate" content="{CHROME[other]["locale"]}">' if pair else "",
        "HREFLANG": "\n".join(alt),
        "QUIZ_LABEL": c["quiz"],
        "META_LINKS": f"      {to_other}{home}",
        "FOOT_LINKS": f'    {home} ・\n    <a href="../sources.html">{c["ledger"]}</a> ・\n    <a href="{GITHUB}/tree/main/cs">GitHub</a>',
        "TITLE": str(page["title"]),
        "SLUG": out.stem,
        "DESCRIPTION": str(page["description"]),
        # ナレッジタイプの印（DESIGN-page-kinds.md §4・§5）。値は正本の page: の role
        "FACET_ROLE": str(page["role"]),
        # DITA の型の印（DESIGN-page-kinds.md §6・§10）。値は正本の page: の dita_type・dita_note
        "DITA_TYPE": html.escape(str(page["dita_type"])),
        "DITA_NOTE": html.escape(str(page["dita_note"])),
        "HEAD_EXTRA": (robots if noindex or search_out else "")
        + f'<meta name="pd-page-status" content="{"draft" if noindex else "beta"}">',  # 状態の印（pd の DESIGN-page-kinds.md §10.1）
        "H1": str(page["h1"]),
        "SUBTITLE": str(page["subtitle"]),
        "SRC": rel,
        "ISSUE": str(page["issue"]),
        # 帯の状態の行は、状態の印と同じ noindex から作る（原稿の banner には <!--STATUS--> を置く。pd の DESIGN-page-kinds.md §10.2 の 3・段 D）
        "BANNER": "\n".join("    " + line for line in str(page["banner"]).splitlines()).replace(
            "<!--STATUS-->", c["draft"] if noindex else c["beta"]).replace(
            # 正本の行は、この原稿の md を指す（§10.2 の 4）
            "<!--SOURCE-->", c["source"].format(url=f"{GITHUB}/blob/main/cs/{rel}")),
        "FOOTER": "    " + str(page["footer"]).strip(),
        "JSON_LD": json_ld(page, out.stem, noindex, first_date(src) or (str(fm.get("updated", "")) if lang == "en" else ""), lang),
    }


SITE_URL = "https://uminomae.github.io/project-design-theory/cs/"


def lang_pair(slug: str) -> dict:
    """日英の組 {"ja": 名, "en": 名}。PAGES に両方が無ければ空。"""
    ja = slug.removesuffix("-en")
    return {"ja": ja, "en": f"{ja}-en"} if ja in PAGES and f"{ja}-en" in PAGES else {}


def first_date(src: Path) -> str:
    """正本が repo に入った日（git の最初の commit）。取れなければ空。"""
    r = subprocess.run(
        ["git", "log", "--follow", "--reverse", "--format=%ad", "--date=format:%Y-%m-%d", "--", str(src)],
        cwd=ROOT, capture_output=True, text=True,
    )
    return (r.stdout.split() or [""])[0]


def json_ld(page: dict, slug: str, noindex: bool, published: str, lang: str = "ja") -> str:
    """機械向けの記事の情報（HOME・Love駆動開発・五段階の定義のページと同じ形。#229）。
    dateModified は画面の最終更新と同じ <!--UPDATED--> を後で入れる。状態は帯と noindex にそろえる（writing.md §6-7）"""
    url = f"{SITE_URL}reader/{slug}.html"
    c = CHROME[lang]
    site_url = SITE_URL + c["site_query"]
    article = {
        "@type": "Article", "headline": str(page["title"]), "description": str(page["description"]),
        "url": url, "mainEntityOfPage": url, "inLanguage": lang,
        "creativeWorkStatus": "Draft" if noindex else "Published",
        "dateModified": "@@UPDATED@@",
        "author": {"@type": "Person", "name": "Claude", "description": c["author"]},
        "contributor": {"@type": "Person", "name": "pjdhiro", "description": c["contributor"]},
        "isPartOf": {"@type": "WebSite", "name": c["site"], "url": site_url},
    }
    if lang == "en" and lang_pair(slug):
        article["isBasedOn"] = f"{SITE_URL}reader/{lang_pair(slug)['ja']}.html"
    if published:
        article["datePublished"] = published
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": c["site"], "item": site_url},
            {"@type": "ListItem", "position": 2, "name": str(page["title"]), "item": url},
        ]},
        article,
    ]}
    text = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    return text.replace('"@@UPDATED@@"', '"<!--UPDATED-->"')


def fill_template(tpl: str, fields: dict) -> str:
    # 差し込みが空の行（noindex でない頭の行）は、行ごと消す
    for key, val in fields.items():
        mark = f"<!--PAGE_{key}-->"
        if val == "":
            tpl = tpl.replace(mark + "\n", "")
        tpl = tpl.replace(mark, val)
    # 行まるごとの差し込み（BANNER・FOOTER）は、字下げ込みで入れてある
    left = re.findall(r"<!--PAGE_[A-Z_]+-->", tpl)
    if left:
        sys.exit(f"ERROR: 埋まっていない差し込み口: {left}")
    return tpl


def uml_pages():
    """UML の印から図を描く道具（pd/scripts/uml_pages.py・2026-12-24）"""
    import sys as _s
    _s.path.insert(0, str(ROOT.parent / "pd/scripts"))
    import uml_pages as m
    return m


def build(src: Path, out: Path) -> None:
    if not src.exists():
        sys.exit(f"ERROR: source MD not found: {src}")

    md = src.read_text(encoding="utf-8")

    # front matter を剥がす
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    body_md = md[m.end():] if m else md
    fields = page_fields(m.group(1) if m else "", src, out)

    # <!--TOC--> マーカーは HTML コメントのため pandoc (gfm) が
    # &lt;!--TOC--&gt; にエスケープしてしまう。変換前にプレーンテキストの
    # プレースホルダへ差し替えて変換を生き延びさせ、変換後に目次と置換する。
    if TOC_MARKER not in body_md:
        sys.exit("ERROR: <!--TOC--> marker not found in source MD")
    body_md = body_md.replace(TOC_MARKER, TOC_PLACEHOLDER, 1)

    # UML の印は公開の HTML に出さず、図の印の所に、今の印から描いた図を置く（2026-12-24）
    figs = re.findall(r"<!--FIGURE:([a-z0-9-]+)-->", body_md)
    body_md = re.sub(r"^<!--UML:.+?-->\n?", "", body_md, flags=re.M)
    body_md = re.sub(r"<!--FIGURE:([a-z0-9-]+)-->", r"\n\nUMLFIGURE-\1-END\n\n", body_md)

    # 最終更新日は正本の git 履歴から取る（未追跡ファイル＝fixture 等は unknown）
    try:
        updated = subprocess.run(
            ["git", "log", "-1", "--format=%ad", "--date=format:%Y-%m-%d", "--", str(src)],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip() or "unknown"
    except subprocess.CalledProcessError:
        updated = "unknown"
    if updated == "unknown" and fields["LANG"] == "en":
        updated = str((yaml.safe_load(m.group(1)) or {}).get("updated", "unknown"))

    # GFM → HTML
    html, converter = convert_md(body_md)
    print(f"[converter] {converter}")

    # 先頭 H1 はテンプレートの hero と重複するため除去
    html = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", html, count=1)

    # 見出しクラス付与（cs 用に reader-heading を新設。pd の glow-heading は使わない）
    html = re.sub(
        r"<h([23])( |>)",
        lambda mm: f'<h{mm.group(1)} class="reader-heading"' + (" " if mm.group(2) == " " else ">"),
        html,
    )
    # 表・引用はカードパネル（reader-card）に載せる。色はテンプレート側 token 変数で定義
    html = re.sub(r"(<table\b.*?</table>)", r'<div class="reader-card reader-table">\1</div>', html, flags=re.S)
    html = html.replace("<blockquote>", '<blockquote class="reader-card reader-callout">')

    # 信頼度バッジ: 「実証済み [P]」等の表記をバッジ span に変換
    for text, cls in BADGES:
        html = html.replace(text, f'<span class="{cls}">{text}</span>')

    # 目次の印 <!--TOC--> の位置：本文の中の目次カードは置かず、右の目次（pd/src/page-toc.js が h2 から作る）に替えた（2026-12-18）
    ph = re.compile(r"<p>\s*" + TOC_PLACEHOLDER + r"\s*</p>|" + TOC_PLACEHOLDER)
    if not ph.search(html):
        sys.exit("ERROR: <!--TOC--> marker (placeholder) not found in generated body")
    html = ph.sub(lambda _: "", html, count=1)

    for fid in figs:  # 見出し・表・札の後処理が図に及ばないよう、最後に差し込む
        html = re.sub(rf"<p>\s*UMLFIGURE-{fid}-END\s*</p>", lambda _: uml_pages().figure(fid, fields["FACET_ROLE"]), html, count=1)
    if "UMLFIGURE-" in html:
        sys.exit("ERROR: 図の置き場が埋まっていない")

    page = fill_template(TPL.read_text(encoding="utf-8"), fields).replace("<!--BODY-->", html)
    # 中身が日付の所しか違わなければ、今の日付を保って書き換えない（pd の build-reader-lp.py と同じ）。
    # 帯の文責のモデル名は commit の trailer から数える（pd の DESIGN-page-kinds.md §10.2 の 1・段 E）
    import importlib.util
    spec = importlib.util.spec_from_file_location("count_band_models", ROOT.parent / "scripts/count-band-models.py")
    cbm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cbm)
    page = cbm.fill(page, out.resolve().relative_to(ROOT.parent).as_posix())
    # 書き出す前に、埋まらなかった帯の印と、リンクにならなかった Markdown のリンクを止める（根の scripts/page_marks.py・2026-12-18。
    # pd の build-reader-lp.py と、check.sh の scripts/check-html-residue.py と同じもの）
    spec = importlib.util.spec_from_file_location("page_marks", ROOT.parent / "scripts/page_marks.py")
    pm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pm)
    left = pm.residue(page)
    if left:
        sys.exit(f"ERROR: 公開の HTML に残ってはいけないもの（{out.name}）：" + "・".join(f"{w} {x}" for w, x in left[:5]))
    # 日付は正本のコミット日なので、repo の引っ越しのような中身の変わらないコミットでも進んでしまう
    kept = kept_date(out, page)
    if kept:
        page = page.replace("<!--UPDATED-->", kept)
        if page == out.read_text(encoding="utf-8"):
            print(f"SAME: {out} (updated {kept} のまま)")
            return
        print(f"注記だけ違う: {out} を書き直す（updated {kept} のまま）")
    else:
        page = page.replace("<!--UPDATED-->", updated)

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")

    # UTF-8 置換文字（U+FFFD）検査
    if "�" in page:
        sys.exit("ERROR: U+FFFD found in output")
    try:
        shown = out.resolve().relative_to(ROOT)
    except ValueError:
        shown = out
    print(f"OK: {shown} ({len(page.encode('utf-8')):,} bytes, updated {kept or updated}, converter: {converter})")


HEAD_NOTE = re.compile(r"\A<!DOCTYPE html>\n<!--.*?-->\n", re.S)


# 日英の行き来の行（hreflang・og:locale:alternate・English / 日本語 のリンク）。中身の変わりに数えない
LANG_LINKS = re.compile(
    r'<link rel="alternate" hreflang="[^"]*"[^>]*>\n|<meta property="og:locale:alternate"[^>]*>\n'
    r'|(?<=      )<a href="\./[^"]*" hreflang="(?:ja|en)" lang="(?:ja|en)">[^<]*</a> ・ ')


def kept_date(out, page):
    """日付の所と頭の注記（テンプレートの説明）を除いて out と page が同じなら、out の日付を返す。違えば None。

    頭の注記は読者に見えない作り方の説明なので、そこだけが変わっても中身は変わっていない（stance 2-6）。
    """
    if not out.exists():
        return None
    page = LANG_LINKS.sub("", HEAD_NOTE.sub("", page, count=1))
    parts = page.split("<!--UPDATED-->")
    pattern = (
        re.escape(parts[0])
        + r"(?P<d>\d{4}-\d{2}-\d{2}|unknown)"
        + r"(?P=d)".join(re.escape(p) for p in parts[1:])
    )
    m = re.fullmatch(pattern, LANG_LINKS.sub("", HEAD_NOTE.sub("", out.read_text(encoding="utf-8"), count=1)), re.S)
    # 正本が commit 前だった（unknown）ときは保たない。commit のあとに作り直せば日付が入る
    return m.group("d") if m and m.group("d") != "unknown" else None


if __name__ == "__main__":
    main()
