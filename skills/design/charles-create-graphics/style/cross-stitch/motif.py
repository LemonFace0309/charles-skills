"""Clean a motif read from a pattern-book chart: crop it, find its mirror axis, make it exactly symmetric, drop strays.

  python3 motif.py <dir>/work/raw.txt <dir>/pic/motif.txt --crop x0,y0,x1,y1 [--sym x|d4] [--from left|right|vote]
        [--strays 1] [--pad 0] [--vote 0.5]

--crop is in cells (read them off `chartview.py`). --sym x mirrors left-right about the best axis and prints how
well the two halves agreed; d4 makes the motif the same under all eight turns and flips of a square (an eight-petal
rose), trying squares near the crop and keeping the one that agrees best. --from right|left keeps the whole of that half and mirrors it (a band's frame often cuts a motif's other side);
the default, vote, keeps a cell that is filled in either half. --strays n drops a filled cell with fewer than n filled
neighbours. Use --sym only where the original is symmetric: it hides a 400-year-old woodcut's slips, and it would
flatten a motif that was drawn lopsided on purpose.
"""
import sys
import numpy as np
args = sys.argv[1:]
src, dst = args[0], args[1]
opt = lambda k, d=None: args[args.index(k) + 1] if k in args else d
rows = [r.rstrip('\n') for r in open(src) if r.strip()]
w = max(len(r) for r in rows)
g = np.array([[c not in '. ' for c in r.ljust(w, '.')] for r in rows])
if opt('--crop'):
    x0, y0, x1, y1 = [int(v) for v in opt('--crop').split(',')]
    g = g[y0:y1, x0:x1]
sym = opt('--sym')
def best_axis(g):
    h, w = g.shape
    best = None
    for twice in range(w // 2, 3 * w // 2):         # axis at twice/2 (half cells allowed)
        agree = n = 0
        for x in range(w):
            xm = twice - 1 - x
            if 0 <= xm < w:
                agree += (g[:, x] == g[:, xm]).sum(); n += h
        if n > h * w * 0.6:
            s = agree / n
            if best is None or s > best[0]: best = (s, twice)
    return best
if sym == 'x':
    s, twice = best_axis(g)
    print(f'axis at {twice / 2:.1f}, agreement {s:.3f}', file=sys.stderr)
    h, w = g.shape
    src_ = opt('--from', 'vote')
    odd = twice % 2                               # an odd count has a middle column on the axis
    left, mid, right = g[:, :twice // 2], g[:, twice // 2:twice // 2 + odd], g[:, twice // 2 + odd:]
    if src_ == 'right':                           # the whole right half, mirrored: a band's frame often cuts a motif's other side
        g = np.concatenate([right[:, ::-1], mid, right], 1)
    elif src_ == 'left':
        g = np.concatenate([left, mid, left[:, ::-1]], 1)
    else:                                         # vote: as wide as the narrower half; a cell is filled when either image is
        n = min(left.shape[1], right.shape[1])
        both = left[:, left.shape[1] - n:] | right[:, :n][:, ::-1]
        g = np.concatenate([both, mid, both[:, ::-1]], 1)
elif sym == 'd4':
    # the crop is only roughly centred: try nearby squares and keep the one the eight turns and flips agree on most
    full = np.array([[c not in '. ' for c in r.ljust(w, '.')] for r in rows])
    X0, Y0, X1, Y1 = [int(v) for v in opt('--crop').split(',')] if opt('--crop') else (0, 0, w, len(rows))
    best = None
    for n in range(min(X1 - X0, Y1 - Y0) - 3, min(X1 - X0, Y1 - Y0) + 4):
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                x0_, y0_ = X0 + dx, Y0 + dy
                if x0_ < 0 or y0_ < 0 or x0_ + n > full.shape[1] or y0_ + n > full.shape[0]: continue
                c = full[y0_:y0_ + n, x0_:x0_ + n].astype(float)
                tr = [np.rot90(c, k) for k in range(4)] + [np.rot90(c.T, k) for k in range(4)]
                agree = np.mean([(t == c).mean() for t in tr[1:]])
                if best is None or agree > best[0]: best = (agree, x0_, y0_, n)
    agree, x0_, y0_, n = best
    print(f'd4 square at {x0_},{y0_} size {n}, agreement {agree:.3f}', file=sys.stderr)
    g = full[y0_:y0_ + n, x0_:x0_ + n]
    f = g.astype(float)
    acc = sum(np.rot90(f, k) for k in range(4)) + sum(np.rot90(f.T, k) for k in range(4))
    g = acc / 8 >= float(opt('--vote', '0.5'))
k = int(opt('--strays', '0'))
if k:
    # a filled cell with fewer than k filled 8-neighbours is a stray
    p = np.pad(g, 1)
    nb = sum(np.roll(np.roll(p, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)[1:-1, 1:-1]
    g = g & (nb >= k)
pad = int(opt('--pad', '0'))
if pad: g = np.pad(g, pad)
with open(dst, 'w') as f:
    for r in g: f.write(''.join('#' if v else '.' for v in r) + '\n')
print(f'{dst}: {g.shape[1]} x {g.shape[0]}', file=sys.stderr)
