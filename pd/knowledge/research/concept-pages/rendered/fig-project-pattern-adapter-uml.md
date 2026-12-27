<details id="fig-project-pattern-adapter-uml-props" data-peek hidden><summary>アダプターを使うときの図のプロパティ</summary>

- 図の種類：UML のクラスの箱の中に、操作を順に行う流れ（アクティビティ図）を描いたもの
- ページの種類（ナレッジタイプ）：やり方（proc）
- クラス：「アダプター」
- 操作：「1. 両側を書く」「2. つなぎ目を探す」「3. 表を作る」「4. 残りを挙げる」「5. 小さく通す」
- クラスを形にするページ：このページ（概念ページは無い）
- 行う人：「プロジェクトをデザインする人」
- 順に渡すもの：「両側の言葉」→「つなぎ目」→「対応の表」→「確かめる表」→「直した表」。一巡：合わない所が見つかるたびに、一巡する
- 脇に置くもの：「当たらない所」（消さずに並べておく）
- 読み取り元：operations の印と、章・表
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>アダプターを使うときの図</b> <a class="info-i" href="#fig-project-pattern-adapter-uml-props" aria-label="アダプターを使うときの図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-project-pattern-adapter-uml" data-zoom data-zoom-title="アダプターを使うときの図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 610" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="行う人は、プロジェクトをデザインする人。アダプターのクラスの箱の中に、五つの操作を順に行う流れを描いた図。両側を書くと、両側の言葉が次へ渡る。つなぎ目を探すと、つなぎ目が渡る。表を作ると、対応の表が渡る。残りを挙げると、確かめる表が渡り、当たらない所は消さずに並べておく。小さく通すと、直した表になる。合わない所が見つかるたびに、一巡する。">
<rect width="100%" height="100%" fill="#ffffff"/>
<g transform="translate(0 130)">
<rect x="20" y="16" width="1460" height="448" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="750.0" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">アダプター</text>
<line x1="20" y1="68" x2="1480" y2="68" stroke="#334155" stroke-width="2"/>
<circle cx="68" cy="236" r="13" fill="#0f172a"/>
<path d="M81.0,236 H113.0 M104.0,230 L113.0,236 L104.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M115.0,236 L132.0,219 L149.0,236 L132.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M149.0,236 H173.0 M164.0,230 L173.0,236 L164.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#1-両側を書く--それぞれの言葉のまま" aria-label="「1. 両側を書く」の章へ"><title>「1. 両側を書く」の章へ</title>
<rect x="175.0" y="190.0" width="108.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="229.0" y="219.9" font-size="14" text-anchor="middle" fill="#0f172a" font-weight="bold">1.</text>
<text class="uml-link__name" x="229.0" y="238.1" font-size="14" text-anchor="middle" fill="#0f172a" font-weight="bold">両側を書く()</text>
<text x="229.0" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M283.0,236 H307.0 M298.0,230 L307.0,236 L298.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="309.0" y="204.0" width="70.2" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="344.1" y="230.8" font-size="18" text-anchor="middle" fill="#0f172a">両側の</text>
<text x="344.1" y="254.2" font-size="18" text-anchor="middle" fill="#0f172a">言葉</text>
<path d="M379.2,236 H403.2 M394.2,230 L403.2,236 L394.2,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#2-つなぎ目を探す--同じものか同じ形か" aria-label="「2. つなぎ目を探す」の章へ"><title>「2. つなぎ目を探す」の章へ</title>
<rect x="405.2" y="190.0" width="108.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="459.2" y="220.8" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">2.</text>
<text class="uml-link__name" x="459.2" y="235.1" font-size="11" text-anchor="middle" fill="#0f172a" font-weight="bold">つなぎ目を探す()</text>
<text x="459.2" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 3</text>
</a>
<path d="M513.2,236 H537.2 M528.2,230 L537.2,236 L528.2,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="539.2" y="204.0" width="70.2" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="574.3" y="230.8" font-size="18" text-anchor="middle" fill="#0f172a">つなぎ</text>
<text x="574.3" y="254.2" font-size="18" text-anchor="middle" fill="#0f172a">目</text>
<path d="M609.4,236 H633.4 M624.4,230 L633.4,236 L624.4,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#3-表を作る--何を何に当てるか" aria-label="「3. 表を作る」の章へ"><title>「3. 表を作る」の章へ</title>
<rect x="635.4" y="190.0" width="108.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="689.4" y="219.1" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="bold">3.</text>
<text class="uml-link__name" x="689.4" y="241.2" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="bold">表を作る()</text>
<text x="689.4" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M743.4,236 H767.4 M758.4,230 L767.4,236 L758.4,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="769.4" y="204.0" width="70.2" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="804.5" y="230.8" font-size="18" text-anchor="middle" fill="#0f172a">対応の</text>
<text x="804.5" y="254.2" font-size="18" text-anchor="middle" fill="#0f172a">表</text>
<path d="M839.6,236 H863.6 M854.6,230 L863.6,236 L854.6,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#4-残りを挙げる--当たらない所" aria-label="「4. 残りを挙げる」の章へ"><title>「4. 残りを挙げる」の章へ</title>
<rect x="865.6" y="190.0" width="108.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="919.6" y="220.5" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">4.</text>
<text class="uml-link__name" x="919.6" y="236.1" font-size="12" text-anchor="middle" fill="#0f172a" font-weight="bold">残りを挙げる()</text>
<text x="919.6" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M919.6,282.0 V328.0 M913.6,318.0 L919.6,328.0 L925.6,318.0" fill="none" stroke="#334155" stroke-width="2"/><rect x="855.6" y="330.0" width="128.0" height="72" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="919.6" y="358.5" font-size="18" text-anchor="middle" fill="#0f172a">当たらない所</text>
<text x="919.6" y="376.4" font-size="16" text-anchor="middle" fill="#64748b">消さずに並べて</text>
<text x="919.6" y="397.2" font-size="16" text-anchor="middle" fill="#64748b">おく</text>
<path d="M973.6,236 H997.6 M988.6,230 L997.6,236 L988.6,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="999.6" y="204.0" width="70.2" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1034.7" y="230.8" font-size="18" text-anchor="middle" fill="#0f172a">確かめ</text>
<text x="1034.7" y="254.2" font-size="18" text-anchor="middle" fill="#0f172a">る表</text>
<path d="M1069.8,236 H1093.8 M1084.8,230 L1093.8,236 L1084.8,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#5-小さく通す--一件だけ試して表を直す" aria-label="「5. 小さく通す」の章へ"><title>「5. 小さく通す」の章へ</title>
<rect x="1095.8" y="190.0" width="108.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="1149.8" y="219.9" font-size="14" text-anchor="middle" fill="#0f172a" font-weight="bold">5.</text>
<text class="uml-link__name" x="1149.8" y="238.1" font-size="14" text-anchor="middle" fill="#0f172a" font-weight="bold">小さく通す()</text>
<text x="1149.8" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M1203.8,236 H1227.8 M1218.8,230 L1227.8,236 L1218.8,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1229.8" y="204.0" width="70.2" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1264.9" y="230.8" font-size="18" text-anchor="middle" fill="#0f172a">直した</text>
<text x="1264.9" y="254.2" font-size="18" text-anchor="middle" fill="#0f172a">表</text>
<path d="M1300.0,236 H1324.0 M1315.0,230 L1324.0,236 L1315.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M1326.0,236 L1343.0,219 L1360.0,236 L1343.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="1362.0" y="224" font-size="16" fill="#334155">[else]</text>
<path d="M1360.0,236 H1411.0 M1402.0,230 L1411.0,236 L1402.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<circle cx="1428.0" cy="236" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="1428.0" cy="236" r="9" fill="#0f172a"/>
<path d="M1343.0,219 V122 H132.0 V217 M126.0,206 L132.0,217 L138.0,206" fill="none" stroke="#c2410c" stroke-width="2"/><text x="737.5" y="110" font-size="18" text-anchor="middle" fill="#c2410c">[合わない所が見つかるたびに、一巡する]</text>
</g>
<g fill="none" stroke="#0f766e" stroke-width="2.2"><circle cx="750.0" cy="24" r="11"/><path d="M750.0,35 V64 M730.0,46 H770.0 M750.0,64 L735.0,86 M750.0,64 L765.0,86"/></g>
<text x="750.0" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">プロジェクトをデザインする人</text>
<path d="M750.0,120 V144 M744.0,133 L750.0,144 L756.0,133" fill="none" stroke="#0f766e" stroke-width="1.6"/>
<text x="764.0" y="139.0" font-size="15" fill="#0f766e">行う</text>
</svg>
<figcaption>五つの手順で、何が次へ渡り、何を脇に残すか（印と章から描いた図）</figcaption>
</figure>
