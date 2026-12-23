// 創造の現状分析フレームワークの一枚（HOME のスライダー）の静止画。動く図（pd/src/ui/hero-creation-preview.js）の最初の場面を、同じ描画で写す。
// 動く図が出るまでの間と、「動きを減らす」設定・WebGL の無い画面で見える。動く図の値を直したら、作り直す。
// 使い方：確かめ用サーバーを立てて、node pd/scripts/build-creation-framework-still.mjs http://localhost:<番号>
//   → pd/assets/img/creation-framework-still.webp（Google Chrome が要る。サンドボックスの外で回す）
import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const base = process.argv[2];
if (!base) { console.error('使い方：node pd/scripts/build-creation-framework-still.mjs http://localhost:<番号>'); process.exit(2); }
const W = 1500, H = 500;
const out = new URL('../assets/img/creation-framework-still.webp', import.meta.url).pathname;

const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--hide-scrollbars',
  '--remote-debugging-port=0', `--window-size=${W},${H}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'cf-still-'))}`, 'about:blank'],
{ stdio: ['ignore', 'ignore', 'pipe'] });
const quit = setTimeout(() => { console.error('時間切れ'); chrome.kill(); process.exit(1); }, 60000);
try {
  const port = await new Promise((ok, ng) => {
    let s = '';
    chrome.stderr.on('data', d => { s += d; const m = s.match(/ws:\/\/[^:]+:(\d+)/); if (m) ok(m[1]); });
    chrome.on('exit', () => ng(new Error('Chrome が開かない')));
  });
  const page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(ok => { ws.onopen = ok; });
  let id = 0;
  const wait = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (wait.has(m.id)) { wait.get(m.id)(m); wait.delete(m.id); } };
  const send = (method, params = {}) => new Promise(ok => { wait.set(++id, ok); ws.send(JSON.stringify({ id, method, params })); });
  const run = async expression => {
    const { result } = await send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
    if (result.exceptionDetails) throw new Error(JSON.stringify(result.exceptionDetails.exception));
    return result.result.value;
  };
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: `${base}/robots.txt` });
  await new Promise(ok => setTimeout(ok, 1000));
  const webp = await run(`(async () => {
    const { createCreationPreview } = await import('${base}/src/ui/hero-creation-preview.js');
    const canvas = document.createElement('canvas');
    canvas.style.cssText = 'position:fixed;inset:0;width:${W}px;height:${H}px';
    document.body.append(canvas);
    if (!createCreationPreview(canvas)(0)) throw new Error('描けない');
    return canvas.toDataURL('image/webp', 0.6).split(',')[1];
  })()`);
  writeFileSync(out, Buffer.from(webp, 'base64'));
  console.log('wrote', out, Math.round(webp.length * 0.75 / 1024), 'KB');
} finally { clearTimeout(quit); chrome.kill(); }
