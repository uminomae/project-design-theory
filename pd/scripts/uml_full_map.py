"""サイトの UML の印を全部読み、つながりを省かずに一枚に描く（ブログの記事の図）。

    python3 -I pd/scripts/uml_full_map.py <書き出す .svg>

- 箱：概念（性質まで）・アダプタのページ・やり方のページ（操作まで）・印が名指すほかの論や例。
- 線：関連・一般化・区別・部分・アダプタがつなぐ・やり方が使う・実現・確かめ。言葉のある線は、言葉も添える。
- 外すもの：サイト全体やカテゴリの入口を指す線（どのページとも結ばれてしまうため）と、印の「工事中」の実現。
- 置き場：力学の計算で、つながるものを近くに置き、箱の重なりを押し広げる。乱数は使わない（同じ印なら同じ図になる）。
- 描くのは、いちばん大きい網だけ。網の外に残る箱の数は、書き出しの一行で知らせる（図の説明に書く）。
"""
import collections
import html
import importlib.util
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("uml_model", HERE / "uml_model.py")
sys.path.insert(0, str(HERE))
uml_model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(uml_model)

CENTER = "Love駆動開発"
MAIN = {"Love駆動開発", "プロジェクトデザイン", "心の現状分析手法", "創造"}  # 主なコンテンツ。塗りで立てる
COL = {"concept": ("#fff7ed", "#b45309"), "adapter": ("#f3e8ff", "#7c3aed"), "proc": ("#ecfdf5", "#0f766e"),
       "page": ("#eff6ff", "#1d4ed8"), "ext": ("#f8fafc", "#94a3b8")}
EDGE = {"assoc": "#b45309", "general": "#1d4ed8", "distinct": "#be123c", "part": "#b45309", "adapts": "#7c3aed",
        "op-assoc": "#0f766e", "use": "#0f766e", "realize": "#94a3b8", "tests": "#64748b", "results": "#64748b"}


def short(t):
    return re.split(r" \| | — ", t or "")[0].strip()


def tw(s, f):
    return sum(f if ord(c) > 255 else f * .56 for c in s)


def wrap(s, n=26):
    return [s[i:i + n] for i in range(0, len(s), n)] or [""]


def graph(model):
    classes, pages = model["classes"], {p["slug"]: p for p in model["pages"]}
    listed = json.loads((HERE.parent / "pages.json").read_text(encoding="utf-8"))["pages"]
    title = {Path(p["path"]).stem: short(p["title"]) for p in listed if p["lang"] == "ja" and not p["path"].endswith("index.html")}
    title.update({p["path"][:2]: short(p["title"]) for p in listed if p["path"] in ("cs/index.html", "as/index.html", "ks/index.html")})  # 入口は、フォルダーの名で引く
    by_slug = {c["slug"]: n for n, c in classes.items()}
    nodes, edges = {}, {}

    def add(key, kind, name, rows=()):
        if key not in nodes:
            nodes[key] = {"kind": kind, "name": name, "rows": [x for r in rows for x in wrap(r)]}
        return key

    for n, c in classes.items():
        cl = (pages.get(c["slug"]) or {}).get("class") or {}
        add(n, "concept", n, [f'{a["name"]} = {a["body"]}' if a.get("body") else a["name"] for a in cl.get("attr", []) if "工事中" not in (a.get("body") or "")] + [o["name"] + "()" for o in cl.get("op", [])])

    def page(slug):
        if slug in by_slug:
            return by_slug[slug]
        p = pages.get(slug)
        if not p:
            return None
        ops = (p.get("operations") or {}).get("ops") or []
        owner = (p.get("operations") or {}).get("owner")
        k = "adapter" if p["knowledgeType"] == "adapter" else "proc" if ops else "page"
        key = add("page:" + slug, k, short(p["title"]), [re.sub(r"^\d+\. ", "", o["name"]) + "()" for o in ops])
        if owner in classes:
            edges.setdefault((owner, key, "op-assoc"), "やり方")
        return key

    def node(name, make=True):
        if name in classes:
            return name
        s = name[5:] if name.startswith("page:") else name
        if s in pages:
            return page(s)
        hit = [k for k, t in title.items() if t == name or t.startswith(name + "：")]
        if len(hit) == 1 and hit[0] != s:
            return node("page:" + hit[0])
        if s in title:
            return add("page:" + s, "page", title[s])
        if name.startswith("http") or name in ("このサイト",) or not make:
            return None
        return add("ext:" + name, "ext", name)

    for p in pages.values():
        if p.get("operations"):
            page(p["slug"])
    for e in model["edges"]:
        k, lab = e["kind"], e.get("label") or ""
        if k == "realize" and lab == "工事中":
            continue
        if k in ("op-assoc", "use"):
            a = page(e["page"])
        else:
            a = node(e["from"])
        b = node(e["to"])
        if a and b and a != b:
            edges.setdefault((a, b, k), lab)
    return nodes, edges


def components(nodes, edges):
    adj = collections.defaultdict(set)
    for a, b, _ in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen, out = set(), []
    for n in nodes:
        if n in seen:
            continue
        q, g = [n], []
        seen.add(n)
        while q:
            x = q.pop(0)
            g.append(x)
            for y in sorted(adj[x]):
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        out.append(g)
    return sorted(out, key=len, reverse=True), adj


def size(nodes, adj):
    for k, n in nodes.items():
        n["f"] = 9 + min(9, len(adj[k]) * .32) if n["kind"] == "concept" else 7.5
        if k in MAIN:
            n["f"] = max(n["f"], 16)
        n["lines"] = wrap(n["name"], 18)
        w = max([tw(s, n["f"]) for s in n["lines"]] + [tw(r, 6) for r in n["rows"]]) + 10
        n["w"], n["hh"] = w, len(n["lines"]) * n["f"] * 1.25 + 5
        n["h"] = n["hh"] + (len(n["rows"]) * 7.8 + 4 if n["rows"] else 0)


def layout(keys, nodes, edges, adj):
    order, q = [], [CENTER]
    seen = {CENTER}
    while q:
        x = q.pop(0)
        order.append(x)
        for y in sorted(adj[x], key=lambda y: (-len(adj[y]), y)):
            if y not in seen:
                seen.add(y)
                q.append(y)
    idx = {k: i for i, k in enumerate(order)}
    N = len(order)
    X = [60 * math.sqrt(i) * math.cos(i * 2.399963) for i in range(N)]
    Y = [60 * math.sqrt(i) * math.sin(i * 2.399963) for i in range(N)]
    es = {tuple(sorted((idx[a], idx[b]))) for a, b, _ in edges if a in idx}
    deg = [len(adj[k]) for k in order]
    K, T = 125.0, 90.0
    for it in range(260):
        dx, dy = [0.0] * N, [0.0] * N
        for i in range(N):
            xi, yi = X[i], Y[i]
            for j in range(i + 1, N):
                ax, ay = xi - X[j], yi - Y[j]
                d2 = ax * ax + ay * ay + .01
                if d2 > 1.6e5:
                    continue
                f = K * K / d2
                dx[i] += ax * f
                dy[i] += ay * f
                dx[j] -= ax * f
                dy[j] -= ay * f
        for i, j in es:
            ax, ay = X[i] - X[j], Y[i] - Y[j]
            f = math.hypot(ax, ay) / K / (1 + .06 * min(deg[i], deg[j]))
            dx[i] -= ax * f
            dy[i] -= ay * f
            dx[j] += ax * f
            dy[j] += ay * f
        t = T * (1 - it / 260) + 1
        for i in range(N):
            dx[i] -= X[i] * .16
            dy[i] -= Y[i] * .26
            d = math.hypot(dx[i], dy[i]) or 1
            m = min(d, t) / d
            X[i] += dx[i] * m
            Y[i] += dy[i] * m
    P = 24
    for _ in range(3000):
        moved = False
        for i in range(N):
            a = nodes[order[i]]
            for j in range(i + 1, N):
                b = nodes[order[j]]
                ox = (a["w"] + b["w"]) / 2 + P - abs(X[i] - X[j])
                if ox <= 0:
                    continue
                oy = (a["h"] + b["h"]) / 2 + P - abs(Y[i] - Y[j])
                if oy <= 0:
                    continue
                moved = True
                if ox < oy:
                    s = (ox / 2 + .2) * (1 if X[i] >= X[j] else -1)
                    X[i] += s
                    X[j] -= s
                else:
                    s = (oy / 2 + .2) * (1 if Y[i] >= Y[j] else -1)
                    Y[i] += s
                    Y[j] -= s
        if not moved:
            break
    for k, i in idx.items():
        nodes[k]["x"], nodes[k]["y"] = X[i], Y[i]
    return moved


def clip(n, tx, ty):
    dx, dy = tx - n["x"], ty - n["y"]
    s = min(n["w"] / 2 / abs(dx) if dx else 9e9, n["h"] / 2 / abs(dy) if dy else 9e9, 1)
    return n["x"] + dx * s, n["y"] + dy * s


def draw(nodes, edges, main):
    x0 = min(nodes[k]["x"] - nodes[k]["w"] / 2 for k in main) - 24
    x1 = max(nodes[k]["x"] + nodes[k]["w"] / 2 for k in main) + 24
    y0 = min(nodes[k]["y"] - nodes[k]["h"] / 2 for k in main) - 24
    y1 = max(nodes[k]["y"] + nodes[k]["h"] / 2 for k in main) + 24
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif">',
         "<defs>"]
    for k, c in EDGE.items():
        fill = "#fff" if k in ("general", "realize") else "none"
        d = "M1 1L11 6L1 11Z" if k in ("general", "realize") else "M2 2L10 6L2 10"
        o.append(f'<marker id="m-{k}" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto" markerUnits="userSpaceOnUse"><path d="{d}" fill="{fill}" stroke="{c}"/></marker>')
    o.append("</defs><style>.l{fill:none;stroke-width:2.4;opacity:.6}.t{font-size:5px;text-anchor:middle;paint-order:stroke;stroke:#fffdf8;stroke-width:1.6px}.r{font-size:6px;fill:#334155}.n{text-anchor:middle;font-weight:600;fill:#1e293b}</style>")
    o.append(f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" fill="#fffdf8"/>')
    labels = []
    inside = set(main)
    for (a, b, k), lab in edges.items():
        if a not in inside:
            continue
        A, B = nodes[a], nodes[b]
        p, q = clip(A, B["x"], B["y"]), clip(B, A["x"], A["y"])
        dash = ' stroke-dasharray="4 2.5"' if k in ("distinct", "realize", "use") else ""
        o.append(f'<path class="l" d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="{EDGE[k]}"{dash} marker-end="url(#m-{k})"/>')
        if lab and k != "realize":
            labels.append(f'<text class="t" x="{(p[0] + q[0]) / 2:.1f}" y="{(p[1] + q[1]) / 2:.1f}" fill="{EDGE[k]}">{html.escape(lab)}</text>')
    o += labels
    for k in main:
        n = nodes[k]
        fill, st = COL[n["kind"]]
        x, y = n["x"] - n["w"] / 2, n["y"] - n["h"] / 2
        o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{n["w"]:.1f}" height="{n["h"]:.1f}" fill="{fill}" stroke="{st}" stroke-width=".9"/>')
        if k in MAIN:
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{n["w"]:.1f}" height="{n["hh"]:.1f}" fill="#b45309"/>')
        ink = ' style="fill:#fff"' if k in MAIN else ""
        for i, s in enumerate(n["lines"]):
            o.append(f'<text class="n" font-size="{n["f"]:.1f}" x="{n["x"]:.1f}" y="{y + n["f"] * (1.1 + i * 1.25) + 1:.1f}"{ink}>{html.escape(s)}</text>')
        if n["rows"]:
            o.append(f'<path d="M{x:.1f} {y + n["hh"]:.1f}h{n["w"]:.1f}" stroke="{st}" stroke-width=".6"/>')
            for i, r in enumerate(n["rows"]):
                o.append(f'<text class="r" x="{x + 5:.1f}" y="{y + n["hh"] + 7.5 + i * 7.8:.1f}">{html.escape(r)}</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main(out):
    nodes, edges = graph(uml_model.collect())
    comps, adj = components(nodes, edges)
    big = next(g for g in comps if CENTER in g)
    rest = [k for g in comps if g is not big for k in g]
    size(nodes, adj)
    over = layout(big, nodes, edges, adj)
    Path(out).write_text(draw(nodes, edges, big), encoding="utf-8")
    kinds = collections.Counter(nodes[k]["kind"] for k in big)
    bigset = set(big)
    print("箱", len(nodes), "線", len(edges), "いちばん大きい網：箱", len(big), "線", sum(a in bigset for a, _, _ in edges), dict(kinds), "網の外", len(rest), [len(g) for g in comps[1:]], "重なり" if over else "")


if __name__ == "__main__":
    main(sys.argv[1])
