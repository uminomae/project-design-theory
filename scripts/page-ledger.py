"""ページの台帳（docs/page-ledger.md）を作る。SEO を済ませた記録（docs/page-ledger-seo.tsv）を足す。

台帳は、公開のページごとに、今の版・main に出ている版・公開の状態・検索に出すか・
AI のレビューと pjdhiro のしっくり感をどの版で受けたか・SEO を済ませた日と版を、一つの表に並べる（2026-12-14）。

材料（台帳はここから作るだけで、手で直さない）：
- 版：pd/scripts/reader_version.py（正本とひな形に触れた commit の数）
- レビュー・しっくり感：pd/content/reviews.json（pd/scripts/review_log.py で足す）
- 公開の状態・検索：生成したページの「状態：」の行と robots の noindex
- main の版：origin/main の同じページ（手元の origin/main。fetch していなければ古い）
- 英語版の有無と古さ：docs/en-editions/translated-from.tsv（scripts/en-editions.py が足す）
- SEO を済ませた記録：docs/page-ledger-seo.tsv（このスクリプトの seo で足す。手で書き足してもよい）
- 形式だけのレビューを回した記録：docs/page-ledger-form.tsv（このスクリプトの form で足す。書き方は seo と同じ）

使い方：
  python3 scripts/page-ledger.py                       台帳を作り直す
  python3 scripts/page-ledger.py seo <ページ> [--date YYYY-MM-DD] [--note 文]
                                                       SEO を済ませた記録を足して、台帳を作り直す
  python3 scripts/page-ledger.py form <ページ…> [--date …] [--note 文]
                                                       形式だけのレビューを回した記録を足して、台帳を作り直す（ページは並べて書ける）
      <ページ> は repo の根からの道（pd/reader/love-driven-dev.html）か、読み物のファイル名（love-driven-dev.html）
"""
from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PD = ROOT / "pd"
OUT = ROOT / "docs/page-ledger.md"
SEO = ROOT / "docs/page-ledger-seo.tsv"
FORM = ROOT / "docs/page-ledger-form.tsv"
SEO_HEAD = "# SEO を済ませた記録。列：ページ（repo の根からの道）・日付・版（英語版と入口は -）・commit・メモ。新しい行を下に足す（scripts/page-ledger.py seo）\n"
FORM_HEAD = "# 形式だけのレビュー（様式・文章量・表記と部品）を回した記録。中身のレビュー（pd/content/reviews.json）とは別で、帯の「最終レビュー」は進めない。列：ページ（repo の根からの道）・日付・版（英語版と入口は -）・commit・メモ。新しい行を下に足す（scripts/page-ledger.py form）\n"

sys.path.insert(0, str(PD / "scripts"))
import reader_version  # noqa: E402
import review_log  # noqa: E402

_spec = importlib.util.spec_from_file_location("en_editions", ROOT / "scripts/en-editions.py")
en_editions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(en_editions)

# 読み物のほかに台帳に載せる入口
ENTRANCES = [
    ("pd/index.html", "HOME"),
    ("cs/index.html", "創造の探索"),
    ("ks/index.html", "欠損駆動思考"),
    ("as/index.html", "意識とは"),
]


def git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def rel(p: Path) -> str:
    return p.resolve().relative_to(ROOT).as_posix()


def read_rows(path: Path) -> list[list[str]]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            rows.append((line.split("\t") + [""] * 5)[:5])
    return rows


def last_row(rows: list[list[str]]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for r in rows:
        out[r[0]] = r  # 後ろの行が新しい
    return out


def page_facts(text: str) -> tuple[str, str, bool]:
    """題・状態・検索に出すか。"""
    m = re.search(r"<title>([^<]*)</title>", text)
    title = re.sub(r"\s*\|\s*[^|]*$", "", m.group(1)).strip() if m else ""
    m = re.search(r"(?:状態：|Status: )(?:🚧\s*)?<b>([^<]*)</b>", text)
    status = m.group(1) if m else "-"
    noindex = re.search(r'<meta name="robots" content="[^"]*noindex', text) is not None
    return title, status, not noindex


def main_text(path: str) -> str | None:
    r = subprocess.run(["git", "show", f"origin/main:{path}"], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def ver_of(text: str | None) -> str | None:
    if text is None:
        return None
    m = re.search(r'data-reader-version="([^"]*)"', text)
    return m.group(1) if m else None


def review_cell(name: str, entries: list[dict], kind: str, now: int) -> str:
    e = review_log._latest(entries, kind)
    if not e:
        return "-"
    vname = e.get("reviewed_page", name)
    if kind == "ai-diff":
        v = f'{e["base_version"]}→{e["version"]}'
    else:
        v = e["version"]
    cell = f'{v}・{e["date"][5:]}'
    if vname == name:
        ahead = now - reader_version.steps(name, e["commit"])
        if ahead > 0:
            cell += f"（+{ahead}）"
    else:
        cell += f"（{vname} として）"
    return cell


def form_cell(r: list[str] | None, now: int | None) -> str:
    """形式の記録は、直しと同じ commit に入る。commit からでなく、記録した版の番号から、進んだ数を出す。"""
    if not r:
        return "-"
    cell = r[1][5:]
    if r[2] and r[2] != "-":
        cell += f"・{r[2]}"
        major, minor = r[2].split(".")
        ahead = (now or 0) - ((int(major) - 1) * 1000 + int(minor))
        if ahead > 0:
            cell += f"（+{ahead}）"
    return cell


def seo_cell(r: list[str] | None, now: int | None, name: str | None) -> str:
    if not r:
        return "-"
    cell = r[1][5:]
    if r[2] and r[2] != "-":
        cell += f"・{r[2]}"
        if now is not None and name and r[3]:
            try:
                ahead = now - reader_version.steps(name, r[3])
                if ahead > 0:
                    cell += f"（+{ahead}）"
            except subprocess.CalledProcessError:
                pass
    return cell


def build() -> str:
    reviews = review_log.load()["pages"]
    seo = last_row(read_rows(SEO))
    form = last_row(read_rows(FORM))
    pages = reader_version._all()  # 日本語版：名前 → (正本, ひな形, 生成物)
    lines = [
        "# ページの台帳",
        "",
        "<!-- 生成物。手で直さない。python3 scripts/page-ledger.py で作り直す。commit のたびには作り直さない（版と main は動き続ける）ので、見る前・SEO やレビューを記録したとき・セッションの終わりに作り直す。merge で食い違ったら、作り直して取る -->",
        "",
        f"作った日：{date.today().isoformat()}（main は、そのときの手元の origin/main）。",
        "",
        "公開のページごとに、版・main に出ている版・状態・検索・レビュー・しっくり感・SEO を一つに並べる（2026-12-14）。",
        "",
        "- 版：ver. 1.xxx（`pd/scripts/reader_version.py`。正本とひな形に触れた commit で 0.001）。英語版は数えない。",
        "- main：origin/main に出ている版。= は今の版と同じ、- は main に無い（手元の origin/main で見る）。",
        "- 状態：ページの頭の「状態：」（工事中／推敲中・内容確定／随時更新中（ベータ版）ほか）。検索：○ 出す／× noindex。",
        "- AI 全体・AI 差分・しっくり感：いちばん新しいものの版と日付（`pd/content/reviews.json`）。（+N）は、そのあと N 版進んだ。",
        "- SEO：検索の入口として整え終えた日と版（`docs/page-ledger-seo.tsv`。`python3 scripts/page-ledger.py seo <ページ>` で足す）。物差しは `docs/seo-pages.md`。",
        "- 英語：- 英語版が無い／○ 今の日本語版から訳した／N 行 訳したあとに日本語の正本で変わった行の数（コメントは数えない）／? 元の版の記録が無い。元の版は `docs/en-editions/translated-from.tsv`、一覧は `python3 scripts/en-editions.py list`。",
        "- 形式：様式・文章量・表記と部品だけを見て、そろえ終えた日と版（`docs/page-ledger-form.tsv`。`python3 scripts/page-ledger.py form <ページ>` で足す）。中身のレビューではないので、帯の「最終レビュー」は進めない。",
        "- しっくり感を待っているページの一覧は、手で書く `docs/page-ledger-shikkuri.md`（優先の高・低と、見てほしいところ）。",
        "- 作り直すとき：Astra（ChatGPT）のレビューを記録したとき・pjdhiro のしっくり感を確かめたとき・SEO を済ませたときは、同じ commit で必ず作り直す。ほかに、見る前とセッションの終わり。",
        "",
        "## 入口",
        "",
        "| ページ | 状態 | 検索 | main | SEO |",
        "|---|---|---|---|---|",
    ]
    for path, label in ENTRANCES:
        p = ROOT / path
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        _t, status, search = page_facts(text)
        mt = main_text(path)
        same = "-" if mt is None else ("=" if mt == text else "≠")
        lines.append(f"| {label} `{path}` | {status} | {'○' if search else '×'} | {same} | {seo_cell(seo.get(path), None, None)} |")

    def section(title: str, names: list[str]) -> None:
        lines.extend(["", f"## {title}", "",
                      "| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 形式 | 英語 |",
                      "|---|---|---|---|---|---|---|---|---|---|---|---|"])
        for name in names:
            _src, _tpl, out = pages[name]
            text = out.read_text(encoding="utf-8")
            title, status, search = page_facts(text)
            now = reader_version.steps(name)
            v = reader_version.fmt(now)
            mv = ver_of(main_text(rel(out)))
            mcell = "-" if mv is None else ("=" if mv == v else mv)
            ents = reviews.get(name, [])
            lines.append(
                f"| `{name}` | {title} | {v} | {mcell} | {status} | {'○' if search else '×'} | "
                f"{review_cell(name, ents, 'ai', now)} | {review_cell(name, ents, 'ai-diff', now)} | "
                f"{review_cell(name, ents, 'shikkuri', now)} | {seo_cell(seo.get(rel(out)), now, name)} | {form_cell(form.get(rel(out)), now)} | {en_editions.cell(out.stem) if out.parent.name != 'translations' else '-'} |"
            )

    # AI協働のノート（ai-collab/・2026-12-18）は読み物と一緒に並べる
    reader = sorted(n for n in pages if pages[n][2].parent.name in ("reader", "ai-collab", "joushiki"))
    trans = sorted(n for n in pages if pages[n][2].parent.name not in ("reader", "ai-collab", "joushiki"))
    # 検索に出すページを先に
    def searched(n: str) -> bool:
        return page_facts(pages[n][2].read_text(encoding="utf-8"))[2]
    section("読み物（検索に出す）", [n for n in reader if searched(n)])
    section("読み物（noindex）", [n for n in reader if not searched(n)])
    section("原典の訳", trans)

    # 英語版
    lines.extend(["", "## 英語版", "", "版は数えない。main：= 同じ・≠ 違う・- 無い。元の版：訳したときの日本語版。ずれ：そのあと日本語の正本で変わった行の数（○ は 0）。", "",
                  "| ページ | 題 | main | 状態 | 検索 | SEO | 形式 | 元の版 | ずれ |", "|---|---|---|---|---|---|---|---|---|"])
    for out in sorted((PD / "reader").glob("*-en.html")) + sorted((PD / "ai-collab").glob("*-en.html")) + sorted((PD / "translations").glob("*-en.html")):
        path = rel(out)
        text = out.read_text(encoding="utf-8")
        title, status, search = page_facts(text)
        mt = main_text(path)
        same = "-" if mt is None else ("=" if mt == text else "≠")
        ja = out.stem[:-3]
        base = (en_editions.english(ja) or ("-",))[0] if ja in en_editions.pages() else "-"
        gap = en_editions.cell(ja) if ja in en_editions.pages() else "-"
        lines.append(f"| `{out.name}` | {title} | {same} | {status} | {'○' if search else '×'} | {seo_cell(seo.get(path), None, None)} | {form_cell(form.get(path), None)} | {base} | {gap} |")
    return "\n".join(lines) + "\n"


def resolve(page: str) -> str:
    p = ROOT / page
    if p.exists():
        return rel(p)
    for d in ("pd/reader", "pd/ai-collab", "pd/joushiki", "pd/translations"):
        if (ROOT / d / page).exists():
            return f"{d}/{page}"
    sys.exit(f"ERROR: {page} が見つからない")


def add_row(tsv: Path, head: str, page: str, day: str, note: str) -> None:
    path = resolve(page)
    name = Path(path).name
    ver = reader_version.version(name) if name in reader_version.pages() else "-"
    commit = git("rev-parse", "HEAD")
    if not tsv.exists():
        tsv.write_text(head, encoding="utf-8")
    with tsv.open("a", encoding="utf-8") as f:
        f.write("\t".join([path, day, ver, commit, note]) + "\n")
    print(f"足した：{path}\t{day}\t{ver}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", choices=["seo", "form"])
    ap.add_argument("page", nargs="*")
    ap.add_argument("--date", default=date.today().isoformat())
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    if a.cmd:
        if not a.page:
            sys.exit("ページを書く")
        tsv, head = (SEO, SEO_HEAD) if a.cmd == "seo" else (FORM, FORM_HEAD)
        for page in a.page:
            add_row(tsv, head, page, a.date, a.note)
    text = build()
    OUT.write_text(text, encoding="utf-8")
    print(f"作った：{rel(OUT)}")


if __name__ == "__main__":
    main()
