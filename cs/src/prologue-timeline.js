// prologue-timeline.js — 5段階モデルのタイムライン表示 (cs#179 Phase B)

import { getCurrentLang, normalizeLang } from './i18n.js';
import { dict } from './i18n/dict.js';
import { openDefinitionModal, setDefinitionModalLanguage } from './definition-modal.js';

const STAGE_COLORS = [
    'rgba(100, 150, 255, 0.9)',   // 場 — blue
    'rgba(120, 200, 170, 0.9)',   // 波 — teal
    'rgba(220, 180, 100, 0.9)',   // 縁 — amber
    'rgba(200, 120, 100, 0.9)',   // 渦 — coral
    'rgba(170, 140, 220, 0.9)',   // 束 — purple
];

let _observer = null;
let _scrollListener = null;
let _timeline = null;
let _nodesRow = null;
let _descArea = null;
let _stages = [];
let _noteEl = null;
let _linkEl = null;
let _activeStageIndex = 0;

function getStages(lang) {
    return dict[normalizeLang(lang)]?.reports?.stages || dict.ja.reports.stages;
}

export function initPrologueTimeline() {
    const section = document.getElementById('model-section');
    if (!section) return;

    const contentWrap = section.querySelector('.section-content-wrap');
    if (!contentWrap) return;

    if (!_timeline) {
        _timeline = document.createElement('div');
        _timeline.className = 'prologue-timeline';
        _timeline.setAttribute('role', 'list');

        _nodesRow = document.createElement('div');
        _nodesRow.className = 'prologue-nodes';

        _descArea = document.createElement('div');
        _descArea.className = 'prologue-desc';
        _descArea.setAttribute('aria-live', 'polite');

        _noteEl = document.createElement('p');
        _noteEl.className = 'prologue-note';

        _timeline.appendChild(_nodesRow);
        _timeline.appendChild(_descArea);
        // 「現在の定義を読む」は、押すとモーダルで定義のページを開く（付箋帳 i2026111711421795p）。
        // 定義のページへの素のリンク（href）にしておき、ふつうに押したときだけモーダルで開く（#229。新しいタブで開く押し方はそのまま通す）
        _linkEl = document.createElement('a');
        _linkEl.className = 'btn btn-lg btn-kesson-action btn-kesson-action--primary prologue-definition-btn';
        _linkEl.setAttribute('aria-haspopup', 'dialog');
        _linkEl.addEventListener('click', (event) => {
            if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
            event.preventDefault();
            openDefinitionModal(_linkEl);
        });

        _timeline.appendChild(_noteEl);
        _timeline.appendChild(_linkEl);
    }

    // JS なしでも読める静的な五段の定義（#model-static）があれば、そこをタイムラインに置き換える（#229）
    const container = contentWrap.querySelector('.container');
    const staticBlock = document.getElementById('model-static');
    const featureCards = document.getElementById('reports-feature-cards');
    if (_timeline && !container?.contains(_timeline)) {
        if (staticBlock) {
            staticBlock.replaceWith(_timeline);
        } else if (container && featureCards) {
            container.insertBefore(_timeline, featureCards.closest('.reports-tab-content') || featureCards);
        } else if (container) {
            container.appendChild(_timeline);
        }
    }

    renderTimeline(getCurrentLang());
}

function renderTimeline(lang) {
    if (!_timeline || !_nodesRow || !_descArea) return;

    const normalized = normalizeLang(lang);
    _stages = getStages(normalized);
    const prologueStrings = dict[normalized]?.prologue || dict.ja.prologue;
    _timeline.setAttribute('aria-label', prologueStrings.timelineAria);
    if (_noteEl) _noteEl.textContent = prologueStrings.note || dict.ja.prologue.note || '';
    if (_linkEl) {
        _linkEl.textContent = prologueStrings.definitionLink || dict.ja.prologue.definitionLink;
        _linkEl.href = normalized === 'en' ? './reader/five-stages-en.html' : './reader/five-stages.html';
    }
    _nodesRow.innerHTML = '';

    _stages.forEach((stage, index) => {
        const node = document.createElement('div');
        node.className = 'prologue-node';
        node.setAttribute('role', 'listitem');
        node.setAttribute('tabindex', '0');
        node.dataset.stageIndex = String(index);
        node.style.setProperty('--stage-color', STAGE_COLORS[index]);

        const dot = document.createElement('span');
        dot.className = 'prologue-dot';

        const label = document.createElement('span');
        label.className = 'prologue-label';
        label.textContent = stage.label;

        const sub = document.createElement('span');
        sub.className = 'prologue-sub';
        sub.textContent = stage.sub;

        node.appendChild(dot);
        node.appendChild(label);
        node.appendChild(sub);

        node.addEventListener('click', () => activateStage(index));
        node.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault();
                activateStage(index);
            }
        });
        node.addEventListener('focus', () => activateStage(index));

        _nodesRow.appendChild(node);
    });

    const progressLine = document.createElement('div');
    progressLine.className = 'prologue-progress-line';
    _nodesRow.appendChild(progressLine);

    activateStage(Math.min(_activeStageIndex, _stages.length - 1));
    initScrollObserver();
}

function activateStage(index) {
    _activeStageIndex = index;
    const nodes = _nodesRow?.querySelectorAll('.prologue-node') || [];
    nodes.forEach((node, i) => {
        node.classList.toggle('is-active', i === index);
    });

    // 進行線の更新
    const line = _nodesRow?.querySelector('.prologue-progress-line');
    if (line) {
        const progress = ((index + 1) / _stages.length) * 100;
        line.style.setProperty('--progress', `${progress}%`);
    }

    // 説明テキスト更新
    const stage = _stages[index];
    if (_descArea && stage) {
        _descArea.innerHTML = '';
        const title = document.createElement('span');
        title.className = 'prologue-desc-title';
        const currentNormalized = normalizeLang(getCurrentLang());
        const currentPrologueStrings = dict[currentNormalized]?.prologue || dict.ja.prologue;
        title.textContent = currentPrologueStrings.stageTitleFormat
            .replace('{label}', stage.label)
            .replace('{sub}', stage.sub);
        title.style.color = STAGE_COLORS[index];

        const text = document.createElement('span');
        text.className = 'prologue-desc-text';
        text.textContent = stage.desc;

        _descArea.appendChild(title);
        _descArea.appendChild(text);
    }
}

function detachScrollListener() {
    if (_scrollListener) {
        window.removeEventListener('scroll', _scrollListener);
        _scrollListener = null;
    }
}

function initScrollObserver() {
    if (!_nodesRow) return;
    if (_observer) _observer.disconnect();
    detachScrollListener();

    const updateOnScroll = () => {
        if (!_nodesRow || !_stages.length) return;
        const rect = _nodesRow.getBoundingClientRect();
        const viewportH = window.innerHeight;
        const centerRatio = 1 - (rect.top / viewportH);
        const stageIndex = Math.min(
            _stages.length - 1,
            Math.max(0, Math.floor(centerRatio * _stages.length * 0.6)),
        );
        activateStage(stageIndex);
    };

    _observer = new IntersectionObserver(
        (entries) => {
            const entry = entries[0];
            if (!entry) return;
            if (entry.isIntersecting) {
                if (!_scrollListener) {
                    _scrollListener = updateOnScroll;
                    window.addEventListener('scroll', _scrollListener, { passive: true });
                }
                updateOnScroll();
                return;
            }
            detachScrollListener();
        },
        { threshold: 0.2 },
    );
    _observer.observe(_nodesRow);
}

export function setPrologueTimelineLanguage(lang) {
    renderTimeline(lang);
    setDefinitionModalLanguage(lang);
}
