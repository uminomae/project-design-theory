# 公開の HTML ファイルの分類：基準と、当てはめ

手順（2026-12-15）：

1. 基準と種類を先に決める（§1）。当てはめの結果を見てから基準を動かさない。
2. 公開されるすべての HTML に当てはめる（§2）。
3. どれにも入らないもの、二つに入るもの、印と中身が食い違うものを拾う。基準と HTML のどちらがおかしいかを分析する（§3）。

きちんと分けられるなら、基準も HTML も正しい。分けられないなら、どちらかがおかしい。

種類の根拠は `SURVEY-page-kinds.md`（DITA の map・topic・information type と属性、Diátaxis の羅針盤、schema.org の型）。

## 0. 対象

`.github/workflows/pages.yml` が本体として `_site/` に写す HTML のすべて。

- `pd/index.html`、`pd/404.html`
- `pd/reader/*.html`、`pd/translations/*.html`
- `pd/redirects/reader/*.html`（`_site/reader/` に写る）
- `pd/src/**/*.html`、`pd/content/**/*.html`

Wiki・cs・as・ks・blog は、別のコンテナなので外す（図 2）。

## 1. 基準と種類

上から順に問い、最初に「はい」になった所に入れる。どの問いも、HTML のファイルから読める印で確かめる。

### 段 0：人が読むページか

| # | 種類 | 問い | 印（HTML から読む） |
|---|---|---|---|
| 0-1 | 転送 | 本文を持たず、別の URL へ送るだけか | `<meta http-equiv="refresh">` がある |
| 0-2 | 仕組み | 読み手の流れの外にあるファイルか（エラーの画面・開発用の見本） | 404.html。または sitemap.xml に無く、ほかの公開ページから一つもリンクされていない |

### 段 1：元のあるページか（種類でなく、元への関係）

| # | 種類 | 問い | 印 |
|---|---|---|---|
| 1-1 | 翻訳 | このサイトの別のページを、別の言語にしたものか | `<html lang>` が元と違い、`hreflang` で元を指す |
| 1-2 | 原典の訳 | このサイトの外の原典を、日本語にしたものか | `translations/` にあり、原典の書誌を頭に持つ |
| 1-3 | 派生 | このサイトの別のページの一部を出したか、易しく書き直したものか | 頭か概要で、元のページを名指しで指す |

段 1 のページは、元の種類を継ぐ。それ自身の種類は問わない。

### 段 2：中身の種類（クラス）

読み手が何をしに来るかで分ける。

| # | 種類 | 問い（読み手の用） | 印 | DITA | schema.org |
|---|---|---|---|---|---|
| 2-1 | 目次 | ほかのページを探す・選ぶために来るか。本文が、ほかのページを指すカードとリンクの並びでできているか | 本文の文字のうち、リンクの中の文字が半分を超える | map | CollectionPage |
| 2-2 | 概念ページ | 一つの語の意味を知るために来るか | 概念ページの正本（`concept-pages.json`）に type=concept で載る。HTML に概念ページの部品がある | glossentry・concept | Article ＋ DefinedTerm |
| 2-3 | やり方の紹介 | pjdhiro のやり方を、一事例として知るために来るか | `pd-page-kind="pjdhiro-method"` | concept | Article |
| 2-4 | 道具 | 読み手が手を動かして、自分の答えを得るために来るか | 本文に、選ぶ・入れる・押す部品があり、答えが返る | （当たる型なし） | （未決） |
| 2-5 | サイトの説明 | このサイトそのものを知るために来るか | 題か頭の一文の主語が、このサイト | reference | AboutPage・Article |
| 2-6 | 読み物 | 一つの主題についての見方を読むために来るか | 本文を持ち、上のどれにも当たらない | concept | Article |

§3 の分析で、問い 2-7「参照（出典を引くために来るか。DITA の reference）」を足し、段 1 を種類から属性に移した（K4・K5）。上の表は、当てはめる前に決めたままにしてある。

2-6 は残りを受けるだけにしない。「本文を持つ」ことを確かめ、本文の無いものが流れ込んだら §3 で拾う。

### 属性（種類を増やさずに付ける。今回の当てはめでは見ない）

- 誰の言葉か：実践・見立て・整理・振り返り・原典の訳
- 書き換え続けるか（ノート）・どの目次に属すか

## 2. 当てはめ（2026-12-15）

224 ファイル（index・404・reader 159・translations 28・転送の元 28・src 6・content 1）に、§1 の問いを上から当てた。印は HTML から機械で抜いた（抜いた値：転送・sitemap・ほかのページからのリンクの数・言語・hreflang・概念ページの正本・目印・本文の文字数・リンクの中の文字の割合・入力の部品の数・JSON-LD の型）。

**印だけで一つに決まったもの**：転送 29・原典の訳 28・翻訳 15・概念ページ 45・やり方の紹介 6・仕組み 7。

**印では決まらなかったもの**（どこにも入らない、二つ以上に入る、中身と食い違う）：

| 当たった所 | ページ | 中身で見ると |
|---|---|---|
| どこにも入らない（目次の印に届かない） | shelf-love・shelf-mind・shelf-number・shelf-org・shelf-self・shelf-translations（リンクの割合 0.13〜0.34） | 目次。項目の題だけがリンクで、説明の文はリンクの外にある |
| 本文が短い（800 字未満） | ai-society（649 字）・shelf-ai-society（650 字）・information-processing-patterns（528 字） | 前の二つは目次。後ろは、章がすべて「工事中」の読み物 |
| 道具に入る（入力の部品がある） | index・julia-potential（77）・no-road-ahead・mind-state-words・method-conditions・interpersonal-skills・shelf-ai-collab・emotion-sphere | 図の中の切り替えや絞り込み。道具ではない |
| 道具に入らない | stages-screener（部品は script が後から組むので 0） | 道具 |
| サイトの説明に入る（「このサイト」の語） | empathy・ai-collab・design-flow・knowledge-map・material-checklist | 概念ページ・やり方の紹介・読み物・読み物・サイトの説明 |
| サイトの説明に入る（題の主語がこのサイト） | competency-frameworks・kaken-map・talent-management・wef-2027-skills（ほか business-design-syllabus） | 外の物差しで、このサイトの範囲を測ったもの。サイトの説明 |
| 派生（元を名指し） | ldd-creation・ldd-physics・ldd-unconscious・ldd-viewpoints・love-driven-dev-refs・julia-potential-hs・nonaka-complement-hs・zen-circle-hs・psyche-asis-summary | どれも頭で元を名指しする。ただし元の種類は継がない（§3 の K4） |
| 仕組み（sitemap に無く、リンクも無い） | src/ の見本 6・archive/energy-flow-rhythm | 開発の見本と、比較の草稿 |

**中身で決めた種類**（ファイルごとの表は `CLASSIFY-html.tsv`）：

| 種類 | 枚数 | 関係（属性） |
|---|---|---|
| 目次 map | 11 | 翻訳 1 |
| 概念ページ concept | 47 | 翻訳 2 |
| やり方の紹介 pjdhiro-method | 12 | 翻訳 5・派生 1（まとめ） |
| 読み物 reading | 103 | 原典の訳 28・翻訳 5・派生 7（分けた章 4・やさしく読む版 3） |
| 参照 reference | 2 | 派生 1・翻訳 1（Love駆動開発の出典と参照） |
| 道具 tool | 1 | — |
| サイトの説明 site | 11 | 翻訳 1 |
| 転送 redirect | 29 | — |
| 仕組み system | 8 | — |

すべてのファイルが、どれか一つに入った。ただし、それは §3 の直しを入れたあと。§1 のままでは入らなかった。

## 3. 分けられなかったものの分析

### 基準がおかしかったもの（§1 を直す）

- **K1 目次の印**：リンクの中の文字の割合では、棚を目次と判定できない。棚は、項目の題だけがリンクで、ガイド文がリンクの外にあるため。→ 印を「本文の項目のほとんどが、ほかのページへのリンクで始まる」に替える。
- **K2 道具の印**：入力の部品の有無では分けられない。読み物の図にも切り替えの部品があり、本当の道具（スクリーナー）は部品を script で後から組む。→ 静的な HTML からは読めない。HTML に種類を書くしかない（H1）。
- **K3 サイトの説明の印**：「このサイト」の語では、主語がこのサイトかどうかを判定できない。→ 中身で決めて、HTML に書く（H1）。
- **K4 元のあるページの種類**：「元の種類を継ぐ」は誤り。Love駆動開発から分けた章は、やり方の紹介でなく読み物（決まりの `structure.md` もそう書いている）。出典と参照は、引くための一覧。→ 元との関係（翻訳・原典の訳・派生）は、種類でなく属性にする。どのページも段 2 の問いで種類を決める。DITA が型と属性を分けているのと同じ形。
- **K5 種類が一つ足りない**：Love駆動開発の出典と参照は、どの種類にも当たらない。読み手は出典を引くために来る。DITA の reference（"quick access to fact-based information"）と、Diátaxis の reference に当たる。→ 種類「参照」を足す。
- **K6 重なり**：「AI協働の進め方」（このサイトを書くやり方）は、やり方の紹介とサイトの説明の両方に当たる。上から順に問う決まりで、やり方の紹介に入る。定義は直さない。

### HTML がおかしかったもの（HTML を直す）

- **H1 種類が HTML に書かれていない**：種類を書いているのは、やり方の紹介の 12 枚（`pjdhiro-method`）だけ。概念ページも、HTML に共通の印が無い（「保持論点」の章は、概念ページの 12 枚に無く、ほかの 14 枚にある）。→ どの HTML にも種類を一つ書く（§4）。
- **H2 JSON-LD の型が種類と食い違う**：やり方の紹介の 12 枚が TechArticle（schema.org の定義は手順・仕様）。ai-society は目次なのに Article。
- **H3 読み手の流れの外のファイルが公開されている**：src/ の見本 6 枚（`pages.yml` が src/ を丸ごと写すため）と、archive の 2 枚（sitemap に無い。一枚はどこからもリンクされない）。公開をやめるかは pjdhiro が決める。
- **H4 本文の無いページ**：information-processing-patterns は、章がすべて「工事中」。
- **H5 決まりの文書が古い**：psyche-effectuation は目印を持つが、`structure.md` の「どのページか」に無い。

### pjdhiro が決めたこと（2026-12-16）

- 外の物差しでこのサイトの範囲を測ったページ（competency-frameworks・kaken-map・talent-management・wef-2027-skills・business-design-syllabus・material-checklist）は、§1 の問いのとおりサイトの説明。
- 原典の訳は、読み物から分けて一つの種類（`source-translation`）にする。元との関係の印は付けない（種類が関係を含む）。
- H3：開発用の見本（src/ の HTML 6 枚）と、しまったページ（reader/archive/ の 2 枚）は、公開から外す（`pages.yml` で出さない。git には残す）。
- H4：information-processing-patterns は、工事中（noindex）のまま出しておく。
- 種類は、目次・概念ページ・やり方の紹介・読み物・原典の訳・参照・道具・サイトの説明・転送・仕組みの十。

## 4. HTML の決まり（この分析から）

2026-12-16 に、`MATCH-dita.md` の分析から、種類を中身の型（DITA 1.3 の型）にそろえ、読み手の目的・主題・元との関係を属性に移した（pjdhiro が選んだ）。上の十の種類は、次のように移った：目次→map、読み物・やり方の紹介・サイトの説明（about・site-architecture・reading-directions・business-design-syllabus）→concept、概念ページ→term、参照・サイトの説明のうち外の物差しにページを当てた表（competency-frameworks・talent-management・wef-2027-skills・kaken-map・material-checklist）→reference、サイトの説明の site-evaluation（評価の目次）→map、原典の訳・道具→topic。

1. **どの公開の HTML にも、種類を一つ書く**：`<head>` の viewport の次に `<meta name="pd-page-kind" content="…">`。値は `map`・`concept`・`term`（概念ページ。concept の特殊化）・`reference`・`topic`・`redirect`・`system` のどれか。雛形に書き、生成物に手で書かない。
2. **属性は当たるものだけ書く**：`pd-page-relation`（`translation`・`derived`・`source-translation`）、`pd-page-subject`（`pjdhiro-method`・`this-site`）、`pd-page-form`（`tool`）。
3. **JSON-LD の型は種類から決まる**：map は CollectionPage。concept は Article（about だけ AboutPage、読み物の一本だけ ScholarlyArticle）。term は Article に、mainEntity の DefinedTerm を付ける。reference・topic は Article。redirect・system は持たない。
4. **検査**：`scripts/check-page-kinds.py` が、公開される HTML のすべてについて、1〜3 を見る（`pages.yml` が出さない見本と archive は除く）。check.sh から回す。
