function createOrbit(svg) {
    const points = [...svg.querySelectorAll('[data-orbit-radius]')].map((node) => ({
        node,
        radius: Number(node.dataset.orbitRadius),
        angle: Number(node.dataset.orbitAngle),
        period: Number(node.dataset.orbitPeriod),
    }));
    return (seconds) => {
        for (const { node, radius, angle, period } of points) {
            const phase = angle + 2 * Math.PI * seconds / period;
            const x = radius * Math.cos(phase);
            const y = radius * Math.sin(phase);
            // 背景の井戸と同じ直交投影。中心と格子は動かさない。
            const depth = 96 * Math.exp(-((radius / 0.4) ** 2));
            node.setAttribute('cx', (240 + 123 * (x - y)).toFixed(2));
            node.setAttribute('cy', (96 + 40 * (x + y) + depth).toFixed(2));
        }
        return true;
    };
}

export function createHeroGallery(root) {
    if (!root) return;
    const slideArea = root.querySelector('.hero-gallery__slides');
    const slides = [...root.querySelectorAll('[data-gallery-slide]')];
    const controls = root.querySelector('[data-gallery-controls]');
    const steps = [...root.querySelectorAll('[data-gallery-step]')];
    const status = root.querySelector('[data-gallery-status]');
    if (!slideArea || slides.length < 2 || steps.length !== 2 || !controls) return;

    const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
    const overview = root.querySelector('[data-gallery-overview]');
    const ldd = root.querySelector('[data-gallery-ldd]');
    const orbit = root.querySelector('[data-gallery-orbit]');
    const timeline = root.querySelector('[data-gallery-timeline]');
    const julia = root.querySelector('[data-gallery-julia]');
    const debt = root.querySelector('[data-gallery-debt]');
    const creation = root.querySelector('[data-gallery-creation]');
    const stageWords = root.querySelector('[data-gallery-stage-words]');
    const pause = root.querySelector('[data-gallery-pause]');
    const previews = new Map();
    let index = 0;
    let elapsed = 0;
    let paused = false;
    let scrollHidden = false;
    // 開いたときの始まり（大きい題）の間は、図が出るまで自動送りを数えない（src/ui/hero-intro.js）。
    let introPending = document.documentElement.classList.contains('home-intro');
    let onScreen = !('IntersectionObserver' in window);
    let transition = null;
    let frame = 0;
    let previous = null;

    function register(el, load) {
        if (el) previews.set(el.closest('[data-gallery-slide]'), { el, load });
    }
    register(overview, async () => {
        const { createOverviewPreview } = await import('../backgrounds/overview-gemini.js');
        return canvas => {
            const { draw } = createOverviewPreview(canvas);
            return (seconds, duration) => {
                if (!canvas.clientWidth || !canvas.clientHeight) return false;
                return draw(seconds, duration);
            };
        };
    });
    register(ldd, async () => (await import('./hero-ldd-preview.js')).createLddPreview);
    register(orbit, () => createOrbit);
    register(timeline, async () => (await import('./hero-timeline-preview.js')).loadTimelinePreview());
    register(julia, async () => (await import('./hero-julia-preview.js')).createJuliaPreview);
    register(debt, async () => (await import('./hero-debt-preview.js')).createDebtPreview);
    register(creation, async () => (await import('./hero-creation-preview.js')).createCreationPreview);
    register(stageWords, async () => (await import('./hero-stage-words-preview.js')).createStageWordsPreview);

    function isVisible() {
        return !scrollHidden && !introPending && onScreen && !document.hidden;
    }

    function canPlay() {
        return isVisible() && !paused && !reducedMotion.matches;
    }

    function failPreview(preview, error) {
        preview.failed = true;
        console.warn('HOME figure preview unavailable', error);
    }

    function tick(now) {
        frame = 0;
        if (!canPlay()) {
            syncMotion();
            return;
        }

        const slide = slides[index];
        const preview = previews.get(slide);
        if (preview?.create && !preview.draw && !preview.failed) {
            try {
                preview.draw = preview.create(preview.el);
                preview.failed = !preview.draw;
            } catch (error) {
                failPreview(preview, error);
            }
        }
        const duration = Number(slide.dataset.gallerySlide);
        if (previous !== null && !slide.contains(document.activeElement)) {
            elapsed += Math.min(100, now - previous) / 1000;
        }
        if (elapsed >= duration) {
            show(1);
            return;
        }
        previous = now;
        if (preview?.draw) {
            const drew = preview.draw(elapsed, duration);
            preview.el.parentElement.toggleAttribute('data-preview-ready', drew);
        }
        frame = requestAnimationFrame(tick);
    }

    function stopClock() {
        if (frame) cancelAnimationFrame(frame);
        frame = 0;
        previous = null;
    }

    function syncMotion() {
        const preview = previews.get(slides[index]);
        if (pause) pause.hidden = reducedMotion.matches;
        if (!canPlay()) {
            stopClock();
            if (!isVisible() || reducedMotion.matches) finishTransition();
            if (reducedMotion.matches) {
                preview?.el.parentElement.removeAttribute('data-preview-ready');
            }
            return;
        }
        if (preview && !preview.create && !preview.failed) {
            if (!preview.loading) {
                // 読み込みが非表示中に終わっても、描画の初期化は表示後の tick まで待つ。
                preview.loading = true;
                Promise.resolve(preview.load()).then(create => {
                    preview.create = create;
                }, error => failPreview(preview, error)).then(syncMotion);
            }
            return;
        }
        if (!frame) frame = requestAnimationFrame(tick);
    }

    function hideSlide(slide) {
        slide.hidden = true;
        slide.inert = false;
        previews.get(slide)?.el.parentElement.removeAttribute('data-preview-ready');
    }

    function finishTransition() {
        if (!transition) return;
        const { outgoing, exit, enter } = transition;
        transition = null;
        hideSlide(outgoing);
        exit.cancel();
        enter.cancel();
    }

    function show(step, announce = false) {
        finishTransition();
        stopClock();
        const outgoing = slides[index];
        index = (index + step + slides.length) % slides.length;
        elapsed = 0;
        const incoming = slides[index];
        incoming.hidden = false;
        if (status) status.textContent = announce ? incoming.querySelector('.hero-gallery__title').textContent : '';
        if (!isVisible() || reducedMotion.matches) {
            hideSlide(outgoing);
        } else {
            // Leave the old slide visible until it has moved out, but disable its links.
            outgoing.inert = true;
            const offset = 18 * Math.sign(step);
            const options = { duration: 460, easing: 'cubic-bezier(0.25, 0.65, 0.3, 1)', fill: 'both' };
            const exit = outgoing.animate([
                { transform: 'translateX(0)', opacity: 1 },
                { transform: `translateX(${-offset}%)`, opacity: 0 },
            ], options);
            const enter = incoming.animate([
                { transform: `translateX(${offset}%)`, opacity: 0 },
                { transform: 'translateX(0)', opacity: 1 },
            ], options);
            transition = { outgoing, exit, enter };
            exit.onfinish = () => {
                if (transition?.exit === exit) finishTransition();
            };
        }
        syncMotion();
    }

    steps.forEach(button => button.addEventListener('click', () => show(Number(button.dataset.galleryStep), true)));
    // 図と問いの文字を押しても、下のリンク（.hero-gallery__action）と同じページへ行く（2026-12-17）。
    // 読み上げとキーの操作は下のリンク一つに保ち、ここは押す所を広げるだけにする。文字を選んでいるときは飛ばない。
    slideArea.addEventListener('click', (event) => {
        if (event.defaultPrevented || event.button !== 0) return;
        if (event.target.closest('a, button, input, select, textarea')) return;
        if (String(getSelection?.() || '')) return;
        const link = event.target.closest('[data-gallery-slide]')?.querySelector('.hero-gallery__action[href]');
        if (!link) return;
        if (event.metaKey || event.ctrlKey || event.shiftKey) window.open(link.href, '_blank', 'noopener');
        else location.href = link.href;
    });
    pause?.addEventListener('click', () => {
        paused = !paused;
        pause.setAttribute('aria-pressed', String(paused));
        syncMotion();
    });
    reducedMotion.addEventListener('change', syncMotion);
    document.addEventListener('visibilitychange', syncMotion);
    document.addEventListener('home-intro-reveal', () => {
        introPending = false;
        syncMotion();
    }, { once: true });
    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver(([entry]) => {
            onScreen = entry.isIntersecting;
            syncMotion();
        });
        observer.observe(slideArea);
    }
    controls.hidden = false;
    syncMotion();
    return (hidden) => {
        scrollHidden = hidden;
        root.inert = hidden;
        syncMotion();
    };
}
