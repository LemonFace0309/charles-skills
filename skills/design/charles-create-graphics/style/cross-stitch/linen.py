# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""A plain-weave linen ground: warp and weft threads over and under each other, slubs, flecks, a soft mottle.

  uv run linen.py --w 2480 --h 3508 --color "#ece2cd" --holes 40,20,14 --out <dir>/pic/linen.jpg
        [--thread 5.0] [--strength 1.0] [--hole-strength 0.22] [--seed 1]

--w and --h are output px (the sheet at 2x). --holes cell,ox,oy draws the needle holes of the scene's stitch grid
(its "cell" and "origin"): faint dots where the threads part at every corner, so the cloth shows its grid the way
graph paper does. --thread is the thread pitch in output px (5 reads as fine linen at full size and as a flat tone
on a phone). --strength scales the weave's contrast (0.5 for a quieter cloth, and for a dyed one).
"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ap = argparse.ArgumentParser()
ap.add_argument('--w', type=int, default=2480); ap.add_argument('--h', type=int, default=3508)
ap.add_argument('--out', required=True); ap.add_argument('--color', default='#ece2cd')
ap.add_argument('--thread', type=float, default=5.0); ap.add_argument('--strength', type=float, default=1.0)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--holes', help='cell,ox,oy: the needle holes of a stitch grid (cell px, origin px), faint dots where '
                'the threads part at every corner, so the cloth shows its grid like graph paper')
ap.add_argument('--hole-strength', type=float, default=0.22)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)
W, H, p = a.w, a.h, a.thread

def noise1(n, scale, oct=3):
    out = np.zeros(n, np.float32)
    for o in range(oct):
        s = max(1, int(n / (scale / 2 ** o)) + 2)
        v = rng.normal(0, 1, s).astype(np.float32)
        out += np.interp(np.linspace(0, s - 1, n), np.arange(s), v) / 2 ** o
    return out / np.abs(out).max()

def noise2(h, w, scale):
    sh, sw = max(2, int(h / scale) + 2), max(2, int(w / scale) + 2)
    v = rng.normal(0, 1, (sh, sw)).astype(np.float32)
    z = ndi.zoom(v, (h / sh, w / sw), order=3)[:h, :w]
    return z / (np.abs(z).max() + 1e-6)

y = np.arange(H, dtype=np.float32)[:, None]; x = np.arange(W, dtype=np.float32)[None, :]
# Threads, not a checkerboard: each warp thread is a column of light with its own width and tone that swells and
# thins along its length (slubs); weft threads the same across. Where they cross, the upper one shows (half and half
# on average), which at this pitch reads as cloth rather than as a brick pattern.
def threads(n_px, along_px, pitch, horizontal):
    k = int(n_px / pitch) + 3
    centres = (np.arange(k) + 0.5 + rng.normal(0, 0.12, k)) * pitch
    widths = pitch * np.clip(rng.normal(0.62, 0.12, k), 0.35, 0.9)
    tone = rng.normal(0, 1, k)
    pos = np.arange(n_px, dtype=np.float32)
    idx = np.clip(np.searchsorted(centres, pos) , 1, k - 1)
    left, right = centres[idx - 1], centres[idx]
    near = np.where(pos - left < right - pos, idx - 1, idx)
    d = np.abs(pos - centres[near])
    # slubs: each thread's width varies along its length
    sl = noise2(along_px if horizontal else k, k if horizontal else along_px, 70) if False else None
    return near, d, widths, tone
nx, dx_, wx, tx = threads(W, H, p, False)
ny, dy_, wy, ty = threads(H, W, p, True)
slub_x = noise2(H // 4 + 2, len(wx), 18)       # along each warp thread (rows), one column a thread
slub_y = noise2(len(wy), W // 4 + 2, 18)
sx = np.repeat(slub_x, 4, 0)[:H][:, nx]                         # H x W
sy = np.repeat(slub_y, 4, 1)[:, :W][ny, :]
halfw_x = (wx[nx][None, :] * (1 + 0.35 * sx)) / 2
halfw_y = (wy[ny][:, None] * (1 + 0.35 * sy)) / 2
warp = np.clip(1 - (dx_[None, :] / halfw_x) ** 2, 0, 1) ** 0.5 * (1 + 0.06 * tx[nx][None, :] + 0.05 * sx)
weft = np.clip(1 - (dy_[:, None] / halfw_y) ** 2, 0, 1) ** 0.5 * (1 + 0.06 * ty[ny][:, None] + 0.05 * sy)
lum = np.maximum(warp, weft) * 0.7 + (warp + weft) * 0.15
weave = (lum - lum.mean()) * 0.14 * a.strength
# flecks: the short dark bits of stem that linen keeps
fl = np.zeros((H, W), np.float32)
n = int(W * H / 5000)
fy_, fx_ = rng.integers(0, H, n), rng.integers(0, W, n)
fl[fy_, fx_] = rng.uniform(0.4, 1.0, n)
fl = ndi.convolve1d(fl, np.ones(int(p * 2.2)) / 2, axis=int(rng.integers(0, 2)))
fl = ndi.gaussian_filter(fl, 0.7)
mott = noise2(H, W, 220) * 0.025 + noise2(H, W, 40) * 0.012
base = np.array([int(a.color[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
weave = ndi.gaussian_filter(weave, 0.6)
img = base[None, None, :] * (1 + weave[..., None] + mott[..., None]) - fl[..., None] * 0.16 * a.strength * np.array([1.0, 1.05, 1.15])
if a.holes:
    c, hx, hy = [float(v) for v in a.holes.split(',')]
    gx = (x - hx) / c; gy = (y - hy) / c
    dxh = (gx - np.round(gx)) * c; dyh = (gy - np.round(gy)) * c
    r = np.sqrt(dxh ** 2 + dyh ** 2)
    hole = np.clip(1 - r / (c * 0.075), 0, 1) ** 1.5
    hole *= 1 + 0.25 * noise2(H, W, 30)
    img = img * (1 - a.hole_strength * hole[..., None] * np.array([1.0, 1.04, 1.1]))
Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)).save(a.out, quality=94)
print(f'{a.out}: {W}x{H}')
