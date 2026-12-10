#!/usr/bin/env python3
"""新しく足す pjdhiro の言葉のカードと「pjdhiro は〜と見ています」に、出どころの印があるかを見る。

    python3 -I scripts/check-voice-source.py          # commit に入れる（staged の）差分を見る。pre-commit から呼ぶ
    python3 -I scripts/check-voice-source.py --all    # 今の作業ツリーで、印の付いた数と、印の書き方の誤りを数える

見るもの（md だけ。根の docs/ と pd/docs/ は規約・記録なので見ない）：
  - カード：`<strong>pjdhiro の…：</strong>`・`**pjdhiro の…：**` を含む行
  - 本文の帰属：「pjdhiro は…見ています／考えています／感じています／捉えています」の文（。で切った一文）

出どころの印（docs/rules/corrections.md の型 H・docs/rules/decisions.md の「出すと決めた本人の言葉」）：
  <!--出どころ:付箋 i20261210123456abc-->      付箋帳の一件の id
  <!--出どころ:発言 2026-12-10-->               pjdhiro の発言の日付（原文は手元の dialogues/ にだけ置く）
  <!--出どころ:decisions 2026-12-10-->          decisions.md の「出すと決めた本人の言葉」の行の、決めた日
印はカードや文と同じ行（段落）に置く。公開の HTML には出さない（pd/scripts/build-reader-lp.py が消す）。
Claude の要約・作業者への指示文・wiki は出どころにしない（印の種類にも無い）。

止めるのは新しく足したものだけ。前からある 600 ほどのカードは対象外（pjdhiro 2026-12-10）。
新しいかどうかは、HEAD の md 全体にある同じ文（印を除いて比べる）の有る無しで見る。直した（文が変わった）ものも
いったん新しいものに見えるので、HEAD から消えた同じ種類の数だけは見逃す（直しと移しは止めない）。
"""
import re
import subprocess
import sys
from collections import Counter

CARD = re.compile(r"<strong>pjdhiro の[^<]{0,20}：</strong>|\*\*pjdhiro の[^*]{0,20}：\*\*")
VOICE = re.compile(r"pjdhiro は[^。]{0,120}?(見て|考えて|感じて|捉えて)います")
MARK_ANY = re.compile(r"<!--\s*出どころ.*?-->")
MARK_OK = re.compile(
    r"<!--出どころ:(付箋 i\d{14}[a-z0-9]{3}|発言 \d{4}-\d{2}-\d{2}|decisions \d{4}-\d{2}-\d{2})-->"
)
EXCLUDE = ("docs/", "pd/docs/")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=False).stdout


def in_scope(path):
    return path.endswith(".md") and not path.startswith(EXCLUDE) and "/transform/" not in path


def norm(s):
    return re.sub(r"\s+", " ", MARK_ANY.sub("", s)).strip()


def units(text):
    """(種類, 比べる文, 印があるか, 行の頭) を返す。"""
    out = []
    for line in text.split("\n"):
        marked = bool(MARK_OK.search(line))
        if CARD.search(line):
            out.append(("カード", norm(line), marked, line))
            continue
        for sent in line.split("。"):
            if VOICE.search(sent):
                out.append(("本文の帰属", norm(sent), marked, line))
    return out


def bad_marks(text):
    return [m.group(0) for m in MARK_ANY.finditer(text) if not MARK_OK.fullmatch(m.group(0))]


def staged():
    files = git("diff", "--cached", "--name-only", "--diff-filter=ACMR").split()
    files = [f for f in files if in_scope(f)]
    if not files:
        return 0
    # HEAD にある同じ文（どの md にあっても）を、前からあるものと見る
    head_files = [l.split(":", 1)[1] for l in git("grep", "-l", "-e", "pjdhiro", "HEAD", "--", "*.md").split("\n") if l]
    head_files = [f for f in head_files if in_scope(f)]
    before = Counter()
    for f in head_files:
        for kind, key, _, _ in units(git("show", f"HEAD:{f}")):
            before[(kind, key)] += 1
    after_all = Counter()
    fresh = []
    mark_errors = []
    staged_set = set(files)
    for f in head_files:
        if f in staged_set:
            continue
        for kind, key, _, _ in units(git("show", f"HEAD:{f}")):
            after_all[(kind, key)] += 1
    for f in files:
        text = git("show", f":{f}")
        mark_errors += [(f, m) for m in bad_marks(text)]
        for kind, key, marked, line in units(text):
            after_all[(kind, key)] += 1
            if not marked:
                fresh.append((f, kind, key, line))
    # 前からある文の数を超えた分だけを新しいものと見る
    left = Counter(before)
    new_unmarked = []
    for f, kind, key, line in fresh:
        if left[(kind, key)] > 0:
            left[(kind, key)] -= 1
        else:
            new_unmarked.append((f, kind, line))
    # HEAD から消えた（直した・移した）数は見逃す
    gone = Counter()
    for (kind, key), n in before.items():
        d = n - after_all[(kind, key)]
        if d > 0:
            gone[kind] += d
    added = Counter(kind for _, kind, _ in new_unmarked)
    over = {k: added[k] - gone[k] for k in added if added[k] > gone[k]}
    ng = 0
    for f, m in mark_errors:
        print(f"{f}: 出どころの印の書き方が違う：{m}", file=sys.stderr)
        ng = 1
    if over:
        print("pre-commit: 新しく足した pjdhiro の言葉に、出どころの印が無い（型 H・2026-12-10）", file=sys.stderr)
        print("  候補（直したものも並ぶ。新しく足したものに印を付ける）：", file=sys.stderr)
        for f, kind, line in new_unmarked:
            print(f"    {f}：{kind}：{line.strip()[:80]}…", file=sys.stderr)
        for k, n in over.items():
            print(f"  {k}：印の無い新しいものが {n} 件", file=sys.stderr)
        print("  本人の入力と照らしてから、同じ行に印を付ける："
              "<!--出どころ:付箋 iYYYYMMDDhhmmssxxx--> か <!--出どころ:発言 YYYY-MM-DD--> か "
              "<!--出どころ:decisions YYYY-MM-DD-->。", file=sys.stderr)
        print("  Claude の要約・作業者への指示文・wiki は出どころにしない。本人の言葉でなければ、カードにせず地の文に"
              "（Claude の見立てと分かる形で）書く。", file=sys.stderr)
        ng = 1
    return ng


def all_files():
    files = [f for f in git("ls-files").split("\n") if in_scope(f)]
    total = marked = 0
    ng = 0
    for f in files:
        try:
            text = open(f, encoding="utf-8").read()
        except OSError:
            continue
        for m in bad_marks(text):
            print(f"{f}: 出どころの印の書き方が違う：{m}")
            ng = 1
        for _, _, mk, _ in units(text):
            total += 1
            marked += mk
    print(f"pjdhiro の言葉（カードと本文の帰属）{total} 件のうち、出どころの印のあるもの {marked} 件")
    return ng


if __name__ == "__main__":
    sys.exit(all_files() if "--all" in sys.argv else staged())
