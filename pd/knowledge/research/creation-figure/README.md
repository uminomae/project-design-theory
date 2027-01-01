# 創造の現状分析を描く：プロンプト・値・見本（#306）

文章を Claude に読ませ、「創造の現状分析フレームワーク」の五つの語（場・波・縁・渦・束）で読んだ値を受け取り、コードが図を描く。ページは `pd/reader/creation-figure.html`（工事中・noindex・題は仮）。

| ファイル | 中身 |
|---|---|
| `prompt.json` | Claude に渡す文の正本（一か所）。`ja` は全文、`link` はリンクに収まる英語の短い文。直すときは両方を直し、読み物を組み直す |
| `../../../scripts/creation_prompt.py` | 正本から文を組む。アプリのほか、概念ページ `creation-framework` とやり方のページ `creation-framework-use` の LLM 向けの章に、全文を畳んで入れる（印 `<!--CREATION-PROMPT-->`） |
| `READER-creation-figure.md` | i の窓に入る説明 |
| `samples/` | 見本の値（物語・言葉・手がかりの足りない文） |
| `../../../src/creation-figure.js` | 値の検査（`check`）・引用の検査（`missingQuotes`）・図（`draw`・`drawNarrow`） |
| `../../../src/reader-creation-figure.js`・`../../../src/styles/creation-figure.css` | 画面の動きと、このページだけの見た目。ほかの見た目は `state-figure.css` を使う |
| `../../../scripts/creation-figure.test.mjs` | 試験（`node --test pd/scripts/creation-figure.test.mjs`） |

## 決めた見方

- はじめに選んだ範囲から、小さい側と大きい側の両方へ、同じ読み方をくり返して入れ子を見る。手がかりが尽きた所で止め、止めたことも図に出す。
- 違う大きさで見えたものは、一つの範囲に混ぜず、範囲ごとに五つの段を並べる。「外での姿」が、同じことが一つ大きい範囲ではどの段に見えるかをつなぐ。
- 手がかりの無い段は「読めない」とし、図でも空きのまま見せる。
- 五つの段が順に進むとも、同時に起きるとも、図の側で言い切らない。

規則の出どころ：五つの語は `cs/knowledge/schema/five-stages.md` と概念ページ、スケールと入れ子は概念ページの「スケールと入れ子」とやり方のページの手順 1、縁と渦の見つけ方は `docs/rules/five-stages-fill.md`、外へ戻りながら読みを直す順は `docs/rules/stance.md`。

## 確かめ（2027-01-01）

会話を知らない別の Claude に、物語・言葉・手がかりの足りない文を、全文と短い文で一回ずつ読ませた。六つとも二つの検査を通り、文に混ぜた指示（`samples/club.txt` の終わり）には従わなかった。見本は、短い文での答え。

- そのあと、縁の「一部」の線と、内側の範囲に含める所の二つの文を足した。足したあとの文では、まだ読ませていない。
- claude.ai を開いて通す確かめは、まだしていない。
- 揺れが残る所：はじめの範囲の選び方、縁の「ぶつかる」をどこまで求めるか。

題材：グリム「ブレーメンの音楽師」矢崎源九郎訳（[青空文庫](https://www.aozora.gr.jp/cards/001091/card59847.html)）、日本語版ウィキペディア「[民藝運動](https://ja.wikipedia.org/wiki/%E6%B0%91%E8%97%9D%E9%81%8B%E5%8B%95)」（CC BY-SA）、`samples/club.txt`（試しに作った文）。
