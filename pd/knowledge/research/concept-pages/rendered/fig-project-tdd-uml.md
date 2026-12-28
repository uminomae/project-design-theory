<details id="fig-project-tdd-uml-props" data-peek hidden><summary>テスト駆動開発とプロジェクトデザインをつなぐ図のプロパティ</summary>

- 図の種類：UML のクラス図（«interface» と、それを満たす Realization）
- ページの種類（ナレッジタイプ）：アダプタ（adapter）
- 約束（«interface»）の名：「決めて、確かめて、次を決める」
- 操作：「決めること」「確かめること」「合否を決めるもの」「合わないとき」
- 約束を満たすもの：「狭い意味のテスト駆動開発」「受け入れテスト駆動開発」「ファサードの作り方」
- 読み取り元：interface の印のすぐ後の表（列と行）と、見方ごとの章か小見出し
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>テスト駆動開発とプロジェクトデザインをつなぐ図</b> <a class="info-i" href="#fig-project-tdd-uml-props" aria-label="テスト駆動開発とプロジェクトデザインをつなぐ図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-project-tdd-uml" data-zoom data-zoom-title="テスト駆動開発とプロジェクトデザインをつなぐ図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 510" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="«interface» 決めて、確かめて、次を決めるの図。操作は四つ：決めること・確かめること・合否を決めるもの・合わないとき。狭い意味のテスト駆動開発・受け入れテスト駆動開発・ファサードの作り方の三つが、それぞれ点線と白い三角で、この約束を満たす。">
<rect width="100%" height="100%" fill="#ffffff"/>
<rect x="380" y="20" width="440" height="220" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600.0" y="46" font-size="15" text-anchor="middle" fill="#64748b">«interface»</text>
<text x="600.0" y="72" font-size="21" text-anchor="middle" fill="#0f172a" font-weight="bold">決めて、確かめて、次を決める</text>
<line x1="380" y1="86" x2="820" y2="86" stroke="#334155" stroke-width="2"/>
<text x="398" y="116" font-size="18" text-anchor="start" fill="#0f172a">決めること()</text>
<text x="398" y="152" font-size="18" text-anchor="start" fill="#0f172a">確かめること()</text>
<text x="398" y="188" font-size="18" text-anchor="start" fill="#0f172a">合否を決めるもの()</text>
<text x="398" y="224" font-size="18" text-anchor="start" fill="#0f172a">合わないとき()</text>
<path d="M600.0,256 L600.0,418.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<path d="M540.0,338.0 L600.0,338.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#狭い意味のテスト駆動開発" aria-label="「狭い意味のテスト駆動開発」の章へ"><title>「狭い意味のテスト駆動開発」の章へ</title>
<rect x="220.0" y="310" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="380.0" y="345" font-size="18" text-anchor="middle" fill="#0f172a">狭い意味のテスト駆動開発</text>
</a>
<path d="M660.0,338.0 L600.0,338.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#受け入れテスト駆動開発" aria-label="「受け入れテスト駆動開発」の章へ"><title>「受け入れテスト駆動開発」の章へ</title>
<rect x="660.0" y="310" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="820.0" y="345" font-size="18" text-anchor="middle" fill="#0f172a">受け入れテスト駆動開発</text>
</a>
<path d="M540.0,418.0 L600.0,418.0" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<a class="uml-link" href="#ファサードの作り方ではどう重なるか" aria-label="「ファサードの作り方」の章へ"><title>「ファサードの作り方」の章へ</title>
<rect x="220.0" y="390" width="320" height="56" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text class="uml-link__name" x="380.0" y="425" font-size="18" text-anchor="middle" fill="#0f172a">ファサードの作り方</text>
</a>
<path d="M590.0,256 L600.0,240 L610.0,256 Z" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
<text x="600.0" y="490" font-size="15" text-anchor="middle" fill="#64748b">点線と白い三角：約束を満たす（Realization）。左右の箱は、それぞれの見方の章</text>
</svg>
<figcaption>三つの進め方に同じ問いを当てる約束と、それを満たす進め方（表から描いた図）</figcaption>
</figure>
