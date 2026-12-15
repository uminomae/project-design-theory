# このサイトのページの種類

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">このページ</span>このサイトの公開ページの種類と、種類どうしの関係を、一枚の図と表で示します。中身の解説はしません。初めて読む人のために、見慣れた見方を三つ（本・学問の事例報告・IT のシステム）、たとえとして下に畳んで置きます。範囲は人が読む HTML の側だけで、GitHub の Markdown の原稿（LLM が読む側）は、あとで別の図にします。</p>

## 種類と関係

<!--OPEN-->

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 420" role="img" aria-labelledby="pk-t pk-d" style="display:block;width:100%;min-width:560px;height:auto"><title id="pk-t">ページの種類の図</title><desc id="pk-d">上の段に三つの目次の種類：HOME と検索の入口、棚とノート集、ガイド。HOME から棚へ、HOME とガイドから下の topic へ「束ねる」の矢印。下の段に中身の種類：概念ページ、論・調べの読み物、ノート。概念ページは、共通の様式（概念ページの部品の決まり）に従う（点線）。ガイドは概念ページを引く（点線）。棚とノート集はノートと読み物を束ねる。翻訳は元のページと同じ型。</desc><defs><marker id="pk-a1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10" fill="none" stroke="currentColor"/></marker><marker id="pk-a2" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto"><path d="M0,0L12,6L0,12z" fill="var(--bg, #fff)" stroke="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="20" y="20" width="200" height="70" rx="6"/><rect x="260" y="20" width="200" height="70" rx="6"/><rect x="500" y="20" width="200" height="70" rx="6" stroke-width="2.5"/><rect x="20" y="200" width="200" height="70" rx="6"/><rect x="260" y="200" width="200" height="70" rx="6"/><rect x="500" y="200" width="200" height="70" rx="6"/><rect x="20" y="340" width="200" height="60" rx="6" stroke-dasharray="5 4"/><rect x="420" y="340" width="280" height="60" rx="6" stroke-dasharray="5 4"/><path d="M224 55 L256 55" marker-end="url(#pk-a1)"/><path d="M110 92 L110 196" marker-end="url(#pk-a1)"/><path d="M150 92 L330 196" marker-end="url(#pk-a1)"/><path d="M360 92 L380 196" marker-end="url(#pk-a1)"/><path d="M400 92 L560 196" marker-end="url(#pk-a1)"/><path d="M560 92 L190 196" marker-end="url(#pk-a1)" stroke-dasharray="5 4"/><path d="M640 92 L640 196" marker-end="url(#pk-a1)"/><path d="M120 274 L120 336" marker-end="url(#pk-a2)" stroke-dasharray="5 4"/></g><g fill="currentColor" font-size="12" text-anchor="middle"><text x="120" y="62" font-weight="700" font-size="14">HOME・検索の入口</text><text x="120" y="80" font-size="11">目次</text><text x="360" y="62" font-weight="700" font-size="14">棚・ノート集</text><text x="360" y="80" font-size="11">題材ごとの目次</text><text x="600" y="62" font-weight="700" font-size="14">ガイド</text><text x="600" y="80" font-size="11">やり方の紹介</text><text x="120" y="242" font-weight="700" font-size="14">概念ページ</text><text x="120" y="260" font-size="11">一つの語を定義する</text><text x="360" y="242" font-weight="700" font-size="14">論・調べの読み物</text><text x="360" y="260" font-size="11">論と、調べた結果</text><text x="600" y="242" font-weight="700" font-size="14">ノート</text><text x="600" y="260" font-size="11">具体的なやり方</text><text x="120" y="364" font-size="11">決まり</text><text x="120" y="384" font-weight="700">概念ページの様式</text><text x="560" y="364" font-size="11">写し（どの種類にもある）</text><text x="560" y="384" font-weight="700">翻訳（-en・対訳）＝元と同じ型</text><text x="470" y="128" font-size="11">引く</text><text x="240" y="48" font-size="11">束ねる</text><text x="160" y="320" font-size="11" text-anchor="start">従う</text></g></svg></div><figcaption>図　ページの種類と、種類どうしの関係（模式図）</figcaption></figure>

- **束ねる**（実線）：目次のページが、中身のページを並べて指す。
- **引く**（点線）：ガイドが、分からない語を概念ページに任せる。
- **従う**（点線）：概念ページは、どれも同じ様式で組む。

<div class="tablefit cols-3"><table>
<thead><tr><th>ページの種類</th><th>役目</th><th>見本</th></tr></thead>
<tbody>
<tr><td>HOME・検索の入口</td><td>全体の目次</td><td><a href="../index.html">HOME</a></td></tr>
<tr><td>棚・ノート集</td><td>題材ごとの目次</td><td><a href="shelf-ai-collab.html">AI協働のやり方 ノート集</a></td></tr>
<tr><td>ガイド</td><td>やり方の紹介。多くの概念ページを引く</td><td><a href="psyche-asis.html">心の現状分析手法（私の場合）</a></td></tr>
<tr><td>概念ページ</td><td>一つの語を定義する。どれも同じ様式</td><td><a href="debt.html">負債とは</a></td></tr>
<tr><td>論・調べの読み物</td><td>論と、調べた結果</td><td><a href="julia-potential.html">起業家の漸化式と、ジュリア集合</a></td></tr>
<tr><td>ノート</td><td>具体的なやり方を一本ずつ。書き換え続ける</td><td><a href="ai-kabeuchi.html">AI 壁打ちを調査に使う</a></td></tr>
<tr><td>翻訳</td><td>英語版・論文の対訳。元と同じ種類</td><td><a href="shelf-translations.html">翻訳の棚</a></td></tr>
</tbody>
</table></div>

## 読み手の辿り方

<!--OPEN-->

1. HOME で題材を選ぶ。
2. ガイドで、やり方の全体を読む。
3. 分からない語は、概念ページへ。
4. 具体的なやり方を一本ずつ読むときは、ノートへ。

LLM は、各ページの頭の要約と、機械向けの記述（schema.org）を読み、「正本：GitHub の原稿」から Markdown へ進めます。

## どの種類にもある部品

<!--OPEN-->

<div class="tablefit cols-2"><table>
<thead><tr><th>部品</th><th>中身</th></tr></thead>
<tbody>
<tr><td>頭の断り</td><td>誰が書いたか・最終更新・状態・正本へのリンク</td></tr>
<tr><td>状態</td><td>工事中のページは、検索に出さない</td></tr>
<tr><td>最終レビュー</td><td>誰が、どの版をレビューしたか</td></tr>
<tr><td>LLM 向けの要約</td><td>画面には出さず、機械にだけ渡す</td></tr>
<tr><td>出典のリンク</td><td>出典は一件ごとに原典へ</td></tr>
</tbody>
</table></div>

## たとえで見る

<!--OPEN-->

上の図と表を、見慣れた三つのものにたとえます。どれも一つの面を照らすだけで、合うのは表の所までです。三つを重ねて、同じ所を指していると読んでください。

<details><summary>本にたとえると（教科書と辞書）</summary>

<div class="tablefit cols-2"><table>
<thead><tr><th>本の部分</th><th>このサイトで当たるもの</th></tr></thead>
<tbody>
<tr><td>目次</td><td>HOME・棚</td></tr>
<tr><td>本文の章</td><td>論・調べの読み物</td></tr>
<tr><td>辞書の項目</td><td>概念ページ</td></tr>
<tr><td>実習の手引き</td><td>ノート</td></tr>
</tbody>
</table></div>

本と違うのは、書き終えて出すのではなく、書きながら直し続けることです。直すたびに、題の横の版が上がります。

</details>

<details><summary>学問の事例報告にたとえると</summary>

<div class="tablefit cols-2"><table>
<thead><tr><th>事例報告の部分</th><th>このサイトで当たるもの</th></tr></thead>
<tbody>
<tr><td>事例</td><td>ガイド（pjdhiro のやり方）</td></tr>
<tr><td>論</td><td>論・調べの読み物</td></tr>
<tr><td>用語の定義</td><td>概念ページ</td></tr>
<tr><td>照合の記録</td><td>三つの探究（創造とは・意識とは・欠損駆動思考）の記録</td></tr>
</tbody>
</table></div>

事例報告と違うのは、外から観察した人ではなく、当事者が自分の事例を書いていることです（<a href="about.html">このサイトについて</a>）。

</details>

<details><summary>IT のシステムにたとえると</summary>

<p>IT のシステムの設計図の描き方（C4 モデル・UML）と、技術文書の型（DITA）を借ります。IT のシステムと違うのは、動くプログラムではなく読む文書であることで、たとえは組み立てを見る所までです。</p>

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 300" role="img" aria-labelledby="sa-c-t sa-c-d" style="display:block;width:100%;min-width:520px;height:auto"><title id="sa-c-t">C4 のコンテキスト図</title><desc id="sa-c-d">中央にソフトウェアシステム「このサイト（公開の HTML）」。左から人の読み手が読む矢印、右上から LLM・検索が読む矢印が入る。下に外のシステム「GitHub の repo（Markdown の原稿）」があり、そこからこのサイトへ「生成して配る」の矢印。repo は点線で、このページの範囲の外。</desc><defs><marker id="sa-a1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="70" cy="70" r="16"/><path d="M40 130 Q70 92 100 130 Z"/><rect x="560" y="50" width="140" height="70" rx="8"/><rect x="250" y="100" width="220" height="90" rx="10" stroke-width="2.5"/><rect x="225" y="230" width="270" height="56" rx="8" stroke-dasharray="5 4"/><path d="M110 120 L246 140" marker-end="url(#sa-a1)"/><path d="M556 100 L474 130" marker-end="url(#sa-a1)"/><path d="M360 228 L360 194" marker-end="url(#sa-a1)"/></g><g fill="currentColor" font-size="13" text-anchor="middle"><text x="70" y="150" font-weight="700">読み手</text><text x="70" y="166" font-size="11">«person»</text><text x="630" y="76" font-weight="700">LLM・検索</text><text x="630" y="94" font-size="11">«external system»</text><text x="630" y="110" font-size="11">機械が読む</text><text x="360" y="128" font-size="11">«software system»</text><text x="360" y="150" font-weight="700" font-size="15">このサイト</text><text x="360" y="172" font-size="11">公開の HTML（このページの範囲）</text><text x="360" y="254" font-size="11">«external system»　範囲の外</text><text x="360" y="274" font-weight="700">GitHub の repo（Markdown の原稿）</text><text x="178" y="118" font-size="11">読む</text><text x="530" y="140" font-size="11">読む</text><text x="420" y="214" font-size="11">生成して配る</text></g></svg></div><figcaption>図 1　コンテキスト図（C4 の第 1 段）</figcaption></figure>

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 260" role="img" aria-labelledby="sa-k-t sa-k-d" style="display:block;width:100%;min-width:520px;height:auto"><title id="sa-k-t">C4 のコンテナ図</title><desc id="sa-k-d">ソフトウェアシステム「このサイト」の枠の中に、四つのコンテナ。本体（HOME・読み物・概念ページ・棚・翻訳。静的な HTML）、Wiki（Quartz で生成）、三つの探究（cs・as・ks。それぞれ入口と記録の画面を持つ）、blog。本体から Wiki と三つの探究へ「リンク」の矢印。</desc><defs><marker id="sa-a2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="10" y="10" width="700" height="240" rx="12" stroke-dasharray="6 4"/><rect x="30" y="60" width="300" height="150" rx="8" stroke-width="2.5"/><rect x="420" y="40" width="270" height="56" rx="8"/><rect x="420" y="110" width="270" height="56" rx="8"/><rect x="420" y="180" width="270" height="56" rx="8"/><path d="M334 110 L416 72" marker-end="url(#sa-a2)" stroke-dasharray="4 3"/><path d="M334 138 L416 138" marker-end="url(#sa-a2)" stroke-dasharray="4 3"/></g><g fill="currentColor" font-size="12"><text x="24" y="32" font-size="12">«software system» このサイト</text><text x="180" y="86" text-anchor="middle" font-size="11">«container»</text><text x="180" y="110" text-anchor="middle" font-weight="700" font-size="15">本体</text><text x="180" y="134" text-anchor="middle">HOME・読み物・概念ページ</text><text x="180" y="152" text-anchor="middle">ガイド・ノート・棚・翻訳</text><text x="180" y="178" text-anchor="middle" font-size="11">静的な HTML ／ /・/reader/・/translations/</text><text x="555" y="62" text-anchor="middle" font-weight="700">Wiki</text><text x="555" y="82" text-anchor="middle" font-size="11">«container»　Quartz で生成 ／ /wiki/</text><text x="555" y="132" text-anchor="middle" font-weight="700">三つの探究（cs・as・ks）</text><text x="555" y="152" text-anchor="middle" font-size="11">«container»×3　入口と照合の記録の画面</text><text x="555" y="202" text-anchor="middle" font-weight="700">blog</text><text x="555" y="222" text-anchor="middle" font-size="11">«container»　/blog/</text><text x="376" y="84" text-anchor="middle" font-size="11">リンク</text></g></svg></div><figcaption>図 2　コンテナ図（C4 の第 2 段）</figcaption></figure>

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 420" role="img" aria-labelledby="sa-p-t sa-p-d" style="display:block;width:100%;min-width:560px;height:auto"><title id="sa-p-t">本体のコンポーネント図</title><desc id="sa-p-d">上の段に二つの map（HOME と検索の入口、棚とノート集）と、ガイド（concept）。HOME から棚へ、HOME とガイドから下の topic へ「束ねる」の矢印。下の段に topic：概念ページ（concept）、論・調べの読み物（concept）、ノート（concept）。概念ページは、共通の様式（概念ページの部品の決まり）に従う（白抜きの三角の点線）。ガイドは概念ページを引く（«use» の点線）。棚とノート集はノートと読み物を束ねる。翻訳は元のページと同じ型。</desc><defs><marker id="sa-a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10" fill="none" stroke="currentColor"/></marker><marker id="sa-a4" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto"><path d="M0,0L12,6L0,12z" fill="var(--bg, #fff)" stroke="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="20" y="20" width="200" height="70" rx="6"/><rect x="260" y="20" width="200" height="70" rx="6"/><rect x="500" y="20" width="200" height="70" rx="6" stroke-width="2.5"/><rect x="20" y="200" width="200" height="70" rx="6"/><rect x="260" y="200" width="200" height="70" rx="6"/><rect x="500" y="200" width="200" height="70" rx="6"/><rect x="20" y="340" width="200" height="60" rx="6" stroke-dasharray="5 4"/><rect x="420" y="340" width="280" height="60" rx="6" stroke-dasharray="5 4"/><path d="M224 55 L256 55" marker-end="url(#sa-a3)"/><path d="M110 92 L110 196" marker-end="url(#sa-a3)"/><path d="M150 92 L330 196" marker-end="url(#sa-a3)"/><path d="M360 92 L380 196" marker-end="url(#sa-a3)"/><path d="M400 92 L560 196" marker-end="url(#sa-a3)"/><path d="M560 92 L190 196" marker-end="url(#sa-a3)" stroke-dasharray="5 4"/><path d="M640 92 L640 196" marker-end="url(#sa-a3)"/><path d="M120 274 L120 336" marker-end="url(#sa-a4)" stroke-dasharray="5 4"/></g><g fill="currentColor" font-size="12" text-anchor="middle"><text x="120" y="42" font-size="11">«map»</text><text x="120" y="62" font-weight="700" font-size="14">HOME・検索の入口</text><text x="120" y="80" font-size="11">目次</text><text x="360" y="42" font-size="11">«map»</text><text x="360" y="62" font-weight="700" font-size="14">棚・ノート集</text><text x="360" y="80" font-size="11">題材ごとの目次</text><text x="600" y="42" font-size="11">«concept»</text><text x="600" y="62" font-weight="700" font-size="14">ガイド</text><text x="600" y="80" font-size="11">やり方の紹介</text><text x="120" y="222" font-size="11">«concept»</text><text x="120" y="242" font-weight="700" font-size="14">概念ページ</text><text x="120" y="260" font-size="11">一つの語を定義する</text><text x="360" y="222" font-size="11">«concept»</text><text x="360" y="242" font-weight="700" font-size="14">論・調べの読み物</text><text x="360" y="260" font-size="11">論と、調べた結果</text><text x="600" y="222" font-size="11">«concept»</text><text x="600" y="242" font-weight="700" font-size="14">ノート</text><text x="600" y="260" font-size="11">具体的なやり方</text><text x="120" y="364" font-size="11">決まり</text><text x="120" y="384" font-weight="700">概念ページの様式</text><text x="560" y="364" font-size="11">写し（どの種類にもある）</text><text x="560" y="384" font-weight="700">翻訳（-en・対訳）＝元と同じ型</text><text x="470" y="128" font-size="11">«use» 引く</text><text x="240" y="48" font-size="11">束ねる</text><text x="160" y="320" font-size="11" text-anchor="start">従う</text></g></svg></div><figcaption>図 3　本体のコンポーネント図（C4 の第 3 段。記号は UML）</figcaption></figure>

<details><summary>図の記号の読み方</summary>

<div class="tablefit cols-2"><table>
<thead><tr><th>記号</th><th>意味</th></tr></thead>
<tbody>
<tr><td>実線の矢印</td><td>束ねる（DITA の map が topic を参照する）</td></tr>
<tr><td>点線の矢印・«use»</td><td>引く（ページの中のリンクで、別のページに頼る）</td></tr>
<tr><td>点線と白抜きの三角</td><td>従う（共通の様式を実装する。UML の実現）</td></tr>
<tr><td>«…»</td><td>UML のステレオタイプ（型の印）。ここでは DITA の型の名を付けた</td></tr>
<tr><td>点線の箱</td><td>ページの種類ではなく、決まりや写し</td></tr>
</tbody>
</table></div>

</details>

<div class="tablefit ks-stack"><table>
<thead><tr><th>ページの種類</th><th>DITA</th><th>schema.org</th></tr></thead>
<tbody>
<tr><td>HOME・検索の入口</td><td>map</td><td>CollectionPage</td></tr>
<tr><td>棚・ノート集</td><td>map</td><td>CollectionPage</td></tr>
<tr><td>ガイド</td><td>concept</td><td>Article</td></tr>
<tr><td>概念ページ</td><td>concept</td><td>Article（mainEntity に DefinedTerm。集まりは DefinedTermSet）</td></tr>
<tr><td>論・調べの読み物</td><td>concept</td><td>Article</td></tr>
<tr><td>ノート</td><td>concept</td><td>Article</td></tr>
<tr><td>翻訳</td><td>元と同じ</td><td>元と同じ型</td></tr>
</tbody>
</table></div>

DefinedTerm は、語そのものを表す型で、記事の型（CreativeWork）ではありません。書いた人や更新日を持てないので、概念ページは Article とし、ページが定義する語を mainEntity の DefinedTerm に置きます。検索の入口のうち、Love駆動開発はガイド、概論は論の読み物として、それぞれの種類の型を持ちます。種類の表に無い「このサイトについて」は AboutPage です。

ページの種類はクラスに、一枚一枚のページはインスタンスにたとえられます。たとえとして合うのは、次の表の所までです。

<div class="tablefit cols-2"><table>
<thead><tr><th>UML の語</th><th>このサイトで当たるもの</th></tr></thead>
<tbody>
<tr><td>クラス</td><td>ページの種類（上の種類の表の一行）</td></tr>
<tr><td>インスタンス</td><td>一枚のページ（<a href="debt.html">負債とは</a> など）</td></tr>
<tr><td>インタフェースの実現</td><td>概念ページが、概念ページの様式に従うこと（図 3 の白抜きの三角）</td></tr>
<tr><td>使う関係（«use»）</td><td>ガイドが概念ページを引くこと（図 3 の «use» の点線）</td></tr>
</tbody>
</table></div>

<div class="tablefit cols-2"><table>
<thead><tr><th>語</th><th>意味</th></tr></thead>
<tbody>
<tr><td>C4 モデル</td><td>図を、細かさの段（コンテキスト・コンテナ・コンポーネント・コード）で描き分ける方法</td></tr>
<tr><td>Container（C4）</td><td>動いているコードか、置かれたデータを囲む、実行時の境界。このサイトでは本体・Wiki・三つの探究・blog</td></tr>
<tr><td>DITA</td><td>技術文書を、型のある単位（topic）に分けて書く、OASIS の標準</td></tr>
<tr><td>concept・map（DITA）</td><td>理解のための背景を述べる topic・topic を指して束ねる文書（中身を持たない）</td></tr>
<tr><td>UML</td><td>図の記号の標準。«…» は型の印（ステレオタイプ）</td></tr>
<tr><td>schema.org</td><td>検索と LLM が読む、型の語彙</td></tr>
</tbody>
</table></div>

</details>

## 気になっていること

<!--OPEN-->

- 種類と、機械向けの記述の型は、ページを足すたびに手で合わせている。ずれうる。
- 図は手で描いている。ページが増えると、実物とずれうる。
- Markdown の原稿の側（LLM が読む側）の図が、まだ無い。

<details><summary>出典</summary>

出典：Simon Brown「C4 model」の[記号のページ](https://c4model.com/diagrams/notation)（「The C4 model is notation independent」）と[Container のページ](https://c4model.com/abstractions/container)（「A container is essentially a runtime boundary around some code that is being executed or some data that is being stored.」）と[FAQ](https://c4model.com/faq)（静的な HTML を返すサーバー側の web アプリは一つの container）／OMG「[Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1/PDF)」（2017。ステレオタイプは §12.4.9、使用の依存 «use» は §7.7.3、実現は §10.5.6 を確認）／OASIS「[DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02](https://docs.oasis-open.org/dita/dita/v1.3/dita-v1.3-part3-all-inclusive.html)」（2018。concept は §3.10.1.1 の「answers the question "what is?"」、task は §3.10.2.1 の「A task answers the question of "how to?" by telling the user precisely what to do and the order in which to do it.」、map は §2.2.2.1 の「DITA maps are documents that organize topics and other resources into structured collections of information.」）／schema.org の [CollectionPage](https://schema.org/CollectionPage)・[TechArticle](https://schema.org/TechArticle)・[DefinedTerm](https://schema.org/DefinedTerm)・[DefinedTermSet](https://schema.org/DefinedTermSet)・[Article](https://schema.org/Article) の各ページ（V30.1 で確認）。日本語は Claude の訳

</details>
