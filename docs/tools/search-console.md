# Google Search Console を Claude が触る

検索に出すページを公開したら、Claude が Google Search Console で URL 検査を回し、インデックス登録をリクエストしてよい（pjdhiro 2026-12-13）。

## してよいこと

- pjdhiro の Chrome（Claude in Chrome）で、pjdhiro がすでにサインインしている Search Console を開く。プロパティは `https://uminomae.github.io/`（このサイトはその下にある。`…/project-design-theory/` だけのプロパティは無い）。
- このサイト（`https://uminomae.github.io/project-design-theory/` の下）の公開した URL について、URL 検査を回し、結果を読む。
- 検索に出すと決めたページ（`docs/seo-pages.md` の表で「検索に出す」としたもの）の URL について、インデックス登録をリクエストする。
- カバレッジ・sitemap の状態・検索の表示回数を読んで、報告する。

## しないこと（pjdhiro がする）

- サインイン・パスワード・確認のコードの入力。サインインの画面が出たら止めて、pjdhiro に頼む。
- 設定を変えること：所有者・ユーザーの追加と削除、プロパティの追加と削除、sitemap の削除、URL の削除の申請、通知の設定。
- 工事中（noindex）のページや、このサイトの外の URL のリクエスト。

## 手順

1. main に送り、公開のデプロイが済んで、公開の URL が新しい中身を返すのを確かめる。
2. Search Console の上の検索の欄に URL を入れて、URL 検査を回す。
3. 「インデックス登録をリクエスト」を押す。一日に頼める数には上限があるので、新しく出したページと、大きく直したページに絞る。
4. 結果（登録済み・リクエスト済み・エラー）を、そのページの付箋か報告に書く。

2026-12-13 の時点で、URL 検査は「参照元サイトマップが検出されませんでした」と出る。`project-design-theory/sitemap.xml` をプロパティに出すか（サイトマップの追加）は設定の変更なので、pjdhiro が決める。
