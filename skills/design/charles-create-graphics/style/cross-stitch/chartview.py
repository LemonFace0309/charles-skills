"""View a stitch chart (.txt) with numbered rows and columns, to read a crop or a cell off it.

  python3 chartview.py <chart.txt> <out.png> [--crop x0,y0,x1,y1] [--px 12]

Every tenth line is red and numbered, every fifth blue.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
args = sys.argv[1:]
src, out = args[0], args[1]
px = int(args[args.index('--px') + 1]) if '--px' in args else 12
rows = [r.rstrip('\n') for r in open(src) if r.strip()]
w = max(len(r) for r in rows)
g = np.array([[c not in '. ' for c in r.ljust(w, '.')] for r in rows])
x0, y0 = 0, 0
if '--crop' in args:
    x0, y0, x1, y1 = [int(v) for v in args[args.index('--crop') + 1].split(',')]
    g = g[y0:y1, x0:x1]
h, w = g.shape
M = 28
im = Image.new('RGB', (w * px + M, h * px + M), 'white')
d = ImageDraw.Draw(im)
for j in range(h):
    for i in range(w):
        if g[j, i]: d.rectangle([M + i * px, M + j * px, M + (i + 1) * px - 1, M + (j + 1) * px - 1], fill=(40, 36, 32))
for i in range(0, w + 1):
    c = (230, 60, 50) if (i + x0) % 10 == 0 else (120, 170, 220) if (i + x0) % 5 == 0 else (225, 225, 225)
    d.line([M + i * px, M, M + i * px, M + h * px], fill=c, width=1)
    if (i + x0) % 10 == 0: d.text((M + i * px + 2, 2), str(i + x0), fill=(200, 40, 30))
for j in range(0, h + 1):
    c = (230, 60, 50) if (j + y0) % 10 == 0 else (120, 170, 220) if (j + y0) % 5 == 0 else (225, 225, 225)
    d.line([M, M + j * px, M + w * px, M + j * px], fill=c, width=1)
    if (j + y0) % 10 == 0: d.text((2, M + j * px + 2), str(j + y0), fill=(200, 40, 30))
im.save(out)
