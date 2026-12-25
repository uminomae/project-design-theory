# マンデルブロ集合の形は z² + c に特有ではない（2026-12-22・#280）

入口は 3Blue1Brown の動画「Beyond the Mandelbrot set, an intro to holomorphic dynamics」の章「Hidden Mandelbrot」（説明欄の時刻で 16:25〜21:17。Issue が挙げる 20:55 はその終わり近く）。動画は入口にとどめ、主張は下の一次の文献で確かめた。読み物にはまだ入れていない。

## 確かめたこと

| 文献 | 読んだ写し | 照合の状態 | 当たる所 |
|---|---|---|---|
| A. Douady & J. H. Hubbard (1985) "On the dynamics of polynomial-like mappings", *Annales scientifiques de l'É.N.S.* 4e série, 18(2), 287–343. DOI [10.24033/asens.1491](https://doi.org/10.24033/asens.1491) | [Numdam の PDF](http://www.numdam.org/item/10.24033/asens.1491.pdf)（OCR の文字層） | 本文照合済 | p.289 ニュートン法の例、p.292 写しが現れる理由、p.294 polynomial-like map の定義、p.296 Theorem 1（Straightening Theorem）、p.328 Mandelbrot-like の定義、p.337 ニュートン法の白い写しの説明 |
| C. T. McMullen "The Mandelbrot set is universal"（前刷り 1997-02-24・17 頁）。本は *The Mandelbrot Set, Theme and Variations*（Cambridge UP, 2000）pp.1–18、DOI [10.1017/cbo9780511569159.003](https://doi.org/10.1017/cbo9780511569159.003)（Crossref で確かめた） | [著者のサイトの PDF](https://people.math.harvard.edu/~ctm/papers/home/text/papers/muniv/muniv.pdf) | 本文照合済（前刷りの頁。本の頁とシリーズの番号は照らしていない） | p.1 抄録と語の定義、p.2 Theorem 1.1・Corollary 1.2、p.3 Corollary 1.10、p.13 Theorem 4.3 |
| J. H. Curry, L. Garnett & D. Sullivan (1983) "On the iteration of a rational function: Computer experiments with Newton's method", *Commun. Math. Phys.* 91, 267–277. DOI [10.1007/BF01211162](https://doi.org/10.1007/BF01211162) | Springer の抄録の頁 | 抄録だけ（Project Euclid の OA の PDF は bot よけで止まった。ブラウザでの保存が要る） | 三次多項式のニュートン法を一つの複素パラメータで調べた。抄録に "Mandelbrot" の語は無い。Douady–Hubbard p.289 が「独立に調べ、似た図を得た」と書く |
| J. Milnor (1990) arXiv [math/9201272](https://arxiv.org/abs/math/9201272) v1 | arXiv | 本文で検索 | Appendix F（F-1）に、Hubbard がニュートン法の三次のパラメータの平面の図を作った、の一文だけ。写しの理論は無い |
| 3Blue1Brown 動画（[YouTube](https://www.youtube.com/watch?v=LqbZpur38nw)）と、動画を作ったコード（[3b1b/videos `_2021/holomorphic_dynamics.py`](https://github.com/3b1b/videos/blob/master/_2021/holomorphic_dynamics.py)） | 説明欄とコード | ナレーションは読めていない | 場面は `P(z) = (z−1)(z+1)(z−λ)` のニュートン法で、λ を動かす平面。種は三つの根の重心。説明欄の文献に Curry–Garnett–Sullivan がある。McMullen と Douady–Hubbard は挙がっていない |

### 原典の文（短い引用）

- Douady–Hubbard p.292：「The white region in Figure 4 looks remarkably like M. Figures 5 and 6 show that the ressemblance extends to the finest detail.」
- 同 p.292（一般の言い方）：「…will often produce copies of M in the λ-plane.」（often であって、いつもではない）
- McMullen p.1（抄録）：「We show small Mandelbrot sets are dense in the bifurcation locus for any holomorphic family of rational maps.」
- McMullen p.2（Theorem 1.1）：単位円板の上の有理写像の正則な族で、分岐の集合 B(f) は「空か、ある d の ∂M_d の擬等角の像を含む」。

### 条件と、言っていないこと

- 対象は有理写像（多項式の分数の式）の正則な族。指数関数などの超越関数は McMullen の定理の外。
- 分岐の集合（ふるまいが急に変わる所）が空なら、写しは無い。
- 写しは合同でなく、擬等角（少しゆがんだ）の写し。写るのは境界 ∂M_d。d = 2（ふつうのマンデルブロ集合）とは限らず、z^d + c のものもある。ありふれた族なら d = 2 が入る（McMullen Corollary 4.4）。
- 例外：族が自明か、Lattès 型の場合（McMullen Theorem 1.9・Corollary 1.10）。
- Douady–Hubbard がニュートン法で写しを示したのは、λ ≈ −0.019134 + 0.296783i の小さな円板の中の一つ（p.337）。平面のすべての白い所について言ったのではない。
- 「どんな式にも現れる」「自然・宇宙・心に現れる」とは、どの文献も言っていない。

## なぜ同じ形が現れるか（確かめた範囲）

- 写しの中心では、出発点（ニュートン法では、根のほかのただ一つの臨界点 0）が周期 3 の点になり、そこで三回分の計算 N³ が、0 の近くで z ↦ z² + c のようにふるまう（Douady–Hubbard p.292）。
- これを正確にしたのが Straightening Theorem（p.296）：次数 d の polynomial-like map（円板を円板へ d 対 1 で写す解析的な写像）は、次数 d の多項式と同じ動き方をする（hybrid equivalent）。次数 2 なら z² + c と同じ動き方。
- だから、何回かくり返した計算が、どこかで円板を二対一に折り返す所があれば、その所の動き方は z² + c と同じになり、パラメータの平面にマンデルブロ集合の写しが現れる（Douady–Hubbard の Mandelbrot-like family・p.328 と、McMullen の定理）。
- 「二対一の折り返し」の言い方は Claude の言いかえ。次数 2 の proper な写像は、各点に重複を数えて二つの逆像を持つ、という数学の事実の範囲で使う。

## 読み物との関わり（Claude の読み・仮）

- 読み物 julia-potential の章「どの大きさでも同じ形なら、至る所に現れる」（`#jp-scale`）は、pjdhiro の仮説（あらゆるスケールで自己相似なら至る所にジュリア集合が現れる）を置く。ここで確かめたのは、数学の中で、同じ形が別の式の地図に現れる例。理由は大きさを変えた自己相似でなく、局所の二対一の折り返しが同じであること。似ているのは「同じ形が、別の所に現れる」までで、自然や心に現れる理由にはしない。
- `stance-julia.md` の、`z` と `−z` を一つに送る二対一（`z²`）の解釈が最後のピース、の行と、数学の事実（同じ形は二対一の折り返しがある所に出る）は、構造が似ているかもしれない。これは Claude の読みで、論拠にしない。読み物に書くかは pjdhiro が決める。

## 残したこと

- Curry–Garnett–Sullivan の本文（ブラウザでの保存が要る）。
- 動画のナレーションの文と 20:55 の画面。
- McMullen の本の版の頁と、シリーズの番号。
- Issue #280 が「置いた所」と書く、読み物「創造の現状分析フレームワークで物事を見る」の動画の埋め込みは、2026-12-22 の時点で develop・main・どの枝にも無い。
