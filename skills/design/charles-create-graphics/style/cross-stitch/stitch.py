# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Stitch a scene: charts, type and running stitches laid on ONE cross-stitch grid, rendered as thread.

  uv run stitch.py <dir>/scene.json --out <dir>/pic/stitches.png [--shadow <dir>/pic/shadow.png] [--grid <dir>/work/grid.png]

It prints the sheet's middle and, for every layer, the columns and rows its stitches cover and where their middle
falls, so a title or a motif is centred by its stitches, not by its box. --grid writes a flat preview, one square a
cell, to read cells off before stitching at full size.

scene.json (cells are counted from the top left of the grid; chart paths are relative to the scene file):
{
  "size": [2480, 3508],          output px: the sheet at 2x (a 1240 x 1754 sheet)
  "origin": [x, y],              output px of the grid's top-left corner
  "cell": 40,                    output px per stitch
  "style": "x",                  x (a full cross) | half (/) | dot | plus
  "look": "thread",              thread (round two-strand floss with a twist) | flat (crisp, the top stroke a shade lighter)
  "width": 0.32,                 the thread's width as a share of the cell
  "shadow": 0.35,                the strength of the stitches' shadow on the cloth (with --shadow)
  "seed": 1,
  "layers": [
    {"chart": "motif.txt", "at": [x, y], "color": "#a3222a", "map": {"o": "#1d1714"}, "crop": [x0, y0, x1, y1],
     "mirror": "x" | "y" | "xy", "flip": "x" | "y", "rot": 90, "scale": 2, "style": "dot", "only": "#"},
    {"text": "LINE ONE|LINE TWO", "font": "SpaceMono-Bold.ttf", "ppem": 13, "at": [x, y], "align": "left|center|right",
     "leading": 12, "tracking": 1, "color": "#a3222a", "flat": true, "kern": {"AV": -1}, "strays": 2,
     "drop": [[45, 17]], "glyphs": {"S": ["..####..", ".##..##.", ...]}, "axes": [700], "scale": 1},
    {"rect": [x0, y0, x1, y1], "color": "#a3222a"},
    {"run": [[x, y], [x, y], ...], "color": "#1d1714", "dash": [1.0, 0.5], "width": 0.16, "close": false}
  ]
}
A chart is text: '.' or a space is empty, '#' takes the layer's colour, any other character its colour from "map".
Later layers cover earlier ones cell by cell. "scale": k repeats every cell as k x k stitches (a block letter built
of small stitches). To sew a motif in BIGGER stitches, give it its own scene: "cell" two or three times the weave's
and "origin" moved from the weave's by whole cells of the weave, so both scenes lie on one grid.

Type is sampled from a font at "ppem" px to the em, one stitch a pixel. "font" is a file of the kit's font cache
(fetch it first: node <kit>/print.mjs fonts space-mono jost) or a path; "axes" sets a variable font's axes.
"flat" clips every letter to the cap height and baseline of an H: round letters overshoot them, and at stitch size a
C, O, S or U would gain a lone row of stitches above or below its neighbours. "kern" adds (or, negative, takes) whole
stitches between a pair; "tracking" between every pair. "strays" drops a stitch with fewer than that many filled
neighbours (a lone stitch at an A's apex reads as a slip of the needle); "drop" removes single cells of the text grid.
"glyphs" draws letters by hand on the grid, rows from the cap height down to the baseline, as a sampler's alphabet
is: use it when a sampled letter reads as another one.

A run is a running stitch along a path in cell units (dash and gap in cells): a dashed line, a selection's edge.
"""
import argparse, json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

ap = argparse.ArgumentParser()
ap.add_argument('scene'); ap.add_argument('--out', required=True)
ap.add_argument('--shadow', help='a soft shadow of the stitches (black, alpha) to lay under them')
ap.add_argument('--grid', help='a flat preview of the cell grid (one px a cell, scaled 8x)')
a = ap.parse_args()
S = json.load(open(a.scene))
here = os.path.dirname(os.path.abspath(a.scene))
P = lambda p: p if os.path.isabs(p) else os.path.join(here, p)

def font_file(name):
    """A font named in a scene: a path (absolute, or beside the scene), or a file of the kit's font cache."""
    for p in (name, os.path.join(here, name)):
        if os.path.isfile(p): return p
    cache = os.path.join(os.environ.get('XDG_CACHE_HOME') or os.path.join(os.path.expanduser('~'), '.cache'), 'charles-print', 'fonts')
    p = os.path.join(cache, os.path.basename(name))
    if os.path.isfile(p): return p
    sys.exit(f'error: no font "{name}" beside the scene or in {cache}. Fetch it first: node <kit>/print.mjs fonts space-mono (or jost)')
rng = np.random.default_rng(S.get('seed', 1))

W, H = S['size']
cell = float(S['cell'])
ox, oy = S.get('origin', [0, 0])
ncols = int(math.ceil((W - ox) / cell)) + 1
nrows = int(math.ceil((H - oy) / cell)) + 1

def hexrgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)

# ---------- the cell grid: colour and style per cell ----------
colour = np.full((nrows, ncols), -1, np.int32)        # palette index, -1 empty
stylegrid = np.full((nrows, ncols), -1, np.int32)
palette, styles = [], ['x', 'half', 'dot', 'plus']
def pal(h):
    h = h.lower()
    if h not in palette: palette.append(h)
    return palette.index(h)

def load_chart(L):
    rows = [r.rstrip('\n') for r in open(P(L['chart']))]
    rows = [r for r in rows if r.strip() != '' or L.get('keep_blank')]
    w = max(len(r) for r in rows)
    g = np.array([list(r.ljust(w, '.')) for r in rows])
    if 'crop' in L:
        x0, y0, x1, y1 = L['crop']; g = g[y0:y1, x0:x1]
    if 'rot' in L: g = np.rot90(g, -int(L['rot']) // 90)
    if L.get('flip') == 'x': g = g[:, ::-1]
    if L.get('flip') == 'y': g = g[::-1]
    m = L.get('mirror', '')
    if 'x' in m: g = np.concatenate([g, g[:, ::-1][:, L.get('mirror_overlap', 1):]], 1)
    if 'y' in m: g = np.concatenate([g, g[::-1][L.get('mirror_overlap', 1):]], 0)
    k = int(L.get('scale', 1))
    if k > 1: g = np.repeat(np.repeat(g, k, 0), k, 1)
    return g

def text_grid(L):
    """Pixel type at the font's own pixel size: drawn large, then read at each pixel's centre."""
    font, ppem = font_file(L.get('font', 'SpaceMono-Bold.ttf')), float(L['ppem'])
    k = 16
    F = ImageFont.truetype(font, int(round(ppem * k)))
    if L.get('axes'): F.set_variation_by_axes([float(v) for v in L['axes']])
    lines = L['text'].split('|')
    lead = int(L.get('leading', ppem))
    track = int(L.get('tracking', 0))
    def glyph(ch):
        adv = F.getlength(ch) / k
        advp = int(round(adv))
        img = Image.new('L', (int((advp + 4) * k), int((ppem * 2) * k)), 0)
        d = ImageDraw.Draw(img)
        base = int(ppem * 1.4) * k
        d.text((2 * k, base), ch, font=F, fill=255, anchor='ls')
        arr = np.asarray(img)
        ys = (np.arange(img.height // k) * k + k // 2)
        xs = (np.arange(img.width // k) * k + k // 2)
        gch = arr[np.ix_(ys, xs)] > 127
        return gch[:, 2:2 + advp] if advp > 0 else gch[:, 2:3] & False
    if L.get('flat') or L.get('glyphs'):
        hr = np.where(glyph('H').any(1))[0]
        cap_top, base_row = hr.min(), hr.max()
    if L.get('glyphs'):
        # letters drawn by hand on the grid, as a sampler's alphabet is, in place of the sampled ones: rows from the
        # cap height down to the baseline
        sampled = glyph
        def glyph(ch):
            rows = L['glyphs'].get(ch)
            if rows is None:
                return sampled(ch)
            g = np.zeros((sampled('H').shape[0], len(rows[0])), bool)
            for i, r in enumerate(rows):
                g[cap_top + i] = [c == '#' for c in r]
            return g
    kern = L.get('kern', {})          # whole cells added (or, negative, taken) between a pair, e.g. {"VU": 1}
    grids = []
    for line in lines:
        # per-letter so tracking is whole pixels; a pair's kern may pull the next letter into this one's side bearing
        gl, xs_, x = [], [], 0
        for i, ch in enumerate(line):
            gch = glyph(ch)
            if L.get('flat'):
                gch = gch.copy(); gch[:cap_top] = False; gch[base_row + 1:] = False
            gl.append(gch); xs_.append(x)
            x += gch.shape[1] + track + int(kern.get(line[i:i + 2], 0))
        if gl:
            g = np.zeros((gl[0].shape[0], max(xx + gg.shape[1] for xx, gg in zip(xs_, gl))), bool)
            for xx, gg in zip(xs_, gl):
                g[:, xx:xx + gg.shape[1]] |= gg
        else:
            g = np.zeros((1, 1), bool)
        grids.append(g)
    # crop rows to the ink of all lines (keep a common baseline)
    allg = np.concatenate([np.pad(g, ((0, 0), (0, max(x.shape[1] for x in grids) - g.shape[1]))) for g in grids], 0)
    rows_ink = np.where(allg.any(1))[0]
    h = grids[0].shape[0]
    top = min(np.where(g.any(1))[0].min() for g in grids if g.any())
    bot = max(np.where(g.any(1))[0].max() for g in grids if g.any()) + 1
    grids = [g[top:bot] for g in grids]
    if L.get('bold'):
        grids = [g | np.roll(g, 1, 1) for g in grids]
    width = max(g.shape[1] for g in grids)
    out_h = (len(grids) - 1) * lead + grids[0].shape[0]
    out = np.zeros((out_h, width), bool)
    for i, g in enumerate(grids):
        x = (width - g.shape[1]) // 2 if L.get('align') == 'center' else 0
        if L.get('align') == 'right': x = width - g.shape[1]
        out[i * lead:i * lead + g.shape[0], x:x + g.shape[1]] = g
    for cx_, cy_ in L.get('drop', []):
        # a stitch the pixel sampling put where the letter's outline doesn't read (cells of the text grid, x then y)
        out[cy_, cx_] = False
    if L.get('strays'):
        # a lone stitch at a letter's tip (an A's apex, an N's corner) reads as a slip of the needle: drop cells with
        # fewer than this many filled neighbours
        p_ = np.pad(out, 1)
        nb = sum(np.roll(np.roll(p_, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)[1:-1, 1:-1]
        out = out & (nb >= int(L['strays']))
    k = int(L.get('scale', 1))
    if k > 1: out = np.repeat(np.repeat(out, k, 0), k, 1)
    return np.where(out, '#', '.')

print(f'sheet {W} x {H} px, cells of {cell:g} px; the sheet\'s middle is at column {(W / 2 - ox) / cell:g}, row {(H / 2 - oy) / cell:g}', file=sys.stderr)
runs = []
for L in S['layers']:
    if 'run' in L:
        runs.append(L); continue
    if 'rect' in L:
        x0, y0, x1, y1 = L['rect']
        g = np.full((y1 - y0, x1 - x0), '#'); at = [x0, y0]
    else:
        g = load_chart(L) if 'chart' in L else text_grid(L)
        at = L['at']
        if L.get('align') == 'center' and 'text' in L and L.get('center_at'):
            at = [at[0] - g.shape[1] // 2, at[1]]
    st = styles.index(L.get('style', S.get('style', 'x')))
    cmap = {'#': L.get('color', '#000000')}
    cmap.update(L.get('map', {}))
    x0, y0 = int(at[0]), int(at[1])
    filled = np.argwhere((g != '.') & (g != ' '))
    if len(filled):
        (r0, c0), (r1, c1) = filled.min(0), filled.max(0)
        print(f'  {L.get("text") or L.get("chart") or "rect"}: columns {x0 + c0} to {x0 + c1}, rows {y0 + r0} to {y0 + r1} '
              f'({c1 - c0 + 1} x {r1 - r0 + 1} stitches); its middle is at column {(2 * x0 + c0 + c1 + 1) / 2:g}, row {(2 * y0 + r0 + r1 + 1) / 2:g}', file=sys.stderr)
    for ch, col in cmap.items():
        if L.get('only') and ch != L['only']: continue
        ys, xs = np.where(g == ch)
        ys = ys + y0; xs = xs + x0
        ok = (ys >= 0) & (ys < nrows) & (xs >= 0) & (xs < ncols)
        if col is None or col == 'none':
            colour[ys[ok], xs[ok]] = -1
        else:
            colour[ys[ok], xs[ok]] = pal(col); stylegrid[ys[ok], xs[ok]] = st
    if L.get('erase'):
        ys, xs = np.where(g == '.')
        ys = ys + y0; xs = xs + x0
        ok = (ys >= 0) & (ys < nrows) & (xs >= 0) & (xs < ncols)
        colour[ys[ok], xs[ok]] = -1

if a.grid:
    img = np.full((nrows, ncols, 3), 235, np.uint8)
    for i, h in enumerate(palette):
        img[colour == i] = (hexrgb(h) * 255).astype(np.uint8)
    Image.fromarray(img).resize((ncols * 8, nrows * 8), Image.NEAREST).save(a.grid)

# ---------- stamps ----------
look = S.get('look', 'flat')
wk = float(S.get('width', 0.24 if look == 'flat' else 0.32))
SS = 4
m = int(math.ceil(cell * 0.18))
sz = int(math.ceil(cell)) + 2 * m

def seg_field(n, p0, p1, w, taper):
    """Per-pixel (coverage, across, along) for a stroke from p0 to p1 on an n x n supersampled patch."""
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) + 0.5
    d = np.array(p1) - np.array(p0); Lh = np.hypot(*d); u = d / Lh
    rx, ry = xx - p0[0], yy - p0[1]
    t = (rx * u[0] + ry * u[1]) / Lh                # 0..1 along
    across = (-rx * u[1] + ry * u[0])               # signed px across
    tc = np.clip(t, 0, 1)
    # width narrows into the holes at both ends
    prof = (1 - taper) + taper * np.sqrt(np.clip(np.sin(np.pi * tc), 0, 1))
    half = 0.5 * w * prof
    # distance to the capsule
    ex = np.where(t < 0, -t * Lh, np.where(t > 1, (t - 1) * Lh, 0))
    dist = np.sqrt(across ** 2 + ex ** 2)
    cov = np.clip((half - dist) / SS + 0.5, 0, 1)    # 1 px soft edge at the output scale
    return cov, across / np.maximum(half, 1e-3), t

def make_stamp(kind, jitter):
    n = sz * SS
    c0, c1 = m * SS, (m + cell) * SS
    e = cell * SS * (0.07 if look == 'flat' else 0.05)
    w = wk * cell * SS * (1 + jitter * rng.normal(0, 0.04))
    jx = lambda: jitter * rng.normal(0, 0.025) * cell * SS
    lum = np.zeros((n, n), np.float32); alpha = np.zeros((n, n), np.float32)
    def put(p0, p1, base, under=None):
        cov, acr, t = seg_field(n, p0, p1, w, 0.45 if look == 'thread' else 0.2)
        if look == 'thread':
            # round floss: lighter along the middle, a twist of plies at about 35 degrees
            # two strands side by side, each a lit cylinder, a faint groove between them
            loc = np.clip((np.abs(acr) - 0.5) / 0.5, -1, 1)
            cyl = np.sqrt(np.clip(1 - loc ** 2, 0, 1))
            shade = 0.80 + 0.28 * cyl + 0.06 * (1 - np.clip(np.abs(acr), 0, 1) ** 2)
            ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
            per = w * rng.uniform(0.36, 0.48)
            ply = np.sin((xx * math.cos(ang + 0.6) + yy * math.sin(ang + 0.6)) / per * 2 * math.pi + rng.uniform(0, 6.3))
            shade = shade * (1 + 0.045 * ply)
            v = base * shade
        else:
            v = np.full_like(cov, base)
        nonlocal lum, alpha
        lum = v * cov + lum * (1 - cov)
        alpha = cov + alpha * (1 - cov)
        return cov
    if kind == 'dot':
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) + 0.5
        cx = cy = (c0 + c1) / 2
        r = cell * SS * 0.39
        d = np.hypot(xx - cx - jx(), yy - cy - jx())
        cov = np.clip((r - d) / SS + 0.5, 0, 1)
        lum = np.where(cov > 0, 1.0, 0).astype(np.float32)
        if look == 'thread':
            lum = (0.82 + 0.3 * np.clip(1 - (d / r) ** 2, 0, 1)).astype(np.float32)
        alpha = cov
    elif kind == 'plus':
        mid = (c0 + c1) / 2
        put((mid + jx(), c0 + e), (mid + jx(), c1 - e), 0.88)
        put((c0 + e, mid + jx()), (c1 - e, mid + jx()), 1.0)
    else:
        # bottom stroke '/', from the lower left hole to the upper right
        p0 = (c0 + e + jx(), c1 - e + jx()); p1 = (c1 - e + jx(), c0 + e + jx())
        put(p0, p1, 0.86 if kind == 'x' else 1.0)
        if kind == 'x':
            q0 = (c0 + e + jx(), c0 + e + jx()); q1 = (c1 - e + jx(), c1 - e + jx())
            if look == 'thread':
                # the top stroke shades the bottom one where it lies on it
                cov, acr, _ = seg_field(n, q0, q1, w * 1.9, 0.3)
                lum *= 1 - 0.28 * cov * (1 - np.clip(np.abs(acr), 0, 1))
            put(q0, q1, 1.0)
    # downsample
    lum_s = (lum * alpha).reshape(sz, SS, sz, SS).mean((1, 3))
    a_s = alpha.reshape(sz, SS, sz, SS).mean((1, 3))
    return np.where(a_s > 1e-4, lum_s / np.maximum(a_s, 1e-4), 0), a_s

NV = 10
stamps = {k: [make_stamp(k, 1.0 if look == 'thread' else 0.0) for _ in range(NV if look == 'thread' else 1)]
          for k in set(styles[s] for s in np.unique(stylegrid) if s >= 0)}

# ---------- compose ----------
pad = sz
canvas = np.zeros((H + 2 * pad, W + 2 * pad, 3), np.float32)      # premultiplied
acc = np.zeros((H + 2 * pad, W + 2 * pad), np.float32)
cols = [hexrgb(h) for h in palette]
order = np.argwhere(colour >= 0)
for (r, c) in order:
    k = styles[stylegrid[r, c]]
    lum, al = stamps[k][rng.integers(len(stamps[k]))]
    rgb = cols[colour[r, c]]
    j = 1 + (rng.normal(0, 0.035) if look == 'thread' else 0)
    L3 = (lum * j)[..., None]
    col = np.where(L3 <= 1, rgb * L3, rgb + (1 - rgb) * np.clip(L3 - 1, 0, 1))
    x = int(round(ox + c * cell)) - m + pad; y = int(round(oy + r * cell)) - m + pad
    if x < 0 or y < 0 or x + sz > canvas.shape[1] or y + sz > canvas.shape[0]:
        continue
    A = al[..., None]
    canvas[y:y + sz, x:x + sz] = col * A + canvas[y:y + sz, x:x + sz] * (1 - A)
    acc[y:y + sz, x:x + sz] = al + acc[y:y + sz, x:x + sz] * (1 - al)

# running stitches: dashes along a path, each a stroke like a stitch's
def draw_stroke(p0, p1, w, rgb):
    x0 = int(min(p0[0], p1[0]) - w) - 2; x1 = int(max(p0[0], p1[0]) + w) + 3
    y0 = int(min(p0[1], p1[1]) - w) - 2; y1 = int(max(p0[1], p1[1]) + w) + 3
    nw, nh = x1 - x0, y1 - y0
    n = max(nw, nh) * SS
    q0 = ((p0[0] - x0) * SS, (p0[1] - y0) * SS); q1 = ((p1[0] - x0) * SS, (p1[1] - y0) * SS)
    cov, acr, t = seg_field(n, q0, q1, w * SS, 0.45 if look == 'thread' else 0.2)
    shade = (0.80 + 0.32 * (1 - np.clip(np.abs(acr), 0, 1) ** 2)) if look == 'thread' else np.ones_like(cov)
    covd = cov.reshape(n // SS, SS, n // SS, SS).mean((1, 3))[:nh, :nw]
    shd = (shade * cov).reshape(n // SS, SS, n // SS, SS).mean((1, 3))[:nh, :nw] / np.maximum(covd, 1e-4)
    col = rgb * shd[..., None]
    X, Y = x0 + pad, y0 + pad
    A = covd[..., None]
    canvas[Y:Y + nh, X:X + nw] = col * A + canvas[Y:Y + nh, X:X + nw] * (1 - A)
    acc[Y:Y + nh, X:X + nw] = covd + acc[Y:Y + nh, X:X + nw] * (1 - covd)

for R in runs:
    pts = [(ox + p[0] * cell, oy + p[1] * cell) for p in R['run']]
    if R.get('close'): pts.append(pts[0])
    dash, gap = [v * cell for v in R.get('dash', [1.0, 0.5])]
    w = R.get('width', 0.16) * cell
    rgb = hexrgb(R.get('color', '#000000'))
    phase = R.get('phase', 0) * cell
    P_ = dash + gap
    cum = 0.0
    for p0, p1 in zip(pts[:-1], pts[1:]):
        Lseg = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        if Lseg < 1e-6: continue
        u = ((p1[0] - p0[0]) / Lseg, (p1[1] - p0[1]) / Lseg)
        # dashes along the whole path start at k * (dash + gap) - phase; cut each to this segment
        k0 = math.floor((cum + phase) / P_) - 1
        k = k0
        while True:
            ds = k * P_ - phase - cum; de = ds + dash
            if ds >= Lseg: break
            d0, d1 = max(ds, 0.0), min(de, Lseg)
            if d1 - d0 > w * 0.8:
                a0 = (p0[0] + u[0] * (d0 + w * 0.3), p0[1] + u[1] * (d0 + w * 0.3))
                a1 = (p0[0] + u[0] * (d1 - w * 0.3), p0[1] + u[1] * (d1 - w * 0.3))
                draw_stroke(a0, a1, w, rgb)
            k += 1
        cum += Lseg

canvas = canvas[pad:pad + H, pad:pad + W]; acc = acc[pad:pad + H, pad:pad + W]
rgb = np.where(acc[..., None] > 1e-4, canvas / np.maximum(acc[..., None], 1e-4), 0)
out = np.dstack([np.clip(rgb, 0, 1), np.clip(acc, 0, 1)])
Image.fromarray((out * 255 + 0.5).astype(np.uint8)).save(a.out)
print(f'{a.out}: {W}x{H}, {len(order)} stitches, {ncols}x{nrows} cells of {cell:g} px', file=sys.stderr)
if a.shadow:
    sh = ndi.shift(acc, (cell * 0.05, cell * 0.035), order=1)
    sh = ndi.gaussian_filter(sh, cell * 0.06)
    sa = np.clip(sh * float(S.get('shadow', 0.35)), 0, 1)
    Image.fromarray((np.dstack([np.zeros_like(sa)] * 3 + [sa]) * 255 + 0.5).astype(np.uint8)).save(a.shadow)
