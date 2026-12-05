# /// script
# requires-python = ">=3.9"
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Naive design's hand, in code: crayon with a waxy grain, a felt marker line with pressure and wobble, torn and
scissor-cut paper, and a child's capitals, all on a real paper scan (ambientCG Paper001, CC0: its height map is the
tooth that catches the crayon's wax, and its relief under a raking light is the fibre of the ground and of the cut
papers).

Run a drawing through this file. The drawing is a plain Python script that uses the names below with no import of
its own (template/art.py is a small worked one):

    uv run <style>/hand.py <dir>/art.py --draft     # flat fills, plain lines, no paper: a layout proof in seconds,
                                                    #   written to <dir>/pic/art-draft.png. Never the delivered art.
    uv run <style>/hand.py <dir>/art.py             # the real marks, written to <dir>/pic/art.png (a minute or two)

(`python3` in place of `uv run` works where NumPy, SciPy and Pillow are installed.)

Units are px of the art: 2480 x 3508, twice the 1240 x 1754 sheet (the kit renders at 2x), 11.8 px a millimetre.
(0, 0) is the top left. Draw in painting order: what is drawn later lies on top.

  rng = np.random.default_rng(11)                    # one generator a drawing: the same seed draws the same sheet
  S = Sheet("#f2e8d2", seed=11)                      # the ground: the scan, tinted; each seed takes its own part of it
  S.place(1.45, about=(2340, 1720), shift=(0, 40))   # all that is drawn until S.place() is scaled about a point, then
                                                     #   shifted: how a figure is made bigger or run off the trim
  S.save()                                           # writes the art where the runner said

Paths (arrays of points):
  catmull(points, closed=False, step=4.0)            a smooth curve through authored points
  wobble(path, rng, drift=5, drift_wl=280, tremor=1) a hand's line: a slow drift off the path and a fine tremor
  lumpy(points, rng, amp)                            authored points nudged off true, so a shape is a hand's
                                                     (a point's 'c' corner flag is kept)
  extend(path, a, b)                                 overshoot (positive px) or stop short (negative) at each end
  resample(path, step) . noise1(n, step, wl, rng) . clip_half(polygon, point, normal, keep_pos=True)

Crayon (wax on the paper's tooth; every stroke adds wax, so overlaps build up):
  S.crayon(strokes, colour, width=44, pressure=0.72, vary=0, vary_wl=420, stroke_var=0, heavy=0.10, grain=None)
  colour_in(S, polygon, colour, rng, angles=(28, -42), split=None, spacing=30, width=44, pressure=0.85, reg=38,
            ends=((-12, 26), (28, 95)), vary=0.85, sp_var=0.32, grain=None)       a child colouring a shape in
  zigzag(polygon, angle, spacing, rng, ...)          the hatching colour_in lays, as strokes for S.crayon
  loops(polygon, radius, rng)                        loopy scribble (a bush, a cloud, a sun), as strokes for S.crayon

Felt marker (ink that multiplies into what is under it):
  S.marker(strokes, colour, width=30, swell=0.16)    strokes are paths, or scrawl()'s (path, weight) pairs
  S.dot(x, y, r, colour)                             a dot of the pen (an eye)

Cut paper (opaque, with a contact shadow where it lies on the sheet):
  outline(points)                                    a shape from authored points; (x, y, 'c') marks a corner
  S.cut(outline(...), colour, seed=1, holes=(), torn=0, fringe=0, fibres=0, torn_vary=0, fringe_run=(0.3, 0.9, 170),
        facet=(70, 170), snip=(0.45, 0.8), lift=1.0, tex=1.0, mottle_size=26, shadow=1.0, core="#f7f3ea")
      torn by hand: torn 5 to 26 with fringe 10 to 46 and fibres 0.45; cut with scissors: no torn, fringe 5 to 7,
      fibres 0.3 to 0.5. S.cut((points, []), ...) takes a polygon as it is (a piece from clip_half).

Lettering (a child's capitals, never a font):
  strokes, width = scrawl("DOG SHOW", x, y, cap, np.random.default_rng(41), track=0.2, track_j=0.3, weight_j=0.15,
                          twice=0.08, align="left", shapes=None)
  S.marker(strokes, "#17171b", 26)                   (x, y) is the left end of the baseline, cap the capital height

Every function's own docstring lists the rest of its options."""
import sys
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, "paper")
W, H = 2480, 3508          # the art: twice the 1240 x 1754 sheet, the size the kit renders it at
DRAFT = False               # set by the runner for --draft
OUT = None                  # set by the runner: <dir>/pic/art.png
_CACHE = {}


def hexrgb(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255


def _map(name):
    if name not in _CACHE:
        _CACHE[name] = np.asarray(Image.open(os.path.join(PAPER, name)).convert("L"), np.float32) / 255
    return _CACHE[name]


def tiled(a, h, w, scale=1.0, off=(0, 0)):
    if scale != 1.0:
        a = np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).resize(
            (round(a.shape[1] * scale), round(a.shape[0] * scale)), Image.BICUBIC), np.float32) / 255
    a = np.roll(a, off, axis=(0, 1))
    return np.tile(a, (-(-h // a.shape[0]), -(-w // a.shape[1])))[:h, :w]


def rank(a):
    flat = a.ravel(); r = np.empty(flat.size, np.float32)
    r[np.argsort(flat, kind="stable")] = np.linspace(0, 1, flat.size, dtype=np.float32)
    return r.reshape(a.shape)


def relief(h, sigma=0.9):
    """Paper texture as light raking across the scan's height map from the top left (the colour map carries pencil
    marks that would print as smudges). Unit standard deviation."""
    hs = ndimage.gaussian_filter(h, sigma)
    r = np.roll(hs, (1, 1), axis=(0, 1)) - np.roll(hs, (-1, -1), axis=(0, 1))
    return (r - r.mean()) / max(1e-6, r.std())


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)


def pressure_field(shape, wl, rng):
    """How hard a hand presses across a fill: smooth patches about `wl` px apart, unit spread, clipped to +-1.6."""
    h, w = shape; k = max(6.0, wl / 3.0)
    gh, gw = int(h / k) + 4, int(w / k) + 4
    g = ndimage.gaussian_filter(rng.normal(0, 1, (gh, gw)).astype(np.float32), 0.9)
    g = np.asarray(Image.fromarray(g).resize((int(gw * k), int(gh * k)), Image.BICUBIC), np.float32)[:h, :w]
    g = (g - g.mean()) / max(1e-6, g.std())
    return np.clip(g, -1.6, 1.6) * 0.62


# ---------------------------------------------------------------- paths

def resample(p, step):
    p = np.asarray(p, float)
    if len(p) < 2: return p
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    if d[-1] < 1e-6: return p[:1]
    s = np.r_[np.arange(0, d[-1], step), d[-1]]
    return np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]


def catmull(pts, closed=False, step=4.0):
    """A smooth curve through the points (Catmull-Rom), resampled every `step` px."""
    P = np.asarray(pts, float)
    P = np.vstack([P[-1], P, P[0], P[1]]) if closed else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(4, int(np.hypot(*(p2 - p1)) / 3))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2][None] if not closed else P[1][None])
    return resample(np.vstack(out), step)


def noise1(n, step, wl, rng):
    """Smooth 1-D noise in about [-1, 1]: n samples `step` px apart, features `wl` px long."""
    k = max(4, int(n * step / wl) + 4)
    v = rng.uniform(-1, 1, k)
    return CubicSpline(np.arange(k), v)(np.linspace(1, k - 2, n))


def noise1j(n, step, wl, rng):
    """Like noise1, but its knots are unevenly spaced (0.35-1.65 wl apart), so it never repeats like a sawtooth."""
    L = n * step; xs = [0.0]
    while xs[-1] < L + wl: xs.append(xs[-1] + wl * rng.uniform(0.35, 1.65))
    v = rng.uniform(-1, 1, len(xs))
    out = np.interp(np.arange(n) * step, xs, v)
    return ndimage.gaussian_filter1d(out, max(0.6, wl / step / 5.0), mode="wrap")


def normals(p):
    t = np.gradient(p, axis=0); t /= np.maximum(1e-6, np.hypot(*t.T))[:, None]
    return np.c_[-t[:, 1], t[:, 0]]


def wobble(p, rng, drift=5.0, drift_wl=280, tremor=1.0, tremor_wl=26, step=2.0):
    """A hand's line: a slow drift off the intended path and a fine tremor."""
    p = resample(p, step)
    if len(p) < 4: return p
    off = drift * noise1(len(p), step, drift_wl, rng) + tremor * noise1(len(p), step, tremor_wl, rng)
    return p + normals(p) * off[:, None]


def lumpy(pts, rng, amp):
    """Authored points nudged off true, so a shape is a hand's, not a vector's (corners keep their flag)."""
    return [(x + rng.normal(0, amp), y + rng.normal(0, amp)) + tuple(r) for x, y, *r in pts]


def extend(p, a, b):
    """Overshoot (positive) or stop short (negative) by a px at the start and b px at the end."""
    p = np.asarray(p, float)
    if len(p) < 2: return p
    d0 = p[0] - p[min(3, len(p) - 1)]; d0 /= max(1e-6, np.hypot(*d0))
    d1 = p[-1] - p[max(-4, -len(p))]; d1 /= max(1e-6, np.hypot(*d1))
    if a > 0: p = np.vstack([p[0] + d0 * a, p])
    elif a <= -1 and len(p) > 2: p = resample(p, 1.0)[int(-a):]
    if b > 0: p = np.vstack([p, p[-1] + d1 * b])
    elif b <= -1:
        q = resample(p, 1.0)
        if len(q) > -b + 3: p = q[:int(b)]
    return p


# ---------------------------------------------------------------- fills a child makes

def _spans(poly, y):
    x = []
    P = np.asarray(poly, float); Q = np.roll(P, -1, axis=0)
    for (x0, y0), (x1, y1) in zip(P, Q):
        if (y0 <= y < y1) or (y1 <= y < y0):
            x.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
    x.sort()
    return [(x[i], x[i + 1]) for i in range(0, len(x) - 1, 2)]


def zigzag(poly, angle, spacing, rng, over=0.11, short=0.08, jitter=15.0, chunk=2, ends=None, sp_var=0.0):
    """Back-and-forth hatching that fills a region the way a child colours in: strokes from edge to edge, slanted
    by `angle` degrees, `spacing` px apart, sometimes over the line, sometimes short of it. Returns strokes (each a
    chunk of `chunk` passes, so the turnarounds build up wax). `ends` = ((lo, hi), (lo, hi)) px past the line at
    each end (negative stops short), so the hand that swings wide on one side runs over the line there; `sp_var`
    lets the spacing come and go (rows bunched up, rows with bare paper between)."""
    c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    P = np.asarray(poly, float); ctr = P.mean(0)
    R = (P - ctr) @ np.array([[c, -s], [s, c]])          # rotate so the strokes run along x
    y0, y1 = R[:, 1].min(), R[:, 1].max()
    pts = []; side = 0
    rows = []; y = y0 + spacing * 0.5
    while y < y1:
        rows.append(y); y += spacing * (rng.uniform(1 - sp_var, 1 + sp_var) if sp_var else 1.0)
    for k, y in enumerate(rows):
        sp = _spans(R, y)
        if not sp: continue
        a, b = max(sp, key=lambda t: t[1] - t[0]); w = b - a
        if ends is None:
            e = rng.uniform(-short, over) * w + rng.normal(0, jitter)
        else:
            lo, hi = ends[side]; e = rng.uniform(lo, hi) + rng.normal(0, jitter)
        pts.append((a - e if side == 0 else b + e, y + rng.normal(0, spacing * 0.12)))
        side ^= 1
    if len(pts) < 2: return []
    Pz = np.asarray(pts) @ np.array([[c, s], [-s, c]]) + ctr
    out = []
    for i in range(0, len(Pz) - 1, chunk):
        seg = Pz[i:i + chunk + 1]
        if len(seg) >= 2: out.append(wobble(resample(seg, 3), rng, drift=3, drift_wl=160, tremor=0.8))
    return out


def clip_half(poly, p0, nrm, keep_pos=True):
    """The part of a polygon on one side of the line through p0 (normal nrm): Sutherland-Hodgman against a
    half-plane."""
    P = np.asarray(poly, float); out = []
    d = ((P[:, 0] - p0[0]) * nrm[0] + (P[:, 1] - p0[1]) * nrm[1]) * (1 if keep_pos else -1)
    for i in range(len(P)):
        j = (i + 1) % len(P); a, b = P[i], P[j]
        if d[i] >= 0: out.append(a)
        if (d[i] >= 0) != (d[j] >= 0):
            t = d[i] / (d[i] - d[j]); out.append(a + (b - a) * t)
    return np.asarray(out)


def colour_in(sheet, poly, color, rng, angles=(28, -42), split=None, spacing=30, width=44, pressure=0.85, reg=38,
              ends=((-12, 26), (28, 95)), vary=0.85, vary_wl=380, sp_var=0.32, seed=1, overlap=60, closed=True,
              grain=None, jitter=15.0):
    """A child colouring a shape in: the whole fill off register by `reg` px (over the line on one side, short
    of it on the other), each stroke running past the line at its swinging end (`ends`), pressure that comes and
    goes (`vary`), rows bunched or spread (`sp_var`), and, with `split` (degrees), the direction changed part way:
    two hatchings at `angles` that cross where they meet. `grain` = (weight, blob px) gives this fill a crayon of its
    own (see Sheet.crayon). In a draft: a flat fill on the line."""
    P = np.asarray(poly, float)
    if closed: P = np.vstack([P, P[:1]])
    P = resample(P, 6.0)
    if sheet.draft:
        sheet.cut((resample(P, 2.0), []), color, fixed=True); return
    u = rng.normal(0, 1, 2); P = P + u / max(1e-6, np.hypot(*u)) * reg
    parts = [(P, angles[0])]
    if split is not None:
        span = P.max(0) - P.min(0)
        c = P.mean(0) + rng.normal(0, 0.08, 2) * span
        q = np.radians(split); nrm = np.array([np.cos(q), np.sin(q)])
        A = clip_half(P, c - nrm * overlap / 2, nrm, True); B = clip_half(P, c + nrm * overlap / 2, nrm, False)
        parts = [(A, angles[0]), (B, angles[1 % len(angles)])]
    for k, (Q, ang) in enumerate(parts):
        if len(Q) < 3: continue
        st = zigzag(Q, ang, spacing * (1 + 0.12 * k), rng, ends=ends, sp_var=sp_var, jitter=jitter)
        sheet.crayon(st, color, width=width, pressure=pressure * (1 - 0.08 * k), seed=seed + 7 * k, vary=vary,
                     vary_wl=vary_wl, stroke_var=0.22, heavy=0.2, grain=grain)


def loops(poly, radius, rng, ecc=0.8, gap=1.05, per_loop=0.95, chunk_loops=3):
    """Loopy scribble, the way a child fills a bush or a cloud: a pen circling while it travels in rows through
    the region. Returns strokes of a few loops each."""
    P = np.asarray(poly, float)
    y0, y1 = P[:, 1].min() + radius * 0.6, P[:, 1].max() - radius * 0.6
    guide = []; flip = False
    for y in np.arange(y0, y1 + 1, radius * gap):
        sp = _spans(P, y)
        if not sp: continue
        a, b = max(sp, key=lambda t: t[1] - t[0]); a += radius * 0.7; b -= radius * 0.7
        if b <= a: a = b = (a + b) / 2
        row = [(a, y), (b, y)]
        guide += row[::-1] if flip else row; flip = not flip
    if len(guide) < 2: return []
    g = resample(np.asarray(guide), 2.0)
    n = len(g); t = np.arange(n) * 2.0
    ph = 2 * np.pi * t / (radius * per_loop * 2.2) + rng.uniform(0, 6.3)
    r = radius * (1 + 0.18 * noise1(n, 2.0, radius * 3, rng))
    rot = rng.uniform(0, np.pi)
    lx, ly = r * np.cos(ph), r * ecc * np.sin(ph)
    pth = g + np.c_[lx * np.cos(rot) - ly * np.sin(rot), lx * np.sin(rot) + ly * np.cos(rot)]
    pth = wobble(pth, rng, drift=radius * 0.12, drift_wl=radius * 4, tremor=0.8)
    per = max(8, int(radius * per_loop * 2.2 * chunk_loops / 2.0))
    return [pth[i:i + per + 6] for i in range(0, len(pth), per)]


# ---------------------------------------------------------------- the sheet

class Sheet:
    def __init__(self, ground, seed=1, draft=None, tooth_scale=1.35, coarse=0.32):
        """ground: the paper's colour. seed: which part of the scan this sheet takes, and every random choice after
        it. draft (default: the runner's --draft): flat fills, plain lines and no paper, to proof a layout in seconds."""
        draft = DRAFT if draft is None else draft
        self.draft = draft; self.seed = seed
        rng = np.random.default_rng(seed)
        off = (int(rng.integers(0, 1200)), int(rng.integers(0, 2000)))
        g = hexrgb(ground)
        if draft:
            self.rgb = np.ones((H, W, 3), np.float32) * g; self.tooth = None; return
        ht0 = tiled(_map("paper001-height.jpg"), H, W, 1.25, off)
        det = 0.0125 * relief(ht0)
        cloud = ndimage.gaussian_filter(rng.normal(0, 1, (H // 16, W // 16)).astype(np.float32), 5)
        cloud = np.array(Image.fromarray(cloud).resize((W, H), Image.BICUBIC), np.float32); cloud /= max(1e-6, np.abs(cloud).max())
        self.rgb = (g[None, None, :] * (1 + det[..., None] + 0.018 * cloud[..., None])).astype(np.float32)
        ht = tiled(_map("paper001-height.jpg"), H, W, tooth_scale, off)
        crs = ndimage.gaussian_filter(rng.normal(0, 1, (H, W)).astype(np.float32), 4.5)
        self.tooth = rank(rank(ht) * (1 - coarse) + rank(crs) * coarse)

    # -- a transform for a whole drawing: scale k about (cx, cy), then shift by (dx, dy); None = as authored
    T = None
    def place(self, k=1.0, about=(0, 0), shift=(0, 0)):
        self.T = None if (k == 1.0 and shift == (0, 0)) else (k, np.asarray(about, float), np.asarray(shift, float))

    def tf(self, p):
        if self.T is None: return np.asarray(p, float)
        k, c, d = self.T; return (np.asarray(p, float) - c) * k + c + d

    # -- compositing helpers
    def _multiply(self, a, color, box):
        x0, y0, x1, y1 = box; c = hexrgb(color) if isinstance(color, str) else color
        sub = self.rgb[y0:y1, x0:x1]; sub *= (1 - a[..., None]) + a[..., None] * c

    def _over(self, a, color, box):
        x0, y0, x1, y1 = box; c = hexrgb(color) if isinstance(color, str) else color
        sub = self.rgb[y0:y1, x0:x1]; sub *= (1 - a[..., None]); sub += a[..., None] * c

    @staticmethod
    def _box(pts, pad):
        pts = np.asarray(pts)
        x0, y0 = np.floor(pts.min(0) - pad).astype(int); x1, y1 = np.ceil(pts.max(0) + pad).astype(int)
        return max(0, x0), max(0, y0), min(W, x1), min(H, y1)

    # -- crayon: wax on the tooth
    def crayon(self, strokes, color, width=44, pressure=0.72, opacity=0.94, seed=None, vary=0.0, vary_wl=420,
               heavy=0.10, stroke_var=0.0, grain=None):
        """Strokes are point lists; each adds wax, so overlaps build up. `vary` lets the pressure come and go across the fill (heavy waxy patches, light ones where the tooth
        shows, about `vary_wl` px apart); `stroke_var` gives each stroke its own pressure; `heavy` darkens wax
        pressed hard; `grain` = (weight, blob px) mixes a tooth of its own into this fill, so a fine, dense crayon
        and a coarse, dry one don't leave the same speckle: (0.15, 1.0) is fine and waxy, (0.45, 2.6) coarse and dry."""
        strokes = [s[0] if isinstance(s, tuple) else s for s in strokes]
        strokes = [self.tf(s) for s in strokes if len(s) >= 2]
        if not strokes: return
        rng = np.random.default_rng(abs(self.seed * 31 + (seed or len(strokes))))
        if self.draft:
            for s in strokes: self._line(s, color, width * 0.7, 1.0, mode="over")
            return
        box = self._box(np.vstack(strokes), width + 8); x0, y0, x1, y1 = box
        if x1 <= x0 or y1 <= y0: return                       # every stroke lies off the sheet
        P = np.zeros((y1 - y0, x1 - x0), np.float32)
        for s in strokes:
            s = resample(s, 3.0)
            if len(s) < 2: continue
            n = len(s)
            r = width / 2 * (0.86 + 0.14 * noise1(n, 3, 220, rng))
            sk = float(np.clip(np.exp(rng.normal(0, stroke_var)), 0.45, 1.8)) if stroke_var else 1.0
            pr = np.clip(pressure * sk * (0.82 + 0.3 * noise1(n, 3, 140, rng)), 0.12, 1.4)
            lb = self._box(s, width + 6); lx0, ly0, lx1, ly1 = lb
            if lx1 <= lx0 or ly1 <= ly0: continue             # this stroke lies off the sheet (a sea that runs past the trim)
            im = Image.new("L", (lx1 - lx0, ly1 - ly0), 0); d = ImageDraw.Draw(im)
            for (x, y), rr, pp in zip(s, r, pr):
                d.ellipse((x - lx0 - rr, y - ly0 - rr, x - lx0 + rr, y - ly0 + rr), fill=int(pp * 200))
            f = ndimage.gaussian_filter(np.asarray(im, np.float32) / 200, width * 0.16)
            P[ly0 - y0:ly1 - y0, lx0 - x0:lx1 - x0] += f
        if vary:
            P *= np.exp(vary * pressure_field(P.shape, vary_wl, rng))
        Tt = self.tooth[y0:y1, x0:x1]
        if grain:
            gw, gs = grain
            Tt = Tt * (1 - gw) + rank(ndimage.gaussian_filter(rng.normal(0, 1, Tt.shape).astype(np.float32), gs)) * gw
        T = np.maximum(1 - Tt, 0.09)     # no crumbs of wax far off the stroke
        dep = smoothstep(T - 0.05, T + 0.05, np.minimum(P, 0.9))     # the deepest valleys stay bare however hard
        # heavier wax reads a touch deeper
        c = hexrgb(color)
        a = dep * np.clip(opacity + 0.05 * (P - 1.0), opacity, 0.99)
        self._over(a, c, box)
        # heavier wax darkens only on the tooth's peaks, in grains: no smooth band of shading
        dark = np.clip(P - 1.0, 0, 0.8) * heavy * dep * 1.5 * smoothstep(0.5, 0.8, Tt)
        self._multiply(dark, np.array([0.55, 0.5, 0.5], np.float32), box)

    # -- felt marker: pressure, wobble, an ink pool where the pen rests, ink pulled into the fibres at the edge
    def marker(self, strokes, color, width=30, alpha=0.97, pool=1.12, swell=0.16):
        """strokes are point lists, or (points, width factor) pairs (scrawl()'s letters, each its own weight)."""
        for s in strokes:
            k = 1.0
            if isinstance(s, tuple): s, k = s
            s = self.tf(s)
            if len(s) < 2: continue
            self._line(s, color, width * k, alpha, pool=pool, swell=swell)

    def _line(self, s, color, width, alpha, pool=1.12, mode="multiply", swell=0.16):
        rng = np.random.default_rng(int(abs(s[0][0] * 7 + s[0][1] * 13)) % 100000 + self.seed)
        s = resample(s, 1.5); n = len(s)
        if self.draft:
            r = np.full(n, width / 2)
        else:
            r = width / 2 * (1 + swell * noise1(n, 1.5, 200, rng))
            ramp = np.minimum(1, np.arange(n) * 1.5 / 40); r *= 0.9 + 0.1 * ramp
            tail = np.minimum(1, (n - 1 - np.arange(n)) * 1.5 / 26); r *= 0.86 + 0.14 * tail
        pad = width + 8
        box = self._box(s, pad); x0, y0, x1, y1 = box
        if x1 <= x0 or y1 <= y0: return
        SS = 2
        im = Image.new("L", ((x1 - x0) * SS, (y1 - y0) * SS), 0); d = ImageDraw.Draw(im)
        for (x, y), rr in zip(s, r):
            d.ellipse(((x - x0 - rr) * SS, (y - y0 - rr) * SS, (x - x0 + rr) * SS, (y - y0 + rr) * SS), fill=255)
        if not self.draft and pool:
            rr = r[0] * pool; x, y = s[0]
            d.ellipse(((x - x0 - rr) * SS, (y - y0 - rr) * SS, (x - x0 + rr) * SS, (y - y0 + rr) * SS), fill=255)
        m = np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX), np.float32) / 255
        if self.draft:
            a = m * alpha
        else:
            m = ndimage.gaussian_filter(m, 1.0)
            e = m + 0.30 * (self.tooth[y0:y1, x0:x1] - 0.5)
            a = smoothstep(0.38, 0.56, e) * alpha
            # the ink sits a little unevenly in the paper
            a *= 0.93 + 0.07 * self.tooth[y0:y1, x0:x1]
        if mode == "over": self._over(a, color, box)
        else: self._multiply(a, color, box)

    # -- cut paper
    def cut(self, shape, color, seed=1, holes=(), overcut=True, facet=(70, 170), shadow=1.0, rim=0.16, fixed=False,
            snip=(0.45, 0.8), lift=1.0, tex=1.0, mottle_size=26, torn=0.0, fringe=0.0, fibres=0.0, core="#f7f3ea",
            torn_vary=0.0, fringe_run=(0.3, 0.9, 170)):
        """`shape` from outline(); holes are closed point lists cut out of it (a punched eye, a window). `snip` is how
        straight each snip runs (1 = a straight cut from end to end), `lift` how far the glued paper stands off the
        sheet (its shadow's offset and softness), `tex` how strongly the stock's own texture shows.
        `torn` (px) tears the edge instead of cutting it (a ragged run at three scales); `fringe` (px, the widest
        point) shows the paper's pale core where it split, wide in places and gone in others; `fibres` (0-1) is how
        many loose fibres stand off the edge. `torn_vary` changes the tear's depth along the edge; `fringe_run`
        = (bias, gain, wavelength) sets where the pale core shows: a negative bias, a big gain and a long wavelength
        give long bare runs and long white ones, so the edge isn't the same all round."""
        rng = np.random.default_rng(abs(seed * 97 + self.seed))
        pts, corners = shape
        pts = self.tf(pts); holes = [self.tf(h) for h in holes]
        if self.draft or fixed: edge = pts
        elif torn: edge = ragged(pts, rng, torn, torn_vary)
        else: edge = scissor(pts, corners, rng, facet, snip)
        box = self._box(edge, int(40 * max(1.0, lift)) + 24); x0, y0, x1, y1 = box
        SS = 3
        def mask(poly, punch=True):
            im = Image.new("L", ((x1 - x0) * SS, (y1 - y0) * SS), 0); d = ImageDraw.Draw(im)
            d.polygon([((x - x0) * SS, (y - y0) * SS) for x, y in poly], fill=255)
            if punch:
                for h in holes:
                    per = float(np.sum(np.hypot(*np.diff(np.asarray(h, float), axis=0).T)))
                    # a small hole is punched (a true circle); a big one is cut with scissors
                    hp = h if (self.draft or fixed or per < 600) else scissor(h, [], np.random.default_rng(seed), (40, 90))
                    d.polygon([((x - x0) * SS, (y - y0) * SS) for x, y in hp], fill=0)
            return im, d
        im, d = mask(edge)
        if overcut and not self.draft and not torn:
            for sl in overcuts(pts, corners, rng):
                d.polygon([((x - x0) * SS, (y - y0) * SS) for x, y in sl], fill=0)
        a = np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX), np.float32) / 255
        c = hexrgb(color)
        if self.draft:
            self._over(a, c, box); return
        a_top = None
        if fringe or fibres:
            E = np.asarray(edge, float); n = len(E)
            area = 0.5 * np.sum(E[:, 0] * np.roll(E[:, 1], -1) - np.roll(E[:, 0], -1) * E[:, 1])
            Es = np.c_[ndimage.gaussian_filter1d(E[:, 0], 6, mode="wrap"), ndimage.gaussian_filter1d(E[:, 1], 6, mode="wrap")]
            nout = -normals(Es) * np.sign(area)
            a_top = a.copy()
            if fringe:
                fb, fg, fw = fringe_run
                base_w = fringe * np.clip(fb + fg * noise1(n, 2.0, fw, rng), 0, 1.3)
                rough = fringe * (0.24 * noise1j(n, 2.0, 24, rng) + 0.14 * noise1j(n, 2.0, 7, rng))
                wf = np.where(base_w > 0, base_w + rough * np.minimum(1, base_w / max(1e-6, 0.3 * fringe)), 0) \
                    + 1.2 * noise1(n, 2.0, 7, rng)
                im2, _ = mask(E - nout * np.maximum(wf, 0)[:, None])
                a_top = np.asarray(im2.resize((x1 - x0, y1 - y0), Image.BOX), np.float32) / 255
            if fibres:
                im3 = Image.new("L", ((x1 - x0) * SS, (y1 - y0) * SS), 0); d3 = ImageDraw.Draw(im3)
                for i in range(0, n, 2):
                    if rng.random() > fibres: continue
                    q = rng.normal(0, 0.6); cq, sq = np.cos(q), np.sin(q)
                    v = np.array([nout[i, 0] * cq - nout[i, 1] * sq, nout[i, 0] * sq + nout[i, 1] * cq])
                    L = rng.uniform(3, 15); bend = np.array([-v[1], v[0]]) * rng.normal(0, 2.0)
                    p0 = E[i] - nout[i] * 2; pm = E[i] + v * L * 0.5 + bend; p1 = E[i] + v * L
                    d3.line([((x - x0) * SS, (y - y0) * SS) for x, y in (p0, pm, p1)], fill=int(rng.uniform(120, 235)),
                            width=max(1, int(round(SS * rng.uniform(0.6, 1.2)))))
                fib = np.asarray(im3.resize((x1 - x0, y1 - y0), Image.BOX), np.float32) / 255
                a = np.clip(a + fib * (1 - a), 0, 1)
        if shadow:
            sh = ndimage.shift(a, (5 * lift, 3 * lift), order=1)
            soft = ndimage.gaussian_filter(sh, 5.0 * lift) * 0.20 * shadow
            contact = ndimage.gaussian_filter(ndimage.shift(a, (1.6, 1.0), order=1), 1.2) * 0.30 * shadow
            self._multiply(np.clip(soft + contact, 0, 0.5), np.array([0.25, 0.18, 0.12], np.float32), box)
        # the sheet's own texture: the same real scan, another part of it, stronger, like coloured stock
        off = (int(rng.integers(0, 1100)), int(rng.integers(0, 1900)))
        det = relief(tiled(_map("paper001-height.jpg"), y1 - y0, x1 - x0, 1.0, off))
        mott = ndimage.gaussian_filter(rng.normal(0, 1, (y1 - y0, x1 - x0)).astype(np.float32), mottle_size)
        mott /= max(1e-6, np.abs(mott).max())
        shade = 1 + (0.022 * det + 0.03 * mott) * tex
        col = c[None, None, :] * shade[..., None]
        if a_top is not None:
            # where the paper split: its pale core (a little of the dye in it), then the coloured face over it
            cc = (hexrgb(core) * 0.93 + c * 0.07)[None, None, :] * (1 + 0.045 * det)[..., None]
            sub = self.rgb[y0:y1, x0:x1]; sub *= (1 - a[..., None]); sub += a[..., None] * cc
            sub *= (1 - a_top[..., None]); sub += a_top[..., None] * col
            return
        # a cut edge shows the paper's paler core
        if rim:
            er = ndimage.binary_erosion(a > 0.5, iterations=2)
            rimm = np.clip(a - er.astype(np.float32), 0, 1)
            col = col * (1 - rim * rimm[..., None]) + rim * rimm[..., None] * np.array([0.98, 0.96, 0.92])
        sub = self.rgb[y0:y1, x0:x1]; sub *= (1 - a[..., None]); sub += a[..., None] * col

    def dot(self, x, y, r, color, alpha=0.97):
        """A marker dot (an eye): a tight spiral of the pen."""
        if self.T is not None:
            (x, y), r = self.tf([[x, y]])[0], r * self.T[0]
        if self.draft:
            self._line(np.array([[x - 0.1, y], [x + 0.1, y]]), color, r * 2, alpha); return
        t = np.linspace(0, 4 * np.pi, 60); rr = np.linspace(r * 0.15, r * 0.55, 60)
        self._line(np.c_[x + rr * np.cos(t), y + rr * np.sin(t) * 0.92], color, r * 0.95, alpha, pool=0)

    def save(self, path=None):
        """Write the art. With no path: where the runner said (<dir>/pic/art.png, or art-draft.png with --draft)."""
        path = path or OUT
        if not path: raise SystemExit("save(): give a path, or run the drawing through hand.py (see the top of the file)")
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        Image.fromarray((np.clip(self.rgb, 0, 1) * 255 + 0.5).astype(np.uint8)).save(path)
        print(path)


# ---------------------------------------------------------------- scissors

def outline(pts, closed=True):
    """A cut shape from authored points. A point given as (x, y, 'c') is a corner (the scissors turn there); the
    runs between corners are smooth curves. Returns (points every 2 px, corner indices)."""
    P = [p for p in pts]
    cidx = [i for i, p in enumerate(P) if len(p) > 2]
    xy = [(float(p[0]), float(p[1])) for p in P]
    if not cidx:
        o = catmull(xy, closed=True, step=2.0); return o, []
    # rotate so the run starts on a corner
    k = cidx[0]; xy = xy[k:] + xy[:k]; cset = [(i - k) % len(P) for i in cidx]
    runs = []; cur = [xy[0]]
    for i in range(1, len(xy) + 1):
        q = xy[i % len(xy)]; cur.append(q)
        if (i % len(xy)) in cset:
            runs.append(cur); cur = [q]
    out = []; corners = []
    for r in runs:
        seg = catmull(r, step=2.0) if len(r) > 2 else resample(np.asarray(r), 2.0)
        corners.append(len(out) if not out else sum(len(o) for o in out))
        out.append(seg[:-1])
    return np.vstack(out), corners


def scissor(pts, corners, rng, facet=(70, 170), straight=(0.45, 0.8)):
    """Re-cut a smooth outline the way scissors do: runs of near-straight snips, each a little off the line, with a
    tiny step where the blades open again."""
    P = np.asarray(pts, float); n = len(P)
    cut_at = sorted(set(corners) | {0})
    i = 0; marks = [0]
    while i < n - 1:
        L = int(rng.uniform(*facet) / 2.0)
        nxt = min(n - 1, i + L)
        for c in cut_at:
            if i < c < nxt: nxt = c; break
        marks.append(nxt); i = nxt
    out = []
    for a, b in zip(marks[:-1], marks[1:]):
        if b <= a: continue
        seg = P[a:b + 1]
        t = np.linspace(0, 1, len(seg))[:, None]
        chord = seg[0] * (1 - t) + seg[-1] * t
        f = rng.uniform(*straight)
        snip = seg * (1 - f) + chord * f
        nr = normals(seg) if len(seg) > 3 else np.zeros_like(seg)
        snip = snip + nr * rng.normal(0, 0.9)
        out.append(snip)
    return np.vstack(out)


def ragged(pts, rng, amp=8.0, vary=0.0):
    """A torn edge: the outline pulled off true along its normals at three scales, the tear's long runs, its
    zigzags and its fray. `vary` (0-1) changes how deep the tear goes along the edge: smooth runs, rough ones."""
    P = np.asarray(pts, float)
    P = resample(np.vstack([P, P[:1]]), 1.5)[:-1]; n = len(P)
    off = amp * (0.62 * noise1(n, 1.5, 110, rng) + 0.32 * noise1j(n, 1.5, 30, rng) + 0.2 * noise1j(n, 1.5, 8, rng))
    if vary:
        off *= (1 - vary) + vary * 1.7 * np.abs(noise1(n, 1.5, 700, rng))
    return P + normals(P) * off[:, None]


def overcuts(pts, corners, rng):
    """At a corner that turns into the paper (a reflex corner), scissors run on a little past it: a thin slit."""
    P = np.asarray(pts, float); n = len(P); sl = []
    area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
    for c in corners:
        a, b = P[(c - 6) % n], P[(c + 6) % n]; v = P[c]
        d1 = v - a; d2 = b - v
        cross = d1[0] * d2[1] - d1[1] * d2[0]
        reflex = cross * np.sign(area) < 0
        if not reflex or rng.random() < 0.35: continue
        u = d1 / max(1e-6, np.hypot(*d1)); L = rng.uniform(10, 24); wdt = rng.uniform(1.2, 2.4)
        nn = np.array([-u[1], u[0]])
        sl.append([tuple(v + nn * wdt), tuple(v + u * L), tuple(v - nn * wdt)])
    return sl


# ---------------------------------------------------------------- a child's capitals

# Each capital the way a child builds it: its width (in cap heights) and its strokes, "l" (straight runs between
# corners) or "c" (a curve through the points). y runs from 0 (the top) to 1 (the baseline). Not a font: scrawl()
# draws every letter afresh, so no two come out alike.
KID = {
    "A": (0.74, [("l", [(0, 1), (0.37, 0), (0.74, 1)]), ("l", [(0.17, 0.62), (0.6, 0.6)])]),
    "B": (0.6, [("l", [(0, 0), (0, 1)]), ("c", [(0, 0.01), (0.34, 0.02), (0.52, 0.2), (0.38, 0.45), (0.02, 0.48)]),
                ("c", [(0.02, 0.48), (0.44, 0.52), (0.62, 0.76), (0.44, 0.97), (0, 1)])]),
    "C": (0.68, [("c", [(0.66, 0.16), (0.38, 0), (0.08, 0.16), (0, 0.52), (0.12, 0.86), (0.4, 1), (0.68, 0.86)])]),
    "D": (0.64, [("l", [(0, 0), (0, 1)]), ("c", [(0, 0), (0.32, 0.03), (0.6, 0.28), (0.64, 0.64), (0.4, 0.95), (0, 1)])]),
    "E": (0.56, [("l", [(0.56, 0), (0, 0), (0, 1), (0.58, 1)]), ("l", [(0, 0.5), (0.44, 0.49)])]),
    "G": (0.72, [("c", [(0.66, 0.15), (0.38, 0), (0.06, 0.17), (0, 0.52), (0.13, 0.87), (0.42, 1), (0.68, 0.86),
                        (0.7, 0.58)]), ("l", [(0.72, 0.56), (0.4, 0.56)])]),
    "H": (0.64, [("l", [(0, 0), (0, 1)]), ("l", [(0.64, 0), (0.64, 1)]), ("l", [(0, 0.5), (0.64, 0.48)])]),
    "I": (0.04, [("l", [(0.02, 0), (0.02, 1)])]),
    "K": (0.6, [("l", [(0, 0), (0, 1)]), ("l", [(0.56, 0), (0.03, 0.55)]), ("l", [(0.2, 0.4), (0.62, 1)])]),
    "L": (0.52, [("l", [(0, 0), (0, 1), (0.54, 1)])]),
    "N": (0.64, [("l", [(0, 1), (0, 0), (0.64, 1), (0.64, 0)])]),
    "O": (0.8, [("c", [(0.44, 0), (0.1, 0.16), (0, 0.54), (0.2, 0.92), (0.48, 1), (0.76, 0.8), (0.8, 0.4), (0.62, 0.06),
                       (0.36, 0.03)])]),
    "R": (0.62, [("l", [(0, 1), (0, 0)]), ("c", [(0, 0.01), (0.36, 0.02), (0.56, 0.22), (0.42, 0.46), (0.02, 0.5)]),
                 ("l", [(0.2, 0.5), (0.62, 1)])]),
    "S": (0.6, [("c", [(0.58, 0.14), (0.32, 0), (0.06, 0.12), (0.08, 0.36), (0.32, 0.5), (0.56, 0.63), (0.6, 0.86),
                       (0.34, 1), (0.02, 0.88)])]),
    "T": (0.68, [("l", [(0, 0), (0.68, 0)]), ("l", [(0.34, 0), (0.34, 1)])]),
    "U": (0.62, [("c", [(0, 0), (0, 0.64), (0.12, 0.93), (0.32, 1), (0.52, 0.92), (0.62, 0.64), (0.62, 0)])]),
    "V": (0.68, [("l", [(0, 0), (0.34, 1), (0.68, 0)])]),
    "W": (0.92, [("l", [(0, 0), (0.2, 1), (0.46, 0.3), (0.72, 1), (0.92, 0)])]),
    "Y": (0.66, [("l", [(0, 0), (0.33, 0.52)]), ("l", [(0.66, 0), (0.33, 0.52), (0.33, 1)])]),
    "1": (0.3, [("l", [(0.1, 0.14), (0.24, 0), (0.24, 1)])]),
    "!": (0.06, [("l", [(0.03, 0), (0.03, 0.62)]), ("l", [(0.03, 0.93), (0.036, 0.955)])]),
    "F": (0.54, [("l", [(0.56, 0), (0, 0), (0, 1)]), ("l", [(0, 0.5), (0.42, 0.49)])]),
    "J": (0.56, [("l", [(0.14, 0), (0.6, 0)]), ("c", [(0.4, 0), (0.41, 0.66), (0.33, 0.92), (0.18, 1), (0.04, 0.9), (0, 0.72)])]),
    "M": (0.86, [("l", [(0, 1), (0, 0), (0.43, 0.68), (0.86, 0), (0.86, 1)])]),
    "P": (0.58, [("l", [(0, 0), (0, 1)]), ("c", [(0, 0.01), (0.36, 0.02), (0.56, 0.24), (0.4, 0.5), (0.02, 0.54)])]),
    "Q": (0.8, [("c", [(0.44, 0), (0.1, 0.16), (0, 0.54), (0.2, 0.92), (0.48, 1), (0.76, 0.8), (0.8, 0.4), (0.62, 0.06),
                       (0.36, 0.03)]), ("l", [(0.5, 0.72), (0.84, 1.06)])]),
    "X": (0.66, [("l", [(0, 0), (0.66, 1)]), ("l", [(0.64, 0), (0.02, 1)])]),
    "Z": (0.62, [("l", [(0, 0), (0.62, 0), (0.02, 1), (0.64, 1)])]),
    "0": (0.6, [("c", [(0.33, 0), (0.08, 0.16), (0, 0.54), (0.15, 0.92), (0.35, 1), (0.56, 0.8), (0.6, 0.4), (0.47, 0.06),
                       (0.27, 0.03)])]),
    "2": (0.58, [("c", [(0.03, 0.22), (0.2, 0.02), (0.46, 0.06), (0.54, 0.28), (0.36, 0.58), (0.02, 0.98)]),
                 ("l", [(0.02, 0.99), (0.6, 1)])]),
    "3": (0.56, [("c", [(0.04, 0.12), (0.28, 0), (0.5, 0.14), (0.44, 0.38), (0.2, 0.48)]),
                 ("c", [(0.2, 0.48), (0.5, 0.58), (0.56, 0.82), (0.34, 1), (0.02, 0.88)])]),
    "4": (0.62, [("l", [(0.1, 0), (0.03, 0.58), (0.64, 0.57)]), ("l", [(0.47, 0.02), (0.47, 1)])]),
    "5": (0.56, [("l", [(0.52, 0), (0.08, 0), (0.04, 0.44)]),
                 ("c", [(0.04, 0.44), (0.3, 0.36), (0.54, 0.52), (0.54, 0.8), (0.32, 1), (0.02, 0.9)])]),
    "6": (0.58, [("c", [(0.5, 0.05), (0.26, 0.04), (0.07, 0.3), (0, 0.66), (0.14, 0.94), (0.34, 1), (0.54, 0.86),
                        (0.55, 0.64), (0.38, 0.5), (0.16, 0.56), (0.04, 0.74)])]),
    "7": (0.58, [("l", [(0, 0), (0.58, 0), (0.2, 1)])]),
    "8": (0.56, [("c", [(0.3, 0.48), (0.09, 0.33), (0.11, 0.1), (0.3, 0), (0.48, 0.11), (0.47, 0.33), (0.28, 0.48),
                        (0.04, 0.68), (0.07, 0.91), (0.3, 1), (0.52, 0.89), (0.5, 0.66), (0.29, 0.5)])]),
    "9": (0.56, [("c", [(0.52, 0.28), (0.4, 0.06), (0.17, 0.03), (0.02, 0.24), (0.14, 0.46), (0.38, 0.45), (0.53, 0.24)]),
                 ("l", [(0.53, 0.1), (0.5, 1)])]),
    "?": (0.5, [("c", [(0.02, 0.2), (0.2, 0.01), (0.44, 0.1), (0.46, 0.32), (0.26, 0.5), (0.24, 0.68)]),
                ("l", [(0.24, 0.93), (0.246, 0.955)])]),
    ".": (0.06, [("l", [(0.03, 0.95), (0.036, 0.975)])]),
    ",": (0.08, [("l", [(0.06, 0.92), (0.02, 1.1)])]),
    "-": (0.36, [("l", [(0, 0.56), (0.36, 0.55)])]),
    "'": (0.06, [("l", [(0.04, 0), (0.02, 0.2)])]),
    ":": (0.06, [("l", [(0.03, 0.38), (0.036, 0.405)]), ("l", [(0.03, 0.93), (0.036, 0.955)])]),
    "+": (0.5, [("l", [(0, 0.53), (0.5, 0.51)]), ("l", [(0.25, 0.27), (0.25, 0.78)])]),
}


def scrawl(text, x, y, cap, rng, track=0.2, word=0.5, align="left", size_j=0.11, wid_j=0.13, rot_j=6.0, base_j=0.06,
           pt_j=0.035, weight_j=0.15, twice=0.08, slope_j=1.2, wave=0.05, bow=0.022, track_j=0.3, shapes=None):
    """A child's capitals, drawn one letter at a time: each letter built from its own strokes (KID), with its
    own size, width, tilt, baseline and pen weight; every point nudged off true, straight runs a little bowed,
    strokes that overshoot or stop short of their join, now and then a stroke gone over twice. (x, y) is the left
    end of the baseline. Returns ([(points, weight factor)], width): pass the list to Sheet.marker or Sheet.crayon.
    shapes: letters built another way for this call only, {"S": (width, strokes)} as in KID, for a title where a
    letter's nudges made it read as something else (an S with a flat top and a straight stem reads as a 5). A shape with as many strokes
    and points as KID's keeps every other letter's size, tilt and place as they were."""
    cl = lambda sd: float(np.clip(rng.normal(0, sd), -1.8 * sd, 1.8 * sd))
    placed = []; pen = 0.0
    for ch in text:
        if ch == " ":
            pen += cap * word * (1 + cl(0.15)); continue
        glyph = (shapes or {}).get(ch) or KID.get(ch) or KID.get(ch.upper())
        if glyph is None:
            raise SystemExit(f"scrawl: no shape for {ch!r}. It draws {''.join(sorted(KID))}; give this one as "
                             f"shapes={{{ch!r}: (width, strokes)}}, built like KID's.")
        wdt, strokes = glyph
        k = cap * (1 + cl(size_j)); kx = 1 + cl(wid_j)
        th = np.radians(cl(rot_j)); ct, sn = np.cos(th), np.sin(th)
        dy = cl(base_j) * cap
        wm = float(np.clip(np.exp(rng.normal(0, weight_j)), 0.72, 1.35))
        drawn = []
        for kind, pts in strokes:
            P = np.array(pts, float); P = P + rng.normal(0, pt_j, P.shape)
            P[:, 0] = (P[:, 0] - wdt / 2) * kx * k; P[:, 1] = (P[:, 1] - 1.0) * k
            if kind == "c":
                q = catmull([tuple(p) for p in P], step=2.0)
            else:
                segs = []
                for a, b in zip(P[:-1], P[1:]):
                    seg = resample(np.array([a, b]), 2.0)
                    if len(seg) > 3:
                        t = np.linspace(0, 1, len(seg))[:, None]
                        seg = seg + normals(seg) * (rng.normal(0, bow) * k * np.sin(np.pi * t))
                    segs.append(seg if not segs else seg[1:])
                q = np.vstack(segs)
            drawn.append(q @ np.array([[ct, sn], [-sn, ct]]))
        ex0 = min(q[:, 0].min() for q in drawn); ex1 = max(q[:, 0].max() for q in drawn)
        placed.append((pen - ex0, dy, drawn, wm))
        pen += (ex1 - ex0) + cap * track * (1 + cl(track_j))      # track_j: how much the gaps vary
    width = pen - cap * track
    shift = {"left": 0, "center": -width / 2, "right": -width}[align]
    slope = np.tan(np.radians(cl(slope_j)))
    wl, ph = cap * rng.uniform(3, 5), rng.uniform(0, 2 * np.pi)
    out = []
    for px, dy, drawn, wm in placed:
        line = slope * (px - width / 2) + wave * cap * np.sin(2 * np.pi * px / wl + ph)
        for q in drawn:
            q = q + [x + shift + px, y + dy + line]
            if np.sum(np.hypot(*np.diff(q, axis=0).T)) > 0.15 * cap:
                q = extend(q, rng.uniform(-0.03, 0.07) * cap, rng.uniform(-0.03, 0.07) * cap)
                q = wobble(q, rng, drift=cap * rng.uniform(0.008, 0.02), drift_wl=cap * 0.7, tremor=0.8, tremor_wl=18)
            out.append((q, wm))
            if rng.random() < twice and len(q) > 8:          # gone over again, not quite on the first line
                out.append((wobble(q + rng.normal(0, 0.018 * cap, 2), rng, drift=cap * 0.01, drift_wl=cap * 0.6), wm * 0.8))
    return out, width


# ---------------------------------------------------------------- the runner

if __name__ == "__main__":
    import runpy
    _args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(_args) != 1 or not os.path.isfile(_args[0]):
        raise SystemExit("usage: hand.py <dir>/art.py [--draft]     (the top of this file says what a drawing may use)")
    _script = os.path.abspath(_args[0])
    DRAFT = "--draft" in sys.argv
    DIR = os.path.dirname(_script)                       # the piece's folder, for a drawing that reads a file of its own
    OUT = os.path.join(DIR, "pic", "art-draft.png" if DRAFT else "art.png")
    runpy.run_path(_script, init_globals={k: v for k, v in globals().items() if not k.startswith("_")}, run_name="art")
