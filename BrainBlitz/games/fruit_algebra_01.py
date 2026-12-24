"""Brain Blitz fruit_algebra_01 - viral fruit equations with a counting trap, tropical beach-bar world.

  Row 1: COCONUT + COCONUT + COCONUT = 45      -> coconut   = 15
  Row 2: COCONUT + PINEAPPLE + PINEAPPLE = 23  -> pineapple = 4
  Row 3: PINEAPPLE - MANGO = 1                 -> mango     = 3
  Final: MANGO + COCONUT x HALF PINEAPPLE = ?  -> half      = 2  -> 3 + 15 x 2 = 33 (BODMAS)
Options 1) 63  2) 33  3) 72  4) 18. Traps: ignore the half (63), left to right (72), skip the pineapple (18).

Timeline: 0-7 countdown | 7.2-15 solving rows | 15 punch-in on the half pineapple | 16.8 BODMAS line |
          18.2 option stamps | 21 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/fruit_algebra_01.py            -> output/fruit_algebra_01/fruit_algebra_01.mp4
        python games/fruit_algebra_01.py --preview  -> preview stills only
"""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, rrect, text  # noqa: E402
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "fruit_algebra_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 16
STYLE = "phonk"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.90, 0.20, 0.22)
GREEN = (0.22, 0.80, 0.42)
YEL = (1.0, 0.90, 0.30)
ORANGE = (1.0, 0.55, 0.15)

PICK_END = 7.0
STEP_T = [7.2, 9.0, 10.8, 12.6]
TRAP_T = 13.4            # "4?" chip under the half pineapple
LOOK_T = 13.8
ANS_T = 15.0             # punch-in on the half
PUNCH_END = 16.8
STAMP_T = 18.2
PROMPT_T = 21.0
LOOP_T = 25.0

# ----------------------------------------------------------------- puzzle + logic check
COCO = 45 // 3
assert COCO * 3 == 45
PINE = (23 - COCO) // 2
assert COCO + 2 * PINE == 23
MANGO = PINE - 1
assert PINE - MANGO == 1
HALF = PINE // 2
assert HALF * 2 == PINE
ANSWER = MANGO + COCO * HALF                     # BODMAS: multiply first
assert (COCO, PINE, MANGO, HALF, ANSWER) == (15, 4, 3, 2, 33)
TRAP_FULL = MANGO + COCO * PINE                  # forgot it is half
TRAP_L2R = (MANGO + COCO) * PINE                 # left to right, whole pineapple
TRAP_SKIP = MANGO + COCO
assert (TRAP_FULL, TRAP_L2R, TRAP_SKIP) == (63, 72, 18)
OPTIONS = [TRAP_FULL, ANSWER, TRAP_L2R, TRAP_SKIP]
assert len(set(OPTIONS)) == 4 and OPTIONS.count(ANSWER) == 1
ANS_NO = OPTIONS.index(ANSWER) + 1
assert ANS_NO == 2
VAL = {"coco": COCO, "pine": PINE, "mango": MANGO, "half": HALF}

# rows: tokens, centre y, scale, step time
ROWS = [
    (["coco", "+", "coco", "+", "coco", "=", "45"], 548, 1.0),
    (["coco", "+", "pine", "+", "pine", "=", "23"], 712, 1.0),
    (["pine", "-", "mango", "=", "1"], 876, 1.0),
    (["mango", "+", "coco", "x", "half", "=", "?"], 1036, 1.2),
]
FRUITS = ("coco", "pine", "mango", "half")
# the given numbers on screen must match the logic
assert 3 * VAL["coco"] == int(ROWS[0][0][-1])
assert VAL["coco"] + 2 * VAL["pine"] == int(ROWS[1][0][-1])
assert VAL["pine"] - VAL["mango"] == int(ROWS[2][0][-1])

_SCR = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))


def layout(i):
    toks, y, s = ROWS[i]
    ws = []
    for tk in toks:
        if tk in FRUITS:
            ws.append(150 * s)
        elif tk in "+-x=":
            ws.append(72 * s)
        elif tk == "?":
            ws.append(ln.text_w(_SCR, str(ANSWER), 96 * s) + 50 * s)
        else:
            ws.append(ln.text_w(_SCR, tk, 92 * s) + 40 * s)
    x = 540 - sum(ws) / 2
    out = []
    for tk, w in zip(toks, ws):
        out.append((tk, x + w / 2, y))
        x += w
    return out, s


HX, HY = [(x, y) for tk, x, y in layout(3)[0] if tk == "half"][0]


def lerp(a, b, u):
    return a + (b - a) * u


def fit(s, size, maxw):
    w = ln.text_w(_SCR, s, size)
    return size if w <= maxw else size * maxw / w


# ----------------------------------------------------------------- fruits
def coconut(ctx, x, y, r, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    soft(ctx, 4, r * 0.92, r * 0.95, r * 0.22, (0, 0, 0), 0.45)
    col = (0.50, 0.31, 0.17)
    orb(ctx, 0, 0, r * 0.95, r * 0.88, col, edge=3, shine=0.45)
    ctx.save()
    ctx.scale(r * 0.95, r * 0.88)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.clip()
    for k in range(16):                                    # husk fibres
        a = -1.3 + k * 0.17
        x0 = math.sin(a) * r * 0.95
        line(ctx, [(x0 * 0.3, -r * 0.9), (x0 * 1.05, 0), (x0 * 0.4, r * 0.9)], 2.2, darker(col, 0.45), 0.45)
        line(ctx, [(x0 * 0.3 + 3, -r * 0.9), (x0 * 1.05 + 3, 0)], 1.4, lighter(col, 0.35), 0.35)
    soft(ctx, -r * 0.35, -r * 0.4, r * 0.4, r * 0.28, (1, 0.9, 0.75), 0.35)
    ctx.reset_clip()
    for ex, ey in ((0, -r * 0.5), (-r * 0.2, -r * 0.3), (r * 0.2, -r * 0.3)):
        orb(ctx, ex, ey, r * 0.09, r * 0.09, (0.18, 0.10, 0.06), edge=0, shine=0.2)
    ctx.restore()


def _crown(ctx, r, t, seed):
    for k, a in enumerate((-0.75, -0.38, 0.0, 0.38, 0.75)):
        a += 0.05 * math.sin(t * 2.2 + k + seed)
        ln_ = r * (0.62 if k in (0, 4) else 0.82 if k in (1, 3) else 0.95)
        bx, by = 0, -r * 0.42
        tx, ty = bx + math.sin(a) * ln_, by - math.cos(a) * ln_
        nx, ny = math.cos(a) * r * 0.1, math.sin(a) * r * 0.1
        form(ctx, [(bx - nx, by - ny), ((bx + tx) / 2 - nx * 0.7, (by + ty) / 2 - ny * 0.7), (tx, ty),
                   ((bx + tx) / 2 + nx * 0.7, (by + ty) / 2 + ny * 0.7), (bx + nx, by + ny)],
             (0.22, 0.62, 0.24) if k % 2 else (0.30, 0.70, 0.28), edge=2)


def _pine_skin(ctx, r):
    col = (0.94, 0.66, 0.16)
    orb(ctx, 0, r * 0.22, r * 0.62, r * 0.74, col, edge=3, shine=0.4)
    ctx.save()
    ctx.save()
    ctx.translate(0, r * 0.22)
    ctx.scale(r * 0.62, r * 0.74)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.clip()
    step = r * 0.24
    for k in range(-6, 7):                                  # diamond lattice
        o = k * step
        line(ctx, [(o - r, -r * 0.6), (o + r, r * 1.2)], 2.6, darker(col, 0.5), 0.8)
        line(ctx, [(o + r, -r * 0.6), (o - r, r * 1.2)], 2.6, darker(col, 0.5), 0.8)
    for i in range(-4, 5):
        for j in range(-4, 6):
            px, py = i * step, r * 0.22 + j * step * 0.5 + (i % 2) * step * 0.25
            soft(ctx, px, py, 3.5, 3.5, (0.45, 0.22, 0.05), 0.7)
    soft(ctx, -r * 0.25, -r * 0.1, r * 0.25, r * 0.35, (1, 1, 0.8), 0.35)
    ctx.restore()


def pineapple(ctx, x, y, r, rot=0.0, t=0.0, half=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    soft(ctx, 4, r * 0.98, r * 0.7, r * 0.18, (0, 0, 0), 0.45)
    if not half:
        _crown(ctx, r, t, 0)
        _pine_skin(ctx, r)
    else:
        ctx.save()                                          # left half: skin + crown
        ctx.rectangle(-2 * r, -2 * r, 2 * r, 4 * r)
        ctx.clip()
        _crown(ctx, r, t, 1)
        _pine_skin(ctx, r)
        ctx.restore()
        # cut face: pale flesh, woody core, fibres
        flesh = (1.0, 0.90, 0.48)
        ctx.save()
        ctx.translate(0, r * 0.22)
        ctx.scale(r * 0.34, r * 0.74)
        ctx.arc(0, 0, 1, -math.pi / 2, math.pi / 2)
        ctx.close_path()
        ctx.restore()
        path = ctx.copy_path()
        g = cairo.LinearGradient(0, -r * 0.5, r * 0.3, r)
        g.add_color_stop_rgb(0, *lighter(flesh, 0.4))
        g.add_color_stop_rgb(1, *darker(flesh, 0.15))
        ctx.set_source(g)
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        for k in range(9):
            yy = -r * 0.45 + k * r * 0.16
            line(ctx, [(0, yy), (r * 0.34, yy + r * 0.03)], 1.6, darker(flesh, 0.25), 0.5)
        rrect(ctx, r * 0.02, -r * 0.42, r * 0.08, r * 1.24, r * 0.04)
        ctx.set_source_rgba(1, 0.98, 0.82, 0.9)
        ctx.fill()
        ctx.restore()
        ctx.append_path(path)
        ctx.set_source_rgba(*darker(flesh, 0.6), 0.9)
        ctx.set_line_width(3)
        ctx.stroke()
        # crown cut face
        form(ctx, [(0, -r * 0.42), (r * 0.06, -r * 0.8), (r * 0.03, -r * 1.3), (-r * 0.02, -r * 0.8)],
             (0.55, 0.82, 0.45), edge=1.5)
    ctx.restore()


def mango(ctx, x, y, r, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot + 0.35)
    soft(ctx, 6, r * 0.9, r * 0.8, r * 0.2, (0, 0, 0), 0.4)
    pts = []
    for k in range(14):
        a = k * math.tau / 14
        rr = 1 + 0.10 * math.cos(a + 0.6) - 0.08 * math.cos(2 * a)
        pts.append((math.cos(a) * r * 0.72 * rr, math.sin(a) * r * 0.9 * rr))
    form(ctx, pts, (0.99, 0.70, 0.16), edge=3,
         blobs=[(-r * 0.3, -r * 0.45, r * 0.6, r * 0.5, (0.92, 0.22, 0.18), 0.75),
                (r * 0.35, r * 0.5, r * 0.5, r * 0.45, (0.55, 0.72, 0.18), 0.6),
                (-r * 0.28, -r * 0.2, r * 0.18, r * 0.3, (1, 1, 0.9), 0.5)])
    tube(ctx, [(0, -r * 0.85), (r * 0.06, -r * 1.05)], 6, (0.45, 0.30, 0.15), edge=1.5)
    form(ctx, [(r * 0.05, -r * 1.0), (r * 0.35, -r * 1.2), (r * 0.62, -r * 1.05), (r * 0.35, -r * 0.95)],
         (0.25, 0.60, 0.22), edge=1.5)
    ctx.restore()


def fruit(ctx, kind, x, y, r, rot, t):
    if kind == "coco":
        coconut(ctx, x, y, r, rot)
    elif kind == "pine":
        pineapple(ctx, x, y - r * 0.12, r * 1.22, rot, t)
    elif kind == "half":
        pineapple(ctx, x, y - r * 0.12, r * 1.22, rot, t, half=True)
    else:
        mango(ctx, x, y, r, rot)


# ----------------------------------------------------------------- world
def sky_and_sea(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 800)
    g.add_color_stop_rgb(0, 0.22, 0.14, 0.42)
    g.add_color_stop_rgb(0.45, 0.78, 0.33, 0.45)
    g.add_color_stop_rgb(0.8, 0.99, 0.56, 0.34)
    g.add_color_stop_rgb(1, 1.0, 0.78, 0.42)
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, 1000)
    ctx.fill()
    for k, (cx, cy, rx) in enumerate(((180, 330, 220), (760, 260, 260), (980, 470, 180), (420, 520, 200))):
        x = cx + t * (6 + 3 * k)
        soft(ctx, x, cy, rx, rx * 0.22, (1.0, 0.70, 0.62), 0.5)
        soft(ctx, x + 40, cy - 12, rx * 0.6, rx * 0.15, (1.0, 0.86, 0.75), 0.4)
    soft(ctx, 540, 790, 420, 300, (1.0, 0.80, 0.45), 0.55)          # sun glow
    ctx.save()
    ctx.rectangle(-200, -200, W + 400, 990)
    ctx.clip()
    orb(ctx, 540, 800, 120, 120, (1.0, 0.82, 0.38), edge=0, shine=0.6)
    ctx.restore()
    # far island + sailboat
    form(ctx, [(-60, 792), (60, 760), (170, 752), (260, 772), (330, 792)], (0.42, 0.22, 0.36), edge=0)
    form(ctx, [(820, 792), (900, 770), (990, 766), (1120, 792)], (0.46, 0.25, 0.38), edge=0)
    bx = 700 + t * 9
    by = 788 + 2 * math.sin(t * 1.6)
    form(ctx, [(bx - 34, by), (bx + 34, by), (bx + 24, by + 10), (bx - 24, by + 10)], (0.30, 0.16, 0.26), edge=0)
    form(ctx, [(bx, by - 2), (bx, by - 62), (bx + 30, by - 4)], (0.98, 0.88, 0.78), edge=1)
    # sea
    g = cairo.LinearGradient(0, 790, 0, 1240)
    g.add_color_stop_rgb(0, 0.98, 0.62, 0.42)
    g.add_color_stop_rgb(0.25, 0.55, 0.38, 0.52)
    g.add_color_stop_rgb(1, 0.08, 0.30, 0.46)
    ctx.set_source(g)
    ctx.rectangle(-200, 790, W + 400, 460)
    ctx.fill()
    for k in range(10):                                     # sun path shimmer
        y = 800 + k * 16 + k * k * 2.2
        w = 150 - k * 8 + 18 * math.sin(t * 3 + k * 1.7)
        ctx.rectangle(540 - w / 2 + 10 * math.sin(t * 2 + k), y, w, 4 + k * 0.4)
        ctx.set_source_rgba(1, 0.92, 0.62, 0.7 - k * 0.05)
        ctx.fill()
    for j in range(9):                                      # moving wave lines
        y = 808 + j * 22 + j * j * 4
        amp = 3 + j * 1.4
        ctx.new_path()
        for xi in range(-20, W + 40, 20):
            ctx.line_to(xi, y + amp * math.sin(xi * (0.03 - j * 0.002) + t * (1.6 + j * 0.15) + j))
        ctx.set_source_rgba(1, 0.9, 0.85, 0.22 + j * 0.03)
        ctx.set_line_width(2 + j * 0.5)
        ctx.stroke()
    # sand + foam line that runs in and out
    g = cairo.LinearGradient(0, 1150, 0, 1240)
    g.add_color_stop_rgb(0, 0.96, 0.80, 0.55)
    g.add_color_stop_rgb(1, 0.82, 0.62, 0.40)
    ctx.set_source(g)
    ctx.rectangle(-200, 1165, W + 400, 100)
    ctx.fill()
    fy = 1165 + 8 * math.sin(t * 1.3)
    ctx.new_path()
    for xi in range(-20, W + 40, 24):
        ctx.line_to(xi, fy + 6 * math.sin(xi * 0.02 + t * 2))
    ctx.set_source_rgba(1, 1, 1, 0.8)
    ctx.set_line_width(7)
    ctx.stroke()


def gulls(ctx, t):
    for k, (x0, y0, v) in enumerate(((-100, 430, 42), (300, 380, 36), (650, 470, 48))):
        x = (x0 + t * v) % (W + 300) - 150
        y = y0 + 12 * math.sin(t * 1.1 + k)
        f = 14 * math.sin(t * 7 + k * 2)
        line(ctx, [(x - 26, y - f), (x - 10, y - 6), (x, y)], 4, (0.25, 0.12, 0.22), 0.85)
        line(ctx, [(x, y), (x + 10, y - 6), (x + 26, y - f)], 4, (0.25, 0.12, 0.22), 0.85)


def palm(ctx, base, top, t, side):
    bx, by = base
    tx, ty = top
    sway = 10 * math.sin(t * 1.2 + side)
    tx += sway
    tube(ctx, [(bx, by), (lerp(bx, tx, 0.35) + side * 30, lerp(by, ty, 0.35)),
               (lerp(bx, tx, 0.75) + side * 18, lerp(by, ty, 0.75)), (tx, ty)], 34, (0.55, 0.38, 0.22), edge=2.5)
    for k in range(8):                                      # trunk rings
        u = 0.12 + k * 0.1
        px = lerp(bx, tx, u) + side * 30 * math.sin(u * math.pi)
        py = lerp(by, ty, u)
        line(ctx, [(px - 15, py), (px + 15, py - 5)], 3, (0.32, 0.20, 0.12), 0.7)
    for k in range(7):
        a = -math.pi + k * math.pi / 6 + 0.12 * math.sin(t * 1.5 + k * 0.9 + side)
        ln_ = 230 + 40 * (k % 2)
        ex, ey = tx + math.cos(a) * ln_, ty + math.sin(a) * ln_ * 0.55 + 70
        mx, my = tx + math.cos(a) * ln_ * 0.5, ty + math.sin(a) * ln_ * 0.4 - 30
        nx, ny = -math.sin(a) * 26, math.cos(a) * 18
        form(ctx, [(tx, ty), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)],
             (0.16, 0.50, 0.22) if k % 2 else (0.22, 0.58, 0.24), edge=2)
        line(ctx, [(tx, ty), (mx, my), (ex, ey)], 2.5, (0.10, 0.32, 0.14), 0.7)
    for k in range(3):
        orb(ctx, tx - 22 + k * 22, ty + 18 + (k % 2) * 10, 17, 16, (0.45, 0.30, 0.16), edge=2)


def hut(ctx, t):
    # bamboo posts
    for x in (34, W - 34):
        tube(ctx, [(x, 140), (x, 1240)], 30, (0.80, 0.66, 0.36), edge=2)
        for y in range(260, 1240, 170):
            line(ctx, [(x - 15, y), (x + 15, y)], 4, (0.50, 0.38, 0.18), 0.8)
    # thatched roof
    g = cairo.LinearGradient(0, -40, 0, 170)
    g.add_color_stop_rgb(0, 0.55, 0.40, 0.20)
    g.add_color_stop_rgb(1, 0.86, 0.68, 0.38)
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, 360)
    ctx.fill()
    for k in range(60):
        x = -120 + k * 22
        line(ctx, [(x, -20), (x + 8, 80), (x + 4, 160)], 3, (0.62, 0.46, 0.22), 0.6)
    for k in range(34):                                     # swaying straw fringe
        x = -120 + k * 40
        sw = 8 * math.sin(t * 2.0 + k * 0.7)
        form(ctx, [(x - 24, 150), (x + 24, 150), (x + 6 + sw, 205 + (k % 3) * 10)],
             (0.88, 0.70, 0.38) if k % 2 else (0.80, 0.60, 0.30), edge=1.5)
    # string lights
    ctx.new_path()
    for xi in range(40, W - 30, 20):
        ctx.line_to(xi, 228 + 26 * math.sin((xi - 40) / (W - 70) * math.pi))
    ctx.set_source_rgba(0.2, 0.12, 0.08, 0.8)
    ctx.set_line_width(2.5)
    ctx.stroke()
    for k in range(13):
        xi = 70 + k * 78
        yi = 236 + 26 * math.sin((xi - 40) / (W - 70) * math.pi)
        fl = 0.6 + 0.4 * math.sin(t * 5 + k * 1.9)
        c = ((1, 0.85, 0.35), (1, 0.45, 0.4), (0.5, 0.9, 1.0))[k % 3]
        soft(ctx, xi, yi + 8, 26, 26, c, 0.45 * fl)
        orb(ctx, xi, yi + 8, 7, 9, c, edge=1, shine=0.7)


def counter(ctx, t):
    # counter top
    box(ctx, -40, 1222, W + 80, 66, 14, (0.62, 0.36, 0.18), edge=3,
        blobs=[(300 + 40 * math.sin(t * 0.6), 1238, 260, 10, (1, 0.9, 0.7), 0.5)])
    # front planks
    g = cairo.LinearGradient(0, 1288, 0, H)
    g.add_color_stop_rgb(0, 0.40, 0.22, 0.12)
    g.add_color_stop_rgb(1, 0.20, 0.10, 0.06)
    ctx.set_source(g)
    ctx.rectangle(-200, 1288, W + 400, H)
    ctx.fill()
    for k in range(10):
        x = k * 120
        line(ctx, [(x, 1290), (x, H)], 4, (0.14, 0.07, 0.04), 0.8)
        line(ctx, [(x + 5, 1290), (x + 5, H)], 2, (0.62, 0.40, 0.24), 0.4)
        for j in range(3):
            yy = 1480 + j * 160 + (k * 37) % 70
            soft(ctx, x + 60, yy, 22, 8, (0.18, 0.09, 0.05), 0.5)
    # woven bamboo trim
    for y in (1296, 1600):
        tube(ctx, [(-40, y), (W + 40, y)], 22, (0.82, 0.66, 0.36), edge=2)
    soft(ctx, 540, 1300, 600, 30, (0, 0, 0), 0.35)
    # props on the counter: coconut drink (left), pineapple (right)
    cx, cy = 112, 1196
    coconut(ctx, cx, cy, 40, 0.1)
    tube(ctx, [(cx + 6, cy - 30), (cx + 18, cy - 90), (cx + 40, cy - 104)], 7, (0.95, 0.35, 0.45), edge=1.5)
    ux, uy = cx - 10, cy - 70
    rot = 0.05 * math.sin(t * 1.8)
    ctx.save()
    ctx.translate(ux, uy)
    ctx.rotate(-0.4 + rot)
    form(ctx, [(-40, 0), (0, -26), (40, 0), (0, -6)], (0.25, 0.75, 0.85), edge=2)
    line(ctx, [(0, -6), (0, 40)], 3, (0.55, 0.40, 0.22))
    ctx.restore()
    pineapple(ctx, 968, 1170, 52, -0.06, t)


def board(ctx):
    rrect(ctx, 58, 446, W - 116, 770, 34)
    g = cairo.LinearGradient(0, 446, 0, 1216)
    g.add_color_stop_rgba(0, 0.06, 0.10, 0.20, 0.70)
    g.add_color_stop_rgba(1, 0.04, 0.12, 0.18, 0.80)
    ctx.set_source(g)
    ctx.fill()
    c = (0.84, 0.68, 0.38)
    tube(ctx, [(70, 452), (W - 70, 452)], 18, c)
    tube(ctx, [(70, 1210), (W - 70, 1210)], 18, c)
    tube(ctx, [(64, 452), (64, 1210)], 18, c)
    tube(ctx, [(W - 64, 452), (W - 64, 1210)], 18, c)


# ----------------------------------------------------------------- puzzle drawing
def chip(ctx, x, y, s, col, k=1.0, size=46):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = max(70, ln.text_w(ctx, s, size) + 30)
    box(ctx, -w / 2, -size * 0.62, w, size * 1.24, 14, col, edge=3)
    text(ctx, s, 0, 2, size, WHITE, stroke=INK, sw=6)
    ctx.restore()


def rows(ctx, t):
    later = []
    for i in range(4):
        items, s = layout(i)
        _, ry, _ = ROWS[i]
        st = STEP_T[i]
        nxt = STEP_T[i + 1] if i < 3 else PROMPT_T
        if st <= t < nxt and i < 3:
            a = 0.35 + 0.1 * math.sin(t * 6)
            rrect(ctx, 90, ry - 78 * s, W - 180, 156 * s, 26)
            ctx.set_source_rgba(1.0, 0.85, 0.3, a * 0.6)
            ctx.fill()
        if i == 3 and t >= STEP_T[3] and t < PROMPT_T:
            rrect(ctx, 86, ry - 90 * s, W - 172, 170 * s, 28)
            ctx.set_source_rgba(1.0, 0.85, 0.3, 0.18 + 0.06 * math.sin(t * 6))
            ctx.fill()
        for j, (tk, x, y) in enumerate(items):
            if tk in FRUITS:
                bob = 5 * math.sin(t * 2.6 + j * 0.9 + i * 1.3)
                rot = 0.06 * math.sin(t * 1.9 + j + i)
                r = 50 * s
                fy = y - 6 * s + bob
                if tk == "half" and ANS_T <= t < PUNCH_END + 1.5:
                    pr = 1 + 0.06 * math.sin((t - ANS_T) * 8)
                    ctx.arc(x, fy + r * 0.1, r * 1.35 * pr, 0, math.tau)
                    ctx.set_source_rgba(*YEL, 0.9)
                    ctx.set_line_width(8)
                    ctx.stroke()
                fruit(ctx, tk, x, fy, r, rot, t)
                # value chips
                if t >= st and t < PROMPT_T:
                    cy = y + 66 * s
                    if tk == "half":
                        if t >= ANS_T:
                            later.append((x, cy, str(VAL["half"]), GREEN, ease_out_back((t - ANS_T) / 0.3), 46 * s))
                        elif t >= TRAP_T:
                            later.append((x, cy, str(VAL["pine"]) + "?", ORANGE,
                                 ease_out_back((t - TRAP_T) / 0.3), 40 * s))
                    else:
                        d = 0.15 * j
                        later.append((x, cy, str(VAL[tk]), (0.25, 0.55, 0.95) if i < 3 else (0.55, 0.35, 0.90),
                             ease_out_back((t - st - 0.3 - d) / 0.3), 40 * s))
            elif tk == "?":
                if t >= PUNCH_END + 0.6 and t < PROMPT_T:
                    k = ease_out_back((t - PUNCH_END - 0.6) / 0.35)
                    text(ctx, str(ANSWER), x, y, 96 * s * k, GREEN, stroke=INK, sw=10)
                else:
                    p = 1 + 0.08 * math.sin(t * 5)
                    text(ctx, "?", x, y, 96 * s * p, YEL, stroke=INK, sw=10)
            else:
                text(ctx, tk, x, y, (92 if tk not in "+-x=" else 120 if tk == "-" else 84) * s, WHITE,
                     stroke=INK, sw=10)
    for c in later:
        chip(ctx, *c)
    if PUNCH_END <= t < PROMPT_T:
        u = clamp((t - PUNCH_END) / 0.4)
        s = f"{MANGO} + {COCO} x {HALF} = {MANGO} + {COCO * HALF} = {ANSWER}"
        text(ctx, s, 540, 1168, fit(s, 54, 880), YEL, stroke=INK, sw=8, alpha=u)


CHOICE_X = [150, 403, 677, 930]
CHOICE_Y = 1372
NO_COL = [(1.00, 0.55, 0.15), (0.20, 0.55, 0.95), (0.62, 0.38, 0.90), (0.95, 0.30, 0.45)]
TRAP_NOTE = {1: "FORGOT HALF", 3: "LEFT TO RIGHT", 4: "SKIPPED x"}


def choices(ctx, t):
    for j, v in enumerate(OPTIONS):
        x = CHOICE_X[j] + 3 * math.sin(t * 2 + j)
        win = j + 1 == ANS_NO
        stamped = STAMP_T + 0.2 * j <= t < PROMPT_T
        bounce = -abs(math.sin((t - STAMP_T) * 6)) * 16 if (win and stamped) else 0
        y = CHOICE_Y + bounce
        col = (0.98, 0.93, 0.80)
        if win and stamped:
            col = (0.60, 0.95, 0.62)
        box(ctx, x - 105, y - 62, 210, 124, 24, col, edge=4)
        orb(ctx, x - 92, y - 54, 30, 30, NO_COL[j], edge=3)
        text(ctx, str(j + 1), x - 92, y - 52, 40, WHITE, stroke=INK, sw=5)
        text(ctx, str(v), x + 6, y + 4, 84, INK)
        if stamped:
            k = ease_out_back((t - STAMP_T - 0.2 * j) / 0.3)
            if win:
                ctx.save()
                ctx.translate(x, y - 96)
                ctx.scale(k, k)
                form(ctx, [(-46, 20), (-46, -24), (-22, 0), (0, -36), (22, 0), (46, -24), (46, 20)],
                     (1.0, 0.82, 0.18), edge=4, k=0.02)
                ctx.restore()
            else:
                ctx.save()
                ctx.translate(x, y)
                ctx.scale(k, k)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(-80, 40)
                ctx.line_to(80, -40)
                ctx.set_source_rgba(*INK, 0.8)
                ctx.set_line_width(14)
                ctx.stroke_preserve()
                ctx.set_source_rgba(*RED, 0.95)
                ctx.set_line_width(8)
                ctx.stroke()
                ctx.restore()
                text(ctx, TRAP_NOTE[j + 1], x, CHOICE_Y + 92, fit(TRAP_NOTE[j + 1], 36, 230), WHITE,
                     stroke=INK, sw=6, alpha=clamp(k))


# ----------------------------------------------------------------- header / HUD
HEAD = [
    (STEP_T[0], "COCONUT = " + str(COCO), f"45 / 3 = {COCO}"),
    (STEP_T[1], "PINEAPPLE = " + str(PINE), f"23 - {COCO} = {23 - COCO},  {23 - COCO} / 2 = {PINE}"),
    (STEP_T[2], "MANGO = " + str(MANGO), f"{PINE} - 1 = {MANGO}"),
    (STEP_T[3], f"SO IT'S {TRAP_FULL}... RIGHT?", f"{MANGO} + {COCO} x {PINE} = {TRAP_FULL} ?"),
    (LOOK_T, "WAIT! LOOK CLOSER...", "COUNT THE PINEAPPLE"),
    (ANS_T, "IT'S ONLY HALF!", f"HALF PINEAPPLE = {PINE} / 2 = {HALF}"),
    (PUNCH_END, "MULTIPLY FIRST!", f"{COCO} x {HALF} = {COCO * HALF},  + {MANGO} = {ANSWER}"),
    (STAMP_T, f"ANSWER: {ANSWER} (OPTION {ANS_NO})", f"NOT {TRAP_FULL}, NOT {TRAP_L2R}!"),
    (PROMPT_T, "WHAT DID YOU GET?", "COMMENT 1, 2, 3 OR 4!"),
]


def header(ctx, t):
    if t < PICK_END:
        main, sub, pop_t = "95% GET THIS WRONG!", "SOLVE IT IN 7 SECONDS", -1.0
        col = (0.85, 0.30, 0.25)
    else:
        main, sub, pop_t = HEAD[0][1], HEAD[0][2], HEAD[0][0]
        for at, m, s2 in HEAD:
            if t >= at:
                main, sub, pop_t = m, s2, at
        col = (0.25, 0.65, 0.35) if pop_t >= STAMP_T and pop_t < PROMPT_T else \
            (0.95, 0.55, 0.15) if pop_t == ANS_T else (0.80, 0.55, 0.28)
        if pop_t >= PROMPT_T:
            col = (0.85, 0.30, 0.25)
    k = ease_out_back((t - pop_t) / 0.3) if pop_t >= 0 else 1.0
    pulse = 1 + 0.025 * math.sin(t * 5)
    ctx.save()
    ctx.translate(500, 292)
    ctx.scale(k * pulse, k * pulse)
    box(ctx, -390, -56, 780, 112, 26, col, edge=4)
    text(ctx, main, 0, 2, fit(main, 76, 730), WHITE, stroke=INK, sw=9)
    ctx.restore()
    text(ctx, sub, 540 if t >= PICK_END else 500, 398, fit(sub, 54, 900), YEL, stroke=INK, sw=8,
         alpha=clamp((t - pop_t - 0.15) / 0.25) if pop_t >= 0 else 1.0)
    if t < PICK_END:
        left = PICK_END - t
        cx, cy, r = 970, 292, 56
        orb(ctx, cx, cy, r, r, (0.98, 0.96, 0.90), edge=4)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + math.tau * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(11)
        ctx.stroke()
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 58, INK)
    ln.brand_badge(ctx, x=16, y=246, d=84)
    if ANS_T <= t < PUNCH_END:                              # punch-in callout
        u = ease_out_back((t - ANS_T - 0.25) / 0.3)
        if u > 0:
            soft(ctx, 540, 1300, 470, 110, (0.05, 0.02, 0.08), 0.7)
            ctx.save()
            ctx.translate(540, 1300)
            ctx.scale(u, u)
            text(ctx, f"HALF = {HALF}, NOT {PINE}!", 0, 0, 92, YEL, stroke=INK, sw=12)
            ctx.restore()


# ----------------------------------------------------------------- camera + frame
def cam(t):
    if t < ANS_T:
        z = 1.0 + 0.05 * ease(t / ANS_T)
    else:
        z = 1.05 - 0.05 * ease((t - PUNCH_END) / (LOOP_T - PUNCH_END))
    pan = (z - 1) / 0.05
    fx = 540 + 14 * math.sin(t * 0.4) * pan
    fy = 960 + 10 * math.sin(t * 0.3) * pan
    p = ease((t - ANS_T) / 0.45) * (1 - ease((t - PUNCH_END) / 0.5))
    z = lerp(z, 1.8, p)
    fx = lerp(fx, HX, p)
    fy = lerp(fy, HY + 10, p)
    return z, fx, fy


def draw_raw(ctx, t):
    ctx.save()
    z, fx, fy = cam(t)
    ctx.translate(540, 960)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)
    sky_and_sea(ctx, t)
    gulls(ctx, t)
    palm(ctx, (60, 1240), (150, 520), t, 1)
    palm(ctx, (1030, 1240), (930, 600), t, -1)
    hut(ctx, t)
    board(ctx)
    counter(ctx, t)
    rows(ctx, t)
    choices(ctx, t)
    ctx.restore()
    p = ease((t - ANS_T) / 0.4) * (1 - ease((t - PUNCH_END) / 0.5))
    if p > 0:                                               # spotlight on the half pineapple
        ctx.save()
        g = cairo.RadialGradient(540, 960, 150, 540, 960, 420)
        g.add_color_stop_rgba(0, 0, 0, 0, 0)
        g.add_color_stop_rgba(1, 0.03, 0.01, 0.06, 0.72 * p)
        ctx.set_source(g)
        ctx.paint()
        ctx.restore()
    header(ctx, t)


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
    tone = ln.tone
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=16,
                    breaks=[(LOOK_T, ANS_T)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, s in enumerate(STEP_T):
        put(tone([660, 990], 0.25, 14, 0.25), s)
        for j in range(3):
            put(tone([1320 + 220 * j], 0.15, 18, 0.22), s + 0.3 + 0.15 * j)
    put(tone([300, 240], 0.3, 10, 0.3), TRAP_T)               # suspicious "4?"
    put(tone([220, 330], 0.5, 6, 0.35), LOOK_T)
    put(tone([140, 95], 0.5, 8, 0.7), ANS_T)                  # punch-in thump
    put(tone([1760, 2349], 0.6, 6, 0.35), ANS_T + 0.25)
    put(tone([988, 1318], 0.4, 8, 0.3), PUNCH_END + 0.6)
    for j in range(4):
        if j + 1 != ANS_NO:
            put(tone([300, 210], 0.25, 12, 0.3), STAMP_T + 0.2 * j)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.75, 5, 0.32), STAMP_T + 0.4 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_count", 4.0), ("p02_row1", 8.0), ("p03_row2", 10.0), ("p04_row3", 11.8),
             ("p05_trap", 13.6), ("p06_punch", 15.8), ("p07_bodmas", 17.6), ("p08_answer", 19.5),
             ("p09_prompt", 22.5), ("p10_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Coconut, Pineapple, Mango = ? 95% Fail This! #shorts\n\n"
            "DESCRIPTION:\n"
            "Everyone gets 63 — but look closely at the pineapple in the last row!\n"
            "Comment 1 (63), 2 (33), 3 (72) or 4 (18)!\n\n"
            "#shorts #puzzle #mathpuzzle #brainteaser #fruitpuzzle #iqtest\n\n"
            "TAGS: fruit math puzzle, coconut pineapple mango puzzle, bodmas trick, viral math equation, brain teaser, "
            "iq test, 95 percent fail, emoji math puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you get 63 or did you spot the half pineapple and get #2 33? Comment below!\n"
        )
    print("values:", VAL, "answer:", ANSWER, "option:", ANS_NO)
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
    for f in range(total):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
        if f % 150 == 0:
            print(f"frame {f}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
