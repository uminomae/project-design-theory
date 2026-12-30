<details id="fig-shape-of-debt-definition-props" data-peek hidden><summary>負債の形のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「負債の形」
- 性質（属性）：「始まり」「成り行き」「返し方」「この形で見る差」
- つながり（関連）：「負債」「理解負債」
- 制約：「後に回すのは悪い、と読まない」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>負債の形のクラス図</b> <a class="info-i" href="#fig-shape-of-debt-definition-props" aria-label="負債の形のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-shape-of-debt-definition" data-zoom data-zoom-title="負債の形のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 640" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「負債の形」のクラスがあります。性質は、「始まり」（先へ進むために、要る手間を後に回す）、「成り行き」（差が積もり、圧のかかる場面で表に出る）、「返し方」（手間をかけて、作り直すか扱い直す）、「この形で見る差」（理解負債）です。つながりの線が、「負債」（先に得て、あとに負担が残る約束を、たとえに借りる）、「理解負債」（この成り行きで見る差の一つ）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。読み違えを止める一つの制約の注があります：「後に回すのは悪い、と読まない」。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（メソッドが無い・確認待ち）に付いています。">
<rect width="1440" height="640" fill="#ffffff"/>
<rect x="593.9" y="110" width="492.2" height="374" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">負債の形</text>
<rect x="593.9" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="668.9" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="668.9" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="668.9,70 668.9,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M660.9,94.0 L668.9,110 L676.9,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="678.9" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="593.9" y1="178" x2="1086.1" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="595.4" y="412" width="489.2" height="34.5" fill="#fff1c2"/>
<text x="611.9" y="436" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="595.4" y="448" width="489.2" height="34.5" fill="#fff1c2"/>
<text x="611.9" y="472" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：メソッドが無い・確認待ち</text>
<a class="uml-link" href="#負債の形を一旦どう定義するか" aria-label="性質「始まり」の章へ"><title>性質「始まり」の章へ</title>
<rect class="uml-link__hit" x="599.9" y="185" width="480.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="611.9" y="219" font-size="19" text-anchor="start" fill="#0f172a">始まり = 先へ進むために、要る手間を後に回す</text>
</a>
<a class="uml-link" href="#負債の形を一旦どう定義するか" aria-label="性質「成り行き」の章へ"><title>性質「成り行き」の章へ</title>
<rect class="uml-link__hit" x="599.9" y="241" width="480.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="611.9" y="275" font-size="19" text-anchor="start" fill="#0f172a">成り行き = 差が積もり、圧のかかる場面で表に出る</text>
</a>
<a class="uml-link" href="#負債の形を一旦どう定義するか" aria-label="性質「返し方」の章へ"><title>性質「返し方」の章へ</title>
<rect class="uml-link__hit" x="599.9" y="297" width="480.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="611.9" y="331" font-size="19" text-anchor="start" fill="#0f172a">返し方 = 手間をかけて、作り直すか扱い直す</text>
</a>
<a class="uml-link" href="#このサイトの中で負債の形はどこに出てくるか" aria-label="性質「この形で見る差」の章へ"><title>性質「この形で見る差」の章へ</title>
<rect class="uml-link__hit" x="599.9" y="353" width="480.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="611.9" y="387" font-size="19" text-anchor="start" fill="#0f172a">この形で見る差 = 理解負債</text>
</a>
<line x1="593.9" y1="448" x2="1086.1" y2="448" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="debt.html" aria-label="負債のページへ"><title>負債のページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">負債</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="44.0" font-size="13" text-anchor="start" fill="#334155">先に得て、あとに負担が残る約束を、</text>
<text x="238" y="59.0" font-size="13" text-anchor="start" fill="#334155">たとえに借りる</text>
<polyline points="230,66.0 476,66.0 593.9,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="comprehension-debt-term.html" aria-label="理解負債のページへ"><title>理解負債のページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">理解負債</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="143.0" font-size="15" text-anchor="start" fill="#334155">この成り行きで見る差の一つ</text>
<polyline points="230,150.0 476,150.0 593.9,150.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="1170" y="40" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="1086.1,134 1130,134 1130,68 1154.0,68.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,68 L1154.0,76.0 L1154.0,60.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="120" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="142" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="165" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1086.1,134 1130,134 1130,148 1154.0,148.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,148 L1154.0,156.0 L1154.0,140.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<path class="uml-link__edge" d="M20 564H1408L1420 576V620H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 564V576H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="598" font-size="17" text-anchor="start" fill="#0f172a">{後に回すのは悪い、と読まない}</text>
<polyline points="1086.1,464 1432,464 1432,592.0 1420,592.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>負債の形を、後に回した差の成り行きとして見る（ページの印から描いた図）</figcaption>
</figure>
