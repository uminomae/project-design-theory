<details id="fig-project-tdd-uml-props" data-peek hidden><summary>広義のテスト駆動開発と、四つの種類の図のプロパティ</summary>

- 図の種類：UML のクラス図（«interface» と、それを満たす Realization）
- ページの種類（ナレッジタイプ）：アダプタ（adapter）
- 約束（«interface»）の名：「広義のテスト駆動開発」
- 操作：「作る前に、何があるか」「合うかを見分けるもの」「合わないとき」
- 約束を満たすもの：「狭義のテスト駆動開発」「受け入れテスト駆動開発」「問いが先のテスト駆動開発」「素朴なテスト駆動開発」
- 読み取り元：interface の印のすぐ後の表（列と行）と、見方ごとの章か小見出し
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>広義のテスト駆動開発と、四つの種類の図</b> <a class="info-i" href="#fig-project-tdd-uml-props" aria-label="広義のテスト駆動開発と、四つの種類の図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-project-tdd-uml" data-zoom data-zoom-title="広義のテスト駆動開発と、四つの種類の図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 474" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="«interface» 広義のテスト駆動開発の図。操作は三つ：作る前に、何があるか・合うかを見分けるもの・合わないとき。狭義のテスト駆動開発・受け入れテスト駆動開発・問いが先のテスト駆動開発・素朴なテスト駆動開発の四つが、それぞれ点線と白い三角で、この約束を満たす。">
<rect width="100%" height="100%" fill="#ffffff"/>
<rect x="380" y="20" width="440" height="184" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600.0" y="46" font-size="15" text-anchor="middle" fill="#64748b">«interface»</text>
<text x="600.0" y="72" font-size="21" text-anchor="middle" fill="#0f172a" font-weight="bold">広義のテスト駆動開発</text>
<line x1="380" y1="86" x2="820" y2="86" stroke="#334155" stroke-width="2"/>
<text x="398" y="116" font-size="18" text-anchor="start" fill="#0f172a">作る前に、何があるか()</text>
<text x="398" y="152" font-size="18" text-anchor="start" fill="#0f172a">合うかを見分けるもの()</text>
<text x="398" y="188" font-size="18" text-anchor="start" fill="#0f172a">合わないとき()</text>
<path d="M600.0,220 L600.0,382.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<path d="M540.0,302.0 L600.0,302.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#狭義のテスト駆動開発" aria-label="「狭義のテスト駆動開発」の章へ"><title>「狭義のテスト駆動開発」の章へ</title>
<rect x="220.0" y="274" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="380.0" y="309" font-size="18" text-anchor="middle" fill="#0f172a">狭義のテスト駆動開発</text>
</a>
<path d="M660.0,302.0 L600.0,302.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#受け入れテスト駆動開発" aria-label="「受け入れテスト駆動開発」の章へ"><title>「受け入れテスト駆動開発」の章へ</title>
<rect x="660.0" y="274" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="820.0" y="309" font-size="18" text-anchor="middle" fill="#0f172a">受け入れテスト駆動開発</text>
</a>
<path d="M540.0,382.0 L600.0,382.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#問いが先のテスト駆動開発" aria-label="「問いが先のテスト駆動開発」の章へ"><title>「問いが先のテスト駆動開発」の章へ</title>
<rect x="220.0" y="354" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="380.0" y="389" font-size="18" text-anchor="middle" fill="#0f172a">問いが先のテスト駆動開発</text>
</a>
<path d="M660.0,382.0 L600.0,382.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#素朴なテスト駆動開発" aria-label="「素朴なテスト駆動開発」の章へ"><title>「素朴なテスト駆動開発」の章へ</title>
<rect x="660.0" y="354" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="820.0" y="389" font-size="18" text-anchor="middle" fill="#0f172a">素朴なテスト駆動開発</text>
</a>
<path d="M590.0,220 L600.0,204 L610.0,220 Z" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
<text x="600.0" y="454" font-size="15" text-anchor="middle" fill="#64748b">点線と白い三角：約束を満たす（Realization）。左右の箱は、それぞれの見方の章</text>
</svg>
<figcaption>広義のテスト駆動開発の約束と、それを満たす四つの種類（表から描いた図）</figcaption>
</figure>
