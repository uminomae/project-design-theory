#!/usr/bin/env python3
"""旧 URL と新 URL の対応表（redirects/redirect-map.tsv）を、移転時の commit と公開サイトの実測から作る。

    python3 -I redirects/build-map.py

旧 URL は、移した時点の commit にあるページから出す。新 URL が 200 のものだけを表に残し、
外したものは標準エラーに出す。ネットワークを使う（uminomae.github.io だけ）。
"""
import html, http.client, re, subprocess, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOST = "https://uminomae.github.io/"
NEW = HOST + "project-design-theory/"
# (今までの repo, 移した commit, その中の置き場, 新しい場所)
SITES = [
    ("project-design", "d33dd537", "", ""),
    ("creation-space", "06fd3fe1", "cs/", "cs/"),
    ("kesson-space", "180ce112", "ks/", "ks/"),
    ("awareness-space", "80b7abc0", "as/", "as/"),
]
WIKI = "82919f69"  # wiki を複製した commit
# 部品・確認用・ひな形・資料の写しは、人が読むページではないので載せない
SKIP = re.compile(r"(^|/)(scripts|design-system|src|knowledge|evidence|content/devlog|threejs|archive)/"
                  r"|(^|/)(clear-storage|dev-components|design-system)\.html$")


def tree(rev):
    out = subprocess.run(["git", "ls-tree", "-rz", "--name-only", rev],
                         capture_output=True, text=True, check=True).stdout
    return [p for p in out.split("\0") if p]


def quartz_slug(path):
    """Quartz の slugifyFilePath と同じ置き換え（.md は除いてある）"""
    parts = [re.sub(r"[?#]", "", s.replace("&", "-and-").replace("%", "-percent"))
             for s in re.sub(r"\s", "-", path).split("/")]
    return "/".join(parts)


def candidates():
    for repo, rev, src, sub in SITES:
        for p in tree(rev):
            if not p.startswith(src) or not p.endswith(".html"):
                continue
            rel = p[len(src):]
            if SKIP.search(rel):
                continue
            url = rel[:-len("index.html")] if rel.split("/")[-1] == "index.html" else rel
            yield repo, rel, url, sub + url
    for p in tree(WIKI):
        if not (p.startswith("wiki/") and p.endswith(".md")):
            continue
        rel = p[:-3]
        if rel.startswith(("wiki/.obsidian", "wiki/health", "wiki/private", "wiki/templates")) or rel.endswith("/log"):
            continue
        slug = quartz_slug(rel)
        url = slug[:-len("index")] if slug.endswith("/index") else slug
        yield "project-design", slug + ".html", url, url


def get(url, tries=4):
    req = urllib.request.Request(url, headers={"User-Agent": "redirect-map"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = b""  # 使うのは <head> だけ
            while b"</head>" not in data:
                chunk = r.read1(65536)
                if not chunk:
                    raise OSError("<head> の終わりまで取れない: " + url)
                data += chunk
            return r.status, data.decode("utf-8", "replace"), r.url
    except urllib.error.HTTPError as e:
        return e.code, "", url
    except (http.client.HTTPException, OSError):  # 途中で切れた応答は取り直す
        if tries <= 1:
            raise
        return get(url, tries - 1)


def check(row):
    repo, file, old, new = row
    url = NEW + urllib.parse.quote(new)
    status, body, final = get(url)
    if status != 200:
        return row, status, url, ""
    head = re.sub(r"<!--.*?-->", "", body.split("</head>")[0], flags=re.S)
    noindex = re.search(r'<meta[^>]+name="robots"[^>]+noindex', head)
    refresh = re.search(r'http-equiv="refresh"[^>]*url=([^">]+)', head)
    if refresh:  # 移ったページは、行き着く先を新 URL にする
        final = urllib.parse.urljoin(final, html.unescape(refresh.group(1)))
        status, body, final = get(final)
        noindex = 'name="robots" content="noindex' in body.split("</head>")[0]
    t = re.search(r"<title>(.*?)</title>", body, re.S)
    return row, status, final, ("noindex" if noindex else "index") + "\t" + html.unescape(" ".join((t.group(1) if t else "").split()))


def main():
    rows = list(dict.fromkeys(candidates()))
    out = ["旧 URL\t置くファイル\t新 URL\t新ページ\t題"]
    dropped = []
    with ThreadPoolExecutor(8) as ex:
        for (repo, file, old, _), status, url, info in ex.map(check, rows):
            if status == 200:
                out.append(f"{HOST}{repo}/{urllib.parse.quote(old)}\t{repo}/{file}\t{url}\t{info}")
            else:
                dropped.append(f"{status}\t{repo}/{old}")
    Path(__file__).with_name("redirect-map.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"候補 {len(rows)}・表 {len(out) - 1}・外した {len(dropped)}")
    print("\n".join(dropped), file=sys.stderr)


main()
