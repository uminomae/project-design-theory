#!/usr/bin/env python3
"""題の上の帯の 1 行目（文責）に書くモデル名を、commit の trailer から数え、帯と照らす。

決まり：docs/rules/writing.md §6-8 の 1 と、pd/knowledge/research/site-about/DESIGN-page-kinds.md §10.1
（ページのプロパティの決まりの表・移行の段 3。2026-12-17）。

- 数える commit：そのページの正本（帯の「正本」のリンク先）と雛形（pd/scripts/reader-<名>-template.html など）に
  触れた commit のうち、Co-Authored-By に Claude がある commit。名前を変えた前の名は追う。写した元の別のファイルの
  履歴は数えない（git log --follow は、雛形を写した元の、別のページの commit まで数えてしまう。2026-12-17）。
- 生成（pd・cs の道具）は fill() で帯の <!--MODEL--> を埋める（段 E・2026-12-18）。照らすのは手書きの帯と、生成の遅れ。
- 止める検査にはしない（段 4 で決めた）。いま作る commit の trailer は、その commit の前の検査では数えられないので、
  照らすと一つ遅れて食い違う。check.sh で数を知らせ、食い違ったら --fix で直す。
- モデルの名がある trailer（Claude Opus 5.5 など）を数え、いちばん多いモデルを書く。
- ほかのモデルや、モデルの名が無い trailer（Claude <…>）の commit もあれば「ほか」（英語版は and others）。
- 一つも無ければ「Claude。モデルの記録はありません」（英語版は Claude; no record of the model）。

使い方：
  python3 scripts/count-band-models.py          食い違いの数だけ知らせる（止めない）
  python3 scripts/count-band-models.py --list   食い違うページと、数えた内訳も出す
  python3 scripts/count-band-models.py --fix    食い違うページの正本の側（雛形）を直す（帯は生成し直す）
"""
import collections
import glob
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRAILER = re.compile(r"^Co-Authored-By:\s*Claude(?:\s+([^<]+?))?\s*<", re.I | re.M)
SOURCE_RE = re.compile(r'(?:正本：|Source:\s*)<a href="https://github\.com/uminomae/project-design-theory/blob/[^/"]+/([^"#?]+)"')
BAND_RE = re.compile(r'<div class="draft-banner">(.*?)</div>', re.S)
JA = re.compile(r"AI（([^）]*)）")
EN = re.compile(r"AI \(([^)]*)\)")


def git(*a):
    return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True).stdout


_INFO = None


def info():
    """commit ごとの trailer の名（Claude が無い commit は入れない）。一度の git log で読む。"""
    global _INFO
    if _INFO is None:
        _INFO = {}
        for rec in git("log", "--all", "--format=%H%x00%B%x1e").split("\x1e"):
            if "\x00" not in rec:
                continue
            sha, body = rec.strip("\n").split("\x00", 1)
            if TRAILER.search(body):
                _INFO[sha] = [(m or "").strip() for m in TRAILER.findall(body)]
    return _INFO


_TOUCH = None


def touched():
    """パスごとの、触れた commit（名前を変えた前の名も追う）。一度の git log で読む。"""
    global _TOUCH
    if _TOUCH is None:
        _TOUCH = collections.defaultdict(set)
        alias = {}  # 前の名 → 今の名
        sha = None
        for line in git("log", "--format=>%H", "--name-status", "-M", "HEAD").splitlines():
            if line.startswith(">"):
                sha = line[1:]
                continue
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            if parts[0].startswith("R") and len(parts) == 3:
                old, new = parts[1], parts[2]
                cur = alias.get(new, new)
                _TOUCH[cur].add(sha)
                alias[old] = cur
            else:
                p = parts[-1]
                _TOUCH[alias.get(p, p)].add(sha)
    return _TOUCH


def tally(paths):
    """paths に触れた commit の trailer を数える。(モデルごとの数, 名の無い commit の数)。"""
    shas = set()
    for p in paths:
        shas |= touched().get(p, set())
    models = collections.Counter()
    unnamed = 0
    for sha in shas:
        names = info().get(sha)
        if names is None:
            continue
        named = [n for n in names if n]
        if named:
            for n in set(named):
                models[n] += 1
        else:
            unnamed += 1
    return models, unnamed


def expected(models, unnamed, en):
    if not models:
        return "Claude; no record of the model" if en else "Claude。モデルの記録はありません"
    top = sorted(models.items(), key=lambda x: (-x[1], x[0]))[0][0]
    others = len(models) > 1 or unnamed > 0
    if en:
        return f"Claude {top}" + (" and others" if others else "")
    return f"Claude {top}" + (" ほか" if others else "")


def fill(page_html, rel_out):
    """生成の途中の頁の帯にある <!--MODEL--> を、数えた名で埋める（段 E・2026-12-18）。

    正本は帯の正本のリンク先、雛形は templates(rel_out)。照らす rows() と同じ読み方にする。
    """
    def one(b):
        band = b.group(0)
        if "<!--MODEL-->" not in band:
            return band
        en = "AI (<!--MODEL-->)" in band
        srcs = [x for x in SOURCE_RE.findall(band) if os.path.exists(os.path.join(REPO, x))]
        models, unnamed = tally(srcs + templates(rel_out))
        return band.replace("<!--MODEL-->", expected(models, unnamed, en))
    return BAND_RE.sub(one, page_html)


def templates(page):
    stem = os.path.splitext(os.path.basename(page))[0]
    area = page.split("/")[0]
    out = []
    for pat in (f"{area}/scripts/reader-{stem}-template.html", f"{area}/scripts/{stem}-template.html"):
        out += glob.glob(os.path.join(REPO, pat))
    return [os.path.relpath(p, REPO) for p in out]


def pages():
    known = set(git("ls-files").split("\n"))
    # 生成の外の手書きの帯のページ（感情の球・ks の読み物）も数える（DESIGN-page-kinds.md §10.2・2026-12-18）
    for pat in ("pd/reader/*.html", "pd/translations/*.html", "cs/reader/*.html", "pd/content/experiments/*.html", "ks/*.html"):
        for p in sorted(glob.glob(os.path.join(REPO, pat))):
            rel = os.path.relpath(p, REPO)
            if rel in known:
                yield rel


def rows():
    for rel in pages():
        s = open(os.path.join(REPO, rel), encoding="utf-8").read()
        # 日英が一枚の html のページ（ks）は、帯が言語ごとに二つある。どれも数える
        for b in BAND_RE.finditer(s):
            band = b.group(1)
            en = bool(EN.search(band)) and not JA.search(band)
            m = (EN if en else JA).search(band)
            if not m:
                continue
            srcs = [x for x in SOURCE_RE.findall(band) if os.path.exists(os.path.join(REPO, x))]
            paths = srcs + templates(rel)
            models, unnamed = tally(paths)
            yield rel, m.group(1), expected(models, unnamed, en), models, unnamed, paths


def main():
    bad = []
    n = 0
    for rel, now, want, models, unnamed, paths in rows():
        n += 1
        if now != want:
            bad.append((rel, now, want, models, unnamed, paths))
    print(f"知らせ（帯の文責のモデル名・§10.1。止めない。直すときは --fix）：{n} ページのうち、数えた名と帯が食い違う {len(bad)}")
    if "--list" in sys.argv:
        for rel, now, want, models, unnamed, paths in bad:
            print(f"  {rel}：帯「{now}」・数えた名「{want}」（{dict(models)}・名の無い commit {unnamed}・{', '.join(paths)}）")
    if "--fix" in sys.argv:
        for rel, now, want, models, unnamed, paths in bad:
            tpl = [p for p in paths if "template" in p]
            for p in tpl or [rel]:
                f = os.path.join(REPO, p)
                s = open(f, encoding="utf-8").read()
                t = s
                for b in BAND_RE.finditer(s):
                    old = b.group(0)
                    new = old.replace(f"AI（{now}）", f"AI（{want}）").replace(f"AI ({now})", f"AI ({want})")
                    t = t.replace(old, new, 1)
                if t != s:
                    open(f, "w", encoding="utf-8").write(t)
                    print(f"  直した：{p}")


if __name__ == "__main__":
    main()
