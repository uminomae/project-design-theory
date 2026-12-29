# -*- coding: utf-8 -*-
"""「ざっくりいうと」のメタ情報の一文を書くための手がかりを、ページのメタデータ（head の meta の印）から出す。

出すのは種類の名でなく、そのページが何をしているかの言い方の手がかり。一文は、題材とページの中身に合わせて、
地の文で書く（「テストのページ」「アダプタのページ」のような名を書かない。名だけでは読者が誤解するため・2026-12-19）。

docs/rules/gist.md §5 の表を、ここで機械にする（2026-12-19）。
- 主な種類：ナレッジタイプ（pd-knowledge-type）と DITA の型（pd-dita-type）から、読者の言葉の名を一つ決める。
- 含むもの：DITA の注記（pd-dita-note）の「内側の topic：」に挙がる型と、DITA の型がナレッジタイプと別の種類を指すときの、その種類。
  種類が一つに決まらないページ（概念の説明に、やり方や記録やテストを含むなど）を、日本語で「〜も含みます」と書けるようにする。
表の小さなもの（reference・pdGuideMap のリンク集）は、ページの種類を変えないので含むものに数えない。

  python3 -I pd/scripts/gist_meta.py            # ページごとに、主な働きと、ほかに含む働きの手がかり
  python3 -I pd/scripts/gist_meta.py anshin     # 一枚だけ
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reader")

# ナレッジタイプごとの、何をしているページかの手がかり。std-lib と、DITA が用語・概念の own-lib・ext-lib は語の定義
KIND = {
    "std-lib": "〇〇という概念を解説しています",
    "own-lib": "問いを立てて、このサイトの見方で答えています",
    "ext-lib": "（誰の、何の）論を紹介しています",
    "adapter": "〇〇と△△の二つをつなぎ、読み替えています（二つの名を必ず入れる）",
    "test": "〇〇を使う前と使うときに、確かめることを並べています",
    "proc": "誰が・何を・どのようにするかのやり方を書いています",
    "map": "〜を並べて、どこから読むかを案内しています",
    "log": "〜の出来事を、順にたどって記録しています（当ててみた結果のページは「〇〇（物差し）を△△に当てて、確かめた結果を示しています」）",
}
DEFINE = "〇〇という概念を解説しています"
CONCEPT_DITA = {"pdTerm", "concept"}

# 含むものに数える DITA の型と、その名
INNER = {
    "concept": "語の意味を説明する",
    "pdTerm": "語の意味を説明する",
    "pdInquiry": "問いを立てて答える",
    "pdPractice": "どうするかのやり方を書く",
    "task": "どうするかのやり方を書く",
    "pdRecord": "出来事を順に記録する",
    "glossgroup": "このページの言葉を一つずつ定義する",
    "pdCatalog": "〜を一覧に並べる",
    "pdTranslation": "原典を訳す",
    "pdSurvey": "物差しを当てて調べた結果を示す",
    "pdSiteGuide": "このサイトを案内する",
    "pdFrameworkMap": "外の枠組みの項目に、このサイトのページを当てる",
    "pdQuickReference": "図と表で、すぐ引けるようにする",
}


def meta(text, name):
    m = re.search(r'<meta name="' + name + r'" content="([^"]*)"', text)
    return m.group(1) if m else ""


def kind_of(text):
    """(主な種類の名, 含むものの名の並び)。種類の外のページは (None, [])。"""
    kt, dt, note = meta(text, "pd-knowledge-type"), meta(text, "pd-dita-type"), meta(text, "pd-dita-note")
    if dt == "pdTranslation":
        return "（誰の、いつの、何という論か）を、段ごとに日本語に訳しています", []
    if kt in ("ext-lib", "own-lib") and dt in CONCEPT_DITA:
        main = DEFINE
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
        if n and n not in also and not (n == "語の意味を説明する" and main == DEFINE) and n != main and not (t == "pdSurvey" and main == KIND["test"]) and not (t in ("pdPractice", "task") and main == KIND["proc"]) and not (t == "pdInquiry" and main == KIND["own-lib"]):
            also.append(n)
    return main, also


def phrase(text):
    main, also = kind_of(text)
    if main is None:
        return ""
    return "このページは、" + main + (f" ／ ほかに：{'・'.join(also)}" if also else "")


def main():
    names = sys.argv[1:]
    tr = os.path.join(ROOT, "..", "translations")  # 原典の訳の置き場
    ac = os.path.join(ROOT, "..", "ai-collab")  # AI協働のノートの置き場（束⑤）
    pick = lambda n: next((p for p in (os.path.join(d, n + ".html") for d in (ROOT, tr, ac)) if os.path.exists(p)), os.path.join(ROOT, n + ".html"))
    files = [pick(n) for n in names] if names else sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(tr, "*.html")) + glob.glob(os.path.join(ac, "*.html")))
    for f in files:
        if os.path.basename(f).endswith("-en.html"):
            continue
        p = phrase(open(f, encoding="utf-8").read())
        if p:
            print(f"{os.path.basename(f)[:-5]}: {p}")


if __name__ == "__main__":
    main()
