<details id="fig-debt-definition-props" data-peek hidden><summary>負債のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「負債」（抽象）
- 性質（属性）：「当事者」「約束」「線を引く所」「取り分」
- つながり（関連）：「理解負債」「間にある概念」
- 区別するもの：「証拠金の借り入れ」
- 制約：「貸すと信じるの語のつながりを、同じ形の証と読まない」「たとえの負債の貸し手を、契約の上の貸し手と読まない」
- 下位の組（言い方）：「会計の目」「金融の目」「ソフトウェアのたとえ」「このサイトの一旦の定義」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>負債のクラス図</b> <a class="info-i" href="#fig-debt-definition-props" aria-label="負債のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-debt-definition" data-zoom data-zoom-title="負債のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 592" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="負債のクラス図。負債は一般の語そのもの（抽象）。性質は四つ：当事者は貸し手と借り手。先に受け取り、あとで決まった額を渡す約束。線を引く所は不確かな先の価値の幅。取り分は、貸し手は上限まで、株主は床から上。下位の言い方は、会計の目・金融の目・ソフトウェアのたとえ・このサイトの一旦の定義（強めて描く）。理解負債（負債の語を借りた名）と間にある概念につながり、証拠金の借り入れ（足りない分を負う人が違う）とは区別する。創造の5段階への当てはめは保留。制約は二つ：貸すと信じるの語のつながりを同じ形の証と読まない、たとえの負債の貸し手を契約の上の貸し手と読まない。">
<rect width="1200" height="592" fill="#ffffff"/>
<rect x="382.5" y="110" width="435" height="214" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="132" font-size="14" text-anchor="middle" fill="#334155">{abstract}</text>
<text x="600" y="164" font-size="26" text-anchor="middle" font-weight="700" font-style="italic" fill="#0f172a">負債</text>
<rect x="382.5" y="32" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="457.5" y="57" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="457.5,70 457.5,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M449.5,94.0 L457.5,110 L465.5,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="467.5" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="382.5" y1="178" x2="817.5" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<text x="400.5" y="208" font-size="19" text-anchor="start" fill="#0f172a">当事者：貸し手と借り手</text>
<text x="400.5" y="242" font-size="19" text-anchor="start" fill="#0f172a">約束：先に受け取り、あとで決まった額を渡す</text>
<text x="400.5" y="276" font-size="19" text-anchor="start" fill="#0f172a">線を引く所：不確かな先の価値の幅</text>
<text x="400.5" y="310" font-size="19" text-anchor="start" fill="#0f172a">取り分：貸し手は上限まで、株主は床から上</text>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="68" font-size="20" text-anchor="middle" fill="#0f172a">理解負債</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">負債の語を借りた名</text>
<polyline points="270,73.0 382.5,124" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="132" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="160" font-size="20" text-anchor="middle" fill="#0f172a">間にある概念</text>
<text x="145" y="184" font-size="15" text-anchor="middle" fill="#334155">会計と金融の間に立つ</text>
<polyline points="270,165.0 382.5,165.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="224" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="252" font-size="20" text-anchor="middle" fill="#0f172a">証拠金の借り入れ</text>
<text x="145" y="276" font-size="15" text-anchor="middle" fill="#334155">«区別» 足りない分を負う人が違う</text>
<polyline points="382.5,257.0 270,257.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M286.0,249.0 L270,257.0 L286.0,265.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="930" y="40" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text x="1055" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
<polyline points="817.5,134 890,134 890,68 914.0,68.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,68 L914.0,76.0 L914.0,60.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="116" font-size="14" text-anchor="end" fill="#334155">保留</text>
<rect x="930" y="140" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="162" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text x="1055" y="185" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
<polyline points="817.5,134 890,134 890,168 914.0,168.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,168 L914.0,176.0 L914.0,160.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="898" y="212" font-size="14" text-anchor="start" fill="#334155">実現</text>
<polyline points="600,360 600.0,340.0" fill="none" stroke="#334155" stroke-width="2"/><path d="M600,324 L608.0,340.0 L592.0,340.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="612" y="352" font-size="16" text-anchor="start" fill="#334155">{incomplete, overlapping} 言い方</text>
<line x1="195.0" y1="360" x2="1005.0" y2="360" stroke="#334155" stroke-width="2"/>
<line x1="195.0" y1="360" x2="195.0" y2="394" stroke="#334155" stroke-width="2"/>
<rect x="75.0" y="394" width="240" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="195.0" y="429" font-size="17" text-anchor="middle" fill="#0f172a">会計の目</text>
<line x1="465.0" y1="360" x2="465.0" y2="394" stroke="#334155" stroke-width="2"/>
<rect x="345.0" y="394" width="240" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="465.0" y="429" font-size="17" text-anchor="middle" fill="#0f172a">金融の目</text>
<line x1="735.0" y1="360" x2="735.0" y2="394" stroke="#334155" stroke-width="2"/>
<rect x="615.0" y="394" width="240" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="735.0" y="429" font-size="17" text-anchor="middle" fill="#0f172a">ソフトウェアのたとえ</text>
<line x1="1005.0" y1="360" x2="1005.0" y2="394" stroke="#334155" stroke-width="2"/>
<rect x="885.0" y="394" width="240" height="56" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="1005.0" y="429" font-size="17" text-anchor="middle" fill="#0f172a" font-weight="700">このサイトの一旦の定義</text>
<rect x="20" y="484" width="1160" height="88" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="518" font-size="17" text-anchor="start" fill="#0f172a">{貸すと信じるの語のつながりを、同じ形の証と読まない}</text>
<text x="36" y="550" font-size="17" text-anchor="start" fill="#0f172a">{たとえの負債の貸し手を、契約の上の貸し手と読まない}</text>
<polyline points="817.5,304 1192,304 1192,528.0 1180,528.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>負債を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
