# Git と公開

台帳。芯（`core.md` 7 部）にある git の決まりの詳しい形を置く。git を触る前に引く。

この repo は、複数の人がプログラムを開発するための git の使い方をしない。自然言語の文章を、LLM のために管理している個人のプロジェクトで、git は履歴のため。編集者は pjdhiro 一人（pjdhiro 2026-11-07・2026-11-08）。

- **編集したら、`develop` に最速で統合する。** プルリクエストは使わない。worktree は、別のセッションが同時に動くときや、クラウドでスマートフォンから動かすときに便利なので使ってよい。その場合も、作業を worktree の枝に溜めずに、本体の checkout（`~/dev/pd/project-design-theory`）の `develop` へ早く取り込む。最速がどのタイミングかは状況による（ほかのセッションと同じファイルを触っているとき、pjdhiro の判断を待って手が止まっているとき など）。取り込みの段取りを説明して pjdhiro の手を止めない。
- **確かめは、手元のサーバーをブラウザで見るのが基本。** 最速で目視できるから使っている。本体の checkout（develop）を launchd（`com.uminomae.project-design-theory`）が `scripts/serve.sh` で http://localhost:3001/ に常駐させている。直したらすぐ 3001 で見られる状態にしておく：直したら 3001 で開いて確かめ、止まっていたら `launchctl kickstart -k gui/$(id -u)/com.uminomae.project-design-theory` で起こす。
- **公開は、確かめが済んだら `develop` をそのまま `main` へ送る**（`git push origin develop:main`）。別のセッションの途中の commit が develop に入っていても、分けずに全部送る（pjdhiro の承認・2026-11-10・Issue #111 の問い 2）。話の流れで確かめが済んでいれば、いちいち聞かずに送る。判断待ちのページが混ざっているときだけ、送る前にそのページを名指しで聞く（2026-12-16・分かれ道 3）。`bash scripts/check.sh` が落ちている状態では送らない。送る前に `bash scripts/publish-main.sh develop` を走らせ、一緒に出る commit を見る（`.githooks/pre-push` が、これを走らせていない main への push を止める）。その commit が触った公開ページは、`.claude/skills/public-page-review/SKILL.md` の表を通してから送る。
- 名指しで聞いた答えが「そのページは出さない」だったときだけ、自分の commit だけを載せた枝（`bash scripts/pick-to-main.sh`）で main に送る。そうして送ったとき（cs の記録など）は、main に develop に無い commit ができる。送ったあとに、本体の checkout で `git fetch origin`、続けて `git merge origin/main` を単独で回し、develop に戻し入れて push する（`.claude/` が入るならサンドボックスの外で。2026-11-10 までに develop で 4 回行われている）。戻さないと、次の `develop:main` が早送りにならない（2026-11-10）。
- 公開は GitHub Actions（`.github/workflows/pages.yml`）。出すのはサイトのファイルだけ。
- サイトのファイルを直したら、commit の前に `bash scripts/check.sh` を走らせる（旧 repo へのリンク・読み物の内部アンカー・wiki・as と ks のテスト・文字化け）。同じものを `.github/workflows/check.yml` が develop と main で走らせる。何を機械で見て、何を画面で見て、何がまだ無いかは `docs/TESTING.md`。
- commit の文には、何を直したかと、なぜか（決めた見方や決まりを一般にした一行）だけを書く。pjdhiro の発言の原文（pjdhiro「…」）と、それが出た場面は書かない。チャットは Claude との作業で、公開の repo の履歴に残すものとは別（2026-11-28）。`.githooks/commit-msg` が、commit の文に `pjdhiro「` があると止める。
- commit の末尾（trailer の決まりの正本はこの行。CLAUDE.md と `core.md` はここを指す）：`Co-Authored-By: Claude <モデル名> <noreply@anthropic.com>`（例：`Claude Opus 5.5`。書いたモデルの名を入れる。帯の文責のモデル名はこの trailer から数える。名の無い形は `.githooks/commit-msg` が止める・2026-12-18）。`git cherry-pick`・`git rebase`（reword を除く）では commit-msg が動かないので、`.githooks/pre-push` が送る commit の文を同じ決まりで照らして止める（2026-12-18）。`--no-verify` では両方とも動かないので、そこでは自分で確かめる。hook はその checkout の `.githooks` の版で動くので、決まりより前の枝の worktree では古い hook が動く（2026-12-18 に名の無い trailer が一件、develop に入った）。
- 初回だけ `git config core.hooksPath .githooks` を実行して、公開前の点検を有効にする。
