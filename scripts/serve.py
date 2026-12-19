#!/usr/bin/env python3
"""手元の確認用サーバー。公開（.github/workflows/pages.yml）と同じ並びで配る。

  /            → pd/（サイトのファイル）
  /wiki/       → pd/wiki-out/（Quartz の出力。scripts/serve.sh が作る）
  /as/ /ks/ /cs/ → as/・ks/・cs/
  /blog/       → blog/

公開の URL の頭（/project-design-theory/）が付いていても同じものを返す。
キャッシュはさせない。拡張子の無い URL は .html を補う（GitHub Pages と同じ）。
"""
import errno
import http.server
import os
import sys
import urllib.parse
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE_PREFIX = "/project-design-theory"
# 長い頭から順に照らす。
MOUNTS = [
    ("/wiki", REPO / "pd" / "wiki-out"),
    ("/as", REPO / "as"),
    ("/ks", REPO / "ks"),
    ("/cs", REPO / "cs"),
    ("/blog", REPO / "blog"),
    ("", REPO / "pd"),
]


def resolve(request_path):
    """URL のパスを手元のファイルに読み替える。外に出るパスや当てが無いものは None。"""
    if request_path == SITE_PREFIX or request_path.startswith(SITE_PREFIX + "/"):
        request_path = request_path[len(SITE_PREFIX):] or "/"
    for prefix, root in MOUNTS:
        if prefix and not (request_path == prefix or request_path.startswith(prefix + "/")):
            continue
        root = root.resolve()
        relative = request_path[len(prefix):].lstrip("/")
        candidate = (root / relative).resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            return None
        if not candidate.exists() and candidate.suffix == "":
            html = candidate.with_suffix(".html")
            if html.is_file():
                return html
        # 公開の手順が _site/reader/ に写す転送のページ（pd/redirects/reader/）を、手元でも同じ所で見せる（2026-11-30）
        if not candidate.exists() and prefix == "" and relative.startswith("reader/"):
            stub = (REPO / "pd" / "redirects" / relative).resolve()
            if stub.is_file():
                return stub
        return candidate
    return None


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        request_path = urllib.parse.unquote(urllib.parse.urlsplit(path).path)
        resolved = resolve(request_path)
        return str(resolved) if resolved else str(REPO / "__not_found__")

    def send_error(self, code, message=None, explain=None):
        """無い URL には、公開と同じく pd/404.html を返す。"""
        page = REPO / "pd" / "404.html"
        if code != 404 or not page.is_file():
            return super().send_error(code, message, explain)
        body = page.read_bytes()
        self.send_response(404, message)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()


AUTO_PORTS = range(3010, 3100)  # 3001 は本体の develop（launchd）が持つので取らない


def bind(port_arg):
    """port_arg が "auto" なら 3010 から空いている番号を取る。数ならその番号だけ。"""
    if port_arg != "auto":
        return http.server.ThreadingHTTPServer(("", int(port_arg)), Handler)
    for port in AUTO_PORTS:
        try:
            return http.server.ThreadingHTTPServer(("", port), Handler)
        except OSError as e:
            if e.errno != errno.EADDRINUSE:  # サンドボックスの中の EPERM などは、探し続けずに知らせる
                raise
            continue
    sys.exit(f"serve: {AUTO_PORTS.start}〜{AUTO_PORTS.stop - 1} に空きが無い")


def main():
    port_arg = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("PORT", "3001")
    print(f"repo: {REPO}", flush=True)
    try:
        server = bind(port_arg)
    except OSError as e:
        if e.errno == errno.EADDRINUSE:
            sys.exit(f"serve: {port_arg} は使われている。空き番号で立てるなら bash scripts/serve.sh auto")
        sys.exit(f"serve: ポートを開けない（{e.strerror}）。サンドボックスの中なら、アプリの preview_start（.claude/launch.json の site）で立てる")
    port = server.server_address[1]
    print(f"http://localhost:{port}/  （/as/ /ks/ /cs/ /blog/ /wiki/）", flush=True)
    print(f"確かめ用 URL：http://localhost:{port}/  （{REPO.name}）", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
