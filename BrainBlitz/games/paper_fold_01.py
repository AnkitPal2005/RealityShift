"""Brain Blitz paper_fold_01 - "FOLD, PUNCH, UNFOLD - WHICH PATTERN?" (paper folding / hole punch puzzle).

World: a sunny artist's origami studio. Layer 1: a big window with sky, sun, drifting clouds and a city skyline,
paper cranes floating on strings in front of it. Layer 2: shelves with paper rolls, paper stacks and swaying plants,
coral curtains that sway. Layer 3: a wooden craft table with a green cutting mat filling the bottom; a sunbeam with
dust motes falls across it.

Puzzle: a teal square sheet is folded LEFT ONTO RIGHT, then BOTTOM ONTO TOP, then ONE hole is punched near the
top-left corner of the folded square (unit coords u=0.62, v=0.88; v is up). Unfolding reflects the hole through the
fold lines in reverse order -> holes at u in {0.38, 0.62}, v in {0.12, 0.88} (two holes close to the centre line, at
the top and at the bottom). Options:
  1: mirrored on the wrong axes (holes near the left/right edges)   2: all 4 holes clustered in one quadrant
  3: CORRECT                                                      4: only 2 holes
The answer is computed and asserted below.

Timeline: 0-0.9 ego hook | 0.7-4.4 fold, fold, punch | 4.0 options pop | 4.6-11.6 countdown |
          11.7-16.0 unfold step by step + X on wrong options | 16.6 paper flies onto option 3 + punch-in |
          21.4 comment prompt | 25.6-27 loop fade to frame 0.

Usage:  python games/paper_fold_01.py [--preview]
"""
import math
import os
import random
import subprocess
import sys

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_BASE, "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, rrect, text  # noqa: E402
from shade import box, darker, form, lighter, line, mix, orb, soft, tube  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "paper_fold_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 27.0
BEAT_NO = 83
STYLE = "marimba"
SR = ln.SR
TAU = 2 * math.pi

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN, YEL = (0.93, 0.24, 0.26), (0.22, 0.84, 0.46), (1.0, 0.92, 0.35)
FRONT = (0.13, 0.64, 0.74)                  # teal origami paper (front)
BACK = (0.98, 0.95, 0.86)                   # cream back
METAL = (0.74, 0.78, 0.84)
NO_COL = [(1.00, 0.58, 0.15), (0.25, 0.55, 0.95), (0.62, 0.38, 0.90), (0.95, 0.30, 0.45)]

# ----------------------------------------------------------------- timeline
HOOK_E = 0.9
F1 = (0.7, 1.7)
F2 = (2.15, 3.15)
PUNCH_T = 3.75
OPT_T = 4.0
COUNT_S, COUNT_E = 4.6, 11.6
U2 = (12.2, 13.2)
U1 = (13.85, 14.85)
X_T = {0: 15.4, 1: 15.7, 3: 16.0}
ANS_T, PROMPT_T, LOOP_T = 16.6, 21.4, 25.6

# ----------------------------------------------------------------- puzzle + logic check
S = 460.0                                   # sheet size (local px)
HS = S / 2
HR = 27.0                                   # hole radius (local px)
FOLDS = ["x", "y"]                          # x: left onto right (keep u >= .5), y: bottom onto top (keep v >= .5)
PUNCH = (0.62, 0.88)
ANSWER = 3
OPTIONS = [
    [(0.12, 0.38), (0.12, 0.62), (0.88, 0.38), (0.88, 0.62)],    # 1 wrong axes
    [(0.62, 0.88), (0.88, 0.88), (0.62, 0.62), (0.88, 0.62)],    # 2 clustered in one quadrant
    [(0.38, 0.88), (0.62, 0.88), (0.38, 0.12), (0.62, 0.12)],    # 3 correct
    [(0.38, 0.88), (0.62, 0.88)],                                # 4 only two holes
]


def reflect(p, axis):
    return (1 - p[0], p[1]) if axis == "x" else (p[0], 1 - p[1])


def key(ps):
    return frozenset((round(u, 3), round(v, 3)) for u, v in ps)


assert PUNCH[0] >= 0.5 and PUNCH[1] >= 0.5, "punch must hit the folded quarter"
assert abs(PUNCH[0] - 0.5) * S > HR + 6 and abs(PUNCH[1] - 0.5) * S > HR + 6, "hole must not cut a fold line"
assert (1 - PUNCH[0]) * S > HR + 6 and (1 - PUNCH[1]) * S > HR + 6, "hole must stay inside the paper"
_holes = {PUNCH}
for _axis in reversed(FOLDS):              # unfold in reverse order: every hole also appears mirrored
    _holes |= {reflect(p, _axis) for p in _holes}
HOLES = sorted(_holes)
assert len(key(HOLES)) == 4
assert key(OPTIONS[ANSWER - 1]) == key(HOLES), (OPTIONS[ANSWER - 1], HOLES)
assert [key(o) == key(HOLES) for o in OPTIONS].count(True) == 1
assert len({key(o) for o in OPTIONS}) == 4


def loc(p):
    """unit (u, v-up) -> sheet-local px (centre origin, y down)"""
    return ((p[0] - 0.5) * S, (0.5 - p[1]) * S)


HOLES_L = [loc(p) for p in HOLES]
P_L = loc(PUNCH)

# ----------------------------------------------------------------- layout
PC = (540.0, 780.0)                         # sheet centre (world)
CARD_X = [140, 383, 626, 869]
CARD_Y = 1400
CARD_PY = CARD_Y - 15
OPT_S = 170.0
WIN = (180, 40, 900, 470)
M = 70                                      # cache margin

R = random.Random(7)
MOTES = [(R.uniform(80, 760), R.uniform(0, 1), R.uniform(0.6, 1.6), R.uniform(2, 5), R.uniform(0, TAU)) for _ in range(46)]
CRANES = [(300, 175, 0.62, (0.98, 0.45, 0.55)), (470, 260, 0.50, (1.0, 0.80, 0.25)), (640, 150, 0.70, (0.55, 0.45, 0.92)),
          (790, 290, 0.48, (0.98, 0.58, 0.25)), (395, 380, 0.40, (0.30, 0.75, 0.55))]
CLOUDS = [(0, 110, 1.0), (330, 70, 0.8), (620, 150, 1.2), (900, 95, 0.9)]
CONF = [(R.uniform(-520, 520), R.uniform(-950, -300), R.choice((GOLD, RED, GREEN, FRONT, (1, 0.5, 0.8))))
        for _ in range(70)]


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def poly(ctx, pts):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def quad(ctx, pts, col, blobs=(), edge=1.6):
    form(ctx, pts, col, blobs=blobs, edge=edge, k=0)


# ----------------------------------------------------------------- background caches
def crane(ctx, x, y, s, col, rot=0.0, flap=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    soft(ctx, 0, 40, 60, 14, (0, 0, 0), 0.10)
    quad(ctx, [(-8, -2), (30, -4), (-30, -78 + flap * 14)], darker(col, 0.25), edge=1.4)        # back wing
    quad(ctx, [(-26, -4), (-46, 8), (-88, -50)], darker(col, 0.1), edge=1.4)                    # tail
    quad(ctx, [(22, -4), (44, 8), (84, -58)], col, edge=1.4)                                    # neck
    quad(ctx, [(84, -58), (102, -50), (78, -48)], darker(col, 0.15), edge=1.2)                  # head
    quad(ctx, [(-58, 2), (0, -20), (58, 2), (0, 18)], col, edge=1.6,
         blobs=[(-10, -6, 30, 10, (1, 1, 1), 0.35)])                                            # body
    quad(ctx, [(-14, -2), (26, -2), (4, -92 + flap * 18)], lighter(col, 0.25), edge=1.4)        # front wing
    ctx.restore()


def build_sky():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, 520)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, WIN[1], 0, WIN[3])
    g.add_color_stop_rgb(0, 0.36, 0.64, 0.96)
    g.add_color_stop_rgb(0.65, 0.72, 0.86, 1.0)
    g.add_color_stop_rgb(1, 1.0, 0.86, 0.66)
    c.rectangle(0, 0, W, 520)
    c.set_source(g)
    c.fill()
    soft(c, 300, 130, 300, 300, (1, 0.96, 0.72), 0.85)
    orb(c, 300, 130, 48, 48, (1, 0.93, 0.55), edge=0, shine=0.8)
    r = random.Random(3)
    x = WIN[0] - 20
    while x < WIN[2]:                                       # far skyline
        w, h = r.uniform(40, 80), r.uniform(70, 170)
        box(c, x, WIN[3] - h, w, h + 10, 3, (0.58, 0.68, 0.86), edge=0)
        x += w + r.uniform(-6, 8)
    x = WIN[0] - 10
    while x < WIN[2]:                                       # near skyline with lit windows
        w, h = r.uniform(55, 100), r.uniform(50, 130)
        box(c, x, WIN[3] - h, w, h + 10, 4, (0.36, 0.43, 0.62), edge=1.0)
        for wy in range(int(WIN[3] - h + 12), WIN[3] - 10, 20):
            for wx in range(int(x + 8), int(x + w - 10), 16):
                if r.random() < 0.45:
                    c.rectangle(wx, wy, 7, 9)
                    c.set_source_rgba(1, 0.92, 0.62, 0.85)
                    c.fill()
        x += w + r.uniform(4, 14)
    return s


def plant_pot(c, x, y, w, h, col):
    box(c, x - w / 2, y - h, w, h, 8, col)
    box(c, x - w / 2 - 6, y - h - 10, w + 12, 16, 6, lighter(col, 0.15))


def build_wall():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * M, 560 + M)
    c = cairo.Context(s)
    c.translate(M, M)
    c.new_path()
    c.rectangle(-M, -M, W + 2 * M, 560)
    c.rectangle(WIN[0], WIN[1], WIN[2] - WIN[0], WIN[3] - WIN[1])
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    g = cairo.LinearGradient(0, -M, W, 500)
    g.add_color_stop_rgb(0, 0.99, 0.90, 0.76)
    g.add_color_stop_rgb(1, 0.90, 0.74, 0.58)
    c.set_source(g)
    c.fill()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    soft(c, 540, 260, 620, 330, (1, 0.97, 0.85), 0.35)                       # light spill around the window
    # window frame
    x0, y0, x1, y1 = WIN
    for bx, by, bw, bh in ((x0 - 18, y0 - 18, x1 - x0 + 36, 22), (x0 - 18, y1 - 6, x1 - x0 + 36, 26),
                           (x0 - 18, y0 - 18, 22, y1 - y0 + 40), (x1 - 4, y0 - 18, 22, y1 - y0 + 40),
                           ((x0 + x1) / 2 - 8, y0, 16, y1 - y0), (x0, (y0 + y1) / 2 - 7, x1 - x0, 14)):
        box(c, bx, by, bw, bh, 5, (0.96, 0.94, 0.90))
    # shelves
    for sx0, sx1 in ((-M, 150), (930, W + M)):
        for by in (150, 300, 450):
            soft(c, (sx0 + sx1) / 2, by + 26, (sx1 - sx0) * 0.5, 14, (0.3, 0.15, 0.05), 0.35)
            box(c, sx0, by, sx1 - sx0, 18, 4, (0.66, 0.44, 0.26))
    # left shelf items: paper rolls, paper stacks
    rolls = [(0.95, 0.45, 0.50), (0.35, 0.65, 0.95), (1.0, 0.82, 0.30), (0.55, 0.80, 0.45)]
    for i, col in enumerate(rolls):
        x = 18 + i * 32
        box(c, x, 150 - 118, 26, 118, 12, col)
        orb(c, x + 13, 150 - 118, 13, 5, lighter(col, 0.3), edge=1)
    for i, col in enumerate([(0.95, 0.55, 0.30), (0.30, 0.70, 0.75), (0.85, 0.40, 0.65), (0.98, 0.92, 0.60)]):
        box(c, 12 + i * 3, 300 - 14 - i * 13, 120, 12, 3, col)
    for i, col in enumerate([(0.55, 0.45, 0.90), (0.98, 0.62, 0.30)]):
        c.save()
        c.translate(30 + i * 52, 450)
        c.rotate(-0.12 + i * 0.1)
        box(c, -18, -90, 36, 90, 16, col)
        orb(c, 0, -90, 18, 6, lighter(col, 0.3), edge=1)
        c.restore()
    # right shelf items: jar with brushes, colour stacks, folded boxes
    box(c, 958, 150 - 70, 54, 70, 12, (0.80, 0.90, 0.95))
    for i, col in enumerate([(0.9, 0.3, 0.3), (0.3, 0.5, 0.9), (0.95, 0.8, 0.2)]):
        tube(c, [(972 + i * 12, 150 - 66), (966 + i * 14, 150 - 130)], 6, col, edge=1)
    for i, col in enumerate([(0.30, 0.70, 0.75), (0.98, 0.50, 0.55), (0.98, 0.85, 0.35), (0.55, 0.80, 0.45),
                             (0.60, 0.45, 0.90)]):
        box(c, 945 + i * 2, 450 - 13 - i * 12, 120, 11, 3, col)
    box(c, 950, 300 - 64, 64, 64, 6, (0.98, 0.65, 0.30))
    quad(c, [(950, 300 - 64), (982, 300 - 90), (1014, 300 - 64)], (1.0, 0.78, 0.45))
    return s


def build_table():
    top = 500
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * M, 2700)
    c = cairo.Context(s)
    c.translate(M, 0)
    g = cairo.LinearGradient(0, top, 0, 2600)
    g.add_color_stop_rgb(0, 0.86, 0.64, 0.40)
    g.add_color_stop_rgb(0.5, 0.72, 0.48, 0.28)
    g.add_color_stop_rgb(1, 0.55, 0.34, 0.18)
    c.rectangle(-M, top, W + 2 * M, 2600)
    c.set_source(g)
    c.fill()
    vp = (540, -1300)
    r = random.Random(5)
    xs = [-500 + i * 165 for i in range(14)]
    for i, xa in enumerate(xs[:-1]):                       # planks converge to a vanishing point
        xb = xs[i + 1]

        def at(x, y):
            return vp[0] + (x - vp[0]) * (y - vp[1]) / (top - vp[1])
        pts = [(at(xa, top), top), (at(xb, top), top), (at(xb, 2600), 2600), (at(xa, 2600), 2600)]
        poly(c, pts)
        c.set_source_rgba(*((1, 0.9, 0.7) if i % 2 else (0.35, 0.18, 0.05)), 0.06 + 0.03 * r.random())
        c.fill()
        c.new_path()
        c.move_to(*pts[0])
        c.line_to(*pts[3])
        c.set_source_rgba(0.30, 0.15, 0.05, 0.55)
        c.set_line_width(3)
        c.stroke()
        for k in range(4):                                  # wood grain
            u = r.uniform(0.15, 0.85)
            y0 = r.uniform(top + 40, 2000)
            gp = []
            for j in range(6):
                y = y0 + j * 70
                x = at(xa + (xb - xa) * u, y) + 5 * math.sin(j * 1.7 + k)
                gp.append((x, y))
            line(c, gp, 2, (0.40, 0.22, 0.08), 0.22)
    c.rectangle(-M, top, W + 2 * M, 14)
    c.set_source_rgba(0.35, 0.18, 0.06, 0.55)
    c.fill()
    soft(c, 540, top + 30, 700, 40, (0.3, 0.15, 0.05), 0.30)
    # cutting mat
    soft(c, 552, 895, 360, 400, (0.15, 0.08, 0.02), 0.45)
    mx0, my0, mx1, my1 = 222, 522, 858, 1240

    def grid():
        for gx in range(mx0 + 24, mx1, 30):
            c.rectangle(gx, my0 + 10, 1.4 if (gx - mx0) % 150 else 2.6, my1 - my0 - 20)
        for gy in range(my0 + 24, my1, 30):
            c.rectangle(mx0 + 10, gy, mx1 - mx0 - 20, 1.4 if (gy - my0) % 150 else 2.6)
        c.set_source_rgba(0.85, 1.0, 0.9, 0.28)
        c.fill()
        for gx in range(mx0 + 24, mx1, 15):
            c.rectangle(gx, my0 + 4, 1.5, 12 if (gx - mx0) % 30 else 18)
        c.set_source_rgba(1, 1, 0.9, 0.7)
        c.fill()
    box(c, mx0, my0, mx1 - mx0, my1 - my0, 18, (0.20, 0.52, 0.40), inside=grid, edge=2.5,
        blobs=[(380, 640, 300, 160, (1, 1, 1), 0.10)])
    # foreground props: pencil, washi tape, paper stack, a table crane
    soft(c, 300, 1780, 200, 22, (0.15, 0.07, 0.02), 0.4)
    tube(c, [(120, 1735), (430, 1790)], 26, (1.0, 0.80, 0.20))
    tube(c, [(430, 1790), (470, 1797)], 22, (0.95, 0.78, 0.60))
    tube(c, [(108, 1733), (124, 1736)], 26, (0.98, 0.55, 0.62))
    soft(c, 700, 1840, 80, 24, (0.15, 0.07, 0.02), 0.4)
    orb(c, 700, 1815, 72, 34, (0.98, 0.55, 0.50))
    orb(c, 700, 1808, 36, 16, (0.62, 0.40, 0.22), edge=1.5)
    for i, col in enumerate([(0.55, 0.45, 0.90), (0.98, 0.85, 0.35), (0.98, 0.50, 0.55), (0.30, 0.70, 0.75)]):
        c.save()
        c.translate(910, 1730 - i * 9)
        c.rotate(0.08 * (i - 1.5))
        box(c, -95, -60, 190, 120, 4, col)
        c.restore()
    crane(c, 230, 1890, 0.9, (0.98, 0.45, 0.35), rot=-0.05)
    return s


_C = {}


def caches():
    if not _C:
        _C["sky"] = build_sky()
        _C["wall"] = build_wall()
        _C["table"] = build_table()
    return _C


# ----------------------------------------------------------------- animated scenery
def leaf(ctx, x, y, ang, ln_, col):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    form(ctx, [(0, 0), (ln_ * 0.35, -ln_ * 0.22), (ln_, 0), (ln_ * 0.35, ln_ * 0.2)], col, edge=1.2)
    ctx.restore()


def plants(ctx, t):
    for px, py, ph in ((95, 300, 0.0), (1010, 150, 1.3), (1000, 450, 2.1)):
        for i in range(7):
            a = -math.pi / 2 + (i - 3) * 0.38 + 0.08 * math.sin(t * 1.4 + i + ph)
            leaf(ctx, px, py - 46, a, 56 + 10 * (i % 2), (0.24 + 0.05 * (i % 3), 0.62, 0.32))
        plant_pot(ctx, px, py, 46, 40, (0.86, 0.46, 0.30))


def curtains(ctx, t):
    for side in (-1, 1):
        edge_x = 540 + side * 300
        outer = 540 + side * 395
        pts = [(outer, 26)]
        for k in range(9):
            y = 26 + k * 58
            sway = 14 * math.sin(t * 1.1 + k * 0.6 + side) * (k / 8)
            pts.append((edge_x + side * (8 * math.sin(k * 1.3)) + sway, y))
        pts.append((outer + side * 10, 520))
        form(ctx, pts, (0.95, 0.52, 0.42), k=1 / 6, edge=2.0,
             blobs=[(edge_x + side * 30, 200, 20, 260, (1, 0.85, 0.75), 0.4),
                    (outer - side * 20, 260, 18, 280, (0.4, 0.1, 0.1), 0.25)])
    tube(ctx, [(130, 22), (950, 22)], 14, (0.70, 0.48, 0.28))
    for x in (130, 950):
        orb(ctx, x, 22, 14, 14, (0.85, 0.62, 0.30))


def window_layer(ctx, t):
    c = caches()
    ctx.set_source_surface(c["sky"], 0, 0)
    ctx.paint()
    ctx.save()
    ctx.rectangle(WIN[0], WIN[1], WIN[2] - WIN[0], WIN[3] - WIN[1])
    ctx.clip()
    for x0, y0, sc in CLOUDS:
        x = WIN[0] - 160 + (x0 + t * 14 * sc) % (WIN[2] - WIN[0] + 320)
        for dx, dy, rr in ((0, 0, 60), (55, 12, 46), (-50, 14, 42), (20, -24, 44)):
            soft(ctx, x + dx * sc, y0 + dy * sc, rr * sc * 1.3, rr * sc, (1, 1, 1), 0.85)
    ctx.restore()
    ctx.set_source_surface(c["wall"], -M, -M)
    ctx.paint()
    for i, (x, y, s, col) in enumerate(CRANES):            # cranes hanging on strings, drifting
        cx = x + 26 * math.sin(t * 0.45 + i * 1.7)
        cy = y + 10 * math.sin(t * 0.9 + i)
        ctx.new_path()
        ctx.move_to(cx + 4 * math.sin(t * 0.45 + i), -10)
        ctx.line_to(cx, cy - 18 * s)
        ctx.set_source_rgba(0.95, 0.95, 0.95, 0.75)
        ctx.set_line_width(1.6)
        ctx.stroke()
        crane(ctx, cx, cy, s, col, rot=0.10 * math.sin(t * 0.7 + i), flap=math.sin(t * 2.2 + i))
    curtains(ctx, t)
    plants(ctx, t)


def table_layer(ctx, t):
    ctx.set_source_surface(caches()["table"], -M, 0)
    ctx.paint()


def sunbeam(ctx, t):
    a = 0.10 + 0.025 * math.sin(t * 0.8)
    pts = [(250, 40), (520, 40), (760, 1350), (60, 1350)]
    g = cairo.LinearGradient(0, 40, 0, 1350)
    g.add_color_stop_rgba(0, 1, 0.97, 0.80, a * 1.6)
    g.add_color_stop_rgba(1, 1, 0.97, 0.80, 0)
    poly(ctx, pts)
    ctx.set_source(g)
    ctx.fill()


def motes(ctx, t):
    for x0, y0, sp, r, ph in MOTES:
        y = 60 + ((y0 * 1300 + t * 26 * sp) % 1300)
        f = (y - 40) / 1310
        x = 250 + (x0 - 250) * 0.4 + f * (x0 - 120) * 0.8 + 14 * math.sin(t * sp + ph)
        soft(ctx, x, y, r, r, (1, 0.98, 0.85), 0.55 * (0.5 + 0.5 * math.sin(t * 2 * sp + ph)))


# ----------------------------------------------------------------- paper
def hole(ctx, x, y, r, sx=1.0, sy=1.0):
    if sx < 0.06:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sx, sy)
    ctx.new_path()
    ctx.arc(0, 0, r, 0, TAU)
    g = cairo.RadialGradient(0, -r * 0.4, r * 0.1, 0, 0, r)
    g.add_color_stop_rgb(0, 0.07, 0.16, 0.13)
    g.add_color_stop_rgb(1, 0.16, 0.34, 0.28)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.05, 0.08, 0.10)
    ctx.set_line_width(2.6)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(0, 0, r - 1.5, 0.15 * math.pi, 0.85 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ctx.set_line_width(2.2)
    ctx.stroke()
    ctx.restore()


def crease(ctx, kind, at, a0, a1):
    for off, col, al in ((0, (0.1, 0.1, 0.15), 0.30), (2.2, (1, 1, 1), 0.45)):
        ctx.new_path()
        if kind == "v":
            ctx.move_to(at + off, a0)
            ctx.line_to(at + off, a1)
        else:
            ctx.move_to(a0, at + off)
            ctx.line_to(a1, at + off)
        ctx.set_source_rgba(*col, al)
        ctx.set_line_width(1.8)
        ctx.stroke()


def sheet(ctx, x0, y0, x1, y1, col, layers=1, holes=(), creases=(), shadow=True):
    if shadow:
        soft(ctx, (x0 + x1) / 2 + 12, (y0 + y1) / 2 + 16, (x1 - x0) * 0.62, (y1 - y0) * 0.62, (0.05, 0.1, 0.05), 0.32)
        ctx.new_path()
        rrect(ctx, x0 + 5, y0 + 8, x1 - x0, y1 - y0, 4)
        ctx.set_source_rgba(0, 0, 0, 0.18)
        ctx.fill()
    for i in range(layers - 1, 0, -1):
        d = 2.6 * i
        quad(ctx, [(x0 + d, y0 + d), (x1 + d, y0 + d), (x1 + d, y1 + d), (x0 + d, y1 + d)],
             FRONT if i % 2 else BACK, edge=1.2)
    quad(ctx, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col,
         blobs=[(x0 * 0.7 + x1 * 0.3, y0 * 0.7 + y1 * 0.3, (x1 - x0) * 0.5, (y1 - y0) * 0.4, (1, 1, 1), 0.20)])
    for kind, at in creases:
        if kind == "v":
            crease(ctx, kind, at, y0 + 1, y1 - 1)
        else:
            crease(ctx, kind, at, x0 + 1, x1 - 1)
    for hx, hy in holes:
        hole(ctx, hx, hy, HR)


def flap(ctx, th, L, y0, y1, col_front, col_back, holes=(), layers=1, rot=0.0):
    """2.5D flap hinged on canonical x=0, lying to the left at th=0, folded over to the right at th=pi.
    holes are canonical (x<0 on the flap, y)."""
    ctx.save()
    ctx.rotate(rot)
    c, s = math.cos(th), math.sin(th)
    e = 1 + 0.18 * s
    ym = (y0 + y1) / 2
    xo = -L * c
    pts = [(0, y0), (xo, ym + (y0 - ym) * e), (xo, ym + (y1 - ym) * e), (0, y1)]
    if s > 0.02:                                         # the lifted flap throws a shadow on the base
        poly(ctx, [(x + 30 * s * abs(x) / L, y + 22 * s * abs(x) / L) for x, y in pts])
        ctx.set_source_rgba(0, 0, 0, 0.22 * s)
        ctx.fill()
    face = col_front if c >= 0 else col_back
    face = darker(face, 0.30 * s) if c >= 0 else darker(face, 0.10 * s)
    for i in range(layers - 1, 0, -1):
        d = 2.6 * i * (1 if c >= 0 else -1)
        quad(ctx, [(0, y0 + 2.6 * i), (xo + d, ym + (y0 - ym) * e + 2.6 * i), (xo + d, ym + (y1 - ym) * e + 2.6 * i),
                   (0, y1 + 2.6 * i)], darker(FRONT if i % 2 else BACK, 0.2 * s), edge=1.0)
    quad(ctx, pts, face, blobs=[(xo * 0.5, ym - (y1 - y0) * 0.2, L * 0.4 * abs(c) + 5, (y1 - y0) * 0.35,
                                 (1, 1, 1), 0.18 * (1 - s * 0.5))])
    ctx.new_path()                                       # hinge crease
    ctx.move_to(0, y0)
    ctx.line_to(0, y1)
    ctx.set_source_rgba(0.1, 0.1, 0.15, 0.35)
    ctx.set_line_width(2)
    ctx.stroke()
    for hx, hy in holes:
        d = -hx
        ey = 1 + 0.18 * s * d / L
        hole(ctx, -d * c, ym + (hy - ym) * ey, HR, abs(c), ey)
    ctx.restore()


def paper_xf(t):
    g1 = ease((t - (F1[1] + 0.05)) / 0.3) - ease((t - 13.4) / 0.35)
    g2 = ease((t - (F2[1] + 0.05)) / 0.3) - ease((t - 11.7) / 0.4)
    offx, offy = -HS / 2 * g1, HS / 2 * g2
    k = 1 + 0.55 * g2
    cx, cy = PC
    rot = 0.016 * math.sin(t * 1.3)
    if t >= ANS_T:
        u = ease((t - ANS_T) / 0.7)
        cx = cx + (CARD_X[ANSWER - 1] - cx) * u
        cy = cy + (CARD_PY - cy) * u - 120 * math.sin(math.pi * u)
        k = 1 + (OPT_S / S - 1) * u
        rot *= (1 - u)
    return cx, cy, k, offx, offy, rot


def to_world(t, lx, ly):
    cx, cy, k, ox, oy, r = paper_xf(t)
    x, y = (lx + ox) * k, (ly + oy) * k
    return cx + math.cos(r) * x - math.sin(r) * y, cy + math.sin(r) * x + math.cos(r) * y, k


def draw_paper(ctx, t):
    cx, cy, k, ox, oy, r = paper_xf(t)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(r)
    ctx.scale(k, k)
    ctx.translate(ox, oy)
    right = [h for h in HOLES_L if h[0] > 0]
    left = [h for h in HOLES_L if h[0] < 0]
    if t < F1[0]:
        sheet(ctx, -HS, -HS, HS, HS, FRONT)
    elif t < F1[1]:
        th = math.pi * ease((t - F1[0]) / (F1[1] - F1[0]))
        sheet(ctx, 0, -HS, HS, HS, FRONT)
        flap(ctx, th, HS, -HS, HS, FRONT, BACK)
    elif t < F2[0]:
        sheet(ctx, 0, -HS, HS, HS, BACK, 2)
    elif t < F2[1]:
        th = math.pi * ease((t - F2[0]) / (F2[1] - F2[0]))
        sheet(ctx, 0, -HS, HS, 0, BACK, 2)
        flap(ctx, th, HS, 0, HS, BACK, BACK, layers=2, rot=-math.pi / 2)
    elif t < U2[0]:
        sheet(ctx, 0, -HS, HS, 0, BACK, 4, holes=[P_L] if t >= PUNCH_T else [])
    elif t < U2[1]:
        th = math.pi * (1 - ease((t - U2[0]) / (U2[1] - U2[0])))
        top = [h for h in right if h[1] < 0]
        bot = [h for h in right if h[1] > 0]
        sheet(ctx, 0, -HS, HS, 0, BACK, 2, holes=top)
        flap(ctx, th, HS, 0, HS, BACK, BACK, holes=[(-hy, hx) for hx, hy in bot], layers=2, rot=-math.pi / 2)
    elif t < U1[0]:
        sheet(ctx, 0, -HS, HS, HS, BACK, 2, holes=right, creases=[("h", 0)])
    elif t < U1[1]:
        th = math.pi * (1 - ease((t - U1[0]) / (U1[1] - U1[0])))
        sheet(ctx, 0, -HS, HS, HS, FRONT, holes=right, creases=[("h", 0)])
        flap(ctx, th, HS, -HS, HS, FRONT, BACK, holes=left)
    else:
        sheet(ctx, -HS, -HS, HS, HS, FRONT, holes=HOLES_L, creases=[("h", 0), ("v", 0)], shadow=t < ANS_T + 0.6)
    ctx.restore()


# ----------------------------------------------------------------- hole punch
def draw_punch(ctx, t):
    t0 = PUNCH_T - 0.32
    if t < t0 or t > PUNCH_T + 0.8:
        return
    hx, hy, k = to_world(t, *P_L)
    r = HR * k
    if t < PUNCH_T:
        u = (t - t0) / 0.32
        lift = 640 * (1 - u * u)
    else:
        v = t - PUNCH_T
        lift = 0 if v < 0.18 else 720 * ease((v - 0.18) / 0.55)
    sq = 1.0
    if 0 <= t - PUNCH_T < 0.15:
        sq = 1 - 0.12 * math.sin((t - PUNCH_T) / 0.15 * math.pi)
    ty = hy - lift
    soft(ctx, hx + 14, hy + 10, r * 1.9, r * 0.9, (0, 0, 0), 0.40 * clamp(1 - lift / 520))
    ctx.save()
    ctx.translate(hx, ty)
    ctx.scale(1, sq)
    box(ctx, -r, -150, 2 * r, 152, 8, METAL, blobs=[(-r * 0.4, -80, r * 0.3, 70, (1, 1, 1), 0.6)])
    box(ctx, -r - 18, -182, 2 * r + 36, 36, 12, darker(METAL, 0.25))
    tube(ctx, [(-r + 6, -200), (r - 6, -214), (-r + 6, -228), (r - 6, -242)], 8, (0.85, 0.86, 0.90), edge=1.5)
    box(ctx, -118, -380, 236, 140, 40, RED, blobs=[(-50, -350, 70, 30, (1, 1, 1), 0.55)])
    box(ctx, -150, -410, 300, 46, 22, darker(RED, 0.2), blobs=[(-60, -400, 90, 14, (1, 1, 1), 0.4)])
    ctx.restore()
    v = t - PUNCH_T
    if 0 <= v < 0.8:                                      # impact ring + punched chad flying away
        ring = ease(v / 0.35)
        ctx.new_path()
        ctx.arc(hx, hy, r * (1.2 + 2.2 * ring), 0, TAU)
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ring))
        ctx.set_line_width(8)
        ctx.stroke()
        for i in range(6):
            a = -0.4 - i * 0.45
            d = 260 * v
            px = hx + math.cos(a) * d * (1 + i * 0.15)
            py = hy + math.sin(a) * d + 900 * v * v
            ctx.save()
            ctx.translate(px, py)
            ctx.scale(1, abs(math.cos(v * 12 + i)) + 0.15)
            orb(ctx, 0, 0, r * (0.9 if i == 0 else 0.35), r * (0.9 if i == 0 else 0.35),
                BACK if i % 2 == 0 else FRONT, edge=1.2)
            ctx.restore()


# ----------------------------------------------------------------- option cards
def card(ctx, j, t):
    t0 = OPT_T + 0.12 * j
    if t < t0:
        return
    kk = ease_out_back((t - t0) / 0.35)
    calm = 1 - ease((t - ANS_T) / 0.3)
    x, y = CARD_X[j], CARD_Y + 6 * math.sin(t * 2.1 + j * 1.3) * calm
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(kk, kk)
    win = j == ANSWER - 1 and t >= ANS_T + 0.7
    if win:
        g = 0.6 + 0.4 * math.sin((t - ANS_T) * 7)
        soft(ctx, 0, -10, 190, 200, (0.4, 1, 0.5), 0.55 * g)
    soft(ctx, 8, 14, 130, 150, (0.1, 0.05, 0), 0.40)
    box(ctx, -108, -125, 216, 250, 22, (0.99, 0.97, 0.92), edge=2.5, blobs=[(-50, -90, 90, 50, (1, 1, 1), 0.5)])
    if win:
        ctx.new_path()
        rrect(ctx, -108, -125, 216, 250, 22)
        ctx.set_source_rgb(*GREEN)
        ctx.set_line_width(10)
        ctx.stroke()
    py = CARD_PY - CARD_Y
    sc = OPT_S / S
    ctx.save()
    ctx.translate(0, py)
    ctx.scale(sc, sc)
    sheet(ctx, -HS, -HS, HS, HS, FRONT, holes=[loc(p) for p in OPTIONS[j]], creases=[("h", 0), ("v", 0)],
          shadow=False)
    ctx.restore()
    orb(ctx, 0, 112, 30, 30, NO_COL[j], edge=3)
    text(ctx, str(j + 1), 0, 114, 42, WHITE, stroke=INK, sw=5)
    ctx.restore()


def stamps(ctx, t):
    for j, tx in X_T.items():
        if t < tx:
            continue
        k = ease_out_back((t - tx) / 0.3)
        ctx.save()
        ctx.translate(CARD_X[j], CARD_PY)
        ctx.scale(k, k)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in (-1, 1):
            ctx.new_path()
            ctx.move_to(-62, -62 * s)
            ctx.line_to(62, 62 * s)
            ctx.set_source_rgba(*INK, 0.9)
            ctx.set_line_width(30)
            ctx.stroke_preserve()
            ctx.set_source_rgba(*RED, 0.95)
            ctx.set_line_width(18)
            ctx.stroke()
        ctx.restore()
    if t >= ANS_T + 0.75:
        q = t - ANS_T - 0.75
        pop(ctx, "MATCH!", CARD_X[ANSWER - 1], CARD_Y - 150, 54, (0.55, 1.0, 0.6), ease_out_back(q / 0.3), 9)
        for i, (vx, vy, col) in enumerate(CONF):
            if q > 2.2:
                break
            ctx.save()
            ctx.translate(CARD_X[ANSWER - 1] + vx * q * (1 - 0.2 * q), CARD_PY + vy * q + 900 * q * q)
            ctx.rotate(q * 7 + i)
            ctx.scale(1, max(0.15, abs(math.cos(q * 9 + i))))
            ctx.rectangle(-9, -6, 18, 12)
            ctx.set_source_rgba(*col, clamp((2.2 - q) / 0.5))
            ctx.fill()
            ctx.restore()


# ----------------------------------------------------------------- camera + overlay
def camera(ctx, t):
    z = 1.035 + 0.015 * math.sin(t * 0.33)
    fx, fy = 540 + 10 * math.sin(t * 0.27), 900.0
    sx, sy = 540.0, 900.0
    p = ease((t - ANS_T - 0.45) / 0.6) - ease((t - PROMPT_T) / 0.6)
    z += (1.6 - z) * p
    fx += (CARD_X[ANSWER - 1] - fx) * p
    fy += (CARD_Y - 10 - fy) * p
    sy += (1080 - sy) * p
    v = t - PUNCH_T
    if 0 <= v < 0.25:
        sy += 10 * math.sin(v * 70) * (1 - v / 0.25)
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def chip(ctx, x, y, s, k, size=46, col=INK, bg=(1, 1, 1)):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = ln.text_w(ctx, s, size) + 44
    soft(ctx, 4, 8, w * 0.55, size * 0.9, (0, 0, 0), 0.25)
    ctx.new_path()
    rrect(ctx, -w / 2, -size * 0.66, w, size * 1.32, size * 0.5)
    ctx.set_source_rgba(*bg, 0.92)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, s, 0, 2, size, col)
    ctx.restore()


STEPS = [(F1[0], "1. FOLD LEFT ONTO RIGHT"), (F2[0], "2. FOLD BOTTOM ONTO TOP"), (PUNCH_T, "3. PUNCH ONE HOLE")]


def overlay(ctx, t):
    soft(ctx, 560, 335, 600, 170, (0.12, 0.05, 0.02), 0.55)
    L1, L2 = 292, 392
    if t < HOOK_E:
        pop(ctx, "90% GET THIS WRONG!", 560, L1, fit(ctx, "90% GET THIS WRONG!", 92, 800), GOLD,
            1 + 0.05 * math.sin(t * 9), 14)
        pop(ctx, "FOLD, PUNCH, UNFOLD", 540, L2, 62, WHITE, 1.0, 10)
    elif t < COUNT_E:
        k = ease_out_back((t - HOOK_E) / 0.3)
        pop(ctx, "FOLD, PUNCH, UNFOLD", 560, L1, 84, WHITE, k, 12)
        pop(ctx, "WHICH PATTERN?", 520, L2, 70, YEL, ease_out_back((t - HOOK_E - 0.15) / 0.3), 11)
        if t >= COUNT_S:
            left = COUNT_E - t
            cx, cy, r = 955, L2, 52
            ctx.new_path()
            ctx.arc(cx, cy, r, 0, TAU)
            ctx.set_source_rgb(*WHITE)
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(5)
            ctx.stroke()
            ctx.new_path()
            ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + TAU * left / (COUNT_E - COUNT_S))
            ctx.set_source_rgb(*RED)
            ctx.set_line_width(11)
            ctx.stroke()
            text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 56, INK)
    elif t < ANS_T:
        if t < U2[0]:
            s1 = "TIME UP!"
        elif t < U1[0]:
            s1 = "UNFOLD THE LAST FOLD"
        elif t < X_T[0]:
            s1 = "NOW UNFOLD THE FIRST"
        else:
            s1 = "SO THE PATTERN IS..."
        n = 1 if t < U2[0] + 0.6 else 2 if t < U1[0] + 0.6 else 4
        pop(ctx, s1, 560, L1, fit(ctx, s1, 84, 800), WHITE, 1.0, 12)
        pop(ctx, f"HOLES: {n}", 540, L2, 70, YEL, 1 + 0.06 * max(0, 1 - ((t - U2[0] - 0.6) % 1.65) * 3), 11)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T - 0.6) / 0.35)
        pop(ctx, "ANSWER: 3!", 560, L1, 100, (0.55, 1.0, 0.6), k, 14)
        s2 = "4 HOLES HUG THE CENTRE LINE"
        pop(ctx, s2, 540, L2, fit(ctx, s2, 58, 900), WHITE, ease_out_back((t - ANS_T - 0.9) / 0.3), 10)
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        pop(ctx, "DID YOU GET IT?", 560, L1, 88, GOLD, k * pulse, 13)
        s2 = "COMMENT 1, 2, 3 OR 4!"
        pop(ctx, s2, 540, L2, fit(ctx, s2, 64, 900), WHITE, ease_out_back((t - PROMPT_T - 0.2) / 0.3), 10)
    # step chips in the eye zone
    if HOOK_E - 0.2 <= t < COUNT_E:
        for i, (t0, s) in enumerate(STEPS):
            if t >= t0:
                chip(ctx, 540, 1074 + 64 * i, s, ease_out_back((t - t0) / 0.3), size=52)
    elif COUNT_E <= t < ANS_T:
        if t < U2[0]:
            s = "UNFOLD IN REVERSE ORDER"
        elif t < U1[0]:
            s = "THE HOLE MIRRORS TOP + BOTTOM"
        else:
            s = "BOTH HOLES MIRROR LEFT + RIGHT"
        chip(ctx, 540, 1110, s, 1.0, size=fit(ctx, s, 48, 900), bg=(1, 0.97, 0.75))
    ln.brand_badge(ctx, x=20, y=232, d=96)


def draw_raw(ctx, t):
    ctx.save()
    ctx.set_source_rgb(0.55, 0.34, 0.18)
    ctx.paint()
    camera(ctx, t)
    window_layer(ctx, t)
    table_layer(ctx, t)
    sunbeam(ctx, t)
    for j in range(4):
        card(ctx, j, t)
    draw_paper(ctx, t)
    stamps(ctx, t)
    draw_punch(ctx, t)
    motes(ctx, t)
    ctx.restore()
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
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.15)))


# ----------------------------------------------------------------- audio
def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    mix_ = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix_[i:j] += sig[:j - i] * vol

    def whoosh(at, dur=0.6, seed=1, vol=0.3):
        m = int(SR * dur)
        put(noise(dur, 9, seed)[:m] * np.sin(np.linspace(0, math.pi, m)) ** 2, at, vol)

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=21,
                    breaks=[(COUNT_E, COUNT_E + 0.5), (ANS_T, ANS_T + 0.6)], build=(COUNT_E - 2.0, COUNT_E))
    put(bed, 0, 0.45)
    put(tone([220, 330, 440], 0.5, 6, 0.4), 0.0)                  # hook hit
    for k, at in enumerate((F1[0], F2[0], U2[0], U1[0])):
        whoosh(at + 0.1, 0.7, seed=k + 2)
        put(tone([520 + 80 * k], 0.12, 25, 0.18), at + 0.85)       # paper crease tap
    put(tone([90, 60], 0.4, 9, 0.9, harm=0.1), PUNCH_T)           # punch thump
    put(tone([2600, 3100], 0.06, 60, 0.4), PUNCH_T)               # click
    for j in range(4):
        put(tone([880 + 110 * j], 0.12, 20, 0.25), OPT_T + 0.12 * j)
    for k in range(7):
        put(tone([1200 if k < 4 else 1500], 0.09, 30, 0.24), COUNT_S + k + 0.02)
    for at in X_T.values():
        put(tone([300, 210], 0.25, 12, 0.32), at)
    whoosh(ANS_T, 0.7, seed=9, vol=0.28)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.7, 5, 0.32), ANS_T + 0.72 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix_, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_fold1", 1.25), ("p02_fold2", 2.7), ("p03_punch", 3.72), ("p04_count", 6.5),
             ("p05_unfold2", 12.7), ("p06_unfold1", 14.35), ("p07_stamps", 16.3), ("p08_fly", 16.95),
             ("p09_answer", 18.5), ("p10_prompt", 22.8), ("p11_loop", 26.9)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 6.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Fold, Punch, Unfold: Which Pattern? 90% Pick Wrong! #shorts\n\n"
            "DESCRIPTION:\n"
            "Fold left onto right, fold bottom onto top, punch ONE hole - where do the holes land when you unfold it?\n"
            "Comment 1, 2, 3 or 4!\n\n"
            "#shorts #puzzle #paperfolding #brainteaser #riddle #iqtest\n\n"
            "TAGS: paper folding puzzle, fold and punch, hole punch puzzle, spatial reasoning, brain teaser, iq test, "
            "90 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you pick 1 like most people, or spot the real pattern? Comment your number!\n"
        )
    print("holes:", HOLES, "answer:", ANSWER)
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
