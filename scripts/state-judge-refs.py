#!/usr/bin/env python3
"""心の状態を判定するときの引き先を、値ごとに、正本のページからそのまま出す（2026-12-28）。
使い方：python3 -I scripts/state-judge-refs.py 恐れ   （恐れ・囚われ・耐性・圧・支え・状態・段・スケール）
       python3 -I scripts/state-judge-refs.py --check （引き先の見出しが、ページに今もあるかだけを見る）
手順は docs/tools/state-judge-prompt.md。定義はここに写さない。見出しを変えたら REFS を直す。
"""
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "pd/knowledge/research"
PA = "psyche-asis/READER-psyche-asis.md"
PAL = "psyche-asis-loop/READER-psyche-asis-loop.md"
SL = "state-loop/READER-state-loop.md"
FS = "fear-stages-personality/READER-fear-stages-personality.md"
FU = "fear-stages-personality/READER-fear-stages-use.md"
EN = "enneagram/READER-enneagram.md"
DM = "defense-mechanisms/READER-defense-mechanisms.md"
AX = "anxiety/READER-anxiety.md"
HN = "holding-names/READER-holding-names.md"
CF = "creation-framework/READER-creation-framework.md"
# 値 → (ページ, 見出しの始まり)。見出しから、同じ深さの次の見出しの手前までを出す
REFS = {
    "スケール": [(SL, "名前を付ける前に、時間の幅を決める"), (CF, "スケールと入れ子")],
    "恐れ": [(PA, "九つの型 × 九つのレベル ＝ 81 の状況"), (PA, "照らし合わせは、手がかりまでにとどめる"), (EN, "根の恐れと根の願い")],
    "囚われ": [(EN, "型の中の、健全さの九つのレベル"), (FU, "使うときの手がかり"), (DM, "防衛の種類と水準")],
    "耐性": [(PA, "耐性に重なるもの")],
    "圧": [(PA, "穴・圧・耐性"), (PA, "推測する")],
    "支え": [(DM, "心を指差す側と、包み込む側"), (AX, "関係の中の支え"), (HN, "抱えておくことを支えるもの")],
    "状態": [(SL, "状態に、名前を付ける"), (HN, "「〇〇の抱持」を定める"),
            (AX, "解離のあとの制御と、学ぶ不安")],
    "段": [(CF, "五つの語と、当てはめるときの見極め"), (PAL, "値と段を、一回ごとに一緒に見る")],
}
SKIP = re.compile(r"^(出典|原典|詳しく|忍術では|臨床では)")


def section(page, head):
    s = (BASE / page).read_text(encoding="utf-8")
    s = re.sub(r"<!--.*?-->|<svg.*?</svg>|<style.*?</style>|<script.*?</script>", "", s, flags=re.S)
    lines = s.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"(#{2,5}) +(.*)", line)
        if m and re.sub(r"<[^>]+>", "", m.group(2)).strip().startswith(head):
            depth = len(m.group(1))
            end = next((j for j in range(i + 1, len(lines))
                        if (n := re.match(r"(#{2,5}) ", lines[j])) and len(n.group(1)) <= depth), len(lines))
            t = "\n".join(lines[i:end])
            t = re.sub(r"<details.*?</details>", "", t, flags=re.S)   # 補いの畳みは出さない
            t = re.sub(r"\]\([^)]*\)", "]", t)
            t = re.sub(r"</t[dh]>", "|", t)
            t = re.sub(r"<[^>]+>", "", t)
            return "\n".join(x for x in t.splitlines() if x.strip() and not SKIP.match(x.strip()))
    return None


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--check":
        bad = [f"{k}：{p}「{h}」" for k, v in REFS.items() for p, h in v if not section(p, h)]
        print("引き先の見出しは、全部ある" if not bad else "引き先が見つからない：\n" + "\n".join(bad))
        return 1 if bad else 0
    if arg not in REFS:
        print(__doc__)
        return 2
    for p, h in REFS[arg]:
        t = section(p, h)
        if not t:
            print(f"引き先が見つからない：{p}「{h}」。--check を回して直す", file=sys.stderr)
            return 1
        print(f"\n===== {arg}：{p}\n{t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
