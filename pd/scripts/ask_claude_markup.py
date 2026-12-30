"""本文の印 <!--ASK-CLAUDE:ファイル | ボタンの字--> を、頼む文の入った claude.ai を開くボタンにする（2026-12-28）。
頼む文の正本は、READER と同じフォルダーの .txt の一か所。ボタンのリンクと、畳みの中の全文は、どちらもそこから組む。
決まりは docs/DESIGN-RULES.md §17。見た目は .ask-page__send（src/styles/ask-page.css）を使う。
"""
import html
import re
from pathlib import Path
from urllib.parse import quote

MARK = re.compile(r"<!--ASK-CLAUDE:((?:\.\./[\w-]+/)?[\w.-]+) \| ([^>\n]+?)-->")
# claude.ai に渡す URL の長さの上限（仮）。約 11,700 字のリンクで、頼む文が終わりまで届いた（2026-12-28）。それより長いリンクが届くかは、確かめていない
URL_MAX = 11700


def expand(body, src):
    files = []

    def one(m):
        path = Path(src).parent / m.group(1)
        text = path.read_text(encoding="utf-8").strip()
        url = "https://claude.ai/new?q=" + quote(text, safe="")
        if len(url) > URL_MAX:
            raise SystemExit(f"{path.name}：URL が {len(url)} 字。{URL_MAX} 字に収まるよう、頼む文を短くする")
        files.append(path)
        # 空の行は、Markdown に段落と読まれないよう、文字参照の改行にする
        shown = html.escape(text).replace("\n", "&#10;")
        return (f'<p class="ask-page__prompt"><a class="ask-page__send" href="{url}" target="_blank" rel="noopener">'
                f'{html.escape(m.group(2))}<span aria-hidden="true">↗</span></a></p>\n\n'
                f'<details class="pd-info"><summary>Claude に渡る文の全文</summary><pre class="ask-page__preview">{shown}</pre></details>')

    return MARK.sub(one, body), files
