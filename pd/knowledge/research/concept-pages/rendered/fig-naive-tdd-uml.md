<details id="fig-naive-tdd-uml-props" data-peek hidden><summary>「素朴なテスト駆動開発」を使うときの図のプロパティ</summary>

- 図の種類：UML のクラスの箱の中に、操作を順に行う流れ（アクティビティ図）を描いたもの
- ページの種類（ナレッジタイプ）：やり方（proc）
- クラス：「素朴なテスト駆動開発」
- 操作：「1. 一つ決める」「2. 見て確かめる」「3. 分かったことで、次を決める」
- クラスを形にするページ：このページ（概念ページは無い）
- 行う人：「作る者、判断する者」
- 順に渡すもの：「決めたもの一つ」→「判断する者の答え」→「次に決めること」。一巡：決めるものが、まだ残っている
- 読み取り元：operations の印と、章・表
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>「素朴なテスト駆動開発」を使うときの図</b> <a class="info-i" href="#fig-naive-tdd-uml-props" aria-label="「素朴なテスト駆動開発」を使うときの図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-naive-tdd-uml" data-zoom data-zoom-title="「素朴なテスト駆動開発」を使うときの図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 480" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="行う人は、作る者と判断する者の二人。「素朴なテスト駆動開発」のクラスの箱の中に、三つの操作を順に行う流れを描いた図。一つ決めると、決めたもの一つが次へ渡る。見て確かめると、判断する者の答えが渡る。分かったことで次を決めると、次に決めることが渡り、決めるものがまだ残っていれば、一つ決めるへ戻る。">
<rect width="100%" height="100%" fill="#ffffff"/>
<g transform="translate(0 130)">
<rect x="20" y="16" width="1460" height="318" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="750.0" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">素朴なテスト駆動開発</text>
<line x1="20" y1="68" x2="1480" y2="68" stroke="#334155" stroke-width="2"/>
<circle cx="68" cy="236" r="13" fill="#0f172a"/>
<path d="M81.0,236 H113.0 M104.0,230 L113.0,236 L104.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M115.0,236 L132.0,219 L149.0,236 L132.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M149.0,236 H173.0 M164.0,230 L173.0,236 L164.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#1-一つ決める--小さく一つだけ" aria-label="「1. 一つ決める」の章へ"><title>「1. 一つ決める」の章へ</title>
<rect x="175.0" y="190.0" width="201.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="275.5" y="231.6" font-size="21" text-anchor="middle" fill="#0f172a" font-weight="bold">1. 一つ決める()</text>
<text x="275.5" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 1</text>
</a>
<path d="M376.0,236 H400.0 M391.0,230 L400.0,236 L391.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="402.0" y="204.0" width="130.7" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="467.3" y="241.8" font-size="16" text-anchor="middle" fill="#0f172a">決めたもの一つ</text>
<path d="M532.7,236 H556.7 M547.7,230 L556.7,236 L547.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#2-見て確かめる--合うか合わないか" aria-label="「2. 見て確かめる」の章へ"><title>「2. 見て確かめる」の章へ</title>
<rect x="558.7" y="190.0" width="201.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="659.2" y="231.2" font-size="20" text-anchor="middle" fill="#0f172a" font-weight="bold">2. 見て確かめる()</text>
<text x="659.2" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M759.7,236 H783.7 M774.7,230 L783.7,236 L774.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="785.7" y="204.0" width="130.7" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="851.0" y="230.8" font-size="18" text-anchor="middle" fill="#0f172a">判断する者の</text>
<text x="851.0" y="254.2" font-size="18" text-anchor="middle" fill="#0f172a">答え</text>
<path d="M916.3,236 H940.3 M931.3,230 L940.3,236 L931.3,242" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#3-分かったことで次を決める--直すか進むか" aria-label="「3. 分かったことで、次を決める」の章へ"><title>「3. 分かったことで、次を決める」の章へ</title>
<rect x="942.3" y="190.0" width="201.0" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text class="uml-link__name" x="1042.8" y="218.8" font-size="18" text-anchor="middle" fill="#0f172a" font-weight="bold">3. 分かったことで、</text>
<text class="uml-link__name" x="1042.8" y="242.2" font-size="18" text-anchor="middle" fill="#0f172a" font-weight="bold">次を決める()</text>
<text x="1042.8" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
</a>
<path d="M1143.3,236 H1167.3 M1158.3,230 L1167.3,236 L1158.3,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1169.3" y="204.0" width="130.7" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1234.7" y="241.8" font-size="16" text-anchor="middle" fill="#0f172a">次に決めること</text>
<path d="M1300.0,236 H1324.0 M1315.0,230 L1324.0,236 L1315.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M1326.0,236 L1343.0,219 L1360.0,236 L1343.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="1362.0" y="224" font-size="16" fill="#334155">[else]</text>
<path d="M1360.0,236 H1411.0 M1402.0,230 L1411.0,236 L1402.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<circle cx="1428.0" cy="236" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="1428.0" cy="236" r="9" fill="#0f172a"/>
<path d="M1343.0,219 V122 H132.0 V217 M126.0,206 L132.0,217 L138.0,206" fill="none" stroke="#c2410c" stroke-width="2"/><text x="737.5" y="110" font-size="18" text-anchor="middle" fill="#c2410c">[決めるものが、まだ残っている]</text>
</g>
<g fill="none" stroke="#0f766e" stroke-width="2.2"><circle cx="650.0" cy="24" r="11"/><path d="M650.0,35 V64 M630.0,46 H670.0 M650.0,64 L635.0,86 M650.0,64 L665.0,86"/></g>
<text x="650.0" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">作る者</text>
<path d="M650.0,120 V144 M644.0,133 L650.0,144 L656.0,133" fill="none" stroke="#0f766e" stroke-width="1.6"/>
<text x="664.0" y="139.0" font-size="15" fill="#0f766e">行う</text>
<g fill="none" stroke="#0f766e" stroke-width="2.2"><circle cx="850.0" cy="24" r="11"/><path d="M850.0,35 V64 M830.0,46 H870.0 M850.0,64 L835.0,86 M850.0,64 L865.0,86"/></g>
<text x="850.0" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">判断する者</text>
<path d="M850.0,120 V144 M844.0,133 L850.0,144 L856.0,133" fill="none" stroke="#0f766e" stroke-width="1.6"/>
<text x="864.0" y="139.0" font-size="15" fill="#0f766e">行う</text>
</svg>
<figcaption>三つの手順で、何が次へ渡るか（印と章から描いた図）</figcaption>
</figure>
