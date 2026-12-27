<details id="fig-project-pattern-state-uml-props" data-peek hidden><summary>ステートを使うときの図のプロパティ</summary>

- 図の種類：UML のクラスの箱の中に、操作を順に行う流れ（アクティビティ図）を描いたもの
- ページの種類（ナレッジタイプ）：やり方（proc）
- クラス：「ステート」
- 操作：「1. 一件を選ぶ」「2. 問いを決める」「3. 区切る」「4. 間を書く」「5. 先を描く」「6. 描き直す」
- クラスを形にするページ：このページ（概念ページは無い）
- 行う人：「心の動きを書き表す人」
- 順に渡すもの：「一件の話」→「同じ問い」→「応じ方の並び」→「矢印の付いた図」→「先の道」→「起きたことの入った図」。戻る線：［時がたち、応じ方がまた変わった］なら 1 へ、［切れ目が見つからない］なら 2 へ
- 読み取り元：operations の印と、章・表
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>ステートを使うときの図</b> <a class="info-i" href="#fig-project-pattern-state-uml-props" aria-label="ステートを使うときの図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-project-pattern-state-uml" data-zoom data-zoom-title="ステートを使うときの図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 510" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="行う人は、心の動きを書き表す人。ステートのクラスの箱の中に、六つの操作を順に行う流れを描いた図。一件を選ぶと、一件の話が次へ渡る。問いを決めると、同じ問いが渡る。区切ると、応じ方の並びが渡る。間を書くと、矢印の付いた図が渡る。先を描くと、先の道が渡る。描き直すと、起きたことの入った図になる。時がたち、応じ方がまた変わったら、一巡する。切れ目が見つからないときは、二へ戻る。">
<rect width="100%" height="100%" fill="#ffffff"/>
<g transform="translate(0 130)">
<rect x="20" y="16" width="1460" height="348" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="750.0" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">ステート</text>
<line x1="20" y1="68" x2="1480" y2="68" stroke="#334155" stroke-width="2"/>
<circle cx="68" cy="236" r="13" fill="#0f172a"/>
<path d="M81.0,236 H113.0 M104.0,230 L113.0,236 L104.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M115.0,236 L132.0,219 L149.0,236 L132.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M149.0,236 H173.0 M164.0,230 L173.0,236 L164.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#1-一件を選ぶ--一人の一つの出来事にする" aria-label="「1. 一件を選ぶ」の章へ"><title>「1. 一件を選ぶ」の章へ</title>
<rect x="175.0" y="190.0" width="78.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="214.3" y="220.8" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">1.</text>
<text class="uml-link__name" x="214.3" y="235.1" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">一件を選ぶ()</text>
<text x="214.3" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M253.7,236 H277.7 M268.7,230 L277.7,236 L268.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="279.7" y="204.0" width="51.1" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="305.3" y="231.1" font-size="17" text-anchor="middle" fill="#0f172a">一件</text>
<text x="305.3" y="253.2" font-size="17" text-anchor="middle" fill="#0f172a">の話</text>
<path d="M330.8,236 H354.8 M345.8,230 L354.8,236 L345.8,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M356.8,236 L373.8,219 L390.8,236 L373.8,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M390.8,236 H414.8 M405.8,230 L414.8,236 L405.8,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#2-問いを決める--くり返し出てくるものを一つ" aria-label="「2. 問いを決める」の章へ"><title>「2. 問いを決める」の章へ</title>
<rect x="416.8" y="190.0" width="78.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="456.2" y="213.7" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">2.</text>
<text class="uml-link__name" x="456.2" y="228.0" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">問いを決め</text>
<text class="uml-link__name" x="456.2" y="242.3" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">る()</text>
<text x="456.2" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M495.5,236 H519.5 M510.5,230 L519.5,236 L510.5,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="521.5" y="204.0" width="51.1" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="547.1" y="231.1" font-size="17" text-anchor="middle" fill="#0f172a">同じ</text>
<text x="547.1" y="253.2" font-size="17" text-anchor="middle" fill="#0f172a">問い</text>
<path d="M572.7,236 H596.7 M587.7,230 L596.7,236 L587.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#3-区切る--応じ方が変わった所で" aria-label="「3. 区切る」の章へ"><title>「3. 区切る」の章へ</title>
<rect x="598.7" y="190.0" width="78.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="638.0" y="219.9" font-size="14" text-anchor="middle" fill="#0f172a" font-weight="bold">3.</text>
<text class="uml-link__name" x="638.0" y="238.1" font-size="14" text-anchor="middle" fill="#0f172a" font-weight="bold">区切る()</text>
<text x="638.0" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M677.4,236 H701.4 M692.4,230 L701.4,236 L692.4,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="703.4" y="204.0" width="51.1" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="728.9" y="232.8" font-size="11" text-anchor="middle" fill="#0f172a">応じ方</text>
<text x="728.9" y="247.1" font-size="11" text-anchor="middle" fill="#0f172a">の並び</text>
<path d="M754.5,236 H778.5 M769.5,230 L778.5,236 L769.5,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#4-間を書く--何が変わったか" aria-label="「4. 間を書く」の章へ"><title>「4. 間を書く」の章へ</title>
<rect x="780.5" y="190.0" width="78.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="819.8" y="220.5" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">4.</text>
<text class="uml-link__name" x="819.8" y="236.1" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">間を書く()</text>
<text x="819.8" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M859.2,236 H883.2 M874.2,230 L883.2,236 L874.2,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="885.2" y="204.0" width="51.1" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="910.8" y="232.8" font-size="11" text-anchor="middle" fill="#0f172a">矢印の</text>
<text x="910.8" y="247.1" font-size="11" text-anchor="middle" fill="#0f172a">付いた図</text>
<path d="M936.3,236 H960.3 M951.3,230 L960.3,236 L951.3,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#5-先を描く--移りうる道を二つ以上" aria-label="「5. 先を描く」の章へ"><title>「5. 先を描く」の章へ</title>
<rect x="962.3" y="190.0" width="78.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="1001.7" y="220.5" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">5.</text>
<text class="uml-link__name" x="1001.7" y="236.1" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">先を描く()</text>
<text x="1001.7" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M1041.0,236 H1065.0 M1056.0,230 L1065.0,236 L1056.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1067.0" y="204.0" width="51.1" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1092.6" y="231.1" font-size="17" text-anchor="middle" fill="#0f172a">先の</text>
<text x="1092.6" y="253.2" font-size="17" text-anchor="middle" fill="#0f172a">道</text>
<path d="M1118.2,236 H1142.2 M1133.2,230 L1142.2,236 L1133.2,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#6-描き直す--時を置いて起きたことを足す" aria-label="「6. 描き直す」の章へ"><title>「6. 描き直す」の章へ</title>
<rect x="1144.2" y="190.0" width="78.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="1183.5" y="220.5" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">6.</text>
<text class="uml-link__name" x="1183.5" y="236.1" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">描き直す()</text>
<text x="1183.5" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M1222.9,236 H1246.9 M1237.9,230 L1246.9,236 L1237.9,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1248.9" y="204.0" width="51.1" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1274.4" y="225.7" font-size="11" text-anchor="middle" fill="#0f172a">起きた</text>
<text x="1274.4" y="240.0" font-size="11" text-anchor="middle" fill="#0f172a">ことの</text>
<text x="1274.4" y="254.3" font-size="11" text-anchor="middle" fill="#0f172a">入った図</text>
<path d="M1300.0,236 H1324.0 M1315.0,230 L1324.0,236 L1315.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M1326.0,236 L1343.0,219 L1360.0,236 L1343.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="1362.0" y="224" font-size="16" fill="#334155">[else]</text>
<path d="M1360.0,236 H1411.0 M1402.0,230 L1411.0,236 L1402.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<circle cx="1428.0" cy="236" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="1428.0" cy="236" r="9" fill="#0f172a"/>
<path d="M1343.0,219 V122 H132.0 V217 M126.0,206 L132.0,217 L138.0,206" fill="none" stroke="#c2410c" stroke-width="2"/><text x="737.5" y="110" font-size="18" text-anchor="middle" fill="#c2410c">[時がたち、応じ方がまた変わった]</text>
<path d="M1343.0,253 V336 H373.8 V255 M367.8,266 L373.8,255 L379.8,266" fill="none" stroke="#1d4ed8" stroke-width="2"/><text x="858.4" y="324" font-size="18" text-anchor="middle" fill="#1d4ed8">[切れ目が見つからない]</text>
</g>
<g fill="none" stroke="#0f766e" stroke-width="2.2"><circle cx="750.0" cy="24" r="11"/><path d="M750.0,35 V64 M730.0,46 H770.0 M750.0,64 L735.0,86 M750.0,64 L765.0,86"/></g>
<text x="750.0" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">心の動きを書き表す人</text>
<path d="M750.0,120 V144 M744.0,133 L750.0,144 L756.0,133" fill="none" stroke="#0f766e" stroke-width="1.6"/>
<text x="764.0" y="139.0" font-size="15" fill="#0f766e">行う</text>
</svg>
<figcaption>六つの手順で、何が次へ渡るか（印と章から描いた図）</figcaption>
</figure>
