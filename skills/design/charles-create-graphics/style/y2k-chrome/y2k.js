/* Y2K chrome: two drawn parts. Load after /kit/lib/print.js.

   <svg class="speed" data-box="x,y,w,h" data-n="46" data-seed="11" data-color="#0d0f0c"></svg>
       speed lines: thin streaks of unequal length running right from the box's left edge, behind a bevel wordmark.
       The svg covers the whole canvas; the box (canvas px) says where the streaks start and how far they may run.
   <svg class="flare" data-flare="x,y,length"></svg>
       one anamorphic flare: a horizontal streak with a soft core, the way a lens of the period catches a highlight.
       The svg covers the whole canvas. One on a blue sheet at most (y2k-chrome.md). */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  function el(name, attrs, parent) { const e = document.createElementNS(NS, name); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function cover(svg) {
    const c = svg.closest('print-canvas'), w = c ? parseFloat(c.getAttribute('w')) : 1240, h = c ? parseFloat(c.getAttribute('h')) : 1754;
    svg.setAttribute('viewBox', `0 0 ${w} ${h}`); Object.assign(svg.style, { position: 'absolute', left: '0', top: '0', width: w + 'px', height: h + 'px' });
  }
  function speed(svg) {
    cover(svg);
    const [x0, y0, w, h] = (svg.dataset.box || '0,420,960,480').split(',').map(Number), n = +(svg.dataset.n || 46), col = svg.dataset.color || '#0d0f0c';
    let s = +(svg.dataset.seed || 11); const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < n; i++) {
      const y = y0 + r() * h, len = w * (0.12 + r() * 0.73), x = x0 - 20 + r() * w * 0.27, t = 1 + r() * (r() < 0.2 ? 9 : 3);
      el('rect', { x, y, width: len, height: t, fill: col, opacity: 0.55 + r() * 0.45 }, svg);
    }
  }
  function flare(svg) {
    cover(svg);
    const [x, y, L] = (svg.dataset.flare || '0,0,0').split(',').map(Number);
    const defs = el('defs', {}, svg), id = 'fl' + Math.round(x) + '_' + Math.round(y);
    const lin = el('linearGradient', { id: id + 'h', x1: '0', x2: '1', y1: '0', y2: '0' }, defs);
    [[0, 0], [0.30, 0.18], [0.47, 0.75], [0.5, 1], [0.53, 0.75], [0.70, 0.18], [1, 0]].forEach(([o, a]) =>
      el('stop', { offset: o, 'stop-color': '#f4fbff', 'stop-opacity': a }, lin));
    const halo = el('linearGradient', { id: id + 'b', x1: '0', x2: '1', y1: '0', y2: '0' }, defs);
    [[0, 0], [0.5, 0.22], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': '#9fd0ff', 'stop-opacity': a }, halo));
    const core = el('radialGradient', { id: id + 'c' }, defs);
    [[0, 1], [0.18, 0.7], [0.5, 0.16], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': '#ffffff', 'stop-opacity': a }, core));
    const soft = el('filter', { id: id + 's', x: '-10%', y: '-200%', width: '120%', height: '500%' }, defs);
    el('feGaussianBlur', { stdDeviation: `${L * 0.004} ${L * 0.012}` }, soft);
    const fine = el('filter', { id: id + 'f', x: '-10%', y: '-200%', width: '120%', height: '500%' }, defs);
    el('feGaussianBlur', { stdDeviation: `${L * 0.002} ${Math.max(0.6, L * 0.0012)}` }, fine);
    const g = el('g', { style: 'mix-blend-mode: screen' }, svg);
    el('ellipse', { cx: x, cy: y, rx: L * 0.5, ry: L * 0.016, fill: `url(#${id}b)`, filter: `url(#${id}s)` }, g);                        // the blue haze along it
    el('ellipse', { cx: x, cy: y, rx: L * 0.5, ry: Math.max(1.6, L * 0.0032), fill: `url(#${id}h)`, filter: `url(#${id}f)` }, g);       // the streak
    el('ellipse', { cx: x, cy: y, rx: L * 0.0035, ry: L * 0.05, fill: `url(#${id}h)`, opacity: 0.6 }, g);
    el('circle', { cx: x, cy: y, r: L * 0.06, fill: `url(#${id}c)` }, g);                                                               // the hot core
  }
  const run = () => { document.querySelectorAll('svg.speed').forEach(speed); document.querySelectorAll('svg.flare').forEach(flare); };
  if (window.Print && Print.extend) Print.extend(run);
  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
