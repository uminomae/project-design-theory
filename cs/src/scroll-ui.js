// scroll-ui.js — スクロール連動のHTML UI制御
// overlay, control-guide の表示/非表示を一元管理
//
// Scroll fade targets (must be checked when layout/classes are changed):
// - IDs: #overlay, #control-guide
// 下の scroll の印は ../src/styles/scroll-hint.css が body.is-scrolled で出し消しする（2026-12-22）
//
// Update-time manual test checklist:
// 1) At page top, fade targets are visible.
// 2) After downward scroll, fade targets lose opacity.

import { toggles, breathConfig } from './config.js';

// --- DOM要素キャッシュ ---
let _overlay;
let _controlGuide;
let _graphicSwitcher;

/**
 * DOM要素の取得とイベント登録
 */
export function initScrollUI() {
    _overlay = document.getElementById('overlay');
    _controlGuide = document.getElementById('control-guide');
    _graphicSwitcher = document.getElementById('graphic-switcher');
}

/**
 * 取得した要素を手放す。
 */
export function destroyScrollUI() {
    _overlay = _controlGuide = _graphicSwitcher = null;
}

/**
 * 毎フレーム呼び出し: スクロール進捗に応じてUI更新
 * @param {number} scrollProg - スクロール進捗 (0~1)
 * @param {number} breathVal  - 呼吸値 (0~1)
 */
export function updateScrollUI(scrollProg, breathVal) {
    // --- 共通フェード係数 ---
    const topFade = Math.max(0, 1 - scrollProg * 4);

    // --- オーバーレイ（タイトル）: スクロール初期でフェードアウト ---
    updateOverlayFade(scrollProg, breathVal);

    // --- 操作ガイド: スクロール初期でフェードアウト ---
    if (_controlGuide) {
        _controlGuide.style.opacity = topFade;
    }

    // --- 背景スイッチャー: スクロール初期でフェードアウト ---
    if (_graphicSwitcher) {
        _graphicSwitcher.style.opacity = topFade;
        _graphicSwitcher.style.pointerEvents = topFade < 0.1 ? 'none' : '';
    }

    // Language toggle is part of the fixed top navbar and must not follow scroll fade.

}

/**
 * オーバーレイの呼吸+スクロールフェード
 */
function updateOverlayFade(scrollProg, breathVal) {
    if (!_overlay) return;

    const scrollFade = Math.max(0, 1 - scrollProg * 3.3);

    if (toggles.htmlBreath && scrollFade > 0) {
        const opacity = breathConfig.htmlMinOpacity
            + breathVal * (breathConfig.htmlMaxOpacity - breathConfig.htmlMinOpacity);
        const blur = breathConfig.htmlMaxBlur * (1 - breathVal);
        const scale = breathConfig.htmlMinScale + breathVal * (1 - breathConfig.htmlMinScale);
        _overlay.style.opacity = opacity * scrollFade;
        _overlay.style.filter = `blur(${blur}px)`;
        _overlay.style.transform = `scale(${scale})`;
    } else if (scrollFade > 0) {
        _overlay.style.opacity = breathConfig.htmlMaxOpacity * scrollFade;
        _overlay.style.filter = 'none';
        _overlay.style.transform = 'scale(1)';
    } else {
        _overlay.style.opacity = '0';
        _overlay.style.pointerEvents = 'none';
    }
}
