# このサイトの歩み

正本は二つ。`READER-site-history.md`（11-07〜12-06 の一か月・ひな形 `pd/scripts/reader-site-history-template.html` → `pd/reader/site-history.html`）と `READER-site-history-2.md`（12-07 から・更新中・ひな形 `pd/scripts/reader-site-history-2-template.html` → `pd/reader/site-history-2.html`）。生成は `pd/scripts/build-reader-lp.py`。工事中（noindex・`creativeWorkStatus: Draft`）・日本語だけ。

## 起点

付箋 i20261214131453jxb。2026-11-07 に四つのサイトを一つにまとめてからの作業を、出来事と量で短くたどる記録。形（独立の読み物）・題・日本語だけ・図はページ数だけ・期間（11-07〜12-17）・置き場（ノート集に並べ、about と「一年」のページから指す）・前史（冒頭と短い章一つ）は pjdhiro が判断のページで決めた（2026-12-17）。短い文だけで組み、細かな材料は出さない（同じ日）。11-07〜12-06 と 12-07〜（更新中）の二つのページに分けた（同じ日）。

## 数の出し方（2026-12-17）

- commit：`TZ=Asia/Tokyo git log --date=format-local:%Y-%m-%d` で日ごとに数えた。11-07〜12-06 が 4,482、12-07〜12-17 が 1,476（merge を含む）。
- ページ数：各日の終わりの origin/develop で `git ls-tree -r pd/reader/` の html（archive を除く）と、11-30 からは `pd/translations/` の 28 本を足した。
- 前史の出所：cs の 30 分野の記録（`cs/evidence/investigation/README.md`）のモデル名 claude-opus-4-6、`pd/knowledge/schema/evidence-metadata.md` の claude-opus-4-5、`../two-axis-closure/README.md` の 2026-07-04 の行（文責は Fable5）。
