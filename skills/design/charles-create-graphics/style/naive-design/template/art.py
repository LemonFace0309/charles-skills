# A worked example of the hand's calls, small on purpose: a boat. Copy it to <dir>/art.py, keep its order of work
# (crayon fills, then pen lines, then paper pieces, then the title) and replace every shape with your own.
#   uv run <style>/hand.py <dir>/art.py --draft     a layout proof in seconds, pic/art-draft.png
#   uv run <style>/hand.py <dir>/art.py             the real marks, pic/art.png
# No imports: hand.py runs this file with its names in scope (the top of hand.py lists them).
# Units are px of the art, 2480 x 3508: twice the sheet's CSS px. (0, 0) is the top left.
rng = np.random.default_rng(7)                      # one generator: the same seed draws the same sheet
S = Sheet("#f2e8d2", seed=7)                        # the paper, tinted; another seed takes another part of the scan
COBALT, RED, YELLOW, GREEN, INK = "#2a3a9e", "#dc3b2a", "#f3b21b", "#2f9a52", "#17171b"

# CRAYON, loopy scribble: a sun. A coarse dry crayon (grain), pressure that comes and goes (vary).
sun = [(1880 + 250 * np.cos(q), 650 + 235 * np.sin(q)) for q in np.linspace(0, 6.28, 14, endpoint=False)]
S.crayon(loops(lumpy(sun, rng, 16), 80, rng), YELLOW, width=40, pressure=0.95, vary=0.8, stroke_var=0.3, grain=(0.45, 2.6))

# CRAYON, coloured in: the sail. The fill goes down BEFORE its outline, off register and over the line on the side
# the hand swings to (ends), its direction changed part way (split). A fine waxy crayon this time: no two fills
# on a sheet share one grain.
sail = [(1250, 900), (1300, 2040), (2010, 1990)]
colour_in(S, lumpy(sail, rng, 14), COBALT, rng, angles=(24, -50), split=8, spacing=30, width=44, grain=(0.15, 1.0))

# FELT PEN: the mast and the sail's outline. wobble() is the hand; extend() overshoots a join (positive px) or stops
# short of it (negative); the three sides are three strokes of two pen weights, and they do not quite close.
S.marker([wobble(extend(catmull([(1190, 2190), (1178, 1500), (1196, 800)]), 0, 46), rng)], INK, 34)
for (a, b), over, pen in zip([(sail[0], sail[1]), (sail[1], sail[2]), (sail[2], sail[0])], [(30, 44), (-22, 36), (18, -30)], [26, 30, 26]):
    S.marker([wobble(extend(resample(np.array([a, b], float), 4), *over), rng, drift=7)], INK, pen)

# CUT PAPER, torn: the hull, the biggest shape on the sheet. (x, y, 'c') is a corner; lumpy() makes the outline a
# hand's. torn + fringe tear the edge and show the paper's pale core; torn_vary and a negative first value in
# fringe_run make the tear change as it goes round (long bare runs, long white ones).
hull = [(330, 2170, 'c'), (1200, 2215), (2190, 2150, 'c'), (1940, 2560), (1520, 2660), (820, 2650), (500, 2520)]
S.cut(outline(lumpy(hull, rng, 18)), RED, seed=4, torn=22, fringe=40, fibres=0.45, torn_vary=0.7,
      fringe_run=(-0.25, 1.45, 520), lift=2.4, tex=2.4, mottle_size=70)

# CUT PAPER, scissors: a porthole glued on the hull and a flag at the masthead. No torn; a thin fringe and a few
# fibres on the cut; holes=[...] punches a hole through a piece.
port = [(1010 + 86 * np.cos(q), 2400 + 86 * np.sin(q)) for q in np.linspace(0, 6.28, 16, endpoint=False)]
S.cut(outline(lumpy(port, rng, 5)), "#f7f1e3", seed=9, facet=(24, 50), fringe=6, fibres=0.3, lift=1.6, core="#fdfcf8")
S.dot(1022, 2408, 34, INK)
flag = [(1196, 800, 'c'), (1205, 960, 'c'), (900, 895, 'c')]
S.cut(outline(lumpy(flag, rng, 7)), YELLOW, seed=12, facet=(110, 240), snip=(0.75, 0.98), fringe=6, fibres=0.4, lift=2.2)

# CRAYON, lines: the sea, two rows of scallops that run off both trims, no two the same length or height.
for row, (y0, amp, colour) in enumerate([(2760, 62, GREEN), (2890, 54, COBALT)]):
    xs = np.arange(-60, 2540, 3.0)
    wl = (250 + 30 * row) * (1 + 0.24 * noise1(len(xs), 3.0, 600, rng))
    ph = rng.uniform(0, 1) + np.cumsum(3.0 / wl)
    ys = y0 - amp * (1 + 0.28 * noise1(len(xs), 3.0, 450, rng)) * np.abs(np.sin(np.pi * ph))
    p = wobble(np.c_[xs, ys], rng, drift=9, drift_wl=420)
    S.crayon([p[i:i + 260] for i in range(0, len(p), 240)], colour, width=(40, 30)[row], pressure=0.95, seed=row + 1,
             vary=0.75, stroke_var=0.3, grain=((0.45, 2.6), (0.3, 1.6))[row])

# THE TITLE: a child's capitals, never a font. Drawn once to measure, then again scaled to the measure (2000 px
# here). Even gaps and a steady pen (track_j, weight_j) and nothing gone over twice (twice=0), so no letter touches
# the next or is heavier than the rest at phone size. A letter that reads as another gets a new seed, or its own
# shape through shapes={"S": (width, strokes)}.
kw = dict(track=0.33, track_j=0.14, weight_j=0.08, twice=0.0, size_j=0.085, base_j=0.04)
strokes, w = scrawl("SAIL DAY", 240, 3300, 300, np.random.default_rng(43), **kw)
k = min(1.0, 2000 / w)
strokes, w = scrawl("SAIL DAY", 240, 3300, 300 * k, np.random.default_rng(43), **kw)
S.marker(strokes, INK, 30, swell=0.22)

S.save()
