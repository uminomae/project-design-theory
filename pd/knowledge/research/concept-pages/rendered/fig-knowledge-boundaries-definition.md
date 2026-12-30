<details id="fig-knowledge-boundaries-definition-props" data-peek hidden><summary>知識の境目のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：外部ライブラリ（ext-lib）
- クラス：「知識の境目」
- 性質（属性）：「境目の扱い方の一つ」「要る共通の知識」「当たり方」「境目にある違い」「合わない当たり方」
- 下位の組（込み入り方）：「統語の境目」「意味の境目」「実用の境目」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>知識の境目のクラス図</b> <a class="info-i" href="#fig-knowledge-boundaries-definition-props" aria-label="知識の境目のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-knowledge-boundaries-definition" data-zoom data-zoom-title="知識の境目のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 714" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に知識の境目の箱（要る共通の知識・当たり方・境目にある違い・合わない当たり方）があり、下に込み入り方の下位（統語の境目・意味の境目・実用の境目）が付きます。未完成の印が、プロパティの欄（確認待ち）、メソッドの欄（メソッドが無い・確認待ち）に付いています。">
<rect width="1200" height="714" fill="#ffffff"/>
<rect x="300.0" y="110" width="600" height="454" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="154" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">知識の境目</text>
<rect x="300.0" y="24" width="150" height="46" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="375.0" y="41" font-size="13" text-anchor="middle" fill="#334155">«artifact»</text>
<text x="375.0" y="61" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="375.0,70 375.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M367.0,94.0 L375.0,110 L383.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="385.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="300.0" y1="178" x2="900.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<rect x="301.5" y="492" width="597" height="34.5" fill="#fff1c2"/>
<text x="318.0" y="516" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：確認待ち</text>
<rect x="301.5" y="528" width="597" height="34.5" fill="#fff1c2"/>
<text x="318.0" y="552" font-size="17" text-anchor="start" fill="#0f172a">🚧 未完成：メソッドが無い・確認待ち</text>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="性質「境目の扱い方の一つ」の章へ"><title>性質「境目の扱い方の一つ」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="185" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="219" font-size="19" text-anchor="start" fill="#0f172a">境目の扱い方の一つ = 境界物</text>
</a>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="性質「要る共通の知識」の章へ"><title>性質「要る共通の知識」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="241" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="275" font-size="19" text-anchor="start" fill="#0f172a">要る共通の知識 = 共通の言葉・意味・利害と重くなる</text>
</a>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="性質「当たり方」の章へ"><title>性質「当たり方」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="297" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="331" font-size="19" text-anchor="start" fill="#0f172a">当たり方 = 知識を移す・訳す・作り変える</text>
</a>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="性質「境目にある違い」の章へ"><title>性質「境目にある違い」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="353" width="588" height="54" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="387" font-size="19" text-anchor="start" fill="#0f172a">境目にある違い = 意味だけでなく利害も違う</text>
</a>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="性質「合わない当たり方」の章へ"><title>性質「合わない当たり方」の章へ</title>
<rect class="uml-link__hit" x="306.0" y="409" width="588" height="78" rx="4" fill="#ffffff" fill-opacity="0"/>
<text class="uml-link__name" x="318.0" y="443" font-size="19" text-anchor="start" fill="#0f172a">合わない当たり方 = 利害が違う境目に移すと、食い違いと硬直が</text>
<text class="uml-link__name" x="318.0" y="467" font-size="19" text-anchor="start" fill="#0f172a">起きる</text>
</a>
<line x1="300.0" y1="528" x2="900.0" y2="528" stroke="#2e3a6e" stroke-width="2"/>
<polyline points="600,600 600.0,580.0" fill="none" stroke="#6d28d9" stroke-width="2"/><path d="M600,564 L608.0,580.0 L592.0,580.0 Z" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>
<text x="612" y="592" font-size="16" text-anchor="start" fill="#6d28d9">{incomplete, overlapping} 込み入り方</text>
<line x1="330.0" y1="600" x2="870.0" y2="600" stroke="#6d28d9" stroke-width="2"/>
<line x1="330.0" y1="600" x2="330.0" y2="634" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="「統語の境目」の章へ"><title>「統語の境目」の章へ</title>
<rect x="210.0" y="634" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="330.0" y="669" font-size="17" text-anchor="middle" fill="#0f172a">統語の境目</text>
</a>
<line x1="600.0" y1="600" x2="600.0" y2="634" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="「意味の境目」の章へ"><title>「意味の境目」の章へ</title>
<rect x="480.0" y="634" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="600.0" y="669" font-size="17" text-anchor="middle" fill="#0f172a">意味の境目</text>
</a>
<line x1="870.0" y1="600" x2="870.0" y2="634" stroke="#6d28d9" stroke-width="2"/>
<a class="uml-link" href="#カーライルは知識の境目をどう分けたか" aria-label="「実用の境目」の章へ"><title>「実用の境目」の章へ</title>
<rect x="750.0" y="634" width="240" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="870.0" y="669" font-size="17" text-anchor="middle" fill="#0f172a">実用の境目</text>
</a>
</svg>
<figcaption>知識の境目を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
