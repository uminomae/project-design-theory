<details id="fig-debt-definition-props" data-peek hidden><summary>負債のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「負債」
- 性質（属性）：「当事者」「約束」「線を引く所」「取り分」
- つながり（関連）：「理解負債」「間にある概念の目次」
- 区別するもの：「証拠金の借り入れ」
- 制約：「貸すと信じるの語のつながりを、同じ形の証と読まない」「たとえの負債の貸し手を、契約の上の貸し手と読まない」
- 下位の組（言い方）：「会計の目」「金融の目」「ソフトウェアのたとえ」「このサイトの一旦の定義」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>負債のクラス図</b> <a class="info-i" href="#fig-debt-definition-props" aria-label="負債のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-debt-definition" data-zoom data-zoom-title="負債のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 752" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「負債」のクラスがあります。性質は、「当事者」（貸し手と借り手）、「約束」（先に受け取り、あとで決まった額を渡す）、「線を引く所」（不確かな先の価値の幅）、「取り分」（貸し手は上限まで、株主は床から上）です。下位の組「言い方」に、「会計の目」「金融の目」「ソフトウェアのたとえ」「このサイトの一旦の定義」が並びます（「このサイトの一旦の定義」を強めて描きます）。つながりの線が、「理解負債」（負債の語を借りた名）、「間にある概念の目次」（会計と金融の間に立つ）へ伸びます。区別の線が、「証拠金の借り入れ」（足りない分を負う人が違う）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。読み違えを止める二つの制約の注があります：「貸すと信じるの語のつながりを、同じ形の証と読まない」「たとえの負債の貸し手を、契約の上の貸し手と読まない」。未完成の印が、プロパティの欄（名の無い線 1 本）、メソッドの欄（メソッドが無い・確認待ち）に付いています。">
<rect width="1440" height="752" fill="#ffffff"/>
<rect x="612.9" y="110" width="454.2" height="374" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">負債</text>
<rect x="612.9" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="687.9" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="687.9" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="687.9,70 687.9,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M679.9,94.0 L687.9,110 L695.9,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="697.9" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="612.9" y1="178" x2="1067.1" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="614.4" y="412" width="451.2" height="34.5" fill="#fff1c2"/>
<text x="630.9" y="436" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：名の無い線 1 本</text>
<rect x="614.4" y="448" width="451.2" height="34.5" fill="#fff1c2"/>
<text x="630.9" y="472" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：メソッドが無い・確認待ち</text>
<a class="uml-link" href="#負債を一旦どう定義するか" aria-label="性質「当事者」の章へ"><title>性質「当事者」の章へ</title>
<rect class="uml-link__hit" x="618.9" y="185" width="442.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="630.9" y="219" font-size="19" text-anchor="start" fill="#0f172a">当事者 = 貸し手と借り手</text>
</a>
<a class="uml-link" href="#負債を一旦どう定義するか" aria-label="性質「約束」の章へ"><title>性質「約束」の章へ</title>
<rect class="uml-link__hit" x="618.9" y="241" width="442.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="630.9" y="275" font-size="19" text-anchor="start" fill="#0f172a">約束 = 先に受け取り、あとで決まった額を渡す</text>
</a>
<a class="uml-link" href="#負債を一旦どう定義するか" aria-label="性質「線を引く所」の章へ"><title>性質「線を引く所」の章へ</title>
<rect class="uml-link__hit" x="618.9" y="297" width="442.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="630.9" y="331" font-size="19" text-anchor="start" fill="#0f172a">線を引く所 = 不確かな先の価値の幅</text>
</a>
<a class="uml-link" href="#負債を一旦どう定義するか" aria-label="性質「取り分」の章へ"><title>性質「取り分」の章へ</title>
<rect class="uml-link__hit" x="618.9" y="353" width="442.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="630.9" y="387" font-size="19" text-anchor="start" fill="#0f172a">取り分 = 貸し手は上限まで、株主は床から上</text>
</a>
<line x1="612.9" y1="448" x2="1067.1" y2="448" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="comprehension-debt-term.html" aria-label="理解負債のページへ"><title>理解負債のページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">理解負債</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="59.0" font-size="15" text-anchor="start" fill="#334155">負債の語を借りた名</text>
<polyline points="230,66.0 476,66.0 612.9,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="knowledge-map.html" aria-label="間にある概念の目次のページへ"><title>間にある概念の目次のページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="18" text-anchor="middle" fill="#0f172a">間にある概念の目次</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="143.0" font-size="15" text-anchor="start" fill="#334155">会計と金融の間に立つ</text>
<polyline points="230,150.0 476,150.0 612.9,150.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">証拠金の借り入れ</text>
<text x="256" y="227.0" font-size="13" text-anchor="start" fill="#334155">«区別» 足りない分を負う人が違う</text>
<polyline points="612.9,234.0 476,234.0 230,234.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,226.0 L230,234.0 L246.0,242.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="1170" y="40" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="1067.1,134 1130,134 1130,68 1154.0,68.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,68 L1154.0,76.0 L1154.0,60.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<a class="uml-link" href="#段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="120" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="142" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="165" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1067.1,134 1130,134 1130,148 1154.0,148.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,148 L1154.0,156.0 L1154.0,140.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,520 840.0,500.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,484 L848.0,500.0 L832.0,500.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="512" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 言い方</text>
<line x1="435.0" y1="520" x2="1245.0" y2="520" stroke="#6d28d9" stroke-width="2"/>
<line x1="435.0" y1="520" x2="435.0" y2="554" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#会計の目と金融の目の間" aria-label="「会計の目」の章へ"><title>「会計の目」の章へ</title>
<rect x="315.0" y="554" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="435.0" y="589" font-size="17" text-anchor="middle" fill="#0f172a">会計の目</text>
</a>
<line x1="705.0" y1="520" x2="705.0" y2="554" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#会計の目と金融の目の間" aria-label="「金融の目」の章へ"><title>「金融の目」の章へ</title>
<rect x="585.0" y="554" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="705.0" y="589" font-size="17" text-anchor="middle" fill="#0f172a">金融の目</text>
</a>
<line x1="975.0" y1="520" x2="975.0" y2="554" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#負債はこれまでどう言われてきたか" aria-label="「ソフトウェアのたとえ」の章へ"><title>「ソフトウェアのたとえ」の章へ</title>
<rect x="855.0" y="554" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="975.0" y="589" font-size="17" text-anchor="middle" fill="#0f172a">ソフトウェアのたとえ</text>
</a>
<line x1="1245.0" y1="520" x2="1245.0" y2="554" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#負債はこれまでどう言われてきたか" aria-label="「このサイトの一旦の定義」の章へ"><title>「このサイトの一旦の定義」の章へ</title>
<rect x="1125.0" y="554" width="240" height="56" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text class="uml-link__name" x="1245.0" y="589" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="700">このサイトの一旦の定義</text>
</a>
<path class="uml-link__edge" d="M20 644H1408L1420 656V732H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 644V656H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="678" font-size="17" text-anchor="start" fill="#0f172a">{貸すと信じるの語のつながりを、同じ形の証と読まない}</text>
<text x="36" y="710" font-size="17" text-anchor="start" fill="#0f172a">{たとえの負債の貸し手を、契約の上の貸し手と読まない}</text>
<polyline points="1067.1,464 1432,464 1432,688.0 1420,688.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>負債を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
