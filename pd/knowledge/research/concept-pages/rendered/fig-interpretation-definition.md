<details id="fig-interpretation-definition-props" data-peek hidden><summary>解釈のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「解釈」
- 性質（属性）：「渡すもの」
- メソッド：「解釈する」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>解釈のクラス図</b> <a class="info-i" href="#fig-interpretation-definition-props" aria-label="解釈のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-interpretation-definition" data-zoom data-zoom-title="解釈のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 455" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「解釈」のクラスがあります。性質は、「渡すもの」（🚧 工事中）です。メソッドは、「解釈する」（感情処理の出力の一つとして渡す）です。つながりの線が、「記号情報処理」（記号の側にも解釈の段がある）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（確認待ち）に付いています。">
<rect width="1200" height="455" fill="#ffffff"/>
<rect x="410.0" y="110" width="380" height="275" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">解釈</text>
<rect x="410.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="485.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="485.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="485.0,70 485.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M477.0,94.0 L485.0,110 L493.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="495.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="410.0" y1="178" x2="790.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="411.5" y="244" width="377" height="34.5" fill="#fff1c2"/>
<text x="428.0" y="268" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="411.5" y="349" width="377" height="34.5" fill="#fff1c2"/>
<text x="428.0" y="373" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#解釈を一旦どう定義するか" aria-label="性質「渡すもの」の章へ"><title>性質「渡すもの」の章へ</title>
<rect class="uml-link__hit" x="416.0" y="185" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="428.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">渡すもの = 🚧 工事中</text>
</a>
<line x1="410.0" y1="280" x2="790.0" y2="280" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#解釈を一旦どう定義するか" aria-label="メソッド「解釈する」の章へ"><title>メソッド「解釈する」の章へ</title>
<rect class="uml-link__hit" x="416.0" y="287" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="428.0" y="321" font-size="19" text-anchor="start" fill="#0f172a">解釈する()</text>
</a>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M930 40H1168L1180 52V84H930Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1168 40V52H1180" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1055" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：🚧 工事中</text>
</a>
<polyline points="790.0,154 904,154 904,62 930,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="930" y="100" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="122" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1055" y="145" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="790.0,134 890,134 890,128 914.0,128.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,128 L914.0,136.0 L914.0,120.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
</svg>
<figcaption>解釈を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
