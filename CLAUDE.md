# CLAUDE.md

プロジェクトデザイン論のサイトと、その論拠を置く repo。構築中。方針は `docs/BUILD-PLAN.md`。
対話する人間の固有名詞は **pjdhiro**。

## 始めに読む

**`docs/rules/core.md`（規約の芯）の全文を、どの作業でも始めに読む。** 自動の要約から再開したら、読み直す。ほかの規約の文書は台帳で、芯の 8 の索引から、その作業・題材の節だけを引く。引くのをためらわない（判断を仰ぐ前・案を出す前・公開文を書く前・pjdhiro の言葉の読みに迷ったときは、当たる節を必ず開く）。直しの経緯は `docs/rules/records/` にあり、読まない（2026-12-16）。

## 置き場

| 場所 | 中身 |
|---|---|
| `pd/` | プロジェクトデザイン論。サイト・読み物・knowledge・wiki |
| `cs/`・`as/`・`ks/` | 創造とは・意識とは・欠損駆動思考 |
| 根の `docs/`・`scripts/`・`.githooks/`・`.github/` | repo 全体の方針・規約（`docs/rules/`）・公開前の点検・公開の手順・進行中の大きな作業の計画 |
| `redirects/` | 今までの URL を今の場所へ送る転送ページの雛形 |

今までの四つの repo（project-design・creation-space・awareness-space・kesson-space）は `-archive` を付けて非公開にし、中身はここに複製して、ここで更新する。移した Issue の中の `pd#N` などは今までの repo の番号で、`#N` はこの repo の番号。`pd/`・`cs/`・`as/`・`ks/` の下の `docs/`・`transform/` は今までの運用の記録で、規約ではない（例外は根の規約が名指しで指す `pd/docs/DESIGN-RULES.md`・`DESIGN-RULES-LDD.md`）。今までの規約は見直してから一つずつ入れる（記録は `docs/RULES-REVIEW.md`）。ハーネスで迷うものは名前だけを `docs/harness-pending/` に置いてある。

公開は `.github/workflows/pages.yml`。原典の PDF（`*/knowledge/raw/`・`cs/evidence/**/*.pdf`。台帳の `manifest.md` だけは入れる）と `cs/resources/` は git に入れない。大きくなりそうなものは、入れる前に `.gitignore` を考える。

## 絶対原則

- **この repo は公開**。入れる前に `docs/PUBLISH-CHECK.md` の点検を通す。迷うものは入れずに pjdhiro に確かめる。
- **チャットは Claude との作業で、repo に残すものとは別**。commit の文・規約・記録・Issue には、何を直したかと、決めた見方や決まりを一般にした一行だけを書く。pjdhiro の発言の原文と場面は写さない。原文が要るときは、git に入らない `dialogues/`・`.cache/session/` にだけ置く。
- **公開ページに引く pjdhiro の言葉は、pjdhiro が出すと決めた言葉**。誤字・句読点・区切り・合いの手は直してよい。語を替える・語順を変えるは一つずつ聞く。Claude の推測を混ぜない。
- **取り消せない操作、価値判断を伴う操作は pjdhiro の明示的承認なしに実行しない**。
- **しっくり感の判定・理論の採否・新しいページを初めて読者に出すかの判定は pjdhiro が行う**。

## 規約の見直し中（2026-12-15〜・`docs/rules-rework/PLAN.md`）

新しい指摘は正本に足さず、`docs/rules-rework/INBOX.md` に一行で溜める。

## セッションの記録

- 本体の checkout の `.cache/session/` に `log-YYYYMMDD-<話題>.md` を書く。書き方は `docs/rules/session.md`。
- 作業を始める前に `bash scripts/session-digest.sh`。worktree では続けて `bash scripts/sync-develop.sh` を単独で回す。
- 区切るときと閉じる前は、`docs/rules/session.md` の「セッションの終わりに」の手順を行う。司令塔のセッションは付箋帳を見張る（`docs/tools/fusen-cho.md`）。

## Git

個人の文章管理で、git は履歴のため。細部は `docs/rules/git.md`。

- 編集したら `develop` に最速で統合する。プルリクエストは使わない。
- 確かめは http://localhost:3001/ をブラウザで見る。
- 公開は、確かめが済んだら `develop` をそのまま `main` へ送る。送る前に `bash scripts/check.sh` と `bash scripts/publish-main.sh develop`。
- commit の末尾：`Co-Authored-By: Claude <モデル名> <noreply@anthropic.com>`（例：`Claude Opus 5.5`。書いたモデルの名を入れる。帯の文責のモデル名はこれから数える）
