"""Brain Blitz - Cozy Bedroom Spot the Difference (11.5s, English-only global). 20 Dec 2026, Day 12/37.

Warm night-lamp bedroom drawn with the shaded kit core/shade.py: fairy lights twinkle, a cat sleeps and breathes
on the quilt, the curtains sway in front of a starry window and the bedside lamp glows, all moving from frame 0.

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (540, 372): the teddy bear between the pillows is gone in B
  2. MEDIUM (232, 596): the slippers on the rug are pink in A, blue in B
  3. HARD   (842, 386): the alarm clock shows 10:10 in A, 10:30 in B (minute hand moved)

Usage:  python games/spot_bedroom_01.py            -> output/spot_bedroom_01/spot_bedroom_01.mp4
        python games/spot_bedroom_01.py --preview  -> preview stills only
"""
import math
import os
import random
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

sd.NAME = "spot_bedroom_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
BEAT_NO = 64
STYLE = "house"
sd.DUR = 11.5
sd.PUZZLE_END = 6.0
LOOP_T = 10.9
sd.PROMPT_TIMER = "HOW MANY DID YOU FIND? 1, 2 OR 3?"
sd.PROMPT_END = "DAY 12/37 | COMMENT 1, 2 OR 3!"
sd.DIFFS = [
    (540, 372, 62, 6.6, "EASY"),
    (232, 596, 52, 7.6, "MEDIUM"),
    (842, 386, 30, 8.6, "HARD!"),
]
sd.MAG_POS = (700, 150)
sd.BOKEH = [(x, y, r, sp, random.Random(i).choice([(1, 0.72, 0.35), (1, 0.55, 0.45), (1, 0.85, 0.55)]))
            for i, (x, y, r, sp, _) in enumerate(sd.BOKEH)]

UPLOAD = {
    "title": "Only Sharp Eyes Find All 3! Cozy Bedroom Spot the Difference | Day 12/37 #shorts",
    "description": ("Can you spot all 3 differences in this cozy bedroom in just 6 seconds? Most people miss the "
                    "last one! Comment how many you found: 1, 2 or 3.\n\nDay 12 of 37 - a new brain puzzle every day. "
                    "Subscribe to train your eyes and brain.\n\n#spotthedifference #puzzle #braingame #shorts"),
    "tags": ["spot the difference", "find the difference", "spot 3 differences", "brain games", "puzzle",
             "visual puzzle", "brain teaser", "eye test", "cozy bedroom", "picture puzzle", "focus test",
             "brain blitz", "shorts"],
    "pinned": "Day 12/37: How many did you find in 6 seconds - 1, 2 or 3? Be honest! Did anyone catch the clock?",
}

text_c = sd.text_c
WHITE = (0.98, 0.97, 0.94)
INK = (0.10, 0.07, 0.06)
WALL = (0.58, 0.32, 0.28)
WOOD, WOOD_D = (0.56, 0.34, 0.20), (0.36, 0.20, 0.12)
QUILT = (0.30, 0.42, 0.62)
CREAM = (0.96, 0.90, 0.78)
LAMP = (1.0, 0.82, 0.45)
FUR = (0.92, 0.58, 0.28)
BEAR = (0.70, 0.46, 0.26)
SLIP_A, SLIP_B = (0.96, 0.50, 0.66), (0.28, 0.54, 0.92)
LIGHTS = [(1, 0.82, 0.30), (1, 0.45, 0.40), (0.55, 0.85, 1), (0.60, 1, 0.55), (1, 0.62, 0.95)]

_lin = sd.lin


def cozy_lin(ctx, x0, y0, x1, y1, stops):
    """The engine's purple page behind the panels becomes a warm night plum for this Short."""
    if y1 == sd.H:
        stops = [(0, (0.22, 0.10, 0.16)), (0.5, (0.32, 0.14, 0.14)), (1, (0.14, 0.06, 0.12))]
    return _lin(ctx, x0, y0, x1, y1, stops)


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "ONLY SHARP EYES!", sd.W / 2, 128, 92, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "FIND 3 DIFFERENCES IN 6 SECONDS", sd.W / 2, 205, 46, (1, 1, 1), sw=8, alpha=alpha)


# ---------------------------------------------------------------- still parts (drawn once)
def still(ctx):
    lin = _lin
    # back wall lit by the lamp on the right
    ctx.set_source(lin(ctx, 0, 0, 960, 0, [(0, (0.36, 0.20, 0.26)), (0.55, WALL), (1, (0.80, 0.50, 0.34))]))
    ctx.rectangle(0, 0, 960, 560)
    ctx.fill()
    for yy in range(14, 560, 46):                              # wallpaper: little stars in rows
        for xx in range(10 + (yy // 46 % 2) * 30, 960, 60):
            ctx.save()
            ctx.translate(xx, yy)
            ctx.set_source_rgba(1, 0.85, 0.65, 0.10)
            for k in range(5):
                a = -math.pi / 2 + k * math.tau / 5
                ctx.line_to(6 * math.cos(a), 6 * math.sin(a))
                a += math.pi / 5
                ctx.line_to(2.5 * math.cos(a), 2.5 * math.sin(a))
            ctx.close_path()
            ctx.fill()
            ctx.restore()
    soft(ctx, 890, 330, 420, 330, (1, 0.78, 0.45), 0.55)       # lamp light pool on the wall
    # skirting board + wooden floor
    box(ctx, -10, 540, 980, 24, 2, (0.42, 0.24, 0.16), edge=1)
    ctx.set_source(lin(ctx, 0, 560, 0, 640, [(0, (0.50, 0.30, 0.18)), (1, (0.30, 0.17, 0.10))]))
    ctx.rectangle(0, 560, 960, 80)
    ctx.fill()
    for k in range(9):
        x0 = -60 + k * 130
        line(ctx, [(x0 + 40, 562), (x0 - 40, 640)], 2, (0.22, 0.12, 0.07), 0.6)
    for y in (588, 616):
        line(ctx, [(0, y), (960, y)], 1.5, (0.22, 0.12, 0.07), 0.35)
    soft(ctx, 860, 600, 260, 50, (1, 0.80, 0.45), 0.35)
    # round rug
    soft(ctx, 330, 612, 230, 34, (0, 0, 0), 0.35)
    orb(ctx, 330, 604, 220, 34, (0.70, 0.30, 0.34), edge=1.5, shine=0.25)
    orb(ctx, 330, 604, 170, 25, (0.90, 0.72, 0.50), edge=0, shine=0.2)
    orb(ctx, 330, 604, 110, 16, (0.70, 0.30, 0.34), edge=0, shine=0.2)
    # window frame + night sky
    box(ctx, 52, 64, 236, 270, 8, (0.86, 0.80, 0.70))
    ctx.set_source(lin(ctx, 0, 76, 0, 322, [(0, (0.04, 0.06, 0.20)), (1, (0.14, 0.18, 0.42))]))
    ctx.rectangle(64, 76, 212, 246)
    ctx.fill()
    soft(ctx, 214, 130, 70, 70, (0.85, 0.90, 1), 0.35)
    orb(ctx, 214, 130, 30, 30, (0.98, 0.96, 0.84), edge=0, shine=0.4)   # crescent moon
    orb(ctx, 228, 120, 28, 28, (0.06, 0.08, 0.24), edge=0, shine=0)
    for x, y, rx in ((100, 300, 50), (190, 310, 70), (250, 296, 40)):    # rooftops far away
        form(ctx, [(x - rx, 322), (x - rx, y), (x, y - 26), (x + rx, y), (x + rx, 322)], (0.08, 0.08, 0.18), edge=0)
    for x, y in ((112, 292), (196, 300), (250, 290)):
        box(ctx, x - 5, y + 4, 10, 10, 1, (1, 0.82, 0.40), edge=0)
    line(ctx, [(170, 76), (170, 322)], 8, (0.86, 0.80, 0.70))
    line(ctx, [(64, 200), (276, 200)], 8, (0.86, 0.80, 0.70))
    box(ctx, 40, 326, 260, 16, 4, (0.90, 0.84, 0.74))            # window sill
    # framed picture above the bed (mountains under a moon)
    box(ctx, 452, 60, 176, 128, 6, (0.80, 0.58, 0.24))
    ctx.set_source(lin(ctx, 0, 72, 0, 176, [(0, (0.30, 0.46, 0.70)), (1, (0.90, 0.70, 0.56))]))
    ctx.rectangle(464, 72, 152, 104)
    ctx.fill()
    form(ctx, [(464, 176), (500, 120), (530, 150), (566, 104), (616, 168), (616, 176)], (0.34, 0.40, 0.52), edge=0)
    form(ctx, [(556, 116), (566, 104), (576, 118), (566, 122)], WHITE, edge=0)
    orb(ctx, 508, 96, 10, 10, (1, 0.96, 0.82), edge=0)
    # bookshelf under the window (books stay the same in A and B)
    box(ctx, 40, 380, 230, 176, 6, WOOD, [(80, 400, 60, 30, (1, 0.9, 0.7), 0.25)])
    box(ctx, 52, 392, 206, 70, 3, WOOD_D, edge=0)
    box(ctx, 52, 472, 206, 72, 3, WOOD_D, edge=0)
    rnd = random.Random(3)
    x = 58
    for k in range(9):
        w = rnd.randint(14, 22)
        h = rnd.randint(50, 64)
        col = rnd.choice([(0.82, 0.30, 0.26), (0.26, 0.52, 0.70), (0.90, 0.72, 0.30), (0.40, 0.62, 0.36),
                          (0.62, 0.40, 0.70)])
        box(ctx, x, 462 - h, w, h, 2, col, edge=1)
        line(ctx, [(x + 3, 462 - h + 10), (x + w - 3, 462 - h + 10)], 2, lighter(col, 0.5), 0.8)
        x += w + 2
        if x > 230:
            break
    box(ctx, 60, 500, 90, 40, 4, (0.30, 0.48, 0.66), edge=1)     # basket of toys on the lower shelf
    orb(ctx, 200, 520, 22, 22, (0.95, 0.40, 0.30), edge=1.5)      # ball
    line(ctx, [(180, 512), (220, 528)], 3, WHITE, 0.8)
    # bed: headboard
    form(ctx, [(320, 430), (320, 250), (380, 222), (540, 210), (700, 222), (760, 250), (760, 430)], WOOD,
         [(420, 250, 120, 30, (1, 0.9, 0.7), 0.35)], k=0.12)
    for xx in (390, 470, 610, 690):
        box(ctx, xx - 14, 262, 28, 150, 10, WOOD_D, edge=1)
    # quilt + mattress
    soft(ctx, 540, 560, 300, 30, (0, 0, 0), 0.45)
    form(ctx, [(290, 420), (790, 420), (812, 500), (800, 556), (280, 556), (268, 500)], QUILT,
         [(420, 440, 140, 24, (0.80, 0.88, 1), 0.4)], k=0.1)

    def patches():
        for i in range(7):
            for j in range(3):
                if (i + j) % 2 == 0:
                    box(ctx, 286 + i * 74, 438 + j * 42, 70, 38, 6, (0.92, 0.68, 0.36), edge=0)
                    for dx in (14, 35, 56):
                        orb(ctx, 286 + i * 74 + dx, 438 + j * 42 + 19, 4, 4, (0.98, 0.88, 0.70), edge=0)
    ctx.save()
    from shade import smooth
    smooth(ctx, [(290, 420), (790, 420), (812, 500), (800, 556), (280, 556), (268, 500)], k=0.1)
    ctx.clip()
    patches()
    ctx.restore()
    line(ctx, [(270, 540), (810, 540)], 6, CREAM, 0.9)
    # pillows
    for x in (420, 660):
        orb(ctx, x, 392, 86, 34, CREAM, edge=2, shine=0.5)
        line(ctx, [(x - 60, 396), (x + 60, 396)], 2, darker(CREAM, 0.25), 0.5)
    # nightstand
    box(ctx, 800, 420, 150, 140, 6, WOOD, [(830, 440, 40, 20, (1, 0.9, 0.7), 0.3)])
    box(ctx, 790, 408, 170, 18, 4, lighter(WOOD, 0.1))
    box(ctx, 816, 446, 118, 46, 4, WOOD_D, edge=1)
    orb(ctx, 875, 469, 6, 6, (0.92, 0.78, 0.40), edge=1)
    box(ctx, 816, 500, 118, 46, 4, WOOD_D, edge=1)
    orb(ctx, 875, 523, 6, 6, (0.92, 0.78, 0.40), edge=1)
    # lamp base (the shade glow is animated)
    orb(ctx, 905, 402, 30, 8, (0.80, 0.62, 0.30), edge=1.5)
    tube(ctx, [(905, 400), (905, 344)], 10, (0.86, 0.70, 0.36))
    orb(ctx, 905, 372, 20, 24, (0.30, 0.62, 0.60), edge=1.5, shine=0.6)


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
def stars(ctx, t):
    for k, (x, y) in enumerate(((84, 96), (126, 150), (90, 230), (150, 108), (240, 220), (196, 256), (110, 186),
                                (262, 160))):
        a = 0.5 + 0.5 * math.sin(t * (3 + k % 3) + k * 1.9)
        soft(ctx, x, y, 7, 7, (1, 1, 0.9), 0.4 + 0.6 * a)
        line(ctx, [(x - 4 * a - 2, y), (x + 4 * a + 2, y)], 1.5, (1, 1, 1), 0.8 * a)
        line(ctx, [(x, y - 4 * a - 2), (x, y + 4 * a + 2)], 1.5, (1, 1, 1), 0.8 * a)


def curtains(ctx, t):
    for side, x0 in ((-1, 52), (1, 288)):
        sway = 6 * math.sin(t * 1.7 + side)
        inner = x0 - side * 46
        pts = [(x0 + side * 8, 50), (inner, 50), (inner + sway * 0.4, 180), (inner - side * 18 + sway, 300),
               (inner - side * 6 + sway * 1.3, 350), (x0 + side * 14, 352), (x0 + side * 10, 200)]
        form(ctx, pts, (0.78, 0.28, 0.30), [(inner, 200, 14, 120, (1, 0.7, 0.65), 0.35)], k=0.14)
        for k in range(3):
            xx = x0 - side * (12 + 12 * k) + sway * 0.6 * k / 3
            line(ctx, [(xx, 60), (xx + sway * 0.3, 200), (xx + sway * 0.7, 340)], 2, (0.45, 0.12, 0.16), 0.5)
    tube(ctx, [(20, 50), (320, 50)], 8, (0.80, 0.62, 0.30))
    for x in (20, 320):
        orb(ctx, x, 50, 9, 9, (0.92, 0.74, 0.36), edge=1.2)


def fairy_lights(ctx, t):
    pts = []
    for k in range(41):
        x = k * 24
        y = 20 + 22 * math.sin(math.pi * ((x % 320) / 320)) + 1.5 * math.sin(t * 2 + k * 0.4)
        pts.append((x, y))
    line(ctx, pts, 2, (0.18, 0.12, 0.10), 0.9)
    for k in range(1, 40, 2):
        x, y = pts[k]
        c = LIGHTS[k % len(LIGHTS)]
        a = 0.55 + 0.45 * math.sin(t * 6 + k * 1.3)
        soft(ctx, x, y + 8, 22, 22, c, 0.55 * a)
        orb(ctx, x, y + 8, 5, 7, lighter(c, 0.2 * a), edge=1, shine=0.8)


def lamp_shade(ctx, t):
    glow = 0.85 + 0.15 * math.sin(t * 9) * math.sin(t * 3.1)
    soft(ctx, 905, 320, 200, 170, (1, 0.80, 0.45), 0.45 * glow)
    form(ctx, [(866, 344), (876, 290), (934, 290), (946, 344)], LAMP, [(895, 310, 30, 20, (1, 1, 0.85), 0.8 * glow)],
         edge=1.5, k=0.05)
    soft(ctx, 905, 350, 40, 10, (1, 0.95, 0.7), 0.9 * glow)


def alarm_clock(ctx, t, minute_on_two):
    cx, cy = 842, 386
    for dx in (-12, 12):                                       # little feet + bells
        tube(ctx, [(cx + dx, cy + 14), (cx + dx * 1.5, cy + 22)], 4, (0.80, 0.20, 0.20))
        orb(ctx, cx + dx * 1.2, cy - 20, 8, 6, (0.92, 0.30, 0.28), rot=dx * 0.04, edge=1.2)
    orb(ctx, cx, cy, 22, 22, (0.90, 0.26, 0.26), edge=1.8)
    orb(ctx, cx, cy, 17, 17, (0.99, 0.97, 0.90), edge=1, shine=0.2)
    for k in range(12):
        a = k * math.tau / 12
        r0 = 13 if k % 3 else 11.5
        line(ctx, [(cx + r0 * math.sin(a), cy - r0 * math.cos(a)), (cx + 15 * math.sin(a), cy - 15 * math.cos(a))],
             1.4 if k % 3 else 2.2, INK, 0.9)
    ha = math.tau * (10 + (10 if minute_on_two else 30) / 60) / 12
    ma = math.tau * (2 if minute_on_two else 6) / 12
    line(ctx, [(cx, cy), (cx + 8 * math.sin(ha), cy - 8 * math.cos(ha))], 3, INK)
    line(ctx, [(cx, cy), (cx + 13 * math.sin(ma), cy - 13 * math.cos(ma))], 2, INK)
    sa = t * math.tau / 2                                      # the red second hand keeps ticking
    line(ctx, [(cx, cy), (cx + 14 * math.sin(sa), cy - 14 * math.cos(sa))], 1, (0.85, 0.10, 0.10))
    orb(ctx, cx, cy, 2, 2, INK, edge=0, shine=0)


def teddy(ctx, t):
    bob = 1.5 * math.sin(t * 2.2)
    x, y = 540, 380 + bob
    soft(ctx, x, 416, 60, 12, (0, 0, 0), 0.35)
    for dx in (-30, 30):
        orb(ctx, x + dx, y + 30, 16, 13, BEAR, edge=1.5)        # feet
        orb(ctx, x + dx, y + 32, 9, 7, (0.94, 0.80, 0.62), edge=0)
    orb(ctx, x, y + 12, 34, 30, BEAR, edge=1.8)                 # body
    orb(ctx, x, y + 16, 20, 18, (0.94, 0.80, 0.62), edge=0)
    for dx in (-34, 34):
        orb(ctx, x + dx, y + 6, 11, 17, BEAR, rot=dx * 0.01, edge=1.5)
    for dx in (-22, 22):
        orb(ctx, x + dx, y - 44, 12, 12, BEAR, edge=1.5)
        orb(ctx, x + dx, y - 44, 6, 6, (0.94, 0.70, 0.62), edge=0)
    orb(ctx, x, y - 24, 28, 25, BEAR, edge=1.8)                 # head
    orb(ctx, x, y - 16, 12, 9, (0.94, 0.80, 0.62), edge=1)
    orb(ctx, x, y - 20, 4.5, 3.5, INK, edge=0)
    for dx in (-10, 10):
        orb(ctx, x + dx, y - 30, 3.2, 3.6, INK, edge=0, shine=0.6)
    form(ctx, [(x - 16, y - 2), (x, y + 6), (x + 16, y - 2), (x + 8, y + 10), (x - 8, y + 10)], (0.86, 0.22, 0.30),
         edge=1)                                                # bow tie


def cat(ctx, t):
    br = 1 + 0.035 * math.sin(t * 2.6)
    x, y = 700, 446
    soft(ctx, x, 476, 80, 12, (0, 0, 0), 0.3)
    tail = 10 * math.sin(t * 2.0)
    tube(ctx, [(x + 56, y + 16), (x + 80, y + 8), (x + 86 + tail * 0.4, y - 12), (x + 78 + tail, y - 24)], 12, FUR)
    ctx.save()
    ctx.translate(x, y + 20)
    ctx.scale(1, br)
    form(ctx, [(-66, 0), (-50, -36), (0, -48), (52, -34), (66, 0), (40, 10), (-40, 10)], FUR,
         [(0, -30, 30, 10, (1, 0.9, 0.7), 0.5)], k=0.18,
         inside=lambda: [line(ctx, [(-10 + 22 * k, -46), (-4 + 22 * k, -26)], 5, darker(FUR, 0.3), 0.6)
                         for k in range(3)])
    ctx.restore()
    hx, hy = x - 52, y + 2
    for dx in (-14, 14):                                       # ears
        form(ctx, [(hx + dx - 9, hy - 14), (hx + dx * 1.3, hy - 36), (hx + dx + 10, hy - 16)], FUR, edge=1.5)
    orb(ctx, hx, hy, 28, 23, FUR, edge=1.8)
    for dx in (-10, 10):                                       # closed sleepy eyes
        line(ctx, [(hx + dx - 6, hy - 3), (hx + dx, hy + 1), (hx + dx + 6, hy - 3)], 2.2, INK)
    orb(ctx, hx, hy + 6, 3, 2.2, (0.90, 0.45, 0.50), edge=0)
    for s in (-1, 1):
        line(ctx, [(hx + s * 8, hy + 8), (hx + s * 26, hy + 6)], 1.2, WHITE, 0.8)
    # floating Z's
    for k in range(3):
        u = (t * 0.45 + k / 3) % 1.0
        zx, zy, zs = hx - 10 - 26 * u, hy - 40 - 70 * u, 6 + 8 * u
        a = math.sin(math.pi * u)
        line(ctx, [(zx - zs, zy - zs), (zx + zs, zy - zs), (zx - zs, zy + zs), (zx + zs, zy + zs)], 3, WHITE, 0.85 * a)


def slippers(ctx, t, col):
    for k, (x, y, r) in enumerate(((210, 600, -0.12), (256, 590, 0.10))):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(r)
        orb(ctx, 0, 6, 30, 13, darker(col, 0.15), edge=1.5)
        orb(ctx, -6, 2, 20, 11, col, edge=1.5, shine=0.6)
        orb(ctx, -14, 0, 8, 6, WHITE, edge=0, shine=0.3)       # pom-pom
        ctx.restore()


def plant(ctx, t):
    sway = 0.06 * math.sin(t * 1.8)
    box(ctx, 196, 346, 44, 34, 6, (0.86, 0.46, 0.30))
    ctx.save()
    ctx.translate(218, 348)
    ctx.rotate(sway)
    for k, (a, l) in enumerate(((-1.0, 50), (-0.5, 62), (0.0, 58), (0.5, 60), (1.0, 46), (-0.2, 40))):
        tx, ty = l * math.sin(a), -l * math.cos(a)
        tube(ctx, [(0, 0), (tx * 0.5, ty * 0.6), (tx, ty)], 4, (0.24, 0.50, 0.22), edge=1)
        orb(ctx, tx, ty, 13, 7, (0.34, 0.62, 0.28), rot=a - math.pi / 2, edge=1)
    ctx.restore()


def draw_scene(ctx, variant, t=0.0):
    A = variant == "A"
    background(ctx)
    stars(ctx, t)
    curtains(ctx, t)
    plant(ctx, t)
    lamp_shade(ctx, t)
    alarm_clock(ctx, t, A)
    if A:
        teddy(ctx, t)
    cat(ctx, t)
    slippers(ctx, t, SLIP_A if A else SLIP_B)
    for k in range(14):                                        # warm dust in the lamp light
        x = 560 + (k * 97 + 14 * t + 8 * math.sin(t + k)) % 400
        y = 120 + (k * 61 - 10 * t) % 360
        soft(ctx, x, y, 3.5, 3.5, (1, 0.92, 0.70), 0.55)
    fairy_lights(ctx, t)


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

    put(music_bed(sd.DUR, style=STYLE, beat_no=BEAT_NO, seed=64, breaks=[(sd.PUZZLE_END, sd.DIFFS[0][3])],
                  build=(4.0, sd.PUZZLE_END)), 0, 0.50)
    for s in range(int(sd.PUZZLE_END)):                        # ticks only while the clock runs
        put(sd.env_tone([1800 if s < 3 else 2400], 0.08, 70, 0.35, harm=0.5), s)
    sd._sfx(put)
    sd._finish(mix, path)


def write_upload():
    with open(os.path.join(sd.OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write("TITLE:\n" + UPLOAD["title"] + "\n\nDESCRIPTION:\n" + UPLOAD["description"] + "\n\nTAGS:\n"
                + ", ".join(UPLOAD["tags"]) + "\n\nPINNED COMMENT:\n" + UPLOAD["pinned"] + "\n")


sd.lin = cozy_lin
sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header
sd.draw_frame = draw_frame
sd.build_audio = build_audio

if __name__ == "__main__":
    write_upload()
    sd.main()
