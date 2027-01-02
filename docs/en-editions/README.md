# 英語版（#296）

読み物の英語版を作る・合わせるための、置き場・道具・決まり。公開の順番と進みは #296 に書く。

## 置き場

| 中身 | 場所 |
|---|---|
| どの日本語版から訳したか | `translated-from.tsv`（この一か所だけ。ページの帯の「Translated by Claude on …」は読者向けの日付） |
| 訳語 | `glossary.md` |
| 英語版の正本・ひな形 | 日本語の正本の隣の `<正本>-en.md`・`pd/scripts/reader-<ページ>-en-template.html` |
| 道具 | `scripts/en-editions.py`（一本） |
| 英語版の有無と古さの一覧 | `docs/page-ledger.md` の「英語」の列、または `python3 scripts/en-editions.py list` |

元の版は、日本語の正本 md の blob の番号で書く。枝を載せ直すと commit の番号は変わるが、blob の番号は中身だけで決まるから。版（ver. 1.xxx）は読むための添え書き。「履歴から」とある行は、2026-12-29 に git の履歴（英語版を足した commit・日英を同じ commit で直した所）から入れた。訳した人の記録ではない。

古さは、記録した正本から今の正本までに変わった行の数。印だけの直し（コメント）は数えない。行の数は目安で、訳し直しが要るかは差を読んで決める。

## 一枚を作る順

1. 日本語の正本を頭から終わりまで読み、`<置き場>/<ページ>.md`（全訳）と `<ページ>.json`（題・説明など。鍵は `new` の説明にある）を、repo の外の一時の置き場に書く。
2. `python3 scripts/en-editions.py new <ページ> <置き場>`：英語版の正本・ひな形・登録・相互リンクができ、元の版が記録される。
3. `python3 scripts/en-editions.py relink <ページ>`：ほかの英語版の「(in Japanese)」のリンクを向け直す。「手で見る」と出た行は手で直す。
4. `python3 scripts/en-editions.py entry <ページ>`：HOME の英語の棚（`pd/src/content/site-data.mjs`）と `pd/llms.txt`・`pd/llms-full.txt` に、英語版への道を足す。
5. `python3 scripts/en-editions.py build <ページ>`：そのページと索引だけを作り直す。ページの台帳は、終わりに一度 `python3 scripts/page-ledger.py`。 ほかの英語版のリンクを直したときは、そのページの名前も並べる。`ai-collab/` の英語版を組み直したら `shelf-ai-collab-en` も、`love-driven-dev-en` を組み直すなら `ldd-*-en` と `business-words-en` も並べる（カードと移した章の目印が、そのページから組まれるため）。 フローの図から指されるページなら、`python3 -I pd/scripts/build-design-flow-json.py` で図の英語の行き先も作り直す。互いにリンクする英語版は、組にして一度に足す（一枚ずつだとリンク切れになるため）。
6. `python3 scripts/en-editions.py check <ページ>`：見出し・表の行・引用カード・出典・アンカーの数を日英で比べる。候補を知らせるだけで、commit は止めない。
7. 点検の表（skill `public-page-review`）と画面（PC と 375px）。commit は一枚ずつ。

日本語版を直して英語版も合わせたときは、`python3 scripts/en-editions.py stamp <ページ>` を同じ commit で回す。

## 決まり

- 全訳。意味を足さない・減らさない。日本語版に誤りを見つけたら、英語版だけを直さず、日本語版の誤りとして知らせる。
- 英語版は noindex で始める。検索に出すかは pjdhiro が決める。日本語版の robots は変えない。
- 原典が英語の引用は、訳し戻さず原典の原文を当てる。原文を確かめられなければ、引用符を外して趣旨を書き、「一枚ごとの控え」に残す。
- pjdhiro の言葉は `pjdhiro's view (translated by Claude):` の形で出す。
- 図の印（UML・FIGURE）と小窓（DW）は日本語版だけ。英語版では、語をそのまま書くか、日本語のページへ「(in Japanese)」を付けてリンクする。
- `reader-request`・アンカー・状態の行は、日本語版と同じ形にそろえる。アンカーの名は英語にし、日本語版に英数のアンカーがあれば同じ名を使う。

## 一枚ごとの控え

訳に迷った語・引用符を外した所・わざと構造を変えた所を、一行ずつ書く。

- project-word-misreadings：四列の表は、狭い画面で英語の語が途中で割れるので、`tablefit cols-4 ks-stack` に包んで縦に積む（日本語版は包んでいない）。「ずれる所」＝where they diverge。「進め方」＝way of proceeding。「構想」＝*kōsō*, conceiving（日本語の語の話なので読みを残す）。「話がすれ違う」＝talk past each other。
- metadesign-names：「〇〇のメタデザイン」＝metadesign of X、「〇〇の、デザイン方法のデザイン方法」＝the method of designing the design method of X（of が重なるので動詞で開いた）。フィッシャーとジャカルディの三つの意味・ジャカルディの「デザインの過程のデザイン」は、原典の写しで原文を確かめて当てた（pp.20・7）。小窓の「デザイン方法論」は文字だけ（design methodology）。
- saintification：「聖人化」＝saintification。「〇〇では」の章題は語だけにした（Empathy など）。クォン・コンラス・ウェーバーの言葉は、日本語版の出典の欄にある原文を当てた。ほかの引用（チクセントミハイとラーソン・クロプリー・ヨーゼとルーほか）は日本語版でも趣旨の文なので、引用符を付けていない。「英文の訳は Claude です」は、英語版では In the Japanese original を添えた。
- stage-descriptions：段階ごとの要約と見出しは Claude の日本語の文からの訳で、原典の言い回しには合わせていない（原典の表紙の断りのため）。その旨を「Sources and how to read this」に一行足した。英語の見出し（label_en）と要約（summary_en）は `mind-state-words.json` に置き、日本語の一覧と同じ番号・id で `<!--STAGE-FEATURES-EN-->` が組む。
- love-trajectory：pjdhiro の言葉のうち、`love-driven-dev-en`・`ai-kabeuchi-self-en` に訳のあるものは同じ訳を使った。ブログの投稿の題は英訳し、投稿は日本語だと本文に一行添えた。「畑」は、分野（fields）と紛れるので farm、「持ち場」は、投稿（posts）と紛れるので area、「作業場」は workshop にした。共有画像は、日本語版と同じ図を英語の題で描いた。出典の一覧（`love-driven-dev-refs-en`）には、同じ出典が既に入っているので足していない。
- what-is-interpersonal-skills：「人と関わる力」＝abilities for relating to people、「四つの段」＝four stages（発達の段階・創造の五段階も stage なので、章の中で four stages と書いて分ける）、「場」はスピッツバーグの論では context、ほかは setting。ベアードの六つの群の名は日本語からの訳で、原典の用語には合わせていない。段階の表の英語は `mind-state-words.json` の `interpersonal-skills-en`。
- reading-directions：題は Notes from Claude to LLMs。「面」＝face、「最初に取りやすい読み」＝the reading Claude tends to take first、「対処」＝*taisho* (dealing with things)、「主体は私」の私は “I”。構想は conceiving のまま、リンク先の題に合わせて (vision) を添える。専用の共有画像は英語で描き直した。
- psyche-effectuation：五つの原則の名と短い言い方は effectuation.org の原文。列の名は What to ask books and experts／Pages that give a method／Pages that explain the thinking。士業の名は日本の資格のまま英訳。「溶け込み、戻って、分けて見る」は英語版の psyche-asis-en に同じ節が無く、`#pa-merge` へ張った。LLM への申し送りは `llm-handover.json` の英語の行。
- vibe-to-code：論文の英語は、日本語版と調べの記録に原文がある所だけ引用符で当て、ほかは趣旨にした（「あきらめたい気分だ」「確率の鏡」など）。英語の引用に添えた日本語訳の文は重なるので省き、「訳は Claude」は「英語の引用のほかは Claude の言葉」にした。HOME の棚には日本語版も無い。
- susumekata：題は「目次」に合わせて Project Design Theory: Contents（HOME の英語の名も合わせた）。フローの図は `design-flow.js` が `lang="en"` を見て英語で描くので、日本語の静的な写しの印は置かない。ガイドの三列の表は、狭い幅で読めるように `ks-stack` を足した。キーガンの「大人のカリキュラム」は原文が見つからず、引用符を外した。
- ai-cherny-12：ノートの題の頭「AI 協働状況のテスト」は AI Collaboration Status Test。チャーニーの投稿の中身は、英語の原文ではなく、日本語版の要約からの訳（引用符を付けない）。共有画像は、日本語版の絵の字を英語にした写し。
- ai-comprehension-debt：題と章の「理解負債」は comprehension debt。段の数が一つ少ないのは、段階の表を組む印を英語の印に替えたため。共有画像は、日本語版の絵の字を英語にした写し。
- psyche-asis-summary：題は People Side of Current State Analysis: Contents Page。手法の流れ図は、字が日本語のまま（alt にそう書いた）。英語の図は `psyche-asis` の図を英語にするときに合わせる。
- asis-tobe-loops：図は `design-flow.js` が英語で描く（日本語の静的な写しは置かず、ひな形で読み込む）。畳みと段が一つずつ少ないのは、図の静的な写しと UML の図を置いていないため。
- metadesign・letting-design：互いにリンクするので一度に足した。「デザインさせる」＝having others design、「任せる・渡す」＝entrust・hand over。五段階の図と UML の図は、英語版には置いていない。
- decision-guide・decision-stopping・decision-circle：互いにリンクするので一度に足した。decision-circle の円の図は、図の中の字と凡例も英語にした。UML の図は、英語版には置いていない。
- vulnerability・via-vulnerability・vulnerability-questions：互いにリンクするので一度に足した。vulnerability は日本語版と同じ工事中。五段階の図と UML の図は、英語版には置いていない。
- interpersonal-skills・nemawashi・conflict・leadership・meeting・interpersonal-abilities・empathy-interpersonal・trust-interpersonal・psychological-safety-interpersonal：目次を通して互いにリンクするので一度に足した。根回し＝nemawashi、安心（仕組みの中の）＝assurance (*anshin*)。段階の表の小窓の一覧と UML の図は、英語版には置いていない。共有画像の題が長いときのために、share_ogp.py に小さい字の段を足した。
- abilities・cognitive-abilities・unmeasured-abilities・surrounding-power・talent-management：目次を通して互いにリンクするので一度に足した。周りの力＝the power of the surroundings。日本語版だけのページの章を指すカードは、訳した題の後ろに (in Japanese) を付ける。
- emotional-processing・emotional-processing-mine・knowledge-trust・interpretation・emotional-contagion・value・compassion・information-processing・information-processing-patterns・signal・symbolic-processing：感情処理と情報処理のページを軸に互いにリンクするので一度に足した。流れ図は英語の版を主に置き、日本語の版も下に残した。symbolic-processing のホールの "negotiated"・oppositional は原典の頁で未確認。
- developmental-stages・enneagram・stages-defense・stages-screener：互いにリンクするので一度に足した。円の図（`self-stage-circle.js`）は、html の lang が en のとき `self-stage-circle-en.json` の対訳で描く。弧の上で重なるので短くした訳がある（Goal-seeking・Reading habits など）。スクリーナーの名は Breadth-of-View Screener。
- method-design・method-stages・agile・method-conditions：互いにリンクするので一度に足した。17 の手法の一覧は `method-conditions-en.json` と `method_conditions_markup.py` の `-EN` の印が組む。agile の「左・右」は原文のとおり。
- site-architecture・site-multiview・site-grimoire・site-game-world・three-axes・site-c4・site-dita・site-uml・site-design-patterns・site-knowledge-type・design-patterns・knowledge-type・c4-model・dita・uml：サイトの見方と、もとの概念。互いにリンクするので一度に足した。ナレッジタイプの種類は kind（How-to・Contents page・Outside the kinds）、DITA の型は type と分けた。数と図の英語は `markup_en.py` と `site-about/markup-en-*.json`・`grimoire-figure-en.json` が組み、英語の無い新しい札が増えると組み立てが止まる。数えるのは日本語版と同じ範囲。site-uml は、感情処理などの定義の図が英語版に無いので、図のある日本語版へ張った。
- state-loop・psyche-dynamics・creation-definition・creation-definition-five-stages・julia-potential・no-road-ahead・gravity-well・looking-closer・good-self-destruction・fundamental-theorem-of-algebra-analogy・development・beauty・negative-capability・ninja-mind・heart-sutra・peirce-love-abduction・intrinsic-motivation-misreadings・nonaka-complement・theory-frame・lack：互いにリンクするので一度に足した。古い日本語・漢文の引用は原文を残して英語の意味を添えた。julia-potential の動く図は `julia-potential-figure.js` が、html の lang が en のとき英語の字を出す。peirce の「どうしようもなさ」＝helplessness。HOME の探索ログは、英語版のあるページへ行き先と題を合わせた。
- shape-of-debt・comprehension-debt-term・design・thinking・trust・effectuation・quantum-field-theory・shadow・julia-set・man・euler-unfolded・boundary-objects-ai・kousou-guide・loss-first・psyche-asis-loop・human-information-processing・structural-similarity・survival-trust-signals・protected-holes・falling・unconscious・time・witness-and-code・debt-shapes：互いにリンクするので一度に足した。man の計算の小窓は `pd/src/reader-run.js` が英語の字を出し、euler-unfolded の exp の小窓は man-en から読み込む。euler-unfolded の図 17 枚の字は、枠に入る短い英語にした。time の道元の原文には英訳を添えた。日本語の辞書の用例は、原文の題を残して英語に訳した。
- state-loop・psyche-asis-loop（2026-12-30 に日本語版へ合わせた）：題のモデル名は訳語の表の形にした。Claude に頼むボタンは、送る文が日本語なので、英語版からは日本語のページのボタンへ送る。「輪」は loop。site-design-patterns の State の図は日本語なので、文で書き、日本語のページの図へ送る。
- ai-42days-1・ai-42days-2・ai-42days-3：互いにリンクするので一度に足した。流れの図は、図の中の字も英語で描き直した（`ai-42days-flow-*-en.svg`）。共有画像は、日本語版と同じ絵を英語の題で描いた。
- site-history・site-history-2：棒の図は、字と読み上げの文も英語にした。「読み物と原典の訳のページ」＝pages of readers and of translations of original texts。
- material-checklist・method-frameworks・creation-framework-patterns・guides-mind・project-pattern-adapter：creation-framework-patterns は日本語版をまだどこからもリンクしないので、英語版も同じにした（`unlinked_pages.py`）。日本の基準・告示の名は、原題に英語の意味を添えた。pjdhiro の言葉は新しい訳が二つある（material-checklist）。段階の表は、英語の表を `mind-state-words.json` に置いた。
- fear-stages-personality・fear-stages-use・breath-filter・to-james・nonaka-complement-hs：fear-stages-personality の題は、日本語の題（恐れにつなぐ）に合わせ、先に訳してあった別のページの中の呼び名もそろえた。論文の題で日本語だけのものは、原題のまま置いた。
- zen-circle-hs・julia-potential-hs・requirements-help・business-design-syllabus・design-flow：円相と起業家の問いの動く図は、図の中の字と知らせも英語にした。design-flow の共有画像は、英語の画面の図をそのまま撮った。requirements-help の標準の名は、英語の原題があるものは原題、日本の文書は原題に英語の意味を添えた。
- emotion・executive-functions・consciousness・intelligence-structure・unsupported-ability-models：段階の表は英語の表を `mind-state-words.json` に置いた（emotion・consciousness）。consciousness の翻訳語の歴史は、日本語の語と読みを残して英語の意味を添えた。
- reasoning・analogy・hypothesis-thinking：「推測」は本文では conjecture、段階の表の列では inference。「構え」（直前の課題で変わるもの）は mental set、「近い類推・遠い類推」は close・distant analogies。hypothesis-thinking のやり方は、印でなく畳みで置いた。
- self-realization・thinking-dispositions・soft-skills：森田正馬は Shoma Morita。辞書と古い文献の日本語の引用は、日本語を残して Claude の訳を添えた。「取り繕い」は making oneself look good。
- project・blind-men-elephant・boundary-objects・subtraction-kinds：段階の表は英語の表を `mind-state-words.json` に置いた（project・blind-men-elephant）。辞書の用例は日本語の見出しを残した。
- euler-formula・fundamental-theorem-of-algebra・complex-plane：動く図の英語の字は `pd/src/reader-microworlds.js` の `tr(日本語, 英語)` に置いた。「指数の形」は in exponential form。
- self-stage-circle・shikan・holding：円の図の英語の字は `pd/reader/self-stage-circle-en.json`。止観は shikan (stopping and seeing)、抱持は holding。shikan と holding のやり方は、印でなく畳みで置いた。
- society-stages・self-other-boundary・negotiation：self-other-boundary の pjdhiro の図（画像）は日本語のまま置き、題と、本文が触れる四つの組み合わせを英語で添えた。
- requirements-definition・what-is-service-design-12・service12-lib：行政の文書の名は日本語の題に英語の訳を添えた。service12-lib の部品の英語は `pjdhiro-service12-lib-en.json`（`service12_lib_markup.py` が読む）。
- debt・cognitive-surrender：負債の図の英語の字は `cd-debt-figure.js`・`cd-debt-3d.js` の `tr(日本語, 英語)`。債務者は debtor、債権者は creditor。クラス図の目印（`#fig-debt-definition`）へのリンクは、英語版に図が無いので日本語版のまま。
- situation-analysis・project-tdd・psychological-well-being：project-tdd の「入口の言葉」は entrance。psychological-well-being の面の名は原典の語（positive relations with others など）。
- anshin・leadership-names・acceptance-names：安心は本文で *anshin*、山岸の語は assurance (*anshin*)。辞書と報告書の引用は日本語の題を残して Claude の訳を添えた。
- personality・angle-rotation：性格は personality、パーソナリティ障害の区分の名は DSM-5・ICD-11 の英語。動く図（angle-add・angle-faces）の字も英語。
- plan・project-pattern-facade：ファサードの図 5 枚は `pd/assets/img/project-pattern-facade-<名>-en.svg`（日本語の svg を直したら、英語の svg も直す）。見立て＝conjecture、付箋＝sticky note。service12-lib の英語の JSON のリンクは、行き先の英語版ができた時に、組み直すと自分で英語版へ向く。
- orthogonal-axis-tools・what-is-project-design：ページへのリンクの字は h1 に合わせる（head の題は検索向けで長いことがある）。プロジェクトデザインの定義は conceiving, designing and, while moving forward, remaking。
- capacity-after-ai・state-loop-cases：二つの物語の図は `build-state-core-svg.py` が `state-core-en.json` から英語の 4 枚も描く（`--check` も同じ）。取り繕う＝dressed up、脆弱性の穴＝hole。能動は図と表で Doing（ほかのページの図の Active とは違う。まだそろえていない）。
- falling-names・holding-names・naive-tdd：三つの Falling の名は仮の名。「〜になってしまう」は one ends up in、抱持は holding（*hōji*）。
- leadership-guide・holding-guide・tdd-guide・psyche-asis-guide：目次のページの題は「Contents: …」か「…: Contents」（日本語の題の順のまま）。章へのリンクの字は、章の見出しの字を引くか、中身を一言で書く。
- judgment-ai-era・middle-voice：中動態は the middle voice。文法の例文（梵語・ギリシャ語）は原文を残し、意味を英語で添えた。
- mind-in-thinking・consciousness-hypothesis：仮説の図 8 枚は pjdhiro の図の画像で、題だけを英語で添えた。「私」と「我」はどちらも the I になるので、(私)・(我) を添えて分けた。「場」は、この二枚では place。
- defense-mechanisms・forgiveness-salvation：防衛は defense、「心の守り」は the mind's protection、弱り＝frailty、赦しにつまずく＝stumble at。赦しの原典の引用は英語の原文か公刊の英訳、親鸞と日蓮は原文のつづりを残した。
- love-driven-dev ほか 15 枚（2027-01-01 の見直し）：親は、章の本文を子のページへ移した今の日本語版と同じ形にした。子へ移った章の古い目印は、移った先の英語版へ送る。公開していた前の英語版にだけあった章（防衛の章など）は、移った先の英語版で読める。gravity-love と three-and-seven の共有画像は日本語のまま。
- nondual：題は What Is *Funi* (Nonduality)?。「不二」は funi のまま、「非二元」は nonduality。原典の引用は日本語の原文を残し、英訳を添えた。
- knowledge-map・shelf-self・shelf-situation-analysis・shelf-number：目次の題は Contents: … の形。shelf-number は HOME では棚の見出しからつなぐ。
- shelf-project-patterns・shelf-ai-society・shelf-translations：ほかの棚への一覧のうち、英語版の無い棚は日本語版へ張った。英語版ができたら張り直す。
- guide-essence・guide-icb4・guide-charter・guide-pm2・guide-praxis・guide-da・guide-ds120・project-guides：手引きの用語（way of working など）は、その手引きの英語の用語。日本の手引き二つの題は日本語のまま置き、英訳を添えた。
- mind-state-words：言葉の表は、英語版の表のある言葉だけを、英語のつづりの順で並べられる（道具は stage_table_markup.py の MIND-STATE-SUMMARY-EN）。英語版のページが増えると、組み直しで増える。畳みの目印（#msw-word-…）は日本語版と同じ。
- design-rules・design-words・what-to-use-when：言葉の使い分けの表は design-words-en.json から組む（印は DESIGN-WORDS-EN）。デザイン方法論・デザイン論・デザイン理論は、dezain hōhōron・dezain-ron・dezain riron の読みを添えて分けた。
- kaken-map・site-evaluation・uml-overview：図と一覧の字は、kaken は科研費の公の英語の区分名、UML 全体図は src/content/uml-overview-en.json。英語の一語は箱の中で割らず、字を小さくして置く。共有画像は英語の図の画面から作った。
- witness・anxiety・state-loop-guide：目撃者＝the witness（サンスクリットの sākṣin の訳語として）。不安のページの「守り」は protection、「防衛」は defense。森田の引用は日本語の原文から Claude が訳した。
- about・ai-10x-2027・service-design-12：HOME の「このサイトについて」のカード二枚も英語版へつないだ。サービス設計12箇条の条の名は what-is-service-design-12-en にそろえる。
- emerging-abilities・production-apparatus：日本の答申・報告書の名は、日本語の題に英訳を角括弧で添えた。production-apparatus の「束」は bundle。
- test-driven-development・emotion-history：シラバス・ベックの文は英語の原文。和田卓人の訳と解説は日本語の題のまま英訳を添えた。確かめられない三つの引用は引用符を外した（ベックの「再発見」、リッテルとウェバーの対の語、ジェームズとマラニョンの短い句）。
- kousou・project-management：「構想」は働きを kōsō (conceiving)、できた考えを conception と訳す。辞書の語釈は日本語の題に読みを添えて英訳した。P2M の定義は Claude の訳と記した。
- just-feeling・self-acceptance・inseparable-abilities：ただ感じる＝just feeling、現場力＝on-site capability (genba-ryoku)。念処経の一句は英訳を確かめられず間接の文にした。西田の引用は Claude の訳と記した。
- love-history・love-adapter：歎異抄・愛語は日本語の原文を併記し、英訳は Claude の訳。孟子はレッグ訳、聖書・プラトン・スピノザなどは本文に記した英訳。「Love」と「愛」の使い分けは日本語版の分け方に合わせた。
- ai-ojt：七つの手順の図（定義の図）は英語版に置かず、日本語版の図へ案内する。流れの図と輪の図は、組み立ての道具が日本語の図で上書きするので、印を外して英語の図を直に置いた。共有画像は英語の字で作り直した。
- ai-use-2months：アプリの画面の画像は日本語のまま（アプリが日本語版だけのため。札に in Japanese）。『葬送のフリーレン』の台詞は日本語の題と出典を残し、英訳は Claude の訳。
- life-drivers：日本語で約 15 万字の長いページ。原典の引用は本文に記した英語の原文・公刊の英訳。英訳が確かめられないものは Claude の訳と記した。題は「What Is a Driving Source? …」。
- acceptance・ai-society：受容の定義の図は英語版に置かない。英語の原文が確かめられない引用は引用符を外した。
- attention・shelf-love：「意」は intent（consciousness-hypothesis-en と同じ）。attendere の原義など、英語の原文が確かめられない引用は引用符を外した。Love と駆動源の目次は、HOME の棚の題から英語版へ送る。
- judgment・listening-mind：カントの引用は、独語の原文に英訳を添えた。やり方の手順は shikan-en・holding-en・self-other-boundary-en と同じ文にそろえた。「溶け込んで、抱持する共感」は “empathy that melts in and holds”。
- decision-making：日本語で約 11 万字。英語の原文の下にあった日本語訳の行（訳：）は、英語版では要らないので外した。ダーウィンとサイモンの短い引用のうち、英語の原文が確かめられないものは引用符を外した。
- comprehension-debt：原典に英語の原文があるものは原文を引いた。日本の法令・判決・報告は、日本語の原文に Claude の訳を添えた。共有画像は英語の絵（comprehension-debt-en.png）。
- glossary・shelf-mind・shelf-org：目次三枚は日本語版と行ごとにそろえた。HOME の棚の題から英語版へ送る。用語集は、英語版の無い語だけ日本語版へ送る。
- metacognition：英語の引用に付く日本語訳の行（訳：）は、英語の言い直しになるので外し、日本語版には訳があると一文で書いた。
- empathy-names・empathy-holding・empathy-holding-howto・empathy-guide：名の英語は “empathy that melts in and holds”。定義文は listening-mind-en と同じ文にした。property の「持つ」は、抱持の holding と紛れないよう contents とした。HOME の棚の題も同じ名にそろえた。
- project-pattern-state-howto：図二枚（state-touch-ryouriten-en.svg・-narrow-en.svg）を作った。図と本文の物語の言葉は、日本語の正本にある引用を Claude が訳した。「動かせない」は文脈で cannot be moved と cannot be brought about に分けた。
- empathy：日本語で約 16 万字。原典の英語の引用は原文、仏語・独語は原文に Claude の英訳を添えた。本文の言い換えの段は趣旨の文のままにし、原文は「鍵の文」の表に置いた。
- competency-frameworks：探した語は「English (日本語)」の形で、数と順は正本のまま。社会人基礎力の 12 の名は、公の英訳を確かめられず Claude の訳（章の頭に一文で断った）。表の根拠の引用は、リンク先の英語版にある文をそのまま引き、無いものは日本語から訳した。
- cs の三枚（wave-vortex・research-history・creative-drivers）：正本は cs/evidence/themes/ の READER-<名>-en.md、組むのは `python3 cs/scripts/build-reader-th.py`（pd の en-editions.py は使わない）。五段階の定義の表は、公開中の five-stages-en と同じ文にした。
