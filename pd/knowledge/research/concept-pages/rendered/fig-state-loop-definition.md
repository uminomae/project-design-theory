<details id="fig-state-loop-definition-props" data-peek hidden><summary>恐れと囚われの状態遷移モデルのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「恐れと囚われの状態遷移モデル」
- 性質（属性）：「心の状態」「恐れ」「囚われ」「耐性」「圧」「支え」「状態の名前」「守っている状態」「移りうる道」「場」「抱えている状態」「見られる人」「問い」「時間の幅」「場面の並び」「目標」
- メソッド：「心の動きを見る」「心の動きを図に描く」「心の状態遷移を加えたカスタマージャーニーマップを作る」「遷移する」
- つながり（関連）：「心の動きを見る」「恐れの種類」「溶け込んで、抱持する共感」「抱持」「心理的防衛機制」「カスタマージャーニー」
- 制約：「人の状態を言い当てる表と読まない」「守りを悪い状態と読まない」
- 満たす約束（«interface»）：「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>恐れと囚われの状態遷移モデルのクラス図</b> <a class="info-i" href="#fig-state-loop-definition-props" aria-label="恐れと囚われの状態遷移モデルのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-state-loop-definition" data-zoom data-zoom-title="恐れと囚われの状態遷移モデルのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 1653" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「恐れと囚われの状態遷移モデル」のクラスがあります。性質は、「心の状態」（どの恐れが、どのくらいの囚われの強さで出ているか）、「恐れ」（恐れの種類の型。心が無意識に守ろうとする弱いところが、どれか）、「囚われ」（その守りに、どれだけ強く囚われているか）、「耐性」（持ちこたえる力）、「圧」（かかる負荷）、「支え」（人や機会などの、外の資源）、「状態の名前」（いつも通り・揺れている・守っている・抱えている）、「守っている状態」（心理的防衛機制が働いている）、「移りうる道」（揺れる・守る・抱える・変わる・戻る）、「場」（ほかの人の輪と、時間・お金・体・情報）、「抱えている状態」（圧は続くが、耐性や支えに収まり、揺れを問いのまま持っている（抱持））、「見られる人」（だれの心の動きか。一人にしぼる）、「問い」（その一件の中で、くり返し出てくるもの）、「時間の幅」（数十分・一日・年のどれで見るか）、「場面の並び」（応じ方が変わった所で区切り、時の順に並べたもの）、「目標」（そのとき、目指しているもの。途中で変わることもある）です。メソッドは、「心の動きを見る」（五つの値を受け取り、釣り合いを見て、移りうる先を考える）、「心の動きを図に描く」（一件の場面を時の順に並べ、応じ方が変わった間に、何が変わったかを書く）、「心の状態遷移を加えたカスタマージャーニーマップを作る」（このモデルを丸ごと、カスタマージャーニーの「顧客の感情の状態」に渡し、場面と接点の並びに載せる）、「遷移する」（力の釣り合いが変わり、囚われが強まったりゆるんだりして、前と違う応じ方になる）です。つながりの線が、「心の動きを見る」（見た場面を、五つの値で書く）、「恐れの種類」（型（どの穴を守るか）とレベル（守りの重さ）を、いまの状態として読む）、「溶け込んで、抱持する共感」（移った揺れを、抱えたまま聞き続ける）、「抱持」（揺れたまま、問いとして持つ）、「心理的防衛機制」（守っている状態で、起きていること）、「カスタマージャーニー」（顧客の感情の状態に、このモデルを丸ごと渡す）へ伸びます。段階の受け取られ方（工事中）は、注釈に状態を書いています。読み違えを止める二つの制約の注があります：「人の状態を言い当てる表と読まない」「守りを悪い状態と読まない」。未完成の印が、プロパティの欄（名の無い線 1 本）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="1653" fill="#ffffff"/>
<rect x="540.0" y="110" width="600" height="1355" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">恐れと囚われの状態遷移モデル</text>
<rect x="540.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,70 615.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,94.0 L615.0,110 L623.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="178" x2="1140.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="1156" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="1180" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：名の無い線 1 本</text>
<rect x="541.5" y="1429" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="1453" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#心の状態とは--恐れと囚われの強さ" aria-label="性質「心の状態」の章へ"><title>性質「心の状態」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">心の状態 = どの恐れが、どのくらいの囚われの強さで出ているか</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「恐れ」の章へ"><title>性質「恐れ」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="241" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">恐れ = 恐れの種類の型。心が無意識に守ろうとする弱いところ</text>
<text class="uml-link__name" x="558.0" y="299" font-size="19" text-anchor="start" fill="#0f172a">が、どれか</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「囚われ」の章へ"><title>性質「囚われ」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="321" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">囚われ = その守りに、どれだけ強く囚われているか</text>
</a>
<a class="uml-link" href="#圧耐性支えの奥に資源を見る" aria-label="性質「耐性」の章へ"><title>性質「耐性」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">耐性 = 持ちこたえる力</text>
</a>
<a class="uml-link" href="#圧耐性支えの奥に資源を見る" aria-label="性質「圧」の章へ"><title>性質「圧」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="433" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">圧 = かかる負荷</text>
</a>
<a class="uml-link" href="#圧耐性支えの奥に資源を見る" aria-label="性質「支え」の章へ"><title>性質「支え」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="489" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="523" font-size="19" text-anchor="start" fill="#0f172a">支え = 人や機会などの、外の資源</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「状態の名前」の章へ"><title>性質「状態の名前」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="545" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="579" font-size="19" text-anchor="start" fill="#0f172a">状態の名前 = いつも通り・揺れている・守っている・</text>
<text class="uml-link__name" x="558.0" y="603" font-size="19" text-anchor="start" fill="#0f172a">抱えている。仮に、葛藤している・持ちこたえられない</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「守っている状態」の章へ"><title>性質「守っている状態」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="625" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="659" font-size="19" text-anchor="start" fill="#0f172a">守っている状態 = 心理的防衛機制が働いている</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「移りうる道」の章へ"><title>性質「移りうる道」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="681" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="715" font-size="19" text-anchor="start" fill="#0f172a">移りうる道 = 揺れる・守る・抱える・変わる・戻る</text>
</a>
<a class="uml-link" href="#恐れと囚われの状態遷移モデルを一旦どう定義するか" aria-label="性質「場」の章へ"><title>性質「場」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="737" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="771" font-size="19" text-anchor="start" fill="#0f172a">場 = ほかの人の輪と、時間・お金・体・情報</text>
</a>
<a class="uml-link" href="#人と人では何が起きているか" aria-label="性質「抱えている状態」の章へ"><title>性質「抱えている状態」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="793" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="827" font-size="19" text-anchor="start" fill="#0f172a">抱えている状態 = 圧は続くが、耐性や支えに収まり、</text>
<text class="uml-link__name" x="558.0" y="851" font-size="19" text-anchor="start" fill="#0f172a">揺れを問いのまま持っている（抱持）</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「見られる人」の章へ"><title>性質「見られる人」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="873" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="907" font-size="19" text-anchor="start" fill="#0f172a">見られる人 = だれの心の動きか。一人にしぼる</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「問い」の章へ"><title>性質「問い」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="929" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="963" font-size="19" text-anchor="start" fill="#0f172a">問い = その一件の中で、くり返し出てくるもの</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「時間の幅」の章へ"><title>性質「時間の幅」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="985" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1019" font-size="19" text-anchor="start" fill="#0f172a">時間の幅 = 数十分・一日・年のどれで見るか</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「場面の並び」の章へ"><title>性質「場面の並び」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1041" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1075" font-size="19" text-anchor="start" fill="#0f172a">場面の並び = 応じ方が変わった所で区切り、時の順に並べたもの</text>
</a>
<a class="uml-link" href="#やり方" aria-label="性質「目標」の章へ"><title>性質「目標」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1097" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1131" font-size="19" text-anchor="start" fill="#0f172a">目標 = そのとき、目指しているもの。途中で変わることもある</text>
</a>
<line x1="540.0" y1="1192" x2="1140.0" y2="1192" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#やり方" aria-label="メソッド「心の動きを見る」の章へ"><title>メソッド「心の動きを見る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1199" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1233" font-size="19" text-anchor="start" fill="#0f172a">心の動きを見る()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「心の動きを図に描く」の章へ"><title>メソッド「心の動きを図に描く」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1255" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1289" font-size="19" text-anchor="start" fill="#0f172a">心の動きを図に描く()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「心の状態遷移を加えたカスタマージャーニーマップを作る」の章へ"><title>メソッド「心の状態遷移を加えたカスタマージャーニーマップを作る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1311" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1345" font-size="19" text-anchor="start" fill="#0f172a">心の状態遷移を加えたカスタマージャーニーマップを作る()</text>
</a>
<a class="uml-link" href="#falling" aria-label="メソッド「遷移する」の章へ"><title>メソッド「遷移する」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="1367" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="1401" font-size="19" text-anchor="start" fill="#0f172a">遷移する()</text>
</a>
<a class="uml-link" href="psyche-asis-loop.html" aria-label="心の動きを見るのページへ"><title>心の動きを見るのページへ</title>
<rect x="20" y="40" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="69.0" font-size="18" text-anchor="middle" fill="#0f172a">心の動きを見る</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="55.0" font-size="15" text-anchor="start" fill="#334155">見た場面を、五つの値で書く</text>
<polyline points="230,62.0 476,62.0 540.0,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="protected-holes.html" aria-label="恐れの種類のページへ"><title>恐れの種類のページへ</title>
<rect x="20" y="100" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="129.0" font-size="18" text-anchor="middle" fill="#0f172a">恐れの種類</text>
<path transform="translate(210 104) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="101.0" font-size="12" text-anchor="start" fill="#334155">型（どの穴を守るか）とレベル（守りの重</text>
<text x="238" y="115.0" font-size="12" text-anchor="start" fill="#334155">さ）を、いまの状態として読む</text>
<polyline points="230,122.0 476,122.0 540.0,124" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="empathy-holding.html" aria-label="溶け込んで、抱持する共感のページへ"><title>溶け込んで、抱持する共感のページへ</title>
<rect x="20" y="160" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="179.0" font-size="14" text-anchor="middle" fill="#0f172a">溶け込んで、</text>
<text class="uml-link__name" x="125.0" y="196.0" font-size="14" text-anchor="middle" fill="#0f172a">抱持する共感</text>
<path transform="translate(210 164) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="175.0" font-size="13" text-anchor="start" fill="#334155">移った揺れを、抱えたまま聞き続ける</text>
<polyline points="230,182.0 476,182.0 540.0,182.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="holding.html" aria-label="抱持のページへ"><title>抱持のページへ</title>
<rect x="20" y="220" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="249.0" font-size="18" text-anchor="middle" fill="#0f172a">抱持</text>
<path transform="translate(210 224) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="235.0" font-size="15" text-anchor="start" fill="#334155">揺れたまま、問いとして持つ</text>
<polyline points="230,242.0 476,242.0 540.0,242.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="defense-mechanisms.html" aria-label="心理的防衛機制のページへ"><title>心理的防衛機制のページへ</title>
<rect x="20" y="280" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="309.0" font-size="18" text-anchor="middle" fill="#0f172a">心理的防衛機制</text>
<path transform="translate(210 284) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="295.0" font-size="14" text-anchor="start" fill="#334155">守っている状態で、起きていること</text>
<polyline points="230,302.0 476,302.0 540.0,302.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="customer-journey.html" aria-label="カスタマージャーニーのページへ"><title>カスタマージャーニーのページへ</title>
<rect x="20" y="340" width="210" height="44" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="369.0" font-size="16" text-anchor="middle" fill="#0f172a">カスタマージャーニー</text>
<path transform="translate(210 344) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="355.0" font-size="11" text-anchor="start" fill="#334155">顧客の感情の状態に、このモデルを丸ごと渡す</text>
<polyline points="230,362.0 476,362.0 540.0,362.0" fill="none" stroke="#c2410c" stroke-width="2"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<path class="uml-link__edge" d="M1195.0 40H1408.0L1420.0 52V84H1195.0Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408.0 40V52H1420.0" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1307.0" y="68" font-size="13" text-anchor="middle" fill="#334155">段階の受け取られ方：🚧 工事中</text>
</a>
<polyline points="1140.0,154 1169.0,154 1169.0,62 1195.0,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<path class="uml-link__edge" d="M20 1545H1408L1420 1557V1633H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 1545V1557H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="1579" font-size="17" text-anchor="start" fill="#0f172a">{人の状態を言い当てる表と読まない}</text>
<text x="36" y="1611" font-size="17" text-anchor="start" fill="#0f172a">{守りを悪い状態と読まない}</text>
<polyline points="1140.0,1445 1432,1445 1432,1589.0 1420,1589.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>恐れと囚われの状態遷移モデルを、一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
