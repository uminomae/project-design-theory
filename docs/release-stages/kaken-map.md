# 学問の地図の下書き（科研費の審査区分表の小区分）

`docs/RELEASE-STAGES.md` 3.2（D 人類の man の範囲）の段 1 の下書き。このファイルは `python3 -I scripts/release-maps.py` が `kaken-assign.tsv` から作る。手で直さず、TSV を直して作り直す。

- 基準：科研費の審査区分表（文部科学省。令和 10 年度の公募から使う版。https://www.mext.go.jp/content/20261021-mxt_gakujokik-000052128_01.pdf の「審査区分表（中区分種目）」）。小区分は `kaken-kubun-r10.tsv` に機械で抜き、2026-11-27 に「審査区分表（小区分種目）」と巻末索引で照らし直した（296）。
- 当てたもの：`pd/reader/*.html` の全ページ。創造とは（cs）の分野の記録は当てない（調べただけで、このサイトの読み物ではないため。pjdhiro 2026-11-27「創造とは、は調べただけなので外して。」）。
- 当て方は Claude の読み（2026-11-26 に題・説明・見出しから当て、2026-11-27 に別のコンテキストで本文を開いて照合し直した）。本文の章のどれかが、その小区分の「内容の例」の語を主題にしていれば当て、一段・一節・畳み一つ・表の一行・入口のたとえだけなら当てない。判定を変えた行と理由は `kaken-recheck-20261127.md`。

## 数

| 項目 | 数 |
|---|---|
| 小区分 | 触れている 44 / 296（触れていない 252） |
| 中区分 | 触れている 19 / 66 |
| 大区分 | 触れている 8 / 13（触れていない：E・G・H・J・M） |
| 読み物のページ | 618（区分に当てた 148・当てない 470） |

区分に当てないページ：about・about-en・abilities・abilities-en・analogy-en・angle-rotation-en・anshin-en・anxiety-en・beauty-en・breath-filter-en・business-design-syllabus-en・capacity-after-ai-en・comprehension-debt-term-en・comprehension-debt-en・production-apparatus-en・ai-society・ai-society-en・good-self-destruction-en・self-realization-en・psychological-well-being-en・kousou-en・kousou-guide・kousou-guide-en・mind-state-words-en・self-stage-circle-en・design-en・metadesign-en・metadesign-names-en・letting-design・letting-design-en・cognitive-abilities・cognitive-abilities-en・executive-functions-en・intelligence-structure-en・unmeasured-abilities-en・susumekata・susumekata-en・theory-frame・theory-frame-en・unsupported-ability-models-en・competency-frameworks・competency-frameworks-en・wef-2027-skills・wef-2027-skills-en・talent-management・talent-management-en・complex-plane・complex-plane-en・creative-thinking-en・creation-framework・creation-framework-en・creation-framework-use・creation-framework-use-en・hypothesis-thinking-en・decision-making-en・decision-circle・decision-circle-en・decision-guide・decision-guide-en・decision-stopping-en・defense-mechanisms-en・developmental-stages-en・emerging-abilities-en・empathy-en・empathy-names・empathy-names-en・empathy-holding・empathy-holding-en・empathy-holding-howto・empathy-holding-howto-en・empathy-guide・empathy-guide-en・euler-formula-en・euler-unfolded-en・orthogonal-axis-tools-en・forgiveness-salvation-en・fundamental-theorem-of-algebra-en・fundamental-theorem-of-algebra-analogy-en・gravity-love-en・gravity-well-en・influences-en・influences-management・influences-psychology・influences-psychology-en・interpersonal-abilities-en・trust-interpersonal-en・psychological-safety-interpersonal-en・empathy-interpersonal-en・intrinsic-motivation-en・intrinsic-motivation-misreadings-en・julia-potential-en・kaken-map・kaken-map-en・life-drivers-en・business-words・business-words-en・ldd-viewpoints・ldd-viewpoints-en・ldd-creation・ldd-creation-en・ldd-physics・ldd-physics-en・ldd-unconscious・ldd-unconscious-en・ldd-concept・ldd-concept-en・ldd-love-en・ldd-love・ldd-compare・ldd-compare-en・ldd-drivers・ldd-drivers-en・ldd-development・ldd-development-en・development・development-en・ldd-input・ldd-input-en・ldd-practice・ldd-practice-en・love-driven-dev-refs・love-driven-dev-refs-en・love-history-en・love-trajectory・love-trajectory-en・site-history・site-history-en・site-history-2・site-history-2-en・ai-42days-1・ai-42days-1-en・ai-42days-2・ai-42days-2-en・ai-42days-3・ai-42days-3-en・ai-use-2months・ai-use-2months-en・ai-ojt・ai-ojt-en・ai-10x-2027・ai-10x-2027-en・ai-cherny-12・ai-cherny-12-en・ai-comprehension-debt・ai-comprehension-debt-en・man-en・management-drivers-en・metacognition-en・middle-voice-en・mintzberg-schools-en・no-road-ahead-en・nonaka-complement-en・nondual-en・peirce-love-abduction-en・personality-en・reading-directions・reading-directions-en・reasoning-en・rotation-multiplication-en・shelf-ai-society・shelf-ai-society-en・design-flow・design-flow-en・shelf-love・shelf-love-en・shelf-mind・shelf-mind-en・shelf-number・shelf-number-en・shelf-org・shelf-org-en・shelf-project-patterns・shelf-project-patterns-en・shelf-self・shelf-self-en・shelf-situation-analysis・shelf-situation-analysis-en・shelf-translations・shelf-translations-en・emotional-processing-en・emotional-processing-mine・emotional-processing-mine-en・self-other-boundary-en・shikan-en・witness-en・witness-and-code-en・material-checklist・material-checklist-en・site-evaluation・site-evaluation-en・soft-skills-en・stages-defense-en・method-design-en・method-frameworks-en・situation-analysis-en・guides-mind-en・method-stages-en・method-conditions-en・project-en・project-management-en・plan-en・society-stages-en・stages-screener-en・subtraction-kinds-en・thinking-en・thinking-definitions・thinking-dispositions-en・three-and-seven-en・to-james-en・via-vulnerability-en・vulnerability-en・vulnerability-questions-en・vibe-to-code-en・zen-circle-hs-en・julia-potential-hs-en・nonaka-complement-hs-en・inseparable-abilities-en・einstein-rosen-bridge-en・looking-closer-en・creation-definition-en・creation-definition-five-stages・creation-definition-five-stages-en・consciousness-en・consciousness-hypothesis・consciousness-hypothesis-en・mind-in-thinking・mind-in-thinking-en・creative-mind・survival-trust-signals・survival-trust-signals-en・lack・lack-en・julia-set-en・quantum-field-theory-en・negative-capability-en・holding・holding-en・holding-names・holding-names-en・holding-guide・holding-guide-en・three-axes・three-axes-en・insight・insight-en・agile・agile-en・requirements-definition・requirements-definition-en・test-driven-development・test-driven-development-en・requirements-help・requirements-help-en・service-design-12・service-design-12-en・service-design-12-1・service-design-12-2・listening-mind・listening-mind-en・service12-lib・service12-lib-en・what-is-service-design-12・what-is-service-design-12-en・shadow・shadow-en・attention・attention-en・judgment・judgment-en・judgment-ai-era・judgment-ai-era-en・unconscious・unconscious-en・leadership・leadership-en・effectuation・effectuation-en・heart-sutra・heart-sutra-en・ninja-mind・ninja-mind-en・emotion-en・emotion-history-en・falling・falling-en・protected-holes・protected-holes-en・interpersonal-skills・interpersonal-skills-en・what-is-interpersonal-skills-en・meeting・meeting-en・nemawashi・nemawashi-en・negotiation・negotiation-en・conflict・conflict-en・knowledge-map・knowledge-map-en・debt・debt-en・knowledge-trust-en・enneagram・enneagram-en・cognitive-surrender・cognitive-surrender-en・fear-stages-personality・fear-stages-personality-en・fear-stages-use・fear-stages-use-en・psyche-asis・psyche-asis-en・psyche-asis-guide・psyche-asis-guide-en・psyche-asis-summary・psyche-asis-summary-en・psyche-effectuation・psyche-effectuation-en・time・time-en・information-processing・information-processing-en・signal・signal-en・emotional-contagion・emotional-contagion-en・value・value-en・acceptance・acceptance-en・state-loop-guide・state-loop-guide-en・tdd-guide・tdd-guide-en・state-loop・state-loop-en・psyche-dynamics・psyche-dynamics-en・psyche-asis-loop・psyche-asis-loop-en・self-acceptance・self-acceptance-en・just-feeling・just-feeling-en・acceptance-names・acceptance-names-en・surrounding-power・surrounding-power-en・interpretation・interpretation-en・compassion・compassion-en・human-information-processing・human-information-processing-en・symbolic-processing・symbolic-processing-en・information-processing-patterns・information-processing-patterns-en・trust・trust-en・ai-collab・ai-collab-en・ai-kabeuchi・ai-kabeuchi-en・ai-kabeuchi-self・ai-kabeuchi-self-en・shelf-ai-collab・shelf-ai-collab-en・site-architecture・site-architecture-en・site-knowledge-type・site-knowledge-type-en・site-dita・site-dita-en・site-uml・site-uml-en・uml-overview・uml-overview-en・site-c4・site-c4-en・site-grimoire・site-grimoire-en・site-game-world・site-game-world-en・site-multiview・site-multiview-en・c4-model・c4-model-en・uml・uml-en・dita・dita-en・site-design-patterns・site-design-patterns-en・design-patterns・design-patterns-en・knowledge-type・knowledge-type-en・glossary・glossary-en・convergent-pointing・what-is-project-design-en・project-word-misreadings-en・loss-first-en・knowledge-boundaries-en・boundary-objects-en・shape-of-debt・shape-of-debt-en・project-pattern-state-howto・project-pattern-state-howto-en・project-pattern-adapter・project-pattern-adapter-en・project-pattern-facade・project-pattern-facade-en・project-tdd・project-tdd-en・leadership-guide・leadership-guide-en・leadership-names・leadership-names-en・falling-names・falling-names-en・naive-tdd・naive-tdd-en・state-loop-cases・state-loop-cases-en・state-figure・state-figure-stable・creation-figure・creation-figure-gallery・customer-journey・journey-emotion-state・becoming・becoming-five-stages・state-figure-gallery・project-pattern-state・creation-framework-patterns・creation-framework-patterns-en・asis-tobe-loops-en・design-words・design-words-en・design-rules・design-rules-en・what-to-use-when・what-to-use-when-en・project-guides・project-guides-en・guide-essence・guide-essence-en・guide-da・guide-da-en・guide-icb4・guide-icb4-en・guide-praxis・guide-praxis-en・guide-pm2・guide-pm2-en・guide-ds120・guide-ds120-en・guide-charter・guide-charter-en・debt-shapes-en・boundary-objects-ai-en・stage-descriptions-en・structural-similarity-en・blind-men-elephant-en・saintification-en・love-adapter・love-adapter-en。並び・目次・道案内・転送のページ（中身は呼ぶ先のページの側）と、このサイトを測った結果のページと、pjdhiro の一年の記録（love-trajectory）。

区分の中に場所が無いもの：Love駆動開発そのもの（経営学・臨床心理学・仏教学に触れるが、どれかの区分の研究ではない）。

## 地図

● は触れている小区分で、括弧の中は当てたページ（ファイル名）。○ は当てていない小区分。

### 大区分 A（25 / 68）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 1 思想、芸術およびその関連分野 | 7 / 9 | ● 01010 哲学および倫理学（good-self-destruction・self-realization・carus-onslaught-on-necessity-ja・creative-thinking・hypothesis-thinking・empathy・gravity-love・hamilton-philosophy-of-the-unconditioned-ja・life-drivers・love-driven-dev・love-driven-dev-en・love-history・mansel-limits-of-religious-thought-ja・mill-examination-of-hamilton-ja・nondual・peirce-evolutionary-love-ja・peirce-glassy-essence-ja・peirce-law-of-mind-ja・peirce-love-abduction・reasoning・thinking・to-james・william-james-self-ja・inseparable-abilities・creation-definition・consciousness・knowledge-trust・structural-similarity・blind-men-elephant・saintification）<br>● 01020 中国哲学、印度哲学および仏教学（anshin・euler-unfolded・forgiveness-salvation・life-drivers・love-driven-dev・love-driven-dev-en・love-history・nondual・shikan・witness・zen-circle-hs・blind-men-elephant）<br>● 01030 宗教学（draper-intellectual-development-ja・forgiveness-salvation・james-substance-and-shadow-ja・life-drivers・love-history・mansel-limits-of-religious-thought-ja・mill-examination-of-hamilton-ja・peirce-evolutionary-love-ja）<br>● 01040 思想史（anshin・buckle-history-of-civilization-ja・carus-onslaught-on-necessity-ja・hamilton-philosophy-of-the-unconditioned-ja・james-substance-and-shadow-ja・life-drivers・love-history・mandeville-grumbling-hive-ja・mansel-limits-of-religious-thought-ja・mill-examination-of-hamilton-ja・newcomb-political-economy-ja・peirce-evolutionary-love-ja・peirce-glassy-essence-ja・peirce-law-of-mind-ja・thinking・william-james-self-ja）<br>● 01050 美学および芸術論（beauty・julia-potential・julia-potential-hs）<br>○ 01060 美術史<br>○ 01070 芸術実践論<br>● 01080 科学社会学、科学哲学および科学技術史（capacity-after-ai・production-apparatus・carus-onslaught-on-necessity-ja・clausius-art-der-bewegung-ja・clausius-bewegende-kraft-der-warme-ja・hypothesis-thinking・darwin-historical-sketch-ja・darwin-wallace-1858-ja・draper-intellectual-development-ja・helmholtz-erhaltung-der-kraft-ja・herapath-mathematical-physics-ja・herschel-quetelet-probabilities-ja・kolliker-darwinsche-schopfungstheorie-ja・kronig-theorie-der-gase-ja・maxwell-dynamical-theory-of-gases-ja・naegeli-abstammungslehre-ja・peirce-evolutionary-love-ja・peirce-glassy-essence-ja・peirce-love-abduction・quetelet-lettres-probabilites-ja・rankine-mechanical-action-of-heat-ja・thomson-heat-ja・via-vulnerability・weismann-significance-of-sexual-reproduction-ja）<br>● 80010 デザイン学（design・metadesign・metadesign-names・vibe-to-code・what-is-project-design・boundary-objects・asis-tobe-loops・boundary-objects-ai） |
| 2 文学、言語学およびその関連分野 | 4 / 8 | ● 02010 日本文学（no-road-ahead）<br>● 02020 英語圏文学およびヨーロッパ文学（mandeville-grumbling-hive-ja）<br>● 02030 文学一般（negative-capability）<br>● 02040 言語学（middle-voice）<br>○ 02050 日本語学および英語学<br>○ 70010 日本語教育<br>○ 70020 外国語教育<br>○ 80020 人文社会情報学および図書館情報学 |
| 3 歴史学、考古学、博物館学およびその関連分野 | 2 / 7 | ● 03010 史学一般（buckle-history-of-civilization-ja）<br>○ 03020 日本史<br>○ 03030 アジア史およびアフリカ史<br>● 03040 ヨーロッパ史およびアメリカ史（draper-intellectual-development-ja）<br>○ 03050 考古学<br>○ 03060 文化財科学<br>○ 03070 博物館学 |
| 4 地理学、文化人類学、民俗学およびその関連分野 | 0 / 6 | ○ 04010 地理学<br>○ 04020 人文地理学<br>○ 04030 文化人類学および民俗学<br>○ 70030 地域研究<br>○ 70040 観光学<br>○ 70050 ジェンダー |
| 5 法学およびその関連分野 | 0 / 4 | ○ 05010 基礎法学および刑事法学<br>○ 05020 公法学および国際公法学<br>○ 05030 民事法学および国際私法学<br>○ 05040 社会法学および新領域法学 |
| 6 政治学およびその関連分野 | 0 / 4 | ○ 70030 地域研究<br>○ 70050 ジェンダー<br>○ 06010 政治学<br>○ 06020 国際関係論 |
| 7 経済学、経営学およびその関連分野 | 3 / 10 | ○ 70040 観光学<br>● 07010 理論経済学および経済学史（good-self-destruction・decision-making・decision-stopping・mandeville-grumbling-hive-ja・newcomb-political-economy-ja）<br>○ 07020 経済政策<br>● 07030 公共経済および労働経済（emerging-abilities）<br>○ 07040 金融およびファイナンス<br>○ 07050 経済史<br>● 07060 経営学（business-design-syllabus・production-apparatus・good-self-destruction・kousou・decision-making・decision-stopping・gravity-love・interpersonal-abilities・julia-potential・love-driven-dev・love-driven-dev-en・management-drivers・mintzberg-schools・nonaka-complement・psychological-safety・psychological-safety-en・method-design・method-frameworks・situation-analysis・guides-mind・method-stages・method-conditions・project・project-management・plan・three-and-seven・julia-potential-hs・nonaka-complement-hs・what-is-project-design・project-word-misreadings・knowledge-boundaries・boundary-objects・debt-shapes・boundary-objects-ai）<br>○ 07070 商学<br>○ 07080 会計学<br>○ 07090 経済統計および経営情報 |
| 8 社会学およびその関連分野 | 1 / 5 | ○ 70040 観光学<br>○ 70050 ジェンダー<br>● 08010 社会学（society-stages）<br>○ 08020 社会福祉学<br>○ 08030 家政学および生活科学 |
| 9 教育学およびその関連分野 | 3 / 10 | ○ 70010 日本語教育<br>○ 70020 外国語教育<br>● 09010 教育学（creative-thinking・emerging-abilities・love-driven-dev・love-driven-dev-en）<br>○ 09020 教育社会学<br>○ 09030 子ども学および保育学<br>● 09040 教科教育学および初等中等教育学（angle-rotation）<br>● 09050 高等教育学（business-design-syllabus）<br>○ 09060 特別支援教育<br>○ 09070 教育工学<br>○ 09080 科学教育 |
| 10 心理学およびその関連分野 | 5 / 5 | ● 10010 社会心理学（anshin・good-self-destruction・psychological-well-being・empathy・interpersonal-abilities・trust-interpersonal・psychological-safety-interpersonal・empathy-interpersonal・intrinsic-motivation・intrinsic-motivation-misreadings・love-driven-dev・love-driven-dev-en・metacognition・psychological-safety・psychological-safety-en・emotional-processing・self-other-boundary・guides-mind・william-james-self-ja・emotion・emotion-history・what-is-interpersonal-skills・knowledge-trust・saintification）<br>● 10020 教育心理学（comprehension-debt・kousou・mind-state-words・self-stage-circle・intelligence-structure・unmeasured-abilities・unsupported-ability-models・creative-thinking・developmental-stages・influences・interpersonal-abilities・trust-interpersonal・psychological-safety-interpersonal・empathy-interpersonal・intrinsic-motivation・intrinsic-motivation-misreadings・metacognition・personality・psychological-safety・psychological-safety-en・soft-skills・stages-defense・method-stages・society-stages・stages-screener・thinking-dispositions・creation-definition・what-is-interpersonal-skills・debt-shapes・stage-descriptions）<br>● 10030 臨床心理学（anxiety・self-realization・psychological-well-being・defense-mechanisms・empathy・influences・love-driven-dev・love-driven-dev-en・personality・psychological-safety・psychological-safety-en・emotional-processing・self-other-boundary・stages-defense・via-vulnerability・vulnerability-questions・knowledge-trust）<br>● 10040 実験心理学（analogy・breath-filter・executive-functions・intelligence-structure・unmeasured-abilities・unsupported-ability-models・decision-making・decision-stopping・no-road-ahead・thinking・thinking-dispositions・inseparable-abilities・emotion・emotion-history・loss-first）<br>● 80030 認知科学（analogy・breath-filter・empathy・love-driven-dev・love-driven-dev-en・thinking・inseparable-abilities・structural-similarity） |

### 大区分 B（6 / 22）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 11 代数学、幾何学およびその関連分野 | 2 / 2 | ● 11010 代数学（fundamental-theorem-of-algebra・fundamental-theorem-of-algebra-analogy・rotation-multiplication・subtraction-kinds・three-and-seven）<br>● 11020 幾何学（angle-rotation・euler-unfolded・zen-circle-hs） |
| 12 解析学、応用数学およびその関連分野 | 3 / 3 | ● 12010 基礎解析学（angle-rotation・euler-formula・euler-unfolded・orthogonal-axis-tools・fundamental-theorem-of-algebra・herschel-quetelet-probabilities-ja・man・subtraction-kinds・zen-circle-hs）<br>● 12020 数理解析学（julia-potential・julia-potential-hs・julia-set）<br>● 12030 数学基礎、応用数学および統計数学（herschel-quetelet-probabilities-ja・peirce-law-of-mind-ja・quetelet-lettres-probabilites-ja） |
| 13 物性物理学およびその関連分野 | 1 / 5 | ● 13010 数理物理、物性基礎論および量子系（clausius-art-der-bewegung-ja・orthogonal-axis-tools・helmholtz-erhaltung-der-kraft-ja・herapath-mathematical-physics-ja・kronig-theorie-der-gase-ja・maxwell-dynamical-theory-of-gases-ja・looking-closer）<br>○ 13020 電子物性・光物理および原子分子物理<br>○ 13030 磁性、超伝導および強相関系<br>○ 13040 生物物理、化学物理およびソフトマターの物理<br>○ 80040 量子ビーム科学および加速器科学 |
| 14 プラズマ学およびその関連分野 | 0 / 4 | ○ 14010 プラズマ科学<br>○ 14020 核融合学<br>○ 14030 プラズマ応用科学<br>○ 80040 量子ビーム科学および加速器科学 |
| 15 地球惑星科学およびその関連分野 | 0 / 5 | ○ 15010 宇宙惑星科学<br>○ 15020 大気水圏科学<br>○ 15030 地球人間圏科学<br>○ 15040 固体地球科学<br>○ 15050 地球生命科学 |
| 91 量子情報およびその関連分野 | 0 / 3 | ○ 91010 量子情報ハードウェア<br>○ 91020 量子情報システム<br>○ 91030 量子情報基礎理論・応用 |

### 大区分 C（1 / 7）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 16 素粒子、原子核、宇宙物理学およびその関連分野 | 1 / 3 | ● 16010 素粒子、原子核、宇宙線および宇宙物理に関連する理論（gravity-love・gravity-well・einstein-rosen-bridge・looking-closer・quantum-field-theory）<br>○ 16020 素粒子、原子核、宇宙線および宇宙物理に関連する実験<br>○ 80040 量子ビーム科学および加速器科学 |
| 17 天文学およびその関連分野 | 0 / 1 | ○ 17010 天文学 |
| 91 量子情報およびその関連分野 | 0 / 3 | ○ 91010 量子情報ハードウェア<br>○ 91020 量子情報システム<br>○ 91030 量子情報基礎理論・応用 |

### 大区分 D（2 / 26）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 18 材料力学、生産工学、設計工学およびその関連分野 | 0 / 4 | ○ 18010 材料力学および機械材料<br>○ 18020 加工学および生産工学<br>○ 18030 設計工学<br>○ 18040 機械要素およびトライボロジー |
| 19 流体工学、熱工学およびその関連分野 | 1 / 2 | ○ 19010 流体工学<br>● 19020 熱工学（clausius-bewegende-kraft-der-warme-ja・rankine-mechanical-action-of-heat-ja・thomson-heat-ja） |
| 20 機械力学、ロボティクスおよびその関連分野 | 0 / 2 | ○ 20010 機械力学およびメカトロニクス<br>○ 20020 ロボティクスおよび知能機械システム |
| 21 土木工学およびその関連分野 | 0 / 6 | ○ 21010 土木材料、施工および建設マネジメント<br>○ 21020 構造工学および地震工学<br>○ 21030 地盤工学<br>○ 21040 水工学<br>○ 21050 土木計画学および交通工学<br>○ 21060 土木環境システム |
| 22 建築学およびその関連分野 | 1 / 5 | ● 80010 デザイン学（design・metadesign・metadesign-names・vibe-to-code・what-is-project-design・boundary-objects・asis-tobe-loops・boundary-objects-ai）<br>○ 22010 建築構造および材料<br>○ 22020 建築環境および建築設備<br>○ 22030 建築計画および都市計画<br>○ 22040 建築史および意匠 |
| 23 航空宇宙工学、船舶海洋工学およびその関連分野 | 0 / 2 | ○ 23010 航空宇宙工学<br>○ 23020 船舶海洋工学 |
| 24 社会システム工学、安全工学、防災工学およびその関連分野 | 0 / 3 | ○ 24010 社会システム工学<br>○ 24020 安全工学<br>○ 24030 防災工学 |
| 25 原子力工学、地球資源工学、エネルギー学およびその関連分野 | 0 / 2 | ○ 25010 原子力工学<br>○ 25020 地球資源工学およびエネルギー学 |

### 大区分 E（0 / 15）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 26 電気電子工学およびその関連分野 | 0 / 6 | ○ 26010 電力工学<br>○ 26020 通信工学<br>○ 26030 計測工学<br>○ 26040 制御およびシステム工学<br>○ 26050 電気電子材料工学<br>○ 26060 電子デバイスおよび電子機器 |
| 27 材料工学およびその関連分野 | 0 / 6 | ○ 27010 金属材料物性<br>○ 27020 無機材料および物性<br>○ 27030 複合材料および界面<br>○ 27040 構造材料および機能材料<br>○ 27050 材料加工および組織制御<br>○ 27060 金属生産および資源生産 |
| 91 量子情報およびその関連分野 | 0 / 3 | ○ 91010 量子情報ハードウェア<br>○ 91020 量子情報システム<br>○ 91030 量子情報基礎理論・応用 |

### 大区分 F（1 / 20）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 28 化学工学およびその関連分野 | 0 / 4 | ○ 28010 移動現象および単位操作<br>○ 28020 反応工学およびプロセスシステム工学<br>○ 28030 触媒プロセスおよび資源化学プロセス<br>○ 28040 バイオ機能応用およびバイオプロセス工学 |
| 29 ナノマイクロ科学およびその関連分野 | 0 / 5 | ○ 29010 ナノ構造化学<br>○ 29020 ナノ構造物理<br>○ 29030 ナノ材料科学<br>○ 29040 ナノマイクロバイオサイエンス<br>○ 29050 ナノマイクロシステム |
| 30 応用物理物性およびその関連分野 | 1 / 3 | ○ 30010 応用物性<br>○ 30020 薄膜および表面界面物性<br>● 30030 応用物理一般（thomson-heat-ja） |
| 31 応用物理工学およびその関連分野 | 0 / 2 | ○ 31010 結晶工学<br>○ 31020 光工学および光量子科学 |
| 90 人間医工学およびその関連分野 | 0 / 3 | ○ 90010 生体機械工学<br>○ 90020 生体材料工学<br>○ 90030 生体電気・情報工学 |
| 91 量子情報およびその関連分野 | 0 / 3 | ○ 91010 量子情報ハードウェア<br>○ 91020 量子情報システム<br>○ 91030 量子情報基礎理論・応用 |

### 大区分 G（0 / 16）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 32 物理化学、機能物性化学、分析化学およびその関連分野 | 0 / 3 | ○ 32010 基礎物理化学<br>○ 32020 機能物性化学<br>○ 32030 分析化学 |
| 33 有機化学、高分子化学およびその関連分野 | 0 / 3 | ○ 33010 構造有機化学および物理有機化学<br>○ 33020 有機合成化学<br>○ 33030 高分子化学 |
| 34 基礎無機化学およびその関連分野 | 0 / 2 | ○ 34010 無機・錯体化学<br>○ 70060 無機物質および無機材料化学 |
| 35 生体分子化学およびその関連分野 | 0 / 3 | ○ 35010 生体関連化学<br>○ 35020 生物分子化学<br>○ 35030 ケミカルバイオロジー |
| 36 材料化学およびその関連分野 | 0 / 3 | ○ 70060 無機物質および無機材料化学<br>○ 36010 有機機能材料<br>○ 36020 高分子材料 |
| 37 エネルギー関連化学、環境化学およびその関連分野 | 0 / 2 | ○ 37010 エネルギー関連化学<br>○ 37020 グリーンサステイナブルケミストリーおよび環境化学 |

### 大区分 H（0 / 25）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 38 農芸化学およびその関連分野 | 0 / 6 | ○ 38010 植物栄養学および土壌学<br>○ 38020 応用微生物学<br>○ 38030 応用生物化学<br>○ 38040 生物有機化学<br>○ 38050 食品科学<br>○ 38060 応用分子細胞生物学 |
| 39 生産環境農学およびその関連分野 | 0 / 5 | ○ 39010 遺伝育種科学<br>○ 39020 作物生産科学<br>○ 39030 園芸科学<br>○ 39040 植物保護科学<br>○ 39050 昆虫科学 |
| 40 森林圏科学、水圏応用科学、ランドスケープ科学およびその関連分野 | 0 / 5 | ○ 40010 森林科学<br>○ 40020 木質科学<br>○ 40030 水圏生産科学<br>○ 40040 水圏生命科学<br>○ 40050 統合的ランドスケープ科学 |
| 41 社会経済農学、農業工学およびその関連分野 | 0 / 5 | ○ 41010 食料農業経済<br>○ 41020 農業社会構造<br>○ 41030 地域環境工学および農村計画学<br>○ 41040 農業環境工学および農業情報工学<br>○ 41050 環境農学 |
| 42 獣医学、畜産学およびその関連分野 | 0 / 4 | ○ 42010 動物生産科学<br>○ 42020 獣医学<br>○ 42030 基礎獣医学および動物生命科学<br>○ 42040 実験動物学 |

### 大区分 I（2 / 19）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 43 分子レベルから細胞レベルの生物学およびその関連分野 | 0 / 6 | ○ 43010 分子生物学<br>○ 43020 構造生物化学<br>○ 43030 機能生物化学<br>○ 43040 生物物理学<br>○ 43050 ゲノム生物学<br>○ 43060 システム生命情報科学 |
| 44 細胞レベルから個体レベルの生物学およびその関連分野 | 0 / 5 | ○ 44010 細胞生物学<br>○ 44020 発生生物学<br>○ 44030 植物分子および生理科学<br>○ 44040 形態および構造<br>○ 44050 動物生理化学、生理学および行動学 |
| 45 個体レベルから集団レベルの生物学と人類学およびその関連分野 | 2 / 6 | ● 45010 遺伝学（weismann-significance-of-sexual-reproduction-ja）<br>● 45020 進化生物学（darwin-historical-sketch-ja・darwin-wallace-1858-ja・kolliker-darwinsche-schopfungstheorie-ja・naegeli-abstammungslehre-ja・weismann-significance-of-sexual-reproduction-ja）<br>○ 45030 多様性生物学および分類学<br>○ 45040 生態学および環境学<br>○ 45050 自然人類学<br>○ 45060 応用人類学 |
| 46 神経系の科学およびその関連分野 | 0 / 2 | ○ 46010 分子・細胞レベルの神経科学<br>○ 46020 システム・個体レベルの神経科学 |

### 大区分 J（0 / 17）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 47 薬学およびその関連分野 | 0 / 6 | ○ 47010 薬系化学および創薬科学<br>○ 47020 薬系分析および物理化学<br>○ 47030 薬系衛生および生物化学<br>○ 47040 薬理学<br>○ 47050 環境および天然医薬資源学<br>○ 47060 医療薬学 |
| 48 生体の構造と機能およびその関連分野 | 0 / 4 | ○ 48010 解剖学<br>○ 48020 生理学<br>○ 48030 薬理学<br>○ 48040 基礎医化学および基礎遺伝学 |
| 49 病理病態学、感染・免疫学およびその関連分野 | 0 / 7 | ○ 49010 病態医化学および疾患遺伝学<br>○ 49020 人体病理学<br>○ 49030 実験病理学<br>○ 49040 寄生虫学<br>○ 49050 細菌学<br>○ 49060 ウイルス学<br>○ 49070 免疫学 |

### 大区分 K（2 / 54）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 50 腫瘍学およびその関連分野 | 0 / 2 | ○ 50010 腫瘍生物学<br>○ 50020 腫瘍診断および治療学 |
| 51 脳の活動と病態およびその関連分野 | 1 / 2 | ● 51010 脳科学一般（via-vulnerability）<br>○ 51020 病態脳科学 |
| 52 内科学一般およびその関連分野 | 1 / 5 | ○ 52010 内科学一般<br>○ 52020 神経内科学<br>● 52030 精神神経科学（anxiety）<br>○ 52040 放射線科学<br>○ 52050 胎児医学および小児成育学 |
| 53 器官システム内科学およびその関連分野 | 0 / 5 | ○ 53010 消化器内科学<br>○ 53020 循環器内科学<br>○ 53030 呼吸器内科学<br>○ 53040 腎臓内科学<br>○ 53050 皮膚科学 |
| 54 生体情報内科学およびその関連分野 | 0 / 4 | ○ 54010 血液および腫瘍内科学<br>○ 54020 膠原病およびアレルギー内科学<br>○ 54030 感染症内科学<br>○ 54040 代謝および内分泌学 |
| 55 恒常性維持器官の外科学およびその関連分野 | 0 / 6 | ○ 55010 外科学一般および小児外科学<br>○ 55020 消化器外科学<br>○ 55030 心臓血管外科学<br>○ 55040 呼吸器外科学<br>○ 55050 麻酔科学<br>○ 55060 救急医学 |
| 56 生体機能および感覚に関する外科学およびその関連分野 | 0 / 7 | ○ 56010 脳神経外科学<br>○ 56020 整形外科学<br>○ 56030 泌尿器科学<br>○ 56040 産婦人科学<br>○ 56050 耳鼻咽喉科学<br>○ 56060 眼科学<br>○ 56070 形成外科学 |
| 57 口腔科学およびその関連分野 | 0 / 8 | ○ 57010 常態系口腔科学<br>○ 57020 病態系口腔科学<br>○ 57030 保存治療系歯学<br>○ 57040 口腔再生医学および歯科医用工学<br>○ 57050 補綴系歯学<br>○ 57060 外科系歯学<br>○ 57070 成長および発育系歯学<br>○ 57080 社会系歯学 |
| 58 社会医学、看護学およびその関連分野 | 0 / 8 | ○ 58010 医療管理学、医療系社会学および医療技術評価<br>○ 58020 衛生学および公衆衛生学分野関連：実験系を含む<br>○ 58030 衛生学および公衆衛生学分野関連：実験系を含まない<br>○ 58040 法医学<br>○ 58050 基礎看護学<br>○ 58060 臨床看護学<br>○ 58070 生涯発達看護学<br>○ 58080 高齢者看護学および地域看護学 |
| 59 リハビリテーション科学、スポーツ科学、体育、健康科学およびその関連分野 | 0 / 4 | ○ 59010 リハビリテーション科学および医療福祉<br>○ 59020 スポーツ科学<br>○ 59030 体育および身体教育学<br>○ 59040 健康科学および栄養学 |
| 90 人間医工学およびその関連分野 | 0 / 3 | ○ 90010 生体機械工学<br>○ 90020 生体材料工学<br>○ 90030 生体電気・情報工学 |

### 大区分 L（8 / 26）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 60 情報科学、情報工学およびその関連分野 | 3 / 10 | ● 60010 情報学基礎論（witness-and-code）<br>○ 60020 数理情報学<br>○ 60030 統計科学<br>○ 60040 計算機システム<br>● 60050 ソフトウェア（comprehension-debt-term・comprehension-debt・love-driven-dev・love-driven-dev-en・witness-and-code・method-design・method-frameworks・guides-mind・method-stages・method-conditions・debt-shapes）<br>○ 60060 情報ネットワーク<br>● 60070 情報セキュリティ（via-vulnerability・vulnerability・vulnerability-questions）<br>○ 60080 データベースおよびビッグデータ<br>○ 60090 高性能計算<br>○ 60100 計算科学 |
| 61 人間情報学およびその関連分野 | 5 / 8 | ● 80010 デザイン学（design・metadesign・metadesign-names・vibe-to-code・what-is-project-design・boundary-objects・asis-tobe-loops・boundary-objects-ai）<br>● 80030 認知科学（analogy・breath-filter・empathy・love-driven-dev・love-driven-dev-en・thinking・inseparable-abilities・structural-similarity）<br>○ 61010 知覚情報処理<br>● 61020 ヒューマンインタフェースおよびインタラクション（vibe-to-code）<br>● 61030 知能情報学（witness-and-code）<br>○ 61040 ソフトコンピューティング<br>● 61050 知能ロボティクス（witness-and-code）<br>○ 61060 感性情報学 |
| 62 応用情報学およびその関連分野 | 0 / 5 | ○ 80020 人文社会情報学および図書館情報学<br>○ 62010 生命、健康および医療情報学<br>○ 62020 ウェブ情報学およびサービス情報学<br>○ 62030 学習支援システム<br>○ 62040 エンタテインメントおよびゲーム情報学 |
| 91 量子情報およびその関連分野 | 0 / 3 | ○ 91010 量子情報ハードウェア<br>○ 91020 量子情報システム<br>○ 91030 量子情報基礎理論・応用 |

### 大区分 M（0 / 10）

| 中区分 | 触れている | 小区分 |
|---|---|---|
| 63 環境解析評価およびその関連分野 | 0 / 4 | ○ 63010 環境動態解析<br>○ 63020 放射線影響<br>○ 63030 化学物質影響<br>○ 63040 環境影響評価 |
| 64 環境保全対策およびその関連分野 | 0 / 6 | ○ 64010 環境負荷およびリスク評価管理<br>○ 64020 環境負荷低減技術および保全修復技術<br>○ 64030 環境材料およびリサイクル技術<br>○ 64040 自然共生システム<br>○ 64050 循環型社会システム<br>○ 64060 環境政策および環境配慮型社会 |

複数の中区分に現れる小区分は、それぞれの中区分の行に出す。複数の大区分に属する中区分（90・91）は、それぞれの大区分に出す。大区分の数は、出た行ごとに重ねて数えた数。上の「数」の小区分は、重ねずに数えた。

