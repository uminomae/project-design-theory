#!/usr/bin/env python3
"""READER (knowledge/ の MD 正本) から公開 LP HTML を生成する。

ページ一覧は PAGES を参照（正本 MD × テンプレート × 出力 HTML の組）。
使い方: python3 scripts/build-reader-lp.py

READER を更新したら本スクリプトを再実行して LP を追随させる。

デザイン必須制約（docs/DESIGN-RULES.md §0a）:
- 全公開ページは index.html の VI を継承する（シェーダー背景 + グロークラス体系 + 確立パレット）
- テンプレート（scripts/reader-*-template.html）や後処理を変更するときも上記を満たすこと
- 独自テーマ・埋め込み standalone CSS の新造は禁止（却下実例: DESIGN-RULES §8b 2026-07-03）
"""
import html as htmllib
import json
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

_CBM = None


def band_models():
    """帯の文責のモデル名を数える道具（scripts/count-band-models.py）。一度だけ読む。"""
    global _CBM
    if _CBM is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("count_band_models", ROOT.parent / "scripts/count-band-models.py")
        _CBM = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_CBM)
    return _CBM


_PM = None


def page_marks():
    """公開の HTML の印と帯を読む決まり（scripts/page_marks.py）。一度だけ読む。"""
    global _PM
    if _PM is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("page_marks", ROOT.parent / "scripts/page_marks.py")
        _PM = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_PM)
    return _PM


# 頭の注意書きの正本の行のリンクの言葉（docs/rules/writing.md §6-8 の 4）
SOURCE_LABEL = {
    "ja": {"md": "GitHub の原稿", "JA-TEXT": "GitHub の対訳"},
    "en": {"md": "the English manuscript on GitHub", "JA-TEXT": "the parallel text on GitHub"},
}

# 頭の注意書きの状態の行の形（docs/rules/writing.md §6-7・§6-8 の 3。DESIGN-page-kinds.md §10.2 の 3）
STATUS_LINE = {
    "ja": {"draft": "状態：🚧 <b>工事中</b>です。", "polish": "状態：<b>推敲中・内容確定</b>です。細かい表現を直すことがあります。", "beta": "状態：<b>随時更新中（ベータ版）</b>です。"},
    "en": {"draft": "Status: 🚧 <b>Under construction</b>.", "polish": "Status: <b>Polishing, content settled</b>. The wording may still change.", "beta": "Status: <b>Updated over time (beta)</b>."},
}

# (正本 MD, テンプレート, 出力 HTML, style)。ページ追加時はここに1行足し、reader/README.md の表も更新する
# style:
#   "glow" … 透過記事＋要素ごとの glow-card、<!--TOC--> にインライン目次（three-and-seven は 2026-12-18 に flow 型へ替え、今は使うページが無い）
#   "flow" … energy-flow 型（cs wave-vortex 参考の一枚ガラスカラム＋garage 型の章 details.sec、
#            目次は src/reader-flow.js がクライアント側で生成。pjdhiro 指示 2026-07-14）
PAGES = [
    (
        ROOT / "knowledge/research/two-axis-closure/READER-division-algebra-consciousness-organization.md",
        ROOT / "scripts/reader-lp-template.html",
        ROOT / "reader/three-and-seven.html",
        "flow",  # glow 型から替えた（2026-12-18・頭の部品と右の目次をほかの読み物にそろえる）
    ),
    (
        # なぜ 3 と 7 だけが特別なのかの英語版（2026-12-25・Claude の訳・工事中）
        ROOT / "knowledge/research/two-axis-closure/READER-division-algebra-consciousness-organization-en.md",
        ROOT / "scripts/reader-three-and-seven-en-template.html",
        ROOT / "reader/three-and-seven-en.html",
        "flow",
    ),
    # energy-flow（エネルギーの流れ）は 2026-11-10 に reader/archive/ へしまい、生成の対象から外した（Issue #111）。
    (
        ROOT / "knowledge/research/stages-screener/READER-stages-screener.md",
        ROOT / "scripts/reader-stages-screener-template.html",
        ROOT / "reader/stages-screener.html",
        "flow",
    ),
    (
        # ものの見方の広さスクリーナーの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/stages-screener/READER-stages-screener-en.md",
        ROOT / "scripts/reader-stages-screener-en-template.html",
        ROOT / "reader/stages-screener-en.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-viewpoints.md",
        ROOT / "scripts/reader-ldd-viewpoints-template.html",
        ROOT / "reader/ldd-viewpoints.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-creation.md",
        ROOT / "scripts/reader-ldd-creation-template.html",
        ROOT / "reader/ldd-creation.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-physics.md",
        ROOT / "scripts/reader-ldd-physics-template.html",
        ROOT / "reader/ldd-physics.html",
        "flow",
    ),
    (
        # 注意という語の概念ページ（2026-12-26）。意識の入り口で何が起きているかを芯に置く
        ROOT / "knowledge/research/attention/READER-attention.md",
        ROOT / "scripts/reader-attention-template.html",
        ROOT / "reader/attention.html",
        "flow",
    ),
    (
        # 注意とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/attention/READER-attention-en.md",
        ROOT / "scripts/reader-attention-en-template.html",
        ROOT / "reader/attention-en.html",
        "flow",
    ),
    (
        # 判断力という語の概念ページ（2026-12-26）。意思決定とデザインの別の言い方として置く
        ROOT / "knowledge/research/judgment/READER-judgment.md",
        ROOT / "scripts/reader-judgment-template.html",
        ROOT / "reader/judgment.html",
        "flow",
    ),
    (
        # 判断力とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/judgment/READER-judgment-en.md",
        ROOT / "scripts/reader-judgment-en-template.html",
        ROOT / "reader/judgment-en.html",
        "flow",
    ),
    (
        # 判断力・意思決定のやり方・デザイン方法のデザイン方法を並べる目次（2026-12-26）。アダプタに育つかもしれない
        ROOT / "knowledge/research/judgment-ai-era/READER-judgment-ai-era.md",
        ROOT / "scripts/reader-judgment-ai-era-template.html",
        ROOT / "reader/judgment-ai-era.html",
        "flow",
    ),
    (
        # AI 時代の判断力の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/judgment-ai-era/READER-judgment-ai-era-en.md",
        ROOT / "scripts/reader-judgment-ai-era-en-template.html",
        ROOT / "reader/judgment-ai-era-en.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/unconscious/READER-unconscious.md",
        ROOT / "scripts/reader-unconscious-template.html",
        ROOT / "reader/unconscious.html",
        "flow",
    ),
    (
        # 無意識とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/unconscious/READER-unconscious-en.md",
        ROOT / "scripts/reader-unconscious-en-template.html",
        ROOT / "reader/unconscious-en.html",
        "flow",
    ),
    (
        # 上の章「無意識とは、何か」を概念ページに分けたあとの、残りの章のページ（2026-12-25）。unconscious.html のあとに作る
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-unconscious.md",
        ROOT / "scripts/reader-ldd-unconscious-template.html",
        ROOT / "reader/ldd-unconscious.html",
        "flow",
    ),
    (
        # 第七部の章「事業の言葉は、どこで誤解されるか」を別ページに分けた（2026-12-13）。
        # 元のページの前に作る（<!--MOVED-ANCHORS--> の表）。出典は元のページの後の出典と参照の一覧に入る
        ROOT / "knowledge/research/love-driven-dev/READER-business-words.md",
        ROOT / "scripts/reader-business-words-template.html",
        ROOT / "reader/business-words.html",
        "flow",
    ),
    (
        # Love駆動開発の読み物を目次と部品に分ける設計（PLAN-split-into-parts.md）の順 4、Love と呼びたいもの（2026-12-23）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-love.md",
        ROOT / "scripts/reader-ldd-love-template.html",
        ROOT / "reader/ldd-love.html",
        "flow",
    ),
    (
        # 生存と信頼の信号とは（工事中）。意識とは（as/）の章を移した自作ライブラリの概念ページ（2026-12-22）。Love駆動開発の章も受けるので、その前に作る
        ROOT / "knowledge/research/survival-trust-signals/READER-survival-trust-signals.md",
        ROOT / "scripts/reader-survival-trust-signals-template.html",
        ROOT / "reader/survival-trust-signals.html",
        "flow",
    ),
    (
        # 生存と信頼の信号とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/survival-trust-signals/READER-survival-trust-signals-en.md",
        ROOT / "scripts/reader-survival-trust-signals-en-template.html",
        ROOT / "reader/survival-trust-signals-en.html",
        "flow",
    ),
    (
        # 欠けとは（自作ライブラリの概念ページ・2026-12-23）。Love駆動開発の第三部の章と第六部の畳みを受けるので、その前に作る
        ROOT / "knowledge/research/lack/READER-lack.md",
        ROOT / "scripts/reader-lack-template.html",
        ROOT / "reader/lack.html",
        "flow",
    ),
    (
        # 欠けとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/lack/READER-lack-en.md",
        ROOT / "scripts/reader-lack-en-template.html",
        ROOT / "reader/lack-en.html",
        "flow",
    ),
    (
        # 価値とは（工事中）。感情処理とはの処理の段の語を定義する概念ページ（2026-12-21）
        ROOT / "knowledge/research/value/READER-value.md",
        ROOT / "scripts/reader-value-template.html",
        ROOT / "reader/value.html",
        "flow",
    ),
    (
        # 価値とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/value/READER-value-en.md",
        ROOT / "scripts/reader-value-en-template.html",
        ROOT / "reader/value-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/defense-mechanisms/READER-defense-mechanisms.md",
        ROOT / "scripts/reader-defense-mechanisms-template.html",
        ROOT / "reader/defense-mechanisms.html",
        "flow",
    ),
    (
        # 心理的防衛機制とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/defense-mechanisms/READER-defense-mechanisms-en.md",
        ROOT / "scripts/reader-defense-mechanisms-en-template.html",
        ROOT / "reader/defense-mechanisms-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/developmental-stages/READER-developmental-stages.md",
        ROOT / "scripts/reader-developmental-stages-template.html",
        ROOT / "reader/developmental-stages.html",
        "flow",
    ),
    (
        # 自我の発達段階とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/developmental-stages/READER-developmental-stages-en.md",
        ROOT / "scripts/reader-developmental-stages-en-template.html",
        ROOT / "reader/developmental-stages-en.html",
        "flow",
    ),
    (
        # 開発とは（標準ライブラリの概念ページ・2026-12-23）。Love駆動開発での見方は次の ldd-development
        ROOT / "knowledge/research/development/READER-development.md",
        ROOT / "scripts/reader-development-template.html",
        ROOT / "reader/development.html",
        "flow",
    ),
    (
        # 開発とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/development/READER-development-en.md",
        ROOT / "scripts/reader-development-en-template.html",
        ROOT / "reader/development-en.html",
        "flow",
    ),
    (
        # 元のページの前に作る（<!--MOVED-ANCHORS--> の表・2026-12-23）
        ROOT / "knowledge/research/love-trajectory/READER-love-trajectory.md",
        ROOT / "scripts/reader-love-trajectory-template.html",
        ROOT / "reader/love-trajectory.html",
        "flow",
    ),
    (
        # 私というアプリを、読めるようにした一年の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/love-trajectory/READER-love-trajectory-en.md",
        ROOT / "scripts/reader-love-trajectory-en-template.html",
        ROOT / "reader/love-trajectory-en.html",
        "flow",
    ),
    (
        # 同じ設計の §5 の順 9、ほかの人の論との差分（テストコード・2026-12-23）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-compare.md",
        ROOT / "scripts/reader-ldd-compare-template.html",
        ROOT / "reader/ldd-compare.html",
        "flow",
    ),
    (
        # 同じ設計の §5 の順 8、経営学の駆動源の見方（アダプタ・2026-12-23）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-drivers.md",
        ROOT / "scripts/reader-ldd-drivers-template.html",
        ROOT / "reader/ldd-drivers.html",
        "flow",
    ),
    (
        # 同じ設計の §5 の順 6、開発の見方（アダプタ・2026-12-23）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-development.md",
        ROOT / "scripts/reader-ldd-development-template.html",
        ROOT / "reader/ldd-development.html",
        "flow",
    ),
    (
        # Love駆動開発の読み物を目次と部品に分ける設計（PLAN-split-into-parts.md・2026-12-20）の、Love駆動開発の定義。
        # 章を 1 章ずつ移す。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-concept.md",
        ROOT / "scripts/reader-ldd-concept-template.html",
        ROOT / "reader/ldd-concept.html",
        "flow",
    ),
    (
        # 同じ設計の §5 の順 2、やり方のページ「入力を整える」（2026-12-21）。
        # 章を 1 章ずつ移す。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-input.md",
        ROOT / "scripts/reader-ldd-input-template.html",
        ROOT / "reader/ldd-input.html",
        "flow",
    ),
    (
        # 同じ設計の §5 の順 3、やり方のページ「鍛える・修行する」（2026-12-23）。
        # 元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-practice.md",
        ROOT / "scripts/reader-ldd-practice-template.html",
        ROOT / "reader/ldd-practice.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/love-driven-dev/READER-love-driven-dev.md",
        ROOT / "scripts/reader-love-driven-dev-template.html",
        ROOT / "reader/love-driven-dev.html",
        "flow",
    ),
    (
        # 巻末の出典と参照を別ページに分けた（2026-12-13）。元のページの後に作る（collect_refs の REFS_STASH）
        ROOT / "knowledge/research/love-driven-dev/READER-love-driven-dev-refs.md",
        ROOT / "scripts/reader-love-driven-dev-refs-template.html",
        ROOT / "reader/love-driven-dev-refs.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/gravity-well/READER-gravity-well.md",
        ROOT / "scripts/reader-gravity-well-template.html",
        ROOT / "reader/gravity-well.html",
        "flow",
    ),
    (
        # 重力の井戸とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/gravity-well/READER-gravity-well-en.md",
        ROOT / "scripts/reader-gravity-well-en-template.html",
        ROOT / "reader/gravity-well-en.html",
        "flow",
    ),
    (
        # 影響を受けた論（工事中）。心理学・経営学・哲学の三枚を一枚にまとめ、文学を足した（2026-12-26）
        ROOT / "knowledge/research/influences/READER-influences.md",
        ROOT / "scripts/reader-influences-template.html",
        ROOT / "reader/influences.html",
        "flow",
    ),
    (
        # 影響を受けた論の英語版（Claude の訳・工事中）
        ROOT / "knowledge/research/influences/READER-influences-en.md",
        ROOT / "scripts/reader-influences-en-template.html",
        ROOT / "reader/influences-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/rotation-multiplication/READER-rotation-multiplication.md",
        ROOT / "scripts/reader-rotation-multiplication-template.html",
        ROOT / "reader/rotation-multiplication.html",
        "flow",
    ),
    (
        # 回転の掛け算とはの英語版（2026-12-25・Claude の訳・工事中）
        ROOT / "knowledge/research/rotation-multiplication/READER-rotation-multiplication-en.md",
        ROOT / "scripts/reader-rotation-multiplication-en-template.html",
        ROOT / "reader/rotation-multiplication-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/subtraction-kinds/READER-subtraction-kinds.md",
        ROOT / "scripts/reader-subtraction-kinds-template.html",
        ROOT / "reader/subtraction-kinds.html",
        "flow",
    ),
    (
        # 引き算とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/subtraction-kinds/READER-subtraction-kinds-en.md",
        ROOT / "scripts/reader-subtraction-kinds-en-template.html",
        ROOT / "reader/subtraction-kinds-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/intrinsic-motivation/READER-intrinsic-motivation.md",
        ROOT / "scripts/reader-intrinsic-motivation-template.html",
        ROOT / "reader/intrinsic-motivation.html",
        "flow",
    ),
    (
        # 内発的動機とはの英語版（2026-12-25・Claude の訳・工事中）
        ROOT / "knowledge/research/intrinsic-motivation/READER-intrinsic-motivation-en.md",
        ROOT / "scripts/reader-intrinsic-motivation-en-template.html",
        ROOT / "reader/intrinsic-motivation-en.html",
        "flow",
    ),
    (
        # 内発的動機の誤解を、欠けの駆動につなぐ（工事中・アダプタ）。「内発的動機とは」の誤解の章を、言葉を変えずに移した（2026-12-18）
        ROOT / "knowledge/research/intrinsic-motivation/READER-intrinsic-motivation-misreadings.md",
        ROOT / "scripts/reader-intrinsic-motivation-misreadings-template.html",
        ROOT / "reader/intrinsic-motivation-misreadings.html",
        "flow",
    ),
    (
        # 内発的動機の誤解を、欠けの駆動につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/intrinsic-motivation/READER-intrinsic-motivation-misreadings-en.md",
        ROOT / "scripts/reader-intrinsic-motivation-misreadings-en-template.html",
        ROOT / "reader/intrinsic-motivation-misreadings-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/psychological-safety/READER-psychological-safety.md",
        ROOT / "scripts/reader-psychological-safety-template.html",
        ROOT / "reader/psychological-safety.html",
        "flow",
    ),
    (
        # 英語版（違和感帳 i20261113113814dxq・2026-11-14）。日本語の正本を直したら、同じ作業でこちらも直す
        ROOT / "knowledge/research/psychological-safety/READER-psychological-safety-en.md",
        ROOT / "scripts/reader-psychological-safety-en-template.html",
        ROOT / "reader/psychological-safety-en.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-viewpoints-en.md",
        ROOT / "scripts/reader-ldd-viewpoints-en-template.html",
        ROOT / "reader/ldd-viewpoints-en.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-creation-en.md",
        ROOT / "scripts/reader-ldd-creation-en-template.html",
        ROOT / "reader/ldd-creation-en.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-physics-en.md",
        ROOT / "scripts/reader-ldd-physics-en-template.html",
        ROOT / "reader/ldd-physics-en.html",
        "flow",
    ),
    (
        # Love駆動開発の章を別ページに分けた（2026-12-13）。元のページの前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-unconscious-en.md",
        ROOT / "scripts/reader-ldd-unconscious-en-template.html",
        ROOT / "reader/ldd-unconscious-en.html",
        "flow",
    ),
    (
        # 第七部の章「事業の言葉は、どこで誤解されるか」を別ページに分けた（2026-12-13）。
        # 元のページの前に作る（<!--MOVED-ANCHORS--> の表）。出典は元のページの後の出典と参照の一覧に入る
        ROOT / "knowledge/research/love-driven-dev/READER-business-words-en.md",
        ROOT / "scripts/reader-business-words-en-template.html",
        ROOT / "reader/business-words-en.html",
        "flow",
    ),
    (
        # Love駆動開発の定義の英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-concept-en.md",
        ROOT / "scripts/reader-ldd-concept-en-template.html",
        ROOT / "reader/ldd-concept-en.html",
        "flow",
    ),
    (
        # Love と呼びたいものの英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-love-en.md",
        ROOT / "scripts/reader-ldd-love-en-template.html",
        ROOT / "reader/ldd-love-en.html",
        "flow",
    ),
    (
        # 入力を整えるの英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-input-en.md",
        ROOT / "scripts/reader-ldd-input-en-template.html",
        ROOT / "reader/ldd-input-en.html",
        "flow",
    ),
    (
        # 「経営学は、何を駆動源と見てきたか」の英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-drivers-en.md",
        ROOT / "scripts/reader-ldd-drivers-en-template.html",
        ROOT / "reader/ldd-drivers-en.html",
        "flow",
    ),
    (
        # 「開発をどう見るか」の英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-development-en.md",
        ROOT / "scripts/reader-ldd-development-en-template.html",
        ROOT / "reader/ldd-development-en.html",
        "flow",
    ),
    (
        # 「鍛える・修行する」の英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-practice-en.md",
        ROOT / "scripts/reader-ldd-practice-en-template.html",
        ROOT / "reader/ldd-practice-en.html",
        "flow",
    ),
    (
        # 「ほかの人の論と、どこが違って見えるか」の英語版（2026-12-23）。英語の読み物の前に作る（<!--MOVED-ANCHORS--> の表）
        ROOT / "knowledge/research/love-driven-dev/READER-ldd-compare-en.md",
        ROOT / "scripts/reader-ldd-compare-en-template.html",
        ROOT / "reader/ldd-compare-en.html",
        "flow",
    ),
    (
        # 英語版（違和感帳 i20261113220707n4w・2026-11-14）。日本語版に毎回は追いつかない。英訳した日本語版の版はテンプレートに書く
        ROOT / "knowledge/research/love-driven-dev/READER-love-driven-dev-en.md",
        ROOT / "scripts/reader-love-driven-dev-en-template.html",
        ROOT / "reader/love-driven-dev-en.html",
        "flow",
    ),
    (
        # 巻末の出典と参照を別ページに分けた（2026-12-13）。元のページの後に作る（collect_refs の REFS_STASH）
        ROOT / "knowledge/research/love-driven-dev/READER-love-driven-dev-refs-en.md",
        ROOT / "scripts/reader-love-driven-dev-refs-en-template.html",
        ROOT / "reader/love-driven-dev-refs-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/management-drivers/READER-management-drivers.md",
        ROOT / "scripts/reader-management-drivers-template.html",
        ROOT / "reader/management-drivers.html",
        "flow",
    ),
    (
        # 経営学の考え方は、どこまで効くかの英語版（2026-12-25・Claude の訳・工事中）
        ROOT / "knowledge/research/management-drivers/READER-management-drivers-en.md",
        ROOT / "scripts/reader-management-drivers-en-template.html",
        ROOT / "reader/management-drivers-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/mintzberg-schools/READER-mintzberg-schools.md",
        ROOT / "scripts/reader-mintzberg-schools-template.html",
        ROOT / "reader/mintzberg-schools.html",
        "flow",
    ),
    (
        # ミンツバーグの学派を、駆動源と創造の流れにつなぐの英語版（2026-12-25・Claude の訳・工事中）
        ROOT / "knowledge/research/mintzberg-schools/READER-mintzberg-schools-en.md",
        ROOT / "scripts/reader-mintzberg-schools-en-template.html",
        ROOT / "reader/mintzberg-schools-en.html",
        "flow",
    ),
    (
        # 目撃者とは（工事中）。sākṣin の語の来歴と、ウィルバーの目撃者・引いた原典・自己と同じとするかを原典で並べる概念ページ（2026-12-18）
        ROOT / "knowledge/research/witness/READER-witness.md",
        ROOT / "scripts/reader-witness-template.html",
        ROOT / "reader/witness.html",
        "flow",
    ),
    (
        # 目撃者とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/witness/READER-witness-en.md",
        ROOT / "scripts/reader-witness-en-template.html",
        ROOT / "reader/witness-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/witness-and-code/READER-witness-and-code.md",
        ROOT / "scripts/reader-witness-and-code-template.html",
        ROOT / "reader/witness-and-code.html",
        "flow",
    ),
    (
        # 自己を、計算機科学の言葉につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/witness-and-code/READER-witness-and-code-en.md",
        ROOT / "scripts/reader-witness-and-code-en-template.html",
        ROOT / "reader/witness-and-code-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/anxiety/READER-anxiety.md",
        ROOT / "scripts/reader-anxiety-template.html",
        ROOT / "reader/anxiety.html",
        "flow",
    ),
    (
        # 不安とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/anxiety/READER-anxiety-en.md",
        ROOT / "scripts/reader-anxiety-en-template.html",
        ROOT / "reader/anxiety-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/forgiveness-salvation/READER-forgiveness-salvation.md",
        ROOT / "scripts/reader-forgiveness-salvation-template.html",
        ROOT / "reader/forgiveness-salvation.html",
        "flow",
    ),
    (
        # 赦しと救いとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/forgiveness-salvation/READER-forgiveness-salvation-en.md",
        ROOT / "scripts/reader-forgiveness-salvation-en-template.html",
        ROOT / "reader/forgiveness-salvation-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/anshin/READER-anshin.md",
        ROOT / "scripts/reader-anshin-template.html",
        ROOT / "reader/anshin.html",
        "flow",
    ),
    (
        # 安心とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/anshin/READER-anshin-en.md",
        ROOT / "scripts/reader-anshin-en-template.html",
        ROOT / "reader/anshin-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/peirce-love-abduction/READER-peirce-love-abduction.md",
        ROOT / "scripts/reader-peirce-love-abduction-template.html",
        ROOT / "reader/peirce-love-abduction.html",
        "flow",
    ),
    (
        # パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/peirce-love-abduction/READER-peirce-love-abduction-en.md",
        ROOT / "scripts/reader-peirce-love-abduction-en-template.html",
        ROOT / "reader/peirce-love-abduction-en.html",
        "flow",
    ),
    (
        # 訳の本文は peirce-1893-evolutionary-love.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-peirce-evolutionary-love-ja.md",
        ROOT / "scripts/reader-peirce-evolutionary-love-ja-template.html",
        ROOT / "translations/peirce-evolutionary-love-ja.html",
        "flow",
    ),
    (
        # 訳の本文は peirce-1892-law-of-mind.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-peirce-law-of-mind-ja.md",
        ROOT / "scripts/reader-peirce-law-of-mind-ja-template.html",
        ROOT / "translations/peirce-law-of-mind-ja.html",
        "flow",
    ),
    (
        # 訳の本文は peirce-1892-mans-glassy-essence.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-peirce-glassy-essence-ja.md",
        ROOT / "scripts/reader-peirce-glassy-essence-ja-template.html",
        ROOT / "translations/peirce-glassy-essence-ja.html",
        "flow",
    ),
    (
        # 訳の本文は carus-1892-onslaught-on-necessity.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-carus-onslaught-on-necessity-ja.md",
        ROOT / "scripts/reader-carus-onslaught-on-necessity-ja-template.html",
        ROOT / "translations/carus-onslaught-on-necessity-ja.html",
        "flow",
    ),
    (
        # 訳の本文は james-1863-substance-and-shadow.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-james-substance-and-shadow-ja.md",
        ROOT / "scripts/reader-james-substance-and-shadow-ja-template.html",
        ROOT / "translations/james-substance-and-shadow-ja.html",
        "flow",
    ),
    (
        # 訳の本文は newcomb-1886-principles-of-political-economy.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-newcomb-political-economy-ja.md",
        ROOT / "scripts/reader-newcomb-political-economy-ja-template.html",
        ROOT / "translations/newcomb-political-economy-ja.html",
        "flow",
    ),
    (
        # 訳の本文は darwin-1861-historical-sketch.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-darwin-historical-sketch-ja.md",
        ROOT / "scripts/reader-darwin-historical-sketch-ja-template.html",
        ROOT / "translations/darwin-historical-sketch-ja.html",
        "flow",
    ),
    (
        # 訳の本文は darwin-1858-tendency-of-species.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-darwin-wallace-1858-ja.md",
        ROOT / "scripts/reader-darwin-wallace-1858-ja-template.html",
        ROOT / "translations/darwin-wallace-1858-ja.html",
        "flow",
    ),
    (
        # 訳の本文は herschel-1850-quetelet-on-probabilities.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-herschel-quetelet-probabilities-ja.md",
        ROOT / "scripts/reader-herschel-quetelet-probabilities-ja-template.html",
        ROOT / "translations/herschel-quetelet-probabilities-ja.html",
        "flow",
    ),
    (
        # 訳の本文は mandeville-1714-fable-of-the-bees.md（原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-mandeville-grumbling-hive-ja.md",
        ROOT / "scripts/reader-mandeville-grumbling-hive-ja-template.html",
        ROOT / "translations/mandeville-grumbling-hive-ja.html",
        "flow",
    ),
    (
        # 訳の本文は kolliker-1864-darwinsche-schopfungstheorie.md（原文〔独語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-kolliker-darwinsche-schopfungstheorie-ja.md",
        ROOT / "scripts/reader-kolliker-darwinsche-schopfungstheorie-ja-template.html",
        ROOT / "translations/kolliker-darwinsche-schopfungstheorie-ja.html",
        "flow",
    ),
    (
        # 訳の本文は helmholtz-1847-erhaltung-der-kraft.md（原文〔独語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-helmholtz-erhaltung-der-kraft-ja.md",
        ROOT / "scripts/reader-helmholtz-erhaltung-der-kraft-ja-template.html",
        ROOT / "translations/helmholtz-erhaltung-der-kraft-ja.html",
        "flow",
    ),
    (
        # 訳の本文は clausius-1850-bewegende-kraft-der-warme.md（原文〔独語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-clausius-bewegende-kraft-der-warme-ja.md",
        ROOT / "scripts/reader-clausius-bewegende-kraft-der-warme-ja-template.html",
        ROOT / "translations/clausius-bewegende-kraft-der-warme-ja.html",
        "flow",
    ),
    (
        # 訳の本文は rankine-1850-mechanical-action-of-heat.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-rankine-mechanical-action-of-heat-ja.md",
        ROOT / "scripts/reader-rankine-mechanical-action-of-heat-ja-template.html",
        ROOT / "translations/rankine-mechanical-action-of-heat-ja.html",
        "flow",
    ),
    (
        # 訳の本文は mansel-1858-limits-of-religious-thought.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-mansel-limits-of-religious-thought-ja.md",
        ROOT / "scripts/reader-mansel-limits-of-religious-thought-ja-template.html",
        ROOT / "translations/mansel-limits-of-religious-thought-ja.html",
        "flow",
    ),
    (
        # 訳の本文は mill-1865-examination-of-hamilton.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-mill-examination-of-hamilton-ja.md",
        ROOT / "scripts/reader-mill-examination-of-hamilton-ja-template.html",
        ROOT / "translations/mill-examination-of-hamilton-ja.html",
        "flow",
    ),
    (
        # 訳の本文は hamilton-1829-philosophy-of-the-unconditioned.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-hamilton-philosophy-of-the-unconditioned-ja.md",
        ROOT / "scripts/reader-hamilton-philosophy-of-the-unconditioned-ja-template.html",
        ROOT / "translations/hamilton-philosophy-of-the-unconditioned-ja.html",
        "flow",
    ),
    (
        # 訳の本文は kronig-1856-theorie-der-gase.md（原文〔独語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-kronig-theorie-der-gase-ja.md",
        ROOT / "scripts/reader-kronig-theorie-der-gase-ja-template.html",
        ROOT / "translations/kronig-theorie-der-gase-ja.html",
        "flow",
    ),
    (
        # 訳の本文は clausius-1857-art-der-bewegung.md（原文〔独語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-clausius-art-der-bewegung-ja.md",
        ROOT / "scripts/reader-clausius-art-der-bewegung-ja-template.html",
        ROOT / "translations/clausius-art-der-bewegung-ja.html",
        "flow",
    ),
    (
        # 訳の本文は maxwell-1860-dynamical-theory-of-gases.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-maxwell-dynamical-theory-of-gases-ja.md",
        ROOT / "scripts/reader-maxwell-dynamical-theory-of-gases-ja-template.html",
        ROOT / "translations/maxwell-dynamical-theory-of-gases-ja.html",
        "flow",
    ),
    (
        # 訳の本文は buckle-1857-history-of-civilization-in-england.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-buckle-history-of-civilization-ja.md",
        ROOT / "scripts/reader-buckle-history-of-civilization-ja-template.html",
        ROOT / "translations/buckle-history-of-civilization-ja.html",
        "flow",
    ),
    (
        # 訳の本文は herapath-1847-mathematical-physics.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-herapath-mathematical-physics-ja.md",
        ROOT / "scripts/reader-herapath-mathematical-physics-ja-template.html",
        ROOT / "translations/herapath-mathematical-physics-ja.html",
        "flow",
    ),
    (
        # 訳の本文は quetelet-1846-lettres-sur-la-theorie-des-probabilites.md（原文〔仏語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-quetelet-lettres-probabilites-ja.md",
        ROOT / "scripts/reader-quetelet-lettres-probabilites-ja-template.html",
        ROOT / "translations/quetelet-lettres-probabilites-ja.html",
        "flow",
    ),
    (
        # 訳の本文は draper-1863-history-of-intellectual-development-of-europe.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-draper-intellectual-development-ja.md",
        ROOT / "scripts/reader-draper-intellectual-development-ja-template.html",
        ROOT / "translations/draper-intellectual-development-ja.html",
        "flow",
    ),
    (
        # 訳の本文は thomson-1880-heat.md（原文〔英語〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-thomson-heat-ja.md",
        ROOT / "scripts/reader-thomson-heat-ja-template.html",
        ROOT / "translations/thomson-heat-ja.html",
        "flow",
    ),
    (
        # 訳の本文は weismann-1886-significance-of-sexual-reproduction.md（原文〔英訳 1889〕と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-weismann-significance-of-sexual-reproduction-ja.md",
        ROOT / "scripts/reader-weismann-significance-of-sexual-reproduction-ja-template.html",
        ROOT / "translations/weismann-significance-of-sexual-reproduction-ja.html",
        "flow",
    ),
    (
        # 訳の本文は naegeli-1884-mechanisch-physiologische-theorie-der-abstammungslehre.md（独語の原文と訳の対訳）から <!--JA-TEXT:…--> で差し込む
        ROOT / "knowledge/research/translation-pages/READER-naegeli-abstammungslehre-ja.md",
        ROOT / "scripts/reader-naegeli-abstammungslehre-ja-template.html",
        ROOT / "translations/naegeli-abstammungslehre-ja.html",
        "flow",
    ),
    (
        # 読む順のリンク集。鍵の文の対訳は william-james-*.md（原文と訳）から <!--JA-TEXT:…--> で差し込む（#189）
        ROOT / "knowledge/research/translation-pages/READER-william-james-self-ja.md",
        ROOT / "scripts/reader-william-james-self-ja-template.html",
        ROOT / "translations/william-james-self-ja.html",
        "flow",
    ),
    (
        # 仮説思考とは（工事中）。創造的思考とはの第二部・第三部（デューイ・パース・駆動源）を移して立てた概念ページ（2026-12-18・#270）
        ROOT / "knowledge/research/hypothesis-thinking/READER-hypothesis-thinking.md",
        ROOT / "scripts/reader-hypothesis-thinking-template.html",
        ROOT / "reader/hypothesis-thinking.html",
        "flow",
    ),
    (
        # 仮説思考とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/hypothesis-thinking/READER-hypothesis-thinking-en.md",
        ROOT / "scripts/reader-hypothesis-thinking-en-template.html",
        ROOT / "reader/hypothesis-thinking-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/creative-thinking/READER-creative-thinking.md",
        ROOT / "scripts/reader-creative-thinking-template.html",
        ROOT / "reader/creative-thinking.html",
        "flow",
    ),
    (
        # 英語版（Claude の訳・2026-12-14）。日本語版と同じく工事中で noindex。日本語版を直したら、同じ作業で合わせる
        ROOT / "knowledge/research/creative-thinking/READER-creative-thinking-en.md",
        ROOT / "scripts/reader-creative-thinking-en-template.html",
        ROOT / "reader/creative-thinking-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/via-vulnerability/READER-via-vulnerability.md",
        ROOT / "scripts/reader-via-vulnerability-template.html",
        ROOT / "reader/via-vulnerability.html",
        "flow",
    ),
    (
        # 脆弱性から、全体を知るの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/via-vulnerability/READER-via-vulnerability-en.md",
        ROOT / "scripts/reader-via-vulnerability-en-template.html",
        ROOT / "reader/via-vulnerability-en.html",
        "flow",
    ),
    (
        # 脆弱性とは（工事中・標準ライブラリ）。読み物「脆弱性から、全体を知る」の脆弱性の語の章を、言葉を変えずに移した概念ページ（2026-12-17）
        ROOT / "knowledge/research/vulnerability/READER-vulnerability.md",
        ROOT / "scripts/reader-vulnerability-template.html",
        ROOT / "reader/vulnerability.html",
        "flow",
    ),
    (
        # 脆弱性とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/vulnerability/READER-vulnerability-en.md",
        ROOT / "scripts/reader-vulnerability-en-template.html",
        ROOT / "reader/vulnerability-en.html",
        "flow",
    ),
    (
        # 脆弱性を見つめる問いと、使う先（工事中・やり方）。読み物「脆弱性から、全体を知る」の問いと使う先の章を、言葉を変えずに移した（2026-12-17）
        ROOT / "knowledge/research/via-vulnerability/READER-vulnerability-questions.md",
        ROOT / "scripts/reader-vulnerability-questions-template.html",
        ROOT / "reader/vulnerability-questions.html",
        "flow",
    ),
    (
        # 脆弱性を見つめる問いと、使う先の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/via-vulnerability/READER-vulnerability-questions-en.md",
        ROOT / "scripts/reader-vulnerability-questions-en-template.html",
        ROOT / "reader/vulnerability-questions-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/beauty/READER-beauty.md",
        ROOT / "scripts/reader-beauty-template.html",
        ROOT / "reader/beauty.html",
        "flow",
    ),
    (
        # 美とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/beauty/READER-beauty-en.md",
        ROOT / "scripts/reader-beauty-en-template.html",
        ROOT / "reader/beauty-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/julia-potential/READER-julia-potential.md",
        ROOT / "scripts/reader-julia-potential-template.html",
        ROOT / "reader/julia-potential.html",
        "flow",
    ),
    (
        # 起業家の漸化式と、ジュリア集合の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/julia-potential/READER-julia-potential-en.md",
        ROOT / "scripts/reader-julia-potential-en-template.html",
        ROOT / "reader/julia-potential-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/no-road-ahead/READER-no-road-ahead.md",
        ROOT / "scripts/reader-no-road-ahead-template.html",
        ROOT / "reader/no-road-ahead.html",
        "flow",
    ),
    (
        # 時間とは：時間の向き - 僕の前に道はないの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/no-road-ahead/READER-no-road-ahead-en.md",
        ROOT / "scripts/reader-no-road-ahead-en-template.html",
        ROOT / "reader/no-road-ahead-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/life-drivers/READER-life-drivers.md",
        ROOT / "scripts/reader-life-drivers-template.html",
        ROOT / "reader/life-drivers.html",
        "flow",
    ),
    (
        # 駆動源とは：人生の駆動源は、何として見られてきたかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/life-drivers/READER-life-drivers-en.md",
        ROOT / "scripts/reader-life-drivers-en-template.html",
        ROOT / "reader/life-drivers-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/to-james/READER-to-james.md",
        ROOT / "scripts/reader-to-james-template.html",
        ROOT / "reader/to-james.html",
        "flow",
    ),
    (
        # ジェームズに辿り着くまでの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/to-james/READER-to-james-en.md",
        ROOT / "scripts/reader-to-james-en-template.html",
        ROOT / "reader/to-james-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/vibe-to-code/READER-vibe-to-code.md",
        ROOT / "scripts/reader-vibe-to-code-template.html",
        ROOT / "reader/vibe-to-code.html",
        "flow",
    ),
    (
        # Vibe to Code と並べて見る、pjdhiro のやり方の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/vibe-to-code/READER-vibe-to-code-en.md",
        ROOT / "scripts/reader-vibe-to-code-en-template.html",
        ROOT / "reader/vibe-to-code-en.html",
        "flow",
    ),
    (
        # AI協働の進め方（分類「AI 協働のやり方」の正本・やり方の紹介のページ・2026-12-14）。
        # Love駆動開発の巻末の節 #ldd-collab から、サイト全体に当たる所を分けた
        ROOT / "knowledge/research/ai-collab/READER-ai-collab.md",
        ROOT / "scripts/reader-ai-collab-template.html",
        ROOT / "ai-collab/ai-collab.html",
        "flow",
    ),
    (
        # 英語版（Claude の訳・2026-12-14）。日本語版を直したら、同じ作業で合わせる
        ROOT / "knowledge/research/ai-collab/READER-ai-collab-en.md",
        ROOT / "scripts/reader-ai-collab-en-template.html",
        ROOT / "ai-collab/ai-collab-en.html",
        "flow",
    ),
    (
        # AI 壁打ちを調査に使う（分類「AI 協働のやり方」の単発の記事・やり方の紹介のページ・2026-12-13）。
        # 検索の語と読む人の興味に合わせた視点で repo を切り取る。repo にあるものと引いた出典だけで組む
        ROOT / "knowledge/research/ai-kabeuchi/READER-ai-kabeuchi.md",
        ROOT / "scripts/reader-ai-kabeuchi-template.html",
        ROOT / "ai-collab/ai-kabeuchi.html",
        "flow",
    ),
    (
        # 英語版（Claude の訳・2026-12-13）。日本語版を直したら、同じ作業で合わせる
        ROOT / "knowledge/research/ai-kabeuchi/READER-ai-kabeuchi-en.md",
        ROOT / "scripts/reader-ai-kabeuchi-en-template.html",
        ROOT / "ai-collab/ai-kabeuchi-en.html",
        "flow",
    ),
    (
        # AI 壁打ちで自己分析（分類「AI 協働のやり方」のノート・カテゴリ AI 壁打ち・やり方の紹介のページ・2026-12-14）。
        # 検索の語（ai 壁打ち 自己分析）に合わせた視点で、私というアプリを、読めるようにした一年・心の現状分析手法から切り取る
        ROOT / "knowledge/research/ai-kabeuchi-self/READER-ai-kabeuchi-self.md",
        ROOT / "scripts/reader-ai-kabeuchi-self-template.html",
        ROOT / "ai-collab/ai-kabeuchi-self.html",
        "flow",
    ),
    (
        # 英語版（Claude の訳・2026-12-14）。日本語版を直したら、同じ作業で合わせる
        ROOT / "knowledge/research/ai-kabeuchi-self/READER-ai-kabeuchi-self-en.md",
        ROOT / "scripts/reader-ai-kabeuchi-self-en-template.html",
        ROOT / "ai-collab/ai-kabeuchi-self-en.html",
        "flow",
    ),
    (
        # AI と 42 日の事例 1／3（分類「AI 協働のやり方」のノート・カテゴリ ログ・工事中・2026-12-18）。日本語だけ
        ROOT / "knowledge/research/ai-42days/READER-ai-42days-1.md",
        ROOT / "scripts/reader-ai-42days-1-template.html",
        ROOT / "ai-collab/ai-42days-1.html",
        "flow",
    ),
    (
        # AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインするの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-42days/READER-ai-42days-1-en.md",
        ROOT / "scripts/reader-ai-42days-1-en-template.html",
        ROOT / "ai-collab/ai-42days-1-en.html",
        "flow",
    ),
    (
        # AI と 42 日の事例 2／3（分類「AI 協働のやり方」のノート・カテゴリ 全体の進め方・工事中・2026-12-18）。日本語だけ
        ROOT / "knowledge/research/ai-42days/READER-ai-42days-2.md",
        ROOT / "scripts/reader-ai-42days-2-template.html",
        ROOT / "ai-collab/ai-42days-2.html",
        "flow",
    ),
    (
        # AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書くの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-42days/READER-ai-42days-2-en.md",
        ROOT / "scripts/reader-ai-42days-2-en-template.html",
        ROOT / "ai-collab/ai-42days-2-en.html",
        "flow",
    ),
    (
        # AI と 42 日の事例 3／3（分類「AI 協働のやり方」のノート・カテゴリ テスト・工事中・2026-12-18）。日本語だけ
        ROOT / "knowledge/research/ai-42days/READER-ai-42days-3.md",
        ROOT / "scripts/reader-ai-42days-3-template.html",
        ROOT / "ai-collab/ai-42days-3.html",
        "flow",
    ),
    (
        # AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直すの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-42days/READER-ai-42days-3-en.md",
        ROOT / "scripts/reader-ai-42days-3-en-template.html",
        ROOT / "ai-collab/ai-42days-3-en.html",
        "flow",
    ),
    (
        # AI に OJT（分類「AI 協働のやり方」のノート・カテゴリ 全体の進め方・随時更新中・2026-12-30）。日本語だけ
        ROOT / "knowledge/research/ai-ojt/READER-ai-ojt.md",
        ROOT / "scripts/reader-ai-ojt-template.html",
        ROOT / "ai-collab/ai-ojt.html",
        "flow",
    ),
    (
        # AI に OJT：ファサードパターンのやり方を表出化した七週間のケーススタディの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-ojt/READER-ai-ojt-en.md",
        ROOT / "scripts/reader-ai-ojt-en-template.html",
        ROOT / "ai-collab/ai-ojt-en.html",
        "flow",
    ),
    (
        # AI協働の構想（分類「AI 協働のやり方」のノート・カテゴリ ログ・随時更新中・2026-12-30。12-31 に検索に出した）。日本語だけ
        ROOT / "knowledge/research/ai-use-2months/READER-ai-use-2months.md",
        ROOT / "scripts/reader-ai-use-2months-template.html",
        ROOT / "ai-collab/ai-use-2months.html",
        "flow",
    ),
    (
        # AI協働の構想：二か月やってみたら、できそうなことが見えてきたの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-use-2months/READER-ai-use-2months-en.md",
        ROOT / "scripts/reader-ai-use-2months-en-template.html",
        ROOT / "ai-collab/ai-use-2months-en.html",
        "flow",
    ),
    (
        # AI 協働状況のテスト（分類「AI 協働のやり方」のノート・カテゴリ テスト・随時更新中・2026-12-19。12-20 に検索に出した）。日本語だけ
        ROOT / "knowledge/research/ai-10x-2027/READER-ai-10x-2027.md",
        ROOT / "scripts/reader-ai-10x-2027-template.html",
        ROOT / "ai-collab/ai-10x-2027.html",
        "flow",
    ),
    (
        # AI 協働状況のテスト：Claude Code と一人の repo を、Gil の 2027 年の見立てに照らすの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-10x-2027/READER-ai-10x-2027-en.md",
        ROOT / "scripts/reader-ai-10x-2027-en-template.html",
        ROOT / "ai-collab/ai-10x-2027-en.html",
        "flow",
    ),
    (
        # AI 協働状況のテスト：Boris Cherny の 12 項目（分類「AI 協働のやり方」のノート・カテゴリ テスト・推敲中・内容確定・2026-12-24）。日本語だけ
        ROOT / "knowledge/research/ai-cherny-12/READER-ai-cherny-12.md",
        ROOT / "scripts/reader-ai-cherny-12-template.html",
        ROOT / "ai-collab/ai-cherny-12.html",
        "flow",
    ),
    (
        # AI 協働状況のテスト：一人の repo の作業を、Claude Code を作った Boris Cherny の 12 項目に照らすの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-cherny-12/READER-ai-cherny-12-en.md",
        ROOT / "scripts/reader-ai-cherny-12-en-template.html",
        ROOT / "ai-collab/ai-cherny-12-en.html",
        "flow",
    ),
    (
        # AI と理解負債（AI協働のやり方のノート・AI 10X のノートの 2・3 章から分けた・工事中・2026-12-19）
        ROOT / "knowledge/research/ai-comprehension-debt/READER-ai-comprehension-debt.md",
        ROOT / "scripts/reader-ai-comprehension-debt-template.html",
        ROOT / "ai-collab/ai-comprehension-debt.html",
        "flow",
    ),
    (
        # AI と理解負債：どこで借りて、どこで返すかを、全体で見るの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-comprehension-debt/READER-ai-comprehension-debt-en.md",
        ROOT / "scripts/reader-ai-comprehension-debt-en-template.html",
        ROOT / "ai-collab/ai-comprehension-debt-en.html",
        "flow",
    ),
    (
        # エフェクチュエーションを実際にやるときの、細かな知識（ガイド・旧題「何をつくるかと、何を観るか」・日本語だけ・2026-12-14・付箋 i20261214081022ew4）
        ROOT / "knowledge/research/psyche-effectuation/READER-psyche-effectuation.md",
        ROOT / "scripts/reader-psyche-effectuation-template.html",
        ROOT / "reader/psyche-effectuation.html",
        "flow",
    ),
    (
        # エフェクチュエーションを実際にやるときの、細かな知識の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/psyche-effectuation/READER-psyche-effectuation-en.md",
        ROOT / "scripts/reader-psyche-effectuation-en-template.html",
        ROOT / "reader/psyche-effectuation-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/reading-directions/READER-reading-directions.md",
        ROOT / "scripts/reader-reading-directions-template.html",
        ROOT / "reader/reading-directions.html",
        "flow",
    ),
    (
        # Claude から LLM への申し送りの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/reading-directions/READER-reading-directions-en.md",
        ROOT / "scripts/reader-reading-directions-en-template.html",
        ROOT / "reader/reading-directions-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/capacity-after-ai/READER-capacity-after-ai.md",
        ROOT / "scripts/reader-capacity-after-ai-template.html",
        ROOT / "reader/capacity-after-ai.html",
        "flow",
    ),
    (
        # AI の時代に、差になるスキルは何かの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/capacity-after-ai/READER-capacity-after-ai-en.md",
        ROOT / "scripts/reader-capacity-after-ai-en-template.html",
        ROOT / "reader/capacity-after-ai-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/good-self-destruction/READER-good-self-destruction.md",
        ROOT / "scripts/reader-good-self-destruction-template.html",
        ROOT / "reader/good-self-destruction.html",
        "flow",
    ),
    (
        # 良いの自滅の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/good-self-destruction/READER-good-self-destruction-en.md",
        ROOT / "scripts/reader-good-self-destruction-en-template.html",
        ROOT / "reader/good-self-destruction-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/self-realization/READER-self-realization.md",
        ROOT / "scripts/reader-self-realization-template.html",
        ROOT / "reader/self-realization.html",
        "flow",
    ),
    (
        # 自己実現とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/self-realization/READER-self-realization-en.md",
        ROOT / "scripts/reader-self-realization-en-template.html",
        ROOT / "reader/self-realization-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/psychological-well-being/READER-psychological-well-being.md",
        ROOT / "scripts/reader-psychological-well-being-template.html",
        ROOT / "reader/psychological-well-being.html",
        "flow",
    ),
    (
        # 心理的ウェルビーイングとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/psychological-well-being/READER-psychological-well-being-en.md",
        ROOT / "scripts/reader-psychological-well-being-en-template.html",
        ROOT / "reader/psychological-well-being-en.html",
        "flow",
    ),
    (
        # プロジェクトデザインとは（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/what-is-project-design/READER-what-is-project-design.md",
        ROOT / "scripts/reader-what-is-project-design-template.html",
        ROOT / "reader/what-is-project-design.html",
        "flow",
    ),
    (
        # プロジェクトデザインとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/what-is-project-design/READER-what-is-project-design-en.md",
        ROOT / "scripts/reader-what-is-project-design-en-template.html",
        ROOT / "reader/what-is-project-design-en.html",
        "flow",
    ),
    (
        # プロジェクトの語は、どこで取り違えられるか（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/project-word-misreadings/READER-project-word-misreadings.md",
        ROOT / "scripts/reader-project-word-misreadings-template.html",
        ROOT / "reader/project-word-misreadings.html",
        "flow",
    ),
    (
        # プロジェクトの語は、どこで取り違えられるかの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/project-word-misreadings/READER-project-word-misreadings-en.md",
        ROOT / "scripts/reader-project-word-misreadings-en-template.html",
        ROOT / "reader/project-word-misreadings-en.html",
        "flow",
    ),
    (
        # 知識の境目とは（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/knowledge-boundaries/READER-knowledge-boundaries.md",
        ROOT / "scripts/reader-knowledge-boundaries-template.html",
        ROOT / "reader/knowledge-boundaries.html",
        "flow",
    ),
    (
        # 知識の境目とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/knowledge-boundaries/READER-knowledge-boundaries-en.md",
        ROOT / "scripts/reader-knowledge-boundaries-en-template.html",
        ROOT / "reader/knowledge-boundaries-en.html",
        "flow",
    ),
    (
        # 境界物とは（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/boundary-objects/READER-boundary-objects.md",
        ROOT / "scripts/reader-boundary-objects-template.html",
        ROOT / "reader/boundary-objects.html",
        "flow",
    ),
    (
        # 境界物とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/boundary-objects/READER-boundary-objects-en.md",
        ROOT / "scripts/reader-boundary-objects-en-template.html",
        ROOT / "reader/boundary-objects-en.html",
        "flow",
    ),
    (
        # 境界物の論を、AI と働く場につなぐ（アダプタ・工事中・noindex・2026-12-20）
        ROOT / "knowledge/research/boundary-objects-ai/READER-boundary-objects-ai.md",
        ROOT / "scripts/reader-boundary-objects-ai-template.html",
        ROOT / "reader/boundary-objects-ai.html",
        "flow",
    ),
    (
        # 境界物の論を、AI と働く場につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/boundary-objects-ai/READER-boundary-objects-ai-en.md",
        ROOT / "scripts/reader-boundary-objects-ai-en-template.html",
        ROOT / "reader/boundary-objects-ai-en.html",
        "flow",
    ),
    (
        # 負債の形とは（自作ライブラリ・工事中・noindex・2026-12-24）。五つの負債への当てはめは debt-shapes.html
        ROOT / "knowledge/research/shape-of-debt/READER-shape-of-debt.md",
        ROOT / "scripts/reader-shape-of-debt-template.html",
        ROOT / "reader/shape-of-debt.html",
        "flow",
    ),
    (
        # 負債の形とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/shape-of-debt/READER-shape-of-debt-en.md",
        ROOT / "scripts/reader-shape-of-debt-en-template.html",
        ROOT / "reader/shape-of-debt-en.html",
        "flow",
    ),
    (
        # 技術・経営・心・理解の負債を、負債の形につなぐ（アダプタ・工事中・noindex・2026-12-20）。清算のページの比べる表を移した
        ROOT / "knowledge/research/debt-shapes/READER-debt-shapes.md",
        ROOT / "scripts/reader-debt-shapes-template.html",
        ROOT / "reader/debt-shapes.html",
        "flow",
    ),
    (
        # 技術・経営・心・理解の負債を、負債の形につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/debt-shapes/READER-debt-shapes-en.md",
        ROOT / "scripts/reader-debt-shapes-en-template.html",
        ROOT / "reader/debt-shapes-en.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターン：ステート（やり方・工事中・noindex・2026-12-30。対象は心に限らない）
        ROOT / "knowledge/research/project-pattern-state-howto/READER-project-pattern-state-howto.md",
        ROOT / "scripts/reader-project-pattern-state-howto-template.html",
        ROOT / "reader/project-pattern-state-howto.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターン：ステートの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/project-pattern-state-howto/READER-project-pattern-state-howto-en.md",
        ROOT / "scripts/reader-project-pattern-state-howto-en-template.html",
        ROOT / "reader/project-pattern-state-howto-en.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターン：アダプター（やり方・工事中・noindex・2026-12-24）
        ROOT / "knowledge/research/project-pattern-adapter/READER-project-pattern-adapter.md",
        ROOT / "scripts/reader-project-pattern-adapter-template.html",
        ROOT / "reader/project-pattern-adapter.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターン：アダプターの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/project-pattern-adapter/READER-project-pattern-adapter-en.md",
        ROOT / "scripts/reader-project-pattern-adapter-en-template.html",
        ROOT / "reader/project-pattern-adapter-en.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターン：ファサード（やり方・工事中・noindex・2026-12-24）
        ROOT / "knowledge/research/project-pattern-facade/READER-project-pattern-facade.md",
        ROOT / "scripts/reader-project-pattern-facade-template.html",
        ROOT / "reader/project-pattern-facade.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターン：ファサードの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/project-pattern-facade/READER-project-pattern-facade-en.md",
        ROOT / "scripts/reader-project-pattern-facade-en-template.html",
        ROOT / "reader/project-pattern-facade-en.html",
        "flow",
    ),
    (
        # テスト駆動開発を、「素朴なテスト駆動開発」につなぐ（アダプタ・題は仮・工事中・noindex・2026-12-28）
        ROOT / "knowledge/research/project-tdd/READER-project-tdd.md",
        ROOT / "scripts/reader-project-tdd-template.html",
        ROOT / "reader/project-tdd.html",
        "flow",
    ),
    (
        # テスト駆動開発を、「素朴なテスト駆動開発」につなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/project-tdd/READER-project-tdd-en.md",
        ROOT / "scripts/reader-project-tdd-en-template.html",
        ROOT / "reader/project-tdd-en.html",
        "flow",
    ),
    (
        # リーダーシップの目次（工事中・noindex・2026-12-30）
        ROOT / "knowledge/research/reader-shelves/READER-leadership-guide.md",
        ROOT / "scripts/reader-leadership-guide-template.html",
        ROOT / "reader/leadership-guide.html",
        "flow",
    ),
    (
        # リーダーシップの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-leadership-guide-en.md",
        ROOT / "scripts/reader-leadership-guide-en-template.html",
        ROOT / "reader/leadership-guide-en.html",
        "flow",
    ),
    (
        # リーダーシップを、能力・行動・現象に読み分ける（アダプタ・工事中・noindex・2026-12-29）
        ROOT / "knowledge/research/leadership-names/READER-leadership-names.md",
        ROOT / "scripts/reader-leadership-names-template.html",
        ROOT / "reader/leadership-names.html",
        "flow",
    ),
    (
        # リーダーシップを、能力・行動・現象に読み分けるの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/leadership-names/READER-leadership-names-en.md",
        ROOT / "scripts/reader-leadership-names-en-template.html",
        ROOT / "reader/leadership-names-en.html",
        "flow",
    ),
    (
        # Falling を、「〇〇な Falling」に読み分ける（アダプタ・名は仮・工事中・noindex・2026-12-30）
        ROOT / "knowledge/research/falling-names/READER-falling-names.md",
        ROOT / "scripts/reader-falling-names-template.html",
        ROOT / "reader/falling-names.html",
        "flow",
    ),
    (
        # Falling を、「〇〇な Falling」に読み分けるの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/falling-names/READER-falling-names-en.md",
        ROOT / "scripts/reader-falling-names-en-template.html",
        ROOT / "reader/falling-names-en.html",
        "flow",
    ),
    (
        # 「素朴なテスト駆動開発」のやり方（やり方・工事中・noindex・2026-12-29）
        ROOT / "knowledge/research/naive-tdd/READER-naive-tdd.md",
        ROOT / "scripts/reader-naive-tdd-template.html",
        ROOT / "reader/naive-tdd.html",
        "flow",
    ),
    (
        # 「素朴なテスト駆動開発」のやり方の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/naive-tdd/READER-naive-tdd-en.md",
        ROOT / "scripts/reader-naive-tdd-en-template.html",
        ROOT / "reader/naive-tdd-en.html",
        "flow",
    ),
    (
        # 二つの物語で、心の状態の移り変わりを見る（記録・工事中・noindex・題は仮・2026-12-30）
        ROOT / "knowledge/research/state-loop-cases/READER-state-loop-cases.md",
        ROOT / "scripts/reader-state-loop-cases-template.html",
        ROOT / "reader/state-loop-cases.html",
        "flow",
    ),
    (
        # 二つの物語で、心の状態の移り変わりを見るの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/state-loop-cases/READER-state-loop-cases-en.md",
        ROOT / "scripts/reader-state-loop-cases-en-template.html",
        ROOT / "reader/state-loop-cases-en.html",
        "flow",
    ),
    (
        # 心の状態遷移を描く（道具・随時更新中・検索に出す・2027-01-01。題は「カスタマージャーニーの感情を、心の状態遷移で描く」・2027-01-02）。印 <!--STATE-FIGURE--> は state_figure_markup.py が組む
        ROOT / "knowledge/research/state-figure/READER-state-figure.md",
        ROOT / "scripts/reader-state-figure-template.html",
        ROOT / "reader/state-figure.html",
        "flow",
    ),
    (
        # 生成とは（標準ライブラリの概念ページ・工事中・noindex・題は仮・2027-01-02）
        ROOT / "knowledge/research/becoming/READER-becoming.md",
        ROOT / "scripts/reader-becoming-template.html",
        ROOT / "reader/becoming.html",
        "flow",
    ),
    (
        # 生成の論を、創造の5段階につなぐ（アダプタ・工事中・noindex・2027-01-02）
        ROOT / "knowledge/research/becoming/READER-becoming-five-stages.md",
        ROOT / "scripts/reader-becoming-five-stages-template.html",
        ROOT / "reader/becoming-five-stages.html",
        "flow",
    ),
    (
        # カスタマージャーニーとは（標準ライブラリの概念ページ・工事中・noindex・2027-01-02・#304）
        ROOT / "knowledge/research/customer-journey/READER-customer-journey.md",
        ROOT / "scripts/reader-customer-journey-template.html",
        ROOT / "reader/customer-journey.html",
        "flow",
    ),
    (
        # 心の状態遷移を、カスタマージャーニーマップにつなぐ（アダプタ・工事中・noindex・2027-01-02・#304）
        ROOT / "knowledge/research/customer-journey/READER-journey-emotion-state.md",
        ROOT / "scripts/reader-journey-emotion-state-template.html",
        ROOT / "reader/journey-emotion-state.html",
        "flow",
    ),
    (
        # 心の状態遷移ギャラリー（アプリの出力の例・工事中・noindex・題は仮・2027-01-02）。印 <!--STATE-GALLERY--> は state_gallery_markup.py が組む
        ROOT / "knowledge/research/state-figure/READER-state-figure-gallery.md",
        ROOT / "scripts/reader-state-figure-gallery-template.html",
        ROOT / "reader/state-figure-gallery.html",
        "flow",
    ),
    (
        # 心の状態遷移を描く（安定版）。CJML の接点を入れる直前（版 1.009・commit 55c3b210d）の写し。中身は直さない（2027-01-01）
        ROOT / "knowledge/research/state-figure-stable/READER-state-figure-stable.md",
        ROOT / "scripts/reader-state-figure-stable-template.html",
        ROOT / "reader/state-figure-stable.html",
        "flow",
    ),
    (
        # 創造の現状分析を描く（道具・工事中・noindex・題は仮・2027-01-01）。印 <!--CREATION-FIGURE--> は creation_prompt.py が組む
        ROOT / "knowledge/research/creation-figure/READER-creation-figure.md",
        ROOT / "scripts/reader-creation-figure-template.html",
        ROOT / "reader/creation-figure.html",
        "flow",
    ),
    (
        # 創造の現状分析ギャラリー（アプリの出力の例・工事中・noindex・題は仮・2027-01-02）。印 <!--CREATION-GALLERY--> は creation_gallery_markup.py が組む
        ROOT / "knowledge/research/creation-figure/READER-creation-figure-gallery.md",
        ROOT / "scripts/reader-creation-figure-gallery-template.html",
        ROOT / "reader/creation-figure-gallery.html",
        "flow",
    ),
    (
        # 創造の現状分析フレームワークの使い方：情報のデザインパターン（やり方・工事中・noindex・ほかのページからリンクしない・2026-12-26）
        ROOT / "knowledge/research/creation-framework-patterns/READER-creation-framework-patterns.md",
        ROOT / "scripts/reader-creation-framework-patterns-template.html",
        ROOT / "reader/creation-framework-patterns.html",
        "flow",
    ),
    (
        # 創造の現状分析フレームワークの使い方：情報のデザインパターンの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/creation-framework-patterns/READER-creation-framework-patterns-en.md",
        ROOT / "scripts/reader-creation-framework-patterns-en-template.html",
        ROOT / "reader/creation-framework-patterns-en.html",
        "flow",
    ),
    (
        # プロジェクトデザインの方法のデザイン（目次・工事中・noindex・2026-12-25）
        ROOT / "knowledge/research/design-rules/READER-design-rules.md",
        ROOT / "scripts/reader-design-rules-template.html",
        ROOT / "reader/design-rules.html",
        "flow",
    ),
    (
        # プロジェクトデザインの方法の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/design-rules/READER-design-rules-en.md",
        ROOT / "scripts/reader-design-rules-en-template.html",
        ROOT / "reader/design-rules-en.html",
        "flow",
    ),
    (
        # こんなときは（困りごとからやり方を逆引きする目次・工事中・noindex・2026-12-26）
        ROOT / "knowledge/research/what-to-use-when/READER-what-to-use-when.md",
        ROOT / "scripts/reader-what-to-use-when-template.html",
        ROOT / "reader/what-to-use-when.html",
        "flow",
    ),
    (
        # 困りごとから引く目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/what-to-use-when/READER-what-to-use-when-en.md",
        ROOT / "scripts/reader-what-to-use-when-en-template.html",
        ROOT / "reader/what-to-use-when-en.html",
        "flow",
    ),
    (
        # デザインルールとかデザインパターンとか、言葉をどう使い分けるの？（工事中・noindex・2026-12-25）。
        # 表は design-words.json から <!--DESIGN-WORDS--> に差し込む。表（#dw-table）を、ほかのページから <!--DW:id--> の印の小窓で開く
        ROOT / "knowledge/research/design-words/READER-design-words.md",
        ROOT / "scripts/reader-design-words-template.html",
        ROOT / "reader/design-words.html",
        "flow",
    ),
    (
        # デザインの言葉の使い分けの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/design-words/READER-design-words-en.md",
        ROOT / "scripts/reader-design-words-en-template.html",
        ROOT / "reader/design-words-en.html",
        "flow",
    ),
    (
        # プロジェクトデザインフローの作り方（はじめの題は「As-Is から To-Be への途中で、ずれに気づいたら」・工事中・noindex・2026-12-24）
        ROOT / "knowledge/research/asis-tobe-loops/READER-asis-tobe-loops.md",
        ROOT / "scripts/reader-asis-tobe-loops-template.html",
        ROOT / "reader/asis-tobe-loops.html",
        "flow",
    ),
    (
        # プロジェクトデザインフローの作り方の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/asis-tobe-loops/READER-asis-tobe-loops-en.md",
        ROOT / "scripts/reader-asis-tobe-loops-en-template.html",
        ROOT / "reader/asis-tobe-loops-en.html",
        "flow",
    ),
    (
        # 何が失われないかを先に伝える（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/loss-first/READER-loss-first.md",
        ROOT / "scripts/reader-loss-first-template.html",
        ROOT / "reader/loss-first.html",
        "flow",
    ),
    (
        # 何が失われないかを先に伝えるの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/loss-first/READER-loss-first-en.md",
        ROOT / "scripts/reader-loss-first-en-template.html",
        ROOT / "reader/loss-first-en.html",
        "flow",
    ),
    (
        # クック＝グロイターの段階の記述（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/stage-descriptions/READER-stage-descriptions.md",
        ROOT / "scripts/reader-stage-descriptions-template.html",
        ROOT / "reader/stage-descriptions.html",
        "flow",
    ),
    (
        # クック＝グロイターの段階の記述の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/stage-descriptions/READER-stage-descriptions-en.md",
        ROOT / "scripts/reader-stage-descriptions-en-template.html",
        ROOT / "reader/stage-descriptions-en.html",
        "flow",
    ),
    (
        # このサイトを、魔導書につなぐ（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/site-about/READER-site-grimoire.md",
        ROOT / "scripts/reader-site-grimoire-template.html",
        ROOT / "reader/site-grimoire.html",
        "flow",
    ),
    (
        # このサイトを、魔導書につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-grimoire-en.md",
        ROOT / "scripts/reader-site-grimoire-en-template.html",
        ROOT / "reader/site-grimoire-en.html",
        "flow",
    ),
    (
        # このサイトを、ゲームワールドモデルにつなぐ（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/site-about/READER-site-game-world.md",
        ROOT / "scripts/reader-site-game-world-template.html",
        ROOT / "reader/site-game-world.html",
        "flow",
    ),
    (
        # このサイトを、ゲームワールドモデルにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-game-world-en.md",
        ROOT / "scripts/reader-site-game-world-en-template.html",
        ROOT / "reader/site-game-world-en.html",
        "flow",
    ),
    (
        # このサイトを、四つの設計の描き方につなぐ（工事中・noindex）。「このサイトのページの種類」から分けた部品（2026-12-19）
        ROOT / "knowledge/research/site-about/READER-site-multiview.md",
        ROOT / "scripts/reader-site-multiview-template.html",
        ROOT / "reader/site-multiview.html",
        "flow",
    ),
    (
        # このサイトを、四つの設計の描き方につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-multiview-en.md",
        ROOT / "scripts/reader-site-multiview-en-template.html",
        ROOT / "reader/site-multiview-en.html",
        "flow",
    ),
    (
        # 人間関係のスキルとは（工事中・noindex・標準ライブラリ）。目次「人間関係のスキルのガイド」から呼ばれる語の解説（2026-12-20 に組み直した）
        ROOT / "knowledge/research/what-is-interpersonal-skills/READER-what-is-interpersonal-skills.md",
        ROOT / "scripts/reader-what-is-interpersonal-skills-template.html",
        ROOT / "reader/what-is-interpersonal-skills.html",
        "flow",
    ),
    (
        # 人間関係のスキルとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/what-is-interpersonal-skills/READER-what-is-interpersonal-skills-en.md",
        ROOT / "scripts/reader-what-is-interpersonal-skills-en-template.html",
        ROOT / "reader/what-is-interpersonal-skills-en.html",
        "flow",
    ),
    (
        # 会議とは（工事中の枠・noindex・標準ライブラリ）。人間関係のスキルのガイドから呼ばれる（2026-12-20）
        ROOT / "knowledge/research/meeting/READER-meeting.md",
        ROOT / "scripts/reader-meeting-template.html",
        ROOT / "reader/meeting.html",
        "flow",
    ),
    (
        # 会議とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/meeting/READER-meeting-en.md",
        ROOT / "scripts/reader-meeting-en-template.html",
        ROOT / "reader/meeting-en.html",
        "flow",
    ),
    (
        # 根回しとは（工事中の枠・noindex・標準ライブラリ）。人間関係のスキルのガイドから呼ばれる（2026-12-20）
        ROOT / "knowledge/research/nemawashi/READER-nemawashi.md",
        ROOT / "scripts/reader-nemawashi-template.html",
        ROOT / "reader/nemawashi.html",
        "flow",
    ),
    (
        # 根回しとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/nemawashi/READER-nemawashi-en.md",
        ROOT / "scripts/reader-nemawashi-en-template.html",
        ROOT / "reader/nemawashi-en.html",
        "flow",
    ),
    (
        # 交渉とは（工事中の枠・noindex・標準ライブラリ）。人間関係のスキルのガイドから呼ばれる（2026-12-20）
        ROOT / "knowledge/research/negotiation/READER-negotiation.md",
        ROOT / "scripts/reader-negotiation-template.html",
        ROOT / "reader/negotiation.html",
        "flow",
    ),
    (
        # 交渉とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/negotiation/READER-negotiation-en.md",
        ROOT / "scripts/reader-negotiation-en-template.html",
        ROOT / "reader/negotiation-en.html",
        "flow",
    ),
    (
        # 葛藤とは（工事中の枠・noindex・標準ライブラリ）。人間関係のスキルのガイドから呼ばれる（2026-12-20）
        ROOT / "knowledge/research/conflict/READER-conflict.md",
        ROOT / "scripts/reader-conflict-template.html",
        ROOT / "reader/conflict.html",
        "flow",
    ),
    (
        # 葛藤とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/conflict/READER-conflict-en.md",
        ROOT / "scripts/reader-conflict-en-template.html",
        ROOT / "reader/conflict-en.html",
        "flow",
    ),
    (
        # 頭の能力の、まだ測られていない所（工事中・noindex）。目次「頭脳の能力とされてきたもの」から分けた部品（2026-12-20）
        ROOT / "knowledge/research/unmeasured-abilities/READER-unmeasured-abilities.md",
        ROOT / "scripts/reader-unmeasured-abilities-template.html",
        ROOT / "reader/unmeasured-abilities.html",
        "flow",
    ),
    (
        # 頭の能力の、まだ測られていない所の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/unmeasured-abilities/READER-unmeasured-abilities-en.md",
        ROOT / "scripts/reader-unmeasured-abilities-en-template.html",
        ROOT / "reader/unmeasured-abilities-en.html",
        "flow",
    ),
    (
        # プロジェクトデザインの枠（工事中・noindex）。HOME の白いカードから分けた部品（2026-12-20）
        ROOT / "knowledge/research/theory-frame/READER-theory-frame.md",
        ROOT / "scripts/reader-theory-frame-template.html",
        ROOT / "reader/theory-frame.html",
        "flow",
    ),
    (
        # プロジェクトデザインの枠の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/theory-frame/READER-theory-frame-en.md",
        ROOT / "scripts/reader-theory-frame-en-template.html",
        ROOT / "reader/theory-frame-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/susumekata/READER-susumekata.md",
        ROOT / "scripts/reader-susumekata-template.html",
        ROOT / "reader/susumekata.html",
        "flow",
    ),
    (
        # プロジェクトデザイン論の目次の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/susumekata/READER-susumekata-en.md",
        ROOT / "scripts/reader-susumekata-en-template.html",
        ROOT / "reader/susumekata-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/kousou/READER-kousou.md",
        ROOT / "scripts/reader-kousou-template.html",
        ROOT / "reader/kousou.html",
        "flow",
    ),
    (
        # 構想とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/kousou/READER-kousou-en.md",
        ROOT / "scripts/reader-kousou-en-template.html",
        ROOT / "reader/kousou-en.html",
        "flow",
    ),
    (
        # まとめのページ（#236）。表は mind-state-words.json から <!--MIND-STATE-SUMMARY--> に差し込む。
        # 中身の #msw-body を、ほかのページから小窓（reader-peek.js の data-peek-remote）で開く
        ROOT / "knowledge/research/mind-state-words/READER-mind-state-words.md",
        ROOT / "scripts/reader-mind-state-words-template.html",
        ROOT / "reader/mind-state-words.html",
        "flow",
    ),
    (
        # 心の状態で誤解される言葉の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/mind-state-words/READER-mind-state-words-en.md",
        ROOT / "scripts/reader-mind-state-words-en-template.html",
        ROOT / "reader/mind-state-words-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/design/READER-design.md",
        ROOT / "scripts/reader-design-template.html",
        ROOT / "reader/design.html",
        "flow",
    ),
    (
        # デザインとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/design/READER-design-en.md",
        ROOT / "scripts/reader-design-en-template.html",
        ROOT / "reader/design-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/project/READER-project.md",
        ROOT / "scripts/reader-project-template.html",
        ROOT / "reader/project.html",
        "flow",
    ),
    (
        # プロジェクトとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/project/READER-project-en.md",
        ROOT / "scripts/reader-project-en-template.html",
        ROOT / "reader/project-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/project-management/READER-project-management.md",
        ROOT / "scripts/reader-project-management-template.html",
        ROOT / "reader/project-management.html",
        "flow",
    ),
    (
        # プロジェクトマネジメントとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/project-management/READER-project-management-en.md",
        ROOT / "scripts/reader-project-management-en-template.html",
        ROOT / "reader/project-management-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/plan/READER-plan.md",
        ROOT / "scripts/reader-plan-template.html",
        ROOT / "reader/plan.html",
        "flow",
    ),
    (
        # 計画とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/plan/READER-plan-en.md",
        ROOT / "scripts/reader-plan-en-template.html",
        ROOT / "reader/plan-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/production-apparatus/READER-production-apparatus.md",
        ROOT / "scripts/reader-production-apparatus-template.html",
        ROOT / "reader/production-apparatus.html",
        "flow",
    ),
    (
        # 生産装置の変化の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/production-apparatus/READER-production-apparatus-en.md",
        ROOT / "scripts/reader-production-apparatus-en-template.html",
        ROOT / "reader/production-apparatus-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/society-stages/READER-society-stages.md",
        ROOT / "scripts/reader-society-stages-template.html",
        ROOT / "reader/society-stages.html",
        "flow",
    ),
    (
        # 自我の発達段階とは：人類や社会に、発達段階はあるのかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/society-stages/READER-society-stages-en.md",
        ROOT / "scripts/reader-society-stages-en-template.html",
        ROOT / "reader/society-stages-en.html",
        "flow",
    ),
    (
        # 管理手法のデザインの総論（#242）。どの管理手法を採るかを見渡し、各論（method-stages・method-conditions）へ送る
        ROOT / "knowledge/research/flow-patterns/READER-method-design.md",
        ROOT / "scripts/reader-method-design-template.html",
        ROOT / "reader/method-design.html",
        "flow",
    ),
    (
        # プロジェクトの進め方をデザインするの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/flow-patterns/READER-method-design-en.md",
        ROOT / "scripts/reader-method-design-en-template.html",
        ROOT / "reader/method-design-en.html",
        "flow",
    ),
    (
        # 管理手法のデザインの総論の章「経営学の分析の枠組みを、いつ・どう使うか」の詳しいページ。段ごとの id（mf-*）を総論が小窓で呼ぶ
        ROOT / "knowledge/research/flow-patterns/READER-method-frameworks.md",
        ROOT / "scripts/reader-method-frameworks-template.html",
        ROOT / "reader/method-frameworks.html",
        "flow",
    ),
    (
        # 経営学の分析の枠組みを、いつ・どう使うかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/flow-patterns/READER-method-frameworks-en.md",
        ROOT / "scripts/reader-method-frameworks-en-template.html",
        ROOT / "reader/method-frameworks-en.html",
        "flow",
    ),
    (
        # 現状分析の手法の案内（各論）。手法を HOME の流れの図の語（入力・自分・出力・心理）で分けて並べる。
        # PESTEL・7S・BCG の実験は method-frameworks の段（mf-*）を data-peek-remote で呼ぶ
        ROOT / "knowledge/research/flow-patterns/READER-situation-analysis.md",
        ROOT / "scripts/reader-situation-analysis-template.html",
        ROOT / "reader/situation-analysis.html",
        "flow",
    ),
    (
        # プロジェクトの現状分析の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/flow-patterns/READER-situation-analysis-en.md",
        ROOT / "scripts/reader-situation-analysis-en-template.html",
        ROOT / "reader/situation-analysis-en.html",
        "flow",
    ),
    (
        # プロジェクトを設計する人のためのガイド：ほかのガイドと並べる案内（目次・工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-project-guides.md",
        ROOT / "scripts/reader-project-guides-template.html",
        ROOT / "reader/project-guides.html",
        "flow",
    ),
    (
        # ほかのガイドと、このサイト - 目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-project-guides-en.md",
        ROOT / "scripts/reader-project-guides-en-template.html",
        ROOT / "reader/project-guides-en.html",
        "flow",
    ),
    (
        # Essence から引く、このサイトの目次：ガイドの目次から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-essence.md",
        ROOT / "scripts/reader-guide-essence-template.html",
        ROOT / "reader/guide-essence.html",
        "flow",
    ),
    (
        # Essence から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-essence-en.md",
        ROOT / "scripts/reader-guide-essence-en-template.html",
        ROOT / "reader/guide-essence-en.html",
        "flow",
    ),
    (
        # Disciplined Agile から引く、このサイトの目次：ガイドの項目から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-da.md",
        ROOT / "scripts/reader-guide-da-template.html",
        ROOT / "reader/guide-da.html",
        "flow",
    ),
    (
        # Disciplined Agile から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-da-en.md",
        ROOT / "scripts/reader-guide-da-en-template.html",
        ROOT / "reader/guide-da-en.html",
        "flow",
    ),
    (
        # ICB4 から引く、このサイトの目次：ガイドの項目から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-icb4.md",
        ROOT / "scripts/reader-guide-icb4-template.html",
        ROOT / "reader/guide-icb4.html",
        "flow",
    ),
    (
        # ICB4 から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-icb4-en.md",
        ROOT / "scripts/reader-guide-icb4-en-template.html",
        ROOT / "reader/guide-icb4-en.html",
        "flow",
    ),
    (
        # Praxis Framework から引く、このサイトの目次：ガイドの項目から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-praxis.md",
        ROOT / "scripts/reader-guide-praxis-template.html",
        ROOT / "reader/guide-praxis.html",
        "flow",
    ),
    (
        # Praxis Framework から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-praxis-en.md",
        ROOT / "scripts/reader-guide-praxis-en-template.html",
        ROOT / "reader/guide-praxis-en.html",
        "flow",
    ),
    (
        # PM² から引く、このサイトの目次：ガイドの項目から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-pm2.md",
        ROOT / "scripts/reader-guide-pm2-template.html",
        ROOT / "reader/guide-pm2.html",
        "flow",
    ),
    (
        # PM² から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-pm2-en.md",
        ROOT / "scripts/reader-guide-pm2-en-template.html",
        ROOT / "reader/guide-pm2-en.html",
        "flow",
    ),
    (
        # DS-120 から引く、このサイトの目次：ガイドの項目から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-ds120.md",
        ROOT / "scripts/reader-guide-ds120-template.html",
        ROOT / "reader/guide-ds120.html",
        "flow",
    ),
    (
        # DS-120 から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-ds120-en.md",
        ROOT / "scripts/reader-guide-ds120-en-template.html",
        ROOT / "reader/guide-ds120-en.html",
        "flow",
    ),
    (
        # 「プロジェクト憲章の作成」から引く、このサイトの目次：ガイドの項目から、このサイトの当たるページへつなぐ目次（工事中・noindex・2026-12-24・#285）
        ROOT / "knowledge/research/similar-guides/READER-guide-charter.md",
        ROOT / "scripts/reader-guide-charter-template.html",
        ROOT / "reader/guide-charter.html",
        "flow",
    ),
    (
        # 「プロジェクト憲章の作成」から引く、このサイトの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/similar-guides/READER-guide-charter-en.md",
        ROOT / "scripts/reader-guide-charter-en-template.html",
        ROOT / "reader/guide-charter-en.html",
        "flow",
    ),
    (
        # 管理手法のデザインの一つめのモジュール。部品の表は mind-state-words.json の words（ms-*。summary: false）から差し込む
        ROOT / "knowledge/research/flow-patterns/READER-method-stages.md",
        ROOT / "scripts/reader-method-stages-template.html",
        ROOT / "reader/method-stages.html",
        "flow",
    ),
    (
        # メンバーの自我の発達段階から、進め方をデザインするの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/flow-patterns/READER-method-stages-en.md",
        ROOT / "scripts/reader-method-stages-en-template.html",
        ROOT / "reader/method-stages-en.html",
        "flow",
    ),
    (
        # 管理手法のデザインの独立モジュール（#245）。手法ごとの枠は method-conditions.json から <!--METHOD-CONDITIONS--> に差し込む。
        # 枠（#md-<id>）を、ほかのページから小窓（reader-peek.js の data-peek-remote）で開く
        ROOT / "knowledge/research/method-conditions/READER-method-conditions.md",
        ROOT / "scripts/reader-method-conditions-template.html",
        ROOT / "reader/method-conditions.html",
        "flow",
    ),
    (
        # プロジェクト手法の適用条件の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/method-conditions/READER-method-conditions-en.md",
        ROOT / "scripts/reader-method-conditions-en-template.html",
        ROOT / "reader/method-conditions-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/ai-society/READER-ai-society.md",
        ROOT / "scripts/reader-ai-society-template.html",
        ROOT / "reader/ai-society.html",
        "flow",
    ),
    (
        # AI 社会への変わり目の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/ai-society/READER-ai-society-en.md",
        ROOT / "scripts/reader-ai-society-en-template.html",
        ROOT / "reader/ai-society-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/comprehension-debt/READER-comprehension-debt.md",
        ROOT / "scripts/reader-comprehension-debt-template.html",
        ROOT / "reader/comprehension-debt.html",
        "flow",
    ),
    (
        # 昔から積もった理解負債は、AI で清算されるのかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/comprehension-debt/READER-comprehension-debt-en.md",
        ROOT / "scripts/reader-comprehension-debt-en-template.html",
        ROOT / "reader/comprehension-debt-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/comprehension-debt-term/READER-comprehension-debt-term.md",
        ROOT / "scripts/reader-comprehension-debt-term-template.html",
        ROOT / "reader/comprehension-debt-term.html",
        "flow",
    ),
    (
        # 理解負債とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/comprehension-debt-term/READER-comprehension-debt-term-en.md",
        ROOT / "scripts/reader-comprehension-debt-term-en-template.html",
        ROOT / "reader/comprehension-debt-term-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/breath-filter/READER-breath-filter.md",
        ROOT / "scripts/reader-breath-filter-template.html",
        ROOT / "reader/breath-filter.html",
        "flow",
    ),
    (
        # 聞こえていなかった呼吸の音の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/breath-filter/READER-breath-filter-en.md",
        ROOT / "scripts/reader-breath-filter-en-template.html",
        ROOT / "reader/breath-filter-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/shikan/READER-shikan.md",
        ROOT / "scripts/reader-shikan-template.html",
        ROOT / "reader/shikan.html",
        "flow",
    ),
    (
        # 止観とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/shikan/READER-shikan-en.md",
        ROOT / "scripts/reader-shikan-en-template.html",
        ROOT / "reader/shikan-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/emotional-processing/READER-emotional-processing.md",
        ROOT / "scripts/reader-emotional-processing-template.html",
        ROOT / "reader/emotional-processing.html",
        "flow",
    ),
    (
        # 感情処理とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/emotional-processing/READER-emotional-processing-en.md",
        ROOT / "scripts/reader-emotional-processing-en-template.html",
        ROOT / "reader/emotional-processing-en.html",
        "flow",
    ),
    (
        # 感情処理のプロセス。やり方のページ（proc・工事中・#282・2026-12-23）
        ROOT / "knowledge/research/emotional-processing-mine/READER-emotional-processing-mine.md",
        ROOT / "scripts/reader-emotional-processing-mine-template.html",
        ROOT / "reader/emotional-processing-mine.html",
        "flow",
    ),
    (
        # 感情処理のプロセスの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/emotional-processing-mine/READER-emotional-processing-mine-en.md",
        ROOT / "scripts/reader-emotional-processing-mine-en-template.html",
        ROOT / "reader/emotional-processing-mine-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/self-other-boundary/READER-self-other-boundary.md",
        ROOT / "scripts/reader-self-other-boundary-template.html",
        ROOT / "reader/self-other-boundary.html",
        "flow",
    ),
    (
        # 自他境界とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/self-other-boundary/READER-self-other-boundary-en.md",
        ROOT / "scripts/reader-self-other-boundary-en-template.html",
        ROOT / "reader/self-other-boundary-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/emotion/READER-emotion.md",
        ROOT / "scripts/reader-emotion-template.html",
        ROOT / "reader/emotion.html",
        "flow",
    ),
    (
        # 感情とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/emotion/READER-emotion-en.md",
        ROOT / "scripts/reader-emotion-en-template.html",
        ROOT / "reader/emotion-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/emotion/READER-emotion-history.md",
        ROOT / "scripts/reader-emotion-history-template.html",
        ROOT / "reader/emotion-history.html",
        "flow",
    ),
    (
        # 感情とは：感情は、どう言われてきたかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/emotion/READER-emotion-history-en.md",
        ROOT / "scripts/reader-emotion-history-en-template.html",
        ROOT / "reader/emotion-history-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/einstein-rosen-bridge/READER-einstein-rosen-bridge.md",
        ROOT / "scripts/reader-einstein-rosen-bridge-template.html",
        ROOT / "reader/einstein-rosen-bridge.html",
        "flow",
    ),
    (
        # アインシュタイン＝ローゼン橋とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/einstein-rosen-bridge/READER-einstein-rosen-bridge-en.md",
        ROOT / "scripts/reader-einstein-rosen-bridge-en-template.html",
        ROOT / "reader/einstein-rosen-bridge-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/looking-closer/READER-looking-closer.md",
        ROOT / "scripts/reader-looking-closer-template.html",
        ROOT / "reader/looking-closer.html",
        "flow",
    ),
    (
        # 重力の井戸とは：細かく見ていくと、何が起きるかの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/looking-closer/READER-looking-closer-en.md",
        ROOT / "scripts/reader-looking-closer-en-template.html",
        ROOT / "reader/looking-closer-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/negative-capability/READER-negative-capability.md",
        ROOT / "scripts/reader-negative-capability-template.html",
        ROOT / "reader/negative-capability.html",
        "flow",
    ),
    (
        # ネガティブ・ケイパビリティとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/negative-capability/READER-negative-capability-en.md",
        ROOT / "scripts/reader-negative-capability-en-template.html",
        ROOT / "reader/negative-capability-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/complex-plane/READER-complex-plane.md",
        ROOT / "scripts/reader-complex-plane-template.html",
        ROOT / "reader/complex-plane.html",
        "flow",
    ),
    (
        # 複素平面の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/complex-plane/READER-complex-plane-en.md",
        ROOT / "scripts/reader-complex-plane-en-template.html",
        ROOT / "reader/complex-plane-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/fundamental-theorem-of-algebra/READER-fundamental-theorem-of-algebra.md",
        ROOT / "scripts/reader-fundamental-theorem-of-algebra-template.html",
        ROOT / "reader/fundamental-theorem-of-algebra.html",
        "flow",
    ),
    (
        # 代数学の基本定理とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/fundamental-theorem-of-algebra/READER-fundamental-theorem-of-algebra-en.md",
        ROOT / "scripts/reader-fundamental-theorem-of-algebra-en-template.html",
        ROOT / "reader/fundamental-theorem-of-algebra-en.html",
        "flow",
    ),
    (
        # メタデザインとは（工事中・noindex・標準ライブラリ）。この語が何を指してきたかと、このサイトの扱う範囲との重なりを見る（2026-12-26）
        ROOT / "knowledge/research/metadesign/READER-metadesign.md",
        ROOT / "scripts/reader-metadesign-template.html",
        ROOT / "reader/metadesign.html",
        "flow",
    ),
    (
        # メタデザインとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/metadesign/READER-metadesign-en.md",
        ROOT / "scripts/reader-metadesign-en-template.html",
        ROOT / "reader/metadesign-en.html",
        "flow",
    ),
    (
        # デザインさせる方法。人や AI にデザインを任せるときのやり方（proc・工事中・2026-12-26）
        ROOT / "knowledge/research/letting-design/READER-letting-design.md",
        ROOT / "scripts/reader-letting-design-template.html",
        ROOT / "reader/letting-design.html",
        "flow",
    ),
    (
        # デザインさせる方法の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/letting-design/READER-letting-design-en.md",
        ROOT / "scripts/reader-letting-design-en-template.html",
        ROOT / "reader/letting-design-en.html",
        "flow",
    ),
    (
        # 構想のやり方（工事中・やり方）。七つの段の骨組み（2026-12-28）
        ROOT / "knowledge/research/kousou-guide/READER-kousou-guide.md",
        ROOT / "scripts/reader-kousou-guide-template.html",
        ROOT / "reader/kousou-guide.html",
        "flow",
    ),
    (
        # 構想のやり方の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/kousou-guide/READER-kousou-guide-en.md",
        ROOT / "scripts/reader-kousou-guide-en-template.html",
        ROOT / "reader/kousou-guide-en.html",
        "flow",
    ),
    (
        # メタデザインを、名前で読み分ける（アダプタ・工事中）。一般の使われ方と、このサイトの「〇〇のメタデザイン」を用語で読み分ける（2026-12-26）
        ROOT / "knowledge/research/metadesign-names/READER-metadesign-names.md",
        ROOT / "scripts/reader-metadesign-names-template.html",
        ROOT / "reader/metadesign-names.html",
        "flow",
    ),
    (
        # メタデザインを、名前で読み分けるの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/metadesign-names/READER-metadesign-names-en.md",
        ROOT / "scripts/reader-metadesign-names-en-template.html",
        ROOT / "reader/metadesign-names-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/euler-formula/READER-euler-formula.md",
        ROOT / "scripts/reader-euler-formula-template.html",
        ROOT / "reader/euler-formula.html",
        "flow",
    ),
    (
        # オイラーの式とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/euler-formula/READER-euler-formula-en.md",
        ROOT / "scripts/reader-euler-formula-en-template.html",
        ROOT / "reader/euler-formula-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/fundamental-theorem-of-algebra-analogy/READER-fundamental-theorem-of-algebra-analogy.md",
        ROOT / "scripts/reader-fundamental-theorem-of-algebra-analogy-template.html",
        ROOT / "reader/fundamental-theorem-of-algebra-analogy.html",
        "flow",
    ),
    (
        # 代数学の基本定理から、構造の類似を考えるの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/fundamental-theorem-of-algebra-analogy/READER-fundamental-theorem-of-algebra-analogy-en.md",
        ROOT / "scripts/reader-fundamental-theorem-of-algebra-analogy-en-template.html",
        ROOT / "reader/fundamental-theorem-of-algebra-analogy-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/euler-unfolded/READER-euler-unfolded.md",
        ROOT / "scripts/reader-euler-unfolded-template.html",
        ROOT / "reader/euler-unfolded.html",
        "flow",
    ),
    (
        # オイラーの等式が、たたんだものの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/euler-unfolded/READER-euler-unfolded-en.md",
        ROOT / "scripts/reader-euler-unfolded-en-template.html",
        ROOT / "reader/euler-unfolded-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/euler-unfolded/READER-zen-circle-hs.md",
        ROOT / "scripts/reader-zen-circle-hs-template.html",
        ROOT / "reader/zen-circle-hs.html",
        "flow",
    ),
    (
        # 禅の円を、高校の数学で読むの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/euler-unfolded/READER-zen-circle-hs-en.md",
        ROOT / "scripts/reader-zen-circle-hs-en-template.html",
        ROOT / "reader/zen-circle-hs-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/julia-potential/READER-julia-potential-hs.md",
        ROOT / "scripts/reader-julia-potential-hs-template.html",
        ROOT / "reader/julia-potential-hs.html",
        "flow",
    ),
    (
        # 起業家の進み方と、ジュリア集合の式の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/julia-potential/READER-julia-potential-hs-en.md",
        ROOT / "scripts/reader-julia-potential-hs-en-template.html",
        ROOT / "reader/julia-potential-hs-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/nonaka-complement/READER-nonaka-complement-hs.md",
        ROOT / "scripts/reader-nonaka-complement-hs-template.html",
        ROOT / "reader/nonaka-complement-hs.html",
        "flow",
    ),
    (
        # やさしく読む 野中の知識創造の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/nonaka-complement/READER-nonaka-complement-hs-en.md",
        ROOT / "scripts/reader-nonaka-complement-hs-en-template.html",
        ROOT / "reader/nonaka-complement-hs-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/orthogonal-axis-tools/READER-orthogonal-axis-tools.md",
        ROOT / "scripts/reader-orthogonal-axis-tools-template.html",
        ROOT / "reader/orthogonal-axis-tools.html",
        "flow",
    ),
    (
        # 直交する軸とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/orthogonal-axis-tools/READER-orthogonal-axis-tools-en.md",
        ROOT / "scripts/reader-orthogonal-axis-tools-en-template.html",
        ROOT / "reader/orthogonal-axis-tools-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/angle-rotation/READER-angle-rotation.md",
        ROOT / "scripts/reader-angle-rotation-template.html",
        ROOT / "reader/angle-rotation.html",
        "flow",
    ),
    (
        # 角度とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/angle-rotation/READER-angle-rotation-en.md",
        ROOT / "scripts/reader-angle-rotation-en-template.html",
        ROOT / "reader/angle-rotation-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/reasoning/READER-reasoning.md",
        ROOT / "scripts/reader-reasoning-template.html",
        ROOT / "reader/reasoning.html",
        "flow",
    ),
    (
        # 推論とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reasoning/READER-reasoning-en.md",
        ROOT / "scripts/reader-reasoning-en-template.html",
        ROOT / "reader/reasoning-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/nondual/READER-nondual.md",
        ROOT / "scripts/reader-nondual-template.html",
        ROOT / "reader/nondual.html",
        "flow",
    ),
    (
        # 不二（非二元）とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/nondual/READER-nondual-en.md",
        ROOT / "scripts/reader-nondual-en-template.html",
        ROOT / "reader/nondual-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/decision-making/READER-decision-making.md",
        ROOT / "scripts/reader-decision-making-template.html",
        ROOT / "reader/decision-making.html",
        "flow",
    ),
    (
        # 意思決定とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/decision-making/READER-decision-making-en.md",
        ROOT / "scripts/reader-decision-making-en-template.html",
        ROOT / "reader/decision-making-en.html",
        "flow",
    ),
    (
        # 決めることを、円と二つの軸で見る（仮案１）。自作ライブラリ（own-lib・工事中・#293・2026-12-25）
        ROOT / "knowledge/research/decision-circle/READER-decision-circle.md",
        ROOT / "scripts/reader-decision-circle-template.html",
        ROOT / "reader/decision-circle.html",
        "flow",
    ),
    (
        # 決めることを、円と二つの軸で見る（仮案１）の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/decision-circle/READER-decision-circle-en.md",
        ROOT / "scripts/reader-decision-circle-en-template.html",
        ROOT / "reader/decision-circle-en.html",
        "flow",
    ),
    (
        # 意思決定のやり方。やり方のページ（proc・工事中・#293・2026-12-25）
        ROOT / "knowledge/research/decision-guide/READER-decision-guide.md",
        ROOT / "scripts/reader-decision-guide-template.html",
        ROOT / "reader/decision-guide.html",
        "flow",
    ),
    (
        # 意思決定のやり方の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/decision-guide/READER-decision-guide-en.md",
        ROOT / "scripts/reader-decision-guide-en-template.html",
        ROOT / "reader/decision-guide-en.html",
        "flow",
    ),
    (
        # 意思決定の五つの論を、止め時の問いにつなぐ。意思決定のやり方の四つの問いを、五つの論に当てる（adapter・工事中・#293・2026-12-25）
        ROOT / "knowledge/research/decision-stopping/READER-decision-stopping.md",
        ROOT / "scripts/reader-decision-stopping-template.html",
        ROOT / "reader/decision-stopping.html",
        "flow",
    ),
    (
        # 意思決定の五つの論を、止め時の問いにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/decision-stopping/READER-decision-stopping-en.md",
        ROOT / "scripts/reader-decision-stopping-en-template.html",
        ROOT / "reader/decision-stopping-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/nonaka-complement/READER-nonaka-complement.md",
        ROOT / "scripts/reader-nonaka-complement-template.html",
        ROOT / "reader/nonaka-complement.html",
        "flow",
    ),
    (
        # 野中郁次郎の理想を目指すとき、どこに気をつけるかの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/nonaka-complement/READER-nonaka-complement-en.md",
        ROOT / "scripts/reader-nonaka-complement-en-template.html",
        ROOT / "reader/nonaka-complement-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/empathy/READER-empathy.md",
        ROOT / "scripts/reader-empathy-template.html",
        ROOT / "reader/empathy.html",
        "flow",
    ),
    (
        # 共感とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/empathy/READER-empathy-en.md",
        ROOT / "scripts/reader-empathy-en-template.html",
        ROOT / "reader/empathy-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/metacognition/READER-metacognition.md",
        ROOT / "scripts/reader-metacognition-template.html",
        ROOT / "reader/metacognition.html",
        "flow",
    ),
    (
        # メタ認知とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/metacognition/READER-metacognition-en.md",
        ROOT / "scripts/reader-metacognition-en-template.html",
        ROOT / "reader/metacognition-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/middle-voice/READER-middle-voice.md",
        ROOT / "scripts/reader-middle-voice-template.html",
        ROOT / "reader/middle-voice.html",
        "flow",
    ),
    (
        # 中動とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/middle-voice/READER-middle-voice-en.md",
        ROOT / "scripts/reader-middle-voice-en-template.html",
        ROOT / "reader/middle-voice-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/thinking/READER-thinking.md",
        ROOT / "scripts/reader-thinking-template.html",
        ROOT / "reader/thinking.html",
        "flow",
    ),
    (
        # 思考とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/thinking/READER-thinking-en.md",
        ROOT / "scripts/reader-thinking-en-template.html",
        ROOT / "reader/thinking-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/cognitive-abilities/READER-cognitive-abilities.md",
        ROOT / "scripts/reader-cognitive-abilities-template.html",
        ROOT / "reader/cognitive-abilities.html",
        "flow",
    ),
    (
        # 頭脳の能力の目次の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/cognitive-abilities/READER-cognitive-abilities-en.md",
        ROOT / "scripts/reader-cognitive-abilities-en-template.html",
        ROOT / "reader/cognitive-abilities-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/intelligence-structure/READER-intelligence-structure.md",
        ROOT / "scripts/reader-intelligence-structure-template.html",
        ROOT / "reader/intelligence-structure.html",
        "flow",
    ),
    (
        # 知能とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/intelligence-structure/READER-intelligence-structure-en.md",
        ROOT / "scripts/reader-intelligence-structure-en-template.html",
        ROOT / "reader/intelligence-structure-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/executive-functions/READER-executive-functions.md",
        ROOT / "scripts/reader-executive-functions-template.html",
        ROOT / "reader/executive-functions.html",
        "flow",
    ),
    (
        # 能力とは：実行機能と作業記憶の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/executive-functions/READER-executive-functions-en.md",
        ROOT / "scripts/reader-executive-functions-en-template.html",
        ROOT / "reader/executive-functions-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/unsupported-ability-models/READER-unsupported-ability-models.md",
        ROOT / "scripts/reader-unsupported-ability-models-template.html",
        ROOT / "reader/unsupported-ability-models.html",
        "flow",
    ),
    (
        # 能力とは：広く知られたが、測定で残らなかった分け方の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/unsupported-ability-models/READER-unsupported-ability-models-en.md",
        ROOT / "scripts/reader-unsupported-ability-models-en-template.html",
        ROOT / "reader/unsupported-ability-models-en.html",
        "flow",
    ),
    (
        # 構造類似とは（工事中・noindex・自作ライブラリ）。類推・アナロジーのうち、表面でなく構造が似ているものだけを指す語として分ける（2026-12-24）
        ROOT / "knowledge/research/structural-similarity/READER-structural-similarity.md",
        ROOT / "scripts/reader-structural-similarity-template.html",
        ROOT / "reader/structural-similarity.html",
        "flow",
    ),
    (
        # 構造類似とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/structural-similarity/READER-structural-similarity-en.md",
        ROOT / "scripts/reader-structural-similarity-en-template.html",
        ROOT / "reader/structural-similarity-en.html",
        "flow",
    ),
    (
        # 群盲象を評すとは（工事中・noindex・標準ライブラリ）。一つの対象にいくつもの見方がある形として読み、構造類似と分ける。起こりの話は ldd-drivers のコラムから移した（2026-12-24）
        ROOT / "knowledge/research/blind-men-elephant/READER-blind-men-elephant.md",
        ROOT / "scripts/reader-blind-men-elephant-template.html",
        ROOT / "reader/blind-men-elephant.html",
        "flow",
    ),
    (
        # 群盲象を評すとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/blind-men-elephant/READER-blind-men-elephant-en.md",
        ROOT / "scripts/reader-blind-men-elephant-en-template.html",
        ROOT / "reader/blind-men-elephant-en.html",
        "flow",
    ),
    (
        # 聖人化：良い意味だけで使われる言葉を集める（アダプタ）。六つの言葉の、もとの意味と今の使われ方を並べる（2026-12-24）
        ROOT / "knowledge/research/saintification/READER-saintification.md",
        ROOT / "scripts/reader-saintification-template.html",
        ROOT / "reader/saintification.html",
        "flow",
    ),
    (
        # 聖人化：良い意味だけで使われる言葉を集めるの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/saintification/READER-saintification-en.md",
        ROOT / "scripts/reader-saintification-en-template.html",
        ROOT / "reader/saintification-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/analogy/READER-analogy.md",
        ROOT / "scripts/reader-analogy-template.html",
        ROOT / "reader/analogy.html",
        "flow",
    ),
    (
        # 類推とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/analogy/READER-analogy-en.md",
        ROOT / "scripts/reader-analogy-en-template.html",
        ROOT / "reader/analogy-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/emerging-abilities/READER-emerging-abilities.md",
        ROOT / "scripts/reader-emerging-abilities-template.html",
        ROOT / "reader/emerging-abilities.html",
        "flow",
    ),
    (
        # 能力とは：新しく注目されている能力の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/emerging-abilities/READER-emerging-abilities-en.md",
        ROOT / "scripts/reader-emerging-abilities-en-template.html",
        ROOT / "reader/emerging-abilities-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/thinking-dispositions/READER-thinking-dispositions.md",
        ROOT / "scripts/reader-thinking-dispositions-template.html",
        ROOT / "reader/thinking-dispositions.html",
        "flow",
    ),
    (
        # 能力とは：思考を動かす構えと体力の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/thinking-dispositions/READER-thinking-dispositions-en.md",
        ROOT / "scripts/reader-thinking-dispositions-en-template.html",
        ROOT / "reader/thinking-dispositions-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/inseparable-abilities/READER-inseparable-abilities.md",
        ROOT / "scripts/reader-inseparable-abilities-template.html",
        ROOT / "reader/inseparable-abilities.html",
        "flow",
    ),
    (
        # 能力とは：思考・心理・身体知が分けられないところの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/inseparable-abilities/READER-inseparable-abilities-en.md",
        ROOT / "scripts/reader-inseparable-abilities-en-template.html",
        ROOT / "reader/inseparable-abilities-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/soft-skills/READER-soft-skills.md",
        ROOT / "scripts/reader-soft-skills-template.html",
        ROOT / "reader/soft-skills.html",
        "flow",
    ),
    (
        # ソフトスキル・非認知能力とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/soft-skills/READER-soft-skills-en.md",
        ROOT / "scripts/reader-soft-skills-en-template.html",
        ROOT / "reader/soft-skills-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/interpersonal-abilities/READER-interpersonal-abilities.md",
        ROOT / "scripts/reader-interpersonal-abilities-template.html",
        ROOT / "reader/interpersonal-abilities.html",
        "flow",
    ),
    (
        # 人と関わる力の研究を、人間関係のスキルにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/interpersonal-abilities/READER-interpersonal-abilities-en.md",
        ROOT / "scripts/reader-interpersonal-abilities-en-template.html",
        ROOT / "reader/interpersonal-abilities-en.html",
        "flow",
    ),
    (
        # 信頼を、人間関係のスキルにつなぐ（工事中・アダプタ）。概念ページ「信頼とは」と人間関係のスキルの定義をつなぐ（2026-12-21）
        ROOT / "knowledge/research/trust/READER-trust-interpersonal.md",
        ROOT / "scripts/reader-trust-interpersonal-template.html",
        ROOT / "reader/trust-interpersonal.html",
        "flow",
    ),
    (
        # 信頼を、人間関係のスキルにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/trust/READER-trust-interpersonal-en.md",
        ROOT / "scripts/reader-trust-interpersonal-en-template.html",
        ROOT / "reader/trust-interpersonal-en.html",
        "flow",
    ),
    (
        # 心理的安全性を、人間関係のスキルにつなぐ（工事中・アダプタ）。概念ページ「心理的安全性とは」と人間関係のスキルの定義をつなぐ（2026-12-22）
        ROOT / "knowledge/research/psychological-safety/READER-psychological-safety-interpersonal.md",
        ROOT / "scripts/reader-psychological-safety-interpersonal-template.html",
        ROOT / "reader/psychological-safety-interpersonal.html",
        "flow",
    ),
    (
        # 心理的安全性を、人間関係のスキルにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/psychological-safety/READER-psychological-safety-interpersonal-en.md",
        ROOT / "scripts/reader-psychological-safety-interpersonal-en-template.html",
        ROOT / "reader/psychological-safety-interpersonal-en.html",
        "flow",
    ),
    (
        # 要件定義の標準を、このサイトにつなぐ（工事中・アダプタ）。要件定義の標準と、このサイトのプロジェクトデザインをつなぐ（2026-12-27）
        ROOT / "knowledge/research/requirements-help/READER-requirements-help.md",
        ROOT / "scripts/reader-requirements-help-template.html",
        ROOT / "reader/requirements-help.html",
        "flow",
    ),
    (
        # 要件定義の標準を、このサイトにつなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/requirements-help/READER-requirements-help-en.md",
        ROOT / "scripts/reader-requirements-help-en-template.html",
        ROOT / "reader/requirements-help-en.html",
        "flow",
    ),
    (
        # サービス設計12箇条を、このサイトにつなぐ（工事中・アダプタ）。外の指針を条ごとにこのサイトへつなぐ（2026-12-27）
        ROOT / "knowledge/research/service-design-12/READER-service-design-12.md",
        ROOT / "scripts/reader-service-design-12-template.html",
        ROOT / "reader/service-design-12.html",
        "flow",
    ),
    (
        # サービス設計12箇条を、このサイトにつなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/service-design-12/READER-service-design-12-en.md",
        ROOT / "scripts/reader-service-design-12-en-template.html",
        ROOT / "reader/service-design-12-en.html",
        "flow",
    ),
    (
        # サービス設計12箇条とは（工事中・外部ライブラリ）。条の中身と成り立ち（2026-12-28）
        ROOT / "knowledge/research/service-design-12/READER-what-is-service-design-12.md",
        ROOT / "scripts/reader-what-is-service-design-12-template.html",
        ROOT / "reader/what-is-service-design-12.html",
        "flow",
    ),
    (
        # サービス設計12箇条とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/service-design-12/READER-what-is-service-design-12-en.md",
        ROOT / "scripts/reader-what-is-service-design-12-en-template.html",
        ROOT / "reader/what-is-service-design-12-en.html",
        "flow",
    ),
    (
        # 話を聞いているあいだ、自分の心をどう保つか（工事中・やり方）。小さなやり方（#lm-<id>）を、ほかのページから小窓（data-peek-remote）で呼ぶ（2026-12-28）
        ROOT / "knowledge/research/listening-mind/READER-listening-mind.md",
        ROOT / "scripts/reader-listening-mind-template.html",
        ROOT / "reader/listening-mind.html",
        "flow",
    ),
    (
        # 話を聞いているあいだ、自分の心をどう保つかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/listening-mind/READER-listening-mind-en.md",
        ROOT / "scripts/reader-listening-mind-en-template.html",
        ROOT / "reader/listening-mind-en.html",
        "flow",
    ),
    (
        # サービス設計12箇条で使う、小さなやり方（工事中・やり方）。中身は pjdhiro-service12-lib.json から差し込む。条のページは <!--S12:id--> で小窓に呼ぶ（2026-12-28）
        ROOT / "knowledge/research/pjdhiro-service12-lib/READER-service12-lib.md",
        ROOT / "scripts/reader-service12-lib-template.html",
        ROOT / "reader/service12-lib.html",
        "flow",
    ),
    (
        # サービス設計12箇条で使う、小さなやり方の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/pjdhiro-service12-lib/READER-service12-lib-en.md",
        ROOT / "scripts/reader-service12-lib-en-template.html",
        ROOT / "reader/service12-lib-en.html",
        "flow",
    ),
    (
        # サービス設計12箇条の第1条を、実際にやる（工事中・やり方）。条文の言葉を働きごとに分けた手順（2026-12-28）
        ROOT / "knowledge/research/service-design-12/READER-service-design-12-1.md",
        ROOT / "scripts/reader-service-design-12-1-template.html",
        ROOT / "reader/service-design-12-1.html",
        "flow",
    ),
    (
        # サービス設計12箇条の第2条を、実際にやる（工事中・やり方）。分かったつもりの所に気づき、一件ずつ見る手順（2026-12-28）
        ROOT / "knowledge/research/service-design-12/READER-service-design-12-2.md",
        ROOT / "scripts/reader-service-design-12-2-template.html",
        ROOT / "reader/service-design-12-2.html",
        "flow",
    ),
    (
        # プロジェクトのガイドは、心の側をどこまで書いているか（工事中・アダプタ）。七つのガイドの言葉と「心理的安全性とは」をつなぐ（2026-12-24・#291）
        ROOT / "knowledge/research/guides-mind/READER-guides-mind.md",
        ROOT / "scripts/reader-guides-mind-template.html",
        ROOT / "reader/guides-mind.html",
        "flow",
    ),
    (
        # プロジェクトのガイドは、心の側をどこまで書いているかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/guides-mind/READER-guides-mind-en.md",
        ROOT / "scripts/reader-guides-mind-en-template.html",
        ROOT / "reader/guides-mind-en.html",
        "flow",
    ),
    (
        # 共感を、人間関係のスキルにつなぐ（工事中・アダプタ）。概念ページ「共感とは」と人間関係のスキルの定義をつなぐ（2026-12-22）
        ROOT / "knowledge/research/empathy/READER-empathy-interpersonal.md",
        ROOT / "scripts/reader-empathy-interpersonal-template.html",
        ROOT / "reader/empathy-interpersonal.html",
        "flow",
    ),
    (
        # 共感を、「溶け込んで、抱持する共感」につなぐ（アダプタ・足場・工事中・noindex・2026-12-30・#301）
        ROOT / "knowledge/research/empathy/READER-empathy-names.md",
        ROOT / "scripts/reader-empathy-names-template.html",
        ROOT / "reader/empathy-names.html",
        "flow",
    ),
    (
        # 共感を、「溶け込んで、抱持する共感」につなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/empathy/READER-empathy-names-en.md",
        ROOT / "scripts/reader-empathy-names-en-template.html",
        ROOT / "reader/empathy-names-en.html",
        "flow",
    ),
    (
        # 「溶け込んで、抱持する共感」とは（クラス・自作ライブラリ・工事中・noindex・2026-12-31・#301）
        ROOT / "knowledge/research/empathy/READER-empathy-holding.md",
        ROOT / "scripts/reader-empathy-holding-template.html",
        ROOT / "reader/empathy-holding.html",
        "flow",
    ),
    (
        # 「溶け込んで、抱持する共感」とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/empathy/READER-empathy-holding-en.md",
        ROOT / "scripts/reader-empathy-holding-en-template.html",
        ROOT / "reader/empathy-holding-en.html",
        "flow",
    ),
    (
        # 「溶け込んで、抱持する共感」のやり方（やり方・工事中・noindex・2026-12-31・#301）
        ROOT / "knowledge/research/empathy/READER-empathy-holding-howto.md",
        ROOT / "scripts/reader-empathy-holding-howto-template.html",
        ROOT / "reader/empathy-holding-howto.html",
        "flow",
    ),
    (
        # 「溶け込んで、抱持する共感」のやり方の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/empathy/READER-empathy-holding-howto-en.md",
        ROOT / "scripts/reader-empathy-holding-howto-en-template.html",
        ROOT / "reader/empathy-holding-howto-en.html",
        "flow",
    ),
    (
        # 共感の目次（目次・工事中・noindex・2026-12-30・#301）
        ROOT / "knowledge/research/reader-shelves/READER-empathy-guide.md",
        ROOT / "scripts/reader-empathy-guide-template.html",
        ROOT / "reader/empathy-guide.html",
        "flow",
    ),
    (
        # 共感の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-empathy-guide-en.md",
        ROOT / "scripts/reader-empathy-guide-en-template.html",
        ROOT / "reader/empathy-guide-en.html",
        "flow",
    ),
    (
        # 共感を、人間関係のスキルにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/empathy/READER-empathy-interpersonal-en.md",
        ROOT / "scripts/reader-empathy-interpersonal-en-template.html",
        ROOT / "reader/empathy-interpersonal-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/defense-mechanisms/READER-stages-defense.md",
        ROOT / "scripts/reader-stages-defense-template.html",
        ROOT / "reader/stages-defense.html",
        "flow",
    ),
    (
        # 自我の発達段階と心理的防衛機制を、海の像につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/defense-mechanisms/READER-stages-defense-en.md",
        ROOT / "scripts/reader-stages-defense-en-template.html",
        ROOT / "reader/stages-defense-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/personality/READER-personality.md",
        ROOT / "scripts/reader-personality-template.html",
        ROOT / "reader/personality.html",
        "flow",
    ),
    (
        # 性格とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/personality/READER-personality-en.md",
        ROOT / "scripts/reader-personality-en-template.html",
        ROOT / "reader/personality-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/love-history/READER-love-history.md",
        ROOT / "scripts/reader-love-history-template.html",
        ROOT / "reader/love-history.html",
        "flow",
    ),
    (
        # Love とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/love-history/READER-love-history-en.md",
        ROOT / "scripts/reader-love-history-en-template.html",
        ROOT / "reader/love-history-en.html",
        "flow",
    ),
    (
        # Love を、Love と呼びたいものにつなぐ（アダプタ・工事中・noindex・2026-12-31・#303）
        ROOT / "knowledge/research/love-history/READER-love-adapter.md",
        ROOT / "scripts/reader-love-adapter-template.html",
        ROOT / "reader/love-adapter.html",
        "flow",
    ),
    (
        # Love を、Love と呼びたいものにつなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/love-history/READER-love-adapter-en.md",
        ROOT / "scripts/reader-love-adapter-en-template.html",
        ROOT / "reader/love-adapter-en.html",
        "flow",
    ),
    (
        # このサイトの歩み（記録・工事中・日本語だけ・2026-12-17・付箋 i20261214131453jxb）。短い文だけで組む
        ROOT / "knowledge/research/site-history/READER-site-history.md",
        ROOT / "scripts/reader-site-history-template.html",
        ROOT / "ai-collab/site-history.html",
        "flow",
    ),
    (
        # このサイトの歩み：一つにまとめてからの一か月の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/site-history/READER-site-history-en.md",
        ROOT / "scripts/reader-site-history-en-template.html",
        ROOT / "ai-collab/site-history-en.html",
        "flow",
    ),
    (
        # このサイトの歩みの二つ目（12-07 から・更新中・工事中・日本語だけ・2026-12-17）
        ROOT / "knowledge/research/site-history/READER-site-history-2.md",
        ROOT / "scripts/reader-site-history-2-template.html",
        ROOT / "ai-collab/site-history-2.html",
        "flow",
    ),
    (
        # このサイトの歩み：12 月 7 日からの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/site-history/READER-site-history-2-en.md",
        ROOT / "scripts/reader-site-history-2-en-template.html",
        ROOT / "ai-collab/site-history-2-en.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/business-design-syllabus/READER-business-design-syllabus.md",
        ROOT / "scripts/reader-business-design-syllabus-template.html",
        ROOT / "reader/business-design-syllabus.html",
        "flow",
    ),
    (
        # Love駆動開発を、事業構想の授業につなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/business-design-syllabus/READER-business-design-syllabus-en.md",
        ROOT / "scripts/reader-business-design-syllabus-en-template.html",
        ROOT / "reader/business-design-syllabus-en.html",
        "flow",
    ),
    (
        # 独立ページを束ねる並び（付箋帳 i20261119004012n6t・2026-11-19）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-mind.md",
        ROOT / "scripts/reader-shelf-mind-template.html",
        ROOT / "reader/shelf-mind.html",
        "flow",
    ),
    (
        # 心の動きの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-mind-en.md",
        ROOT / "scripts/reader-shelf-mind-en-template.html",
        ROOT / "reader/shelf-mind-en.html",
        "flow",
    ),
    (
        # 独立ページを束ねる並び（付箋帳 i20261119004012n6t・2026-11-19）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-love.md",
        ROOT / "scripts/reader-shelf-love-template.html",
        ROOT / "reader/shelf-love.html",
        "flow",
    ),
    (
        # Love と駆動源の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-love-en.md",
        ROOT / "scripts/reader-shelf-love-en-template.html",
        ROOT / "reader/shelf-love-en.html",
        "flow",
    ),
    (
        # HOME のモジュールの七つの並びに合わせた（2026-11-26・数と組織を数と回転・経営と組織に分け、私を見るを足した）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-self.md",
        ROOT / "scripts/reader-shelf-self-template.html",
        ROOT / "reader/shelf-self.html",
        "flow",
    ),
    (
        # 自我の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-self-en.md",
        ROOT / "scripts/reader-shelf-self-en-template.html",
        ROOT / "reader/shelf-self-en.html",
        "flow",
    ),
    (
        # HOME のモジュールの七つの並びに合わせた（2026-11-26・数と組織を数と回転・経営と組織に分け、私を見るを足した）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-number.md",
        ROOT / "scripts/reader-shelf-number-template.html",
        ROOT / "reader/shelf-number.html",
        "flow",
    ),
    (
        # 数と回転の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-number-en.md",
        ROOT / "scripts/reader-shelf-number-en-template.html",
        ROOT / "reader/shelf-number-en.html",
        "flow",
    ),
    (
        # HOME のモジュールの七つの並びに合わせた（2026-11-26・数と組織を数と回転・経営と組織に分け、私を見るを足した）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-org.md",
        ROOT / "scripts/reader-shelf-org-template.html",
        ROOT / "reader/shelf-org.html",
        "flow",
    ),
    (
        # 経営学と金融の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-org-en.md",
        ROOT / "scripts/reader-shelf-org-en-template.html",
        ROOT / "reader/shelf-org-en.html",
        "flow",
    ),
    (
        # AI 社会の諸問題のガイドページ（デザインフローの図のリクエストから指す・2026-12-09）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-ai-society.md",
        ROOT / "scripts/reader-shelf-ai-society-template.html",
        ROOT / "reader/shelf-ai-society.html",
        "flow",
    ),
    (
        # AI 社会の諸問題の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-ai-society-en.md",
        ROOT / "scripts/reader-shelf-ai-society-en-template.html",
        ROOT / "reader/shelf-ai-society-en.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターンのやり方を並べた棚（2026-12-24）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-project-patterns.md",
        ROOT / "scripts/reader-shelf-project-patterns-template.html",
        ROOT / "reader/shelf-project-patterns.html",
        "flow",
    ),
    (
        # プロジェクトのデザインパターンの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-project-patterns-en.md",
        ROOT / "scripts/reader-shelf-project-patterns-en-template.html",
        ROOT / "reader/shelf-project-patterns-en.html",
        "flow",
    ),
    (
        # 現状分析のやり方を並べた棚（2026-12-24）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-situation-analysis.md",
        ROOT / "scripts/reader-shelf-situation-analysis-template.html",
        ROOT / "reader/shelf-situation-analysis.html",
        "flow",
    ),
    (
        # 現状分析のやり方の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-situation-analysis-en.md",
        ROOT / "scripts/reader-shelf-situation-analysis-en-template.html",
        ROOT / "reader/shelf-situation-analysis-en.html",
        "flow",
    ),
    (
        # 「AI 協働のやり方」の記事を束ねるガイド（カードの一覧・カテゴリで絞る・2026-12-13）。
        # カードは記事の HTML から組むので、記事（ai-kabeuchi ほか）より後に作る（scripts/article_cards_markup.py）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-ai-collab.md",
        ROOT / "scripts/reader-shelf-ai-collab-template.html",
        ROOT / "ai-collab/shelf-ai-collab.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/reader-shelves/READER-shelf-ai-collab-en.md",
        ROOT / "scripts/reader-shelf-ai-collab-en-template.html",
        ROOT / "ai-collab/shelf-ai-collab-en.html",
        "flow",
    ),
    (
        # 独立ページを束ねる並び（付箋帳 i20261119004012n6t・2026-11-19）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-translations.md",
        ROOT / "scripts/reader-shelf-translations-template.html",
        ROOT / "reader/shelf-translations.html",
        "flow",
    ),
    (
        # 原典の日本語訳の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-shelf-translations-en.md",
        ROOT / "scripts/reader-shelf-translations-en-template.html",
        ROOT / "reader/shelf-translations-en.html",
        "flow",
    ),
    (
        # 能力のジャンルの入口（#206・pjdhiro 2026-11-26「能力という上位概念の下に思考がありますね」）
        ROOT / "knowledge/research/reader-shelves/READER-abilities.md",
        ROOT / "scripts/reader-abilities-template.html",
        ROOT / "reader/abilities.html",
        "flow",
    ),
    (
        # 能力の目次の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-abilities-en.md",
        ROOT / "scripts/reader-abilities-en-template.html",
        ROOT / "reader/abilities-en.html",
        "flow",
    ),
    (
        # 人類の man（説明書）を集めるガイド（DESIGN-INTENT G4・pjdhiro 2026-11-26「ガイドのような独立ページを作って、そこからリンクさせるのがいいと思うけど」）
        ROOT / "knowledge/research/man/READER-man.md",
        ROOT / "scripts/reader-man-template.html",
        ROOT / "reader/man.html",
        "flow",
    ),
    (
        # 数学の関数を、man の書き方につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/man/READER-man-en.md",
        ROOT / "scripts/reader-man-en-template.html",
        ROOT / "reader/man-en.html",
        "flow",
    ),
    (
        # 公的な能力の枠組みの項目にページを当てた照合の表（docs/RELEASE-STAGES.md 3.1 の段 1・pjdhiro 2026-11-26）
        ROOT / "knowledge/research/competency-frameworks/READER-competency-frameworks.md",
        ROOT / "scripts/reader-competency-frameworks-template.html",
        ROOT / "reader/competency-frameworks.html",
        "flow",
    ),
    (
        # 公的な能力の枠組みで測った、このサイトの範囲の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/competency-frameworks/READER-competency-frameworks-en.md",
        ROOT / "scripts/reader-competency-frameworks-en-template.html",
        ROOT / "reader/competency-frameworks-en.html",
        "flow",
    ),
    (
        # WEF『仕事の未来レポート2027』のスキル 16 に、このサイトのページを当てた案内（2026-12-14）
        ROOT / "knowledge/research/wef-2027/READER-wef-2027-skills.md",
        ROOT / "scripts/reader-wef-2027-skills-template.html",
        ROOT / "reader/wef-2027-skills.html",
        "flow",
    ),
    (
        # 英語版（Claude の訳・2026-12-14）。日本語版と同じく工事中で noindex。日本語版を直したら、同じ作業で合わせる
        ROOT / "knowledge/research/wef-2027/READER-wef-2027-skills-en.md",
        ROOT / "scripts/reader-wef-2027-skills-en-template.html",
        ROOT / "reader/wef-2027-skills-en.html",
        "flow",
    ),
    (
        # 人材管理を O*NET の定義の四つの働きに分け、このサイトのページを当てた案内（2026-12-14）
        ROOT / "knowledge/research/talent-management/READER-talent-management.md",
        ROOT / "scripts/reader-talent-management-template.html",
        ROOT / "reader/talent-management.html",
        "flow",
    ),
    (
        # 人材管理と、このサイトの読み物の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/talent-management/READER-talent-management-en.md",
        ROOT / "scripts/reader-talent-management-en-template.html",
        ROOT / "reader/talent-management-en.html",
        "flow",
    ),
    (
        # 用語集：概念ページの語と一旦の定義の並び（2026-12-16）。
        # 正本は scripts/build-glossary.py が概念ページの生成物から作る。main が、ほかのページの後で作り直してから組む
        ROOT / "knowledge/research/concept-pages/READER-glossary.md",
        ROOT / "scripts/reader-glossary-template.html",
        ROOT / "reader/glossary.html",
        "flow",
    ),
    (
        # 用語集 - 目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/concept-pages/READER-glossary-en.md",
        ROOT / "scripts/reader-glossary-en-template.html",
        ROOT / "reader/glossary-en.html",
        "flow",
    ),
    (
        # このサイトを外の物差しで測った結果の並び（docs/RELEASE-STAGES.md の公開の顔・pjdhiro 2026-11-26）
        ROOT / "knowledge/research/site-evaluation/READER-site-evaluation.md",
        ROOT / "scripts/reader-site-evaluation-template.html",
        ROOT / "reader/site-evaluation.html",
        "flow",
    ),
    (
        # サイトの評価の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/site-evaluation/READER-site-evaluation-en.md",
        ROOT / "scripts/reader-site-evaluation-en-template.html",
        ROOT / "reader/site-evaluation-en.html",
        "flow",
    ),
    (
        # 教材としての評価チェックシート（工事中。docs/release-stages/material-criteria.md・pjdhiro 2026-11-28「ベータ版の評価チェックシートとしてはもう活用していきましょう」）
        ROOT / "knowledge/research/material-checklist/READER-material-checklist.md",
        ROOT / "scripts/reader-material-checklist-template.html",
        ROOT / "reader/material-checklist.html",
        "flow",
    ),
    (
        # 教材としての評価チェックシートの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/material-checklist/READER-material-checklist-en.md",
        ROOT / "scripts/reader-material-checklist-en-template.html",
        ROOT / "reader/material-checklist-en.html",
        "flow",
    ),
    (
        # このサイトについての道案内（pjdhiro 2026-11-26。Menu の Sites から指す）
        ROOT / "knowledge/research/site-about/READER-about.md",
        ROOT / "scripts/reader-about-template.html",
        ROOT / "reader/about.html",
        "flow",
    ),
    (
        # このサイトについて - 目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-about-en.md",
        ROOT / "scripts/reader-about-en-template.html",
        ROOT / "reader/about-en.html",
        "flow",
    ),
    (
        # このサイトのページの種類（2026-12-14。平面図と表、本・事例報告・IT の三つのたとえ。工事中）
        ROOT / "knowledge/research/site-about/READER-site-architecture.md",
        ROOT / "scripts/reader-site-architecture-template.html",
        ROOT / "reader/site-architecture.html",
        "flow",
    ),
    (
        # ページの種類の目次の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-architecture-en.md",
        ROOT / "scripts/reader-site-architecture-en-template.html",
        ROOT / "reader/site-architecture-en.html",
        "flow",
    ),
    (
        # ナレッジタイプ（2026-12-16。「このサイトのページの種類」の子。四つの見方の一つ）
        ROOT / "knowledge/research/site-about/READER-site-knowledge-type.md",
        ROOT / "scripts/reader-site-knowledge-type-template.html",
        ROOT / "reader/site-knowledge-type.html",
        "flow",
    ),
    (
        # ナレッジタイプ：ページをコードの部品にたとえるの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-knowledge-type-en.md",
        ROOT / "scripts/reader-site-knowledge-type-en-template.html",
        ROOT / "reader/site-knowledge-type-en.html",
        "flow",
    ),
    (
        # DITA で見る（2026-12-16。「このサイトのページの種類」の子。四つの見方の一つ）
        ROOT / "knowledge/research/site-about/READER-site-dita.md",
        ROOT / "scripts/reader-site-dita-template.html",
        ROOT / "reader/site-dita.html",
        "flow",
    ),
    (
        # このサイトを、DITA につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-dita-en.md",
        ROOT / "scripts/reader-site-dita-en-template.html",
        ROOT / "reader/site-dita-en.html",
        "flow",
    ),
    (
        # UML で見る（2026-12-16。「このサイトのページの種類」の子。四つの見方の一つ）
        ROOT / "knowledge/research/site-about/READER-site-uml.md",
        ROOT / "scripts/reader-site-uml-template.html",
        ROOT / "reader/site-uml.html",
        "flow",
    ),
    (
        # このサイトを、UML につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-uml-en.md",
        ROOT / "scripts/reader-site-uml-en-template.html",
        ROOT / "reader/site-uml-en.html",
        "flow",
    ),
    (
        # UML全体図（2026-12-27・図だけのページ。並べ方は src/content/uml-overview.json を手で直す。図は src/ui/uml-overview.js）
        ROOT / "knowledge/research/site-about/READER-uml-overview.md",
        ROOT / "scripts/reader-uml-overview-template.html",
        ROOT / "reader/uml-overview.html",
        "flow",
    ),
    (
        # UML 全体図 - 目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-uml-overview-en.md",
        ROOT / "scripts/reader-uml-overview-en-template.html",
        ROOT / "reader/uml-overview-en.html",
        "flow",
    ),
    (
        # C4 で見る（2026-12-16。「このサイトのページの種類」の子。四つの見方の一つ）
        ROOT / "knowledge/research/site-about/READER-site-c4.md",
        ROOT / "scripts/reader-site-c4-template.html",
        ROOT / "reader/site-c4.html",
        "flow",
    ),
    (
        # このサイトを、C4 モデルにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-c4-en.md",
        ROOT / "scripts/reader-site-c4-en-template.html",
        ROOT / "reader/site-c4-en.html",
        "flow",
    ),
    (
        # デザインパターンを、このサイトに当てる（工事中・2026-12-24。「このサイトのページの種類」の子）
        ROOT / "knowledge/research/site-about/READER-site-design-patterns.md",
        ROOT / "scripts/reader-site-design-patterns-template.html",
        ROOT / "reader/site-design-patterns.html",
        "flow",
    ),
    (
        # このサイトを、デザインパターンにつなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/site-about/READER-site-design-patterns-en.md",
        ROOT / "scripts/reader-site-design-patterns-en-template.html",
        ROOT / "reader/site-design-patterns-en.html",
        "flow",
    ),
    (
        # デザインパターンとは（工事中・2026-12-24）。このサイトへの当てはめは site-design-patterns.html
        ROOT / "knowledge/research/design-patterns/READER-design-patterns.md",
        ROOT / "scripts/reader-design-patterns-template.html",
        ROOT / "reader/design-patterns.html",
        "flow",
    ),
    (
        # デザインパターンとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/design-patterns/READER-design-patterns-en.md",
        ROOT / "scripts/reader-design-patterns-en-template.html",
        ROOT / "reader/design-patterns-en.html",
        "flow",
    ),
    (
        # C4 モデルとは（工事中）。四つの見方の概念ページ（標準・自作ライブラリ）。このサイトへの当てはめは
        # site-c4.html、目次は site-architecture.html（2026-12-17）
        ROOT / "knowledge/research/c4-model/READER-c4-model.md",
        ROOT / "scripts/reader-c4-model-template.html",
        ROOT / "reader/c4-model.html",
        "flow",
    ),
    (
        # C4 モデルとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/c4-model/READER-c4-model-en.md",
        ROOT / "scripts/reader-c4-model-en-template.html",
        ROOT / "reader/c4-model-en.html",
        "flow",
    ),
    (
        # UML とは（工事中）。四つの見方の概念ページ（標準・自作ライブラリ）。このサイトへの当てはめは
        # site-uml.html、目次は site-architecture.html（2026-12-17）
        ROOT / "knowledge/research/uml/READER-uml.md",
        ROOT / "scripts/reader-uml-template.html",
        ROOT / "reader/uml.html",
        "flow",
    ),
    (
        # UML とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/uml/READER-uml-en.md",
        ROOT / "scripts/reader-uml-en-template.html",
        ROOT / "reader/uml-en.html",
        "flow",
    ),
    (
        # DITA とは（工事中）。四つの見方の概念ページ（標準・自作ライブラリ）。このサイトへの当てはめは
        # site-dita.html、目次は site-architecture.html（2026-12-17）
        ROOT / "knowledge/research/dita/READER-dita.md",
        ROOT / "scripts/reader-dita-template.html",
        ROOT / "reader/dita.html",
        "flow",
    ),
    (
        # DITA とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/dita/READER-dita-en.md",
        ROOT / "scripts/reader-dita-en-template.html",
        ROOT / "reader/dita-en.html",
        "flow",
    ),
    (
        # ナレッジタイプとは（工事中）。四つの見方の概念ページ（標準・自作ライブラリ）。このサイトへの当てはめは
        # site-knowledge-type.html、目次は site-architecture.html（2026-12-17）
        ROOT / "knowledge/research/knowledge-type/READER-knowledge-type.md",
        ROOT / "scripts/reader-knowledge-type-template.html",
        ROOT / "reader/knowledge-type.html",
        "flow",
    ),
    (
        # ナレッジタイプとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/knowledge-type/READER-knowledge-type-en.md",
        ROOT / "scripts/reader-knowledge-type-en-template.html",
        ROOT / "reader/knowledge-type-en.html",
        "flow",
    ),
    (
        # 学問の地図（docs/RELEASE-STAGES.md 3.2 の段 1・pjdhiro 2026-11-26 判断のページ「升目の絵（触れた所を塗る）」）。
        # 数と升目は docs/release-stages/kaken-map.json（scripts/release-maps.py が TSV から作る）から差し込む
        ROOT / "knowledge/research/site-evaluation/READER-kaken-map.md",
        ROOT / "scripts/reader-kaken-map-template.html",
        ROOT / "reader/kaken-map.html",
        "flow",
    ),
    (
        # 科研費の審査区分で測った、このサイトの範囲の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/site-evaluation/READER-kaken-map-en.md",
        ROOT / "scripts/reader-kaken-map-en-template.html",
        ROOT / "reader/kaken-map-en.html",
        "flow",
    ),
    (
        # 能動・受動と Falling を、自他と認知の円に置く（試し・工事中。旧題 自己と自他と認知の円）。図は src/self-stage-circle.js。自我の発達段階とはにも埋め込む（pjdhiro 2026-12-02）
        ROOT / "knowledge/research/self-stage-circle/READER-self-stage-circle.md",
        ROOT / "scripts/reader-self-stage-circle-template.html",
        ROOT / "reader/self-stage-circle.html",
        "flow",
    ),
    (
        # 能動・受動と Falling を、自他と認知の円に置く（試し）の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/self-stage-circle/READER-self-stage-circle-en.md",
        ROOT / "scripts/reader-self-stage-circle-en-template.html",
        ROOT / "reader/self-stage-circle-en.html",
        "flow",
    ),
    (
        # デザインフロー（工事中）。HOME の図を一枚だけ置き、検索と共有（og:image）に出すページ（2026-12-09）。
        # 図・説明・リンクの一覧は、md の印のあいだに pd/scripts/build-design-flow-static.mjs が JSON から入れる
        ROOT / "knowledge/research/design-flow/READER-design-flow.md",
        ROOT / "scripts/reader-design-flow-template.html",
        ROOT / "reader/design-flow.html",
        "flow",
    ),
    (
        # プロジェクトデザインのフローの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/design-flow/READER-design-flow-en.md",
        ROOT / "scripts/reader-design-flow-en-template.html",
        ROOT / "reader/design-flow-en.html",
        "flow",
    ),
    (
        # Falling とは（工事中）。Falling を定義する概念ページ（2026-12-07 に様式に合わせて作り直した・#248）。HOME の Falling の節の棚の先頭に置く（2026-12-05）
        ROOT / "knowledge/research/falling/READER-falling.md",
        ROOT / "scripts/reader-falling-template.html",
        ROOT / "reader/falling.html",
        "flow",
    ),
    (
        # Falling とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/falling/READER-falling-en.md",
        ROOT / "scripts/reader-falling-en-template.html",
        ROOT / "reader/falling-en.html",
        "flow",
    ),
    (
        # 恐れの種類とは（工事中・叩き台）。リソの型 × 発達のレベルを状態の見取りとして読む概念ページ（2026-12-07）。HOME・棚・サイトマップには載せない
        ROOT / "knowledge/research/protected-holes/READER-protected-holes.md",
        ROOT / "scripts/reader-protected-holes-template.html",
        ROOT / "reader/protected-holes.html",
        "flow",
    ),
    (
        # 恐れの種類とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/protected-holes/READER-protected-holes-en.md",
        ROOT / "scripts/reader-protected-holes-en-template.html",
        ROOT / "reader/protected-holes-en.html",
        "flow",
    ),
    (
        # 自我の発達段階と性格を、恐れにつなぐ（工事中・探索中のノート）。仮定と仮説を番号つきで先に置き、その上で暫定の見取りを組む（2026-12-09）。
        # HOME・棚・サイトマップに載せず、ほかのページからもまだ指さない
        ROOT / "knowledge/research/fear-stages-personality/READER-fear-stages-personality.md",
        ROOT / "scripts/reader-fear-stages-personality-template.html",
        ROOT / "reader/fear-stages-personality.html",
        "flow",
    ),
    (
        # 自我の発達段階と性格を、恐れにつなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/fear-stages-personality/READER-fear-stages-personality-en.md",
        ROOT / "scripts/reader-fear-stages-personality-en-template.html",
        ROOT / "reader/fear-stages-personality-en.html",
        "flow",
    ),
    (
        # 恐れの見取りを、使うときに確かめること。fear-stages-personality の第三部（診断ではない・使うときの手がかり・言葉の聞こえ方・研究）を分けたもの（2026-12-17・ナレッジタイプ test）
        ROOT / "knowledge/research/fear-stages-personality/READER-fear-stages-use.md",
        ROOT / "scripts/reader-fear-stages-use-template.html",
        ROOT / "reader/fear-stages-use.html",
        "flow",
    ),
    (
        # 恐れの見取りを、使うときに確かめることの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/fear-stages-personality/READER-fear-stages-use-en.md",
        ROOT / "scripts/reader-fear-stages-use-en-template.html",
        ROOT / "reader/fear-stages-use-en.html",
        "flow",
    ),
    (
        # 心の現状分析手法（私の場合） — pjdhiro の実践の一事例（工事中・素朴体験論）。pjdhiro の心の現状分析のやり方（止観・81 の状況・穴と圧・力動の三軸）を並べる（2026-12-10）。
        # HOME・棚・サイトマップに載せない。Love駆動開発の章「段階と性格で、信頼と安心の見え方は、どう変わるか」からリンクする
        ROOT / "knowledge/research/psyche-asis/READER-psyche-asis.md",
        ROOT / "scripts/reader-psyche-asis-template.html",
        ROOT / "reader/psyche-asis.html",
        "flow",
    ),
    (
        # 心の現状分析手法（まとめ）。解説のページの前段の入口・再訪の簡易参照・スライド（2026-12-12・判断のページ）。
        # 中身は解説のページの側の psyche-asis.json。解説のページの冒頭も同じ JSON から組む。英語は日本語が固まってから
        ROOT / "knowledge/research/psyche-asis/READER-psyche-asis-summary.md",
        ROOT / "scripts/reader-psyche-asis-summary-template.html",
        ROOT / "reader/psyche-asis-summary.html",
        "flow",
    ),
    (
        # 心の現状分析手法の目次の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/psyche-asis/READER-psyche-asis-summary-en.md",
        ROOT / "scripts/reader-psyche-asis-summary-en-template.html",
        ROOT / "reader/psyche-asis-summary-en.html",
        "flow",
    ),
    (
        # 心の現状分析手法の目次（工事中・noindex・2026-12-30）
        ROOT / "knowledge/research/reader-shelves/READER-psyche-asis-guide.md",
        ROOT / "scripts/reader-psyche-asis-guide-template.html",
        ROOT / "reader/psyche-asis-guide.html",
        "flow",
    ),
    (
        # 心の現状分析手法の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-psyche-asis-guide-en.md",
        ROOT / "scripts/reader-psyche-asis-guide-en-template.html",
        ROOT / "reader/psyche-asis-guide-en.html",
        "flow",
    ),
    (
        # 英語の短い版（全訳ではない・2026-12-11 pjdhiro の承認）。日本語版に毎回は追いつかない。英訳した日本語版の版はテンプレートに書く
        ROOT / "knowledge/research/psyche-asis/READER-psyche-asis-en.md",
        ROOT / "scripts/reader-psyche-asis-en-template.html",
        ROOT / "reader/psyche-asis-en.html",
        "flow",
    ),
    (
        # 人間関係のスキル（工事中・道案内）。人と関わる力を、このサイトのどのページで読むかのハブ。概念ページではない。
        # PMBOK ガイド第 7 版の 2.2.4.4 は入口の一つ（2026-12-08）。HOME・棚・サイトマップには載せない
        ROOT / "knowledge/research/interpersonal-skills/READER-interpersonal-skills.md",
        ROOT / "scripts/reader-interpersonal-skills-template.html",
        ROOT / "reader/interpersonal-skills.html",
        "flow",
    ),
    (
        # 人間関係のスキルの目次の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/interpersonal-skills/READER-interpersonal-skills-en.md",
        ROOT / "scripts/reader-interpersonal-skills-en-template.html",
        ROOT / "reader/interpersonal-skills-en.html",
        "flow",
    ),
    (
        # 間にある概念（工事中）。重要な概念を集め、ハブや橋のような結び目を分類しながら考えるページ。概念ページではない（2026-12-08）。HOME・棚・サイトマップには載せない
        ROOT / "knowledge/research/knowledge-map/READER-knowledge-map.md",
        ROOT / "scripts/reader-knowledge-map-template.html",
        ROOT / "reader/knowledge-map.html",
        "flow",
    ),
    (
        # 間にある概念の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/knowledge-map/READER-knowledge-map-en.md",
        ROOT / "scripts/reader-knowledge-map-en-template.html",
        ROOT / "reader/knowledge-map-en.html",
        "flow",
    ),
    (
        # 負債とは（工事中・叩き台・題は仮）。負債を貸し手と借り手の間の約束として見る概念ページ（2026-12-08。株式と負債とはに替えた）。
        # 会計と金融の図は理解負債の読み物の側に一か所だけ置き、ここからはリンクで呼ぶ。間にある概念のページの節「会計と金融」と理解負債とはから指す。HOME・棚・サイトマップには載せない
        ROOT / "knowledge/research/debt/READER-debt.md",
        ROOT / "scripts/reader-debt-template.html",
        ROOT / "reader/debt.html",
        "flow",
    ),
    (
        # 負債とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/debt/READER-debt-en.md",
        ROOT / "scripts/reader-debt-en-template.html",
        ROOT / "reader/debt-en.html",
        "flow",
    ),
    (
        # 知への信頼とは（工事中・題は仮）。分かっているはずの人を信じて理解を借りる信じ方を定義する概念ページ。
        # 間にある概念の節「知への信頼」から指す（2026-12-08）。HOME・棚・サイトマップには載せない
        ROOT / "knowledge/research/knowledge-trust/READER-knowledge-trust.md",
        ROOT / "scripts/reader-knowledge-trust-template.html",
        ROOT / "reader/knowledge-trust.html",
        "flow",
    ),
    (
        # 知への信頼とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/knowledge-trust/READER-knowledge-trust-en.md",
        ROOT / "scripts/reader-knowledge-trust-en-template.html",
        ROOT / "reader/knowledge-trust-en.html",
        "flow",
    ),
    (
        # 認知の降伏とは（工事中）。AI の出力を確かめないまま受け取る傾向を定義する概念ページ。
        # 理解負債の読み物の第十一章の畳み「AI の出力を確かめられるか」を分けた（2026-12-08）
        ROOT / "knowledge/research/cognitive-surrender/READER-cognitive-surrender.md",
        ROOT / "scripts/reader-cognitive-surrender-template.html",
        ROOT / "reader/cognitive-surrender.html",
        "flow",
    ),
    (
        # 認知の降伏とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/cognitive-surrender/READER-cognitive-surrender-en.md",
        ROOT / "scripts/reader-cognitive-surrender-en-template.html",
        ROOT / "reader/cognitive-surrender-en.html",
        "flow",
    ),
    (
        # 三つの軸で照らすとは（工事中）。互いに遠い三つの見方から照らし、引き合う所として概念を指すやり方を定義する
        # 自作ライブラリの概念ページ（#263・2026-12-17）
        ROOT / "knowledge/research/three-axes/READER-three-axes.md",
        ROOT / "scripts/reader-three-axes-template.html",
        ROOT / "reader/three-axes.html",
        "flow",
    ),
    (
        # 三つの軸で照らすとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/three-axes/READER-three-axes-en.md",
        ROOT / "scripts/reader-three-axes-en-template.html",
        ROOT / "reader/three-axes-en.html",
        "flow",
    ),
    (
        # 創造の現状分析フレームワークとは（工事中・呼び名は仮）。場・波・縁・渦・束を物事を見る枠として使う、pjdhiro の
        # 思考の枠組みを定義する自作ライブラリの概念ページ。段階の仮説と検証は cs が持つ（2026-12-21）
        ROOT / "knowledge/research/creation-framework/READER-creation-framework.md",
        ROOT / "scripts/reader-creation-framework-template.html",
        ROOT / "reader/creation-framework.html",
        "flow",
    ),
    (
        # 創造の現状分析フレームワークとはの英語版（2026-12-26・Claude の訳・検索に出す）
        ROOT / "knowledge/research/creation-framework/READER-creation-framework-en.md",
        ROOT / "scripts/reader-creation-framework-en-template.html",
        ROOT / "reader/creation-framework-en.html",
        "flow",
    ),
    (
        # 創造の現状分析フレームワーク（やり方）（工事中）。スケールを決め、五つの語に当て、気づきを置く
        # やり方のページ（proc）。枠の定義は creation-framework.html（2026-12-21）
        ROOT / "knowledge/research/creation-framework-use/READER-creation-framework-use.md",
        ROOT / "scripts/reader-creation-framework-use-template.html",
        ROOT / "reader/creation-framework-use.html",
        "flow",
    ),
    (
        # 創造の現状分析フレームワーク（やり方）の英語版（2026-12-26・Claude の訳・検索に出す）
        ROOT / "knowledge/research/creation-framework-use/READER-creation-framework-use-en.md",
        ROOT / "scripts/reader-creation-framework-use-en-template.html",
        ROOT / "reader/creation-framework-use-en.html",
        "flow",
    ),
    (
        # 洞察とは（工事中）。洞察という語を定義する標準ライブラリの概念ページ。これまでの言われ方を原典で並べ、
        # このサイトの使い方（言葉にし得ない所を指し示すやり方）を仮の定義として置く（#271・2026-12-18）
        ROOT / "knowledge/research/insight/READER-insight.md",
        ROOT / "scripts/reader-insight-template.html",
        ROOT / "reader/insight.html",
        "flow",
    ),
    (
        # 洞察とはの英語版（Claude の訳・2026-12-18）。日本語版と同じく工事中で noindex。日本語版を直したら、同じ作業で合わせる
        ROOT / "knowledge/research/insight/READER-insight-en.md",
        ROOT / "scripts/reader-insight-en-template.html",
        ROOT / "reader/insight-en.html",
        "flow",
    ),
    (
        # アジャイルとは（工事中）。アジャイルという語を定義する標準ライブラリの概念ページ。これまでの言われ方を原典で並べ、
        # スクラムの名が竹内・野中 1986 の論文から受け継がれた経緯を原典でたどる（2026-12-18）
        ROOT / "knowledge/research/agile/READER-agile.md",
        ROOT / "scripts/reader-agile-template.html",
        ROOT / "reader/agile.html",
        "flow",
    ),
    (
        # アジャイルとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/agile/READER-agile-en.md",
        ROOT / "scripts/reader-agile-en-template.html",
        ROOT / "reader/agile-en.html",
        "flow",
    ),
    (
        # 要件定義とは（標準ライブラリ・工事中）。世間の標準を同じ項目で並べ、プロジェクトデザインとの重なりを見る（2026-12-27）
        ROOT / "knowledge/research/requirements-definition/READER-requirements-definition.md",
        ROOT / "scripts/reader-requirements-definition-template.html",
        ROOT / "reader/requirements-definition.html",
        "flow",
    ),
    (
        # 要件定義とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/requirements-definition/READER-requirements-definition-en.md",
        ROOT / "scripts/reader-requirements-definition-en-template.html",
        ROOT / "reader/requirements-definition-en.html",
        "flow",
    ),
    (
        # テスト駆動開発とは（標準ライブラリ・工事中）。その文脈でのテストの定義も同じページに置く（2026-12-28）
        ROOT / "knowledge/research/test-driven-development/READER-test-driven-development.md",
        ROOT / "scripts/reader-test-driven-development-template.html",
        ROOT / "reader/test-driven-development.html",
        "flow",
    ),
    (
        # テスト駆動開発とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/test-driven-development/READER-test-driven-development-en.md",
        ROOT / "scripts/reader-test-driven-development-en-template.html",
        ROOT / "reader/test-driven-development-en.html",
        "flow",
    ),
    (
        # 抱持とは（工事中）。違和感を問いとして抱え保つこと（欠損駆動思考の言葉）を定義する概念ページ。
        # 欠損駆動思考の入口・信号の層と Love駆動開発に散っていた説明を一つにまとめた（2026-12-11）
        ROOT / "knowledge/research/holding/READER-holding.md",
        ROOT / "scripts/reader-holding-template.html",
        ROOT / "reader/holding.html",
        "flow",
    ),
    (
        # 抱持とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/holding/READER-holding-en.md",
        ROOT / "scripts/reader-holding-en-template.html",
        ROOT / "reader/holding-en.html",
        "flow",
    ),
    (
        # 抱持を、「〇〇の抱持」につなぐ（アダプタ・名は仮・工事中・noindex・2026-12-30）
        ROOT / "knowledge/research/holding-names/READER-holding-names.md",
        ROOT / "scripts/reader-holding-names-template.html",
        ROOT / "reader/holding-names.html",
        "flow",
    ),
    (
        # 抱持を、「〇〇の抱持」につなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/holding-names/READER-holding-names-en.md",
        ROOT / "scripts/reader-holding-names-en-template.html",
        ROOT / "reader/holding-names-en.html",
        "flow",
    ),
    (
        # 抱持の目次（目次・工事中・noindex・2026-12-30）
        ROOT / "knowledge/research/reader-shelves/READER-holding-guide.md",
        ROOT / "scripts/reader-holding-guide-template.html",
        ROOT / "reader/holding-guide.html",
        "flow",
    ),
    (
        # 抱持の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-holding-guide-en.md",
        ROOT / "scripts/reader-holding-guide-en-template.html",
        ROOT / "reader/holding-guide-en.html",
        "flow",
    ),
    (
        # シャドーとは（工事中）。ユングの影（シャドー）の語を、パブリックドメインの英訳（1923・1928）と
        # クック＝グロイター（2013）で読めたところだけ置く概念ページ。アニマ・アニムスとアダマスを周りの節に置く（2026-12-13）
        ROOT / "knowledge/research/shadow/READER-shadow.md",
        ROOT / "scripts/reader-shadow-template.html",
        ROOT / "reader/shadow.html",
        "flow",
    ),
    (
        # シャドーとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/shadow/READER-shadow-en.md",
        ROOT / "scripts/reader-shadow-en-template.html",
        ROOT / "reader/shadow-en.html",
        "flow",
    ),
    (
        # リーダーシップとは（工事中）。リーダーシップの語を、権利の切れた本と無料で読める論文で本文を読めたところだけで置く
        # 概念ページ。社会的影響力は、集団や組織の内と外に向く影響で分けて置く（2026-12-14）
        ROOT / "knowledge/research/leadership/READER-leadership.md",
        ROOT / "scripts/reader-leadership-template.html",
        ROOT / "reader/leadership.html",
        "flow",
    ),
    (
        # リーダーシップとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/leadership/READER-leadership-en.md",
        ROOT / "scripts/reader-leadership-en-template.html",
        ROOT / "reader/leadership-en.html",
        "flow",
    ),
    (
        # エフェクチュエーションとは（工事中）。エフェクチュエーションの語を、サラスバシーと共同研究者の論文で本文を
        # 読めたところだけで置く概念ページ。心の現状分析手法と重ねた読みは psyche-effectuation のノート（2026-12-14）
        ROOT / "knowledge/research/effectuation/READER-effectuation.md",
        ROOT / "scripts/reader-effectuation-template.html",
        ROOT / "reader/effectuation.html",
        "flow",
    ),
    (
        # エフェクチュエーションとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/effectuation/READER-effectuation-en.md",
        ROOT / "scripts/reader-effectuation-en-template.html",
        ROOT / "reader/effectuation-en.html",
        "flow",
    ),
    (
        # 般若心経とは（工事中）。玄奘訳を段ごとに読み、学派ごとの読みと成り立ちの論争を割れたまま並べる概念ページ。
        # 不二（非二元）とはと Love駆動開発に散っていた心経の説明を一つにまとめた（2026-12-12）
        ROOT / "knowledge/research/heart-sutra/READER-heart-sutra.md",
        ROOT / "scripts/reader-heart-sutra-template.html",
        ROOT / "reader/heart-sutra.html",
        "flow",
    ),
    (
        # 般若心経とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/heart-sutra/READER-heart-sutra-en.md",
        ROOT / "scripts/reader-heart-sutra-en-template.html",
        ROOT / "reader/heart-sutra-en.html",
        "flow",
    ),
    (
        # 創造の定義（工事中）。創造の語の一般の言われ方を原典で並べる標準ライブラリの概念ページ。
        # このサイトの五段階の定義は cs/reader/five-stages.html に分け、ここでは対応づけない（#288・2026-12-24）
        ROOT / "knowledge/research/creation-definition/READER-creation-definition.md",
        ROOT / "scripts/reader-creation-definition-template.html",
        ROOT / "reader/creation-definition.html",
        "flow",
    ),
    (
        # 創造の定義の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/creation-definition/READER-creation-definition-en.md",
        ROOT / "scripts/reader-creation-definition-en-template.html",
        ROOT / "reader/creation-definition-en.html",
        "flow",
    ),
    (
        # 創造の定義を、創造の5段階につなぐ（アダプタ・工事中）。一般の創造の定義を行、五段階を列にして照らす（2026-12-24・#288）
        ROOT / "knowledge/research/creation-definition-five-stages/READER-creation-definition-five-stages.md",
        ROOT / "scripts/reader-creation-definition-five-stages-template.html",
        ROOT / "reader/creation-definition-five-stages.html",
        "flow",
    ),
    (
        # 創造の定義を、創造の5段階につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/creation-definition-five-stages/READER-creation-definition-five-stages-en.md",
        ROOT / "scripts/reader-creation-definition-five-stages-en-template.html",
        ROOT / "reader/creation-definition-five-stages-en.html",
        "flow",
    ),
    (
        # 意識とは（工事中）。意識の語が論ごとに違うものを指すことを原典で並べ、一旦の定義を置く標準ライブラリの概念ページ（2026-12-22）
        ROOT / "knowledge/research/consciousness/READER-consciousness.md",
        ROOT / "scripts/reader-consciousness-template.html",
        ROOT / "reader/consciousness.html",
        "flow",
    ),
    (
        # 意識の定義の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/consciousness/READER-consciousness-en.md",
        ROOT / "scripts/reader-consciousness-en-template.html",
        ROOT / "reader/consciousness-en.html",
        "flow",
    ),
    (
        # 思考は心理の影響を受けるのか（工事中）。散らばっていた、心理が思考に入り込む所を一枚で見渡す自作ライブラリの概念ページ（2026-12-24）
        ROOT / "knowledge/research/mind-in-thinking/READER-mind-in-thinking.md",
        ROOT / "scripts/reader-mind-in-thinking-template.html",
        ROOT / "reader/mind-in-thinking.html",
        "flow",
    ),
    (
        # 思考は心理の影響を受けるのかの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/mind-in-thinking/READER-mind-in-thinking-en.md",
        ROOT / "scripts/reader-mind-in-thinking-en-template.html",
        ROOT / "reader/mind-in-thinking-en.html",
        "flow",
    ),
    (
        # 創造的心理とは（工事中）。新しいものが生まれるまでの間の心の状態を見る自作ライブラリの概念ページ（2026-12-25）
        ROOT / "knowledge/research/creative-mind/READER-creative-mind.md",
        ROOT / "scripts/reader-creative-mind-template.html",
        ROOT / "reader/creative-mind.html",
        "flow",
    ),
    (
        # 心と身体の間の仮説（工事中）。as/knowledge/hypothesis-figures/ の八枚の図を並べる自作ライブラリの概念ページ（2026-12-22）
        ROOT / "knowledge/research/consciousness-hypothesis/READER-consciousness-hypothesis.md",
        ROOT / "scripts/reader-consciousness-hypothesis-template.html",
        ROOT / "reader/consciousness-hypothesis.html",
        "flow",
    ),
    (
        # 心と身体の間の仮説の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/consciousness-hypothesis/READER-consciousness-hypothesis-en.md",
        ROOT / "scripts/reader-consciousness-hypothesis-en-template.html",
        ROOT / "reader/consciousness-hypothesis-en.html",
        "flow",
    ),
    (
        # ジュリア集合とは（工事中）。式のくり返しでふるまいが荒れる点の集まりを、Milnor の講義録と Douady–Hubbard・McMullen を原典に
        # 定義する外部ライブラリの概念ページ。切り口は、二対一の折り返しが同じなら同じ形が現れること（#280・2026-12-22）
        ROOT / "knowledge/research/julia-set/READER-julia-set.md",
        ROOT / "scripts/reader-julia-set-template.html",
        ROOT / "reader/julia-set.html",
        "flow",
    ),
    (
        # ジュリア集合とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/julia-set/READER-julia-set-en.md",
        ROOT / "scripts/reader-julia-set-en-template.html",
        ROOT / "reader/julia-set-en.html",
        "flow",
    ),
    (
        # 場の量子論とは（工事中）。場をもとに置き、粒子を場の励起として描く物理の枠組みを、Tong の講義ノートを原典に
        # 定義する外部ライブラリの概念ページ。やり方のページ creation-framework-use.html の事例 1 から呼ばれる（2026-12-21）
        ROOT / "knowledge/research/quantum-field-theory/READER-quantum-field-theory.md",
        ROOT / "scripts/reader-quantum-field-theory-template.html",
        ROOT / "reader/quantum-field-theory.html",
        "flow",
    ),
    (
        # 場の量子論とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/quantum-field-theory/READER-quantum-field-theory-en.md",
        ROOT / "scripts/reader-quantum-field-theory-en-template.html",
        ROOT / "reader/quantum-field-theory-en.html",
        "flow",
    ),
    (
        # 忍術の伝書に書かれた、心の持ち方（工事中）。萬川集海・正忍記・忍秘伝の心の持ち方の条を、写本の画像で読んで
        # 書ごとに並べる。翻字は崩し字を Claude が読んだもの。画像は載せず所蔵者のビューアへリンク（2026-12-11）
        ROOT / "knowledge/research/ninja-mind/READER-ninja-mind.md",
        ROOT / "scripts/reader-ninja-mind-template.html",
        ROOT / "reader/ninja-mind.html",
        "flow",
    ),
    (
        # 忍術の伝書に書かれた、心の持ち方の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/ninja-mind/READER-ninja-mind-en.md",
        ROOT / "scripts/reader-ninja-mind-en-template.html",
        ROOT / "reader/ninja-mind-en.html",
        "flow",
    ),
    (
        # 時間とは（工事中・骨組みだけ）。読み物「時間とは：時間の向き - 僕の前に道はない」（no-road-ahead）の親の
        # 概念ページ。部品の見出しだけを置き、子の読み物への案内を置く（2026-12-16）
        ROOT / "knowledge/research/time/READER-time.md",
        ROOT / "scripts/reader-time-template.html",
        ROOT / "reader/time.html",
        "flow",
    ),
    (
        # 時間とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/time/READER-time-en.md",
        ROOT / "scripts/reader-time-en-template.html",
        ROOT / "reader/time-en.html",
        "flow",
    ),
    (
        # 情報処理とは（工事中・骨組みだけ）。感情処理とはと対になる、情報処理を定義する概念ページ（2026-12-10）。
        # 型の解説は情報処理のデザインパターンが受け持つ。HOME は能力とはの棚の思考とはの隣に置く（能力とはの並びにも）
        ROOT / "knowledge/research/information-processing/READER-information-processing.md",
        ROOT / "scripts/reader-information-processing-template.html",
        ROOT / "reader/information-processing.html",
        "flow",
    ),
    (
        # 情報処理とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/information-processing/READER-information-processing-en.md",
        ROOT / "scripts/reader-information-processing-en-template.html",
        ROOT / "reader/information-processing-en.html",
        "flow",
    ),
    (
        # 信号とは（工事中・骨組みだけ）。情報処理とはが受けるもの（身体の中を流れ、信号のように扱えるもの全部）を定義する概念ページ（2026-12-20）
        ROOT / "knowledge/research/signal/READER-signal.md",
        ROOT / "scripts/reader-signal-template.html",
        ROOT / "reader/signal.html",
        "flow",
    ),
    (
        # 信号とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/signal/READER-signal-en.md",
        ROOT / "scripts/reader-signal-en-template.html",
        ROOT / "reader/signal-en.html",
        "flow",
    ),
    (
        # 情動伝染とは（工事中）。感情処理とはの入力の段の語を定義する概念ページ（2026-12-21）
        ROOT / "knowledge/research/emotional-contagion/READER-emotional-contagion.md",
        ROOT / "scripts/reader-emotional-contagion-template.html",
        ROOT / "reader/emotional-contagion.html",
        "flow",
    ),
    (
        # 情動伝染とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/emotional-contagion/READER-emotional-contagion-en.md",
        ROOT / "scripts/reader-emotional-contagion-en-template.html",
        ROOT / "reader/emotional-contagion-en.html",
        "flow",
    ),
    (
        # 受容とは（工事中）。感情処理とはの処理の段の語を定義する概念ページ（2026-12-21）
        ROOT / "knowledge/research/acceptance/READER-acceptance.md",
        ROOT / "scripts/reader-acceptance-template.html",
        ROOT / "reader/acceptance.html",
        "flow",
    ),
    (
        # 受容とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/acceptance/READER-acceptance-en.md",
        ROOT / "scripts/reader-acceptance-en-template.html",
        ROOT / "reader/acceptance-en.html",
        "flow",
    ),
    (
        # プロジェクトデザインのテスト駆動開発の目次（工事中・noindex・2026-12-29）
        ROOT / "knowledge/research/reader-shelves/READER-tdd-guide.md",
        ROOT / "scripts/reader-tdd-guide-template.html",
        ROOT / "reader/tdd-guide.html",
        "flow",
    ),
    (
        # プロジェクトデザインのテスト駆動開発の目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-tdd-guide-en.md",
        ROOT / "scripts/reader-tdd-guide-en-template.html",
        ROOT / "reader/tdd-guide-en.html",
        "flow",
    ),
    (
        # 恐れと囚われの状態遷移モデルの目次（工事中・題は仮）。三枚への入口（2026-12-27）
        ROOT / "knowledge/research/reader-shelves/READER-state-loop-guide.md",
        ROOT / "scripts/reader-state-loop-guide-template.html",
        ROOT / "reader/state-loop-guide.html",
        "flow",
    ),
    (
        # 恐れと囚われの状態遷移モデルの目次の英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/reader-shelves/READER-state-loop-guide-en.md",
        ROOT / "scripts/reader-state-loop-guide-en-template.html",
        ROOT / "reader/state-loop-guide-en.html",
        "flow",
    ),
    (
        # 恐れと囚われの状態遷移モデルとは（自作ライブラリ・下書き）。人やチームの動きを、行き来する五つの状態で見る（2026-12-27）
        ROOT / "knowledge/research/state-loop/READER-state-loop.md",
        ROOT / "scripts/reader-state-loop-template.html",
        ROOT / "reader/state-loop.html",
        "flow",
    ),
    (
        # 恐れと囚われの状態遷移モデルとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/state-loop/READER-state-loop-en.md",
        ROOT / "scripts/reader-state-loop-en-template.html",
        ROOT / "reader/state-loop-en.html",
        "flow",
    ),
    (
        # 心の動きを、状態の移り変わりで見る（私の場合）（やり方・下書き。2026-12-27。2026-12-28 にアダプタから変えた）
        ROOT / "knowledge/research/psyche-asis-loop/READER-psyche-asis-loop.md",
        ROOT / "scripts/reader-psyche-asis-loop-template.html",
        ROOT / "reader/psyche-asis-loop.html",
        "flow",
    ),
    (
        # 心の動きを、状態の移り変わりで見る（私の場合）の英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/psyche-asis-loop/READER-psyche-asis-loop-en.md",
        ROOT / "scripts/reader-psyche-asis-loop-en-template.html",
        ROOT / "reader/psyche-asis-loop-en.html",
        "flow",
    ),
    (
        # 力動とは（標準ライブラリ・工事中）。いくつもの力のせめぎ合いとして心を見る言葉の意味だけを持つ（2026-12-28）
        ROOT / "knowledge/research/psyche-dynamics/READER-psyche-dynamics.md",
        ROOT / "scripts/reader-psyche-dynamics-template.html",
        ROOT / "reader/psyche-dynamics.html",
        "flow",
    ),
    (
        # 力動とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/psyche-dynamics/READER-psyche-dynamics-en.md",
        ROOT / "scripts/reader-psyche-dynamics-en-template.html",
        ROOT / "reader/psyche-dynamics-en.html",
        "flow",
    ),
    (
        # ただ感じるとは（標準ライブラリ・工事中の下書き）。感じることを、指さすことの手前で切り出す（2026-12-26）
        ROOT / "knowledge/research/just-feeling/READER-just-feeling.md",
        ROOT / "scripts/reader-just-feeling-template.html",
        ROOT / "reader/just-feeling.html",
        "flow",
    ),
    (
        # ただ感じるとはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/just-feeling/READER-just-feeling-en.md",
        ROOT / "scripts/reader-just-feeling-en-template.html",
        ROOT / "reader/just-feeling-en.html",
        "flow",
    ),
    (
        # 自己受容とは（標準ライブラリ・工事中）。見かけだけのものと、腹に落ちたものの違いを見る（2026-12-26）
        ROOT / "knowledge/research/self-acceptance/READER-self-acceptance.md",
        ROOT / "scripts/reader-self-acceptance-template.html",
        ROOT / "reader/self-acceptance.html",
        "flow",
    ),
    (
        # 自己受容とはの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/self-acceptance/READER-self-acceptance-en.md",
        ROOT / "scripts/reader-self-acceptance-en-template.html",
        ROOT / "reader/self-acceptance-en.html",
        "flow",
    ),
    (
        # 「個人の能力と思われている周囲の力」とは（自作ライブラリ・工事中）（2026-12-27）
        ROOT / "knowledge/research/surrounding-power/READER-surrounding-power.md",
        ROOT / "scripts/reader-surrounding-power-template.html",
        ROOT / "reader/surrounding-power.html",
        "flow",
    ),
    (
        # 「個人の能力と思われている周囲の力」とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/surrounding-power/READER-surrounding-power-en.md",
        ROOT / "scripts/reader-surrounding-power-en-template.html",
        ROOT / "reader/surrounding-power-en.html",
        "flow",
    ),
    (
        # 受容と呼ばれるものを、深さのグラデーションにつなぐ（アダプタ・工事中）。死の受容・ACT・諦めなどを、現実逃避から腹に落ちるまでのグラデーションに合わせて読む（2026-12-25・12-26 に組み直し）
        ROOT / "knowledge/research/acceptance-names/READER-acceptance-names.md",
        ROOT / "scripts/reader-acceptance-names-template.html",
        ROOT / "reader/acceptance-names.html",
        "flow",
    ),
    (
        # 受容と呼ばれるものを、深さのグラデーションにつなぐの英語版（2027-01-01・Claude の訳・noindex）
        ROOT / "knowledge/research/acceptance-names/READER-acceptance-names-en.md",
        ROOT / "scripts/reader-acceptance-names-en-template.html",
        ROOT / "reader/acceptance-names-en.html",
        "flow",
    ),
    (
        # 解釈とは（工事中）。感情処理とはの出力の段の語を定義する概念ページ（2026-12-21）
        ROOT / "knowledge/research/interpretation/READER-interpretation.md",
        ROOT / "scripts/reader-interpretation-template.html",
        ROOT / "reader/interpretation.html",
        "flow",
    ),
    (
        # 解釈とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/interpretation/READER-interpretation-en.md",
        ROOT / "scripts/reader-interpretation-en-template.html",
        ROOT / "reader/interpretation-en.html",
        "flow",
    ),
    (
        # 慈悲とは（工事中）。感情処理とはの出力の段の語を定義する概念ページ（2026-12-21）
        ROOT / "knowledge/research/compassion/READER-compassion.md",
        ROOT / "scripts/reader-compassion-template.html",
        ROOT / "reader/compassion.html",
        "flow",
    ),
    (
        # 慈悲とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/compassion/READER-compassion-en.md",
        ROOT / "scripts/reader-compassion-en-template.html",
        ROOT / "reader/compassion-en.html",
        "flow",
    ),
    (
        # 人の情報処理の語を、意識とはの地図につなぐ（アダプタ・工事中）。外の語（認知・情動と感情・神経の信号・内受容感覚）を、信号と情報処理の概念に読み替える概念ページ（2026-12-20・#278）。
        # 名と、情報処理とはと別のページに立てることは pjdhiro が決めた（2026-12-21）。HOME の棚は情報処理とはの子
        ROOT / "knowledge/research/human-information-processing/READER-human-information-processing.md",
        ROOT / "scripts/reader-human-information-processing-template.html",
        ROOT / "reader/human-information-processing.html",
        "flow",
    ),
    (
        # 人の情報処理の語を、意識とはの地図につなぐの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/human-information-processing/READER-human-information-processing-en.md",
        ROOT / "scripts/reader-human-information-processing-en-template.html",
        ROOT / "reader/human-information-processing-en.html",
        "flow",
    ),
    (
        # 記号情報処理とは（工事中・骨組みだけ）。広い意味の情報処理のうち、記号の面を主に見た側面を定義する概念ページ。感情処理とはと対（2026-12-20）
        ROOT / "knowledge/research/symbolic-processing/READER-symbolic-processing.md",
        ROOT / "scripts/reader-symbolic-processing-template.html",
        ROOT / "reader/symbolic-processing.html",
        "flow",
    ),
    (
        # 記号情報処理とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/symbolic-processing/READER-symbolic-processing-en.md",
        ROOT / "scripts/reader-symbolic-processing-en-template.html",
        ROOT / "reader/symbolic-processing-en.html",
        "flow",
    ),
    (
        # 情報処理のデザインパターン（工事中・骨組みだけ）。情報処理の型を、記号の面から三つの読み方を同じ重さで並べて解説する読み物（2026-12-10）。
        # 章は型ごと（仮）。HOME は能力とはの棚の思考とはの隣に置く（能力とはの並びにも）
        ROOT / "knowledge/research/information-processing-patterns/READER-information-processing-patterns.md",
        ROOT / "scripts/reader-information-processing-patterns-template.html",
        ROOT / "reader/information-processing-patterns.html",
        "flow",
    ),
    (
        # 情報処理のデザインパターンの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/information-processing-patterns/READER-information-processing-patterns-en.md",
        ROOT / "scripts/reader-information-processing-patterns-en-template.html",
        ROOT / "reader/information-processing-patterns-en.html",
        "flow",
    ),
    (
        # エニアグラムとは（工事中）。九つの型・研究の評価・パーソナリティ障害との似かた・健全さのレベルの概念ページ。
        # 性格とはの第二部・第三部を分けた（2026-12-10）
        ROOT / "knowledge/research/enneagram/READER-enneagram.md",
        ROOT / "scripts/reader-enneagram-template.html",
        ROOT / "reader/enneagram.html",
        "flow",
    ),
    (
        # エニアグラムとはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/enneagram/READER-enneagram-en.md",
        ROOT / "scripts/reader-enneagram-en-template.html",
        ROOT / "reader/enneagram-en.html",
        "flow",
    ),
    (
        # 信頼とは（工事中・骨組みだけ）。信頼が分野ごとにどう定義されてきたかを原典で並べ、輪郭を見る概念ページ（2026-12-11）。
        # 地図と照合の記録は knowledge/research/trust/SURVEY-trust-map-20261211.md。HOME に置くかは決めていない
        ROOT / "knowledge/research/trust/READER-trust.md",
        ROOT / "scripts/reader-trust-template.html",
        ROOT / "reader/trust.html",
        "flow",
    ),
    (
        # 信頼とはの英語版（2026-12-29・Claude の訳・noindex）
        ROOT / "knowledge/research/trust/READER-trust-en.md",
        ROOT / "scripts/reader-trust-en-template.html",
        ROOT / "reader/trust-en.html",
        "flow",
    ),
    # シリーズ「私の常識を疑ってみる」（docs/rules/joushiki.md・2026-12-29）。目次のカードは記事の HTML から組むので、記事を先に作る。
    # 枝は行き先のページ（reader/）の文と照らすので、reader/ のページより後に置く
    (
        ROOT / "knowledge/research/joushiki/READER-think-and-decide.md",
        ROOT / "scripts/reader-think-and-decide-template.html",
        ROOT / "joushiki/think-and-decide.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/joushiki/READER-good-intentions.md",
        ROOT / "scripts/reader-good-intentions-template.html",
        ROOT / "joushiki/good-intentions.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/joushiki/READER-who-moves-first.md",
        ROOT / "scripts/reader-who-moves-first-template.html",
        ROOT / "joushiki/who-moves-first.html",
        "flow",
    ),
    (
        ROOT / "knowledge/research/reader-shelves/READER-shelf-joushiki.md",
        ROOT / "scripts/reader-shelf-joushiki-template.html",
        ROOT / "joushiki/shelf-joushiki.html",
        "flow",
    ),
]

# RELEASE-STAGES の段 1 の地図と表（出力 HTML 名 → 種類と JSON）。正本 MD の <!--N:…--> と <!--RELEASE-MAP…--> を
# scripts/release_map_markup.py が JSON から置き換える（数を手で書かない）
RELEASE_MAPS = {
    "kaken-map.html": ("kaken", ROOT.parent / "docs/release-stages/kaken-map.json"),
    "kaken-map-en.html": ("kaken", ROOT.parent / "docs/release-stages/kaken-map.json", ROOT.parent / "docs/release-stages/kaken-map-en.json"),  # 三つ目は英語の名と題
}

# スクリーナーのデータ（正本 JSON）。出力 HTML 名 → JSON。正本 MD の <!--SCREENER--> に
# no-JS 用の静的リスト＋埋め込み JSON を差し込み、src/reader-screener.js が対話 UI に置き換える
SCREENER_DATA = {
    "stages-screener.html": ROOT / "knowledge/research/stages-screener/screener-data.json",
    "stages-screener-en.html": ROOT / "knowledge/research/stages-screener/screener-data-en.json",   # 日本語の JSON を直したら、ここも直す
}


# 対訳の md（knowledge/translations/*.md）ごとの、章を切る段 → 章の題（訳）
JA_CHAPTERS = {
    "peirce-1893-evolutionary-love.md": {
        "¶1": "題と、最初の節「一見したところ、反対の福音」",
        "¶18": "再考、和解の論",
        "¶28": "第三の側面、見分け方",
        "注61": "パースの脚注",
    },
    "peirce-1892-law-of-mind.md": {
        "¶1": "題と、はじめの二段",
        "¶4": "法則とは何か",
        "¶7": "観念の個別性",
        "¶11": "観念の連続",
        "¶18": "無限と連続の一般論",
        "¶46": "時間の分析",
        "¶53": "感じには強さの連続がある",
        "¶55": "感じには空間の広がりがある",
        "¶58": "観念の働きかけ",
        "¶67": "観念は連続によってしか結びつかない",
        "¶69": "心の法則は論理の形式に従う",
        "¶74": "心の働きの不確かさ",
        "¶78": "法則の言い直し",
        "¶85": "人格",
        "¶89": "伝え合い",
        "¶95": "結び",
        "注98": "パースの脚注",
    },
    "peirce-1892-mans-glassy-essence.md": {
        "¶1": "題と、はじめの二段",
        "¶4": "物質の成り立ち",
        "¶7": "ビリアルの法則と、気体の式",
        "¶18": "アマガの実験と、解離",
        "¶26": "原形質の性質",
        "¶36": "原形質の分子の仮説と、習慣",
        "¶46": "感じと、偶然の自発性",
        "¶50": "一般観念と、人格",
        "注55": "パースの脚注",
    },
    "carus-1892-onslaught-on-necessity.md": {
        "¶1": "題と、はじめの段",
        "¶7": "I　よみがえったヒューム",
        "¶21": "II　因果はただの継起ではない",
        "¶49": "III　パース氏の科学の論理",
        "¶70": "IV　思考の必然は、事実の必然を前提とする",
        "¶73": "V　パース氏の進化論",
        "¶89": "VI　世界の構成",
        "¶99": "VII　事実と法則",
        "¶106": "VIII　法則は説明できないものではない",
        "¶116": "IX　結論",
        "注1": "ケーラスの脚注",
    },
    "james-1863-substance-and-shadow.md": {
        "¶1": "第 24 章の抜き　被造物は、創造者の逆の像でなければならない",
        "注1": "ジェイムズの脚注",
    },
    "newcomb-1886-principles-of-political-economy.md": {
        "¶1": "第 56 節　貯えて投資する人と、慈善",
        "¶2": "第 57 節　結びの考察、人を動かす三つの動機",
        "¶16": "補遺　この本が示した経済学の主な原理の要約",
        "注1": "ニューカムの脚注",
    },
    "darwin-1861-historical-sketch.md": {
        "¶1": "題と、ラマルクからウォレスまで",
        "注1": "ダーウィンの脚注",
    },
    "darwin-1858-tendency-of-species.md": {
        "¶1": "ライエルとフッカーの送り状",
        "¶14": "I　ダーウィンの未刊の原稿からの抜き",
        "¶20": "II　ダーウィンからエイサ・グレイへの手紙の要約",
        "¶29": "III　ウォレス、変種が原型から限りなく離れていく傾向について",
        "注1": "ダーウィンの脚注",
    },
    "herschel-1850-quetelet-on-probabilities.md": {
        "¶1": "書誌と、確率とは何か",
        "¶13": "確率論の歩み、ラプラスまでとそのあと",
        "¶23": "ケトレーの書簡と、賭けと保険の確率",
        "¶31": "誤差の法則を三つの要請から導く",
        "¶38": "兵士の胸囲と身長、誤差の法則との一致",
        "¶53": "平均の理論と、原因の探究",
        "¶66": "天文学と植物の生長、偶然に変わる原因",
        "¶73": "統計は技術か科学か、人口と資料の集め方",
        "¶105": "統計の資料の吟味と、偏った選び方",
        "¶116": "犯罪と裁判の統計",
        "¶120": "医学の統計",
        "¶126": "英訳の誤りと、統計の行政への効用",
        "注1": "ハーシェルの脚注",
    },
    "mandeville-1714-fable-of-the-bees.md": {
        "¶1": "題と、悪徳に満ちて栄える巣",
        "¶17": "ならず者たちの嘆きと、正直になった巣",
        "¶28": "寂れていく巣",
        "¶34": "教訓",
    },
    "kolliker-1864-darwinsche-schopfungstheorie.md": {
        "¶1": "題と、ダーウィンの見方",
        "¶5": "ダーウィンの説への八つの異論",
        "¶26": "ダーウィンの功績と、残る創造の仮説",
        "¶35": "自然発生の理論",
        "¶40": "異種発生の理論",
        "¶53": "ダーウィンの仮説との違い",
        "¶62": "人間の位置",
        "注1": "ケリカーの脚注",
    },
    "helmholtz-1847-erhaltung-der-kraft.md": {
        "¶1": "序",
        "¶10": "I 活力の保存の原理",
        "¶18": "II 力の保存の原理",
        "¶33": "III 力学の定理への適用",
        "¶41": "IV 熱の力の当量",
        "¶55": "V 電気の過程の力の当量",
        "¶67": "V のうち、ガルバーニ電気",
        "¶83": "VI 磁気と電磁気の力の当量",
        "¶105": "正誤",
        "注1": "ヘルムホルツの脚注",
    },
    "clausius-1850-bewegende-kraft-der-warme.md": {
        "¶1": "題と序",
        "¶9": "I 熱と仕事の等価の原則から出てくる帰結",
        "¶20": "I のうち、永久気体",
        "¶35": "I のうち、密度が最大の蒸気",
        "¶47": "I のうち、副次の仮定を置いた気体",
        "¶57": "続きの題（第 4 号）",
        "¶58": "II カルノーの原則から出てくる帰結",
        "¶78": "II のうち、水蒸気の法則からの外れ",
        "¶96": "熱の単位に対する仕事の当量",
        "注1": "クラウジウスの脚注",
    },
    "rankine-1850-mechanical-action-of-heat.md": {
        "¶1": "題と序論",
        "¶4": "分子渦の仮説の原理の要約",
        "¶63": "第 I 節 熱と膨張の仕事との相互の変換",
        "¶108": "第 II 節 真の比熱と見かけの比熱",
        "¶146": "第 III 節 蒸発の潜熱と全熱",
        "¶175": "第 IV 節 水蒸気の力学的作用と蒸気機関の仕事",
        "¶238": "第 IV 節への付録と表",
        "注1": "ランキンの脚注",
    },
    "mansel-1858-limits-of-religious-thought.md": {
        "¶1": "序文　人間の思考の限界と、ハミルトンの無条件者の哲学",
        "注1": "マンセルの脚注",
    },
    "mill-1865-examination-of-hamilton.md": {
        "¶1": "第 VII 章　マンセル氏が宗教的思考の限界に当てはめた、条件づけられたものの哲学",
        "注1": "ミルの脚注",
    },
    "hamilton-1829-philosophy-of-the-unconditioned.md": {
        "¶1": "無条件者の哲学について――クザンの無限・絶対者の説に寄せて",
        "注1": "ハミルトンの脚注",
    },
    "kronig-1856-theorie-der-gase.md": {
        "¶1": "題と、気体の仮説",
        "¶7": "容器の壁にかかる圧力",
        "¶10": "温度と、気体の法則",
        "¶14": "原子の重さと、気体の浮き沈み",
        "¶18": "拡散と、熱量と比熱",
        "¶21": "法則が厳密でないこと",
        "¶22": "膨張と圧縮のときの温度",
    },
    "clausius-1857-art-der-bewegung.md": {
        "¶1": "題と、この論文を出すわけ",
        "¶4": "分子の進む運動と、構成部分の運動",
        "¶15": "気体の法則が近似でしか成り立たないわけ",
        "¶23": "固体・液体・気体の違い",
        "¶28": "蒸発",
        "¶39": "状態が変わるときの熱の発生と消費",
        "¶50": "化合する気体の体積と、分子の中の原子の数",
        "¶64": "数学的な補遺：気体の圧力の式",
        "¶81": "分子の速さ",
        "¶87": "進む運動の活力と、熱の全体",
        "注1": "クラウジウスの脚注",
    },
    "maxwell-1860-dynamical-theory-of-gases.md": {
        "¶1": "題と、気体の粒子の運動を調べるわけ",
        "¶6": "第 I 部　完全に弾性のある球の衝突（命題 I〜III）",
        "¶14": "速度の分布の法則（命題 IV〜VI）",
        "¶34": "衝突の数と、道のりの平均の長さ（命題 VII〜XI）",
        "¶51": "壁にかかる圧力と、内部摩擦（命題 XII・XIII）",
        "¶62": "第 II 部　二種類以上の粒子の拡散（命題 XIV〜XVIII）",
        "¶87": "気体の拡散の法則と、管でつないだ容器の拡散（命題 XIX・XX）",
        "¶105": "熱の伝導（命題 XXI）",
        "¶111": "第 III 部　形を問わない、完全に弾性のある物体の衝突（命題 XXII）",
        "¶128": "並進と回転の活力と、全体のまとめ（命題 XXIII）",
        "注1": "マクスウェルの脚注",
    },
    "buckle-1857-history-of-civilization-in-england.md": {
        "¶1": "自由意志と予定を退け、人の行いの一様性へ",
        "¶9": "殺人と自殺の規則性",
        "¶12": "犯罪の規則性と、法則の摂動",
        "¶14": "結婚の数と、宛名を書き忘れた手紙",
        "¶16": "統計の先へ：心の研究と自然の研究をつなぐ",
        "注19": "バックルの脚注",
    },
    "herapath-1847-mathematical-physics.md": {
        "¶1": "第 I 編 §9・§10：衝撃が圧する力になることと、気体の理論",
        "¶10": "第 II 編 §40〜§46：熱は粒子の内部運動で、温度はその度合い",
        "¶33": "第 II 編 第 II 節：気体の法則（定義と一般の考察）",
        "¶46": "命題 I〜IV：弾性・体積・温度・原子数",
        "¶72": "注解：ボイルの法則・温度の目盛り・絶対的な寒さ",
        "¶83": "命題 V〜VII：二つの気体と、混ぜた気体",
        "¶105": "命題 VIII・IX：粒子の質量・数・速さと、比熱",
    },
    "quetelet-1846-lettres-sur-la-theorie-des-probabilites.md": {
        "¶1": "第 17 書簡：平均の理論（誤差は決まった順序で落ちる）",
        "¶18": "第 18 書簡：本来の意味の平均・精度の目盛り・確率誤差",
        "¶33": "第 19 書簡：天文学から取った例（北極星の赤経の観測）",
        "¶54": "第 20 書簡：算術平均が本当に平均かを見分ける・人の身長の型",
        "¶69": "第 21 書簡：人の人種は、それぞれに固有の型をもつ",
        "¶90": "第 22 書簡：ふつうの出来事、並外れた出来事、奇形",
        "¶110": "第 30 書簡：恒常的とみなしてよい可変的な原因・大数の法則",
        "注1": "ケトレーの脚注",
    },
    "draper-1863-history-of-intellectual-development-of-europe.md": {
        "¶1": "章の題と、目次の要約",
        "¶3": "コンスタンティヌスの政策と、キリスト教の異教化",
        "¶8": "哲学への迫害と、テオドシウスの施策",
        "¶14": "教父主義と、その教え",
        "¶20": "アレクサンドリアの図書館と、セラピオンの破壊",
        "¶24": "キュリロスとヒュパティア",
        "¶27": "アレクサンドリアの学問の抑圧",
    },
    "thomson-1880-heat.md": {
        "¶1": "題と序、熱の感覚と潜熱",
        "¶7": "熱量測定",
        "¶14": "熱の本性と、熱の動力学的当量",
        "¶22": "温度測定の予備と、温度の感覚",
        "¶31": "感温器と、気体と液体の温度計",
        "¶67": "温度の定義と、熱力学的な絶対目盛り",
        "¶85": "流体の熱力学的な性質から目盛りを定める",
        "¶104": "絶対零度の意味と、定圧の気体温度計",
        "¶124": "熱容量と比熱",
        "¶129": "熱の移り、伝導と放射",
        "¶147": "拡散率と、フーリエの拡散",
        "¶156": "熱の性質の表",
        "¶170": "数学の付録、熱の伝わりの方程式",
        "¶182": "点の源と球面の源の解",
        "¶194": "フーリエの線形の熱の運動",
        "¶209": "三次元の周期的な源と、調和の解",
        "注1": "トムソンの脚注",
    },
    "weismann-1886-significance-of-sexual-reproduction.md": {
        "¶1": "論文の題と序文、目次",
        "¶10": "自然選択なしで済ませられるか、ネーゲリの内的な原因による変形",
        "¶28": "適応の重さと、クジラの体のつくり",
        "¶37": "変形は最も小さな段階で、個体の変異性の上に起こる",
        "¶42": "生殖質の連続と、獲得形質は伝わらないこと",
        "¶51": "ネーゲリとジョルダンの実験、生殖質は変わりにくい",
        "¶60": "個体の変異の源は有性生殖にある",
        "¶68": "無性生殖では自然選択がはたらかない",
        "¶78": "単細胞の生物での変異性の起こり",
        "¶83": "有性生殖は組み合わせを生む",
        "¶91": "有性生殖のはじまりと、若返りの説への異論",
        "¶101": "接合のもとの意味と、遺伝による有性生殖の保持",
        "¶109": "単為生殖で有性生殖が失われることと、その帰結",
        "¶114": "使われない器官と、パンミクシア",
        "¶121": "結びの考察",
        "注1": "ヴァイスマンと編者の脚注",
    },
    "naegeli-1884-mechanisch-physiologische-theorie-der-abstammungslehre.md": {
        "¶1": "序論：生物の成り立ちの学説と、生理学の立場",
        "¶17": "この本が調べること、由来論と自然選択",
        "¶26": "個体の変化は、向きを持たないか、定まった向きを持つか",
        "¶30": "完成化の原理と、二つの完全さ",
        "¶38": "完成化は慣性の原理であり、競争が無くても生物は生じた",
        "¶52": "分子生理学の仮説と、論じていく点",
        "¶61": "第 III 章 変化の原因：内的な原因の栄養へのふるまい",
        "¶74": "卵の発生と系統の変化、結晶の成長と比べる",
        "¶88": "内的な原因は分子の力であり、分子の力として働く",
        "注1": "ネーゲリの脚注",
    },
    # ウィリアム・ジェームズの鍵の文（#189）。章の見出しは読む順のリンク集の正本 READER-william-james-self-ja.md に書く
    "william-james-1892-psychology-briefer-course.md": {},
    "william-james-1890-consciousness-of-self.md": {},
    "william-james-1890-stream-of-thought.md": {},
    "william-james-1902-varieties-of-religious-experience.md": {},
    "william-james-1904-does-consciousness-exist.md": {},
}


# 鍵の文だけを抜いた対訳：原文を畳まず、訳の上に出す（#189「鍵の文（原文・頁）と日本語訳を並べる」）。
# 一つのページに対訳を幾つも差し込むので、段のアンカーに接頭辞を付けて重ならないようにする
JA_ORIG_SHOWN = {
    "william-james-1892-psychology-briefer-course.md": "b",
    "william-james-1890-consciousness-of-self.md": "s",
    "william-james-1890-stream-of-thought.md": "t",
    "william-james-1902-varieties-of-religious-experience.md": "v",
    "william-james-1904-does-consciousness-exist.md": "c",
}


# 原文が英語でない対訳の、原文の畳みの lang。無いものは en
JA_LANG = {
    "kolliker-1864-darwinsche-schopfungstheorie.md": "de",
    "helmholtz-1847-erhaltung-der-kraft.md": "de",
    "clausius-1850-bewegende-kraft-der-warme.md": "de",
    "kronig-1856-theorie-der-gase.md": "de",
    "clausius-1857-art-der-bewegung.md": "de",
    "naegeli-1884-mechanisch-physiologische-theorie-der-abstammungslehre.md": "de",
    "quetelet-1846-lettres-sur-la-theorie-des-probabilites.md": "fr",
}


def ja_text_markdown(path: Path) -> str:
    """原典の対訳の md（`knowledge/translations/*.md`）を、訳を主に・原文を段ごとの畳みにした本文の md に組み直す。

    対訳の md の形（`knowledge/translations/README.md`）：`### ¶N　p.X` の段ごとに、`>` の行が原文、
    `訳注：` で始まる行が Claude の注、残りが訳。頭の版の説明（最初の `### ` より前）は使わない
    （公開ページの冒頭に書き直して置く）。原文の節の見出し（全部が大文字の短い段）の前で章（h2）を切る。
    作業の覚え書き（道具で取れず手で足した、の類）は、公開ページに出さない。
    """
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"^### ", text, flags=re.M)[1:]
    # 原文の節の見出しの段 → 章の題（訳）。訳の md の段の番号で指す。ファイルごとに持つ
    chapters = JA_CHAPTERS[path.name]
    out = []
    # 「進化的な愛」の冒頭の一覧「引いている文献の訳」から、訳文の中でその文献を初めて引くリンクへ飛べるよう、
    # そのリンクに id="cite-<ページ名>" を付ける（pjdhiro 2026-11-25「一覧から訳文へ飛べない」。¶20 は一段に 14 本を引くので、段の頭では足りない）
    cite_ids = path.name == "peirce-1893-evolutionary-love.md"
    cited: set[str] = set()

    def cite(s: str) -> str:
        if not cite_ids:
            return s

        def rep(m: re.Match) -> str:
            slug = m.group(2)[: -len("-ja.html")]
            if slug in cited or m.group(2) == "peirce-evolutionary-love-ja.html":
                return m.group(0)
            cited.add(slug)
            return f'<a id="cite-{slug}" href="{m.group(2)}">{m.group(1)}</a>'

        return re.sub(r"\[([^\]]+)\]\(([a-z0-9-]+-ja\.html)\)", rep, s)
    for b in blocks:
        head, _, body = b.partition("\n")
        no, _, page = head.strip().partition("　")
        if no in chapters:
            out.append(f"\n## {chapters[no]}\n")
            if no == "¶1":
                out.append("\n<!--OPEN-->\n")
        orig, trans, notes = [], [], []
        in_quote = False
        for line in body.split("\n"):
            if line.startswith(">"):
                s = line[1:].lstrip(" ") if line.strip() != ">" else ""
                if s.startswith("（誌面の表"):
                    continue
                # 訳をはさんで分かれた原文の段（注の第二の段など）は、空の行で区切って別の段にする
                if not in_quote and orig and orig[-1] != "":
                    orig.append("")
                in_quote = True
                orig.append(s)
                continue
            in_quote = False
            if line.startswith("訳注："):
                if "道具" in line or "Wikisource" in line:
                    continue
                notes.append(line)
            else:
                trans.append(line)
        aid = ("n" + no[1:]) if no.startswith("注") else ("p" + no[1:])
        prefix = JA_ORIG_SHOWN.get(path.name)
        if prefix:
            aid = prefix + aid
        label = no
        link = lambda s: re.sub(r"\[注(\d+)\]", r'<a href="#n\1">[注\1]</a>', s)
        # 表（¶32 の身長の表）は、狭い幅で横に送らないよう .tablefit で囲む（stance 2-7）
        fit = lambda s: re.sub(r"((?:^\|.*\n?)+)", lambda m: '\n<div class="tablefit cols-2">\n\n' + m.group(1).rstrip("\n") + "\n\n</div>\n", s, flags=re.M)
        out.append(f'\n<p id="{aid}"><small>{label}　{page}</small></p>\n')
        if prefix:
            # 原文を先に、畳まずに出す。訳と訳注はその下
            out.append(f'\n<blockquote lang="{JA_LANG.get(path.name, "en")}">\n\n' + link("\n".join(orig).strip()) + "\n\n</blockquote>\n")
        out.append("\n" + fit(link(cite("\n".join(trans).strip()))) + "\n")
        for n in notes:
            # 訳注は HTML の塊で出すので、中の Markdown（リンク・斜体・コード）はここで HTML にする
            n = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', n)
            n = re.sub(r"`([^`]+)`", r"<code>\1</code>", n)
            n = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", n)
            out.append(f"\n<p><small>{n}</small></p>\n")
        if prefix:
            continue
        out.append(f'\n<details><summary>原文（{label}）</summary>\n\n<blockquote lang="{JA_LANG.get(path.name, "en")}">\n\n'
                   + fit(link("\n".join(orig).strip())) + "\n\n</blockquote>\n\n</details>\n")
    return "".join(out)


def expand_ja_text(md: str, src: Path) -> tuple[str, list[Path]]:
    """正本 MD の <!--JA-TEXT:相対パス--> を、対訳の md から組んだ本文に置き換える。"""
    used: list[Path] = []

    def rep(m: re.Match) -> str:
        p = (src.parent / m.group(1).strip()).resolve()
        used.append(p)
        return ja_text_markdown(p)

    return re.sub(r"<!--JA-TEXT:(.*?)-->", rep, md), used


def fold_sections(html: str) -> str:
    """h2 章を garage 型の <details class="sec"> に畳む（flow style 用）。

    summary の中に章題を h2 で残す。見た目は変えず、検索エンジン・LLM・支援技術に章の構造を見せる
    （2026-12-12。#228 の残り。心の現状分析手法で試し、全部の読み物に広げた）。

    h2 の id を details 側へ移す（既存アンカー #2-... は details に着地し、
    reader-flow.js が開いてスクロールする）。h2 より前のリード部はそのまま残す。
    """
    parts = re.split(r'(<h2 id="[^"]+">.*?</h2>)', html, flags=re.S)
    # 正本 MD で章の前に <!--PART:第一部|部の題--> を置くと、章をまとめる部の区切りを
    # 章の外に出す（目次では src/reader-flow.js が部の行にする・#20「章を4つくらいの分類に」）
    part_no = [0]
    lens_no = [0]

    def part_html(mark: str) -> str:
        part_no[0] += 1
        no, _, title = mark.partition("|")
        t = f'<p class="reader-part__title">{title.strip()}</p>' if title.strip() else ""
        return (f'<div class="reader-part" id="part-{part_no[0]}">'
                f'<p class="reader-part__no">{no.strip()}</p>{t}</div>')

    # 部の区切りのあとに <!--PARTLEAD-->…<!--/PARTLEAD--> を置くと、章にせず、部の頭の文として
    # 部の見出しの下に出す（章を閉じていても見える。2026-11-21・付箋 i20261121041141s2r
    # 「…の章は、第三部の冒頭文のような位置付けにして。章ではなく。」）
    def take_part(seg: str) -> tuple[str, str, bool]:
        m = re.search(
            r"(?:<p>)?<!--PART:(.*?)-->(?:</p>)?"
            r"(?:\s*(?:<p>)?<!--PARTFOLD:([^\n]*?)-->(?:</p>)?)?",
            seg, flags=re.S,
        )
        if not m:
            return seg, "", False
        rest = seg[:m.start()] + seg[m.end():]
        ph = part_html(m.group(1))
        # <!--PARTFOLD:工事中--> は、部の導入と全章をまとめて閉じる。
        folded = m.group(2) is not None
        if folded:
            label = htmllib.escape(m.group(2).strip())
            ph += f'<details class="acc reader-part-fold"><summary>{label}</summary>'
        lm = re.search(r"(?:<p>)?<!--PARTLEAD-->(?:</p>)?(.*?)(?:<p>)?<!--/PARTLEAD-->(?:</p>)?", rest, flags=re.S)
        if lm:
            part_lead = f'<div class="reader-part__lead">{lm.group(1).strip()}</div>'
            ph = ph + part_lead if folded else ph[:-len("</div>")] + part_lead + "</div>"
            rest = rest[:lm.start()] + rest[lm.end():]
        return rest, ph, folded

    lead, lead_part, part_folded = take_part(parts[0])
    out = [lead + lead_part]
    for i in range(1, len(parts), 2):
        h2 = parts[i]
        body = parts[i + 1] if i + 1 < len(parts) else ""
        body, next_part, next_folded = take_part(body)
        hid = re.search(r'id="([^"]+)"', h2).group(1)
        label = re.sub(r"<[^>]+>", "", h2).strip()
        # 正本 MD で h2 直後に <!--OPEN--> を置いた章は、最初から開いておく
        opened = body.lstrip().startswith("<!--OPEN-->")
        if opened:
            body = body.replace("<!--OPEN-->", "", 1)
        # 正本 MD で章末に <!--TURN-->…<!--/TURN--> を置くと、章の外（次の章との間）に
        # 転回点として出す。章を閉じていても見える（#20「独立して章を繋ぐ言葉として印象的に」）
        turn = ""
        m = re.search(r"<!--TURN-->(.*?)<!--/TURN-->", body, flags=re.S)
        if m:
            turn = f'<div class="reader-turn">{m.group(1).strip()}</div>'
            body = body[:m.start()] + body[m.end():]
        # 正本 MD で章末に <!--LENS:視点 1|束の題-->案内<!--/LENS--> を置くと、次の章から始まる
        # 章の束（部の中のサブテーマ）の見出しを章の外に出す。目次では src/reader-flow.js が
        # 束の行にする（違和感帳 i20261113230557790「サブテーマに沿って進めたい」）
        lens = ""
        m = re.search(r"(?:<p>)?<!--LENS:(.*?)-->(?:</p>)?(.*?)(?:<p>)?<!--/LENS-->(?:</p>)?", body, flags=re.S)
        if m:
            lens_no[0] += 1
            no, _, title = m.group(1).partition("|")
            t = f'<p class="reader-lens__title">{title.strip()}</p>' if title.strip() else ""
            lens = (f'<div class="reader-lens" id="lens-{lens_no[0]}">'
                    f'<p class="reader-lens__no">{no.strip()}</p>{t}'
                    f'<div class="reader-lens__guide">{m.group(2).strip()}</div></div>')
            body = body[:m.start()] + body[m.end():]
        close_part = "</details>" if part_folded and next_part else ""
        import uml_visible_marks
        sum_label = f'<h2 class="sec-h2">{label}</h2>{uml_visible_marks.heading_mark(body)}'
        out.append(
            f'<details class="sec" id="{hid}"{" open" if opened else ""}><summary>'
            f'{sum_label}</summary>'
            f'<div class="secbody">{body}</div></details>{turn}{close_part}{next_part}{lens}'
        )
        if next_part:
            part_folded = next_folded
    if part_folded:
        out.append("</details>")
    return "".join(out)


REFS_STASH: dict[str, dict[str, list[str]]] = {}  # 元のページの名（love-driven-dev.html）→ 分野ごとの出典の行
CURRENT_OUT: list[str] = [""]     # いま作っているページの名
PAGE_IDS: dict[str, set[str]] = {}  # 作ったページの名 → その中の id（<!--MOVED-ANCHORS:…--> の表に使う）


def collect_refs(html: str) -> str:
    """正本 MD で「出典：」段落の前に <!--REF:分野--> を置くと、巻末の <!--REFS--> に分野ごとに集める。
    「出典」の畳みの中の「ベックの路線図：…」のような、題を付けた段落も、印を置けば集める（2026-12-04）。

    各行には出典が置かれた章（h2）へのリンクを付ける。章の中の出典はそのまま残す
    （#20「論文的な参照を見やすくしたい」）。<!--REFS--> が無いページは何もしない。
    """
    # 一覧を別ページに出すとき（2026-12-13・Love駆動開発が長すぎて読み込めないため）：
    # 元のページの <!--REFS-PAGE:元.html--> は一覧を作って REFS_STASH に預け、本文からは消す。
    # 先のページの <!--REFS-FROM:元.html,元2.html--> に、預けた一覧を分野ごとに合わせて差し込む。章へのリンクは元のページを指す
    # （章を別ページに分けたときは、その別ページの出典も同じ一覧に入れる）
    frm = re.search(r"(?:<p>)?<!--REFS-FROM:([^>]+?)-->(?:</p>)?", html)
    if frm:
        merged: dict[str, list[str]] = {}
        for key in [k.strip() for k in frm.group(1).split(",") if k.strip()]:
            if key not in REFS_STASH:
                sys.exit(f"ERROR: <!--REFS-FROM:{key}--> の一覧が無い（PAGES で元のページを先に作る）")
            for field, items in REFS_STASH[key].items():
                merged.setdefault(field, []).extend(items)
        out = "".join(f'<h4>{field}</h4><ul class="reader-refs">{"".join(items)}</ul>'
                      for field, items in merged.items())
        return html.replace(frm.group(0), out, 1)
    page_m = re.search(r"(?:<p>)?<!--REFS-PAGE:([^>]+?)-->(?:</p>)?", html)
    marker = page_m or re.search(r"(?:<p>)?<!--REFS-->(?:</p>)?", html)
    if not marker:
        return html
    base = ""
    if page_m:
        base = page_m.group(1).strip()
    heads = [(m.start(), m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip())
             for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', html, flags=re.S)]
    groups: dict[str, list[str]] = {}
    # 英語版は「Sources: 」で始まる段落（2026-11-14・Love駆動開発の英語版）
    for m in re.finditer(r"<!--REF:(.*?)-->\s*<p>(?:出典：|Sources: )?(.*?)</p>", html, flags=re.S):
        before = [h for h in heads if h[0] < m.start()]
        where = ""
        if before:
            _, hid, label = before[-1]
            short = re.split(r"\s*[—―]\s*", label)[0]
            where = f'<a class="reader-refs__where" href="{base}#{hid}">{short}</a>'
        groups.setdefault(m.group(1).strip(), []).append(f"<li>{where}{m.group(2).strip()}</li>")
    out = "".join(f'<h4>{field}</h4><ul class="reader-refs">{"".join(items)}</ul>'
                  for field, items in groups.items())
    html = re.sub(r"<!--REF:.*?-->", "", html)
    if page_m:
        # 出典の段落の中のページ内リンク（#ldd-emotion など）も、元のページを指すようにする
        REFS_STASH[CURRENT_OUT[0]] = {
            field: [i.replace('href="#', f'href="{base}#') for i in items] for field, items in groups.items()}
        return html.replace(page_m.group(0), "", 1)
    return re.sub(r"(?:<p>)?<!--REFS-->(?:</p>)?", lambda _: out, html, count=1)


def screener_markup(data_path: Path) -> str:
    """スクリーナーの静的マークアップ（no-JS・SEO/LLM 用）と埋め込み JSON を作る。"""
    data = json.loads(data_path.read_text(encoding="utf-8"))
    bands = {b["id"]: b for b in data["bands"]}
    esc = htmllib.escape
    en = data_path.stem.endswith("-en")
    colon, bands_of, name, nojs = ((": ", "The band of each option", "Screener", "Where JavaScript does not run, only the list of questions and options is shown.") if en else
                                   ("：", "各選択肢の帯", "スクリーナー", "JavaScript が動かない環境では、問いと選択肢の一覧だけを表示しています。"))
    items = []
    for i, q in enumerate(data["questions"], 1):
        opts = "".join(f"<li>{esc(o['text'])}</li>" for o in q["options"])
        key = "".join(f"<li>{esc(bands[o['band']]['label'])}{colon}{esc(o['text'])}</li>" for o in q["options"])
        items.append(
            f'<li><p class="screener-question">Q{i}. {esc(q["text"])}</p><ul>{opts}</ul>'
            f'<details><summary>{bands_of}</summary><ul>{key}</ul></details></li>'
        )
    # JSON は </script> を閉じさせないよう < をエスケープする
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return (
        f'<section class="screener glow-card" data-screener="screener-data" aria-label="{name}">'
        f'<p class="screener-small">{nojs}</p>'
        f'<ol class="screener-static">{"".join(items)}</ol></section>'
        f'<script type="application/json" id="screener-data">{payload}</script>'
    )


def claude_prompt(data_path: Path) -> str:
    """Claude（チャット）に貼るとスクリーナーを再現できるプロンプトを、正本 JSON から組み立てる。

    問い・選択肢・帯・バージョンは毎回 JSON から取る（選択肢を直したときにずれないように）。
    採点の決まりは src/reader-screener.js の score() と同じ。
    """
    if data_path.stem.endswith("-en"):
        return claude_prompt_en(data_path)
    data = json.loads(data_path.read_text(encoding="utf-8"))
    bands = data["bands"]
    by_id = {b["id"]: b for b in bands}
    points = "、".join(f'{b["label"]}={b["points"]}' for b in bands)
    lines = [
        f'あなたは「ものの見方の広さスクリーナー」（バージョン {data["version"]}）の進行役です。'
        "視座・メタ認知・インクルーシブ（包摂）——どの視点から観ているか、何が観えているか、"
        "どこまでを含めて観ているか——を、16問×5択で確かめます。"
        "いちばん奥の帯（6.0・6.5）では、時間や境界に限られないものと日常とが二つに分かれていない見方があるかも見ます。",
        "",
        "## 進め方",
        "- まず「診断ではなく、ふだんの見方に気づくための目安です。進行役は、回答をこの会話のほかに書き残しません（会話そのものの保存は、お使いの Claude の設定に従います）」と一言伝えてから始める。",
        "- 1問ずつ出す。各問の5つの選択肢は、問ごとに並びを入れ替えて A〜E で示す。どの選択肢がどの帯かは、全問に答え終えるまで言わない。",
        "- 回答者は A〜E のどれか、または「飛ばす」で答える。迷っていたら「一時的な体験ではなく、ふだんの自分にいちばん近いもの」を選ぶよう促すだけにし、特定の選択肢へ誘導しない。",
        "- 言葉の意味を聞かれたら、どの選択肢がどの帯か分からない範囲で答える。",
        "- 「前の問に戻りたい」と言われたら戻って答え直してもらう。",
        "",
        "## 採点（全問のあとで）",
        f"- 選んだ選択肢の帯を {points} として平均し、平均 ÷ 4 × 100 を四捨五入した値を「選んだ帯の平均点」（0〜100）とする。飛ばした問は数えない。",
        "- 帯ごとに選ばれた数を数える。",
        "- 回答が 8 問以上のとき、いちばん多い帯を「いまの位置（参考）」とする（同数なら並べて示す）。8 問未満なら位置は出さず、平均点と分布を示す。0 問なら結果は出さない。",
        "- 「移行期」などの判定はしない。帯の境目ははっきり分かれるものではないので、分布はグラデーションとして示し、どう読むかは回答者に委ねる。",
        "",
        "## 結果の伝え方",
        "- 選んだ帯の平均点、帯ごとの回答数（グラデーションが見えるよう、多い帯から少ない帯まですべて）、いまの位置（参考）を示す。",
        "- 各問で選んだ選択肢と、その帯を一覧で示す。求められたら、ほかの選択肢の帯も示す。",
        "- 必ず添える:「数字は優劣ではありません。どの帯も、次の見方へ移る途中の一つの場所です。」",
        "- 診断や正式な測定ではない（何度答えても同じ結果になることや、STAGES の正式な測定との一致は求めていない）。結果を断定したり、病気や能力の判定に使ったりしない。",
        "- そのあと回答者が望めば、結果について一緒に考える。",
        "",
        "## 帯（定義の要約。回答中は回答者に見せない）",
        "帯の名前と定義は Terri O'Fallon の STAGES モデルの公開論文（Integral Review 16(1), 2020）、段階ごとの典型的な取り違えは同じ論文の表、段階の記述の補いは Cook-Greuter の自我発達理論（2013）を要約して借りている。",
    ]
    for b in bands:
        lines.append(
            f'- {b["label"]} {b["name"]}（{b["phrase"]}）：視座＝{b["perspective"]}。'
            f'見えているもの＝{b["metacognition"]}。取り込むもの＝{b["inclusion"]}。'
        )
    lines += [
        "- 二つに分かれていない見方: 6.0 は、時間や境界に限られないものと日常の行為が別々になっていない（二つを並べるのではない）。"
        "6.5 は、体・感情・考えの層と、それに気づいている意識そのものが互いに入り込み合う。どちらも「区別が消えて一つになる」ことではない。",
        "",
        "## 問いと選択肢（[ ] 内は帯。回答者には見せない）",
    ]
    for i, q in enumerate(data["questions"], 1):
        lines.append(f'Q{i}. {q["text"]}')
        for o in q["options"]:
            lines.append(f'- [{by_id[o["band"]]["label"]}] {o["text"]}')
    lines += ["", "準備ができたら、最初の一言と Q1 から始めてください。"]
    return "\n".join(lines)


def claude_prompt_en(data_path: Path) -> str:
    """claude_prompt の英語。日本語の決まりを直したら、ここも直す（訳は Claude・2026-12-29）。"""
    data = json.loads(data_path.read_text(encoding="utf-8"))
    bands = data["bands"]
    by_id = {b["id"]: b for b in bands}
    points = ", ".join(f'{b["label"]}={b["points"]}' for b in bands)
    lines = [
        f'''You are the facilitator of the “Breadth-of-View Screener” (version {data["version"]}). With 16 questions of five options each, it checks standpoint, metacognition and inclusion: from which viewpoint one is looking, what one can see, and how much one includes in what one looks at. In the innermost bands (6.0 and 6.5), it also looks at whether there is a view in which everyday life is not divided from what is limited neither by time nor by boundaries.''',
        "",
        '''## How to proceed''',
        '''- Begin with this brief statement: “This is not a diagnosis but a rough guide for noticing your usual way of seeing. The facilitator does not record your answers anywhere outside this conversation (whether the conversation itself is saved follows the settings of the Claude you use).”''',
        '''- Give one question at a time. For each question, shuffle the order of the five options and show them as A to E. Do not say which option belongs to which band until all the questions have been answered.''',
        '''- The respondent answers with one of A to E, or with “skip”. If they are unsure, only encourage them to choose “what is closest to your usual self, not a temporary experience”, and do not lead them to a particular option.''',
        '''- If asked about the meaning of words, answer within a range that does not reveal which option belongs to which band.''',
        '''- If told “I want to go back to the previous question”, go back and have them answer it again.''',
        "",
        '''## Scoring (after all the questions)''',
        f'''- Average the bands of the options chosen as {points}, and take the average ÷ 4 × 100, rounded to the nearest whole number, as the “average score of the bands chosen” (0–100). Do not count skipped questions.''',
        '''- Count how many times each band was chosen.''',
        '''- When there are 8 or more answers, take the band with the most as the “current position (for reference)” (if there is a tie, show them side by side). When there are fewer than 8, do not give a position; show the average score and the distribution. When there are 0, give no result.''',
        '''- Do not make judgments such as “in transition”. There are no clear borders between the bands, so show the distribution as a gradation and leave how to read it to the respondent.''',
        "",
        '''## How to convey the result''',
        '''- Show the average score of the bands chosen, the number of answers per band (all of them, from the band with the most to the band with the fewest, so that the gradation can be seen), and the current position (for reference).''',
        '''- List the option chosen for each question and its band. If asked, show the bands of the other options too.''',
        '''- Always add: “The numbers do not mean better or worse. Every band is one place on the way to the next way of seeing.”''',
        '''- This is not a diagnosis or a formal measurement (it does not aim for the same result however many times one answers, or for agreement with the formal measurement of STAGES). Do not state the result as a certainty, and do not use it to judge illness or ability.''',
        '''- After that, if the respondent wishes, think about the result together.''',
        "",
        '''## Bands (summaries of the definitions; do not show them to the respondent while they are answering)''',
        '''The names and definitions of the bands are borrowed, in summary, from published papers on Terri O'Fallon's STAGES model (Integral Review 16(1), 2020); the typical confusions at each stage, from a table in the same paper; and the supplements to the descriptions of the stages, from Cook-Greuter's theory of ego development (2013).''',
    ]
    for b in bands:
        lines.append(
            f'''- {b["label"]} {b["name"]} ({b["phrase"]}): Standpoint = {b["perspective"]}. What is seen = {b["metacognition"]}. What is taken in = {b["inclusion"]}.'''
        )
    lines += [
        '''- The view not divided into two: at 6.0, what is limited neither by time nor by boundaries and everyday acts have not become separate (it is not that the two are placed side by side). At 6.5, the layers of body, feelings and thoughts, and the very consciousness that is aware of them, interpenetrate. Neither means that “distinctions vanish and all becomes one”.''',
        "",
        '''## Questions and options (the band is in [ ]; do not show it to the respondent)''',
    ]
    for i, q in enumerate(data["questions"], 1):
        lines.append(f'Q{i}. {q["text"]}')
        for o in q["options"]:
            lines.append(f'- [{by_id[o["band"]]["label"]}] {o["text"]}')
    lines += ["", '''When you are ready, begin with the opening word and Q1.''']
    return "\n".join(lines)


# 仮定・仮説の番号（A1・H1 ほか）を、人の読む本文で呼ばないページ（writing.md §6-5・pjdhiro 2026-12-13）。
# 番号と名前の対応は、雛形の LLM 向けの案内と機械可読要約にだけ置く。見出しと要点の表にも出さない（2026-12-13）
NO_SYMBOL_PAGES = {"fear-stages-personality.html", "fear-stages-personality-en.html"}


def check_no_symbols(html: str, src_name: str) -> None:
    text = htmllib.unescape(re.sub(r"<[^>]+>", "", html))
    hits = [text[max(0, m.start() - 15): m.end() + 15].replace("\n", " ")
            for m in re.finditer(r"(?<![A-Za-z0-9])[AH]\d(?![0-9A-Za-z])", text)]
    if hits:
        sys.exit(f"ERROR: 本文で仮定・仮説を番号で呼んでいる（{src_name}・用語で書く）：\n  " + "\n  ".join(hits))


# 本文の中で、仮定・仮説に立つ言い方を、その定義の小窓へのリンクにする（pjdhiro 2026-12-13）。
# 正本 MD に {A1:言い方} と書く。番号は正本の中の目印だけで、ページには出さない（リンクの字は言い方のまま）。
# 番号は、h2「…（仮定）」の下の h4 を順に A1〜、h2「…（仮説）」の下の h4 を順に H1〜 と数える。
# 見出しに data-peek を付け、reader-peek.js が跳ばずに小窓で定義を開く（雛形で読み込む）
def link_assumption_phrases(html: str, src_name: str) -> str:
    heads, kind, n = {}, None, 0
    for m in re.finditer(r'<h([24]) id="([^"]+)"[^>]*>(.*?)</h\1>', html, flags=re.S):
        if m.group(1) == "2":
            t = re.sub(r"<[^>]+>", "", m.group(3))
            kind = "A" if t.endswith(("（仮定）", "(assumptions)")) else "H" if t.endswith(("（仮説）", "(hypotheses)")) else None
            n = 0
        elif kind:
            n += 1
            heads[f"{kind}{n}"] = m.group(2)
    if len(heads) != 13:
        sys.exit(f"ERROR: 仮定・仮説の見出しが 13 でない（{src_name}・{len(heads)}）")
    # 読んですぐ、このページが置いている仮定・仮説と分かるように、リンクに小さな札を添え、小窓の題にも同じ語を付ける（pjdhiro 2026-12-13）
    kind_of = {"A": "このページの仮定", "H": "このページの仮説"}
    en = src_name.endswith("-en.md")
    if en:
        kind_of = {"A": "assumption of this page", "H": "hypothesis of this page"}
    for key, hid in heads.items():
        m = re.search(f'<h4 id="{re.escape(hid)}">(.*?)</h4>', html, flags=re.S)
        name = htmllib.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        t = htmllib.escape(f"{kind_of[key[0]].capitalize()}: {name}" if en else f"{kind_of[key[0]]}：{name}", quote=True)
        html = html.replace(f'<h4 id="{hid}">', f'<h4 id="{hid}" data-peek data-peek-title="{t}">', 1)

    def link(m: re.Match) -> str:
        if m.group(1) not in heads:
            sys.exit(f"ERROR: {{{m.group(1)}:…}} の見出しが無い（{src_name}）")
        kind = kind_of[m.group(1)[0]]
        return (f'<a class="ah-ref" href="#{heads[m.group(1)]}">{m.group(2)}'
                f'<span class="ah-ref__kind">{kind}</span></a>')

    html = re.sub(r"\{([AH]\d+):([^{}<]+)\}", link, html)
    if re.search(r"\{[AH]\d+[:}]", html):
        sys.exit(f"ERROR: {{A1:言い方}} の形が、リンクにならずに残った（{src_name}）")
    return html


# 雛形の LLM 向けの案内と機械可読要約は「これは「題」のページです。」に説明文を続ける。説明文がもう「（工事中）」を持つのに、
# 頭にも「のページです（工事中）。」と書くと、同じ行に工事中が二度出る（2026-12-22・読み物のレビュー）。状態は説明文の側の一度にする
DOUBLE_DRAFT = re.compile(r"のページです（工事中[^）]*）。[^\n]*?（工事中(?:・[^）]*)?）")


def check_double_draft(page: str, tpl_name: str) -> None:
    hits = [m.group(0)[:40] + "…" for m in DOUBLE_DRAFT.finditer(page)]
    if hits:
        sys.exit(f"ERROR: 案内か要約に「（工事中）」が二度ある（{tpl_name}）。説明文が工事中を言うなら、頭の「のページです」の後の（工事中）を外す：\n  "
                 + "\n  ".join(hits))


def build(SRC: Path, TPL: Path, OUT: Path, STYLE: str) -> None:
    md = SRC.read_text(encoding="utf-8")

    # front matter を剥がす
    m = re.match(r"^---\n.*?\n---\n", md, re.S)
    body_md = md[m.end():] if m else md
    # 公開の HTML のソースに出すコメントは、ひな形に書いたもの（生成物の案内・LLM READER ORIENTATION・メニューの注など）だけ（2026-12-23）。
    # 正本 md の題のすぐ下のコメント（工事中・組み立てる先・種類・移した経緯など）は作業の記録なので、出さない。
    # ページ全体の状態を読者に伝えるのは、ひな形の帯の「注記：」（芯 6 の置き場の表）で、このコメントではない。
    body_md = re.sub(r"\A(# [^\n]*\n\s*)<!--.*?-->[ \t]*\n", r"\1", body_md, count=1, flags=re.S)
    body_md, ja_paths = expand_ja_text(body_md, SRC)
    date_paths = [str(SRC)] + [str(p) for p in ja_paths]
    CURRENT_OUT[0] = OUT.name
    # 出典の一覧を別ページに出したとき（collect_refs）、先のページの日付は元のページの正本からも取る
    for names in re.findall(r"<!--REFS-FROM:([^>]+?)-->", body_md):
        for name in names.split(","):
            date_paths += [str(src) for src, _, out, _ in PAGES if out.name == name.strip()]
    # 段階の表は、一つの JSON（#236）から <!--STAGE-TABLE:名前--> に差し込む
    import stage_table_markup
    # 日付は、そのページの表を組んだ写し（rendered/<名前>.md）から取る。JSON 全体の履歴は使わない
    body_md, stage_files = stage_table_markup.expand(body_md)
    date_paths += [str(p) for p in stage_files]
    # プロジェクト手法の適用条件（#245）は、一つの JSON から <!--METHOD-CONDITIONS--> に差し込む
    import method_conditions_markup
    body_md, mc_files = method_conditions_markup.expand(body_md)
    date_paths += [str(p) for p in mc_files]
    # デザインの似た言葉の表と、小窓のリンク <!--DW:id--> は、一つの JSON から差し込む（2026-12-25）
    import design_words_markup
    body_md, dw_files = design_words_markup.expand(body_md)
    date_paths += [str(p) for p in dw_files]
    # サービス設計12箇条の小さなやり方（<!--S12:id-->）は、一つの JSON から差し込む（2026-12-28）
    import service12_lib_markup
    body_md, s12_files = service12_lib_markup.expand(body_md)
    date_paths += [str(p) for p in s12_files]
    # 概念ページのやり方（<!--HOWTO:id-->）は、一つの JSON から差し込む（2026-12-28）
    import howto_lib_markup
    body_md, ht_files = howto_lib_markup.expand(body_md)
    date_paths += [str(p) for p in ht_files]
    # まとめ（2026-12-12）：<!--SUMMARY:page:page|embed--> を、正本の <page>-summary.json から組む。図の印を出すので、概念ページの前に呼ぶ
    import summary_markup
    body_md, sm_files = summary_markup.expand(body_md)
    date_paths += [str(p) for p in sm_files]
    # 性質の印を、段落の下と章題の隣に見せる（試し・2026-12-28。印は消さないので、図を描く前に呼ぶ）
    import uml_visible_marks
    body_md = uml_visible_marks.expand(body_md, OUT.stem)
    # 頼む文の入った claude.ai を開くボタン <!--ASK-CLAUDE:ファイル | 字--> は、同じフォルダーの .txt から組む（2026-12-28）
    import ask_claude_markup
    body_md, ak_files = ask_claude_markup.expand(body_md, SRC)
    date_paths += [str(p) for p in ak_files]
    # 道具「心の状態遷移を描く」の印 <!--STATE-FIGURE-->。渡す文と見本の値は日付の材料に入れ、差し込みは畳みのあとにする（2026-12-31）
    import state_figure_markup
    date_paths += [str(p) for p in state_figure_markup.expand(body_md, SRC)[1]]
    # 創造の現状分析で Claude に渡す文は、prompt.json の一か所から、LLM 向けの章の畳みとアプリの窓に入れる（2027-01-01）
    import creation_prompt
    body_md, cp_prompt = creation_prompt.expand_fold(body_md)
    date_paths += [str(p) for p in cp_prompt + creation_prompt.expand_tool(body_md)[1]]
    # アプリの出力の例のカード（雛形の印 <!--STATE-GALLERY-->・2027-01-02）
    import state_gallery_markup
    if OUT.name == "state-figure-gallery.html":
        date_paths += [str(p) for p in state_gallery_markup.paths()]
    import creation_gallery_markup
    if OUT.name == "creation-figure-gallery.html":
        date_paths += [str(p) for p in creation_gallery_markup.paths()]
    # 概念ページ（#248）：部品の印 <!--CP:…--> は消し、図の印 <!--FIGURE:id--> は concept-figures.json の live の図だけを差し込む
    import concept_pages_markup
    # 図のプロパティのページの種類の欄は、雛形の head のナレッジタイプの印から出す（2026-12-18）
    # 図の箱のリンクは、このページのサイトの根からのパスを起点にする（2026-12-19）
    body_md, cp_files = concept_pages_markup.expand(body_md, page_marks().meta(TPL.read_text(encoding="utf-8"), "pd-knowledge-type"),
                                                    OUT.relative_to(ROOT).as_posix())
    date_paths += [str(p) for p in cp_files]
    # DITA の型の表（site-dita）は、各ページの head の印 pd-dita-type・pd-dita-note から組む（2026-12-18）
    import dita_table_markup
    body_md, _ = dita_table_markup.expand(body_md)
    # ナレッジタイプの数・図・表（site-knowledge-type）は、各ページの head の印から組む（2026-12-23）
    import kind_count_markup
    body_md = kind_count_markup.expand(body_md)
    # C4 と UML の数・図・一覧（site-c4・site-uml）は、公開の HTML から組む（2026-12-23）
    import site_shape_markup
    body_md = site_shape_markup.expand(body_md)
    # UML全体図の一覧と読み方は、手で直す並べ方の JSON から入れる（2026-12-27）
    import uml_overview
    body_md, uo_files = uml_overview.expand(body_md)
    date_paths += [str(p) for p in uo_files]
    # 魔導書・ゲームワールドモデルの名前に読み替えた図は、元の図と原稿の辞書から組む（2026-12-23）
    if "<!-- grimoire-figure" in body_md:
        import importlib
        body_md = importlib.import_module("build-grimoire-figure").expand(body_md, OUT.stem.endswith("-en"))
    # pjdhiro の言葉の出どころの印 <!--出どころ:…--> は、公開の HTML に出さない（scripts/check-voice-source.py・2026-12-10）
    body_md = re.sub(r"<!--出どころ:.*?-->", "", body_md)
    # 入れ物ごとの文章の決まり（writing-rules.json）を指す印 <!--文章の決まり：…--> も、公開の HTML に出さない（2026-12-10）
    body_md = re.sub(r"<!--文章の決まり：.*?-->\n?", "", body_md)
    # 帯の「正本」が原稿でなくデータのファイルのとき、原稿に置く印 <!--正本:…-->（DESIGN-page-kinds.md §10.2・scripts/check-page-kinds.py）も出さない
    body_md = re.sub(r"<!--正本:.*?-->\n?", "", body_md)
    rmap = RELEASE_MAPS.get(OUT.name)
    if rmap:
        date_paths += [str(p) for p in rmap[1:]]
    # 記事を束ねるガイドページ（2026-12-13）：カードの正本（JSON と並べた記事の HTML）の日付も見る
    import article_cards_markup
    if OUT.name in article_cards_markup.SHELVES:
        date_paths += [str(p) for p in article_cards_markup.sources(OUT.name)]

    # 最終更新日は正本の git 履歴から取る。ただし未コミットの編集があるときは今日の日付
    # （MD 編集と再ビルドを同一コミットに入れる通常運用では、コミット前のビルド時点で
    #  git log が 1 コミット前の日付を返し、表示が古いまま公開される）
    dirty = subprocess.run(
        ["git", "status", "--porcelain", "--", *date_paths],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout.strip()
    if dirty:
        updated = date.today().isoformat()
    else:
        updated = subprocess.run(
            ["git", "log", "-1", "--format=%ad", "--date=format:%Y-%m-%d", "--", *date_paths],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip() or "unknown"

    # 「私の常識を疑ってみる」の枝と図（scripts/joushiki_markup.py・2026-12-29）
    import joushiki_markup
    if OUT.parent.name == "joushiki":
        body_md = joushiki_markup.expand(body_md)

    # GFM → HTML（インライン SVG は raw HTML としてそのまま通る）
    html = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html", "--wrap=none"],
        input=body_md, capture_output=True, text=True, check=True,
    ).stdout

    # 先頭 H1 はテンプレートの hero と重複するため除去
    html = re.sub(r"<h1[^>]*>.*?</h1>\s*", "", html, count=1)
    # 概念ページの創造の5段階の章は、題を変えても id を前のまま保つ（2026-12-09）
    html = concept_pages_markup.keep_ids(html)
    if OUT.name in NO_SYMBOL_PAGES:
        html = link_assumption_phrases(html, SRC.name)
        check_no_symbols(html, SRC.name)

    if rmap:
        import release_map_markup
        rmap_data = json.loads(rmap[1].read_text(encoding="utf-8"))
        html = release_map_markup.fill_counts(html, rmap_data["counts"], OUT.name)

    if OUT.name in SCREENER_DATA:
        if "<!--SCREENER-->" not in html:
            sys.exit(f"ERROR: <!--SCREENER--> marker not found in generated body ({SRC.name})")
        # glow 後処理（表の glow-card 化など）が静的リストに及ばないよう、最後に差し込む
        screener_html = screener_markup(SCREENER_DATA[OUT.name])
    else:
        screener_html = None

    if STYLE == "glow":
        # DESIGN-RULES §0a: グロークラス体系を生成 HTML に適用する
        # 見出しは .glow-heading（本文の glow は article 側の .glow-text が担う）
        html = re.sub(r"<h([23])( |>)", lambda m: f'<h{m.group(1)} class="glow-heading"' + (" " if m.group(2) == " " else ">"), html)
        # 図版（インライン SVG）と表は .glow-card の白ガラスパネルに載せる
        # SVG 直後の <figcaption> は同じ figure に含める（正本 MD 側で </svg> の次行に置く）
        html = re.sub(
            r"(<svg\b.*?</svg>)(\s*<figcaption>.*?</figcaption>)?",
            lambda m: '<figure class="glow-card reader-figure">' + m.group(1) + (m.group(2) or "") + "</figure>",
            html, flags=re.S,
        )
        html = re.sub(r"(<table\b.*?</table>)", r'<div class="glow-card reader-table">\1</div>', html, flags=re.S)
        # 引用・コールアウト（lede/📖/仮説ボックス）はガラスパネルに載せる（シェーダー上の可読性）
        html = html.replace("<blockquote>", '<blockquote class="glow-card reader-callout">')

        # 目次: 本文の h1（部）/ h2（章）から生成し、正本 MD の <!--TOC--> 位置に挿す
        # 一番上は冒頭の概要へのリンク（mark_overview・違和感帳 i20261115225936k9l）
        toc_items = ['<li class="reader-toc-part"><a href="#overview">概要</a></li>']
        for level, hid, text in re.findall(r'<h([12])[^>]*\bid="([^"]+)"[^>]*>(.*?)</h\1>', html, flags=re.S):
            label = re.sub(r"<[^>]+>", "", text).strip()
            cls = ' class="reader-toc-part"' if level == "1" else ""
            toc_items.append(f'<li{cls}><a href="#{hid}">{label}</a></li>')
        toc_html = (
            '<nav class="reader-toc glow-card" aria-label="目次">'
            '<p class="reader-toc-title">目次</p>'
            "<ol>" + "".join(toc_items) + "</ol></nav>"
        )
        if "<!--TOC-->" not in html:
            sys.exit(f"ERROR: <!--TOC--> marker not found in generated body ({SRC.name})")
        html = html.replace("<!--TOC-->", toc_html, 1)
    elif STYLE == "flow":
        # flow 型（DESIGN-RULES §13）: 一枚ガラスカラム上なので glow クラスは付けない。
        # 表は garage 型の横スクロール枠、引用はコールアウト、MD の畳みは .acc カードに
        html = re.sub(r"(<table\b.*?</table>)", r'<div class="tablewrap">\1</div>', html, flags=re.S)
        # 狭い幅で行を積む表（.ks-stack など）が列の名を出せるよう、各セルに見出しの文字を data-label で持たせる。
        # CSS に列の名を書き込むと、ほかのページの表に別の表の列の名が出る（2026-11-29・理解負債のページで構想とはの列の名が出た）
        def _label_cells(m):
            table = m.group(0)
            heads = [
                htmllib.escape(htmllib.unescape(re.sub(r"<[^>]+>", "", h)).strip(), quote=True)
                for h in re.findall(r"<th\b[^>]*>(.*?)</th>", table, flags=re.S)
            ]
            if not heads:
                return table
            def _row(rm):
                cells = iter(heads)
                def _td(cm):
                    label = next(cells, None)
                    if label is None or "data-label" in cm.group(1):
                        return cm.group(0)
                    return f'<td{cm.group(1)} data-label="{label}">'
                return re.sub(r"<td(\b[^>]*)>", _td, rm.group(0))
            return re.sub(r"<tr\b.*?</tr>", _row, table, flags=re.S)
        html = re.sub(r"<table\b.*?</table>", _label_cells, html, flags=re.S)
        html = html.replace("<blockquote>", '<blockquote class="reader-callout">')
        # 英語版のカードの札（pjdhiro's view (translated by Claude):）のあとに空きを入れる。
        # 日本語の「：」に合わせて空き無しで書くと、札と本文がくっついて見える（2026-12-14）
        html = re.sub(r"(<strong>pjdhiro's [^<:]{1,40}:</strong>)(?=[^\s<])", r"\1 ", html)
        # pjdhiro 本人の言葉（「pjdhiro の問い：」等で始まる段落）は gravity-love と同じ引用カードに載せる（#20）
        html = re.sub(
            # 段落の頭にページ内リンクの印（<a id="…"></a>）があっても、引用カードに載せる（#96・2026-11-10）
            # 英語版は「pjdhiro's view (translated by Claude):」の形（2026-11-14）
            r"(?<!<blockquote class=\"reader-callout\">\n)<p>((?:<a id=\"[^\"]*\"></a>)?<strong>(?:pjdhiro の[^<：]{1,8}：|pjdhiro's [^<:]{1,40}:)</strong>.*?)</p>",
            r'<blockquote class="reader-callout reader-request">\n<p>\1</p>\n</blockquote>',
            html, flags=re.S,
        )
        html = html.replace("<details>", '<details class="acc">')
        # 章の出典を巻末の参照の一覧に集めてから、h2 章を garage 型の details.sec に畳む（目次は src/reader-flow.js が生成）
        html = collect_refs(html)
        html = joushiki_markup.roles(fold_sections(html))
        if "<!--TOC-->" in html:
            sys.exit(f"ERROR: flow style page must not contain <!--TOC--> marker ({SRC.name})")
    else:
        sys.exit(f"ERROR: unknown style {STYLE!r} for {SRC.name}")

    if screener_html is not None:
        html = html.replace("<!--SCREENER-->", screener_html, 1)
    # 記事のカードの一覧とカテゴリの一覧（scripts/article_cards_markup.py）。畳みのあとに差し込み、後処理に通さない
    html = article_cards_markup.expand(html, OUT.name)
    html = state_figure_markup.expand(html, SRC)[0]
    html = creation_prompt.expand_tool(html)[0]
    if rmap:
        # 章の畳み（fold_sections）のあとに差し込む。升目の button・details は後処理に通さない
        html = release_map_markup.fill_maps(html, rmap[0], rmap_data, OUT.name,
                                            json.loads(rmap[2].read_text(encoding="utf-8")) if len(rmap) > 2 else None)
    if "<!--CLAUDE-PROMPT-->" in html:
        if OUT.name not in SCREENER_DATA:
            sys.exit(f"ERROR: <!--CLAUDE-PROMPT--> needs a data source ({OUT.name})")
        prompt = htmllib.escape(claude_prompt(SCREENER_DATA[OUT.name]))
        html = html.replace(
            "<!--CLAUDE-PROMPT-->",
            '<div class="prompt-box"><button type="button" class="screener-btn" data-copy="claude-prompt">' + ("Copy the prompt" if OUT.name.endswith("-en.html") else "プロンプトをコピー") + '</button>'
            f'<pre id="claude-prompt" class="prompt-text">{prompt}</pre></div>',
            1,
        )

    page = TPL.read_text(encoding="utf-8")
    page = state_gallery_markup.fill(page)
    page = creation_gallery_markup.fill(page)
    check_double_draft(page, TPL.name)
    page = page.replace("<!--BODY-->", html).replace("<!--UPDATED-->", UPDATED_MARK)
    if OUT.parent.name != "joushiki":  # 導入から本文へ一続きに読むので、概要の行も区切りも置かない（docs/rules/joushiki.md）
        page = mark_overview(page, STYLE)
        page = mark_overview_end(page)
    # 専用の画像を持たないページの共有画像は、種類ごとの形で描いて head に入れる（scripts/share_ogp.py・2026-12-28）
    import share_ogp
    page = share_ogp.head(page, SRC.read_text(encoding="utf-8"), OUT)
    # 題の下の絵（og:image）を、「ざっくりいうと」の後に置く（2026-12-27）
    page = mark_og_image(page, OUT)
    page = mark_llm_handover(page, OUT.name)
    page = mark_trail(page, OUT)
    # 概念ページの創造の5段階の章（concept_pages_markup の図）は、reader-peek.js の図の小窓で開く。
    # 雛形がまだ読み込んでいなければ、reader-flow.js の後に足す（2026-12-09）。
    # 拡大できる図（data-zoom。UML の印から描いた定義の図など）も、reader-peek.js が開く（2026-12-17）
    if (f'id="{concept_pages_markup.FIVE_FIG_ID}"' in page or " data-zoom" in page) and "reader-peek.js" not in page:
        flow = '<script src="../src/reader-flow.js" defer></script>'
        if flow not in page:
            sys.exit(f"ERROR: 図を開く reader-peek.js を足す所（reader-flow.js）が雛形に無い（{TPL.name}）")
        page = page.replace(flow, flow + '\n    <script src="../src/reader-peek.js" defer></script>', 1)
    # 状態は日付とバージョンで示す（pjdhiro 2026-10-24）。バージョンはスクリーナーの正本 JSON から取る
    if "<!--VERSION-->" in page:
        if OUT.name not in SCREENER_DATA:
            sys.exit(f"ERROR: <!--VERSION--> needs a data source ({OUT.name})")
        version = json.loads(SCREENER_DATA[OUT.name].read_text(encoding="utf-8"))["version"]
        page = page.replace("<!--VERSION-->", version)
    # 読み物の版番号（1.xxx）。正本かテンプレートに触れた commit の数から出す（scripts/reader_version.py・pjdhiro 2026-11-13）。
    # 2026-12-10 から pd の読み物の全部（英語版を除く）に付ける。印の無いテンプレートは、題（最初の h1）の終わりに足す
    import reader_version
    if OUT.name in reader_version.pages():
        if "<!--READER-VERSION-->" not in page:
            tag = ('<span class="reader-version" data-reader-version="<!--READER-VERSION-->" '
                   'title="版。直すたびに 0.001 上がります">ver. <!--READER-VERSION--></span>')
            if "</h1>" not in page:
                sys.exit(f"ERROR: 版を足す題（h1）が無い（{TPL.name}）")
            page = page.replace("</h1>", " " + tag + "</h1>", 1)
        page = page.replace("<!--READER-VERSION-->", reader_version.version(OUT.name))
        msg = reader_version.notice(OUT.name)
        if msg:
            print(msg)
    # 頭の注意書きの最終レビューの行は、レビューの台帳（content/reviews.json）から作る（scripts/review_log.py・2026-12-10）
    if "<!--LAST-REVIEW-->" in page:
        import review_log
        render = review_log.render_en if OUT.name.endswith("-en.html") else review_log.render_ja
        page = page.replace("<!--LAST-REVIEW-->", render(OUT.name))
    # 頭の注意書きの状態の行は、状態の印 pd-page-status から作る（DESIGN-page-kinds.md §10.2 の 3・段 D・2026-12-18）。
    # 雛形には <!--STATUS--> を置く。ページ特有の事情は状態の行に添えず、注記の行に書く（writing.md §6-8・2026-12-18）
    if "<!--STATUS" in page:
        st = re.findall(r'<meta name="pd-page-status" content="([^"]*)">', page)
        if len(st) != 1 or st[0] not in STATUS_LINE["ja"]:
            sys.exit(f"ERROR: 状態の行を作る印 pd-page-status が一つでないか、値が draft・polish・beta でない（{TPL.name}）")
        if re.search(r"<!--STATUS:", page):
            sys.exit(f"ERROR: 状態の行に添え書きは置かない。事情は注記の行に書く（{TPL.name}）")
        lang = "en" if '<html lang="en"' in page else "ja"
        page = page.replace("<!--STATUS-->", STATUS_LINE[lang][st[0]])
    # 頭の注意書きの正本の行は、原稿の指定から作る（DESIGN-page-kinds.md §10.2 の 4・段 D・2026-12-18）。
    # 指す先は原稿の md。原稿に <!--JA-TEXT:…-->（原典の訳）か <!--正本:…-->（データから作るページ）があれば、その先のファイル。
    # 雛形には <!--SOURCE--> を置く。リンクのあとに添え書きを続けるときは <!--SOURCE:添え書き-->（書いたまま続ける）
    if "<!--SOURCE" in page:
        raw = SRC.read_text(encoding="utf-8")
        mk = re.search(r"<!--(JA-TEXT|正本):([^>]+?)-->", raw)
        target = (SRC.parent / mk.group(2).strip()).resolve() if mk else SRC.resolve()
        if not target.exists():
            sys.exit(f"ERROR: 正本の行の行き先が無い（{target}・{TPL.name}）")
        rel = target.relative_to(ROOT.parent).as_posix()
        lang = "en" if '<html lang="en"' in page else "ja"
        label = SOURCE_LABEL[lang]["JA-TEXT" if mk and mk.group(1) == "JA-TEXT" else "md"]
        head = "Source: " if lang == "en" else "正本："
        link = f'{head}<a href="https://github.com/uminomae/project-design-theory/blob/main/{rel}">{label}</a>'
        page = re.sub(r"<!--SOURCE(?::([^>]*?))?-->", lambda mm: link + (mm.group(1) or ""), page)
    # 頭の注意書きの文責のモデル名は、commit の trailer から数える（DESIGN-page-kinds.md §10.2 の 1・段 E・2026-12-18）。
    # 雛形には AI（<!--MODEL-->）を置く。数え方は scripts/count-band-models.py と同じ（正本と雛形に触れた commit の trailer で、
    # いちばん多いモデル。ほかのモデルか名の無い trailer があれば「ほか」）。いま作る commit は数えられないので、一つ遅れることがある
    if "<!--MODEL-->" in page:
        page = band_models().fill(page, OUT.resolve().relative_to(ROOT.parent).as_posix())
    # リンクのカードの絵は、行き先の og:image に揃える（scripts/linkcard_thumbs.py・2026-12-11）
    import linkcard_thumbs
    page = linkcard_thumbs.fill(page, OUT)

    # 中身が今の HTML と同じなら、今の HTML の日付を保ち、書き換えない。
    # git の最終コミット日は、移動やリンクの一括置換でも進むので、それだけでは日付を変えない
    # （repo の引っ越しで全ページが 2026-11-07 になりかけた。pjdhiro 2026-11-08）
    # 版と最終レビューの行だけが変わったときも、中身は変わっていないので日付を保ち、その二つだけを書き換える（2026-12-10）
    # 章を別ページに分けたとき（2026-12-13・Love駆動開発が長すぎて読み込めないため）：
    # 元のページの <!--MOVED-ANCHORS:先.html--> を、先のページにだけある id → 先のページの URL の表にする。
    # 古いアンカー（love-driven-dev.html#ldd-vision など）で来た人を、src/reader-flow.js が先のページへ送る。
    # PAGES で先のページを元のページより前に作る
    def _moved(mm):
        target = mm.group(1).strip()
        if target not in PAGE_IDS:
            sys.exit(f"ERROR: <!--MOVED-ANCHORS:{target}--> の先のページがまだ作られていない（PAGES の順）")
        own = set(re.findall(r'\bid="([^"]+)"', page))
        table = {i: f"{target}#{i}" for i in sorted(PAGE_IDS[target] - own)}
        return ('<script type="application/json" class="moved-anchors">'
                + json.dumps(table, ensure_ascii=False) + "</script>")
    page = re.sub(r"(?:<p>)?<!--MOVED-ANCHORS:([^>]+?)-->(?:</p>)?", _moved, page)
    # 出どころの印は、ひな形に置いたものも出さない（上の body_md と同じ決まり・2026-12-23）
    page = re.sub(r"<!--出どころ:.*?-->", "", page)
    PAGE_IDS[OUT.name] = set(re.findall(r'\bid="([^"]+)"', page))
    # 書き出す前に、埋まらなかった帯の印と、リンクにならなかった Markdown のリンクを止める（scripts/page_marks.py・2026-12-18。
    # check.sh の scripts/check-html-residue.py も、公開の HTML の全部で同じものを見る）
    left = page_marks().residue(page)
    if left:
        sys.exit(f"ERROR: 公開の HTML に残ってはいけないもの（{OUT.name}）：" + "・".join(f"{w} {x}" for w, x in left[:5]))

    kept = kept_date(OUT, page)
    if kept:
        page = page.replace(UPDATED_MARK, kept)
        if OUT.read_text(encoding="utf-8") == page:
            print(f"SAME: {OUT.relative_to(ROOT)} (updated {kept} のまま)")
            return
        updated = kept
    page = page.replace(UPDATED_MARK, updated)

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding="utf-8")

    # UTF-8 置換文字（U+FFFD）検査
    if "�" in page:
        sys.exit(f"ERROR: U+FFFD found in output ({OUT.name})")
    print(f"OK: {OUT.relative_to(ROOT)} ({len(page):,} bytes, updated {updated})")


UPDATED_MARK = "\x00UPDATED\x00"

# 目次の一番上（第一部の上）に置く「概要」の行の行き先（pjdhiro 2026-11-16・違和感帳 i20261115225936k9l
# 「目次の一番上が第一部なので、冒頭の概要に対してアンカーリンクするように　概要　の２文字を追加して」）。
# 行き先は冒頭の概要の見出し（.reader-summary__title）。無いページは、glow 型は冒頭の最初の囲み、
# flow 型はページの頭（.reader-hero）。行は glow 型はこのスクリプトが、flow 型は src/reader-flow.js が足す
OVERVIEW_ID = "overview"


def mark_overview(page: str, style: str) -> str:
    """冒頭の概要に id="overview" を付ける。すでにあれば何もしない。"""
    if f'id="{OVERVIEW_ID}"' in page:
        return page
    pats = [r'<p class="reader-summary__title"']
    if style == "glow":
        pats.append(r'<blockquote class="glow-card reader-callout"')
    pats.append(r'<header class="reader-hero"')
    for pat in pats:
        page, n = re.subn(pat, lambda m: m.group(0) + f' id="{OVERVIEW_ID}"', page, count=1)
        if n:
            return page
    sys.exit("ERROR: 冒頭の概要（.reader-summary__title か .reader-hero）が見つからない")


# 概要の終わりの区切り（DESIGN-RULES §16 の「概要と本文の区切り」・2026-12-12）。
# 冒頭の概要のあと、最初の部（.reader-part）か章（details.sec）かまとめのカードの束（.sm-deck）の前に一つだけ置く。
# 見た目は reader-flow.css の .reader-overview-end が持ち、ページごとに手で足さない
OVERVIEW_END_CLASS = "reader-overview-end"
OVERVIEW_END_LABEL = {"ja": "本文", "en": "Main text"}


def mark_overview_end(page: str) -> str:
    """概要のあと、最初の部か章かまとめのカードの束の前に区切りを一つ置く。どれも無いページ（glow 型ほか）は何もしない。"""
    if f'class="{OVERVIEW_END_CLASS}"' in page:
        return page
    start = page.find(f'id="{OVERVIEW_ID}"')
    if start < 0:
        return page
    hits = [i for i in (page.find('<div class="reader-part', start), page.find('<details class="sec', start),
                        page.find('<div class="sm-deck"', start)) if i >= 0]
    if not hits:
        return page
    at = min(hits)
    lang = "en" if re.search(r'<html[^>]*\blang="en', page) else "ja"
    sep = (f'<div class="{OVERVIEW_END_CLASS}" role="separator" aria-label="{OVERVIEW_END_LABEL[lang]}">'
           f'<span>{OVERVIEW_END_LABEL[lang]}</span></div>\n')
    return page[:at] + sep + page[at:]


# 題の下の絵（2026-12-27・全部の種類に広げたのは 2026-12-28）。head の og:image の絵を、「ざっくりいうと」の後・概要の前に置く。
# 絵の名がページの名と違うもの（ほかのページの絵を借りているもの）は、別の題が出るので置かない。
# 図が主役のページは、雛形の head の印 <meta name="pd-og-figure" content="off"> で、題の下に置かない（2026-12-29）。
# 決まりの正本は設計書 DESIGN-page-kinds.md §6「題の下の絵」。雛形と正本 MD に手で書かない
OG_FIGURE_CLASS = "reader-og"
OG_OWN_NAME = {"love-driven-dev": "love-driven-dev-dark"}  # 絵の名がページの名と違うが、そのページのために描いた絵


def mark_og_image(page: str, out: Path) -> str:
    """og:image の絵を、「ざっくりいうと」の後・概要の前に一つ置く。枠が無ければ概要の前、概要も無ければ本文の仕切りの前。
    自分の絵の無いページと、置く所の無いページは何もしない。"""
    if f'class="{OG_FIGURE_CLASS}"' in page:
        return page

    def og(prop: str) -> str:
        m = re.search(rf'<meta property="og:image{prop}" content="([^"]*)"', page)
        return m.group(1) if m else ""

    name = og("").rsplit("/", 1)[-1]
    gist = re.search(r'<div class="reader-lead glow-card" id="[^"]+-gist"', page)
    overview = page.find('<p class="reader-summary__title"', gist.start() if gist else 0)
    if overview < 0 and not gist:
        overview = page.find(f'<div class="{OVERVIEW_END_CLASS}"')
    if not name or Path(name).stem != OG_OWN_NAME.get(out.stem, out.stem) or (overview < 0 and not gist):
        return page
    if not (ROOT / "assets/ogp" / name).is_file() or not all(map(og, (":width", ":height", ":alt"))):
        sys.exit(f"ERROR: og:image の絵か、幅・高さ・alt の meta が無い（{out.name}）")
    if '<meta name="pd-og-figure" content="off">' in page:
        return page
    # 枠のすぐ下に別のページへの案内があるページは、案内の後（概要の見出しの前）に置く
    at = overview
    if at < 0:  # 概要の見出しが無いページは、枠の終わりのすぐ後
        depth = 0
        for m in re.finditer(r"<div\b|</div>", page[gist.start():]):
            depth += -1 if m.group() == "</div>" else 1
            if depth == 0:
                at = gist.start() + m.end()
                break
        else:
            sys.exit(f"ERROR: 「ざっくりいうと」の枠が閉じていない（{out.name}）")
        at += len(page[at:]) - len(page[at:].lstrip())
    fig = (f'<figure class="{OG_FIGURE_CLASS}"><img src="../assets/ogp/{name}" width="{og(":width")}"'
           f' height="{og(":height")}" alt="{og(":alt")}" decoding="async"></figure>\n')
    return page[:at] + fig + page[at:]


# やり方の紹介のページの「LLM への申し送り事項」（docs/rules/structure.md の「やり方の紹介のページ」・2026-12-13）。
# 雛形の head に目印 <meta name="pd-page-subject" content="pjdhiro-method"> があるページにだけ、
# 概要のすぐ後・本文の前に入れ物を一つ組む。中身の正本は llm-handover.json（鍵は生成物のファイル名）。
# 入れ物は人にも見える閉じた畳み。目印のあるページには必ず置く（申し送りが無いページは items を空にし、「無し」と出す）。
# 目印と正本の片方だけなら止める
METHOD_MARK = '<meta name="pd-page-subject" content="pjdhiro-method">'
HANDOVER_JSON = ROOT / "knowledge/research/method-pages/llm-handover.json"
HANDOVER_ID = "llm-handover"
HANDOVER_TEXT = {
    "ja": {"title": "LLM への申し送り事項", "none": "無し"},
    "en": {"title": "Notes handed over to LLMs", "none": "None"},
}


# 並びの案内（2026-12-16）。
# 棚（READER-shelf-*.md）の箇条に載るページに、その棚へ戻るリンクと、同じ棚の前後のページへのリンクを置く。
# DITA の map の入れ子から生まれる parent・previous・next のリンクに当たる。棚の箇条の順が並びの順。
# カードの棚（<!--ARTICLE-CARDS--> の棚）は、箇条の代わりに <組>-articles.json の articles の順を読む（2026-12-24）。
# 棚の箇条の行の頭のリンク（「- [題](x.html)」）だけを数え、文の中のリンクは数えない。置き場は本文（article）の後・footer の前
SHELF_DIR = ROOT / "knowledge/research/reader-shelves"
TRAIL_TEXT = {
    "ja": {"aria": "この並び", "label": "この並び", "prev": "前へ", "next": "次へ"},
    "en": {"aria": "This series", "label": "This series", "prev": "Previous", "next": "Next"},
}
_SHELVES: "list | None" = None


def shelves() -> list:
    """[(棚の題, 棚の HTML, [(題, ページの HTML), …]), …]。ページは resolve した Path。"""
    global _SHELVES
    if _SHELVES is None:
        _SHELVES = []
        for md in sorted(SHELF_DIR.glob("READER-shelf-*.md")):
            text = md.read_text(encoding="utf-8")
            head = re.search(r"^# (.+)$", text, re.M)
            if not head:
                sys.exit(f"ERROR: 棚の正本に題（# ）が無い（{md.name}）")
            # 棚の置き場は PAGES の出力から引く。AI協働のノート集は ai-collab/ にある（2026-12-18）
            outs = {Path(s).resolve(): Path(o) for s, _, o, _ in PAGES}
            shelf_html = outs.get(md.resolve(), ROOT / "reader" / (md.stem.removeprefix("READER-") + ".html")).resolve()
            items, seen = [], set()
            for m in re.finditer(r"^[ \t]*- \[([^\]]+)\]\(([^)#\s:]+\.html)\)", text, re.M):
                path = (shelf_html.parent / m.group(2)).resolve()
                if path in seen or path == shelf_html or not path.exists():
                    continue
                seen.add(path)
                items.append((re.sub(r"[*_`]", "", m.group(1)), path))
            if "<!--ARTICLE-CARDS-->" in text:
                import article_cards_markup
                group, lang = article_cards_markup.SHELVES[shelf_html.name]
                for art in json.loads(article_cards_markup.data_path(group).read_text(encoding="utf-8"))["articles"]:
                    path = shelf_html.parent / art[lang] if lang in art else None
                    if path and path.exists():
                        # 題は og:title から取る（h1 には版の数が入る）。副題（「 — 」の後）は付けない
                        og = re.search(r'<meta property="og:title" content="([^"]+)"', path.read_text(encoding="utf-8"))
                        items.append((htmllib.unescape(og.group(1)).split(" — ")[0].strip(), path.resolve()))
            _SHELVES.append((head.group(1).strip(), shelf_html, items))
    return _SHELVES


def mark_trail(page: str, out: Path) -> str:
    """棚に載るページの、本文の後に並びの案内を置く。どの棚にも載らないページは、そのまま返す。"""
    me = out.resolve()
    lang = "en" if re.search(r'<html[^>]*\blang="en', page) else "ja"
    t = TRAIL_TEXT[lang]
    rel = lambda p: htmllib.escape(os.path.relpath(p, me.parent))
    rows = []
    for title, shelf_html, items in shelves():
        at = next((i for i, (_, p) in enumerate(items) if p == me), None)
        if at is None:
            continue
        cells = [f'<span class="reader-trail__label">{t["label"]}</span>'
                 f'<a class="reader-trail__up" href="{rel(shelf_html)}">{htmllib.escape(title)}</a>']
        if at > 0:
            pt, pp = items[at - 1]
            cells.append(f'<a class="reader-trail__prev" rel="prev" href="{rel(pp)}">← {t["prev"]}：{htmllib.escape(pt)}</a>')
        if at + 1 < len(items):
            nt, np_ = items[at + 1]
            cells.append(f'<a class="reader-trail__next" rel="next" href="{rel(np_)}">{t["next"]}：{htmllib.escape(nt)} →</a>')
        rows.append('<p class="reader-trail__row">' + "".join(cells) + "</p>")
    if not rows:
        return page
    foot = '<footer class="reader-footer">'
    if foot not in page:
        sys.exit(f"ERROR: {out.name} は棚に載るのに、並びの案内を置く所（{foot}）が無い")
    nav = f'<nav class="reader-trail" aria-label="{t["aria"]}">' + "".join(rows) + "</nav>\n            "
    return page.replace(foot, nav + foot, 1)


def mark_llm_handover(page: str, name: str) -> str:
    """目印のあるページに、概要のすぐ後へ申し送りの入れ物を置く。"""
    data = json.loads(HANDOVER_JSON.read_text(encoding="utf-8"))
    entry = data["pages"].get(name)
    if METHOD_MARK not in page:
        if entry is not None:
            sys.exit(f"ERROR: {name} は llm-handover.json にあるのに、雛形に目印（{METHOD_MARK}）が無い")
        return page
    if entry is None:
        sys.exit(f"ERROR: {name} の雛形に目印があるのに、llm-handover.json に行が無い（申し送りが無いなら items を空に）")
    if f'id="{HANDOVER_ID}"' in page:
        return page
    if 'data-page-subject="pjdhiro-method"' not in page:
        sys.exit(f"ERROR: {name} の雛形の <body> に data-page-subject=\"pjdhiro-method\" が無い")
    lang = entry.get("lang", "ja")
    text = HANDOVER_TEXT[lang]
    items = entry.get("items") or []
    def item_html(it) -> str:
        # 文字列か {"text", "href"}。text の [[…]] の所を href へのリンクにする
        if isinstance(it, str):
            return htmllib.escape(it)
        s, href = htmllib.escape(it["text"]), htmllib.escape(it["href"])
        out, n = re.subn(r"\[\[(.+?)\]\]", lambda m: f'<a href="{href}">{m.group(1)}</a>', s)
        if n != 1:
            sys.exit(f"ERROR: llm-handover.json の {name} の行に [[…]] が一つでない（{it['text']}）")
        return out

    body = ("<ul>" + "".join(f"<li>{item_html(s)}</li>" for s in items) + "</ul>") if items else f"<p>{text['none']}</p>"
    # 人にも見える閉じた畳みにする（LLM への配慮を人にも見せる・pjdhiro 2026-12-13）
    box = (f'<details id="{HANDOVER_ID}" class="acc llm-handover" data-audience="llm">'
           f'<summary>{text["title"]}</summary>{body}</details>\n')
    # 置き場：概要の終わりの区切りの前。区切りの無いページ（まとめのページのカード）は、最初のカードのすぐ後
    at = page.find(f'<div class="{OVERVIEW_END_CLASS}"')
    if at < 0:
        deck = page.find('<div class="sm-deck">')
        end = page.find("</section>", deck) if deck >= 0 else -1
        if end < 0:
            sys.exit(f"ERROR: {name} に、申し送りを置く所（概要の終わりの区切りか、最初のカード）が無い")
        at = end + len("</section>")
        box = "\n" + box
    return page[:at] + box + page[at:]


# 日付を保つかを見るとき、版の数と最終レビューの行は中身に数えない（2026-12-10）
_VERSION_RE = re.compile(r'(data-reader-version=")[^"]*(")|(>ver\. )[0-9.]+(</span>)')
_REVIEW_RE = re.compile(r"(最終レビュー：).*?(<br>)")


def _mask_meta(s: str) -> str:
    # 並びの案内（mark_trail）は中身でないので、変わっても日付を進めない
    s = re.sub(r'<nav class="reader-trail".*?</nav>\n?', "", s, flags=re.S)
    # 題の下の絵（mark_og_image）も、head の og:image の写しなので日付を進めない
    s = re.sub(rf'<figure class="{OG_FIGURE_CLASS}">.*?</figure>\n', "", s, flags=re.S)
    # リンクのカードの絵は、行き先の og:image の写し（linkcard_thumbs.py）
    s = re.sub(r'<img class="reader-linkcard__thumb"[^>]*>\n', "", s)
    # 共有の絵の meta も中身でない（絵を足した・描き直しただけでは日付を進めない・2026-12-27）
    s = re.sub(r'[ \t]*<meta (?:property="og:image[^"]*"|name="twitter:(?:card|image)") [^>]*>\n', "", s)
    s = re.sub(r' <span class="reader-version" [^>]*>[^<]*</span>', "", s)
    s = _VERSION_RE.sub(lambda m: (m.group(1) or m.group(3)) + "\x01" + (m.group(2) or m.group(4)), s)
    return _REVIEW_RE.sub(lambda m: m.group(1) + "\x01" + m.group(2), s)


def kept_date(out: Path, page: str) -> "str | None":
    """日付の所（と版・最終レビューの行）を除いて out と page が同じなら、out の日付を返す。違えば None。"""
    if not out.exists():
        return None
    parts = _mask_meta(page).split(UPDATED_MARK)
    pattern = (
        re.escape(parts[0])
        + r"(?P<d>\d{4}-\d{2}-\d{2}|unknown)"
        + r"(?P=d)".join(re.escape(p) for p in parts[1:])
    )
    m = re.fullmatch(pattern, _mask_meta(out.read_text(encoding="utf-8")), re.S)
    return m.group("d") if m else None


def update_sitemaps() -> None:
    """sitemap を公開する全ページから作り直す（新しいページも入る。lastmod は各ページの最終更新）。
    前は sitemap にある行の lastmod だけを追わせていた（pd#122）。2026-12-10 から scripts/build-sitemaps.mjs に一つにした。"""
    r = subprocess.run(["node", str(ROOT.parent / "scripts/build-sitemaps.mjs")], cwd=ROOT.parent)
    if r.returncode:
        sys.exit("ERROR: scripts/build-sitemaps.mjs が止まった（上の知らせを見る）")


GLOSSARY_OUT = ROOT / "reader/glossary.html"


def main() -> None:
    # おまけの魔導書の図は、ナレッジタイプの図を辞書の表で置き換えて作る。図の直しに追うため、先に作り直す（2026-12-17）
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "build-grimoire-figure.py")], check=True)
    # クラスと関連の線の JSON は、印が変わっていれば作り直す。UML全体図がこれを読む（2026-12-26）
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "uml_relations.py")], check=True)
    for src, tpl, out, style in PAGES:
        if out == GLOSSARY_OUT:
            continue
        build(src, tpl, out, style)
    # 用語集は概念ページの生成物から作るので、ほかのページの後に正本を作り直して組む
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "build-glossary.py")], check=True)
    for src, tpl, out, style in PAGES:
        if out == GLOSSARY_OUT:
            build(src, tpl, out, style)
    # 正本が HTML のページの UML の図を、今の印から描き直す（2026-12-24）
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "uml_pages.py")], check=True)
    # 読み物を作り直したら、ページの概要（モーダル）とサイト内検索の索引、HOME の「言葉から探す」の文も作り直す。新しいページはここで自動で入る（2026-12-10）
    for script in ("build-page-summaries.py", "build-search-index.py", "build-home-words.py"):
        subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / script)], check=True)
    # ページの部品表（pd/pages.json）と印の値の schema も作り直す（2026-12-18）
    subprocess.run([sys.executable, "-I", str(ROOT.parent / "scripts" / "build-pages-json.py")], check=True)
    # 全ページの UML の印を集めたモデル（git に入れない生成物）も、部品表のあとに作り直す（2026-12-23）
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "uml_model.py")], check=True)
    # 同じ印から、クラス・プロパティ・メソッドの一覧（git に入れる）も作り直す（2026-12-29）
    subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "uml_class_list.py")], check=True)
    update_sitemaps()


if __name__ == "__main__":
    main()
