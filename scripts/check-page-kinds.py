#!/usr/bin/env python3
"""公開の HTML のナレッジタイプの印を確かめる（pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§5。2026-12-16）。

- ナレッジタイプの印 <meta name="pd-knowledge-type">（ソフトウェアのたとえの種類）が一つあり、値が決まりの中にある。
  pd・cs・as・ks の全部で止める。値を決めていないページ（ROLE_PENDING）だけは、知らせるだけ。
- 値の一覧（ROLES）は、設計図書 §4 の表の「印の値」の列と同じでなければ止める。
- やり方の紹介の目印 <meta name="pd-page-subject" content="pjdhiro-method">（2026-12-13）を持つページは、
  <body> にも data-page-subject="pjdhiro-method" を持つ。

対象は .github/workflows/pages.yml が本体として写す HTML（index・404・reader・translations・redirects/reader・src・content）。
開発用の見本（src/backgrounds/・src/shaders/diag.html）としまったページ（reader/archive/）は除く。
見るのは git が追うファイル（と、まだ add していない新しいファイル）だけ。.gitignore で外した原典の写し
（cs/knowledge/raw/ の Shift_JIS の HTML など）は公開されないので見ない（2026-12-17）。
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd")
# ナレッジタイプの値（DESIGN-page-kinds.md §4。outside は種類の外：転送・404・しまったもの・開発用の見本）
ROLES = {"readme", "map", "proc", "std-lib", "own-lib", "ext-lib", "adapter", "test", "app", "log", "other", "outside"}
# ナレッジタイプの印を見る束（pd のほかに。pages.yml はディレクトリごと出す）
ROLE_OTHER_ROOTS = ("cs", "as", "ks")
# 値を決めていないページ。決めたら外す（2026-12-16：意識の構造はしまい、転送ページと archive の写しを outside にした）
ROLE_PENDING = set()
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def tracked():
    """git が追う HTML と、まだ add していない新しい HTML（無視されたものは入れない）。REPO からの相対の道。"""
    r = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.html"],
        cwd=REPO, capture_output=True, check=True,
    )
    return {f for f in r.stdout.decode("utf-8").split("\0") if f and os.path.exists(os.path.join(REPO, f))}


TRACKED = None


def is_tracked(rel):
    global TRACKED
    if TRACKED is None:
        TRACKED = tracked()
    return os.path.normpath(rel) in TRACKED


def files():
    os.chdir(ROOT)
    out = ["index.html", "404.html"]
    for pat in ("reader/**/*.html", "translations/*.html", "redirects/reader/*.html", "src/**/*.html", "content/**/*.html"):
        out += sorted(glob.glob(pat, recursive=True))
    hidden = ("reader/archive/", "src/backgrounds/", "src/shaders/diag.html")
    return [f for f in out if not f.startswith(hidden) and is_tracked(os.path.join("pd", f))]


def roles(s):
    return re.findall(r'<meta name="pd-knowledge-type" content="([^"]*)">', s)


def role_err(f, s):
    r = roles(s)
    if len(r) != 1 or r[0] not in ROLES:
        return f"{f}：pd-knowledge-type が一つでないか、値が決まりの外（{r}）"
    return None


def other_files():
    """cs・as・ks の公開の HTML（pages.yml はディレクトリごと出す）。雛形（scripts/）は除く。"""
    out = []
    for d in ROLE_OTHER_ROOTS:
        for f in sorted(glob.glob(os.path.join(REPO, d, "**", "*.html"), recursive=True)):
            rel = os.path.relpath(f, REPO)
            if "/node_modules/" in rel or "/scripts/" in rel or not is_tracked(rel):
                continue
            out.append(rel)
    return out


def design_roles():
    """設計図書 §4 の表の「印の値」の列を読む。検査の ROLES と食い違えば止める。"""
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pd", "knowledge", "research", "site-about", "DESIGN-page-kinds.md")
    vs = set()
    on = False
    for line in open(d, encoding="utf-8"):
        if line.startswith("| 種類 | 印の値 |"):
            on = True
            continue
        if on:
            if not line.startswith("|"):
                break
            m = re.match(r"\|[^|]*\| `([a-z-]+)` \|", line)
            if m:
                vs.add(m.group(1))
    return vs


def main():
    errs = []
    dv = design_roles()
    if dv != ROLES:
        errs.append(f"ナレッジタイプの値の一覧が、設計図書 §4 の表と食い違う（設計図書だけ：{sorted(dv - ROLES)}・検査だけ：{sorted(ROLES - dv)}）")
    warns = []
    for f in other_files():
        e = role_err(f, open(os.path.join(REPO, f), encoding="utf-8").read())
        if e:
            (warns if f in ROLE_PENDING else errs).append(e)
    for f in files():
        s = open(f, encoding="utf-8").read()
        e = role_err(f, s)
        if e:
            errs.append(e)
        if '<meta name="pd-page-subject" content="pjdhiro-method">' in s and 'data-page-subject="pjdhiro-method"' not in s:
            errs.append(f"{f}：やり方の紹介の目印があるのに、<body> に data-page-subject が無い")
    if warns:
        print(f"知らせ：値を決めていないページのナレッジタイプの印（pd-knowledge-type）が無い {len(warns)} 件（ROLE_PENDING。止めない）")
    if errs:
        print("\n".join(errs))
        print(f"ERROR: ナレッジタイプの印の食い違い {len(errs)} 件（決まりは pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§5）")
        sys.exit(1)
    print(f"OK：{len(files())} ファイル")


if __name__ == "__main__":
    main()
