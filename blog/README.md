# blog/ — ブログ

GitHub Pages で出す静的なページの置き場。build は無く、置いた HTML がそのまま出る。記事は毎回 Claude が書く。

公開の URL は `https://uminomae.github.io/project-design-theory/blog/`。手元では `http://localhost:3001/blog/`（worktree では `.claude/launch.json` のポート）。

ブログの名前は「pjdhiro blog」。一覧の題・上の帯・足・`<title>`・og・一覧のサムネイルで同じ名前を使う（2026-12-01）。

## 置き場

| 場所 | 中身 |
|---|---|
| `index.html` | 記事の一覧。カードは手で書かない。記事の頭の meta から `scripts/blog-index.py` が作り直す。絞り込み（タグ・語・日付の並べ替え）は `design-system/list.js` が受け持つ |
| `posts/YYYY-MM-DD-<短い英語名>.html` | 記事一本につき一枚 |
| `assets/thumbs/YYYY-MM-DD-<短い英語名>.png`（か `.jpg`） | カードと og:image のサムネイル（一枚で両方に使う）。1200×630。`blog.png` は一覧のページ（ブログ全体）の一枚 |
| `_thumbs-src/<名前>.svg` | Claude が描いたサムネイルの元の絵。`scripts/blog-thumb.sh` で PNG に書き出す。公開しない（`pages.yml` で外す） |
| `design-system/` | このブログだけの見た目（`--bl-*` のトークンと `bl-` の部品）。中身は `design-system/README.md` |
| `_template/post.html` | 記事の雛形。公開しない（`pages.yml` で外す） |

pd/ のサイトの見た目（`pd/design-system/`・`pd/src/`）は読み込まない。pjdhiro の repo（Jekyll のブログ）も読み込まない・指さない。

## 記事を一本足す手順

記事の正本は、記事の頭の meta だけ。一覧のカードはそこから作るので、題・日付・概要・タグを一覧に手で書かない。

1. `_template/post.html` を `posts/YYYY-MM-DD-<名前>.html` に写す。日付は記事の日付。同じ日に二本なら `-2` を付ける。
2. 雛形の `{{…}}` を全部埋める。頭の meta が一覧のもとになる：
   - `canonical`：この記事の URL（ファイル名まで。無いか違えば `scripts/blog-index.py` が止める・2026-12-01）
   - `og:title`：題（`<title>` と h1 も同じ題に）
   - `description`：概要（`og:description` も同じ文に）。カードに出る
   - `og:image`：サムネイル（`…/blog/assets/thumbs/<ファイル名>`）
   - `article:published_time`：記事を作った日時 `YYYY-MM-DDTHH:MM+09:00`（記事のファイルを作った時刻）。一覧の並べ替えはこれで行うので、同じ日に何本あっても作った順に並ぶ。本文の日付（`<time>`）とカードに出すのは日付だけ（2026-11-29・同じ日の記事がファイル名の順に並び、新しい順にならなかった）
   - `article:tag`：タグ一つにつき一行。`#` は付けない。空白を入れない。本文の頭のタグ（`bl-tags`）も同じ並びで書く
   - `bl:status`：状態（思いつき・推敲中・まとめ）。本文の頭の印（`bl-status`）も同じ語で書く。日記など状態を持たない記事は、どちらも書かない。下の「記事の状態と改稿」
   - `article:modified_time`：直したときだけ、更新日を書く。本文の頭の更新日（`bl-post__updated`）も同じ日付に
   - `<head>` の頭の `<script>`（アクセス解析のタグ。サイトのほかのページと同じ id で、手元〔localhost〕では読み込まない）は、雛形のまま消さない。無ければ `scripts/blog-index.py` が止める（2026-11-29・blog に無かった）
   - ナレッジタイプの印（`pd-knowledge-place`・`pd-knowledge-authorship`・`pd-knowledge-type`）：blog は日記なので、記事は中身がどうであっても記録（`log`）。中身を内容として使うときは、別のページに写して作る。文責は本人の言葉なら `pjdhiro-view`、本人の問いに Claude が組んだなら `pjdhiro-question`（`pd/knowledge/research/site-about/DESIGN-page-kinds.md` §4・§4.2。無ければ check.sh が止める・2026-12-18）
   - `<meta name="robots" content="noindex" data-scope="search-out">` は雛形のまま消さない。blog は検索の対象の外（2026-12-10。検索の対象は HOME・Love駆動開発・cs・ks・as だけ。`docs/rules/decisions.md`）。`pd/sitemap.xml` には noindex のまま前準備として入る。手で足さず `node scripts/build-sitemaps.mjs` で作り直す（無ければ `scripts/blog-index.py` と check.sh が止める）
3. サムネイルを、下の「サムネイル」の①か②の道で `assets/thumbs/<名前>.png`（か `.jpg`）に置き、og:image をそのファイル名にする。雛形のコメントに、どちらの道かを書く。
4. `python3 -I scripts/blog-index.py` を回す。一覧の `<!-- BLOG-CARDS:START -->` と `END` のあいだが、新しい順に作り直される。頭の meta の欠け・記事の中の食い違い（`<title>`・h1・本文の日付とタグ）があれば、直す所を出して止まる。
5. 手元で `/blog/` を開き、カード・タグの絞り込み・並べ替え・記事・暗い見た目を確かめる。狭い幅（375px）でも見る。
6. 公開ページの点検（`.claude/skills/public-page-review/SKILL.md`）を通す。`check.sh` は `blog-index.py --check` を回し、一覧が記事と合っていなければ止まる。

## 記事の状態と改稿

ブログには、日記も、思いつきも、直しを重ねている途中の考えも、同じ `posts/` に置く。類推は遠いもの同士をつなぐので、出発点は一見とんでもない推論に見える。他の人が読める形になるまでには時間がかかるので、途中の状態を晒しながら直していく（2026-11-28）。

- 何の話かはタグで、どこまで育ったかは状態で表す。状態をタグに混ぜない（状態は育つにつれて書き換わり、タグは話の中身を指すため）。
- 状態は三つ。**思いつき**（思いついたまま置いたもの。2026-11-29 に「種」から呼び名を変えた。「種」では、アイディアの種と読めなかった）・**推敲中**（直しを重ねているもの）・**まとめ**（読み物になったもの、か、これで止めたもの）。日記のように育てない記事は、状態を持たない。
- 状態の印は、記事の頭とカードに出る。一覧では状態でも絞り込める（`?stage=推敲中`）。
- 思いつきは、何も絞り込んでいない一覧では隠す。状態の札「思いつき」か「すべての状態」（`?stage=all`）を押すか、タグや語で絞り込むと見える。記事の中のタグのリンクから来たときも、そのタグの種は見える（2026-11-29）。script が動かないときは、全部見える。
- 公開したあとに直したら、更新日（`article:modified_time`）を書き、本文の下の「改稿の記録」（`bl-revisions`）に、日付と何を直したかを一行ずつ足す（新しい順）。対話の中身や発言は書かない。
- 読み物として出せるところまで育ったら、`pd/reader/` に独立した読み物を作り、ブログの記事は残して、状態を「まとめ」にし、育った先へのリンクを「関連するページ」に置く。

## 記事を作る対話は公開しない

記事を作る対話には、私的で繊細な話が入る。この repo は公開なので、対話そのものは repo に残さない。出してよいのは、議論した結果を整理した記事だけ（2026-11-28）。

- commit の文に、記事を作る対話での pjdhiro の発言を引かない。何を直したかだけを書く（`blog: <記事> の本文を組み直す` の形）。この repo の他の commit の「pjdhiro の言葉を添える」決まりは、blog の commit には当てない。
- 対話から stance・corrections・decisions に写すときも、一般にした見方や決まりの一行だけを書き、発言の原文と場面（`*-history.md` に足す分も）は書かない。
- 対話の記録は、git に入らない場所（`dialogues/`・`.cache/session/`）にだけ置く。セッションの記録にも、発言の中身は写さず、何をしたかだけを書く。
- 記事の解説の窓や「pjdhiro の見立て」のカードに引くのは、記事に出すと pjdhiro が決めた言葉だけ。

## 下書きは非公開のページで見せる

記事の下書きは、pjdhiro だけが見られる claude.ai のアーティファクト（非公開のページ）で見せ、直し終えてから blog に載せる（2026-11-28。repo は公開なので、下書きを push して見せない）。

- 記事は今までどおり `posts/` に書き、`python3 -I scripts/blog-draft.py blog/posts/<記事>.html <作業場所>/<名前>.html` で一枚の HTML にして、アーティファクトに載せる。見た目の CSS と窓の JS をページの中に写し、Menu を外し、相対リンクを公開の URL に直し、YouTube の埋め込みは動画へのリンクに置き換える（アーティファクトの中では外のサイトを埋め込めない）。
- 直すたびに同じファイルで書き出し直し、同じ URL に載せ直す。書き出した HTML は repo に入れない。
- 直し終わりと言われたら、公開ページの点検を通して commit し、develop へ入れる。

## サムネイル

一覧のカードと og:image（X・Facebook・Slack などに貼られたときの絵）は同じ一枚。1200×630 の PNG か JPG にする。SVG は OGP の取り込みで読まれないことが多いので、og:image に使わない（`blog-index.py --check` が止める）。

記事を作るとき、どちらの道かを選ぶ。

- **① pjdhiro が画像を渡す**：渡された画像（写真・スクリーンショットなど。.png・.jpg・.heic）を `bash scripts/blog-thumb.sh <画像のパス> <記事の名前>` に通す。縦横の比を保って 1200×630 を覆う大きさにし、真ん中で切り出して `assets/thumbs/<記事の名前>.jpg`（写真）か `.png` に書く。元の画像は repo に入れない。真ん中で切ると大事な所が外れる絵なら、切り出しの位置を pjdhiro に確かめる。sips が OS の一時置き場に書くので、Claude はサンドボックスの外で回す。
- **② Claude が作る**：`_thumbs-src/<記事の名前>.svg` に 1200×630 の SVG で描き、`bash scripts/blog-thumb.sh blog/_thumbs-src/<記事の名前>.svg <記事の名前>` で PNG に書き出す（rsvg-convert）。色は `design-system/tokens.css` の明るい見た目の値から取る。和文の字は手元の明朝（ヒラギノ明朝）で書き出されるので、書き出した PNG を開いて字が出ているかを見る。手元の道具だけで作り、記事の文を外のサービスに送らない。

書き出したら、og:image の URL（`https://uminomae.github.io/project-design-theory/blog/assets/thumbs/<ファイル名>`）と手元の同じパスのファイルがそろっているかを `python3 -I scripts/blog-index.py --check` で見る。一覧のページの一枚（`blog.png`）も同じ検査に入る。

## 本文の書き方

- pjdhiro の投稿をそのまま載せるときは、言葉を変えない。行の区切りも投稿のとおりに残す（段落は `<p>`、段落の中の改行は `<br>`）。誤字・脱字の直しも、趣旨が変わりうるなら pjdhiro に確かめる。
- 投稿の頭のハッシュタグは、本文に残さずタグ（`bl-tags`）に移す。
- SNS の投稿を元にするとき、投稿の末尾のリンク（と、その前の添え書き）は本文に残さず、本文の下の「関連するページ」（`bl-related`）のカードへ移す。添え書きはカードの `__note` に残し、何のページかの一行は行き先のページの題・副題・冒頭の言葉から取る。
- SNS の投稿を元にした記事でも、解説の窓はブログの記事の解説として書く。ボタンと窓の帯は「この記事の解説」、解説の中でこの記事を指す語は「投稿」でなく「記事」。
- 解説・補足を付けるときは、本文と分けて、開く窓（`bl-dialog`）に入れる。本文に混ぜない。開くボタンは日付の下（`bl-post__actions`）に置く。
- 窓の中身を claude.ai のアーティファクトから持ってくるときは、中身をこのページに写す（読者はアーティファクトを開けない）。リンク先がこのサイトのページなら、相対のパスに直す。
- このサイトのほかのページへは相対のパスで張る（記事からは `../../reader/…`）。
