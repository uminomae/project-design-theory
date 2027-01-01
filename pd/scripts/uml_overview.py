#!/usr/bin/env python3
"""UML全体図（reader/uml-overview.html）の並べ方のデータ、src/content/uml-overview.json を見る道具（2026-12-27）。

    python3 pd/scripts/uml_overview.py --check    名の誤り・二重・本文に無い引用を知らせる

並べ方（views）は JSON を手で直す。クラスと関連の線は page-relations.json（UML の印から自動で作る）から来るので、ここには書かない。
図を描くのは src/ui/uml-overview.js。ここの expand() は、JavaScript の無い画面と LLM が読む一覧を、同じ JSON からページに入れる。
名の誤りと二重は検査で止める。引用は、本文が書き直されると合わなくなるので、知らせるだけにする。
"""
import collections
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
ENGLISH = PD / "src/content/uml-overview-en.json"  # 英語版の言葉（手で直す）


def load():
    return json.loads(DATA.read_text(encoding="utf-8")), {n["name"]: n for n in json.loads(CLASSES.read_text(encoding="utf-8"))["nodes"]}


def seal():
    return hashlib.sha256(DATA.read_bytes() + CLASSES.read_bytes()).hexdigest()[:16]


def wrong(d, at):
    """止める誤り"""
    out = []
    for v in d["views"]:
        if v.get("auto"):  # 関連の線だけから計算する並べ方
            out += [f'{v["id"]}：auto は "lines" か "hubs" だけ'] if v["auto"] not in ("lines", "hubs") else []
            hubs = [x["class"] for x in v.get("hubs", [])]
            out += [f'{v["id"]}：hubs には、違うクラスを二つ書く（auto が "hubs" のときだけ）'] if len(set(hubs)) != (2 if v["auto"] == "hubs" else 0) or len(hubs) > 2 else []
            out += [f'{v["id"]}：「{n}」というクラスは無い' for n in hubs if n not in at]
            out += [f'{v["id"]}：auto の並べ方に「{k}」は書けない' for k in ("layers", "include", "lines", "undecided") if k in v]
            continue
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
        for c in (c for x in v.get("layers", []) for c in x["classes"] if c.get("quote")):
            k = m["classes"].get(c.get("from") or c["class"])
            if not k or c["quote"] not in plain(Path(md[k["slug"]]).read_text(encoding="utf-8")):
                out.append(f'{v["id"]}：「{c["class"]}」の引用が、ページの文に見つからない：{c["quote"]}')
    return out


def untranslated():
    """知らせるだけのもの：英語の言葉がまだ無い、クラスの名と文"""
    en, base, d = (json.loads(p.read_text(encoding="utf-8")) for p in (ENGLISH, CLASSES, DATA))
    out = [f'英語版：クラスの名「{n["name"]}」の英語が無い' for n in base["nodes"] if n["name"] not in en["names"]]
    texts = [t for x in base["links"] for _, t in x["says"]]
    boxes = [n["box"] for n in base["nodes"] if n.get("box")]
    texts += [t for b in boxes for t in (*(t for pair in b["attr"] for t in pair), *b["op"], *b["wip"].values()) if re.search("[ぁ-んァ-ヶ一-龥]", t) and t not in en["names"]]
    for v in d["views"]:
        texts += [v["button"], v["lead"], *v["reading"], *(x["side"] for x in v.get("hubs", [])), *(x["text"] for x in v.get("lines", [])), *(x["why"] for x in v.get("undecided", []))]
        for x in v.get("layers", []):
            texts += [x["name"], *(c[k] for c in x["classes"] for k in ("quote", "note") if c.get(k))]
    return out + [f"英語版：「{t}」の英語が無い" for t in dict.fromkeys(texts) if t not in en["texts"]]


def put(s, v):
    """文の # に、数や名を順に入れる"""
    v = iter(v)
    return re.sub("#", lambda m: next(v), s)


def paths():
    """クラスの名の一覧と、つながる相手の表と、あるクラスからほかへたどる線の本数を数える関数"""
    d, near = json.loads(CLASSES.read_text(encoding="utf-8")), collections.defaultdict(set)
    for x in d["links"]:
        near[x["a"]].add(x["b"])
        near[x["b"]].add(x["a"])

    def reach(s):
        far, q = {s: 0}, [s]
        for x in q:
            for y in sorted(near[x]):
                if y not in far:
                    far[y] = far[x] + 1
                    q.append(y)
        return far
    return [n["name"] for n in d["nodes"]], near, reach


def sides(hubs):
    """二つの入口の並べ方の、近い側ごとのクラスと、線の届かないクラス。決まりは src/ui/uml-overview-layout.js と同じ"""
    names, _, reach = paths()
    a, b = map(reach, hubs)
    side = lambda n: (a.get(n, 99) > b.get(n, 99)) - (a.get(n, 99) < b.get(n, 99))
    got = [n for n in names if n not in hubs and (n in a or n in b)]
    return [sorted((n for n in got if side(n) == s), key=lambda n: (min(a.get(n, 99), b.get(n, 99)), n)) for s in (-1, 0, 1)], [n for n in names if n not in a and n not in b]


def steps():
    """関連の線だけの並べ方の、輪ごとのクラスと、線の届かないクラス。まんなかの決まりは src/ui/uml-overview-layout.js の middle と同じ"""
    names, near, reach = paths()
    far = min((-len(f), sum(f.values()), max(f.values()), -len(near[s]), s, f) for s, f in ((s, reach(s)) for s in sorted(near)))[5]
    return [sorted(c for c in far if far[c] == k) for k in range(max(far.values()) + 1)], [n for n in names if n not in far]


def expand(body):
    """日本語の印と、英語版の印（-en）を、それぞれの言葉で一覧に置き換える"""
    body, files = fill(body, "", lambda s: s, lambda s, *v: put(s, v) if v else s)
    if not re.search("<!--UML-OVERVIEW:(figure|reading)-en-->", body):
        return body, files
    en = json.loads(ENGLISH.read_text(encoding="utf-8"))
    say = lambda s, *v: put(en["texts"].get(s, s), v) if v else en["texts"].get(s, s)
    return fill(body, "-en", lambda s: en["names"].get(s, s), say)[0], [DATA, ENGLISH]


def fill(body, lang, name, t):
    """正本 md の <!--UML-OVERVIEW:figure--> に、層ごとの一覧を入れる。画面では、部品が図に置き換える"""
    if f"<!--UML-OVERVIEW:figure{lang}-->" not in body and f"<!--UML-OVERVIEW:reading{lang}-->" not in body:
        return body, []
    d, at = load()
    e = html.escape

    def link(n):
        if n not in at:
            return e(name(n))
        path = at[n]["path"]
        other = path.replace(".html", "-en.html")
        has = lang and ((PD / other).exists() or any(PD.glob(f"knowledge/research/*/READER-{Path(other).stem}.md")))
        return f'<a href="../{e(other if has else path)}">{e(name(n))}</a>' + (t("（英語版の無いページ）") if lang and not has else "")
    out = [f'<div class="pr" data-uml-overview data-seal="{seal()}"><p>{t("図は、JavaScript の動く画面で出ます。下は、並べ方ごとの、図に置いたクラスの一覧です。")}</p>']
    for v in d["views"]:
        out.append(f'<p><b>{e(t(v["button"]))}</b>{t("（#）", e(v["date"]))}{t("：#", e(t(v["lead"])))}</p>')
        if v.get("auto") == "hubs":
            left, right = (x["class"] for x in v["hubs"])
            groups, apart = sides([left, right])
            for title, names in zip((t("#に近いもの", name(left)), t("どちらからも同じ本数のもの"), t("#に近いもの", name(right)), t("二つの入口から線の届かないもの")), (*groups, apart)):
                out.append(f'<details><summary>{e(title)}{t("（#）", str(len(names)))}</summary><ul>' + "".join(f"<li>{link(n)}</li>" for n in names) + "</ul></details>")
            continue
        if v.get("auto"):
            rings, apart = steps()
            for k, names in enumerate(rings):
                out.append(f'<details><summary>{t("まんなかから # 本先", str(k)) if k else t("まんなか")}{t("（#）", str(len(names)))}</summary><ul>' + "".join(f"<li>{link(n)}</li>" for n in names) + "</ul></details>")
            out.append(f'<details><summary>{t("まんなかから線の届かないもの")}{t("（#）", str(len(apart)))}</summary><ul>' + "".join(f"<li>{link(n)}</li>" for n in apart) + "</ul></details>")
            continue
        inn = {}
        for x in v.get("include", []):
            inn.setdefault(x["in"], []).append(x["class"])
        for x in v["layers"]:
            item = lambda c: "<li>" + link(c["class"]) + (t("（#を含む）", t("・").join(map(link, inn[c["class"]]))) if c["class"] in inn else "") \
                + (t("：「#」", e(t(c["quote"]))) if c.get("quote") else "") + (t("（#）", e(t(c["note"]))) if c.get("note") else "") + "</li>"
            out.append(f'<details><summary>{e(t(x["name"]))}{t("（#）", str(len(x["classes"])))}</summary><ul>' + "".join(map(item, x["classes"])) + "</ul></details>")
        if v.get("undecided"):
            out.append(f'<details><summary>{t("迷って、まだ置いていないもの")}{t("（#）", str(len(v["undecided"])))}</summary><ul>' + "".join(f'<li>{link(x["class"])}{t("：#", e(t(x["why"])))}</li>' for x in v["undecided"]) + "</ul></details>")
    reading = "".join(f'<p><b>{e(t(v["button"]))}</b></p><ul>' + "".join(f"<li>{e(s)}</li>" for s in [*map(t, v["reading"]), t("この並べ方を作った日：#", v["date"])]) + "</ul>" for v in d["views"])
    return body.replace(f"<!--UML-OVERVIEW:figure{lang}-->", "".join(out) + "</div>").replace(f"<!--UML-OVERVIEW:reading{lang}-->", reading), [DATA]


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
    for line in missing(load()[0]) + untranslated():
        print("知らせ：" + line)
    why = behind()
    print(why or f"{DATA.name}：クラスの名とページの一覧に合う")
    raise SystemExit(bool(why))
