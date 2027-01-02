<details id="fig-customer-journey-definition-props" data-peek hidden><summary>カスタマージャーニーのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「カスタマージャーニー」
- 性質（属性）：「目標」「始まりと終わり」「一緒に進む人」「段階」「接点」「顧客の感情の状態」
- メソッド：「カスタマージャーニーを作る」「カスタマージャーニーマップを作る」
- 区別するもの：「顧客体験」「サービスブループリント」
- 制約：「よくある一つの道のりを、全員の道のりと読まない」
- 下位の組（買い物の道のりの型（リーほか））：「定番の道のり」「必要に迫られた道のり」「機会に乗る道のり」「娯楽の道のり」「習慣の道のり」「一緒に決める道のり」「衝動の道のり」「贈り物の道のり」「気晴らしの道のり」「学ぶ道のり」「人のつながりの道のり」「任せる道のり」
- 下位の組（始まりと終わり（フェルスタとクヴァーレ））：「終わりのある道のり」「開いた道のり」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>カスタマージャーニーのクラス図</b> <a class="info-i" href="#fig-customer-journey-definition-props" aria-label="カスタマージャーニーのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-customer-journey-definition" data-zoom data-zoom-title="カスタマージャーニーのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 1295" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「カスタマージャーニー」のクラスがあります。性質は、「目標」（買う目当てがある・買う目当てがない・途中で変わる）、「始まりと終わり」（はっきりしている・開いている）、「段階」（道のりの区切り）、「接点」（お客さんと、会社やサービスが触れ合う所）、「顧客の感情の状態」（カスタマージャーニーマップに入れるもの。多くは、気持ちの上がり下がりの線で描く）、「一緒に進む人」（一人で進む・ほかの人と進む・人に任せる）です。メソッドは、「カスタマージャーニーを作る」（お客さんにとって、こうなるとよいという道のりを考え、組み立てる）、「カスタマージャーニーマップを作る」（お客さんに聞き、様子を見て、いまの道のりを調べ、一枚の図にまとめる）です。下位の組「買い物の道のりの型（リーほか）」に、「定番の道のり」「必要に迫られた道のり」「機会に乗る道のり」「娯楽の道のり」「習慣の道のり」「一緒に決める道のり」「衝動の道のり」「贈り物の道のり」「気晴らしの道のり」「学ぶ道のり」「人のつながりの道のり」「任せる道のり」が並びます。下位の組「始まりと終わり（フェルスタとクヴァーレ）」に、「終わりのある道のり」「開いた道のり」が並びます。区別の線が、「顧客体験」（お客さんの中で起きる反応。道のりは、それを形づくる過程）、「サービスブループリント」（お客さんから見えない、裏側の仕事まで描く）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（工事中）は、注釈に状態を書いています。読み違えを止める一つの制約の注があります：「よくある一つの道のりを、全員の道のりと読まない」。未完成の印が、プロパティの欄（確認待ち）に付いています。">
<rect width="1440" height="1295" fill="#ffffff"/>
<rect x="540.0" y="110" width="600" height="623" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">カスタマージャーニー</text>
<rect x="540.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,70 615.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,94.0 L615.0,110 L623.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="178" x2="1140.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="572" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="596" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="性質「目標」の章へ"><title>性質「目標」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="185" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">目標 = 何を目指しているか。目当てが無いことも、</text>
<text class="uml-link__name" x="558.0" y="243" font-size="19" text-anchor="start" fill="#0f172a">途中で変わることもある</text>
</a>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="性質「始まりと終わり」の章へ"><title>性質「始まりと終わり」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="265" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="299" font-size="19" text-anchor="start" fill="#0f172a">始まりと終わり = はっきりしている・開いている</text>
</a>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="性質「一緒に進む人」の章へ"><title>性質「一緒に進む人」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="321" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">一緒に進む人 = 一人で進む・ほかの人と進む・人に任せる</text>
</a>
<a class="uml-link" href="#道のりは何でできているか" aria-label="性質「段階」の章へ"><title>性質「段階」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">段階 = 道のりの区切り</text>
</a>
<a class="uml-link" href="#道のりは何でできているか" aria-label="性質「接点」の章へ"><title>性質「接点」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="433" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">接点 = お客さんと、会社やサービスが触れ合う所</text>
</a>
<a class="uml-link" href="#道のりは何でできているか" aria-label="性質「顧客の感情の状態」の章へ"><title>性質「顧客の感情の状態」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="489" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="523" font-size="19" text-anchor="start" fill="#0f172a">顧客の感情の状態 = カスタマージャーニーマップに入れるもの。</text>
<text class="uml-link__name" x="558.0" y="547" font-size="19" text-anchor="start" fill="#0f172a">多くは、気持ちの上がり下がりの線で描く</text>
</a>
<line x1="540.0" y1="608" x2="1140.0" y2="608" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#やり方" aria-label="メソッド「カスタマージャーニーを作る」の章へ"><title>メソッド「カスタマージャーニーを作る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="615" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="649" font-size="19" text-anchor="start" fill="#0f172a">カスタマージャーニーを作る()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「カスタマージャーニーマップを作る」の章へ"><title>メソッド「カスタマージャーニーマップを作る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="671" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="705" font-size="19" text-anchor="start" fill="#0f172a">カスタマージャーニーマップを作る()</text>
</a>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">顧客体験</text>
<text x="256" y="44.0" font-size="13" text-anchor="start" fill="#334155">«区別» お客さんの中で起きる反</text>
<text x="256" y="59.0" font-size="13" text-anchor="start" fill="#334155">応。道のりは、それを形づくる過程</text>
<polyline points="540.0,124 476,66.0 230,66.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,58.0 L230,66.0 L246.0,74.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="157.0" font-size="17" text-anchor="middle" fill="#0f172a">サービスブループリント</text>
<text x="256" y="128.0" font-size="13" text-anchor="start" fill="#334155">«区別» お客さんから見えない、</text>
<text x="256" y="143.0" font-size="13" text-anchor="start" fill="#334155">裏側の仕事まで描く</text>
<polyline points="540.0,150.0 476,150.0 230,150.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,142.0 L230,150.0 L246.0,158.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M1195.0 40H1408.0L1420.0 52V84H1195.0Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408.0 40V52H1420.0" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1307.0" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：🚧 工事中</text>
</a>
<polyline points="1140.0,154 1169.0,154 1169.0,62 1195.0,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#段階によってどう受け取られるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1195.0" y="100" width="225.0" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1307.0" y="122" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1307.0" y="145" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1140.0,134 1155.0,134 1155.0,128 1179.0,128.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1195.0,128 L1179.0,136.0 L1179.0,120.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,769 840.0,749.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,733 L848.0,749.0 L832.0,749.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="761" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 買い物の道のりの型（リーほか）</text>
<line x1="12" y1="769" x2="1275.0" y2="769" stroke="#6d28d9" stroke-width="2"/>
<line x1="405.0" y1="769" x2="405.0" y2="803" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「定番の道のり」の章へ"><title>「定番の道のり」の章へ</title>
<rect x="275.0" y="803" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="405.0" y="838" font-size="17" text-anchor="middle" fill="#0f172a">定番の道のり</text>
</a>
<line x1="695.0" y1="769" x2="695.0" y2="803" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「必要に迫られた道のり」の章へ"><title>「必要に迫られた道のり」の章へ</title>
<rect x="565.0" y="803" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="838" font-size="17" text-anchor="middle" fill="#0f172a">必要に迫られた道のり</text>
</a>
<line x1="985.0" y1="769" x2="985.0" y2="803" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「機会に乗る道のり」の章へ"><title>「機会に乗る道のり」の章へ</title>
<rect x="855.0" y="803" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="838" font-size="17" text-anchor="middle" fill="#0f172a">機会に乗る道のり</text>
</a>
<line x1="1275.0" y1="769" x2="1275.0" y2="803" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「娯楽の道のり」の章へ"><title>「娯楽の道のり」の章へ</title>
<rect x="1145.0" y="803" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1275.0" y="838" font-size="17" text-anchor="middle" fill="#0f172a">娯楽の道のり</text>
</a>
<line x1="12" y1="869" x2="1275.0" y2="869" stroke="#6d28d9" stroke-width="2"/>
<line x1="12" y1="769" x2="12" y2="869" stroke="#6d28d9" stroke-width="2"/>
<line x1="405.0" y1="869" x2="405.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「習慣の道のり」の章へ"><title>「習慣の道のり」の章へ</title>
<rect x="275.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="405.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">習慣の道のり</text>
</a>
<line x1="695.0" y1="869" x2="695.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「一緒に決める道のり」の章へ"><title>「一緒に決める道のり」の章へ</title>
<rect x="565.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">一緒に決める道のり</text>
</a>
<line x1="985.0" y1="869" x2="985.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「衝動の道のり」の章へ"><title>「衝動の道のり」の章へ</title>
<rect x="855.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">衝動の道のり</text>
</a>
<line x1="1275.0" y1="869" x2="1275.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「贈り物の道のり」の章へ"><title>「贈り物の道のり」の章へ</title>
<rect x="1145.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1275.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">贈り物の道のり</text>
</a>
<line x1="12" y1="969" x2="1275.0" y2="969" stroke="#6d28d9" stroke-width="2"/>
<line x1="12" y1="769" x2="12" y2="969" stroke="#6d28d9" stroke-width="2"/>
<line x1="405.0" y1="969" x2="405.0" y2="1003" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「気晴らしの道のり」の章へ"><title>「気晴らしの道のり」の章へ</title>
<rect x="275.0" y="1003" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="405.0" y="1038" font-size="17" text-anchor="middle" fill="#0f172a">気晴らしの道のり</text>
</a>
<line x1="695.0" y1="969" x2="695.0" y2="1003" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「学ぶ道のり」の章へ"><title>「学ぶ道のり」の章へ</title>
<rect x="565.0" y="1003" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="1038" font-size="17" text-anchor="middle" fill="#0f172a">学ぶ道のり</text>
</a>
<line x1="985.0" y1="969" x2="985.0" y2="1003" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「人のつながりの道のり」の章へ"><title>「人のつながりの道のり」の章へ</title>
<rect x="855.0" y="1003" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="1038" font-size="17" text-anchor="middle" fill="#0f172a">人のつながりの道のり</text>
</a>
<line x1="1275.0" y1="969" x2="1275.0" y2="1003" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「任せる道のり」の章へ"><title>「任せる道のり」の章へ</title>
<rect x="1145.0" y="1003" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1275.0" y="1038" font-size="17" text-anchor="middle" fill="#0f172a">任せる道のり</text>
</a>
<polyline points="840,1095 1416,1095 1416,681 1156.0,681.0" fill="none" stroke="#a16207" stroke-width="2"/><path d="M1140.0,681 L1156.0,673.0 L1156.0,689.0 Z" fill="#ffffff" stroke="#a16207" stroke-width="2"/>
<text x="852" y="1087" font-size="16" text-anchor="start" fill="#a16207">{incomplete, overlapping} 始まりと終わり（フェルスタとクヴァーレ）</text>
<line x1="705.0" y1="1095" x2="975.0" y2="1095" stroke="#a16207" stroke-width="2"/>
<line x1="705.0" y1="1095" x2="705.0" y2="1129" stroke="#a16207" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「終わりのある道のり」の章へ"><title>「終わりのある道のり」の章へ</title>
<rect x="585.0" y="1129" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="705.0" y="1164" font-size="17" text-anchor="middle" fill="#0f172a">終わりのある道のり</text>
</a>
<line x1="975.0" y1="1095" x2="975.0" y2="1129" stroke="#a16207" stroke-width="2"/>
<a class="uml-link" href="#先行の論は道のりをどう分けたか" aria-label="「開いた道のり」の章へ"><title>「開いた道のり」の章へ</title>
<rect x="855.0" y="1129" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="975.0" y="1164" font-size="17" text-anchor="middle" fill="#0f172a">開いた道のり</text>
</a>
<path class="uml-link__edge" d="M20 1219H1408L1420 1231V1275H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 1219V1231H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="1253" font-size="17" text-anchor="start" fill="#0f172a">{よくある一つの道のりを、全員の道のりと読まない}</text>
<polyline points="1140.0,713 1432,713 1432,1247.0 1420,1247.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>カスタマージャーニーを一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
