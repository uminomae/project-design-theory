<details id="fig-decision-making-definition-props" data-peek hidden><summary>意思決定のクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：標準ライブラリ（std-lib）
- クラス：「意思決定」（抽象）
- 性質（属性）：「辞書の定義」「見る範囲」「前の論」
- つながり（関連）：「エフェクチュエーション」「抱持」「Love駆動開発」
- 区別するもの：「問題解決」「意味づけ」
- 制約：「語の指す範囲を、一つに決まると読まない」「最善の決め方があると読まない」「三つの模型を、排し合うものと読まない」「面の並べ方を、著者たちの分け方と読まない」「後の論が、前の論を消したと読まない」
- 下位の組（面）：「選ぶ」「探して止める」「捉えて見積もる」「見分けて試す」「体と感情に支えられる」「組織から出てくる」「選ぶ前と外」「仮案１（円と二つの軸）」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>意思決定のクラス図</b> <a class="info-i" href="#fig-decision-making-definition-props" aria-label="意思決定のクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-decision-making-definition" data-zoom data-zoom-title="意思決定のクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 944" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央に抽象の意思決定の箱（辞書の定義・見る範囲・前の論）があり、下に面の下位（選ぶ・探して止める・捉えて見積もる・見分けて試す・体と感情・組織・選ぶ前と外・仮案１を強める）、横に問題解決・意味づけとの区別と、エフェクチュエーション・抱持・Love駆動開発への関連、五つの制約の注が付きます。">
<rect width="1200" height="944" fill="#ffffff"/>
<rect x="410.0" y="110" width="380" height="180" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="132" font-size="14" text-anchor="middle" fill="#334155">{abstract}</text>
<text x="600" y="164" font-size="26" text-anchor="middle" font-weight="700" font-style="italic" fill="#0f172a">意思決定</text>
<rect x="410.0" y="32" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="485.0" y="57" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="485.0,70 485.0,110" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M477.0,94.0 L485.0,110 L493.0,94.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="495.0" y="94" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="410.0" y1="178" x2="790.0" y2="178" stroke="#2e3a6e" stroke-width="2"/>
<text x="428.0" y="208" font-size="19" text-anchor="start" fill="#0f172a">辞書の定義：選択肢から一つを選ぶ</text>
<text x="428.0" y="242" font-size="19" text-anchor="start" fill="#0f172a">見る範囲：選ぶ一瞬から前と後・外へ</text>
<text x="428.0" y="276" font-size="19" text-anchor="start" fill="#0f172a">前の論：物差しや出発点として残る</text>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="68" font-size="20" text-anchor="middle" fill="#0f172a">エフェクチュエーション</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">サイモンから着想を得た論</text>
<polyline points="270,73.0 410.0,124" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="132" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="160" font-size="20" text-anchor="middle" fill="#0f172a">抱持</text>
<text x="145" y="184" font-size="15" text-anchor="middle" fill="#334155">回せないとき、問いを持つ</text>
<polyline points="270,165.0 410.0,165.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="224" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="252" font-size="20" text-anchor="middle" fill="#0f172a">Love駆動開発</text>
<text x="145" y="276" font-size="15" text-anchor="middle" fill="#334155">違和感と問いが向きの手がかり</text>
<polyline points="270,257.0 410.0,257.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="316" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="344" font-size="20" text-anchor="middle" fill="#0f172a">問題解決</text>
<text x="145" y="368" font-size="15" text-anchor="middle" fill="#334155">«区別» 課題・目標・行為の設計</text>
<polyline points="410.0,276 270,349.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M280.5,334.5 L270,349.0 L287.9,348.7" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="408" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="436" font-size="20" text-anchor="middle" fill="#0f172a">意味づけ</text>
<text x="145" y="460" font-size="15" text-anchor="middle" fill="#334155">«区別» 混乱を減らす問い</text>
<polyline points="410.0,276 270,441.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M274.3,423.6 L270,441.0 L286.5,434.0" fill="none" stroke="#334155" stroke-width="2"/>
<polyline points="600,516 600.0,306.0" fill="none" stroke="#334155" stroke-width="2"/><path d="M600,290 L608.0,306.0 L592.0,306.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="612" y="508" font-size="16" text-anchor="start" fill="#334155">{incomplete, overlapping} 面</text>
<line x1="12" y1="516" x2="1035.0" y2="516" stroke="#334155" stroke-width="2"/>
<line x1="165.0" y1="516" x2="165.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="35.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="165.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">選ぶ</text>
<line x1="455.0" y1="516" x2="455.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="325.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="455.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">探して止める</text>
<line x1="745.0" y1="516" x2="745.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="615.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="745.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">捉えて見積もる</text>
<line x1="1035.0" y1="516" x2="1035.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="905.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1035.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">見分けて試す</text>
<line x1="12" y1="616" x2="1035.0" y2="616" stroke="#334155" stroke-width="2"/>
<line x1="12" y1="516" x2="12" y2="616" stroke="#334155" stroke-width="2"/>
<line x1="165.0" y1="616" x2="165.0" y2="650" stroke="#334155" stroke-width="2"/>
<rect x="35.0" y="650" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="165.0" y="685" font-size="17" text-anchor="middle" fill="#0f172a">体と感情に支えられる</text>
<line x1="455.0" y1="616" x2="455.0" y2="650" stroke="#334155" stroke-width="2"/>
<rect x="325.0" y="650" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="455.0" y="685" font-size="17" text-anchor="middle" fill="#0f172a">組織から出てくる</text>
<line x1="745.0" y1="616" x2="745.0" y2="650" stroke="#334155" stroke-width="2"/>
<rect x="615.0" y="650" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="745.0" y="685" font-size="17" text-anchor="middle" fill="#0f172a">選ぶ前と外</text>
<line x1="1035.0" y1="616" x2="1035.0" y2="650" stroke="#334155" stroke-width="2"/>
<rect x="905.0" y="650" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1035.0" y="685" font-size="17" text-anchor="middle" fill="#0f172a">仮案１（円と二つの軸）</text>
<rect x="20" y="740" width="1160" height="184" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="774" font-size="17" text-anchor="start" fill="#0f172a">{語の指す範囲を、一つに決まると読まない}</text>
<text x="36" y="806" font-size="17" text-anchor="start" fill="#0f172a">{最善の決め方があると読まない}</text>
<text x="36" y="838" font-size="17" text-anchor="start" fill="#0f172a">{三つの模型を、排し合うものと読まない}</text>
<text x="36" y="870" font-size="17" text-anchor="start" fill="#0f172a">{面の並べ方を、著者たちの分け方と読まない}</text>
<text x="36" y="902" font-size="17" text-anchor="start" fill="#0f172a">{後の論が、前の論を消したと読まない}</text>
<polyline points="790.0,270 1192,270 1192,832.0 1180,832.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>意思決定を一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
