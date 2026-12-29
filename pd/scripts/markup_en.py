"""ページの印から組む表・図（kind_count_markup・dita_table_markup・site_shape_markup）の英語。

- 英語の原稿は、日本語の印に -EN を付けて書く（<!--KIND-LEAD-EN-->・<!--C4-BOX-EN:map-->）。中身は日本語と同じ関数で組み、出来た HTML の字だけを英語に替える。数え方と図の形は一つのまま。
- 英語の表は site-about/markup-en-<頭>.json。texts：字の全体（# は数。順を替えるときは {0} {1}）。words：一覧の語。patterns：正規表現と英語（組は words で英語にする）。titles：英語版の無いページの題。
- 英語の無い字があれば止める。ページの題と、"fallback": true の表（DITA の根拠の文）だけは、日本語のまま lang="ja" を付けて出す。
"""
import html
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "pd/knowledge/research/site-about"
JA = re.compile("[\u3005-\u30ff\u4e00-\u9fff\uff01-\uff60]")
PUNCT = (("・", ", "), ("、", ", "), ("。", ". "), ("：", ": "), ("（", " ("), ("）", ")"), ("〔", " ["), ("〕", "]"), ("「", "“"), ("」", "”"),
         ("＋", "+"), ("＝", "="), ("／", " / "), ("\u3000", " "))
_T, _ALL = {}, set()


def titles():
    """英語版のあるページの題（日本語の題 → 英語の題）。_ALL には日本語のページの題を全部入れる。"""
    if not _ALL:
        def one(p):
            m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
            return re.sub(r"\s*\|\s*(Project Design|プロジェクトデザイン|pjdhiro)\s*$", "", html.unescape(m[1]).strip()) if m else ""
        for ja in [REPO / "pd/index.html", *sorted((REPO / "pd").glob("*/*.html"))]:
            en = ja.with_name(ja.name[:-5] + "-en.html")
            if ja.name.endswith("-en.html"):
                continue
            t = html.escape(one(ja), quote=False)
            _ALL.add(t)
            if en.exists():
                _T[t] = html.escape(one(en), quote=False)
    return _T


class Table:
    def __init__(self, prefix):
        self.file = DATA / f"markup-en-{prefix.lower()}.json"
        d = json.loads(self.file.read_text(encoding="utf-8"))
        self.texts, self.marks = d["texts"], d["marks"]
        self.words = sorted(d.get("words", {}).items(), key=lambda x: -len(x[0]))
        self.titles, self.fallback, self.suffix = d.get("titles", {}), d.get("fallback", False), d.get("link_suffix", [])
        self.patterns = [(re.compile(a), b) for a, b in d.get("patterns", [])]
        self.missing = []

    def text(self, t, svg=False):
        """字の一続きを英語にする。英語が無ければ missing に足して、そのまま返す。"""
        if not JA.search(t) and "・" not in t:
            return t
        key = t.strip(" \n")
        if key in self.texts:
            return self.texts[key]
        nums = re.findall(r"\d+", key)
        v = self.texts.get(re.sub(r"\d+", "#", key))
        if v is not None:
            if re.search(r"\{\d+\}", v):
                return re.sub(r"\{(\d+)\}", lambda m: nums[int(m[1])], v)
            for n in nums:
                v = v.replace("#", n, 1)
            return v
        for tb in (titles(), self.titles):
            if key in tb:
                return tb[key]
        for pat, v in self.patterns:
            m = pat.fullmatch(key)
            if m:
                return v.format(*(self.swap(g) for g in m.groups()))
        s = key
        if "・" in key and not self.fallback:  # 題を「・」でつないだ所
            for ja in sorted((x for x in _ALL if len(x) > 3 and x in key), key=len, reverse=True):
                s = s.replace(ja, titles().get(ja) or self.titles.get(ja) or ja)
        s = self.swap(s)
        if not JA.search(s):
            return s
        if (self.fallback or key in _ALL) and not svg:
            return f'<span lang="ja">{t}</span>'
        self.missing.append(key)
        return t

    def swap(self, s):
        """一覧の語と約物を英語にする。"""
        for a, b in self.words:
            s = s.replace(a, b)
        for a, b in PUNCT:
            s = s.replace(a, b)
        return s

    def html(self, s):
        """タグの間の字と、読み上げ・拡大の題を英語にする。"""
        s = re.sub(r'\b(aria-label|data-zoom-title)="([^"]*)"', lambda m: f'{m[1]}="{self.text(m[2], True)}"', s)
        out, svg = [], 0
        for x in re.split(r"(<[^>]*>)", s):
            if x.startswith("<"):
                svg += x.startswith("<svg") - x.startswith("</svg")
                out.append(x)
            else:
                out.append(self.text(x, svg > 0) if x else x)
        return "".join(out)


def fit(svg):
    """箱の中の英語の字が幅を越えるときだけ、字を小さくする。"""
    num = lambda a, tag: re.search(rf'\b{a}="([\d.]+)"', tag)
    rects = [tuple(float(num(a, r)[1]) for a in ("x", "y", "width", "height"))
             for r in re.findall(r"<rect[^>]*>", svg) if all(num(a, r) for a in ("x", "y", "width", "height"))]
    rects.append((0, 0, 960, 9999))

    def one(m):
        tag, t = m[1], m[2]
        if "rotate" in tag or not all(num(a, tag) for a in ("x", "y", "font-size")):
            return m[0]
        x, y, fs = (float(num(a, tag)[1]) for a in ("x", "y", "font-size"))
        a, _, w, _ = min((r for r in rects if r[0] <= x <= r[0] + r[2] and r[1] <= y <= r[1] + r[3] + 2), key=lambda r: r[2])
        room = w - 10 if 'text-anchor="middle"' in tag else a + w - x - 4 if 'text-anchor="end"' not in tag else x - a - 4
        need = sum(1 if ord(c) > 0x2FFF else .6 if 'font-weight="700"' in tag else .52 for c in html.unescape(t)) * fs
        if need <= room:
            return m[0]
        return tag.replace(num("font-size", tag)[0], f'font-size="{max(8.0, round(fs * room / need, 1))}"') + t + "</text>"
    return re.sub(r"(<text[^>]*>)([^<]*)</text>", one, svg)


def english(md, prefix, expand):
    """<!--頭-名-EN(:引数)--> を、日本語の印の中身を英語にしたものに置き換える。"""
    pat = re.compile(rf"<!--({prefix}-[A-Z]+)-EN(:[\w/-]+)?-->")
    if not pat.search(md):
        return md
    t = Table(prefix)

    def one(m):
        if m[1] not in t.marks:
            return m[0]
        ja = expand(f"<!--{m[1]}{m[2] or ''}-->")
        s = t.html(ja[0] if isinstance(ja, tuple) else ja)
        if m[1] in t.suffix:  # 図のある日本語版へのリンク。図の中のリンクには付けない
            s = "".join(x if x.startswith("<svg") else x.replace("</a>", "</a> (in Japanese)") for x in re.split(r"(<svg\b.*?</svg>)", s, flags=re.S))
        return re.sub(r"<svg\b.*?</svg>", lambda g: fit(g[0]), s, flags=re.S)
    md = pat.sub(one, md)
    if t.missing:
        sys.exit(f"ERROR: {t.file.name} に英語の無い字：" + "\n".join(dict.fromkeys(t.missing)))
    return md
