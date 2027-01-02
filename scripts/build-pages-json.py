#!/usr/bin/env python3
"""ページの部品表（pd/pages.json）と、印の値の schema（pd/schema/page-marks.json）を作る（2026-12-18）。

ソフトウェアの package.json に当たる一覧。公開のページごとに、URL・題・言語・印（ナレッジタイプ・置き場・文責・状態）・
版・親・呼ぶ先を一件にし、LLM や道具が、どのページを先に読むか・何に依存するかを機械でたどれるようにする。

- 生成物。手で直さない。正本は各ページの HTML（head の印・題・本文のリンク）と、設計図書
  pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§4.0・§4.2・§10.1 の表（値と意味）。
- 対象は scripts/check-page-kinds.py が印を見る公開の HTML（pd・cs・as・ks）のうち、種類の外（outside）を除いたもの。
- 版：題の隣の版（data-reader-version。pd/scripts/reader_version.py が生成で書く）。版の無いページは null。
- 呼ぶ先（calls）：本文（article、無いかリンクが無ければ main、それも無ければ body）から、ほかの公開のページへのリンク。
- 一つのファイルに全部のページが載るので、取り込み（merge）で食い違ったら、どちらかを取らずに作り直して取る。
- 親（parents）：目次（map）のページのうち、このページを呼ぶもの。
- 束ねる約束とつなぐもの（adapts・itemAdapters）：アダプタの head の pd-adapts-hub・pd-adapts-members・pd-adapts-ground（なぜつなげるのか・2026-12-24）と、目次の pd-adapts-items が指す JSON から（2026-12-18）。
- ほかの一覧との役の違い：docs/page-ledger.md は作業者向けの状態の台帳、pd/llms.txt は LLM 向けの散文の案内、
  pd/src/content/search-index.json はサイト内検索の索引。

使い方：
  python3 scripts/build-pages-json.py           作り直す
  python3 scripts/build-pages-json.py --check   今のページから作ったものと食い違えば 1（check.sh）
"""
import html
import importlib.util
import json
import os
import re
import sys
from urllib.parse import urljoin, urlsplit

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pd", "scripts"))
from unlinked_pages import is_held  # noqa: E402

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://uminomae.github.io/project-design-theory/"
OUT = os.path.join(REPO, "pd", "pages.json")
SCHEMA_OUT = os.path.join(REPO, "pd", "schema", "page-marks.json")
SCHEMA_URL = BASE + "schema/page-marks.json"
# 題の上に出すページのメタデータ（src/page-meta.js）が読む小さな表（2026-12-20）。印の名と、head に無い UML の形だけを持つ
META_OUT = os.path.join(REPO, "pd", "src", "content", "page-meta.json")
# ナレッジタイプの英語の名。日本語の名は設計図書 §4 の表から引く
TYPE_EN = {"map": "Map", "proc": "Procedure", "std-lib": "Standard library", "own-lib": "Own library",
           "ext-lib": "External library", "adapter": "Adapter", "test": "Test code", "log": "Log", "other": "Other"}
UML_FORMS = ("class", "define", "operations", "interface", "tests", "results", "instances")
COPY = re.compile(r"-(en|hs|summary)$")
DESIGN = os.path.join(REPO, "pd", "knowledge", "research", "site-about", "DESIGN-page-kinds.md")
DESIGN_GH = "https://github.com/uminomae/project-design-theory/blob/main/pd/knowledge/research/site-about/DESIGN-page-kinds.md"

spec = importlib.util.spec_from_file_location("check_page_kinds", os.path.join(REPO, "scripts", "check-page-kinds.py"))
cpk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cpk)


def meta(s, name):
    m = re.findall(r'<meta name="%s" content="([^"]*)">' % re.escape(name), s)
    return m[0] if len(m) == 1 else None


def url_of(rel):
    """repo からの道 → サイトの URL。pd/ はサイトの根、cs・as・ks はそのまま。"""
    p = rel[3:] if rel.startswith("pd/") else rel
    if p == "index.html":
        return BASE
    if p.endswith("/index.html"):
        p = p[: -len("index.html")]
    return BASE + p


def norm(u):
    """リンク先を、一覧の URL の形にそろえる（# と ? を外し、末の index.html を外す）。"""
    sp = urlsplit(u)
    u = f"{sp.scheme}://{sp.netloc}{sp.path}"
    if u.endswith("/index.html"):
        u = u[: -len("index.html")]
    return u


def body_part(s):
    """本文の範囲。article・main の順に、最初の開きタグから最後の閉じタグまでを取る（入れ子や何枚もあっても切らない）。
    中にリンクが一つも無ければ（中身を JS で描く入口など）次へ移り、どれも無ければ body、それも無ければ全体。"""
    for tag in ("article", "main", "body"):
        a = re.search(r"<%s\b" % tag, s)
        b = s.rfind("</%s>" % tag)
        if a and b > a.start():
            part = s[a.start():b]
            if tag == "body" or re.search(r"<a\b[^>]*\bhref=", part):
                return part
    return s


def design_table(head):
    """設計図書の表（頭の行が head で始まるもの）を、行ごとの欄の並びで返す。"""
    rows, on = [], False
    for line in open(DESIGN, encoding="utf-8"):
        if line.startswith(head):
            on = True
            continue
        if on:
            if not line.startswith("|"):
                break
            if re.match(r"\|\s*-", line):
                continue
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    if not rows:
        sys.exit(f"設計図書に表が無い：{head}")
    return rows


def plain(s):
    return re.sub(r"`([^`]*)`", r"\1", s)


def schema():
    types = [{"const": plain(r[1]), "title": r[0], "description": plain(r[2])} for r in design_table("| 種類 | 印の値 |")]
    places = [{"const": plain(r[1]), "title": r[0], "description": plain(r[3])} for r in design_table("| 置き場 | 印の値 |")]
    auth = [{"const": plain(r[0]), "description": plain(r[1])} for r in design_table("| 値 | 意味 |")]  # 文責の表には名の列が無い
    status = [
        {"const": "draft", "title": "工事中", "description": "帯の状態の行が「工事中」のページ"},
        {"const": "polish", "title": "推敲中・内容確定", "description": "帯の状態の行が「推敲中・内容確定」のページ（内容は固まり、細かい表現の直しが残る）"},
        {"const": "beta", "title": "随時更新中（ベータ版）", "description": "帯の状態の行が「随時更新中（ベータ版）」のページ"},
    ]
    # DITA の型は、道具（pd/scripts/dita_table_markup.py の TYPES・検査が設計書 §6 の表と照らす）から。元の型を説明に書く
    sys.path.insert(0, os.path.join(REPO, "pd", "scripts"))
    import dita_table_markup
    dita = [{"const": t, "description": ("元の型：" + b) if not b.startswith("—") else "DITA 1.3 の元の型（どの足した型にも当たらない残り）"}
            for t, b in dita_table_markup.TYPES]
    # 値の一覧は、検査（check-page-kinds.py）と同じでなければ止める
    for name, got, want in (("ナレッジタイプ", types, cpk.ROLES), ("置き場", places, cpk.PLACES),
                            ("文責", auth, cpk.AUTHORSHIPS), ("状態", status, set(cpk.STATUSES))):
        if {v["const"] for v in got} != set(want):
            sys.exit(f"{name}の値が設計図書と検査で食い違う：{sorted(v['const'] for v in got)} / {sorted(want)}")
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": SCHEMA_URL,
        "title": "Page marks of Project Design Theory",
        "description": "このサイトの公開ページの head に書く印の値と意味。生成物（scripts/build-pages-json.py）で、値と意味の正本は設計図書：" + DESIGN_GH,
        "$defs": {
            "knowledgeType": {"description": "<meta name=\"pd-knowledge-type\">。ナレッジタイプ（層 2）。設計図書 §4", "oneOf": types},
            "knowledgePlace": {"description": "<meta name=\"pd-knowledge-place\">。置き場（層 1）。設計図書 §4.0", "oneOf": places},
            "authorship": {"description": "<meta name=\"pd-knowledge-authorship\">。文責＝人間のチェックの程度。設計図書 §4.2", "oneOf": auth},
            "status": {"description": "<meta name=\"pd-page-status\">。ページの状態。設計図書 §10.1", "oneOf": status},
            "ditaType": {"description": "<meta name=\"pd-dita-type\">。一枚の中身の主の DITA の型（DITA 1.3 の型と、このサイト向けに特殊化した型）。設計図書 §6", "oneOf": dita},
            "page": {
                "type": "object",
                "required": ["url", "path", "title", "lang", "knowledgeType", "knowledgePlace", "authorship", "ditaType"],
                "properties": {
                    "url": {"type": "string", "format": "uri"},
                    "path": {"type": "string", "description": "repo の中の道"},
                    "title": {"type": "string"},
                    "lang": {"type": "string"},
                    "knowledgeType": {"$ref": "#/$defs/knowledgeType"},
                    "knowledgePlace": {"$ref": "#/$defs/knowledgePlace"},
                    "authorship": {"$ref": "#/$defs/authorship"},
                    "ditaType": {"$ref": "#/$defs/ditaType"},
                    "status": {"anyOf": [{"$ref": "#/$defs/status"}, {"type": "null"}], "description": "null は帯に状態の行が無いページ"},
                    "version": {"type": ["string", "null"], "description": "題の隣の版（ver. 1.xxx の数）。null は版の無いページ"},
                    "parents": {"type": "array", "items": {"type": "string", "format": "uri"}, "description": "このページを呼ぶ目次（map）のページ"},
                    "calls": {"type": "array", "items": {"type": "string", "format": "uri"}, "description": "本文からリンクで呼ぶ、ほかの公開のページ"},
                    "adapts": {"$ref": "#/$defs/adapts", "description": "<meta name=\"pd-adapts-hub\"> と <meta name=\"pd-adapts-members\">。アダプタが、どの約束で、何と何をつなぐか。設計図書 §8.7"},
                    "itemAdapters": {"type": "object", "description": "<meta name=\"pd-adapts-items\"> が指す JSON の、種類がアダプタの項目ごとの、束ねる約束と、つなぐもの。設計図書 §8.7",
                                     "properties": {"source": {"type": "string"}, "items": {"type": "array", "items": {
                                         "allOf": [{"$ref": "#/$defs/adapts"}], "properties": {"id": {"type": "string"}, "title": {"type": "string"}}}}}},
                },
            },
            "adapts": {
                "type": "object", "required": ["hub", "members"],
                "properties": {"hub": {"type": "string", "description": "束ねる約束（ページの «interface» の名）"},
                               "members": {"type": "array", "items": {"type": "string"}, "description": "約束でつなぐもの。公開のページなら URL、ほかは名。並びに向きは無い"},
                               "ground": {"type": "object", "required": ["kind", "note"], "description": "<meta name=\"pd-adapts-ground\">。なぜつなげるのか。設計図書 §6",
                                          "properties": {"kind": {"enum": ["same-object", "same-form", "frame", "same-word"]}, "note": {"type": "string"}}}},
            },
        },
        "type": "object",
        "properties": {"pages": {"type": "array", "items": {"$ref": "#/$defs/page"}}},
    }


def pages():
    cwd = os.getcwd()
    rels = ["pd/" + f for f in cpk.files()] + cpk.other_files()
    os.chdir(cwd)
    recs, raw = [], {}
    for rel in rels:
        s = open(os.path.join(REPO, rel), encoding="utf-8").read()
        kt = meta(s, "pd-knowledge-type")
        if kt in (None, "outside") or is_held(rel):
            continue
        t = re.search(r"<title>(.*?)</title>", s, flags=re.S)
        lang = re.search(r'<html[^>]*(?<![\w-])lang="([^"]+)"', s)
        ver = re.search(r'data-reader-version="([^"]+)"', s)
        u = url_of(rel)
        recs.append({
            "url": u,
            "path": rel,
            "title": html.unescape(re.sub(r"\s+", " ", t.group(1)).strip()) if t else "",
            "lang": lang.group(1) if lang else "",
            "knowledgeType": kt,
            "knowledgePlace": meta(s, "pd-knowledge-place"),
            "authorship": meta(s, "pd-knowledge-authorship"),
            "status": meta(s, "pd-page-status"),
            "ditaType": meta(s, "pd-dita-type"),
            "version": ver.group(1) if ver else None,
            "_hub": meta(s, "pd-adapts-hub"), "_members": meta(s, "pd-adapts-members"), "_items": meta(s, "pd-adapts-items"), "_ground": meta(s, "pd-adapts-ground"),
        })
        raw[u] = body_part(s)
    known = {r["url"] for r in recs}
    for r in recs:
        calls = set()
        for h in re.findall(r'<a\b[^>]*\bhref="([^"]+)"', raw[r["url"]]):
            h = html.unescape(h)
            if h.startswith(("#", "mailto:", "javascript:")):
                continue
            t = norm(urljoin(r["url"], h))
            if t in known and t != r["url"]:
                calls.add(t)
        r["calls"] = sorted(calls)
    # クラスと入口を兼ねるページ（設計書 §8.5「入口と定義が分かれたクラス」・試し）も、案内の目次の型なら親に数える
    maps = [r for r in recs if r["knowledgeType"] == "map" or r["ditaType"] == "pdGuideMap"]
    for r in recs:
        r["parents"] = sorted(m["url"] for m in maps if r["url"] in m["calls"])
    # 束ねる約束と、つなぐもの（2026-12-18）：アダプタは head の pd-adapts-hub（約束の名）と pd-adapts-members
    # （「 | 」で区切る。サイトの道ならその URL、ほかは名。三つ以上も対等に並べ、向きは持たない）。
    # JSON の項目のアダプタは、目次のページの pd-adapts-items が指す JSON の adapts（約束と一つ目は共通、項目ごとにその page を足す）
    def side(v, who):
        out = []
        for x in (y.strip() for y in v.split("|")):
            if x.endswith((".html", "/")):
                u = url_of("pd/" + x if not x.startswith(("cs/", "as/", "ks/")) else x)
                if u not in known:
                    sys.exit(f"{who}：つなぐものの道が、公開のページに無い：{x}")
                out.append(u)
            elif x:
                out.append(x)
        return out
    for r in recs:
        hb, mb, it, gr = r.pop("_hub"), r.pop("_members"), r.pop("_items"), r.pop("_ground")
        if r["knowledgeType"] == "adapter" and not (hb and mb):
            print(f"知らせ：{r['path']}：アダプタなのに、head に pd-adapts-hub・pd-adapts-members が無い", file=sys.stderr)
        if hb or mb:
            r["adapts"] = {"hub": hb or "", "members": side(mb or "", r["path"])}
            if gr:
                kind, _, note = gr.partition(" | ")
                r["adapts"]["ground"] = {"kind": kind, "note": note}
        if it:
            d = json.load(open(os.path.join(REPO, it), encoding="utf-8"))
            a = d["adapts"]
            base = side(" | ".join(a["members"]), it)
            items = []
            for w in d["words"]:
                if w.get("kind") != "adapter":
                    continue
                pg = "reader/%s.html" % w.get(a["item_member"], "")
                items.append({"id": w["id"], "title": w["title"], "hub": a["hub"],
                              "members": base + (side(pg, it) if url_of("pd/" + pg) in known else [w["term"]])})
            r["itemAdapters"] = {"source": it, "items": items}
    recs.sort(key=lambda r: r["url"])
    keys = ["url", "path", "title", "lang", "knowledgeType", "knowledgePlace", "authorship", "ditaType", "status", "version", "parents", "calls"]
    return [{**{k: r[k] for k in keys}, **{k: r[k] for k in ("adapts", "itemAdapters") if k in r}} for r in recs]


def uml_forms():
    """正本 md（pd/knowledge の READER-*.md）の UML の印から、ページの名 → 形の並び（uml_model.py と同じ見分け方）。"""
    import subprocess
    ls = subprocess.run(["git", "ls-files", "--cached", "pd/knowledge"],
                        cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    out = {}
    for x in ls:
        name = os.path.basename(x)
        if not (name.startswith("READER-") and name.endswith(".md")):
            continue
        md = open(os.path.join(REPO, x), encoding="utf-8").read()
        forms = [f for f in UML_FORMS if f"<!--UML:{f} " in md]
        if forms:
            out[name[len("READER-"):-3]] = forms
    return out


def page_meta(pages_list):
    """題の上のメタデータの表。ナレッジタイプの名（日英）と、pd のページの UML の形。
    版のページ（-en・-hs・-summary・translations/）は、設計図書 §8.1 のとおり元のページの形を受ける。"""
    names = {plain(r[1]): r[0] for r in design_table("| 種類 | 印の値 |")}
    forms = uml_forms()
    uml = {}
    for p in pages_list:
        m = re.fullmatch(r"pd/(?:reader|translations|ai-collab|joushiki)/([a-z0-9-]+)\.html", p["path"])
        if not m:
            continue
        f = forms.get(COPY.sub("", m.group(1)))
        if f:
            uml[p["path"][3:]] = f
    return {
        "_about": "題の上に出すページのメタデータ（src/page-meta.js）が読む表。生成物（scripts/build-pages-json.py）で、手で直さない。"
                  "ナレッジタイプ・DITA の型・noindex はページの head の印を読み、UML の形だけをここに持つ（正本 md の <!--UML:…--> の印から）。",
        "types": {k: {"ja": names[k], "en": TYPE_EN[k]} for k in TYPE_EN},
        "uml": dict(sorted(uml.items())),
    }


def render():
    plist = pages()
    doc = {
        "$schema": SCHEMA_URL,
        "_about": "ページの部品表。生成物で、手で直さない（scripts/build-pages-json.py）。公開ページごとに、印・版・親（呼ぶ目次）・呼ぶ先（本文のリンク）を並べる。印の値の意味は $schema。",
        "site": BASE,
        "pages": plist,
    }
    return (json.dumps(doc, ensure_ascii=False, indent=1) + "\n",
            json.dumps(schema(), ensure_ascii=False, indent=1) + "\n",
            json.dumps(page_meta(plist), ensure_ascii=False, indent=1) + "\n")


def main():
    check = "--check" in sys.argv[1:]
    out = dict(zip((OUT, SCHEMA_OUT, META_OUT), render()))
    bad = []
    for path, text in out.items():
        cur = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if cur == text:
            continue
        if check:
            bad.append(os.path.relpath(path, REPO))
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8").write(text)
            print("作り直した：" + os.path.relpath(path, REPO))
    if bad:
        print("今のページと食い違う：" + "・".join(bad) + "。python3 scripts/build-pages-json.py で作り直す")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
