#!/usr/bin/env python3
"""心の現状分析手法の冒頭の図（concept-psyche-asis-flow.svg）と、og の画像（psyche-asis.png）を作る。

  python3 -I pd/scripts/build-psyche-asis-flow-svg.py

図の件は concept-figures.json の psyche-asis-flow（2026-12-12 に作り直した。試作）。
軸：縦は心の層（下から、身体や心の信号・感情や認知の処理・思考や言葉）、横は自分と相手（二つの束、境は縦の点線）。
HOME のスライダーの静止画（build-psyche-asis-still.mjs）と同じ層・同じ向き。情報処理と感情処理を層の一つずつに当てない。
1 止観は自分の束の縦の帯（身体や心の信号と感情や認知の処理が主で、思考や言葉へ少しはみ出す）。思考や言葉の層は相手に近い側から 3・4・5。
相手の思考や言葉の層は言葉や行動として 3 で見て、相手の心で起きていることは 4 で見る（二回目の判断のページ・2026-12-12）。
矢印は本文にある関係と判断のページの答えだけ：溶け込んで、戻って分けて見る／型は守りたい穴がどれか／
4 の穴は 5 の悪と弱にあたる／圧は外から心を動かす力／止観と「戻れること」は耐性に重なる。五つを順につなぐ矢印は描かない。
見方の置き方は判断のページで pjdhiro が直した。試作で、推敲を重ねる。
箱の短い説明（fig）と、押すと開く解説の章（anchor）・下の括り（care.figure_note）は、まとめの正本
knowledge/research/psyche-asis/psyche-asis-summary.json から取る（2026-12-12。図に説明とリンクを持たせ、まとめと冒頭の重複を省く）。
図はページに直に置く（concept-figures.json の inline）。リンクは reader/ から見た相対の psyche-asis.html#…。
"""
import json
import html
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/img/concept-psyche-asis-flow.svg"
OGP = ROOT / "assets/ogp/psyche-asis.png"
SUMMARY = json.loads((ROOT / "knowledge/research/psyche-asis/psyche-asis-summary.json").read_text(encoding="utf-8"))
VIEWS = {v["n"]: v for v in SUMMARY["views"]}
EXPLAIN = SUMMARY["explain"]

W, H = 1200, 630
FONT = '"Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif'
INK, NAVY, MELT, PRESS, MUTE = "#1f2937", "#2e3a6e", "#b0367a", "#c9692c", "#6b7280"

# 層（上から）：名前・上端・下端
LAYERS = [("思考や言葉", 118, 268), ("感情や認知の処理", 278, 418), ("身体や心の信号", 428, 548)]
SELF = (190, 650)    # 自分の束の左右
OTHER = (730, 1060)  # 相手の束の左右
BORDER = 690


def esc(s):
    return html.escape(s, quote=False)


def text(x, y, s, size=15, fill=INK, anchor="start", weight="400", op=1):
    o = f' fill-opacity="{op}"' if op != 1 else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{o} '
            f'text-anchor="{anchor}">{esc(s)}</text>')


def link(n, parts):
    """番号の見方の部品を、解説の章へのリンクで包む"""
    v = VIEWS[n]
    return ([f'<a class="paf-link" href="{EXPLAIN}#{v["anchor"]}"><title>{esc(v["name"])}：解説の章へ</title>']
            + parts + ["</a>"])


def view_box(x, y, w, h, n, color=NAVY, dash=False):
    return link(n, box(x, y, w, h, n, VIEWS[n]["name"], VIEWS[n]["fig"], color, dash))


def box(x, y, w, h, n, head, lines, color=NAVY, dash=False):
    d = ' stroke-dasharray="6 4"' if dash else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{color}" fill-opacity=".07" '
           f'stroke="{color}" stroke-width="1.6"{d}/>']
    if n:
        out.append(f'<circle cx="{x + 18}" cy="{y + 20}" r="11" fill="{color}"/>')
        out.append(text(x + 18, y + 25, n, 13, "#ffffff", "middle", "700"))
        out.append(text(x + 36, y + 26, head, 16, color, "start", "700"))
    else:
        out.append(text(x + 12, y + 26, head, 16, color, "start", "700"))
    for i, ln in enumerate(lines):
        out.append(text(x + 12, y + 48 + i * 19, ln, 13.5, INK, "start", "400", .85))
    return out


def arrow(d, color=INK, w=1.6, dash="", label=None, end=True, start=False):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    me = f' marker-end="url(#a-{color[1:]})"' if end else ""
    ms = f' marker-start="url(#s-{color[1:]})"' if start else ""
    out = [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{da}{me}{ms}/>']
    if label:
        x, y, s, anchor = label
        out.append(text(x, y, s, 13, color, anchor, "700"))
    return out


def marker(color):
    c = color[1:]
    return (f'<marker id="a-{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{color}"/></marker>'
            f'<marker id="s-{c}" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M10 0 L0 5 L10 10 z" fill="{color}"/></marker>')


def build():
    e = []
    e.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    e.append(text(40, 46, "心の現状分析手法", 26, INK, "start", "700"))
    e.append(text(40, 76, "五つの見方を、心の層と、自分と相手の平面に置く（pjdhiro の実践の一事例）。番号の箱を押すと、解説の章へ", 15, MUTE))

    # 層の帯と名前
    for name, y0, y1 in LAYERS:
        e.append(f'<rect x="30" y="{y0}" width="1140" height="{y1 - y0}" rx="6" fill="{NAVY}" fill-opacity=".025"/>')
        e.append(text(44, (y0 + y1) // 2 + 5, name, 14, MUTE, "start", "700"))
    e.append(text(44, 108, "心の層 ↑", 12, MUTE))
    # 自分と相手
    e.append(text((SELF[0] + SELF[1]) // 2, 108, "自分（見る側）", 15, INK, "middle", "700"))
    e.append(text((OTHER[0] + OTHER[1]) // 2, 108, "相手（見る先）", 15, INK, "middle", "700"))
    e.append(f'<line x1="{BORDER}" y1="96" x2="{BORDER}" y2="556" stroke="{INK}" stroke-opacity=".45" '
             f'stroke-width="1.2" stroke-dasharray="5 5"/>')
    e.append(text(BORDER, 572, "自分と相手の境", 12, MUTE, "middle"))
    # 環境の側（圧が来る所）
    e.append(f'<rect x="1080" y="118" width="90" height="430" rx="8" fill="{PRESS}" fill-opacity=".06" '
             f'stroke="{PRESS}" stroke-opacity=".5" stroke-dasharray="4 4"/>')
    for i, s in enumerate(["外部", "状況・", "出来事"]):
        e.append(text(1125, 300 + i * 20, s, 13, PRESS, "middle", "700"))

    # 1 初期化する（止観）：自分の束にかかる縦の帯。身体や心の信号と感情や認知の処理が主で、思考や言葉へ少しはみ出す
    band = [f'<rect x="200" y="250" width="150" height="290" rx="12" fill="{NAVY}" fill-opacity=".10" '
            f'stroke="{NAVY}" stroke-width="1.6"/>',
            f'<circle cx="218" cy="274" r="11" fill="{NAVY}"/>',
            text(218, 279, "1", 13, "#ffffff", "middle", "700"),
            text(236, 280, VIEWS["1"]["name"], 16, NAVY, "start", "700"),
            text(212, 304, "（止観）", 14, NAVY, "start", "700")]
    band += [text(212, 334 + i * 20, s, 13.5, INK, "start", "400", .85) for i, s in enumerate(VIEWS["1"]["fig"])]
    e += link("1", band)

    # 思考や言葉の層：5・4・3（記号として扱う）。相手に近い側が 3
    e += view_box(200, 128, 150, 118, "5")
    e += view_box(372, 128, 140, 118, "4")
    e += view_box(534, 128, 150, 118, "3")
    e += arrow("M534 214 L512 214", NAVY, 1.4)           # 型 → 穴
    e += arrow("M350 196 L372 196", NAVY, 1.4, end=False)
    e.append(text(361, 188, "＝", 14, NAVY, "middle", "700"))  # 4 の穴 ＝ 5 の悪と弱
    e.append(text(609, 264, "記号として扱う", 13, NAVY, "middle", "700"))
    # 1 → 4 の耐性：止観がどこまでできるか（耐性に重なる）
    e += arrow("M350 420 Q420 390 420 252", NAVY, 1.3, "4 3", label=(358, 446, "耐性に重なる", "start"))

    # 2 溶け込む：信号の層で境をまたぎ、戻る
    e += view_box(470, 446, 190, 98, "2", MELT, dash=True)
    e += arrow("M660 476 Q720 450 790 476", MELT, 1.8, label=(725, 448, "溶け込む", "middle"))
    e += arrow("M790 506 Q720 532 660 506", MELT, 1.8, label=(725, 548, "戻れること → 耐性", "middle"))

    # 相手：思考の層は言葉や行動として 3 で見る。心で起きていることは 4 で見る
    e.append(f'<rect x="760" y="140" width="290" height="96" rx="10" fill="{INK}" fill-opacity=".04" '
             f'stroke="{INK}" stroke-opacity=".6" stroke-width="1.4"/>')
    e.append(text(905, 186, "相手の言葉や行動", 16, INK, "middle", "700"))
    e.append(text(905, 210, "（見えるもの）", 13.5, MUTE, "middle"))
    e += box(760, 300, 290, 96, "", "相手の心で起きていること",
             ["穴 → 防衛と制御 → 自と他", "（思考は下の層の信号の上で動く）"], INK)
    e.append(f'<rect x="760" y="440" width="290" height="96" rx="10" fill="none" stroke="{INK}" '
             f'stroke-opacity=".35" stroke-dasharray="3 4"/>')
    e.append(text(905, 494, "相手の信号", 14, MUTE, "middle", "700"))
    e += arrow("M684 188 L758 188", NAVY, 1.6, label=(721, 178, "3 で見る", "middle"))
    e += arrow("M462 246 L462 290 Q462 348 520 348 L758 348", NAVY, 1.6, "5 4", label=(600, 340, "4 で見る", "middle"))
    # 圧：外から心を動かす力
    e += arrow("M1080 348 L1052 348", PRESS, 2.4, label=(1066, 334, "圧", "middle"))
    e += arrow("M1080 488 L1052 488", PRESS, 1.6)

    # 下の括り
    note = SUMMARY["care"]["figure_note"]
    e.append(text(40, 604, note[0], 14, INK))
    e += [f'<a class="paf-link" href="{EXPLAIN}#{SUMMARY["response"]["anchor"]}"><title>関連リンクの章へ</title>',
          text(40, 624, note[1] + " ↗", 13, NAVY), "</a>"]

    defs = "".join(marker(c) for c in (INK, NAVY, MELT, PRESS))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family=\'{FONT}\' role="img">\n'
            f'<!-- pd/scripts/build-psyche-asis-flow-svg.py が作る。手で直さない。 -->\n'
            f'<defs>{defs}</defs>\n'
            '<style>.paf-link{cursor:pointer}.paf-link:hover rect,.paf-link:focus rect{fill-opacity:.2}'
            '.paf-link:hover text,.paf-link:focus text{text-decoration:underline}</style>\n' + "\n".join(e) + "\n</svg>\n")


if __name__ == "__main__":
    OUT.write_text(build(), encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), "-o", str(OGP), str(OUT)], check=True)
    print("wrote", OUT.relative_to(ROOT.parent), "and", OGP.relative_to(ROOT.parent))
