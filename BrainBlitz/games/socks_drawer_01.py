"""Brain Blitz socks_drawer_01 - "IN THE DARK: HOW MANY SOCKS TO BE 100% SURE OF A PAIR?" (pigeonhole logic).

A drawer holds 10 RED, 10 BLUE and 10 GREEN socks. The power is out, so you cannot see colours.
Minimum socks to pull to be SURE of a matching pair?  Options: 2 | 4 | 11 | 21.  Answer: 4.
Worst case: red, blue, green (3 different) - the 4th sock must match one of them.
Traps: 2 (only if you are lucky), 11 / 21 (mixing it up with "a pair of one chosen colour").

World: a cozy bedroom at night in a storm. Far layer: storm sky, rain and lightning through the window.
Mid layer: wall, curtains, bed, wardrobe, a clothesline. Near layer: chest of drawers with an open sock drawer,
a flickering candle, a cat with a swishing tail, wooden floor and rug down to the bottom edge.
The room is dark except for the candle; lightning flashes light it up.

Timeline: 0-0.5 ego hook | 0-7 countdown (options visible) | 7.3-14.1 a hand pulls socks one by one onto the
clothesline (worst case) | 14.1 PAIR glow | 15.0-21 answer with punch-in | 21-25 comment prompt | 25-26.5 loop.

Usage:  python games/socks_drawer_01.py            -> output/socks_drawer_01/socks_drawer_01.mp4
        python games/socks_drawer_01.py --preview  -> preview stills only
"""
import math
import os
import subprocess
import sys
from itertools import product

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_BASE, "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, rrect, text  # noqa: E402
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "socks_drawer_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 77
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
YEL = (1.0, 0.92, 0.35)
GOLD = (1.0, 0.84, 0.22)
XRED = (0.90, 0.18, 0.22)
OKGREEN = (0.30, 0.85, 0.45)
SOCK = {"R": (0.88, 0.16, 0.20), "B": (0.16, 0.42, 0.92), "G": (0.18, 0.72, 0.30)}
WOOD = (0.55, 0.33, 0.18)
WOOD_D = (0.38, 0.22, 0.12)
SKIN = (0.93, 0.70, 0.55)
SLEEVE = (0.88, 0.60, 0.20)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 15.0, 21.0, 25.0
STEP_T = [7.3, 9.1, 10.9, 12.7]
PULLS = ["R", "B", "G", "R"]              # the worst case: three different, then the 4th matches
MATCH_T = STEP_T[3] + 1.4
STAMP_T = ANS_T + 0.6
OPTIONS = [2, 4, 11, 21]
ANSWER = 4
STRIKES = [0.0, 3.1, 5.9, 9.8, 13.3, ANS_T - 0.05, 19.2, 23.0]

# ----------------------------------------------------------------- logic check (brute force)
COLOURS = {"R": 10, "B": 10, "G": 10}


def every_draw_has_pair(k):
    """True if EVERY possible colour sequence of k socks (respecting 10 of each) contains a repeat."""
    for seq in product(COLOURS, repeat=k):
        if any(seq.count(c) > n for c, n in COLOURS.items()):
            continue                         # impossible draw (more socks of a colour than exist)
        if len(set(seq)) == len(seq):
            return False                     # found a draw with no matching pair
    return True


MIN_K = next(k for k in range(1, 22) if every_draw_has_pair(k))
assert MIN_K == ANSWER == 4, MIN_K
assert [o for o in OPTIONS if o == MIN_K] == [4]                 # exactly one correct option
assert not every_draw_has_pair(2) and not every_draw_has_pair(3)   # 2 is only luck
assert len(set(PULLS[:3])) == 3 and PULLS[3] in PULLS[:3]          # the shown sequence is the worst case


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


# ----------------------------------------------------------------- helpers
def flash(t):
    """Lightning brightness 0..1 (double flicker)."""
    f = 0.0
    for s in STRIKES:
        u = t - s
        if 0 <= u < 1.2:
            f = max(f, math.exp(-u * 7) * (0.6 + 0.4 * math.cos(u * 40)) + (0.5 * math.exp(-(u - 0.18) * 9) if u > 0.18 else 0))
    return clamp(f)


def bolt_on(t):
    for i, s in enumerate(STRIKES):
        if 0 <= t - s < 0.28:
            return i
    return None


def line_y(x):
    return 828 + 42 * (1 - ((x - 540) / 500) ** 2)


SLOT_X = [205, 425, 650, 870]
DRAWER_P = (545, 1282)
REST_P = (1230, 1180)


def cam(t):
    """(focus, screen anchor, zoom)"""
    z0 = 1.0 + 0.06 * ease(t / ANS_T)
    f0 = (540 + 18 * math.sin(t * 0.35), 980)
    s0 = (540, 980)
    pk = ease((t - ANS_T) / 0.5) * (1 - ease((t - PROMPT_T - 0.2) / 0.9))
    f1, s1, z1 = (535, 905), (540, 690), 1.25
    f = (f0[0] + (f1[0] - f0[0]) * pk, f0[1] + (f1[1] - f0[1]) * pk)
    s = (s0[0] + (s1[0] - s0[0]) * pk, s0[1] + (s1[1] - s0[1]) * pk)
    return f, s, z0 + (z1 - z0) * pk


# ----------------------------------------------------------------- far layer: storm window
WIN = (95, 470, 400, 330)                 # x, y, w, h


def draw_window(ctx, t):
    x, y, w, h = WIN
    fl = flash(t)
    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgb(0, *[c + (0.75 - c) * fl for c in (0.06, 0.07, 0.20)])
    g.add_color_stop_rgb(1, *[c + (0.85 - c) * fl for c in (0.20, 0.17, 0.38)])
    ctx.set_source(g)
    ctx.paint()
    # drifting storm clouds
    for i in range(6):
        cx = x + ((i * 97 + t * (14 + i * 3)) % (w + 220)) - 110
        cy = y + 40 + (i % 3) * 38
        soft(ctx, cx, cy, 120, 46, (0.30 + 0.5 * fl, 0.30 + 0.5 * fl, 0.45 + 0.4 * fl), 0.75)
    # far hills + houses (no lights: power cut)
    ctx.new_path()
    ctx.move_to(x, y + h)
    for k in range(9):
        ctx.line_to(x + k * w / 8, y + h - 70 - 26 * math.sin(k * 1.7))
    ctx.line_to(x + w, y + h)
    ctx.close_path()
    ctx.set_source_rgb(0.07 + 0.3 * fl, 0.06 + 0.3 * fl, 0.14 + 0.3 * fl)
    ctx.fill()
    for k, (hx, hh) in enumerate(((150, 60), (230, 85), (330, 55), (410, 75))):
        box(ctx, hx, y + h - hh - 20, 52, hh + 30, 3, (0.10 + 0.35 * fl, 0.09 + 0.35 * fl, 0.18 + 0.35 * fl), edge=1)
    # lightning bolt
    b = bolt_on(t)
    if b is not None:
        r = np.random.RandomState(b + 5)
        px, py = x + 80 + r.uniform(0, w - 160), y - 10
        pts = [(px, py)]
        while py < y + h - 90:
            px += r.uniform(-34, 34)
            py += r.uniform(26, 46)
            pts.append((px, py))
        soft(ctx, pts[len(pts) // 2][0], pts[len(pts) // 2][1], 140, 180, (0.85, 0.88, 1.0), 0.6)
        line(ctx, pts, 12, (0.75, 0.80, 1.0), 0.6)
        line(ctx, pts, 4, (1, 1, 1), 1.0)
    # rain
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(70):
        rx = x + (i * 53.7) % (w + 60) - 30 + ((t * 120) % 60)
        ry = y + ((i * 91.3 + t * 900) % (h + 60)) - 40
        ctx.move_to(rx, ry)
        ctx.line_to(rx - 9, ry + 34)
    ctx.set_source_rgba(0.75, 0.82, 1.0, 0.45 + 0.3 * fl)
    ctx.set_line_width(2.5)
    ctx.stroke()
    # streaks on the glass
    for i in range(7):
        gx = x + 30 + i * 55
        gy = y + ((i * 77 + t * 60) % (h + 40)) - 20
        orb(ctx, gx, gy, 5, 7, (0.70, 0.80, 0.95), edge=0)
    ctx.restore()
    # frame
    for bx, by, bw, bh in ((x - 18, y - 18, w + 36, 22), (x - 18, y + h - 4, w + 36, 26),
                           (x - 18, y - 18, 22, h + 40), (x + w - 4, y - 18, 22, h + 40),
                           (x + w / 2 - 8, y, 16, h), (x, y + h / 2 - 8, w, 16)):
        box(ctx, bx, by, bw, bh, 5, (0.92, 0.88, 0.80), edge=2)
    box(ctx, x - 40, y + h + 14, w + 80, 26, 8, (0.85, 0.80, 0.72), edge=2)     # sill


def draw_curtains(ctx, t):
    x, y, w, h = WIN
    sway = 6 * math.sin(t * 1.3)
    box(ctx, x - 70, y - 70, w + 140, 22, 11, (0.55, 0.40, 0.25), edge=2)      # rod
    for s in (-1, 1):
        ex = x - 50 if s < 0 else x + w + 50
        inner = ex + s * -110 + sway * (1 if s < 0 else -1)
        pts = [(ex, y - 55), (inner, y - 55), (inner + s * 20, y + 120), (inner + s * 55, y + 280),
               (ex + s * -30 + sway, y + h + 90), (ex + s * 10, y + h + 95)]
        form(ctx, pts, (0.62, 0.20, 0.32), blobs=[((ex + inner) / 2, y + 120, 18, 200, (1, 0.8, 0.8), 0.25)], edge=2)
        for k in range(3):
            fx = ex + s * -(25 + k * 28)
            line(ctx, [(fx, y - 40), (fx + s * 6, y + 150), (fx + s * 14 + sway * 0.5, y + h + 70)], 4,
                 (0.35, 0.08, 0.15), 0.5)


# ----------------------------------------------------------------- mid layer: room
def draw_room(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 1420)
    g.add_color_stop_rgb(0, 0.16, 0.13, 0.30)
    g.add_color_stop_rgb(1, 0.30, 0.22, 0.38)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 1420)
    ctx.fill()
    for i in range(0, W, 60):                                   # wallpaper stripes + dots
        ctx.rectangle(i, 0, 22, 1420)
    ctx.set_source_rgba(1, 1, 1, 0.035)
    ctx.fill()
    for i in range(0, W, 60):
        for j in range(30, 1400, 90):
            ctx.arc(i + 41, j + (i // 60 % 2) * 45, 4, 0, math.tau)
            ctx.new_sub_path()
    ctx.set_source_rgba(1, 0.9, 0.7, 0.06)
    ctx.fill()
    # framed picture (moon over sea)
    box(ctx, 560, 470, 170, 135, 6, WOOD, edge=2)
    box(ctx, 574, 484, 142, 107, 3, (0.25, 0.35, 0.55), edge=1)
    orb(ctx, 680, 515, 16, 16, (0.98, 0.95, 0.80), edge=0)
    soft(ctx, 645, 570, 70, 14, (0.6, 0.75, 0.95), 0.5)
    # clothesline hooks
    orb(ctx, 30, line_y(30), 10, 10, (0.75, 0.75, 0.80))
    # baseboard
    box(ctx, -10, 1398, W + 20, 30, 4, (0.85, 0.80, 0.74), edge=2)


def draw_wardrobe(ctx, t):
    box(ctx, 775, 540, 300, 880, 14, (0.62, 0.40, 0.24),
        blobs=[(830, 700, 40, 300, (1, 0.9, 0.7), 0.25)], edge=3)
    box(ctx, 760, 520, 330, 36, 10, (0.52, 0.32, 0.18), edge=2)
    for dx in (795, 930):
        box(ctx, dx, 580, 125, 760, 8, (0.68, 0.45, 0.27),
            blobs=[(dx + 30, 700, 20, 200, (1, 0.9, 0.75), 0.25)], edge=2)
        box(ctx, dx + 18, 610, 89, 300, 6, (0.60, 0.38, 0.22), edge=1.5)
        box(ctx, dx + 18, 950, 89, 360, 6, (0.60, 0.38, 0.22), edge=1.5)
    orb(ctx, 905, 950, 9, 9, GOLD)
    orb(ctx, 945, 950, 9, 9, GOLD)
    # shoebox on top
    box(ctx, 820, 470, 150, 56, 5, (0.78, 0.55, 0.35), edge=2)


def draw_bed(ctx, t):
    box(ctx, -40, 1060, 330, 260, 30, WOOD, blobs=[(80, 1110, 120, 30, (1, 0.9, 0.7), 0.3)], edge=3)
    box(ctx, -40, 1250, 320, 190, 20, (0.92, 0.90, 0.95), edge=2)          # mattress
    form(ctx, [(-40, 1230), (100, 1215), (210, 1240), (230, 1300), (190, 1330), (-40, 1335)],
         (0.95, 0.95, 1.0), blobs=[(80, 1250, 60, 20, (1, 1, 1), 0.6)], edge=2)   # pillow
    form(ctx, [(-40, 1300), (150, 1290), (285, 1320), (300, 1440), (-40, 1450)], (0.30, 0.48, 0.72),
         blobs=[(120, 1320, 100, 20, (0.8, 0.9, 1), 0.4)], edge=2,
         inside=lambda: [line(ctx, [(-40, 1360 + k * 30), (300, 1350 + k * 32)], 5, (0.85, 0.75, 0.35), 0.6)
                         for k in range(3)])


def draw_clothesline(ctx):
    pts = [(x, line_y(x)) for x in range(30, 1081, 70)]
    line(ctx, pts, 6, (0.10, 0.08, 0.10), 0.6)
    line(ctx, pts, 3.5, (0.92, 0.90, 0.84), 1.0)


# ----------------------------------------------------------------- near layer: floor, dresser, props
def draw_floor(ctx, t):
    g = cairo.LinearGradient(0, 1420, 0, H)
    g.add_color_stop_rgb(0, 0.42, 0.26, 0.15)
    g.add_color_stop_rgb(1, 0.62, 0.40, 0.22)
    ctx.set_source(g)
    ctx.rectangle(0, 1420, W, H - 1420)
    ctx.fill()
    vx, vy = 540, 900
    for k in range(-9, 10):
        bx = 540 + k * 150
        x0 = vx + (bx - vx) * (1420 - vy) / (H - vy)
        ctx.move_to(x0, 1420)
        ctx.line_to(bx, H)
    ctx.set_source_rgba(0.20, 0.10, 0.05, 0.6)
    ctx.set_line_width(3)
    ctx.stroke()
    for j, yy in enumerate((1480, 1560, 1665, 1800)):
        for k in range(-6, 7):
            ctx.move_to(540 + k * 170 + (j % 2) * 85, yy)
            ctx.line_to(540 + k * 170 + (j % 2) * 85, yy + 40)
    ctx.set_source_rgba(0.20, 0.10, 0.05, 0.35)
    ctx.set_line_width(2.5)
    ctx.stroke()
    soft(ctx, 300, 1500, 300, 40, (1, 0.85, 0.6), 0.12)
    # rug
    orb(ctx, 560, 1770, 500, 125, (0.60, 0.22, 0.25), edge=3, shine=0.2)
    for rx, ry, c in ((430, 100, (0.85, 0.65, 0.30)), (330, 75, (0.25, 0.30, 0.55)), (200, 45, (0.85, 0.65, 0.30))):
        ctx.save()
        ctx.translate(560, 1770)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        ctx.set_source_rgba(*c, 0.8)
        ctx.set_line_width(8)
        ctx.stroke()


def sock_ball(ctx, x, y, col, r=27, rot=0.0):
    orb(ctx, x, y, r * 1.15, r, col, rot=rot, edge=2)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    line(ctx, [(-r * 0.9, -r * 0.2), (0, -r * 0.45), (r * 0.9, -r * 0.2)], 4, darker(col, 0.35), 0.7)
    line(ctx, [(-r * 0.6, r * 0.35), (r * 0.6, r * 0.35)], 3, lighter(col, 0.4), 0.6)
    ctx.restore()


def draw_dresser(ctx, t):
    soft(ctx, 540, 1640, 330, 30, (0, 0, 0), 0.45)
    box(ctx, 250, 1250, 580, 390, 14, (0.66, 0.42, 0.24), blobs=[(320, 1400, 50, 160, (1, 0.9, 0.7), 0.2)], edge=3)
    box(ctx, 280, 1470, 520, 125, 10, (0.72, 0.48, 0.28), edge=2)
    orb(ctx, 540, 1532, 14, 12, GOLD)
    for lx in (270, 790):
        box(ctx, lx, 1630, 22, 40, 5, WOOD_D, edge=1.5)
    box(ctx, 232, 1232, 616, 30, 10, (0.58, 0.36, 0.20), edge=2)            # top
    # open drawer cavity + sock balls
    box(ctx, 275, 1258, 530, 60, 6, (0.16, 0.09, 0.06), edge=1)
    pulled = sum(1 for s in STEP_T if t >= s + 0.55)
    cols = "RBGBRGGRBRGB"
    for k, c in enumerate(cols):
        if k == 5 and pulled >= 1:
            continue
        bx = 312 + k * 42
        by = 1290 - (k % 2) * 14 + 2 * math.sin(t * 2 + k)
        sock_ball(ctx, bx, by, SOCK[c], 25, rot=0.3 * math.sin(k * 2.1))
    # drawer front (pulled out, slightly bigger = closer)
    box(ctx, 262, 1300, 556, 140, 12, (0.74, 0.50, 0.29),
        blobs=[(330, 1330, 80, 20, (1, 0.95, 0.8), 0.35)], edge=3)
    box(ctx, 282, 1316, 516, 108, 8, (0.70, 0.46, 0.26), edge=1.5)


def drawer_label(ctx, t):
    for s, x, c in (("10 RED", 375, SOCK["R"]), ("10 BLUE", 540, SOCK["B"]), ("10 GREEN", 712, SOCK["G"])):
        text(ctx, s, x, 1370, 48, lighter(c, 0.25), stroke=INK, sw=8)


def draw_candle(ctx, t):
    x, base = 320, 1240
    fl = 1 + 0.12 * math.sin(t * 13) + 0.07 * math.sin(t * 29 + 1)
    soft(ctx, x, base - 110, 230 * fl, 210 * fl, (1.0, 0.70, 0.30), 0.30)
    orb(ctx, x, base - 2, 58, 14, (0.80, 0.78, 0.74))                          # saucer
    box(ctx, x - 24, base - 92, 48, 88, 10, (0.96, 0.92, 0.82),
        blobs=[(x - 10, base - 60, 8, 30, (1, 1, 1), 0.6)], edge=2)
    orb(ctx, x + 14, base - 78, 6, 12, (0.96, 0.92, 0.82), edge=1)          # wax drip
    line(ctx, [(x, base - 92), (x, base - 104)], 3, INK)
    sw = 4 * math.sin(t * 9)
    ctx.save()
    ctx.translate(x, base - 104)
    ctx.scale(1, fl)
    form(ctx, [(0, 2), (12, -16), (sw, -52), (-12, -16)], (1.0, 0.65, 0.15),
         blobs=[(sw * 0.3, -16, 6, 12, (1, 1, 0.85), 0.95)], edge=0)
    ctx.restore()


def draw_cat(ctx, t):
    x, by = 900, 1730
    soft(ctx, x, by + 8, 110, 22, (0, 0, 0), 0.4)
    a = 0.55 * math.sin(t * 2.4)                                              # tail swish
    tip = (x + 95 + 70 * math.cos(a), by - 120 - 70 * math.sin(a) - 30)
    tube(ctx, [(x + 50, by - 10), (x + 105, by - 30), (x + 115 + 20 * math.sin(a), by - 90), tip], 24,
         (0.22, 0.22, 0.27), edge=2)
    form(ctx, [(x - 70, by), (x - 62, by - 90), (x - 30, by - 150), (x + 30, by - 150), (x + 62, by - 90),
               (x + 70, by)], (0.24, 0.24, 0.30), blobs=[(x - 20, by - 110, 22, 40, (0.7, 0.7, 0.9), 0.3)], edge=2.5)
    hy = by - 185
    for s in (-1, 1):
        form(ctx, [(x + s * 22, hy - 40), (x + s * 58, hy - 86), (x + s * 60, hy - 18)], (0.24, 0.24, 0.30), edge=2)
        form(ctx, [(x + s * 32, hy - 42), (x + s * 54, hy - 72), (x + s * 54, hy - 34)], (0.85, 0.55, 0.60), edge=0)
    orb(ctx, x, hy, 66, 56, (0.26, 0.26, 0.32), edge=2.5)
    blink = 0.12 if (t % 3.7) < 0.14 else 1.0
    look = 6 * math.sin(t * 0.8)
    for s in (-1, 1):
        orb(ctx, x + s * 26, hy - 6, 15, 17 * blink, (0.75, 0.90, 0.25), edge=1.5, shine=0.7)
        if blink > 0.5:
            orb(ctx, x + s * 26 + look * 0.5, hy - 6, 4, 13, (0.05, 0.05, 0.05), edge=0)
            orb(ctx, x + s * 26 + 4, hy - 13, 3, 3, (1, 1, 1), edge=0)
    form(ctx, [(x - 7, hy + 14), (x + 7, hy + 14), (x, hy + 22)], (0.95, 0.55, 0.60), edge=0)
    for s in (-1, 1):
        for d in (-1, 1):
            line(ctx, [(x + s * 28, hy + 20), (x + s * 80, hy + 14 + d * 10)], 2, (0.85, 0.85, 0.9), 0.7)
    for s in (-1, 1):
        orb(ctx, x + s * 30, by - 8, 24, 14, (0.28, 0.28, 0.34), edge=2)


# ----------------------------------------------------------------- socks + hand
SOCK_PTS = [(-30, 0), (30, 0), (32, 108), (48, 126), (86, 136), (104, 156), (96, 182), (60, 190),
            (10, 186), (-22, 172), (-36, 140), (-33, 60)]


def draw_sock(ctx, x, y, col, k=0.88, rot=0.0, glow=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(k, k)
    if glow > 0:
        soft(ctx, 30, 100, 150, 175, (1.0, 0.95, 0.45), 0.85 * glow)

    def inside():
        ctx.rectangle(-45, 0, 90, 34)
        ctx.set_source_rgba(*lighter(col, 0.22), 0.95)
        ctx.fill()
        for i in range(6):
            line(ctx, [(-27 + i * 11, 3), (-27 + i * 11, 31)], 3, darker(col, 0.35), 0.7)
        ctx.rectangle(-45, 60, 200, 12)
        ctx.rectangle(-45, 82, 200, 8)
        ctx.set_source_rgba(1, 1, 1, 0.55)
        ctx.fill()
        soft(ctx, -22, 168, 30, 26, darker(col, 0.5), 0.85)
        soft(ctx, 98, 166, 26, 28, darker(col, 0.5), 0.85)

    form(ctx, SOCK_PTS, col, blobs=[(-10, 70, 16, 50, (1, 1, 1), 0.3)], inside=inside, edge=3)
    ctx.restore()


def peg(ctx, x, y):
    box(ctx, x - 9, y - 18, 18, 40, 5, (0.90, 0.75, 0.50), edge=2)
    line(ctx, [(x, y - 14), (x, y + 18)], 2, darker((0.90, 0.75, 0.50), 0.5), 0.8)


def hand_state(t):
    """(hand x, y, sock index being carried or None)"""
    for i, s in enumerate(STEP_T):
        u = t - s
        if u < 0 or u >= 1.85:
            continue
        P = (SLOT_X[i], line_y(SLOT_X[i]) + 8)
        if u < 0.45:
            e = ease(u / 0.45)
            return (REST_P[0] + (DRAWER_P[0] - REST_P[0]) * e, REST_P[1] + (DRAWER_P[1] - REST_P[1]) * e, None)
        if u < 0.6:
            d = math.sin((u - 0.45) / 0.15 * math.pi) * 16
            return (DRAWER_P[0], DRAWER_P[1] + d, i if u > 0.55 else None)
        if u < 1.25:
            e = ease((u - 0.6) / 0.65)
            lift = -60 * math.sin(e * math.pi)
            return (DRAWER_P[0] + (P[0] - DRAWER_P[0]) * e, DRAWER_P[1] + (P[1] - DRAWER_P[1]) * e + lift, i)
        if u < 1.45:
            return (P[0], P[1], i if u < 1.35 else None)
        e = ease((u - 1.45) / 0.4)
        return (P[0] + (REST_P[0] - P[0]) * e, P[1] + (REST_P[1] - P[1]) * e, None)
    return None


def draw_hand(ctx, t):
    st = hand_state(t)
    if st is None:
        return
    hx, hy, carry = st
    if carry is not None:
        sw = 0.12 * math.sin(t * 9)
        draw_sock(ctx, hx - 6, hy + 4, SOCK[PULLS[carry]], rot=sw)
    sh = (1240, hy + 260)
    el = ((sh[0] + hx) / 2 + 30, (sh[1] + hy) / 2 + 70)
    wr = (hx + 52, hy + 12)
    tube(ctx, [sh, el, (wr[0] + 34, wr[1] + 10)], 86, SLEEVE, edge=2.5)
    for k in range(1, 5):                                                       # sleeve folds
        u = k / 5
        px = el[0] + (wr[0] + 34 - el[0]) * u
        py = el[1] + (wr[1] + 10 - el[1]) * u
        line(ctx, [(px - 6, py - 30), (px + 4, py), (px - 4, py + 28)], 4, darker(SLEEVE, 0.4), 0.55)
    box(ctx, wr[0] + 14, wr[1] - 36, 36, 80, 14, darker(SLEEVE, 0.15), edge=2)  # cuff
    tube(ctx, [(wr[0] + 20, wr[1]), (hx + 22, hy + 2)], 44, SKIN, edge=2)
    orb(ctx, hx + 16, hy, 46, 38, SKIN, edge=2.5)
    for j in range(4):                                                          # fingers curl over the sock
        fy = hy - 24 + j * 14
        tube(ctx, [(hx + 8, fy), (hx - 24, fy + 2), (hx - 28, fy + 14)], 15, SKIN, edge=1.5)
    tube(ctx, [(hx + 22, hy + 28), (hx - 6, hy + 40)], 17, SKIN, edge=1.5)        # thumb
    soft(ctx, hx + 26, hy - 14, 18, 10, (1, 1, 1), 0.35)


def draw_line_socks(ctx, t):
    for i, s in enumerate(STEP_T):
        if t < s + 1.35 or t >= LOOP_T + 2:
            continue
        x = SLOT_X[i]
        y = line_y(x)
        u = t - s - 1.35
        rot = 0.25 * math.exp(-u * 3) * math.sin(u * 10) + 0.03 * math.sin(t * 1.7 + i)
        glow = 0.0
        if PULLS[i] == "R" and t >= MATCH_T:
            glow = 0.6 + 0.4 * math.sin((t - MATCH_T) * 6)
        draw_sock(ctx, x - 4, y + 6, SOCK[PULLS[i]], rot=rot, glow=glow)
        peg(ctx, x, y)
        n = i + 1
        orb(ctx, x - 52, y + 40, 24, 24, WHITE, edge=3)
        text(ctx, str(n), x - 52, y + 42, 34, INK)
    if t >= MATCH_T:                                                          # pair arc
        k = ease((t - MATCH_T) / 0.4)
        x1, x2 = SLOT_X[0], SLOT_X[3]
        pts = []
        for j in range(int(30 * k) + 2):
            u = j / 30
            pts.append((x1 + (x2 - x1) * u, line_y(x1) - 30 - 110 * math.sin(u * math.pi)))
        if len(pts) > 1:
            line(ctx, pts, 16, INK, 0.8)
            line(ctx, pts, 9, GOLD, 1.0)
        if k >= 1:
            p = ease_out_back((t - MATCH_T - 0.4) / 0.3)
            ctx.save()
            ctx.translate(540, line_y(540) - 150)
            ctx.scale(p, p)
            ctx.new_path()
            rrect(ctx, -120, -45, 240, 90, 24)
            ctx.set_source_rgb(*OKGREEN)
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(5)
            ctx.stroke()
            text(ctx, "PAIR!", 0, 2, 66, WHITE, stroke=INK, sw=7)
            ctx.restore()


# ----------------------------------------------------------------- screen-space text
def panel(ctx, cx, cy, w, h, col=YEL, a=1.0):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 26)
    ctx.set_source_rgba(*col, a)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, a)
    ctx.set_line_width(6)
    ctx.stroke()


CARD_X = [165, 405, 675, 915]
CARD_Y = 1030
CARD_COL = [(1.00, 0.55, 0.15), (0.25, 0.55, 0.95), (0.62, 0.38, 0.90), (0.95, 0.30, 0.45)]


def draw_cards(ctx, t):
    if t < PICK_END + 0.35:
        a = 1 - clamp((t - PICK_END) / 0.35)
        dy = 0
    elif t >= ANS_T + 0.2:
        a = 1.0
        dy = 260 * (1 - ease_out_back((t - ANS_T - 0.2) / 0.4))
    else:
        return
    for j, v in enumerate(OPTIONS):
        x = CARD_X[j]
        bob = 8 * math.sin(t * 3 + j * 1.3) if t < PICK_END else 0
        win = v == ANSWER and t >= STAMP_T
        y = CARD_Y + bob + dy
        if win:
            pulse = 1 + 0.05 * math.sin((t - STAMP_T) * 7)
            soft(ctx, x, y, 170, 130, (1, 0.95, 0.4), 0.8)
        else:
            pulse = 1
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(pulse, pulse)
        ctx.push_group()
        box(ctx, -102, -78, 204, 156, 26, OKGREEN if win else CARD_COL[j], edge=5)
        ctx.new_path()
        rrect(ctx, -102, -78, 204, 156, 26)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5)
        ctx.stroke()
        text(ctx, str(v), 0, -10, 96, WHITE, stroke=INK, sw=9)
        text(ctx, "SOCKS" if v != 1 else "SOCK", 0, 52, 32, WHITE, stroke=INK, sw=6)
        ctx.pop_group_to_source()
        lose = t >= STAMP_T and v != ANSWER
        ctx.paint_with_alpha(a * (0.6 if lose else 1.0))
        ctx.restore()
        if t >= STAMP_T and v != ANSWER:
            j2 = [o for o in OPTIONS if o != ANSWER].index(v)
            k = ease_out_back((t - STAMP_T - 0.2 * j2) / 0.3)
            if k > 0:
                ctx.save()
                ctx.translate(x + 86, y - 66)
                ctx.scale(k, k)
                orb(ctx, 0, 0, 36, 36, XRED, edge=4)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                for s in (-1, 1):
                    ctx.move_to(-15, -15 * s)
                    ctx.line_to(15, 15 * s)
                ctx.set_source_rgb(*WHITE)
                ctx.set_line_width(10)
                ctx.stroke()
                ctx.restore()
        if win:
            k = ease_out_back((t - STAMP_T - 0.5) / 0.3)
            if k > 0:
                ctx.save()
                ctx.translate(x, y - 120)
                ctx.scale(k, k)
                form(ctx, [(-50, 22), (-52, -26), (-24, 2), (0, -38), (24, 2), (52, -26), (50, 22)], GOLD,
                     edge=4, k=0.02)
                ctx.restore()


STEP_TXT = ["SOCK 1: RED", "SOCK 2: BLUE - NO PAIR YET", "SOCK 3: GREEN - STILL NO PAIR!",
            "SOCK 4: ANY COLOUR MATCHES!"]


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        panel(ctx, 600, 335, 900 * pulse, 190)
        s1, s2 = "IN THE DARK: HOW MANY SOCKS", "TO BE 100% SURE OF A PAIR?"
        text(ctx, s1, 600, 290, fit(ctx, s1, 70, 840) * pulse, INK)
        text(ctx, s2, 600, 378, fit(ctx, s2, 70, 840) * pulse, XRED)
        left = PICK_END - t
        cx, cy, r = 985, 520, 58
        orb(ctx, cx, cy, r, r, WHITE, edge=5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*XRED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 60, INK)
        s = "POWER CUT - YOU CAN'T SEE COLOURS!"
        text(ctx, s, 540, 1170, fit(ctx, s, 52, 960), WHITE, stroke=INK, sw=8)
    elif t < ANS_T:
        s = "WORST CASE: PULL ONE BY ONE" if t < MATCH_T else "THE 4TH SOCK MUST MATCH!"
        panel(ctx, 600, 320, 900, 120)
        text(ctx, s, 600, 318, fit(ctx, s, 70, 840), INK)
        idx = max([j for j, s0 in enumerate(STEP_T) if t >= s0 + 1.35] or [-1])
        if idx >= 0:
            s = STEP_TXT[idx]
            k = ease_out_back((t - STEP_T[idx] - 1.35) / 0.3)
            panel(ctx, 540, 1125, 960 * k, 96, col=WHITE, a=0.92)
            col = SOCK[PULLS[idx]] if idx < 3 else (0.10, 0.55, 0.25)
            text(ctx, s, 540, 1123, fit(ctx, s, 62, 900) * k, col)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        panel(ctx, 600, 320, 900 * k, 125, col=(0.55, 0.95, 0.60))
        s = "ANSWER: 4 SOCKS!"
        text(ctx, s, 600, 318, fit(ctx, s, 88, 840) * k, INK)
        a = clamp((t - STAMP_T - 0.8) / 0.3)
        panel(ctx, 540, 1215, 980, 190, col=WHITE, a=0.9 * a)
        s2 = "3 COLOURS + 1 = 4"
        text(ctx, s2, 540, 1180, fit(ctx, s2, 80, 920), (0.10, 0.55, 0.25), stroke=INK, sw=4, alpha=a)
        s3 = "2 IS ONLY LUCK - NOT 100% SURE"
        text(ctx, s3, 540, 1262, fit(ctx, s3, 50, 920), XRED, alpha=a)
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        panel(ctx, 600, 335, 900 * k * pulse, 190)
        s = "WHAT DID YOU PICK?"
        text(ctx, s, 600, 292, fit(ctx, s, 84, 840) * k * pulse, INK)
        s2 = "2, 4, 11 OR 21? COMMENT!"
        text(ctx, s2, 600, 380, fit(ctx, s2, 64, 840) * k * pulse, XRED)
    ln.brand_badge(ctx, x=20, y=236, d=96)


def hook(ctx, t):
    if t >= 0.8:
        return
    a = 1 - clamp((t - 0.5) / 0.3)
    k = 1 + 0.06 * math.sin(t * 20)
    ctx.save()
    ctx.translate(540, 690)
    ctx.rotate(-0.06)
    ctx.scale(k, k)
    ctx.push_group()
    panel(ctx, 0, 0, 940, 170, col=XRED)
    text(ctx, "ONLY 1% GET THIS RIGHT!", 0, 0, fit(ctx, "ONLY 1% GET THIS RIGHT!", 96, 880), WHITE, stroke=INK, sw=9)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


# ----------------------------------------------------------------- frame
def draw_world(ctx, t):
    draw_room(ctx, t)
    draw_window(ctx, t)
    draw_curtains(ctx, t)
    draw_wardrobe(ctx, t)
    draw_bed(ctx, t)
    draw_floor(ctx, t)
    draw_clothesline(ctx)
    draw_dresser(ctx, t)
    draw_candle(ctx, t)
    draw_cat(ctx, t)
    # darkness: power cut, only the candle lights the room
    fl = flash(t)
    g = cairo.RadialGradient(320, 1130, 60, 320, 1130, 900)
    g.add_color_stop_rgba(0, 0.03, 0.03, 0.12, 0.0)
    g.add_color_stop_rgba(1, 0.03, 0.03, 0.12, 0.55 * (1 - fl))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()
    drawer_label(ctx, t)
    draw_line_socks(ctx, t)
    draw_hand(ctx, t)
    if fl > 0:
        ctx.set_source_rgba(0.85, 0.88, 1.0, 0.28 * fl)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        ctx.fill()


def draw_raw(ctx, t):
    (fx, fy), (sx, sy), z = cam(t)
    ctx.save()
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)
    draw_world(ctx, t)
    ctx.restore()
    # vignette
    g = cairo.RadialGradient(540, 960, 500, 540, 960, 1200)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    ctx.set_source(g)
    ctx.paint()
    draw_cards(ctx, t)
    header(ctx, t)
    hook(ctx, t)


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
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=77,
                    breaks=[(MATCH_T - 0.2, MATCH_T + 0.5), (ANS_T - 0.1, ANS_T + 0.4)], build=(5.5, 7.0))
    put(bed, 0, 0.48)
    put(noise(DUR, 4, 21) * 0.5, 0, 0.10)                                   # rain bed
    for k, s in enumerate(STRIKES):                                           # thunder
        d = 2.2
        tt = np.arange(int(SR * d)) / SR
        rum = noise(d, 90, 40 + k) * 6 * np.exp(-tt * 1.8) * np.clip(tt / 0.05, 0, 1)
        crack = noise(0.25, 2, 60 + k)[:int(SR * 0.25)] * np.exp(-np.arange(int(SR * 0.25)) / SR * 18)
        put(rum, s + 0.08, 0.45)
        put(crack, s, 0.25)
    for k in range(7):                                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, s in enumerate(STEP_T):
        put(noise(0.3, 6, 80 + i) * np.linspace(1, 0, int(SR * 0.3)), s + 0.55, 0.25)   # pull whoosh
        put(tone([520, 780], 0.2, 16, 0.25), s + 1.35)                        # peg click
        put(tone([990 + 220 * i], 0.3, 10, 0.3), s + 1.45)                    # step ding
    for j, f in enumerate([1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.6, 6, 0.3), MATCH_T + j * 0.08)
    put(noise(0.6, 3, 9) * np.linspace(1, 0, int(SR * 0.6)) ** 2, ANS_T - 0.1, 0.3)  # punch whoosh
    for j in range(3):
        put(tone([300, 210], 0.25, 12, 0.3), STAMP_T + 0.2 * j)              # X stamps
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.75, 5, 0.32), STAMP_T + 0.5 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_count", 3.6), ("p02_pull", 7.9), ("p03_carry", 8.2), ("p04_three", 12.6),
             ("p05_match", 14.7), ("p06_answer", 17.5), ("p07_prompt", 23.0), ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Socks In The Dark: How Many To Be Sure? 90% Pick Wrong! #shorts\n\n"
            "DESCRIPTION:\n"
            "10 red, 10 blue and 10 green socks. The power is out. How many must you pull to be 100% sure of a pair?\n"
            "Comment 2, 4, 11 or 21!\n\n"
            "#shorts #puzzle #logicpuzzle #brainteaser #riddle #iqtest\n\n"
            "TAGS: socks puzzle, pigeonhole principle, sock drawer riddle, logic riddle shorts, brain teaser, iq test, "
            "90 percent fail, math riddle, brainblitz\n\n"
            "PINNED COMMENT: Did you say 2, 11 or 21 - or did you get 4? Comment below!\n"
        )
    print("min socks for a sure pair:", MIN_K)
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
