<details id="fig-middle-voice-definition-props" data-peek hidden><summary>中動のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「中動」
- 性質（属性）：「種類」「定まり方」「目を向ける所」
- 区別するもの：「再帰」「自発」
- 制約：「能動と受動を混ぜたものと読まない」「主語が消える態と読まない」「意図しないことの印とだけ読まない」
- 下位の組（定め方）：「古い文法」「主語の位置」「作用を受ける主語」「見分けにくさ」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>中動のクラス図</b> <a class="info-i" href="#fig-middle-voice-definition-props" aria-label="中動のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-middle-voice-definition" data-zoom data-zoom-title="中動のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 512" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「中動」のクラスがあります。性質は、「種類」（動詞の形（態））、「定まり方」（一つの定義に定まらない）、「目を向ける所」（論ごとに異なる）です。下位の組「定め方」に、「古い文法」「主語の位置」「作用を受ける主語」「見分けにくさ」が並びます。区別の線が、「再帰」（中動より意味が狭い）、「自発」（動作主の側から述べる）へ伸びます。読み違えを止める三つの制約の注があります：「能動と受動を混ぜたものと読まない」「主語が消える態と読まない」「意図しないことの印とだけ読まない」。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（メソッドが無い・確認待ち）に付いています。">
<rect width="1440" height="512" fill="#ffffff"/>
<rect x="650.0" y="110" width="380" height="252" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">中動</text>
<rect x="650.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="725.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="725.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="725.0,70 725.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M717.0,94.0 L725.0,110 L733.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="735.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="650.0" y1="178" x2="1030.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="651.5" y="290" width="377" height="34.5" fill="#fff1c2"/>
<text x="668.0" y="314" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="651.5" y="326" width="377" height="34.5" fill="#fff1c2"/>
<text x="668.0" y="350" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：メソッドが無い・確認待ち</text>
<text x="668.0" y="208" font-size="19" text-anchor="start" fill="#0f172a">種類 = 動詞の形（態）</text>
<text x="668.0" y="242" font-size="19" text-anchor="start" fill="#0f172a">定まり方 = 一つの定義に定まらない</text>
<text x="668.0" y="276" font-size="19" text-anchor="start" fill="#0f172a">目を向ける所 = 論ごとに異なる</text>
<line x1="650.0" y1="326" x2="1030.0" y2="326" stroke="#2e3a6e" stroke-width="2"/>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">再帰</text>
<text x="256" y="59.0" font-size="15" text-anchor="start" fill="#334155">«区別» 中動より意味が狭い</text>
<polyline points="650.0,124 476,66.0 230,66.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,58.0 L230,66.0 L246.0,74.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">自発</text>
<text x="256" y="143.0" font-size="15" text-anchor="start" fill="#334155">«区別» 動作主の側から述べる</text>
<polyline points="650.0,150.0 476,150.0 230,150.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,142.0 L230,150.0 L246.0,158.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M1170 40H1408L1420 52V84H1170Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 40V52H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1295" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：保留</text>
</a>
<polyline points="1030.0,154 1144,154 1144,62 1170,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="100" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="122" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="145" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1030.0,134 1130,134 1130,128 1154.0,128.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,128 L1154.0,136.0 L1154.0,120.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<path class="uml-link__edge" d="M1060 190H1408L1420 202V310H1060Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 190V202H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="1076" y="224" font-size="17" text-anchor="start" fill="#0f172a">{能動と受動を混ぜたものと読まない}</text>
<text x="1076" y="256" font-size="17" text-anchor="start" fill="#0f172a">{主語が消える態と読まない}</text>
<text x="1076" y="288" font-size="17" text-anchor="start" fill="#0f172a">{意図しないことの印とだけ読まない}</text>
<polyline points="1030.0,342 1060,250.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<polyline points="840,398 840.0,378.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,362 L848.0,378.0 L832.0,378.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="390" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 定め方</text>
<line x1="435.0" y1="398" x2="1245.0" y2="398" stroke="#6d28d9" stroke-width="2"/>
<line x1="435.0" y1="398" x2="435.0" y2="432" stroke="#6d28d9" stroke-width="2"/>
<rect x="315.0" y="432" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="435.0" y="467" font-size="17" text-anchor="middle" fill="#0f172a">古い文法</text>
<line x1="705.0" y1="398" x2="705.0" y2="432" stroke="#6d28d9" stroke-width="2"/>
<rect x="585.0" y="432" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="705.0" y="467" font-size="17" text-anchor="middle" fill="#0f172a">主語の位置</text>
<line x1="975.0" y1="398" x2="975.0" y2="432" stroke="#6d28d9" stroke-width="2"/>
<rect x="855.0" y="432" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="975.0" y="467" font-size="17" text-anchor="middle" fill="#0f172a">作用を受ける主語</text>
<line x1="1245.0" y1="398" x2="1245.0" y2="432" stroke="#6d28d9" stroke-width="2"/>
<rect x="1125.0" y="432" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1245.0" y="467" font-size="17" text-anchor="middle" fill="#0f172a">見分けにくさ</text>
</svg>
<figcaption>中動を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
