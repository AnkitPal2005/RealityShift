"""Brain Blitz - Bakery Kitchen Spot the Difference (11.5s, English-only global).

A warm bakery at sunrise, drawn with the shaded kit core/shade.py: the baker rolls dough, the brick oven burns and a
cat reaches for the cupcakes, all moving from frame 0.

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (330, 247): the baker's moustache is missing in B
  2. MEDIUM (548, 282): the hanging oven mitt is green in A, purple in B
  3. HARD   (876, 462): the fourth cupcake has no cherry in B

Usage:  python games/spot_bakery_01.py            -> output/spot_bakery_01/spot_bakery_01.mp4
        python games/spot_bakery_01.py --preview  -> preview stills only
"""
import math
import os
import random
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402
from shade import box, darker, form, line, orb, soft, tube  # noqa: E402

sd.NAME = "spot_bakery_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
BEAT_NO = 56
STYLE = "house"
sd.DUR = 11.5
sd.PUZZLE_END = 6.0
LOOP_T = 10.9
sd.PROMPT_TIMER = "HOW MANY DID YOU FIND? 1, 2 OR 3?"
sd.PROMPT_END = "COMMENT 1, 2 OR 3!"
sd.DIFFS = [
    (330, 247, 58, 6.6, "EASY"),
    (548, 282, 52, 7.6, "MEDIUM"),
    (876, 462, 32, 8.6, "HARD!"),
]
sd.MAG_POS = (800, 250)
sd.BOKEH = [(x, y, r, sp, random.Random(i).choice([(1, 0.75, 0.35), (1, 0.55, 0.35), (1, 0.92, 0.75)]))
            for i, (x, y, r, sp, _) in enumerate(sd.BOKEH)]

text_c = sd.text_c
WHITE, CREAM = (0.97, 0.96, 0.94), (1.0, 0.93, 0.80)
SKIN = (0.94, 0.72, 0.56)
WOOD, WOOD_D = (0.80, 0.54, 0.31), (0.52, 0.31, 0.18)
CRUST = (0.85, 0.55, 0.24)
BROWN = (0.36, 0.20, 0.12)
STEEL = (0.74, 0.77, 0.82)
RED = (0.88, 0.16, 0.18)
CAT = (0.95, 0.60, 0.26)
FROST = ((0.98, 0.62, 0.74), (0.50, 0.29, 0.18), (0.98, 0.62, 0.74), (1.0, 0.96, 0.90), (0.50, 0.29, 0.18))

_lin = sd.lin


def warm_lin(ctx, x0, y0, x1, y1, stops):
    """The engine's purple page behind the panels becomes chocolate and caramel for this Short."""
    if y1 == sd.H:
        stops = [(0, (0.36, 0.15, 0.09)), (0.5, (0.50, 0.25, 0.12)), (1, (0.20, 0.08, 0.07))]
    return _lin(ctx, x0, y0, x1, y1, stops)


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "ONLY SHARP EYES!", sd.W / 2, 128, 96, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "FIND 3 DIFFERENCES IN 6 SECONDS", sd.W / 2, 205, 46, (1, 1, 1), sw=8, alpha=alpha)


# ---------------------------------------------------------------- still parts (drawn once)
def loaf(ctx, x, y, w, h, col=CRUST):
    form(ctx, [(x - w, y), (x - w * 1.02, y - h * 0.6), (x - w * 0.5, y - h), (x + w * 0.5, y - h),
               (x + w * 1.02, y - h * 0.6), (x + w, y)], col, [(x - w * 0.3, y - h * 0.8, w * 0.7, h * 0.35, CREAM, 0.6)])
    for k in (-0.45, 0.0, 0.45):
        line(ctx, [(x + w * k - 7, y - h * 0.9), (x + w * k + 7, y - h * 0.45)], 4, CREAM, 0.85)


def still(ctx):
    lin = _lin
    ctx.set_source(lin(ctx, 0, 0, 0, 440, [(0, (0.93, 0.74, 0.50)), (1, (0.99, 0.87, 0.68))]))
    ctx.rectangle(0, 0, 960, 640)
    ctx.fill()
    rnd = random.Random(4)
    for r in range(8):                                         # glazed wall tiles
        for c in range(-1, 17):
            x, y = c * 62 + (31 if r % 2 else 0), r * 56
            u = rnd.uniform(-0.03, 0.03)
            box(ctx, x + 2, y + 2, 58, 52, 5, (0.96 + u, 0.82 + u, 0.62 + u), edge=0)
    soft(ctx, 120, 150, 520, 420, (1, 0.97, 0.80), 0.60)
    soft(ctx, 960, 20, 380, 300, (0.35, 0.12, 0.05), 0.45)
    # window with the sunrise
    box(ctx, 22, 44, 176, 196, 10, WOOD_D)
    ctx.set_source(lin(ctx, 0, 56, 0, 228, [(0, (0.46, 0.70, 0.95)), (0.6, (1.0, 0.82, 0.60)), (1, (1.0, 0.62, 0.42))]))
    ctx.rectangle(34, 56, 152, 172)
    ctx.fill()
    ctx.save()
    ctx.rectangle(34, 56, 152, 172)
    ctx.clip()
    soft(ctx, 130, 176, 110, 110, (1, 0.97, 0.70), 1.0)
    orb(ctx, 130, 178, 24, 24, (1.0, 0.88, 0.45), edge=0)
    for x, w, h in ((34, 42, 56), (74, 34, 38), (106, 46, 48), (150, 40, 66)):
        box(ctx, x, 228 - h, w, h + 8, 2, (0.62, 0.40, 0.46), edge=0)
        for k in range(2):
            ctx.set_source_rgb(1.0, 0.88, 0.55)
            ctx.rectangle(x + 8 + k * 16, 228 - h + 12, 7, 10)
            ctx.fill()
    ctx.restore()
    for x, y, w, h in ((105, 56, 9, 172), (34, 138, 152, 9)):
        box(ctx, x, y, w, h, 3, WOOD_D, edge=1)
    box(ctx, 12, 232, 196, 16, 6, WOOD, edge=2)
    box(ctx, 44, 200, 34, 33, 6, (0.80, 0.40, 0.26))           # flower pot on the sill
    for dx, dy, c in ((-12, -18, (0.98, 0.45, 0.55)), (4, -28, (1, 0.85, 0.3)), (18, -16, (0.98, 0.45, 0.55))):
        line(ctx, [(61, 202), (61 + dx, 202 + dy)], 4, (0.28, 0.52, 0.24))
        orb(ctx, 61 + dx, 202 + dy, 9, 9, c, edge=1.5)
    # bread shelf
    soft(ctx, 580, 212, 150, 30, (0.30, 0.12, 0.05), 0.5)
    for x in (490, 660):
        form(ctx, [(x, 196), (x + 14, 196), (x + 6, 226), (x, 230)], WOOD_D)
    box(ctx, 466, 182, 232, 17, 5, WOOD)
    loaf(ctx, 512, 183, 36, 40)
    for k in range(3):                                         # baguettes in a jar
        tube(ctx, [(582 + k * 9, 170), (572 + k * 17, 100 + 7 * (k % 2))], 15, CRUST)
    box(ctx, 566, 138, 50, 46, 9, (0.40, 0.62, 0.74), [(578, 150, 10, 22, (1, 1, 1), 0.7)])
    loaf(ctx, 656, 183, 34, 50, (0.64, 0.36, 0.17))
    tube(ctx, [(474, 232), (694, 232)], 7, STEEL)              # utensil rail
    tube(ctx, [(500, 238), (500, 282)], 7, WOOD)               # whisk
    for k in (-13, -6, 0, 6, 13):
        line(ctx, [(500, 282), (500 + k, 306), (500 + k * 0.4, 326)], 2.6, (0.48, 0.50, 0.56))
    tube(ctx, [(606, 238), (606, 292)], 6, STEEL)              # ladle
    orb(ctx, 606, 302, 18, 14, STEEL)
    tube(ctx, [(668, 238), (668, 282)], 7, WOOD)               # spatula
    box(ctx, 654, 280, 28, 42, 5, STEEL)
    # brick oven
    soft(ctx, 830, 280, 210, 250, (0.28, 0.08, 0.04), 0.5)
    form(ctx, [(716, 440), (716, 190), (752, 122), (830, 98), (908, 122), (946, 190), (946, 440)], (0.72, 0.36, 0.25), k=0.1)
    ctx.save()
    form(ctx, [(722, 440), (722, 192), (756, 128), (830, 105), (904, 128), (940, 192), (940, 440)], (0.80, 0.68, 0.58),
         k=0.1, edge=0)
    for r in range(15):
        for c in range(7):
            x, y = 718 + c * 38 - (19 if r % 2 else 0), 108 + r * 24
            if ((x + 17 - 830) / 112) ** 2 + (max(0, 205 - y) / 100) ** 2 < 1 and x > 712 and x + 34 < 948:
                u = rnd.uniform(-0.06, 0.06)
                box(ctx, x + 2, y + 2, 34, 20, 4, (0.76 + u, 0.36 + u, 0.24 + u), edge=0)
    ctx.restore()
    box(ctx, 796, 0, 68, 106, 4, (0.66, 0.32, 0.22))           # chimney
    for a in range(13):                                        # arch stones
        u = math.pi * (1 + a / 12)
        ctx.save()
        ctx.translate(830 + 88 * math.cos(u), 318 + 96 * math.sin(u))
        ctx.rotate(u)
        box(ctx, -15, -13, 30, 26, 5, (0.86, 0.74, 0.60), edge=1.5)
        ctx.restore()
    ctx.move_to(756, 410)
    ctx.line_to(756, 318)
    ctx.arc(830, 318, 74, math.pi, 0)
    ctx.line_to(904, 410)
    ctx.close_path()
    g = cairo.RadialGradient(830, 385, 10, 830, 340, 130)
    g.add_color_stop_rgb(0, 0.75, 0.24, 0.06)
    g.add_color_stop_rgb(1, 0.13, 0.04, 0.04)
    ctx.set_source(g)
    ctx.fill()
    box(ctx, 742, 404, 176, 18, 5, (0.80, 0.68, 0.56))
    # counter
    ctx.set_source(lin(ctx, 0, 428, 0, 540, [(0, (0.80, 0.53, 0.30)), (1, (0.95, 0.72, 0.45))]))
    ctx.rectangle(0, 428, 960, 112)
    ctx.fill()
    for k in range(9):
        y = 436 + k * 12
        line(ctx, [(0, y), (300, y + 4 * math.sin(k * 2)), (640, y - 4 * math.cos(k)), (960, y + 2)], 2, WOOD_D, 0.22)
    soft(ctx, 180, 470, 420, 60, (1, 0.96, 0.75), 0.5)
    box(ctx, -10, 536, 980, 22, 6, (0.88, 0.62, 0.36))
    ctx.set_source(lin(ctx, 0, 558, 0, 640, [(0, (0.34, 0.18, 0.11)), (0.3, (0.55, 0.32, 0.19)), (1, (0.40, 0.22, 0.13))]))
    ctx.rectangle(0, 558, 960, 82)
    ctx.fill()
    for k in range(5):
        box(ctx, 14 + k * 190, 572, 172, 60, 8, (0.62, 0.37, 0.22))
        orb(ctx, 100 + k * 190, 600, 9, 9, (0.92, 0.74, 0.32))
    # layer cake on a stand
    soft(ctx, 112, 520, 110, 18, (0.25, 0.10, 0.04), 0.6)
    form(ctx, [(92, 500), (132, 500), (128, 514), (150, 526), (74, 526), (96, 514)], STEEL, k=0.08)
    orb(ctx, 112, 500, 94, 13, (0.86, 0.90, 0.95))
    for y, w, h, c in ((496, 74, 62, (0.97, 0.80, 0.84)), (438, 50, 54, WHITE)):
        box(ctx, 112 - w, y - h, 2 * w, h, 10, c, [(112 - w * 0.5, y - h * 0.5, w * 0.35, h * 0.6, (1, 1, 1), 0.7)])
        drip = (0.50, 0.26, 0.17) if w > 60 else (0.97, 0.55, 0.68)
        pts = [(112 - w - 2, y - h + 4), (112, y - h - 7), (112 + w + 2, y - h + 4)]
        for k in range(9):
            pts.append((112 + w + 1 - k * (2 * w + 2) / 8, y - h + (28 if k % 2 else 12)))
        form(ctx, pts, drip, [(112 - w * 0.4, y - h + 2, w * 0.5, 6, (1, 1, 1), 0.6)], k=0.14)
    for dx in (-34, -12, 12, 34):
        orb(ctx, 112 + dx, 376, 12, 11, WHITE, edge=1.5)
        orb(ctx, 112 + dx, 364, 8, 8, RED, edge=1.5)
    # flour bowl, milk and eggs
    soft(ctx, 500, 512, 80, 12, (0.25, 0.10, 0.04), 0.55)
    form(ctx, [(456, 462), (544, 462), (534, 496), (514, 512), (486, 512), (466, 496)], (0.36, 0.62, 0.72),
         [(474, 480, 12, 20, (1, 1, 1), 0.6)], k=0.1)
    orb(ctx, 500, 462, 45, 11, WHITE)
    for x, y in ((430, 520), (412, 512), (446, 510)):
        orb(ctx, x, y, 12, 15, (0.98, 0.86, 0.74), 0.4, 1.5)
    # tray under the cupcakes
    soft(ctx, 830, 526, 140, 16, (0.25, 0.10, 0.04), 0.65)
    box(ctx, 706, 514, 246, 15, 7, STEEL)


_STILL = {}


def background(ctx):
    z = 3 if ctx.get_matrix().xx > 1.5 else 1                  # the magnifier asks for a sharp 3x copy
    if z not in _STILL:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 960 * z, 640 * z)
        c = cairo.Context(s)
        c.scale(z, z)
        still(c)
        _STILL[z] = s
    ctx.save()
    ctx.scale(1 / z, 1 / z)
    ctx.set_source_surface(_STILL[z], 0, 0)
    ctx.paint()
    ctx.restore()


# ---------------------------------------------------------------- moving parts
def fire(ctx, t):
    f = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 5.3)
    ctx.save()
    ctx.rectangle(756, 240, 148, 165)
    ctx.clip()
    soft(ctx, 830, 395, 110, 110, (1.0, 0.50, 0.12), 0.9 * f)
    for dx, h, sd_ in ((-44, 60, 1), (44, 66, 2), (-16, 88, 3), (20, 80, 4)):
        for k, c in ((1.0, (1.0, 0.38, 0.08)), (0.66, (1.0, 0.72, 0.16)), (0.34, (1.0, 0.97, 0.75))):
            hh = h * k * (1 + 0.16 * math.sin(t * 15 + sd_ * 2.1))
            x, y, sw = 830 + dx, 406, 0.16 * h * math.sin(t * 10 + sd_)
            ctx.move_to(x, y)
            ctx.curve_to(x - hh * 0.5, y - hh * 0.15, x - hh * 0.3, y - hh * 0.62, x + sw, y - hh)
            ctx.curve_to(x + hh * 0.3, y - hh * 0.62, x + hh * 0.5, y - hh * 0.15, x, y)
            ctx.set_source_rgba(*c, 0.95)
            ctx.fill()
    ctx.restore()
    soft(ctx, 830, 420, 260, 130, (1.0, 0.55, 0.18), 0.28 * f)


def mitt(ctx, t, col):
    ctx.save()
    ctx.translate(548, 234)
    ctx.rotate(0.05 * math.sin(t * 2.3))
    line(ctx, [(0, 0), (0, 14)], 4, BROWN)
    form(ctx, [(-19, 14), (19, 14), (20, 46), (34, 44), (38, 56), (24, 74), (17, 88), (0, 94), (-17, 86), (-22, 60)],
         col, [(-10, 50, 10, 30, (1, 1, 1), 0.45)], k=0.15)
    box(ctx, -22, 12, 44, 16, 6, WHITE)
    ctx.restore()


def baker(ctx, t, moustache):
    roll = 34 * math.sin(t * 5.2)
    sway = 5 * math.sin(t * 5.2)
    ctx.save()
    ctx.translate(330, 0)
    soft(ctx, 10, 330, 150, 150, (0.35, 0.14, 0.05), 0.35)
    coat = (0.93, 0.93, 0.95)
    form(ctx, [(-34 + sway, 292), (-82 + sway * 0.6, 318), (-96, 380), (-92, 452), (92, 452), (96, 380),
               (82 + sway * 0.6, 318), (34 + sway, 292)], coat,
         [(-50, 350, 34, 70, (1, 1, 1), 0.9), (70, 400, 44, 80, (0.45, 0.42, 0.60), 0.45)])
    line(ctx, [(4 + sway, 318), (14, 380), (12, 450)], 2.5, (0.55, 0.55, 0.65), 0.8)
    for y in (345, 378, 411):
        for dx in (-20, 34):
            orb(ctx, dx + sway * 0.4, y, 5.5, 5.5, (0.30, 0.30, 0.40), edge=1)
    # head
    ctx.save()
    ctx.translate(sway, 1.5 * math.sin(t * 10.4))
    ctx.translate(0, 290)
    ctx.rotate(0.03 * math.sin(t * 5.2))
    ctx.translate(0, -290)
    tube(ctx, [(0, 262), (0, 298)], 40, SKIN)
    for s in (-1, 1):
        orb(ctx, s * 58, 228, 12, 16, SKIN)
        orb(ctx, s * 52, 202, 14, 20, BROWN, edge=0)
    form(ctx, [(0, 168), (-44, 180), (-57, 222), (-48, 262), (-24, 286), (0, 291), (24, 286), (48, 262), (57, 222), (44, 180)],
         SKIN, [(-22, 200, 34, 26, (1, 0.92, 0.80), 0.7), (40, 262, 30, 40, (0.62, 0.26, 0.18), 0.45),
                (-36, 250, 17, 13, (1.0, 0.40, 0.36), 0.6), (36, 250, 17, 13, (1.0, 0.40, 0.36), 0.6)])
    blink = 0.12 if 2.9 < t % 3.4 < 3.05 else 1.0
    for s in (-1, 1):                                          # eyes look down at the dough
        x = s * 22
        orb(ctx, x, 216, 11.5, 13 * blink, (1, 1, 1), edge=2, shine=0)
        if blink == 1.0:
            orb(ctx, x + 0.10 * roll, 219, 7, 8, (0.26, 0.14, 0.08), edge=0, shine=0.1)
            orb(ctx, x + 0.10 * roll - 2.5, 215.5, 2.4, 2.6, (1, 1, 1), edge=0, shine=0)
        line(ctx, [(x - 14, 199), (x, 192), (x + 14, 198)], 6, BROWN)
    form(ctx, [(-21, 259), (0, 264), (21, 259), (13, 275), (0, 279), (-13, 275)], (0.55, 0.12, 0.12), edge=2)
    box(ctx, -14, 261, 28, 6, 2, WHITE, edge=0)
    if moustache:
        for s in (-1, 1):
            form(ctx, [(0, 243), (s * 14, 239), (s * 32, 247), (s * 47, 238), (s * 43, 255), (s * 24, 263), (s * 5, 257)],
                 BROWN, [(s * 18, 246, 14, 5, (0.80, 0.55, 0.35), 0.6)], edge=1.5)
    orb(ctx, 0, 234, 12, 10, (0.96, 0.62, 0.48), edge=1.5)
    for x, y, r in ((-40, 118, 33), (38, 116, 34), (0, 104, 38)):    # hat
        orb(ctx, x, y, r, r, WHITE, edge=2.2, shine=0.8)
    form(ctx, [(-50, 180), (-58, 128), (-20, 112), (22, 112), (58, 128), (50, 180)], WHITE,
         [(30, 150, 26, 44, (0.50, 0.46, 0.62), 0.40)], edge=0, k=0.12)
    for x in (-24, 2, 26):
        line(ctx, [(x, 128), (x * 0.9, 160)], 2.5, (0.60, 0.58, 0.70), 0.7)
    box(ctx, -52, 162, 104, 26, 8, WHITE, [(40, 176, 30, 20, (0.50, 0.46, 0.62), 0.4)])
    ctx.restore()
    form(ctx, [(-40 + sway, 290), (0 + sway, 302), (40 + sway, 290), (34 + sway, 310), (8 + sway, 318), (0 + sway, 346),
               (-12 + sway, 318), (-34 + sway, 310)], RED, [(-18, 300, 16, 6, (1, 0.8, 0.8), 0.6)], k=0.1)
    # dough, rolling pin, arms
    soft(ctx, 0, 508, 150, 16, (0.25, 0.10, 0.04), 0.5)
    orb(ctx, 0, 494, 124 + 6 * math.sin(t * 5.2), 17, (0.99, 0.90, 0.72))
    tube(ctx, [(-112 + roll, 474), (112 + roll, 474)], 12, WOOD_D)
    tube(ctx, [(-70 + roll, 474), (70 + roll, 474)], 30, (0.90, 0.66, 0.40))
    for s in (-1, 1):
        hx = s * 94 + roll
        ex = s * 120 + roll * 0.45
        tube(ctx, [(s * 76 + sway * 0.6, 334), (ex, 392), (s * 106 + roll * 0.85, 436)], 40, coat)
        tube(ctx, [(s * 106 + roll * 0.85, 438), (hx, 462)], 25, SKIN)
        orb(ctx, hx, 470, 18, 16, SKIN)
        for k in range(3):
            line(ctx, [(hx - 8 + k * 8, 471), (hx - 8 + k * 8, 482)], 2, darker(SKIN, 0.5), 0.8)
    for k in range(7):                                         # flour puffs
        u = (t * 0.9 + k / 7) % 1.0
        soft(ctx, -120 + k * 40 + 10 * math.sin(k * 5), 486 - 46 * u, 12 + 20 * u, 9 + 14 * u, (1, 1, 1), 0.55 * (1 - u))
    ctx.restore()


def cat(ctx, t):
    """Orange cat on the counter, reaching for the first cupcake."""
    reach = max(0.0, math.sin(t * 2.2 + 0.6))
    sw = math.sin(t * 3.1)
    ctx.save()
    ctx.translate(628, 0)
    soft(ctx, 4, 520, 78, 13, (0.25, 0.10, 0.04), 0.6)
    tube(ctx, [(-30, 506), (-66, 500), (-82, 462 + 6 * sw), (-70 + 12 * sw, 428)], 17, CAT)
    form(ctx, [(-2, 384), (-34, 418), (-52, 474), (-44, 512), (0, 520), (40, 512), (42, 466), (26, 410)], CAT,
         [(-24, 440, 20, 46, (1, 0.90, 0.66), 0.5), (12, 462, 24, 44, (1, 0.96, 0.88), 0.95)])
    for k in range(3):
        line(ctx, [(-44 + k * 2, 446 + k * 20), (-22, 450 + k * 20)], 6, (0.72, 0.36, 0.12), 0.8)
    tube(ctx, [(2, 462), (2, 512)], 20, CAT)
    tube(ctx, [(20, 452), (46 + 8 * reach, 470 - 14 * reach), (66 + 22 * reach, 486 - 22 * reach)], 19, CAT)
    orb(ctx, 68 + 23 * reach, 486 - 23 * reach, 12, 11, (1, 0.95, 0.88))
    ctx.save()
    ctx.translate(8 + 4 * reach, 366)
    ctx.rotate(0.10 + 0.06 * reach)
    for s in (-1, 1):
        form(ctx, [(s * 12, -32), (s * 34, -66), (s * 44, -14)], CAT, k=0.04)
        form(ctx, [(s * 20, -32), (s * 32, -54), (s * 37, -20)], (0.98, 0.62, 0.62), edge=0, k=0.04)
    orb(ctx, 0, 0, 47, 40, CAT)
    for x, h in ((-11, 14), (0, 18), (11, 14)):
        line(ctx, [(x, -38), (x * 0.8, -38 + h)], 6, (0.72, 0.36, 0.12), 0.85)
    for s in (-1, 1):
        orb(ctx, s * 11 + 4, 15, 14, 11, (1, 0.96, 0.90), edge=0, shine=0.2)
        x = s * 19 + 4
        orb(ctx, x, -3, 12, 13, (0.62, 0.88, 0.36), edge=2, shine=0.3)
        orb(ctx, x + 3.5, -1, 6.5 + 1.5 * reach, 9, (0.06, 0.05, 0.05), edge=0, shine=0)
        orb(ctx, x + 0.5, -5, 2.8, 3, (1, 1, 1), edge=0, shine=0)
        for k in (-1, 1):
            line(ctx, [(s * 22 + 4, 14 + k * 3), (s * 54 + 4, 12 + k * 7)], 1.8, (1, 1, 1), 0.9)
    orb(ctx, 4, 8, 5.5, 4, (0.95, 0.42, 0.46), edge=1)
    line(ctx, [(-6, 18), (0, 22), (4, 13), (9, 22), (15, 18)], 2.4, BROWN)
    ctx.restore()
    ctx.restore()


def cupcake(ctx, x, col, cherry):
    y = 516
    form(ctx, [(x - 19, y - 24), (x + 19, y - 24), (x + 14, y), (x - 14, y)], (0.95, 0.78, 0.40), k=0.05, edge=1.8)
    for k in (-9, 0, 9):
        line(ctx, [(x + k, y - 22), (x + k * 0.75, y - 3)], 2, (0.60, 0.36, 0.14), 0.7)
    for dy, w, h in ((-27, 22, 10), (-35, 16, 9), (-42, 10, 7)):
        orb(ctx, x, y + dy, w, h, col, edge=1.8)
    if cherry:
        line(ctx, [(x + 1, y - 57), (x + 5, y - 68)], 2.2, (0.25, 0.42, 0.14))
        orb(ctx, x, y - 53, 8.5, 8.5, RED, edge=1.6, shine=0.8)


def draw_scene(ctx, variant, t=0.0):
    A = variant == "A"
    background(ctx)
    fire(ctx, t)
    for x, y in ((512, 138), (656, 128)):                      # steam from the fresh bread
        for k in range(3):
            u = (t * 0.5 + k / 3) % 1.0
            soft(ctx, x + 9 * math.sin(u * 7 + k), y - 62 * u, 8 + 12 * u, 12 + 12 * u, (1, 1, 1), 0.5 * (1 - u))
    mitt(ctx, t, (0.22, 0.66, 0.36) if A else (0.56, 0.30, 0.82))
    baker(ctx, t, A)
    for k in range(5):
        cupcake(ctx, 735 + k * 47, FROST[k], A or k != 3)
    cat(ctx, t)
    ctx.save()                                                 # sunrise beams with floating flour
    for k in range(3):
        ctx.move_to(40 + k * 52, 56)
        ctx.line_to(76 + k * 52, 56)
        ctx.line_to(360 + k * 130, 560)
        ctx.line_to(260 + k * 130, 560)
        ctx.close_path()
        ctx.set_source(_lin(ctx, 60, 60, 340, 560, [(0, (1, 0.95, 0.7)), (1, (1, 0.95, 0.7))]))
        ctx.save()
        ctx.clip()
        ctx.paint_with_alpha(0.07 + 0.02 * math.sin(t * 1.5 + k))
        ctx.restore()
        ctx.new_path()
    ctx.restore()
    for k in range(26):
        x = (k * 97 + 14 * t + 12 * math.sin(t + k)) % 960
        y = (k * 61 - 18 * t) % 430
        soft(ctx, x, y, 4, 4, (1, 0.98, 0.85), 0.75)


_base_frame = sd.draw_frame
_FIRST = []


def draw_frame(ctx, t, sa, sb):
    """Shared engine frame plus a real fade back to frame 0."""
    _base_frame(ctx, t, sa, sb)
    if t >= LOOP_T:
        if not _FIRST:
            a = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
            b = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
            f = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.W, sd.H)
            _base_frame(cairo.Context(f), 0.0, sd.paint_scene(a, "A", 0.0), sd.paint_scene(b, "B", 0.0))
            _FIRST.append(f)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(sd.clamp((t - LOOP_T) / (sd.DUR - LOOP_T - 0.04)))


def build_audio(path, music=None):
    from beats import music_bed
    n = int(sd.SR * sd.DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * sd.SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    put(music_bed(sd.DUR, style=STYLE, beat_no=BEAT_NO, seed=56, breaks=[(sd.PUZZLE_END, sd.DIFFS[0][3])],
                  build=(4.0, sd.PUZZLE_END)), 0, 0.50)
    for s in range(int(sd.PUZZLE_END)):                        # ticks only while the clock runs
        put(sd.env_tone([1800 if s < 3 else 2400], 0.08, 70, 0.35, harm=0.5), s)
    sd._sfx(put)
    sd._finish(mix, path)


sd.lin = warm_lin
sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header
sd.draw_frame = draw_frame
sd.build_audio = build_audio

if __name__ == "__main__":
    sd.main()
