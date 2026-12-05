# /// script
# dependencies = ["numpy", "scipy", "pillow", "opencv-python-headless"]
# ///
"""A worked STILL LIFE, every call of airbrush.py once: a lacquered bottle on a sprayed floor. Change the profile,
the paints and the coats for your own subject; keep the order (backdrop, shadows, the object coat by coat, highlights).
Run it from the piece's folder, beside a copy of airbrush.py:   uv run paint.py   (writes pic/paint.png)"""
import os
import numpy as np
from airbrush import Air, smooth

HERE = os.path.dirname(os.path.abspath(__file__))
LEAD, SECOND, INK, WHITE = "#ff3f8f", "#143dda", "#141414", "#fbfaf6"   # the pair from airbrush.md step 3
W, H = 2480, 3508                                                       # the 1240 x 1754 sheet at twice its size
ab = Air(W, H, seed=11)
X, Y = ab.X, ab.Y

# The form: radius (px) at heights from the foot (0) to the lip (1). It stands on y = 3150 and its lip is at y = 1500.
f = ab.revolve(cx=1500, foot=3150, lip=1500, heights=[0, 0.05, 0.5, 0.62, 0.74, 0.92, 1], radii=[380, 420, 420, 360, 150, 135, 160])

# 1. Backdrop: ONE freehand sweep from the floor up, the object masked off. A freehand coat is where spatter belongs.
sweep = 1.8 * smooth(1700, 3350, Y) ** 1.2 * (1 - f.body)
ab.coat(ab.hand(sweep, mottle=0.10, passes=2, streak=0.05), LEAD, spatter=0.004)

# 2. Shadows: the cast shadow sprayed loose in the second paint, and a tight dark one where the foot meets the floor.
ab.glow(ab.ellipse(f.cx + 420, f.foot + 40, 700, 90, -4) * (1 - f.body), sigma=60, level=1.0, color=SECOND, spatter=0.0)
ab.glow(ab.ellipse(f.cx + 25, f.foot + 22, f.r0 * 1.08, 32), sigma=16, level=1.5, color=INK, mottle=0.05, spatter=0.0)

# 3. The object through ONE frisket: cut it once, then pass wander=0 so every coat shares that edge. No spatter inside.
m = ab.cut(f.body)
ab.frisket(m, 1.6 * smooth(0.30, 0.75, f.h), LEAD, wander=0, passes=90, spatter=0.0)             # the lead paint from the shoulder up
ab.frisket(m, 1.7 * (1 - smooth(0.25, 0.60, f.h)) ** 1.3, SECOND, wander=0, passes=90, spatter=0.0)  # the second paint from the foot; they mix between
shade = 0.95 * (1 - f.lam) ** 1.7 * (1 - 0.7 * np.exp(-((f.u - 0.90) / 0.075) ** 2))             # the shadow side, less at the far rim
ab.frisket(m, shade, INK, wander=0, lip=0.05, spatter=0.0)
ab.frisket(m, 0.8 * np.exp(-((f.u - 0.90) / 0.06) ** 2) * smooth(0.02, 0.12, f.h), LEAD, wander=0, lip=0, spatter=0.0)  # light bounced into the far rim
ab.frisket(m, 0.55 * f.spec ** 14, WHITE, wander=0, lip=0, spatter=0.0)                           # the sheen

# 4. Highlights last, in white: a window reflected on the lit side through its own cut mask, crisp toward the light.
#    Only for a skin that mirrors, as this lacquer does (airbrush.md step 2); a thing made by hand stops at the sheen.
win = ((f.theta > -1.0) & (f.theta < -0.5) & (f.h > 0.18) & (f.h < 0.48)).astype(np.float32) * f.body
wcut = ab.cut(win, wander=0.8, size=40)
ab.frisket(wcut, (0.6 + 1.9 * smooth(-0.5, -0.95, f.theta)) * wcut, WHITE, wander=0, lip=0.2, lip_sigma=7, spatter=0.0)
ab.line([(f.cx - 95, 1640), (f.cx - 100, 1900), (f.cx - 92, 2100)], 14, WHITE, taper=0.8, spatter=0.0)   # one glint up the neck

ab.save(os.path.join(HERE, "pic", "paint.png"))
print("ok")
