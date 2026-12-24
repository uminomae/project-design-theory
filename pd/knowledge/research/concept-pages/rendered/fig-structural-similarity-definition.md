<details id="fig-structural-similarity-definition-props" data-peek hidden><summary>構造類似のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「構造類似」
- 性質（属性）：「形」「重なるもの」
- 区別するもの：「同型」「群盲象を評す」「類推」
- 制約：「構造が似ていることを、同じ仕組みだと読まない」「形が似ていることを、同じ起源だと読まない」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>構造類似のクラス図</b> <a class="info-i" href="#fig-structural-similarity-definition-props" aria-label="構造類似のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-structural-similarity-definition" data-zoom data-zoom-title="構造類似のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 488" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「構造類似」のクラスがあります。性質は、「形」（いくつもの対象に、一つの形（多対 1））、「重なるもの」（部品どうしのつながり方）です。区別の線が、「同型」（過不足のない一対一の対応までは求めない）、「群盲象を評す」（対象が一つで、見方がいくつもある）、「類推」（類推は、重なりを使って写す働き）へ伸びます。満たす約束の interface は、「創造の5段階」です。段階の受け取られ方（工事中）は、注釈に状態を書いています。読み違えを止める二つの制約の注があります：「構造が似ていることを、同じ仕組みだと読まない」「形が似ていることを、同じ起源だと読まない」。">
<rect width="1440" height="488" fill="#ffffff"/>
<rect x="620.5" y="110" width="439.0" height="190" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">構造類似</text>
<rect x="620.5" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="695.5" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="695.5" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="695.5,70 695.5,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M687.5,94.0 L695.5,110 L703.5,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="705.5" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="620.5" y1="178" x2="1059.5" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#切り分けが難しい例--負債の形" aria-label="性質「形」の章へ"><title>性質「形」の章へ</title>
<rect class="uml-link__hit" x="626.5" y="185" width="427.0" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="638.5" y="219" font-size="19" text-anchor="start" fill="#0f172a">形 = いくつもの対象に、一つの形（多対 1）</text>
</a>
<a class="uml-link" href="#構造類似を一旦どう定義するか" aria-label="性質「重なるもの」の章へ"><title>性質「重なるもの」の章へ</title>
<rect class="uml-link__hit" x="626.5" y="241" width="427.0" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="638.5" y="275" font-size="19" text-anchor="start" fill="#0f172a">重なるもの = 部品どうしのつながり方</text>
</a>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">同型</text>
<text x="256" y="44.0" font-size="13" text-anchor="start" fill="#334155">«区別» 過不足のない一対一の対応</text>
<text x="256" y="59.0" font-size="13" text-anchor="start" fill="#334155">までは求めない</text>
<polyline points="620.5,124 476,66.0 230,66.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,58.0 L230,66.0 L246.0,74.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="blind-men-elephant.html" aria-label="群盲象を評すのページへ"><title>群盲象を評すのページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">群盲象を評す</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="256" y="128.0" font-size="13" text-anchor="start" fill="#334155">«区別» 対象が一つで、</text>
<text x="256" y="143.0" font-size="13" text-anchor="start" fill="#334155">見方がいくつもある</text>
<polyline points="620.5,150.0 476,150.0 230,150.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,142.0 L230,150.0 L246.0,158.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="analogy.html" aria-label="類推のページへ"><title>類推のページへ</title>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">類推</text>
<path transform="translate(210 212) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="256" y="227.0" font-size="11" text-anchor="start" fill="#334155">«区別» 類推は、重なりを使って写す働き</text>
<polyline points="620.5,234.0 476,234.0 230,234.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,226.0 L230,234.0 L246.0,242.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="1170" y="40" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="1059.5,134 1130,134 1130,68 1154.0,68.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,68 L1154.0,76.0 L1154.0,60.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="120" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="142" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="165" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1059.5,134 1130,134 1130,148 1154.0,148.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,148 L1154.0,156.0 L1154.0,140.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<path class="uml-link__edge" d="M20 380H1408L1420 392V468H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 380V392H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="414" font-size="17" text-anchor="start" fill="#0f172a">{構造が似ていることを、同じ仕組みだと読まない}</text>
<text x="36" y="446" font-size="17" text-anchor="start" fill="#0f172a">{形が似ていることを、同じ起源だと読まない}</text>
<polyline points="1059.5,280 1432,280 1432,424.0 1420,424.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>構造類似を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
