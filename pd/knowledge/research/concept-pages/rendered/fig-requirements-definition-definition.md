<details id="fig-requirements-definition-definition-props" data-peek hidden><summary>要件定義のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「要件定義」
- 性質（属性）：「決めること」「入力」「出力」「書くものの区分」「日程と体制の置き場」
- メソッド：「引き出す」「分析する」「書く」「確かめる」「管理する」
- つながり（関連）：「プロジェクトマネジメント」「計画」
- 区別するもの：「要望」「設計」
- 制約：「どの標準も同じ範囲を指すと読まない」「機能の一覧を作ることだと読まない」「初めに全部を決めきることだと読まない」
- 下位の組（言い方）：「辞典の説明」「国際規格（29148）」「知識体系（SWEBOK など）」「資格（IREB）」「日本の公的な手引き」「このサイトの一旦の定義」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>要件定義のクラス図</b> <a class="info-i" href="#fig-requirements-definition-definition-props" aria-label="要件定義のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-requirements-definition-definition" data-zoom data-zoom-title="要件定義のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 1233" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「要件定義」のクラスがあります。性質は、「決めること」（作るものが何を満たせばよいか）、「入力」（関わる人の望みと必要）、「出力」（合意できる形に書き表した要件）、「書くものの区分」（業務要件・機能要件・非機能要件など）、「日程と体制の置き場」（計画の側に置かれることがある）です。メソッドは、「引き出す」（関わる人の望みと必要を集める）、「分析する」（集めた要求を調べる）、「書く」（合意できる形に書き表す）、「確かめる」（書いた要求が合っているかを見る）、「管理する」（合意を、時を経て保つ）です。下位の組「言い方」に、「辞典の説明」「国際規格（29148）」「知識体系（SWEBOK など）」「資格（IREB）」「日本の公的な手引き」「このサイトの一旦の定義」が並びます（「このサイトの一旦の定義」を強めて描きます）。つながりの線が、「プロジェクトマネジメント」（要求を満たすことが届く先（PMI））、「計画」（日程や体制は、計画の側に置かれることがある）へ伸びます。区別の線が、「要望」（望みや困りごとで、まだ整理していない）、「設計」（どう実現するかを決める。境目は見る位置で動く）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。読み違えを止める三つの制約の注があります：「どの標準も同じ範囲を指すと読まない」「機能の一覧を作ることだと読まない」「初めに全部を決めきることだと読まない」。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="1233" fill="#ffffff"/>
<rect x="574.9" y="110" width="530.2" height="723" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">要件定義</text>
<rect x="574.9" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="649.9" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="649.9" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="649.9,70 649.9,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M641.9,94.0 L649.9,110 L657.9,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="659.9" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="574.9" y1="178" x2="1105.1" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="576.4" y="468" width="527.2" height="34.5" fill="#fff1c2"/>
<text x="592.9" y="492" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="576.4" y="797" width="527.2" height="34.5" fill="#fff1c2"/>
<text x="592.9" y="821" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#要件定義を一旦どう定義するか" aria-label="性質「決めること」の章へ"><title>性質「決めること」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="185" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="219" font-size="19" text-anchor="start" fill="#0f172a">決めること = 作るものが何を満たせばよいか</text>
</a>
<a class="uml-link" href="#要件定義を一旦どう定義するか" aria-label="性質「入力」の章へ"><title>性質「入力」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="241" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="275" font-size="19" text-anchor="start" fill="#0f172a">入力 = 関わる人の望みと必要</text>
</a>
<a class="uml-link" href="#要件定義を一旦どう定義するか" aria-label="性質「出力」の章へ"><title>性質「出力」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="297" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="331" font-size="19" text-anchor="start" fill="#0f172a">出力 = 合意できる形に書き表した要件</text>
</a>
<a class="uml-link" href="#要件は何に分けて書かれるか" aria-label="性質「書くものの区分」の章へ"><title>性質「書くものの区分」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="353" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="387" font-size="19" text-anchor="start" fill="#0f172a">書くものの区分 = 業務要件・機能要件・非機能要件など</text>
</a>
<a class="uml-link" href="#要件定義を作ることはプロジェクトデザインと言えるか" aria-label="性質「日程と体制の置き場」の章へ"><title>性質「日程と体制の置き場」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="409" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="443" font-size="19" text-anchor="start" fill="#0f172a">日程と体制の置き場 = 計画の側に置かれることがある</text>
</a>
<line x1="574.9" y1="504" x2="1105.1" y2="504" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="メソッド「引き出す」の章へ"><title>メソッド「引き出す」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="511" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="545" font-size="19" text-anchor="start" fill="#0f172a">引き出す()</text>
</a>
<a class="uml-link" href="#標準に共通する仕事" aria-label="メソッド「分析する」の章へ"><title>メソッド「分析する」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="567" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="601" font-size="19" text-anchor="start" fill="#0f172a">分析する()</text>
</a>
<a class="uml-link" href="#標準に共通する仕事" aria-label="メソッド「書く」の章へ"><title>メソッド「書く」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="623" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="657" font-size="19" text-anchor="start" fill="#0f172a">書く()</text>
</a>
<a class="uml-link" href="#標準に共通する仕事" aria-label="メソッド「確かめる」の章へ"><title>メソッド「確かめる」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="679" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="713" font-size="19" text-anchor="start" fill="#0f172a">確かめる()</text>
</a>
<a class="uml-link" href="#標準に共通する仕事" aria-label="メソッド「管理する」の章へ"><title>メソッド「管理する」の章へ</title>
<rect class="uml-link__hit" x="580.9" y="735" width="518.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="592.9" y="769" font-size="19" text-anchor="start" fill="#0f172a">管理する()</text>
</a>
<a class="uml-link" href="project-management.html" aria-label="プロジェクトマネジメントのページへ"><title>プロジェクトマネジメントのページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="13" text-anchor="middle" fill="#0f172a">プロジェクトマネジメント</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="59.0" font-size="14" text-anchor="start" fill="#334155">要求を満たすことが届く先（PMI）</text>
<polyline points="230,66.0 476,66.0 574.9,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="plan.html" aria-label="計画のページへ"><title>計画のページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">計画</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="143.0" font-size="11" text-anchor="start" fill="#334155">日程や体制は、計画の側に置かれることがある</text>
<polyline points="230,150.0 476,150.0 574.9,150.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">要望</text>
<text x="256" y="212.0" font-size="13" text-anchor="start" fill="#334155">«区別» 望みや困りごとで、</text>
<text x="256" y="227.0" font-size="13" text-anchor="start" fill="#334155">まだ整理していない</text>
<polyline points="574.9,234.0 476,234.0 230,234.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,226.0 L230,234.0 L246.0,242.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<rect x="20" y="292" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="325.0" font-size="20" text-anchor="middle" fill="#0f172a">設計</text>
<text x="256" y="296.0" font-size="13" text-anchor="start" fill="#334155">«区別» どう実現するかを決める。</text>
<text x="256" y="311.0" font-size="13" text-anchor="start" fill="#334155">境目は見る位置で動く</text>
<polyline points="574.9,318.0 476,318.0 230,318.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,310.0 L230,318.0 L246.0,326.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M1170 40H1408L1420 52V84H1170Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 40V52H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1295" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：保留</text>
</a>
<polyline points="1105.1,154 1144,154 1144,62 1170,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="100" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="122" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="145" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1105.1,134 1130,134 1130,128 1154.0,128.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,128 L1154.0,136.0 L1154.0,120.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,869 840.0,849.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,833 L848.0,849.0 L832.0,849.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="861" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 言い方</text>
<line x1="12" y1="869" x2="1275.0" y2="869" stroke="#6d28d9" stroke-width="2"/>
<line x1="405.0" y1="869" x2="405.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="「辞典の説明」の章へ"><title>「辞典の説明」の章へ</title>
<rect x="275.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="405.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">辞典の説明</text>
</a>
<line x1="695.0" y1="869" x2="695.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="「国際規格（29148）」の章へ"><title>「国際規格（29148）」の章へ</title>
<rect x="565.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">国際規格（29148）</text>
</a>
<line x1="985.0" y1="869" x2="985.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="「知識体系（SWEBOK など）」の章へ"><title>「知識体系（SWEBOK など）」の章へ</title>
<rect x="855.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">知識体系（SWEBOK など）</text>
</a>
<line x1="1275.0" y1="869" x2="1275.0" y2="903" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="「資格（IREB）」の章へ"><title>「資格（IREB）」の章へ</title>
<rect x="1145.0" y="903" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1275.0" y="938" font-size="17" text-anchor="middle" fill="#0f172a">資格（IREB）</text>
</a>
<line x1="12" y1="969" x2="985.0" y2="969" stroke="#6d28d9" stroke-width="2"/>
<line x1="12" y1="869" x2="12" y2="969" stroke="#6d28d9" stroke-width="2"/>
<line x1="695.0" y1="969" x2="695.0" y2="1003" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="「日本の公的な手引き」の章へ"><title>「日本の公的な手引き」の章へ</title>
<rect x="565.0" y="1003" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="1038" font-size="17" text-anchor="middle" fill="#0f172a">日本の公的な手引き</text>
</a>
<line x1="985.0" y1="969" x2="985.0" y2="1003" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#標準に共通する仕事" aria-label="「このサイトの一旦の定義」の章へ"><title>「このサイトの一旦の定義」の章へ</title>
<rect x="855.0" y="1003" width="260" height="56" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text class="uml-link__name" x="985.0" y="1038" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="700">このサイトの一旦の定義</text>
</a>
<path class="uml-link__edge" d="M20 1093H1408L1420 1105V1213H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 1093V1105H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="1127" font-size="17" text-anchor="start" fill="#0f172a">{どの標準も同じ範囲を指すと読まない}</text>
<text x="36" y="1159" font-size="17" text-anchor="start" fill="#0f172a">{機能の一覧を作ることだと読まない}</text>
<text x="36" y="1191" font-size="17" text-anchor="start" fill="#0f172a">{初めに全部を決めきることだと読まない}</text>
<polyline points="1105.1,813 1432,813 1432,1153.0 1420,1153.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>要件定義を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
