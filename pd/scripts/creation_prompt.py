"""創造の現状分析フレームワークで読むときに、Claude に渡す文を組む。手順と返す形の正本は knowledge/research/creation-figure/prompt.json の一か所。

五つの語の定義と判定のルールは、ここに書かず、正本（cs/knowledge/schema/five-stages.md）から組むたびに入れる（prompt.json の {{正本:…}} の印）。
リンクに入れる短い文（link）には全文が入らないので、縮めた文が、どの版の正本をもとにしたかの印を prompt.json に持つ。正本が変わると、印が合わなくなる。
アプリのページ・概念ページ・やり方のページが、ここを通して同じ文を出す。文を直すときは、JSON だけを直して、読み物を組み直す。
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "knowledge/research/creation-figure/prompt.json"
CANON = Path(__file__).resolve().parents[2] / "cs/knowledge/schema/five-stages.md"
CANON_URL = "../cs/knowledge/schema/five-stages.md"   # 公開のページから見た場所
BASED = "短い文がもとにした正本"


def canon():
    """正本の一文の定義と判定のルール。取り出し方は src/creation-canon.js と同じ。形が変わっていたら、ここで止める"""
    md = CANON.read_text(encoding="utf-8")
    defs = re.findall(r"^\| [1-5] \| (.) \| \w+ \| (.+?) \|", md, re.M)
    rules = re.findall(r"<!--JUDGE-RULES:START-->\n(.*?)\n<!--JUDGE-RULES:END-->", md, re.S)
    if [k for k, _ in defs] != list("場波縁渦束") or len(rules) != 1:
        raise SystemExit(f"ERROR: {CANON.name} から、五つの語の定義か判定のルールを取り出せない")
    return {"定義": "\n".join(f"- {k}：{v}" for k, v in defs), "判定のルール": rules[0]}


def stamp():
    """正本の中身から作る短い印。字が一つでも変われば、印も変わる"""
    c = canon()
    return hashlib.sha256(f'{c["定義"]}\n{c["判定のルール"]}'.encode("utf-8")).hexdigest()[:12]


def based():
    """短い文がもとにした版の印。今の正本と違えば知らせる（ほかのページの組み立ては止めない。試験は落ちる）"""
    b = json.loads(SOURCE.read_text(encoding="utf-8"))[BASED]
    if b != stamp():
        print(f"注意：判定のルールの正本が変わった（{b} → {stamp()}）。prompt.json の link を見直し、「{BASED}」を書き替える", file=sys.stderr)
    return b


def prompt(lang="ja"):
    """節を、題と文のテキストにつなぐ。終わりの節は【読む文章】で、そのあとに文章を足して使う"""
    parts = json.loads(SOURCE.read_text(encoding="utf-8"))[lang]
    mark = ("【{}】" if lang == "ja" else "[{}]").format
    text = "\n\n".join("\n".join(([mark(p["題"])] if p["題"] else []) + p["文"]) for p in parts) + "\n"
    for k, v in canon().items():
        text = text.replace("{{正本:" + k + "}}", v)
    return text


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
    return body.replace(FOLD, fold, 1), [SOURCE, CANON]


def expand_tool(body):
    if TOOL not in body:
        return body, []
    files = [SOURCE.parent / f"samples/{n}.json" for n, _, _ in SAMPLES]
    data = [{"label": s, "title": t, "data": json.loads(f.read_text(encoding="utf-8"))} for f, (_, s, t) in zip(files, SAMPLES)]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tool = (_pre(prompt("link"), f' id="sf-prompt" data-canon="{CANON_URL}" data-stamp="{based()}"') + "\n<p>縮める前の、日本語の全文です。</p>\n" + _pre(prompt())
            + f'\n<script type="application/json" id="sf-data">{payload}</script>')
    return body.replace(TOOL, tool, 1), [SOURCE, CANON, *files]


if __name__ == "__main__":
    print(stamp() if sys.argv[1:] == ["stamp"] else prompt(*sys.argv[1:2]), end="")
