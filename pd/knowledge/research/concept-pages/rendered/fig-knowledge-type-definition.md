<details id="fig-knowledge-type-definition-props" data-peek hidden><summary>ナレッジタイプのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「ナレッジタイプ」
- 何の一種か（汎化）：「ページの分け方」
- 性質（属性）：「たとえ」「層 1」「層 2」「分ける目」「決め方」
- つながり（関連）：「公開前の検査」
- 区別するもの：「入れ物の名」「UML」「C4 モデル」「DITA」
- 制約：「置き場を、repo の実際のフォルダと読まない」「ページが機械のように実行されると読まない」
- 下位の組（層 2 の働き）：「目次」「やり方」「ライブラリ」「アダプタ」「テストコード」「記録」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>ナレッジタイプのクラス図</b> <a class="info-i" href="#fig-knowledge-type-definition-props" aria-label="ナレッジタイプのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-knowledge-type-definition" data-zoom data-zoom-title="ナレッジタイプのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 988" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「ナレッジタイプ」のクラスがあります。一般の語「ページの分け方」の下位に立ちます。性質は、「たとえ」（プログラムの部品）、「層 1」（置き場（説明・本体など））、「層 2」（働き（目次・やり方など））、「分ける目」（手順があるか）、「決め方」（層 1 を先に、次に層 2）です。下位の組「層 2 の働き」に、「目次」「やり方」「ライブラリ」「アダプタ」「テストコード」「記録」が並びます。つながりの線が、「公開前の検査」（印の無いページを止める）へ伸びます。区別の線が、「入れ物の名」（概念ページ・読み物）、「UML」（ファイルを置く所）、「C4 モデル」（ファイルを置く所）、「DITA」（一枚の中身の型と骨組み）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。読み違えを止める二つの制約の注があります：「置き場を、repo の実際のフォルダと読まない」「ページが機械のように実行されると読まない」。未完成の印が、プロパティの欄（名の無い線 1 本）、メソッドの欄（メソッドが無い・確認待ち）に付いています。">
<rect width="1440" height="988" fill="#ffffff"/>
<rect x="710" y="30" width="260" height="60" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="840" y="68" font-size="22" text-anchor="middle" fill="#0f172a">ページの分け方</text>
<text x="982" y="52" font-size="15" text-anchor="start" fill="#334155">一般の語</text>
<rect x="650.0" y="190" width="380" height="430" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="234" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">ナレッジタイプ</text>
<rect x="650.0" y="104" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="725.0" y="121" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="725.0" y="141" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="725.0,150 725.0,190" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M717.0,174.0 L725.0,190 L733.0,174.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="735.0" y="174" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="650.0" y1="258" x2="1030.0" y2="258" stroke="#2e3a6e" stroke-width="2"/>
<rect x="651.5" y="548" width="377" height="34.5" fill="#fff1c2"/>
<text x="668.0" y="572" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：名の無い線 1 本</text>
<rect x="651.5" y="584" width="377" height="34.5" fill="#fff1c2"/>
<text x="668.0" y="608" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：メソッドが無い・確認待ち</text>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="性質「たとえ」の章へ"><title>性質「たとえ」の章へ</title>
<rect class="uml-link__hit" x="656.0" y="265" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="668.0" y="299" font-size="19" text-anchor="start" fill="#0f172a">たとえ = プログラムの部品</text>
</a>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="性質「層 1」の章へ"><title>性質「層 1」の章へ</title>
<rect class="uml-link__hit" x="656.0" y="321" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="668.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">層 1 = 置き場（説明・本体など）</text>
</a>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="性質「層 2」の章へ"><title>性質「層 2」の章へ</title>
<rect class="uml-link__hit" x="656.0" y="377" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="668.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">層 2 = 働き（目次・やり方など）</text>
</a>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="性質「分ける目」の章へ"><title>性質「分ける目」の章へ</title>
<rect class="uml-link__hit" x="656.0" y="433" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="668.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">分ける目 = 手順があるか</text>
</a>
<a class="uml-link" href="#ナレッジタイプの陰に隠れる細かな事柄" aria-label="性質「決め方」の章へ"><title>性質「決め方」の章へ</title>
<rect class="uml-link__hit" x="656.0" y="489" width="368" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="668.0" y="523" font-size="19" text-anchor="start" fill="#0f172a">決め方 = 層 1 を先に、次に層 2</text>
</a>
<line x1="650.0" y1="584" x2="1030.0" y2="584" stroke="#2e3a6e" stroke-width="2"/>
<polyline points="840,190 840.0,106.0" fill="none" stroke="#1d4ed8" stroke-width="2"/><path d="M840,90 L848.0,106.0 L832.0,106.0 Z" fill="#ffffff" stroke="#1d4ed8" stroke-width="2"/>
<text x="856" y="148" font-size="16" text-anchor="start" fill="#1d4ed8">管理のための一つのフィルター</text>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">公開前の検査</text>
<text x="238" y="59.0" font-size="15" text-anchor="start" fill="#334155">印の無いページを止める</text>
<polyline points="230,66.0 476,66.0 650.0,204" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">入れ物の名</text>
<text x="256" y="143.0" font-size="15" text-anchor="start" fill="#334155">«区別» 概念ページ・読み物</text>
<polyline points="650.0,204 476,150.0 230,150.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,142.0 L230,150.0 L246.0,158.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="uml.html" aria-label="UMLのページへ"><title>UMLのページへ</title>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">UML</text>
<path transform="translate(210 212) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="256" y="227.0" font-size="15" text-anchor="start" fill="#334155">«区別» ファイルを置く所</text>
<polyline points="650.0,234.0 476,234.0 230,234.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,226.0 L230,234.0 L246.0,242.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="c4-model.html" aria-label="C4 モデルのページへ"><title>C4 モデルのページへ</title>
<rect x="20" y="292" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="325.0" font-size="20" text-anchor="middle" fill="#0f172a">C4 モデル</text>
<path transform="translate(210 296) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="256" y="311.0" font-size="15" text-anchor="start" fill="#334155">«区別» ファイルを置く所</text>
<polyline points="650.0,318.0 476,318.0 230,318.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,310.0 L230,318.0 L246.0,326.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="dita.html" aria-label="DITAのページへ"><title>DITAのページへ</title>
<rect x="20" y="376" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="409.0" font-size="20" text-anchor="middle" fill="#0f172a">DITA</text>
<path transform="translate(210 380) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="256" y="395.0" font-size="14" text-anchor="start" fill="#334155">«区別» 一枚の中身の型と骨組み</text>
<polyline points="650.0,402.0 476,402.0 230,402.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,394.0 L230,402.0 L246.0,410.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M1170 40H1408L1420 52V84H1170Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 40V52H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1295" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：🚧 工事中</text>
</a>
<polyline points="1030.0,234 1144,234 1144,62 1170,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="100" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="122" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="145" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1030.0,214 1130,214 1130,128 1154.0,128.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,128 L1154.0,136.0 L1154.0,120.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,656 840.0,636.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,620 L848.0,636.0 L832.0,636.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="648" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 層 2 の働き</text>
<line x1="12" y1="656" x2="1275.0" y2="656" stroke="#6d28d9" stroke-width="2"/>
<line x1="405.0" y1="656" x2="405.0" y2="690" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="「目次」の章へ"><title>「目次」の章へ</title>
<rect x="275.0" y="690" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="405.0" y="725" font-size="17" text-anchor="middle" fill="#0f172a">目次</text>
</a>
<line x1="695.0" y1="656" x2="695.0" y2="690" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="「やり方」の章へ"><title>「やり方」の章へ</title>
<rect x="565.0" y="690" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="725" font-size="17" text-anchor="middle" fill="#0f172a">やり方</text>
</a>
<line x1="985.0" y1="656" x2="985.0" y2="690" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="「ライブラリ」の章へ"><title>「ライブラリ」の章へ</title>
<rect x="855.0" y="690" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="725" font-size="17" text-anchor="middle" fill="#0f172a">ライブラリ</text>
</a>
<line x1="1275.0" y1="656" x2="1275.0" y2="690" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="「アダプタ」の章へ"><title>「アダプタ」の章へ</title>
<rect x="1145.0" y="690" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1275.0" y="725" font-size="17" text-anchor="middle" fill="#0f172a">アダプタ</text>
</a>
<line x1="12" y1="756" x2="985.0" y2="756" stroke="#6d28d9" stroke-width="2"/>
<line x1="12" y1="656" x2="12" y2="756" stroke="#6d28d9" stroke-width="2"/>
<line x1="695.0" y1="756" x2="695.0" y2="790" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="「テストコード」の章へ"><title>「テストコード」の章へ</title>
<rect x="565.0" y="790" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="825" font-size="17" text-anchor="middle" fill="#0f172a">テストコード</text>
</a>
<line x1="985.0" y1="756" x2="985.0" y2="790" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#ナレッジタイプを一旦どう定義するか" aria-label="「記録」の章へ"><title>「記録」の章へ</title>
<rect x="855.0" y="790" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="825" font-size="17" text-anchor="middle" fill="#0f172a">記録</text>
</a>
<path class="uml-link__edge" d="M20 880H1408L1420 892V968H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 880V892H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="914" font-size="17" text-anchor="start" fill="#0f172a">{置き場を、repo の実際のフォルダと読まない}</text>
<text x="36" y="946" font-size="17" text-anchor="start" fill="#0f172a">{ページが機械のように実行されると読まない}</text>
<polyline points="1030.0,600 1432,600 1432,924.0 1420,924.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>ナレッジタイプを一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
