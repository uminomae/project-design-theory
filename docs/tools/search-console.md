# Google Search Console を Claude が触る

検索に出すページを公開したら、Claude が Google Search Console で URL 検査を回し、インデックス登録をリクエストしてよい（pjdhiro 2026-12-13）。

SEO を済ませたページは、main に出したあと、インデックス登録のリクエストまでを一組の作業にする。SEO を済ませた記録（`docs/page-ledger-seo.tsv`）を足すときは、同じ作業でリクエストし、結果を記録に書く（2026-12-17）。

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

## sitemap

プロパティ `https://uminomae.github.io/` に、このサイトの sitemap を四つ送ってある（2026-12-13。pjdhiro が決めた）：`project-design-theory/sitemap.xml`・`project-design-theory/cs/sitemap.xml`・`…/ks/sitemap.xml`・`…/as/sitemap.xml`。sitemap を足すのは、新しい場所が sitemap を持ったときだけ。

送った直後の状態は、どれも「取得できませんでした」だった。ファイルは 200・application/xml で返り、XML として読める（pd は 184 件）。`/pjdhiro/sitemap.xml` は 2025-01-13 から同じ表示のまま。次に Search Console を開いたときに状態を見て、まだ取れていなければ報告する。

2026-12-22 に見ると、送った六つ（上の四つと `/sitemap.xml`・`/pjdhiro/sitemap.xml`）とも「取得できませんでした」のままだった。六つとも 200・application/xml で返り、XML として読める。原因は分かっていない。sitemap が読まれないあいだは、検索に出すと決めたページは一枚ずつインデックス登録をリクエストし、URL 検査で登録を確かめる。

2027-01-01 に見ても、六つとも「取得できませんでした」のままだった。
