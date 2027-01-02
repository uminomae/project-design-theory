import { bindAppEvents, bindHomeScroll } from './app/events.js';
import { getAppDom } from './app/dom.js';
import { createContentLoader } from './app/content-loader.js';
import { createModalRouter } from './app/modal-router.js';
import { loadRandomShader } from './bootstrap/shaders.js';
import { KNOWLEDGE_ENTRIES, MENU_ITEMS, SHADER_PATHS, TRANSLATIONS } from './content/site-data.mjs';
import { getSearchParams } from './lib/query-state.js';
import { bindFigureReadings } from './ui/figure-reading.js';
import { keepHashLanding } from './ui/hash-landing.js';
import { createHomeToc } from './ui/home-toc.js';
import { bindHomeWords } from './ui/home-words-entry.js';
import { createHeroGallery } from './ui/hero-gallery.js';
import { runHeroIntro } from './ui/hero-intro.js';
import { createI18n, detectLang } from './ui/i18n.js';
import { createMenuController, renderSiteMenu } from './ui/menu.js';
import { createModalController } from './ui/modal.js';
import { createShelfOverflow } from './ui/shelf-overflow.js';
import { createSlideViewer } from './ui/slide-viewer.js';
import { bindSiteSearch } from './ui/site-search.js';
import { createSiteFind } from './ui/site-find.js';

// 背景の読み込み中にも、スクロールに合わせてスライダーを止める。
bindHomeScroll(createHeroGallery(document.querySelector('[data-hero-gallery]')));
runHeroIntro();
keepHashLanding();

try {
    await loadRandomShader(SHADER_PATHS, import.meta.url);
} catch (error) {
    console.warn('Shader bootstrap failed; continuing without background.', error);
}

const dom = getAppDom();

const menuController = createMenuController({
    menuElement: dom.menuElement,
    toggleButton: dom.menuToggle,
});

const aboutModal = createModalController(dom.aboutModalElement);
const askModal = dom.askModalElement ? createModalController(dom.askModalElement) : null;
const findModal = dom.findModalElement ? createModalController(dom.findModalElement) : null;
const siteFind = dom.findModalElement ? createSiteFind({ root: dom.findModalElement }) : null;
const howtoModal = createModalController(dom.howtoModalElement);
const exploreModal = dom.exploreModalElement ? createModalController(dom.exploreModalElement) : null;
const knowledgeModal = createModalController(dom.knowledgeModalElement);
const shelfMoreModal = dom.shelfMoreModalElement ? createModalController(dom.shelfMoreModalElement) : null;
const slidesModal = createModalController(dom.slidesModalElement);

const slideViewer = createSlideViewer({
    container: dom.slidesCanvasWrap,
    pageIndicator: dom.slidesPage,
    prevBtn: dom.slidesPrev,
    nextBtn: dom.slidesNext,
});

let modalRouter;
const speakHomeWords = bindHomeWords(document.querySelector('[data-home-words]'));

const i18n = createI18n({
    langButtons: dom.langButtons,
    translations: TRANSLATIONS,
    onLanguageChange: async (lang) => {
        speakHomeWords(lang);
        renderMenu(lang);
        if (modalRouter) {
            await modalRouter.handleLanguageChange(lang);
        }
    },
});

// 言語を替えると行き先も変わる（hrefEn）ので、替えるたびに描き直す
function renderMenu(lang) {
    renderSiteMenu({
        menuElement: dom.menuElement,
        items: MENU_ITEMS,
        siteRoot: new URL('./', location.href).pathname,
        knowledgeEntries: KNOWLEDGE_ENTRIES,
        translate: i18n.translate,
        lang,
    });
    i18n.applyTranslations(dom.menuElement, lang);
}
renderMenu(i18n.getCurrentLang());

// 棚（モジュールの木）が 10 件を超えたら、残りを「その他（N 件）」のモーダルへ
const shelfOverflow = shelfMoreModal
    ? createShelfOverflow({ modalElement: dom.shelfMoreModalElement, translate: (key) => i18n.translate(key) })
    : null;

const contentLoader = createContentLoader({
    aboutBody: dom.aboutBody,
    knowledgeBody: dom.knowledgeBody,
    knowledgeEntries: KNOWLEDGE_ENTRIES,
    knowledgePdfLink: dom.knowledgePdfLink,
    translate: i18n.translate,
});

modalRouter = createModalRouter({
    aboutBody: dom.aboutBody,
    aboutModal,
    askModal,
    contentLoader,
    findModal,
    siteFind,
    getCurrentLang: () => i18n.getCurrentLang(),
    exploreModal,
    howtoModal,
    knowledgeModal,
    shelfMoreModal,
    shelfOverflow,
    slideViewer,
    slidesModal,
});

bindSiteSearch();

bindAppEvents({
    i18n,
    menuController,
    modalRouter,
    slideViewer,
});

createHomeToc();
bindFigureReadings();

async function init() {
    await i18n.switchLang(detectLang());
    await modalRouter.hydrateFromLocation();

    if (getSearchParams().has('dev')) {
        await import('./dev-panel.js');
    }

    // UX: スライドモーダルの即時表示のため、全ユーザーに対してPDF.js+PDFを事前ロードする
    modalRouter.preloadSlides();
}

init();
