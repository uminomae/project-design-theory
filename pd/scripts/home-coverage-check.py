#!/usr/bin/env python3
"""HOME の独立ページへのリンクの木が、pd/reader/ の独立ページを全部指しているかを確かめる。

木として数えるのは、HOME（pd/index.html）の章（section.content-section）の中の
カード・棚と、その他の探索の残りの窓（#explore-modal）。頭の図と、デザインフローの図
（design-flow の静的な写し）は木ではないので数えない。

外すもの：
- 転送だけのページ（meta refresh）
- 英語版（*-en.html）：日本語版が木にあり、英語の HOME の文（pd/src/content/site-data.mjs）が
  英語版を指していればよい
- pjdhiro が HOME から外すと決めたページ（HOME_EXCLUDED。docs/rules/decisions.md にその行を書く）

足りないページがあれば名を挙げて 1 で終わる。足すときは、HOME の決まり（pd/index.html の
<head> のコメント）の棚の節に従い、今の群に入れる。どの群にも合わないものは「その他のページ」へ。
（2026-12-10）
"""
import os
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from unlinked_pages import UNLINKED  # noqa: E402

# pjdhiro が HOME から外すと決めたページ（2026-12-10・付箋 i202612100226086bk）
HOME_EXCLUDED = {"vibe-to-code.html", "vibe-to-code-en.html"} | {f"{s}.html" for s in UNLINKED}

ROOT = pathlib.Path(__file__).resolve().parents[2]
PD = ROOT / "pd"


def git_known(root, *specs):
    """git が追うファイルと、まだ add していない新しいファイル（.gitignore で無視されたものは入れない）の絶対の道。"""
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *specs],
                       cwd=root, capture_output=True, check=True)
    return {os.path.normpath(os.path.join(root, f)) for f in r.stdout.decode("utf-8").split("\0") if f}


def home_tree_text() -> str:
    html = (PD / "index.html").read_text(encoding="utf-8")
    start = html.find('<section class="content-section')
    end = html.find("</main>")
    if start < 0 or end < 0:
        sys.exit("HOME の章（section.content-section）か </main> が見つからない")
    body = html[start:end]
    body = re.sub(r"<!--design-flow:(\w+)-->.*?<!--/design-flow:\1-->", "", body, flags=re.S)
    m = re.search(r'id="explore-modal".*?(?=<!-- Shelf More Modal|id="shelf-more-modal")', html, flags=re.S)
    if not m:
        sys.exit("その他の探索の窓（#explore-modal）が見つからない")
    return body + m.group(0)


def main() -> int:
    tree = set(re.findall(r'href="\./(?:reader|ai-collab|joushiki)/([\w\-]+\.html)', home_tree_text()))  # AI協働のノートは ai-collab/（2026-12-18）。joushiki/ は目次だけを見る（記事は目次から読む・2026-12-29）
    site_data = (PD / "src/content/site-data.mjs").read_text(encoding="utf-8")
    missing = []
    known = git_known(ROOT, "pd/reader/*.html", "pd/ai-collab/*.html", "pd/joushiki/shelf-*.html")
    for path in sorted(p for p in [*(PD / "reader").glob("*.html"), *(PD / "ai-collab").glob("*.html"), *(PD / "joushiki").glob("shelf-*.html")] if os.path.normpath(str(p)) in known):
        name = path.name
        text = path.read_text(encoding="utf-8")
        if re.search(r'http-equiv="refresh"', text, flags=re.I):
            continue
        if name in tree or name in HOME_EXCLUDED:
            continue
        if name.endswith("-en.html"):
            base = name[: -len("-en.html")] + ".html"
            if base in tree and f"{path.parent.name}/{name}" in site_data:
                continue
        missing.append(name)
    if missing:
        print("HOME の木（章のカード・棚・その他の探索の窓）に無い独立ページ：")
        for name in missing:
            print(f"  pd/reader/{name}")
        return 1
    print(f"HOME の木は reader の独立ページを全部指している（{len(tree)} 件）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
