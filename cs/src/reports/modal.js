import DOMPurify from 'dompurify';

import {
    buildMarkdownFetchCandidates,
    formatDate,
    hasText,
    looksLikeHtmlDocument,
    normalizeModalSources,
    normalizePdfBrowserUrl,
    parseFrontmatter,
    resolveFirstAvailablePdfUrl,
} from './data.js';

export function createReportsModalController({
    state,
    getStrings,
    setActiveDomainModalState,
    setActiveGuideState,
    setActiveGenericModalState,
    updateGuideHistoryEntry,
    updateGenericHistoryEntry,
}) {
    let markedParser = null;

    // 狭い幅で表を行ごとに縦に積むため、各セルに列の見出しを写す（viewer.css の .md-table-stack）。
    // 三列以上の表だけに付ける。表は横スクロールさせない（stance 2-7・2026-11-10）。
    function prepareStackedTables(root) {
        root.querySelectorAll('.md-body table').forEach((table) => {
            const headers = Array.from(table.querySelectorAll('thead th')).map((th) => th.textContent.trim());
            if (headers.length < 3) return;
            table.classList.add('md-table-stack');
            table.querySelectorAll('tbody tr').forEach((tr) => {
                Array.from(tr.children).forEach((cell, index) => {
                    if (headers[index]) cell.setAttribute('data-label', headers[index]);
                });
            });
        });
    }

    async function getMarked() {
        if (!markedParser) {
            const { marked } = await import('marked');
            marked.setOptions({ breaks: true, gfm: true });
            markedParser = marked;
        }
        return markedParser;
    }

    function ensureMdModalInstance() {
        if (!state.dom.mdModal || !globalThis.bootstrap?.Modal) return null;
        if (!state.modal.mdModalInstance) {
            state.modal.mdModalInstance = globalThis.bootstrap.Modal.getOrCreateInstance(state.dom.mdModal);
        }
        return state.modal.mdModalInstance;
    }

    function isMdModalVisible() {
        return Boolean(state.dom.mdModal?.classList.contains('show'));
    }

    function setModalPdfButton(pdfUrl, { hide = false } = {}) {
        if (!state.dom.mdOpenPdf) return;
        // 照合の記録（#73）は PDF を作らない。「PDF準備中」と出すと来ない PDF を約束するので、ボタンごと隠す。
        state.dom.mdOpenPdf.classList.toggle('d-none', hide);
        const strings = getStrings(state.config.lang);
        const browserPdfUrl = normalizePdfBrowserUrl(pdfUrl);
        if (browserPdfUrl) {
            state.dom.mdOpenPdf.href = browserPdfUrl;
            state.dom.mdOpenPdf.textContent = strings.modalOpenPdf;
            state.dom.mdOpenPdf.classList.remove('disabled');
            state.dom.mdOpenPdf.setAttribute('aria-disabled', 'false');
        } else {
            state.dom.mdOpenPdf.href = '#';
            state.dom.mdOpenPdf.textContent = strings.modalPdfPending;
            state.dom.mdOpenPdf.classList.add('disabled');
            state.dom.mdOpenPdf.setAttribute('aria-disabled', 'true');
        }
    }

    function setMarkdownModalLoading({ title, pdfUrl = '', hidePdf = false }) {
        const strings = getStrings(state.config.lang);

        if (state.dom.mdModalTitle) {
            state.dom.mdModalTitle.textContent = title || strings.modalTitleDefault;
        }
        if (state.dom.mdModalMeta) {
            state.dom.mdModalMeta.textContent = '';
        }
        if (state.dom.mdModalContent) {
            state.dom.mdModalContent.innerHTML = `
                <div class="d-flex align-items-center gap-2 text-body-secondary">
                    <span class="spinner-border spinner-border-sm" aria-hidden="true"></span>
                    <span>${strings.modalLoading}</span>
                </div>
            `;
        }
        setModalPdfButton(pdfUrl, { hide: hidePdf });
    }

    // 読み込む md が無いときに、決まった文（英語の記録が無い分野の工事中など）を窓に出す（#73）。
    function openNoticeModal({ title = '', html = '', modalContext = null }) {
        applyModalContext(modalContext);
        const modal = ensureMdModalInstance();
        if (!modal) return;
        ++state.modal.mdRequestId;
        if (state.dom.mdModalTitle) state.dom.mdModalTitle.textContent = title || getStrings(state.config.lang).modalTitleDefault;
        if (state.dom.mdModalMeta) state.dom.mdModalMeta.textContent = '';
        if (state.dom.mdModalContent) state.dom.mdModalContent.innerHTML = html;
        setModalPdfButton('', { hide: true });
        modal.show();
    }

    function applyModalContext(modalContext) {
        if (modalContext?.type === 'domain') {
            setActiveDomainModalState(modalContext.domainId, modalContext.historyMode);
        } else if (modalContext?.type === 'guide') {
            if (modalContext.historyMode === 'push') {
                updateGuideHistoryEntry(modalContext.guideKey, { method: 'push', mode: 'push' });
            }
            setActiveGuideState(modalContext.guideKey, modalContext.historyMode);
        } else if (modalContext?.type === 'generic') {
            if (modalContext.historyMode === 'push') {
                updateGenericHistoryEntry(modalContext.modalKey, { method: 'push', mode: 'push' });
            }
            setActiveGenericModalState(modalContext.modalKey, modalContext.historyMode);
        }
    }

    // 記録の中のリンクを、窓の中で働く形に直す。
    //   ほかの分野の記録（evidence-Dxx-*.md）→ この画面の ?domain=Dxx（その分野の記録を窓で開く）
    //   外の URL → 新しいタブで開く
    //   そのほかの相対リンク → 記録の置き場を基準に解く
    function rewriteRecordLinks(html, mdBaseUrl) {
        const box = document.createElement('div');
        box.innerHTML = html;
        box.querySelectorAll('a[href]').forEach((a) => {
            const href = a.getAttribute('href') || '';
            // 外の URL（GitHub の版の頁など）は、記録の名前で終わっても分野の窓に書き換えず、新しいタブで開く。
            if (/^https?:\/\//i.test(href)) {
                a.setAttribute('target', '_blank');
                a.setAttribute('rel', 'noopener noreferrer');
                return;
            }
            const record = href.match(/(?:^|\/)evidence-(D\d{2})-[^/]*\.md(?:#.*)?$/);
            if (record) {
                const url = new URL(window.location.href);
                url.hash = '';
                url.searchParams.set('domain', record[1]);
                a.setAttribute('href', url.pathname + url.search);
                return;
            }
            if (href.startsWith('#') || !mdBaseUrl) return;
            try {
                a.setAttribute('href', new URL(href, mdBaseUrl).href);
            } catch (error) {
                a.removeAttribute('href');
            }
        });
        return box.innerHTML;
    }

    async function openMarkdownModal({ mdUrl, title = '', pdfUrl = '', sources = [], modalContext = null }) {
        const modalSources = normalizeModalSources({ mdUrl, pdfUrl, sources });
        if (!modalSources.length) return;
        const firstSource = modalSources[0];

        applyModalContext(modalContext);

        const modal = ensureMdModalInstance();
        if (!modal) {
            window.open(firstSource.mdUrl, '_blank', 'noopener');
            return;
        }

        const requestId = ++state.modal.mdRequestId;
        const availablePdfUrlPromise = resolveFirstAvailablePdfUrl(modalSources);
        setMarkdownModalLoading({ title, pdfUrl: '', hidePdf: firstSource.kind === 'review' });
        modal.show();

        try {
            const marked = await getMarked();
            let raw = '';
            let lastError = null;
            let resolvedSource = firstSource;
            let resolvedMdUrl = '';

            for (const source of modalSources) {
                const mdCandidates = buildMarkdownFetchCandidates(source.mdUrl);
                for (const candidateUrl of mdCandidates) {
                    try {
                        const response = await fetch(candidateUrl, { cache: 'no-store' });
                        if (!response.ok) throw new Error(`HTTP ${response.status}`);
                        const text = await response.text();
                        if (looksLikeHtmlDocument(text)) {
                            throw new Error('Unexpected HTML response for markdown source');
                        }
                        raw = text;
                        resolvedSource = source;
                        resolvedMdUrl = candidateUrl;
                        break;
                    } catch (error) {
                        lastError = error;
                    }
                }
                if (raw) break;
            }

            if (!raw) throw (lastError || new Error('No markdown source could be loaded'));

            const { meta, body } = parseFrontmatter(raw);
            // 実際に取得できた Markdown URL を基準に相対パスを解決する。
            const mdBaseUrl = resolvedMdUrl ? resolvedMdUrl.replace(/\/[^/]*$/, '/') : '';
            let parsedHtml = marked.parse(body || raw);
            if (mdBaseUrl) {
                parsedHtml = parsedHtml.replace(/<img\s+([^>]*?)src="(?!https?:\/\/)([^"]+)"/g, (match, pre, relPath) => {
                    const absUrl = new URL(relPath, mdBaseUrl).href;
                    return `<img ${pre}src="${absUrl}"`;
                });
            }
            const isReviewRecord = resolvedSource.kind === 'review';
            // 照合の記録（#73）は、読者が出典の確かめ先とほかの分野の記録へ辿れるように、リンクを残す（#111・Q-cs-4）。
            // それ以外（今までの資料）は、これまでどおりリンクを外す。
            let html = DOMPurify.sanitize(parsedHtml, isReviewRecord ? {} : { FORBID_TAGS: ['a'] });
            if (isReviewRecord) html = rewriteRecordLinks(html, mdBaseUrl);
            // 照合の記録（#73）には PDF が無い。今までの報告の PDF を出すと中身と食い違うので出さない。
            const availablePdfUrl = isReviewRecord ? '' : await availablePdfUrlPromise;

            if (requestId !== state.modal.mdRequestId) return;

            setModalPdfButton(availablePdfUrl, { hide: isReviewRecord });
            if (state.dom.mdModalContent) {
                state.dom.mdModalContent.innerHTML = `
                    <div class="md-article">
                        <div class="md-body">${html}</div>
                    </div>
                `;
                prepareStackedTables(state.dom.mdModalContent);

                // 図は右上に拡大のボタンを置き、図そのものを押しても拡大しない（pd/docs/DESIGN-RULES.md §16・2026-12-19）
                // リンクの中の画像にも付ける（ボタンはリンクの前に置き、画像を押せばリンク先へ飛ぶ）。
                // 縦か横が 64px に満たない画像（アイコン・バッジ）は図でないので付けない。読めなかった画像にも付けない
                state.dom.mdModalContent.querySelectorAll('.md-body img').forEach((img) => {
                    const zb = document.createElement('button');
                    zb.type = 'button';
                    zb.className = 'md-img-zoom';
                    zb.textContent = '拡大する';
                    zb._img = img;
                    (img.closest('.md-body a') || img).insertAdjacentElement('beforebegin', zb);
                    const decide = () => {
                        if (!img.naturalWidth || img.naturalWidth < 64 || img.naturalHeight < 64) zb.remove();
                    };
                    if (img.complete) decide();
                    else {
                        img.addEventListener('load', decide, { once: true });
                        img.addEventListener('error', () => zb.remove(), { once: true });
                    }
                });

                // モーダル内リンク・画像の拡大のボタンの処理（重複登録防止）
                if (!state.dom.mdModalContent._contentClickBound) {
                    state.dom.mdModalContent._contentClickBound = true;
                    state.dom.mdModalContent.addEventListener('click', (event) => {
                        const zoomBtn = event.target.closest('.md-img-zoom');
                        const img = zoomBtn ? zoomBtn._img : null;
                        if (img) {
                            event.preventDefault();
                            event.stopPropagation();
                            const overlay = document.createElement('div');
                            overlay.dataset.role = 'img-overlay';
                            overlay.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,0.85);display:flex;align-items:center;justify-content:center;z-index:2000;';
                            const closeBtn = document.createElement('button');
                            closeBtn.textContent = '✕';
                            closeBtn.type = 'button';
                            closeBtn.setAttribute('aria-label', '閉じる');
                            closeBtn.style.cssText = 'position:absolute;top:16px;right:24px;background:none;border:none;color:#fff;font-size:32px;cursor:pointer;z-index:2001;line-height:1;padding:8px;';
                            const removeOverlay = () => { overlay.remove(); document.removeEventListener('keydown', onEsc, true); zoomBtn.focus({ preventScroll: true }); };
                            closeBtn.addEventListener('click', (e) => { e.stopPropagation(); removeOverlay(); });
                            const fullImg = document.createElement('img');
                            fullImg.src = img.src;
                            fullImg.style.cssText = 'max-width:90%;max-height:90%;border-radius:4px;cursor:default;';
                            fullImg.addEventListener('click', (e) => e.stopPropagation());
                            overlay.appendChild(closeBtn);
                            overlay.appendChild(fullImg);
                            overlay.addEventListener('click', (e) => { if (e.target === overlay) removeOverlay(); });
                            const onEsc = (e) => { if (e.key === 'Escape') { removeOverlay(); e.stopImmediatePropagation(); } };
                            document.addEventListener('keydown', onEsc, true);
                            // 幕は記録の窓（.modal・z-index 100002）の中に置く。body に置くと窓の下に描かれて見えず、窓のフォーカスの囲いにも引き戻される（2026-12-19）
                            (zoomBtn.closest('.modal') || document.body).appendChild(overlay);
                            closeBtn.focus();
                            return;
                        }

                    });
                }
            }

            const strings = getStrings(state.config.lang);
            const metaParts = [];
            if (isReviewRecord) {
                const reviewed = hasText(meta.last_updated) ? meta.last_updated.trim() : resolvedSource.generated;
                metaParts.push(strings.modalReviewNote);
                if (reviewed) metaParts.push(`${strings.modalReviewed}: ${formatDate(reviewed)}`);
            } else {
                const generatorModel = hasText(meta.generator_model) ? meta.generator_model.trim() : resolvedSource.generatorModel;
                const generated = hasText(meta.generated) ? meta.generated.trim() : resolvedSource.generated;
                const guideDate = state.data.guidesGeneratedAt || '';
                if (generatorModel) metaParts.push(`${strings.modalModel}: ${generatorModel}`);
                if (generated) {
                    metaParts.push(`${strings.modalGenerated}: ${formatDate(generated)}`);
                } else if (guideDate) {
                    metaParts.push(`${strings.modalGenerated}: ${formatDate(guideDate)}`);
                }
            }
            if (state.dom.mdModalMeta) {
                state.dom.mdModalMeta.textContent = metaParts.join(' / ');
            }
        } catch (error) {
            console.warn('[reports] markdown load failed:', error);
            const availablePdfUrl = await availablePdfUrlPromise.catch(() => '');
            if (requestId !== state.modal.mdRequestId) return;

            const strings = getStrings(state.config.lang);
            if (state.dom.mdModalMeta) {
                state.dom.mdModalMeta.textContent = '';
            }
            if (state.dom.mdModalContent) {
                const pendingMessage = state.config.lang === 'en' ? strings.modalPreparing : strings.modalError;
                state.dom.mdModalContent.innerHTML = `<p class="text-warning-emphasis mb-0">${pendingMessage}</p>`;
            }
            setModalPdfButton(availablePdfUrl);
        }
    }

    return {
        ensureMdModalInstance,
        isMdModalVisible,
        openMarkdownModal,
        openNoticeModal,
    };
}
