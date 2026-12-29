"""プロジェクト手法の適用条件（#245）の一件ずつの枠を、正本の JSON から組む。

- 正本：knowledge/research/method-conditions/method-conditions.json（ここだけを直す）
- 印：読み物の正本 MD の <!--METHOD-CONDITIONS--> を、全件の枠（HTML）に置き換える。
- 枠は <article id="md-<id>">。ほかのページは method-conditions.html#md-<id> を data-peek-remote の小窓で呼ぶ。
  小窓は組んだ HTML を読みにいくので、枠は JS でなく、ここで静的に組む。
- 括り（group）と種類（kind）は、このページが置いた括りで、論文の分け方ではない。枠の中でもそう読める形で出す。
- 項目に k があれば、その行に id="md-<id>-<k>" を付ける（terms は md-<id>-terms）。ほかのページは一行だけを小窓で呼べる。
- 英語版（*-en.html）は、印の名の後ろに -EN を付け、method-conditions-en.json から組む。
- 印 <!--METHOD-INDEX--> は、手法の名で一件へ飛ぶ一覧（括りの順）に置き換える。
- 印 <!--METHOD-LINES:cpm,royce,…--> は、ほかの読み物（method-stages）に、括りごとの「名前（小窓のリンク）：一行の要約（gist）」の
  並びを差し込む。一行は JSON の gist だけから引き、読み物の側に手法の事実を書かない（stance 2-4・2026-12-06）。
"""
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/method-conditions/method-conditions.json"
DATA_EN = DATA.with_name("method-conditions-en.json")  # 英語版のデータ（日本語の正本の訳）
MARK = "<!--METHOD-CONDITIONS{}-->"
INDEX = "<!--METHOD-INDEX{}-->"  # 手法の名で飛ぶ一覧
LINES = r"<!--METHOD-LINES{}:([a-z0-9,]+)-->"

# 枠に付ける決まった字。ja は日本語版、en は英語版（印の名の後ろに -EN）。{src} は original か paper
WORDS = {
    "ja": {
        "title": '{name}（{who}、{year} 年）',
        "page": '（{p}）',
        "ref": '{link}「{title}」<i>{venue}</i>（<a href="{copy}">{copy_label}</a>の本文で確認{note}）',
        "original": '原典',
        "paper": '論文',
        "origin": '原典：{who}、{year} 年（{link}）。{note}',
        "see": '語の由来と歴史は、<a href="{href}">{label}</a>で見ています。',
        "terms": '{src}の呼び名と分け方',
        "conditions": '{src}が書く、合う場と条件',
        "benefits": '{src}が書く利点',
        "limits": '{src}が書く限界',
        "uses": '{src}が書く、使われた事例と広がり',
        "later": 'その後の論文',
        "empty": '🚧 工事中',
        "group": 'このページの括り：{group}・{kind}',
        "src": '出典',
        "src_lead": '出典：',
        "src_sep": '／',
        "index": '手法の名で飛ぶ',
        "line": '- **<a href="{page}#md-{id}" data-peek-remote>{name}</a>**：{gist}',
    },
    "en": {
        "title": '{name} ({who}, {year})',
        "page": ' ({p})',
        "ref": '{link} “{title}” <i>{venue}</i> (checked in the text of the <a href="{copy}">{copy_label}</a>)',
        "original": 'the original source',
        "paper": 'the papers',
        "origin": 'Original source: {who}, {year} ({link}). {note}',
        "see": 'The origin and history of the term are looked at in <a href="{href}">{label}</a>{in_japanese}.',
        "terms": 'Names and divisions used by {src}',
        "conditions": 'Suitable settings and conditions, as written by {src}',
        "benefits": 'Benefits, as written by {src}',
        "limits": 'Limitations, as written by {src}',
        "uses": 'Cases of use and spread, as written by {src}',
        "later": 'Later papers',
        "empty": '🚧 Under construction',
        "group": 'Grouping on this page: {group} · {kind}',
        "src": 'Sources',
        "src_lead": 'Sources: ',
        "src_sep": ' / ',
        "index": 'Jump by the name of a method',
        "line": '- **<a href="{page}#md-{id}" data-peek-remote>{name}</a>**: {gist}',
    },
}
W = WORDS["ja"]  # expand() が、印の言葉に合わせて替える


def _e(s):
    return html.escape(s, quote=True)


def _idattr(m, x):
    """k の付いた項目は、小窓で一行だけ呼べるように id と題を付ける"""
    if not x.get("k"):
        return ""
    return f' id="md-{m["id"]}-{x["k"]}" data-peek-title="{_e(_title(m))}"'


def _title(m):
    """一行だけの小窓の題：手法の名と、原典の書き手と年（原典の無い件は、行の頁の括弧に書き手がある）"""
    o = m["origin"]
    return W["title"].format(name=m["name"], who=o["who"], year=m["year"]) if o.get("ref") else m["name"]


def _pt(m, x):
    p = x.get("p", "")
    return f'<li{_idattr(m, x)}>{_e(x["t"])}' + (f'<span class="mc-page">{W["page"].format(p=_e(p))}</span>' if p else "") + "</li>"


def _list(m, title, items):
    if not items:
        return ""
    return f'<p class="mc-h">{title}</p>\n<ul class="mc-list">\n' + "\n".join(_pt(m, x) for x in items) + "\n</ul>"


def _ref_link(r):
    url = f'https://doi.org/{r["doi"]}' if r.get("doi") else r["copy"]
    return f'<a href="{_e(url)}">{_e(r["cite"])}</a>'


def _ref_full(r):
    # copy_label は「置き場。頁の断り」の形。断りは「の本文で確認」のあとに分けて置く
    label, _, note = r["copy_label"].partition("。")
    return W["ref"].format(link=_ref_link(r), title=_e(r["title"]), venue=_e(r["venue"]),
                           copy=_e(r["copy"]), copy_label=_e(label), note=_e(f"。{note}" if note else ""))


def entry(m, data):
    refs = data["refs"]
    o = m["origin"]
    has_origin = bool(o.get("ref"))
    grp = data["page_groups"][m["group"]]
    kind = data["kinds"][m["kind"]]
    used = []
    if has_origin:
        used.append(o["ref"])
    for s in m["studies"]:
        if s["ref"] not in used:
            used.append(s["ref"])
    src = W["original" if has_origin else "paper"]
    out = [
        f'<article class="mc-entry" id="md-{m["id"]}" data-peek-title="{_e(m["name"])}"'
        f' data-year="{m["year"]}" data-group="{m["group"]}" data-kind="{m["kind"]}">',
        f'<h3 class="mc-name">{_e(m["name"])}' + (f' <span class="mc-en">{_e(m["en"])}</span>' if m.get("en") else "") + '</h3>',
        f'<p class="mc-gist">{_e(m["gist"])}</p>',
    ]
    if has_origin:
        r = refs[o["ref"]]
        year = r["cite"].rsplit("(", 1)[-1].rstrip(")")
        out.append('<p class="mc-origin">' + W["origin"].format(who=_e(o["who"]), year=_e(year), link=_ref_link(r), note=_e(o.get("note", ""))) + "</p>")
    else:
        out.append(f'<p class="mc-origin">{_e(o["note"])}</p>')
    # 語の由来と歴史を書いた概念ページがあれば、注の後に一行で呼ぶ（see: {"href", "label"}・2026-12-18）
    if m.get("see"):
        out.append('<p class="mc-origin">' + W["see"].format(
            href=_e(m["see"]["href"]), label=_e(m["see"]["label"]), in_japanese=" (in Japanese)" if m["see"].get("ja") else "") + "</p>")
    if m.get("terms"):
        out.append(f'<p class="mc-h">{W["terms"].format(src=src)}</p>\n<p class="mc-terms" id="md-{m["id"]}-terms"'
                   f' data-peek-title="{_e(_title(m))}">{_e(m["terms"])}</p>')
    out.append(_list(m, W["conditions"].format(src=src), m["conditions"]))
    out.append(_list(m, W["benefits"].format(src=src), m["benefits"]))
    out.append(_list(m, W["limits"].format(src=src), m["limits"]))
    # 使われた事例・普及の記録・使っている割合は、条件と分けて置く（2026-12-06・外のレビュー）
    out.append(_list(m, W["uses"].format(src=src), m.get("uses", [])))
    studies = [s for s in m["studies"] if not (has_origin and s["ref"] == o["ref"])]
    out.append(f'<p class="mc-h">{W["later"]}</p>')
    if studies:
        out.append('<ul class="mc-list mc-studies">')
        for s in studies:
            pts = "".join((f'<br><span{_idattr(m, x)}>' if x.get("k") else "<br>") + _e(x["t"])
                          + (f'<span class="mc-page">{W["page"].format(p=_e(x["p"]))}</span>' if x.get("p") else "")
                          + ("</span>" if x.get("k") else "")
                          for x in s["points"])
            out.append(f'<li><span class="mc-role">{_e(s["role"])}</span>{_ref_link(refs[s["ref"]])}{pts}</li>')
        out.append("</ul>")
    else:
        out.append(f'<p class="mc-empty">{W["empty"]}</p>')
    out.append('<p class="mc-group">' + W["group"].format(group=_e(grp), kind=_e(kind)) + "</p>")
    out.append(f'<details class="mc-src"><summary>{W["src"]}</summary>\n<p>{W["src_lead"]}'
               + W["src_sep"].join(_ref_full(refs[k]) for k in used) + "</p>\n</details>")
    out.append("</article>")
    return "\n".join(x for x in out if x)


def page_md(data):
    return '<div class="mc-list-wrap" id="mc-entries">\n' + "\n\n".join(entry(m, data) for m in data["methods"]) + "\n</div>"


def index_md(data):
    """手法の名で一件へ直に飛ぶ一覧。JS が無くても飛べる。括りの順に並べる"""
    out = [f'<nav class="mc-index" id="mc-index" aria-label="{W["index"]}">', f'<p class="mc-tools__label">{W["index"]}</p>', "<ul>"]
    for g, label in data["page_groups"].items():
        ms = [m for m in data["methods"] if m["group"] == g]
        if not ms:
            continue
        out.append(f'<li class="mc-index__group"><span class="mc-index__label">{_e(label)}</span><span class="mc-index__links">'
                   + "".join(f'<a href="#md-{m["id"]}">{_e(m["name"])}</a>' for m in ms) + "</span></li>")
    out += ["</ul>", "</nav>"]
    return "\n".join(out)


def lines_md(data, ids, page="method-conditions.html"):
    """ほかの読み物に差し込む、括りごとの「名前（小窓）：一行」の並び（MD）。括りの順は page_groups の順"""
    by = {m["id"]: m for m in data["methods"]}
    missing = [i for i in ids if i not in by]
    if missing:
        raise SystemExit(f"METHOD-LINES：JSON に無い id {missing}")
    out = []
    for g, label in data["page_groups"].items():
        ms = [by[i] for i in ids if by[i]["group"] == g]
        if not ms:
            continue
        out.append(f"### {label}\n")
        out += [W["line"].format(page=page, id=m["id"], name=_e(m["name"]), gist=_e(m["gist"])) for m in ms]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。"""
    global W
    files = []
    for lang, suf, path in (("ja", "", DATA), ("en", "-EN", DATA_EN)):
        mark, index, lines = (x.format(suf) for x in (MARK, INDEX, LINES))
        if mark not in md and index not in md and not re.search(lines, md):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if lang == "en" and data["_ja_sha256"] != hashlib.sha256(DATA.read_bytes()).hexdigest():
            print(f"知らせ：{DATA.name} が {path.name} を訳した時から変わっている。英語を直し、_ja_sha256 を合わせる")
        W = WORDS[lang]
        page = "method-conditions-en.html" if lang == "en" else "method-conditions.html"
        md = re.sub(lines, lambda mo: lines_md(data, mo.group(1).split(","), page), md)
        md = md.replace(index, index_md(data)).replace(mark, page_md(data))
        files.append(path)
    W = WORDS["ja"]
    return md, files
