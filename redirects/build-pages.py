#!/usr/bin/env python3
"""対応表（redirect-map.tsv）から、旧 URL ごとの転送ページを作る。

    python3 -I redirects/build-pages.py [--wiki] <書き出す先> [今までの repo の名前 …]

404.html・README.md は build.py が作る（build.py は、終わりにこれを redirects/ に向けて走らせる）。ここで作るのは、200 で返り、個別の
canonical を持ち、noindex の無いページ（トップの index.html を含む）。404.html には触らない。
新しいページが noindex のものは作らない（404.html の転送のままにする）。wiki は --wiki を付けたときだけ作る。
"""
import html, json, sys
from pathlib import Path

PAGE = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="canonical" href="{dest}">
<meta id="moved" http-equiv="refresh" content="0; url={dest}">
<script>
  // クエリと # を保って送る。先に meta の転送を外し、後から上書きされないようにする
  document.getElementById("moved").remove();
  location.replace({js} + location.search + location.hash);
</script>
</head>
<body>
<p>このページは移転しました：<a href="{dest}">{title}</a></p>
</body>
</html>
"""

root = Path(__file__).resolve().parent
args = [a for a in sys.argv[1:] if a != "--wiki"]
if not args or any(a.startswith("-") for a in args):  # --help などの名のディレクトリを作らない
    sys.exit(__doc__)
out = Path(args[0])
repos = args[1:] or ["project-design", "creation-space", "kesson-space", "awareness-space"]
count = dict.fromkeys(repos, 0)
for line in (root / "redirect-map.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    _old, file, dest, state, title = line.split("\t")
    repo = file.split("/")[0]
    if repo not in count or state != "index" or ("/wiki/" in file and "--wiki" not in sys.argv):
        continue
    path = out / file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PAGE.format(title=html.escape(title), dest=html.escape(dest),
                                js=json.dumps(dest).replace("<", "\\u003c")), encoding="utf-8")
    count[repo] += 1
for repo in repos:
    (out / repo / "404.html").write_bytes((root / repo / "404.html").read_bytes())
print(count, "計", sum(count.values()))
