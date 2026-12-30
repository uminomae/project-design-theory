---
name: publish
description: develop を main へ送ってサイトに公開する手順。check.sh・publish-main.sh・公開ページの点検の表・判断待ちのページの名指し・push までを順に回す。「main へ送って」「公開して」「出して」のとき、また作業が済んで確かめも済み、流れで公開が明らかなときに使う。
---

# main へ送る（公開）

決まりの正本は `docs/rules/git.md`。ここは順番だけを置く。芯の分かれ道 2・3：流れで明らかなら聞かずに送る。聞くのは、判断待ちのページが混ざっているときだけ。

## 手順

1. 自分の直しが develop に入っているかを見る。worktree なら、セッションを区切るときに、確かめ済みの分を、commit の番号と中身と確かめ用の URL を示して pjdhiro の許可を得てから、`git.md` の「取り込みの手順」で本体の checkout の develop へ取り込み、push してある（許可は 2026-12-20）。
2. `bash scripts/check.sh` を回す。ただし、送る develop の中身が前に通ったときと同じなら省く（2026-12-22）。見分け方：取り込みの手順で check.sh を通した worktree で、`cut -d' ' -f1 "$(git rev-parse --git-dir)/CHECK_PASSED"`（通った中身の番号）と `git rev-parse 'develop^{tree}'` が同じ。番号が違う・印が無い・commit していない直しを残したまま回していたときは、回す。一つでも落ちていたら送らない。落ちたのが自分の直しと関わらない検査でも、送らずに pjdhiro に伝える。時間がかかる（手元で一分ほど）ので、裏で回してよい。
3. `bash scripts/publish-main.sh develop` を単独の呼び出しで回し、一緒に main へ出る commit を見る。この印が無いと、pre-push が main への push を止める（印は 30 分で切れる）。
4. 出る commit が触った公開ページを、点検の表（`.claude/skills/public-page-review/SKILL.md`）で通す。あわせて、3 の出力の「LLM に伝えること」を読み、直しで変わった見方・読み手・位置づけ・使い方が、LLM 向けの所（頭の LLM 向けの案内・機械可読要約・「LLM への申し送り事項」の畳み・巻末の「AI がこのページを使うとき」・llms の行と問いの節）に入っているかを、開いて確かめる。← の付いたページは、送る前に直すか、直さなくてよい理由を報告に書く（pjdhiro 2026-12-20。毎回の指摘だったので手順に入れた）。
5. 出る commit に、pjdhiro の判断を待っているページ（新しいページを初めて読者に出すか、を聞いているもの）が混ざっていれば、そのページを名指しで聞く。工事中のページ（「🚧 工事中」の印と noindex）は、初めて出るものでも聞かずに出してよい（2026-12-30）。「出さない」と答えがあったときだけ、`bash scripts/pick-to-main.sh` で自分の commit だけを送る（あとで develop に戻し入れる。`git.md`）。
6. 混ざっていなければ、`git push origin develop:main` を単独の呼び出しで、サンドボックスの外で回す。終了コードを隠さない。
7. 送った commit の番号と、出たページを、URL を添えて伝える。

## しないこと

- `--no-verify` で pre-push を飛ばさない（deny が止める）。
- 送る commit を、手で数えた番号で書かない。直前に `git log -1 --format=%h origin/main` で確かめた番号で書く。
