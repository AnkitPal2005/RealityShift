"""Brain Blitz - Jungle Safari Spot the Difference (11.5s, English-only global).

Golden-hour savanna drawn with the shaded kit core/shade.py: a giraffe nibbles the acacia, an elephant drinks at
the waterhole and a tourist in a safari jeep takes photos, all moving from frame 0.

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (548, 452): the elephant's tusk is missing in B
  2. MEDIUM (872, 352): the tourist's hat is khaki in A, red in B
  3. HARD   (300, 166): the giraffe has only one horn (ossicone) in B

Usage:  python games/spot_safari_01.py            -> output/spot_safari_01/spot_safari_01.mp4
        python games/spot_safari_01.py --preview  -> preview stills only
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

sd.NAME = "spot_safari_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
BEAT_NO = 60
STYLE = "marimba"
sd.DUR = 11.5
sd.PUZZLE_END = 6.0
LOOP_T = 10.9
sd.PROMPT_TIMER = "HOW MANY DID YOU FIND? 1, 2 OR 3?"
sd.PROMPT_END = "COMMENT 1, 2 OR 3!"
sd.DIFFS = [
    (548, 452, 52, 6.6, "EASY"),
    (872, 352, 46, 7.6, "MEDIUM"),
    (300, 166, 30, 8.6, "HARD!"),
]
sd.MAG_POS = (520, 150)
sd.BOKEH = [(x, y, r, sp, random.Random(i).choice([(1, 0.80, 0.35), (1, 0.62, 0.25), (0.75, 0.95, 0.45)]))
            for i, (x, y, r, sp, _) in enumerate(sd.BOKEH)]

text_c = sd.text_c
WHITE = (0.98, 0.97, 0.94)
SKIN = (0.88, 0.64, 0.48)
BARK, BARK_D = (0.42, 0.27, 0.16), (0.26, 0.16, 0.10)
LEAF = (0.36, 0.52, 0.20)
GIR, GIR_P = (0.96, 0.78, 0.40), (0.62, 0.34, 0.14)
ELE = (0.56, 0.54, 0.56)
TUSK = (0.97, 0.93, 0.82)
JEEP = (0.36, 0.46, 0.24)
KHAKI, HAT_B = (0.84, 0.72, 0.46), (0.86, 0.20, 0.20)
WATER = (0.36, 0.62, 0.72)
INK = (0.10, 0.07, 0.06)

_lin = sd.lin


def savanna_lin(ctx, x0, y0, x1, y1, stops):
    """The engine's purple page behind the panels becomes dusk-green savanna for this Short."""
    if y1 == sd.H:
        stops = [(0, (0.10, 0.20, 0.10)), (0.5, (0.22, 0.30, 0.10)), (1, (0.08, 0.14, 0.06))]
    return _lin(ctx, x0, y0, x1, y1, stops)


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "99% MISS THE LAST ONE!", sd.W / 2, 128, 88, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "FIND 3 DIFFERENCES IN 6 SECONDS", sd.W / 2, 205, 46, (1, 1, 1), sw=8, alpha=alpha)


# ---------------------------------------------------------------- still parts (drawn once)
def acacia_far(ctx, x, y, s):
    ctx.set_source_rgba(0.38, 0.22, 0.20, 0.75)
    ctx.set_line_width(4 * s)
    ctx.move_to(x, y)
    ctx.line_to(x, y - 40 * s)
    ctx.stroke()
    ctx.save()
    ctx.translate(x, y - 46 * s)
    ctx.scale(46 * s, 10 * s)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.fill()


def still(ctx):
    lin = _lin
    ctx.set_source(lin(ctx, 0, 0, 0, 330, [(0, (0.98, 0.60, 0.34)), (0.55, (1.0, 0.80, 0.48)), (1, (1.0, 0.92, 0.66))]))
    ctx.rectangle(0, 0, 960, 640)
    ctx.fill()
    soft(ctx, 760, 230, 330, 230, (1, 0.96, 0.70), 0.85)       # the setting sun
    orb(ctx, 760, 236, 74, 74, (1.0, 0.86, 0.46), edge=0, shine=0.6)
    for k, (y, a) in enumerate(((120, 0.35), (160, 0.25))):    # thin clouds across the sun
        soft(ctx, 260 + 380 * k, y, 240, 14, (1, 0.90, 0.80), a)
    # far hills
    form(ctx, [(-20, 330), (-20, 270), (120, 238), (260, 262), (400, 226), (560, 256), (700, 236), (860, 262),
               (980, 246), (980, 330)], (0.66, 0.44, 0.48), edge=0, k=0.12)
    form(ctx, [(-20, 340), (-20, 298), (180, 282), (380, 300), (600, 284), (800, 298), (980, 288), (980, 340)],
         (0.74, 0.56, 0.40), edge=0, k=0.12)
    for x, y, s in ((60, 300, 0.7), (470, 296, 0.55), (920, 296, 0.8), (640, 298, 0.45)):
        acacia_far(ctx, x, y, s)
    for k in range(5):                                         # a far herd on the horizon
        x = 520 + k * 26 + 6 * (k % 2)
        ctx.set_source_rgba(0.36, 0.22, 0.18, 0.65)
        ctx.rectangle(x, 288, 16, 7)
        ctx.rectangle(x + 2, 295, 2, 6)
        ctx.rectangle(x + 12, 295, 2, 6)
        ctx.rectangle(x + 14, 282, 3, 8)
        ctx.fill()
    # grassland
    ctx.set_source(lin(ctx, 0, 300, 0, 640, [(0, (0.86, 0.70, 0.36)), (0.5, (0.74, 0.60, 0.28)), (1, (0.52, 0.42, 0.18))]))
    ctx.rectangle(0, 300, 960, 340)
    ctx.fill()
    rnd = random.Random(7)
    for _ in range(260):                                       # dry grass texture
        x, y = rnd.uniform(0, 960), rnd.uniform(310, 640)
        h = 6 + (y - 300) * 0.05
        line(ctx, [(x, y), (x + rnd.uniform(-3, 3), y - h)], 1.6, darker((0.82, 0.66, 0.30), rnd.uniform(0.1, 0.4)), 0.7)
    soft(ctx, 760, 330, 420, 70, (1, 0.92, 0.60), 0.45)       # sun glow on the ground
    # waterhole
    soft(ctx, 520, 588, 200, 50, (0.30, 0.20, 0.10), 0.55)
    orb(ctx, 520, 586, 168, 40, (0.46, 0.34, 0.20), edge=0, shine=0.1)
    ctx.save()
    ctx.translate(520, 588)
    ctx.scale(150, 32)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.set_source(lin(ctx, 0, 556, 0, 620, [(0, (0.98, 0.78, 0.52)), (0.35, WATER), (1, (0.22, 0.42, 0.52))]))
    ctx.fill()
    # acacia tree (left)
    soft(ctx, 160, 600, 120, 18, (0.25, 0.14, 0.06), 0.55)
    form(ctx, [(132, 612), (138, 470), (146, 340), (122, 250), (136, 246), (158, 330), (176, 262), (192, 266),
               (170, 352), (166, 470), (176, 612)], BARK, [(140, 420, 10, 80, (0.70, 0.50, 0.32), 0.5)], k=0.12)
    for p in ([(130, 256), (80, 200), (40, 190)], [(186, 266), (240, 214), (276, 198)], [(150, 300), (150, 220)]):
        tube(ctx, p, 13, BARK)
    for x, y, rx, ry in ((70, 186, 92, 26), (160, 168, 110, 30), (250, 186, 76, 24), (120, 150, 80, 22),
                         (210, 148, 70, 20)):
        orb(ctx, x, y, rx, ry, LEAF, edge=1.5, shine=0.35)
        for k in range(9):
            u = k / 8
            orb(ctx, x - rx * 0.8 + u * rx * 1.6, y - ry * 0.4 + 6 * math.sin(k * 2.3), 12, 7,
                lighter(LEAF, 0.18 + 0.1 * (k % 3)), edge=0, shine=0.2)
    soft(ctx, 160, 196, 180, 20, (0.10, 0.18, 0.04), 0.35)
    # rocks by the water
    for x, y, rx, ry in ((372, 600, 34, 20), (404, 610, 22, 14), (688, 612, 28, 16)):
        orb(ctx, x, y, rx, ry, (0.60, 0.54, 0.48), edge=1.5)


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
def birds(ctx, t):
    for k in range(5):
        x = (k * 170 + t * 70) % 1100 - 70
        y = 64 + 18 * (k % 3) + 5 * math.sin(t * 2 + k)
        f = 7 * math.sin(t * 11 + k * 1.7)
        line(ctx, [(x - 15, y - f), (x - 6, y - 3), (x, y + 1), (x + 6, y - 3), (x + 15, y - f)], 3, (0.30, 0.16, 0.14), 0.85)


def giraffe(ctx, t, two_horns):
    sway = 2 * math.sin(t * 1.6)
    chew = 2.2 * math.sin(t * 7)
    soft(ctx, 380, 612, 90, 14, (0.25, 0.14, 0.06), 0.5)
    for x, x2, ph in ((334, 330, 0), (356, 352, 1), (414, 420, 2), (436, 444, 3)):    # legs
        tube(ctx, [(x, 440), (x2, 528), (x2 + 2, 604)], 14, GIR)
        orb(ctx, x2 + 2, 606, 9, 6, INK, edge=0, shine=0.2)
    hx, hy = 292 + sway, 200 + chew * 0.4                      # head
    pts = [(350, 400), (360, 360), (hx + 34, hy + 28), (hx + 20, hy + 14), (hx + 4, hy + 30), (332, 372), (324, 410)]

    def patches():
        for x, y, rx, ry in ((358, 412, 18, 13), (392, 396, 17, 12), (424, 410, 16, 13), (376, 438, 13, 10),
                             (410, 440, 14, 10), (446, 420, 12, 11), (334, 350, 10, 12), (322, 300, 9, 11),
                             (312, 256, 8, 10), (336, 320, 7, 9), (328, 276, 6, 8)):
            orb(ctx, x, y, rx, ry, GIR_P, edge=0, shine=0.15)
    form(ctx, [(318, 420), (330, 392), (380, 384), (440, 388), (466, 408), (462, 440), (420, 452), (360, 452)], GIR,
         [(380, 400, 40, 14, (1, 0.95, 0.75), 0.5)], inside=patches)
    form(ctx, pts, GIR, [(hx + 26, hy + 60, 10, 60, (1, 0.95, 0.75), 0.4)], inside=patches)
    line(ctx, [(hx + 30, hy + 30), (346, 300), (362, 372)], 5, (0.52, 0.30, 0.14), 0.9)     # mane
    tube(ctx, [(462, 412), (476, 440), (478, 470)], 4, GIR)    # tail
    orb(ctx, 478, 474, 5, 8, INK, edge=0)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(-0.25)
    for k, dx in enumerate((14, 2)):                           # ossicones: the front one is the hard difference
        if k == 1 and not two_horns:
            continue
        tube(ctx, [(dx + 8, -14), (dx + 6, -34)], 7, GIR)
        orb(ctx, dx + 6, -36, 5.5, 5.5, (0.30, 0.18, 0.10), edge=1)
    orb(ctx, 24, -8, 12, 6, GIR, rot=-0.5, edge=1.5)           # ear
    orb(ctx, 0, 0, 30, 18, GIR, edge=2)
    orb(ctx, -28, 6 + chew * 0.3, 16, 12, (0.90, 0.68, 0.36), edge=1.5)
    orb(ctx, -38, 3, 2.5, 2, INK, edge=0)
    orb(ctx, 4, -4, 5.5, 6, (0.12, 0.08, 0.06), edge=0, shine=0.5)
    orb(ctx, 2.5, -6, 1.6, 1.6, WHITE, edge=0, shine=0)
    line(ctx, [(-2, -11), (6, -12), (11, -9)], 2, INK, 0.8)
    ctx.restore()
    for k in range(3):                                         # leaves the giraffe tugs at
        a = 0.3 * math.sin(t * 7 + k)
        orb(ctx, hx - 44 + k * 7, hy + 10 + 4 * k, 7, 4, LEAF, rot=a, edge=1)


def elephant(ctx, t, tusk):
    flap = math.sin(t * 2.4)
    sw = math.sin(t * 1.9)
    soft(ctx, 700, 600, 150, 18, (0.25, 0.14, 0.06), 0.5)
    for x, ph in ((780, 0), (740, 1), (650, 2), (610, 3)):     # back legs first
        lift = 4 * max(0, math.sin(t * 1.5 + ph * 1.6)) if x > 700 else 0
        tube(ctx, [(x, 440), (x - 2, 520), (x, 590 - lift)], 46, ELE if x < 700 else darker(ELE, 0.15))
        for k in (-12, 0, 12):
            orb(ctx, x + k, 590 - lift, 5, 3, (0.86, 0.84, 0.80), edge=0)
    form(ctx, [(600, 420), (630, 360), (700, 340), (780, 350), (820, 390), (826, 450), (790, 492), (700, 500),
               (630, 486)], ELE, [(680, 372, 80, 22, (0.85, 0.84, 0.86), 0.45), (760, 470, 70, 26, (0.2, 0.2, 0.25), 0.3)])
    for k in range(4):                                         # skin wrinkles
        line(ctx, [(700 + k * 22, 360), (694 + k * 22, 380)], 2, darker(ELE, 0.4), 0.45)
    tube(ctx, [(818, 396), (836, 430), (834, 462)], 6, ELE)
    orb(ctx, 834, 466, 5, 8, INK, edge=0)
    # head, trunk, tusk, ear
    ctx.save()
    ctx.translate(590, 400)
    ctx.rotate(0.03 * sw)
    tip = (-62 + 10 * sw, 156 + 4 * sw)
    tube(ctx, [(-20, 20), (-44, 70), (-56 + 6 * sw, 120), tip], 30, ELE)
    for k in range(6):
        y = 50 + k * 18
        line(ctx, [(-56 + k * -1.5 + 6 * sw * k / 6, y), (-30 + k * -3, y + 3)], 1.6, darker(ELE, 0.4), 0.5)
    orb(ctx, 0, 0, 58, 60, ELE, edge=2)
    soft(ctx, -14, -24, 30, 20, (0.88, 0.88, 0.90), 0.45)
    if tusk:
        tube(ctx, [(-28, 40), (-44, 58), (-62, 60)], 13, TUSK)
    orb(ctx, -22, -8, 9, 9, (0.95, 0.93, 0.90), edge=1.2, shine=0.1)
    orb(ctx, -24, -7, 6, 6.5, (0.14, 0.10, 0.10), edge=0, shine=0.5)
    orb(ctx, -26, -9, 2, 2, WHITE, edge=0, shine=0)
    line(ctx, [(-36, -22), (-24, -26), (-12, -22)], 3, darker(ELE, 0.5), 0.8)
    ctx.save()
    ctx.translate(28, -6)
    ctx.scale(1 + 0.12 * flap, 1)
    form(ctx, [(-6, -46), (40, -56), (70, -24), (66, 30), (40, 66), (8, 58), (-4, 20)], darker(ELE, 0.05),
         [(30, 0, 24, 34, (0.85, 0.66, 0.66), 0.5)], k=0.16)
    ctx.restore()
    ctx.restore()
    tx, ty = 590 + tip[0], 400 + tip[1]
    for k in range(4):                                         # ripples where the trunk sips
        u = (t * 0.8 + k / 4) % 1.0
        ctx.save()
        ctx.translate(tx, ty + 4)
        ctx.scale(8 + 46 * u, 3 + 12 * u)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - u))
        ctx.set_line_width(2)
        ctx.stroke()


def jeep(ctx, t, hat_col):
    bob = 2.0 * math.sin(t * 9) * math.sin(t * 2.3)
    soft(ctx, 870, 612, 120, 14, (0.25, 0.14, 0.06), 0.55)
    for x in (812, 930):
        orb(ctx, x, 586, 30, 30, (0.16, 0.14, 0.13), edge=2, shine=0.25)
        orb(ctx, x, 586, 14, 14, (0.66, 0.64, 0.60), edge=1.5)
        ang = -t * 3
        for k in range(5):
            a = ang + k * math.tau / 5
            orb(ctx, x + 8 * math.cos(a), 586 + 8 * math.sin(a), 2.4, 2.4, INK, edge=0, shine=0)
    ctx.save()
    ctx.translate(0, bob)
    # tourist (behind the door)
    tube(ctx, [(886, 470), (884, 430)], 52, (0.30, 0.48, 0.60))
    tube(ctx, [(874, 438), (848, 432), (840, 402)], 15, (0.30, 0.48, 0.60))
    tube(ctx, [(898, 438), (880, 416), (856, 398)], 15, (0.30, 0.48, 0.60))
    orb(ctx, 884, 386, 24, 26, SKIN, edge=1.8)
    orb(ctx, 906, 386, 6, 9, SKIN, edge=1.2)
    soft(ctx, 870, 400, 10, 6, (1, 0.45, 0.40), 0.5)
    line(ctx, [(872, 404), (880, 408), (888, 405)], 2.2, INK, 0.9)
    box(ctx, 832, 372, 40, 28, 5, (0.16, 0.16, 0.18))          # camera at the eye
    orb(ctx, 832, 386, 12, 12, (0.30, 0.32, 0.38), edge=1.5)
    orb(ctx, 829, 384, 5, 5, (0.55, 0.75, 0.95), edge=0, shine=0.8)
    flash = max(0.0, 1 - ((t + 0.4) % 2.2) / 0.18)
    if flash > 0:
        soft(ctx, 824, 380, 46, 46, (1, 1, 0.9), 0.9 * flash)
    for s in (840, 852):
        orb(ctx, s, 400, 6, 5, SKIN, edge=1)
    # hat: the medium difference
    orb(ctx, 880, 362, 40, 9, hat_col, edge=1.8, shine=0.3)
    form(ctx, [(856, 364), (860, 340), (880, 332), (900, 340), (904, 364)], hat_col, edge=1.8)
    box(ctx, 858, 352, 44, 7, 3, darker(hat_col, 0.45), edge=0)
    # jeep body
    box(ctx, 786, 488, 16, 64, 6, (0.18, 0.18, 0.18))          # spare tyre at the back
    form(ctx, [(780, 470), (960, 470), (968, 520), (962, 566), (776, 566), (770, 520)], JEEP,
         [(820, 490, 60, 14, (0.75, 0.86, 0.55), 0.5)], k=0.08)
    box(ctx, 832, 484, 80, 44, 6, darker(JEEP, 0.12))
    line(ctx, [(838, 500), (906, 500)], 3, darker(JEEP, 0.4), 0.7)
    tube(ctx, [(820, 470), (812, 420)], 7, (0.25, 0.25, 0.25))  # roll bar
    tube(ctx, [(812, 420), (950, 420)], 7, (0.25, 0.25, 0.25))
    tube(ctx, [(950, 420), (956, 470)], 7, (0.25, 0.25, 0.25))
    orb(ctx, 958, 508, 8, 10, (1, 0.92, 0.6), edge=1.5, shine=0.8)
    box(ctx, 772, 560, 196, 10, 4, (0.24, 0.24, 0.24))
    ctx.restore()


def grass_front(ctx, t):
    for k in range(48):
        x = k * 21 + 6 * math.sin(k * 3.1)
        h = 26 + 18 * ((k * 7) % 5) / 4
        w = 8 * math.sin(t * 2.2 + k * 0.6)
        col = darker((0.86, 0.70, 0.30), 0.1 + 0.25 * ((k * 5) % 3) / 2)
        line(ctx, [(x, 646), (x + w * 0.4, 646 - h * 0.6), (x + w, 646 - h)], 4, col)
        line(ctx, [(x + 6, 646), (x + 6 + w * 0.5, 646 - h * 0.45), (x + 10 + w, 646 - h * 0.75)], 3, lighter(col, 0.2))


def draw_scene(ctx, variant, t=0.0):
    A = variant == "A"
    background(ctx)
    birds(ctx, t)
    giraffe(ctx, t, A)
    elephant(ctx, t, A)
    jeep(ctx, t, KHAKI if A else HAT_B)
    for k in range(18):                                        # dust motes in the golden light
        x = (k * 113 + 16 * t + 10 * math.sin(t + k)) % 960
        y = 280 + (k * 71 - 12 * t) % 300
        soft(ctx, x, y, 4, 4, (1, 0.95, 0.75), 0.6)
    grass_front(ctx, t)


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

    put(music_bed(sd.DUR, style=STYLE, beat_no=BEAT_NO, seed=60, breaks=[(sd.PUZZLE_END, sd.DIFFS[0][3])],
                  build=(4.0, sd.PUZZLE_END)), 0, 0.50)
    for s in range(int(sd.PUZZLE_END)):                        # ticks only while the clock runs
        put(sd.env_tone([1800 if s < 3 else 2400], 0.08, 70, 0.35, harm=0.5), s)
    sd._sfx(put)
    sd._finish(mix, path)


sd.lin = savanna_lin
sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header
sd.draw_frame = draw_frame
sd.build_audio = build_audio

if __name__ == "__main__":
    sd.main()
