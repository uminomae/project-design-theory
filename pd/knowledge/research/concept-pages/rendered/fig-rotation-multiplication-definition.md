<details id="fig-rotation-multiplication-definition-props" data-peek hidden><summary>回転の掛け算のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「回転の掛け算」
- 性質（属性）：「虚軸の上の点」「四元数の掛け算」
- メソッド：「−1 を掛ける」「i を掛ける」
- つながり（関連）：「角度」
- 制約：「立体で i を一回掛けることを、平面のように 90 度回ることと読まない」
- 下位の組（掛ける数）：「−1」「i」「四元数」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>回転の掛け算のクラス図</b> <a class="info-i" href="#fig-rotation-multiplication-definition-props" aria-label="回転の掛け算のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-rotation-multiplication-definition" data-zoom data-zoom-title="回転の掛け算のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 661" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「回転の掛け算」のクラスがあります。性質は、「虚軸の上の点」（実軸の上で測ると 0）、「四元数の掛け算」（掛ける順序で答えが変わる）です。メソッドは、「−1 を掛ける」（180 度回し、向きを反対にする）、「i を掛ける」（90 度回す）です。下位の組「掛ける数」に、「−1」「i」「四元数」が並びます。つながりの線が、「角度」（回した棒の先の横と縦）へ伸びます。読み違えを止める一つの制約の注があります：「立体で i を一回掛けることを、平面のように 90 度回ることと読まない」。">
<rect width="1440" height="661" fill="#ffffff"/>
<rect x="622.4" y="110" width="435.2" height="315" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">回転の掛け算</text>
<rect x="622.4" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="697.4" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="697.4" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="697.4,70 697.4,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M689.4,94.0 L697.4,110 L705.4,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="707.4" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="622.4" y1="178" x2="1057.6" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#直角の軸の値はもとの軸の上では-0" aria-label="性質「虚軸の上の点」の章へ"><title>性質「虚軸の上の点」の章へ</title>
<rect class="uml-link__hit" x="628.4" y="185" width="423.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="640.4" y="219" font-size="19" text-anchor="start" fill="#0f172a">虚軸の上の点 = 実軸の上で測ると 0</text>
</a>
<a class="uml-link" href="#ijk-と四元数" aria-label="性質「四元数の掛け算」の章へ"><title>性質「四元数の掛け算」の章へ</title>
<rect class="uml-link__hit" x="628.4" y="241" width="423.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="640.4" y="275" font-size="19" text-anchor="start" fill="#0f172a">四元数の掛け算 = 掛ける順序で答えが変わる</text>
</a>
<line x1="622.4" y1="300" x2="1057.6" y2="300" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#1-を掛けると向きが反対になる" aria-label="メソッド「−1 を掛ける」の章へ"><title>メソッド「−1 を掛ける」の章へ</title>
<rect class="uml-link__hit" x="628.4" y="307" width="423.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="640.4" y="341" font-size="19" text-anchor="start" fill="#0f172a">−1 を掛ける()</text>
</a>
<a class="uml-link" href="#2-回掛けると-1-になる数i" aria-label="メソッド「i を掛ける」の章へ"><title>メソッド「i を掛ける」の章へ</title>
<rect class="uml-link__hit" x="628.4" y="363" width="423.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="640.4" y="397" font-size="19" text-anchor="start" fill="#0f172a">i を掛ける()</text>
</a>
<a class="uml-link" href="angle-rotation.html" aria-label="角度のページへ"><title>角度のページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">角度</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="59.0" font-size="15" text-anchor="start" fill="#334155">回した棒の先の横と縦</text>
<polyline points="230,66.0 476,66.0 622.4,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<polyline points="840,461 840.0,441.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,425 L848.0,441.0 L832.0,441.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="453" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 掛ける数</text>
<line x1="570.0" y1="461" x2="1110.0" y2="461" stroke="#6d28d9" stroke-width="2"/>
<line x1="570.0" y1="461" x2="570.0" y2="495" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#1-を掛けると向きが反対になる" aria-label="「−1」の章へ"><title>「−1」の章へ</title>
<rect x="450.0" y="495" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="570.0" y="530" font-size="17" text-anchor="middle" fill="#0f172a">−1</text>
</a>
<line x1="840.0" y1="461" x2="840.0" y2="495" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ijk-と四元数" aria-label="「i」の章へ"><title>「i」の章へ</title>
<rect x="720.0" y="495" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="840.0" y="530" font-size="17" text-anchor="middle" fill="#0f172a">i</text>
</a>
<line x1="1110.0" y1="461" x2="1110.0" y2="495" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#立体を回す--四元数" aria-label="「四元数」の章へ"><title>「四元数」の章へ</title>
<rect x="990.0" y="495" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1110.0" y="530" font-size="17" text-anchor="middle" fill="#0f172a">四元数</text>
</a>
<path class="uml-link__edge" d="M20 585H1408L1420 597V641H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 585V597H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="619" font-size="17" text-anchor="start" fill="#0f172a">{立体で i を一回掛けることを、平面のように 90 度回ることと読まない}</text>
<polyline points="1057.6,405 1432,405 1432,613.0 1420,613.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>回転の掛け算を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
