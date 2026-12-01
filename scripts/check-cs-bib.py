#!/usr/bin/env python3
"""創造とは（cs）の照合の記録の、書誌と頁の点検（2026-12-01・Issue #233）。

ChatGPT に原典のレビューを頼む前に手で回す（docs/cs-review/chatgpt-review.md）。
出るのは候補で、誤りの判定ではない。一件ずつ、誌面か原典の頁を開いて確かめる。落ちても終了コードは 0。

  python3 -I scripts/check-cs-bib.py D02 D12            頁の突き合わせだけ（ネットワーク無し）
  python3 -I scripts/check-cs-bib.py --crossref D02     書誌も Crossref で引く（api.crossref.org。返事は .cache/cs-bib/ に控える）
  python3 -I scripts/check-cs-bib.py --crossref --all   30 分野
  python3 -I scripts/check-cs-bib.py --selftest         点検そのものの確かめ

見るもの：
  終頁   記録の頁に終わりが無い、または Crossref の終わりと違う
  始頁   記録の始めの頁が Crossref と違う
  巻号   記録の巻(号) が Crossref と違う
  副題   Crossref の題・副題が、記録の題に入っていない（大文字小文字・記号・空白は見ない）
  表の頁 一面の表の「本文照合済（…pp.…）」にあって、論ごとの節のどこにも「読んだ」と書かれていない頁
         （範囲の途中が抜けているときも出る。「照合の状態」の行は表の写しなので、読んだ頁に数えない）
見ないもの：DOI の無い書誌の題と始頁、二行に割れた書誌、著者名、Crossref 自身の誤り（終頁は誌面と食い違うことがある）。
"""
import html
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "cs" / "evidence"
CACHE = ROOT / ".cache" / "cs-bib"

# 「DOI: [10.x](https://doi.org/10.x)」「doi:10.x。」「DOI 10.x（」の三つの書き方がある
DOI = re.compile(r"(?:doi\.org/|\bdoi\b[:：]?\s*\[?)(10\.\d{4,9}/(?:[^\s()\[\]（）「」、。；｜|`]|\([^()\s]*\)|\[[^\[\]\s]*\])+)", re.I)
PAGES = re.compile(r"(?<![A-Za-z0-9])p{1,2}\.\s*([0-9][0-9–\-・、,，〜\s]*)")
# 誌名のあとの「 39(19), 1201–1204.」「 68(3), 571.」「 34, 97–125.」
LOCATOR = re.compile(
    r"\*[\s,]*(\d+)\s*(?:\(([^)]*)\))?\s*[,:]\s*(?:pp?\.\s*)?([A-Za-z]?\d+)\s*(?:[–\-]\s*([A-Za-z]?\d+)?)?")


def norm(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s or ""))
    s = unicodedata.normalize("NFKD", s).lower()
    return "".join(c for c in s if c.isalnum())


def full_end(start, end):
    """1174–82 のような縮めた終頁を 1182 に戻す。"""
    if end and start and end.isdigit() and start.isdigit() and len(end) < len(start):
        return start[: len(start) - len(end)] + end
    return end


def page_set(text):
    """「pp.529・532–533」の頁を集める。"""
    out = set()
    for m in PAGES.finditer(text):
        for part in re.split(r"[・、,，\s]+", m.group(1)):
            g = re.fullmatch(r"(\d+)(?:[–\-〜](\d+))?", part.strip("–-〜"))
            if not g:
                continue
            a = int(g.group(1))
            b = int(full_end(g.group(1), g.group(2)) or a)
            if a <= b < a + 400:
                out.update(range(a, b + 1))
    return out


def runs(nums):
    out, nums = [], sorted(nums)
    while nums:
        i = 0
        while i + 1 < len(nums) and nums[i + 1] == nums[i] + 1:
            i += 1
        out.append(str(nums[0]) if i == 0 else f"{nums[0]}–{nums[i]}")
        nums = nums[i + 1:]
    return "・".join(out)


def read_pages(section):
    """節の本文から、読んだ頁を集める。書誌の頁（誌名のあとの頁）は「p.」が付かないので入らない。
    「照合の状態」の行（表の写し）と「旧報告から変わったこと」から後ろは、読んだ頁の控えではないので除く。"""
    body = section.split("**旧報告から変わったこと**")[0]
    return page_set("\n".join(l for l in body.split("\n") if not l.startswith("**照合の状態**")))


def check_pages(lines):
    """一面の表の頁と、節に書かれた頁を突き合わせる。"""
    sections, cur = {}, None
    for line in lines:
        m = re.match(r"#{3,4} (\d+)\. ", line)
        if m:
            cur = m.group(1)
        elif re.match(r"#{2,4} ", line):
            cur = None
        if cur:
            sections.setdefault(cur, []).append(line)
    for i, line in enumerate(lines, 1):
        m = re.match(r"\| (\d+)\. ", line)
        if not m:
            continue
        status = line.rstrip().rstrip("|").rsplit("|", 1)[-1]
        missing = page_set(status) - read_pages("\n".join(sections.get(m.group(1), [])))
        if missing:
            yield i, "表の頁", f"論 {m.group(1)}：表の {runs(missing)} 頁が、節の読んだ頁に無い"


def entries(lines):
    for i, line in enumerate(lines, 1):
        if not line.startswith("- "):
            continue
        hits = list(DOI.finditer(line))
        for k, d in enumerate(hits):
            yield i, line[hits[k - 1].end() if k else 2:d.start()], urllib.parse.unquote(d.group(1)).rstrip(".,;*")


def check_no_end(lines):
    """DOI が無く、終わりの頁も無い書誌（電子番号だけの論文も出る）。"""
    for i, line in enumerate(lines, 1):
        m = LOCATOR.search(line) if line.startswith("- ") and not DOI.search(line) else None
        if m and m.group(2) and not m.group(4):
            yield i, "終頁", f"終わりの頁が無い（{m.group(1)}({m.group(2)}), {m.group(3)}。DOI 無し）。誌面で見る"


def crossref(doi):
    f = CACHE / (re.sub(r"[^A-Za-z0-9.]+", "_", doi) + ".json")
    if f.exists():
        return json.loads(f.read_text())
    req = urllib.request.Request(
        "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe=""),
        headers={"User-Agent": "check-cs-bib/1"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            msg = json.load(r)["message"]
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        msg = {"missing": True}
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(msg, ensure_ascii=False))
    return msg


def compare(head, msg):
    """書誌の一行と Crossref の返事を比べ、(種類, 文) を返す。"""
    if msg.get("missing"):
        yield "DOI", "Crossref に無い（別の登録機関か、誤り）"
        return
    body = norm(head)
    for part in (msg.get("title") or [])[:1] + (msg.get("subtitle") or []):
        if norm(part) and norm(part) not in body:
            yield "副題", f"題に入っていない：{html.unescape(re.sub('<[^>]+>', '', part))}"
    page = (msg.get("page") or "").replace("–", "-")
    start, _, end = page.partition("-")
    end = full_end(start, end)
    loc = LOCATOR.search(head)
    if not loc:
        if page:
            yield "頁", f"記録から巻と頁を読み取れない（Crossref は {msg.get('volume', '?')}, {page}）"
        return
    vol, issue, s, e = loc.groups()
    e = full_end(s, e)
    if msg.get("volume") and vol != msg["volume"]:
        yield "巻号", f"巻 {vol} ／ Crossref {msg['volume']}"
    if msg.get("issue") and issue and issue.replace("–", "-") != msg["issue"]:
        yield "巻号", f"号 {issue} ／ Crossref {msg['issue']}"
    if start and s != start:
        yield "始頁", f"{s} ／ Crossref {start}"
    elif end and not e and end != s:
        yield "終頁", f"終わりの頁が無い（Crossref {start}–{end}）"
    elif end and e and e != end:
        yield "終頁", f"{s}–{e} ／ Crossref {start}–{end}"
    elif not end and not e and start:
        yield "終頁", f"記録にも Crossref にも終わりの頁が無い（{s}）。誌面で見る"


def selftest():
    assert page_set("本文照合済（pp.130・138、Bénard の pp.1–6）") == {130, 138, 1, 2, 3, 4, 5, 6}
    assert runs({1, 2, 3, 7}) == "1–3・7"
    lines = ["| 2. 論 | x | 本文照合済（pp.1201–1203） |", "### 2. 論", "p.1201 と p.1203 を読みました。",
             "**旧報告から変わったこと**：p.1202"]
    assert [x[2] for x in check_pages(lines)] == ["論 2：表の 1202 頁が、節の読んだ頁に無い"]
    msg = {"title": ["Critical thresholds"], "subtitle": ["a review"], "volume": "68", "issue": "3", "page": "571-573"}
    got = [k for k, _ in compare("A (1). Critical thresholds. *Oikos* 68(3), 571. DOI: [x]", msg)]
    assert got == ["副題", "終頁"], got
    msg = {"title": ["T"], "volume": "39", "page": "1201-1205"}
    assert list(compare("A. T. *PRL* 39(19), 1201–1204.", msg)) == [("終頁", "1201–1204 ／ Crossref 1201–1205")]
    assert not list(compare("A. T. *PRL* 39(19), 1201–5.", msg))
    for t in ("DOI: [10.1/9](x)", "- doi:10.1234/a(b)c。PMC", "- DOI 10.1234/a(b)c（Crossref", "- [x](https://doi.org/10.1234/a(b)c)"):
        assert [d for _, _, d in entries([t])] == (["10.1234/a(b)c"] if t[0] == "-" else []), t
    print("selftest：合格")


def main(argv):
    if "--selftest" in argv:
        return selftest()
    online = "--crossref" in argv
    want = [a.upper() for a in argv if not a.startswith("--")]
    if not want and "--all" not in argv:
        return print(__doc__)
    files = [f for f in sorted(EVIDENCE.glob("evidence-D*.md")) if not want or f.name[9:12] in want]
    total = {}
    for f in files:
        lines = f.read_text().split("\n")
        found, seen = list(check_pages(lines)) + list(check_no_end(lines)), set()
        if online:
            for i, head, doi in entries(lines):
                if doi in seen:
                    continue
                seen.add(doi)
                try:
                    found += [(i, k, f"{t}｜{doi}") for k, t in compare(head, crossref(doi))]
                except Exception as e:  # 引けなかったものは、合ったことにしない
                    found.append((i, "未確認", f"Crossref を引けなかった（{e}）｜{doi}"))
        print(f"## {f.name[9:12]}（{len(found)} 件{f'・DOI {len(seen)}' if online else '・書誌は見ていない'}）")
        for i, kind, text in sorted(found):
            total[kind] = total.get(kind, 0) + 1
            print(f"{f.relative_to(ROOT)}:{i}｜{kind}｜{text}")
    print("計：" + ("・".join(f"{k} {v}" for k, v in sorted(total.items())) or "候補なし"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
