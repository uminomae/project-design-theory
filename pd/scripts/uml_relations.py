#!/usr/bin/env python3
"""UML全体図（reader/uml-overview.html）が読む、クラスと関連の線のデータを、UML の印から作る（2026-12-26）。

    python3 -I pd/scripts/uml_relations.py            印から pd/src/content/page-relations.json を作り直す（手で直さない）
    python3 -I pd/scripts/uml_relations.py --check    印と合うか、手で直されていないかを見る（scripts/check-uml-marks.py からも呼ぶ）

build-reader-lp.py は、始めに main([]) を呼ぶ。印が変わっていれば作り直し、変わっていなければ何も書かない。

- nodes：クラスを形にするページ。links：正本 md の関連（assoc）・一種（general）・部分（part）の印。ほかの印（区別・やり方・約束）も、本文のリンクも使わない。
- box：未完成のタグ（wip）のあるクラスだけに付く。説明の欄に描く箱の、プロパティ（attr）・メソッド（op）・足りないもの（wip）。
- from：プロジェクトデザイン・サイトの、どちらの側から呼び出せるか。SITE_DIRS の下のページは、印が無くてもサイト。
  ほかは呼び出し元の印（caller）から。印の無いクラスには付けず、画面がプロジェクトデザインと読む。
- 向き：印は片方のページに書かれる。どちらに書いてあっても一本の線にまとめ、どちらのページの印かは says に残す。
- 相手がクラスでない印は、線にしない。
- 並べ方（層・座標）は入れない。並べ方は src/content/uml-overview.json と src/ui/uml-overview-layout.js が持つ。
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uml_model  # noqa: E402
from unlinked_pages import UNLINKED  # noqa: E402

OUT = uml_model.PD / "src/content/page-relations.json"
SITE = "https://uminomae.github.io/project-design-theory/"
ABOUT = "生成物。手で直さない。python3 -I pd/scripts/uml_relations.py が、正本 md の UML の関連の印から作る。読むのは src/ui/uml-overview.js"
LINES = ("assoc", "general", "part")  # 線にする印。一種（general）と部分（part）も、クラスがクラスを持つ形なので入れる（pjdhiro・2026-12-30）
SITE_DIRS = ("ai-collab/", "joushiki/")  # ディレクトリごと、サイトの側だけから呼び出すもの（pjdhiro・2026-12-30）
# 図の凡例と説明に出す種類の名。ナレッジタイプの名（標準ライブラリなど）は repo の中の言葉なので、読者には出さない。描く部品（uml-overview-parts.js の KINDS）と同じ名にする
KIND_NAMES = {"std-lib": "一般的な概念", "own-lib": "このサイトの言葉", "ext-lib": "一般的ではない他者の論", "proc": "やり方・手順"}


def text():
    """今の印から作った、JSON の中身"""
    m = uml_model.collect()
    if m["errors"]:
        raise SystemExit("印が読めない：" + "／".join(m["errors"]))
    C = {c: v for c, v in m["classes"].items() if v["slug"] not in UNLINKED}  # 点からページへ飛べるので、図に入れない
    url, lines = {p["slug"]: p["url"] for p in m["pages"]}, {}
    for e in m["edges"]:
        a, b = e["from"], e["to"]
        if e["kind"] in LINES and e["resolved"] and a != b and a in C and b in C:
            lines.setdefault(tuple(sorted((a, b))), {}).setdefault(a, []).append(e["label"])
    box = {r["class"]["name"]: {"box": {"attr": [[a["name"], a["body"]] for a in r["class"]["attr"]], "op": [o["name"] for o in r["class"].get("op", [])], "wip": r["class"]["wip"]}}
           for r in m["pages"] if r.get("class", {}).get("wip")}
    side = {p["slug"]: {"from": p["callers"]} for p in m["pages"] if p.get("callers")}
    for c, v in C.items():
        if url[v["slug"]].removeprefix(SITE).startswith(SITE_DIRS):
            if v["slug"] in side:
                raise SystemExit(f"{c}：ディレクトリごとサイトの側のページに、呼び出し元の印（caller）は置かない")
            side[v["slug"]] = {"from": ["サイト"]}
    nodes = [{"name": c, "type": KIND_NAMES[v["knowledgeType"]], "path": url[v["slug"]].removeprefix(SITE), **side.get(v["slug"], {}), **box.get(c, {})} for c, v in sorted(C.items())]
    links = [{"a": a, "b": b, "says": [[p, w] for p, ws in sorted(v.items()) for w in ws]} for (a, b), v in sorted(lines.items())]
    row = lambda xs: "[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in xs) + "\n]"
    return f'{{"_about":{json.dumps(ABOUT, ensure_ascii=False)},\n"nodes":{row(nodes)},\n"links":{row(links)}}}\n'


def behind():
    """検査の一行。合っていれば空"""
    if OUT.exists() and OUT.read_text(encoding="utf-8") == text():
        return ""
    return f"{OUT.name} が今の印と違うか、手で直されている。python3 -I pd/scripts/uml_relations.py を回す"


def main(argv):
    if argv == ["--check"]:
        why = behind()
        print(why or f"{OUT.name}：今の印と合う")
        return bool(why)
    if argv:
        raise SystemExit(__doc__)
    new = text()
    if OUT.exists() and OUT.read_text(encoding="utf-8") == new:
        print(f"SAME: {OUT.name}")
        return 0
    OUT.write_text(new, encoding="utf-8")
    d = json.loads(new)
    print(f"OK: {OUT.name}　クラス {len(d['nodes'])}・関連の線 {len(d['links'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
