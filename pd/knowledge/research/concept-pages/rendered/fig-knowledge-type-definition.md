<details id="fig-knowledge-type-definition-props" data-peek hidden><summary>ナレッジタイプのクラス図のプロパティ</summary>

- 図の種類：UML のクラス図（一つの概念を、一つのクラスとして描く）
- ページの種類（ナレッジタイプ）：自作ライブラリ（own-lib）
- クラス：「ナレッジタイプ」
- 何の一種か（汎化）：「ページの分け方」
- 性質（属性）：「たとえ」「層 1」「層 2」「分ける目」「決め方」
- つながり（関連）：「公開前の検査」
- 区別するもの：「入れ物の名」「UML」「C4 モデル」「DITA」
- 制約：「置き場を、repo の実際のフォルダと読まない」「ページが機械のように実行されると読まない」
- 下位の組（層 2 の働き）：「目次」「やり方」「ライブラリ」「アダプタ」「テストコード」「記録」
- 満たす約束（«interface»）：「創造の5段階」「段階の受け取られ方」
- 読み取り元：ページに置いた class の印
- 描き方：ページの印と表・章から機械で描く。ページを直すと、組み立てのたびに描き直す

</details>

<p class="fig-title"><b>ナレッジタイプのクラス図</b> <a class="info-i" href="#fig-knowledge-type-definition-props" aria-label="ナレッジタイプのクラス図のプロパティ"></a></p>

<figure class="glow-card reader-figure concept-figure" id="fig-knowledge-type-definition" data-zoom data-zoom-title="ナレッジタイプのクラス図">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 848" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="group" aria-label="中央にナレッジタイプの箱（たとえ・層 1・層 2・分ける目・決め方）があり、上に一般の語「ページの分け方」、下に層 2 の働きの下位、横に入れ物の名・UML と C4 モデル・DITA との区別と公開前の検査への関連、二つの制約の注が付きます。">
<rect width="1200" height="848" fill="#ffffff"/>
<rect x="470" y="30" width="260" height="60" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="600" y="55" font-size="16" text-anchor="middle" fill="#334155">（一般の語）</text>
<text x="600" y="78" font-size="22" text-anchor="middle" fill="#0f172a">ページの分け方</text>
<rect x="410.0" y="190" width="380" height="248" rx="6" fill="#eef0f7" stroke="#2e3a6e" stroke-width="3"/>
<text x="600" y="234" font-size="26" text-anchor="middle" fill="#0f172a" font-weight="700">ナレッジタイプ</text>
<rect x="410.0" y="112" width="150" height="38" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="485.0" y="137" font-size="16" text-anchor="middle" fill="#0f172a">このページ</text>
<polyline points="485.0,150 485.0,190" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="6 5"/><path d="M477.0,174.0 L485.0,190 L493.0,174.0" fill="none" stroke="#334155" stroke-width="2"/>
<text x="495.0" y="174" font-size="14" text-anchor="start" fill="#334155">«manifest»</text>
<line x1="410.0" y1="258" x2="790.0" y2="258" stroke="#2e3a6e" stroke-width="2"/>
<text x="428.0" y="288" font-size="19" text-anchor="start" fill="#0f172a">たとえ：プログラムの部品</text>
<text x="428.0" y="322" font-size="19" text-anchor="start" fill="#0f172a">層 1：置き場（説明・本体など）</text>
<text x="428.0" y="356" font-size="19" text-anchor="start" fill="#0f172a">層 2：働き（目次・やり方など）</text>
<text x="428.0" y="390" font-size="19" text-anchor="start" fill="#0f172a">分ける目：手順があるか</text>
<text x="428.0" y="424" font-size="19" text-anchor="start" fill="#0f172a">決め方：層 1 を先に、次に層 2</text>
<polyline points="600,190 600.0,106.0" fill="none" stroke="#334155" stroke-width="2"/><path d="M600,90 L608.0,106.0 L592.0,106.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="616" y="148" font-size="16" text-anchor="start" fill="#334155">管理のための一つのフィルター</text>
<rect x="20" y="40" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="68" font-size="20" text-anchor="middle" fill="#0f172a">公開前の検査</text>
<text x="145" y="92" font-size="15" text-anchor="middle" fill="#334155">印の無いページを止める</text>
<polyline points="270,73.0 410.0,204" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="132" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="160" font-size="20" text-anchor="middle" fill="#0f172a">入れ物の名</text>
<text x="145" y="184" font-size="15" text-anchor="middle" fill="#334155">«区別» 概念ページ・読み物</text>
<polyline points="410.0,204 270,165.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M287.6,161.6 L270,165.0 L283.3,177.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="224" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="252" font-size="20" text-anchor="middle" fill="#0f172a">UML</text>
<text x="145" y="276" font-size="15" text-anchor="middle" fill="#334155">«区別» ファイルを置く所</text>
<polyline points="410.0,257.0 270,257.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M286.0,249.0 L270,257.0 L286.0,265.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="316" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="344" font-size="20" text-anchor="middle" fill="#0f172a">C4 モデル</text>
<text x="145" y="368" font-size="15" text-anchor="middle" fill="#334155">«区別» ファイルを置く所</text>
<polyline points="410.0,349.0 270,349.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M286.0,341.0 L270,349.0 L286.0,357.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="20" y="408" width="250" height="66" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="145" y="436" font-size="20" text-anchor="middle" fill="#0f172a">DITA</text>
<text x="145" y="460" font-size="15" text-anchor="middle" fill="#334155">«区別» 一枚の中身の型と骨組み</text>
<polyline points="410.0,424 270,441.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M284.9,431.1 L270,441.0 L286.8,447.0" fill="none" stroke="#334155" stroke-width="2"/>
<rect x="930" y="40" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="62" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text x="1055" y="85" font-size="19" text-anchor="middle" fill="#0f172a">創造の5段階</text>
<polyline points="790.0,214 890,214 890,68 914.0,68.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,68 L914.0,76.0 L914.0,60.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="116" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<rect x="930" y="140" width="250" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1055" y="162" font-size="14" text-anchor="middle" fill="#334155">«interface»</text>
<text x="1055" y="185" font-size="19" text-anchor="middle" fill="#0f172a">段階の受け取られ方</text>
<polyline points="790.0,214 890,214 890,168 914.0,168.0" fill="none" stroke="#334155" stroke-width="2" stroke-dasharray="8 6"/><path d="M930,168 L914.0,176.0 L914.0,160.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1172" y="216" font-size="14" text-anchor="end" fill="#334155">🚧 工事中</text>
<text x="898" y="232" font-size="14" text-anchor="start" fill="#334155">実現</text>
<polyline points="600,516 600.0,454.0" fill="none" stroke="#334155" stroke-width="2"/><path d="M600,438 L608.0,454.0 L592.0,454.0 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="612" y="508" font-size="16" text-anchor="start" fill="#334155">{incomplete, overlapping} 層 2 の働き</text>
<line x1="12" y1="516" x2="1035.0" y2="516" stroke="#334155" stroke-width="2"/>
<line x1="165.0" y1="516" x2="165.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="35.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="165.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">目次</text>
<line x1="455.0" y1="516" x2="455.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="325.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="455.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">やり方</text>
<line x1="745.0" y1="516" x2="745.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="615.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="745.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">ライブラリ</text>
<line x1="1035.0" y1="516" x2="1035.0" y2="550" stroke="#334155" stroke-width="2"/>
<rect x="905.0" y="550" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="1035.0" y="585" font-size="17" text-anchor="middle" fill="#0f172a">アダプタ</text>
<line x1="12" y1="616" x2="745.0" y2="616" stroke="#334155" stroke-width="2"/>
<line x1="12" y1="516" x2="12" y2="616" stroke="#334155" stroke-width="2"/>
<line x1="455.0" y1="616" x2="455.0" y2="650" stroke="#334155" stroke-width="2"/>
<rect x="325.0" y="650" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="455.0" y="685" font-size="17" text-anchor="middle" fill="#0f172a">テストコード</text>
<line x1="745.0" y1="616" x2="745.0" y2="650" stroke="#334155" stroke-width="2"/>
<rect x="615.0" y="650" width="260" height="56" rx="6" fill="#ffffff" stroke="#334155" stroke-width="2"/>
<text x="745.0" y="685" font-size="17" text-anchor="middle" fill="#0f172a">記録</text>
<rect x="20" y="740" width="1160" height="88" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>
<text x="36" y="774" font-size="17" text-anchor="start" fill="#0f172a">{置き場を、repo の実際のフォルダと読まない}</text>
<text x="36" y="806" font-size="17" text-anchor="start" fill="#0f172a">{ページが機械のように実行されると読まない}</text>
<polyline points="790.0,418 1192,418 1192,784.0 1180,784.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>
</svg>
<figcaption>ナレッジタイプを一つのクラスとして見る（ページの印から描いた図）</figcaption>
</figure>
