---
name: verify
description: 直したページを、その worktree の確かめ用サーバー（preview_start の site・空き番号）で実際に開いて確かめ、画面と URL を見せる手順。PC の幅と 375px で見て、壊れるはずの所を一つ試し、コンソールの誤りを読む。公開ページ・画面の部品・図・スクリプトを直したあと、develop へ取り込む前、「確かめて」「画面で見て」のときに使う。読む点検の表（public-page-review）とは別で、両方を通す。
---

# 画面で確かめる

作業は worktree ごとに進め、その worktree の確かめ用サーバーで確かめる。確かめが済んだ一件だけを、pjdhiro の許可を得てから develop へ一度で取り込む（`docs/rules/git.md`・2026-12-19。許可は 2026-12-20）。worktree で作業している間は、途中の報告にも、この worktree の URL を毎回対話に出す。3001（本体の develop を launchd が常駐させたもの）は、取り込み済みの全体を見る所で、worktree の直しは取り込むまで出ない。

## 手順

1. アプリの preview_start で `.claude/launch.json` の `site` を立てる（Bash でサーバーを立てない）。番号は 3010 から空いているものを取る。答えの `port` と、ログ（preview_logs）の「確かめ用 URL：」の行が、この worktree の URL。
2. ログの `repo:` の行が、この worktree のパスかを見る（別の worktree のサーバーを見て読み違えない。芯 4 の K3）。
3. アプリのブラウザ（built-in browser）で、触ったページをその URL の下のパスで開く。
4. コンソールの誤り（read_console_messages の誤りだけ）と、読み込みに失敗した通信を見る。
5. PC の幅で見る。直した所が一目で分かる画面を撮る。
6. 375px で見る（resize_window の mobile）。表の横送り・はみ出し・押せる所の大きさを見る。終わったら幅を戻す。
7. 壊れるはずの所を一つ試す。たとえば、直したリンクのアンカーが無い所へ飛ばないか、開いた小窓が Esc と Tab で閉じ・止まるか、図の操作のあとに部品が置き去りにならないか。
8. 見たページの URL（確かめ用サーバーのもの。締めだけでなく途中の報告にも毎回付ける）と、撮った画面と、試して分かったことを伝える。見られなかったものは、見られなかったと書く。pjdhiro に見てもらうときも、その URL を渡す。

## 迷いやすい所

- 取り込んだあとに全体を見るときは http://localhost:3001/。止まっていたら `launchctl kickstart -k gui/$(id -u)/com.uminomae.project-design-theory` で起こす（サンドボックスの外で）。
- worktree に `pd/quartz/node_modules` が無ければ、確かめ用サーバーは /wiki/ を組まない。wiki は取り込んだあとに 3001 で見る。
- 画面の部品は `pd/docs/DESIGN-RULES.md` の部品を使っているかも、あわせて見る（芯 4 の K3）。
- 判断のページ（アーティファクト）はサーバーではない。試しの一件で保存できるかを確かめる（芯 4 の K3）。
- この手順も指示なので、飛ばせてしまう。飛ばしたときは、飛ばしたと伝える。
