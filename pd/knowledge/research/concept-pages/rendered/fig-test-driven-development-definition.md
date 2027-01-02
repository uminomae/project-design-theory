<details id="fig-test-driven-development-definition-props" data-peek hidden><summary>テスト駆動開発のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「テスト駆動開発」
- 何の一種か（汎化）：「開発」
- 性質（属性）：「駆動源」「先に置くもの」「進み方」「答えのある所」
- メソッド：「テストを先に置く」「テストに合うように作る」「書き方を整える」「次を決める」「LLM と、見て確かめながら作る」
- つながり（関連）：「素朴なテスト駆動開発」
- 区別するもの：「テストファースト」「ソフトウェアテスト」
- 制約：「全部のテストが通れば誤りが無い、と読まない」
- 下位の組（言い方）：「隔たりを操る技法（ベック 2002）」「二つのルール（ベック 2002）」「五つの手順（ベック 2023）」「コーディングを導く（ISTQB）」「このサイトの一旦の定義」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>テスト駆動開発のクラス図</b> <a class="info-i" href="#fig-test-driven-development-definition-props" aria-label="テスト駆動開発のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-test-driven-development-definition" data-zoom data-zoom-title="テスト駆動開発のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 1217" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「テスト駆動開発」のクラスがあります。一般の語「開発」の下位に立ちます。性質は、「駆動源」（先に置いたテストの結果）、「先に置くもの」（どうなれば合っているかを書いたテスト）、「進み方」（一つずつ）、「答えのある所」（書いてある・いまある物の中にある・まだ、どこにも無い）です。メソッドは、「テストを先に置く」（どうなれば合っているかを、作る前に書く）、「テストに合うように作る」（実際と突き合わせ、合わなければ、合うように作る）、「書き方を整える」（動きを変えずに、書き方を直す。しなくてもよい）、「次を決める」（返ってきた結果を見て、次のテストを選ぶ）、「LLM と、見て確かめながら作る」です。下位の組「言い方」に、「隔たりを操る技法（ベック 2002）」「二つのルール（ベック 2002）」「五つの手順（ベック 2023）」「コーディングを導く（ISTQB）」「このサイトの一旦の定義」が並びます（「このサイトの一旦の定義」を強めて描きます）。つながりの線が、「素朴なテスト駆動開発」（答えを先に書けないものを、人の判断で確かめながら作る）へ伸びます。区別の線が、「テストファースト」（先に書くことだけを指し、一つずつ進むことや整えることまでは言わない）、「ソフトウェアテスト」（開発のどの段階でも、期待どおりに動くかを確かめる）へ伸びます。満たす約束の interface は、「創造の5段階」、「段階の受け取られ方」です。読み違えを止める一つの制約の注があります：「全部のテストが通れば誤りが無い、と読まない」。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（確認待ち）に付いています。">
<rect width="1440" height="1217" fill="#ffffff"/>
<a class="uml-link" href="development.html" aria-label="開発のページへ"><title>開発のページへ</title>
<rect x="710" y="30" width="260" height="60" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="840" y="68" font-size="22" text-anchor="middle" fill="#0f172a">開発</text>
<path transform="translate(952 34) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="982" y="52" font-size="15" text-anchor="start" fill="#334155">一般の語</text>
<rect x="540.0" y="190" width="600" height="691" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="840" y="234" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">テスト駆動開発</text>
<rect x="540.0" y="104" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="615.0" y="121" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="615.0" y="141" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="615.0,150 615.0,190" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M607.0,174.0 L615.0,190 L623.0,174.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="625.0" y="174" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="540.0" y1="258" x2="1140.0" y2="258" stroke="#2e3a6e" stroke-width="2"/>
<rect x="541.5" y="516" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="540" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="541.5" y="845" width="597" height="34.5" fill="#fff1c2"/>
<text x="558.0" y="869" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#テスト駆動開発を一旦どう定義するか" aria-label="性質「駆動源」の章へ"><title>性質「駆動源」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="265" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="299" font-size="19" text-anchor="start" fill="#0f172a">駆動源 = 先に置いたテストの結果</text>
</a>
<a class="uml-link" href="#テスト駆動開発を一旦どう定義するか" aria-label="性質「先に置くもの」の章へ"><title>性質「先に置くもの」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="321" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="355" font-size="19" text-anchor="start" fill="#0f172a">先に置くもの = どうなれば合っているかを書いたテスト</text>
</a>
<a class="uml-link" href="#テスト駆動開発を一旦どう定義するか" aria-label="性質「進み方」の章へ"><title>性質「進み方」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="377" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="411" font-size="19" text-anchor="start" fill="#0f172a">進み方 = 一つずつ</text>
</a>
<a class="uml-link" href="#種類を何で分けるか" aria-label="性質「答えのある所」の章へ"><title>性質「答えのある所」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="433" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">答えのある所 = 書いてある・いまある物の中にある・まだ、</text>
<text class="uml-link__name" x="558.0" y="491" font-size="19" text-anchor="start" fill="#0f172a">どこにも無い</text>
</a>
<line x1="540.0" y1="552" x2="1140.0" y2="552" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#やり方" aria-label="メソッド「テストを先に置く」の章へ"><title>メソッド「テストを先に置く」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="559" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="593" font-size="19" text-anchor="start" fill="#0f172a">テストを先に置く()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「テストに合うように作る」の章へ"><title>メソッド「テストに合うように作る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="615" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="649" font-size="19" text-anchor="start" fill="#0f172a">テストに合うように作る()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「書き方を整える」の章へ"><title>メソッド「書き方を整える」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="671" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="705" font-size="19" text-anchor="start" fill="#0f172a">書き方を整える()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「次を決める」の章へ"><title>メソッド「次を決める」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="727" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="761" font-size="19" text-anchor="start" fill="#0f172a">次を決める()</text>
</a>
<a class="uml-link" href="#やり方" aria-label="メソッド「LLM と、見て確かめながら作る」の章へ"><title>メソッド「LLM と、見て確かめながら作る」の章へ</title>
<rect class="uml-link__hit" x="546.0" y="783" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="558.0" y="817" font-size="19" text-anchor="start" fill="#0f172a">LLM と、見て確かめながら作る()</text>
</a>
<polyline points="840,190 840.0,106.0" fill="none" stroke="#1d4ed8" stroke-width="2"/><path d="M840,90 L848.0,106.0 L832.0,106.0 Z" fill="#ffffff" stroke="#1d4ed8" stroke-width="2"/>
<text x="856" y="138" font-size="16" text-anchor="start" fill="#1d4ed8">テストの結果に導かれて進む、開発の</text>
<text x="856" y="158" font-size="16" text-anchor="start" fill="#1d4ed8">やり方の一つ</text>
<a class="uml-link" href="naive-tdd.html" aria-label="素朴なテスト駆動開発のページへ"><title>素朴なテスト駆動開発のページへ</title>
<rect x="20" y="40" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="125.0" y="73.0" font-size="16" text-anchor="middle" fill="#0f172a">素朴なテスト駆動開発</text>
<path transform="translate(210 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<text x="238" y="44.0" font-size="13" text-anchor="start" fill="#334155">答えを先に書けないものを、</text>
<text x="238" y="59.0" font-size="13" text-anchor="start" fill="#334155">人の判断で確かめながら作る</text>
<polyline points="230,66.0 476,66.0 540.0,204" fill="none" stroke="#c2410c" stroke-width="2"/>
<rect x="20" y="124" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="157.0" font-size="20" text-anchor="middle" fill="#0f172a">テストファースト</text>
<text x="256" y="117.0" font-size="11" text-anchor="start" fill="#334155">«区別» 先に書くことだけを指し、</text>
<text x="256" y="130.0" font-size="11" text-anchor="start" fill="#334155">一つずつ進むことや整えることまでは言わ</text>
<text x="256" y="143.0" font-size="11" text-anchor="start" fill="#334155">ない</text>
<polyline points="540.0,204 476,150.0 230,150.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,142.0 L230,150.0 L246.0,158.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<rect x="20" y="208" width="210" height="52" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="125.0" y="241.0" font-size="20" text-anchor="middle" fill="#0f172a">ソフトウェアテスト</text>
<text x="256" y="212.0" font-size="13" text-anchor="start" fill="#334155">«区別» 開発のどの段階でも、</text>
<text x="256" y="227.0" font-size="13" text-anchor="start" fill="#334155">期待どおりに動くかを確かめる</text>
<polyline points="540.0,234.0 476,234.0 230,234.0" fill="none" stroke="#a21caf" stroke-width="2" stroke-dasharray="8 6"/><path d="M246.0,226.0 L230,234.0 L246.0,242.0" fill="none" stroke="#a21caf" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="1195.0" y="40" width="225.0" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1307.0" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1307.0" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="1140.0,214 1155.0,214 1155.0,68 1179.0,68.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1195.0,68 L1179.0,76.0 L1179.0,60.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<a class="uml-link" href="#段階によってどう受け取られるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="1195.0" y="120" width="225.0" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1307.0" y="142" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1307.0" y="165" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="1140.0,214 1155.0,214 1155.0,148 1179.0,148.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M1195.0,148 L1179.0,156.0 L1179.0,140.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
<polyline points="840,917 840.0,897.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M840,881 L848.0,897.0 L832.0,897.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="852" y="909" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 言い方</text>
<line x1="12" y1="917" x2="1275.0" y2="917" stroke="#6d28d9" stroke-width="2"/>
<line x1="405.0" y1="917" x2="405.0" y2="951" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#テスト駆動開発はどう言われてきたか" aria-label="「隔たりを操る技法（ベック 2002）」の章へ"><title>「隔たりを操る技法（ベック 2002）」の章へ</title>
<rect x="275.0" y="951" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="405.0" y="986" font-size="15" text-anchor="middle" fill="#0f172a">隔たりを操る技法（ベック 2002）</text>
</a>
<line x1="695.0" y1="917" x2="695.0" y2="951" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#テスト駆動開発はどう言われてきたか" aria-label="「二つのルール（ベック 2002）」の章へ"><title>「二つのルール（ベック 2002）」の章へ</title>
<rect x="565.0" y="951" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="695.0" y="986" font-size="17" text-anchor="middle" fill="#0f172a">二つのルール（ベック 2002）</text>
</a>
<line x1="985.0" y1="917" x2="985.0" y2="951" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#テスト駆動開発はどう言われてきたか" aria-label="「五つの手順（ベック 2023）」の章へ"><title>「五つの手順（ベック 2023）」の章へ</title>
<rect x="855.0" y="951" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="985.0" y="986" font-size="17" text-anchor="middle" fill="#0f172a">五つの手順（ベック 2023）</text>
</a>
<line x1="1275.0" y1="917" x2="1275.0" y2="951" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#テスト駆動開発はどう言われてきたか" aria-label="「コーディングを導く（ISTQB）」の章へ"><title>「コーディングを導く（ISTQB）」の章へ</title>
<rect x="1145.0" y="951" width="260" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="1275.0" y="986" font-size="17" text-anchor="middle" fill="#0f172a">コーディングを導く（ISTQB）</text>
</a>
<line x1="12" y1="1017" x2="840.0" y2="1017" stroke="#6d28d9" stroke-width="2"/>
<line x1="12" y1="917" x2="12" y2="1017" stroke="#6d28d9" stroke-width="2"/>
<line x1="840.0" y1="1017" x2="840.0" y2="1051" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#テスト駆動開発はどう言われてきたか" aria-label="「このサイトの一旦の定義」の章へ"><title>「このサイトの一旦の定義」の章へ</title>
<rect x="710.0" y="1051" width="260" height="56" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text class="uml-link__name" x="840.0" y="1086" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="700">このサイトの一旦の定義</text>
</a>
<path class="uml-link__edge" d="M20 1141H1408L1420 1153V1197H20Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1408 1141V1153H1420" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="1175" font-size="17" text-anchor="start" fill="#0f172a">{全部のテストが通れば誤りが無い、と読まない}</text>
<polyline points="1140.0,861 1432,861 1432,1169.0 1420,1169.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>テスト駆動開発を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
