# サイトのアーキテクチャ

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">このページ</span>このサイトの公開ページを、ファイルの集まりとして説明する設計書です。中身の解説はしません。節立ては arc42 の 12 の節に、図は C4 モデルの段に、ページの種類は OASIS DITA の型に従います。範囲は人が読む HTML の側だけで、GitHub の Markdown の原稿（LLM が読む側）は、あとで別の図にします。</p>

<details><summary>このページが従う標準</summary>

<div class="tablefit cols-3"><table>
<thead><tr><th>何を決めるか</th><th>標準</th><th>このページで使う所</th></tr></thead>
<tbody>
<tr><td>設計書の節立て</td><td>arc42</td><td>12 の節（下の 1〜12）</td></tr>
<tr><td>図の細かさの段</td><td>C4 モデル</td><td>コンテキスト図（3 節）・コンテナ図（5.1）・コンポーネント図（5.2）</td></tr>
<tr><td>図の記号</td><td>UML 2.5.1</td><td>箱・矢印・«…» の印（ステレオタイプ）</td></tr>
<tr><td>ページの種類</td><td>OASIS DITA 1.3</td><td>concept・task・map ほか（5.2）</td></tr>
<tr><td>機械が読む型</td><td>schema.org</td><td>種類ごとの型（5.3）</td></tr>
</tbody>
</table></div>

</details>

## 1. 目的と目標（Introduction and Goals）

<!--OPEN-->

- **目的**：公開ページの種類と、種類どうしの関係を、一枚ずつの図で示す。
- **読み手**：IT の設計書に慣れた人。このサイトを読み込ませる LLM と検索。

<div class="tablefit cols-2"><table>
<thead><tr><th>関係者</th><th>知りたいこと</th></tr></thead>
<tbody>
<tr><td>読み手（人）</td><td>どこから読み、どう辿るか</td></tr>
<tr><td>LLM・検索</td><td>ページの型と、ページどうしの関係</td></tr>
<tr><td>書き手（pjdhiro と Claude）</td><td>新しいページを、どの種類として置くか</td></tr>
</tbody>
</table></div>

## 2. 制約（Constraints）

<!--OPEN-->

- 静的なサイト。GitHub Pages で配る。
- 公開ページは**生成物**。正本は repo の Markdown と JSON で、スクリプトが HTML を作る。
- repo は公開。入れる前に、公開前の点検を通す。
- 公開ページに書く出典は、一件ごとに原典へのリンクを張る。

## 3. 文脈と範囲（Context and Scope）

<!--OPEN-->

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 300" role="img" aria-labelledby="sa-c-t sa-c-d" style="display:block;width:100%;min-width:520px;height:auto"><title id="sa-c-t">C4 のコンテキスト図</title><desc id="sa-c-d">中央にソフトウェアシステム「このサイト（公開の HTML）」。左から人の読み手が読む矢印、右上から LLM・検索が読む矢印が入る。下に外のシステム「GitHub の repo（Markdown の原稿）」があり、そこからこのサイトへ「生成して配る」の矢印。repo は点線で、このページの範囲の外。</desc><defs><marker id="sa-a1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="70" cy="70" r="16"/><path d="M40 130 Q70 92 100 130 Z"/><rect x="560" y="50" width="140" height="70" rx="8"/><rect x="250" y="100" width="220" height="90" rx="10" stroke-width="2.5"/><rect x="225" y="230" width="270" height="56" rx="8" stroke-dasharray="5 4"/><path d="M110 120 L246 140" marker-end="url(#sa-a1)"/><path d="M556 100 L474 130" marker-end="url(#sa-a1)"/><path d="M360 228 L360 194" marker-end="url(#sa-a1)"/></g><g fill="currentColor" font-size="13" text-anchor="middle"><text x="70" y="150" font-weight="700">読み手</text><text x="70" y="166" font-size="11">«person»</text><text x="630" y="76" font-weight="700">LLM・検索</text><text x="630" y="94" font-size="11">«external system»</text><text x="630" y="110" font-size="11">機械が読む</text><text x="360" y="128" font-size="11">«software system»</text><text x="360" y="150" font-weight="700" font-size="15">このサイト</text><text x="360" y="172" font-size="11">公開の HTML（このページの範囲）</text><text x="360" y="254" font-size="11">«external system»　範囲の外</text><text x="360" y="274" font-weight="700">GitHub の repo（Markdown の原稿）</text><text x="178" y="118" font-size="11">読む</text><text x="530" y="140" font-size="11">読む</text><text x="420" y="214" font-size="11">生成して配る</text></g></svg></div><figcaption>図 1　コンテキスト図（C4 の第 1 段）</figcaption></figure>

- **範囲**：公開の HTML。
- **範囲の外**：repo の Markdown・JSON・規約（LLM が読む側）。別の図にする。

## 4. 解決の方針（Solution Strategy）

<!--OPEN-->

<div class="tablefit cols-2"><table>
<thead><tr><th>方針</th><th>中身</th></tr></thead>
<tbody>
<tr><td>種類で分ける</td><td>ページを DITA の型で分ける。種類ごとに組み方を決める</td></tr>
<tr><td>原稿から作る</td><td>Markdown の原稿とテンプレートから、スクリプトで HTML を作る</td></tr>
<tr><td>束ねて辿らせる</td><td>目次のページ（map）が、読み物（topic）を束ねる</td></tr>
<tr><td>機械にも読ませる</td><td>各ページに schema.org の記述と、LLM 向けの要約を置く</td></tr>
</tbody>
</table></div>

## 5. 部品の構成（Building Block View）

<!--OPEN-->

### 5.1 コンテナ（C4 の第 2 段）

C4 の Container は、実行時の境界です。静的なサイトの中のページは、それぞれ別の Container にはなりません。別に組まれて置かれる単位が、Container です。

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 260" role="img" aria-labelledby="sa-k-t sa-k-d" style="display:block;width:100%;min-width:520px;height:auto"><title id="sa-k-t">C4 のコンテナ図</title><desc id="sa-k-d">ソフトウェアシステム「このサイト」の枠の中に、四つのコンテナ。本体（HOME・読み物・概念ページ・棚・翻訳。静的な HTML）、Wiki（Quartz で生成）、三つの探究（cs・as・ks。それぞれ入口と記録の画面を持つ）、blog。本体から Wiki と三つの探究へ「リンク」の矢印。</desc><defs><marker id="sa-a2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="10" y="10" width="700" height="240" rx="12" stroke-dasharray="6 4"/><rect x="30" y="60" width="300" height="150" rx="8" stroke-width="2.5"/><rect x="420" y="40" width="270" height="56" rx="8"/><rect x="420" y="110" width="270" height="56" rx="8"/><rect x="420" y="180" width="270" height="56" rx="8"/><path d="M334 110 L416 72" marker-end="url(#sa-a2)" stroke-dasharray="4 3"/><path d="M334 138 L416 138" marker-end="url(#sa-a2)" stroke-dasharray="4 3"/></g><g fill="currentColor" font-size="12"><text x="24" y="32" font-size="12">«software system» このサイト</text><text x="180" y="86" text-anchor="middle" font-size="11">«container»</text><text x="180" y="110" text-anchor="middle" font-weight="700" font-size="15">本体</text><text x="180" y="134" text-anchor="middle">HOME・読み物・概念ページ</text><text x="180" y="152" text-anchor="middle">ガイド・ノート・棚・翻訳</text><text x="180" y="178" text-anchor="middle" font-size="11">静的な HTML ／ /・/reader/・/translations/</text><text x="555" y="62" text-anchor="middle" font-weight="700">Wiki</text><text x="555" y="82" text-anchor="middle" font-size="11">«container»　Quartz で生成 ／ /wiki/</text><text x="555" y="132" text-anchor="middle" font-weight="700">三つの探究（cs・as・ks）</text><text x="555" y="152" text-anchor="middle" font-size="11">«container»×3　入口と照合の記録の画面</text><text x="555" y="202" text-anchor="middle" font-weight="700">blog</text><text x="555" y="222" text-anchor="middle" font-size="11">«container»　/blog/</text><text x="376" y="84" text-anchor="middle" font-size="11">リンク</text></g></svg></div><figcaption>図 2　コンテナ図（C4 の第 2 段）</figcaption></figure>

### 5.2 本体の中のページの種類（C4 の第 3 段）

本体の中を、ページの種類で分けます。«…» の印は、DITA の型の名です。

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 420" role="img" aria-labelledby="sa-p-t sa-p-d" style="display:block;width:100%;min-width:560px;height:auto"><title id="sa-p-t">本体のコンポーネント図</title><desc id="sa-p-d">上の段に三つの map：HOME と検索の入口、棚とノート集、ガイド。HOME から棚へ、HOME とガイドから下の topic へ「束ねる」の矢印。下の段に topic：概念ページ（concept）、論・調べの読み物（concept）、ノート（task）。概念ページは、共通の様式（概念ページの部品の決まり）に従う（白抜きの三角の点線）。ガイドは概念ページを引く（«use» の点線）。棚とノート集はノートと読み物を束ねる。翻訳は元のページと同じ型。</desc><defs><marker id="sa-a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10" fill="none" stroke="currentColor"/></marker><marker id="sa-a4" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto"><path d="M0,0L12,6L0,12z" fill="var(--bg, #fff)" stroke="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="20" y="20" width="200" height="70" rx="6"/><rect x="260" y="20" width="200" height="70" rx="6"/><rect x="500" y="20" width="200" height="70" rx="6" stroke-width="2.5"/><rect x="20" y="200" width="200" height="70" rx="6"/><rect x="260" y="200" width="200" height="70" rx="6"/><rect x="500" y="200" width="200" height="70" rx="6"/><rect x="20" y="340" width="200" height="60" rx="6" stroke-dasharray="5 4"/><rect x="420" y="340" width="280" height="60" rx="6" stroke-dasharray="5 4"/><path d="M224 55 L256 55" marker-end="url(#sa-a3)"/><path d="M110 92 L110 196" marker-end="url(#sa-a3)"/><path d="M150 92 L330 196" marker-end="url(#sa-a3)"/><path d="M360 92 L380 196" marker-end="url(#sa-a3)"/><path d="M400 92 L560 196" marker-end="url(#sa-a3)"/><path d="M560 92 L190 196" marker-end="url(#sa-a3)" stroke-dasharray="5 4"/><path d="M640 92 L640 196" marker-end="url(#sa-a3)"/><path d="M120 274 L120 336" marker-end="url(#sa-a4)" stroke-dasharray="5 4"/></g><g fill="currentColor" font-size="12" text-anchor="middle"><text x="120" y="42" font-size="11">«map»</text><text x="120" y="62" font-weight="700" font-size="14">HOME・検索の入口</text><text x="120" y="80" font-size="11">目次</text><text x="360" y="42" font-size="11">«map»</text><text x="360" y="62" font-weight="700" font-size="14">棚・ノート集</text><text x="360" y="80" font-size="11">題材ごとの目次</text><text x="600" y="42" font-size="11">«map»</text><text x="600" y="62" font-weight="700" font-size="14">ガイド</text><text x="600" y="80" font-size="11">やり方の紹介</text><text x="120" y="222" font-size="11">«concept»</text><text x="120" y="242" font-weight="700" font-size="14">概念ページ</text><text x="120" y="260" font-size="11">一つの語を定義する</text><text x="360" y="222" font-size="11">«concept»</text><text x="360" y="242" font-weight="700" font-size="14">論・調べの読み物</text><text x="360" y="260" font-size="11">論と、調べた結果</text><text x="600" y="222" font-size="11">«task»</text><text x="600" y="242" font-weight="700" font-size="14">ノート</text><text x="600" y="260" font-size="11">具体の手順</text><text x="120" y="364" font-size="11">決まり</text><text x="120" y="384" font-weight="700">概念ページの様式</text><text x="560" y="364" font-size="11">写し（どの種類にもある）</text><text x="560" y="384" font-weight="700">翻訳（-en・対訳）＝元と同じ型</text><text x="470" y="128" font-size="11">«use» 引く</text><text x="240" y="48" font-size="11">束ねる</text><text x="160" y="320" font-size="11" text-anchor="start">従う</text></g></svg></div><figcaption>図 3　本体のコンポーネント図（C4 の第 3 段。記号は UML）</figcaption></figure>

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

### 5.3 種類ごとの一枚

<div class="tablefit ks-stack"><table>
<thead><tr><th>ページの種類</th><th>DITA</th><th>役目</th><th>schema.org</th><th>見本</th></tr></thead>
<tbody>
<tr><td>HOME・検索の入口</td><td>map</td><td>全体の目次</td><td>CollectionPage</td><td><a href="../index.html">HOME</a></td></tr>
<tr><td>棚・ノート集</td><td>map</td><td>題材ごとの目次</td><td>CollectionPage</td><td><a href="shelf-ai-collab.html">AI協働のやり方 ノート集</a></td></tr>
<tr><td>ガイド</td><td>map（concept と task を束ねる）</td><td>やり方の紹介。多くの概念ページを引く</td><td>TechArticle</td><td><a href="psyche-asis.html">心の現状分析手法（私の場合）</a></td></tr>
<tr><td>概念ページ</td><td>concept</td><td>一つの語を定義する。46 本が同じ様式</td><td>Article（mainEntity に DefinedTerm。集まりは DefinedTermSet）</td><td><a href="debt.html">負債とは</a></td></tr>
<tr><td>論・調べの読み物</td><td>concept</td><td>論と、調べた結果</td><td>Article</td><td><a href="julia-potential.html">起業家の漸化式と、ジュリア集合</a></td></tr>
<tr><td>ノート</td><td>task</td><td>具体の手順。書き換え続ける</td><td>TechArticle</td><td><a href="ai-kabeuchi.html">AI 壁打ちを調査に使う</a></td></tr>
<tr><td>翻訳</td><td>元と同じ</td><td>英語版・論文の対訳</td><td>元と同じ型</td><td><a href="shelf-translations.html">翻訳の棚</a></td></tr>
</tbody>
</table></div>

DefinedTerm は、語そのものを表す型で、記事の型（CreativeWork）ではありません。書いた人や更新日を持てないので、概念ページは Article とし、ページが定義する語を mainEntity の DefinedTerm に置きます。検索の入口のうち、Love駆動開発はガイド、概論は論の読み物として、それぞれの種類の型を持ちます。種類の表に無い「このサイトについて」は AboutPage です。

### 5.4 クラス図で書くと

5.3 の表を、UML のクラス図で書き直したものです。ページの種類を一つのクラスにし、名前の区画の上に DITA の型をステレオタイプ（«…»）として付けます。属性の区画には schema.org の型を書きます。図 3 と同じく、白抜きの三角の点線はインタフェースの実現、«use» の点線は使う関係です。

<figure class="glow-card reader-figure sa-fig"><div style="overflow-x:auto"><svg viewBox="0 0 720 420" role="img" aria-labelledby="sa-u-t sa-u-d" style="display:block;width:100%;min-width:560px;height:auto"><title id="sa-u-t">ページの種類の UML クラス図</title><desc id="sa-u-d">六つのクラス。上の段は «map» の HOME・検索の入口（schema.org は CollectionPage）、棚・ノート集（CollectionPage）、ガイド（TechArticle）。下の段は «concept» の概念ページ（Article。mainEntity は DefinedTerm）、論・調べの読み物（Article）、«task» のノート（TechArticle）。概念ページは «interface» 概念ページの様式を実現する（白抜きの三角の点線）。ガイドは概念ページを使う（«use» の点線）。コメントの箱：どの種類にもある部品は、クラスの属性に書かず、8 節に置く。</desc><defs><marker id="sa-a5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10" fill="none" stroke="currentColor"/></marker><marker id="sa-a6" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="11" markerHeight="11" orient="auto"><path d="M0,0L12,6L0,12z" fill="var(--bg, #fff)" stroke="currentColor"/></marker></defs><g fill="none" stroke="currentColor" stroke-width="1.5"><rect x="20" y="20" width="200" height="86"/><path d="M20 66 L220 66"/><rect x="260" y="20" width="200" height="86"/><path d="M260 66 L460 66"/><rect x="500" y="20" width="200" height="86"/><path d="M500 66 L700 66"/><rect x="20" y="190" width="200" height="86"/><path d="M20 236 L220 236"/><rect x="260" y="190" width="200" height="86"/><path d="M260 236 L460 236"/><rect x="500" y="190" width="200" height="86"/><path d="M500 236 L700 236"/><rect x="20" y="350" width="200" height="56"/><path d="M120 280 L120 346" marker-end="url(#sa-a6)" stroke-dasharray="5 4"/><path d="M540 108 L200 186" marker-end="url(#sa-a5)" stroke-dasharray="5 4"/><path d="M300 340 L686 340 L700 354 L700 406 L300 406 Z M686 340 L686 354 L700 354"/></g><g fill="currentColor" font-size="12" text-anchor="middle"><text x="120" y="38" font-size="11">«map»</text><text x="120" y="56" font-weight="700" font-size="14">HOME・検索の入口</text><text x="30" y="90" font-size="11" text-anchor="start">schema.org = CollectionPage</text><text x="360" y="38" font-size="11">«map»</text><text x="360" y="56" font-weight="700" font-size="14">棚・ノート集</text><text x="270" y="90" font-size="11" text-anchor="start">schema.org = CollectionPage</text><text x="600" y="38" font-size="11">«map»</text><text x="600" y="56" font-weight="700" font-size="14">ガイド</text><text x="510" y="90" font-size="11" text-anchor="start">schema.org = TechArticle</text><text x="120" y="208" font-size="11">«concept»</text><text x="120" y="226" font-weight="700" font-size="14">概念ページ</text><text x="30" y="260" font-size="11" text-anchor="start">schema.org = Article</text><text x="360" y="208" font-size="11">«concept»</text><text x="360" y="226" font-weight="700" font-size="14">論・調べの読み物</text><text x="270" y="260" font-size="11" text-anchor="start">schema.org = Article</text><text x="600" y="208" font-size="11">«task»</text><text x="600" y="226" font-weight="700" font-size="14">ノート</text><text x="510" y="260" font-size="11" text-anchor="start">schema.org = TechArticle</text><text x="30" y="272" font-size="11" text-anchor="start">mainEntity = DefinedTerm</text><text x="120" y="370" font-size="11">«interface»</text><text x="120" y="390" font-weight="700" font-size="14">概念ページの様式</text><text x="400" y="134" font-size="11">«use»</text><text x="310" y="364" font-size="11" text-anchor="start">どの種類にもある部品（頭の断り・状態・最終レビュー・</text><text x="310" y="382" font-size="11" text-anchor="start">LLM 向けの要約）は、クラスの属性に書かず、</text><text x="310" y="400" font-size="11" text-anchor="start">8 節（arc42 の横断的な概念）に置く</text></g></svg></div><figcaption>図 4　ページの種類のクラス図（UML 2.5.1 の記法）</figcaption></figure>

<div class="tablefit cols-2"><table>
<thead><tr><th>標準の語</th><th>このサイトで当たるもの</th></tr></thead>
<tbody>
<tr><td>クラス（UML の Class）</td><td>ページの種類（5.3 の表の一行）</td></tr>
<tr><td>属性（Class の区画）</td><td>schema.org の型と、概念ページの mainEntity</td></tr>
<tr><td>ステレオタイプ（UML の Stereotype）</td><td>DITA の型（map・concept・task）</td></tr>
<tr><td>インタフェースの実現（UML の InterfaceRealization）</td><td>概念ページが、概念ページの様式に従うこと</td></tr>
<tr><td>使う関係（UML の Usage «use»）</td><td>ガイドが概念ページを引くこと</td></tr>
<tr><td>コメント（UML の Comment）</td><td>図に添える断り書き</td></tr>
<tr><td>横断的な概念（arc42 の 8 節）</td><td>どの種類にもある部品</td></tr>
</tbody>
</table></div>

この図には、クラスどうしの継承の線を引いていません。このサイトには、種類ごとの定義にあたるファイルがありません。テンプレートはページごとに一つずつあり、種類ごとの決まりは、規約の文書と、テンプレートに写した部品で守っています。どの種類にもある部品も、親のクラスとして描かず、8 節に横断的な概念として置きます（11 節）。

## 6. 動き（Runtime View）

<!--OPEN-->

読み手のよくある辿り方です。

1. HOME（map）で題材を選ぶ。
2. ガイド（map）で、やり方の全体を読む。
3. 分からない語は、概念ページ（concept）へ。
4. 手を動かすときは、ノート（task）へ。

LLM は、各ページの頭の要約と schema.org の記述を読み、「正本：GitHub の原稿」から Markdown へ進めます。

## 7. 配置（Deployment View）

<!--OPEN-->

<div class="tablefit cols-2"><table>
<thead><tr><th>段</th><th>中身</th></tr></thead>
<tbody>
<tr><td>作る</td><td>repo の main に入ると、GitHub Actions が動く。Wiki は Quartz で組む</td></tr>
<tr><td>置く</td><td>本体・Wiki・cs・as・ks・blog を一つにまとめ、GitHub Pages に置く</td></tr>
<tr><td>URL</td><td><code>/</code>（HOME）・<code>/reader/</code>・<code>/translations/</code>・<code>/wiki/</code>・<code>/cs/</code>・<code>/as/</code>・<code>/ks/</code>・<code>/blog/</code></td></tr>
</tbody>
</table></div>

## 8. 横断する考え方（Crosscutting Concepts）

<!--OPEN-->

どの種類のページにも、同じ部品があります。

<div class="tablefit cols-2"><table>
<thead><tr><th>部品</th><th>中身</th></tr></thead>
<tbody>
<tr><td>頭の断り</td><td>誰が書いたか・最終更新・状態・正本へのリンク</td></tr>
<tr><td>状態</td><td>工事中のページは、検索に出さない（noindex）</td></tr>
<tr><td>最終レビュー</td><td>誰が、どの版をレビューしたか</td></tr>
<tr><td>LLM 向けの要約</td><td>画面には出さず、機械にだけ渡す</td></tr>
<tr><td>schema.org の記述</td><td>ページの型・書いた人・更新日</td></tr>
<tr><td>出典のリンク</td><td>出典は一件ごとに原典へ</td></tr>
</tbody>
</table></div>

## 9. 決めたこと（Architectural Decisions）

<!--OPEN-->

<div class="tablefit cols-2"><table>
<thead><tr><th>決めたこと</th><th>理由</th></tr></thead>
<tbody>
<tr><td>ページの種類は DITA の型で分ける</td><td>標準団体（OASIS）の標準で、本文を無料で読める</td></tr>
<tr><td>全体の図は C4、記号は UML</td><td>C4 は記号を決めないので、記号は UML で補う</td></tr>
<tr><td>節立ては arc42 の 12 の節</td><td>無料で読める設計書のひな形</td></tr>
</tbody>
</table></div>

## 10. 品質（Quality Requirements）

<!--OPEN-->

- 出典は、原典へのリンクで確かめられる。
- 公開の前に、点検の表と自動の検査を通す。
- 工事中と仕上がったページを、頭の「状態」で分ける。

## 11. 危険と技術的負債（Risks and Technical Debt）

<!--OPEN-->

- schema.org の型は、ページの種類の表を見て、テンプレートごとに手で書いている。新しいページを足すときに、種類と型がずれうる。
- この図は手で描いている。ページが増えると、実物とずれうる。
- Markdown の原稿の側（LLM が読む側）の図が、まだ無い。

## 12. 用語集（Glossary）

<!--OPEN-->

<div class="tablefit cols-2"><table>
<thead><tr><th>語</th><th>意味</th></tr></thead>
<tbody>
<tr><td>arc42</td><td>設計書のひな形。12 の節でできている</td></tr>
<tr><td>C4 モデル</td><td>図を、細かさの段（コンテキスト・コンテナ・コンポーネント・コード）で描き分ける方法</td></tr>
<tr><td>Container（C4）</td><td>動いているコードか、置かれたデータを囲む、実行時の境界</td></tr>
<tr><td>DITA</td><td>技術文書を、型のある単位（topic）に分けて書く、OASIS の標準</td></tr>
<tr><td>concept（DITA）</td><td>「〜とは何か」に答える topic</td></tr>
<tr><td>task（DITA）</td><td>「どうするか」に、何をどの順でするかで答える topic</td></tr>
<tr><td>map（DITA）</td><td>topic を束ねて、構造のある集まりにする文書</td></tr>
<tr><td>UML</td><td>図の記号の標準</td></tr>
<tr><td>ステレオタイプ（UML）</td><td>箱に付ける «…» の型の印</td></tr>
<tr><td>schema.org</td><td>検索と LLM が読む、型の語彙</td></tr>
</tbody>
</table></div>

<details><summary>出典</summary>

出典：arc42（Gernot Starke・Peter Hruschka）の[ひな形の概要](https://arc42.org/overview)と[第 5 節 Building Block View](https://docs.arc42.org/section-5/)（12 の節の名と、第 5 節の「The building block view shows the static decomposition of the system into building blocks」を確認。[CC BY-SA 4.0](https://arc42.org/license)）／Simon Brown「C4 model」の[記号のページ](https://c4model.com/diagrams/notation)（「The C4 model is notation independent」）と[Container のページ](https://c4model.com/abstractions/container)（「A container is essentially a runtime boundary around some code that is being executed or some data that is being stored.」）と[FAQ](https://c4model.com/faq)（静的な HTML を返すサーバー側の web アプリは一つの container）／OMG「[Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1/PDF)」（2017。ステレオタイプは §12.4.9、使用の依存 «use» は §7.7.3、実現は §10.5.6 を確認）／OASIS「[DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02](https://docs.oasis-open.org/dita/dita/v1.3/dita-v1.3-part3-all-inclusive.html)」（2018。concept は §3.10.1.1 の「answers the question "what is?"」、task は §3.10.2.1 の「A task answers the question of "how to?" by telling the user precisely what to do and the order in which to do it.」、map は §2.2.2.1 の「DITA maps are documents that organize topics and other resources into structured collections of information.」）／schema.org の [CollectionPage](https://schema.org/CollectionPage)・[TechArticle](https://schema.org/TechArticle)・[DefinedTerm](https://schema.org/DefinedTerm)・[DefinedTermSet](https://schema.org/DefinedTermSet)・[Article](https://schema.org/Article) の各ページ（V30.1 で確認）。日本語は Claude の訳

</details>
