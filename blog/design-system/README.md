# blog/design-system — ブログの見た目

ブログだけで使う見た目の決まり。pd/ のサイト（暗い地・青い光）とは別にした。紙に近い生成りの地に墨の文字、印に藍を一色、工事中や注意にだけ朱を使う。OS が暗い設定のとき、または `data-theme="dark"` のときは暗い見た目になる。

## ファイル

| ファイル | 中身 |
|---|---|
| `tokens.css` | 色・文字・幅・余白・形の名前（`--bl-*`）。明るい見た目と暗い見た目の両方の値 |
| `base.css` | 要素そのもの（本文・見出し・リンク・表・コード・リスト） |
| `components.css` | 部品（`bl-` で始まる class） |
| `theme.js` | 明るい・暗いの切り替えボタン。選んだものはその端末にだけ覚える |
| `menu.js` | 帯の Menu。行き先はサイト（pd/）の Menu と同じものを写して持ち（サイトの Menu を変えたら、ここの `ITEMS` も直す）、開閉（外を押す・Escape で閉じる）を受け持つ |
| `dialog.js` | 開く窓（モーダル）。URL の `#窓の id` で開いた状態で出せる |
| `list.js` | 一覧の絞り込み（記事の状態・タグ・語・日付の並べ替え）。URL の `?stage=`（`all` で全部）・`?tag=`・`?q=`・`?sort=old` で選んだものを渡せる。何も絞り込んでいない一覧では思いつきを隠す。欄の語から「Claude に聞く」の問いも作る |

読み込む順は `tokens.css` → `base.css` → `components.css`。ページの中の `<style>` でも、色や大きさは `var(--bl-…)` で書き、値を直に書かない。

## トークン

| 名前 | 使いどころ |
|---|---|
| `--bl-bg`・`--bl-surface` | 地・一段浮かせた面（カード・本人の言葉・畳み） |
| `--bl-ink`・`--bl-ink-sub` | 本文・日付や添え書き |
| `--bl-rule` | 罫線・枠 |
| `--bl-accent`・`--bl-accent-soft` | 藍。リンク・見出しの印・タグ・注記の地 |
| `--bl-mark`・`--bl-mark-soft` | 朱。工事中・注意だけ。一ページに一、二か所まで |
| `--bl-font-body`・`--bl-font-ui`・`--bl-font-mono` | 本文は明朝（Noto Serif JP）、日付・札・ボタンはゴシック（Noto Sans JP） |
| `--bl-size-*` | xs・sm・base・lg・xl・2xl |
| `--bl-measure`・`--bl-wide` | 本文の柱（36rem）・一覧や広い図（46rem） |
| `--bl-gutter` | 狭い画面の左右の余白（16px） |
| `--bl-space-1`〜`8` | 4・8・12・16・24・32・48・72px |
| `--bl-shadow`・`--bl-shadow-pop` | 面の影・開いた Menu の影 |

## 部品

| class | 何に使うか |
|---|---|
| `bl-header`・`bl-footer` | 上の帯（ブログの名前・Menu・見た目の切り替え）と足 |
| `bl-menu-toggle`・`bl-menu`（`__label`） | 帯の Menu のボタンと、帯の下に開く行き先の一覧。行き先はサイトの Menu と同じ（`menu.js`） |
| `bl-main`（`--wide`） | 本文の柱。一覧は `--wide` |
| `bl-page-title`・`bl-page-lede` | 一覧のページの題と添え書き |
| `bl-filter`・`bl-input`・`bl-select`・`bl-chip` | 一覧の絞り込み。`bl-chip` は `aria-pressed="true"` で選んだ状態。タグの札は藍の丸い札、状態の札（`bl-chip--stage`）は墨の長四角で、形と色で分ける |
| `bl-ask` | 欄の横の「Claude に聞く」。claude.ai のチャットを、問いと一覧の URL を入れて開く（`https://claude.ai/new?q=`）。読む人に claude.ai のアカウントが要る。キーも費用もこのサイトには要らない |
| `bl-ask-group`・`bl-ask-help` | 「Claude に聞く」と、右隣の ?。? は、押すと何が起きるかを説明する窓（`bl-dialog`）を開く |
| `bl-listbar` | カードのすぐ上の行。左に件数、右に並べ方（`bl-select`） |
| `bl-cards`・`bl-card`（`__thumb`・`__date`・`__title`・`__lede`） | 記事のカード。題のリンクがカード全体を覆い、タグはその上で押せる |
| `bl-empty` | 当てはまるものが無いとき |
| `bl-post`（`__head`・`__title`・`__meta`・`__actions`・`__body`） | 記事。`__actions` は日付の下のボタン（解説を開く など） |
| `bl-tags`・`bl-tag` | タグ。リンクにすると絞り込んだ一覧へ飛ぶ |
| `bl-status`（`data-status`） | 記事の状態の印（思いつき・推敲中・まとめ）。記事の頭とカードに出す。推敲中は朱、まとめは藍、思いつきは線だけ。形は状態の札と同じ長四角（タグの丸い札と分ける） |
| `bl-card__meta`・`bl-card__updated`・`bl-post__updated-wrap`（`bl-post__updated`） | カードの状態と日付の並び・更新日 |
| `bl-revisions` | 本文の下の「改稿の記録」。`bl-details` と組み、日付と何を直したかを一行ずつ |
| `bl-quote` | 引用。`<cite>` で出どころ |
| `bl-voice`（`__label`） | 本人の言葉。誰の言葉かを札に書く |
| `bl-note` | 補足の注記 |
| `bl-wip` | 工事中の印。文字は「🚧 工事中」とだけ |
| `bl-figure` | 図と説明 |
| `bl-video` | 縦長の動画（YouTube のショートなど・9:16）の iframe。`bl-figure` の中に置く。幅は本文に収め、広くても 315px まで |
| `bl-wide` | 本文の柱より広く出す図・表 |
| `bl-details`（`__body`） | 畳み（詳しく） |
| `bl-sources` | 出典 |
| `bl-related`（`__title`・`__list`・`__item`・`__note`・`__link`・`__desc`） | 本文の下の「関連するページ」。一件ごとのカードに、どういう関わりのリンクかの添え書き（`__note`）・題（`__link`。カード全体を覆う）・何のページかの一行（`__desc`。行き先のページの題・副題・冒頭の言葉から取る） |
| `bl-pager` | 前後の記事 |
| `bl-open-dialog`・`bl-dialog`（`__bar`・`__close`・`__body`） | 開く窓。解説などを本文と分けて置く |
| `bl-visually-hidden` | 画面に出さず読み上げにだけ渡す |

部品を足すときは、ここの表にも足す。
