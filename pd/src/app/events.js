export function bindAppEvents({ i18n, menuController, modalRouter, slideViewer }) {
    function handleDocumentClick(event) {
        const target = event.target;

        if (!(target instanceof Element)) {
            return;
        }

        if (target.closest('[data-menu-toggle]')) {
            menuController.toggle();
            return;
        }

        const langButton = target.closest('[data-lang-button]');
        if (langButton) {
            void i18n.switchLang(langButton.dataset.langButton);
            return;
        }

        const modalOpeners = {
            about: () => modalRouter.openAbout(),
            ask: () => modalRouter.openAsk(),
            find: () => modalRouter.openFind(),
            explore: () => modalRouter.openExplore(),
            howto: () => modalRouter.openHowto(),
            slides: () => modalRouter.openSlides(),
        };

        const shelfMoreTrigger = target.closest('[data-shelf-more]');
        if (shelfMoreTrigger) {
            event.preventDefault();
            menuController.close();
            modalRouter.openShelfMore(shelfMoreTrigger.dataset.shelfMore);
            return;
        }

        const openTrigger = target.closest('[data-modal-open]');
        if (openTrigger) {
            event.preventDefault();
            menuController.close();
            const handler = modalOpeners[openTrigger.dataset.modalOpen];
            if (handler) { void handler(); }
            return;
        }

        const modalClosers = {
            about: () => modalRouter.closeAbout(),
            ask: () => modalRouter.closeAsk(),
            find: () => modalRouter.closeFind(),
            explore: () => modalRouter.closeExplore(),
            knowledge: () => modalRouter.closeKnowledge(),
            shelf: () => modalRouter.closeShelfMore(),
            howto: () => modalRouter.closeHowto(),
            slides: () => modalRouter.closeSlides(),
        };

        const closeTrigger = target.closest('[data-modal-close]');
        if (closeTrigger) {
            const handler = modalClosers[closeTrigger.dataset.modalClose];
            if (handler) { handler(); }
            return;
        }

        const copyBtn = target.closest('.howto-copy');
        if (copyBtn) {
            const targetId = copyBtn.getAttribute('data-copy-target');
            const codeEl = document.getElementById(targetId);
            if (codeEl) {
                navigator.clipboard.writeText(codeEl.textContent.trim()).then(() => {
                    const label = copyBtn.querySelector('[data-i18n-key="howto.copy"]');
                    if (label) {
                        const orig = label.textContent;
                        label.textContent = i18n.translate('howto.copied');
                        setTimeout(() => { label.textContent = orig; }, 1500);
                    }
                });
            }
            return;
        }

        const slidesPrev = target.closest('#slides-prev');
        if (slidesPrev && slideViewer) {
            void slideViewer.prev();
            return;
        }

        const slidesNext = target.closest('#slides-next');
        if (slidesNext && slideViewer) {
            void slideViewer.next();
            return;
        }

        const knowledgeLink = target.closest('[data-knowledge]');
        if (knowledgeLink) {
            event.preventDefault();
            menuController.close();
            void modalRouter.openKnowledge(knowledgeLink.dataset.knowledge);
            return;
        }

        if (menuController.isOpen() && !target.closest('#site-menu')) {
            menuController.close();
        }
    }

    function handleKeydown(event) {
        if (event.key === 'Escape') {
            modalRouter.handleEscape();
            return;
        }

        // 棚の「その他」と「Claude に質問する」と「サイト内を探す」のモーダルが開いているあいだは、Tab のフォーカスをモーダルの中で回す
        const trapId = modalRouter.isShelfMoreOpen() ? 'shelf-more-modal'
            : modalRouter.isAskOpen() ? 'ask-modal'
            : modalRouter.isFindOpen() ? 'find-modal' : null;
        if (event.key === 'Tab' && trapId) {
            const panel = document.querySelector(`#${trapId} .modal__panel`);
            const focusables = panel ? Array.from(panel.querySelectorAll('a[href], button:not([disabled]), input:not([disabled])')) : [];
            if (focusables.length) {
                const first = focusables[0];
                const last = focusables[focusables.length - 1];
                if (!panel.contains(document.activeElement)) {
                    event.preventDefault();
                    first.focus();
                } else if (event.shiftKey && document.activeElement === first) {
                    event.preventDefault();
                    last.focus();
                } else if (!event.shiftKey && document.activeElement === last) {
                    event.preventDefault();
                    first.focus();
                }
            }
            return;
        }

        if (modalRouter.isSlidesOpen() && slideViewer) {
            if (event.key === 'ArrowLeft') {
                void slideViewer.prev();
                return;
            }

            if (event.key === 'ArrowRight') {
                void slideViewer.next();
                return;
            }
        }
    }

    function handlePopState() {
        void modalRouter.handlePopState();
    }

    document.addEventListener('click', handleDocumentClick);
    document.addEventListener('keydown', handleKeydown);
    window.addEventListener('popstate', handlePopState);

    return () => {
        document.removeEventListener('click', handleDocumentClick);
        document.removeEventListener('keydown', handleKeydown);
        window.removeEventListener('popstate', handlePopState);
    };
}

export function bindHomeScroll(setGalleryScrollHidden) {
    const scrollHint = document.getElementById('scroll-hint');
    if (!scrollHint) return;
    let scrollHintHidden;
    function handleScroll() {
        const shouldHide = window.scrollY > window.innerHeight * 0.15;

        if (shouldHide === scrollHintHidden) {
            return;
        }

        scrollHintHidden = shouldHide;
        scrollHint.classList.toggle('visible', !shouldHide);
        // scroll の印、右の目次、図版、右下の top を同じ境で切り替える。
        document.body.classList.toggle('is-scrolled', shouldHide);
        setGalleryScrollHidden?.(shouldHide);
    }

    handleScroll();
    window.addEventListener('scroll', handleScroll, { passive: true });
    window.addEventListener('resize', handleScroll, { passive: true });
}
