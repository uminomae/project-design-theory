#!/usr/bin/env python3
"""題の上の帯の 1 行目（文責）に書くモデル名を、commit の trailer から数え、帯と照らす。

決まり：docs/rules/writing.md §6-8 の 1 と、pd/knowledge/research/site-about/DESIGN-page-kinds.md §10.1
（ページのメタデータの決まりの表・移行の段 3。2026-12-17）。

- 数える commit：そのページの正本（帯の「正本」のリンク先）と雛形（pd/scripts/reader-<名>-template.html など）に
  触れた commit のうち、Co-Authored-By に Claude がある commit。名前を変えた前の名は追う。写した元の別のファイルの
  履歴は数えない（git log --follow は、雛形を写した元の、別のページの commit まで数えてしまう。2026-12-17）。
- 生成（pd・cs の道具）は fill() で帯の <!--MODEL--> を埋める（段 E・2026-12-18）。照らすのは手書きの帯と、生成の遅れ。
- 止める検査にはしない（段 4 で決めた）。いま作る commit の trailer は、その commit の前の検査では数えられないので、
  照らすと一つ遅れて食い違う。check.sh で数を知らせ、食い違ったら --fix で直す。
- モデルの名がある trailer（Claude Opus 5.5 など）を数え、いちばん多いモデルを書く。名は、括弧書き（(1M context) など）を外し、
  語の頭の大小をそろえて数える（claude opus 5.5 も Opus 5.5）。モデルの名でない語（Claude Code など）は名の無い trailer と同じに扱う。
- git が失敗したら止める。数えたページが 0 なら、照らしも生成の fill() も止める（黙って「記録はありません」で埋めない。2026-12-18）。
- ほかのモデルや、モデルの名が無い trailer（Claude <…>）の commit もあれば「ほか」（英語版は and others）。
- 数えた名が今の帯と違っても、すぐには変えない（2026-12-27）。帯の名は文責なので、名の変わる側のモデルがページの全文を
  レビューし、直しを入れてから --accept で台帳（pd/content/byline-reviews.json）に足す。それまでは今の名のまま「レビュー待ち」と知らせる。
  絵や部品の行のような機械的な commit で数が動いても、読んでいないモデルの名は出ない。
- 一つも無ければ「Claude。モデルの記録はありません」（英語版は Claude; no record of the model）。

使い方：
  python3 scripts/count-band-models.py          食い違いの数だけ知らせる（止めない）
  python3 scripts/count-band-models.py --list   食い違うページと、数えた内訳も出す
  python3 scripts/count-band-models.py --accept <ページの html の、根からの道> --model "Opus 5.6" --checked "何を確かめたか"
                                                全文をレビューしたあとに足す。足したら帯を作る道具を回し直す
  python3 scripts/count-band-models.py --fix    手書きの帯のページ（page_marks.BAND_HANDWRITTEN）を直す。
                                                 生成のページは、帯を作る道具を回し直すよう案内する（雛形には <!--MODEL--> しか無い）
"""
import collections
import datetime
import glob
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
from page_marks import BAND_HANDWRITTEN, BAND_RE, SOURCE_RE, band_is_en  # noqa: E402

TRAILER = re.compile(r"^Co-Authored-By:\s*Claude(?:\s+([^<]+?))?\s*<", re.I | re.M)
# モデルの名の形（.githooks/commit-msg と同じ）：系列の名と版。括弧書きは normalize() が外す
MODEL_NAME = re.compile(r"^(Fable|Opus|Sonnet|Haiku)(?: \d+(?:\.\d+)*)?$")
LEDGER = os.path.join(REPO, "pd/content/byline-reviews.json")  # 名を変える前のレビューの台帳
NO_RECORD = ("Claude。モデルの記録はありません", "Claude; no record of the model")
JA = re.compile(r"AI（([^）]*)）")
EN = re.compile(r"AI \(([^)]*)\)")


def git(*a):
    r = subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"ERROR: git {' '.join(a[:2])} が失敗した（{r.stderr.strip()[:200]}）。数えずに止める")
    return r.stdout


def normalize(name):
    """trailer の名をそろえる。括弧書きを外し、空白を一つにし、語の頭を大文字に。モデルの名の形でなければ ""（名の無い trailer と同じ）。"""
    n = re.sub(r"\([^)]*\)", " ", name or "")
    n = " ".join(w[:1].upper() + w[1:].lower() if w[:1].isalpha() else w for w in n.split())
    return n if MODEL_NAME.match(n) else ""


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
                _INFO[sha] = [normalize(m) for m in TRAILER.findall(body)]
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


def ledger():
    with open(LEDGER, encoding="utf-8") as f:
        return json.load(f)


def current_name(rel, en):
    """今のページの帯に出ているモデル名。ページか帯が無ければ None。"""
    try:
        with open(os.path.join(REPO, rel), encoding="utf-8") as f:
            page = f.read()
    except FileNotFoundError:
        return None
    for b in BAND_RE.finditer(page):
        if band_is_en(b.group(1)) == en:
            m = (EN if en else JA).search(b.group(1))
            return m.group(1) if m else None
    return None


def settled(rel, now, want):
    """帯に出す名。名が変わるときは、レビューの台帳のいちばん新しい行が want を認めていれば want、無ければ今の名のまま。"""
    if now is None or now == want or now in NO_RECORD or "<!--" in now:
        return want
    rows_ = ledger()["pages"].get(rel, [])
    return want if rows_ and want in rows_[-1]["names"] else now


def accept(rel, model, note):
    """rel を model が全文レビューした、と台帳に足す。note は、何を確かめたか。"""
    found = [r for r in rows() if r[0] == rel]
    if not found:
        sys.exit(f"ERROR: {rel} は、帯のある公開のページに無い")
    name = normalize(model)
    models, wants = found[0][3], sorted({r[2] for r in found})
    if not name:
        sys.exit(f"ERROR: モデルの名の形でない：{model}（例：Opus 5.6）")
    if name not in models:
        sys.exit(f"ERROR: {name} は、このページの commit の記録に無い（{dict(models)}）")
    top = sorted(models.items(), key=lambda x: (-x[1], x[0]))[0][0]
    changes_top = any(f"Claude {top}" != re.sub(r"( ほか| and others)$", "", r[1]) for r in found)
    if changes_top and name != top:
        sys.exit(f"ERROR: いちばん多いモデルが {top} に変わるので、レビューは {top} が行う")
    data = ledger()
    data["pages"].setdefault(rel, []).append({"names": wants, "model": f"Claude {name}", "date": datetime.date.today().isoformat(), "checked": note})
    data["pages"] = dict(sorted(data["pages"].items()))
    with open(LEDGER, "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"足した：{rel}（{'・'.join(wants)}）。帯を作る道具を回し直す")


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
        name = settled(rel_out, current_name(rel_out, en), expected(models, unnamed, en))
        return band.replace("<!--MODEL-->", name)
    if not touched():
        sys.exit("ERROR: commit の履歴から、触れたファイルが一つも読めない。帯のモデル名を埋めずに止める（count-band-models.py）")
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
    for pat in ("pd/reader/*.html", "pd/ai-collab/*.html", "pd/joushiki/*.html", "pd/translations/*.html", "cs/reader/*.html", "pd/content/experiments/*.html", "ks/*.html"):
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
            en = band_is_en(band)
            m = (EN if en else JA).search(band)
            if not m:
                continue
            srcs = [x for x in SOURCE_RE.findall(band) if os.path.exists(os.path.join(REPO, x))]
            paths = srcs + templates(rel)
            models, unnamed = tally(paths)
            yield rel, m.group(1), expected(models, unnamed, en), models, unnamed, paths


# 生成のページの帯を作る道具（DESIGN-page-kinds.md §10.2 の「帯を作る道具」の表）
GENERATOR = {
    "pd": "python3 pd/scripts/build-reader-lp.py",
    "cs": "python3 cs/scripts/build-reader-th.py と python3 cs/scripts/build-five-stages.py",
}


def main():
    if "--accept" in sys.argv:
        a = sys.argv
        if any(k not in a or a[-1] == k for k in ("--accept", "--model", "--checked")):
            sys.exit('使い方: --accept <ページの html の、根からの道> --model "Opus 5.6" --checked "何を確かめたか"')
        return accept(*(a[a.index(k) + 1] for k in ("--accept", "--model", "--checked")))
    bad = []
    n = 0
    for rel, now, want, models, unnamed, paths in rows():
        n += 1
        if now != want:
            bad.append((rel, now, want, models, unnamed, paths))
    if n == 0:
        sys.exit("ERROR: 帯のある公開のページが一つも数えられない。照らさずに止める（count-band-models.py）")
    wait = [x for x in bad if settled(x[0], x[1], x[2]) != x[2]]
    print(f"知らせ（帯の文責のモデル名・§10.1。止めない）：{n} ページのうち、名を変える前のレビュー待ち {len(wait)}・"
          f"作り直せばそろう {len(bad) - len(wait)}（生成のページは帯を作る道具を回し直す・手書きの帯は --fix）")
    if "--list" in sys.argv:
        for rel, now, want, models, unnamed, paths in bad:
            state = "レビュー待ち" if settled(rel, now, want) != want else "作り直す"
            print(f"  {state} {rel}：帯「{now}」・数えた名「{want}」（{dict(models)}・名の無い commit {unnamed}・{', '.join(paths)}）")
    if "--fix" in sys.argv:
        tools = set()
        for rel, now, want, models, unnamed, paths in bad:
            if rel not in BAND_HANDWRITTEN:
                # 生成のページの雛形・原稿には <!--MODEL--> しか無い。帯を作る道具を回せば、数えた名で埋まる
                tools.add(GENERATOR.get(rel.split("/")[0], "帯を作る道具"))
                continue
            if settled(rel, now, want) != want:
                print(f"  レビュー待ちなので変えない：{rel}（{now} → {want}）")
                continue
            f = os.path.join(REPO, rel)
            s = open(f, encoding="utf-8").read()
            t = s
            for b in BAND_RE.finditer(s):
                old = b.group(0)
                new = old.replace(f"AI（{now}）", f"AI（{want}）").replace(f"AI ({now})", f"AI ({want})")
                t = t.replace(old, new, 1)
            if t != s:
                open(f, "w", encoding="utf-8").write(t)
                print(f"  直した：{rel}")
        for t in sorted(tools):
            print(f"  生成のページは手で直さない。回し直す：{t}")


if __name__ == "__main__":
    main()
