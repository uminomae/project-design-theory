---
name: public-page-review
description: 公開ページ（読み物・四つの入口・wiki・cs/as/ks の記録の窓・公開する PDF）を作る・直すたびに、commit の前と main に送る前に必ず通す点検の表。これまでに公開ページで起きた誤りと直し（commit 履歴・Issue の記録）から項目を溜めてある。公開ページを作った・直した、「公開前に見て」「レビューして」と言われた、fix の commit を書いた、pjdhiro に公開ページの誤りを指摘されたときに使う。直しや指摘は、規約の見直しのあいだ docs/rules-rework/INBOX.md に一行で書く。
---

# 公開ページの点検

目的は、これまで公開ページで実際に起きた誤りを、読者に出る前に見つけて直すこと。項目は `docs/rules/page-review/` にあり、触ったものに当たる所だけを読む。全部は読まない。

## 読む所

| 触ったもの | 読むファイル |
|---|---|
| どの公開ページでも（§1 機械・§2 載せてはいけないもの） | `docs/rules/page-review/always.md` |
| 文（§3 中身） | `docs/rules/page-review/content.md` の当たる見出し：どの直しでも／新しいページ・組み直し・HOME／pjdhiro の言葉／出典・原典／数学・物理 |
| リンク・ページの置き場（§4） | `docs/rules/page-review/links.md` |
| 見た目・動き（§5 画面） | `docs/rules/page-review/screen.md` の当たる見出し：どの画面でも／英語／目次・小窓などの部品／動く図・背景 |
| 題・要約・日付（§6 ページの外側） | `docs/rules/page-review/outside.md` |

各項目には、何を見るかだけが書いてある。起きた日・commit・場面は `docs/rules/records/public-page-review-history.md` に、項目の番号で置いてある。条件や例外の理由を確かめるときだけ、その番号の行を引く。

## いつ使うか

1. 公開ページ（`pd/reader/`・`pd/index.html`・`pd/wiki/`・`cs/`・`as/`・`ks/` の公開する部分・公開する PDF）を作った・直したとき。commit の前。
2. main へ送る前（`bash scripts/publish-main.sh develop` で一緒に出る commit を見たあと、その commit が触った公開ページに）。
3. pjdhiro に公開ページの誤りを指摘されたとき、fix の commit を書いたとき：直したうえで、下の「表を育てる」を行う。

念入りなレビュー（`docs/rules/review.md`）や週のレビュー（skill `weekly-review`）を回すときも、この表は回す。公開してはいけない語・パス・鍵の混入は `docs/PUBLISH-CHECK.md` の側で、pre-commit が見る。

## commit までの順

`.githooks/pre-commit` が、公開ページを含む commit を、表を通した印が無ければ止める。

1. `git add` のあと、`bash scripts/public-page-review.sh`：公開ページ・見る節・直し残しの知らせ（前の題や章題がほかのページに残っている、LLM 向けの所が前のまま）を出す。
2. 当たる項目と知らせを見て、直す。知らせは候補なので、わざと残すもの（引用・発言など）はそのままでよい。
3. 直したら `git add` し、`bash scripts/check.sh` を通し、`bash scripts/public-page-review.sh --done` で印を置いて commit する。

印は、今の index の中身と 60 分以内の check.sh に結び付いている。印のあとに中身を変えたら 3 からやり直す。印が確かめるのは「走らせた」ことだけなので、表を見ずに `--done` を走らせない。止まらない場合（クラウドのセッションの commit など）は `docs/PUBLISH-CHECK.md`「ここは仕組みで止まらない」。

## 終わりに

- 判断が要るもの（理論の採否・言い方の選び・見た目の案）は、直さずに pjdhiro に聞く。見た目は見本を画面で並べて見せる（stance 2-7）。
- セッションの記録に「公開ページの点検：通した節・当たった行」を一行書く。
- develop への取り込みは `docs/rules/git.md`「取り込みの手順」。

## 表を育てる

1. 規約の見直しのあいだ（2026-12-15〜）、誤りや指摘は `docs/rules-rework/INBOX.md` に一行で書く。見直しの後は、当たる見出しに項目を足すか、既にある項目に溶かす。項目には何を見るかだけを一、二文で書き、起きた commit と場面は記録の同じ番号の行に書く。番号は振り直さず、節の最後の番号の次を使う。
2. 同じ誤りが二度目なら、項目を足すのでなく、機械で止める・知らせる形（`scripts/check.sh`・`check-public-notices.mjs`・`check-leftovers.py`）に移せないかを見る。移したら `always.md` に書き、項目には「機械が見る」と書く。
3. 履歴から拾い直すとき（週のまとめのレビューなど）は、`git log --no-merges --pretty='%h %s' 15a34f1..develop | grep -E '^[0-9a-f]+ fix'` で、前に見た所から先の fix の commit を読む。公開ページに当たるものを拾い、この命令の始まりの commit を進める（前に見た所：2026-11-12 に `15a34f1` まで）。
4. 公開ページに関わらない直し（規約・道具・記録の形だけ）は足さない。それは `corrections.md`・`docs/TESTING.md` の側。

更新の記録は `docs/rules/records/public-page-review-updates.md`。
