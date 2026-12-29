// UML 全体図のページ（reader/uml-overview.html）の共有画像 assets/ogp/uml-overview.png（1200×630）を、平面の図そのものから撮る（2026-12-29）。
// 使い方：node pd/scripts/build-uml-overview-ogp.mjs http://localhost:3001/w/<worktree のフォルダー名>/
//   図は JavaScript が描くので、サイトを配っているサーバーの URL を渡す。Google Chrome が要る（Claude のサンドボックスの中では動かない）。
// 撮り直すとき：始めの並べ方（src/content/uml-overview.json のいちばん上）か、図の見た目を変えたあと。組み立てでは撮り直さない。
// 切り取り：いちばん外の色の輪まで入る高さに合わせる。上下は、外側の名前だけが切れる。
import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const site = process.argv[2], W = 1200, H = 630, WIDE = 3000; // WIDE：横に入れる図の中の長さ
if (!/^https?:\/\/.+\/$/.test(site || '')) { console.error('使い方：node pd/scripts/build-uml-overview-ogp.mjs <サイトの頭の URL。/ で終える>'); process.exit(2); }
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (!existsSync(chrome)) { console.error('Google Chrome が無い'); process.exit(1); }
const out = new URL('../assets/ogp/uml-overview.png', import.meta.url);

const run = spawn(chrome, ['--headless=new', '--remote-debugging-port=0', '--no-first-run', '--hide-scrollbars', `--user-data-dir=${mkdtempSync(join(tmpdir(), 'uo-ogp-'))}`, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
const stop = (code, message) => { if (message) console.error(message); run.kill(); process.exit(code); };
setTimeout(() => stop(1, '45 秒たっても撮れなかった'), 45000);
const port = await new Promise((done) => { let s = ''; run.stderr.on('data', (d) => { s += d; const m = s.match(/ws:\/\/127\.0\.0\.1:(\d+)\//); if (m) done(m[1]); }); run.on('exit', () => stop(1, 'Chrome が始まらなかった')); });
const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((t) => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise((done) => { ws.onopen = done; });
let id = 0;
const wait = {};
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id) { wait[m.id](m); delete wait[m.id]; } };
const send = (method, params = {}) => new Promise((done, fail) => { wait[++id] = (m) => (m.error ? fail(new Error(m.error.message)) : done(m.result)); ws.send(JSON.stringify({ id, method, params })); });
try {
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: `${site}reader/uml-overview.html` });
  const { result, exceptionDetails } = await send('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async () => {
    let s;
    for (let i = 0; i < 150 && !(s = document.querySelector('.uo-flat svg')); i++) await new Promise((r) => setTimeout(r, 200));
    if (!s) throw new Error('図が出なかった');
    s = s.cloneNode(true);
    s.setAttribute('viewBox', '${-WIDE / 2} ${-WIDE * H / W / 2} ${WIDE} ${WIDE * H / W}');
    s.style.cssText = 'width:${W}px;height:${H}px';
    const flat = document.createElement('div'), room = document.createElement('div');
    flat.className = 'uo-flat';
    room.className = 'pr is-ready';
    room.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#fff';
    flat.append(s);
    room.append(flat);
    document.body.replaceChildren(room);
    await document.fonts.ready;
    await new Promise((r) => setTimeout(r, 500));
    return s.querySelectorAll('.pr-node').length;
  })()` });
  if (exceptionDetails) throw new Error(exceptionDetails.exception?.description || '図を撮れなかった');
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(out, Buffer.from(shot.data, 'base64'));
  console.log(`共有画像：pd/assets/ogp/uml-overview.png（言葉 ${result.value}）`);
  stop(0);
} catch (error) { stop(1, error.message); }
