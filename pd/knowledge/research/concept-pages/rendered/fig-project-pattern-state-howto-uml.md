<details id="fig-project-pattern-state-howto-uml-props" data-peek hidden><summary>ステートを使うときの図のプロパティ</summary>

- 図の種類：UML のクラスの箱の中に、操作を順に行う流れ（アクティビティ図）を描いたもの
- ページの種類（ナレッジタイプ）：やり方（proc）
- クラス：「ステート」
- 操作：「1. 集める」「2. 指さす」「3. 絞る」「4. 置く」「5. 掘る」「6. 描く」「7. 通す」
- クラスを形にするページ：このページ（概念ページは無い）
- 行う人：「プロジェクトをデザインする人」
- 順に渡すもの：「状態の種類の一覧」→「いまの状態の一文」→「持ち主と、状態のプロパティ」→「現状と目標を置いた図」→「ギャップを埋めるものの一覧」→「状態遷移図」→「直した図」。一巡：応じ方が、また合わなくなった
- 脇に置くもの：「応じ方」（図の横に置く）
- 読み取り元：operations の印と、章・表
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>ステートを使うときの図</b> <a class="info-i" href="#fig-project-pattern-state-howto-uml-props" aria-label="ステートを使うときの図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-project-pattern-state-howto-uml" data-zoom data-zoom-title="ステートを使うときの図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 610" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="行う人は、プロジェクトをデザインする人。ステートのクラスの箱の中に、七つの操作を順に行う流れを描いた図。集めると、状態の種類の一覧が次へ渡る。指さすと、いまの状態の一文が渡る。絞ると、持ち主と、状態のプロパティが渡る。置くと、現状と目標を置いた図が渡る。掘ると、ギャップを埋めるものの一覧が渡る。描くと、状態遷移図が渡り、応じ方は図の横に置く。通すと、直した図になる。応じ方がまた合わなくなったら、一巡する。">
<rect width="100%" height="100%" fill="#ffffff"/>
<g transform="translate(0 130)">
<rect x="20" y="16" width="1460" height="448" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="750.0" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">ステート</text>
<line x1="20" y1="68" x2="1480" y2="68" stroke="#334155" stroke-width="2"/>
<circle cx="68" cy="236" r="13" fill="#0f172a"/>
<path d="M81.0,236 H113.0 M104.0,230 L113.0,236 L104.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M115.0,236 L132.0,219 L149.0,236 L132.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M149.0,236 H173.0 M164.0,230 L173.0,236 L164.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#1-集める--状態の種類を並べる" aria-label="「1. 集める」の章へ"><title>「1. 集める」の章へ</title>
<rect x="175.0" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="209.1" y="220.5" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">1.</text>
<text class="uml-link__name" x="209.1" y="236.1" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">集める()</text>
<text x="209.1" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M243.1,236 H267.1 M258.1,230 L267.1,236 L258.1,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="269.1" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="291.3" y="225.7" font-size="11" text-anchor="middle" fill="#0f172a">状態</text>
<text x="291.3" y="240.0" font-size="11" text-anchor="middle" fill="#0f172a">の種</text>
<text x="291.3" y="254.3" font-size="11" text-anchor="middle" fill="#0f172a">類の一覧</text>
<path d="M313.4,236 H337.4 M328.4,230 L337.4,236 L328.4,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#2-指さす--であると書く" aria-label="「2. 指さす」の章へ"><title>「2. 指さす」の章へ</title>
<rect x="339.4" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="373.5" y="220.5" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">2.</text>
<text class="uml-link__name" x="373.5" y="236.1" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">指さす()</text>
<text x="373.5" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M407.6,236 H431.6 M422.6,230 L431.6,236 L422.6,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="433.6" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="455.7" y="225.7" font-size="11" text-anchor="middle" fill="#0f172a">いま</text>
<text x="455.7" y="240.0" font-size="11" text-anchor="middle" fill="#0f172a">の状</text>
<text x="455.7" y="254.3" font-size="11" text-anchor="middle" fill="#0f172a">態の一文</text>
<path d="M477.9,236 H501.9 M492.9,230 L501.9,236 L492.9,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#3-絞る--何で決まるかを少しだけ選ぶ" aria-label="「3. 絞る」の章へ"><title>「3. 絞る」の章へ</title>
<rect x="503.9" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="537.9" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">3.</text>
<text class="uml-link__name" x="537.9" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">絞る()</text>
<text x="537.9" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M572.0,236 H596.0 M587.0,230 L596.0,236 L587.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="598.0" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="620.1" y="204.2" font-size="11" text-anchor="middle" fill="#0f172a">持ち</text>
<text x="620.1" y="218.5" font-size="11" text-anchor="middle" fill="#0f172a">主</text>
<text x="620.1" y="232.8" font-size="11" text-anchor="middle" fill="#0f172a">と、</text>
<text x="620.1" y="247.1" font-size="11" text-anchor="middle" fill="#0f172a">状態</text>
<text x="620.1" y="261.4" font-size="11" text-anchor="middle" fill="#0f172a">のプ</text>
<text x="620.1" y="275.7" font-size="11" text-anchor="middle" fill="#0f172a">ロパティ</text>
<path d="M642.3,236 H666.3 M657.3,230 L666.3,236 L657.3,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#4-置く--今の姿とありたい姿" aria-label="「4. 置く」の章へ"><title>「4. 置く」の章へ</title>
<rect x="668.3" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="702.4" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">4.</text>
<text class="uml-link__name" x="702.4" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">置く()</text>
<text x="702.4" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M736.4,236 H760.4 M751.4,230 L760.4,236 L751.4,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="762.4" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="784.6" y="218.5" font-size="11" text-anchor="middle" fill="#0f172a">現状</text>
<text x="784.6" y="232.8" font-size="11" text-anchor="middle" fill="#0f172a">と目</text>
<text x="784.6" y="247.1" font-size="11" text-anchor="middle" fill="#0f172a">標を</text>
<text x="784.6" y="261.4" font-size="11" text-anchor="middle" fill="#0f172a">置いた図</text>
<path d="M806.7,236 H830.7 M821.7,230 L830.7,236 L821.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#5-掘る--間を埋める資源と機会" aria-label="「5. 掘る」の章へ"><title>「5. 掘る」の章へ</title>
<rect x="832.7" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="866.8" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">5.</text>
<text class="uml-link__name" x="866.8" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">掘る()</text>
<text x="866.8" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M900.9,236 H924.9 M915.9,230 L924.9,236 L915.9,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="926.9" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="949.0" y="204.2" font-size="11" text-anchor="middle" fill="#0f172a">ギャ</text>
<text x="949.0" y="218.5" font-size="11" text-anchor="middle" fill="#0f172a">ップ</text>
<text x="949.0" y="232.8" font-size="11" text-anchor="middle" fill="#0f172a">を埋</text>
<text x="949.0" y="247.1" font-size="11" text-anchor="middle" fill="#0f172a">める</text>
<text x="949.0" y="261.4" font-size="11" text-anchor="middle" fill="#0f172a">もの</text>
<text x="949.0" y="275.7" font-size="11" text-anchor="middle" fill="#0f172a">の一覧</text>
<path d="M971.1,236 H995.1 M986.1,230 L995.1,236 L986.1,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#6-描く--丸と矢印状態ごとの応じ方" aria-label="「6. 描く」の章へ"><title>「6. 描く」の章へ</title>
<rect x="997.1" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="1031.2" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">6.</text>
<text class="uml-link__name" x="1031.2" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">描く()</text>
<text x="1031.2" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M1031.2,282.0 V328.0 M1025.2,318.0 L1031.2,328.0 L1037.2,318.0" fill="none" stroke="#334155" stroke-width="2"/><rect x="987.1" y="330.0" width="88.1" height="72" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1031.2" y="358.5" font-size="18" text-anchor="middle" fill="#0f172a">応じ方</text>
<text x="1031.2" y="376.4" font-size="16" text-anchor="middle" fill="#64748b">図の横に</text>
<text x="1031.2" y="397.2" font-size="16" text-anchor="middle" fill="#64748b">置く</text>
<path d="M1065.3,236 H1089.3 M1080.3,230 L1089.3,236 L1080.3,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1091.3" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1113.4" y="232.8" font-size="11" text-anchor="middle" fill="#0f172a">状態</text>
<text x="1113.4" y="247.1" font-size="11" text-anchor="middle" fill="#0f172a">遷移図</text>
<path d="M1135.6,236 H1159.6 M1150.6,230 L1159.6,236 L1150.6,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#7-通す--一つの話で確かめる" aria-label="「7. 通す」の章へ"><title>「7. 通す」の章へ</title>
<rect x="1161.6" y="190.0" width="68.1" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="1195.6" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">7.</text>
<text class="uml-link__name" x="1195.6" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">通す()</text>
<text x="1195.6" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M1229.7,236 H1253.7 M1244.7,230 L1253.7,236 L1244.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1255.7" y="204.0" width="44.3" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1277.9" y="231.9" font-size="14" text-anchor="middle" fill="#0f172a">直し</text>
<text x="1277.9" y="250.1" font-size="14" text-anchor="middle" fill="#0f172a">た図</text>
<path d="M1300.0,236 H1324.0 M1315.0,230 L1324.0,236 L1315.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M1326.0,236 L1343.0,219 L1360.0,236 L1343.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="1362.0" y="224" font-size="16" fill="#334155">[else]</text>
<path d="M1360.0,236 H1411.0 M1402.0,230 L1411.0,236 L1402.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<circle cx="1428.0" cy="236" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="1428.0" cy="236" r="9" fill="#0f172a"/>
<path d="M1343.0,219 V122 H132.0 V217 M126.0,206 L132.0,217 L138.0,206" fill="none" stroke="#c2410c" stroke-width="2"/><text x="737.5" y="110" font-size="18" text-anchor="middle" fill="#c2410c">[応じ方が、また合わなくなった]</text>
</g>
<g fill="none" stroke="#0f766e" stroke-width="2.2"><circle cx="750.0" cy="24" r="11"/><path d="M750.0,35 V64 M730.0,46 H770.0 M750.0,64 L735.0,86 M750.0,64 L765.0,86"/></g>
<text x="750.0" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">プロジェクトをデザインする人</text>
<path d="M750.0,120 V144 M744.0,133 L750.0,144 L756.0,133" fill="none" stroke="#0f766e" stroke-width="1.6"/>
<text x="764.0" y="139.0" font-size="15" fill="#0f766e">行う</text>
</svg>
<figcaption>七つの手順で、何が次へ渡り、何を脇に残すか（印と章から描いた図）</figcaption>
</figure>
