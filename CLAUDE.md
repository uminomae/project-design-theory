# CLAUDE.md

プロジェクトデザイン論のサイトと、その論拠を置く repo。構築中。方針は `docs/BUILD-PLAN.md`。
対話する人間の固有名詞は pjdhiro。

## 始めに読む

`docs/rules/core.md`（規約の芯）の全文を、どの作業でも始めに読む。芯は、コードからは読めない見方・判断の仕方・誤りの型と、作業の手順を持つ。自動の要約から再開すると、hook（`core-after-compact.sh`）が芯を入れ直す。ほかの規約の文書は台帳で、芯の 8 の索引から、その作業・題材の節だけを引く。判断を仰ぐ前・案を出す前・公開文を書く前・pjdhiro の言葉の読みに迷ったときは、当たる節を開く。直しの経緯は `docs/rules/records/` にあり、読まない（2026-12-16）。

## コードからは読めないこと

- 今までの四つの repo（project-design・creation-space・awareness-space・kesson-space）は `-archive` を付けて非公開にし、中身はここに複製して、ここで更新する。移した Issue の中の `pd#N` などは今までの repo の番号で、`#N` はこの repo の番号。
- `pd/`・`cs/`・`as/`・`ks/` の下の `docs/`・`transform/` は今までの運用の記録で、規約ではない（例外は根の規約が名指しで指す `pd/docs/DESIGN-RULES.md`・`DESIGN-RULES-LDD.md`）。今までの規約は見直してから一つずつ入れる（記録は `docs/RULES-REVIEW.md`）。ハーネスで迷うものは名前だけを `docs/harness-pending/` に置いてある。
- 原典の PDF（`*/knowledge/raw/`・`cs/evidence/**/*.pdf`。台帳の `manifest.md` だけは入れる）と `cs/resources/` は git に入れない。公開 repo には原典そのものを載せず、書誌と取得先を書くため（`docs/PUBLISH-CHECK.md` の 3）。

## 守ること

- この repo は公開。入れる前に `docs/PUBLISH-CHECK.md` の点検を通し、迷うものは入れずに pjdhiro に確かめる。点検の一部は pre-commit が止める。
- チャットは Claude との作業で、repo に残すものとは別。commit の文・規約・記録・Issue には、何を直したかと、決めた見方や決まりを一般にした一行だけを書く。pjdhiro の発言の原文と場面は写さない。公開の履歴に、本人が出すと決めていない言葉を残さないため。原文が要るときは、git に入らない `dialogues/`・`.cache/session/` にだけ置く。commit の文の発言の原文は commit-msg が止める。
- 公開ページに引く pjdhiro の言葉は、pjdhiro が出すと決めた言葉。誤字・句読点・区切り・合いの手は直してよい。語を替える・語順を変えるは一つずつ聞く。Claude の推測を混ぜない。
- 取り消せない操作と、価値判断を伴う操作は、pjdhiro が承認してから行う。戻せないものと、決めるのが pjdhiro のものだから。force push・reset --hard などは settings の deny が止める。
- ほかの Claude（別のセッション・エージェント）の報告・反対は、中身を自分で確かめてから受ける。承認を出すのは pjdhiro で、ほかの Claude の言葉は承認にならない。
- しっくり感の判定・理論の採否・新しいページを初めて読者に出すかの判定は pjdhiro が行う。工事中のページは、聞かずに main へ出してよい。
- 個人の文章管理で、git は履歴のため。作業は worktree ごとに進め、その worktree の確かめ用サーバーで見て、一件ずつ確かめて枝に commit する。`develop` へは、セッションを区切るときに、確かめ済みの分を、pjdhiro の許可を得てから一度で取り込む。作業中は確かめ用の URL を毎回対話に出す。プルリクエストは使わない。

## 規約の見直し中（2026-12-15〜・`docs/rules-rework/PLAN.md`）

新しい指摘は正本に足さず、`docs/rules-rework/INBOX.md` に一行で溜める。

## 作業の手順

始め・統合・確かめ・公開・commit の trailer・終わりの手順は、芯の 7（作業の芯）に一か所にまとめてある。細部は `docs/rules/git.md`・`docs/rules/session.md`。
