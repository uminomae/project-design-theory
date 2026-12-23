<details id="fig-dita-definition-props" data-peek hidden><summary>DITAのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「DITA」
- 何の一つか（実例・モデルの層）：「文書の仕組み」
- 二つの層（試し）：真ん中の箱は一つの物（実例）。つながり・区別・読みの並びは、語と概念の網の層で、下位クラスではない
- 性質（属性）：「書く形」「単位」「束ね方」「型の広げ方」「出力」「作られた目的」「部品」
- つながり（関連）：「このサイトを、DITA で読む」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>DITAのクラス図</b> <a class="info-i" href="#fig-dita-definition-props" aria-label="DITAのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-dita-definition" data-zoom data-zoom-title="DITAのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 650" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に、DITA という一つの仕組みを、文書の仕組みの一つ（実例）として描きます（性質：書く形・単位・束ね方・型の広げ方・出力・作られた目的・部品）。このサイトの「このサイトを、DITA で読む」とのつながりの線があります。">
<rect width="1200" height="650" fill="#ffffff"/>
<rect x="382.5" y="110" width="435" height="470" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">DITA : 文書の仕組み</text>
<line x1="472" y1="162" x2="728" y2="162" stroke="#0f172a" stroke-width="2"/>
<text x="817.5" y="100" font-size="15" text-anchor="end" fill="#2e3a6e">モデルの層：一つの物（実例）</text>
<text x="612" y="604" font-size="15" text-anchor="start" fill="#334155">XML で技術文書を書く仕組みの一つ</text>
<rect x="382.5" y="32" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="457.5" y="57" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="457.5,70 457.5,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M449.5,94.0 L457.5,110 L465.5,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="467.5" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="382.5" y1="178" x2="817.5" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「書く形」の章へ"><title>性質「書く形」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="185" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="219" font-size="19" text-anchor="start" fill="#0f172a">書く形 = XML で書く</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「単位」の章へ"><title>性質「単位」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="241" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="275" font-size="19" text-anchor="start" fill="#0f172a">単位 = 型を持つ topic</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「束ね方」の章へ"><title>性質「束ね方」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="297" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="331" font-size="19" text-anchor="start" fill="#0f172a">束ね方 = map で束ねて使い回す</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「型の広げ方」の章へ"><title>性質「型の広げ方」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="353" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="387" font-size="19" text-anchor="start" fill="#0f172a">型の広げ方 = 既にある型から派生させる</text>
</a>
<a class="uml-link" href="#dita-はどう言われてきたか" aria-label="性質「出力」の章へ"><title>性質「出力」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="409" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="443" font-size="19" text-anchor="start" fill="#0f172a">出力 = 一つの原稿から多くの出力</text>
</a>
<a class="uml-link" href="#なぜdita-という語が切り出されたのか" aria-label="性質「作られた目的」の章へ"><title>性質「作られた目的」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="465" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="499" font-size="19" text-anchor="start" fill="#0f172a">作られた目的 = 型分け・部品化・使い回し</text>
</a>
<a class="uml-link" href="#dita-の陰に隠れる細かな事柄" aria-label="性質「部品」の章へ"><title>性質「部品」の章へ</title>
<rect class="uml-link__hit" x="388.5" y="521" width="423" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="400.5" y="555" font-size="19" text-anchor="start" fill="#0f172a">部品 = topic・情報の型・map・特殊化</text>
</a>
<text x="20" y="26" font-size="15" text-anchor="start" fill="#334155">網の層：語と概念のつながり</text>
<a class="uml-link" href="site-dita.html" aria-label="このサイトを、DITA で読むのページへ"><title>このサイトを、DITA で読むのページへ</title>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="145" y="68" font-size="16" text-anchor="middle" fill="#0f172a">このサイトを、DITA で読む</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">一枚の中身の型を当てる</text>
<path transform="translate(250 44) scale(1.25)" d="M3 1.8h4l2.2 2.2v6.2H3zM7 1.8V4h2.2M4.6 6.2h2.8M4.6 8h2.8" fill="none" stroke="#334155" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>
</a>
<polyline points="270,73.0 382.5,124" fill="none" stroke="#334155" stroke-width="2"/>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<rect x="930" y="40" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1055" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
</a>
<polyline points="817.5,134 890,134 890,68 914.0,68.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,68 L914.0,76.0 L914.0,60.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="116" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="930" y="140" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="162" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1055" y="185" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="817.5,134 890,134 890,168 914.0,168.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,168 L914.0,176.0 L914.0,160.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="216" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<text x="898" y="232" font-size="14" text-anchor="start" fill="#334155">実現</text>
</svg>
<figcaption>DITA を、文書の仕組みの一つとして見る（ページの印から描いた図）</figcaption>
</figure>
