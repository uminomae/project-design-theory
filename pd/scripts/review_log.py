"""レビューの台帳（pd/content/reviews.json）：どのページの、どの版を、誰がレビューしたか。

読み物の頭の注意書きの「最終レビュー」の行は、この台帳から生成する（テンプレートの <!--LAST-REVIEW-->）。
レビューは二種類（付箋 i20261210041149jmj・2026-12-10）：
- ai：AI のモデルのレビュー（ChatGPT の GPT-6.2 Astra など）。その指摘を確かめて直しをページに入れたものだけを書く。
  版は、頼んだときの commit（`.cache/chatgpt-review/box/<話題>/meta` の commit）。
- ai-diff：AI のモデルの、差分だけのレビュー。前に受けたレビューの commit（base）から、頼んだときの commit までの
  正本とひな形の差分だけを見せて、その箇所を見てもらったもの。ページの全体を見たものではない（付箋 i20261213161705a1q・2026-12-14）。
  最終レビューの行では、全体のレビューと分けて「差分のみ」と書き、版は「base の版→頼んだ版」で出し、二つの commit の比較へリンクする。
- shikkuri：pjdhiro の「しっくり感」。pjdhiro が読んで、おおむね良いと通したこと。細かな誤解は、
  ほかの文脈と repo 全体の理解で補える範囲とした。完璧なレビューの印ではない（docs/rules/stance.md 2-1）。
  版は、pjdhiro が読んだときの commit。

各行は kind・date・commit・version（と、ai・ai-diff は model、ai-diff は base と base_version、shikkuri は who、要るときだけ note）。
version は commit の時点の版（reader_version.py の数え方）で、check が数え直して照らす。
別のページの一部としてレビューを受けたもの（概論から分けた章など）は reviewed_page にそのページを書き、
版と正本のリンクはそのページのものにする（そのあとに必ず更新がある）。

使い方：
  python3 pd/scripts/review_log.py add <ページ.html> --shikkuri [--commit SHA] [--date YYYY-MM-DD]
  python3 pd/scripts/review_log.py add <ページ.html> --ai "ChatGPT（GPT-6.2 Astra）" --commit SHA [--date YYYY-MM-DD]
  python3 pd/scripts/review_log.py add <ページ.html> --ai-diff "ChatGPT（GPT-6.2 Astra）" --base SHA --commit SHA
  python3 pd/scripts/review_log.py show <ページ.html>     生成される最終レビューの行を出す
  （add のあとは cd pd && python3 scripts/build-reader-lp.py で生成し直す）
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # pd/
LEDGER = ROOT / "content/reviews.json"
REPO_URL = "https://github.com/uminomae/project-design-theory/blob"
COMPARE_URL = "https://github.com/uminomae/project-design-theory/compare"
KINDS = ("ai", "ai-diff", "shikkuri")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reader_version  # noqa: E402


def load() -> dict:
    return json.loads(LEDGER.read_text(encoding="utf-8"))


def save(data: dict) -> None:
    data["pages"] = dict(sorted(data["pages"].items()))
    LEDGER.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()


def _blob(name: str, commit: str) -> str:
    src, _tpl = reader_version.pages()[name]
    return f"{REPO_URL}/{commit}/{src.relative_to(ROOT.parent).as_posix()}"


def _latest(entries: list[dict], kind: str) -> dict | None:
    """その種類の、いちばん新しい行（日付が同じなら台帳の後ろの行）。"""
    found = [(e["date"], i, e) for i, e in enumerate(entries) if e["kind"] == kind]
    return max(found)[2] if found else None


def render_ja(name: str, data: dict | None = None) -> str:
    """頭の注意書きの「最終レビュー」の行（<br> の前まで）。"""
    data = data or load()
    entries = data["pages"].get(name, [])
    shown = [e for e in (_latest(entries, k) for k in KINDS) if e]
    # 差分だけのレビューは、それより新しい全体のレビューがあれば出さない（全体が差分を含む）
    full = _latest(entries, "ai")
    shown = [e for e in shown if not (e["kind"] == "ai-diff" and full
             and reader_version.steps(name, full["commit"]) >= reader_version.steps(name, e["commit"]))]
    if not shown:
        return "最終レビュー：まだ受けていません。"
    about = "about.html" if reader_version.output_path(name).parent.name == "reader" else "../reader/about.html"
    parts = []
    for e in shown:
        ver = f'<a href="{_blob(e.get("reviewed_page", name), e["commit"])}">ver. {e["version"]}</a>'
        if e["kind"] == "ai-diff":
            ver = (f'<a href="{COMPARE_URL}/{e["base"][:12]}...{e["commit"][:12]}">'
                   f'ver. {e["base_version"]}→{e["version"]} の変わった所</a>')
            who = f'差分だけ：{e["model"]}'
        elif e["kind"] == "ai":
            # 差分だけのレビューと並ぶときは、こちらが全体を見たものだと分かるようにする
            who = ("全体：" if any(x["kind"] == "ai-diff" for x in shown) else "") + e["model"]
        else:
            who = f'<a href="{about}#shikkuri">しっくり感</a>（{e["who"]}）'
        note = f'（{e["note"]}）' if e.get("note") else ""
        parts.append(f'{who}・{e["date"]}・{ver}{note}')
    line = "最終レビュー：" + "／".join(parts) + "。"
    own = [e for e in shown if "reviewed_page" not in e]
    if not own or reader_version.steps(name) > max(reader_version.steps(name, e["commit"]) for e in own):
        line += "そのあとに更新があります。"
    return line


def check_ledger() -> int:
    """台帳の行が、ページ・commit・版の数え方と合うかを見る。合わなければ 1。"""
    bad = 0
    data = load()
    known = reader_version.pages()
    for name, entries in data["pages"].items():
        if name not in known:
            print(f"   台帳：{name} は版を付けるページに無い（pd/content/reviews.json）")
            bad = 1
            continue
        for e in entries:
            vname = e.get("reviewed_page", name)
            if vname not in known:
                print(f"   台帳：{name} の reviewed_page {vname} は版を付けるページに無い")
                bad = 1
                continue
            rel = known[vname][0].relative_to(ROOT.parent).as_posix()
            if e.get("kind") not in KINDS:
                print(f"   台帳：{name} の行の kind が {e.get('kind')!r}")
                bad = 1
                continue
            need = {"ai": ("model",), "ai-diff": ("model", "base", "base_version")}.get(e["kind"], ("who",))
            for key in ("date", "commit", "version", *need):
                if not e.get(key):
                    print(f"   台帳：{name} の {e['kind']} の行に {key} が無い")
                    bad = 1
            if not e.get("commit"):
                continue
            r = subprocess.run(["git", "cat-file", "-e", f"{e['commit']}:{rel}"], cwd=ROOT, capture_output=True)
            if r.returncode:
                print(f"   台帳：{name} の commit {e['commit'][:8]} に正本 {rel} が無い")
                bad = 1
                continue
            want = reader_version.version(vname, e["commit"])
            if e.get("version") != want:
                print(f"   台帳：{name} の {e['kind']} の版が {e.get('version')}、commit {e['commit'][:8]} の時点では {want}")
                bad = 1
            if e["kind"] == "ai-diff" and e.get("base"):
                bwant = reader_version.version(vname, e["base"])
                if e.get("base_version") != bwant:
                    print(f"   台帳：{name} の ai-diff の base の版が {e.get('base_version')}、commit {e['base'][:8]} の時点では {bwant}")
                    bad = 1
    return bad


def add(name: str, kind: str, commit: str, day: str, model: str | None, who: str | None, note: str | None,
        base: str | None = None) -> None:
    if name not in reader_version.pages():
        sys.exit(f"ERROR: {name} は版を付けるページに無い（build-reader-lp.py の PAGES を見る）")
    sha = _git("rev-parse", "--verify", f"{commit}^{{commit}}")
    row = {"kind": kind, "date": day, "commit": sha, "version": reader_version.version(name, sha)}
    if kind == "ai-diff":
        if not base:
            sys.exit("ERROR: --ai-diff には --base（差分の始まりの commit。前に受けたレビューの commit）が要る")
        bsha = _git("rev-parse", "--verify", f"{base}^{{commit}}")
        row.update(model=model, base=bsha, base_version=reader_version.version(name, bsha))
    elif kind == "ai":
        row["model"] = model
    else:
        row["who"] = who
    if note:
        row["note"] = note
    data = load()
    data["pages"].setdefault(name, []).append(row)
    save(data)
    print(f"台帳に足した：{name} {kind} {day} ver. {row['version']}（{sha[:8]}）")
    print("生成し直す：cd pd && python3 scripts/build-reader-lp.py")


def main() -> None:
    ap = argparse.ArgumentParser(description="レビューの台帳（pd/content/reviews.json）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="レビューの行を足す")
    a.add_argument("page", help="生成物の名前（love-driven-dev.html など）")
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--ai", metavar="MODEL", help="AI のレビュー（モデルの表示名）")
    g.add_argument("--ai-diff", metavar="MODEL", help="AI の差分だけのレビュー（モデルの表示名。--base が要る）")
    g.add_argument("--shikkuri", action="store_true", help="pjdhiro のしっくり感")
    a.add_argument("--base", help="差分だけのレビューの始まりの commit（前に受けたレビューの commit）")
    a.add_argument("--commit", default="HEAD", help="レビューした版の commit（既定は HEAD）")
    a.add_argument("--date", default=date.today().isoformat())
    a.add_argument("--who", default="pjdhiro")  # 人の名で、repo ではない。old-repo-refs: ok
    a.add_argument("--note")
    s = sub.add_parser("show", help="生成される最終レビューの行を出す")
    s.add_argument("page")
    args = ap.parse_args()
    if args.cmd == "add":
        kind = "ai" if args.ai else "ai-diff" if args.ai_diff else "shikkuri"
        add(args.page, kind, args.commit, args.date, args.ai or args.ai_diff, args.who, args.note, args.base)
    else:
        print(render_ja(args.page))


if __name__ == "__main__":
    main()
