# このサイトのページの種類と構造は、DITA とどこまで合うか

2026-12-16。`CLASSIFY-html.md` で決めた十の種類と、ページどうしのつながり方（束ねる・引く・従う・元との関係）を、DITA 1.3 の型と仕組みに一つずつ当て、ずれを分析する。ずれは、種類や構造を変える案の材料にする。

## 0. 照らした原典

OASIS「DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02」（2018）。URL の頭は `http://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/`（下では BASE/）。2026-12-16 に、各節のページを取得して本文を読んだ。英文は原文、日本語は Claude の訳。

| 項目 | 節・ページ | 原文（短く） |
|---|---|---|
| concept | 2.7.1.1 `archSpec/technicalContent/dita-concept-topic.html` | 「Concepts provide background that helps readers understand essential information about a product, a task, a process」 |
| reference | 2.7.1.2 `…/dita-reference-topic.html` | 「Reference topics provide data that supports users as they perform a task.」 |
| general task | 2.7.1.3 `…/dita-generic-task-topic.html` | 手順の型の、ゆるい版（steps-informal） |
| strict task | 2.7.1.4 `…/dita-task-topic.html` | 「supports the development of instructions for the completion of a procedure.」 |
| glossentry | 2.7.1.7 `…/dita-glossary-topic.html` | 「Each glossary entry glossentry topic defines a single sense of one term.」 |
| glossgroup | 2.7.1.8 `…/dita-glossarygroup-topic.html` | 「enables authors to include one or more glossary entry topics in a single collection file.」 |
| topic（素の型） | 2.2.1.5 `archSpec/base/generictopics.html` | 「should only be used if authors are not trained in information typing or when a specialized topic type is inappropriate.」 |
| 型を選ぶ決まり | 2.2.1.4 `archSpec/base/information-typing.html` | 「where a currently-defined information type matches the information type of your content, the currently-defined information type should be used」 |
| map | 2.2.2 `archSpec/base/purpose-of-ditamaps.html` | 「DITA maps enable the scalable reuse of content across multiple contexts.」 |
| subject scheme | 2.2.3.1 `archSpec/base/subjectSchema.html` | 「use key definitions to define collections of controlled values and subject definitions.」 |
| collection-type | 3.12.3 `langRef/attributes/commonMapAttributes.html` | sequence：「the order of the child topics is significant」・family：「each of the referenced topics not only relates to the current topic but also relate to each other」 |
| 入れ子から生まれるリンク | 3.3.1.2 `langRef/base/topicref.html` | 「by default, each participant in a relationship has links to the other participants in that relationship.」 |
| reltable | 3.3.1.6 `langRef/base/reltable.html` | 「a relationship table that specifies relationships among topics」 |
| link の role | 3.12.13.12 `langRef/attributes/theroleattribute.html` | parent・child・sibling・next・previous・friend ほか |
| topichead | 3.3.2.5 `langRef/base/topichead.html` | 「provides a title-only entry in a navigation map」 |
| xml:lang | 2.4.6.1 `archSpec/base/xmllang.html` | 「specifies the language and (optional) locale of the element content.」 |
| specialization | 2.5.3.1 `archSpec/base/specialization-overview.html` | 「Specialization allows information architects to define new kinds of information.」 |
| constraints | 2.5.5.1 `archSpec/base/constraints-overview.html` | 「enable information architects to restrict the content models or attributes of OASIS-defined DITA grammars.」 |
| conref | 2.4.2.1 `archSpec/base/conref-overview.html` | 「mechanisms for reusing content within DITA topics or maps」 |
| chunk | 2.4.5.1 `archSpec/base/chunkingdetails.html` | by-document：「A single output chunk is produced for the referenced topic or topics」 |
| shortdesc | 3.2.1.6 `langRef/base/shortdesc.html` | 「intended to be used as a link preview and for search results.」 |

読めていない所：2.2.1.6（topic の構造）、bookmap と subjectScheme の要素の節。翻訳を言語ごとに別の原稿にする決まりは、読んだ範囲には無かった（glossentry の例は、同じ id で xml:lang だけ違う原稿を置いている）。

## 1. 種類ごとの当たり方

DITA の型（information type）は、**中身がどういう構造か**で決まる（説明・手順・参照・語の定義）。このサイトの十の種類は、**読み手が何をしに来るか**と**何についてのページか**で決めた。二つの物差しが違うので、合う種類と合わない種類が出る。

| 種類（数） | DITA で当たるもの | 当たり方 | ずれ |
|---|---|---|---|
| 目次（11） | map（を出力した目次）。棚の見出しは topichead、カードの要約は map の側の shortdesc | 合う | HOME と棚は、案内の文（ガイド文）という中身も持つ。DITA の map は中身を持たないので、案内の文は、map の頭に置く topic に当たる |
| 概念ページ（47） | concept。定義の一文は glossentry。様式は concept の specialization | 合う | 語の定義（glossentry）と説明（concept）が一枚にある。JSON-LD は Article と DefinedTerm に分けて持っているので、型の上では分けている。ただ、DefinedTermSet（glossgroup に当たる、定義の集まり）は名だけで、行き先のページが無い |
| 読み物（74） | concept（説明）。長い読み物は、章を topic にした map（sequence）を、chunk で一枚に出したもの | おおむね合う | 一枚の HTML に章が入っているので、DITA なら map と topic に分ける所を、一枚で持っている |
| やり方の紹介（12） | concept | 合うが、DITA に名の無い区別 | 中身を見ると、手順（task）でなく、構え・働く条件・pjdhiro のやり方の記述（見出しが「〜は、〜する」「この構えが働く条件」）。DITA の型では concept で、読み物と区別されない。区別しているのは、読み手が「やり方を知りに来る」という目的と、pjdhiro の方法という主題 |
| 原典の訳（28） | DITA の型ではない。原典の中身の型（多くは concept）に、xml:lang と出どころの印が付いたもの | ずれる | DITA は、訳を型にせず言語の属性で持つ。昨日、読み物から分けて種類にしたが、DITA に合わせるなら属性になる。ただ、このサイトの訳は原文と訳文の対訳で、訳注も持つ。DITA にこの形の型は無い |
| 参照（2） | reference | 合う | — |
| 道具（1） | DITA の外（動く仕掛け）。素の topic | ずれる（DITA の範囲外） | DITA は文書の型で、答えると点が出る仕掛けを扱わない |
| サイトの説明（11） | DITA の型ではない。主題（このサイト）は subject scheme の値に当たる。中身の型は、about・site-architecture・reading-directions が concept、外の物差しにページを当てた表（competency-frameworks・wef-2027-skills・talent-management・kaken-map・business-design-syllabus・material-checklist）は reference か reltable | ずれる | 主題で分けた種類で、中身の型で分けていない。外の物差しの表は、外の項目とこのサイトのページの対応表なので、DITA では reltable（関係の表）か reference に当たる |
| 転送（29）・仕組み（1） | DITA の外（出力と公開の仕組み） | 当てない | — |

## 2. 構造（つながり方）の当たり方

| このサイト | DITA | 当たり方 | ずれ |
|---|---|---|---|
| 束ねる（目次が中身を並べる） | map の topicref の入れ子 | 合う | DITA は、入れ子から親子のリンクを両向きに作る（子のページに parent のリンクが付く）。このサイトの中身のページには、それを束ねる棚へ戻るリンクが無い（julia-potential・debt・ai-kabeuchi を見た） |
| 並びの順（読み物の章・棚の並び） | collection-type="sequence"（next・previous のリンク） | 一部 | ページをまたぐ「次へ・前へ」は無い。派生の章のページ（ldd-*）にも無い |
| 引く（やり方の紹介が概念ページを頼る） | related-links の friend、または reltable | 合う | 本文の中のリンクで持つ。DITA のように一か所の表（reltable）でまとめては持っていない |
| 従う（概念ページの様式） | concept の specialization（部品を決めた新しい型）と constraints | よく合う | 部品の正本（`concept-pages/` の JSON）と検査が、specialization の文法に当たる |
| 翻訳（-en） | xml:lang | 合う | — |
| 派生（章・まとめ・やさしく読む版） | 章は map の中の topic と chunk、まとめは abstract・shortdesc、やさしく読む版は読み手の属性（audience）での出し分け | 一部 | DITA は同じ原稿を参照して使い回す（conref・keys）。このサイトの派生ページは、別の原稿として持つ |
| ページの頭の要約（「このページ」）・カードの説明 | shortdesc・abstract | 合う | — |
| 用語の集まり | glossgroup（定義をまとめた一つの集まり） | ずれる | 概念ページの定義の一文を集めたページが無い |

## 3. 分析

- **種類の物差しが二つ混ざっている。** 目次・概念ページ・読み物・参照は、中身の型（DITA の物差し）でも、読み手の目的でも同じ所に分かれる。やり方の紹介・原典の訳・サイトの説明・道具は、読み手の目的や主題で分けた種類で、DITA の型では分けられない（やり方の紹介と読み物はどちらも concept、サイトの説明は concept と reference にまたがる）。DITA の決め方（2.2.1.4）は、型は中身で決め、主題や読み手は subject scheme の値（属性）で持つ。昨日の分類で、元との関係を属性に移したのと同じことが、主題と目的にも言える。
- **DITA に型の無いものが二つある。** 原典の訳（対訳と訳注）と道具（動く仕掛け）。DITA は技術文書の標準なので、ここは DITA の側の範囲の外で、このサイトの誤りではない。
- **構造で欠けているのは、戻る向きのリンクと、定義の集まり。** DITA は map の入れ子から、子から親へのリンクも作る。このサイトは目次から中身への一方向で、中身のページから自分を束ねる棚へ戻れない。概念ページの定義を集める DefinedTermSet は名だけで、ページが無い。
- **よく合っている所**：概念ページの様式（specialization）、要約（shortdesc）、翻訳（xml:lang）、参照（reference）、目次（map）。

## 4. 変える案

### 種類（どちらかを pjdhiro が選ぶ）

- **案 1：種類を DITA の型にそろえ、目的と主題を属性にする。** 種類（`pd-page-kind`）は map・concept・reference・topic（原典の訳と道具）・redirect・system の六つにする。今の名（やり方の紹介・サイトの説明・原典の訳・道具）は、属性 `pd-page-subject`（pjdhiro-method・this-site）と `pd-page-relation`（source-translation を戻す）・`pd-page-form`（tool）で持つ。外の物差しの表は reference に移す。読み手に見せる種類の名は、属性から作れる。
- **案 2：種類は今の十のまま、DITA の型を別の印で持つ。** `pd-dita-type`（map・concept・reference・topic）をすべてのページに足し、検査で種類との組み合わせを決める。ページの種類のページの表に、DITA の型の列はもうある。

### 構造（種類と別に、足すかを pjdhiro が選ぶ）

- **戻るリンク**：中身のページの頭か終わりに、それを束ねる棚（と HOME の位置）へのリンクを、棚の並びから生成して置く（DITA の parent に当たる）。
- **次へ・前へ**：棚の並び（sequence）で、同じ棚の前後のページへのリンクを生成して置く。
- **用語集のページ**：概念ページの定義の一文を集めた目次のページを作り、DefinedTermSet の行き先にする（glossgroup に当たる）。

派生のページを同じ原稿の使い回し（conref）にする案は、生成の仕組みを大きく変えるので、ここでは挙げない。

## 5. pjdhiro が決めたこと（2026-12-16）

- 種類は案 1：中身の型（DITA の型）にそろえ、読み手の目的・主題・元との関係は属性に移す。概念ページは、concept を特殊化した型 `term` として残した（様式と DefinedTerm の検査を種類で引くため。DITA の specialization の使い方）。決まりは `docs/rules/structure.md` の「ページの種類の印」と `CLASSIFY-html.md` の §4。
- 構造は三つとも足す：棚へ戻るリンク・次へ・前へ・用語集のページ。
