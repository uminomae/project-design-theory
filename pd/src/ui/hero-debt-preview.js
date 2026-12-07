// HOME の図「理解負債とは」を canvas に描く。形は hero-debt-figure.mjs（静止画と同じ）。
import { frameLines, camera, project, ENDS } from './hero-debt-figure.mjs';

// 切り替えの前に、終わりの絵を見せておく秒数。表示時間が短いと、この分を残して早回しする。
const HOLD = 1.2;

export function createDebtPreview(canvas) {
    const ctx = canvas.getContext('2d');
    if (!ctx) return null;
    const palette = getComputedStyle(canvas);
    const ink = palette.getPropertyValue('--ink').trim() || '#0f172a';
    const gold = palette.getPropertyValue('--gold').trim() || '#8a7040';
    let width = 0;
    let height = 0;

    return (elapsed, duration) => {
        const room = duration > 0 ? duration - HOLD : ENDS;
        const seconds = elapsed * Math.max(1, ENDS / Math.max(room, 1));
        const w = canvas.clientWidth;
        const h = canvas.clientHeight;
        if (!w || !h) return false;
        if (width !== w || height !== h) {
            const dpr = Math.min(devicePixelRatio || 1, 2);
            width = w;
            height = h;
            canvas.width = Math.round(w * dpr);
            canvas.height = Math.round(h * dpr);
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }
        ctx.clearRect(0, 0, width, height);
        const to = project(camera(seconds), width, height);
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';
        for (const l of frameLines(seconds)) {
            ctx.strokeStyle = l.gold ? gold : ink;
            ctx.globalAlpha = l.a;
            ctx.lineWidth = l.w;
            ctx.setLineDash(l.dash ? [4, 3] : []);
            ctx.beginPath();
            l.pts.forEach((p, i) => {
                const [x, y] = to(p);
                if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
            });
            ctx.stroke();
        }
        ctx.globalAlpha = 1;
        return true;
    };
}
