"""創造の現状分析フレームワークで読むときに、Claude に渡す文を組む。正本は knowledge/research/creation-figure/prompt.json の一か所。

アプリのページ・概念ページ・やり方のページが、ここを通して同じ文を出す。文を直すときは、JSON だけを直して、読み物を組み直す。
"""
import html
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "knowledge/research/creation-figure/prompt.json"


def prompt(lang="ja"):
    """節を、題と文のテキストにつなぐ。終わりの節は【読む文章】で、そのあとに文章を足して使う"""
    parts = json.loads(SOURCE.read_text(encoding="utf-8"))[lang]
    mark = ("【{}】" if lang == "ja" else "[{}]").format
    return "\n\n".join("\n".join(([mark(p["題"])] if p["題"] else []) + p["文"]) for p in parts) + "\n"


FOLD = "<!--CREATION-PROMPT-->"     # 概念ページ・やり方のページの、LLM 向けの章に置く畳み
TOOL = "<!--CREATION-FIGURE-->"     # アプリの説明の窓。頼む文の全文と、見本の値
# 「心の状態遷移を描く」と同じ四つの物語を、同じ順で置く。同じ話を、心と生まれ方の二つで見比べられるように
SAMPLES = [("melos", "走れメロス", "結末に触れます"),
           ("ryouriten", "注文の多い料理店", "結末に触れます"),
           ("frieren", "葬送のフリーレン第１〜２話", "内容に触れます"),
           ("mitsui", "スラダンの三井", "『SLAM DUNK』の三井寿。内容に触れます")]


def _pre(text, attr=""):
    # 空の行は、Markdown に段落と読まれないよう、文字参照の改行にする
    return f'<pre class="sf-prompt ask-page__preview"{attr}>' + html.escape(text.strip()).replace("\n", "&#10;") + "</pre>"


def expand_fold(body):
    """LLM 向けの章の印を、全文の畳みに替える。使ったファイルも返す"""
    if FOLD not in body:
        return body, []
    fold = f'<details class="creation-prompt" data-audience="llm"><summary>文章を五つの語で読むときに、AI に渡す文の全文</summary>{_pre(prompt())}</details>'
    return body.replace(FOLD, fold, 1), [SOURCE]


def expand_tool(body):
    if TOOL not in body:
        return body, []
    files = [SOURCE.parent / f"samples/{n}.json" for n, _, _ in SAMPLES]
    data = [{"label": s, "title": t, "data": json.loads(f.read_text(encoding="utf-8"))} for f, (_, s, t) in zip(files, SAMPLES)]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tool = (_pre(prompt("link"), ' id="sf-prompt"') + "\n<p>縮める前の、日本語の全文です。</p>\n" + _pre(prompt())
            + f'\n<script type="application/json" id="sf-data">{payload}</script>')
    return body.replace(TOOL, tool, 1), [SOURCE, *files]


if __name__ == "__main__":
    import sys
    print(prompt(*sys.argv[1:2]), end="")
