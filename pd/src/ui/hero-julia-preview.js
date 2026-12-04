// The same golden-angle parameter as the reader. At each step take both
// preimages of z under z² + c, so each generation traces the Julia boundary.
function inverseLevels() {
    const theta = 2 * Math.PI * (1 - (Math.sqrt(5) - 1) / 2);
    const a = 0.97 * Math.cos(theta) / 2;
    const b = 0.97 * Math.sin(theta) / 2;
    const cr = a - a * a + b * b;
    const ci = b - 2 * a * b;
    const levels = [new Float32Array([1 - a, -b])]; // The repelling fixed point.
    for (let level = 1; level <= 13; level++) {
        const previous = levels[level - 1];
        const points = new Float32Array(previous.length * 2);
        for (let i = 0; i < previous.length; i += 2) {
            const x = previous[i] - cr;
            const y = previous[i + 1] - ci;
            const abs = Math.hypot(x, y);
            const re = Math.sqrt(Math.max(0, (abs + x) / 2));
            const im = (y < 0 ? -1 : 1) * Math.sqrt(Math.max(0, (abs - x) / 2));
            points.set([re, im, -re, -im], i * 2);
        }
        levels.push(points);
    }
    return levels;
}

export function createJuliaPreview(canvas) {
    const ctx = canvas.getContext('2d');
    if (!ctx) return null;
    const levels = inverseLevels();
    const palette = getComputedStyle(canvas);
    const ink = palette.getPropertyValue('--navy').trim();
    const gold = palette.getPropertyValue('--gold').trim();
    let drawn = 0;
    let width = 0;
    let height = 0;
    let size = 0;
    let dpr = 1;
    const pointCount = 2 ** levels.length - 1;

    return (seconds) => {
        const w = canvas.clientWidth;
        const h = canvas.clientHeight;
        if (!w || !h) return false;
        if (width !== w || height !== h) {
            dpr = Math.min(devicePixelRatio || 1, 2);
            width = w;
            height = h;
            canvas.width = Math.round(w * dpr);
            canvas.height = Math.round(h * dpr);
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            size = Math.min(w * 0.34, h * 0.36);
            drawn = 0;
        }

        const cycle = seconds % 15;
        const target = Math.min(pointCount, Math.floor(2 ** (cycle * 1.3 + 3) - 1));
        if (target < drawn) {
            ctx.clearRect(0, 0, width, height);
            drawn = 0;
        }
        while (drawn < target) {
            const level = Math.floor(Math.log2(drawn + 1));
            const start = 2 ** level - 1;
            const pts = levels[level];
            const until = Math.min(target, start + pts.length / 2);
            const point = Math.max(1, 3 - level * 0.15);
            ctx.fillStyle = level < 6 ? gold : ink;
            ctx.globalAlpha = level < 6 ? 0.82 : 0.48;
            while (drawn < until) {
                const i = (drawn - start) * 2;
                ctx.fillRect(width / 2 + pts[i] * size, height / 2 - pts[i + 1] * size, point, point);
                drawn++;
            }
        }
        return true;
    };
}
