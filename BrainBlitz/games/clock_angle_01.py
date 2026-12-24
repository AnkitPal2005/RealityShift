"""Brain Blitz clock_angle_01 - "WHAT ANGLE AT 3:15?" clock-hands puzzle on a stone clock tower at dusk.

World: old European town square at dusk - far skyline of spires and domes, near half-timbered houses, a stone clock
tower with a big antique clock, cobblestone plaza down to the bottom edge, pigeons flapping, clouds drifting.

Options: 1) 0   2) 7.5   3) 15   4) 30 (degrees).
Trap: the minute hand points exactly at 3, so most people say 0.
Answer: 2) 7.5 - in 15 minutes the hour hand moves 1/4 of the way from 3 to 4 = 30 / 4 = 7.5 degrees.

Timeline: 0-7 countdown | 7-15.5 steps (minute hand, hour hand creeps, 30/4, stamps) |
          15.5-20.5 answer with punch-in on the wedge | 20.5-25 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/clock_angle_01.py            -> output/clock_angle_01/clock_angle_01.mp4
        python games/clock_angle_01.py --preview  -> preview stills only
"""
import os
import sys
import math
import random
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, text, rrect, INK  # noqa: E402
import shade as sh  # noqa: E402
from shade import form, orb, box, tube, soft, lighter, darker  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "clock_angle_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 72
STYLE = "phonk"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.90, 0.22, 0.25)
GREEN = (0.30, 0.88, 0.48)
GOLD = (1.0, 0.82, 0.25)
YEL = (1.0, 0.92, 0.35)
CYAN = (0.35, 0.85, 1.0)
ORANGE = (1.0, 0.55, 0.20)
DEG = "\u00b0"

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 15.5, 20.5, 25.0
S1, S2, S3, STAMP_T = 7.0, 9.4, 11.8, 13.8
FF0, FF1 = S2 + 0.5, S2 + 2.2          # fast-forward 3:00 -> 3:15

# ----------------------------------------------------------------- the puzzle (checked in code)
HOUR, MINUTE = 3, 15
MIN_ANG = MINUTE * 6.0                  # minute hand: 6 deg per minute
HOUR_ANG = HOUR * 30.0 + MINUTE * 0.5   # hour hand: 30 deg per hour + 0.5 deg per minute
ANGLE = abs(HOUR_ANG - MIN_ANG)
ANGLE = min(ANGLE, 360 - ANGLE)
OPTIONS = [0.0, 7.5, 15.0, 30.0]
assert MIN_ANG == 90.0 and HOUR_ANG == 97.5, (MIN_ANG, HOUR_ANG)
assert ANGLE == 30.0 / 4 == 7.5, ANGLE
assert sum(1 for o in OPTIONS if o == ANGLE) == 1
ANSWER = OPTIONS.index(ANGLE) + 1
assert ANSWER == 2
OPT_TXT = ["0" + DEG, "7.5" + DEG, "15" + DEG, "30" + DEG]

C = (540.0, 760.0)      # clock centre (world)
R = 200.0               # clock face radius
HORIZON = 1440


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


def pt(ang, r):
    a = math.radians(ang - 90)
    return C[0] + r * math.cos(a), C[1] + r * math.sin(a)


# ----------------------------------------------------------------- camera
# (t, zoom, focus x, focus y, screen y of focus)
CAM = [(0.0, 1.00, 540, 900, 900), (PICK_END, 1.05, 540, 880, 880), (S1 + 0.8, 1.12, 540, 800, 800),
       (STAMP_T, 1.12, 540, 800, 800), (STAMP_T + 0.8, 1.04, 540, 900, 900), (ANS_T, 1.04, 540, 900, 900),
       (ANS_T + 0.45, 2.6, 700, 776, 760), (PROMPT_T, 2.72, 700, 776, 760), (PROMPT_T + 0.9, 1.0, 540, 900, 900),
       (DUR, 1.03, 540, 900, 900)]


def cam(t):
    for (t0, *a), (t1, *b) in zip(CAM, CAM[1:]):
        if t0 <= t <= t1:
            u = ease((t - t0) / (t1 - t0)) if t1 > t0 else 1
            s, fx, fy, sy = (p + (q - p) * u for p, q in zip(a, b))
            break
    else:
        s, fx, fy, sy = CAM[-1][1:]
    fx += 8 * math.sin(t * 0.5)                          # slow drift pan
    if t >= ANS_T and t < ANS_T + 0.6:                   # punch-in shake
        k = 1 - (t - ANS_T) / 0.6
        fy += 6 * k * math.sin(t * 70)
    return s, fx, fy, sy


def apply_cam(ctx, t, depth=1.0):
    s, fx, fy, sy = cam(t)
    s = 1 + (s - 1) * depth
    ctx.translate(540, sy)
    ctx.scale(s, s)
    ctx.translate(-fx, -fy)


# ----------------------------------------------------------------- static layers (cached at 2x)
SS = 2
_CACHE = {}


def cached(name, painter):
    if name not in _CACHE:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SS, H * SS)
        c = cairo.Context(s)
        c.scale(SS, SS)
        painter(c)
        _CACHE[name] = s
    return _CACHE[name]


def blit(ctx, name, painter):
    s = cached(name, painter)
    ctx.save()
    ctx.scale(1 / SS, 1 / SS)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint()
    ctx.restore()


def paint_far(ctx):
    """Layer 1: distant skyline - spires, domes, chimneys in hazy violet with tiny lit windows."""
    rnd = random.Random(4)
    base = (0.40, 0.31, 0.50)
    x = -20
    wins = []
    while x < W + 20:
        w = rnd.randint(70, 130)
        h = rnd.randint(260, 520)
        top = HORIZON - h
        col = sh.mix(base, (0.55, 0.40, 0.58), rnd.random() * 0.5)
        box(ctx, x, top, w, h + 10, 4, col, edge=1.2)
        kind = rnd.random()
        if kind < 0.35:                                   # pointed roof
            form(ctx, [(x - 6, top + 2), (x + w / 2, top - rnd.randint(70, 140)), (x + w + 6, top + 2)],
                 darker(col, 0.2), edge=1.2, k=0.02)
        elif kind < 0.5:                                  # dome
            orb(ctx, x + w / 2, top, w * 0.42, w * 0.38, darker(col, 0.1), edge=1.2, shine=0.25)
            tube(ctx, [(x + w / 2, top - w * 0.38), (x + w / 2, top - w * 0.38 - 40)], 5, darker(col, 0.3), edge=0)
        elif kind < 0.62:                                 # church spire
            sx = x + w / 2
            box(ctx, sx - 22, top - 120, 44, 130, 3, col, edge=1.2)
            form(ctx, [(sx - 28, top - 118), (sx, top - 300), (sx + 28, top - 118)], darker(col, 0.25), edge=1.2,
                 k=0.01)
        else:                                             # chimneys
            for cxn in (x + w * 0.25, x + w * 0.7):
                box(ctx, cxn, top - 34, 16, 40, 2, darker(col, 0.15), edge=1)
        for wy in range(top + 30, HORIZON - 40, 46):
            for wx in range(int(x + 14), int(x + w - 18), 28):
                if rnd.random() < 0.22:
                    wins.append((wx, wy))
        x += w - rnd.randint(0, 20)
    for wx, wy in wins:
        ctx.rectangle(wx, wy, 9, 14)
        ctx.set_source_rgba(1.0, 0.82, 0.45, 0.8)
        ctx.fill()
    g = cairo.LinearGradient(0, HORIZON - 600, 0, HORIZON)        # dusk haze
    g.add_color_stop_rgba(0, 0.95, 0.55, 0.45, 0.0)
    g.add_color_stop_rgba(1, 0.98, 0.62, 0.45, 0.45)
    ctx.rectangle(0, HORIZON - 600, W, 600)
    ctx.set_source(g)
    ctx.fill()


NEAR_HOUSES = [  # x, width, wall top, wall colour, roof colour
    (-40, 210, 900, (0.86, 0.70, 0.46), (0.62, 0.24, 0.18)),
    (150, 190, 1010, (0.78, 0.52, 0.40), (0.40, 0.26, 0.30)),
    (790, 200, 960, (0.62, 0.66, 0.64), (0.58, 0.22, 0.17)),
    (960, 180, 870, (0.88, 0.76, 0.55), (0.36, 0.28, 0.34)),
]
WINDOWS = []
LAMPS = (70, 1010)      # (x, y, w, h) lit windows, flickered live


def house(ctx, x, w, top, wall, roof):
    box(ctx, x, top, w, HORIZON - top + 20, 6, wall,
        blobs=[(x + w * 0.2, top + 80, w * 0.5, 160, (1, 0.9, 0.7), 0.35),
               (x + w * 0.95, top + 300, w * 0.4, 400, (0.25, 0.1, 0.2), 0.35)], edge=2.5)
    beam = darker(wall, 0.65)                                 # half-timber beams
    for yy in range(top + 110, HORIZON, 170):
        sh.line(ctx, [(x + 4, yy), (x + w - 4, yy)], 9, beam, 0.85)
    for xx in (x + 10, x + w - 10):
        sh.line(ctx, [(xx, top + 6), (xx, HORIZON)], 9, beam, 0.85)
    sh.line(ctx, [(x + 10, top + 110), (x + w / 2, top + 280)], 7, beam, 0.7)
    sh.line(ctx, [(x + w - 10, top + 110), (x + w / 2, top + 280)], 7, beam, 0.7)
    for yy in range(top + 140, HORIZON - 120, 170):
        for xx in (x + w * 0.28, x + w * 0.72):
            ww, hh = 44, 70
            box(ctx, xx - ww / 2 - 6, yy - 6, ww + 12, hh + 12, 5, darker(wall, 0.45), edge=1.5)
            lit = (int(xx) + yy) % 3 != 0
            col = (1.0, 0.78, 0.38) if lit else (0.22, 0.20, 0.32)
            box(ctx, xx - ww / 2, yy, ww, hh, 4, col, edge=1.5)
            sh.line(ctx, [(xx, yy), (xx, yy + hh)], 4, darker(wall, 0.6))
            sh.line(ctx, [(xx - ww / 2, yy + hh / 2), (xx + ww / 2, yy + hh / 2)], 4, darker(wall, 0.6))
            if lit:
                WINDOWS.append((xx, yy + hh / 2, ww, hh))
            box(ctx, xx - ww / 2 - 10, yy + hh + 4, ww + 20, 12, 4, darker(wall, 0.3), edge=1.2)
    # steep tiled roof
    apex = top - w * 0.95
    pts = [(x - 24, top + 8), (x + w / 2, apex), (x + w + 24, top + 8)]
    form(ctx, pts, roof, edge=2.5, k=0.0,
         inside=lambda: [sh.line(ctx, [(x - 30, yy), (x + w + 30, yy)], 3, darker(roof, 0.4), 0.7)
                         for yy in range(int(apex) + 30, top + 10, 26)])
    box(ctx, x + w * 0.62, apex + w * 0.35, 26, w * 0.4, 3, darker(roof, 0.1), edge=1.5)   # chimney


def paint_near(ctx):
    """Layer 2 + 3: near houses, the stone clock tower and the cobblestone plaza."""
    WINDOWS.clear()
    for hdef in NEAR_HOUSES:
        house(ctx, *hdef)
    # ---- tower body
    stone = (0.70, 0.60, 0.52)
    tx0, tx1, ttop = 300, 780, 470

    def blocks():
        rnd = random.Random(9)
        for j, yy in enumerate(range(ttop, HORIZON + 40, 46)):
            sh.line(ctx, [(tx0, yy), (tx1, yy)], 2.5, darker(stone, 0.45), 0.6)
            off = 0 if j % 2 else 45
            for xx in range(tx0 + off, tx1, 90):
                sh.line(ctx, [(xx, yy), (xx, yy + 46)], 2.5, darker(stone, 0.45), 0.6)
                if rnd.random() < 0.3:
                    soft(ctx, xx + 45, yy + 23, 40, 18, darker(stone, 0.3), 0.25)
    box(ctx, tx1 - 10, ttop + 10, 60, HORIZON - ttop + 10, 4, darker(stone, 0.35), edge=2)     # side face
    box(ctx, tx0, ttop, tx1 - tx0, HORIZON - ttop + 20, 6, stone,
        blobs=[(tx0 + 60, ttop + 300, 160, 600, (1.0, 0.78, 0.55), 0.35),
               (tx1 - 40, ttop + 500, 120, 700, (0.2, 0.08, 0.15), 0.4)],
        inside=blocks, edge=3)
    # belfry with arches above the clock
    box(ctx, tx0 + 20, 300, tx1 - tx0 - 40, ttop - 290, 6, lighter(stone, 0.05), edge=2.5,
        blobs=[(tx0 + 100, 330, 120, 80, (1, 0.85, 0.6), 0.4)])
    for k in range(4):
        ax = tx0 + 75 + k * 110
        ctx.new_path()
        ctx.move_to(ax - 32, ttop - 10)
        ctx.line_to(ax - 32, 360)
        ctx.arc(ax, 360, 32, math.pi, 2 * math.pi)
        ctx.line_to(ax + 32, ttop - 10)
        ctx.close_path()
        g = cairo.LinearGradient(0, 330, 0, ttop)
        g.add_color_stop_rgb(0, 0.10, 0.08, 0.16)
        g.add_color_stop_rgb(1, 0.25, 0.16, 0.22)
        ctx.set_source(g)
        ctx.fill()
    box(ctx, tx0 - 20, ttop - 14, tx1 - tx0 + 40, 36, 6, darker(stone, 0.1), edge=2.5)     # cornice
    box(ctx, tx0 - 10, 286, tx1 - tx0 + 20, 30, 6, darker(stone, 0.1), edge=2.5)
    # slate spire
    form(ctx, [(tx0 - 10, 292), (540, 40), (tx1 + 10, 292)], (0.30, 0.34, 0.46), edge=3, k=0.0,
         blobs=[(470, 220, 60, 120, (0.8, 0.8, 1.0), 0.35)],
         inside=lambda: [sh.line(ctx, [(300, yy), (780, yy)], 3, (0.18, 0.2, 0.3), 0.6) for yy in range(70, 292, 24)])
    # clock surround (stone square with corner ornaments)
    box(ctx, C[0] - 240, C[1] - 240, 480, 480, 20, lighter(stone, 0.12), edge=3,
        blobs=[(C[0] - 150, C[1] - 160, 160, 120, (1, 0.9, 0.7), 0.45)])
    # door
    ctx.new_path()
    ctx.move_to(480, HORIZON)
    ctx.line_to(480, 1330)
    ctx.arc(540, 1330, 60, math.pi, 2 * math.pi)
    ctx.line_to(600, HORIZON)
    ctx.close_path()
    sh._paint(ctx, (0.40, 0.22, 0.14), (480, 1270, 520, HORIZON),
              [(520, 1320, 30, 60, (1, 0.8, 0.6), 0.3)],
              lambda: [sh.line(ctx, [(xx, 1260), (xx, HORIZON)], 3, (0.2, 0.1, 0.06), 0.8) for xx in (510, 540, 570)],
              3)
    # ---- plaza
    g = cairo.LinearGradient(0, HORIZON, 0, H)
    g.add_color_stop_rgb(0, 0.62, 0.48, 0.44)
    g.add_color_stop_rgb(1, 0.30, 0.22, 0.26)
    ctx.rectangle(0, HORIZON, W, H - HORIZON)
    ctx.set_source(g)
    ctx.fill()
    rnd = random.Random(21)
    y = HORIZON + 4
    row = 0
    while y < H + 40:
        u = (y - HORIZON) / (H - HORIZON)
        sw = 22 + 70 * u
        shh = 7 + 26 * u
        x = -sw if row % 2 else -sw / 2
        while x < W + sw:
            base = sh.mix((0.66, 0.54, 0.50), (0.48, 0.44, 0.52), rnd.random())
            base = sh.mix(base, (0.98, 0.70, 0.52), 0.25 * (1 - u))          # warm dusk light far away
            orb(ctx, x + rnd.uniform(-2, 2), y, sw * 0.46, shh * 0.5, base, edge=1.0, shine=0.35)
            x += sw
        y += shh * 0.95
        row += 1
    # tower shadow on the plaza
    soft(ctx, 560, HORIZON + 30, 340, 50, (0.15, 0.05, 0.12), 0.5)
    # lamp posts
    for lx in LAMPS:
        soft(ctx, lx + 30, 1760, 70, 16, (0.1, 0.02, 0.08), 0.5)
        box(ctx, lx - 22, 1720, 44, 40, 6, (0.18, 0.18, 0.22), edge=2)
        tube(ctx, [(lx, 1730), (lx, 1530)], 16, (0.22, 0.22, 0.28))
        box(ctx, lx - 30, 1460, 60, 70, 8, (0.95, 0.80, 0.45), edge=2.5)
        form(ctx, [(lx - 40, 1464), (lx, 1425), (lx + 40, 1464)], (0.20, 0.20, 0.26), edge=2, k=0.0)


# ----------------------------------------------------------------- live world parts
def sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, HORIZON)
    g.add_color_stop_rgb(0.0, 0.09, 0.10, 0.28)
    g.add_color_stop_rgb(0.40, 0.36, 0.24, 0.48)
    g.add_color_stop_rgb(0.72, 0.88, 0.46, 0.42)
    g.add_color_stop_rgb(1.0, 1.0, 0.76, 0.45)
    ctx.rectangle(-200, -400, W + 400, HORIZON + 800)
    ctx.set_source(g)
    ctx.fill()
    soft(ctx, 840, 1250, 520, 380, (1.0, 0.82, 0.50), 0.55)
    orb(ctx, 840, 1280, 90, 90, (1.0, 0.86, 0.55), edge=0, shine=0.6)
    rnd = random.Random(3)
    for k in range(40):
        sx, sy = rnd.uniform(0, W), rnd.uniform(0, 520)
        a = 0.35 + 0.35 * math.sin(t * rnd.uniform(1.5, 4) + k)
        soft(ctx, sx, sy, 5, 5, (1, 1, 0.9), a)


CLOUDS = [(0, 330, 1.0, 16), (420, 520, 1.3, 11), (850, 240, 0.8, 22), (1200, 640, 1.1, 14), (650, 760, 0.7, 19)]


def clouds(ctx, t):
    for x0, y, k, v in CLOUDS:
        x = (x0 + v * t) % 1600 - 260
        for dx, dy, rx, ry in ((0, 0, 120, 46), (-90, 14, 80, 34), (95, 10, 95, 38), (30, -30, 80, 40)):
            soft(ctx, x + dx * k, y + dy * k + 16 * k, rx * k * 1.1, ry * k, (0.30, 0.18, 0.40), 0.55)
            soft(ctx, x + dx * k, y + dy * k, rx * k, ry * k * 0.9, (1.0, 0.68, 0.62), 0.75)
            soft(ctx, x + dx * k - 15 * k, y + dy * k - 12 * k, rx * k * 0.6, ry * k * 0.5, (1, 0.9, 0.82), 0.6)


def pigeon(ctx, x, y, s, flap, face=1, peck=0.0, flying=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * face, s)
    body = (0.58, 0.60, 0.72)
    if flying:
        wing_up = math.sin(flap)
        form(ctx, [(-10, -4), (-30, -4 - 46 * wing_up), (6, -10 - 30 * wing_up), (14, -4)], darker(body, 0.2),
             edge=1.5)
    orb(ctx, 0, 0, 30, 17, body, edge=1.8)
    form(ctx, [(-24, -4), (-46, -10), (-44, 6), (-24, 6)], darker(body, 0.3), edge=1.5, k=0.05)   # tail
    hx, hy = 26, -16 + peck * 22
    orb(ctx, hx - 6, hy + 8, 11, 12, (0.45, 0.62, 0.58), edge=1.2)                           # green neck
    orb(ctx, hx, hy, 11, 10, darker(body, 0.1), edge=1.5)
    form(ctx, [(hx + 9, hy - 2), (hx + 20, hy + 2), (hx + 9, hy + 4)], (0.95, 0.70, 0.35), edge=1, k=0.02)
    ctx.arc(hx + 4, hy - 2, 2.6, 0, math.tau)
    ctx.set_source_rgb(0.95, 0.45, 0.15)
    ctx.fill()
    if flying:
        wing_up = math.sin(flap)
        form(ctx, [(-8, -2), (-20, -6 - 54 * wing_up), (14, -14 - 36 * wing_up), (16, -2)], lighter(body, 0.15),
             edge=1.5)
    else:
        form(ctx, [(-18, -6), (14, -10), (12, 6), (-16, 8)], darker(body, 0.15), edge=1.5)
        for lx in (-4, 6):
            sh.line(ctx, [(lx, 15), (lx, 28)], 3, (0.9, 0.45, 0.35))
    ctx.restore()


FLOCK = [(0, 540, 0.75, 120, 0.0), (220, 600, 0.6, 105, 1.3), (-180, 470, 0.5, 140, 2.2),
         (600, 660, 0.55, 95, 0.7), (900, 420, 0.45, 130, 3.1)]


def flying_pigeons(ctx, t):
    for x0, y0, s, v, ph in FLOCK:
        x = (x0 + v * t) % 1500 - 200
        y = y0 + 24 * math.sin(t * 1.3 + ph)
        pigeon(ctx, x, y, s, t * 14 + ph, face=1)


def ground_pigeons(ctx, t):
    for x, y, s, face, ph in ((300, 1720, 1.1, 1, 0.0), (760, 1680, 1.0, -1, 1.7), (620, 1820, 1.25, 1, 3.3)):
        cyc = (t * 1.1 + ph) % 2.0
        peck = max(0.0, math.sin(cyc * math.pi * 2)) if cyc < 0.5 else 0.0
        hop = 10 * abs(math.sin(t * 3 + ph)) if cyc > 1.4 else 0
        soft(ctx, x, y + 30 * s, 40 * s, 8 * s, (0.1, 0.02, 0.08), 0.45)
        pigeon(ctx, x + 6 * math.sin(t * 0.7 + ph), y - hop, s, 0, face=face, peck=peck, flying=False)


def window_glow(ctx, t):
    for k, (x, y, w, h) in enumerate(WINDOWS):
        a = 0.35 + 0.12 * math.sin(t * 3.1 + k * 1.7)
        soft(ctx, x, y, w * 1.2, h * 0.9, (1.0, 0.75, 0.35), a)
    for k, lx in enumerate(LAMPS):
        a = 0.6 + 0.12 * math.sin(t * 9 + k * 2) + 0.06 * math.sin(t * 23 + k)
        soft(ctx, lx, 1495, 120, 120, (1.0, 0.80, 0.40), a)


def flag(ctx, t):
    tube(ctx, [(540, 50), (540, -40)], 6, (0.3, 0.3, 0.35))
    pts_top, pts_bot = [], []
    for i in range(7):
        u = i / 6
        wv = 10 * math.sin(t * 5 - u * 4) * u
        pts_top.append((540 + u * 90, -38 + wv))
        pts_bot.append((540 + u * 90, 2 + wv))
    form(ctx, pts_top + pts_bot[::-1], (0.85, 0.20, 0.25), edge=1.5, k=0.08)


# ----------------------------------------------------------------- clock
def hands_at(t):
    """Minute count on the clock at time t (15 normally, fast-forwarded 0 -> 15 in step 2)."""
    m = float(MINUTE)
    if S2 <= t < FF1:
        if t < FF0:
            m = MINUTE * (1 - ease((t - S2) / (FF0 - S2)))
        else:
            m = MINUTE * ease((t - FF0) / (FF1 - FF0))
    return m


def hand(ctx, ang, length, width, col, glow=None, ga=0.0):
    ctx.save()
    ctx.translate(*C)
    ctx.rotate(math.radians(ang))
    soft(ctx, 10, -length * 0.45 + 12, width * 1.2, length * 0.6, (0.1, 0.05, 0.05), 0.35)     # cast shadow
    if glow and ga > 0:
        soft(ctx, 0, -length * 0.5, width * 2.6, length * 0.75, glow, ga)
    w = width
    pts = [(0, length * 0.22), (w * 0.55, length * 0.1), (w * 0.45, 0), (w * 0.28, -length * 0.62),
           (w * 0.95, -length * 0.74), (0, -length), (-w * 0.95, -length * 0.74), (-w * 0.28, -length * 0.62),
           (-w * 0.45, 0), (-w * 0.55, length * 0.1)]
    form(ctx, pts, col, edge=2.5, k=0.04, blobs=[(-w * 0.2, -length * 0.4, w * 0.3, length * 0.4,
                                                   (1, 0.95, 0.8), 0.35)])
    orb(ctx, 0, -length * 0.74, w * 0.35, w * 0.35, GOLD, edge=1.2)
    ctx.restore()


def clock(ctx, t):
    cx, cy = C
    soft(ctx, cx + 14, cy + 18, R + 40, R + 40, (0.1, 0.03, 0.08), 0.5)
    orb(ctx, cx, cy, R + 26, R + 26, (0.86, 0.64, 0.26), edge=3, shine=0.6)         # brass bezel
    orb(ctx, cx, cy, R + 8, R + 8, (0.45, 0.30, 0.15), edge=2, shine=0.2)
    orb(ctx, cx, cy, R, R, (0.97, 0.92, 0.78), edge=2.5, shine=0.35)                 # ivory face
    soft(ctx, cx + 60, cy + 70, R * 0.9, R * 0.8, (0.6, 0.45, 0.3), 0.25)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(60):                                                              # ticks
        a = k * 6
        big = k % 5 == 0
        x0, y0 = pt(a, R - (24 if big else 12))
        x1, y1 = pt(a, R - 4)
        ctx.move_to(x0, y0)
        ctx.line_to(x1, y1)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(6 if big else 2.5)
        ctx.stroke()
    roman = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    for k, s in enumerate(roman):
        x, y = pt(k * 30, R - 62)
        text(ctx, s, x, y, 44 if len(s) < 4 else 38, (0.20, 0.14, 0.12))

    # step 1: the minute hand's 90 deg sweep (12 -> 3)
    if S1 <= t < S3:
        u = ease(clamp((t - S1 - 0.3) / 0.9))
        a = clamp((S3 - t) / 0.4) if t > S3 - 0.4 else 1
        ctx.move_to(cx, cy)
        ctx.arc(cx, cy, R - 30, -math.pi / 2, -math.pi / 2 + math.radians(90 * u))
        ctx.close_path()
        ctx.set_source_rgba(*CYAN, 0.35 * a)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.1, 0.4, 0.7, 0.8 * a)
        ctx.set_line_width(4)
        ctx.stroke()
    # step 3+: the 3 -> 4 gap (30 deg) split into quarters on the rim
    if S3 <= t < PROMPT_T:
        u = clamp((t - S3) / 0.6)
        for q in range(4):
            a0 = 90 + q * 7.5
            if u < (q + 1) / 4:
                continue
            ctx.new_path()
            ctx.arc(cx, cy, R + 17, math.radians(a0 - 90 + 0.6), math.radians(a0 + 7.5 - 90 - 0.6))
            ctx.set_source_rgb(*(ORANGE if q == 0 else (0.98, 0.95, 0.85)))
            ctx.set_line_width(16)
            ctx.stroke()
    m = hands_at(t)
    min_ang = m * 6
    hour_ang = HOUR * 30 + m * 0.5
    g_min = 0.55 if S1 <= t < S2 else 0.0
    g_hr = 0.6 if S2 <= t < S3 + 0.6 else 0.0
    hand(ctx, hour_ang, R * 0.62, 32, (0.82, 0.50, 0.16), ORANGE, g_hr)
    hand(ctx, min_ang, R * 0.90, 20, (0.14, 0.14, 0.22), CYAN, g_min)
    orb(ctx, cx, cy, 18, 18, GOLD, edge=2)
    # the wedge between the hands
    if t >= S3 + 0.6:
        pulse = 0.7 + 0.3 * math.sin(t * 8)
        u = ease(clamp((t - S3 - 0.6) / 0.5))
        ctx.move_to(cx, cy)
        ctx.arc(cx, cy, (R - 6) * u, math.radians(MIN_ANG - 90), math.radians(HOUR_ANG - 90))
        ctx.close_path()
        ctx.set_source_rgba(1.0, 0.85, 0.1, 0.8 * pulse)
        ctx.fill_preserve()
        ctx.set_source_rgb(0.7, 0.2, 0.05)
        ctx.set_line_width(2.5)
        ctx.stroke()

        for ang, col in ((MIN_ANG, CYAN), (HOUR_ANG, ORANGE)):      # ray along each hand
            x1, y1 = pt(ang, (R - 6) * u)
            ctx.move_to(cx, cy)
            ctx.line_to(x1, y1)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(7)
            ctx.stroke_preserve()
            ctx.set_source_rgb(*col)
            ctx.set_line_width(3.5)
            ctx.stroke()
        orb(ctx, cx, cy, 18, 18, GOLD, edge=2)
    # hand labels while explaining
    if S1 <= t < STAMP_T:
        x, y = pt(min_ang - 14, R * 0.66)
        text(ctx, "MIN", x, y, 34, CYAN, stroke=INK, sw=6)
        if t >= S2:
            x, y = pt(hour_ang + 30, R * 0.42)
            text(ctx, "HOUR", x, y, 34, ORANGE, stroke=INK, sw=6)


def draw_world(ctx, t):
    ctx.save()
    apply_cam(ctx, t, 0.2)
    sky(ctx, t)
    clouds(ctx, t)
    ctx.restore()
    ctx.save()
    apply_cam(ctx, t, 0.55)
    blit(ctx, "far", paint_far)
    flying_pigeons(ctx, t)
    ctx.restore()
    ctx.save()
    apply_cam(ctx, t, 1.0)
    blit(ctx, "near", paint_near)
    window_glow(ctx, t)
    flag(ctx, t)
    clock(ctx, t)
    ground_pigeons(ctx, t)
    ctx.restore()


# ----------------------------------------------------------------- HUD
def pop(ctx, s, x, y, size, col, k=1.0, sw=12, maxw=900):
    if k <= 0:
        return
    size = fit(ctx, s, size, maxw)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def plaque(ctx, s, t, col=WHITE, k=1.0, size=78):
    """Equation plaque in the eye zone (y 1030-1150)."""
    if k <= 0:
        return
    ctx.save()
    ctx.translate(540, 1090)
    ctx.scale(k, k)
    box(ctx, -420, -62, 840, 124, 26, (0.22, 0.17, 0.30), edge=3,
        blobs=[(-260, -40, 260, 40, (0.7, 0.6, 0.9), 0.35)])
    ctx.new_path()
    rrect(ctx, -412, -54, 824, 108, 20)
    ctx.set_source_rgb(*GOLD)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, s, 0, 2, fit(ctx, s, size, 760), col, stroke=INK, sw=10)
    ctx.restore()


OPT_X = [150, 403, 677, 930]
OPT_Y = 1340


def options(ctx, t):
    for j in range(4):
        x = OPT_X[j]
        win = j + 1 == ANSWER
        bob = 5 * math.sin(t * 2.4 + j * 1.3)
        k = 1.0
        if win and t >= ANS_T:
            k = 1 + 0.10 * ease_out_back(clamp((t - ANS_T) / 0.35)) + 0.03 * math.sin(t * 6)
        dim = t >= STAMP_T + 0.25 * j and not win and t < PROMPT_T
        ctx.save()
        ctx.translate(x, OPT_Y + bob)
        ctx.scale(k, k)
        if win and t >= ANS_T:
            soft(ctx, 0, 0, 190, 120, (0.5, 1.0, 0.5), 0.7)
        col = (0.95, 0.74, 0.32) if not (win and t >= ANS_T) else (0.45, 0.90, 0.50)
        soft(ctx, 8, 70, 110, 20, (0.05, 0.0, 0.05), 0.5)
        box(ctx, -112, -62, 224, 124, 22, darker(col, 0.15) if dim else col, edge=3,
            blobs=[(-50, -40, 90, 30, (1, 1, 0.9), 0.55)])
        ctx.arc(-80, -34, 30, 0, math.tau)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        text(ctx, str(j + 1), -80, -32, 40, WHITE)
        text(ctx, OPT_TXT[j], 14, 8, fit(ctx, OPT_TXT[j], 70, 160), WHITE, stroke=INK, sw=9)
        ctx.restore()
        if dim:                                          # red X stamp
            u = ease_out_back(clamp((t - STAMP_T - 0.25 * j) / 0.3))
            ctx.save()
            ctx.translate(x, OPT_Y + bob)
            ctx.scale(u, u)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for sg in (-1, 1):
                ctx.move_to(-60, -55 * sg)
                ctx.line_to(60, 55 * sg)
                ctx.set_source_rgb(*INK)
                ctx.set_line_width(26)
                ctx.stroke_preserve()
                ctx.set_source_rgb(*RED)
                ctx.set_line_width(15)
                ctx.stroke()
            ctx.restore()


def timer(ctx, t):
    left = PICK_END - t
    cx, cy, r = 975, 520, 60
    soft(ctx, cx + 4, cy + 8, r + 10, r + 10, (0, 0, 0), 0.4)
    orb(ctx, cx, cy, r, r, (0.98, 0.96, 0.92), edge=3)
    ctx.new_path()
    ctx.arc(cx, cy, r - 11, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
    ctx.set_source_rgb(*RED)
    ctx.set_line_width(12)
    ctx.stroke()
    n = min(7, max(1, math.ceil(left)))
    k = 1 + 0.15 * (1 - (left % 1))
    pop(ctx, str(n), cx, cy + 3, 64 * k, INK, sw=0)


def header(ctx, t):
    soft(ctx, 560, 340, 620, 150, (0.06, 0.02, 0.12), 0.6)
    if t < PICK_END:
        pulse = 1 + 0.04 * math.sin(t * 6)
        pop(ctx, "95% SAY 0" + DEG + "!", 560, 290, 112, GOLD, pulse, 14, 760)
        pop(ctx, "WHAT ANGLE AT 3:15?", 560, 405, 78, WHITE, 1.0, 11, 820)
        plaque(ctx, "ANGLE BETWEEN HANDS = ?", t, YEL, 1 + 0.015 * math.sin(t * 4), 70)
        timer(ctx, t)
    elif t < ANS_T:
        if t < S2:
            h1, h2, pl = "STEP 1: MINUTE HAND", "POINTS EXACTLY AT 3", "15 MIN x 6" + DEG + " = 90" + DEG
            t0 = S1
        elif t < S3:
            h1, h2 = "STEP 2: HOUR HAND", "IT MOVES TOO!"
            pl = "3:%02d  HOUR HAND CREEPS" % int(round(hands_at(t)))
            t0 = S2
        elif t < STAMP_T:
            h1, h2, pl = "1/4 OF THE WAY TO 4", "3 TO 4 = 30" + DEG, "30" + DEG + " / 4 = 7.5" + DEG
            t0 = S3
        else:
            h1, h2, pl = "SO THE ANGLE IS...", "HOUR 97.5" + DEG + "  MIN 90" + DEG, "97.5 - 90 = 7.5" + DEG
            t0 = STAMP_T
        k = ease_out_back(clamp((t - t0) / 0.3))
        pop(ctx, h1, 560, 290, 92, WHITE, k, 12, 800)
        pop(ctx, h2, 560, 400, 64, YEL, k, 10, 800)
        plaque(ctx, pl, t, WHITE, k)
    elif t < PROMPT_T:
        k = ease_out_back(clamp((t - ANS_T) / 0.35))
        pop(ctx, "ANSWER: 2) 7.5" + DEG + "!", 560, 290, 104, (0.55, 1.0, 0.60), k, 14, 800)
        pop(ctx, "NOT 0" + DEG + " - THE HOUR HAND MOVED", 560, 400, 60, WHITE,
            ease_out_back(clamp((t - ANS_T - 0.3) / 0.3)), 10, 820)
        plaque(ctx, "7.5" + DEG, t, YEL, ease_out_back(clamp((t - ANS_T - 0.15) / 0.35)) * (1 + 0.03 * math.sin(t * 7)),
               100)
        # wedge pointer in the eye zone
        q = t - ANS_T
        if q > 0.5:
            u = ease(clamp((q - 0.5) / 0.4))
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(540, 1028)
            ctx.line_to(540 + (580 - 540) * u, 1028 + (762 - 1028) * u)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(16)
            ctx.stroke_preserve()
            ctx.set_source_rgb(*YEL)
            ctx.set_line_width(8)
            ctx.stroke()
    else:
        k = ease_out_back(clamp((t - PROMPT_T) / 0.35))
        pulse = 1 + 0.03 * math.sin(t * 6)
        pop(ctx, "DID YOU SAY 0" + DEG + "?", 560, 290, 104, GOLD, k * pulse, 14, 800)
        pop(ctx, "COMMENT 1, 2, 3 OR 4!", 560, 400, 66, WHITE, ease_out_back(clamp((t - PROMPT_T - 0.2) / 0.3)),
            10, 820)
        plaque(ctx, "ANSWER = 7.5" + DEG, t, (0.55, 1.0, 0.60), k, 80)
    ln.brand_badge(ctx, x=20, y=236, d=92)


def draw_raw(ctx, t):
    draw_world(ctx, t)
    options(ctx, t)
    header(ctx, t)
    if ANS_T <= t < ANS_T + 0.25:                          # flash on the punch-in
        ctx.set_source_rgba(1, 1, 0.9, 0.5 * (1 - (t - ANS_T) / 0.25))
        ctx.paint()


_FIRST = []


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease(clamp((t - LOOP_T) / (DUR - LOOP_T - 0.15))))


# ----------------------------------------------------------------- audio
def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=33,
                    breaks=[(ANS_T - 0.4, ANS_T + 0.3)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    put(tone([196, 392, 588], 2.5, 1.6, 0.5, harm=0.5), 0.02)                 # tower bell at the hook
    for k in range(7):                                                       # tick-tock countdown
        put(tone([1500 if k % 2 == 0 else 1100], 0.06, 45, 0.3), 0.05 + k)
    for s in (S1, S2, S3, STAMP_T):
        put(tone([660, 990], 0.25, 14, 0.25), s)
    # fast-forward whirr
    d = FF1 - FF0
    tt = np.arange(int(SR * d)) / SR
    put(np.sin(2 * np.pi * (300 + 500 * tt / d) * tt) * 0.25 * (0.5 + 0.5 * np.sin(2 * np.pi * 18 * tt)), FF0)
    for q in range(4):
        put(tone([880 if q else 1320], 0.2, 14, 0.3), S3 + 0.15 * (q + 1))
    for j in range(4):
        if j + 1 != ANSWER:
            put(tone([300, 210], 0.25, 12, 0.3), STAMP_T + 0.25 * j)
    put(noise(0.5, 3, 5) * np.linspace(1, 0, int(SR * 0.5)) ** 2, ANS_T - 0.05, 0.35)   # whoosh punch-in
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.75, 5, 0.32), ANS_T + 0.1 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_count", 4.0), ("p02_s1", 8.2), ("p03_s2", 10.6), ("p04_s3", 12.8),
             ("p05_stamp", 14.8), ("p06_answer", 17.5), ("p07_prompt", 22.5), ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: What Angle Is It At 3:15? 95% Say 0\u00b0! #shorts\n\n"
            "DESCRIPTION:\n"
            "The minute hand points right at 3 — but where is the hour hand really?\n"
            "Comment 1 (0\u00b0), 2 (7.5\u00b0), 3 (15\u00b0) or 4 (30\u00b0)!\n\n"
            "#shorts #puzzle #mathpuzzle #brainteaser #riddle #iqtest\n\n"
            "TAGS: clock angle puzzle, angle at 3:15, clock hands riddle, math puzzle shorts, brain teaser, iq test, "
            "95 percent fail, trick question, brainblitz\n\n"
            "PINNED COMMENT: Did you say 0\u00b0 or catch the 7.5\u00b0 hour-hand trap? Comment below!\n"
        )
    print("angle at %d:%02d = %.1f deg -> option %d" % (HOUR, MINUTE, ANGLE, ANSWER))
    if preview:
        print("previews in", OUT)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(DUR * FPS)
    for fr in range(total):
        draw_frame(ctx, fr / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
        if fr % 150 == 0:
            print(f"frame {fr}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
