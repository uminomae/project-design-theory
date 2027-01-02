"""雛形の印 <!--CREATION-GALLERY--> を、作品のカードの一覧に替える（2027-01-02・#306）。
読みの正本は knowledge/research/creation-figure/gallery/<id>.json（一作一ファイル）。作品の題・原作・範囲・参照は二か所に書かず、
「心の状態遷移ギャラリー」の正本（state-figure/gallery/<id>.json）から取る。並びは、原作の古い順。図の値だけを content/creation-gallery/<id>.json に写し、
ページの JS（src/reader-creation-gallery.js）が、カードが画面に近づいたときに読んで描く。題・範囲・入れ子の名・参照は、JS なしで読めるよう HTML に置く。
"""
import html
import json

import state_gallery_markup as base

MARK = "<!--CREATION-GALLERY-->"
BAR = "<!--CREATION-GALLERY-BAR-->"
DIR = base.ROOT / "knowledge/research/creation-figure/gallery"
OUT = base.ROOT / "content/creation-gallery"


def load():
    """読みのある作品だけを、原作の古い順に返す。元のギャラリーに無い作品の読みがあれば、ここで止める"""
    there = {f.stem for f in DIR.glob("*.json")}
    works = {n: w for n, w in base.load()}
    if there - set(works):
        raise SystemExit(f"ERROR: 作品の情報（state-figure/gallery）が無い読み：{sorted(there - set(works))}")
    old = sorted((n for n in works if n in there), key=lambda n: base.made(works[n])[1])
    return [(n, works[n], json.loads((DIR / f"{n}.json").read_text(encoding="utf-8"))) for n in old]


def paths():
    """日付の材料"""
    return [DIR / f"{n}.json" for n, _, _ in load()]


def card(name, w, r):
    """前に出すのは、小さな図と、はじめの範囲で生まれたもの。入れ子の範囲と参照は「詳細を開く」に畳む"""
    e = html.escape
    d = r["読み"]
    pub, year = base.made(w)
    links = "".join(f'<li><a href="{e(x["url"])}" target="_blank" rel="noopener">{e(x["名"])}</a></li>' for x in w["参照"])
    nest = "".join(f'<li><p class="sg-at">{e(x["範囲"]["時間"])}</p><p>{e(x["生まれるもの"])}</p></li>' for x in d["入れ子"])
    middle = next(x for x in d["入れ子"] if x["位置"] == "中")
    cap = "生まれてきたもの" if middle["段"]["渦"]["読み"] != "読めない" else "追ったもの（生まれた所は読めない）"
    return (f'<article class="sg-card" id="{name}" data-src="../content/creation-gallery/{name}.json" data-yomi="{e(w["よみ"])}" data-pub="{e(pub)}" data-year="{year}">\n'
            f'<div class="sg-top"><div class="sg-fig"></div>\n'
            f'<header><h2>{e(w["作品"])}</h2><p class="sg-who">{e(w["読み"]["人"])}のまわり</p><p class="sg-made">{e(pub)}・{year}年</p><p class="sg-range">{e(w["範囲"])}の内容に触れます</p></header></div>\n'
            f'<p class="sg-cap">{cap}</p>\n<p class="sg-states">{e(middle["生まれるもの"])}</p>\n'
            f'<details class="sg-more"><summary><span>詳細を開く</span><span>閉じる</span></summary>\n'
            f'<p class="sg-cap">見た範囲（大きい順）</p>\n<ul class="sg-cases">{nest}</ul>\n'
            f'<div class="sg-src"><b>参照</b><ul>{links}</ul></div></details>\n</article>')


def bar(works):
    """並べ替えと絞り込み。JS が動くときだけ出す（hidden を JS が外す）"""
    e = html.escape
    pubs = sorted({base.made(w)[0] for _, w, _ in works}, key=lambda p: (p == base.ORIGINAL, p))
    tens = sorted({base.made(w)[1] // 10 * 10 for _, w, _ in works})
    chip = lambda key, v, label, on="false": f'<button type="button" class="sg-chip" data-{key}="{e(str(v))}" aria-pressed="{on}">{e(label)}</button>'
    return ('<div class="sg-bar" id="sg-bar" hidden>\n<div class="sg-sort" role="group" aria-label="並べ替え">'
            + chip("sort", "old", "古い順", "true") + chip("sort", "new", "新しい順") + chip("sort", "yomi", "あいうえお順")
            + '</div>\n<details class="sg-filter" id="sg-filter"><summary class="sg-chip"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6H20M7 12H17M10 18H14"/></svg>絞り込み</summary>\n'
            f'<div class="sg-group" role="group" aria-label="原作の出版社"><b>原作の出版社</b>{"".join(chip("pub", p, p) for p in pubs)}</div>\n'
            f'<div class="sg-group" role="group" aria-label="原作の年"><b>原作の年</b>{"".join(chip("ten", t, f"{t}年代") for t in tens)}</div></details>\n'
            '<p class="sg-count" id="sg-count" role="status"></p></div>')


def fill(page):
    if MARK not in page:
        return page
    works = load()
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.json"):
        if f.stem not in {n for n, _, _ in works}:
            f.unlink()
    for name, _, r in works:
        (OUT / f"{name}.json").write_text(json.dumps(r["読み"], ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return page.replace(MARK, "\n".join(card(*x) for x in works), 1).replace(BAR, bar(works), 1)
