"""読み物の版番号（ver. 1.xxx）を git の commit の数から出す。

pd の読み物は全部（build-reader-lp.py の PAGES。原典の訳のページも）、正本かテンプレートに触れた
commit のたびに 0.001 上がる版を、題の隣に出す（Love駆動開発は 2026-11-13、心理的安全性とはは 11-14 から。
ほかのページは 2026-12-10 から。付箋 i20261210041149jmj）。

- 数えるのは、正本とテンプレートに触れた commit（`git rev-list --count <commit> -- <正本> <テンプレート>`）。
  原典の訳のページは、正本が <!--JA-TEXT:…--> で差し込む訳の本文の md（pd/knowledge/translations/）も数える（2026-12-14）。
  生成物（reader/*.html）は数えない。生成物を数えると、生成し直すたびに数が動き、落ち着かない。
- 正本かテンプレートに commit 前の変更（index でも作業ツリーでも）があれば、次の commit の分として 1 を足す。
  生成 → check → commit の順で回すと、commit したあとの数と同じ版が出る（最終更新日と同じ考え方）。
- 基点（BASES）：Love駆動開発と心理的安全性とはは、版を入れた commit を 1.000 にした（それまでの数を引く）。
  2026-12-10 に足したページは、最初の commit から全部数える（基点 0。57 本目なら 1.057）。
- 英語版（*-en.html）は数えない。英訳した日本語版の版を手で書く（docs/rules/decisions.md）。
- 500 を超えたら（1.500 を過ぎたら）、2.x にするかを pjdhiro に諮る（docs/rules/decisions.md）。ページごとに数える。
  生成と check.sh が知らせる。

使い方：
  python3 pd/scripts/reader_version.py           ページごとの今の版を出す
  python3 pd/scripts/reader_version.py --check   生成物の版と最終レビューの行が今の数と台帳に合うか、台帳の commit が今の枝の履歴にあるかを見る（合わなければ 1）
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # pd/

# 版を入れた commit を 1.000 にしたページの基点（それまでの commit の数）
BASES = {
    "love-driven-dev.html": 220,
    # 版を入れた commit が 57 本目（それまでの 56 commit を数えれば 1.057 だった）
    "psychological-safety.html": 57,
}

# 名を変えてファイルを移したページの、前の正本とテンプレート（repo の根からのパス）。
# git rev-list はパスの付け替えを追わないので、前のパスも数えて、版が戻らないようにする（2026-12-18）
RENAMED = {
    "influences.html": [
        "pd/knowledge/research/influences-psychology/READER-influences-psychology.md",
        "pd/scripts/reader-influences-psychology-template.html",
    ],
    "three-axes.html": [
        "pd/knowledge/research/convergent-pointing/READER-convergent-pointing.md",
        "pd/scripts/reader-convergent-pointing-template.html",
    ],
}

ASK_AT = 500  # 1.500 を過ぎたら 2.x にするかを諮る


@lru_cache(maxsize=None)
def _all() -> dict[str, tuple[Path, Path, Path]]:
    """build-reader-lp.py の PAGES：生成物の名前 → (正本, テンプレート, 生成物)。英語版は除く。"""
    spec = importlib.util.spec_from_file_location("build_reader_lp", ROOT / "scripts/build-reader-lp.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {
        html.name: (src, tpl, html)
        for src, tpl, html, _style in mod.PAGES
        if not html.name.endswith("-en.html")
    }


@lru_cache(maxsize=None)
def en_pages() -> dict[str, tuple[Path, Path, Path]]:
    """英語版（版を付けない）：生成物の名前 → (正本, テンプレート, 生成物)。最終レビューの行だけを台帳から作る。"""
    spec = importlib.util.spec_from_file_location("build_reader_lp_en", ROOT / "scripts/build-reader-lp.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {html.name: (src, tpl, html) for src, tpl, html, _style in mod.PAGES if html.name.endswith("-en.html")}


def pages() -> dict[str, tuple[Path, Path]]:
    """版を付けるページ：生成物の名前 → (正本, テンプレート)。"""
    return {k: (v[0], v[1]) for k, v in _all().items()}


def output_path(name: str) -> Path:
    """生成物の置き場（reader/ か translations/）。"""
    return _all()[name][2]


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.strip()


_JA_TEXT = re.compile(r"<!--JA-TEXT:(.*?)-->")


@lru_cache(maxsize=None)
def _paths(name: str) -> list[str]:
    """数える正本：正本の md・テンプレートと、正本が <!--JA-TEXT:…--> で差し込む訳の本文の md。

    原典の訳のページは、訳と原文の本文が pd/knowledge/translations/ の対訳の md にあり、正本の md は頭の案内だけ。
    訳の本文を直しても版が上がるよう、差し込む md も数える（2026-12-14）。差し込む先は今の正本から読む。
    """
    src, tpl = pages()[name]
    found = [str(src), str(tpl)]
    if src.exists():
        for m in _JA_TEXT.finditer(src.read_text(encoding="utf-8")):
            p = str((src.parent / m.group(1).strip()).resolve())
            if p not in found:
                found.append(p)
    top = ROOT.parent
    found += [str(top / q) for q in RENAMED.get(name, [])]
    return found


def steps(name: str, commit: str | None = None) -> int:
    """基点からの commit の数。commit を省くと今の数（commit 前の変更があれば、その分を足す）。"""
    count = int(_git("rev-list", "--count", commit or "HEAD", "--", *_paths(name)))
    if commit is None and _git("status", "--porcelain", "--", *_paths(name)):
        count += 1
    return count - BASES.get(name, 0)


def fmt(n: int) -> str:
    return f"{1 + n // 1000}.{n % 1000:03d}"


def version(name: str, commit: str | None = None) -> str:
    n = steps(name, commit)
    if n < 0:
        sys.exit(f"ERROR: {name} の commit の数が基点より少ない（{n}）。浅い clone か、古い枝")
    return fmt(n)


def notice(name: str) -> str | None:
    n = steps(name)
    if n >= ASK_AT:
        return (
            f"知らせ：{name} の版が {version(name)} になった（1.500 に届いた）。"
            "2.x にするかを pjdhiro に諮る（docs/rules/decisions.md の読み物の版番号の行）"
        )
    return None


def check() -> int:
    import review_log

    if review_log.check_ledger():
        return 1  # 台帳の commit が無いと、最終レビューの行を組めない。先に台帳を直す
    bad = 0
    for name in pages():
        out = output_path(name)
        text = out.read_text(encoding="utf-8")
        m = re.search(r'data-reader-version="([^"]*)"', text)
        want = version(name)
        have = m.group(1) if m else None
        if have != want:
            print(f"   {name}：版が {have}、今の数では {want}。cd pd && python3 scripts/build-reader-lp.py で生成し直す")
            bad = 1
        line = review_log.render_ja(name)
        if line not in text:
            print(f"   {name}：最終レビューの行が台帳（pd/content/reviews.json）と合わない。生成し直す")
            bad = 1
        msg = notice(name)
        if msg:
            print("   " + msg)
    for name, (_src, tpl, out) in en_pages().items():
        if "<!--LAST-REVIEW-->" not in tpl.read_text(encoding="utf-8"):
            continue
        if review_log.render_en(name) not in out.read_text(encoding="utf-8"):
            print(f"   {name}：最終レビューの行が台帳（pd/content/reviews.json）と合わない。生成し直す")
            bad = 1
    return bad


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "scripts"))
    if sys.argv[1:] == ["--check"]:
        sys.exit(check())
    for name in pages():
        print(name, version(name))
