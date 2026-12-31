"""本文の印 <!--STATE-FIGURE--> を、心の状態遷移の図を描く道具にする（2026-12-31）。
Claude に渡す文（ask-figure.txt）と見本の値（sample-*.json）は、READER と同じフォルダーの一か所が正本。動きは src/reader-state-figure.js、見た目は src/styles/state-figure.css。
"""
import html
import json
from pathlib import Path

MARK = "<!--STATE-FIGURE-->"
# ファイル・小さな札（一行ずつ）・開いたときの題
SAMPLES = [("melos", ["走れメロス"], "『走れメロス』"),
           ("frieren", ["フリーレン", "第 2 話まで"], "『葬送のフリーレン』アニメ第 2 話まで（内容に触れます）"),
           ("mitsui", ["スラムダンク", "三井寿"], "『SLAM DUNK』三井寿（内容に触れます）")]
STORIES = "https://yozora.main.jp/9/1/ndc913.html"


def expand(body, src):
    if MARK not in body:
        return body, []
    here = Path(src).parent
    ask = here / "ask-figure.txt"
    files = [here / f"sample-{n}.json" for n, _, _ in SAMPLES]
    data = [{"label": s, "title": t, "data": json.loads(f.read_text(encoding="utf-8"))} for f, (_, s, t) in zip(files, SAMPLES)]
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    tool = f'''<section class="sf" id="sf" aria-label="図を描く道具">
<p id="sf-off">この道具は、JavaScript が動く画面で使えます。描いた図の例は「<a href="state-loop-cases.html">二つの物語で、心の状態の移り変わりを見る</a>」（工事中）で見られます。</p>
<div id="sf-tool" hidden>
<ol class="sf-steps">
<li><label for="sf-story">物語の URL か、文章を貼ります。</label>
<textarea id="sf-story" rows="5" placeholder="https://… か、物語の文章"></textarea>
<p class="sf-note">物語を探すなら：<a href="{STORIES}" target="_blank" rel="noopener">青空文庫 分野別リストの「小説．物語」</a>。著作権の切れた作品などが、作者の順に並びます。作品のページの URL を、そのまま貼れます。</p></li>
<li>自分の Claude に読ませます。押すと、頼む文がコピーされ、Claude が開きます。入力欄に貼り付けて、送ってください。
<p class="sf-row"><a class="sf-btn is-primary" id="sf-ask" href="https://claude.ai/new" target="_blank" rel="noopener">Claude を開く<span aria-hidden="true"> ↗</span></a><span class="sf-say" id="sf-asksay" role="status"></span></p>
<textarea id="sf-asktext" rows="4" readonly hidden aria-label="Claude に送る文"></textarea></li>
<li>返ってきた値（JSON という形の文字）をコピーして、ここへ戻ります。
<p class="sf-row"><button class="sf-btn is-primary" id="sf-draw" type="button">コピーした値で、図を描く</button><span class="sf-say" id="sf-drawsay" role="status"></span></p>
<textarea id="sf-back" rows="3" aria-label="返ってきた値" placeholder="ボタンで描けないときは、値をここに貼ります"></textarea></li>
</ol>
<figure class="sf-result" id="sf-result" tabindex="-1" hidden><div class="sf-fig" id="sf-fig"></div><figcaption><span id="sf-cap"></span><button class="sf-btn" id="sf-big" type="button">大きく見る</button></figcaption></figure>
<div class="sf-samples" id="sf-samples"><span>見本</span></div>
<p class="sf-note">使うには、claude.ai のアカウントが要ります。Claude の利用枠は、読む人のものを使います。会員だけのページなど、Claude が開けない URL もあります。そのときは、文章を貼ってください。</p>
</div>
<details class="pd-info"><summary>Claude に渡る文の全文</summary><p class="sf-note">この文の終わりに、貼った URL か文章が付きます。</p><pre class="sf-prompt" id="sf-prompt">{html.escape(ask.read_text(encoding="utf-8").strip())}</pre></details>
<dialog class="sf-zoom" id="sf-zoom" aria-labelledby="sf-zoomcap"><div class="sf-bar"><span id="sf-zoomcap"></span><button class="sf-btn" id="sf-close" type="button">閉じる</button></div><div class="sf-fig" id="sf-zoomfig"></div></dialog>
<script type="application/json" id="sf-data">{payload}</script>
</section>'''
    return body.replace(MARK, tool, 1), [ask, *files]
