#!/usr/bin/env python3
"""リンクのカード（reader-linkcard）の絵を、行き先のページの og:image に揃える。

カードの絵は、行き先の og:image を正本にする。カードの中に手で絵を書くと、
行き先の og を作り直したり、あとから og を付けたりしたときに、カードだけが古いまま残る
（2026-12-11・心の現状分析手法から感情の球へのカードに、付けたばかりの og が出なかった。
ほかにも、og のあるページへのカードに昔の HOME の画面が残っていた）。

- fill(page, out_path)：build-reader-lp.py が書き出す前に呼ぶ。行き先に og:image があれば、
  カードの絵をそれに替える（絵が無ければ足す）。行き先に og:image が無ければ触らない。
  行き先は、pd/ の中のページのほか、cs・as・ks・blog のページと、自分のサイトの絶対 URL も引く（2026-12-30）。
- python3 -I pd/scripts/linkcard_thumbs.py --check：pd/ の公開ページの全カードを見て、
  行き先の og:image と絵が違うカードを挙げ、一つでもあれば 1 で終わる（check.sh が呼ぶ）。
- python3 -I pd/scripts/linkcard_thumbs.py --check-titles：ページの中の章・節（href の #アンカー）を指す
  カードは、題を「ページ名：章名」（英語のページは「Page: Section」）にし、URL の行も #アンカー まで書く
  （2026-12-11）。ページの頭を指すカード（アンカー無し、または見出しがページの題に含まれるアンカー）は
  ページ名だけのまま。決まりに合わないカードを挙げ、一つでもあれば 1 で終わる（check.sh が呼ぶ）。
  章名の文は見ない（見出しの本題だけを取ってよい）。
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
SITE = "https://uminomae.github.io/project-design-theory/"

CARD = re.compile(r'(<a class="reader-linkcard[^"]*"[^>]*? href=")([^"]+)("[^>]*>)(.*?)(</a>)', re.S)
# pd/ の外に置いて、サイトではトップの下に出す所（公開では /cs/・/blog/ など）
OUTSIDE = ("cs", "as", "ks", "blog")
# カードを字下げの型で並べるディレクトリ（2026-12-30・docs/rules/ai-collab.md §1）
INDENT_DIR = "ai-collab"
INDENT = "reader-linkcards reader-linkcards--indent"


def _file(public: Path) -> Path:
    """サイトの中の位置（PD を根とみなす）から、repo の中のファイルを引く。"""
    try:
        rel = public.relative_to(PD)
    except ValueError:
        return public
    return PD.parent / rel if rel.parts and rel.parts[0] in OUTSIDE else public
THUMB = re.compile(r'<img class="reader-linkcard__thumb"[^>]*>\n?')
OG = re.compile(r'<meta property="og:image" content="([^"]+)"')
OG_W = re.compile(r'<meta property="og:image:width" content="(\d+)"')
OG_H = re.compile(r'<meta property="og:image:height" content="(\d+)"')


def _target(out_path: Path, href: str) -> Path | None:
    if href.startswith(SITE):
        # 自分のサイトを絶対 URL で書いたカードも、行き先のファイルを引く
        href = os.path.relpath(PD / href[len(SITE):], out_path.parent)
    if re.match(r"^[a-z]+:", href) or href.startswith("//"):
        return None
    path = href.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return None
    t = _file(Path(os.path.normpath(out_path.parent / path)))
    if t.is_dir():
        t = t / "index.html"
    return t if t.suffix == ".html" and t.exists() else None


def _og(target: Path):
    text = target.read_text(encoding="utf-8")
    m = OG.search(text)
    if not m or not m.group(1).startswith(SITE):
        return None
    img = PD / m.group(1)[len(SITE):]
    if not _file(img).exists():
        return None
    w = OG_W.search(text)
    h = OG_H.search(text)
    return img, (w.group(1) if w else "1200"), (h.group(1) if h else "630")


def _tag(out_path: Path, og) -> str:
    img, w, h = og
    src = os.path.relpath(img, out_path.parent).replace(os.sep, "/")
    return f'<img class="reader-linkcard__thumb" src="{src}" alt="" width="{w}" height="{h}" loading="lazy">\n'


def fill(page: str, out_path: Path) -> str:
    out_path = Path(out_path).resolve()

    def repl(m: re.Match) -> str:
        target = _target(out_path, m.group(2))
        og = _og(target) if target else None
        if not og:
            return m.group(0)
        body = THUMB.sub("", m.group(4), count=1)
        body = body.lstrip("\n")
        return m.group(1) + m.group(2) + m.group(3) + "\n" + _tag(out_path, og) + body + m.group(5)

    if out_path.parent.name == INDENT_DIR:
        page = page.replace('class="reader-linkcards"', f'class="{INDENT}"')
    return CARD.sub(repl, page)


def _note_shape(p: Path, text: str) -> list[str]:
    """ai-collab/ のカードの形（docs/rules/ai-collab.md §1）：字下げの包み・題・説明・URL の行。"""
    if p.parent.name != INDENT_DIR:
        return []
    bad = []
    if 'class="reader-linkcards"' in text:
        bad.append(f"{p.relative_to(PD)}：カードの包みに字下げの型（reader-linkcards--indent）が無い")
    for m in CARD.finditer(text):
        lost = [k for k in ("title", "sub", "url") if f"reader-linkcard__{k}" not in m.group(4)]
        if lost:
            bad.append(f"{p.relative_to(PD)} → {m.group(2)}：カードに {'・'.join(lost)} が無い")
    return bad


def check() -> int:
    pages = sorted(PD.glob("reader/*.html")) + sorted(PD.glob("ai-collab/*.html")) + sorted(PD.glob("joushiki/*.html")) + [PD / "index.html"] + sorted(PD.glob("content/**/*.html"))
    bad = []
    for p in pages:
        text = p.read_text(encoding="utf-8")
        bad += _note_shape(p, text)
        for m in CARD.finditer(text):
            target = _target(p.resolve(), m.group(2))
            og = _og(target) if target else None
            if not og:
                continue
            th = re.search(r'reader-linkcard__thumb" src="([^"]+)"', m.group(4))
            want = os.path.relpath(og[0], p.parent).replace(os.sep, "/")
            if not th or th.group(1) != want:
                bad.append(f"{p.relative_to(PD)} → {m.group(2)}：絵 {th.group(1) if th else '無し'}／行き先の og {want}")
    for b in bad:
        print("   " + b)
    if bad:
        print("   カードの絵は行き先の og:image に揃える。読み物は build-reader-lp.py を回せば揃う。手で書いたページは直す")
    return 1 if bad else 0


ROOT = PD.parent
TITLE = re.compile(r'reader-linkcard__title">(.*?)</span>', re.S)
URL = re.compile(r'reader-linkcard__url">(.*?)</span>', re.S)


def _target_any(page: Path, href: str) -> Path | None:
    """_target に加え、pd/ の外に出す cs・as・ks（公開では /cs/ など）も引く。"""
    t = _target(page, href)
    if t:
        return t
    if re.match(r"^[a-z]+:", href) or href.startswith("//"):
        return None
    path = href.split("#", 1)[0]
    if not path:
        return page
    t = (page.parent / path).resolve()
    try:
        rel = t.relative_to(PD)
    except ValueError:
        return None
    if rel.parts and rel.parts[0] in ("cs", "as", "ks"):
        t = ROOT / rel
        if t.is_dir():
            t = t / "index.html"
        return t if t.exists() else None
    return None


def _page_name(text: str) -> str:
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    s = html.unescape(m.group(1)).strip() if m else ""
    return re.split(r"\s*[|｜]\s*(?:Project Design|プロジェクトデザイン論?|pjdhiro)|\s+—\s+pjdhiro", s)[0].strip()


def _plain(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def _anchor_heading(text: str, aid: str) -> str | None:
    """アンカーの見出しの文。h・summary・data-peek-title・中の最初の見出し。取れなければ None。"""
    i = text.find(f'id="{aid}"')
    if i < 0:
        return None
    s = text.rfind("<", 0, i)
    end = text.find(">", i)
    tag = re.match(r"<(\w+)", text[s:]).group(1)
    peek = re.search(r'data-peek-title="([^"]*)"', text[s:end + 1])
    if re.fullmatch(r"h[1-6]|summary", tag):
        return _plain(text[end + 1:text.find(f"</{tag}>", end)])
    if peek:
        return html.unescape(peek.group(1))
    if tag == "a" and text[end + 1:end + 5] == "</a>":
        # 文の中に打ったアンカーは、それを含む節の見出し（直前の h・summary）
        heads = list(re.finditer(r"<(h[2-6]|summary)[^>]*>(.*?)</\1>", text[:s], re.S))
        heads = [h for h in heads if _plain(h.group(2)) not in ("出典", "詳しく")]
        return _plain(heads[-1].group(2)) if heads else ""
    m = re.search(r"<(h[2-6]|summary)[^>]*>(.*?)</\1>", text[end + 1:end + 1500], re.S)
    return _plain(m.group(2)) if m else ""


def check_titles() -> int:
    pages = sorted(PD.glob("reader/*.html")) + sorted(PD.glob("ai-collab/*.html")) + sorted(PD.glob("joushiki/*.html")) + [PD / "index.html"] + sorted(PD.glob("content/**/*.html"))
    # cs・as・ks は git に入っているものだけ（手元だけの素材の HTML は見ない）
    listed = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--", "cs/*.html", "as/*.html", "ks/*.html"],
                            capture_output=True, text=True).stdout.split()
    pages += [ROOT / f for f in sorted(listed)]
    bad = []
    for p in pages:
        text = p.read_text(encoding="utf-8")
        for m in CARD.finditer(text):
            href = m.group(2)
            if "#" not in href:
                continue
            aid = html.unescape(href.split("#", 1)[1])
            target = _target_any(p.resolve(), href)
            where = f"{p.relative_to(ROOT)} → {href}"
            if not target:
                bad.append(f"{where}：行き先が無い")
                continue
            ttext = target.read_text(encoding="utf-8")
            head = _anchor_heading(ttext, aid)
            if head is None:
                bad.append(f"{where}：行き先にアンカーが無い")
                continue
            name = _page_name(ttext)
            if head and (head in name or re.match(r"<h1\b", ttext[ttext.rfind("<", 0, ttext.find(f'id="{aid}"')):])):
                continue  # ページの題を指すアンカーは、ページの頭と同じに扱う
            title = _plain(TITLE.search(m.group(4)).group(1))
            url = _plain(URL.search(m.group(4)).group(1))
            sep = ": " if p.name.endswith("-en.html") else "："
            # 英語のページから日本語のページを指すカードは、題を英訳して「(in Japanese)」を添える。形と URL の行だけを見る（2026-12-30）
            if p.name.endswith("-en.html") and title.endswith("(in Japanese)") and sep in title:
                name = title.split(sep, 1)[0]
            # 題に副題（「 — 」の後ろ）を足したページは、副題の前の短い名でもよい（2026-12-16・ks・as の題）
            names = {name, re.split(r"\s+—\s+", name)[0]}
            # Love駆動開発から分けたページは「Love駆動開発：〜」の題で、カードは「〜」の短い名でもよい（2026-12-21）
            names |= {re.sub(r"^(Love駆動開発：|Love-Driven Development: )", "", n) for n in names}
            # 英語版が無いページへの、英語のページのカードは、訳した題に (in Japanese) を付けていればよい（2026-12-29）
            to_ja = p.name.endswith("-en.html") and not target.name.endswith("-en.html")
            if to_ja and ": " in title and title.endswith("(in Japanese)"):
                pass
            elif not any(title.startswith(n + sep) and len(title) > len(n + sep) for n in names):
                bad.append(f"{where}：題「{title}」→「{name}{sep}{head or '章名'}」の形に")
            if not url.endswith("#" + href.split("#", 1)[1]) and not url.endswith("#" + aid):
                bad.append(f"{where}：URL の行「{url}」→ #{aid} まで書く")
    for b in bad:
        print("   " + b)
    if bad:
        print("   章を指すカードは、題を「ページ名：章名」に、URL の行を #アンカー まで書く。読み物は正本の READER-*.md を直す")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    if sys.argv[1:] == ["--check-titles"]:
        sys.exit(check_titles())
    sys.exit("使い方: python3 -I pd/scripts/linkcard_thumbs.py --check | --check-titles")
