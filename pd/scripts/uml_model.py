"""全ページの UML の印を、一つのモデル（JSON）に集める（試み・2026-12-18・Issue #264 と概念の全体地図）。

設計書 DESIGN-page-kinds.md §8.0 の「一つのモデルを多くの図で見る」の、モデルの側を作る。
一枚ずつの図は、今の道具（uml_class_marks・uml_practice_marks・uml_form_marks）が描く。ここは、その読み方を
そのまま使い回し、ページをまたいで重ねるだけで、印の読み方を新しく決めない。

集めるもの：
- 概念ページ（§8.5）：class・general・attr・part・assoc・distinct・constraint・genset・instance と、二つの «interface» の実現（CP の印）
- やり方のページ（§8.6）：operations の持ち主のクラス・操作・«use» と関連の行き先のページ
- アダプタ・テストコード・記録（§8.7）：interface（約束・操作・満たす見方）・tests（約束・制約・条件・場合）・instances（型・姿）
- 公開の HTML の head（pd/pages.json）：ナレッジタイプ・アダプタの束ねる約束とつなぐもの

線の行き先は、印に書いた名のまま持つ。クラスの名に一字ずつ合うものだけを「resolved」にし、近い名を寄せない
（「発達の段階」と「自我の発達段階」を同じとしない）。合わない名は、外の名（このサイトにクラスの無い語）として残す。

クラスに合わない行き先には、理由（why）を添える（2026-12-23・pd/knowledge/research/uml-map/GAPS.md）：
- 別の名のクラス：その名で始まるリンクか題のページが、別の名のクラスを形にしている
- クラスでないページ：そのページはサイトにあるが、class の印を持たない（やり方・アダプタ・目次など）
- 当たるページ無し：題にも、書いたページのリンクの字にも合わない（外の語か、字の違う名）

使い方：python3 -I pd/scripts/uml_model.py [出力の json]
  既定の出力は pd/knowledge/research/uml-map/uml-model.json。生成物で、git には入れない（2026-12-23）。
  build-reader-lp.py が組み立ての終わりに作り直す。無ければ、このコマンドで作る。
"""
import json
import posixpath
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
PD = REPO / "pd"
sys.path.insert(0, str(PD / "scripts"))
import uml_class_marks  # noqa: E402
import uml_form_marks  # noqa: E402
import uml_pages  # noqa: E402
import uml_practice_marks  # noqa: E402

OUT = PD / "knowledge/research/uml-map/uml-model.json"
BASE = "https://uminomae.github.io/project-design-theory/"


def md_files():
    return uml_pages.files()


def page_meta():
    """pd/pages.json から、reader のページの名 → ナレッジタイプ・題・アダプタの束"""
    d = json.loads((PD / "pages.json").read_text(encoding="utf-8"))
    out = {}
    for p in d["pages"]:
        m = re.fullmatch(r"pd/(?:reader|ai-collab|joushiki)/([a-z0-9-]+)\.html", p.get("path", ""))
        if m:
            out[m.group(1)] = p
    at = {html: k for k, (_, html) in uml_pages.SPECIAL.items()}
    out.update({at[p["path"]]: p for p in d["pages"] if p.get("path") in at})
    return out


def slug(p):
    return uml_pages.slug_of(p)


WHY = ("別の名のクラス", "クラスでないページ", "当たるページ無し")
LINK = re.compile(r'\[([^\]]+)\]\(([^)#\s]+\.html)[^)]*\)|<a\b[^>]*?href="([^"#]+\.html)[^"]*"[^>]*>([^<]+)<')


def linked_page(md, name):
    """書いたページの本文で、その名で始まる字のリンクが指すページ（pages.json の path）。無ければ None"""
    for m in LINK.finditer(md):
        text, href = (m.group(1), m.group(2)) if m.group(2) else (m.group(4), m.group(3))
        if text.strip().startswith(name) and "://" not in href:
            path = posixpath.normpath(posixpath.join("reader", href))
            return path if path.startswith(("cs/", "as/", "ks/", "blog/")) else "pd/" + path
    return None


def collect():
    """今の印から組んだモデル（dict）。ファイルは書かない"""
    meta = page_meta()
    pages, errs = [], []
    for p in md_files():
        md = uml_pages.text_of(p)
        if "<!--UML:" not in md:
            continue
        s = slug(p)
        mp = meta.get(s, {})
        rec = {"slug": s, "md": str(p.relative_to(REPO)), "live": bool(mp),
               "url": mp.get("url"), "title": (mp.get("title") or "").split(" | ")[0] or None,
               "knowledgeType": mp.get("knowledgeType"), "form": []}
        try:
            if from_ := uml_class_marks.callers(md):
                rec["callers"] = from_
            if "<!--UML:class " in md or "<!--UML:define " in md:
                c = uml_class_marks.parse(md)
                # define：ほかのページが形にするクラスの、定義の中身を書くページ（設計書 §8.5・試し・2026-12-28）
                form = "define" if c["define"] else "class"
                rec["form"].append(form)
                rec[form] = {
                    "name": c["class"],
                    "general": [{"to": a, "label": b} for a, b in c["general"]],
                    "individual": [{"to": a, "label": b} for a, b in c["individual"]],
                    "attr": [{"name": a, "body": b, "stereo": t} for a, b, t in c["attr"]],
                    **({"op": [{"name": a, "body": b} for a, b in c["op"]]} if c["op"] else {}),
                    **({"wip": dict(c["wip"])} if c["wip"] else {}),
                    "part": [{"to": a, "label": b} for a, b in c["part"]],
                    "assoc": [{"to": a, "label": b, **({"ref": c["named"][(a, b)]} if (a, b) in c["named"] else {})} for a, b in c["assoc"]],
                    "distinct": [{"to": a, "label": b} for a, b in c["distinct"]],
                    "constraint": c["constraint"],
                    "genset": [{"name": a, "subs": b, "strong": t} for a, b, t in c["genset"]],
                    "gensetNone": c["genset_none"],
                    "instance": [{"name": a, "slots": b, "stereo": t} for a, b, t in c["instance"]],
                    "interfaces": [{"name": a, "state": b} for a, b in c["interfaces"]],
                }
            if "<!--UML:operations " in md:
                o = uml_practice_marks.parse(md)
                rec["form"].append("operations")
                rec["operations"] = {"owner": o["class"], "performer": o["who"] or None, "selfClass": o["own"], "unordered": o["free"], "assoc": o["whole"],
                                     "targets": [{"op": n, "to": a.split(" / ") if " / " in a else a, "same": b or None} for n, (a, b) in o["on"].items()],
                                     "flow": {"cycle": o["flow"], **({"back": {"when": o["back"][0], "to": o["back"][1]}} if o["back"] else {}), "steps": [{"op": n, "out": a, "aside": b or None, "how": c or None}
                                                                            for n, (a, b, c) in o["out"].items()]} if o["flow"] else None, "titles": o["titles"],
                                     "ops": [{"name": n, "questions": k, "use": sorted(ln["use"]), "assoc": sorted(ln["assoc"])}
                                             for n, k, ln in o["ops"]]}
            if "<!--UML:interface " in md:
                a = uml_form_marks.interface(md)
                rec["form"].append("interface")
                rec["interface"] = {"name": a["name"], "ops": a["ops"], "realizations": a["realizations"]}
            if "<!--UML:tests " in md:
                t = uml_form_marks.tests(md)
                rec["form"].append("tests")
                rec["tests"] = {"name": t["name"], "constraint": t["constraint"], "conditions": t["conditions"], "cases": t["cases"]}
            if "<!--UML:results " in md:
                t = uml_form_marks.results(md)
                rec["form"].append("results")
                rec["results"] = {"name": t["name"], "constraint": t["constraint"], "conditions": t["conditions"], "cases": t["cases"]}
            if "<!--UML:instances " in md:
                r = uml_form_marks.instances(md)
                rec["form"].append("instances")
                rec["instances"] = {"type": r["name"], "order": r.get("order") or "時の順", "kind": r.get("kind") or None, "via": r.get("via") or None,
                                    "items": [{"name": n, "slots": [list(x) for x in sl]} for n, sl in r["instances"]]}
        except ValueError as e:
            errs.append(f"{rec['md']}：{e}")
            continue
        if isinstance(mp.get("adapts"), dict):
            rec["adapts"] = mp["adapts"]
        if isinstance(mp.get("itemAdapters"), dict):
            rec["itemAdapters"] = [{"id": i["id"], "title": i["title"], "hub": i["hub"], "members": i["members"]}
                                   for i in mp["itemAdapters"].get("items", [])]
        pages.append(rec)

    classes = {}
    for r in pages:
        if "class" in r:
            classes[r["class"]["name"]] = {"slug": r["slug"], "knowledgeType": r["knowledgeType"],
                                           "live": r["live"]}
        elif r.get("operations", {}).get("selfClass"):  # やり方のページ自身がクラスを形にする（§8.6）
            classes[r["operations"]["owner"]] = {"slug": r["slug"], "knowledgeType": r["knowledgeType"], "live": r["live"]}
    edges = []

    def add(kind, frm, to, label, page):
        edges.append({"kind": kind, "from": frm, "to": to, "label": label, "page": page, "resolved": to in classes})

    by_slug = {r["slug"]: r for r in pages}
    for r in pages:
        c = r.get("class") or r.get("define")
        if c:
            for g in c["general"]:
                add("general", c["name"], g["to"], g["label"], r["slug"])
            for a in c["part"]:
                add("part", c["name"], a["to"], a["label"], r["slug"])
            for a in c["assoc"]:
                add("assoc", c["name"], a["to"], a["label"], r["slug"])
            for d in c["distinct"]:
                add("distinct", c["name"], d["to"], d["label"], r["slug"])
            for i in c["interfaces"]:
                edges.append({"kind": "realize", "from": c["name"], "to": i["name"], "label": i["state"] or "中身", "page": r["slug"],
                              "resolved": False, "siteInterface": True})
        o = r.get("operations")
        if o:
            for q in o["assoc"]:  # 操作でない章が指すページ（試し 13 の続き）
                edges.append({"kind": "op-assoc", "from": o["owner"], "to": q, "label": "", "page": r["slug"], "resolved": q in by_slug, "toPage": True})
            for op in o["ops"]:
                for q in op["use"]:
                    edges.append({"kind": "use", "from": f'{o["owner"]}.{op["name"]}()', "to": q, "label": "", "page": r["slug"],
                                  "resolved": q in by_slug, "toPage": True})
                for q in op["assoc"]:
                    edges.append({"kind": "op-assoc", "from": f'{o["owner"]}.{op["name"]}()', "to": q, "label": "", "page": r["slug"],
                                  "resolved": q in by_slug, "toPage": True})
        a = r.get("interface")
        if a:
            for v in a["realizations"]:
                edges.append({"kind": "realize", "from": v, "to": a["name"], "label": "", "page": r["slug"], "resolved": False})
        # アダプタの束ねる約束と、つなぐもの（head の印）。公開のページはその名に、クラスを形にするページならクラスの名に寄せる
        for ad in [r["adapts"]] if r.get("adapts") else []:
            for mem in ad["members"]:
                ms = re.fullmatch(re.escape(BASE) + r"(?:(?:reader|ai-collab|joushiki|(?:cs|as|ks)(?:/reader)?)/([a-z0-9-]+)\.html|(cs|as|ks)/)", mem)
                aim = (ms.group(1) or ms.group(2)) if ms else ""  # cs/ のような入口は、フォルダーの名で呼ぶ
                to = mem
                if aim in by_slug and "class" in by_slug[aim]:
                    to = by_slug[aim]["class"]["name"]
                elif aim:
                    to = "page:" + aim
                edges.append({"kind": "adapts", "from": r["slug"], "to": to, "label": ad["hub"], "page": r["slug"],
                              "resolved": to in classes})
        for kind in ("tests", "results"):
            t = r.get(kind)
            if not t:
                continue
            edges.append({"kind": kind, "from": r["slug"], "to": t["name"], "label": t["constraint"], "page": r["slug"],
                          "resolved": any(x.get("interface", {}).get("name") == t["name"] for x in pages)})

    # クラスに合わない名のうち、サイトのページの題（「とは」と副題を除く）に一字ずつ合うものは、そのページを添える
    site = json.loads((PD / "pages.json").read_text(encoding="utf-8"))["pages"]
    titles = {}
    for sp in site:
        tt = re.split(r" \| | — ", sp.get("title") or "")[0].strip()
        tt = re.sub(r"(とは|の定義)$", "", tt).strip()
        if tt:
            titles.setdefault(tt, sp.get("path"))
    for e in edges:
        if e["kind"] in ("general", "part", "assoc", "distinct") and not e["resolved"] and e["to"] in titles:
            e["toPagePath"] = titles[e["to"]]
    class_at = {uml_pages.SPECIAL.get(v["slug"], ("", f"pd/reader/{v['slug']}.html"))[1]: k for k, v in classes.items()}
    kinds = {sp["path"]: sp.get("knowledgeType") for sp in site}
    mds = {r["slug"]: uml_pages.text_of(REPO / r["md"]) for r in pages}
    off = [e for e in edges if e["kind"] in ("part", "assoc", "distinct") and not e["resolved"]]
    found = {}  # 同じ名は、どれか一枚でページが分かれば、ほかの枚でもそのページと読む
    for e in off:
        path = e.get("toPagePath") or linked_page(mds[e["page"]], e["to"])
        if path in kinds:
            found.setdefault(e["to"], path)
    for e in off:
        path = found.get(e["to"])
        if path not in kinds:
            e["why"] = WHY[2]
            continue
        e["toPagePath"] = path
        if path in class_at:
            e["why"], e["toClass"] = WHY[0], class_at[path]
        else:
            e["why"], e["toKind"] = WHY[1], kinds[path]
    unresolved = {}
    for e in edges:
        if e["kind"] in ("general", "part", "assoc", "distinct") and not e["resolved"]:
            unresolved.setdefault(e["to"], []).append(f'{e["kind"]}:{e["from"]}')
    model = {
        "_about": "全ページの UML の印を一つに集めたモデル。pd/scripts/uml_model.py が正本 md の印から作る。手で直さない。"
                  "線の行き先は印に書いた名のまま。resolved はクラスの名に一字ずつ合うときだけ真。"
                  "toPagePath は、クラスに合わない名が、サイトのページの題（「とは」と副題を除く）に一字ずつ合うか、書いたページのリンクの字の頭に合うときの、そのページ。"
                  "why は、関連と区別の行き先がクラスに合わない理由（WHY の三つ）。",
        "counts": {"pages": len(pages), "classes": len(classes),
                   "byForm": {f: sum(f in r["form"] for r in pages) for f in ("class", "define", "operations", "interface", "tests", "results", "instances")},
                   "why": {k: {w: sum(e["kind"] == k and e.get("why") == w for e in edges) for w in WHY} for k in ("part", "assoc", "distinct")},
                   "byEdge": {k: sum(e["kind"] == k for e in edges) for k in sorted({e["kind"] for e in edges})}},
        "classes": classes,
        "pages": pages,
        "edges": edges,
        "unresolvedNames": dict(sorted(unresolved.items())),
        "errors": errs,
    }
    return model


def main(out=OUT):
    model = collect()
    errs = model["errors"]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(json.dumps(model, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(model["counts"], ensure_ascii=False))
    for e in errs:
        print("読めない：", e, file=sys.stderr)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else OUT))
