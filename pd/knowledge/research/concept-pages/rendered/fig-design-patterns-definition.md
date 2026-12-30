<details id="fig-design-patterns-definition-props" data-peek hidden><summary>デザインパターンのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「デザインパターン」
- 性質（属性）：「中身」「渡し方」「種類」「出どころ」
- メソッド：「当てはめる」
- つながり（関連）：「ファサード」「アダプター」「ステート」「情報処理のデザインパターン」
- 区別するもの：「フレームワーク」「イディオム」「パターン・ランゲージ」
- 制約：「多く使うほど良い設計になる、と読まない」
- 下位の組（何を助けるか）：「作る」「組み立てる」「振る舞う」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>デザインパターンのクラス図</b> <a class="info-i" href="#fig-design-patterns-definition-props" aria-label="デザインパターンのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-design-patterns-definition" data-zoom data-zoom-title="デザインパターンのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 813" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「デザインパターン」のクラスがあります。性質は、「中身」（場面・問題・解き方・結果）、「渡し方」（短い名前を付ける）、「種類」（情報処理のデザインパターン（情報処理を対象にしたもの））、「出どころ」（建築のパターン・ランゲージ）です。メソッドは、「当てはめる」（くり返し出てくる場面に、名前の付いた形（ファサード・アダプター・ステート）を当てる）です。下位の組「何を助けるか」に、「作る」「組み立てる」「振る舞う」が並びます。つながりの線が、「ファサード」（全体を、一つの面から使えるようにする）、「アダプター」（素直につながらない二つの、あいだに置く）、「ステート」（状態ごとに、応じ方を分けて書く）、「情報処理のデザインパターン」（同じ見方で、情報処理の側の型を探す）へ伸びます。区別の線が、「フレームワーク」（動く土台でなく、使うたびに書く考え方）、「イディオム」（一つの言語の書き方に限らない）、「パターン・ランゲージ」（設計の全部の段を導くまとまりではない）へ伸びます。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。読み違えを止める一つの制約の注があります：「多く使うほど良い設計になる、と読まない」。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="813" fill="#ffffff"/>
<rect x="540.0" y="110" width="600" height="467" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">デザインパターン</text>
<rect x="540.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,70 615.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,94.0 L615.0,110 L623.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="178" x2="1140.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="436" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="460" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="541.5" y="541" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="565" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#デザインパターンを一旦どう定義するか" aria-label="性質「中身」の章へ"><title>性質「中身」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">中身 = 場面・問題・解き方・結果</text>
</a>
<a class="uml-link" href="#デザインパターンを一旦どう定義するか" aria-label="性質「渡し方」の章へ"><title>性質「渡し方」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="241" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">渡し方 = 短い名前を付ける</text>
</a>
<a class="uml-link" href="#デザインパターンを一旦どう定義するか" aria-label="性質「種類」の章へ"><title>性質「種類」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="297" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="331" font-size="19" text-anchor="start" fill="#0f172a">種類 = 情報処理のデザインパターン（情報処理を対象にしたも</text>
<text class="uml-link__name" x="558.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">の）</text>
</a>
<a class="uml-link" href="#デザインパターンという語はどこから来たか" aria-label="性質「出どころ」の章へ"><title>性質「出どころ」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">出どころ = 建築のパターン・ランゲージ</text>
</a>
<line x1="540.0" y1="472" x2="1140.0" y2="472" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#デザインパターンを一旦どう定義するか" aria-label="メソッド「当てはめる」の章へ"><title>メソッド「当てはめる」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="479" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="513" font-size="19" text-anchor="start" fill="#0f172a">当てはめる()</text>
</a>
<a class="uml-link" href="project-pattern-facade.html" aria-label="ファサードのページへ"><title>ファサードのページへ</title>
<rect x="20" y="40" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="69.0" font-size="18" text-anchor="middle" fill="#0f172a">ファサード</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="55.0" font-size="12" text-anchor="start" fill="#334155">全体を、一つの面から使えるようにする</text>
<polyline points="230,62.0 476,62.0 540.0,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="project-pattern-adapter.html" aria-label="アダプターのページへ"><title>アダプターのページへ</title>
<rect x="20" y="100" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="129.0" font-size="18" text-anchor="middle" fill="#0f172a">アダプター</text>
<path transform="translate(210 104) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="115.0" font-size="12" text-anchor="start" fill="#334155">素直につながらない二つの、あいだに置く</text>
<polyline points="230,122.0 476,122.0 540.0,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="project-pattern-state.html" aria-label="ステートのページへ"><title>ステートのページへ</title>
<rect x="20" y="160" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="189.0" font-size="18" text-anchor="middle" fill="#0f172a">ステート</text>
<path transform="translate(210 164) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="175.0" font-size="15" text-anchor="start" fill="#334155">状態ごとに、応じ方を分けて書く</text>
<polyline points="230,182.0 476,182.0 540.0,182.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="information-processing-patterns.html" aria-label="情報処理のデザインパターンのページへ"><title>情報処理のデザインパターンのページへ</title>
<rect x="20" y="220" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="239.0" font-size="14" text-anchor="middle" fill="#0f172a">情報処理のデザインパ</text>
<text class="uml-link__name" x="125.0" y="256.0" font-size="14" text-anchor="middle" fill="#0f172a">ターン</text>
<path transform="translate(210 224) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="235.0" font-size="13" text-anchor="start" fill="#334155">同じ見方で、情報処理の側の型を探す</text>
<polyline points="230,242.0 476,242.0 540.0,242.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="280" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="309.0" font-size="18" text-anchor="middle" fill="#0f172a">フレームワーク</text>
<text x="256" y="280.0" font-size="13" text-anchor="start" fill="#334155">«区別» 動く土台でなく、</text>
<text x="256" y="295.0" font-size="13" text-anchor="start" fill="#334155">使うたびに書く考え方</text>
<polyline points="540.0,302.0 476,302.0 230,302.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,294.0 L230,302.0 L246.0,310.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<rect x="20" y="340" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="369.0" font-size="18" text-anchor="middle" fill="#0f172a">イディオム</text>
<text x="256" y="355.0" font-size="12" text-anchor="start" fill="#334155">«区別» 一つの言語の書き方に限らない</text>
<polyline points="540.0,362.0 476,362.0 230,362.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,354.0 L230,362.0 L246.0,370.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<rect x="20" y="400" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="429.0" font-size="18" text-anchor="middle" fill="#0f172a">パターン・ランゲージ</text>
<text x="256" y="400.0" font-size="13" text-anchor="start" fill="#334155">«区別» 設計の全部の段を導くまと</text>
<text x="256" y="415.0" font-size="13" text-anchor="start" fill="#334155">まりではない</text>
<polyline points="540.0,422.0 476,422.0 230,422.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,414.0 L230,422.0 L246.0,430.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="1195.0" y="40" width="225.0" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1307.0" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1307.0" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="1140.0,134 1155.0,134 1155.0,68 1179.0,68.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1195.0,68 L1179.0,76.0 L1179.0,60.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1195.0" y="120" width="225.0" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1307.0" y="142" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1307.0" y="165" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1140.0,134 1155.0,134 1155.0,148 1179.0,148.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1195.0,148 L1179.0,156.0 L1179.0,140.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,613 840.0,593.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,577 L848.0,593.0 L832.0,593.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="605" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 何を助けるか</text>
<line x1="570.0" y1="613" x2="1110.0" y2="613" stroke="#6d28d9" stroke-width="2"/>
<line x1="570.0" y1="613" x2="570.0" y2="647" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#23-のパターンの三つの組" aria-label="「作る」の章へ"><title>「作る」の章へ</title>
<rect x="450.0" y="647" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="570.0" y="682" font-size="17" text-anchor="middle" fill="#0f172a">作る</text>
</a>
<line x1="840.0" y1="613" x2="840.0" y2="647" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#23-のパターンの三つの組" aria-label="「組み立てる」の章へ"><title>「組み立てる」の章へ</title>
<rect x="720.0" y="647" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="840.0" y="682" font-size="17" text-anchor="middle" fill="#0f172a">組み立てる</text>
</a>
<line x1="1110.0" y1="613" x2="1110.0" y2="647" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#23-のパターンの三つの組" aria-label="「振る舞う」の章へ"><title>「振る舞う」の章へ</title>
<rect x="990.0" y="647" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1110.0" y="682" font-size="17" text-anchor="middle" fill="#0f172a">振る舞う</text>
</a>
<path class="uml-link__edge" d="M20 737H1408L1420 749V793H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 737V749H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="771" font-size="17" text-anchor="start" fill="#0f172a">{多く使うほど良い設計になる、と読まない}</text>
<polyline points="1140.0,557 1432,557 1432,765.0 1420,765.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>デザインパターンを、問題と解き方の組に付けた名前として見る（ページの印から描いた図）</figcaption>
</figure>
