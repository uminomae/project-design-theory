# ks/archive — しまった古い版

入口から外した古い版を、消さずに置いておく場所です。今の入口（`ks/index.html`）と定義や言い方が食い違うところがあるので、今の論として読まないでください。

| ファイル | もとの場所 | しまった日 | 理由 |
|---|---|---|---|
| `guides/meta-overview.html`・`guides/meta-overview.md`（全体像のスライド「欠損駆動思考 — 全体像」） | `ks/content/guides/` | 2026-11-10 | 欠損を「受け取り方をしたとき、ズレは欠損に変わる」と書いていて、今の入口の「欠けは、受け身で感じてしまう」と向きが逆。入口からは 2026-11-08 に外してあり（#67）、URL の `?slide=overview` で開く配線も外した（Issue #111） |
| `guides/ja/md/`・`guides/en/md/`（読者別の旧ガイド三本「一般向け」「設計者向け（ラベルの下を見る）」「学術版」。日英の md）・`guides/ja/pdf/`・`guides/en/pdf/`（その PDF） | pjdhiro の repo の `assets/kesson/guides/` | 2026-11-12 | 今の入口より前の版。読み込みは 2026-11-10 にやめていた（Issue #111）。pjdhiro の repo を使わないことにしたので、ここに写した（Issue #134） |
| `manifests/guides.json`（上の三本の目録） | 同じ repo の `assets/kesson/manifests/` | 2026-11-12 | 目録の中の URL は、もとの repo のまま。ここからは読み込まない |
| `consciousness.html`（意識の構造の試作。Raymarching SDF の意識の場の 3D と、DEVLOG の紙片） | `ks/consciousness.html` | 2026-12-16 | どのページからもリンクが無く、入口の見た目の CSS（`main.css`）を読まずに崩れていた。意識の場の 3D は「意識とは」の背景「観られる者」（`as/src/backgrounds/mirareru.js`）に写した。もとの URL は ks の入口へ送る転送ページにした。読み込みの道は `../` に直した。Gem と X の印の形（`assets/blender/*.glb`）はページからの相対で読むので 404 になり、出ない（2026-12-16 に確かめた。しまったので直さない） |

pjdhiro の repo は、もう使いません（pjdhiro 2026-11-11）。残すものは 2026-11-12 に、その repo の 6889982 の版から一度だけ写しました（Issue #134）。画面からは読みません。論の下書きを入口と同じ見え方で確かめる配線（`?guide=<名前>&draft-md=<repo 内の .md>`・#216）だけは残してあります。

入口の記事の段（ARTICLES。pjdhiro のサイトの記事の一覧を読み込んでいた）も、2026-11-12 に外しました（Issue #134）。記事の一覧は pjdhiro のサイトのものなので、ここには写していません。
