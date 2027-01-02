<details id="fig-customer-journey-definition-props" data-peek hidden><summary>カスタマージャーニーのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「カスタマージャーニー」
- 性質（属性）：「旅する人」「道のりの範囲」「段階」「接点」「体験」「いつの姿か」
- メソッド：「いまの道のりを写す」「これからの道のりを描く」
- 区別するもの：「顧客体験」「サービスブループリント」
- 制約：「よくある一つの道のりを、全員の道のりと読まない」
- 下位の組（道のりの範囲）：「買い物の道のり」「一つのサービスの道のり」「つきあいの道のり」「暮らしの道のり」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>カスタマージャーニーのクラス図</b> <a class="info-i" href="#fig-customer-journey-definition-props" aria-label="カスタマージャーニーのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-customer-journey-definition" data-zoom data-zoom-title="カスタマージャーニーのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 981" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「カスタマージャーニー」のクラスがあります。性質は、「旅する人」（お客さん。買う人・使う人）、「道のりの範囲」（買い物・一つのサービス・会社とのつきあい・暮らしの目標）、「段階」（道のりの区切り）、「接点」（お客さんと、会社やサービスが触れ合う所）、「体験」（お客さんが、考えたことと感じたこと）、「いつの姿か」（いまの姿・これからの姿）です。メソッドは、「いまの道のりを写す」（お客さんに聞き、様子を見て、起きていることを時間の順に並べる）、「これからの道のりを描く」（こうなるとよいという道のりを、まだ無いサービスの案として描く）です。下位の組「道のりの範囲」に、「買い物の道のり」「一つのサービスの道のり」「つきあいの道のり」「暮らしの道のり」が並びます。区別の線が、「顧客体験」（お客さんの中で起きる反応。道のりは、それを形づくる過程）、「サービスブループリント」（お客さんから見えない、裏側の仕事まで描く）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（工事中）は、注釈に状態を書いています。読み違えを止める一つの制約の注があります：「よくある一つの道のりを、全員の道のりと読まない」。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="981" fill="#ffffff"/>
<rect x="540.0" y="110" width="600" height="635" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">カスタマージャーニー</text>
<rect x="540.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,70 615.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,94.0 L615.0,110 L623.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="178" x2="1140.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="548" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="572" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="541.5" y="709" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="733" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#カスタマージャーニーを一旦どう定義するか" aria-label="性質「旅する人」の章へ"><title>性質「旅する人」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">旅する人 = お客さん。買う人・使う人</text>
</a>
<a class="uml-link" href="#カスタマージャーニーを一旦どう定義するか" aria-label="性質「道のりの範囲」の章へ"><title>性質「道のりの範囲」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="241" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">道のりの範囲 = 買い物・一つのサービス・会社とのつきあい・</text>
<text class="uml-link__name" x="558.0" y="299" font-size="19" text-anchor="start" fill="#0f172a">暮らしの目標</text>
</a>
<a class="uml-link" href="#段階によってどう受け取られるか" aria-label="性質「段階」の章へ"><title>性質「段階」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="321" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">段階 = 道のりの区切り</text>
</a>
<a class="uml-link" href="#カスタマージャーニーを一旦どう定義するか" aria-label="性質「接点」の章へ"><title>性質「接点」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">接点 = お客さんと、会社やサービスが触れ合う所</text>
</a>
<a class="uml-link" href="#カスタマージャーニーを一旦どう定義するか" aria-label="性質「体験」の章へ"><title>性質「体験」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="433" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">体験 = お客さんが、考えたことと感じたこと</text>
</a>
<a class="uml-link" href="#カスタマージャーニーを一旦どう定義するか" aria-label="性質「いつの姿か」の章へ"><title>性質「いつの姿か」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="489" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="523" font-size="19" text-anchor="start" fill="#0f172a">いつの姿か = いまの姿・これからの姿</text>
</a>
<line x1="540.0" y1="584" x2="1140.0" y2="584" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#やり方" aria-label="メソッド「いまの道のりを写す」の章へ"><title>メソッド「いまの道のりを写す」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="591" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="625" font-size="19" text-anchor="start" fill="#0f172a">いまの道のりを写す()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「これからの道のりを描く」の章へ"><title>メソッド「これからの道のりを描く」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="647" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="681" font-size="19" text-anchor="start" fill="#0f172a">これからの道のりを描く()</text>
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
<polyline points="840,781 840.0,761.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,745 L848.0,761.0 L832.0,761.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="773" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 道のりの範囲</text>
<line x1="435.0" y1="781" x2="1245.0" y2="781" stroke="#6d28d9" stroke-width="2"/>
<line x1="435.0" y1="781" x2="435.0" y2="815" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カスタマージャーニーはどう言われてきたか" aria-label="「買い物の道のり」の章へ"><title>「買い物の道のり」の章へ</title>
<rect x="315.0" y="815" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="435.0" y="850" font-size="17" text-anchor="middle" fill="#0f172a">買い物の道のり</text>
</a>
<line x1="705.0" y1="781" x2="705.0" y2="815" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カスタマージャーニーはどう言われてきたか" aria-label="「一つのサービスの道のり」の章へ"><title>「一つのサービスの道のり」の章へ</title>
<rect x="585.0" y="815" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="705.0" y="850" font-size="17" text-anchor="middle" fill="#0f172a">一つのサービスの道のり</text>
</a>
<line x1="975.0" y1="781" x2="975.0" y2="815" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カスタマージャーニーはどう言われてきたか" aria-label="「つきあいの道のり」の章へ"><title>「つきあいの道のり」の章へ</title>
<rect x="855.0" y="815" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="975.0" y="850" font-size="17" text-anchor="middle" fill="#0f172a">つきあいの道のり</text>
</a>
<line x1="1245.0" y1="781" x2="1245.0" y2="815" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カスタマージャーニーはどう言われてきたか" aria-label="「暮らしの道のり」の章へ"><title>「暮らしの道のり」の章へ</title>
<rect x="1125.0" y="815" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1245.0" y="850" font-size="17" text-anchor="middle" fill="#0f172a">暮らしの道のり</text>
</a>
<path class="uml-link__edge" d="M20 905H1408L1420 917V961H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 905V917H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="939" font-size="17" text-anchor="start" fill="#0f172a">{よくある一つの道のりを、全員の道のりと読まない}</text>
<polyline points="1140.0,725 1432,725 1432,933.0 1420,933.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>カスタマージャーニーを一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
