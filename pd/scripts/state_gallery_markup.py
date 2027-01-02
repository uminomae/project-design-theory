"""雛形の印 <!--STATE-GALLERY--> を、作品のカードの一覧に替える（2027-01-02・#304）。
正本は knowledge/research/state-figure/gallery/<id>.json（一作一ファイル）。並びは ORDER。図の値だけを content/state-gallery/<id>.json に写し、
ページの JS（src/reader-state-gallery.js）が、カードが画面に近づいたときに読んで描く。題・範囲・参照は、JS なしで読めるよう HTML に置く。
「選んだ理由」は正本に持ち、ページには文で出さない。だれ向けかの絞り込みは「向き」で決める。
"""
import html
import json
from pathlib import Path

MARK = "<!--STATE-GALLERY-->"
BAR = "<!--STATE-GALLERY-BAR-->"
ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "knowledge/research/state-figure/gallery"
OUT = ROOT / "content/state-gallery"
ORDER = ["slamdunk", "dokidoki-precure", "kiminitodoke", "aquarion", "bocchi", "chi", "frieren", "naruto", "dragonball",
         "evangelion", "cowboy-bebop", "ghost-in-the-shell-sac", "kingdom", "onepiece"]
ORIGINAL = "アニメが原作"
FOR = ["エンジニア", "起業家", "デザイナー"]   # 「向き」に書ける言葉と、スイッチの並び
OTHER = "そのほか"   # 「向き」の無い作品が入るスイッチ
CAP = "似た心の動き、身近な場面では"   # 例の見出し


def load():
    """正本を並びの順に読む。並びと実物の食い違いは、ここで止める"""
    there = {f.stem for f in DIR.glob("*.json")}
    if there != set(ORDER):
        raise SystemExit(f"ERROR: ギャラリーの並び（ORDER）とファイルが合わない：{sorted(there ^ set(ORDER))}")
    works = []
    for name in ORDER:
        w = json.loads((DIR / f"{name}.json").read_text(encoding="utf-8"))
        works.append((name, w))
    return works


def paths():
    """日付の材料"""
    return [DIR / f"{n}.json" for n in ORDER]


def made(w):
    """原作の出版社と年。漫画は連載が始まった号の年、アニメが原作の作品は放送が始まった年"""
    o = w["原作"]
    return o.get("出版社", ORIGINAL), o["年"]


def switch(who):
    """だれ向けかのスイッチ。入・切が、つまみの位置と色で分かる。始めは全部が入"""
    return f'<button type="button" class="sg-switch" role="switch" data-for="{who}" aria-checked="true"><i aria-hidden="true"></i>{who if who == OTHER else who + "向け"}</button>'


def cases(w):
    """現実の場面の例（作った話）。図のどの場面に当たるかは、場面の名で示す。状態の名は、図を描くときに JS が足す"""
    e = html.escape
    scenes = w["読み"]["場面"]
    return [
        f'<li><p class="sg-at"><b>{e(x["場"])}</b>'
        + " → ".join(f'<span data-scene="{n}">{e(scenes[n - 1]["名"])}</span>' for n in x["場面"])
        + f'</p><p>{e(x["文"])}</p></li>' for x in w.get("例", [])]


def card(name, w):
    """前に出すのは、小さな図・状態の移り方・例の一件め。残りの例と参照は「詳細を開く」に畳む"""
    e = html.escape
    d = w["読み"]
    pub, year = made(w)
    links = "".join(f'<li><a href="{e(r["url"])}" target="_blank" rel="noopener">{e(r["名"])}</a></li>' for r in w["参照"])
    items = cases(w)
    ul = lambda part: f'<ul class="sg-cases">{"".join(part)}</ul>\n' if part else ""
    return (f'<article class="sg-card" id="{name}" data-src="../content/state-gallery/{name}.json" data-yomi="{e(w["よみ"])}" data-pub="{e(pub)}" data-year="{year}" data-for="{" ".join(w.get("向き", [OTHER]))}">\n'
            f'<div class="sg-top"><div class="sg-fig"></div>\n'
            f'<header><h2>{e(w["作品"])}</h2><p class="sg-who">{e(d["人"])}</p><p class="sg-made">{e(pub)}・{year}年</p><p class="sg-range">{e(w["範囲"])}の内容に触れます</p></header></div>\n'
            f'<p class="sg-states"></p>\n'
            + (f'<p class="sg-cap">{CAP}</p>\n{ul(items[:1])}' if items else "")
            + f'<details class="sg-more"><summary><span>詳細を開く</span><span>閉じる</span></summary>\n{ul(items[1:])}'
            f'<div class="sg-src"><b>参照</b><ul>{links}</ul></div></details>\n'
            f'</article>')


def bar(works):
    """並べ替えと絞り込み。JS が動くときだけ出す（hidden を JS が外す）"""
    e = html.escape
    pubs = sorted({made(w)[0] for _, w in works}, key=lambda p: (p == ORIGINAL, p))
    tens = sorted({made(w)[1] // 10 * 10 for _, w in works})
    chip = lambda key, v, label: f'<button type="button" class="sg-chip" data-{key}="{e(str(v))}" aria-pressed="false">{e(label)}</button>'
    return ('<div class="sg-bar" id="sg-bar" hidden>\n'
            '<div class="sg-sort" role="group" aria-label="並べ替え">'
            '<button type="button" class="sg-chip" data-sort="add" aria-pressed="true">追加順</button>'
            '<button type="button" class="sg-chip" data-sort="yomi" aria-pressed="false">あいうえお順</button>'
            '<button type="button" class="sg-chip" data-sort="old" aria-pressed="false">古い順</button>'
            '<button type="button" class="sg-chip" data-sort="new" aria-pressed="false">新しい順</button></div>\n'
            f'<div class="sg-for" role="group" aria-label="だれ向けか">{"".join(switch(f) for f in [*FOR, OTHER])}</div>\n'
            '<details class="sg-filter" id="sg-filter"><summary class="sg-chip"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6H20M7 12H17M10 18H14"/></svg>絞り込み</summary>\n'
            f'<div class="sg-group" role="group" aria-label="原作の出版社"><b>原作の出版社</b>{"".join(chip("pub", p, p) for p in pubs)}</div>\n'
            f'<div class="sg-group" role="group" aria-label="原作の年"><b>原作の年</b>{"".join(chip("ten", t, f"{t}年代") for t in tens)}</div></details>\n'
            '<p class="sg-count" id="sg-count" role="status"></p></div>')


def fill(page):
    if MARK not in page:
        return page
    works = load()
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.json"):
        if f.stem not in ORDER:
            f.unlink()
    for name, w in works:
        (OUT / f"{name}.json").write_text(json.dumps(w["読み"], ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return page.replace(MARK, "\n".join(card(n, w) for n, w in works), 1).replace(BAR, bar(works), 1)
