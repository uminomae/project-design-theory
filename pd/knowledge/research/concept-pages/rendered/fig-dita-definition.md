<details id="fig-dita-definition-props" data-peek hidden><summary>DITAのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「DITA」
- 何の一種か（汎化）：「文書の仕組み」
- 性質（属性）：「書く形」「単位」「束ね方」「型の広げ方」「出力」「作られた目的」「部品」
- つながり（関連）：「DITA で見る」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>DITAのクラス図</b> <a class="info-i" href="#fig-dita-definition-props" aria-label="DITAのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-dita-definition" data-zoom data-zoom-title="DITAのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 576" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に DITA の Class（書く形・単位・束ね方・型の広げ方・出力・作られた目的・部品）があり、一般の語「文書の仕組み」の下位に立ちます。このサイトの「DITA で見る」とのつながりの線と、ページを XML に書き換えると読まないという制約の注があります。">
<rect width="1200" height="576" fill="#ffffff"/>
<rect x="470" y="30" width="260" height="60" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600" y="55" font-size="16" text-anchor="middle" fill="#334155">（一般の語）</text>
<text x="600" y="78" font-size="22" text-anchor="middle" fill="#0f172a">文書の仕組み</text>
<rect x="382.5" y="190" width="435" height="316" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="234" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">DITA</text>
<rect x="382.5" y="112" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="457.5" y="137" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="457.5,150 457.5,190" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M449.5,174.0 L457.5,190 L465.5,174.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="467.5" y="174" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="382.5" y1="258" x2="817.5" y2="258" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「書く形」の章へ"><title>性質「書く形」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="264" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="288" font-size="19" text-anchor="start" fill="#0f172a">書く形：XML で書く</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「単位」の章へ"><title>性質「単位」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="298" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="322" font-size="19" text-anchor="start" fill="#0f172a">単位：型を持つ topic</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「束ね方」の章へ"><title>性質「束ね方」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="332" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="356" font-size="19" text-anchor="start" fill="#0f172a">束ね方：map で束ねて使い回す</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「型の広げ方」の章へ"><title>性質「型の広げ方」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="366" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="390" font-size="19" text-anchor="start" fill="#0f172a">型の広げ方：既にある型から派生させる</text>
</a>
<a class="uml-link" href="#dita-はどう言われてきたか" aria-label="性質「出力」の章へ"><title>性質「出力」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="400" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="424" font-size="19" text-anchor="start" fill="#0f172a">出力：一つの原稿から多くの出力</text>
</a>
<a class="uml-link" href="#なぜdita-という語が切り出されたのか" aria-label="性質「作られた目的」の章へ"><title>性質「作られた目的」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="434" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="458" font-size="19" text-anchor="start" fill="#0f172a">作られた目的：型分け・部品化・使い回し</text>
</a>
<a class="uml-link" href="#dita-の陰に隠れる細かな事柄" aria-label="性質「部品」の章へ"><title>性質「部品」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="468" width="423" height="32" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="492" font-size="19" text-anchor="start" fill="#0f172a">部品：topic・情報の型・map・特殊化</text>
</a>
<polyline points="600,190 600.0,106.0" fill="none" stroke="#334155" stroke-width="2"/><path d="M600,90 L608.0,106.0 L592.0,106.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="616" y="148" font-size="16" text-anchor="start" fill="#334155">XML で技術文書を書く</text>
<a class="uml-link" href="site-dita.html" aria-label="DITA で見るのページへ"><title>DITA で見るのページへ</title>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="145" y="68" font-size="20" text-anchor="middle" fill="#0f172a">DITA で見る</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">一枚の中身の型を当てる</text>
<path transform="translate(250 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<polyline points="270,73.0 382.5,204" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="930" y="40" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1055" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="817.5,214 890,214 890,68 914.0,68.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,68 L914.0,76.0 L914.0,60.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="116" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="930" y="140" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="162" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1055" y="185" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="817.5,214 890,214 890,168 914.0,168.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,168 L914.0,176.0 L914.0,160.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="216" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<text x="898" y="232" font-size="14" text-anchor="start" fill="#334155">実現</text>
</svg>
<figcaption>DITAを一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
