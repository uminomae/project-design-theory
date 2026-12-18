# -*- coding: utf-8 -*-
"""「ざっくりいうと」のメタ情報の一文に入れる、ページの種類の名を、ページのプロパティ（head の meta の印）から決める。

docs/rules/gist.md §5 の表を、ここで機械にする（2026-12-19）。
- 主な種類：ナレッジタイプ（pd-knowledge-type）と DITA の型（pd-dita-type）から、読者の言葉の名を一つ決める。
- 含むもの：DITA の注記（pd-dita-note）の「内側の topic：」に挙がる型と、DITA の型がナレッジタイプと別の種類を指すときの、その種類。
  種類が一つに決まらないページ（概念の説明に、やり方や記録やテストを含むなど）を、日本語で「〜も含みます」と書けるようにする。
表の小さなもの（reference・pdGuideMap のリンク集）は、ページの種類を変えないので含むものに数えない。

  python3 -I pd/scripts/gist_meta.py            # ページごとに、主な種類と含むもの
  python3 -I pd/scripts/gist_meta.py anshin     # 一枚だけ
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reader")

# ナレッジタイプの読者向けの名。std-lib と、DITA が用語・概念の own-lib・ext-lib は「概念ページ」
KIND = {
    "std-lib": "概念ページ",
    "own-lib": "読み物",
    "ext-lib": "外の論を紹介するページ",
    "adapter": "アダプタのページ",
    "test": "テストのページ",
    "proc": "やり方のページ",
    "map": "目次",
    "log": "記録",
}
CONCEPT_DITA = {"pdTerm", "concept"}

# 含むものに数える DITA の型と、その名
INNER = {
    "concept": "概念の説明",
    "pdTerm": "概念の説明",
    "pdInquiry": "問いを立てて答える読み物",
    "pdPractice": "やり方",
    "task": "やり方",
    "pdRecord": "記録",
    "glossgroup": "用語の説明",
    "pdCatalog": "一覧",
    "pdTranslation": "原典の訳",
    "pdSurvey": "調べて当てたテストの結果",
    "pdSiteGuide": "サイトの案内",
    "pdFrameworkMap": "枠組みとの対応",
}


def meta(text, name):
    m = re.search(r'<meta name="' + name + r'" content="([^"]*)"', text)
    return m.group(1) if m else ""


def kind_of(text):
    """(主な種類の名, 含むものの名の並び)。種類の外のページは (None, [])。"""
    kt, dt, note = meta(text, "pd-knowledge-type"), meta(text, "pd-dita-type"), meta(text, "pd-dita-note")
    if kt in ("ext-lib", "own-lib") and dt in CONCEPT_DITA:
        main = "概念ページ"
    else:
        main = KIND.get(kt)
    if main is None:
        return None, []
    also = []
    m = re.search(r"内側の topic：(.*)", note)
    tokens = re.findall(r"pd[A-Z][A-Za-z]*|glossgroup|concept|task", m.group(1)) if m else []
    if dt and dt not in CONCEPT_DITA:
        tokens.insert(0, dt)
    for t in tokens:
        n = INNER.get(t)
        if n and n not in also and not (n == "概念の説明" and main == "概念ページ") and n not in main and not (n.startswith("調べて当てたテスト") and main == "テストのページ"):
            also.append(n)
    return main, also


def phrase(text):
    main, also = kind_of(text)
    if main is None:
        return ""
    return main + (f"（{'・'.join(also)}も含みます）" if also else "")


def main():
    names = sys.argv[1:]
    files = [os.path.join(ROOT, n + ".html") for n in names] if names else sorted(glob.glob(os.path.join(ROOT, "*.html")))
    for f in files:
        if os.path.basename(f).endswith("-en.html"):
            continue
        p = phrase(open(f, encoding="utf-8").read())
        if p:
            print(f"{os.path.basename(f)[:-5]}: {p}")


if __name__ == "__main__":
    main()
