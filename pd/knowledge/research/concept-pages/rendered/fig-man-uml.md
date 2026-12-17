<details id="fig-man-uml-props" data-peek hidden><summary>説明書の図のプロパティ</summary>

- 図の種類：UML のクラス図（«interface» と、それを満たす Realization）
- ページの種類（ナレッジタイプ）：アダプタ（interface の印）
- 約束（«interface»）の名：「説明書」
- 操作：「何を受け取り、何を返すか」「省略されている既定値」
- 約束を満たすもの：「exp(z)」
- 読み取り元：interface の印のすぐ後の表（列と行）と、見方ごとの章か小見出し
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>説明書の図</b> <a class="info-i" href="#fig-man-uml-props" aria-label="説明書の図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-man-uml" data-zoom data-zoom-title="説明書の図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 406" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="«interface» 説明書の図。操作は二つ：何を受け取り、何を返すか・省略されている既定値。exp(z) が、点線と白い三角で、この約束を満たす。">
<rect width="100%" height="100%" fill="#ffffff"/>
<rect x="380" y="20" width="440" height="136" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600.0" y="46" font-size="15" text-anchor="middle" fill="#64748b">«interface»</text>
<text x="600.0" y="72" font-size="21" text-anchor="middle" fill="#0f172a" font-weight="bold">説明書</text>
<line x1="380" y1="86" x2="820" y2="86" stroke="#334155" stroke-width="2"/>
<text x="398" y="116" font-size="18" text-anchor="start" fill="#0f172a">何を受け取り、何を返すか()</text>
<text x="398" y="152" font-size="18" text-anchor="start" fill="#0f172a">省略されている既定値()</text>
<path d="M600.0,286 L600.0,172" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="7 5"/>
<rect x="475.0" y="286" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600.0" y="321" font-size="18" text-anchor="middle" fill="#0f172a">exp(z)</text>
<path d="M590.0,172 L600.0,156 L610.0,172 Z" fill="#ffffff" stroke="#334155" stroke-width="1.5"/>
<text x="600.0" y="386" font-size="15" text-anchor="middle" fill="#64748b">点線と白い三角：約束を満たす（Realization）。下の箱は、それぞれの見方の章</text>
</svg>
<figcaption>説明書の約束と、それを満たす関数（表と章から描いた図）</figcaption>
</figure>
