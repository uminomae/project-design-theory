#!/usr/bin/env python3
"""UML の関連（assoc）の印だけで、ページどうしのつながりを並べた図のデータを作る（2026-12-26）。

    python3 -I pd/scripts/uml_relations.py            印から pd/src/content/page-relations.json を作り直す（手で直さない）
    python3 -I pd/scripts/uml_relations.py --check    印と合うか、手で直されていないかを見る（scripts/check-uml-marks.py からも呼ぶ）

図を描くのは pd/src/ui/page-relations.js の一つだけ。図だけのページ（reader/page-relations.html）も、ほかのページの小窓も、同じ JSON を読む。
build-reader-lp.py は、始めに refresh() を呼ぶ。印が変わっていれば作り直し、変わっていなければ何も書かない。

- 点：クラスを形にするページ。線：正本 md の関連の印だけ。ほかの印（一般化・区別・部分・やり方・約束）も、本文のリンクも使わない。
- 向き：印は片方のページに書かれる。どちらに書いてあっても一本の線にまとめ、どちらのページの印かは says に残す。
- 中心：いちばん大きい網の中で、ほかの全部のクラスへたどる線の本数の合計が、いちばん小さいクラス。同じなら、いちばん遠い相手までの本数、
  じかにつながる相手の数（多いほう）、名の順で決める。手で選ばない。大事さや、土台の深さではない。
- 輪：中心から線を何本たどれば届くか。輪の中の並びは、線が短くなるように計算で決める（平面は種を決めた乱数、三次元は乱数なし）。
- 中心から届かない小さな網は、平面の左下に置く。関連の線を持たないクラスと、相手がクラスでない印は、図に入れず outside の一覧に入れる。
- 段を輪で表す書き方は UML に無いので、UML の図とは呼ばない。
- 日付：created は図を初めて作った日で、変えない。rebuilt は印に合わせて組み直した日。並べ方のコードを変えたときは、--force を付けて作り直す。
"""
import collections
import datetime
import hashlib
import html
import json
import math
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uml_model  # noqa: E402
from uml_trunk import width  # noqa: E402
from unlinked_pages import UNLINKED  # noqa: E402


def polar(r, a):
    return r * math.cos(a), r * math.sin(a)


def rows(s, n=9):
    """長い名を、切れ目のよい所で二行に分ける"""
    if len(s) <= n:
        return [s]
    k = next((i + 1 for i in range(n - 1, len(s) - n - 1, -1) if s[i] in "・＝のとをでにる "), math.ceil(len(s) / 2))
    return [s[:k], s[k:]]


def spiral(n):
    """球の面に、n 個をほぼ均等に置く"""
    for k in range(n):
        z = 1 - (2 * k + 1) / n
        a = k * math.pi * (3 - math.sqrt(5))
        yield [math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z]


FS, SLOT, LANE = 22, 52, 105  # 字の大きさ・名一つに要る弧の長さ・線だけが通る帯の幅
BALL = 1000  # 三次元の、いちばん外の殻の半径
OUT = uml_model.PD / "src/content/page-relations.json"
SITE = "https://uminomae.github.io/project-design-theory/"
CREATED = "2026-12-26"  # 図を初めて作った日。変えない
TITLE = "ページの関連性を見る"
# 図の凡例と説明に出す種類の名。ナレッジタイプの名（標準ライブラリなど）は repo の中の言葉なので、読者には出さない。描く部品（page-relations.js の KINDS）と同じ名にする
KIND_NAMES = {"std-lib": "一般的な概念", "own-lib": "このサイトの言葉", "ext-lib": "一般的ではない他者の論", "proc": "やり方・手順"}
READING = [
    "点は、一つの概念か、一つのやり方のページです。線は、そのページに書いた UML の「関連」の印です。どちらのページに書いてあっても、一本の線にまとめています。",
    "輪（三次元では球の殻）は、まんなかから線を何本たどれば届くかです。大事さや、土台の深さの順ではありません。輪の中の並びと、三次元の向きにも、意味はありません。",
    "まんなかは、ほかの全部の点へたどる線の本数の合計が、いちばん小さいページです。手で選ばず、線から計算しています。",
    "点か名前を押すと、つながる相手と、どう関わるかの文が出ます。",
    "平面の左下にあるのは、まんなかから届かない点です。三次元には入れていません。",
]


def graph(m):
    """クラスの組ごとの線、つながる相手、相手がクラスでない印"""
    C = m["classes"]
    lines, near, off = {}, {c: set() for c in C}, []
    for e in m["edges"]:
        if e["kind"] != "assoc":
            continue
        a, b = e["from"], e["to"]
        if not e["resolved"]:
            off.append(e)
        elif a != b:
            lines.setdefault(tuple(sorted((a, b))), {}).setdefault(a, []).append(e["label"])
            near[a].add(b)
            near[b].add(a)
    return dict(sorted(lines.items())), near, off


def reach(near, s):
    far, q = {s: 0}, collections.deque([s])
    while q:
        x = q.popleft()
        for y in sorted(near[x]):
            if y not in far:
                far[y] = far[x] + 1
                q.append(y)
    return far


def nets(near):
    """線でつながる網。大きい順"""
    left, out = {c for c in near if near[c]}, []
    while left:
        net = set(reach(near, min(left)))
        out.append(sorted(net))
        left -= net
    return sorted(out, key=lambda n: (-len(n), n))


def rank(near, net):
    """中心の決まりで並べたクラス。始めの一つが中心"""
    def key(c):
        far = reach(near, c).values()
        return sum(far), max(far), -len(near[c]), c
    return sorted(map(key, net))


def rings(far):
    """輪ごとの、クラス・半径・名の終わりの半径"""
    out, end = [], 0
    for k in range(1, max(far.values()) + 1):
        mine = sorted(c for c in far if far[c] == k)
        r = max(end + LANE, 250, len(mine) * SLOT / (2 * math.pi))
        end = r + 24 + max(width(v, FS) for c in mine for v in rows(c))
        out.append((mine, r, end))
    return out


def gap(a, b):
    return (b - a + math.pi) % (2 * math.pi) - math.pi


def flat(ring, far, lines):
    """平面の角度。輪ごとに席を並べ、線の回り道が短くなるように、席を入れ替える"""
    seats = {k: max(len(mine), int(2 * math.pi * r / SLOT)) for k, (mine, r, _) in enumerate(ring, 1)}
    links = collections.defaultdict(list)
    for a, b in lines:
        if far.get(a) and far.get(b):  # 中心への線は、どの席でも長さが同じ
            links[a].append(b)
            links[b].append(a)
    names, rnd, best = sorted(c for c in far if far[c]), random.Random(7), None
    size = {k: r for k, (_, r, _) in enumerate(ring, 1)}
    at = lambda c, s: 2 * math.pi * s / seats[far[c]] - math.pi / 2
    for _ in range(3):
        seat, sit = {}, {}
        for k, (mine, _, _) in enumerate(ring, 1):
            for c, s in zip(mine, rnd.sample(range(seats[k]), len(mine))):
                seat[c], sit[k, s] = s, c
        cost = lambda c: sum(abs(gap(at(c, seat[c]), at(o, seat[o]))) * max(size[far[c]], size[far[o]]) for o in links[c])
        heat = 900.0
        for _ in range(160000):
            c = names[rnd.randrange(len(names))]
            k, s = far[c], seat[c]
            n = rnd.randrange(seats[k])
            o = sit.get((k, n))
            if n == s:
                continue
            was = cost(c) + (cost(o) if o else 0)
            seat[c] = n
            if o:
                seat[o] = s
            now = cost(c) + (cost(o) if o else 0)
            if now <= was or rnd.random() < math.exp((was - now) / heat):
                sit[k, n] = c
                sit.pop((k, s), None)
                if o:
                    sit[k, s] = o
            else:
                seat[c] = s
                if o:
                    seat[o] = n
            heat = max(heat * .99994, 1)
        total = sum(cost(c) for c in names)
        if best is None or total < best[0]:
            best = total, {c: at(c, seat[c]) for c in names}
    return best[1]


def ball(far, lines, turns=700, off=2.0):
    """三次元の座標。つながるものを引き寄せ、同じ殻の中は離す。始まりは名の順の渦巻きで、乱数は使わない"""
    names = sorted(c for c in far if far[c])
    top = max(far.values())
    pos, shell = dict(zip(names, spiral(len(names)))), collections.defaultdict(list)
    for n in names:
        shell[far[n]].append(n)
    pull = [(a, b) for a, b in lines if far.get(a) and far.get(b)]
    for turn in range(turns):
        step = .16 * (1 - turn / turns) + .004
        push = {n: [0.0, 0.0, 0.0] for n in names}
        for a, b in pull:
            for j in (0, 1, 2):
                f = pos[b][j] - pos[a][j]
                push[a][j] += f
                push[b][j] -= f
        for mine in shell.values():
            for x, a in enumerate(mine):
                p = pos[a]
                for b in mine[x + 1:]:
                    q = pos[b]
                    v = (p[0] - q[0], p[1] - q[1], p[2] - q[2])
                    f = off / len(mine) / (v[0] ** 2 + v[1] ** 2 + v[2] ** 2 + .003)
                    for j in (0, 1, 2):
                        push[a][j] += v[j] * f
                        push[b][j] -= v[j] * f
        for n in names:
            v = push[n]
            m = math.sqrt(sum(x * x for x in v)) or 1
            p = [a + b / m * min(m, 1) * step for a, b in zip(pos[n], v)]
            m = math.sqrt(sum(x * x for x in p))
            pos[n] = [x / m for x in p]
    size = [round(BALL * (k / top) ** .7) for k in range(top + 1)]
    return {n: [round(x * size[far[n]], 1) for x in pos[n]] if far[n] else [0, 0, 0] for n in sorted(far)}, size


def curve(a, b, ring, far, ang):
    """線の道。名の並ぶ帯では動かず、線だけが通る帯の中で角度を変えるので、名の上を通らない"""
    if far[a] > far[b]:
        a, b = b, a
    k, t1 = far[a], ang[b]
    r1 = ring[far[b] - 1][1] - 12
    if not k:
        return [polar(40, t1), polar(r1, t1)]
    t0 = ang[a]
    turn = gap(t0, t1)
    n = max(4, min(28, int(abs(turn) * 14) + 4))
    if k == far[b]:  # 同じ輪どうしは、内の帯へくぼむ
        deep = min(LANE - 22, 26 + abs(turn) * 70)
        return [polar(r1 - deep * max(0, math.sin(math.pi * i / n)) ** .7, t0 + turn * i / n) for i in range(n + 1)]
    out = [polar(ring[k - 1][1] + 24 + max(width(v, FS) for v in rows(a)), t0)]
    lane = ring[k - 1][2]
    for i in range(n + 1):
        u = i / n
        out.append(polar(lane + (r1 - lane) * u, t0 + turn * u * u * (3 - 2 * u)))
    return out


def facts(m):
    """印から決まる所。並べ方の座標は入れない。古いかどうかは、ここだけを比べて見る"""
    C, page = m["classes"], {p["slug"]: p for p in m["pages"]}
    site = {p["path"]: p for p in json.loads((uml_model.PD / "pages.json").read_text(encoding="utf-8"))["pages"]}
    lines, near, off = graph(m)
    net, *small = nets(near)
    far = reach(near, rank(near, net)[0][3])
    path = lambda url: url.removeprefix(SITE) if url else None
    name = lambda t: re.split(r"\s*[|｜]\s*", t)[0] if t else None
    other = lambda e: site.get(e.get("toPagePath")) or {}
    return {
        "nodes": [{"name": c, "type": KIND_NAMES[v["knowledgeType"]], "title": page[v["slug"]]["title"], "path": path(page[v["slug"]]["url"]), "step": far.get(c)} for c, v in sorted(C.items())],
        "links": [{"a": a, "b": b, "says": [[p, w] for p, ws in sorted(v.items()) for w in ws]} for (a, b), v in lines.items()],
        "outside": {"alone": sorted(c for c in C if not near[c]), "apart": small,
                    "notClass": [{"from": e["from"], "to": e["to"], "text": e["label"], "title": name(other(e).get("title")), "path": path(other(e).get("url"))} for e in off]},
    }


def place(m, f):
    """平面と三次元の座標を足す"""
    lines, near, _ = graph(m)
    far = {n["name"]: n["step"] for n in f["nodes"] if n["step"] is not None}
    mid = next(c for c in far if not far[c])
    ring = rings(far)
    ang = flat(ring, far, lines)
    pos, size = ball(far, lines)
    h = ring[-1][2] + 15
    road = lambda pts: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    spot, y = {}, h - 24
    for one in reversed(f["outside"]["apart"]):  # 中心から届かない小さな網
        for c in reversed(one):
            spot[c] = (-h + 26, y)
            y -= 54
        y -= 16
    for n in f["nodes"]:
        c = n["name"]
        if c == mid:
            n["flat"] = {"x": 0, "y": 0, "width": round(width(c, 26) + 56, 1)}
        elif c in ang:
            n["flat"] = {"angle": round(math.degrees(ang[c]), 2), "radius": round(ring[far[c] - 1][1], 1), "rows": rows(c)}
        elif c in spot:
            n["flat"] = {"x": round(spot[c][0], 1), "y": round(spot[c][1], 1)}
        if c in pos:
            n["ball"] = pos[c]
    for x in f["links"]:
        a, b = x["a"], x["b"]
        x["path"] = road(curve(a, b, ring, far, ang) if a in far else [spot[a], spot[b]])
    return {"center": mid, "flat": {"half": math.ceil(h), "rings": [round(r, 1) for _, r, _ in ring], "apart": round(y + 8, 1) if spot else None}, "ball": {"shells": size}, **f}


def seal(d):
    """手で直されていないかを見る印。組み直した日も入れる"""
    return hashlib.sha256(json.dumps({k: v for k, v in d.items() if k != "seal"}, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def model():
    m = uml_model.collect()
    if m["errors"]:
        raise SystemExit("印が読めない：" + "／".join(m["errors"]))
    m["classes"] = {c: v for c, v in m["classes"].items() if v["slug"] not in UNLINKED}  # 点からページへ飛べるので、図に入れない
    return m


def stale(m=None):
    """古くなったわけ。合っていれば空"""
    if not OUT.exists():
        return "まだ無い"
    try:
        d = json.loads(OUT.read_text(encoding="utf-8"))
        if d["seal"] != seal(d) or d["created"] != CREATED or d["reading"] != READING or d["title"] != TITLE:
            return "手で直されたか、決まりの文が変わった"
        now = facts(m or model())
        bare = {"nodes": [{k: v for k, v in n.items() if k not in ("flat", "ball")} for n in d["nodes"]],
                "links": [{k: v for k, v in x.items() if k != "path"} for x in d["links"]], "outside": d["outside"]}
    except (KeyError, ValueError):
        return "形が違う"
    return "・".join(f"{t}が今の印と違う" for k, t in (("nodes", "点"), ("links", "線"), ("outside", "図の外の一覧")) if json.loads(json.dumps(now[k])) != bare[k])


def refresh(force=False):
    m = model()
    why = "作り直しの指示" if force else stale(m)
    if not why:
        print(f"SAME: {OUT.name}（組み直した日 {json.loads(OUT.read_text(encoding='utf-8'))['rebuilt']} のまま）")
        return
    d = {"_about": "生成物。手で直さない。python3 -I pd/scripts/uml_relations.py が、正本 md の UML の関連の印から作る。描くのは src/ui/page-relations.js",
         "title": TITLE, "created": CREATED, "rebuilt": datetime.date.today().isoformat(), "reading": READING, **place(m, facts(m))}
    d["seal"] = seal(d)
    body = ",\n".join(f"{json.dumps(k)}:" + ("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in v) + "\n]" if k in ("nodes", "links") else json.dumps(v, ensure_ascii=False, separators=(",", ":"))) for k, v in d.items())
    OUT.write_text("{" + body + "}\n", encoding="utf-8")
    n = collections.Counter(c["step"] for c in d["nodes"] if c["step"] is not None)
    print(f"OK: {OUT.name}（{why}）　点 {len(d['nodes'])}・線 {len(d['links'])}・線なし {len(d['outside']['alone'])}・相手がクラスでない印 {len(d['outside']['notClass'])}　"
          f"中心 {d['center']}　" + "・".join(f"{k} 本先 {n[k]}" for k in sorted(n) if k))


def expand(body):
    """正本 md の <!--PAGE-RELATIONS:figure-->・:reading・:date を、JSON から入れる。figure は、JavaScript の無い画面と LLM が読む一覧で、部品が図に置き換える"""
    if "<!--PAGE-RELATIONS:" not in body:
        return body, []
    d, e = json.loads(OUT.read_text(encoding="utf-8")), html.escape
    at = {n["name"]: n for n in d["nodes"]}
    link = lambda t, p: f'<a href="../{e(p)}">{e(t)}</a>' if p else e(t)
    near = collections.defaultdict(list)
    for x in d["links"]:
        near[x["a"]].append(x["b"])
        near[x["b"]].append(x["a"])
    item = lambda n: f'<li>{link(n["name"], n["path"])}（{n["type"]}）' + (f'：{e("・".join(sorted(near[n["name"]])))}' if near[n["name"]] else "") + "</li>"
    out = d["outside"]
    figure = (f'<div class="pr" data-page-relations-figure data-seal="{d["seal"]}"><p>図は、JavaScript の動く画面で出ます。下は、図の点と、つながる相手の一覧です。</p>'
              f'<details><summary>図の点と、つながる相手（{len(d["nodes"]) - len(out["alone"])}）</summary><ul>' + "".join(item(n) for n in d["nodes"] if near[n["name"]]) + "</ul></details>"
              f'<details><summary>関連の線を持たないページ（{len(out["alone"])}）</summary><ul>' + "".join(item(at[c]) for c in out["alone"]) + "</ul></details>"
              f'<details><summary>図に点の無い相手（{len(out["notClass"])}）</summary><ul>' + "".join(f'<li>{link(x["from"], at[x["from"]]["path"])} → {link(x["to"], x["path"])}：{e(x["text"])}</li>' for x in out["notClass"]) + "</ul></details>"
              "</div>")
    reading = "<ul>" + "".join(f"<li>{e(t)}</li>" for t in d["reading"]) + "</ul>"
    return body.replace("<!--PAGE-RELATIONS:figure-->", figure).replace("<!--PAGE-RELATIONS:reading-->", reading)\
        .replace("<!--PAGE-RELATIONS:date-->", f'作成日：{d["created"]}　図を組み直した日：{d["rebuilt"]}'), [OUT]


def behind():
    """検査の一行。図のデータか、図だけのページの一覧が古ければ、わけと直し方。合っていれば空"""
    why, page = stale(), uml_model.PD / "reader/page-relations.html"
    if why:
        return f"{OUT.name}：{why}。python3 -I pd/scripts/uml_relations.py を回し、build-reader-lp.py で組み直す"
    if f'data-seal="{json.loads(OUT.read_text(encoding="utf-8"))["seal"]}"' not in (page.read_text(encoding="utf-8") if page.exists() else ""):
        return f"reader/{page.name} の一覧が {OUT.name} と違う。build-reader-lp.py で組み直す"
    return ""


def main(argv):
    if argv == ["--check"]:
        why = behind()
        print(why or f"{OUT.name}：今の印と合う")
        return bool(why)
    if argv not in ([], ["--force"]):
        raise SystemExit(__doc__)
    refresh(bool(argv))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
