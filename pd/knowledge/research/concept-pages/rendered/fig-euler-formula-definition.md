<details id="fig-euler-formula-definition-props" data-peek hidden><summary>オイラーの式のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「オイラーの式」
- 性質（属性）：「式」「指すもの」「掛け続けた結果」「回る点の影」「e のときだけ」
- つながり（関連）：「回転の掛け算」「代数学の基本定理」「オイラーの等式がたたんだもの」「美」
- 制約：「e の iθ 乗を「e を iθ 回掛ける」と読まない」
- 言い方の組：該当無し（中身が一つに決まった等式で、論者によって定義が分かれる語ではない）
- 実例：「オイラーの等式」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>オイラーの式のクラス図</b> <a class="info-i" href="#fig-euler-formula-definition-props" aria-label="オイラーの式のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-euler-formula-definition" data-zoom data-zoom-title="オイラーの式のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 962" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「オイラーの式」のクラスがあります。性質は、「式」（e^iθ = cos θ + i sin θ）、「指すもの」（円の上を θ 回った点）、「掛け続けた結果」（大きさ 1 の数なら、回り続ける（回転の掛け算））、「回る点の影」（横が cos θ、縦が sin θ の波）、「e のときだけ」（回る角度が道のり θ とちょうど合う）です。言い方の組は該当無しで、注釈にわけを書いています（中身が一つに決まった等式で、論者によって定義が分かれる語ではない）。つながりの線が、「回転の掛け算」（i を掛けると 90 度回ることを、数直線から一歩ずつ説明する）、「代数学の基本定理」（zⁿ = 1 の答えを、オイラーの式で書ける）、「オイラーの等式がたたんだもの」（四元数の側を基本に置いて並べ直し、等式がたたんでいたものを開く）、「美」（数学者たちが、オイラーの等式を美しいと呼んできた）へ伸びます。実例は「オイラーの等式」です。読み違えを止める一つの制約の注があります：「e の iθ 乗を「e を iθ 回掛ける」と読まない」。未完成の印が、プロパティの欄（名の無い線 2 本）、メソッドの欄（メソッドが無い・確認待ち）に付いています。">
<rect width="1440" height="962" fill="#ffffff"/>
<rect x="540.0" y="110" width="600" height="454" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">オイラーの式</text>
<rect x="540.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,70 615.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,94.0 L615.0,110 L623.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="178" x2="1140.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="492" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="516" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：名の無い線 2 本</text>
<rect x="541.5" y="528" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="552" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：メソッドが無い・確認待ち</text>
<a class="uml-link" href="#角度を指数に置くオイラーの式" aria-label="性質「式」の章へ"><title>性質「式」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">式 = e^iθ = cos θ + i sin θ</text>
</a>
<a class="uml-link" href="#オイラーの式を一旦どう定義するか" aria-label="性質「指すもの」の章へ"><title>性質「指すもの」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="241" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">«教科書の事実» 指すもの = 円の上を θ 回った点</text>
</a>
<a class="uml-link" href="#同じ数を掛け続けると回り続けることがある" aria-label="性質「掛け続けた結果」の章へ"><title>性質「掛け続けた結果」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="297" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="331" font-size="19" text-anchor="start" fill="#0f172a">掛け続けた結果 = 大きさ 1 の数なら、回り続ける（回転の掛け</text>
<text class="uml-link__name" x="558.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">算）</text>
</a>
<a class="uml-link" href="#回る点の影は波になる" aria-label="性質「回る点の影」の章へ"><title>性質「回る点の影」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">回る点の影 = 横が cos θ、縦が sin θ の波</text>
</a>
<a class="uml-link" href="#角度を指数に置くオイラーの式" aria-label="性質「e のときだけ」の章へ"><title>性質「e のときだけ」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="433" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">e のときだけ = 回る角度が道のり θ とちょうど合う</text>
</a>
<line x1="540.0" y1="528" x2="1140.0" y2="528" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="rotation-multiplication.html" aria-label="回転の掛け算のページへ"><title>回転の掛け算のページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">回転の掛け算</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="44.0" font-size="13" text-anchor="start" fill="#334155">i を掛けると 90 度回ることを、</text>
<text x="238" y="59.0" font-size="13" text-anchor="start" fill="#334155">数直線から一歩ずつ説明する</text>
<polyline points="230,66.0 476,66.0 540.0,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="fundamental-theorem-of-algebra.html" aria-label="代数学の基本定理のページへ"><title>代数学の基本定理のページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">代数学の基本定理</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="143.0" font-size="12" text-anchor="start" fill="#334155">zⁿ = 1 の答えを、オイラーの式で書ける</text>
<polyline points="230,150.0 476,150.0 540.0,150.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="euler-unfolded.html" aria-label="オイラーの等式がたたんだもののページへ"><title>オイラーの等式がたたんだもののページへ</title>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="231.0" font-size="14" text-anchor="middle" fill="#0f172a">オイラーの等式がたたん</text>
<text class="uml-link__name" x="125.0" y="248.0" font-size="14" text-anchor="middle" fill="#0f172a">だもの</text>
<path transform="translate(210 212) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="212.0" font-size="13" text-anchor="start" fill="#334155">四元数の側を基本に置いて並べ直し、</text>
<text x="238" y="227.0" font-size="13" text-anchor="start" fill="#334155">等式がたたんでいたものを開く</text>
<polyline points="230,234.0 476,234.0 540.0,234.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="beauty.html" aria-label="美のページへ"><title>美のページへ</title>
<rect x="20" y="292" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="325.0" font-size="20" text-anchor="middle" fill="#0f172a">美</text>
<path transform="translate(210 296) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="296.0" font-size="13" text-anchor="start" fill="#334155">数学者たちが、オイラーの等式を美し</text>
<text x="238" y="311.0" font-size="13" text-anchor="start" fill="#334155">いと呼んできた</text>
<polyline points="230,318.0 476,318.0 540.0,318.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<polyline points="840,564 840,614" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<path class="uml-link__edge" d="M410 614H1258L1270 626V658H410Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1258 614V626H1270" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="426" y="640" font-size="16" text-anchor="start" fill="#334155">言い方の組：該当無し（中身が一つに決まった等式で、論者によって定義が分かれる語ではない）</text>
<text x="675.0" y="690" font-size="16" text-anchor="start" fill="#334155">実例</text>
<rect x="675.0" y="704" width="330" height="142" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="840.0" y="736" font-size="19" text-anchor="middle" fill="#0f172a">オイラーの等式 : オイラーの式</text>
<line x1="704" y1="742" x2="976" y2="742" stroke="#0f172a" stroke-width="1.5"/>
<text x="693.0" y="774" font-size="17" text-anchor="start" fill="#0f172a">θ = π（半周）</text>
<text x="693.0" y="804" font-size="17" text-anchor="start" fill="#0f172a">着く点 = −1</text>
<text x="693.0" y="834" font-size="17" text-anchor="start" fill="#0f172a">1 を足すと = 0</text>
<path class="uml-link__edge" d="M20 886H1408L1420 898V942H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 886V898H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="920" font-size="17" text-anchor="start" fill="#0f172a">{e の iθ 乗を「e を iθ 回掛ける」と読まない}</text>
<polyline points="1140.0,544 1432,544 1432,914.0 1420,914.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>オイラーの式を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
