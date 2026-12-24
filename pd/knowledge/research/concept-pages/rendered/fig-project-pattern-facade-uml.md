<details id="fig-project-pattern-facade-uml-props" data-peek hidden><summary>ファサードを使うときの図のプロパティ</summary>

- 図の種類：UML のクラスの箱の中に、操作を順に行う流れ（アクティビティ図）を描いたもの
- ページの種類（ナレッジタイプ）：やり方（proc）
- クラス：「ファサード」
- 操作：「1. 囲む」「2. つなぐ」「3. 名付ける」「4. くり返す」「5. 持ち上げる」
- クラスを形にするページ：このページ（概念ページは無い）
- 行う人：「プロジェクトをデザインする人」
- 順に渡すもの：「丸の集まり」→「線の図」→「名前の付いた線」→「描き直した図」→「入口のツリー」。戻る線：［迷った所が、言葉の足りない所］なら 1 へ、［迷った所が、つながりの見えない所］なら 2 へ
- 脇に置くもの：「横の線」（消さずにリンクで残す）
- 読み取り元：operations の印と、章・表
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>ファサードを使うときの図</b> <a class="info-i" href="#fig-project-pattern-facade-uml-props" aria-label="ファサードを使うときの図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-project-pattern-facade-uml" data-zoom data-zoom-title="ファサードを使うときの図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 610" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="行う人は、プロジェクトをデザインする人。ファサードのクラスの箱の中に、五つの操作を順に行う流れを描いた図。囲むと、丸の集まりが次へ渡る。つなぐと、線の図が渡る。名付けると、名前の付いた線が渡る。くり返すと、描き直した図が渡る。持ち上げると、入口のツリーになり、横の線は消さずにリンクで残す。迷った所が、言葉の足りない所なら 1 へ、つながりの見えない所なら 2 へ戻る。">
<rect width="100%" height="100%" fill="#ffffff"/>
<g transform="translate(0 130)">
<rect x="20" y="16" width="1460" height="448" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="750.0" y="50" font-size="24" text-anchor="middle" font-weight="bold" fill="#0f172a">ファサード</text>
<line x1="20" y1="68" x2="1480" y2="68" stroke="#334155" stroke-width="2"/>
<circle cx="68" cy="236" r="13" fill="#0f172a"/>
<path d="M81.0,236 H113.0 M104.0,230 L113.0,236 L104.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M115.0,236 L132.0,219 L149.0,236 L132.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M149.0,236 H173.0 M164.0,230 L173.0,236 L164.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="175.0" y="190.0" width="100.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text x="225.4" y="229.8" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">1. 囲む()</text>
<text x="225.4" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 3</text>
<path d="M275.7,236 H299.7 M290.7,230 L299.7,236 L290.7,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="301.7" y="204.0" width="65.5" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="334.5" y="231.4" font-size="16" text-anchor="middle" fill="#0f172a">丸の集</text>
<text x="334.5" y="252.2" font-size="16" text-anchor="middle" fill="#0f172a">まり</text>
<path d="M367.2,236 H391.2 M382.2,230 L391.2,236 L382.2,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M393.2,236 L410.2,219 L427.2,236 L410.2,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M427.2,236 H451.2 M442.2,230 L451.2,236 L442.2,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="453.2" y="190.0" width="100.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text x="503.6" y="218.2" font-size="20" text-anchor="middle" fill="#0f172a" font-weight="bold">2.</text>
<text x="503.6" y="244.2" font-size="20" text-anchor="middle" fill="#0f172a" font-weight="bold">つなぐ()</text>
<text x="503.6" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
<path d="M553.9,236 H577.9 M568.9,230 L577.9,236 L568.9,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="579.9" y="204.0" width="65.5" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="612.7" y="241.8" font-size="16" text-anchor="middle" fill="#0f172a">線の図</text>
<path d="M645.4,236 H669.4 M660.4,230 L669.4,236 L660.4,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="671.4" y="190.0" width="100.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text x="721.8" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">3.</text>
<text x="721.8" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">名付ける()</text>
<text x="721.8" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
<path d="M772.1,236 H796.1 M787.1,230 L796.1,236 L787.1,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="798.1" y="204.0" width="65.5" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="830.9" y="232.5" font-size="12" text-anchor="middle" fill="#0f172a">名前の付</text>
<text x="830.9" y="248.1" font-size="12" text-anchor="middle" fill="#0f172a">いた線</text>
<path d="M863.6,236 H887.6 M878.6,230 L887.6,236 L878.6,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="889.6" y="190.0" width="100.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text x="940.0" y="219.4" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">4.</text>
<text x="940.0" y="240.2" font-size="16" text-anchor="middle" fill="#0f172a" font-weight="bold">くり返す()</text>
<text x="940.0" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 2</text>
<path d="M990.3,236 H1014.3 M1005.3,230 L1014.3,236 L1005.3,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1016.3" y="204.0" width="65.5" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1049.1" y="231.4" font-size="16" text-anchor="middle" fill="#0f172a">描き直</text>
<text x="1049.1" y="252.2" font-size="16" text-anchor="middle" fill="#0f172a">した図</text>
<path d="M1081.8,236 H1105.8 M1096.8,230 L1105.8,236 L1096.8,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1107.8" y="190.0" width="100.7" height="92" rx="22" fill="#f8fafc" stroke="#2e3a6e" stroke-width="2.2"/>
<text x="1158.2" y="220.2" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">5.</text>
<text x="1158.2" y="237.1" font-size="13" text-anchor="middle" fill="#0f172a" font-weight="bold">持ち上げる()</text>
<text x="1158.2" y="265.8" font-size="16" text-anchor="middle" fill="#64748b">問い 3</text>
<path d="M1158.2,282.0 V328.0 M1152.2,318.0 L1158.2,328.0 L1164.2,318.0" fill="none" stroke="#334155" stroke-width="2"/><rect x="1097.8" y="330.0" width="120.7" height="72" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1158.2" y="358.5" font-size="18" text-anchor="middle" fill="#0f172a">横の線</text>
<text x="1158.2" y="376.4" font-size="16" text-anchor="middle" fill="#64748b">消さずにリン</text>
<text x="1158.2" y="397.2" font-size="16" text-anchor="middle" fill="#64748b">クで残す</text>
<path d="M1208.5,236 H1232.5 M1223.5,230 L1232.5,236 L1223.5,242" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="1234.5" y="204.0" width="65.5" height="64" fill="#f0fdfa" stroke="#0f766e" stroke-width="1.8"/>
<text x="1267.3" y="231.4" font-size="16" text-anchor="middle" fill="#0f172a">入口の</text>
<text x="1267.3" y="252.2" font-size="16" text-anchor="middle" fill="#0f172a">ツリー</text>
<path d="M1300.0,236 H1324.0 M1315.0,230 L1324.0,236 L1315.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<path d="M1326.0,236 L1343.0,219 L1360.0,236 L1343.0,253 Z" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="1362.0" y="224" font-size="16" fill="#334155">[else]</text>
<path d="M1360.0,236 H1411.0 M1402.0,230 L1411.0,236 L1402.0,242" fill="none" stroke="#334155" stroke-width="2"/>
<circle cx="1428.0" cy="236" r="15" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="1428.0" cy="236" r="9" fill="#0f172a"/>
<path d="M1343.0,219 V122 H132.0 V217 M126.0,206 L132.0,217 L138.0,206" fill="none" stroke="#c2410c" stroke-width="2"/><text x="737.5" y="110" font-size="18" text-anchor="middle" fill="#c2410c">[迷った所が、言葉の足りない所]</text>
<path d="M1343.0,253 V436 H410.2 V255 M404.2,266 L410.2,255 L416.2,266" fill="none" stroke="#1d4ed8" stroke-width="2"/><text x="876.6" y="424" font-size="18" text-anchor="middle" fill="#1d4ed8">[迷った所が、つながりの見えない所]</text>
</g>
<g fill="none" stroke="#0f766e" stroke-width="2.2"><circle cx="750.0" cy="24" r="11"/><path d="M750.0,35 V64 M730.0,46 H770.0 M750.0,64 L735.0,86 M750.0,64 L765.0,86"/></g>
<text x="750.0" y="110" font-size="19" text-anchor="middle" font-weight="bold" fill="#0f172a">プロジェクトをデザインする人</text>
<path d="M750.0,120 V144 M744.0,133 L750.0,144 L756.0,133" fill="none" stroke="#0f766e" stroke-width="1.6"/>
<text x="764.0" y="139.0" font-size="15" fill="#0f766e">行う</text>
</svg>
<figcaption>五つの手順で、何が次へ渡り、何を脇に残すか（印と章から描いた図）</figcaption>
</figure>
