#!/usr/bin/env python3
"""Magazine cover: the portrait at the sheet's shape, and the backdrop mask that lets type sit behind the head.

    python3 -I <style>/portrait.py fit <photograph> --out <dir>/pic/portrait.jpg [--zoom 1.2] [--focus 0.5,0.3]
                                       [--at 0.5,0.36] [--mirror] [--black 0.03] [--white 0.97] [--carry]
    python3 -I <style>/portrait.py read <dir>/pic/portrait.jpg <dir>/pic/matte.png --letters 6
    python3 -I <style>/portrait.py mask <dir>/pic/matte.png [<dir>/pic/matte-head.png] --out <dir>/pic/backdrop.png
    python3 -I <style>/portrait.py clean <dir>/pic/portrait.jpg <dir>/pic/matte.png [--edge left|right|both] [--specks]

fit    Black and white, cropped to 3:4 at up to 2160 x 2880 (the sheet at 2x). --focus is a point of the photograph
       (fractions of it), --at is where on the sheet that point goes, --zoom is how much larger than just covering
       the sheet. Where the crop would run past the photograph it stops at the edge, unless --carry: then the
       photograph's edge is carried outward with its own grain, which only works on an edge that is all plain
       backdrop. --black and --white are the tones that print as black and as paper (fractions of the range).
read   What the composition needs, in sheet px (1080 x 1440): the backdrop's tone and how plain it is, the head's
       top, how many letters of a title of --letters letters the head hides, and where the foot is clear.
mask   The backdrop as a mask (white, with the backdrop as its alpha: 1 - matte), which cover.css reads as --backdrop.
       Given a second matte (the head alone, cut again with matte.py's --box), each pixel takes the larger of the two.
clean  On a pale paper backdrop only: lifts a darker band along an edge (a paper roll's side) to the paper's own
       level and, with --specks, takes dust specks off. Only backdrop pixels change (the matte says which).

The matte comes from the kit's one cut-out tool, run on the FITTED portrait so the two line up:
    uv run <kit>/fusion/matte.py <dir>/pic/portrait.jpg --out <dir>/work/figure.png --matte <dir>/pic/matte.png --pull 0
"""
import argparse

import numpy as np
from PIL import Image, ImageFilter, ImageOps

Image.MAX_IMAGE_PIXELS = None
SHEET_W, SHEET_H = 1080, 1440


def pair(text):
    x, y = (float(v) for v in text.split(','))
    return x, y


def blur(x, r):
    """A Gaussian blur of a 0-255 array (PIL blurs 8-bit images only)."""
    return np.asarray(Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), dtype=np.float32)


def carry(a, left, top, right, bottom):
    """Pad a grey picture by carrying each edge outward: the edge's own level along its length, with the grain measured
    in a strip beside it. Right for plain backdrop; a figure that touches the edge would be smeared."""
    rng = np.random.default_rng(7)

    def side(arr, px):                               # carries arr's top edge upward by px rows
        if px <= 0:
            return arr
        w = arr.shape[1]
        row = blur(arr[:10].mean(0, keepdims=True), 12)
        strip = arr[:60]
        grain = float((strip - blur(strip, 3)).std())
        return np.vstack([np.repeat(row, px, 0) + rng.normal(0, grain, (px, w)), arr])

    a = side(a, top)
    a = side(a[::-1], bottom)[::-1]
    a = side(a.T, left).T
    a = side(a.T[::-1], right)[::-1].T
    return a


def fit(a):
    im = ImageOps.exif_transpose(Image.open(a.photograph))
    if a.mirror:
        im = ImageOps.mirror(im)
    g = np.asarray(im.convert('L')).astype(np.float32)
    H, W = g.shape
    cw = min(W, H * 3 / 4) / a.zoom
    ch = cw * 4 / 3
    (fx, fy), (ax, ay) = a.focus, a.at
    x0, y0 = fx * W - ax * cw, fy * H - ay * ch
    if a.carry:
        pad = [max(0, round(-x0)), max(0, round(-y0)), max(0, round(x0 + cw - W)), max(0, round(y0 + ch - H))]
        if any(pad):
            g = carry(g, *pad)
            x0, y0 = x0 + pad[0], y0 + pad[1]
            print(f'carried the backdrop outward: left {pad[0]}, top {pad[1]}, right {pad[2]}, bottom {pad[3]} px. Look at each carried edge at full size')
    else:
        x0, y0 = min(max(x0, 0), W - cw), min(max(y0, 0), H - ch)
    box = (round(x0), round(y0), round(x0 + cw), round(y0 + ch))
    out = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).crop(box)
    if a.black > 0 or a.white < 1:
        lo, hi = a.black * 255, a.white * 255
        out = out.point(lambda v: max(0, min(255, round((v - lo) * 255 / (hi - lo)))))
    w = out.width
    if w >= 2 * SHEET_W:
        out = out.resize((2 * SHEET_W, 2 * SHEET_H), Image.LANCZOS)
    else:
        out = out.resize((w, round(w * 4 / 3)), Image.LANCZOS)
    out.save(a.out, quality=93)
    note = '' if w >= 2 * SHEET_W else f' (under {2 * SHEET_W}: it prints softer than the type. PROBLEM under {SHEET_W}: find a larger file or zoom out)' if w < SHEET_W else f' (under {2 * SHEET_W}: a little softer than the type at full size)'
    print(f'{a.out}: {out.width} x {out.height} px, from x {box[0]} to {box[2]}, y {box[1]} to {box[3]} of the {W} x {H} photograph{note}')


def load_pair(portrait, matte):
    g = np.asarray(Image.open(portrait).convert('L')).astype(np.float32)
    m = Image.open(matte).convert('L')
    if m.size != (g.shape[1], g.shape[0]):
        print(f'PROBLEM: the matte is {m.size[0]} x {m.size[1]} and the portrait {g.shape[1]} x {g.shape[0]}. Make the matte from the fitted portrait')
        m = m.resize((g.shape[1], g.shape[0]), Image.LANCZOS)
    return g, np.asarray(m).astype(np.float32) / 255


def read(a):
    g, m = load_pair(a.portrait, a.matte)
    H, W = g.shape
    k = SHEET_H / H
    back, fig = m < 0.5, m > 0.5
    vals = g[back] / 255
    tone = float(np.median(vals))                    # the median, so a hard flash shadow on a paper wall does not count against it
    near = float((np.abs(vals - tone) < 0.2).mean())
    kind = 'pale and plain: the colour can be the masthead, the wall or a split tone' if tone > 0.65 and near >= 0.7 else \
        'dark and plain: a masthead in the colour or in white, or a split tone; never the wall' if tone < 0.3 and near >= 0.7 else \
        'busy or mid-grey: a masthead in the colour or in white, laid flat (.behind.over), or a split tone; never the wall'
    print(f'backdrop: {100 * back.mean():.0f}% of the sheet, tone {tone:.2f}, {100 * near:.0f}% of it within 0.2 of that: {kind}')
    rows = np.where(fig.mean(1) > 0.01)[0]
    if not len(rows):
        print('PROBLEM: the matte is empty')
        return
    top = rows[0] * k
    print(f'head: its top is at y {top:.0f}')

    def band(y0, y1):
        cols = np.where(fig[round(y0 / k):round(y1 / k)].any(0))[0]
        return (cols[0] * SHEET_W / W, cols[-1] * SHEET_W / W) if len(cols) else None

    pitch = 972 / max(1, a.letters)                  # a fitted masthead: its letters share the 972 px between the margins,
    cap = 1.45 * pitch                               # and its capitals are about 1.45 times as tall as a letter is wide
    b = band(54, 54 + cap)
    if b:
        hid = (b[1] - b[0]) / pitch
        share = min(1, max(0, (54 + cap - top) / cap))
        print(f'masthead of {a.letters} letters (about y 54 to {54 + cap:.0f}): the figure covers x {b[0]:.0f} to {b[1]:.0f} there and hides about {hid:.1f} letters, '
              f'up to {100 * share:.0f}% of their height' + ('' if hid <= 1.5 else '  PROBLEM: over a letter and a half. Lower or shrink the head (fit --at, --zoom) and matte again')
              + ('' if share <= 0.85 else '  PROBLEM: the hidden letters keep under 15% of their height above the head. Lower the head (fit --at)'))
    else:
        print(f'masthead of {a.letters} letters (about y 54 to {54 + cap:.0f}): PROBLEM: the head stops below it, so nothing sits behind the head. Raise or enlarge the head (fit --at, --zoom)')
    f = band(1150, 1386)
    if f:
        left = f'backdrop from the left margin to x {f[0]:.0f}' if f[0] > 54 else 'the figure runs to the left edge'
        right = f'backdrop from x {f[1]:.0f} to the right margin' if f[1] < SHEET_W - 54 else 'the figure runs to the right edge'
        print(f'foot band (y 1150 to 1386): {left}; {right}')


def mask(a):
    m = np.asarray(Image.open(a.matte[0]).convert('L'))
    for extra in a.matte[1:]:                        # a second pass on the head alone: whichever matte found the hair keeps it
        e = Image.open(extra).convert('L')
        if e.size != (m.shape[1], m.shape[0]):
            print(f'PROBLEM: {extra} is {e.size[0]} x {e.size[1]}, not the first matte\'s {m.shape[1]} x {m.shape[0]}: skipped')
            continue
        m = np.maximum(m, np.asarray(e))
    rgba = Image.new('RGBA', (m.shape[1], m.shape[0]), (255, 255, 255, 0))
    rgba.putalpha(Image.fromarray(255 - m))
    rgba.save(a.out)
    print(f'{a.out}: the backdrop is {100 * (1 - m.mean() / 255):.0f}% of the sheet')


def vavg(x, r=60):
    """The mean of each column over 2r + 1 rows around each row (a box filter down the picture only)."""
    c = np.cumsum(np.pad(x, ((r + 1, r), (0, 0)), mode='edge'), axis=0, dtype=np.float64)
    return ((c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1)).astype(np.float32)


def clean(a):
    g, m = load_pair(a.portrait, a.matte)
    bg = 1 - m
    out = g.copy()
    width = round(a.width * g.shape[1])
    lifted = 0.0
    for side in (('left', 'right') if a.edge == 'both' else (a.edge,) if a.edge else ()):
        v, b = (out, bg) if side == 'left' else (out[:, ::-1], bg[:, ::-1])
        # the backdrop's own level down the picture, lifted (never darkened) to its level one edge-width in
        lvl = vavg(v * b) / np.maximum(vavg(b), 1e-3)
        gain = np.clip(lvl[:, width:width + 1] / np.maximum(lvl[:, :width], 1), 1, 2.2)
        ramp = np.clip((width - np.arange(width)) / max(1, width * 0.27), 0, 1)[None, :]
        gain = 1 + (gain - 1) * ramp
        v[:, :width] = v[:, :width] * (1 + (gain - 1) * b[:, :width])
        lifted = max(lifted, float((gain - 1).max()))
    specks = 0
    if a.specks:
        # much darker than a closing (max then min, 11 px) of the picture, on the backdrop alone. A closing would also
        # cut single hairs that cross the backdrop: leave --specks off where loose hair flies
        img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
        closed = np.asarray(img.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.MinFilter(11))).astype(np.float32)
        hit = ((closed - out) > 24) & (bg > 0.97)
        hit = np.asarray(Image.fromarray((hit * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
        hit &= bg > 0.9
        out = np.where(hit, closed, out)
        specks = int(hit.sum())
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(a.out or a.portrait, quality=93)
    print(f'{a.out or a.portrait}: edge lifted by up to {100 * lifted:.0f}%, {specks} px of specks taken off')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('fit')
    p.add_argument('photograph'); p.add_argument('--out', required=True)
    p.add_argument('--zoom', type=float, default=1.0); p.add_argument('--focus', type=pair, default=(0.5, 0.5)); p.add_argument('--at', type=pair, default=(0.5, 0.5))
    p.add_argument('--mirror', action='store_true'); p.add_argument('--carry', action='store_true')
    p.add_argument('--black', type=float, default=0.0); p.add_argument('--white', type=float, default=1.0)
    p.set_defaults(run=fit)
    p = sub.add_parser('read'); p.add_argument('portrait'); p.add_argument('matte'); p.add_argument('--letters', type=int, default=6, help="the title's letters"); p.set_defaults(run=read)
    p = sub.add_parser('mask'); p.add_argument('matte', nargs='+'); p.add_argument('--out', required=True); p.set_defaults(run=mask)
    p = sub.add_parser('clean'); p.add_argument('portrait'); p.add_argument('matte'); p.add_argument('--out')
    p.add_argument('--edge', choices=['left', 'right', 'both']); p.add_argument('--width', type=float, default=0.06, help='the band, as a share of the width')
    p.add_argument('--specks', action='store_true'); p.set_defaults(run=clean)
    a = ap.parse_args()
    a.run(a)


if __name__ == '__main__':
    main()
