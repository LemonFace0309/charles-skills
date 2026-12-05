# /// script
# dependencies = ["numpy", "scipy", "pillow", "opencv-python-headless"]
# ///
"""Airbrush in code: paint sprayed coat by coat onto a transparent sheet, for the airbrush look.

An airbrush atomises paint far finer than a can. At print size its droplets are smaller than a pixel, so a coat is a
smooth tone that builds up pass by pass, and single droplets show only where the spray thins out. Its signature is a
hard edge against a soft gradient: paint sprayed through a cut mask (a frisket) stops dead at the cut and falls away
softly inside it, beside coats sprayed freehand that have no edge at all. No drips: an airbrush never puts down
enough paint to run.

A piece's `paint.py` sits beside a copy of this file and is run with `uv run paint.py`:

    from airbrush import Air, smooth
    ab = Air(2480, 3508, seed=7)        # the sheet at twice its CSS size (a 1240 x 1754 sheet); every length is in these px
    X, Y = ab.X, ab.Y                   # coordinate fields, for building densities: Y / ab.h runs 0 at the top to 1 at the foot
    ...coats, in the order a painter sprays them: backdrop and cast shadows, the object coat by coat, highlights last...
    ab.save("pic/paint.png")            # transparent where nothing was sprayed: the sheet's paper shows through.
                                        # Also writes pic/paint-look.jpg, the paint on paper at 620 px wide: look at
                                        # it before any render. Droplets are a fixed size in px, so always paint at
                                        # the full 2x size; a smaller sheet shows them coarser than they are.

Masks: full-size arrays, 1 where paint may land
    ab.disc(cx, cy, r)                  ab.ellipse(cx, cy, rx, ry, angle=0)        ab.poly([(x, y), ...])
    ab.text("12", size, x, y, font)     letters as a mask (top left at x, y; size = font size in px; wght, wdth, tracking)
    any comparison of X and Y           (Y > 2080) is everything under a taped horizon
    ab.cut(mask, wander=1.1)            the mask as a hand cuts it: the edge wanders a pixel or two, never a vector's

Density: how much paint lands where. 0 is bare, 1 covers about 95%, 2 is solid. A number, or a full-size array built
from X and Y (a gradient), from a form's shading (below), or from `ab.line_deposit`.
    smooth(a, b, v)                     0 below a, 1 above b, eased between: the usual way to grade a coat
    ab.hand(dens, mottle=0.10, passes=None, streak=0.05)   the same field as a hand sprays it: a slow mottle, and faint
                                        streaks along the passes (`passes` in degrees, 0 = side to side)

Coats: each lays one colour (a hex string) and mixes with what is under it by its coverage, as gouache does: one
paint sprayed lightly over another reads as their mixture, white over a colour as a highlight.
    ab.frisket(mask, dens, colour)      through a cut mask: a crisp edge, a soft gradient inside it, and a faint mist
                                        just outside where spray crept under the mask's lip (lip=0.10, 0 for none;
                                        wander=0 when the mask already went through ab.cut; passes, streak, mottle
                                        as in ab.hand; spatter=0.002)
    ab.glow(mask, sigma, level, colour) freehand, no mask: the shape's area sprayed from a distance, no edge at all.
                                        sigma is how far it spreads (px), level its peak density; inner=1.0 leaves
                                        the shape's own area bare (a halo round a disc, light round an opening)
    ab.line(points, width, colour)      one freehand pass along a path: a dense core and a wide soft fringe; taper=0.8
                                        thins it toward both ends (a glint, a highlight along an edge)
    ab.coat(dens, colour)               any density field as droplets (a backdrop sweep, a haze, a line_deposit)

A form turned on a wheel or a lathe (a vase, a bottle, a cup, a lamp, a pawn), upright, seen from a little above:
    f = ab.revolve(cx, foot, lip, heights, radii)    heights 0 (the foot) to 1 (the lip); radii in px at those heights
    f.body      its outline as a mask               f.h      height up the form, 0 to 1
    f.u         across the form, -1 (left edge) to 1 f.theta  the same as an angle round it (radians)
    f.lam       how much each point faces the light, 0 to 1 (spray the shadow side with (1 - f.lam) ** 1.7)
    f.spec      where the light mirrors, 0 to 1 (raise it to a power: f.spec ** 14 is a tight sheen)
    f.mouth, f.opening, f.rim    the lip's ellipse, the hole inside it, and the ring between them
    light=(-0.62, -0.50, 0.60) is the lamp's direction (x right, y down, z toward the viewer): upper left, in front.

How a coat is made:
1. The hand. Density is multiplied by a slow mottle and by faint streaks along the passes: no sprayed area is even.
2. Droplets. Density becomes a Poisson count of sub-pixel droplets, and coverage 1 - exp(-f N): smooth where dense,
   a fine grain where light. A few larger droplets (`spatter`) fall only at a spray's thin fringe, where a real
   airbrush spits; set spatter=0 on a coat that has no fringe (a highlight, form shading inside a frisket).
3. The cut. A frisket holds paint to a crisp edge; `lip` lets a little mist under it.
4. Colour. Opaque paint, mixed by coverage in the order sprayed.
"""
import math
import os
import types

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

# a droplet spread over its pixel's neighbourhood (sums to 1)
_K3 = np.array([[0.035, 0.09, 0.035], [0.09, 0.50, 0.09], [0.035, 0.09, 0.035]], np.float32)
_K3 /= _K3.sum()


def smooth(a, b, v):
    """0 where v <= a, 1 where v >= b, eased between (a may be above b: then it falls)."""
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def hex2rgb(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def kit_font(file):
    """A font file in the print kit's cache (fetched there by `node <kit>/print.mjs fonts <face>`)."""
    cache = os.environ.get('XDG_CACHE_HOME') or os.path.join(os.path.expanduser('~'), '.cache')
    return os.path.join(cache, 'charles-print', 'fonts', file)


def _catmull(points, closed=False, step=2.0):
    """A Catmull-Rom spline through the points, sampled about every `step` px."""
    P = np.asarray(points, np.float64)
    P = np.vstack([P[-1:], P, P[:2]]) if closed else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(2, int(np.linalg.norm(p2 - p1) / step))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        t2, t3 = t * t, t * t * t
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-2][None])
    return np.vstack(out)


def _path_noise(n, corr, rng):
    """Zero-mean noise along a path, correlated over `corr` samples, unit std."""
    x = rng.normal(0, 1, n + 6 * int(corr) + 2)
    x = ndimage.gaussian_filter1d(x, max(1.0, corr))
    x = x[3 * int(corr):3 * int(corr) + n]
    return (x - x.mean()) / (x.std() + 1e-9)


def _hand_path(points, closed, wobble, corr, rng):
    """A path as a hand moves along it: the spline, then a slow wobble of `wobble` px across it."""
    S = _catmull(points, closed)
    if wobble and len(S) > 8:
        d = np.gradient(S, axis=0)
        nrm = np.stack([-d[:, 1], d[:, 0]], 1)
        nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
        S = S + nrm * (wobble * _path_noise(len(S), corr, rng))[:, None]
    return S


def _dwell(S, ends=0.10, end_slow=0.55, turn_slow=0.25, flick=0.0):
    """Paint left per sample: more where the hand is slow (a stroke's ends, a tight turn); `flick` speeds the exit."""
    seg = np.linalg.norm(np.diff(S, axis=0), axis=1)
    ds = np.concatenate([[seg[0] if len(seg) else 1.0], seg])
    s = np.cumsum(ds)
    u = s / (s[-1] + 1e-9)
    v = np.ones(len(S))
    e = max(ends, 1e-3)
    v *= np.clip(end_slow + (1 - end_slow) * np.minimum(u / e, 1), end_slow, 1)
    if flick:
        v *= 1 + flick * np.clip((u - 0.86) / 0.14, 0, 1) ** 1.6
    else:
        v *= np.clip(end_slow + (1 - end_slow) * np.minimum((1 - u) / e, 1), end_slow, 1)
    if len(S) > 10:
        d1 = np.gradient(S, axis=0)
        d2 = np.gradient(d1, axis=0)
        k = np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) / (np.linalg.norm(d1, axis=1) ** 3 + 1e-9)
        v *= 1 / (1 + turn_slow * np.clip(ndimage.gaussian_filter1d(k, 6) * 120, 0, 4))
    return ds / v


class Air:
    def __init__(self, w, h, seed=1, q=4):
        self.w, self.h, self.q = w, h, q
        self.lw, self.lh = math.ceil(w / q), math.ceil(h / q)       # deposits are worked at 1/q size, then drawn full size
        self.rng = np.random.default_rng(seed)
        self.rgb = np.zeros((h, w, 3), np.float32)
        self.a = np.zeros((h, w), np.float32)
        self.Y = np.arange(h, dtype=np.float32)[:, None]
        self.X = np.arange(w, dtype=np.float32)[None, :]

    # ---- masks ----
    def _blank(self):
        return np.zeros((self.h, self.w), np.float32)

    def disc(self, cx, cy, r):
        return self.ellipse(cx, cy, r, r)

    def ellipse(self, cx, cy, rx, ry, angle=0.0):
        m = self._blank()
        cv2.ellipse(m, (int(round(cx * 4)), int(round(cy * 4))), (int(round(rx * 4)), int(round(ry * 4))), angle, 0, 360, 1.0, -1, cv2.LINE_AA, 2)
        return m

    def poly(self, points):
        m = self._blank()
        cv2.fillPoly(m, [np.round(np.asarray(points, np.float64) * 4).astype(np.int32)], 1.0, cv2.LINE_AA, shift=2)
        return m

    def text(self, text, size, x, y, font=None, wght=900, wdth=100, tracking=0.0):
        """Letters as a mask, for a numeral or a word sprayed through a frisket. `font` is a .ttf path (default: the
        kit's Mona Sans); `size` the font size in px; (x, y) the first letter's top left; tracking in em."""
        from PIL import ImageDraw, ImageFont
        f = ImageFont.truetype(font or kit_font('MonaSans[wdth,wght].ttf'), int(size))
        try:
            vals = []
            for a in f.get_variation_axes():
                nm = a.get('name', b'')
                nm = nm.decode() if isinstance(nm, bytes) else str(nm)
                vals.append(wght if 'eight' in nm or nm.lower().startswith('wght') else wdth)
            f.set_variation_by_axes(vals)
        except Exception:
            pass                                                     # a static font: it has one weight and width
        im = Image.new('L', (self.w, self.h), 0)
        d = ImageDraw.Draw(im)
        cx = x
        for ch in text:
            d.text((cx, y), ch, font=f, fill=255)
            cx += f.getlength(ch) + tracking * size
        return np.asarray(im, np.float32) / 255

    def cut(self, mask, wander=1.1, size=60, aa=0.7):
        """A frisket cut by hand from a drawn shape: the edge wanders a pixel or two, then is anti-aliased."""
        m = cv2.GaussianBlur(np.asarray(mask, np.float32), (0, 0), 2.2)
        t = 0.5 + np.clip(0.13 * wander * self.noise(size), -0.28, 0.28)
        m = np.clip((m - t) * 3.2 + 0.5, 0, 1) * (m > 0.02)
        if aa:
            m = cv2.GaussianBlur(m, (0, 0), aa)
        return m.astype(np.float32)

    # ---- forms ----
    def revolve(self, cx, foot, lip, heights, radii, light=(-0.62, -0.50, 0.60), view=0.21, wall=0.13):
        """A form turned on a wheel: its outline and its shading fields (see the top of this file). `foot` and `lip`
        are y in px (foot below lip); `view` is how far above we look from (the foot's and the lip's ellipses are this
        share of their radii tall); `wall` the lip's thickness as a share of its radius."""
        from scipy.interpolate import PchipInterpolator
        prof = PchipInterpolator(heights, radii)
        dprof = prof.derivative()
        X, Y = self.X, self.Y
        h = np.clip((foot - Y) / (foot - lip), 0, 1)
        r = prof(h).astype(np.float32)
        r0, r1 = float(prof(0.0)), float(prof(1.0))
        base = foot + view * r0 * np.sqrt(np.clip(1 - ((X - cx) / r0) ** 2, 0, 1))      # the foot, an ellipse seen from above
        e_out = ((X - cx) / r1) ** 2 + ((Y - lip) / (view * r1)) ** 2
        body = (((Y <= base) & (Y >= lip) & (np.abs(X - cx) <= r)) | (e_out <= 1)).astype(np.float32)
        u = np.clip((X - cx) / np.maximum(r, 1), -0.999, 0.999)
        n = np.stack([u, (dprof(h) / (foot - lip)).astype(np.float32) * np.ones_like(u), np.sqrt(1 - u * u)], 0)
        n /= np.linalg.norm(n, axis=0, keepdims=True)
        L = np.asarray(light, np.float32)
        L = L / np.linalg.norm(L)
        ndl = np.tensordot(L, n, axes=1)
        spec = np.clip((2 * ndl[None] * n - L[:, None, None])[2], 0, 1)                  # the light's mirror, toward the viewer
        t = wall * r1
        e_in = ((X - cx) / (r1 - t)) ** 2 + ((Y - lip + 0.15 * t) / (view * r1 - 0.4 * t)) ** 2
        mouth, opening = (e_out <= 1).astype(np.float32), (e_in <= 1).astype(np.float32)
        return types.SimpleNamespace(body=body, h=h * np.ones_like(X), u=u, theta=np.arcsin(u), lam=np.clip(ndl, 0, 1),
                                     spec=spec, mouth=mouth, opening=opening, rim=mouth * (1 - opening), profile=prof,
                                     cx=cx, foot=foot, lip=lip, r0=r0, r1=r1, view=view)

    # ---- the hand's unevenness ----
    def noise(self, sigma, along=None, angle=0.0):
        """Smooth zero-mean noise, unit std, full size. `along` (px) stretches it along `angle` degrees (streaks)."""
        q, lw, lh = self.q, self.lw, self.lh
        if along is None:
            n = ndimage.gaussian_filter(self.rng.normal(0, 1, (lh, lw)), max(sigma / q, 0.6))
        else:
            S = int(math.ceil(math.hypot(lw, lh))) + 8
            n = ndimage.gaussian_filter(self.rng.normal(0, 1, (S, S)), (max(sigma / q, 0.5), max(along / q, 0.5)))
            M = cv2.getRotationMatrix2D((S / 2, S / 2), angle, 1.0)
            n = cv2.warpAffine(n.astype(np.float32), M, (S, S), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            y0, x0 = (S - lh) // 2, (S - lw) // 2
            n = n[y0:y0 + lh, x0:x0 + lw]
        n = (n - n.mean()) / (n.std() + 1e-9)
        U = cv2.resize(n.astype(np.float32), (lw * q, lh * q), interpolation=cv2.INTER_CUBIC)
        return U[: self.h, : self.w]

    def _field(self, dens):
        return np.ascontiguousarray(np.broadcast_to(np.asarray(dens, np.float32), (self.h, self.w)))

    def hand(self, dens, mottle=0.10, passes=None, streak=0.05, streak_len=320, mottle_size=46, streak_w=16):
        """The density as a hand sprays it: a slow mottle and faint, broad streaks along the passes."""
        f = mottle * self.noise(mottle_size)
        if passes is not None and streak:
            f = f + streak * self.noise(streak_w, along=streak_len, angle=passes)
        return self._field(dens) * np.exp(f).astype(np.float32)

    # ---- droplets ----
    def coverage(self, dens, f=0.30, K=3.0, spatter=0.0025):
        """Sub-pixel droplets: expected coverage 1 - exp(-K dens), with a fine grain where it is light."""
        dens = np.maximum(self._field(dens), 0)
        lam = K * dens / (1 - math.exp(-f))
        N = self.rng.poisson(np.minimum(lam, 600).astype(np.float64)).astype(np.float32)
        N = cv2.filter2D(N, -1, _K3, borderType=cv2.BORDER_REFLECT)
        c = 1 - np.exp(-f * N)
        if spatter:
            c = 1 - (1 - c) * (1 - self._specks(dens, spatter))
        return c.astype(np.float32)

    def _specks(self, dens, rate):
        """A few larger droplets, only where the spray is thin: the fringe of a coat, never its body."""
        thin = dens * np.exp(-dens * 8.0)                       # peaks where about a third of the paper is covered
        cover = np.zeros((self.h, self.w), np.float32)
        for r, share in ((0.9, 0.5), (1.3, 0.32), (1.9, 0.18)):
            lam = thin * (rate * share / (math.pi * r * r)) * 160
            Nn = self.rng.poisson(np.minimum(lam, 3).astype(np.float64)).astype(np.float32)
            R = int(math.ceil(r + 1))
            yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
            k = np.clip(r + 0.5 - np.sqrt(xx * xx + yy * yy), 0, 1).astype(np.float32)
            cover += cv2.filter2D(Nn, -1, k, borderType=cv2.BORDER_CONSTANT)
        return 1 - np.exp(-2.4 * cover)

    # ---- coats ----
    def _put(self, alpha, color):
        c = hex2rgb(color) if isinstance(color, str) else np.asarray(color, np.float32)
        self.rgb = self.rgb * (1 - alpha[..., None]) + c * alpha[..., None]
        self.a = self.a + alpha * (1 - self.a)

    def coat(self, dens, color, spatter=0.0025):
        """Lay a density field as droplets of one colour (pass it through ab.hand first for the hand's unevenness)."""
        c = self.coverage(dens, spatter=spatter)
        self._put(c, color)
        return c

    def frisket(self, mask, dens, color, lip=0.10, lip_sigma=5.0, mottle=0.10, passes=None, streak=0.07, wander=1.1,
                spatter=0.002):
        """Spray through a cut mask: `dens` inside, held to a crisp edge, with a faint mist under the lip outside it."""
        m = self.cut(mask, wander) if wander else np.asarray(mask, np.float32)
        d = self.hand(dens, mottle, passes, streak)
        inside = d * m
        if lip:
            near = cv2.GaussianBlur(inside, (0, 0), lip_sigma * 1.6)
            ring = np.clip(cv2.GaussianBlur(m, (0, 0), lip_sigma) - m, 0, 1)
            inside = inside + lip * near * ring / (cv2.GaussianBlur(m, (0, 0), lip_sigma * 1.6) + 1e-3) * 0.5
        c = self.coverage(inside, spatter=spatter)
        self._put(c, color)
        return c

    def glow(self, mask, sigma, level, color, inner=None, mottle=0.12, passes=None, streak=0.06, spatter=0.003):
        """Freehand around a shape, no mask: its area sprayed from a distance, a soft cloud with no edge at all.
        `inner` (0..1) leaves the shape's own area that much lighter (a halo round a disc, light round an opening)."""
        mask = np.asarray(mask, np.float32)
        Ml = cv2.resize(mask, (self.lw, self.lh), interpolation=cv2.INTER_AREA)
        D = ndimage.gaussian_filter(Ml.astype(np.float64), sigma / self.q)
        Df = self._up(D / max(D.max(), 1e-6) * level)
        if inner is not None:
            Df = Df * (1 - inner * cv2.GaussianBlur(mask, (0, 0), 3))
        c = self.coverage(self.hand(Df, mottle, passes, streak), spatter=spatter)
        self._put(c, color)
        return c

    def line_deposit(self, points, width, flow=1.0, closed=False, wobble=None, halo=0.16, flick=0.0, ends=0.10,
                     end_slow=0.55, breathe=0.12, taper=0.0):
        """A freehand line's density (full size): a dense core `width` px across and a wide soft fringe (`halo`).
        `taper` (0..1) thins it toward both ends, as a pass that starts and leaves on the move."""
        wob = width * 0.06 if wobble is None else wobble
        S = _hand_path(points, closed, wob, 120, self.rng)
        wts = _dwell(S, ends, end_slow, flick=flick)
        if taper:
            seg = np.linalg.norm(np.diff(S, axis=0), axis=1)
            u = np.concatenate([[0], np.cumsum(seg)])
            prof = np.sin(np.pi * np.clip(u / max(u[-1], 1e-6), 0, 1)) ** 0.7
            width = width * (1 - taper + taper * prof)
            wts = wts * (1 - taper * 0.6 + taper * 0.6 * prof)
        D = self._stroke(S, width, flow, wts, breathe)
        if halo:
            D = D + halo * self._stroke(S, np.asarray(width) * 3.2, flow, wts, breathe)
        return self._up(D)

    def line(self, points, width, color, flow=1.0, mottle=0.08, spatter=0.002, **kw):
        """One freehand pass along `points` ([(x, y), ...], a smooth curve is drawn through them)."""
        return self.coat(self.hand(self.line_deposit(points, width, flow, **kw), mottle), color, spatter=spatter)

    def save(self, path, paper='#f6f5f1', look=620):
        """Write the paint (transparent where nothing was sprayed) and, beside it, `<name>-look.jpg`: the paint on
        the paper colour, `look` px wide, to judge the picture before any render."""
        a = np.clip(self.a, 0, 1)
        rgb = np.where(a[..., None] > 1e-4, self.rgb / np.maximum(a[..., None], 1e-4), 0)
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        Image.fromarray((np.dstack([np.clip(rgb, 0, 1), a]) * 255 + 0.5).astype(np.uint8), 'RGBA').save(path, compress_level=3)
        if look:
            on = np.clip(self.rgb + hex2rgb(paper) * (1 - a[..., None]), 0, 1)       # self.rgb is already weighted by coverage
            small = cv2.resize(on, (look, round(look * self.h / self.w)), interpolation=cv2.INTER_AREA)
            Image.fromarray((small * 255 + 0.5).astype(np.uint8), 'RGB').save(os.path.splitext(path)[0] + '-look.jpg', quality=90)

    # ---- a stroke's deposit, at low resolution ----
    def _splat(self, S, wts):
        G = np.zeros((self.lh, self.lw), np.float64)
        x = S[:, 0] / self.q - 0.5
        y = S[:, 1] / self.q - 0.5
        x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
        fx, fy = x - x0, y - y0
        for dx, dy, ww in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            xi, yi = x0 + dx, y0 + dy
            ok = (xi >= 0) & (xi < self.lw) & (yi >= 0) & (yi < self.lh)
            np.add.at(G, (yi[ok], xi[ok]), (wts * ww)[ok])
        return G

    def _stroke(self, S, width, flow, wts, breathe=0.12, corr=110):
        """One stroke's deposit, normalised so an even stroke's centre line is `flow`. The nozzle's distance from the
        sheet wanders along the stroke (`breathe`): closer is narrower and denser, farther wider and lighter."""
        n = len(S)
        wid = np.broadcast_to(np.asarray(width, np.float64), (n,)).astype(np.float64)
        lf = np.clip(_path_noise(n, corr, self.rng) * breathe, -2 * breathe, 2 * breathe) if (n > 20 and breathe) else np.zeros(n)
        wl = np.round(np.log(wid) / 0.12) * 0.12
        bl = np.round(lf / 0.13) * 0.13
        D = np.zeros((self.lh, self.lw), np.float64)
        for key in set(zip(wl.tolist(), bl.tolist())):
            m = (wl == key[0]) & (bl == key[1])
            sig0 = math.exp(key[0]) / 4.2
            D += ndimage.gaussian_filter(self._splat(S[m], wts[m]), sig0 * math.exp(key[1]) / self.q) * (math.sqrt(2 * math.pi) * sig0 / self.q) / self.q
        med = np.median(wts / np.maximum(np.r_[1.0, np.linalg.norm(np.diff(S, axis=0), axis=1)], 1e-6))
        return D / max(med, 1e-9) * flow

    def _up(self, D):
        U = cv2.resize(np.asarray(D, np.float32), (self.lw * self.q, self.lh * self.q), interpolation=cv2.INTER_CUBIC)
        return np.maximum(U[: self.h, : self.w], 0)
