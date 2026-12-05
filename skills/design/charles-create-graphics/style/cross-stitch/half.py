"""Half-stitched: the cells of a chart not stitched yet stay PRINTED on the cloth as flat squares, the way a stamped
embroidery kit is sold, so one motif shows its chart above and its thread below. Splits a chart into the stitched
part (a chart for stitch.py) and an SVG of the printed squares on the same grid, the size of the sheet.

  python3 half.py <dir>/pic/motif.txt --done-from 21 --size 2480,3508 --origin 20,14 --cell 40 --at 12,32 \
      --color "#d4857a" --stitched <dir>/pic/motif-stitched.txt --svg <dir>/pic/printed.svg

--done-from: chart rows from this one down are stitched, the rows above it printed. The cut is a whole row, straight
across: a part-done row makes a mirrored motif look lopsided on a phone.
--size, --origin, --cell: the scene's output size and grid. --at: where the chart sits on the grid, as in the scene.
--color: the printed squares' ink, the thread's colour lightened about halfway to the cloth.
"""
import argparse

ap = argparse.ArgumentParser()
ap.add_argument('chart')
ap.add_argument('--done-from', type=int, required=True)
ap.add_argument('--size', default='2480,3508')
ap.add_argument('--origin', default='0,0')
ap.add_argument('--cell', type=float, required=True)
ap.add_argument('--at', default='0,0')
ap.add_argument('--inset', type=float, default=0.07, help='the gap round each printed square, a share of the cell')
ap.add_argument('--color', default='#d4857a')
ap.add_argument('--stitched', required=True)
ap.add_argument('--svg', required=True)
a = ap.parse_args()

rows = [l.rstrip('\n') for l in open(a.chart) if l.strip()]
W, H = [int(v) for v in a.size.split(',')]
ox, oy = [float(v) for v in a.origin.split(',')]
ax, ay = [int(v) for v in a.at.split(',')]


def done(r, c):
    return r >= a.done_from


stitched, squares = [], []
for r, line in enumerate(rows):
    out = ''
    for c, ch in enumerate(line):
        if ch == '.':
            out += '.'
        elif done(r, c):
            out += ch
        else:
            out += '.'
            squares.append((c, r))
    stitched.append(out)
open(a.stitched, 'w').write('\n'.join(stitched) + '\n')

g = a.cell * a.inset
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<g fill="{a.color}">']
for c, r in squares:
    x = ox + (ax + c) * a.cell + g
    y = oy + (ay + r) * a.cell + g
    svg.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{a.cell - 2 * g:.1f}" height="{a.cell - 2 * g:.1f}"/>')
svg += ['</g>', '</svg>']
open(a.svg, 'w').write('\n'.join(svg) + '\n')
print(f'{a.stitched}: {sum(l.count("#") for l in stitched)} stitched; {a.svg}: {len(squares)} printed squares')
