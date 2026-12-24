"""Brain Blitz pulley_01 - "PULL THE HANDLE - WHICH CRATE GOES UP?" pulley + belt puzzle in a gold mine shaft.

A miner pulls a rope DOWN on the left side of wheel A. Wheels are linked by belts:
  A -> B  CROSSED belt (reverses rotation)
  B -> C  open belt   (same rotation)
  C -> D  open belt   (same rotation)
Crates hang from:  1 = B right,  2 = C right,  3 = D left,  4 = D right.
Pull down on A's left  -> A counter-clockwise -> (crossed) B clockwise -> C clockwise -> D clockwise.
A clockwise wheel lifts its LEFT side and lowers its RIGHT side -> only crate 3 rises (answer).
Trap: crate 1 sits right next to the miner and "the other side of the pulley goes up" - but the crossed belt
flips B, so crate 1 goes DOWN.

Timeline: 0-7 countdown | 7.3-15.5 rotation is traced wheel by wheel | 15.5-20.5 the pull: crate 3 rises,
          camera punches in | 20.5-25 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/pulley_01.py            -> output/pulley_01/pulley_01.mp4
        python games/pulley_01.py --preview  -> preview stills only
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

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "pulley_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 22
STYLE = "phonk"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.90, 0.22, 0.22)
GREEN = (0.25, 0.85, 0.45)
YEL = (1.0, 0.90, 0.30)
GOLD = (1.0, 0.76, 0.20)
WOOD = (0.58, 0.37, 0.19)
IRON = (0.46, 0.48, 0.54)
ROPE = (0.84, 0.70, 0.44)
BELT = (0.74, 0.36, 0.16)
SKIN = (0.96, 0.74, 0.56)
NO_COL = [(0.95, 0.35, 0.25), (0.25, 0.55, 0.95), (0.25, 0.75, 0.40), (0.70, 0.40, 0.90)]

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 15.5, 20.5, 25.0
STEP_T = [7.3, 9.2, 11.1, 13.0]        # wheel A, B, C, D traced
SO_T = 14.6
PULL_LEN = 140.0                        # how far the rope travels in the pull

# ----------------------------------------------------------------- the machine (the puzzle model)
WHEELS = {"A": (200, 640, 50), "B": (430, 640, 50), "C": (600, 640, 46), "D": (872, 640, 120)}
ORDER = ["A", "B", "C", "D"]
BELTS = [("A", "B", True), ("B", "C", False), ("C", "D", False)]     # (from, to, crossed)
PULL = ("A", "L")                                                     # miner pulls DOWN on A's left side
CRATES = {1: ("B", "R", 1290), 2: ("C", "R", 1240), 3: ("D", "L", 1420), 4: ("D", "R", 1300)}
ANSWER = 3
CW, CCW = 1, -1                         # cairo angle grows clockwise on screen (y down)


def side_moves_down(d, side):
    """A clockwise wheel moves its right side down and its left side up."""
    return (d == CW) == (side == "R")


def solve(crossed_counts=True):
    w0, s0 = PULL
    dirs = {w0: CW if side_moves_down(CW, s0) else CCW}
    changed = True
    while changed:
        changed = False
        for a, b, crossed in BELTS:
            if a in dirs and b not in dirs:
                dirs[b] = -dirs[a] if (crossed and crossed_counts) else dirs[a]
                changed = True
    up = [n for n, (w, s, _) in CRATES.items() if not side_moves_down(dirs[w], s)]
    return dirs, up


DIRS, RISERS = solve()
assert RISERS == [ANSWER], RISERS                       # exactly one crate goes up, and it is crate 3
assert DIRS == {"A": CCW, "B": CW, "C": CW, "D": CW}, DIRS
_naive_dirs, _naive_up = solve(crossed_counts=False)
assert 1 in _naive_up                                   # the trap: ignore the cross and crate 1 "rises"


def tangents(a, b, crossed):
    (x1, y1, r1), (x2, y2, r2) = WHEELS[a], WHEELS[b]
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    px, py = -uy, ux
    k = (r1 + r2) if crossed else (r1 - r2)
    c = k / d
    s = math.sqrt(1 - c * c)
    segs = []
    for sg in (1, -1):
        nx, ny = ux * c + px * s * sg, uy * c + py * s * sg
        p1 = (x1 + r1 * nx, y1 + r1 * ny)
        p2 = (x2 - r2 * nx, y2 - r2 * ny) if crossed else (x2 + r2 * nx, y2 + r2 * ny)
        segs.append((p1, p2))
    return segs


def surf_vel(w, p):
    cx, cy, r = WHEELS[w]
    return (DIRS[w] * -(p[1] - cy) / r, DIRS[w] * (p[0] - cx) / r)


# geometry check: on every belt strand both wheels must drag the strand the same way
BELT_SEGS = []
for _a, _b, _cr in BELTS:
    for _p1, _p2 in tangents(_a, _b, _cr):
        _dx, _dy = _p2[0] - _p1[0], _p2[1] - _p1[1]
        v1 = surf_vel(_a, _p1)
        v2 = surf_vel(_b, _p2)
        s1 = v1[0] * _dx + v1[1] * _dy
        s2 = v2[0] * _dx + v2[1] * _dy
        assert s1 * s2 > 0, (_a, _b)
        BELT_SEGS.append((_a, _b, _cr, _p1, _p2, 1 if s1 > 0 else -1))
# the pull point really moves down, and each crate rope moves as the rule says
assert surf_vel("A", (WHEELS["A"][0] - WHEELS["A"][2], WHEELS["A"][1]))[1] > 0
for _n, (_w, _s, _) in CRATES.items():
    _cx, _cy, _r = WHEELS[_w]
    _vy = surf_vel(_w, (_cx + (_r if _s == "R" else -_r), _cy))[1]
    assert (_vy < 0) == (_n in RISERS)


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


def pull_s(t):
    if t < ANS_T:
        return 0.0
    return PULL_LEN * ease(clamp((t - ANS_T - 0.25) / 2.3))


def crate_pos(n, t):
    w, side, y0 = CRATES[n]
    cx, cy, r = WHEELS[w]
    x = cx + (r if side == "R" else -r)
    down = side_moves_down(DIRS[w], side)
    return x, y0 + (pull_s(t) if down else -pull_s(t))


# ----------------------------------------------------------------- far layer (cached)
WX0, WY0, WW, WH = -420, -260, 1920, 2440
_FAR = []


def rock_wall(ctx):
    rnd = random.Random(7)
    g = cairo.LinearGradient(0, WY0, 0, 1560)
    g.add_color_stop_rgb(0, 0.09, 0.06, 0.05)
    g.add_color_stop_rgb(0.45, 0.24, 0.16, 0.11)
    g.add_color_stop_rgb(1, 0.34, 0.23, 0.15)
    ctx.set_source(g)
    ctx.rectangle(WX0, WY0, WW, 1560 - WY0)
    ctx.fill()
    for _ in range(70):                                         # embedded boulders
        x, y = rnd.uniform(WX0, WX0 + WW), rnd.uniform(WY0 + 100, 1520)
        r = rnd.uniform(40, 120)
        pts = [(x + math.cos(a) * r * rnd.uniform(0.75, 1.15), y + math.sin(a) * r * 0.7 * rnd.uniform(0.75, 1.15))
               for a in [i * math.tau / 8 for i in range(8)]]
        base = rnd.choice([(0.30, 0.21, 0.15), (0.36, 0.26, 0.18), (0.26, 0.18, 0.13), (0.40, 0.30, 0.20)])
        light = clamp((y - WY0) / 1700, 0.35, 1.0)
        col = sh.mix((0.08, 0.05, 0.04), base, light)
        sh.form(ctx, pts, col, blobs=[(x - r * 0.3, y - r * 0.3, r * 0.5, r * 0.3, sh.lighter(col, 0.4), 0.5)], edge=2)
    for k in range(9):                                          # gold veins
        x = rnd.uniform(WX0, WX0 + WW)
        y = rnd.uniform(100, 1400)
        pts = [(x, y)]
        for _ in range(6):
            x += rnd.uniform(30, 90)
            y += rnd.uniform(-50, 50)
            pts.append((x, y))
        sh.line(ctx, pts, 9, (0.45, 0.32, 0.10), 0.45)
        sh.line(ctx, pts, 3, GOLD, 0.55)
    # tunnel mouth at the back
    tx, ty = 560, 1110
    ctx.new_path()
    ctx.move_to(tx - 190, 1560)
    ctx.line_to(tx - 190, ty)
    ctx.arc(tx, ty, 190, math.pi, 0)
    ctx.line_to(tx + 190, 1560)
    ctx.close_path()
    gg = cairo.RadialGradient(tx, ty + 200, 10, tx, ty + 200, 330)
    gg.add_color_stop_rgb(0, 1.0, 0.80, 0.42)
    gg.add_color_stop_rgb(0.35, 0.55, 0.34, 0.14)
    gg.add_color_stop_rgb(1, 0.06, 0.04, 0.03)
    ctx.set_source(gg)
    ctx.fill()
    for s in (-1, 1):
        sh.box(ctx, tx + s * 205 - 22, ty - 20, 44, 1560 - ty + 20, 8, sh.darker(WOOD, 0.35))
    sh.box(ctx, tx - 240, ty - 200, 480, 44, 10, sh.darker(WOOD, 0.3))
    # floor down to the bottom edge
    g = cairo.LinearGradient(0, 1540, 0, WY0 + WH)
    g.add_color_stop_rgb(0, 0.42, 0.30, 0.18)
    g.add_color_stop_rgb(0.4, 0.33, 0.23, 0.14)
    g.add_color_stop_rgb(1, 0.18, 0.12, 0.08)
    ctx.set_source(g)
    ctx.rectangle(WX0, 1540, WW, WY0 + WH - 1540)
    ctx.fill()
    sh.soft(ctx, 560, 1560, 520, 60, (1.0, 0.8, 0.45), 0.35)
    for _ in range(90):                                         # pebbles
        x, y = rnd.uniform(WX0, WX0 + WW), rnd.uniform(1570, 2150)
        r = rnd.uniform(5, 16) * (0.6 + (y - 1560) / 800)
        sh.orb(ctx, x, y, r, r * 0.6, rnd.choice([(0.45, 0.35, 0.25), (0.38, 0.28, 0.2), (0.55, 0.45, 0.3)]), edge=1)
    for _ in range(14):
        x, y = rnd.uniform(WX0, WX0 + WW), rnd.uniform(1600, 2100)
        sh.orb(ctx, x, y, 9, 7, GOLD, edge=1, shine=0.8)


def far_layer(ctx):
    if not _FAR:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, WH)
        c = cairo.Context(s)
        c.translate(-WX0, -WY0)
        rock_wall(c)
        _FAR.append(s)
    ctx.set_source_surface(_FAR[0], WX0, WY0)
    ctx.paint()


SPARK = [(random.Random(k).uniform(-200, 1300), random.Random(k + 99).uniform(200, 1500)) for k in range(26)]


def sparkles(ctx, t):
    for k, (x, y) in enumerate(SPARK):
        a = max(0.0, math.sin(t * 2.3 + k * 1.7)) ** 6
        if a < 0.05:
            continue
        sh.soft(ctx, x, y, 22, 22, (1, 0.9, 0.5), 0.6 * a)
        for ang in (0, math.pi / 2):
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(ang)
            sh.line(ctx, [(-14 * a, 0), (14 * a, 0)], 3, (1, 1, 0.85), a)
            ctx.restore()


# ----------------------------------------------------------------- mid layer: scaffolding + lanterns
def lantern(ctx, px, py, length, ang, k=1.0, glow=1.0):
    ctx.save()
    ctx.translate(px, py)
    ctx.rotate(ang)
    ctx.scale(k, k)
    for i in range(int(length / 14)):                           # chain
        sh.orb(ctx, 0, i * 14 + 7, 4, 7, IRON, edge=1.2)
    y = length
    sh.soft(ctx, 0, y + 55, 170, 170, (1.0, 0.75, 0.3), 0.35 * glow)
    sh.box(ctx, -26, y, 52, 18, 6, sh.darker(IRON, 0.3))
    sh.orb(ctx, 0, y + 55, 34, 40, (1.0, 0.82, 0.35), shine=0.9, edge=0)
    sh.soft(ctx, 0, y + 55, 22, 26, (1, 1, 0.85), 0.9)
    for s in (-1, 0, 1):
        sh.line(ctx, [(s * 28, y + 16), (s * 34, y + 55), (s * 28, y + 94)], 5, sh.darker(IRON, 0.4))
    sh.box(ctx, -30, y + 92, 60, 16, 6, sh.darker(IRON, 0.3))
    ctx.restore()


def scaffold(ctx, t):
    beam = sh.darker(WOOD, 0.08)
    for x in (30, 1050):                                        # posts
        sh.box(ctx, x - 26, 470, 52, 1110, 8, beam,
               blobs=[(x - 10, 900, 8, 400, sh.lighter(WOOD, 0.4), 0.4)])
    sh.box(ctx, -60, 452, 1200, 50, 10, beam, blobs=[(540, 462, 520, 8, sh.lighter(WOOD, 0.5), 0.5)])
    for s, x in ((1, 30), (-1, 1050)):                          # braces
        sh.tube(ctx, [(x, 720), (x + s * 120, 500)], 22, sh.darker(WOOD, 0.15))
    for x in range(-20, 1100, 120):                             # bolts on the beam
        sh.orb(ctx, x, 477, 7, 7, IRON, edge=1)
    for w in ORDER:                                             # iron hangers to each axle
        cx, cy, r = WHEELS[w]
        sh.box(ctx, cx - 12, 490, 24, cy - 490, 5, sh.darker(IRON, 0.2))


def mid_lanterns(ctx, t):
    lantern(ctx, 30, 760, 70, 0.14 * math.sin(t * 1.7), 0.9)
    lantern(ctx, 1050, 820, 60, 0.14 * math.sin(t * 1.5 + 2.0), 0.9)


def far_lanterns(ctx, t):
    for k, (x, y) in enumerate([(-120, 300), (330, 900), (800, 960), (1250, 380)]):
        lantern(ctx, x, y, 40, 0.1 * math.sin(t * 1.3 + k), 0.45, 0.7)


# ----------------------------------------------------------------- machine drawing
def wheel(ctx, w, ang, hi=0.0):
    cx, cy, r = WHEELS[w]
    if hi > 0:
        sh.soft(ctx, cx, cy, r + 70, r + 70, (1, 0.9, 0.3), 0.55 * hi)
    sh.soft(ctx, cx + 8, cy + 12, r + 10, r + 10, (0, 0, 0), 0.4)
    sh.orb(ctx, cx, cy, r + 6, r + 6, sh.darker(IRON, 0.25), edge=3)
    sh.orb(ctx, cx, cy, r - 6, r - 6, sh.darker(WOOD, 0.35), edge=2, shine=0.2)
    n = 6 if r > 80 else 4
    for i in range(n):
        a = ang + i * math.tau / n
        sh.tube(ctx, [(cx, cy), (cx + math.cos(a) * (r - 8), cy + math.sin(a) * (r - 8))], 12 if r > 80 else 10, WOOD)
    ctx.new_path()                                              # belt / rope groove ring
    ctx.arc(cx, cy, r, 0, math.tau)
    ctx.set_source_rgb(*BELT)
    ctx.set_line_width(9)
    ctx.stroke()
    for i in range(12):                                         # rim rivets show the turning
        a = ang + i * math.tau / 12
        sh.orb(ctx, cx + math.cos(a) * (r + 1), cy + math.sin(a) * (r + 1), 3.5, 3.5, (0.8, 0.8, 0.85), edge=0.8)
    sh.orb(ctx, cx, cy, 24, 24, (0.95, 0.70, 0.25), edge=2.5)
    text(ctx, w, cx, cy + 1, 30, WHITE, stroke=INK, sw=6)


def belts(ctx, t):
    for a, b, cr, p1, p2, sg in BELT_SEGS:
        sh.tube(ctx, [p1, p2], 14, BELT, edge=2.5)
    # crossed belt marker on the A-B crossing
    if STEP_T[1] <= t < PROMPT_T:
        (p1, p2), (q1, q2) = [(s[3], s[4]) for s in BELT_SEGS if s[0] == "A"]
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        u = t - STEP_T[1]
        k = ease_out_back(clamp(u / 0.35)) * (1 + 0.08 * math.sin(t * 8))
        for a_, b_ in ((p1, p2), (q1, q2)):
            sh.line(ctx, [a_, b_], 26, RED, 0.45 * clamp(u / 0.3) * (0.6 + 0.4 * math.sin(t * 8)))
        ctx.new_path()
        ctx.arc(mx, my, 30 * k, 0, math.tau)
        ctx.set_source_rgba(*INK, 0.9)
        ctx.set_line_width(13)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(7)
        ctx.stroke()


def chevrons(ctx, t):
    """Arrows run along each belt once its driven wheel is traced."""
    for a, b, cr, p1, p2, sg in BELT_SEGS:
        i = ORDER.index(b)
        if not (STEP_T[i] <= t < ANS_T + 0.6):
            continue
        al = clamp((t - STEP_T[i]) / 0.3)
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        L = math.hypot(dx, dy)
        ux, uy = dx / L * sg, dy / L * sg
        for j in range(3):
            f = ((t * 0.9 + j / 3) % 1.0)
            if sg < 0:
                f = 1 - f
            x, y = p1[0] + dx * (0.12 + 0.76 * f), p1[1] + dy * (0.12 + 0.76 * f)
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(math.atan2(uy, ux))
            ctx.new_path()
            ctx.move_to(-10, -11)
            ctx.line_to(6, 0)
            ctx.line_to(-10, 11)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.set_source_rgba(*INK, al)
            ctx.set_line_width(10)
            ctx.stroke_preserve()
            ctx.set_source_rgba(*YEL, al)
            ctx.set_line_width(5)
            ctx.stroke()
            ctx.restore()


def spin_arrow(ctx, w, t, k):
    cx, cy, r = WHEELS[w]
    d = DIRS[w]
    R = r + 20
    a0 = -math.pi / 2 + d * t * 1.6
    span = 3.7 * k
    a1 = a0 + d * span
    col = (0.35, 0.85, 1.0) if d == CW else (1.0, 0.55, 0.20)
    for lw, c in ((17, INK), (9, col)):
        ctx.new_path()
        if d == CW:
            ctx.arc(cx, cy, R, a0, a1)
        else:
            ctx.arc_negative(cx, cy, R, a0, a1)
        ctx.set_source_rgb(*c)
        ctx.set_line_width(lw)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    px, py = cx + R * math.cos(a1), cy + R * math.sin(a1)
    tx, ty = -math.sin(a1) * d, math.cos(a1) * d
    nx, ny = math.cos(a1), math.sin(a1)
    ctx.new_path()
    ctx.move_to(px + tx * 30, py + ty * 30)
    ctx.line_to(px + nx * 20, py + ny * 20)
    ctx.line_to(px - nx * 20, py - ny * 20)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4)
    ctx.stroke()


def crate(ctx, n, x, y, t):
    w, h = 88, 100
    ctx.save()
    sw = 0.025 * math.sin(t * 1.9 + n * 1.3)                     # gentle swing on the rope
    ctx.translate(x, y - h / 2 - 30)
    ctx.rotate(sw)
    ctx.translate(-x, -(y - h / 2 - 30))
    sh.orb(ctx, x, y - h / 2 - 18, 10, 12, IRON, edge=2)        # hook
    sh.box(ctx, x - w / 2, y - h / 2, w, h, 8, (0.78, 0.55, 0.30),
           blobs=[(x - 20, y - 30, 40, 20, (1, 0.9, 0.7), 0.35)])
    for yy in (y - h / 6, y + h / 6):
        sh.line(ctx, [(x - w / 2 + 6, yy), (x + w / 2 - 6, yy)], 3, (0.45, 0.28, 0.14), 0.8)
    sh.tube(ctx, [(x - w / 2 + 10, y + h / 2 - 10), (x + w / 2 - 10, y - h / 2 + 10)], 9, (0.66, 0.44, 0.22), edge=1.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            sh.orb(ctx, x + sx * (w / 2 - 9), y + sy * (h / 2 - 9), 7, 7, IRON, edge=1)
    sh.orb(ctx, x, y, 30, 30, NO_COL[n - 1], edge=3)
    text(ctx, str(n), x, y + 2, 44, WHITE, stroke=INK, sw=6)
    ctx.restore()


def updown(ctx, x, y, up, k):
    if k <= 0:
        return
    col = GREEN if up else RED
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k if up else -k)
    pts = [(0, -34), (28, -4), (11, -4), (11, 30), (-11, 30), (-11, -4), (-28, -4)]
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    g = cairo.LinearGradient(-28, -34, 20, 30)
    g.add_color_stop_rgb(0, *sh.lighter(col, 0.4))
    g.add_color_stop_rgb(1, *sh.darker(col, 0.3))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


CRATE_MARK_T = {1: STEP_T[1] + 0.8, 2: STEP_T[2] + 0.8, 4: STEP_T[3] + 0.8, 3: ANS_T + 0.5}


def machine(ctx, t):
    s = pull_s(t)
    angs = {w: DIRS[w] * s / WHEELS[w][2] for w in ORDER}
    belts(ctx, t)
    # crate ropes
    for n in CRATES:
        x, y = crate_pos(n, t)
        sh.tube(ctx, [(x, WHEELS[CRATES[n][0]][1]), (x, y - 80)], 7, ROPE, edge=1.5)
    for i, w in enumerate(ORDER):
        hi = 0.0
        if STEP_T[i] <= t < (STEP_T[i + 1] if i < 3 else SO_T):
            hi = 0.6 + 0.4 * math.sin((t - STEP_T[i]) * 6)
        wheel(ctx, w, angs[w] + 0.3 * i, hi)
    chevrons(ctx, t)
    for i, w in enumerate(ORDER):
        if STEP_T[i] <= t < ANS_T + 0.6:
            spin_arrow(ctx, w, t, ease_out_back(clamp((t - STEP_T[i]) / 0.4)) * (1 - clamp((t - ANS_T) / 0.6)))
    for n in CRATES:
        x, y = crate_pos(n, t)
        if n == ANSWER and t >= ANS_T:
            sh.soft(ctx, x, y, 130, 130, (0.5, 1, 0.5), 0.5 + 0.2 * math.sin(t * 7))
        crate(ctx, n, x, y, t)
    for n in CRATES:
        x, y = crate_pos(n, t)
        if CRATE_MARK_T[n] <= t < PROMPT_T + 2:
            up = n in RISERS
            k = ease_out_back(clamp((t - CRATE_MARK_T[n]) / 0.3))
            bob = 6 * math.sin(t * 6) * (-1 if up else 1)
            updown(ctx, x, (y - 105 if up else y + 92) + bob, up, k)


# ----------------------------------------------------------------- miner
def miner_mood(t):
    if t >= ANS_T + 0.4:
        return "grin"
    if STEP_T[1] <= t < STEP_T[2]:
        return "shock"
    if t >= STEP_T[0]:
        return "think"
    return "smirk"


def arm(ctx, sx, sy, hx, hy, side, col):
    a = 92
    d = math.hypot(hx - sx, hy - sy)
    mx, my = (sx + hx) / 2, (sy + hy) / 2
    if d >= 2 * a:
        ex, ey = mx, my
    else:
        h = math.sqrt(a * a - (d / 2) ** 2)
        nx, ny = -(hy - sy) / d, (hx - sx) / d
        if nx * side < 0:
            nx, ny = -nx, -ny
        ex, ey = mx + nx * h, my + ny * h
    sh.tube(ctx, [(sx, sy), (ex, ey)], 34, col)
    sh.tube(ctx, [(ex, ey), (hx, hy)], 28, col)


def miner(ctx, t):
    x, feet = 82, 1625
    s = pull_s(t)
    breath = 4 * math.sin(t * 2.4)
    tug = 6 * max(0.0, math.sin(t * 3.1)) ** 3 if t < ANS_T else 0
    lean = s * 0.1
    rope_x = WHEELS["A"][0] - WHEELS["A"][2]
    hy = 1150 + tug + s * 1.65
    mood = miner_mood(t)
    sh.soft(ctx, x, feet + 6, 110, 20, (0, 0, 0), 0.55)
    hip = feet - 205 + lean * 0.4
    for sx in (-1, 1):                                          # legs + boots
        bx = x + sx * 30
        sh.tube(ctx, [(x + sx * 18, hip), (bx + sx * 6, hip + 100 + lean * 0.2), (bx, feet - 26)], 40, (0.22, 0.30, 0.55))
        sh.form(ctx, [(bx - 26, feet - 30), (bx + 30, feet - 30), (bx + 40, feet - 4), (bx - 28, feet)],
                (0.30, 0.20, 0.12), edge=2.5)
    sh_y = feet - 330 + breath + lean
    # back arm
    arm(ctx, x - 30, sh_y + 10, rope_x - 22, hy, -1, (0.80, 0.25, 0.20))
    # torso: plaid shirt + overalls
    sh.form(ctx, [(x - 52, sh_y), (x + 50, sh_y - 4), (x + 56, hip + 10), (x - 58, hip + 12)], (0.80, 0.25, 0.20),
            blobs=[(x - 20, sh_y + 40, 30, 40, (1, 0.7, 0.6), 0.35)], edge=3)
    for k in range(3):
        sh.line(ctx, [(x - 50, sh_y + 25 + k * 40), (x + 52, sh_y + 22 + k * 40)], 4, (0.55, 0.12, 0.10), 0.6)
    sh.form(ctx, [(x - 44, sh_y + 90), (x + 44, sh_y + 88), (x + 56, hip + 30), (x - 58, hip + 32)], (0.24, 0.36, 0.66),
            edge=3)
    for sx in (-1, 1):
        sh.tube(ctx, [(x + sx * 30, sh_y + 2), (x + sx * 30, sh_y + 92)], 12, (0.24, 0.36, 0.66), edge=1.5)
        sh.orb(ctx, x + sx * 30, sh_y + 90, 7, 7, GOLD, edge=1)
    # head
    hx, hyd = x + 6 - s * 0.2, sh_y - 70
    sh.orb(ctx, hx, hyd + 10, 22, 26, sh.darker(SKIN, 0.1), edge=2)  # neck
    sh.orb(ctx, hx, hyd - 12, 58, 60, SKIN, edge=3)
    sh.form(ctx, [(hx - 54, hyd - 6), (hx + 54, hyd - 6), (hx + 40, hyd + 50), (hx, hyd + 64), (hx - 40, hyd + 50)],
            (0.42, 0.24, 0.12), edge=2.5)                        # beard
    sh.orb(ctx, hx - 50, hyd - 14, 12, 16, SKIN, edge=2)         # ears
    sh.orb(ctx, hx + 58, hyd - 14, 12, 16, SKIN, edge=2)
    blink = (t % 3.1) < 0.12 and mood in ("smirk", "think")
    look = (8, -6) if mood in ("think", "smirk") else (6, -2)
    ey = hyd - 30
    for sx in (-1, 1):
        ex = hx + sx * 22 + 4
        if mood == "grin":
            ctx.new_path()
            ctx.arc(ex, ey + 6, 11, math.pi * 1.1, math.pi * 1.9)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(5)
            ctx.stroke()
        elif blink:
            sh.line(ctx, [(ex - 10, ey), (ex + 10, ey)], 5, INK)
        else:
            er = 17 if mood == "shock" else 13
            sh.orb(ctx, ex, ey, er, er * 1.15, (1, 1, 1), edge=2.5, shine=0.2)
            pr = 5 if mood == "shock" else 7
            sh.orb(ctx, ex + look[0] * 0.6, ey + look[1] * 0.6, pr, pr, INK, edge=0, shine=0.3)
            sh.orb(ctx, ex + look[0] * 0.6 + 2, ey + look[1] * 0.6 - 2, 2, 2, (1, 1, 1), edge=0)
        by = ey - (30 if mood == "shock" else 22)
        tilt = {"smirk": (-6 if sx < 0 else 4), "think": 5 * sx, "shock": -4 * sx, "grin": -3 * sx}[mood]
        sh.line(ctx, [(ex - 13, by + tilt), (ex + 13, by - tilt)], 7, (0.30, 0.16, 0.08))
    sh.orb(ctx, hx + 6, hyd - 6, 13, 11, sh.darker(SKIN, 0.15), edge=2)     # nose
    sh.form(ctx, [(hx - 30, hyd + 8), (hx + 6, hyd + 2), (hx + 38, hyd + 8), (hx + 6, hyd + 18)],
            (0.36, 0.20, 0.10), edge=2)                         # moustache
    my = hyd + 32
    if mood == "grin":
        ctx.new_path()
        ctx.move_to(hx - 26, my - 4)
        ctx.curve_to(hx - 16, my + 26, hx + 28, my + 26, hx + 36, my - 4)
        ctx.close_path()
        ctx.set_source_rgb(0.45, 0.08, 0.10)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.new_path()
        rrect(ctx, hx - 20, my - 3, 50, 9, 3)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()
    elif mood == "shock":
        sh.orb(ctx, hx + 4, my + 4, 12, 16, (0.40, 0.06, 0.08), edge=3)
    elif mood == "smirk":
        sh.line(ctx, [(hx - 16, my + 2), (hx + 10, my + 4), (hx + 30, my - 6)], 5, INK)
    else:
        sh.line(ctx, [(hx - 14, my + 4), (hx + 22, my + 2)], 5, INK)
    # helmet + lamp
    sh.form(ctx, [(hx - 64, hyd - 40), (hx - 54, hyd - 88), (hx, hyd - 110), (hx + 54, hyd - 88), (hx + 66, hyd - 40)],
            (0.98, 0.80, 0.18), blobs=[(hx - 22, hyd - 88, 26, 12, (1, 1, 0.9), 0.6)], edge=3, k=1 / 5)
    sh.box(ctx, hx - 74, hyd - 48, 152, 16, 7, (0.90, 0.68, 0.12))
    sh.soft(ctx, hx + 150, hyd - 150, 170, 60, (1, 0.95, 0.65), 0.28, rot=-0.55)
    sh.orb(ctx, hx + 8, hyd - 76, 16, 16, (1, 0.97, 0.75), edge=2.5, shine=0.9)
    sh.soft(ctx, hx + 8, hyd - 76, 40, 40, (1, 0.95, 0.6), 0.6)
    # rope down to the T-handle
    sh.tube(ctx, [(rope_x, WHEELS["A"][1]), (rope_x, hy - 6)], 9, ROPE, edge=1.5)
    sh.tube(ctx, [(rope_x - 42, hy), (rope_x + 42, hy)], 18, WOOD)
    # front arm over the handle
    arm(ctx, x + 34, sh_y + 10, rope_x + 22, hy, 1, (0.84, 0.30, 0.24))
    for hxx in (rope_x - 22, rope_x + 22):
        sh.orb(ctx, hxx, hy + 2, 17, 15, SKIN, edge=2.5)


# ----------------------------------------------------------------- near layer
def rails_and_cart(ctx, t):
    for x in range(-460, 1560, 74):                             # ties
        sh.box(ctx, x, 1792, 50, 78, 6, (0.42, 0.27, 0.14))
    for y in (1806, 1850):
        sh.tube(ctx, [(-460, y), (1560, y)], 10, (0.62, 0.64, 0.70), edge=2)
    cx = -260 + (t * 140) % 1700
    cy = 1800
    sh.soft(ctx, cx, cy + 50, 140, 18, (0, 0, 0), 0.5)
    for k, (gx, gy, gr) in enumerate([(-60, -110, 30), (-15, -128, 34), (35, -114, 32), (70, -100, 24), (5, -98, 30)]):
        sh.orb(ctx, cx + gx, cy + gy, gr, gr * 0.85, GOLD, edge=2, shine=0.8)
    sh.soft(ctx, cx + 20 * math.sin(t * 3), cy - 125, 14, 14, (1, 1, 0.9), 0.8)
    sh.form(ctx, [(cx - 120, cy - 100), (cx + 120, cy - 100), (cx + 96, cy), (cx - 96, cy)], (0.62, 0.34, 0.20),
            blobs=[(cx - 50, cy - 70, 50, 18, (1, 0.8, 0.6), 0.35)], edge=3, k=0.02)
    sh.box(ctx, cx - 128, cy - 112, 256, 20, 8, sh.darker(IRON, 0.1))
    for sx in (-1, 0, 1):
        sh.orb(ctx, cx + sx * 80, cy - 50, 7, 7, IRON, edge=1)
    for wx in (-64, 64):
        sh.orb(ctx, cx + wx, cy + 8, 26, 26, sh.darker(IRON, 0.3), edge=3)
        a = t * 140 / 26
        for i in range(3):
            aa = a + i * math.pi / 3
            sh.line(ctx, [(cx + wx - math.cos(aa) * 20, cy + 8 - math.sin(aa) * 20),
                          (cx + wx + math.cos(aa) * 20, cy + 8 + math.sin(aa) * 20)], 4, (0.8, 0.8, 0.85))
        sh.orb(ctx, cx + wx, cy + 8, 7, 7, GOLD, edge=1)


def near_rocks(ctx):
    sh.form(ctx, [(-60, 1940), (-40, 1700), (60, 1660), (150, 1720), (190, 1940)], (0.30, 0.21, 0.14),
            blobs=[(40, 1720, 60, 30, (0.6, 0.45, 0.3), 0.5)], edge=3)
    sh.form(ctx, [(900, 1960), (930, 1730), (1040, 1690), (1140, 1760), (1150, 1960)], (0.28, 0.19, 0.13),
            blobs=[(1010, 1740, 60, 30, (0.6, 0.45, 0.3), 0.5)], edge=3)
    sh.orb(ctx, 1000, 1770, 16, 12, GOLD, edge=1.5, shine=0.8)


def dust(ctx, t):
    for k in range(55):
        sp = 25 + (k % 5) * 12
        x = (k * 137.5) % 1300 - 110 + 22 * math.sin(t * 0.8 + k)
        y = ((k * 263.7) % 2100 + t * sp) % 2100 - 100
        r = 2 + (k % 4)
        sh.soft(ctx, x, y, r * 2.2, r * 2.2, (1.0, 0.88, 0.6), 0.45)


# ----------------------------------------------------------------- camera
def cam(t):
    """returns zoom, world focus point, screen point"""
    base = (1.0 + 0.05 * ease(clamp(t / ANS_T)), 540 + 14 * math.sin(t * 0.45), 990, 540, 990)
    punch = (1.42, 745, 1330, 540, 1470)
    if t < ANS_T:
        return base
    if t < PROMPT_T:
        u = ease(clamp((t - ANS_T) / 0.9))
    else:
        u = 1 - ease(clamp((t - PROMPT_T) / 0.9))
    bz = (1.05, 540 + 14 * math.sin(t * 0.45), 990, 540, 990)
    return tuple(a + (b - a) * u for a, b in zip(bz, punch))


def world(ctx, t):
    z, fx, fy, sx, sy = cam(t)
    ctx.save()
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)
    far_layer(ctx)
    sparkles(ctx, t)
    far_lanterns(ctx, t)
    scaffold(ctx, t)
    machine(ctx, t)
    miner(ctx, t)
    mid_lanterns(ctx, t)
    rails_and_cart(ctx, t)
    near_rocks(ctx)
    dust(ctx, t)
    ctx.restore()


# ----------------------------------------------------------------- text
def phase_text(t):
    if t < PICK_END:
        return ("99% PICK WRONG!", GOLD, "PULL THE HANDLE...", "WHICH CRATE GOES UP?", "1, 2, 3 OR 4?")
    if t < ANS_T:
        if t >= SO_T:
            return ("FOLLOW THE SPIN", YEL, "STEP BY STEP", "SO WHICH ONE GOES UP?", "LET'S PULL IT!")
        rows = [("PULL DOWN ON WHEEL A", "A SPINS COUNTER-CLOCKWISE"),
                ("CROSSED BELT = FLIP!", "B SPINS CLOCKWISE: CRATE 1 DOWN"),
                ("OPEN BELT = SAME WAY", "C SPINS CLOCKWISE: CRATE 2 DOWN"),
                ("OPEN BELT = SAME WAY", "D CLOCKWISE: CRATE 4 DOWN")]
        i = max(j for j in range(4) if t >= STEP_T[j]) if t >= STEP_T[0] else 0
        return ("FOLLOW THE SPIN", YEL, "STEP BY STEP") + rows[i]
    if t < PROMPT_T:
        return ("ANSWER: CRATE 3!", GREEN, "NOT CRATE 1!", "CRATE 3 GOES UP!", "THE CROSSED BELT FLIPS IT")
    return ("DID YOU GET IT?", YEL, "COMMENT 1, 2, 3 OR 4!", "WHICH ONE DID YOU PICK?", "BE HONEST!")


def phase_start(t):
    for s in (PROMPT_T, ANS_T, SO_T, STEP_T[3], STEP_T[2], STEP_T[1], STEP_T[0], 0.0):
        if t >= s:
            return s
    return 0.0


def overlay(ctx, t):
    top1, col1, top2, b1, b2 = phase_text(t)
    st = phase_start(t)
    k = 1.0 if st == 0.0 else ease_out_back(clamp((t - st) / 0.3))
    sh.soft(ctx, 540, 330, 720, 200, (0.03, 0.01, 0.0), 0.85)
    pulse = 1 + 0.03 * math.sin(t * 6)
    text(ctx, top1, 545, 285, fit(ctx, top1, 104, 720) * pulse * (k if st in (ANS_T, PROMPT_T) else 1), col1,
         stroke=INK, sw=14)
    text(ctx, top2, 545, 385, fit(ctx, top2, 64, 720), WHITE, stroke=INK, sw=10)
    # mine sign in the eye zone
    bw = 840
    ctx.save()
    ctx.translate(630, 1050)
    sway = 0.012 * math.sin(t * 1.4)
    ctx.rotate(sway)
    ctx.scale(k, k)
    for sx in (-1, 1):
        sh.line(ctx, [(sx * bw * 0.35, -90), (sx * bw * 0.35, -72)], 6, IRON)
    sh.box(ctx, -bw / 2, -72, bw, 144, 18, (0.45, 0.28, 0.14),
           blobs=[(-200, -50, 300, 18, (1, 0.85, 0.6), 0.3)], edge=4)
    ctx.new_path()
    rrect(ctx, -bw / 2 + 8, -64, bw - 16, 128, 14)
    ctx.set_source_rgba(0.08, 0.04, 0.02, 0.55)
    ctx.fill()
    bc = GREEN if st == ANS_T else (RED if st == STEP_T[1] else YEL)
    text(ctx, b1, 0, -22, fit(ctx, b1, 66, bw - 60), bc, stroke=INK, sw=10)
    text(ctx, b2, 0, 38, fit(ctx, b2, 44, bw - 60), WHITE, stroke=INK, sw=8)
    ctx.restore()
    if t < PICK_END:                                             # countdown ring
        left = PICK_END - t
        cx, cy, r = 990, 300, 56
        sh.orb(ctx, cx, cy, r, r, (0.98, 0.95, 0.88), edge=4)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 58, INK)
    ln.brand_badge(ctx, x=20, y=232, d=96)


def draw_raw(ctx, t):
    ctx.set_source_rgb(0, 0, 0)
    ctx.paint()
    world(ctx, t)
    if ANS_T <= t < ANS_T + 0.25:                                # flash on the reveal
        ctx.set_source_rgba(1, 1, 0.9, 0.5 * (1 - (t - ANS_T) / 0.25))
        ctx.paint()
    overlay(ctx, t)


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
    tone = ln.tone
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=23,
                    breaks=[(ANS_T - 0.6, ANS_T)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):                                          # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, s in enumerate(STEP_T):
        put(tone([520 + 120 * i, 780 + 180 * i], 0.3, 12, 0.28), s)     # wheel whoosh-ding
    put(tone([220, 160], 0.5, 6, 0.4), STEP_T[1] + 0.05)                 # crossed belt "uh-oh"
    for nn, tt in CRATE_MARK_T.items():
        if nn != ANSWER:
            put(tone([300, 200], 0.3, 10, 0.3), tt)                     # down thud
    for k in range(14):                                         # ratchet clicks during the pull
        put(ln.noise(0.03, 3, seed=k) * np.exp(-np.arange(int(SR * 0.03)) / SR * 90), ANS_T + 0.3 + k * 0.16, 0.35)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):    # win fanfare
        put(tone([f], 0.75, 5, 0.32), ANS_T + 0.5 + j * 0.08)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_count", 4.0), ("p02_a", 8.0), ("p03_cross", 10.0), ("p04_c", 12.0),
             ("p05_d", 14.0), ("p06_answer", 18.0), ("p07_prompt", 22.5), ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Pull The Handle: Which Crate Goes Up? 95% Pick Wrong! #shorts\n\n"
            "DESCRIPTION:\n"
            "Crate 1 hangs right next to the miner — but look closely at the first belt!\n"
            "Comment 1, 2, 3 or 4 — which crate rises?\n\n"
            "#shorts #puzzle #logicpuzzle #brainteaser #riddle #iqtest\n\n"
            "TAGS: pulley puzzle, which box goes up, belt and pulley riddle, crossed belt puzzle, brain teaser, iq test, 95 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did the crossed belt trick you into picking #1, or did you spot #3? Comment below!\n"
        )
    print("wheel dirs:", DIRS, "rising crates:", RISERS)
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
