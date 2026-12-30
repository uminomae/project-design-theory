<details id="fig-state-loop-definition-props" data-peek hidden><summary>恐れと囚われの状態遷移モデルのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「恐れと囚われの状態遷移モデル」
- 性質（属性）：「心の状態」「恐れ」「囚われ」「耐性」「圧」「支え」「状態の名前」「守っている状態」「移りうる道」「場」「心の資源」「見られる人」「問い」「時間の幅」「場面の並び」「目標」
- メソッド：「心の動きを見る」「心の動きを図に描く」「遷移する」
- つながり（関連）：「心の動きを見る」「共感」「抱持」「心理的防衛機制」
- 区別するもの：「創造の5段階」
- 制約：「人の状態を言い当てる表と読まない」「守りを悪い状態と読まない」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>恐れと囚われの状態遷移モデルのクラス図</b> <a class="info-i" href="#fig-state-loop-definition-props" aria-label="恐れと囚われの状態遷移モデルのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-state-loop-definition" data-zoom data-zoom-title="恐れと囚われの状態遷移モデルのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 1549" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「恐れと囚われの状態遷移モデル」のクラスがあります。性質は、「心の状態」（どの恐れが、どのくらいの囚われの強さで出ているか）、「恐れ」（心が無意識に守ろうとする弱いところが、どれか）、「囚われ」（その守りに、どれだけ強く囚われているか）、「耐性」（持ちこたえる力）、「圧」（かかる負荷）、「支え」（人や機会などの、外の資源）、「状態の名前」（いつも通り・揺れている・守っている・抱えている）、「守っている状態」（心理的防衛機制が働いている）、「移りうる道」（揺れる・守る・抱える・変わる・戻る）、「場」（ほかの人の輪と、時間・お金・体・情報）、「心の資源」（耐性と支え。足りていると、揺れを問いのまま持てる（抱持））、「見られる人」（だれの心の動きか。一人にしぼる）、「問い」（その一件の中で、くり返し出てくるもの）、「時間の幅」（数十分・一日・年のどれで見るか）、「場面の並び」（応じ方が変わった所で区切り、時の順に並べたもの）、「目標」（そのとき、目指しているもの。途中で変わることもある）です。メソッドは、「心の動きを見る」（五つの値を受け取り、釣り合いを見て、移りうる先を考える）、「心の動きを図に描く」（一件の場面を時の順に並べ、応じ方が変わった間に、何が変わったかを書く）、「遷移する」（力の釣り合いが変わり、囚われが強まったりゆるんだりして、前と違う応じ方になる）です。つながりの線が、「心の動きを見る」（見た場面を、五つの値で書く）、「共感」（移った揺れを、抱えるか、行動で流すか）、「抱持」（揺れたまま、問いとして持つ）、「心理的防衛機制」（守っている状態で、起きていること）へ伸びます。区別の線が、「創造の5段階」（数が同じだけで、別の切り方）へ伸びます。創造の5段階（保留）と段階の受け取られ方（工事中）は、注釈に状態を書いています。読み違えを止める二つの制約の注があります：「人の状態を言い当てる表と読まない」「守りを悪い状態と読まない」。未完成の印が、プロパティの欄（名の無い線 1 本）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="1549" fill="#ffffff"/>
<rect x="540.0" y="110" width="600" height="1251" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">恐れと囚われの状態遷移モデル</text>
<rect x="540.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,70 615.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,94.0 L615.0,110 L623.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="178" x2="1140.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="1108" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="1132" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：名の無い線 1 本</text>
<rect x="541.5" y="1325" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="1349" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#心の状態とは--恐れと囚われの強さ" aria-label="性質「心の状態」の章へ"><title>性質「心の状態」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">心の状態 = どの恐れが、どのくらいの囚われの強さで出ているか</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「恐れ」の章へ"><title>性質「恐れ」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="241" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">恐れ = 心が無意識に守ろうとする弱いところが、どれか</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「囚われ」の章へ"><title>性質「囚われ」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="297" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="331" font-size="19" text-anchor="start" fill="#0f172a">囚われ = その守りに、どれだけ強く囚われているか</text>
</a>
<a class="uml-link" href="#圧耐性支えの奥に資源を見る" aria-label="性質「耐性」の章へ"><title>性質「耐性」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="353" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="387" font-size="19" text-anchor="start" fill="#0f172a">耐性 = 持ちこたえる力</text>
</a>
<a class="uml-link" href="#圧耐性支えの奥に資源を見る" aria-label="性質「圧」の章へ"><title>性質「圧」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="409" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="443" font-size="19" text-anchor="start" fill="#0f172a">圧 = かかる負荷</text>
</a>
<a class="uml-link" href="#圧耐性支えの奥に資源を見る" aria-label="性質「支え」の章へ"><title>性質「支え」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="465" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="499" font-size="19" text-anchor="start" fill="#0f172a">支え = 人や機会などの、外の資源</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「状態の名前」の章へ"><title>性質「状態の名前」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="521" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="555" font-size="19" text-anchor="start" fill="#0f172a">状態の名前 = いつも通り・揺れている・守っている・抱えている</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「守っている状態」の章へ"><title>性質「守っている状態」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="577" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="611" font-size="19" text-anchor="start" fill="#0f172a">守っている状態 = 心理的防衛機制が働いている</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「移りうる道」の章へ"><title>性質「移りうる道」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="633" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="667" font-size="19" text-anchor="start" fill="#0f172a">移りうる道 = 揺れる・守る・抱える・変わる・戻る</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「場」の章へ"><title>性質「場」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="689" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="723" font-size="19" text-anchor="start" fill="#0f172a">場 = ほかの人の輪と、時間・お金・体・情報</text>
</a>
<a class="uml-link" href="#人と人では何が起きているか" aria-label="性質「心の資源」の章へ"><title>性質「心の資源」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="745" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="779" font-size="19" text-anchor="start" fill="#0f172a">心の資源 = 耐性と支え。足りていると、揺れを問いのまま持てる</text>
<text class="uml-link__name" x="558.0" y="803" font-size="19" text-anchor="start" fill="#0f172a">（抱持）</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「見られる人」の章へ"><title>性質「見られる人」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="825" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="859" font-size="19" text-anchor="start" fill="#0f172a">見られる人 = だれの心の動きか。一人にしぼる</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「問い」の章へ"><title>性質「問い」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="881" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="915" font-size="19" text-anchor="start" fill="#0f172a">問い = その一件の中で、くり返し出てくるもの</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「時間の幅」の章へ"><title>性質「時間の幅」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="937" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="971" font-size="19" text-anchor="start" fill="#0f172a">時間の幅 = 数十分・一日・年のどれで見るか</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「場面の並び」の章へ"><title>性質「場面の並び」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="993" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1027" font-size="19" text-anchor="start" fill="#0f172a">場面の並び = 応じ方が変わった所で区切り、時の順に並べたもの</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「目標」の章へ"><title>性質「目標」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1049" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1083" font-size="19" text-anchor="start" fill="#0f172a">目標 = そのとき、目指しているもの。途中で変わることもある</text>
</a>
<line x1="540.0" y1="1144" x2="1140.0" y2="1144" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="メソッド「心の動きを見る」の章へ"><title>メソッド「心の動きを見る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1151" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1185" font-size="19" text-anchor="start" fill="#0f172a">心の動きを見る()</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="メソッド「心の動きを図に描く」の章へ"><title>メソッド「心の動きを図に描く」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1207" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1241" font-size="19" text-anchor="start" fill="#0f172a">心の動きを図に描く()</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="メソッド「遷移する」の章へ"><title>メソッド「遷移する」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1263" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1297" font-size="19" text-anchor="start" fill="#0f172a">遷移する()</text>
</a>
<a class="uml-link" href="psyche-asis-loop.html" aria-label="心の動きを見るのページへ"><title>心の動きを見るのページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="20" text-anchor="middle" fill="#0f172a">心の動きを見る</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="59.0" font-size="15" text-anchor="start" fill="#334155">見た場面を、五つの値で書く</text>
<polyline points="230,66.0 476,66.0 540.0,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="empathy.html" aria-label="共感のページへ"><title>共感のページへ</title>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">共感</text>
<path transform="translate(210 128) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="143.0" font-size="12" text-anchor="start" fill="#334155">移った揺れを、抱えるか、行動で流すか</text>
<polyline points="230,150.0 476,150.0 540.0,150.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="holding.html" aria-label="抱持のページへ"><title>抱持のページへ</title>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">抱持</text>
<path transform="translate(210 212) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="227.0" font-size="15" text-anchor="start" fill="#334155">揺れたまま、問いとして持つ</text>
<polyline points="230,234.0 476,234.0 540.0,234.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="defense-mechanisms.html" aria-label="心理的防衛機制のページへ"><title>心理的防衛機制のページへ</title>
<rect x="20" y="292" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="325.0" font-size="20" text-anchor="middle" fill="#0f172a">心理的防衛機制</text>
<path transform="translate(210 296) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="311.0" font-size="14" text-anchor="start" fill="#334155">守っている状態で、起きていること</text>
<polyline points="230,318.0 476,318.0 540.0,318.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="../cs/reader/five-stages.html" aria-label="創造の5段階のページへ"><title>創造の5段階のページへ</title>
<rect x="20" y="376" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="409.0" font-size="20" text-anchor="middle" fill="#0f172a">創造の5段階</text>
<path transform="translate(210 380) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="256" y="395.0" font-size="12" text-anchor="start" fill="#334155">«区別» 数が同じだけで、別の切り方</text>
<polyline points="540.0,402.0 476,402.0 230,402.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,394.0 L230,402.0 L246.0,410.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M1195.0 40H1408.0L1420.0 52V84H1195.0Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408.0 40V52H1420.0" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1307.0" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：保留</text>
</a>
<polyline points="1140.0,154 1169.0,154 1169.0,62 1195.0,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<path class="uml-link__edge" d="M1195.0 100H1408.0L1420.0 112V144H1195.0Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408.0 100V112H1420.0" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1307.0" y="128" font-size="13" text-anchor="middle" fill="#334155">段階の受け取られ方：🚧 工事中</text>
</a>
<polyline points="1140.0,154 1169.0,154 1169.0,122 1195.0,122" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<path class="uml-link__edge" d="M20 1441H1408L1420 1453V1529H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 1441V1453H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="1475" font-size="17" text-anchor="start" fill="#0f172a">{人の状態を言い当てる表と読まない}</text>
<text x="36" y="1507" font-size="17" text-anchor="start" fill="#0f172a">{守りを悪い状態と読まない}</text>
<polyline points="1140.0,1341 1432,1341 1432,1485.0 1420,1485.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>恐れと囚われの状態遷移モデルを、一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
