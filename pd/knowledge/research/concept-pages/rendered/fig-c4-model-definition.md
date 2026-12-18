<details id="fig-c4-model-definition-props" data-peek hidden><summary>C4 モデルのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「C4 モデル」
- 何の一種か（汎化）：「設計の図の描き方」
- 性質（属性）：「段の分け方」「描き方」「記号」「狙い」「補う図」「勧めること」
- つながり（関連）：「C4 で見る」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>C4 モデルのクラス図</b> <a class="info-i" href="#fig-c4-model-definition-props" aria-label="C4 モデルのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-c4-model-definition" data-zoom data-zoom-title="C4 モデルのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 674" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に C4 モデルの Class（段の分け方・描き方・記号・狙い・補う図・勧めること）があり、一般の語「設計の図の描き方」の下位に立ちます。このサイトの「C4 で見る」とのつながりの線と、論の中身を描く図と読まないという制約の注があります。">
<rect width="1200" height="674" fill="#ffffff"/>
<rect x="470" y="30" width="260" height="60" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600" y="55" font-size="16" text-anchor="middle" fill="#334155">（一般の語）</text>
<text x="600" y="78" font-size="22" text-anchor="middle" fill="#0f172a">設計の図の描き方</text>
<rect x="300.0" y="190" width="600" height="414" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="234" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">C4 モデル</text>
<rect x="300.0" y="112" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="375.0" y="137" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="375.0,150 375.0,190" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M367.0,174.0 L375.0,190 L383.0,174.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="385.0" y="174" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="300.0" y1="258" x2="900.0" y2="258" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#c4-モデルを一旦どう定義するか" aria-label="性質「段の分け方」の章へ"><title>性質「段の分け方」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="265" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="299" font-size="19" text-anchor="start" fill="#0f172a">段の分け方：system・container・component・code</text>
</a>
<a class="uml-link" href="#c4-モデルを一旦どう定義するか" aria-label="性質「描き方」の章へ"><title>性質「描き方」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="321" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">描き方：段ごとに図を描く</text>
</a>
<a class="uml-link" href="#c4-モデルを一旦どう定義するか" aria-label="性質「記号」の章へ"><title>性質「記号」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">記号：決まった記号を求めない</text>
</a>
<a class="uml-link" href="#なぜc4-モデルという語が切り出されたのか" aria-label="性質「狙い」の章へ"><title>性質「狙い」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="433" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">狙い：設計の図の成熟の度合いを上げる</text>
</a>
<a class="uml-link" href="#c4-モデルの陰に隠れる細かな事柄" aria-label="性質「補う図」の章へ"><title>性質「補う図」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="489" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="523" font-size="19" text-anchor="start" fill="#0f172a">補う図：landscape・dynamic・deployment</text>
</a>
<a class="uml-link" href="#拡張の考え" aria-label="性質「勧めること」の章へ"><title>性質「勧めること」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="545" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="579" font-size="19" text-anchor="start" fill="#0f172a">勧めること：題と凡例・要素の型・技術を書く</text>
</a>
<polyline points="600,190 600.0,106.0" fill="none" stroke="#334155" stroke-width="2"/><path d="M600,90 L608.0,106.0 L592.0,106.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="616" y="148" font-size="16" text-anchor="start" fill="#334155">ソフトウェアの設計を図にする方法</text>
<a class="uml-link" href="site-c4.html" aria-label="C4 で見るのページへ"><title>C4 で見るのページへ</title>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="145" y="68" font-size="20" text-anchor="middle" fill="#0f172a">C4 で見る</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">LLM に入れる repo を描く</text>
<path transform="translate(250 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<polyline points="270,73.0 300.0,204" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="955.0" y="40" width="225.0" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1067.0" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1067.0" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="900.0,214 915.0,214 915.0,68 939.0,68.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M955.0,68 L939.0,76.0 L939.0,60.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172.0" y="116" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="955.0" y="140" width="225.0" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1067.0" y="162" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1067.0" y="185" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="900.0,214 915.0,214 915.0,168 939.0,168.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M955.0,168 L939.0,176.0 L939.0,160.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172.0" y="216" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<text x="923.0" y="232" font-size="14" text-anchor="start" fill="#334155">実現</text>
</svg>
<figcaption>C4 モデルを一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
