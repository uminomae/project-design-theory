# Falling を、「〇〇な Falling」に読み分ける

正本は `READER-falling-names.md`。生成は `pd/scripts/build-reader-lp.py`（ひな形 `pd/scripts/reader-falling-names-template.html`）→ `pd/reader/falling-names.html`。種類はアダプタ。工事中（noindex）。

- 形は `leadership-names/`（一つの語を名前で読み分けるアダプタ）にならう。
- 狙いは、概念ごとのメソッドを、そのつど人が判断しなくても決められる目安を作ること。
- 三つの名は暫定で、もれも重なりもある。文法と対象未分化は、ほぼ同じものを指しているかもしれない。
- 「厳密な Falling」の判定は、ユニティブの段階を見分けられる人の作業。LLM は付けない。
- 語の定義・来歴は `falling/` に置き、ここに写さない。クラスごとに見た表は `falling/RANGE-falling-methods.md`。
