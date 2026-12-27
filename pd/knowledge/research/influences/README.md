# 影響を受けた論

正本は `READER-influences.md`（英語版は `READER-influences-en.md`）。生成は `pd/scripts/build-reader-lp.py`（ひな形 `pd/scripts/reader-influences-template.html`・`-en-template.html`）→ `pd/reader/influences.html`・`influences-en.html`。工事中（noindex）。

- 影響を受けた心理学・経営学・哲学の三枚を、2026-12-26 に一枚にまとめ、文学を足した。前の URL（`influences-psychology`・`-psychology-en`・`-management`）は転送のページ。見出しの言葉は変えない（ほかのページが見出しへリンクしている）。
- 足し方：章は「## 分野：細かい分野」、項目は「### 名前 — 論・本」。その下に、短い説明・pjdhiro の印象・書誌の順に置く。絞り込みのボタンとカードは `pd/src/entry-filter.js` が見出しから作るので、ほかに登録する所は無い。
- pjdhiro の印象は、本人が出すと決めた言葉だけを入れる。それまでは工事中とし、公開ページに既にある言葉だけを引く。
- pjdhiro が読んだ版は、確かめるまで書かない。
- 心理学の出典の控え：`../influences-psychology/LINKS-sources-20261112.md`。
- 前の二枚が受けたレビュー（まとめたページ全体はまだ受けていないので、`pd/content/reviews.json` からは外した）：経営学は ChatGPT（GPT-6.2 Astra）2026-12-02・`2361ba5af`、直しの分を ChatGPT（GPT-6.2 Sol）2026-12-21・`85816ef78`。心理学は ChatGPT（GPT-6.2 Astra）2026-12-02・`eb09e8883`、直しの分を 2026-12-14・`13860dd2c`。
