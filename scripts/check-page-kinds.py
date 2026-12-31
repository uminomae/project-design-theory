#!/usr/bin/env python3
"""公開の HTML のナレッジタイプの印を確かめる（pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§5。2026-12-16）。

- ナレッジタイプの印 <meta name="pd-knowledge-type">（ソフトウェアのたとえの種類）が一つあり、値が決まりの中にある。
  pd・cs・as・ks の全部で止める。値を決めていないページ（ROLE_PENDING）だけは、知らせるだけ。
- 値の一覧（ROLES）は、設計図書 §4 の表の「印の値」の列と同じでなければ止める。
- 置き場の印 <meta name="pd-knowledge-place">（層 1・§4.0。2026-12-17）が一つあり、値が決まりの中にある。
  本体（src）のページにも書く（2026-12-17 に決めた。印が無いページは止める）。置き場の値の一覧（PLACES）も、設計図書 §4.0 の表と同じでなければ止める。
  置き場が外（outside）と、ナレッジタイプが outside とは、必ず組になる。
- 文責の印 <meta name="pd-knowledge-authorship">（§4.1。2026-12-17）が一つあり、値が決まりの中にある。
  人間（pjdhiro）のチェックがどこまで入っているかの物差し。外（outside）のページは outside と組になる。
- 帯の行（§10.2 の 3・4。2026-12-18）：帯のあるページは「状態」と「正本」の行を持つ。欠けたら止める。
- 状態の印（§10.1 の段 2。2026-12-17）：帯に「状態」の行があるページと雛形には <meta name="pd-page-status"> が一つあり、
  値は draft（工事中）・polish（推敲中・内容確定）・beta（随時更新中）のどれかで、帯の文と合う。「状態」の行が無いページには付けない。
  noindex・JSON-LD との照らしは check-public-notices.mjs の stage が、この印を基準にして行う。
- ページのメタデータの照らし（§10.1 の決まりの表・移行の段 1 で数え始め、段 4 で止める検査に上げた。2026-12-17）。照らすのは、帯の注記「依頼して作りました」と文責の claude-request、
  レビューの台帳（pd/content/reviews.json）のしっくり感と文責の claude-*、帯の「正本」のリンク先が repo にあるか。
- アダプタの印（§8.7。わけは 2026-12-24・#290）：種類がアダプタのページと雛形は、束ねる約束（pd-adapts-hub）・つなぐもの（pd-adapts-members）・
  なぜつなげるのか（pd-adapts-ground。「値 | 一行」）を一つずつ持つ。わけの値の一覧（GROUNDS）は、設計図書 §6 の表と同じでなければ止める。
  アダプタでないページは、わけを持たない。英語版（-en.html）のわけの値は、日本語版と同じ。
- やり方の紹介の目印 <meta name="pd-page-subject" content="pjdhiro-method">（2026-12-13）を持つページは、
  <body> にも data-page-subject="pjdhiro-method" を持つ。

対象は .github/workflows/pages.yml が本体として写す HTML（index・404・reader・translations・redirects/reader・src・content）と、cs・as・ks・blog（blog は 2026-12-18 から）。
開発用の見本（src/backgrounds/・src/shaders/diag.html）としまったページ（reader/archive/）は除く。
見るのは git が追うファイル（と、まだ add していない新しいファイル）だけ。.gitignore で外した原典の写し
（cs/knowledge/raw/ の Shift_JIS の HTML など）は公開されないので見ない（2026-12-17）。
"""
import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from page_marks import BAND_HANDWRITTEN, SOURCE_RE, band_rows_missing, metas  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd")
# ナレッジタイプの値（DESIGN-page-kinds.md §4。outside は種類の外：転送・404・しまったもの・開発用の見本）
ROLES = {"map", "proc", "std-lib", "own-lib", "ext-lib", "adapter", "test", "log", "other", "outside"}
# 置き場の値（DESIGN-page-kinds.md §4.0 の層 1。2026-12-17 に readme と app を層 2 から外し、層 1 の説明と道具にした）
PLACES = {"readme", "docs", "src", "vendor", "bin", "outside"}
# ナレッジタイプの印を見る束（pd のほかに。pages.yml はディレクトリごと出す）。blog も公開されるので見る（2026-12-18・判断 j8）
ROLE_OTHER_ROOTS = ("cs", "as", "ks", "blog")
# 束の中で、pages.yml が公開から外すもの（REPO からの相対の道の頭）
OTHER_HIDDEN = ("blog/_template/", "blog/_thumbs-src/")
# 文責の値（DESIGN-page-kinds.md §4.1。2026-12-17。確かめられないものは Claude の側に置き、pjdhiro の判断が入るたびに書き換える）
AUTHORSHIPS = {"pjdhiro-view", "pjdhiro-question", "claude-request", "claude-own", "external", "outside"}
# アダプタの「なぜつなげるのか」の値（DESIGN-page-kinds.md §6。2026-12-24・#290）
GROUNDS = {"same-object", "same-form", "frame", "same-word"}
# 値を決めていないページ。決めたら外す（2026-12-16：意識の構造はしまい、転送ページと archive の写しを outside にした）。
# blog の 5 枚は、検査の対象に入れた（2026-12-18・判断 j8）。値は設計書 §5 の問いで一つに決まらない記事があるので、決まるまで知らせだけ
ROLE_PENDING = set()
# DITA の型（§6）をまだ当てていないページ。決まるまで知らせだけ（blog の 5 枚は 2026-12-18 に当てた）
DITA_PENDING = set()
# 日本語版を目次と部品に分けたあとも、分ける前の形（全部の章の本文）を持つ英語版。訳した版の日本語のページと同じ型のまま置き、
# 今の日本語版の型とは照らさず、知らせる。訳し直して目次の形にしたら外す（2026-12-23）
EN_BEFORE_SPLIT = {"pd/reader/love-driven-dev-en.html"}
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def tracked():
    """git が追う HTML と、まだ add していない新しい HTML（無視されたものは入れない）。REPO からの相対の道。"""
    r = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.html"],
        cwd=REPO, capture_output=True, check=True,
    )
    return {f for f in r.stdout.decode("utf-8").split("\0") if f and os.path.exists(os.path.join(REPO, f))}


TRACKED = None


def is_tracked(rel):
    global TRACKED
    if TRACKED is None:
        TRACKED = tracked()
    return os.path.normpath(rel) in TRACKED


def files():
    os.chdir(ROOT)
    out = ["index.html", "404.html"]
    # AI協働のノートは ai-collab/ にある（2026-12-18）
    for pat in ("reader/**/*.html", "ai-collab/*.html", "joushiki/*.html", "translations/*.html", "redirects/reader/*.html", "src/**/*.html", "content/**/*.html"):
        out += sorted(glob.glob(pat, recursive=True))
    hidden = ("reader/archive/", "src/backgrounds/", "src/shaders/diag.html")
    return [f for f in out if not f.startswith(hidden) and is_tracked(os.path.join("pd", f))]


def roles(s):
    return metas(s, "pd-knowledge-type")


def places(s):
    return metas(s, "pd-knowledge-place")


def place(s):
    """置き場の値。印が一つでなければ ?。"""
    p = places(s)
    return p[0] if len(p) == 1 else "?"


def role_err(f, s):
    r = roles(s)
    if len(r) != 1 or r[0] not in ROLES:
        return f"{f}：pd-knowledge-type が一つでないか、値が決まりの外（{r}）"
    p = places(s)
    if len(p) != 1 or p[0] not in PLACES:
        return f"{f}：pd-knowledge-place が一つでないか、値が決まりの外（{p}）"
    if (place(s) == "outside") != (r[0] == "outside"):
        return f"{f}：置き場の外（pd-knowledge-place outside）と、ナレッジタイプの outside が組になっていない"
    a = metas(s, "pd-knowledge-authorship")
    if len(a) != 1 or a[0] not in AUTHORSHIPS:
        return f"{f}：pd-knowledge-authorship が一つでないか、値が決まりの外（{a}）"
    if (a[0] == "outside") != (r[0] == "outside"):
        return f"{f}：文責の outside と、ナレッジタイプの outside が組になっていない"
    # 原典（vendor）は、外の著者の文そのもの（訳・写し）の置き場。外部ライブラリで文責が external のページと一致する（§4.0・§6。2026-12-18）
    if (place(s) == "vendor") != (r[0] == "ext-lib" and a[0] == "external"):
        return f"{f}：原典の置き場（vendor）と、外部ライブラリ × 文責 external が組になっていない（置き場 {place(s)}・種類 {r[0]}・文責 {a[0]}）"
    return None


def adapter_errs(paths):
    """アダプタの約束・つなぐもの・わけ（§8.7・§6）。paths は REPO からの相対パス。項目のアダプタ（pd-adapts-items）は JSON が持つので、ここでは見ない。"""
    errs, val = [], {}
    for rel in paths:
        s = open(os.path.join(REPO, rel), encoding="utf-8").read()
        g = metas(s, "pd-adapts-ground")
        if roles(s) != ["adapter"]:
            if g:
                errs.append(f"{rel}：アダプタでないのに、つなぐわけの印（pd-adapts-ground）がある")
            continue
        if metas(s, "pd-adapts-items"):
            continue
        for k, name in (("pd-adapts-hub", "束ねる約束"), ("pd-adapts-members", "つなぐもの")):
            v = metas(s, k)
            if len(v) != 1 or not v[0].strip():
                errs.append(f"{rel}：アダプタの{name}の印（{k}）が一つでないか、空")
        kind, _, note = (g[0] if len(g) == 1 else "").partition(" | ")
        if kind not in GROUNDS or not note.strip():
            errs.append(f"{rel}：なぜつなげるのかの印（pd-adapts-ground）が一つでないか、「値 | 一行」の形でないか、値が決まりの外（{g}）")
            continue
        val[rel] = kind
    for rel, v in val.items():
        ja = val.get(re.sub(r"-en(-template)?\.html$", r"\1.html", rel))
        if ja and ja != v:
            errs.append(f"{rel}：英語版のつなぐわけの値（{v}）が、日本語版（{ja}）と違う")
    return errs


def other_files():
    """cs・as・ks・blog の公開の HTML（pages.yml はディレクトリごと出す）。雛形（scripts/）と、pages.yml が外すものは除く。"""
    out = []
    for d in ROLE_OTHER_ROOTS:
        for f in sorted(glob.glob(os.path.join(REPO, d, "**", "*.html"), recursive=True)):
            rel = os.path.relpath(f, REPO)
            if "/node_modules/" in rel or "/scripts/" in rel or rel.startswith(OTHER_HIDDEN) or not is_tracked(rel):
                continue
            out.append(rel)
    return out


def design_roles(head="| 種類 | 印の値 |"):
    """設計図書 §4 の表の「印の値」の列を読む。検査の ROLES（層 1 は PLACES）と食い違えば止める。"""
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd", "knowledge", "research", "site-about", "DESIGN-page-kinds.md")
    vs = set()
    on = False
    for line in open(d, encoding="utf-8"):
        if line.startswith(head):
            on = True
            continue
        if on:
            if not line.startswith("|"):
                break
            m = re.match(r"\|[^|]*\| `([a-z-]+)` \|", line)
            if m:
                vs.add(m.group(1))
    return vs


def authorship(s):
    a = metas(s, "pd-knowledge-authorship")
    return a[0] if len(a) == 1 else "?"


STATUSES = {"draft": r"工事中|[Uu]nder construction", "polish": r"推敲中|[Pp]olishing", "beta": r"随時更新中|[Uu]pdated over time"}


def status_err(f, s):
    """状態の印と帯の「状態」の行の照らし（§10.1 の段 2）。"""
    h = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    if 'http-equiv="refresh"' in h:
        return None
    if re.search(r"<!--STATUS(?::[^>]*)?-->", s):
        # 雛形の状態の行は、生成が印から作る（段 D・2026-12-18）。印が一つで、値が決まりのどれかかだけを見る
        st = metas(s, "pd-page-status")
        if len(st) != 1 or st[0] not in STATUSES:
            return f"{f}：状態の行を印から作る雛形なのに、状態の印（pd-page-status）が一つでないか、値が draft・polish・beta でない（{st}）"
        return None
    line = " ".join(re.sub(r"<[^>]+>", "", x) for x in re.findall(r"(?:状態|Status)\s*[:：].*?(?:<br>|</p>|\n)", h))
    band = [k for k, pat in STATUSES.items() if re.search(pat, line)]
    st = metas(s, "pd-page-status")
    if not band and not st:
        return None
    if len(band) != 1:
        return f"{f}：帯の「状態」の行から、「工事中」「推敲中・内容確定」「随時更新中」のどれかが一つに決まらない（{line[:40]}）"
    if st != band:
        return f"{f}：状態の印（pd-page-status）が帯の「状態」と合わないか、一つでない（印 {st}・帯 {band[0]}）"
    return None


def _load(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_EXPECTED = None


def expected_sources():
    """帯の「正本」の行が指すべきファイル（設計書 §10.2 の 4。2026-12-18）。出力のページ（REPO からの相対）→ 正本（同）。
    生成のページは、生成の道具の原稿。原稿に <!--JA-TEXT:…-->（原典の訳）か <!--正本:…-->（データから作るページ）があれば、それが指すファイル。
    生成の外の手書きのページは、そのページの html。"""
    global _EXPECTED
    if _EXPECTED is not None:
        return _EXPECTED
    out = {}
    for sub, mod in (("pd", "build-reader-lp.py"), ("cs", "build-reader-th.py")):
        root = os.path.join(REPO, sub)
        if sub == "pd":
            pairs = [(str(p[2]), str(p[0])) for p in _load(os.path.join(root, "scripts", mod), "_band_pd").PAGES]
        else:
            # cs の道具は yaml を読み込むので、読み込まずに PAGES の表だけを引く
            t = open(os.path.join(root, "scripts", mod), encoding="utf-8").read()
            blk = re.search(r"^PAGES = \{(.*?)^\}", t, re.S | re.M).group(1)
            pairs = [(os.path.join(root, "reader", k + ".html"), os.path.join(root, v))
                     for k, v in re.findall(r'"([^"]+)":\s*"([^"]+)"', blk)]
        for o, md in pairs:
            src = md
            try:
                body = open(md, encoding="utf-8").read()
            except OSError:
                body = ""
            mk = re.search(r"<!--(?:JA-TEXT|正本):([^>]+?)-->", body)
            if mk:
                src = os.path.normpath(os.path.join(os.path.dirname(md), mk.group(1).strip()))
            out[os.path.relpath(o, REPO)] = os.path.relpath(src, REPO)
    # cs の創造の5段階は別の道具（build-five-stages.py）。日本語は SRC_JA、英語は SRC_EN の写しが正本
    t = open(os.path.join(REPO, "cs", "scripts", "build-five-stages.py"), encoding="utf-8").read()
    for lang, key in (("ja", "SRC_JA"), ("en", "SRC_EN")):
        src = re.search(key + r' = ROOT / "([^"]+)"', t).group(1)
        o = re.search(r'"' + lang + r'": ROOT / "([^"]+)"', t).group(1)
        out[os.path.join("cs", o)] = os.path.join("cs", src)
    _EXPECTED = out
    return out


# 帯を生成の外で手書きするページ（DESIGN-page-kinds.md §10.2・段 C）の表 BAND_HANDWRITTEN は scripts/page_marks.py に置く


def property_notices(paths):
    """§10 の決まりの表の照らし（段 1）。止めずに、食い違いを種類ごとに返す。paths は REPO からの相対パス。"""
    out = {"注記「依頼して作りました」があるのに claude-request でない": [],
           "しっくり感の記録があるのに claude-* のまま": [],
           "帯の「正本」のリンク先が repo に無い": [],
           "帯の「正本」のリンク先が、決まりの正本と違う": [],
           "帯を作る道具が決まっていない（生成の表にも手書きの表 BAND_HANDWRITTEN にも無いか、両方にある）": [],
           "帯に「状態」か「正本」の行が無い（§10.2 の 3・4）": []}
    shikkuri = set()
    try:
        rv = json.load(open(os.path.join(REPO, "pd", "content", "reviews.json"), encoding="utf-8"))
        for page, es in rv.get("pages", {}).items():
            if any(e.get("kind") == "shikkuri" for e in es):
                shikkuri.add(os.path.join("pd", "reader", page))
                shikkuri.add(os.path.join("pd", "ai-collab", page))  # AI協働のノートの置き場（2026-12-18）
    except (OSError, ValueError):
        pass
    for rel in paths:
        s = open(os.path.join(REPO, rel), encoding="utf-8").read()
        a = authorship(s)
        if "依頼して作りました" in s and a != "claude-request":
            out["注記「依頼して作りました」があるのに claude-request でない"].append(f"{rel}（{a}）")
        if rel in shikkuri and a.startswith("claude-"):
            out["しっくり感の記録があるのに claude-* のまま"].append(f"{rel}（{a}）")
        for src in SOURCE_RE.findall(s):
            if not os.path.exists(os.path.join(REPO, src)):
                out["帯の「正本」のリンク先が repo に無い"].append(f"{rel} → {src}")
                continue
            want = expected_sources().get(rel, rel)
            if src != want:
                out["帯の「正本」のリンク先が、決まりの正本と違う"].append(f"{rel} → {src}（決まり：{want}）")
        if '<div class="draft-banner">' in s and (rel in expected_sources()) == (rel in BAND_HANDWRITTEN):
            out["帯を作る道具が決まっていない（生成の表にも手書きの表 BAND_HANDWRITTEN にも無いか、両方にある）"].append(rel)
        for miss in band_rows_missing(s):
            out["帯に「状態」か「正本」の行が無い（§10.2 の 3・4）"].append(f"{rel}（無い行：{'・'.join(miss)}）")
    return out


def dita_errs(paths):
    """DITA の型の印（§6・§11。2026-12-18）。paths は REPO からの相対パス。
    - 種類の外（outside）のページは、型の印を持たない。
    - ほかのページは、型の印 pd-dita-type（§6 の型のどれか）と根拠の印 pd-dita-note（文の頭に決め手：機械・読む・pjdhiro）を一つずつ持つ（DITA_PENDING は知らせだけ）。
    - 英語版（-en.html）は、日本語版と同じ型（EN_BEFORE_SPLIT は、訳した版の型のまま。知らせだけ）。
    - 概念ページの台帳（concept-pages.json）で type が concept のページは pdTerm（根拠の印の頭が「読む」「pjdhiro」のページは、本文で決めた型のまま。2026-12-29）。"""
    sys.path.insert(0, os.path.join(REPO, "pd", "scripts"))
    from dita_table_markup import TYPE_NAMES
    errs, warns, val, why = [], [], {}, {}
    # 足した型の一覧は、設計書 §6 の型の表（| 型 | 元の型 | 定義 | …）の一列目と同じでなければ止める。元の型は DITA の型だけ
    d = open(os.path.join(REPO, "pd", "knowledge", "research", "site-about", "DESIGN-page-kinds.md"), encoding="utf-8").read()
    m = re.search(r"^\| 型 \| 元の型 \| 定義 \|.*?\n((?:\|.*\n)+)", d, re.M)
    design = set(re.findall(r"^\| (pd[A-Za-z]+) \|", m.group(1), re.M)) if m else set()
    mine = {t for t in TYPE_NAMES if t.startswith("pd")}
    if design != mine or not (TYPE_NAMES - mine) <= {"map", "concept", "task", "reference", "glossgroup", "troubleshooting"}:
        errs.append(f"DITA の型の一覧（pd/scripts/dita_table_markup.py）が、設計書 §6 の型の表と食い違う（設計書だけ：{sorted(design - mine)}・道具だけ：{sorted(mine - design)}）")
    # 元の型の列も照らす。設計書の「task（general task）」は括弧の中を道具の値と見る。元の DITA の型の元は仕様のとおり（§6・2026-12-18）
    import dita_table_markup
    base = {"glossgroup": "concept", "troubleshooting": "topic"}
    if m:
        for t, b in re.findall(r"^\| (pd[A-Za-z]+) \| ([^|]+?) \|", m.group(1), re.M):
            mb = re.search(r"（(.+?)）", b)
            base[t] = mb.group(1) if mb else b
    tool = {t: b for t, b in dita_table_markup.TYPES if not b.startswith("—")}
    if tool != base:
        diff = sorted(t for t in set(tool) | set(base) if tool.get(t) != base.get(t))
        errs.append(f"DITA の元の型が、道具（dita_table_markup.py の TYPES）と設計書 §6 の表で食い違う（{diff}）")
    # 生成した数と図が、今の印に合うか。印を足して site-dita を作り直さないと止める（2026-12-18）
    ps = dita_table_markup.pages()
    fig, lead = dita_table_markup.figure(ps), dita_table_markup.lead(ps)
    for rel, need in (("pd/reader/site-dita.html", (fig, lead)),):
        try:
            got = open(os.path.join(REPO, rel), encoding="utf-8").read()
        except OSError:
            continue
        if not all(x in got for x in need):
            errs.append(f"{rel}：DITA の図か概要の数が、今の印（{len(ps)} 枚）と合わない。python3 pd/scripts/build-reader-lp.py で作り直す")
    for rel in paths:
        s = open(os.path.join(REPO, rel), encoding="utf-8").read()
        r = roles(s)
        t, n = metas(s, "pd-dita-type"), metas(s, "pd-dita-note")
        if r == ["outside"]:
            if t or n:
                errs.append(f"{rel}：種類の外（outside）のページに、DITA の型の印がある")
            continue
        if not t and rel in DITA_PENDING:
            warns.append(rel)
            continue
        if len(t) != 1 or t[0] not in TYPE_NAMES:
            errs.append(f"{rel}：DITA の型の印（pd-dita-type）が一つでないか、値が §6 の型の外（{t}）")
            continue
        if len(n) != 1 or not re.match(r"(機械|読む|pjdhiro)：.", n[0]):
            errs.append(f"{rel}：DITA の根拠の印（pd-dita-note）が一つでないか、文の頭に決め手（機械・読む・pjdhiro）が無い")
        val[rel], why[rel] = t[0], n[0].split("：")[0] if n else "機械"
    for rel, v in val.items():
        if rel.endswith("-en.html"):
            ja = rel[: -len("-en.html")] + ".html"
            if ja in val and val[ja] != v and rel in EN_BEFORE_SPLIT:
                print(f"知らせ：{rel}：分ける前の日本語版の訳なので、DITA の型（{v}）が今の日本語版（{val[ja]}）と違う（EN_BEFORE_SPLIT。止めない）")
            elif ja in val and val[ja] != v:
                errs.append(f"{rel}：英語版の DITA の型（{v}）が、日本語版（{val[ja]}）と違う")
    try:
        cp = json.load(open(os.path.join(REPO, "pd", "knowledge", "research", "concept-pages", "concept-pages.json"), encoding="utf-8"))
        for p in cp.get("pages", []):
            h = p.get("html")
            if p.get("type") == "concept" and h and h in val and val[h] != "pdTerm" and why[h] == "機械":
                errs.append(f"{h}：概念ページの台帳に載るのに、DITA の型が pdTerm でない（{val[h]}）")
    except (OSError, ValueError):
        errs.append("概念ページの台帳（concept-pages.json）が読めない")
    return errs, warns


def main():
    errs = []
    dv = design_roles()
    if dv != ROLES:
        errs.append(f"ナレッジタイプの値の一覧が、設計図書 §4 の表と食い違う（設計図書だけ：{sorted(dv - ROLES)}・検査だけ：{sorted(ROLES - dv)}）")
    dp = design_roles("| 置き場 | 印の値 |")
    if dp != PLACES:
        errs.append(f"置き場の値の一覧が、設計図書 §4.0 の表と食い違う（設計図書だけ：{sorted(dp - PLACES)}・検査だけ：{sorted(PLACES - dp)}）")
    dg = design_roles("| なぜつなげるのか | 印の値 |")
    if dg != GROUNDS:
        errs.append(f"つなぐわけの値の一覧が、設計図書 §6 の表と食い違う（設計図書だけ：{sorted(dg - GROUNDS)}・検査だけ：{sorted(GROUNDS - dg)}）")
    tmpl = sorted(os.path.relpath(t, REPO) for t in glob.glob(os.path.join(REPO, "pd", "scripts", "reader-*-template.html")))
    errs += adapter_errs([os.path.relpath(os.path.join(ROOT, f), REPO) for f in files()] + other_files() + tmpl)
    warns = []
    for f in other_files():
        e = role_err(f, open(os.path.join(REPO, f), encoding="utf-8").read())
        if e:
            (warns if f in ROLE_PENDING else errs).append(e)
    for f in files():
        s = open(f, encoding="utf-8").read()
        e = role_err(f, s)
        if e:
            errs.append(e)
        e = status_err(f, s)
        if e:
            errs.append(e)
        if '<meta name="pd-page-subject" content="pjdhiro-method">' in s and 'data-page-subject="pjdhiro-method"' not in s:
            errs.append(f"{f}：やり方の紹介の目印があるのに、<body> に data-page-subject が無い")
    for f in other_files() + sorted(os.path.relpath(t, REPO) for t in glob.glob(os.path.join(REPO, "*", "scripts", "*template*.html"))):
        if f.startswith("pd/") and os.path.relpath(os.path.join(REPO, f), ROOT) in files():
            continue
        e = status_err(f, open(os.path.join(REPO, f), encoding="utf-8").read())
        if e:
            errs.append(e)
    pn = property_notices([os.path.relpath(f, REPO) for f in files()] + other_files())
    for k, v in pn.items():
        errs += [f"{x}：{k}（§10.1）" for x in v]
    # 英語版の最終レビューの行も台帳（pd/content/reviews.json）から生成する（§10.2 の 2・段 D・2026-12-18）。
    # 台帳に無いのに受けたと書く帯は止める（生成との一致は pd/scripts/reader_version.py --check が見る）
    try:
        led = set(json.load(open(os.path.join(REPO, "pd", "content", "reviews.json"), encoding="utf-8")).get("pages", {}))
    except (OSError, ValueError):
        led = set()
    enr = []
    for f in files():
        if not re.search(r"-en\.html$", f):
            continue
        m = re.search(r"Last review:\s*([^<]*)", open(os.path.join(ROOT, f), encoding="utf-8").read())
        if m and not m.group(1).strip().lower().startswith("none yet") and os.path.basename(f) not in led:
            enr.append(f)
    errs += [f"{x}：英語版の帯の最終レビューが、台帳 reviews.json に無いのに受けたと書いている（§10.2 の 2）" for x in enr]
    de, dw = dita_errs([os.path.relpath(os.path.join(ROOT, f), REPO) for f in files()] + other_files())
    errs += de
    if dw:
        print(f"知らせ：DITA の型を決めていないページの印（pd-dita-type）が無い {len(dw)} 件（DITA_PENDING。止めない）")
    if warns:
        print(f"知らせ：値を決めていないページのナレッジタイプの印（pd-knowledge-type）が無い {len(warns)} 件（ROLE_PENDING。止めない）")
    if errs:
        print("\n".join(errs))
        print(f"ERROR: ナレッジタイプの印の食い違い {len(errs)} 件（決まりは pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§5）")
        sys.exit(1)
    # 読み物が言葉で言っている多い・少ないが、今の印でも成り立つか（数は生成するが、言葉は原稿にあるので。2026-12-23）
    for x in _load(os.path.join(REPO, "pd", "scripts", "kind_count_markup.py"), "kind_count_markup").claims():
        print(f"知らせ：今の印では成り立たない言い方 {x}。site-knowledge-type・site-multiview の文を見直す（止めない）")
    for x in _load(os.path.join(REPO, "pd", "scripts", "site_shape_markup.py"), "site_shape_markup").claims():
        print(f"知らせ：今の中身では成り立たない言い方 {x}。site-c4・site-uml を見直す（止めない）")
    print(f"OK：{len(files())} ファイル")



if __name__ == "__main__":
    main()
