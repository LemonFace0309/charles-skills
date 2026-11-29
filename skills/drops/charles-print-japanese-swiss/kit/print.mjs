#!/usr/bin/env node
/* charles-print kit: print posters and stamps as layered HTML, rendered in headless Chrome. Node 18+.

     node <kit>/print.mjs new <dir> [--format stamp|stamp-foil|pair|strip|block|poster|poster-step]   a piece folder: piece.html, pic/, out/
     node <kit>/print.mjs fonts [face ...]                 fetch faces into the cache (default: every Latin face in fonts.json)
     node <kit>/print.mjs render <dir|file.html> [--out f.png] [--scale 2] [--step n | --steps] [--layers] [--jpg]
                                                          the piece -> out/<name>.png, a phone-size copy, and the checks
     node <kit>/print.mjs plate <scan> --out pic/x.png [--mode lift|cut] [--rotate 90] [--box x,y,w,h] [--max 2400] [--white 0.9]
                                [--black 0.3] [--density 1.1] [--chroma 1.1] [--mono] [--trim]
                                                          a scanned plate or engraving, its own paper lifted to white (or cut out)
     node <kit>/print.mjs grid <image> [--out f.jpg] [--box x,y,w,h]   the picture (or a region) under a labelled grid, to read
                                                          focal points and crop boxes off as fractions of the whole picture
     node <kit>/print.mjs palette <image> [--k 6] [--box x,y,w,h]   the picture's main colours in OKLCH and hex, most chromatic first
     node <kit>/print.mjs erase <plate.png> [--box "x,y,w,h;..."] [--poly "x,y x,y x,y;..."] [--feather 0.006]
                                                          paint scan residue or a stray scrap back to paper (soft-edged)
     node <kit>/print.mjs sheet <image>... --out sheet.jpg [--cols 4] [--width 420] [--no-labels]
     node <kit>/print.mjs phone <image> [--out f.png] [--width 780]   what a phone shows of a 1080-wide piece
     node <kit>/print.mjs refs [--out <dir>]              download the study set (see refs.json) into the cache, with a sheet
     node <kit>/print.mjs check <piece.png>... --route <route> [--refs stamps-04,stamps-14] [--n 3] [--out <dir>] [--key <file>]
                                                          a blind folder: your pieces beside the references, lettered, same size
     node <kit>/print.mjs source <args>                    search and download open-access pictures (see source.mjs)

   Needs Google Chrome (or CHROME_PATH) and the npm package playwright-core, found from the kit's own node_modules
   (run `npm install` in the kit folder once) or from the folder you run in. Fonts and references are fetched once
   into ~/.cache/charles-print (XDG_CACHE_HOME is honoured). PRINT_PORT sets the first local port to try. */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import http from 'node:http';
import crypto from 'node:crypto';
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const KIT = path.dirname(fileURLToPath(import.meta.url));
const CACHE = path.join(process.env.XDG_CACHE_HOME || path.join(os.homedir(), '.cache'), 'charles-print');
const FONT_DIR = path.join(CACHE, 'fonts');
const REF_DIR = path.join(CACHE, 'refs');
const UA = 'print-kit/1.0 (poster and stamp kit)';
const PHONE = 780 / 1080;   // a 1080-wide piece on a 390-point phone at 2x

function fail(msg) { console.error(`error: ${msg}`); process.exit(1); }
function parse(argv, bools = []) {
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const t = argv[i];
    if (!t.startsWith('--')) { out._.push(t); continue; }
    const k = t.slice(2);
    if (bools.includes(k)) { out[k] = true; continue; }
    const v = argv[++i];
    if (v === undefined) fail(`--${k} needs a value`);
    out[k] = v;
  }
  return out;
}
const readJSON = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));

/* ---- Chrome ---- */
async function playwright() {
  const tries = [() => import('playwright-core'),
    () => import(pathToFileURL(createRequire(path.join(KIT, 'x.js')).resolve('playwright-core')).href),
    () => import(pathToFileURL(createRequire(path.join(process.cwd(), 'x.js')).resolve('playwright-core')).href)];
  for (const t of tries) { try { const m = await t(); return m.chromium ? m : m.default; } catch { /* next */ } }
  fail(`missing package "playwright-core". Run: cd "${KIT}" && npm install   (or run from a project that has it installed)`);
}
const CHROMES = [process.env.CHROME_PATH, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable',
  '/usr/bin/chromium', '/usr/bin/chromium-browser', 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'];
async function browser() {
  const exe = CHROMES.find((p) => p && fs.existsSync(p));
  if (!exe) fail('Google Chrome not found. Install it or set CHROME_PATH.');
  const { chromium } = await playwright();
  return chromium.launch({ executablePath: exe, args: ['--font-render-hinting=none', '--disable-lcd-text', '--force-color-profile=srgb', '--hide-scrollbars'] });
}

/* ---- fonts ---- */
const FONTS = readJSON(path.join(KIT, 'fonts.json'));
const LATIN = Object.keys(FONTS.faces).filter((k) => !/jp|mincho/.test(k));
async function fetchTo(url, dest) {
  const r = await fetch(url, { headers: { 'User-Agent': UA } });
  if (!r.ok) throw new Error(`${r.status} ${url}`);
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  const tmp = dest + '.part';
  fs.writeFileSync(tmp, Buffer.from(await r.arrayBuffer()));
  fs.renameSync(tmp, dest);
}
async function ensureFonts(keys) {
  for (const k of keys) {
    const face = FONTS.faces[k];
    if (!face) fail(`no face "${k}" in fonts.json (have: ${Object.keys(FONTS.faces).join(', ')})`);
    for (const f of [...face.files.map((x) => x.file), 'OFL.txt']) {
      const dest = path.join(FONT_DIR, f === 'OFL.txt' ? `LICENSE-${k}.txt` : f);
      if (fs.existsSync(dest) && fs.statSync(dest).size > 1000) continue;
      const url = FONTS.base + face.dir + '/' + encodeURIComponent(f);
      process.stderr.write(`fonts: fetching ${f}\n`);
      try { await fetchTo(url, dest); } catch (e) { fail(`could not fetch ${f} (${e.message}). Check the network, or put the file in ${FONT_DIR}`); }
    }
  }
}
function fontsCss() {
  let css = '';
  for (const face of Object.values(FONTS.faces)) for (const f of face.files) {
    if (!fs.existsSync(path.join(FONT_DIR, f.file))) continue;
    css += `@font-face{font-family:"${face.family}";src:url("/fonts/${encodeURIComponent(f.file)}") format("truetype");font-style:${f.style};font-weight:${f.weight};${f.stretch ? `font-stretch:${f.stretch};` : ''}font-display:block;}\n`;
  }
  return css;
}
// The faces a page asks for: <html data-fonts="newsreader jetbrains-mono noto-sans-jp">. Without it, every Latin face.
function fontsFor(html) {
  const m = html.match(/data-fonts\s*=\s*"([^"]*)"/);
  return m ? m[1].split(/[\s,]+/).filter(Boolean) : LATIN;
}

/* ---- local server: /piece/ = the piece folder, /kit/ = this kit, /fonts/ = the font cache, /file/<token> = one named file ---- */
const MIME = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.gif': 'image/gif', '.avif': 'image/avif', '.ttf': 'font/ttf', '.otf': 'font/otf', '.woff2': 'font/woff2', '.txt': 'text/plain' };
async function serve(pieceDir) {
  const files = new Map();
  const roots = { '/kit/': KIT, '/fonts/': FONT_DIR };
  if (pieceDir) roots['/piece/'] = pieceDir;
  const server = http.createServer((req, res) => {
    const url = decodeURIComponent(req.url.split('?')[0]);
    const send = (file) => fs.readFile(file, (err, buf) => {
      if (err) { res.writeHead(404); res.end('not found'); return; }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(file).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store', 'Access-Control-Allow-Origin': '*' }); res.end(buf);
    });
    if (url === '/favicon.ico') { res.writeHead(204); res.end(); return; }
    if (url === '/fonts/fonts.css') { res.writeHead(200, { 'Content-Type': 'text/css' }); res.end(fontsCss()); return; }
    if (url.startsWith('/file/')) { const f = files.get(url.slice(6)); return f ? send(f) : (res.writeHead(404), res.end()); }
    for (const [prefix, root] of Object.entries(roots)) {
      if (!url.startsWith(prefix)) continue;
      const file = path.join(root, url.slice(prefix.length));
      if (!file.startsWith(root)) break;
      return send(file);
    }
    res.writeHead(404); res.end('not found');
  });
  const base = parseInt(process.env.PRINT_PORT || '0', 10);
  const ports = base ? Array.from({ length: 20 }, (_, i) => base + i) : [0];
  for (const p of ports) {
    const ok = await new Promise((res) => { server.once('error', () => res(false)); server.listen(p, '127.0.0.1', () => res(true)); });
    if (ok) break;
  }
  if (!server.listening) fail(`no free port from ${base} to ${base + 19}`);
  const port = server.address().port;
  return { url: `http://127.0.0.1:${port}`, close: () => new Promise((r) => server.close(r)),
    file: (abs) => { const t = crypto.randomBytes(8).toString('hex') + path.extname(abs); files.set(t, path.resolve(abs)); return `/file/${t}`; } };
}

// Run fn(page, server) on the blank ops page.
async function withOps(fn) {
  const srv = await serve(null), br = await browser();
  try {
    const page = await br.newPage({ viewport: { width: 800, height: 600 }, deviceScaleFactor: 1 });
    page.on('console', (m) => { if (m.type() === 'error') console.error('page:', m.text()); });
    await page.goto(srv.url + '/kit/lib/ops.html');
    return await fn(page, srv);
  } finally { await br.close(); await srv.close(); }
}
const writeB64 = (file, b64) => { fs.mkdirSync(path.dirname(path.resolve(file)), { recursive: true }); fs.writeFileSync(file, Buffer.from(b64, 'base64')); };

/* ---- new ---- */
function cmdNew(a) {
  const dir = a._[0]; if (!dir) fail('usage: print.mjs new <dir> [--format stamp|pair|block|poster|poster-3x4]');
  const format = a.format || 'stamp', tpl = path.join(KIT, 'template', `${format}.html`);
  if (!fs.existsSync(tpl)) fail(`no template "${format}" (have: ${fs.readdirSync(path.join(KIT, 'template')).filter((f) => f.endsWith('.html')).map((f) => f.replace('.html', '')).join(', ')})`);
  for (const d of ['pic', 'out']) fs.mkdirSync(path.join(dir, d), { recursive: true });
  const dest = path.join(dir, 'piece.html');
  if (fs.existsSync(dest)) fail(`${dest} already exists`);
  fs.copyFileSync(tpl, dest);
  console.log(`made ${dest}\nnext: fetch pictures into ${path.join(dir, 'pic')}/ (source get writes pic/sources.json beside them), edit piece.html, then: node ${path.relative(process.cwd(), path.join(KIT, 'print.mjs'))} render ${dir}`);
}

/* ---- render ---- */
async function cmdRender(a) {
  let target = a._[0]; if (!target) fail('usage: print.mjs render <dir|file.html> [--out f.png] [--scale 2] [--step n | --steps] [--layers]');
  let dir, htmlFile;
  if (fs.statSync(target).isDirectory()) { dir = path.resolve(target); htmlFile = a.html || (fs.existsSync(path.join(dir, 'piece.html')) ? 'piece.html' : fs.readdirSync(dir).find((f) => f.endsWith('.html'))); }
  else { dir = path.dirname(path.resolve(target)); htmlFile = path.basename(target); }
  if (!htmlFile || !fs.existsSync(path.join(dir, htmlFile))) fail(`no piece HTML in ${dir}`);
  const html = fs.readFileSync(path.join(dir, htmlFile), 'utf8');
  await ensureFonts(fontsFor(html));
  const name = path.basename(htmlFile, '.html'), outDir = path.join(dir, 'out');
  fs.mkdirSync(outDir, { recursive: true });
  const scale = parseFloat(a.scale || '2');
  const srv = await serve(dir), br = await browser();
  const made = [];
  try {
    const page = await br.newPage({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: scale });
    const problems = [];
    page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') problems.push(m.text()); });
    page.on('pageerror', (e) => problems.push(String(e)));
    page.on('requestfailed', (r) => problems.push(`request failed: ${r.url()}`));
    page.on('response', (r) => { if (r.status() >= 400) problems.push(`${r.status()} ${r.url()}`); });
    await page.goto(`${srv.url}/piece/${encodeURIComponent(htmlFile)}`, { waitUntil: 'load' });
    await page.waitForFunction(() => document.documentElement.dataset.printReady, null, { timeout: 180000 });
    const el = page.locator('print-canvas').first();
    if (!(await el.count())) fail('the piece has no <print-canvas>');
    const box = await el.boundingBox();
    await page.setViewportSize({ width: Math.ceil(box.x + box.width) + 20, height: Math.ceil(box.y + box.height) + 20 });
    const settle = () => page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
    let opsPage = null;
    const ops = async () => { if (!opsPage) { opsPage = await br.newPage({ viewport: { width: 400, height: 300 }, deviceScaleFactor: 1 }); opsPage.on('console', (m) => { if (m.type() === 'error') problems.push('finish: ' + m.text()); }); await opsPage.goto(srv.url + '/kit/lib/ops.html'); } return opsPage; };
    // One image of the canvas as it stands. If anything visible carries data-finish, the finish is built in three passes:
    // the piece without those elements, those elements alone (the mask), then the material laid in through the mask.
    const shot = async (file, transparent) => {
      await settle();
      const groups = transparent ? [] : await page.evaluate(() => Print.finishGroups());
      if (!groups.length) { await el.screenshot({ path: file, omitBackground: !!transparent, animations: 'disabled' }); made.push(file); return; }
      const tmp = path.join(outDir, '.finish'); fs.mkdirSync(tmp, { recursive: true });
      const base = path.join(tmp, 'base.png');
      await page.evaluate(() => Print.finishMode('base')); await settle(); await el.screenshot({ path: base, animations: 'disabled' });
      const gs = [];
      for (const [i, g] of groups.entries()) {
        const mk = path.join(tmp, `mask-${i}-${g.type}.png`);
        await page.evaluate((t) => Print.finishMode('mask', t), g.type); await settle(); await el.screenshot({ path: mk, omitBackground: true, animations: 'disabled' });
        gs.push({ type: g.type, params: g.params, mask: srv.file(mk) });
      }
      await page.evaluate(() => Print.finishMode(null));
      writeB64(file, await (await ops()).evaluate(([b, g, d]) => Ops.finish(b, g, d), [srv.file(base), gs, scale]));
      made.push(file);
      console.log(`finish   ${groups.map((g) => g.type).join(', ')} applied to ${path.basename(file)}`);
    };
    if (a.steps) {
      const max = await page.evaluate(() => Print.maxStep());
      for (let n = 0; n <= max; n++) { await page.evaluate((k) => Print.setStep(k), n); await shot(path.join(outDir, `${name}-step-${n}.png`)); }
      await page.evaluate(() => Print.setStep(null));
    }
    if (a.layers) {
      const layers = await page.evaluate(() => Print.layers());
      await page.evaluate(() => { document.documentElement.style.background = 'transparent'; document.body.style.background = 'transparent'; });
      for (const l of ['ground', ...layers]) { await page.evaluate((k) => Print.showLayer(k), l); await shot(path.join(outDir, 'layers', `${name}-${l}.png`), true); }
      await page.evaluate(() => { Print.showLayer(null); document.body.style.background = ''; document.documentElement.style.background = ''; });
    }
    if (a.step !== undefined) await page.evaluate((k) => Print.setStep(k), parseInt(a.step, 10));
    const out = a.out ? path.resolve(a.out) : path.join(outDir, a.step !== undefined ? `${name}-step-${a.step}.png` : `${name}.png`);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await shot(out);
    const audit = await page.evaluate(() => (window.Print && Print.audit ? Print.audit() : []));
    for (const line of audit) console.log(line);
    for (const p of [...new Set(problems)]) console.log(`PROBLEM ${p}`);
    console.log(`rendered ${path.relative(process.cwd(), out)} (${Math.round(box.width * scale)} x ${Math.round(box.height * scale)})`);
    // the phone-size copy
    const pw = Math.round(box.width * PHONE), phone = out.replace(/\.png$/, '-phone.png');
    writeB64(phone, await (await ops()).evaluate(([u, w]) => Ops.resize(u, w), [srv.file(out), pw]));
    console.log(`phone    ${path.relative(process.cwd(), phone)} (${pw} px wide: look at this one too)`);
    if (a.jpg) { const jpg = out.replace(/\.png$/, '.jpg'); writeB64(jpg, await (await ops()).evaluate(([u, w]) => Ops.resize(u, w, 'image/jpeg', 0.93), [srv.file(out), Math.round(box.width * scale)])); console.log(`jpg      ${path.relative(process.cwd(), jpg)}`); }
  } finally { await br.close(); await srv.close(); }
}

/* ---- plate, sheet, phone ---- */
async function cmdPlate(a) {
  const src = a._[0]; if (!src || !a.out) fail('usage: print.mjs plate <scan> --out pic/x.png [--mode lift|cut|keep] [--rotate 90|180|270] [--box x,y,w,h] [--max 2400] [--white 0.9] [--black 0.3] [--density 1] [--chroma 1] [--mono] [--trim]');
  if (!fs.existsSync(src)) fail(`no such file: ${src}`);
  const o = { mode: a.mode || 'lift', max: parseInt(a.max || '2400', 10), white: a.white ? parseFloat(a.white) : undefined, density: a.density ? parseFloat(a.density) : 1,
    chroma: a.chroma ? parseFloat(a.chroma) : 1, black: a.black ? parseFloat(a.black) : 0, rotate: a.rotate ? parseInt(a.rotate, 10) : 0, mono: !!a.mono, trim: !!a.trim, tol: a.tol ? parseFloat(a.tol) : undefined, box: a.box ? a.box.split(',').map(parseFloat) : null };
  const r = await withOps((page, srv) => page.evaluate(([u, oo]) => Ops.plate(u, oo), [srv.file(src), o]));
  writeB64(a.out, r.b64);
  console.log(`plate ${a.out} (${r.w} x ${r.h}, ${o.mode}${r.paper ? `, its paper was rgb(${r.paper.map(Math.round).join(',')})` : ''}${o.trim ? `, trimmed to ${r.box.join(',')}` : ''})`);
}
async function cmdSheet(a) {
  if (!a._.length || !a.out) fail('usage: print.mjs sheet <image>... --out sheet.jpg [--cols 4] [--width 420] [--no-labels]');
  const b64 = await withOps((page, srv) => page.evaluate(([items, o]) => Ops.sheet(items, o),
    [a._.map((f) => ({ url: srv.file(f), label: path.basename(f).replace(/\.[a-z]+$/i, '') })), { cols: parseInt(a.cols || '4', 10), width: parseInt(a.width || '420', 10), labels: !a['no-labels'], bg: a.bg }]));
  writeB64(a.out, b64); console.log(`sheet ${a.out} (${a._.length} images)`);
}
async function cmdGrid(a) {
  const src = a._[0]; if (!src) fail('usage: print.mjs grid <image> [--out f.jpg] [--box x,y,w,h] [--rotate 90|180|270] [--n 10] [--width 1400]');
  const out = a.out || src.replace(/\.(png|jpe?g)$/i, a.box ? '-grid-zoom.jpg' : '-grid.jpg');
  const r = await withOps((page, srv) => page.evaluate(([u, o]) => Ops.grid(u, o), [srv.file(src), { n: parseInt(a.n || '10', 10), width: parseInt(a.width || '1400', 10), box: a.box ? a.box.split(',').map(parseFloat) : null, rotate: a.rotate ? parseInt(a.rotate, 10) : 0 }]));
  writeB64(out, r.b64); console.log(`grid ${out} (the picture is ${r.w} x ${r.h}; the labels are fractions of the whole picture: read a point as "x y" for data-focus, a region as x,y,w,h for --box. For a small detail, run grid again with --box round it.)`);
}
async function cmdErase(a) {
  const src = a._[0]; if (!src || (!a.box && !a.poly)) fail('usage: print.mjs erase <plate.png> [--box "x,y,w,h;x,y,w,h"] [--poly "x,y x,y x,y;x,y x,y x,y"] [--out f.png] [--feather 0.006]   (fractions of the image, read off grid)');
  const boxes = (a.box || '').split(';').map((s) => s.split(',').map(parseFloat)).filter((v) => v.length === 4 && v.every((n) => !isNaN(n)));
  const polys = (a.poly || '').split(';').map((s) => s.trim().split(/\s+/).map((pt) => pt.split(',').map(parseFloat))).filter((p) => p.length >= 3 && p.every((pt) => pt.length === 2 && pt.every((n) => !isNaN(n))));
  if (!boxes.length && !polys.length) fail('give --box x,y,w,h (several separated by ;) or --poly "x,y x,y x,y" (three or more points; several polygons separated by ;)');
  const out = a.out || src;
  const r = await withOps((page, srv) => page.evaluate(([u, bx, pl, f]) => Ops.erase(u, bx, pl, f), [srv.file(src), boxes, polys, a.feather ? parseFloat(a.feather) : undefined]));
  writeB64(out, r.b64); console.log(`erased ${boxes.length + polys.length} region(s) to paper in ${out}`);
}
async function cmdPalette(a) {
  const src = a._[0]; if (!src) fail('usage: print.mjs palette <image> [--k 6] [--box x,y,w,h]');
  const cols = await withOps((page, srv) => page.evaluate(([u, o]) => Ops.palette(u, o), [srv.file(src), { k: parseInt(a.k || '6', 10), box: a.box ? a.box.split(',').map(parseFloat) : null }]));
  console.log('the picture\'s colours, most chromatic first (paper-white left out):');
  for (const c of cols) console.log(`  ${c.hex}  oklch(${c.L.toFixed(3)} ${c.C.toFixed(3)} ${c.h.toFixed(0)})  ${(c.share * 100).toFixed(0)}% of the art`);
}
async function cmdPhone(a) {
  const src = a._[0]; if (!src) fail('usage: print.mjs phone <image> [--out f.png] [--width 780]');
  const out = a.out || src.replace(/\.(png|jpe?g)$/i, '-phone.png');
  const b64 = await withOps(async (page, srv) => { const u = srv.file(src); const [w] = await page.evaluate((x) => Ops.size(x), u); return page.evaluate(([x, ww]) => Ops.resize(x, ww), [u, a.width ? parseInt(a.width, 10) : Math.round((w / (w > 1500 ? 2 : 1)) * PHONE)]); });
  writeB64(out, b64); console.log(`phone ${out}`);
}

/* ---- refs and the blind check ---- */
const REFS = readJSON(path.join(KIT, 'refs.json'));
async function ensureRefs(out = REF_DIR) {
  fs.mkdirSync(out, { recursive: true });
  const all = [];
  for (const post of REFS.posts) {
    const names = Array.from({ length: post.count }, (_, i) => `${post.name}-${String(i + 1).padStart(2, '0')}`);
    all.push(...names);
    if (names.every((n) => fs.existsSync(path.join(out, n + '.jpg')))) continue;
    const r = await fetch(`https://cdn.syndication.twimg.com/tweet-result?id=${post.id}&lang=en&token=a`, { headers: { 'User-Agent': UA } });
    if (!r.ok) { console.error(`refs: could not read post ${post.id} (${r.status}); skipping ${post.name}`); continue; }
    const media = ((await r.json()).mediaDetails || []).map((m) => m.media_url_https);
    for (let i = 0; i < media.length && i < names.length; i++) {
      const dest = path.join(out, names[i] + '.jpg');
      if (!fs.existsSync(dest)) { try { await fetchTo(media[i] + '?name=large', dest); } catch (e) { console.error(`refs: ${names[i]}: ${e.message}`); } }
    }
  }
  return all.filter((n) => fs.existsSync(path.join(out, n + '.jpg')));
}
async function cmdRefs(a) {
  const out = a.out ? path.resolve(a.out) : REF_DIR, have = await ensureRefs(out);
  if (!have.length) fail('no references could be downloaded (X may have changed its endpoint). The skills still work; the check will only have your own pieces.');
  for (const post of REFS.posts) {
    const files = have.filter((n) => n.startsWith(post.name)).map((n) => path.join(out, n + '.jpg'));
    if (!files.length) continue;
    const sheet = path.join(out, `sheet-${post.name}.jpg`);
    if (!fs.existsSync(sheet)) await cmdSheet({ _: files, out: sheet, cols: '5', width: '380' });
  }
  console.log(`references: ${have.length} images in ${out}\nroutes: ${Object.entries(REFS.routes).map(([k, v]) => `${k} (${v.join(', ')})`).join('; ')}`);
}
async function cmdCheck(a) {
  if (!a._.length) fail('usage: print.mjs check <piece.png>... --route botanical [--refs stamps-04,stamps-14] [--n 3] [--out <dir>] [--width 1080]');
  const have = await ensureRefs();
  let refs = a.refs ? a.refs.split(',') : (REFS.routes[a.route] || []);
  refs = refs.filter((n) => have.includes(n));
  if (a.n) refs = refs.slice(0, parseInt(a.n, 10));
  if (!refs.length) console.error('check: no references available for this route; the folder will hold only your pieces');
  const id = crypto.randomBytes(4).toString('hex');
  const out = path.resolve(a.out || path.join(path.dirname(a._[0]), `blind-${id}`));
  fs.mkdirSync(path.join(out, 'phone'), { recursive: true });
  const items = [...a._.map((f) => ({ file: path.resolve(f), who: 'ours' })), ...refs.map((n) => ({ file: path.join(REF_DIR, n + '.jpg'), who: n }))];
  // shuffle with a seed from the id so the order is random but the key can be rebuilt
  let s = parseInt(id, 16); const rnd = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
  for (let i = items.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [items[i], items[j]] = [items[j], items[i]]; }
  const width = parseInt(a.width || '1080', 10), key = {};
  await withOps(async (page, srv) => {
    for (let i = 0; i < items.length; i++) {
      const letter = String.fromCharCode(97 + i), u = srv.file(items[i].file);
      // every image goes through the same resize and the same JPEG encoder, so file type and sharpness give nothing away
      writeB64(path.join(out, `${letter}.jpg`), await page.evaluate(([x, w]) => Ops.resize(x, w, 'image/jpeg', 0.9), [u, width]));
      writeB64(path.join(out, 'phone', `${letter}.jpg`), await page.evaluate(([x, w]) => Ops.resize(x, w, 'image/jpeg', 0.9), [u, Math.round(width * PHONE)]));
      key[letter] = items[i].who === 'ours' ? `ours: ${items[i].file}` : items[i].who;
    }
    const tiles = items.map((_, i) => ({ url: srv.file(path.join(out, `${String.fromCharCode(97 + i)}.jpg`)), label: String.fromCharCode(97 + i) }));
    writeB64(path.join(out, 'sheet.jpg'), await page.evaluate(([t, o]) => Ops.sheet(t, o), [tiles, { cols: Math.min(4, tiles.length), width: 520 }]));
  });
  // the key lives nowhere near the folder a critic is pointed at
  const keyFile = a.key ? path.resolve(a.key) : path.join(CACHE, 'keys', `${path.basename(out)}-${id}.json`);
  fs.mkdirSync(path.dirname(keyFile), { recursive: true });
  fs.writeFileSync(keyFile, JSON.stringify(key, null, 1) + '\n');
  console.log(`blind folder: ${out}\n  ${items.length} images a.jpg..${String.fromCharCode(96 + items.length)}.jpg at ${width} px, phone/ at ${Math.round(width * PHONE)} px, sheet.jpg\nkey (keep it from the critic): ${keyFile}`);
}

function cmdSource(argv) {
  const r = spawnSync(process.execPath, [path.join(KIT, 'source.mjs'), ...argv], { stdio: 'inherit' });
  process.exit(r.status ?? 1);
}

const [cmd, ...rest] = process.argv.slice(2);
if (cmd === 'source') cmdSource(rest);          // its own flags: hand the arguments over untouched
const a = parse(rest, ['steps', 'layers', 'jpg', 'mono', 'trim', 'no-labels']);
if (cmd === 'new') cmdNew(a);
else if (cmd === 'fonts') { const keys = a._.length ? a._ : LATIN; await ensureFonts(keys); console.log(`fonts ready in ${FONT_DIR}: ${keys.join(', ')}`); }
else if (cmd === 'render') await cmdRender(a);
else if (cmd === 'plate') await cmdPlate(a);
else if (cmd === 'sheet') await cmdSheet(a);
else if (cmd === 'phone') await cmdPhone(a);
else if (cmd === 'grid') await cmdGrid(a);
else if (cmd === 'palette') await cmdPalette(a);
else if (cmd === 'erase') await cmdErase(a);
else if (cmd === 'refs') await cmdRefs(a);
else if (cmd === 'check') await cmdCheck(a);
else { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('*/')[0].replace(/^#!.*\n\/\* ?/, '')); process.exit(cmd ? 1 : 0); }
