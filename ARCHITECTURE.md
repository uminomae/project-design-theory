# ARCHITECTURE

この repo を、LLM エージェントに入れて使うソフトウェアと見たときの、大きなかたまり（C4 の container）の一覧です。中身の説明は下の正本にあり、ここには写しません。

| container | 何か | 置き場 |
|---|---|---|
| 知識ベース | ページの本体。人と LLM に向けて自然言語で書いたコードの一式 | `pd/knowledge/**/READER-*.md`（正本）・`pd/reader/`・`pd/translations/`・`cs/`・`as/`・`ks/` の公開ページ・`pd/llms.txt`・`pd/pages.json`・`pd/wiki/` |
| 作業の設定 | Claude Code の決まり | `CLAUDE.md`・`AGENTS.md`・`docs/rules/`・`.claude/` |
| ブラウザのアプリ | ページの JavaScript（目次・検索・図・スクリーナー） | `pd/src/*.js`・`pd/src/ui/*.js` |
| 作る・確かめる script | md から HTML を作り、公開の前に確かめるプログラム | `scripts/`・`pd/scripts/`・`.githooks/`・`.github/workflows/` |

## 正本

- 設計図書：[`pd/knowledge/research/site-about/DESIGN-page-kinds.md`](pd/knowledge/research/site-about/DESIGN-page-kinds.md)（container は §3.2、ページの種類は §4、置き先は §9）
- 読み物：[このサイトのページの種類](https://uminomae.github.io/project-design-theory/reader/site-architecture.html)・[このサイトを、C4 モデルで読む：何が何に入り、どこで動くか](https://uminomae.github.io/project-design-theory/reader/site-c4.html)
- ページごとの種類・依存の一覧（機械向け）：[`pd/pages.json`](pd/pages.json)。印の値と意味は [`pd/schema/page-marks.json`](pd/schema/page-marks.json)
