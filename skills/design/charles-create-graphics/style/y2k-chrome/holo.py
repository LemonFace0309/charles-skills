# /// script
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Y2K chrome: a sheet of holographic foil as a poster's whole ground. A pastel thin-film rainbow flowing over a slow
field, diagonal sheens and a fine brushed grain, pale enough for dark type and a photographed object to sit on.

    uv run <style>/holo.py --out <dir>/pic/holo.jpg [--w 2480 --h 3508] [--seed 2] [--bands 2.2] [--pastel 0.8]

--w and --h are twice the sheet's CSS size (the kit renders at 2x). --seed moves the bands: two sheets in one job
take two seeds. --bands is how many times the rainbow turns across the sheet (above 3 it reads as stripes);
--pastel 0.8 is the palest that still reads as foil (lower is more colour).
"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--w', type=int, default=2480); ap.add_argument('--h', type=int, default=3508)
    ap.add_argument('--seed', type=int, default=2); ap.add_argument('--bands', type=float, default=2.2)
    ap.add_argument('--pastel', type=float, default=0.8); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    W, H = a.w, a.h
    sw, sh = W // 8, H // 8
    def field(sigma):
        n = rng.standard_normal((sh, sw)).astype(np.float32)
        n = ndimage.gaussian_filter(n, sigma, mode='wrap')
        return n / (n.std() + 1e-6)
    u = 0.65 * field(sw / 5) + 0.35 * field(sw / 11)
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    u = u * 0.32 + (xx / sw * 0.55 + yy / sh * 0.85)
    ph = u * a.bands
    P = a.pastel
    base = np.array([0.86, 0.84, 0.93])
    amp = np.array([0.16, 0.17, 0.10]) * (1.6 - P)
    d = np.array([0.00, 0.30, 0.62])
    col = base + amp * np.cos(2 * np.pi * (ph[..., None] + d))
    # diagonal sheens
    s = (xx / sw) * 0.8 - (yy / sh) * 0.6
    sheen = np.exp(-((np.mod(s * 2.2 + 0.15 * u, 1.0) - 0.5) / 0.07) ** 2)
    col = col + sheen[..., None] * 0.10
    img = Image.fromarray((np.clip(col, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.Resampling.BICUBIC)
    x = np.asarray(img, np.float32) / 255
    # brushed foil grain: fine noise stretched along one direction
    g = rng.standard_normal((H, W)).astype(np.float32)
    g = ndimage.gaussian_filter(g, (0.6, 6.0))
    g = g / (g.std() + 1e-6)
    x = x * (1 + g[..., None] * 0.018)
    Image.fromarray((np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)).save(a.out, quality=94)
    print(f'{a.out}: {W}x{H}')


if __name__ == '__main__':
    main()
