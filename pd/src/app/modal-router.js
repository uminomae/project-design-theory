import { getSearchParams, updateSearchParams } from '../lib/query-state.js';
import { resetReveal, revealAboutContent } from '../ui/modal.js';

export function createModalRouter({
    aboutBody,
    aboutModal,
    askModal,
    contentLoader,
    findModal,
    siteFind,
    getCurrentLang,
    exploreModal,
    howtoModal,
    knowledgeModal,
    shelfMoreModal,
    shelfOverflow,
    slideViewer,
    slidesModal,
}) {
    let activeKnowledgeKey = null;
    let shelfMoreOpener = null;
    let askOpener = null;
    let findOpener = null;

    // HOME の「Claude に質問する」のモーダル。URL には載せない。開いたら入力欄へ、閉じたら開いたボタンへフォーカスを移す
    function openAsk() {
        if (!askModal || askModal.isOpen()) return;
        const active = document.activeElement;
        askOpener = active instanceof HTMLElement && active !== document.body
            ? active
            : document.querySelector('[data-modal-open="ask"]');
        askModal.open();
        const input = askModal.element?.querySelector('input[name="q"]');
        if (input) {
            // 開いた直後は visibility の切り替えの途中で乗らないことがあるので、乗るまで少しずつ試す
            const deadline = Date.now() + 2000;
            const focusInput = () => {
                if (!askModal.isOpen() || document.activeElement === input) return;
                input.focus();
                if (document.activeElement !== input && Date.now() < deadline) setTimeout(focusInput, 50);
            };
            focusInput();
        }
    }

    function closeAsk() {
        if (!askModal || !askModal.isOpen()) return;
        askModal.close();
        const opener = askOpener;
        askOpener = null;
        if (opener && document.contains(opener)) opener.focus();
    }

    // HOME の「サイト内を探す」のモーダル。URL には載せない。開いたら欄へ、閉じたら開いたボタンへフォーカスを移す
    function openFind() {
        if (!findModal || findModal.isOpen()) return;
        const active = document.activeElement;
        findOpener = active instanceof HTMLElement && active !== document.body
            ? active
            : document.querySelector('[data-modal-open="find"]');
        findModal.open();
        siteFind?.refresh();
        const input = siteFind?.input;
        if (input) {
            const deadline = Date.now() + 2000;
            const focusInput = () => {
                if (!findModal.isOpen() || document.activeElement === input) return;
                input.focus();
                if (document.activeElement !== input && Date.now() < deadline) setTimeout(focusInput, 50);
            };
            focusInput();
        }
    }

    function closeFind() {
        if (!findModal || !findModal.isOpen()) return;
        findModal.close();
        const opener = findOpener;
        findOpener = null;
        if (opener && document.contains(opener)) opener.focus();
    }

    async function openAbout({ pushHistory = true } = {}) {
        const loaded = await contentLoader.loadAboutContent(getCurrentLang());
        if (loaded === false) return;
        closeKnowledge({ updateHistory: false });
        activeKnowledgeKey = null;
        aboutModal.open();
        revealAboutContent(aboutBody);

        if (pushHistory && !getSearchParams().has('about')) {
            updateSearchParams(
                { about: '', knowledge: null },
                { state: { modal: 'about' } },
            );
        }
    }

    function closeAbout({ updateHistory = true } = {}) {
        if (!aboutModal.isOpen()) {
            return;
        }

        resetReveal(aboutBody);
        aboutModal.close();

        if (!updateHistory) {
            return;
        }

        if (getSearchParams().has('about')) {
            if (history.state?.modal === 'about') {
                history.back();
                return;
            }

            updateSearchParams({ about: null }, { replace: true });
        }
    }

    async function openKnowledge(key, { pushHistory = true } = {}) {
        if (!contentLoader.hasKnowledgeEntry(key)) {
            return;
        }

        activeKnowledgeKey = key;
        const loaded = await contentLoader.loadKnowledgeContent(key, getCurrentLang());
        if (loaded === false) return;
        closeAbout({ updateHistory: false });
        knowledgeModal.open();

        if (pushHistory && getSearchParams().get('knowledge') !== key) {
            updateSearchParams(
                { knowledge: key, about: null },
                { state: { modal: 'knowledge', key } },
            );
        }
    }

    function closeKnowledge({ updateHistory = true } = {}) {
        if (!knowledgeModal.isOpen()) {
            return;
        }

        knowledgeModal.close();
        activeKnowledgeKey = null;

        if (!updateHistory) {
            return;
        }

        if (getSearchParams().has('knowledge')) {
            if (history.state?.modal === 'knowledge') {
                history.back();
                return;
            }

            updateSearchParams({ knowledge: null }, { replace: true });
        }
    }

    async function loadSlidesForLang(lang = getCurrentLang()) {
        const path = slidesPdfPath(lang);
        if (!slideViewer || slidesLoadedPath === path) return;
        const loaded = await slideViewer.load(path);
        if (loaded) slidesLoadedPath = path;
    }

    async function handleLanguageChange(lang) {
        if (findModal?.isOpen()) siteFind?.refresh();

        if (slidesModal.isOpen()) {
            await loadSlidesForLang(lang);
        }

        if (aboutModal.isOpen()) {
            resetReveal(aboutBody);
            await contentLoader.loadAboutContent(lang);
            if (aboutModal.isOpen()) {
                revealAboutContent(aboutBody);
            }
        }

        if (shelfOverflow) {
            shelfOverflow.refresh();
        }

        if (knowledgeModal.isOpen() && activeKnowledgeKey) {
            const key = activeKnowledgeKey;
            await contentLoader.loadKnowledgeContent(key, lang);
            // knowledgeModal の open 状態は loadKnowledgeContent 内では変化しないため追加ガード不要
        }
    }

    function openHowto({ pushHistory = true } = {}) {
        closeAbout({ updateHistory: false });
        closeKnowledge({ updateHistory: false });
        howtoModal.open();

        if (pushHistory && !getSearchParams().has('howto')) {
            updateSearchParams(
                { howto: '', about: null, knowledge: null },
                { state: { modal: 'howto' } },
            );
        }
    }

    function closeHowto({ updateHistory = true } = {}) {
        if (!howtoModal.isOpen()) {
            return;
        }

        howtoModal.close();

        if (!updateHistory) {
            return;
        }

        if (getSearchParams().has('howto')) {
            if (history.state?.modal === 'howto') {
                history.back();
                return;
            }

            updateSearchParams({ howto: null }, { replace: true });
        }
    }

    // 日本語の画面は overview-slides-ja.pdf、英語の画面は overview-slides-en.pdf（元は pd/scripts/slides/）
    let slidesLoadedPath = null;
    function slidesPdfPath(lang = getCurrentLang()) {
        return lang === 'en' ? 'assets/pdf/overview-slides-en.pdf' : 'assets/pdf/overview-slides-ja.pdf';
    }

    async function openSlides({ pushHistory = true } = {}) {
        closeAbout({ updateHistory: false });
        closeKnowledge({ updateHistory: false });
        closeHowto({ updateHistory: false });
        slidesModal.open();

        await loadSlidesForLang();

        if (pushHistory && !getSearchParams().has('slides')) {
            updateSearchParams(
                { slides: '', about: null, knowledge: null, howto: null },
                { state: { modal: 'slides' } },
            );
        }
    }

    function closeSlides({ updateHistory = true } = {}) {
        if (!slidesModal.isOpen()) {
            return;
        }

        slidesModal.close();

        if (!updateHistory) {
            return;
        }

        if (getSearchParams().has('slides')) {
            if (history.state?.modal === 'slides') {
                history.back();
                return;
            }

            updateSearchParams({ slides: null }, { replace: true });
        }
    }

    function openExplore({ pushHistory = true } = {}) {
        if (!exploreModal) return;
        closeAbout({ updateHistory: false });
        closeKnowledge({ updateHistory: false });
        closeHowto({ updateHistory: false });
        exploreModal.open();

        if (pushHistory && !getSearchParams().has('explore')) {
            updateSearchParams(
                { explore: '', about: null, knowledge: null, howto: null },
                { state: { modal: 'explore' } },
            );
        }
    }

    function closeExplore({ updateHistory = true } = {}) {
        if (!exploreModal || !exploreModal.isOpen()) {
            return;
        }

        exploreModal.close();

        if (!updateHistory) {
            return;
        }

        if (getSearchParams().has('explore')) {
            if (history.state?.modal === 'explore') {
                history.back();
                return;
            }

            updateSearchParams({ explore: null }, { replace: true });
        }
    }

    // 棚の「その他（N 件）」のモーダル（?shelf=<棚の鍵>）。開いたら閉じるボタンへ、閉じたら押したボタンへフォーカスを戻す
    function openShelfMore(key, { pushHistory = true } = {}) {
        if (!shelfMoreModal || !shelfOverflow || !shelfOverflow.has(key)) return;
        closeAbout({ updateHistory: false });
        closeKnowledge({ updateHistory: false });
        closeHowto({ updateHistory: false });
        closeExplore({ updateHistory: false });
        if (!shelfOverflow.render(key)) return;
        const active = document.activeElement;
        shelfMoreOpener = active instanceof HTMLElement && active !== document.body && !shelfMoreModal.element?.contains(active)
            ? active
            : shelfOverflow.buttonFor(key);
        shelfMoreModal.open();
        // 開いた直後は visibility の切り替えの途中でフォーカスが乗らないことがあるので、乗るまで少しずつ試す
        const closeButton = shelfMoreModal.element?.querySelector('.modal__close');
        if (closeButton) {
            // ?shelf= で直に開いたときは読み込みの途中で、visibility が変わるまで数百ミリ秒かかる。乗るまで試す
            const deadline = Date.now() + 2000;
            const focusClose = () => {
                if (!shelfMoreModal.isOpen() || shelfMoreModal.element.contains(document.activeElement)) return;
                closeButton.focus();
                if (document.activeElement !== closeButton && Date.now() < deadline) setTimeout(focusClose, 50);
            };
            focusClose();
        }

        if (pushHistory && getSearchParams().get('shelf') !== key) {
            updateSearchParams(
                { shelf: key, explore: null, about: null, knowledge: null, howto: null },
                { state: { modal: 'shelf', key } },
            );
        }
    }

    function closeShelfMore({ updateHistory = true } = {}) {
        if (!shelfMoreModal || !shelfMoreModal.isOpen()) {
            return;
        }

        shelfMoreModal.close();
        shelfOverflow.clear();
        const opener = shelfMoreOpener;
        shelfMoreOpener = null;
        if (opener && document.contains(opener)) opener.focus();

        if (!updateHistory) {
            return;
        }

        if (getSearchParams().has('shelf')) {
            if (history.state?.modal === 'shelf') {
                history.back();
                return;
            }

            updateSearchParams({ shelf: null }, { replace: true });
        }
    }

    function handleEscape() {
        // ? の説明（popover）が開いているときの Esc は、説明だけを閉じる（ブラウザが閉じる）
        if (askModal?.element?.querySelector(':popover-open')) return;
        closeAsk();
        closeFind();
        closeShelfMore();
        closeExplore();
        closeSlides();
        closeHowto();
        closeKnowledge();
        closeAbout();
    }

    async function handlePopState() {
        const params = getSearchParams();

        if (params.has('about')) {
            if (!aboutModal.isOpen()) {
                await openAbout({ pushHistory: false });
            }
        } else {
            closeAbout({ updateHistory: false });
        }

        const knowledgeKey = params.get('knowledge');

        if (knowledgeKey && contentLoader.hasKnowledgeEntry(knowledgeKey)) {
            if (!knowledgeModal.isOpen() || activeKnowledgeKey !== knowledgeKey) {
                await openKnowledge(knowledgeKey, { pushHistory: false });
            }
        } else {
            closeKnowledge({ updateHistory: false });
        }

        if (params.has('howto')) {
            if (!howtoModal.isOpen()) {
                openHowto({ pushHistory: false });
            }
        } else {
            closeHowto({ updateHistory: false });
        }

        if (params.has('explore')) {
            if (exploreModal && !exploreModal.isOpen()) {
                openExplore({ pushHistory: false });
            }
        } else {
            closeExplore({ updateHistory: false });
        }

        if (params.has('slides')) {
            if (!slidesModal.isOpen()) {
                await openSlides({ pushHistory: false });
            }
        } else {
            closeSlides({ updateHistory: false });
        }

        const shelfKey = params.get('shelf');

        if (shelfKey && shelfOverflow?.has(shelfKey)) {
            if (!shelfMoreModal.isOpen() || shelfOverflow.activeKey() !== shelfKey) {
                openShelfMore(shelfKey, { pushHistory: false });
            }
        } else {
            closeShelfMore({ updateHistory: false });
        }
    }

    // 履歴の state には触らない。URL で直に来たときに { modal } を付けると、閉じるときの history.back() で
    // HOME を離れて前のページへ戻ってしまう（開くボタンで積んだ state は、読み直しても残っている）
    async function hydrateFromLocation() {
        const params = getSearchParams();

        if (params.has('about')) {
            await openAbout({ pushHistory: false });
        }

        const knowledgeKey = params.get('knowledge');

        if (knowledgeKey && contentLoader.hasKnowledgeEntry(knowledgeKey)) {
            await openKnowledge(knowledgeKey, { pushHistory: false });
        }

        if (params.has('howto')) {
            await openHowto({ pushHistory: false });
        }

        if (params.has('explore')) {
            openExplore({ pushHistory: false });
        }

        if (params.has('slides')) {
            await openSlides({ pushHistory: false });
        }

        const shelfKey = params.get('shelf');

        if (shelfKey && shelfOverflow?.has(shelfKey)) {
            openShelfMore(shelfKey, { pushHistory: false });
        }
    }

    function preloadSlides() {
        if (slideViewer) {
            slideViewer.preload(slidesPdfPath());
        }
    }

    return {
        closeAbout,
        closeAsk,
        closeFind,
        closeExplore,
        closeHowto,
        closeKnowledge,
        closeShelfMore,
        closeSlides,
        handleEscape,
        handleLanguageChange,
        handlePopState,
        hydrateFromLocation,
        isAskOpen: () => Boolean(askModal?.isOpen()),
        isFindOpen: () => Boolean(findModal?.isOpen()),
        isShelfMoreOpen: () => Boolean(shelfMoreModal?.isOpen()),
        isSlidesOpen: () => slidesModal.isOpen(),
        openAbout,
        openAsk,
        openFind,
        openExplore,
        openHowto,
        openKnowledge,
        openShelfMore,
        openSlides,
        preloadSlides,
    };
}
