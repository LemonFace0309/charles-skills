/* Polka dots: dot fields in code, drawn as flat SVG discs over the sheet. Load it after print.js:

     <script src="/kit/lib/print.js"></script>
     <script src="dots.js"></script>
     <script>Print.extend(() => Dots.shape({ ... }));</script>      one carrier a sheet: shape, ring or skin

   One seeded random stream a sheet (seed), so the same page renders the same dots every time. Sizes are CSS px on the
   canvas. Colours are the CSS variables of dots.css, by name (yellow, pink, sky, orange, lilac, white).

   The three carriers (each returns its dots; each waits for the page's fonts itself):

     Dots.shape({ text: '12', family: 'Archivo', weight: 900, stretch: 75, box: [x, y, w, h],
                  r: 11.5, gap: 0.08, strung: 2, band: 56, field: 66, edge: 60, keep: '.small', palette, seed })
        A numeral, a short word or a silhouette DRAWN BY DOTS of one size on the dark sheet: the first `strung` rows are
        strung along its outline like beads, evenly, and the inside is packed in rows that follow them; round it the
        same dots lie scattered `field` px apart (0: none), kept `band` px clear of the shape, `edge` px clear of the
        sheet's edge and out of every row a `keep` element's type stands on. In place of text: mask (a Uint8Array,
        1 = shape) or image (a picture whose opaque pixels are the shape). Warns when part of the shape is too
        thin for two rows of dots (the share is also written to <html data-dots-thin>).
     Dots.ring({ type: '.stack > *', clear: 30, rIn: 31, rOut: 12, fall: 0.05, gap: 0.42,
                 close: 80, edge: 28, keep: '.small', palette, seed })
        Dots in rows ROUND a block of display type, following its outline: radius rIn next to the type, falling by
        `fall` px a px to rOut by the sheet's edge, a dot's edge never nearer than `clear` to a letter. Every line is
        its own element holding one line of text (the children of a turned .stack); gaps between lines narrower
        than twice `close` are closed, so no dot sits inside the block. `hull` (optional) wraps the elements it
        names in one convex hull first, for lines that lean apart.
     Dots.skin({ photo: '#photo', egg: { cx, cy, rx, ry, taper: 0.2 }, on: { x, y, rx }, bare: [[x, y, w, h, margin], ...],
                 lift: { box: [x, y, w, h], tint: 'lilac' }, lips: { box: [x, y, w, h], tint: 'pink' },
                 sizes: [[7, 0.32], [10.5, 0.33], [15, 0.25], [21, 0.10]], gap: 0.6, inset: 8, palette, seed })
        A face cut to an egg and its skin packed with dots of several sizes. `egg` is the egg on the sheet; `on` is the
        same egg on the picture (its centre and half-width, as fractions of the picture's width and height, read off
        `print.mjs grid`); `bare` are the features that stay clear (boxes in the same fractions, each with a margin in
        px on the sheet); `lift` shows one feature again in a rectangle in another tint; `lips` tints the lips of a
        colour photograph (the pixels in the box whose red stands clear of their green).

   The parts they are made of, for a carrier of your own:

     Dots.rng(seed)                            a seeded random() (mulberry32)
     Dots.scatter(w, h, rand, {d, ok, tries, pair, fixed})   points no closer than their spacing: d(x, y) is the
                                               spacing at a point, ok(x, y) says where a point may go, two points keep
                                               pair(d1, d2) apart (max by default)
     Dots.rows(w, h, rand, {at, gap, n, fixed}) dots packed in rows: at(x, y) gives {t, r} for a candidate (null: none
                                               there); candidates are taken in order of t, and two dots keep
                                               r1 + r2 + gap(r1 + r2) apart. With t the distance from a shape's edge
                                               the first row hugs the edge and each later row follows the one before
     Dots.beads(depth, w, h, r, space, level, fixed)   one row strung evenly along the line `level` px inside a shape
     Dots.edt(on, w, h)                        the distance from every pixel to the nearest pixel of a mask
     Dots.block(on, w, h, k)                   a mask closed over gaps narrower than 2k, its holes filled
     Dots.ink(elements, w, h)                  the ink of one-line text elements as a mask (each drawn at its own
                                               font, centre and turn; font-stretch must be a named step: 50, 62.5, 75,
                                               87.5, 100, 112.5, 125 or 150%)
     Dots.textMask(w, h, {text, family, weight, stretch, box})   a word as large as fits a box, centred in it
     Dots.imageMask(src, w, h, box)            a picture's opaque pixels, fitted in a box
     Dots.clear(elements, pad)                 clear(x, y): false on any row a line of those elements stands on
     Dots.paint(pts, rand, weights, near)      a colour for each dot, never one a dot within `near` px already has
     Dots.unclump(pts, rand, weights)          repaints a dot that touches one of its own colour
     Dots.layer(), Dots.draw(svg, pts)         the SVG layer (under the sheet's grain) and the discs on it
   <html data-dots-mask="1"> shows the mask a carrier worked from in red, to check it against the type. */
const Dots = (() => {
  const css = (name) => (typeof getComputedStyle === 'undefined' ? name : getComputedStyle(document.documentElement).getPropertyValue('--' + name).trim() || name);
  const STEP = { 50: 'ultra-condensed', 62.5: 'extra-condensed', 75: 'condensed', 87.5: 'semi-condensed', 100: 'normal', 112.5: 'semi-expanded', 125: 'expanded', 150: 'extra-expanded' };
  const stepOf = (v) => STEP[Object.keys(STEP).map(Number).reduce((a, b) => (Math.abs(b - v) < Math.abs(a - v) ? b : a))];
  const all = (sel) => (!sel ? [] : typeof sel === 'string' ? [...document.querySelectorAll(sel)] : sel instanceof Element ? [sel] : [...sel]);
  function rng(seed) {
    let a = seed >>> 0;
    return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  }
  // the sheet: the print-canvas and its size. It is sized here because a style's script runs before the kit sizes it.
  function sheet() {
    const el = document.querySelector('print-canvas'), w = parseFloat(el.getAttribute('w') || 1080), h = parseFloat(el.getAttribute('h') || 1350);
    el.style.width = w + 'px'; el.style.height = h + 'px';
    return { el, w, h };
  }
  // the page's faces, loaded before anything is measured or drawn on a canvas (a canvas falls back silently)
  let fontsIn = null;
  function ready(extra = []) {
    fontsIn = fontsIn || new Promise((res) => { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/fonts/fonts.css'; l.onload = res; l.onerror = res; document.head.appendChild(l); });
    return fontsIn.then(async () => {
      const used = new Set(extra);
      document.querySelectorAll('print-canvas *').forEach((e) => { const s = getComputedStyle(e); used.add(`${s.fontStyle} ${s.fontWeight} ${stepOf(parseFloat(s.fontStretch))} 40px ${s.fontFamily}`); });
      await Promise.all([...used].map((f) => document.fonts.load(f, 'Hg09!').catch(() => {})));
      await document.fonts.ready;
    });
  }

  /* ---- placing ---- */
  function scatter(w, h, rand, { d, ok = () => true, tries = 40000, fixed = [], pair = Math.max }) {
    const pts = [], cell = 12, cols = Math.ceil(w / cell), rows = Math.ceil(h / cell), grid = new Map();
    let dmax = 0;
    const add = (p) => { pts.push(p); dmax = Math.max(dmax, p.d); const k = Math.floor(p.y / cell) * cols + Math.floor(p.x / cell);
      (grid.get(k) || grid.set(k, []).get(k)).push(p); };
    for (const p of fixed) add({ ...p, d: p.d ?? d(p.x, p.y), fixed: true });
    for (let i = 0; i < tries; i++) {
      const x = rand() * w, y = rand() * h;
      if (!ok(x, y)) continue;
      const dp = d(x, y); if (!(dp > 0)) continue;
      const reach = Math.ceil(Math.max(dp, dmax) / cell), cx = Math.floor(x / cell), cy = Math.floor(y / cell);
      let free = true;
      for (let gy = Math.max(0, cy - reach); free && gy <= Math.min(rows - 1, cy + reach); gy++)
        for (let gx = Math.max(0, cx - reach); free && gx <= Math.min(cols - 1, cx + reach); gx++) {
          const list = grid.get(gy * cols + gx); if (!list) continue;
          for (const q of list) { const m = pair(dp, q.d); if ((q.x - x) ** 2 + (q.y - y) ** 2 < m * m) { free = false; break; } }
        }
      if (free) add({ x, y, d: dp });
    }
    return pts.filter((p) => !p.fixed);
  }
  function rows(w, h, rand, { at, gap, n = 90000, fixed = [] }) {
    const c = [];
    for (let i = 0; i < n; i++) { const x = rand() * w, y = rand() * h, a = at(x, y); if (a) c.push({ x, y, t: a.t, r: a.r }); }
    c.sort((a, b) => a.t - b.t);
    const cell = 24, cols = Math.ceil(w / cell), nrows = Math.ceil(h / cell), grid = new Map(), out = [];
    let rmax = 0;
    const keep = (p) => { rmax = Math.max(rmax, p.r); const k = Math.floor(p.y / cell) * cols + Math.floor(p.x / cell); (grid.get(k) || grid.set(k, []).get(k)).push(p); };
    for (const p of fixed) keep(p);
    for (const p of c) {
      const reach = Math.ceil((p.r + rmax + gap(p.r + rmax)) / cell), cx = Math.floor(p.x / cell), cy = Math.floor(p.y / cell);
      let free = true;
      for (let gy = Math.max(0, cy - reach); free && gy <= Math.min(nrows - 1, cy + reach); gy++)
        for (let gx = Math.max(0, cx - reach); free && gx <= Math.min(cols - 1, cx + reach); gx++) {
          const list = grid.get(gy * cols + gx); if (!list) continue;
          for (const q of list) { const m = p.r + q.r + gap(p.r + q.r); if ((q.x - p.x) ** 2 + (q.y - p.y) ** 2 < m * m) { free = false; break; } }
        }
      if (!free) continue;
      out.push(p); keep(p);
    }
    return out;
  }
  /* One row strung evenly along the line `level` px inside a shape (depth = Dots.edt of the shape's outside), centres
     `space` apart. Each closed run is walked twice: once to count its beads and the gap left where it closes, then
     again with the spacing that shares that gap out, so no run ends on a hole or a crowded pair. */
  function beads(depth, w, h, r, space, level, fixed = []) {
    const on = new Uint8Array(w * h), seeds = [];
    for (let i = 0; i < w * h; i++) if (depth[i] >= level && depth[i] < level + 1.5) { on[i] = 1; seeds.push(i); }
    const done = fixed.map((p) => [p.x, p.y]), out = [];
    const far = (x, y, list, s, from = 0) => { for (let i = from; i < list.length; i++) if ((list[i][0] - x) ** 2 + (list[i][1] - y) ** 2 < s * s) return false; return true; };
    const walk = (sx, sy, s) => {
      const run = [[sx, sy]]; let px = sx, py = sy, dx = 1, dy = 0; const R = Math.ceil(s + 2);
      for (let guard = 0; guard < 6000; guard++) {
        let best = null, score = -Infinity;
        for (let y = Math.max(0, Math.floor(py - R)); y <= Math.min(h - 1, Math.ceil(py + R)); y++)
          for (let x = Math.max(0, Math.floor(px - R)); x <= Math.min(w - 1, Math.ceil(px + R)); x++) {
            if (!on[y * w + x]) continue;
            const d = Math.hypot(x - px, y - py); if (d < s || d >= s + 1.5) continue;
            const sc = ((x - px) * dx + (y - py) * dy) / d;
            if (sc > score && far(x, y, run, s - 0.75) && far(x, y, done, s - 0.75)) { score = sc; best = [x, y]; }
          }
        if (!best) break;
        dx = (best[0] - px) / s; dy = (best[1] - py) / s; px = best[0]; py = best[1]; run.push(best);
      }
      return run;
    };
    for (const i of seeds) {
      const sx = i % w, sy = (i / w) | 0;
      if (!far(sx, sy, done, space - 0.75)) continue;
      let run = walk(sx, sy, space);
      if (run.length > 3) {                                         // share the closing gap out and walk it again
        const e = Math.hypot(run[run.length - 1][0] - sx, run[run.length - 1][1] - sy);
        if (e > space && e < 2 * space) { const again = walk(sx, sy, ((run.length - 1) * space + e) / run.length); if (again.length === run.length) run = again; }
      }
      for (const [x, y] of run) { done.push([x, y]); out.push({ x, y, r, t: 0 }); }
    }
    return out;
  }
  function edt(on, w, h) {                       // Felzenszwalb and Huttenlocher's exact distance transform
    const INF = 1e20, n = Math.max(w, h), f = new Float64Array(n), v = new Int32Array(n), z = new Float64Array(n + 1);
    const g = new Float64Array(w * h); for (let i = 0; i < w * h; i++) g[i] = on[i] ? 0 : INF;
    const pass = (len, base, step) => {
      for (let q = 0; q < len; q++) f[q] = g[base + q * step];
      let k = 0; v[0] = 0; z[0] = -INF; z[1] = INF;
      for (let q = 1; q < len; q++) {
        let s = ((f[q] + q * q) - (f[v[k]] + v[k] * v[k])) / (2 * q - 2 * v[k]);
        while (s <= z[k]) { k--; s = ((f[q] + q * q) - (f[v[k]] + v[k] * v[k])) / (2 * q - 2 * v[k]); }
        k++; v[k] = q; z[k] = s; z[k + 1] = INF;
      }
      k = 0;
      for (let q = 0; q < len; q++) { while (z[k + 1] < q) k++; g[base + q * step] = (q - v[k]) ** 2 + f[v[k]]; }
    };
    for (let x = 0; x < w; x++) pass(h, x, w);
    for (let y = 0; y < h; y++) pass(w, y * w, 1);
    for (let i = 0; i < w * h; i++) g[i] = Math.sqrt(g[i]);
    return g;
  }
  function block(on, w, h, k) {
    const d1 = edt(on, w, h), out = new Uint8Array(w * h);
    for (let i = 0; i < w * h; i++) out[i] = d1[i] > k ? 1 : 0;            // outside the shape grown by k
    const d2 = edt(out, w, h), b = new Uint8Array(w * h);
    for (let i = 0; i < w * h; i++) b[i] = d2[i] > k ? 1 : 0;              // grown, then shrunk back: closed
    const seen = new Uint8Array(w * h), st = [];                           // fill what the sheet's edge can't reach
    for (let x = 0; x < w; x++) st.push(x, (h - 1) * w + x);
    for (let y = 0; y < h; y++) st.push(y * w, y * w + w - 1);
    while (st.length) { const i = st.pop(); if (seen[i] || b[i]) continue; seen[i] = 1; const x = i % w;
      if (x > 0) st.push(i - 1); if (x < w - 1) st.push(i + 1); if (i >= w) st.push(i - w); if (i < w * (h - 1)) st.push(i + w); }
    for (let i = 0; i < w * h; i++) if (!seen[i]) b[i] = 1;
    return b;
  }
  const invert = (m) => { const o = new Uint8Array(m.length); for (let i = 0; i < m.length; i++) o[i] = m[i] ? 0 : 1; return o; };

  /* ---- masks ---- */
  const board = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d', { willReadFrequently: true })]; };
  const bits = (g, w, h) => { const a = g.getImageData(0, 0, w, h).data, m = new Uint8Array(w * h); for (let i = 0; i < w * h; i++) m[i] = a[i * 4 + 3] > 127 ? 1 : 0; return m; };
  // an element's turn on the sheet: its own and every holder's (a line inside a turned .stack)
  const turnOf = (el) => { let a = 0; for (let e = el; e && e.tagName !== 'PRINT-CANVAS'; e = e.parentElement) { const t = getComputedStyle(e).transform, m = t && t.match(/matrix\(([^)]+)\)/); if (m) { const [p, q] = m[1].split(',').map(parseFloat); a += Math.atan2(q, p); } } return a; };
  function ink(els, w, h) {
    const [, g] = board(w, h), host = sheet().el.getBoundingClientRect(), z = host.width / w;
    g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
    for (const el of all(els)) {
      const s = getComputedStyle(el), b = el.getBoundingClientRect();
      const text = s.textTransform === 'uppercase' ? el.textContent.toUpperCase() : el.textContent;
      g.font = `${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; g.fontStretch = stepOf(parseFloat(s.fontStretch)); g.fontKerning = 'normal';
      g.letterSpacing = s.letterSpacing === 'normal' ? '0px' : s.letterSpacing;
      const m = g.measureText(text);
      g.save(); g.translate((b.left + b.width / 2 - host.left) / z, (b.top + b.height / 2 - host.top) / z); g.rotate(turnOf(el));
      g.fillText(text, 0, (m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2); g.restore();   // a one-line box centres its font's ascent and descent
    }
    return bits(g, w, h);
  }
  function textMask(w, h, { text, family = 'Archivo', weight = 900, stretch = 100, style = 'normal', box }) {
    const [, g] = board(w, h), [bx, by, bw, bh] = box, set = (size) => { g.font = `${style} ${weight} ${size}px "${family}"`; g.fontStretch = stepOf(stretch); g.fontKerning = 'normal'; return g.measureText(text); };
    let m = set(400);
    const size = 400 * Math.min(bw / (m.actualBoundingBoxLeft + m.actualBoundingBoxRight), bh / (m.actualBoundingBoxAscent + m.actualBoundingBoxDescent));
    m = set(size);
    g.fillStyle = '#fff'; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
    g.fillText(text, bx + bw / 2 - (m.actualBoundingBoxRight - m.actualBoundingBoxLeft) / 2, by + bh / 2 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
    return { mask: bits(g, w, h), size };
  }
  async function imageMask(src, w, h, box = [0, 0, w, h]) {
    const im = new Image(); im.src = src; await im.decode();
    const [, g] = board(w, h), k = Math.min(box[2] / im.naturalWidth, box[3] / im.naturalHeight), iw = im.naturalWidth * k, ih = im.naturalHeight * k;
    g.drawImage(im, box[0] + (box[2] - iw) / 2, box[1] + (box[3] - ih) / 2, iw, ih);
    return bits(g, w, h);
  }
  // the rows small type stands on: clear(x, y) is false on them, edge to edge (a dot level with a line reads as a bullet)
  function clear(els, pad = 52) {
    const { el, w } = sheet(), t0 = el.getBoundingClientRect(), z = t0.width / w, bands = [];
    for (const e of all(els)) { const range = document.createRange(); range.selectNodeContents(e);
      for (const b of range.getClientRects()) bands.push([(b.top - t0.top) / z - pad, (b.bottom - t0.top) / z + pad]); }
    return (x, y) => bands.every(([a, b]) => y < a || y > b);
  }
  function hullInto(mask, w, h, from) {             // fills the convex hull of a mask's pixels into another mask
    const pts = []; for (let y = 0; y < h; y += 2) for (let x = 0; x < w; x += 2) if (from[y * w + x]) pts.push([x, y]);
    if (pts.length < 3) return;
    pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), lo = [], up = [];
    for (const q of pts) { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of pts.reverse()) { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
    const [, g] = board(w, h); g.fillStyle = '#fff'; g.beginPath();
    lo.slice(0, -1).concat(up.slice(0, -1)).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill();
    const f = bits(g, w, h); for (let i = 0; i < w * h; i++) if (f[i]) mask[i] = 1;
  }
  function showMask(mask, w, h) {
    if (!document.documentElement.dataset.dotsMask) return;
    const [c, g] = board(w, h), d = g.createImageData(w, h);
    for (let i = 0; i < w * h; i++) if (mask[i]) { d.data[i * 4] = 255; d.data[i * 4 + 3] = 120; }
    g.putImageData(d, 0, 0); Object.assign(c.style, { position: 'absolute', left: 0, top: 0, width: w + 'px', height: h + 'px' }); sheet().el.appendChild(c);
  }

  /* ---- colour and drawing ---- */
  function paint(pts, rand, weights, near) {
    const names = Object.keys(weights), total = names.reduce((s, n) => s + weights[n], 0);
    const one = () => { let t = rand() * total; for (const k of names) { t -= weights[k]; if (t <= 0) return k; } return names[0]; };
    pts.forEach((p, i) => {
      const used = new Set(); for (let j = 0; j < i; j++) { const q = pts[j]; if ((q.x - p.x) ** 2 + (q.y - p.y) ** 2 < near * near) used.add(q.c); }
      let c = one(); for (let k = 0; k < 12 && used.has(c); k++) c = one();
      p.c = c; p.fill = css(c);
    });
    return pts;
  }
  function unclump(pts, rand, weights) {           // no two touching dots one colour: they read as one blob on a phone
    const names = Object.keys(weights), cell = 64, grid = new Map(), key = (p) => `${Math.floor(p.x / cell)},${Math.floor(p.y / cell)}`;
    for (const p of pts) (grid.get(key(p)) || grid.set(key(p), []).get(key(p))).push(p);
    const nearOf = (p) => { const out = [], cx = Math.floor(p.x / cell), cy = Math.floor(p.y / cell);
      for (let y = cy - 1; y <= cy + 1; y++) for (let x = cx - 1; x <= cx + 1; x++) for (const q of grid.get(`${x},${y}`) || []) if (q !== p && Math.hypot(q.x - p.x, q.y - p.y) < p.r + q.r + 10) out.push(q);
      return out; };
    for (let pass = 0; pass < 3; pass++) for (const p of pts) {
      const near = nearOf(p); if (!near.some((q) => q.c === p.c)) continue;
      const free = names.filter((n) => !near.some((q) => q.c === n));
      if (free.length) { p.c = free[Math.floor(rand() * free.length)]; p.fill = css(p.c); }
    }
    return pts;
  }
  const NS = 'http://www.w3.org/2000/svg';
  function layer(before) {
    const { el, w, h } = sheet(), s = document.createElementNS(NS, 'svg');
    s.setAttribute('class', 'dots'); s.setAttribute('width', w); s.setAttribute('height', h); s.setAttribute('viewBox', `0 0 ${w} ${h}`);
    el.insertBefore(s, (before && all(before)[0]) || el.querySelector(':scope > print-grain')); return s;
  }
  function draw(svg, pts) {
    for (const p of pts) { const e = document.createElementNS(NS, 'circle'); e.setAttribute('cx', p.x.toFixed(2)); e.setAttribute('cy', p.y.toFixed(2)); e.setAttribute('r', p.r.toFixed(2)); e.setAttribute('fill', p.fill); svg.appendChild(e); }
    return pts;
  }
  const PALETTE = { yellow: 1, pink: 1, sky: 1, orange: 0.8, lilac: 0.6 };

  /* ---- the carriers ---- */
  // the dots of a SHAPE, from its mask alone (no page needed): the strung rows, the packed inside, the field round it
  function shapeDots(mask, w, h, o, free = () => true) {
    const rand = rng(o.seed || 1), r = o.r || 11.5, space = 2 * r * (1 + (o.gap ?? 0.08)), band = o.band ?? 56, edge = o.edge ?? 60;
    const depth = edt(invert(mask), w, h), away = edt(mask, w, h);      // inside: distance to the edge; outside: distance to the shape
    // how much of the shape is too thin to hold two rows of dots: what is left when a disc as wide as two rows is
    // rolled round inside it. Square corners always lose a little (about 1%); serifs, flags and hairlines lose a lot.
    const need = 2 * (r + 1) + space, core = new Uint8Array(w * h); let area = 0, kept = 0;
    for (let i = 0; i < w * h; i++) core[i] = depth[i] >= need / 2 ? 1 : 0;
    const reach = edt(core, w, h);
    for (let i = 0; i < w * h; i++) if (mask[i]) { area++; if (reach[i] <= need / 2) kept++; }
    const thin = area ? 100 * (1 - kept / area) : 100;
    const strung = [];
    for (let k = 0; k < (o.strung ?? 2); k++) strung.push(...beads(depth, w, h, r, space, r + 1 + k * space, strung));
    const inner = rows(w, h, rand, { gap: (s) => (o.gap ?? 0.08) * s, n: o.n || 160000, fixed: strung, at: (x, y) => {
      const t = depth[Math.floor(y) * w + Math.floor(x)]; return t < r + 1 ? null : { t: t - r + rand() * 0.6, r }; } });
    const field = o.field === 0 ? [] : scatter(w, h, rand, { d: () => o.field || 66, tries: o.tries || 60000,
      ok: (x, y) => x > edge && x < w - edge && y > edge && y < h - edge && free(x, y) && away[Math.floor(y) * w + Math.floor(x)] > band + r })
      .map((p) => ({ x: p.x, y: p.y, r }));
    const pal = o.palette || { white: 1.05, yellow: 1.1, pink: 1, sky: 1, orange: 0.75, lilac: 0.55 };
    const pts = strung.concat(inner, field);
    paint(pts, rand, pal, 40); unclump(pts, rand, pal);
    return { pts, thin, need };
  }
  async function shape(o) {
    const { w, h } = sheet(), family = o.family || 'Archivo', weight = o.weight || 900, stretch = o.stretch || 100;
    await ready([`normal ${weight} ${stepOf(stretch)} 40px "${family}"`]);
    const mask = o.mask || (o.image ? await imageMask(o.image, w, h, o.box) : textMask(w, h, { ...o, family, weight, stretch }).mask);
    showMask(mask, w, h);
    const { pts, thin, need } = shapeDots(mask, w, h, o, clear(o.keep, o.pad ?? 52));
    document.documentElement.dataset.dotsThin = thin.toFixed(1);
    if (thin > 4) console.warn(`dots: ${thin.toFixed(1)}% of the shape is thinner than two rows of dots (${need.toFixed(0)} px): those strokes end in single dots or none, and fray into the field. Set a heavier face with no hairlines or serifs, a bigger shape, or a smaller r.`);
    return draw(layer(o.before), pts);
  }
  // the dots of a ring, from the type's mask alone: rows that follow the closed block's outline
  function ringDots(type, w, h, o, free = () => true, hull = null) {
    const rand = rng(o.seed || 1), body = block(type, w, h, o.close ?? 80);
    if (hull) hullInto(body, w, h, hull);
    const dist = edt(body, w, h), rIn = o.rIn ?? 31, rOut = o.rOut ?? 12, fall = o.fall ?? 0.05, gap = o.gap ?? 0.42, edge = o.edge ?? 28, off = o.clear ?? 30;
    const pts = rows(w, h, rand, { gap: (s) => gap * s, n: o.n || 120000, at: (x, y) => {
      const t = dist[Math.floor(y) * w + Math.floor(x)], r = Math.max(rOut, Math.min(rIn, rIn - fall * (t - rIn - off)));
      if (t < r + off || x < r + edge || x > w - r - edge || y < r + edge || y > h - r - edge || !free(x, y)) return null;
      return { t: t + rand() * 5, r };
    } });
    paint(pts, rand, o.palette || PALETTE, o.near ?? 150);
    // the black left on each side of the block, and what two rows of dots need: under it the ring is one dot deep there
    let x0 = w, x1 = 0, y0 = h, y1 = 0;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (body[y * w + x]) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    const room = { left: x0, right: w - 1 - x1, top: y0, bottom: h - 1 - y1 }, need = Math.round(off + rIn + (2 * rIn - 4) * (1 + gap) + rIn - 4 + edge);
    return { pts, body, room, need };
  }
  async function ring(o) {
    const { w, h } = sheet(); await ready();
    const { pts, body, room, need } = ringDots(ink(o.type, w, h), w, h, o, clear(o.keep, o.pad ?? 40), o.hull ? ink(o.hull, w, h) : null);
    showMask(body, w, h);
    const tight = Object.keys(room).filter((k) => room[k] < need);
    if (tight.length) console.warn(`dots: the type comes within ${tight.map((k) => `${room[k]} px of the sheet's ${k} edge`).join(', ')}: under ${need} px the ring is one dot deep there. Shorten the widest line, set it smaller or move the stack.`);
    return draw(layer(o.before), pts);
  }
  // the dots on a face, from numbers alone: the egg on the sheet, the same egg on a picture nw x nh, the bare features
  function skinDots(o, nw, nh, w, h) {
    const E = o.egg, taper = E.taper ?? 0.2, s = E.rx / (o.on.rx * nw);                              // the picture's scale on the sheet
    const X = (fx) => E.cx + (fx - o.on.x) * nw * s, Y = (fy) => E.cy + (fy - o.on.y) * nh * s;    // a picture fraction, on the sheet
    const inEgg = (x, y, m) => { const st = (y - E.cy) / (E.ry - m); if (Math.abs(st) > 1) return false; return Math.abs(x - E.cx) <= (E.rx - m) * Math.sqrt(1 - st * st) * (1 - taper * st); };
    const oval = ([x, y, bw, bh, m], more) => ({ cx: X(x + bw / 2), cy: Y(y + bh / 2), a: (bw * nw * s) / 2, b: (bh * nh * s) / 2, m: m ?? 24, ...more });
    const bare = (o.bare || []).map((b) => oval(b));
    if (o.lift) bare.push(oval([...o.lift.box, 14], { square: true }));
    const hit = (x, y, r) => bare.some((f) => { const dx = Math.abs(x - f.cx), dy = Math.abs(y - f.cy);
      if (f.square) return dx < f.a + f.m + r && dy < f.b + f.m + r;
      return Math.hypot(dx / (f.a + f.m + r), dy / (f.b + f.m + r)) < 1; });
    const rand = rng(o.seed || 1), sizes = o.sizes || [[7, 0.32], [10.5, 0.33], [15, 0.25], [21, 0.10]];
    const size = () => { let t = rand(); for (const [r, share] of sizes) { t -= share; if (t <= 0) return r; } return sizes[0][0]; };
    const pts = rows(w, h, rand, { gap: (q) => (o.gap ?? 0.6) * q, n: o.n || 90000, at: (x, y) => {
      const r = size(); return !inEgg(x, y, r + (o.inset ?? 8)) || hit(x, y, r) ? null : { t: -r * 10 + rand(), r }; } });   // big dots first
    paint(pts, rand, o.palette || PALETTE, o.near ?? 64);
    return { pts, s, X, Y, taper };
  }
  async function skin(o) {
    const { w, h } = sheet(); await ready();
    const E = o.egg, photo = all(o.photo)[0], holder = photo.parentElement;
    if (!photo.complete || !photo.naturalWidth) await photo.decode();
    const nw = photo.naturalWidth, nh = photo.naturalHeight, { pts, s, X, Y, taper } = skinDots(o, nw, nh, w, h);
    const put = (img, ox, oy) => Object.assign(img.style, { position: 'absolute', width: nw * s + 'px', left: X(0) - ox + 'px', top: Y(0) - oy + 'px' });
    put(photo, 0, 0);
    const egg = (t) => [E.cx + E.rx * Math.cos(t) * (1 - taper * Math.sin(t)), E.cy + E.ry * Math.sin(t)];
    Object.assign(holder.style, { left: 0, top: 0, width: w + 'px', height: h + 'px' });
    holder.style.clipPath = 'polygon(' + Array.from({ length: 720 }, (_, i) => egg((i / 720) * 2 * Math.PI).map((v) => v.toFixed(2) + 'px').join(' ')).join(', ') + ')';
    if (o.lift) {                                                   // one feature again, in a rectangle in another tint
      const [x, y, bw, bh] = o.lift.box, box = document.createElement('div'), copy = photo.cloneNode();
      Object.assign(box.style, { position: 'absolute', overflow: 'hidden', left: X(x) + 'px', top: Y(y) + 'px', width: bw * nw * s + 'px', height: bh * nh * s + 'px' });
      box.className = 'lift'; box.style.setProperty('--tint', css(o.lift.tint || 'lilac')); copy.removeAttribute('id'); put(copy, X(x), Y(y)); box.appendChild(copy);
      holder.insertBefore(box, photo.nextSibling);
    }
    if (o.lips) {                                                   // a colour photograph's lips, in grey times the tint
      const [x, y, bw, bh] = o.lips.box, pw = Math.round(bw * nw), ph = Math.round(bh * nh), [c, g] = board(pw, ph);
      g.drawImage(photo, x * nw, y * nh, pw, ph, 0, 0, pw, ph);
      const d = g.getImageData(0, 0, pw, ph), a = d.data, t = o.lips.clear ?? 44, tint = css(o.lips.tint || 'pink').match(/[0-9a-f]{2}/gi).map((v) => parseInt(v, 16));
      for (let i = 0; i < pw * ph; i++) { const on = a[i * 4] - a[i * 4 + 1] > t, grey = Math.min(255, (0.3 * a[i * 4] + 0.59 * a[i * 4 + 1] + 0.11 * a[i * 4 + 2]) * 1.85);
        a[i * 4] = (grey * tint[0]) / 255; a[i * 4 + 1] = (grey * tint[1]) / 255; a[i * 4 + 2] = (grey * tint[2]) / 255; a[i * 4 + 3] = on ? 255 : 0; }
      g.putImageData(d, 0, 0);
      Object.assign(c.style, { position: 'absolute', left: X(x) + 'px', top: Y(y) + 'px', width: bw * nw * s + 'px', height: bh * nh * s + 'px', filter: 'blur(0.6px)' });
      holder.insertBefore(c, holder.querySelector('print-grain'));
    }
    return draw(layer(o.before), pts);
  }
  return { rng, scatter, rows, beads, edt, block, invert, ink, textMask, imageMask, clear, paint, unclump, layer, draw, css, ready, sheet, shape, ring, skin, shapeDots, ringDots, skinDots };
})();
