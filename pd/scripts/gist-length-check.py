# -*- coding: utf-8 -*-
"""読み物の「ざっくりいうと」が、一段落 140 字まで・五段落までに収まっているかを数える。

止めずに知らせるだけ（writing.md §5-16・pjdhiro 2026-11-27「１４０文字で５パラグラフまで」「３パラグラフまでにしたい。例外的に５まで許容」）。
超えたページ（140 字・五段落）を数え、一覧では、五段落（高校生向けのリンクの段）のページも別に挙げる。
字数は、タグを外し、空白を除いた文字の数。引用の枠（blockquote）も一つの段落に数える。

  python3 -I pd/scripts/gist-length-check.py          # 超えているページの一覧
  python3 -I pd/scripts/gist-length-check.py --count  # 超えているページの数だけ（札と工事中の数も添える）

あわせて、docs/rules/gist.md の決まりのうち、文字で拾える二つも知らせる（2026-12-19）。
- 札：答えの段の「今のところの答え：」か、手がかりの段の「今ある手がかり：」が無い枠。
  棚の形のページ（働きが map の目次）は札を置かないので数えない。記録や結果を並べるだけの棚の形のページは
  働きで見分けられないので、ここに出ることがある。
- 工事中：枠の中に「工事中」か 🚧 がある。工事中の断りは帯の注記に置く（core.md 6）。

さらに gist.md §2・§3 の二つを当てる（2026-12-19）。
- 四つの要素：メタ情報（札なし）・「問い：」・答えの札・「骨格：」の段がそろっているか。
  あわせて、ざっくりに種類の名だけの言い方（テストのページ・アダプタのページ・標準ライブラリ など）が無いかも見る。棚（map）は問いと答えを置かないので、骨格だけを見る。
- 概要よりコンパクト：ざっくりの問い・答え（札を除く）が、概要の「問い」「今の答え」より短いか。概要にその欄が無いページは見ない。
  答えは同じ長さも詰めていないと見て、短いときだけ通す。問いは同じ文でよいので、同じ長さまでを通す。
"""
import glob
import html
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 読者が誤解する、種類の名だけの言い方。ざっくりには書かない（gist.md §5・2026-12-19）
JARGON = ("テストのページ", "テストコード", "アダプタのページ", "標準ライブラリ", "自作ライブラリ", "外部ライブラリ", "ナレッジタイプ", "概念ページ")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reader")
# 原典の訳は pd/translations/ にある（束③・2026-12-19）
# AI協働のノートは pd/ai-collab/ にある（束⑤・2026-12-19）
ROOTS = (ROOT, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "translations"),
         os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ai-collab"))


def git_known(root, *specs):
    """git が追うファイルと、まだ add していない新しいファイル（.gitignore で無視されたものは入れない）の絶対の道。"""
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *specs],
                       cwd=root, capture_output=True, check=True)
    return {os.path.normpath(os.path.join(root, f)) for f in r.stdout.decode("utf-8").split("\0") if f}
MAX_CHARS = 140
MAX_PARAS = 5
USUAL_PARAS = 4


def gist_lengths(text):
    m = re.search(r'<span class="reader-lead__label">ざっくりいうと</span>(.*?)</div>', text, flags=re.S)
    if not m:
        return None
    blocks = re.findall(r"<(?:p|blockquote)\b.*?</(?:p|blockquote)>", m.group(1), flags=re.S)
    out = []
    for b in blocks:
        t = html.unescape(re.sub(r"<[^>]+>", "", b))
        out.append(len(re.sub(r"\s", "", t)))
    return out


LABELS = ("今のところの答え：", "今ある手がかり：", "結果の限り：")  # 結果の限り：道具の札（gist.md §6）
WIP = ("工事中", "🚧")


def gist_text(text):
    m = re.search(r'<span class="reader-lead__label">ざっくりいうと</span>(.*?)</div>', text, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else None


Q_LABEL = "問い："
SKELETON = "骨格："
# 道具のページの札（gist.md §6・2026-12-20）：問い→分かること、答え→結果の限り、骨格→使い方
TOOL_Q, TOOL_SKELETON = "分かること：", "使い方："


def norm_tool(paras):
    """道具の札を、問い・骨格の札に読み替えた段の並び。"""
    out = []
    for p in paras:
        if p.startswith(TOOL_Q):
            p = Q_LABEL + p[len(TOOL_Q):]
        elif p.startswith(TOOL_SKELETON):
            p = SKELETON + p[len(TOOL_SKELETON):]
        out.append(p)
    return out


def gist_paras(text):
    m = re.search(r'<span class="reader-lead__label">ざっくりいうと</span>(.*?)</div>', text, flags=re.S)
    if not m:
        return []
    blocks = re.findall(r"<(?:p|blockquote)\b.*?</(?:p|blockquote)>", m.group(1), flags=re.S)
    return [re.sub(r"\s", "", html.unescape(re.sub(r"<[^>]+>", "", b))) for b in blocks]


def summary_field(text, label):
    """概要の「問い」「今の答え」の欄の中身（札を除き、空白を除く）。無ければ None。"""
    m = re.search(r'<(p|div) class="reader-lead"><span class="reader-lead__label">' + label + r'</span>(.*?)</\1>', text, flags=re.S)
    if not m:
        return None
    return re.sub(r"\s", "", html.unescape(re.sub(r"<[^>]+>", "", m.group(2))))


def four_elements(paras, kind, text=""):
    """欠けている要素の名の並び。メタ情報には、プロパティから決まる種類の名（gist_meta.py）が入っているかも見る。"""
    missing = []
    if not paras or any(paras[0].startswith(l) for l in (Q_LABEL, SKELETON) + LABELS):
        missing.append("メタ情報")
    else:
        m = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S)
        title = m.group(1) if m else ""
        body = "".join(paras).replace("ナレッジタイプ・", "")  # ほかの見方と並べて題材にしている所（ナレッジタイプ・C4・…）は数えない
        bad = [j for j in JARGON if j in body and j not in title]  # 題そのものの語は種類の名と見ない
        if bad:
            missing.append(f"種類の名だけの言い方「{'・'.join(bad)}」")
    if kind != "map":
        if not any(p.startswith(Q_LABEL) for p in paras):
            missing.append("問い")
        if not any(p.startswith(l) for p in paras for l in LABELS):
            missing.append("答え")
    if not any(p.startswith(SKELETON) for p in paras):
        missing.append("骨格")
    return missing


def not_compact(text, paras):
    """概要より長い（詰めていない）要素の説明の並び。"""
    out = []
    q = next((p[len(Q_LABEL):] for p in paras if p.startswith(Q_LABEL)), None)
    a = next((p.split("：", 1)[1] for p in paras for l in LABELS if p.startswith(l)), None)
    sq, sa = summary_field(text, "問い"), summary_field(text, "今の答え")
    if q is not None and sq is not None and len(q) > len(sq):
        out.append(f"問い {len(q)}＞概要 {len(sq)}")
    if a is not None and sa is not None and len(a) >= len(sa):
        out.append(f"答え {len(a)}≧概要 {len(sa)}")
    if a is not None and sa is not None and a == sa:
        out.append("答えが概要と同じ文")
    return out


def knowledge_type(text):
    """問い・答えを置かないページ（目次と原典の訳。gist.md §6）は "map" として返す。"""
    if re.search(r'<meta name="pd-dita-type" content="pdTranslation"', text):
        return "map"
    # 記録（log）のうち、並べるだけの棚の形と決めたページ（gist.md §6。サイトの歩み・影響を受けた論の一覧・一年の歩み）
    # と、測った結果のページを並べて案内するだけのページ（このサイトの評価・束⑤）
    if re.search(r'<link rel="canonical" href="[^"]*/(reader|ai-collab)/(site-history|site-history-2|influences-management|influences-philosophy|influences-psychology|love-trajectory|site-evaluation|stage-descriptions)\.html"', text):
        return "map"
    m = re.search(r'<meta name="pd-knowledge-type" content="([^"]*)"', text)
    return m.group(1) if m else ""


def main():
    over = []
    exceptions = []
    no_label = []
    wip = []
    lack = []
    loose = []
    files = []
    for r in ROOTS:
        known = git_known(r, "*.html")
        files += sorted(f for f in glob.glob(os.path.join(r, "*.html")) if os.path.normpath(f) in known)
    for f in files:
        text = open(f, encoding="utf-8").read()
        lens = gist_lengths(text)
        if lens is None:
            continue
        g = gist_text(text) or ""
        if knowledge_type(text) != "map" and not any(l in g for l in LABELS):
            no_label.append(os.path.basename(f))
        paras = norm_tool(gist_paras(text))
        miss = four_elements(paras, knowledge_type(text), text)
        if miss:
            lack.append((os.path.basename(f), miss))
        nc = not_compact(text, paras)
        if nc:
            loose.append((os.path.basename(f), nc))
        if any(w in g for w in WIP):
            wip.append(os.path.basename(f))
        if len(lens) > MAX_PARAS or any(n > MAX_CHARS for n in lens):
            over.append((os.path.basename(f), lens))
        elif len(lens) > USUAL_PARAS:
            exceptions.append((os.path.basename(f), lens))
    if "--count" in sys.argv:
        print(f"{len(over)} ページ（札の無い枠 {len(no_label)}・工事中の語のある枠 {len(wip)}・四つの要素の欠けた枠 {len(lack)}・概要より長い枠 {len(loose)}）")
        return
    for name, lens in over:
        print(f"{name}: {len(lens)} 段落 {lens}")
    if not over:
        print("どのページも収まっている")
    for name, lens in exceptions:
        print(f"五段落：{name}: {len(lens)} 段落 {lens}")
    print(f"札（今のところの答え：・今ある手がかり：・道具は結果の限り：）の無い枠：{len(no_label)} ページ（docs/rules/gist.md §2）")
    for name in no_label:
        print(f"  {name}")
    print(f"工事中の語のある枠：{len(wip)} ページ（帯の注記へ移す。core.md 6）")
    for name in wip:
        print(f"  {name}")
    print(f"四つの要素（メタ情報・問い・答え・骨格）の欠けた枠：{len(lack)} ページ（gist.md §2）")
    for name, miss in lack:
        print(f"  {name}: {'・'.join(miss)}")
    print(f"概要よりコンパクトでない枠：{len(loose)} ページ（gist.md §3）")
    for name, nc in loose:
        print(f"  {name}: {'・'.join(nc)}")


if __name__ == "__main__":
    main()
