#!/usr/bin/env python3
"""UML全体図（reader/uml-overview.html）の並べ方のデータ、src/content/uml-overview.json を見る道具（2026-12-27）。

    python3 pd/scripts/uml_overview.py --check    名の誤り・二重・本文に無い引用を知らせる

並べ方（views）は JSON を手で直す。クラスと関連の線は page-relations.json（UML の印から自動で作る）から来るので、ここには書かない。
図を描くのは src/ui/uml-overview.js。ここの expand() は、JavaScript の無い画面と LLM が読む一覧を、同じ JSON からページに入れる。
名の誤りと二重は検査で止める。引用は、本文が書き直されると合わなくなるので、知らせるだけにする。
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
DATA = PD / "src/content/uml-overview.json"
CLASSES = PD / "src/content/page-relations.json"
PAGE = PD / "reader/uml-overview.html"


def load():
    return json.loads(DATA.read_text(encoding="utf-8")), {n["name"]: n for n in json.loads(CLASSES.read_text(encoding="utf-8"))["nodes"]}


def seal():
    return hashlib.sha256(DATA.read_bytes()).hexdigest()[:16]


def wrong(d, at):
    """止める誤り"""
    out = []
    for v in d["views"]:
        names = [c["class"] for x in v["layers"] for c in x["classes"]]
        boxes = set(names)
        put = names + [x["class"] for x in v.get("include", [])] + [x["class"] for x in v.get("undecided", [])]
        out += [f'{v["id"]}：「{n}」というクラスは無い' for n in put if n not in at]
        out += [f'{v["id"]}：「{n}」が二度出ている' for n in sorted(set(put)) if put.count(n) > 1]
        out += [f'{v["id"]}：include の先「{x["in"]}」が layers に無い' for x in v.get("include", []) if x["in"] not in boxes]
        out += [f'{v["id"]}：線の端「{n}」が layers に無い' for x in v.get("lines", []) for n in (x["from"], x["to"]) if n not in boxes]
    ids = [v["id"] for v in d["views"]]
    return out + [f"id「{i}」が二度出ている" for i in sorted(set(ids)) if ids.count(i) > 1]


def missing(d):
    """知らせるだけのもの：本文に見つからない引用"""
    import uml_model
    m = uml_model.collect()
    md = {p["slug"]: p["md"] for p in m["pages"]}
    plain = lambda s: re.sub(r"\]\([^)]*\)", "]", re.sub(r"(?s)<!--.*?-->|<[^>]+>|\*\*", "", s))
    out = []
    for v in d["views"]:
        for c in (c for x in v["layers"] for c in x["classes"] if c.get("quote")):
            k = m["classes"].get(c.get("from") or c["class"])
            if not k or c["quote"] not in plain(Path(md[k["slug"]]).read_text(encoding="utf-8")):
                out.append(f'{v["id"]}：「{c["class"]}」の引用が、ページの文に見つからない：{c["quote"]}')
    return out


def expand(body):
    """正本 md の <!--UML-OVERVIEW:figure--> に、層ごとの一覧を入れる。画面では、部品が図に置き換える"""
    if "<!--UML-OVERVIEW:" not in body:
        return body, []
    d, at = load()
    e = html.escape
    link = lambda n: f'<a href="../{e(at[n]["path"])}">{e(n)}</a>' if n in at else e(n)
    out = [f'<div class="pr" data-uml-overview data-seal="{seal()}"><p>図は、JavaScript の動く画面で出ます。下は、並べ方ごとの、図に置いたクラスの一覧です。</p>']
    for v in d["views"]:
        out.append(f'<p><b>{e(v["button"])}</b>（{e(v["date"])}）：{e(v["lead"])}</p>')
        inn = {}
        for x in v.get("include", []):
            inn.setdefault(x["in"], []).append(x["class"])
        for x in v["layers"]:
            item = lambda c: "<li>" + link(c["class"]) + (f'（{"・".join(map(link, inn[c["class"]]))}を含む）' if c["class"] in inn else "") \
                + (f'：「{e(c["quote"])}」' if c.get("quote") else "") + (f'（{e(c["note"])}）' if c.get("note") else "") + "</li>"
            out.append(f'<details><summary>{e(x["name"])}（{len(x["classes"])}）</summary><ul>' + "".join(map(item, x["classes"])) + "</ul></details>")
        if v.get("undecided"):
            out.append(f'<details><summary>迷って、まだ置いていないもの（{len(v["undecided"])}）</summary><ul>' + "".join(f'<li>{link(x["class"])}：{e(x["why"])}</li>' for x in v["undecided"]) + "</ul></details>")
    reading = "".join(f"<li>{e(t)}</li>" for v in d["views"] for t in v["reading"])
    return body.replace("<!--UML-OVERVIEW:figure-->", "".join(out) + "</div>").replace("<!--UML-OVERVIEW:reading-->", f"<ul>{reading}</ul>"), [DATA]


def behind():
    """検査の一行。合っていれば空"""
    bad = wrong(*load())
    if bad:
        return f"{DATA.name}：" + "／".join(bad)
    if f'data-seal="{seal()}"' not in (PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""):
        return f"reader/{PAGE.name} の一覧が {DATA.name} と違う。build-reader-lp.py で組み直す"
    return ""


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        raise SystemExit(__doc__)
    sys.path.insert(0, str(PD / "scripts"))
    for line in missing(load()[0]):
        print("知らせ：" + line)
    why = behind()
    print(why or f"{DATA.name}：クラスの名とページの一覧に合う")
    raise SystemExit(bool(why))
