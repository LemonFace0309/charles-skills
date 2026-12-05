# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Read a printed embroidery chart (a pattern-book page: a grid with filled squares) into a stitch chart.

  uv run chart.py <page.jpg> --box x0,y0,x1,y1 --approx 17 --out <dir>/work/raw.txt --preview <dir>/work/check.jpg
        [--inner 0.28] [--regular] [--pitch 0] [--thresh 0] [--clean 1]

--box is in the page's own pixels, just inside the chart's outer frame (read it off `print.mjs grid <page.jpg>`:
its labels are fractions, so multiply by the page's width and height). --approx is the rough cell size in page px;
the pitch is searched within 25% of it. Grid lines are found as thin dark lines, one by one from the strongest, so a
page whose grid drifts still lines up; each cell is then read from its middle (--inner is the margin left out) and
the cells are split into filled and empty with Otsu's threshold. --regular forces one pitch and phase for the whole
box (a clean modern chart). Out: one text row per chart row, '#' filled, '.' empty.

Always open the preview: the found grid is drawn in cyan, a red dot in every cell read as filled and a green dot in
every cell read as empty. Every dot must sit in the middle of a cell. Dots on the lines mean the pitch is wrong: fix
--approx or the box and run it again.
"""
import argparse, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ap = argparse.ArgumentParser()
ap.add_argument('page'); ap.add_argument('--box', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--preview'); ap.add_argument('--pitch', type=float, default=0); ap.add_argument('--thresh', type=float, default=0)
ap.add_argument('--approx', type=float, default=0, help='rough cell size in page px: the pitch is searched within 25%% of it')
ap.add_argument('--regular', action='store_true', help='one pitch and phase for the whole box (no line-by-line search)')
ap.add_argument('--inner', type=float, default=0.28, help='margin of each cell left out when reading it (0 = whole cell)')
ap.add_argument('--clean', type=int, default=1, help='drop filled islands smaller than this many cells (1 = keep all)')
a = ap.parse_args()

x0, y0, x1, y1 = [int(v) for v in a.box.split(',')]
im = np.asarray(Image.open(a.page).convert('L'), dtype=np.float32)[y0:y1, x0:x1] / 255.0
# flatten uneven paper and ink: divide by a large-scale background estimate
bg = ndi.maximum_filter(ndi.gaussian_filter(im, 2), size=61)
bg = ndi.gaussian_filter(bg, 20)
im = np.clip(im / np.maximum(bg, 1e-3), 0, 1)

def pitch_of(profile):
    p = profile - profile.mean()
    f = np.abs(np.fft.rfft(p * np.hanning(len(p))))
    freqs = np.fft.rfftfreq(len(p))
    lo, hi = (a.approx * 0.75, a.approx * 1.25) if a.approx else (5, 40)
    ok = (freqs > 1 / hi) & (freqs < 1 / lo)
    k = np.argmax(np.where(ok, f, 0))
    # refine with parabolic interpolation
    if 0 < k < len(f) - 1:
        y_1, y0_, y1_ = f[k - 1], f[k], f[k + 1]
        k = k + 0.5 * (y_1 - y1_) / (y_1 - 2 * y0_ + y1_ + 1e-9)
    return 1 / (k / len(p))

def line_response(img, axis, h):
    # thin dark line across `axis`: brighter on both sides at +-h than in the middle
    s = np.roll(img, h, axis=axis) + np.roll(img, -h, axis=axis)
    r = np.clip(s / 2 - img, 0, None)
    return r.mean(axis=1 - axis)

def find_lines(resp, p):
    """Grid lines one by one. Model-book charts often draw a filled square as a cell with a cross in it, so a filled
    area also has lines half a cell off the grid; they are weaker on average (empty cells have none). Start from the
    best comb of 20 cells around the middle, then follow the grid outward, each line searched within a quarter cell
    of the last line plus one pitch, which can never jump half a cell."""
    n = len(resp)
    sm = ndi.gaussian_filter1d(resp, 0.7)
    mid, half = n / 2, 10 * p
    best, start = -1, mid
    for ph in np.arange(mid - p, mid, 0.25):
        pos = np.arange(ph - 10 * p, ph + 10 * p, p)
        pos = pos[(pos > 0) & (pos < n - 1)]
        v = np.interp(pos, np.arange(n), sm).mean()
        if v > best: best, start = v, ph
    def refine(guess):
        lo, hi = int(np.floor(guess - p * 0.25)), int(np.ceil(guess + p * 0.25))
        lo, hi = max(lo, 1), min(hi, n - 2)
        j = lo + int(np.argmax(sm[lo:hi + 1]))
        d = sm[j - 1] - 2 * sm[j] + sm[j + 1]
        return j + (0.5 * (sm[j - 1] - sm[j + 1]) / d if d < 0 else 0)
    start = refine(start)
    lines = [start]
    for direction in (1, -1):
        pos = start
        while True:
            guess = pos + direction * p
            if guess - p * 0.25 < 1 or guess + p * 0.25 > n - 2:
                break
            pos = refine(guess)
            # keep the step near the pitch (a filled run can blur a line): blend toward the guess
            if abs(pos - guess) > p * 0.15:
                pos = 0.5 * (pos + guess)
            lines.append(pos)
    return np.array(sorted(lines))

colprof = (1 - im).mean(axis=0)
rowprof = (1 - im).mean(axis=1)
px = a.pitch or pitch_of(colprof)
py = a.pitch or pitch_of(rowprof)
h = max(2, int(round(min(px, py) * 0.35)))
def regular_lines(resp, p):
    n = len(resp)
    sm = ndi.gaussian_filter1d(resp, 0.7)
    best, bphase = -1, 0
    for ph in np.arange(0, p, 0.25):
        pos = np.arange(ph, n - 1, p)
        v = np.interp(pos, np.arange(n), sm).sum()
        if v > best: best, bphase = v, ph
    return np.arange(bphase, n - 1, p)

if a.regular:
    xs = regular_lines(line_response(im, 1, h), px)
    ys = regular_lines(line_response(im, 0, h), py)
else:
    xs = find_lines(line_response(im, 1, h), px)
    ys = find_lines(line_response(im, 0, h), py)

def centres_light(xs_, ys_):
    # brightness at each cell's middle (3 x 3 px): empty cells are bare paper there, so the true grid has many light
    # middles; a grid half a cell off has every 'middle' on a line crossing, never light
    cx = ((xs_[:-1] + xs_[1:]) / 2).round().astype(int); cy = ((ys_[:-1] + ys_[1:]) / 2).round().astype(int)
    cx = np.clip(cx, 1, im.shape[1] - 2); cy = np.clip(cy, 1, im.shape[0] - 2)
    sm3 = ndi.uniform_filter(im, 3)
    v = sm3[np.ix_(cy, cx)].ravel()
    return np.sort(v)[-max(1, len(v) * 2 // 5):].mean()

def shifted(ls):
    m = (ls[:-1] + ls[1:]) / 2
    return m
best = None
for sx in (False, True):
    for sy in (False, True):
        X = shifted(xs) if sx else xs; Y = shifted(ys) if sy else ys
        v = centres_light(X, Y)
        if best is None or v > best[0]: best = (v, X, Y, sx, sy)
_, xs, ys, sx, sy = best
print(f'half-cell shift x {sx} y {sy}', file=sys.stderr)
print(f'pitch x {px:.2f} y {py:.2f}; {len(xs)-1} x {len(ys)-1} cells', file=sys.stderr)

vals = np.zeros((len(ys) - 1, len(xs) - 1), np.float32)
for j in range(len(ys) - 1):
    for i in range(len(xs) - 1):
        cx0, cx1 = xs[i], xs[i + 1]; cy0, cy1 = ys[j], ys[j + 1]
        mx, my = (cx1 - cx0) * a.inner, (cy1 - cy0) * a.inner
        patch = im[int(round(cy0 + my)):int(round(cy1 - my)) + 1, int(round(cx0 + mx)):int(round(cx1 - mx)) + 1]
        vals[j, i] = 1 - patch.mean() if patch.size else 0

def otsu(v):
    hist, edges = np.histogram(v, bins=128)
    c = (edges[:-1] + edges[1:]) / 2
    w0 = np.cumsum(hist); w1 = w0[-1] - w0
    m0 = np.cumsum(hist * c) / np.maximum(w0, 1)
    m1 = ((hist * c).sum() - np.cumsum(hist * c)) / np.maximum(w1, 1)
    return c[np.argmax(w0 * w1 * (m0 - m1) ** 2)]

t = a.thresh or otsu(vals.ravel())
g = vals > t
if a.clean > 1:
    lab, n = ndi.label(g, structure=np.ones((3, 3)))
    sizes = ndi.sum(g, lab, range(1, n + 1))
    for k, s in enumerate(sizes, 1):
        if s < a.clean:
            g[lab == k] = False
print(f'threshold {t:.3f}; {g.sum()} filled of {g.size}', file=sys.stderr)
with open(a.out, 'w') as f:
    for row in g:
        f.write(''.join('#' if v else '.' for v in row) + '\n')
if a.preview:
    # the crop with the found grid in cyan and filled cells in red, side by side with the clean grid
    rgb = np.stack([im] * 3, -1)
    for x in xs: rgb[:, int(round(min(x, im.shape[1] - 1)))] = (0, 0.8, 1)
    for y in ys: rgb[int(round(min(y, im.shape[0] - 1)))] = (0, 0.8, 1)
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            cx = int(round((xs[i] + xs[i + 1]) / 2)); cy = int(round((ys[j] + ys[j + 1]) / 2))
            rgb[cy - 1:cy + 2, cx - 1:cx + 2] = (1, 0, 0) if g[j, i] else (0, 0.75, 0)
    left = Image.fromarray((rgb * 255).astype(np.uint8))
    s = 10
    right = Image.fromarray(np.where(np.kron(g, np.ones((s, s))) > 0, 40, 235).astype(np.uint8)).convert('RGB')
    right = right.resize((int(right.width * left.height / right.height), left.height), Image.NEAREST)
    out = Image.new('RGB', (left.width + right.width + 20, left.height), 'white')
    out.paste(left, (0, 0)); out.paste(right, (left.width + 20, 0))
    out.save(a.preview)
