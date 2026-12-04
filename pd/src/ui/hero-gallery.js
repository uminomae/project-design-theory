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
    const slides = [...root.querySelectorAll('[data-gallery-slide]')];
    const controls = root.querySelector('[data-gallery-controls]');
    const steps = [...root.querySelectorAll('[data-gallery-step]')];
    const status = root.querySelector('[data-gallery-status]');
    if (slides.length < 2 || steps.length !== 2 || !controls) return;

    const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
    const ldd = root.querySelector('[data-gallery-ldd]');
    const orbit = root.querySelector('[data-gallery-orbit]');
    const timeline = root.querySelector('[data-gallery-timeline]');
    const julia = root.querySelector('[data-gallery-julia]');
    const pause = root.querySelector('[data-gallery-pause]');
    const previews = new Map();
    let index = 0;
    let elapsed = 0;
    let paused = false;
    let onScreen = !('IntersectionObserver' in window);
    let fade;
    let frame = 0;
    let previous = null;

    function register(el, create) {
        if (el) previews.set(el.closest('[data-gallery-slide]'), { el, create });
    }
    register(ldd, async () => (await import('./hero-ldd-preview.js')).createLddPreview(ldd));
    if (orbit) register(orbit, () => createOrbit(orbit));
    register(timeline, async () => (await import('./hero-timeline-preview.js')).createTimelinePreview(timeline));
    register(julia, async () => (await import('./hero-julia-preview.js')).createJuliaPreview(julia));

    function tick(now) {
        const slide = slides[index];
        const preview = previews.get(slide);
        const ready = !preview || preview.draw || preview.failed;
        const duration = Number(slide.dataset.gallerySlide);
        if (ready && previous !== null && !slide.contains(document.activeElement)) {
            elapsed += Math.min(100, now - previous) / 1000;
        }
        if (elapsed >= duration) {
            show(1);
            return;
        }
        previous = now;
        if (preview?.draw) {
            const drew = preview.draw(elapsed);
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
        // Hidden tabs and the page below the hero never run a frame loop.
        if (paused || !onScreen || document.hidden || reducedMotion.matches) {
            stopClock();
            if (reducedMotion.matches) {
                fade?.cancel();
                preview?.el.parentElement.removeAttribute('data-preview-ready');
            }
            return;
        }
        if (preview && !preview.draw && !preview.failed && !preview.loading) {
            preview.loading = true;
            Promise.resolve().then(preview.create).then(draw => {
                preview.draw = draw;
                preview.failed = !draw;
            }).catch(error => {
                preview.failed = true;
                console.warn('HOME figure preview unavailable', error);
            });
        }
        if (!frame) frame = requestAnimationFrame(tick);
    }

    function show(step, announce = false) {
        fade?.cancel();
        stopClock();
        const outgoing = slides[index];
        outgoing.hidden = true;
        previews.get(outgoing)?.el.parentElement.removeAttribute('data-preview-ready');
        index = (index + step + slides.length) % slides.length;
        elapsed = 0;
        const incoming = slides[index];
        incoming.hidden = false;
        if (status) status.textContent = announce ? incoming.querySelector('.hero-gallery__title').textContent : '';
        if (!reducedMotion.matches) {
            fade = incoming.animate([{ opacity: 0.45 }, { opacity: 1 }], { duration: 230 });
        }
        syncMotion();
    }

    steps.forEach(button => button.addEventListener('click', () => show(Number(button.dataset.galleryStep), true)));
    pause?.addEventListener('click', () => {
        paused = !paused;
        pause.setAttribute('aria-pressed', String(paused));
        syncMotion();
    });
    reducedMotion.addEventListener('change', syncMotion);
    document.addEventListener('visibilitychange', syncMotion);
    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver(([entry]) => {
            onScreen = entry.isIntersecting && entry.intersectionRatio >= 0.12;
            syncMotion();
        }, { threshold: [0, 0.12] });
        observer.observe(root);
    }
    controls.hidden = false;
    syncMotion();
}
