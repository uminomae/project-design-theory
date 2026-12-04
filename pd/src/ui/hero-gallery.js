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
    const overview = root.querySelector('[data-gallery-overview]');
    const ldd = root.querySelector('[data-gallery-ldd]');
    const orbit = root.querySelector('[data-gallery-orbit]');
    const timeline = root.querySelector('[data-gallery-timeline]');
    const julia = root.querySelector('[data-gallery-julia]');
    const pause = root.querySelector('[data-gallery-pause]');
    const previews = new Map();
    let index = 0;
    let elapsed = 0;
    let paused = false;
    let scrollHidden = false;
    let onScreen = !('IntersectionObserver' in window);
    let transition = null;
    let frame = 0;
    let previous = null;

    function register(el, create) {
        if (el) previews.set(el.closest('[data-gallery-slide]'), { el, create });
    }
    register(overview, async () => {
        const { createOverviewPreview } = await import('../backgrounds/overview-gemini.js');
        const { draw } = createOverviewPreview(overview);
        return seconds => {
            if (!overview.clientWidth || !overview.clientHeight) return false;
            draw(seconds);
            return true;
        };
    });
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
        // Stop the frame loop while the gallery is faded out or off screen.
        if (paused || scrollHidden || !onScreen || document.hidden || reducedMotion.matches) {
            stopClock();
            if (reducedMotion.matches) {
                finishTransition();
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
        if (reducedMotion.matches) {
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
    return (hidden) => {
        scrollHidden = hidden;
        root.inert = hidden;
        syncMotion();
    };
}
