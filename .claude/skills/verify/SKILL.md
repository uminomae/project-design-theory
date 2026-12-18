---
name: verify
description: 直したページを、手元のサーバー http://localhost:3001/ で実際に開いて確かめ、画面を見せる手順。PC の幅と 375px で見て、壊れるはずの所を一つ試し、コンソールの誤りを読む。公開ページ・画面の部品・図・スクリプトを直したあと、commit を develop に入れたとき、「確かめて」「画面で見て」のときに使う。読む点検の表（public-page-review）とは別で、両方を通す。
---

# 画面で確かめる

3001 は、本体の checkout の develop を launchd（`com.uminomae.project-design-theory`）が `scripts/serve.sh` で常駐させたもの。worktree の直しは、develop に入れるまで 3001 には出ない（`docs/rules/git.md`）。

## 手順

1. 直しを develop に入れる（worktree なら本体の develop へ取り込む）。
2. 3001 が動いているかを見る。止まっていたら `launchctl kickstart -k gui/$(id -u)/com.uminomae.project-design-theory` で起こす（サンドボックスの外で）。
3. アプリのブラウザ（built-in browser）で、触ったページを http://localhost:3001/ の下のパスで開く。
4. コンソールの誤り（read_console_messages の誤りだけ）と、読み込みに失敗した通信を見る。
5. PC の幅で見る。直した所が一目で分かる画面を撮る。
6. 375px で見る（resize_window の mobile）。表の横送り・はみ出し・押せる所の大きさを見る。終わったら幅を戻す。
7. 壊れるはずの所を一つ試す。たとえば、直したリンクのアンカーが無い所へ飛ばないか、開いた小窓が Esc と Tab で閉じ・止まるか、図の操作のあとに部品が置き去りにならないか。
8. 見たページの URL と、撮った画面と、試して分かったことを伝える。見られなかったものは、見られなかったと書く。

## 迷いやすい所

- 画面の部品は `pd/docs/DESIGN-RULES.md` の部品を使っているかも、あわせて見る（芯 4 の K3）。
- 判断のページ（アーティファクト）は 3001 ではない。試しの一件で保存できるかを確かめる（芯 4 の K3）。
- この手順も指示なので、飛ばせてしまう。飛ばしたときは、飛ばしたと伝える。
