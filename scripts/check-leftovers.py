#!/usr/bin/env python3
"""直し残しを知らせる。読み物の題・副題・章題・中身を直したのに、一緒に直すはずの所が前のままなら、一覧で出す。

  python3 scripts/check-leftovers.py                    HEAD と index を比べる（git add のあとに。public-page-review.sh が呼ぶ）
  python3 scripts/check-leftovers.py --range 元 先       二つの commit を比べる（publish-main.sh が呼ぶ）
  python3 scripts/check-leftovers.py --range 元 先 --table   一緒に変わったかの表だけ

出すものは二つ。
  1. 一緒に変わったか：題・章・中身が変わったページで、LLM 向けの所（要約・申し送り・AI の節・llms）がどれか一つも変わっていない。
  2. 前の言い方の残り：外した題・副題・章題が、そのページかほかのページ・正本・案内にそのまま残っている。
知らせるだけで、止めない。わざと残すもの（引用・転送の表・発言）もあるので、開いて見て決める。
終了コード：0 知らせ無し・3 知らせあり・2 使い方か git の誤り。
経緯：型 K の K2 の再発（docs/rules-rework/PLAN.md「次に直す型の案」・2026-12-24）。
"""
import html
import re
import subprocess
import sys

PAGES = ["pd/reader/*.html", "pd/ai-collab/*.html", "pd/joushiki/*.html", "pd/index.html"]
# 前の言い方を探す所：サイトに出るものと、その正本・ひな形。調べの記録と、週に作り直す wiki は見ない
WHERE = ["pd/index.html", "pd/reader", "pd/ai-collab", "pd/joushiki", "pd/translations", "pd/content", "pd/src/content",
         "pd/llms.txt", "pd/llms-full.txt", "pd/knowledge/research/**/READER-*.md", "pd/knowledge/research/**/*.html",
         "pd/knowledge/research/**/*.json", "cs/index.html", "as/index.html", "ks/index.html", "cs/src", "as/src",
         "ks/src", "README.md", "docs/site-intros.md",
         ":(exclude)pd/src/content/search-body", ":(exclude)pd/src/content/search-index.json"]
MIN_LEN = 8      # これより短い章題（まとめ・出典 など）は、ほかのページにもあるので探さない
BODY = 0.3       # 本文の段のうち、これを超えて新しければ、中身が大きく変わったと見る
HEADS = 3        # 章題がこの数から外れていれば、組み直しと見る
SHOW = 8         # 一つの言い方について名前を出すファイルの数
TERMS = 12       # 一度に出す言い方の数


def git(*args, ok=(0,)):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True, text=True)
    if r.returncode not in ok:
        sys.stderr.write(r.stderr)
        sys.exit(2)
    return r.stdout


def show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def text(s):
    s = re.sub(r'<span class="reader-version".*?</span>', "", s, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def block(t, pat):
    return "\n".join(m.group(0) for m in re.finditer(pat, t, re.S))


def head(t):
    t = t.split("</head>", 1)[0]  # 図（SVG）の中の <title> を拾わない
    return re.findall(r'<title>.*?</title>|<meta (?:name="description"|property="og:(?:title|description)")[^>]*>', t, re.S)


SUM = r'id="llm-summary".*?</div>|LLM READER ORIENTATION.*?-->'
HO = r'<details id="llm-handover".*?</details>'
AI = r'<details[^>]*>\s*<summary[^>]*>(?:(?!</summary>).)*(?:AI がこのページを使うとき|When an AI uses this page).*?</details>'


def names(t):
    """題・副題・章題。{種類: [言い方]}"""
    top = t.split("</head>", 1)[0]
    title = re.search(r"<title>(.*?)</title>", top, re.S)
    full = text(title.group(1)).split(" | ")[0] if title else ""
    return {
        "題": [x for x in (full, *(text(m) for m in re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S))) if x],
        "副題": [text(m) for m in re.findall(r'<p class="reader-subtitle"[^>]*>(.*?)</p>', t, re.S)],
        "章題": [text(m) for m in re.findall(r'<h2 class="sec-h2"[^>]*>(.*?)</h2>', t, re.S)],
    }


def paragraphs(t):
    t = re.sub(r"<(script|style|svg)\b.*?</\1>", "", t.split("</head>", 1)[-1], flags=re.S)
    for pat in (SUM, HO, AI):
        t = re.sub(pat, "", t, flags=re.S)
    return [x for x in map(text, re.findall(r"<(?:p|li|td)\b[^>]*>(.*?)</(?:p|li|td)>", t, re.S)) if len(x) >= 15]


def llms_block(t, name):
    # ページの項（### か #### の見出しから次の見出しまで）と、問いの節の行（- **…）のうち、そのページを指すもの
    items = [x for x in re.split(r"\n(?=#)", t) if re.match(r"#{3,4} ", x) and "/" + name in x]
    return items + [l for l in t.split("\n") if l.startswith("- **") and "/" + name in l]


def main():
    a = sys.argv[1:]
    table = "--table" in a
    a = [x for x in a if x != "--table"]
    if not a:
        base, new, diff = "HEAD", "", ["--cached", "HEAD"]
    elif len(a) == 3 and a[0] == "--range":
        base, new, diff = a[1], a[2], [a[1], a[2]]
    else:
        print(__doc__, file=sys.stderr)
        return 2

    files = git("diff", "--name-only", "--no-renames", "--diff-filter=AMD", *diff, "--", *PAGES).split("\n")[:-1]
    llms = [show(r, "pd/llms.txt") + show(r, "pd/llms-full.txt") for r in (base, new)]
    rows, gone = [], {}
    for f in files:
        o, n = show(base, f), show(new, f)
        oh, nh = names(o), names(n)
        kept = {x for v in nh.values() for x in v}
        for kind, olds in oh.items():
            for x in olds:
                # 新しい題や章題が前の言い方を含むときは、どれが前のものか分けられないので探さない
                if len(x) >= MIN_LEN and not any(x in k for k in kept):
                    gone.setdefault(x, (kind, f))
        if not n:
            continue
        mk = lambda c: "○" if c else "—"
        h = head(o) != head(n)
        parts = {"要約": block(o, SUM) != block(n, SUM), "申し送り": block(o, HO) != block(n, HO),
                 "AI の節": block(o, AI) != block(n, AI),
                 "llms": llms_block(llms[0], f.split("/")[-1]) != llms_block(llms[1], f.split("/")[-1])}
        before, now = set(paragraphs(o)), paragraphs(n)
        rate = sum(x not in before for x in now) / len(now) if now else 0
        why = []
        if h and not (parts["要約"] or parts["llms"]):
            why.append("題・説明文が変わるのに、要約も llms も前のまま")
        if (len(set(oh["章題"]) - set(nh["章題"])) >= HEADS or rate > BODY) and not any(parts.values()):
            why.append("章題か中身が大きく変わるのに、LLM 向けがどれも前のまま")
        line = f"  {f}  題と説明文 {mk(h)}・中身 {round(rate * 100)}%・" + "・".join(f"{k} {mk(v)}" for k, v in parts.items())
        rows.append((line, why))

    flag = any(w for _, w in rows)
    if table or flag:
        print("## 一緒に変わったか（○ 変わる・— 前のまま。中身は、本文の段のうち新しいものの割合）")
        for line, why in rows:
            if table or why:
                print(line + "".join(f"\n    ← {w}" for w in why))
        if not rows:
            print("  （読み物の変わる差は無し）")
    if table:
        return 3 if flag else 0

    out = []
    for x, (kind, f) in gone.items():
        g = ["grep", "-l", "-F", "-e", x]
        g += [new, "--"] if new else ["--cached", "--"]
        hits = [l[len(new) + 1:] if new else l for l in git(*g, *(w if w.startswith(":") else ":(glob)" + w if "*" in w else w for w in WHERE), ok=(0, 1)).split("\n")[:-1]]
        if hits:
            more = f" ほか {len(hits) - SHOW}" if len(hits) > SHOW else ""
            out.append(f"  {kind}「{x}」（{f} から外れた）\n    残る所 {len(hits)}：" + "、".join(hits[:SHOW]) + more)
    if out:
        print("## 前の言い方の残り（引用・発言のように、わざと残すものは、そのままでよい）")
        print("\n".join(out[:TERMS]))
        if len(out) > TERMS:
            print(f"  ほか {len(out) - TERMS} 件は省いた（ページを分けた・まとめたときに多い）")
    return 3 if flag or out else 0


if __name__ == "__main__":
    sys.exit(main())
