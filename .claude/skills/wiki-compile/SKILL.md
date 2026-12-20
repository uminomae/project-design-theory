---
name: wiki-compile
description: pd/wiki/ のページを、今の正本（pd・cs・ks・as の knowledge と読み物、cs の出典ノート）から作り直す・新しく作る。作り直しは週に一度、週のまとめのレビューの司令塔が別のセッションにまとめて出す（「週の作り直し」の節）。正本を直したときの hook の知らせでは作り直さない。「wiki を作り直して」「wiki が古い」「wiki のページを足して」「freshness-report の古いページを片付けて」のときにも使う。
---

# wiki を作り直す

`pd/wiki/` は、正本から LLM が組み直した閲覧用のまとめ（compiled view）。正本は各ディレクトリの `knowledge/`・読み物・出典ノートで、wiki は正本を書き換えない。成り立ちは `pd/wiki/about.md`。今までの project-design の wiki-compile（Karpathy の LLM Knowledge Base の形・pd#48・pd#53）を手本に、この repo の形で書き直した（2026-11-10）。

## いつ使うか

1. **週に一度、まとめて作り直すとき。** 下の「週の作り直し」。古い wiki のページは、週のあいだ残ってよい（pjdhiro の決め・2026-11-24）。正本を直すと `.claude/hooks/content-compile.sh` が `pd/scripts/wiki-stale-check.mjs` を呼び、そのファイルを出典にする wiki のページを知らせるが、それは「週の作り直しで拾う」という知らせで、その作業では作り直さない。2026-11-10 から 11-24 までは、知らせを受けた同じ作業で作り直し、区切るたびに残りを別のセッションに出していた。
2. **古いページを片付けるとき。** `node pd/scripts/wiki-stale-check.mjs --list`（または `pd/wiki/health/freshness-report.md` の WL-3）が、出典が `compiled` 日より後に変わったページを並べる。`compiled` と同じ日に出典が変わったときは、ページの最後の commit の時刻と出典の commit の時刻で比べ、ページを作り直したあとに出典が直ったものも並べる（「（ページを作り直したあと）」と出る。2026-11-11・#111 の wiki の直しのセッションの指摘）。
3. **新しいページを作るとき。** 概念・人物・出典・横断のページ。

作り直すまでもないと確かめたページ（出典の直しが誤字や書式だけ、など）は、本文を変えずに `compiled` を今日にする。`compiled` は「このページを出典と照らした最後の日」で、WL-3 はこの日と出典の commit の日付を比べる。`compiled` がもう今日のときは、日付を変えられないので、front matter の `checked` に今の時刻を書く（例 `checked: "2026-11-11T23:40+09:00"`。`date -Iminutes` の形）。WL-3 は、ページの最後の commit の時刻と `checked` の遅い方より後に出典が直ったものだけを並べる。前は、同じ日に中身を変えずに確かめたページが、ページを触らない限り一覧に残り続け、区切るたびに同じページの指令が出た（2026-11-11・#133 のあとの wiki の作り直しで、抱持・プロジェクトデザイン）。

## 何を材料にするか

- 材料は front matter の `source` に並べたものだけ。並べていないものから書かない。訓練の知識で埋めない（型 A・H）。
- **読み物が正本になっている概念は、読み物を材料に入れる。** pd の読み物の正本は `pd/knowledge/research/<テーマ>/READER-*.md`。たとえば Love 駆動開発は `READER-love-driven-dev.md`。前の作りは公開の読み物を材料から外していたので、読み物を直しても wiki が追いつかなかった（2026-11-10）。
- 出典ページ（`sources/`）の材料は、cs の出典ノート `cs/knowledge/source-notes/Dxx/<manifest_id>_*.md`（原典と照合した記録）。PDF を読み直すのは、出典ノートに無いことを書くときだけで、そのときは `docs/rules/sources.md` に従う。原典の台帳 `cs/knowledge/raw/manifest.md` は書誌と取得の状況だけで、本文の材料ではない。
- pjdhiro の言葉を引くときは、正本に引用として書かれているものだけを、趣旨を変えずに引く（`docs/rules/writing.md` §1）。

## front matter

```yaml
title: "Love 駆動開発"
aliases: ["Love-Driven Development", "LDD"]   # Quartz はファイル名と aliases でリンクを解く。title は行き先にならない
source:
  - repo: "pd"                                 # pd・cs・ks・as（今までの repo の名前も読めるが、新しく書くときは今の名前）
    path: "knowledge/research/love-driven-dev/READER-love-driven-dev.md"   # そのディレクトリからのパス
compiled: "2026-11-10"                         # 出典と照らした日
checked: "2026-11-11T23:40+09:00"              # 任意。compiled が今日のまま、中身を変えずに照らし直した時刻
tags: [concept, ...]                           # 構造のタグ（concept・keyword・person・cross-ref・source）を一つ
status: 暫定                                   # 探索的・暫定・正典・LLM構成物・要改訂
review_state: 未レビュー                        # レビュー済み にするのは pjdhiro だけ
related_concepts: [...]                        # 任意
```

出典ページ（`sources/`）は一つだけの形で書く：`source:` の下に `repo: "cs"`・`path: "knowledge/raw/manifest.md"`・`manifest_id: "D26-S16"`。WL-3 は `manifest_id` から出典ノートを引いて比べる。

`status` と `review_state` は、作り直しても上げない。中身がしっくりくるか・採るかの判定は pjdhiro が行う（CLAUDE.md）。

## 書き方

- 公開文の規約 `docs/rules/writing.md` に従う。とくに §1（声と帰属）・§2（断定しない・保持論点を解かない）・§4（普通の説明文）。誤りの型は `docs/rules/corrections.md`。
- 概念のページは、その概念が何かを書く。この repo の構成・ディレクトリ・作業の流れを書かない（それは `about.md` の役目）。
- 既存の理論の定義は、原典か信頼できる二次文献で確かめてから書く。確かめられないものは書かない。pjdhiro 独自の見方は、独自だと分かる形で書く。
- 冒頭（`# 題` の直後）に、引用の形で「高校生向けのやさしい解説」を 2〜4 文置く（今の wiki の形）。index・log・health には付けない。
- 頁の「出典メモ」に、生成の記録（モデルの名前・Issue の番号・作業の段）を書かない。原典の PDF は git に無いので、GitHub の URL でリンクを張らない。外した頁の置き場は `pd/wiki-drafts/`（2026-11-10・Issue #111 で wiki の残りを直したセッションの報告から）。
- 正本の要約にとどめる。正本に無い結論・まとめの言い切りを足さない。正本が「まだ分からない」と置いていることは、そのまま置く。
- wikilink は、ページの中で初めて出るところだけ `[[ページ名]]`。行き先はファイル名か aliases。表の中の `|` は `\|` と書く。

## 手順

1. `node pd/scripts/wiki-stale-check.mjs --knowledge <直した正本>` か `--list` で、作り直すページを決める。
2. 各ページの `source` を読み、今の正本を読む。足りない材料・外す材料があれば `source` を直す。
3. 本文を書き直し、`compiled` を今日にする。
4. `pd/wiki/log.md` の末尾に一行の記録を足す（形は下）。
5. `cd pd && node scripts/wiki-lint.mjs` で `pd/wiki/health/` の報告を書き直す。`index.md` に載せる新しいページがあれば `node scripts/generate-wiki-index.mjs`。
6. `bash scripts/check.sh` を通す（孤立ページ・不在の出典・旧用語・読めない原典・文字化けを止める。古いページの数は知らせるだけ）。
7. commit し、取り込む commit と確かめ用の URL を示して pjdhiro の許可を得てから、芯（`docs/rules/core.md`）の 7 のとおり develop に取り込む。
8. 確かめ用サーバー（skill `verify`）の `/wiki/` で、直したページが組み直されて出ていることを見る（`scripts/serve.sh` が `pd/wiki/` の変化で Quartz を組み直す）。worktree に `pd/quartz/node_modules` が無ければ /wiki/ は組まれないので、取り込んだあとに 3001（本体の develop）で見る。公開（main）のあとは、Pages の `/project-design-theory/wiki/` でも見る。

## log.md の形

```markdown
## [YYYY-MM-DD] compile | {対象}
- scope: {概念ページ 1・出典ページ 3 など}
- sources: {材料にした正本}
- pages: {作り直した・足したページと、何を変えたか}
```

直す必要が無いと確かめただけのときは `## [YYYY-MM-DD] check | {対象}`、誤りの直しは `fix`。

## 週の作り直し

古いページと、まだ無い出典ページは、週に一度まとめて拾い、一つの別のセッションで作り直す（pjdhiro の決め・2026-11-24・`docs/rules/stance.md` 2-8）。作り直すまで、古いページは週のあいだ残ってよい。正本を直したセッションも、区切るセッションも、wiki を作り直さず、指令も出さない。

- 拾うもの：古いページ（出典が `compiled` 日より後に変わった）と、cs の台帳 `cs/knowledge/raw/manifest.md` で読める原典（`raw-confirmed`・`url-verified`）のうち、出典ノートがあるのに wiki の出典ページがまだ無いもの。`node pd/scripts/wiki-stale-check.mjs --weekly --log <記録の名前>` が並べる（台帳の側は `pd/scripts/wiki-gen-check.mjs`）。何も無ければ何も出ない。worktree なら、develop に揃えてから回す（`corrections-k.md` の K2）。
- いつ・誰が：週のまとめのレビュー（スキル `weekly-review`）の司令塔が、指摘を Issue にまとめたあと、区切る前に回す。自分では直さない。司令塔として別のセッションを始め（`start_session`・`context: "fresh"`・自分の worktree）、下の雛形に一覧を入れて渡す。数が多いときは、分野ごとに分けて出す。pjdhiro が「wiki を作り直して」と言ったときも、同じ形で出す。
- 重ならないための印：`--weekly` は、並べた分を、このセッションが出すものとして本体の checkout の `.cache/wiki-order.json` に書く。24 時間のうちにほかのセッションが回しても、もう出ている分は並ばない。全部出ていれば「出さない」と出るので、何も出さない。二度回すと、自分の印で「もう出ている」と出る（#130・pjdhiro の決め・2026-11-11）。作り直しのセッションが途中で止まったら、その分は 24 時間たつまで出ない。急ぐときは、その行を印から消す。
- 週のあいだの知らせ：正本を直すと、`.claude/hooks/content-compile.sh` がその正本を出典にする wiki のページを一度だけ知らせ、セッションの始めには SessionStart の hook（`.claude/hooks/wiki-session-start.sh`・`.claude/settings.json` に登録）と `bash scripts/session-digest.sh` の終わりが古いページの数を一行で出す。どちらも「週の作り直しで拾う」という知らせで、その場では作り直さない。hook は本体の checkout の版が動くので、hook を直したときは develop に入ってから効く。
- 経緯：2026-11-10 から 11-24 までは、知らせを受けた同じ作業で作り直し、取りこぼしは区切るたびに `--session-end` で並べて別のセッションに出していた（pjdhiro の依頼・2026-11-10。今までの #77 の inbox と `wiki-gen-check` に当たる）。`--session-end` は、今は何もせずに、週の作り直しに移ったことだけを出す。

### 指令の雛形

```
wiki の週の作り直し（<セッションの記録の名前> から）。
.claude/skills/wiki-compile/SKILL.md を読み、その手順で次のページを今の正本から作り直す（未作成は出典ノートから作る）。
<node pd/scripts/wiki-stale-check.mjs --weekly --log … の一覧をそのまま>
- 正本に無いことは足さない。引用は正本の文のまま。直す必要が無いと確かめたページは compiled を今日にする（compiled がもう今日なら checked に今の時刻を書く）。
- 終わったら pd/wiki/log.md に一行足し、node pd/scripts/wiki-stale-check.mjs --list で、渡した一覧が出なくなったこと（--weekly は印を付けるので、確かめには使わない）、bash scripts/check.sh が通ることを見る。
- 取り込む commit と確かめ用の URL を示して pjdhiro の許可を得てから、本体の checkout の develop に取り込んで push する。main へは送らない（公開は pjdhiro が決める）。
- 済んだら、直したページと残したことを短く報告する。
```

### 拾わないもの・台帳

- 出典ページを作らずにおくと決めた原典は、知らせない。作り直す前に、精読ノートが本文を読んだか（前付け・要旨だけでないか）、読んだ写しが `docs/rules/sources.md` §5 の決まり 8 の範囲か、ノートの引用が原文にあるか（WebFetch で読んだノートは、要約を引用の形で書いていることがある。Internet Archive の `_djvu.txt` などの文字の層と照らす）を見る。通らないものは作らず、`pd/wiki-drafts/held-sources.md` に理由を書く。条件が満ちて作ったら、その行を消す（2026-11-10・#111 で外した 26 本の作り直しで、10 本がここに入った）。
- 出典ノートが無い原典（台帳で読めても、まだノートが無いもの）は、知らせない。出典ページの材料は出典ノートで、ノートは cs のレビュー（`docs/cs-review/`）が作る。数だけは `node pd/scripts/wiki-gen-check.mjs --count` と `scripts/check.sh` が出す。
- 台帳は今の形（`source_id`・`domain_id`・`access_status`・`source_title` の表）で読む。#62 で台帳の扱いが変わったら、`wiki-gen-check.mjs` とこの節を合わせる。

## 入れていないもの

- 今までの `wiki-log-append`（commit のあとに log.md へ自動で書き足す）。入れない（pjdhiro の決め・2026-11-10）。log.md は、直したセッションが手順 4 で手で書く。

## 点検（wiki-lint）

点検は `pd/scripts/wiki-lint.mjs`。別のスキルは置かない。WL-1 旧用語・WL-3 古いページ・WL-4 孤立ページ・WL-5 出典のパス・WL-6 `/` 入りのリンク。報告は `pd/wiki/health/`。`--check` は報告を書き換えずに、孤立・不在の出典・旧用語があれば止める（`scripts/check.sh`）。
