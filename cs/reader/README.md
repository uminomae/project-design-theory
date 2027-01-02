# reader/ — テーマ解説ページ（生成物）

**このディレクトリ内の HTML は生成物。直接編集禁止。**

> **新規 READER を作る／既存を大きく更新するときは、まず生成レシピ正本を読む: [`transform/reader/reader-recipe.md`](../transform/reader/reader-recipe.md)**（page_type・固定パイプライン・オプションメニュー・不変条件・frontmatter スケルトン）。本 README はビルド手順とデザイン制約の詳細。

| ページ | 正本（編集はこちら） |
|---|---|
| `wave-vortex.html` | `evidence/themes/TH-001-wave-vortex-ontology/READER-wave-vortex.md` |
| `research-history.html` | `evidence/themes/TH-002-research-history/READER-research-history.md`（調査の経緯。随時更新） |
| `creative-drivers.html` | `evidence/themes/TH-003-creative-drivers/READER-creative-drivers.md`（創造の駆動源は何？。工事中・noindex。トップからのリンクは、中身が入るまで置かない） |
| `wave-vortex-en.html`・`research-history-en.html`・`creative-drivers-en.html`（英語版。noindex） | 日本語版の正本と同じフォルダーの `READER-<名>-en.md`（#296）。日本語版を直したら、英語の正本も合わせて直す |
| `five-stages.html`・`five-stages-en.html`（創造の5段階の現在の定義） | `knowledge/schema/five-stages.md`（英語は `knowledge/schema/five-stages.en.md`）。生成は `python3 scripts/build-five-stages.py`。正本から載せる部分と英語の写しの直し方は、スクリプトの頭の説明。`scripts/check.sh` が `--check` で、生成し直しと英語の写しの古さを見る |

READER の正本から作るページ（五段階の定義のページの外）の表は `scripts/build-reader-th.py` の `PAGES`。題・説明・見出し・バナー・足元の文は、正本の front matter の `page:` に書く（テンプレート `scripts/reader-th-template.html` の `PAGE_` の差し込み口に入る）。足すときは、`PAGES` に一行足し、正本に `page:` を書く。

## このページが何か

`wave-vortex.html` は **TH-001 wave-vortex-ontology（波間の渦）調査の万人向け解説ページ（草稿）**。
調査の進行（#72。今までは cs#258 / cs#259）に合わせて正本 MD が更新され、本ページはそれに追随する。
随時更新中（ベータ版）で、検索に出す（2026-10-23 に noindex を外した・#59。2026-12-03 に題の「（調査中の草稿）」を外し、帯を随時更新中の印にそろえた）。
トップの `<noscript>`・`sitemap.xml`・`llms.txt` からのリンクは `node scripts/generate-static-nav.mjs` が自動で張る（noindex のページは sitemap・llms.txt に載らない）。

## 更新手順

1. 正本の READER (MD) を編集する
2. 再生成: `python3 scripts/build-reader-th.py`（全ページ。一つだけは `--page research-history` など）
3. ローカル確認: `bash server.sh 3002` → http://127.0.0.1:3002/reader/wave-vortex.html

テスト用に別ファイルを指定できる:

```bash
python3 scripts/build-reader-th.py --src "$TMPDIR/fixture.md" --out "$TMPDIR/out.html"
```

## デザイン制約（必須）

生成ページは cs の VI を継承する（`dashboard.html` 方式。WebGL なし）:

- `src/styles/tokens.css` の CSS 変数のみで配色（生 `rgba(数値)` 直書き禁止）
- cosmic ambient 背景（radial-gradient）
- 見出し・カード・目次は `reader-heading` / `reader-card` / `reader-toc` クラス
  （テンプレート `scripts/reader-th-template.html` 内で定義）
- 信頼度バッジ: `.badge-p` 実証済み / `.badge-m` 解釈 / `.badge-s` 推測
