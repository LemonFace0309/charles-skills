# /// script
# dependencies = ["numpy", "scipy", "pillow"]
# ///
"""Y2K chrome: take a maker's wordmarks off a photographed object, so a real thing can be shown as itself with no
company's logo on the sheet. A public-domain photograph clears the photograph, not the trademark printed on the
object in it.

    uv run <style>/unmark.py <dir>/pic/object.png <dir>/pic/object-clean.png <dir>/marks.json

marks.json lists each mark, in the photograph's own px (read them off `print.mjs grid` and multiply out):

    [{"box": [345, 1046, 1090, 1166], "mask": "bright", "over": 34, "grow": 7, "grain": [350, 1000, 1085, 1044]},
     {"box": [490, 1284, 954, 1438], "mask": "stadium", "shape": [508, 1312, 936, 1422],
      "extra": [[758, 1294, 784, 1332]], "grain": [560, 1428, 900, 1496]}]

- "box" (x0, y0, x1, y1): the patch worked on, a little larger than the mark.
- "mask": "bright" masks only what is brighter than the patch's median by "over" (0 to 255), grown by "grow" px: a
  light wordmark printed on a dark lens, with the lens between the letters left as photographed. "stadium" masks a
  whole pill, "shape", plus any "extra" boxes: a name moulded into the shell.
- "grain" (x0, y0, x1, y1): a plain patch of the same material beside the mark, whose grain is put back over the fill.

Under each mask the picture is filled from the mask's rim (a harmonic fill: the colours round it flow in and meet
smoothly, so a gradient across the plastic carries on), then gets the photograph's own grain back (a smooth fill on
a grainy photograph shows as a blurred patch). The rim's colours are read off a blurred copy that never looks under
the mask: read sharp, each speck of grain on the rim smears inward as a streak. Nothing outside the masks changes,
and the alpha is kept.
"""
import json
import sys
import numpy as np
from PIL import Image
from scipy import ndimage, sparse
from scipy.sparse.linalg import spsolve

RIM_BLUR = 4.0     # px: how far the rim's colours are averaged before they flow in
GRAIN_BLUR = 8.0   # px: grain is whatever a blur this wide takes away (fine noise and the plastic's soft mottle)


def harmonic(img, mask):
    """Solve Laplace's equation under the mask, each channel, with the picture round it (blurred, the mask left out
    of the blur) as the boundary. Returns the fill; only what is under the mask is meant to be used."""
    h, w = mask.shape
    keep = (~mask).astype(np.float64)
    img = ndimage.gaussian_filter(img * keep[..., None], (RIM_BLUR, RIM_BLUR, 0)) / \
        np.maximum(ndimage.gaussian_filter(keep, RIM_BLUR), 1e-6)[..., None]
    idx = -np.ones((h, w), int)
    ys, xs = np.nonzero(mask)
    idx[ys, xs] = np.arange(len(ys))
    rows, cols, vals = [], [], []
    b = np.zeros((len(ys), img.shape[2]))
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = ys + dy, xs + dx
        inside = mask[ny, nx]
        rows.append(np.arange(len(ys))[inside]); cols.append(idx[ny[inside], nx[inside]]); vals.append(-np.ones(inside.sum()))
        b[~inside] += img[ny[~inside], nx[~inside]]
    A = sparse.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(ys),) * 2)
    A = (A + sparse.identity(len(ys)) * 4).tocsc()
    out = img.copy()
    for c in range(img.shape[2]):
        out[ys, xs, c] = spsolve(A, b[:, c])
    return out


def grain_of(img, patch, shape):
    """The patch's grain (what a GRAIN_BLUR px blur takes away), mirror-tiled to the shape asked for."""
    x0, y0, x1, y1 = patch
    p = img[y0:y1, x0:x1]
    g = p - ndimage.gaussian_filter(p, (GRAIN_BLUR, GRAIN_BLUR, 0), mode="reflect")
    ry, rx = -(-shape[0] // g.shape[0]), -(-shape[1] // g.shape[1])
    g = np.concatenate([g, g[::-1]], 0); g = np.concatenate([g, g[:, ::-1]], 1)
    return np.tile(g, (ry, rx, 1))[:shape[0], :shape[1]]


def main(src, out, marks):
    MARKS = json.load(open(marks))
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im).astype(np.float64)
    rgb = a[..., :3].copy()
    for m in MARKS:
        x0, y0, x1, y1 = m["box"]
        sub = rgb[y0:y1, x0:x1]
        if m["mask"] == "bright":
            over, grow = m.get("over", 34), m.get("grow", 7)
            mask = sub.max(-1) > np.median(sub.max(-1)) + over
        else:
            (sx0, sy0, sx1, sy1), extra = m["shape"], m.get("extra", [])
            yy, xx = np.mgrid[y0:y1, x0:x1]
            r = (sy1 - sy0) / 2
            cx = np.clip(xx, sx0 + r, sx1 - r)
            mask = np.hypot(xx - cx, yy - (sy0 + sy1) / 2) <= r
            for ex0, ey0, ex1, ey1 in extra:
                mask |= (xx >= ex0) & (xx < ex1) & (yy >= ey0) & (yy < ey1)
            grow = 0
        if grow:
            mask = ndimage.binary_dilation(mask, iterations=grow)
        mask[0] = mask[-1] = False; mask[:, 0] = mask[:, -1] = False
        fill = harmonic(sub, mask)
        fill = fill + grain_of(rgb, m["grain"], sub.shape[:2]) * mask[..., None]
        # a 1.5 px feather on the mask's rim, so the grain doesn't start on a line
        soft = ndimage.gaussian_filter(mask.astype(float), 1.5)[..., None] * mask[..., None]
        soft = np.maximum(soft, ndimage.binary_erosion(mask, iterations=3)[..., None].astype(float))
        rgb[y0:y1, x0:x1] = sub * (1 - soft) + fill * soft
        print(f"mark at {m['box']}: {int(mask.sum())} px filled")
    a[..., :3] = np.clip(rgb, 0, 255)
    Image.fromarray((a + 0.5).astype(np.uint8)).save(out)
    print(out)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])
