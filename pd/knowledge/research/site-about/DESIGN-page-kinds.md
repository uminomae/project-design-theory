# ページの種類の設計図書（2026-12-16〜）

作成：Claude。pjdhiro との対話で決めた見方と、決まりの案を残す。「決めた」は pjdhiro が決めたもの、「案」は Claude が出して残すとしたもの、「仮」は Claude の読み。判定は pjdhiro。repo 全体の回り方は `SYSTEM-core.md`、ページの今の振り分けは `CLASSIFY-html.md`。

## 1. 何のシステムか（決めた）

- 公開ページを、人間かエージェント（LLM）が読む。読んで情報を処理し、何かの作業を行う。そういうシステムとして見る。
- システムのコードは、すでに自然言語で書かれている。ページは、人間と LLM に向けてコードするように書いている。ジャストフィットする様式は無い。
- 書いている題材は、人間の、心や感情と呼ばれる所を中心にした、信号や情報の処理系。
- リファクタリングとして、HTML の種類を定め、種類ごとに決まりを定める。種類は、既存の HTML を見ながら決める。

## 2. 種類の見立て

概念ページは二種類ある（決めた）：標準ライブラリと自作ライブラリ。決まりも分ける（表の下）。

| 種類 | コードのたとえ | 状態 |
|---|---|---|
| 目次 | ファサード・map | 決めた |
| やり方 | 実装（関数本体）。手順が書いてある | 決めた |
| 概念ページ：標準ライブラリ | API のような名前だけ。実装は無い。処理の手順から呼ばれるときの、言葉の意味を書く。人類の辞書に名称があり、一般語として誰もが使える語 | 決めた |
| 概念ページ：自作ライブラリ | 同じく名前だけで、実装は無い。このサイトが立てた独自の語（一般の辞書に無い） | 決めた |
| 読み物 | 未定。一種類ではなさそう（§5） | 未定 |

決めた：一般の辞書に無い、このサイトが立てた語（Falling・抱持・重力の井戸・恐れの種類・知への信頼など）の概念ページは、自作ライブラリ。一般語の概念ページは標準ライブラリ。

決めた：標準ライブラリと自作ライブラリは、ページの決まりが違うものになる。重要な分け方。違いは「これまでどう言われてきたか」で、標準の語にはそれがあり、自作の語には無い。

今の様式（2026-12-16 に見た）：概念ページの部品の様式は一つで、自作の語にも同じ章立てを当てている。たとえば Falling・抱持にも「これまでどう言われてきたか」の章がある。重力の井戸は様式から外れた章立て。

見立て（pjdhiro）：同じ Unix 系でも、同じ名前のコマンドの実装は違い、man を読まないと分からない。標準と自作の違いは、そんな感じ。仮（Claude）：標準ライブラリの語は、名前は誰もが使えるが、このサイトでの読みは、このサイトのページを読まないと分からない。

決めた：標準ライブラリの概念ページは、その語にはさまざまな実装がある、という態度で書く（例：共感という語には、さまざまな実装がある）。このサイトの読みも、その実装の一つとして置く。

案（Claude）：
- 標準ライブラリ：これまでどう言われてきたか（辞書・用例・研究。ほかの実装）と、このサイトでの読み（この実装）を書き、どこが違うかを示す。
- 自作ライブラリ：これまでどう言われてきたかは無い。代わりに、どこから立てたか（体験と、切り出した理由）と、近い標準の語のどこを使い、どこが違うか（依存と差分）を書く。

## 3. 分け目：手順があるか（決めた）

- 手順があるかを、種類を分ける大事な視点にする。手順でなければ、どれだけ知識を書いても実行できない、という前提を置く。
- 一方で、すでに実行している人は、行っていることに共通の名前が欲しい。概念ページはその役に立つ。名前を活用できるかは、別の話。
- 概念ページはやり方を書かない、で分けるので、語が名詞か動詞かは種類に関わらない。

## 4. ライブラリとインストール（決めた）

- ページはライブラリのようなもの。概念の名前で実装を書いても、呼び出し先がインストールされていなければ使えない。
- たとえば「エフェクチュエーションをやる」という実装の関数があっても、呼ぶ先の実装が無ければ（インストールされていなければ）動かない。
- 概念ページの内容を呼び出せるかは、依存しだい。すでに持っている（インストールされている）なら、実行できる。
- 仮：実行するのは読む人間か LLM で、インストールされているかは読み手の側の話。すでに実行している人には呼び出し先が入っているので、概念ページの名前で呼べる。

## 5. 種類ごとの決まり

| 決まり | 状態 |
|---|---|
| 概念ページは、手順を書かない | 決めた |
| やり方のページは、手順を書き、使う語を概念ページへのリンクで呼ぶ | 決めた |
| やり方のページは、呼び出し先（要る体験・力・ほかのやり方）を依存として書き、無いときにどこで入れられるかを指す | 案（依存関係という考え方は分かりやすい、と pjdhiro） |

見本の組：概念ページ `pd/reader/effectuation.html`（どう言われてきたか・どこから来たか・隣の語・一旦の定義。手順は書かない）と、やり方 `pd/reader/psyche-effectuation.html`（五つの原則ごとに、実際にやるときの知識を並べ、概念ページを 30 ほどのリンクで呼ぶ）。

## 6. 読み物を、手順があるかで分けた結果（2026-12-16）

日本語の読み物 69 枚の本文を読んで判定した（Claude。判定は pjdhiro が見る）。手順が主な中身のページ（実装）は 0 枚で、読み物は実装ではない。

| 束 | 数 | 中身 | ページ |
|---|---|---|---|
| 手順のかけらがある | 10 | 一つの節に、行う動作の並びや組み方がある。やり方へ切り出せる候補 | method-stages・situation-analysis・three-and-seven・man・method-design・susumekata・fear-stages-personality・ldd-viewpoints・method-frameworks・stages-defense |
| 使う条件・確かめの問いがある | 8 | 手順は無いが、いつ使うか（効く条件・合う場）や、使うときに当てる問いを持つ。呼ぶ前の条件にあたる | method-conditions・nonaka-complement・via-vulnerability・business-words・love-history・management-drivers・mintzberg-schools・nonaka-complement-hs |
| 手順が無い | 51 | 知識の説明・歴史・比較・たとえ・仮説・体験の記録 | 残り |

見立て（pjdhiro）：使う条件の束は、API の説明の一部とも言えるが、型チェックのようなものにも見える。テスト文やコンパイラのチェックのような。仮（Claude）：効く条件・合う場は、呼ぶ前に満たすかを確かめる型チェック・前提条件に、使うときに当てる問いは、実行のあとで結果を確かめるテストに近いかもしれない。

数えなかったもの：「原典と、読む順」の読む順の案内、「要点」の表の効く条件の一行。迷う例：ldd-viewpoints の手順はほかの人の手法の紹介、stages-defense は一手だけ、man の「説明書の読み方」は書き方の型。

## 6b. 読み物のサブ分類（2026-12-16・Claude の案）

束は、標準ライブラリ・自作ライブラリ・チェック・テスト文・手順書・それ以外（pjdhiro が出した束）に、これまでに出た分類から目次と記録を足したもの。題・章立て・手順の判定を見て振り分けた。派生（章を分けたもの・やさしく読む版）は中身の種類でなく元との関係なので、束にせず印にする。

| 束 | 数 | ページ |
|---|---|---|
| 手順書（実装） | 2 | method-stages・method-design |
| 標準ライブラリ | 27 | analogy・angle-rotation・cognitive-abilities・complex-plane・einstein-rosen-bridge・emerging-abilities・emotion-history・euler-formula・executive-functions・fundamental-theorem-of-algebra・inseparable-abilities・intelligence-structure・interpersonal-abilities・looking-closer・love-history・mintzberg-schools・ninja-mind・orthogonal-axis-tools・peirce-love-abduction・rotation-multiplication・society-stages・subtraction-kinds・thinking-dispositions・unsupported-ability-models・life-drivers・situation-analysis・ldd-unconscious |
| 自作ライブラリ | 22 | zen-circle-hs・euler-unfolded・comprehension-debt・capacity-after-ai・production-apparatus・good-self-destruction・gravity-love・julia-potential・julia-potential-hs・fundamental-theorem-of-algebra-analogy・three-and-seven・fear-stages-personality・stages-defense・self-stage-circle・via-vulnerability・no-road-ahead・information-processing-patterns・emotion-sphere・ldd-creation・ldd-physics・ldd-viewpoints・man |
| チェック・テスト文 | 7 | method-conditions・management-drivers・business-words・mind-state-words・nonaka-complement・nonaka-complement-hs・method-frameworks |
| 目次（ファサード・map） | 5 | susumekata・knowledge-map・interpersonal-skills・abilities・design-flow |
| 記録（ログ） | 5 | breath-filter・to-james・love-trajectory・influences-management・influences-psychology |
| それ以外 | 1 | vibe-to-code |

- 決めた：今は雑に仕分ける。プログラミングの型のように、その他が少数になれば足りる。境目の厳密さは後で詰める。
- 手順書は、読み物の中では主な中身とまで言えるものが無く、いちばん近い二枚を置いた。やり方の種類へ移す候補。
- 迷う例：ミンツバーグの学派・愛の系譜・現状分析（標準の説明が主で、使う条件の行を持つ）、人生の駆動源（自作の枠で外の論を並べる）、無意識とは（外の論と体験の両方）、人類の man（自作の見立てで、書き方の型でもある）、能力とは・複素平面（本文が少なく目次に近い）。

## 6c. チェック・テスト文の抜き出し（2026-12-16・Claude の下読み）

使う条件や確かめの問いを持つ読み物 18 枚から、三つの層の文を取り出した。計 709 件（型チェック 185・テスト 124・例外 400）。一覧は見本帳にある。

| 層 | 中身 |
|---|---|
| 型チェック | 使う前に合っているかを見る条件（いつ効くか・合う場・前提） |
| テスト | 使ったあと・使いながら当てる確かめの問い、測り方、外れの条件 |
| 例外 | 取り違え・よくある誤解・限界・効かない場合 |

- テストは、野中を補う二枚の当てる問い、脆弱性を見つめる六つの問い、three-and-seven の反証条件と批判役の問いに集まる。経営学の駆動源とミンツバーグの学派は、効く条件と誤解の対だけで、テストが無い。
- まだ決めていないこと：研究の限界（自己申告・一事例など）を例外と同じ層に置くか。書き方の決まり（確度の札・説明書の見出し）をどの種類に置くか。

## 7. まだ決めていないこと

- 読み物の、手順が無い 51 枚を、さらに分けるか。何をするページかで分けた試しの束（外の論の系譜・数学と物理の足場・構造の類似の試し・進め方の部品・体験の記録・派生・図と目次に近いもの）を出してあり、pjdhiro が見ている。手順を持つページは、やり方の側に寄りうる。
- サイトの説明・参照・道具・転送・原典の訳の扱い。
- 目次（ファサード）の決まり。

## 8. 外の標準の使い方（決めた）

外の標準は、種類の名前と決まりを付けるときの語彙として引く。目的のシステムに合うかを先に審査しない。そのまま当て、収まらない所を、基準か対象のどちらを直すかの材料として拾う。調べは `SURVEY-knowledge-types.md`（知識の型）・`SURVEY-software-design-standards.md`（ソフトウェア設計）・`SURVEY-page-kinds.md`・`MATCH-dita.md`。
