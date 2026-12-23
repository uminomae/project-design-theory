<details id="fig-c4-model-definition-props" data-peek hidden><summary>C4 モデルのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「C4 モデル」
- 何の一つか（実例・モデルの層）：「設計の図の描き方」
- 二つの層（試し）：真ん中の箱は一つの物（実例）。つながり・区別・読みの並びは、語と概念の網の層で、下位クラスではない
- 性質（属性）：「段の分け方」「描き方」「記号」「狙い」「補う図」「勧めること」
- つながり（関連）：「このサイトを、C4 モデルで読む」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>C4 モデルのクラス図</b> <a class="info-i" href="#fig-c4-model-definition-props" aria-label="C4 モデルのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-c4-model-definition" data-zoom data-zoom-title="C4 モデルのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 594" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に、C4 モデルという一つの描き方を、設計の図の描き方の一つ（実例）として描きます（性質：段の分け方・描き方・記号・狙い・補う図・勧めること）。このサイトの「このサイトを、C4 モデルで読む」とのつながりの線があります。">
<rect width="1200" height="594" fill="#ffffff"/>
<rect x="300.0" y="110" width="600" height="414" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">C4 モデル : 設計の図の描き方</text>
<line x1="414" y1="162" x2="786" y2="162" stroke="#0f172a" stroke-width="2"/>
<text x="900.0" y="100" font-size="15" text-anchor="end" fill="#2e3a6e">モデルの層：一つの物（実例）</text>
<text x="612" y="548" font-size="15" text-anchor="start" fill="#334155">ソフトウェアの設計を図にする方法の一つ</text>
<rect x="300.0" y="32" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="375.0" y="57" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="375.0,70 375.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M367.0,94.0 L375.0,110 L383.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="385.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="300.0" y1="178" x2="900.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#c4-モデルを一旦どう定義するか" aria-label="性質「段の分け方」の章へ"><title>性質「段の分け方」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">段の分け方 = system・container・component・code</text>
</a>
<a class="uml-link" href="#c4-モデルを一旦どう定義するか" aria-label="性質「描き方」の章へ"><title>性質「描き方」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="241" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">描き方 = 段ごとに図を描く</text>
</a>
<a class="uml-link" href="#c4-モデルを一旦どう定義するか" aria-label="性質「記号」の章へ"><title>性質「記号」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="297" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="331" font-size="19" text-anchor="start" fill="#0f172a">記号 = 決まった記号を求めない</text>
</a>
<a class="uml-link" href="#なぜc4-モデルという語が切り出されたのか" aria-label="性質「狙い」の章へ"><title>性質「狙い」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="353" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="387" font-size="19" text-anchor="start" fill="#0f172a">狙い = 設計の図の成熟の度合いを上げる</text>
</a>
<a class="uml-link" href="#c4-モデルの陰に隠れる細かな事柄" aria-label="性質「補う図」の章へ"><title>性質「補う図」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="409" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="443" font-size="19" text-anchor="start" fill="#0f172a">補う図 = landscape・dynamic・deployment</text>
</a>
<a class="uml-link" href="#拡張の考え" aria-label="性質「勧めること」の章へ"><title>性質「勧めること」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="465" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="499" font-size="19" text-anchor="start" fill="#0f172a">勧めること = 題と凡例・要素の型・技術を書く</text>
</a>
<text x="20" y="26" font-size="15" text-anchor="start" fill="#334155">網の層：語と概念のつながり</text>
<a class="uml-link" href="site-c4.html" aria-label="このサイトを、C4 モデルで読むのページへ"><title>このサイトを、C4 モデルで読むのページへ</title>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="145" y="68" font-size="14" text-anchor="middle" fill="#0f172a">このサイトを、C4 モデルで読む</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">LLM に入れる repo を描く</text>
<path transform="translate(250 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<polyline points="270,73.0 300.0,124" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="955.0" y="40" width="225.0" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1067.0" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1067.0" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="900.0,134 915.0,134 915.0,68 939.0,68.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M955.0,68 L939.0,76.0 L939.0,60.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172.0" y="116" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="955.0" y="140" width="225.0" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1067.0" y="162" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1067.0" y="185" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="900.0,134 915.0,134 915.0,168 939.0,168.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M955.0,168 L939.0,176.0 L939.0,160.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172.0" y="216" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<text x="923.0" y="232" font-size="14" text-anchor="start" fill="#334155">実現</text>
</svg>
<figcaption>C4 モデルを、設計の図の描き方の一つとして見る（ページの印から描いた図）</figcaption>
</figure>
