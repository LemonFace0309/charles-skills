# /// script
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Y2K chrome: cut an object photographed on a white sweep. The background is the near-white region connected to
the border; the edge is softened by how far each pixel is from white, and the white is taken back out of the edge
pixels, so a translucent rim keeps its colour and shows no pale fringe on a coloured ground.

    uv run <style>/sweep.py <photograph> <dir>/pic/object.png [--tol 18] [--soft 30] [--trim]

--tol is how far from white still counts as background (0 to 255): raise it when a grey shadow under the object
survives, lower it when a pale part of the object goes. --soft is the width of the edge's ramp above --tol.
"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('out')
    ap.add_argument('--tol', type=float, default=18, help='how far from white still counts as background (0-255)')
    ap.add_argument('--soft', type=float, default=30, help='ramp width above --tol for the edge')
    ap.add_argument('--trim', action='store_true')
    a = ap.parse_args()
    im = Image.open(a.src).convert('RGB')
    x = np.asarray(im, np.float32)
    dist = (255 - x).max(axis=2)                 # 0 = white
    bg = dist < a.tol
    lab, n = ndimage.label(bg)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    outside = np.isin(lab, list(border))
    # grow the outside a little into the ramp, then make alpha from distance to white there
    near = ndimage.binary_dilation(outside, iterations=3)
    alpha = np.where(outside, 0.0, 1.0)
    ramp = np.clip((dist - a.tol) / a.soft, 0, 1)
    alpha = np.where(near & ~outside, np.minimum(alpha, ramp), alpha)
    alpha = ndimage.gaussian_filter(alpha, 0.6)
    # remove the white from semi-transparent edge pixels (un-premultiply against white)
    al = np.clip(alpha, 1e-3, 1)[..., None]
    rgb = np.clip((x - 255 * (1 - al)) / al, 0, 255)
    rgba = np.dstack([rgb, alpha[..., None] * 255]).astype(np.uint8)
    out = Image.fromarray(rgba)
    if a.trim:
        out = out.crop(out.getbbox())
    out.save(a.out)
    print(f'{a.out}: {out.size}')


if __name__ == '__main__':
    main()
