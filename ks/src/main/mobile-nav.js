// 上の帯は 2026-12-18 に題の欄だけになった（pd/docs/DESIGN-RULES.md §17a）。下の部品を置く高さを測る（cs・as の topbar-nav.js と同じ）
function syncTopbarHeight() {
    const topbar = document.getElementById('kesson-topbar');
    if (!topbar) return;
    document.documentElement.style.setProperty('--ks-topbar-actual-height', `${topbar.offsetHeight}px`);
}

export function initMobileNavAutoCollapse() {
    syncTopbarHeight();
    window.addEventListener('resize', syncTopbarHeight);
    const topbarEl = document.getElementById('kesson-topbar');
    if (topbarEl && 'ResizeObserver' in window) new ResizeObserver(syncTopbarHeight).observe(topbarEl);
    const nav = document.getElementById('kessonTopbarNav');
    if (!nav) return;

    nav.querySelectorAll('.nav-link, [data-bs-toggle="offcanvas"]').forEach((el) => {
        el.addEventListener('click', () => {
            if (window.innerWidth >= 1200) return;
            const collapseApi = window.bootstrap?.Collapse;
            if (!collapseApi) return;
            const collapse = collapseApi.getOrCreateInstance(nav, { toggle: false });
            collapse.hide();
        });
    });

    // Close nav when clicking outside
    document.addEventListener('click', (e) => {
        if (!nav.classList.contains('show')) return;
        const topbar = document.getElementById('kesson-topbar');
        if (topbar && topbar.contains(e.target)) return;
        const collapseApi = window.bootstrap?.Collapse;
        if (!collapseApi) return;
        const collapse = collapseApi.getOrCreateInstance(nav, { toggle: false });
        collapse.hide();
    });
}
