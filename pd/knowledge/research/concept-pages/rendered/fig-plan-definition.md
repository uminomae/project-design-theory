<details id="fig-plan-definition-props" data-peek hidden><summary>計画のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「計画」
- 性質（属性）：「時」「考えるもの」「二つの面」「外れるわけ」「あてにするもの」
- メソッド：「計画する」
- つながり（関連）：「意思決定」「デザイン」「設計」「変化への対応」
- 区別するもの：「創発的戦略」
- 制約：「形式化した手続きだけを計画と読まない」「従来の方法を捨てよと読まない」
- 下位の組（言い方）：「辞書」「事典」「ミンツバーグの狭い定義」「このサイトの一旦の定義」
- 満たす約束（«interface»）：「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>計画のクラス図</b> <a class="info-i" href="#fig-plan-definition-props" aria-label="計画のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-plan-definition" data-zoom data-zoom-title="計画のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 855" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「計画」のクラスがあります。性質は、「時」（行う前に考えておく）、「考えるもの」（目指すものと、手段や順序）、「二つの面」（考えることと、その中身）、「外れるわけ」（変動の予測・合意の欠けなど）、「あてにするもの」（その場で足りない所を埋める）です。メソッドは、「計画する」（行う前に、目指すものと、そこへ向かう手段や順序を考えておく（どれにするかを決めるのは、意思決定））です。下位の組「言い方」に、「辞書」「事典」「ミンツバーグの狭い定義」「このサイトの一旦の定義」が並びます（「このサイトの一旦の定義」を強めて描きます）。つながりの線が、「意思決定」（どれにするかを決める）、「デザイン」（厄介な問題が受け継がれた）、「設計」（意図が途中で育つ）、「変化への対応」（計画に従うより価値を置く）へ伸びます。区別の線が、「創発的戦略」（行いの型で形になる）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。読み違えを止める二つの制約の注があります：「形式化した手続きだけを計画と読まない」「従来の方法を捨てよと読まない」。未完成の印が、プロパティの欄（名の無い線 2 本）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="855" fill="#ffffff"/>
<rect x="612.9" y="110" width="454.2" height="477" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">計画</text>
<rect x="612.9" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="687.9" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="687.9" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="687.9,70 687.9,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M679.9,94.0 L687.9,110 L695.9,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="697.9" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="612.9" y1="178" x2="1067.1" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="614.4" y="468" width="451.2" height="34.5" fill="#fff1c2"/>
<text x="630.9" y="492" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：名の無い線 2 本</text>
<rect x="614.4" y="551" width="451.2" height="34.5" fill="#fff1c2"/>
<text x="630.9" y="575" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<text x="630.9" y="219" font-size="19" text-anchor="start" fill="#0f172a">時 = 行う前に考えておく</text>
<text x="630.9" y="275" font-size="19" text-anchor="start" fill="#0f172a">考えるもの = 目指すものと、手段や順序</text>
<text x="630.9" y="331" font-size="19" text-anchor="start" fill="#0f172a">二つの面 = 考えることと、その中身</text>
<a class="uml-link" href="#計画はなぜ外れるとされているか" aria-label="性質「外れるわけ」の章へ"><title>性質「外れるわけ」の章へ</title>
<rect class="uml-link__hit" x="618.9" y="353" width="442.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="630.9" y="387" font-size="19" text-anchor="start" fill="#0f172a">外れるわけ = 変動の予測・合意の欠けなど</text>
</a>
<a class="uml-link" href="#計画どおりに進まないことはどう書かれてきたか" aria-label="性質「あてにするもの」の章へ"><title>性質「あてにするもの」の章へ</title>
<rect class="uml-link__hit" x="618.9" y="409" width="442.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="630.9" y="443" font-size="19" text-anchor="start" fill="#0f172a">あてにするもの = その場で足りない所を埋める</text>
</a>
<line x1="612.9" y1="504" x2="1067.1" y2="504" stroke="#2e3a6e" stroke-width="2"/>
<text x="630.9" y="534" font-size="19" text-anchor="start" fill="#0f172a">計画する()</text>
<a class="uml-link" href="decision-making.html" aria-label="意思決定のページへ"><title>意思決定のページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">意思決定</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="59.0" font-size="15" text-anchor="start" fill="#334155">どれにするかを決める</text>
<polyline points="230,66.0 476,66.0 612.9,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="design.html" aria-label="デザインのページへ"><title>デザインのページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">デザイン</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="143.0" font-size="15" text-anchor="start" fill="#334155">厄介な問題が受け継がれた</text>
<polyline points="230,150.0 476,150.0 612.9,150.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">設計</text>
<text x="238" y="227.0" font-size="15" text-anchor="start" fill="#334155">意図が途中で育つ</text>
<polyline points="230,234.0 476,234.0 612.9,234.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="292" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="325.0" font-size="20" text-anchor="middle" fill="#0f172a">変化への対応</text>
<text x="238" y="311.0" font-size="15" text-anchor="start" fill="#334155">計画に従うより価値を置く</text>
<polyline points="230,318.0 476,318.0 612.9,318.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="376" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="409.0" font-size="20" text-anchor="middle" fill="#0f172a">創発的戦略</text>
<text x="256" y="395.0" font-size="15" text-anchor="start" fill="#334155">«区別» 行いの型で形になる</text>
<polyline points="612.9,402.0 476,402.0 230,402.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,394.0 L230,402.0 L246.0,410.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1170" y="40" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1295" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1295" y="85" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1067.1,134 1130,134 1130,68 1154.0,68.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1170,68 L1154.0,76.0 L1154.0,60.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,623 840.0,603.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,587 L848.0,603.0 L832.0,603.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="615" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 言い方</text>
<line x1="435.0" y1="623" x2="1245.0" y2="623" stroke="#6d28d9" stroke-width="2"/>
<line x1="435.0" y1="623" x2="435.0" y2="657" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#何を計画と呼ぶか" aria-label="「辞書」の章へ"><title>「辞書」の章へ</title>
<rect x="315.0" y="657" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="435.0" y="692" font-size="17" text-anchor="middle" fill="#0f172a">辞書</text>
</a>
<line x1="705.0" y1="623" x2="705.0" y2="657" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#何を計画と呼ぶか" aria-label="「事典」の章へ"><title>「事典」の章へ</title>
<rect x="585.0" y="657" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="705.0" y="692" font-size="17" text-anchor="middle" fill="#0f172a">事典</text>
</a>
<line x1="975.0" y1="623" x2="975.0" y2="657" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#何を計画と呼ぶか" aria-label="「ミンツバーグの狭い定義」の章へ"><title>「ミンツバーグの狭い定義」の章へ</title>
<rect x="855.0" y="657" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="975.0" y="692" font-size="17" text-anchor="middle" fill="#0f172a">ミンツバーグの狭い定義</text>
</a>
<line x1="1245.0" y1="623" x2="1245.0" y2="657" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#何を計画と呼ぶか" aria-label="「このサイトの一旦の定義」の章へ"><title>「このサイトの一旦の定義」の章へ</title>
<rect x="1125.0" y="657" width="240" height="56" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text class="uml-link__name" x="1245.0" y="692" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="700">このサイトの一旦の定義</text>
</a>
<path class="uml-link__edge" d="M20 747H1408L1420 759V835H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 747V759H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="781" font-size="17" text-anchor="start" fill="#0f172a">{形式化した手続きだけを計画と読まない}</text>
<text x="36" y="813" font-size="17" text-anchor="start" fill="#0f172a">{従来の方法を捨てよと読まない}</text>
<polyline points="1067.1,567 1432,567 1432,791.0 1420,791.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>計画を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
