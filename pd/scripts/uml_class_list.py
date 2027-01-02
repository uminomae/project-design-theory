"""クラス・プロパティ・メソッドの一覧（md）を、UML の印から作る（2026-12-29）。

名前を付ける・直すときに、ほかのクラスの名と並べて見るための台帳。印の正本は各ページで、この一覧は写し。手で直さない。
build-reader-lp.py が uml_model.py を呼ぶときに一緒に作り直し、古ければ scripts/check-uml-marks.py が止める。

使い方：python3 -I pd/scripts/uml_class_list.py
"""
import collections
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uml_class_marks  # noqa: E402
import uml_model  # noqa: E402

OUT = uml_model.PD / "knowledge/research/uml-map/CLASSES.md"


def cell(s):
    return (s or "").replace("|", "｜").replace("\n", " ").strip() or "—"


def render(model):
    pages = [r for r in model["pages"] if "class" in r or "define" in r]
    pages.sort(key=lambda r: ((r.get("class") or r["define"])["name"], r["slug"]))
    refs = collections.defaultdict(set)  # 「クラス.名」→ その名でつながる相手のクラス
    for r in pages:
        c = r.get("class") or r["define"]
        for a in c["assoc"]:
            if a.get("ref"):
                own = a["ref"].startswith(c["name"] + ".")
                refs[a["ref"]].add(a["to"] if own else c["name"])
    names, ops = collections.defaultdict(list), 0
    body, bare, wip = [], [], []
    for r in pages:
        c = r.get("class") or r["define"]
        op = c.get("op", [])
        ops += len(op)
        title = c["name"] + ("" if "class" in r else "（定義のページ）")
        src = os.path.relpath(uml_model.REPO / r["md"], OUT.parent)
        body += [f"### {title}", "", f"[{r['slug']}]({src})" + ("" if r["live"] else "（一覧に載せていないページ）"), ""]
        if c.get("wip"):
            wip.append((title, c["wip"]))
            body += ["🚧 未完成：" + "・".join(f"{k}（{cell(v)}）" for k, v in c["wip"].items()), ""]
        if not op and not c["attr"]:
            bare.append(c["name"])
            body += ["プロパティもメソッドも、まだ無い。", ""]
            continue
        body += ["| 種類 | 名 | 中身 | 種別 | 接続の相手 |", "|---|---|---|---|---|"]
        for kind, items, tail in (("メソッド", op, "()"), ("プロパティ", c["attr"], "")):
            for a in items:
                who = "・".join(sorted(refs[f"{c['name']}.{a['name']}{tail}"]))
                body.append(f"| {kind} | {cell(a['name'])}{tail} | {cell(a['body'])} | {cell(a.get('stereo'))} | {cell(who)} |")
                if kind == "プロパティ":
                    names[a["name"]].append(title)
        body.append("")
    howto = [r for r in model["pages"] if "operations" in r]
    shared = sorted(((n, v) for n, v in names.items() if len(v) > 1), key=lambda x: (-len(x[1]), x[0]))
    out = ["# クラス・プロパティ・メソッドの一覧", "",
           "各ページの UML の印から `pd/scripts/uml_class_list.py` が作る写し。手で直さない。名を直すときは、ページの印を直して組み直す。",
           "付け方の決まりは `pd/knowledge/research/site-about/DESIGN-page-kinds.md` §8.5。", "",
           f"- クラスのページ {len(pages)}（定義だけを書くページを含む）", f"- プロパティ {sum(map(len, names.values()))}", f"- メソッド {ops}",
           f"- プロパティもメソッドも無いクラス {len(bare)}" + (f"：{'・'.join(bare)}" if bare else ""),
           *[f"- 🚧 未完成のタグが付いたクラス：{k} {sum(k in w for _, w in wip)}" for k in uml_class_marks.WIP], "",
           *(["## 未完成のクラス", "", "| クラス | プロパティ | メソッド |", "|---|---|---|"] if wip else []),
           *[f"| {cell(t)} | " + " | ".join(f"🚧 {cell(w[k])}" if k in w else "—" for k in uml_class_marks.WIP) + " |" for t, w in wip], *([""] if wip else []),
           "## 二つ以上のクラスが使うプロパティ名", "", "| 名 | 数 | クラス |", "|---|---|---|"]
    out += [f"| {cell(n)} | {len(v)} | {cell('・'.join(v))} |" for n, v in shared]
    out += ["", "## やり方のページの操作", "", "| 持ち主のクラス | ページ | 操作 |", "|---|---|---|"]
    out += [f"| {cell(r['operations']['owner'])} | {r['slug']} | {cell('・'.join(o['name'] + '()' for o in r['operations']['ops']))} |"
            for r in sorted(howto, key=lambda r: (r["operations"]["owner"], r["slug"]))]
    return "\n".join(out + ["", "## クラスごとの一覧", ""] + body).rstrip() + "\n"


def behind():
    """一覧が今の印と違えば、その知らせ。合えば None"""
    now = render(uml_model.collect())
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != now:
        return f"{OUT.relative_to(uml_model.REPO)} が今の印と合わない（python3 -I pd/scripts/uml_class_list.py で作り直す）"
    return None


def main():
    text = render(uml_model.collect())
    OUT.write_text(text, encoding="utf-8")
    print(f"一覧を書いた：{OUT.relative_to(uml_model.REPO)}")


if __name__ == "__main__":
    main()
