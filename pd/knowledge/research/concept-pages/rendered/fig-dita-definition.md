<details id="fig-dita-definition-props" data-peek hidden><summary>DITAのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「DITA」
- 何の一つか（実例・モデルの層）：「文書の仕組み」
- 二つの層（試し）：真ん中の箱は一つの物（実例）。つながり・区別・読みの並びは、語と概念の網の層で、下位クラスではない
- 性質（属性）：「書く形」「単位」「出力」「作られた目的」「部品」
- メソッド：「束ねて使い回す」「型を派生させる」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>DITAのクラス図</b> <a class="info-i" href="#fig-dita-definition-props" aria-label="DITAのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-dita-definition" data-zoom data-zoom-title="DITAのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 761" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に「DITA」のクラスがあります。「文書の仕組み」の実例として描きます。性質は、「書く形」（XML で書く）、「単位」（型を持つ topic）、「出力」（一つの原稿から多くの出力）、「作られた目的」（型分け・部品化・使い回し）、「部品」（topic・情報の型・map・特殊化）です。メソッドは、「束ねて使い回す」（map で束ねて使い回す）、「型を派生させる」（既にある型から派生させる）です。満たす約束の interface は、「段階の受け取られ方」です。創造の5段階（保留）は、注釈に状態を書いています。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（確認待ち）に付いています。">
<rect width="1200" height="761" fill="#ffffff"/>
<rect x="391.9" y="110" width="416.2" height="555" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">DITA : 文書の仕組み</text>
<line x1="472" y1="162" x2="728" y2="162" stroke="#0f172a" stroke-width="2"/>
<text x="808.1" y="100" font-size="15" text-anchor="end" fill="#2e3a6e">モデルの層：一つの物（実例）</text>
<text x="612" y="689" font-size="15" text-anchor="start" fill="#334155">XML で技術文書を書く仕組みの一つ</text>
<rect x="391.9" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="466.9" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="466.9" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="466.9,70 466.9,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M458.9,94.0 L466.9,110 L474.9,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="476.9" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="391.9" y1="178" x2="808.1" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="393.4" y="468" width="413.2" height="34.5" fill="#fff1c2"/>
<text x="409.9" y="492" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="393.4" y="629" width="413.2" height="34.5" fill="#fff1c2"/>
<text x="409.9" y="653" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「書く形」の章へ"><title>性質「書く形」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="185" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="219" font-size="19" text-anchor="start" fill="#0f172a">書く形 = XML で書く</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="性質「単位」の章へ"><title>性質「単位」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="241" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="275" font-size="19" text-anchor="start" fill="#0f172a">単位 = 型を持つ topic</text>
</a>
<a class="uml-link" href="#dita-はどう言われてきたか" aria-label="性質「出力」の章へ"><title>性質「出力」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="297" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="331" font-size="19" text-anchor="start" fill="#0f172a">出力 = 一つの原稿から多くの出力</text>
</a>
<a class="uml-link" href="#なぜdita-という語が切り出されたのか" aria-label="性質「作られた目的」の章へ"><title>性質「作られた目的」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="353" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="387" font-size="19" text-anchor="start" fill="#0f172a">作られた目的 = 型分け・部品化・使い回し</text>
</a>
<a class="uml-link" href="#dita-の陰に隠れる細かな事柄" aria-label="性質「部品」の章へ"><title>性質「部品」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="409" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="443" font-size="19" text-anchor="start" fill="#0f172a">部品 = topic・情報の型・map・特殊化</text>
</a>
<line x1="391.9" y1="504" x2="808.1" y2="504" stroke="#2e3a6e" stroke-width="2"/>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="メソッド「束ねて使い回す」の章へ"><title>メソッド「束ねて使い回す」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="511" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="545" font-size="19" text-anchor="start" fill="#0f172a">束ねて使い回す()</text>
</a>
<a class="uml-link" href="#dita-を一旦どう定義するか" aria-label="メソッド「型を派生させる」の章へ"><title>メソッド「型を派生させる」の章へ</title>
<rect class="uml-link__hit" x="397.9" y="567" width="404.2" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="409.9" y="601" font-size="19" text-anchor="start" fill="#0f172a">型を派生させる()</text>
</a>
<a class="uml-link" href="#創造の5段階" aria-label="「創造の5段階」の章へ"><title>「創造の5段階」の章へ</title>
<path class="uml-link__edge" d="M930 40H1168L1180 52V84H930Z" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/><path d="M1168 40V52H1180" fill="none" stroke="#94a3b8" stroke-width="2"/>
<text class="uml-link__name" x="1055" y="68" font-size="16" text-anchor="middle" fill="#334155">創造の5段階：🚧 工事中</text>
</a>
<polyline points="808.1,154 904,154 904,62 930,62" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
<a class="uml-link" href="#発達の段階によってどう受け取られうるか" aria-label="「段階の受け取られ方」の章へ"><title>「段階の受け取られ方」の章へ</title>
<rect x="930" y="100" width="250" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="122" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text class="uml-link__name" x="1055" y="145" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
</a>
<polyline points="808.1,134 890,134 890,128 914.0,128.0" fill="none" stroke="#0e7490" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,128 L914.0,136.0 L914.0,120.0 Z" fill="#ffffff" stroke="#0e7490" stroke-width="2"/>
</svg>
<figcaption>DITA を、文書の仕組みの一つとして見る（ページの印から描いた図）</figcaption>
</figure>
