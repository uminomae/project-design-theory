# このサイトをゲームワールドモデルで読む

<!-- 工事中（2026-12-19）。reader/site-game-world.html に組み立てる（noindex）。種類はアダプタ（adapter）。「このサイトのページの種類」の章を、言葉を変えずに移した（設計書 §8.3 の組み直しの手順・三枚目）。図の向きの語（「上の」）だけ、元のページの名に替えた。 -->

<div class="reader-lead glow-card" id="site-game-world-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、Claude が自分で、pjdhiro の言うゲームワールドモデルとこのサイトのページの種類をつなぎ、種類の名をこの世界の設定資料の名に読み替えています。</p>
<p>問い：このサイトを、この世界の設定資料として読むと、ページの種類は何と呼べるのでしょうか。</p>
<p>今のところの答え：目次は世界地図、やり方は攻略法、ライブラリは世界の仕様のように、どの種類にも設定資料の名が当たります。</p>
<p>骨格：ゲームワールドモデルという読みを置き、種類の名を置き換えた図と、置き換えの辞書の表を並べます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトを、ゲームワールドモデル（この世界の設定資料）として読むと、ページの種類は何と呼べるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>前の世界の記憶なしに生まれた人が、この世界の仕組みを手探りで知っていくための設定資料として読むと、目次は世界地図、やり方は攻略法、ライブラリは世界の仕様、記録はプレイの記録に当たります。サイトの題材（心や感情の信号処理など）は、その世界の物理法則やステータスの仕様に当たります。このたとえは、世界に住む人が仕様を読む側から見たもので、ページがどう作られ、どこに置かれるかまでは言っていません。</p>
</div>

## ゲームワールドモデルで読む

<!--OPEN-->

pjdhiro は、この repo を、ゲームワールドモデルとも読みます。この名前は pjdhiro の言葉で、説明と下の辞書は Claude の読みです。前の世界の記憶なしに生まれた人が、この世界の仕組みを手探りで知っていくための、世界の設定資料として読みます。サイトの題材（心や感情の信号処理など）が、その世界の物理法則やステータスの仕様に当たります。このたとえは、世界に住む人が仕様を読む側から見たもので、ページがどう作られ、どこに置かれるか（「[C4 で見る：何が何に入り、どこで動くか](site-c4.html)」と「[UML で見る：論の概念と、ファイルと使われ方](site-uml.html)」の図）までは言っていません。

<details id="sa-i-gw" data-peek hidden><summary>ゲームワールドモデルの図の読み方</summary>

「ナレッジタイプ：ページをコードの部品にたとえる」のナレッジタイプの図の箱の名前を、下の表で置き換えただけの図です。形・数・説明の文は、元の図と同じです。[ ] の右は、置き換える前のページの種類です。表に無い本体・外・種類の外は、元の名前のままです。

</details>

<p><b>ゲームワールドモデルの図</b> <a class="info-i" href="#sa-i-gw" aria-label="ゲームワールドモデルの図の読み方について"></a></p>

<!-- grimoire-figure-world:start -->
<div><figure data-zoom data-zoom-title="ゲームワールドモデルの図"><svg viewBox="0 0 960 665" role="img" aria-label="ナレッジタイプの図の箱の名前を、ゲームワールドモデルでの名前に置き換えた図。説明は世界の案内・設計の文書は設定資料の編集方針・道具はステータス画面・目次は世界地図・やり方は攻略法・ライブラリは世界の仕様・標準は広く知られた仕様・自作は書き手が見つけた仕様・外部はほかの調べ手の仕様書・アダプタは仕様の読み替え表・テストコードは読み違いの確かめ・記録はプレイの記録" xmlns="http://www.w3.org/2000/svg" style="max-width:100%;height:auto;color:inherit;font-family:inherit"><defs><marker id="ahKW" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs><text x="30" y="34" text-anchor="start" font-size="12" fill="currentColor" font-weight="700">層 1　置き場：サイトのどの部分か</text><rect x="30.0" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="101.0" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">世界の案内　2</text><text x="101.0" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[readme]　説明</text><rect x="181.6" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="252.6" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">設定資料の編集方針　12</text><text x="252.6" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[docs]　設計の文書</text><rect x="333.2" y="44" width="142" height="48" rx="6" style="fill:var(--gold)" fill-opacity=".14" stroke="currentColor" stroke-width="2.2"/><text x="404.2" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">本体　138</text><text x="404.2" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[src]　src/</text><rect x="484.8" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="555.8" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">原典　29</text><text x="555.8" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[vendor]　vendor/</text><rect x="636.4" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="707.4" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">ステータス画面　1</text><text x="707.4" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[bin]　道具</text><rect x="788.0" y="44" width="142" height="48" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4" stroke-dasharray="6 4"/><text x="859.0" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">外　30</text><text x="859.0" y="80" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[outside]　転送</text><text x="30" y="130" text-anchor="start" font-size="12" fill="currentColor" font-weight="700">層 2　働き：その置き場の中で、何をするか（数は、どの置き場のページも入れた計）</text><rect x="355" y="142" width="250" height="66" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="480.0" y="162" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">世界地図　20</text><text x="480.0" y="178" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[map]　目次</text><text x="480.0" y="194" text-anchor="middle" font-size="11" fill="currentColor">中の部品をまとめて見せる窓口</text><rect x="355" y="248" width="250" height="66" rx="6" style="fill:var(--gold)" fill-opacity=".14" stroke="currentColor" stroke-width="2.2"/><text x="480.0" y="268" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">攻略法　9</text><text x="480.0" y="284" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[proc]　やり方</text><text x="480.0" y="300" text-anchor="middle" font-size="11" fill="currentColor">手順が書いてある</text><path d="M480,208 L480,246" fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahKW)"/><text x="520" y="232" text-anchor="middle" font-size="10" fill="currentColor">案内する</text><path d="M480,314 L480,346" fill="none" stroke="currentColor" stroke-width="1.2" marker-end="url(#ahKW)"/><text x="505" y="334" text-anchor="middle" font-size="10" fill="currentColor">呼ぶ</text><rect x="30" y="350" width="900" height="150" rx="10" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="3 3"/><text x="50" y="370" text-anchor="start" font-size="12" fill="currentColor" font-weight="700">世界の仕様　132（語の意味を書く。手順は書かない）</text><rect x="50" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="150.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">広く知られた仕様　65</text><text x="150.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[std-lib]　標準</text><text x="150.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">一般の語の意味</text><rect x="270" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="370.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">書き手が見つけた仕様　25</text><text x="370.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[own-lib]　自作</text><text x="370.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">このサイトが立てた語・</text><text x="370.0" y="453" text-anchor="middle" font-size="11" fill="currentColor">見立て・仮説</text><rect x="490" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="590.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">ほかの調べ手の仕様書　30</text><text x="590.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[ext-lib]　外部</text><text x="590.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">外の論の訳・写しと、</text><text x="590.0" y="453" text-anchor="middle" font-size="11" fill="currentColor">外の論の語の概念ページ</text><rect x="710" y="385" width="200" height="100" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="810.0" y="405" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">仕様の読み替え表　12</text><text x="810.0" y="421" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[adapter]　アダプタ</text><text x="810.0" y="437" text-anchor="middle" font-size="11" fill="currentColor">外の論や一般の語を、</text><text x="810.0" y="453" text-anchor="middle" font-size="11" fill="currentColor">このサイトの切り口へつなぐ</text><rect x="40" y="535" width="250" height="52" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="165.0" y="555" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">読み違いの確かめ　15</text><text x="165.0" y="571" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[test]　テストコード</text><rect x="355" y="535" width="250" height="52" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4"/><text x="480.0" y="555" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">プレイの記録　5</text><text x="480.0" y="571" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[log]　記録</text><rect x="670" y="535" width="250" height="52" rx="6" fill="currentColor" fill-opacity=".05" stroke="currentColor" stroke-width="1.4" stroke-dasharray="6 4"/><text x="795.0" y="555" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">種類の外　30</text><text x="795.0" y="571" text-anchor="middle" font-size="11" fill="currentColor" opacity=".75">[outside]　転送</text><text x="165" y="603" text-anchor="middle" font-size="10" fill="currentColor">使う前の条件・当てる問い・取り違え</text><text x="480" y="603" text-anchor="middle" font-size="10" fill="currentColor">体験・作業・読書のログ</text><text x="795" y="603" text-anchor="middle" font-size="10" fill="currentColor">転送・404 など（層 1 の外と組）</text><text x="480" y="632" text-anchor="middle" font-size="10" fill="currentColor" opacity=".75">数は 2026-12-17 の、pd の日本語の公開の HTML 212 枚（外を含む）。原典は 2026-12-18 に本体から分けた。その他は 1 枚（道具）</text><text x="480" y="652" text-anchor="middle" font-size="10" fill="currentColor" opacity=".75">[ ] の右は、置き換える前のページの種類</text></svg></figure></div>
<!-- grimoire-figure-world:end -->

置き換えに使う表です。左がページの種類、中がゲームワールドモデルでの名前です。

<!--UML:interface ゲームワールドモデルの名前で読む-->
<!-- grimoire-dict-world:start -->
<div class="tablefit cols-3">

| ページの種類 | ゲームワールドモデルでの名前 | 何をするか |
|---|---|---|
| 説明 | 世界の案内 | この設定資料が何で、どう読むかを、この世界に来たばかりの人に書く |
| 設計の文書 | 設定資料の編集方針 | 設定資料がどう組み立てられているかと、外の物差しとの対応を書く |
| 道具 | ステータス画面 | 入力を受けて、今の状態を返す |
| 目次 | 世界地図 | どこに何があるかを示し、行き先へ案内する |
| やり方 | 攻略法 | 世界の仕様を組み合わせて、場面を切り抜ける手順を書く |
| ライブラリ | 世界の仕様 | 心や感情の信号処理などが、この世界でどう働くかと、その限りを書く。手順は書かない |
| 標準 | 広く知られた仕様 | 一般の語の意味を書く |
| 自作 | 書き手が見つけた仕様 | このサイトが立てた語・見立て・仮説を書く |
| 外部 | ほかの調べ手の仕様書 | 外の著者が見つけた仕様を持ち込む（仕様書の写しと、その仕様の語の説明） |
| アダプタ | 仕様の読み替え表 | ほかの調べ手の仕様を、この設定資料の語に読み替える |
| テストコード | 読み違いの確かめ | 世界の仕様を読み違えていないかを、使う前に確かめる |
| 記録 | プレイの記録 | 歩いてきた道と、そこで起きたことを残す |

</div>
<!-- grimoire-dict-world:end -->

<!--FIGURE:site-game-world-uml-->

## このページについて

<!--OPEN-->

このページは、「[このサイトのページの種類](site-architecture.html)」から、おまけの章「ゲームワールドモデルで読む」を言葉を変えずに移したものです（2026-12-19）。図は、「ナレッジタイプ：ページをコードの部品にたとえる」の図から道具（pd/scripts/build-grimoire-figure.py）が作ります。文責は Claude です。
