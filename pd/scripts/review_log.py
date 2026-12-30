"""レビューの台帳（pd/content/reviews.json）：どのページの、どの版を、誰がレビューしたか。

読み物の頭の注意書きの「最終レビュー」の行は、この台帳から生成する（テンプレートの <!--LAST-REVIEW-->）。
英語版（*-en.html）の「Last review」の行も同じ台帳から作る（render_en・2026-12-18）。英語版の行は ai だけで、版は
レビューした commit の時点で題の横に出していた版の表示（「1.312 (ja)」）。別のページから分けた英語版は、台帳の en_parts に名詞（page・list）を置く。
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
  python3 pd/scripts/review_log.py relink [--dry-run]     載せ直しで変わった commit の番号を、今の番号に付け替える
  （工事中のページに --ai・--ai-diff を足すときは --stage が要る：ask＝工事中を外してよいかを、締めの報告で pjdhiro に聞く／
    keep＝外せない理由があり、--stage-why に書く。状態の見直しを忘れたまま終わらないため・2026-12-30。
    モデルの名は正式名称で書く。meta の gpt-6.2-astra の形は止める）
  （add と relink のあとは cd pd && python3 scripts/build-reader-lp.py で生成し直す）
"""
from __future__ import annotations

import argparse
import json
import re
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


_EN_VERSION = re.compile(r'<span class="ldd-version"[^>]*>ver\. ([^<]*)</span>')


def en_version(name: str, commit: str) -> str | None:
    """英語版の、その commit の時点の版の表示（題の横の「ver. … (ja)」の中身）。英語版は自分の版を数えず、英訳した日本語版の版を手で書く（docs/rules/decisions.md）。"""
    _src, tpl, _out = reader_version.en_pages()[name]
    try:
        text = _git("show", f"{commit}:{tpl.relative_to(ROOT.parent).as_posix()}")
    except subprocess.CalledProcessError:
        return None
    m = _EN_VERSION.search(text)
    # 題の横に版を出していない英語版は、commit の番号で指す（2026-12-26）
    return m.group(1) if m else commit[:9]


def render_en(name: str, data: dict | None = None) -> str:
    """英語版の頭の注意書きの「Last review」の行（<br> の前まで）。日本語の行と同じ形を英語で書く（docs/rules/writing.md §6-8 の 2）。

    英語版の台帳の行は AI のレビュー（ai）だけ。版は、レビューした commit の時点で題の横に出していた版の表示。
    行が無いページは「まだ受けていません」。別のページから分けたページ（台帳の en_parts）は、元のページを見るよう添える。
    """
    data = data or load()
    entries = data["pages"].get(name, [])
    if not entries:
        noun = data.get("en_parts", {}).get(name)
        if noun:
            return f"Last review: none yet for this {noun} on its own; see the original page."
        return "Last review: none yet for this English edition."
    src, tpl, _out = reader_version.en_pages()[name]
    e = _latest(entries, "ai")
    ver = f'<a href="{REPO_URL}/{e["commit"]}/{src.relative_to(ROOT.parent).as_posix()}">ver. {e["version"]}</a>'
    line = f'Last review: {e["model"]}, {e["date"]}, of this English version {ver}.'
    paths = [str(src), str(tpl)]
    if int(_git("rev-list", "--count", f'{e["commit"]}..HEAD', "--", *paths)) or _git("status", "--porcelain", "--", *paths):
        line += " There have been updates since."
    return line


def _on_branch(commit: str) -> bool:
    """commit が今の枝（HEAD）の履歴にあるか。

    手元の git に在るだけでは足りない。載せ直し（rebase）で番号が変わる前の commit は手元にだけ残り、
    新しい clone（GitHub の Check）には無く、公開ページの正本へのリンクも開けない（2026-12-22）。
    """
    def within(tip):
        return subprocess.run(["git", "merge-base", "--is-ancestor", commit, tip], cwd=ROOT, capture_output=True).returncode == 0
    # 合流の途中（MERGE_HEAD がある間）は、合流する相手の履歴も、次の commit の履歴に入る（2026-12-23）
    merging = subprocess.run(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"], cwd=ROOT, capture_output=True).returncode == 0
    return within("HEAD") or (merging and within("MERGE_HEAD"))


def check_ledger() -> int:
    """台帳の行が、ページ・commit・版の数え方と合い、commit が今の枝の履歴にあるかを見る。合わなければ 1。"""
    bad = 0
    data = load()
    known = reader_version.pages()
    en = reader_version.en_pages()
    for name in data.get("en_parts", {}):
        if name not in en:
            print(f"   台帳：en_parts の {name} は英語版のページに無い（pd/content/reviews.json）")
            bad = 1
    for name, entries in data["pages"].items():
        off = [(key, e[key]) for e in entries for key in ("commit", "base") if e.get(key) and not _on_branch(e[key])]
        if off:
            for key, sha in off:
                print(f"   台帳：{name} の {key} {sha[:9]} が今の枝（HEAD）の履歴に無い。載せ直しで番号が変わったなら、"
                      "python3 -I pd/scripts/review_log.py relink で付け替えて生成し直す（pd/content/reviews.json）")
            bad = 1
            continue
        if name in en:
            rel = en[name][0].relative_to(ROOT.parent).as_posix()
            for e in entries:
                if e.get("kind") != "ai" or not all(e.get(k) for k in ("date", "commit", "version", "model")):
                    print(f"   台帳：{name} の行は ai で、date・commit・version・model が要る（英語版）")
                    bad = 1
                    continue
                r = subprocess.run(["git", "cat-file", "-e", f"{e['commit']}:{rel}"], cwd=ROOT, capture_output=True)
                if r.returncode:
                    print(f"   台帳：{name} の commit {e['commit'][:8]} に正本 {rel} が無い")
                    bad = 1
                    continue
                want = en_version(name, e["commit"])
                if e["version"] != want:
                    print(f"   台帳：{name} の版が {e['version']}、commit {e['commit'][:8]} の時点の題の横は {want}")
                    bad = 1
            continue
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


def _identity(commit: str) -> str | None:
    """載せ直しても変わらない、commit の作成日時と題。commit が手元の git に無ければ None。"""
    try:
        return _git("log", "-1", "--format=%at %s", commit, "--")
    except subprocess.CalledProcessError:
        return None


def _contents(name: str, commit: str) -> list[str | None]:
    """commit の時点の、ページの正本とひな形の中身（blob の番号。無ければ None）。"""
    en = reader_version.en_pages()
    paths = [str(p) for p in en[name][:2]] if name in en else reader_version._paths(name)
    found = []
    for p in paths:
        rel = Path(p).relative_to(ROOT.parent).as_posix()
        r = subprocess.run(["git", "rev-parse", "--verify", "-q", f"{commit}:{rel}"],
                           cwd=ROOT, capture_output=True, text=True)
        found.append(r.stdout.strip() if r.returncode == 0 else None)
    return found


def relink(dry_run: bool = False) -> int:
    """今の枝の履歴に無い commit・base を、載せ直したあとの番号に付け替える（2026-12-22）。

    替えるのは、作成日時と題が同じで、ページの正本とひな形の中身も同じ commit が、今の枝に一つだけあるとき。
    中身が違えば、レビューした版と別のものなので替えない（ほかのセッションの直しと合わさったときなど）。
    付け替えられないものが残れば 1。dry_run は書かずに、ずれがあれば 1。
    """
    data = load()
    by_identity: dict[str, list[str]] = {}
    changed = left = 0
    for name, entries in data["pages"].items():
        for e in entries:
            vname = e.get("reviewed_page", name)
            for key, vkey in (("commit", "version"), ("base", "base_version")):
                old = e.get(key)
                if not old or _on_branch(old):
                    continue
                if not by_identity:
                    for row in _git("log", "--format=%H %at %s", "HEAD").splitlines():
                        sha, _, ident = row.partition(" ")
                        by_identity.setdefault(ident.strip(), []).append(sha)
                ident = _identity(old)
                if ident is None:
                    print(f"   替えられない：{name} の {key} {old[:9]} は手元の git に無い")
                    left += 1
                    continue
                same = by_identity.get(ident, [])
                want = _contents(vname, old)
                found = [c for c in same if any(want) and _contents(vname, c) == want]
                if len(found) != 1:
                    why = ("同じ作成日時と題の commit が今の枝に無い" if not same
                           else "正本かひな形の中身が、載せ直しの前と違う" if not found
                           else f"当たる commit が {len(found)} 個ある")
                    print(f"   替えられない：{name} の {key} {old[:9]}：{why}（{ident.partition(' ')[2]}）")
                    left += 1
                    continue
                ver = (en_version if vname in reader_version.en_pages() else reader_version.version)(vname, found[0])
                moved = "" if ver == e.get(vkey) else f"・ver. {e.get(vkey)} → {ver}"
                print(f"   {'替えられる' if dry_run else '替えた'}：{name} の {key} {old[:9]} → {found[0][:9]}{moved}")
                e[key], e[vkey] = found[0], ver
                changed += 1
    if changed and not dry_run:
        save(data)
        print("生成し直す：cd pd && python3 scripts/build-reader-lp.py")
    if left:
        print("替えられなかった行は、載せ直しの前と後の差分を見てから、手で直す（pd/content/reviews.json）")
    if not changed and not left:
        print("台帳の commit は、どれも今の枝の履歴にある")
    return 1 if left or (dry_run and changed) else 0


def is_draft(name: str) -> bool:
    """今のページの状態の印（pd-page-status）が工事中（draft）か。"""
    out = reader_version.output_path(name)
    return out.is_file() and '<meta name="pd-page-status" content="draft">' in out.read_text(encoding="utf-8")


def stage_error(model: str | None, draft: bool, stage: str | None, why: str | None) -> str | None:
    """AI のレビューを足す前に、モデルの名と、工事中のページの状態の決めを確かめる（2026-12-30）。足りなければ、その説明を返す。"""
    if model and re.search(r"gpt-[0-9.]+-[a-z]", model):
        return f"モデルの名は正式名称で書く（{model} でなく、ChatGPT（GPT-6.2 Astra）の形。docs/rules/writing.md §6-8 の 2）"
    if draft and not stage:
        return ("このページの状態は工事中のまま。レビューの直しを入れたら、状態も見直す（docs/rules/writing.md §6-7）。\n"
                "  --stage ask                      工事中を外してよいかを、締めの報告で pjdhiro に聞く\n"
                '  --stage keep --stage-why "理由"  まだ外せない。理由を締めの報告に書く')
    if draft and stage == "keep" and not why:
        return "--stage keep には --stage-why（まだ外せない理由）が要る"
    return None


def add(name: str, kind: str, commit: str, day: str, model: str | None, who: str | None, note: str | None,
        base: str | None = None, stage: str | None = None, why: str | None = None) -> None:
    if name not in reader_version.pages():
        sys.exit(f"ERROR: {name} は版を付けるページに無い（build-reader-lp.py の PAGES を見る）")
    draft = kind != "shikkuri" and is_draft(name)
    problem = stage_error(model, draft, stage, why)
    if problem:
        sys.exit(f"ERROR: {problem}")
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
    if draft:
        print("締めの報告に書く：" + ("工事中を外してよいかを、このページを名指しして pjdhiro に聞く" if stage == "ask"
                                else f"状態は工事中のまま。理由：{why}"))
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
    a.add_argument("--stage", choices=("ask", "keep"), help="工事中のページに AI のレビューを足すときに要る。ask＝外してよいかを聞く・keep＝まだ外せない")
    a.add_argument("--stage-why", help="--stage keep の理由")
    s = sub.add_parser("show", help="生成される最終レビューの行を出す")
    s.add_argument("page")
    r = sub.add_parser("relink", help="載せ直しで変わった commit の番号を、今の番号に付け替える")
    r.add_argument("--dry-run", action="store_true", help="書かずに、替えるものだけを出す")
    args = ap.parse_args()
    if args.cmd == "add":
        kind = "ai" if args.ai else "ai-diff" if args.ai_diff else "shikkuri"
        add(args.page, kind, args.commit, args.date, args.ai or args.ai_diff, args.who, args.note, args.base, args.stage, args.stage_why)
    elif args.cmd == "relink":
        sys.exit(relink(args.dry_run))
    else:
        print(render_ja(args.page))


if __name__ == "__main__":
    main()
