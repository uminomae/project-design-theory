# Git と公開

台帳。芯（`core.md` 7 部）にある git の決まりの詳しい形を置く。git を触る前に引く。

この repo は、複数の人がプログラムを開発するための git の使い方をしない。自然言語の文章を、LLM のために管理している個人のプロジェクトで、git は履歴のため。編集者は pjdhiro 一人（pjdhiro 2026-11-07・2026-11-08）。

- **作業は worktree ごとに進め、一件ずつ確かめて枝に commit する。`develop` へは、セッションを区切るときに、確かめ済みの分を、pjdhiro の許可を得てから一度で取り込む**（2026-12-19。許可は 2026-12-20。区切るときは 2026-12-23）。作業の途中では取り込まず、取り込みの許可も聞かずに、次の一件へ続ける。区切るのがいつかは `session.md`。プルリクエストは使わない。行っては戻る途中の commit は worktree の枝に置き、`develop` に入れない。多くのセッションが同時に書くので、途中の commit を次々に入れると、取り込みのぶつかりと読み物の版番号のずれが増えるため。溜めた分だけぶつかりは大きくなるので、一件の commit は小さく保ち（ページ一枚・決まり一つ・仕組み一つ）、途中でも `bash scripts/sync-develop.sh` で枝を develop の先へ載せ直しておく（これは聞かずにしてよい）。許可を聞くときは、取り込む commit の番号と中身と確かめ用の URL だけを示し、段取りの説明で pjdhiro の手を止めない。手順は下の「取り込みの手順」。
- **確かめは、その worktree の確かめ用 URL で見る：`http://localhost:3001/w/<worktree のフォルダー名>/`**（2026-12-24）。常駐している 3001（`scripts/serve.py`）が、どの worktree もこの形で配る。立てる・止める・立て直すは要らず、番号も変わらず、worktree がある間は開ける。自分の URL は `bash scripts/sync-develop.sh` の終わりに出る。`preview_start` の `site`・3010 からの番号を報告に出さない（アプリは、セッションが 30 分静かだとそのサーバーを止め、立て直すと番号が変わる。前に渡した番号で、別の worktree が開くこともある）。`site` を立てたときは、上の URL へ送るだけのサーバーになる。worktree で作業している間は、締めだけでなく途中の報告にも、その URL を毎回対話に出す（画面の無い作業は判断のページ・Issue・枝の名。2026-12-20）。サーバーの仕組み（`scripts/serve.py`）を直したときは、取り込んだあとに 3001 を起こし直す（次の行）。
- **3001 の `/w/` の付かない URL は、取り込み済みの全体を見る所。** 本体の checkout（develop）を launchd（`com.uminomae.project-design-theory`）が `scripts/serve.sh` で http://localhost:3001/ に常駐させている。取り込んだあとに全体を見るとき・週のまとめのレビューのときに使う。止まっていたら `launchctl kickstart -k gui/$(id -u)/com.uminomae.project-design-theory` で起こす。
- **公開は、確かめが済んだら `develop` をそのまま `main` へ送る**（`git push origin develop:main`）。別のセッションの途中の commit が develop に入っていても、分けずに全部送る（pjdhiro の承認・2026-11-10・Issue #111 の問い 2）。話の流れで確かめが済んでいれば、いちいち聞かずに送る。工事中のページ（「🚧 工事中」の印と noindex が付いたもの）は、新しいページでも、聞かずに main へ出してよい（2026-12-30）。判断待ちのページが混ざっているときだけ、送る前にそのページを名指しで聞く（2026-12-16・分かれ道 3）。`bash scripts/check.sh` が落ちている状態では送らない。送る前に `bash scripts/publish-main.sh develop` を走らせ、一緒に出る commit を見る（`.githooks/pre-push` が、これを走らせていない main への push を止める）。その commit が触った公開ページは、`.claude/skills/public-page-review/SKILL.md` の表を通してから送る。
- 名指しで聞いた答えが「そのページは出さない」だったときだけ、自分の commit だけを載せた枝（`bash scripts/pick-to-main.sh`）で main に送る。そうして送ったとき（cs の記録など）は、main に develop に無い commit ができる。送ったあとに、本体の checkout で `git fetch origin`、続けて `git merge origin/main` を単独で回し、develop に戻し入れて push する（`.claude/` が入るならサンドボックスの外で。2026-11-10 までに develop で 4 回行われている）。戻さないと、次の `develop:main` が早送りにならない（2026-11-10）。
- 公開は GitHub Actions（`.github/workflows/pages.yml`）。出すのはサイトのファイルだけ。
- サイトのファイルを直したら、commit の前に `bash scripts/check.sh` を走らせる（旧 repo へのリンク・読み物の内部アンカー・wiki・as と ks のテスト・文字化け）。同じものを `.github/workflows/check.yml` が develop と main で走らせる。何を機械で見て、何を画面で見て、何がまだ無いかは `docs/TESTING.md`。
- commit の文には、何を直したかと、なぜか（決めた見方や決まりを一般にした一行）だけを書く。pjdhiro の発言の原文（pjdhiro「…」）と、それが出た場面は書かない。チャットは Claude との作業で、公開の repo の履歴に残すものとは別（2026-11-28）。`.githooks/commit-msg` が、commit の文に `pjdhiro「` があると止める。
- commit の末尾（trailer の決まりの正本はこの行。CLAUDE.md と `core.md` はここを指す）：`Co-Authored-By: Claude <モデル名> <noreply@anthropic.com>`（例：`Claude Opus 5.6`。書いたモデルの名を入れる。途中でモデルが替わったら、その commit を書いたモデルの名にする。帯の文責のモデル名はこの trailer から数える。名の無い形は `.githooks/commit-msg` が止める・2026-12-18）。`git cherry-pick`・`git rebase`（reword を除く）では commit-msg が動かないので、`.githooks/pre-push` が送る commit の文を同じ決まりで照らして止める（2026-12-18）。`--no-verify` では両方とも動かないので、そこでは自分で確かめる。hook はその checkout の `.githooks` の版で動くので、決まりより前の枝の worktree では古い hook が動く（2026-12-18 に名の無い trailer が一件、develop に入った）。
- 初回だけ `git config core.hooksPath .githooks` を実行して、公開前の点検を有効にする。

## 取り込みの手順（セッションを区切るときに、確かめ済みの分を develop へ・2026-12-19・2026-12-23）

1. その worktree の確かめ用サーバーで、pjdhiro か Claude が確かめを済ませる。済むまでは枝に commit してよい。
   - pjdhiro が区切ると言ったら（区切りの見分けは `session.md`。言われるまでは許可も聞かない。2026-12-24）、取り込む commit の番号と中身と確かめ用の URL を示し、pjdhiro の許可を得る（2026-12-20）。許可が出るまで 5 の早送りをしない。許可のあとに 2・3 で commit が変わったら、番号を言い直す。
2. `bash scripts/sync-develop.sh` を単独の呼び出しで回す。枝の commit を、今の `develop` の先へ載せ直す（`git rebase develop`）。ぶつかったら戻して止まり、ぶつかったファイルを出す。
3. 2 で載せ直してレビューの台帳の番号がずれたと知らせが出たら、先に `python3 -I pd/scripts/review_log.py relink` で付け替える（替えられない行が残ったら、差分を見て手で直す。2026-12-22）。続けて、生成物を `develop` の上で作り直す。commit の数や、ほかのページの中身で決まるものは、枝で組んだままだと `develop` でずれる（読み物の版番号は、正本とテンプレートに触れた commit の数）。触ったものに合わせて回す：読み物は `cd pd && python3 scripts/build-reader-lp.py`（版番号・帯・サイト内検索の索引）、ページの部品表は `python3 scripts/build-pages-json.py`。wiki の作り直しは週に一度で、ここでは回さない。出来上がりに差分が出たら、生成物だけの commit にする。2 でぶつかったのが生成物だけなら、枝からその生成の commit を外して載せ直し、ここで作り直す。
4. `bash scripts/check.sh` をログに落として回し、終了コードを見る（`corrections-k.md` の K1）。2・3 のあとも中身が前に通ったときと同じなら省いてよい（見分け方は skill `publish` の 2）。落ちたら直してから 2 へ戻る。
5. 本体の `develop` を枝へ早送りする：`git -C ~/dev/pd/project-design-theory merge --ff-only <枝>` を単独の呼び出しで回す（`.claude/` を含むならサンドボックスの外で）。早送りにならないのは、2 のあとにほかのセッションが入れたため。2 から回し直す。
6. `git push origin develop` を単独の呼び出しで回す。
7. 取り込んだ commit の番号と、確かめた URL を伝える。main へ送るのは skill `publish`（手順は変わらない）。
