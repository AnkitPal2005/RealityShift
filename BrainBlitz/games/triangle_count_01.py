"""Brain Blitz triangle_count_01 - "HOW MANY TRIANGLES?" counted in a glowing stained-glass window.

New world: a cathedral at night. Layer 1: a moonlit ribbed vault and a stone-block wall around a tall pointed
window. Layer 2: two candle-lit stone pillars with brass candle stands. Layer 3: a tiled marble floor down to the
bottom edge with big foreground candles. Candle flames flicker, coloured light rays drift down from the glass and
dust motes float in them.

The figure (lead lines of the glass): one big triangle, 2 more lines from the apex to the base (4 apex lines in all,
base split into 3), plus ONE horizontal line across all of them halfway up.
The count is computed from the line geometry (every point triple that is joined pairwise by drawn segments and is
not collinear) and asserted: 6 single slices + 4 double slices + 2 big ones = 12.
Options 1) 6  2) 9  3) 12  4) 10   -> answer 3) 12.

Timeline: 0-7 countdown | 7.3-14.5 every counted triangle is lit one by one with a counter |
          14.5-15.2 total | 15.2-20.5 answer + punch-in | 20.5-25 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/triangle_count_01.py            -> output/triangle_count_01/triangle_count_01.mp4
        python games/triangle_count_01.py --preview  -> preview stills only
"""
import itertools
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
from lanes import INK, clamp, ease, ease_out_back, text  # noqa: E402
from shade import box, darker, form, lighter, orb, soft, tube  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "triangle_count_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 77
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.84, 0.25)
RED = (0.92, 0.22, 0.26)
GREEN = (0.22, 0.82, 0.46)
STONE = (0.40, 0.38, 0.44)
LEAD = (0.10, 0.09, 0.12)

# ----------------------------------------------------------------- puzzle geometry + verified count
APEX = (540.0, 520.0)
BASE_Y, MID_Y = 1000.0, 760.0
BX = [170.0 + 740.0 * i / 3 for i in range(4)]


def x_at(a, b, y):
    return a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])


SEGS = [(APEX, (bx, BASE_Y)) for bx in BX]
SEGS.append(((BX[0], BASE_Y), (BX[3], BASE_Y)))
SEGS.append(((x_at(APEX, (BX[0], BASE_Y), MID_Y), MID_Y), (x_at(APEX, (BX[3], BASE_Y), MID_Y), MID_Y)))


def _key(p):
    return (round(p[0], 3), round(p[1], 3))


def _isect(s1, s2):
    (x1, y1), (x2, y2) = s1
    (x3, y3), (x4, y4) = s2
    d = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
    if abs(d) < 1e-9:
        return None
    u = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / d
    v = ((x3 - x1) * (y2 - y1) - (y3 - y1) * (x2 - x1)) / d
    if -1e-9 <= u <= 1 + 1e-9 and -1e-9 <= v <= 1 + 1e-9:
        return (x1 + u * (x2 - x1), y1 + u * (y2 - y1))
    return None


def _on_seg(p, s):
    (x1, y1), (x2, y2) = s
    cr = (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)
    if abs(cr) > 1e-3 * math.hypot(x2 - x1, y2 - y1):
        return False
    return (min(x1, x2) - 1e-6 <= p[0] <= max(x1, x2) + 1e-6) and (min(y1, y2) - 1e-6 <= p[1] <= max(y1, y2) + 1e-6)


_pts = {}
for s in SEGS:
    for p in s:
        _pts[_key(p)] = p
for s1, s2 in itertools.combinations(SEGS, 2):
    q = _isect(s1, s2)
    if q is not None:
        _pts[_key(q)] = q
POINTS = sorted(_pts.values(), key=lambda p: (p[1], p[0]))


def _joined(p, q):
    return any(_on_seg(p, s) and _on_seg(q, s) for s in SEGS)


TRIS = []
for a, b, c in itertools.combinations(POINTS, 3):
    area = abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2
    if area > 1.0 and _joined(a, b) and _joined(b, c) and _joined(a, c):
        TRIS.append((a, b, c))
COUNT = len(TRIS)
OPTIONS = [6, 9, 12, 10]
ANSWER = 12
assert len(POINTS) == 9, len(POINTS)
assert COUNT == ANSWER, COUNT
assert OPTIONS.count(ANSWER) == 1
ANS_IDX = OPTIONS.index(ANSWER)                         # 2 -> option "3"


def _width(tri):
    """How many base slices a triangle spans (all 12 share the apex)."""
    assert any(_key(p) == _key(APEX) for p in tri), tri
    rest = [p for p in tri if _key(p) != _key(APEX)]
    y = rest[0][1]
    assert abs(rest[1][1] - y) < 1e-6
    full = x_at(APEX, (BX[3], BASE_Y), y) - x_at(APEX, (BX[0], BASE_Y), y)
    return int(round(3 * abs(rest[0][0] - rest[1][0]) / full)), y, min(rest[0][0], rest[1][0])


GROUPS = [(1, "SINGLE SLICES"), (2, "DOUBLE SLICES"), (3, "THE BIG ONES")]
DT, GAP = 0.5, 0.4
PICK_END = 7.0
STEPS = []        # (start time, triangle, running number, group index)
LABELS = []       # (start time, label, group size)
_t = 7.3
for gi, (w, label) in enumerate(GROUPS):
    g = sorted([tr for tr in TRIS if _width(tr)[0] == w], key=lambda tr: _width(tr)[1:])
    LABELS.append((_t, label, len(g)))
    _t += GAP
    for tr in g:
        STEPS.append((_t, tr, len(STEPS) + 1, gi))
        _t += DT
assert len(STEPS) == COUNT and sum(n for _, _, n in LABELS) == COUNT
SUM_T = _t
ANS_T = SUM_T + 0.7
PROMPT_T, LOOP_T = 20.5, 25.0
SUM_TXT = " + ".join(str(n) for _, _, n in LABELS) + " = " + str(COUNT)

# window arch (two-centred pointed arch)
SPRING_Y, ARCH_R, ARCH_L, ARCH_RX = 850.0, 430.0, 120.0, 960.0
SILL_Y = 1040.0
GLASS_IN = 26.0


def arch_path(ctx, inset=0.0):
    r = ARCH_R - inset
    l, rr = ARCH_L + inset, ARCH_RX - inset
    cl, cr = ARCH_L + ARCH_R, ARCH_RX - ARCH_R           # centres of the left / right curves
    dx = 540 - cl
    peak = SPRING_Y - math.sqrt(max(0.0, r * r - dx * dx))
    ctx.new_path()
    ctx.move_to(l, SILL_Y - inset)
    ctx.line_to(l, SPRING_Y)
    a0 = math.pi
    a1 = math.atan2(peak - SPRING_Y, 540 - cl)
    ctx.arc(cl, SPRING_Y, r, a0, a1 + 2 * math.pi if a1 < 0 else a1)
    b0 = math.atan2(peak - SPRING_Y, 540 - cr)
    ctx.arc(cr, SPRING_Y, r, b0, 0.0)
    ctx.line_to(rr, SILL_Y - inset)
    ctx.close_path()


# panes between the lead lines: 3 small top triangles + 3 bottom trapezoids
M = [(x_at(APEX, (bx, BASE_Y), MID_Y), MID_Y) for bx in BX]
B = [(bx, BASE_Y) for bx in BX]
PANES = [[APEX, M[i], M[i + 1]] for i in range(3)] + [[M[i], M[i + 1], B[i + 1], B[i]] for i in range(3)]
PANE_COL = [(0.92, 0.18, 0.22), (1.0, 0.70, 0.15), (0.20, 0.72, 0.40),
            (0.22, 0.42, 0.95), (0.62, 0.28, 0.85), (0.95, 0.45, 0.15)]

rng = random.Random(7)
RONDELS = []
for _ in range(400):
    x, y = rng.uniform(140, 940), rng.uniform(430, 1020)
    if len(RONDELS) < 46 and all(math.hypot(x - a, y - b) > 62 for a, b, _ in RONDELS):
        RONDELS.append((x, y, rng.uniform(22, 30)))
MOTES = [(rng.uniform(160, 920), rng.uniform(0, 1), rng.uniform(1.5, 4.0), rng.uniform(0, 6.28), rng.uniform(25, 60))
         for _ in range(70)]
CANDLES_MID = [(205, 1150, 1.0, 1), (875, 1150, 1.0, 2), (245, 1165, 0.8, 3), (835, 1165, 0.8, 4)]
CANDLES_FRONT = [(70, 1760, 1.9, 5), (1010, 1760, 1.9, 6), (170, 1840, 1.5, 7), (910, 1840, 1.5, 8)]


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


# ----------------------------------------------------------------- painted world (static layers cached)
def paint_far(ctx):
    """Layer 1: moonlit vault + stone wall around the window."""
    g = cairo.LinearGradient(0, 0, 0, 1200)
    g.add_color_stop_rgb(0, 0.05, 0.05, 0.12)
    g.add_color_stop_rgb(0.5, 0.12, 0.11, 0.20)
    g.add_color_stop_rgb(1, 0.16, 0.13, 0.18)
    ctx.set_source(g)
    ctx.rectangle(-60, -60, W + 120, 1300)
    ctx.fill()
    # stone blocks
    r = random.Random(3)
    for row in range(26):
        y = 360 + row * 34
        off = (row % 2) * 45
        for k in range(-1, 13):
            x = -60 + k * 90 + off
            c = (0.25 + r.uniform(-0.03, 0.03), 0.23 + r.uniform(-0.03, 0.03), 0.30 + r.uniform(-0.03, 0.03))
            box(ctx, x + 2, y + 2, 86, 30, 4, c, edge=1.2)
    # ribbed vault: receding pointed arches
    for i, (span, top, wdt) in enumerate([(1300, -260, 34), (1080, -120, 28), (860, 0, 22), (660, 90, 17)]):
        col = lighter((0.26, 0.26, 0.38), 0.05 * i)
        pts = []
        for j in range(15):
            u = j / 14
            a = math.pi * u
            x = 540 - math.cos(a) * span / 2
            y = 380 - math.sin(a) ** 0.8 * (380 - top)
            pts.append((x, y))
        tube(ctx, pts, wdt, col, edge=1.5)
    # moon haze on the vault
    soft(ctx, 760, 120, 420, 260, (0.45, 0.55, 0.95), 0.18)
    soft(ctx, 540, 640, 620, 520, (0.95, 0.75, 0.45), 0.10)
    # stone window frame
    arch_path(ctx, -38)
    ctx.set_source_rgb(*darker(STONE, 0.3))
    ctx.fill()
    arch_path(ctx, -30)
    path = ctx.copy_path()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    gg = cairo.LinearGradient(100, 0, 980, 0)
    gg.add_color_stop_rgb(0, *lighter(STONE, 0.25))
    gg.add_color_stop_rgb(0.5, *STONE)
    gg.add_color_stop_rgb(1, *darker(STONE, 0.35))
    ctx.set_source(gg)
    ctx.paint()
    ctx.restore()
    # sill
    box(ctx, 70, SILL_Y - 6, 940, 40, 10, lighter(STONE, 0.1), blobs=[(300, SILL_Y, 300, 20, WHITE, 0.15)])
    # wall base + floor line
    box(ctx, -40, 1172, W + 80, 30, 6, darker(STONE, 0.2))


def paint_glass(ctx):
    """The window glass: deep blue rondel field + 6 jewel panes (no straight lines outside the figure)."""
    arch_path(ctx, 0)
    ctx.set_source_rgb(*LEAD)
    ctx.fill()
    arch_path(ctx, GLASS_IN * 0.5)
    ctx.save()
    ctx.clip()
    g = cairo.RadialGradient(540, 780, 40, 540, 780, 600)
    g.add_color_stop_rgb(0, 0.20, 0.32, 0.78)
    g.add_color_stop_rgb(1, 0.05, 0.08, 0.32)
    ctx.set_source(g)
    ctx.paint()
    for x, y, rr in RONDELS:
        ctx.new_path()
        ctx.arc(x, y, rr + 5, 0, math.tau)
        ctx.set_source_rgba(*LEAD, 0.9)
        ctx.fill()
        orb(ctx, x, y, rr, rr, (0.25, 0.45, 0.92), edge=0, shine=0.45)
    for pane, col in zip(PANES, PANE_COL):
        ctx.new_path()
        ctx.move_to(*pane[0])
        for p in pane[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        xs, ys = [p[0] for p in pane], [p[1] for p in pane]
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        ctx.save()
        ctx.clip()
        gr = cairo.LinearGradient(min(xs), min(ys), max(xs), max(ys))
        gr.add_color_stop_rgb(0, *lighter(col, 0.35))
        gr.add_color_stop_rgb(0.5, *col)
        gr.add_color_stop_rgb(1, *darker(col, 0.40))
        ctx.set_source(gr)
        ctx.paint()
        r2 = random.Random(int(cx))
        for _ in range(9):                                   # mottled glass
            soft(ctx, r2.uniform(min(xs), max(xs)), r2.uniform(min(ys), max(ys)), r2.uniform(20, 60),
                 r2.uniform(20, 60), r2.choice((lighter(col, 0.5), darker(col, 0.3))), 0.35)
        ctx.restore()
    ctx.restore()


def paint_pillars(ctx):
    """Layer 2: two stone pillars + brass candle stands (transparent surface)."""
    for x0 in (-30, 960):
        w = 150
        soft(ctx, x0 + w / 2, 1190, 140, 26, (0, 0, 0), 0.5)
        box(ctx, x0, 160, w, 1030, 18, STONE,
            blobs=[(x0 + 40, 600, 40, 500, WHITE, 0.10), (x0 + w - 20, 700, 40, 500, (0, 0, 0), 0.25)],
            inside=lambda x0=x0, w=w: _flutes(ctx, x0, w))
        box(ctx, x0 - 22, 130, w + 44, 56, 10, lighter(STONE, 0.15))
        box(ctx, x0 - 26, 1120, w + 52, 70, 10, darker(STONE, 0.1))
    for x, y, s, _ in CANDLES_MID:                      # brass stands
        if s < 1:
            continue
        tube(ctx, [(x, y + 70), (x, y + 20)], 12, (0.82, 0.60, 0.25))
        orb(ctx, x, y + 74, 34, 10, (0.75, 0.55, 0.22))
        orb(ctx, x, y + 18, 30, 8, (0.85, 0.65, 0.28))


def _flutes(ctx, x0, w):
    for k in range(1, 5):
        x = x0 + k * w / 5
        ctx.new_path()
        ctx.move_to(x, 160)
        ctx.line_to(x, 1190)
        ctx.set_source_rgba(0, 0, 0, 0.22)
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.new_path()
        ctx.move_to(x + 4, 160)
        ctx.line_to(x + 4, 1190)
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.set_line_width(2)
        ctx.stroke()


VP = (540.0, 880.0)


def paint_floor(ctx):
    """Layer 3: checker marble floor in perspective, down to the bottom edge."""
    y0 = 1200.0
    g = cairo.LinearGradient(0, y0, 0, H)
    g.add_color_stop_rgb(0, 0.18, 0.15, 0.18)
    g.add_color_stop_rgb(1, 0.08, 0.06, 0.08)
    ctx.set_source(g)
    ctx.rectangle(-60, y0, W + 120, H - y0 + 60)
    ctx.fill()
    rows = [y0 + (H + 60 - y0) * (k / 9) ** 1.7 for k in range(10)]
    cols = range(-9, 10)

    def xat(j, y):
        return VP[0] + (j - 0.5) * 170 * (y - VP[1]) / (H - VP[1])

    for ri in range(9):
        ya, yb = rows[ri], rows[ri + 1]
        for j in cols:
            dark = (ri + j) % 2 == 0
            c = (0.30, 0.26, 0.28) if dark else (0.62, 0.58, 0.55)
            pts = [(xat(j, ya), ya), (xat(j + 1, ya), ya), (xat(j + 1, yb), yb), (xat(j, yb), yb)]
            ctx.new_path()
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            ctx.close_path()
            gg = cairo.LinearGradient(pts[0][0], ya, pts[2][0], yb)
            gg.add_color_stop_rgb(0, *lighter(c, 0.15))
            gg.add_color_stop_rgb(1, *darker(c, 0.25))
            ctx.set_source(gg)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.05, 0.03, 0.05, 0.6)
            ctx.set_line_width(2)
            ctx.stroke()
    # depth darkening near the wall + vignette at the bottom corners
    soft(ctx, 540, 1200, 700, 60, (0, 0, 0), 0.45)
    soft(ctx, -60, H, 420, 520, (0, 0, 0), 0.5)
    soft(ctx, W + 60, H, 420, 520, (0, 0, 0), 0.5)


_CACHE = {}


def layer(name, fn):
    if name not in _CACHE:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 120, H + 120)
        c = cairo.Context(s)
        c.translate(60, 60)
        fn(c)
        _CACHE[name] = s
    return _CACHE[name]


def blit(ctx, name, fn, dx=0.0):
    ctx.set_source_surface(layer(name, fn), -60 + dx, -60)
    ctx.paint()


# ----------------------------------------------------------------- living parts
def flame(ctx, x, y, s, t, seed):
    fl = 1 + 0.12 * math.sin(t * 13 + seed * 3.1) + 0.07 * math.sin(t * 23.7 + seed)
    sway = 3 * s * math.sin(t * 7 + seed * 1.7)
    soft(ctx, x, y - 16 * s, 80 * s * fl, 90 * s * fl, (1.0, 0.62, 0.25), 0.30)
    h, w = 40 * s * fl, 11 * s
    pts = [(x, y + 2 * s), (x - w, y - h * 0.32), (x - w * 0.4 + sway * 0.5, y - h * 0.78), (x + sway, y - h),
           (x + w * 0.45 + sway * 0.5, y - h * 0.74), (x + w, y - h * 0.32)]
    form(ctx, pts, (1.0, 0.60, 0.12), blobs=[(x, y - h * 0.28, w * 0.65, h * 0.32, (1, 1, 0.85), 0.95)], edge=0)


def candle(ctx, x, y, s, t, seed):
    w, h = 26 * s, 80 * s
    soft(ctx, x, y + h, 40 * s, 10 * s, (0, 0, 0), 0.4)
    box(ctx, x - w / 2, y, w, h, 5 * s, (0.95, 0.90, 0.78),
        blobs=[(x - w * 0.2, y + 6 * s, w * 0.3, 16 * s, (1, 0.85, 0.55), 0.6)], edge=1.5)
    ctx.new_path()
    ctx.move_to(x, y)
    ctx.line_to(x, y - 6 * s)
    ctx.set_source_rgb(*LEAD)
    ctx.set_line_width(2.5 * s)
    ctx.stroke()
    flame(ctx, x, y - 4 * s, s, t, seed)


def glass_glow(ctx, t, dim=0.0):
    """Glass shimmer: moving light behind each pane + wall/floor glow (all add on top of the cached glass)."""
    pulse = 0.5 + 0.5 * math.sin(t * 1.3)
    soft(ctx, 540, 760, 640, 560, (0.95, 0.70, 0.45), 0.10 + 0.05 * pulse)
    arch_path(ctx, GLASS_IN * 0.5)
    ctx.save()
    ctx.clip()
    ctx.set_operator(cairo.OPERATOR_ADD)
    for i, (pane, col) in enumerate(zip(PANES, PANE_COL)):
        xs, ys = [p[0] for p in pane], [p[1] for p in pane]
        cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
        ctx.save()
        ctx.new_path()
        ctx.move_to(*pane[0])
        for p in pane[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        ctx.clip()
        a = 0.16 + 0.10 * math.sin(t * 1.7 + i * 1.3)
        soft(ctx, cx + 40 * math.sin(t * 0.8 + i), cy + 30 * math.cos(t * 0.6 + i), 120, 110, lighter(col, 0.5), a)
        ctx.restore()
    soft(ctx, 540 + 260 * math.sin(t * 0.4), 640, 260, 300, (0.25, 0.35, 0.65), 0.18)
    ctx.restore()
    if dim > 0:
        arch_path(ctx, GLASS_IN * 0.5)
        ctx.set_source_rgba(0.02, 0.02, 0.06, 0.55 * dim)
        ctx.fill()


def lead_lines(ctx):
    """The 6 puzzle segments as thick lead came with a bright gold edge."""
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (a, b) in SEGS:
        for col, lw in ((LEAD, 16), ((0.55, 0.45, 0.30), 7), ((0.95, 0.85, 0.55), 2.5)):
            ctx.new_path()
            ctx.move_to(*a)
            ctx.line_to(*b)
            ctx.set_source_rgb(*col)
            ctx.set_line_width(lw)
            ctx.stroke()
    ctx.restore()


def rays(ctx, t):
    for i, (x0, x1, col) in enumerate([(300, 120, PANE_COL[0]), (450, 360, PANE_COL[1]),
                                       (620, 700, PANE_COL[3]), (780, 980, PANE_COL[4])]):
        a = 0.07 + 0.04 * math.sin(t * 0.9 + i * 1.7)
        drift = 30 * math.sin(t * 0.35 + i)
        ctx.new_path()
        ctx.move_to(x0 - 40, 820)
        ctx.line_to(x0 + 40, 820)
        ctx.line_to(x1 + 150 + drift, H)
        ctx.line_to(x1 - 150 + drift, H)
        ctx.close_path()
        g = cairo.LinearGradient(0, 820, 0, H)
        g.add_color_stop_rgba(0, *lighter(col, 0.4), a * 1.4)
        g.add_color_stop_rgba(0.6, *col, a)
        g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g)
        ctx.fill()
        soft(ctx, x1 + drift, 1500 + i * 40, 210, 70, lighter(col, 0.3), a * 2.2)


def motes(ctx, t):
    for x, ph, r, tw, sp in MOTES:
        y = 1880 - ((ph * 1300 + t * sp) % 1300)
        xx = x + 18 * math.sin(t * 0.7 + tw)
        a = 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * 3 + tw * 5))
        soft(ctx, xx, y, r * 2.2, r * 2.2, (1.0, 0.92, 0.70), a)


# ----------------------------------------------------------------- counting highlight
def tri_path(ctx, tr):
    ctx.new_path()
    ctx.move_to(*tr[0])
    ctx.line_to(*tr[1])
    ctx.line_to(*tr[2])
    ctx.close_path()


def current_step(t):
    cur = None
    for st in STEPS:
        if st[0] <= t:
            cur = st
    return cur


def highlight(ctx, t):
    if PICK_END <= t < SUM_T:
        st = current_step(t)
        if st is None or t >= st[0] + DT:
            return
        ts, tr, n, gi = st
        u = clamp((t - ts) / 0.15)
        tri_path(ctx, tr)
        ctx.set_source_rgba(1.0, 0.88, 0.35, 0.55 * u)
        ctx.fill()
        for col, lw, a in (((1.0, 0.85, 0.3), 34, 0.35), ((1.0, 0.95, 0.6), 12, 1.0)):
            tri_path(ctx, tr)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.set_source_rgba(*col, a * u)
            ctx.set_line_width(lw)
            ctx.stroke()
        cx = sum(p[0] for p in tr) / 3
        cy = sum(p[1] for p in tr) / 3 + (12 if gi == 0 else 0)
        k = ease_out_back(clamp((t - ts) / 0.22))
        text(ctx, str(n), cx, cy, 64 * k + 1, WHITE, stroke=INK, sw=9)
    elif SUM_T <= t < PROMPT_T:
        # all 12 outlines glow together for the total / answer
        a = 0.5 + 0.3 * math.sin(t * 8)
        for ts, tr, n, gi in STEPS:
            tri_path(ctx, tr)
            ctx.set_source_rgba(1.0, 0.92, 0.5, 0.20 * a)
            ctx.set_line_width(26)
            ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0)


def counter_plaque(ctx, t):
    y = 1110
    box(ctx, 230, y - 52, 620, 104, 22, (0.34, 0.30, 0.34),
        blobs=[(400, y - 40, 260, 30, WHITE, 0.15), (700, y + 50, 260, 30, (0, 0, 0), 0.3)], edge=3)
    ctx.new_path()
    ln.rrect(ctx, 244, y - 40, 592, 80, 16)
    ctx.set_source_rgba(1.0, 0.85, 0.35, 0.6)
    ctx.set_line_width(3)
    ctx.stroke()
    if t < PICK_END:
        s, size, k = "COUNT: ?", 74, 1 + 0.04 * math.sin(t * 5)
    elif t < SUM_T:
        st = current_step(t)
        n = st[2] if st else 0
        k = 1 + (0.25 * (1 - clamp((t - st[0]) / 0.25)) if st else 0)
        s, size = "COUNT: %d" % n, 74
    elif t < ANS_T:
        s, size, k = "COUNT: %d" % COUNT, 74, 1 + 0.05 * math.sin(t * 10)
    else:
        s, size, k = "%d TRIANGLES!" % COUNT, 72, ease_out_back(clamp((t - ANS_T) / 0.35)) * (1 + 0.03 * math.sin(t * 6))
    size = fit(ctx, s, size, 560) * k
    text(ctx, s, 540, y + 2, size, GOLD, stroke=INK, sw=8)


# ----------------------------------------------------------------- UI (screen space)
CHOICE_X = [150, 403, 677, 930]
CHOICE_Y = 1380


def draw_choices(ctx, t):
    box(ctx, 24, CHOICE_Y - 140, W - 48, 270, 34, (0.30, 0.27, 0.32),
        blobs=[(300, CHOICE_Y - 120, 400, 40, WHITE, 0.12)], edge=3)
    for j, val in enumerate(OPTIONS):
        x = CHOICE_X[j]
        win = j == ANS_IDX
        stamped = ANS_T + 0.25 * j <= t < PROMPT_T
        bob = 6 * math.sin(t * 2.2 + j * 1.4)
        if win and t >= ANS_T + 0.8 and t < PROMPT_T:
            bob = -abs(math.sin((t - ANS_T) * 6)) * 16
        y = CHOICE_Y + bob
        col = PANE_COL[[3, 4, 1, 0][j]]
        if win and stamped:
            soft(ctx, x, y, 170, 170, (1.0, 0.9, 0.4), 0.7)
        ctx.new_path()
        ctx.arc(x, y, 96, 0, math.tau)
        ctx.set_source_rgb(*LEAD)
        ctx.fill()
        orb(ctx, x, y, 86, 86, col, edge=0, shine=0.55)
        soft(ctx, x - 26, y - 34, 34, 20, WHITE, 0.45)
        text(ctx, str(val), x, y + 4, 92, WHITE, stroke=INK, sw=9)
        orb(ctx, x - 74, y - 72, 30, 30, GOLD, edge=2.5)
        text(ctx, str(j + 1), x - 74, y - 70, 40, INK)
        if stamped:
            k = ease_out_back(clamp((t - ANS_T - 0.25 * j) / 0.3))
            ctx.save()
            if win:
                ctx.translate(x, y - 120)
                ctx.scale(k, k)
                pts = [(-48, 22), (-48, -22), (-24, 2), (0, -34), (24, 2), (48, -22), (48, 22)]
                ctx.new_path()
                ctx.move_to(*pts[0])
                for p in pts[1:]:
                    ctx.line_to(*p)
                ctx.close_path()
                ctx.set_source_rgb(*GOLD)
                ctx.fill_preserve()
                ctx.set_source_rgb(*INK)
                ctx.set_line_width(5)
                ctx.stroke()
            else:
                ctx.translate(x, y)
                ctx.scale(k, k)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                for s in (-1, 1):
                    for col2, lw in ((INK, 26), (RED, 15)):
                        ctx.new_path()
                        ctx.move_to(-60, -60 * s)
                        ctx.line_to(60, 60 * s)
                        ctx.set_source_rgba(*col2, 0.92)
                        ctx.set_line_width(lw)
                        ctx.stroke()
            ctx.restore()


def banner(ctx, cx, cy, w, h, col, k=1.0):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(k, k)
    soft(ctx, 0, h * 0.55, w * 0.55, h * 0.4, (0, 0, 0), 0.45)
    box(ctx, -w / 2, -h / 2, w, h, 26, col, blobs=[(-w * 0.2, -h * 0.3, w * 0.35, h * 0.3, WHITE, 0.35)], edge=4)
    ctx.restore()


def header(ctx, t):
    Y1, Y2 = 290, 398
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        s = "HOW MANY TRIANGLES?"
        banner(ctx, 500, Y1, 800, 112, GOLD, pulse)
        text(ctx, s, 500, Y1, fit(ctx, s, 80, 740) * pulse, INK)
        s2 = "ONLY 3% COUNT THEM ALL!"
        wob = 1 + 0.05 * abs(math.sin(t * 5))
        banner(ctx, 540, Y2, 760 * wob, 82, RED)
        text(ctx, s2, 540, Y2, fit(ctx, s2, 60, 700) * wob, WHITE, stroke=INK, sw=6)
        left = PICK_END - t
        cx, cy, r = 985, Y1, 58
        orb(ctx, cx, cy, r, r, (0.95, 0.95, 0.95), edge=4)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 60, INK)
    elif t < SUM_T:
        s = "LET'S COUNT THEM!"
        k = ease_out_back(clamp((t - PICK_END) / 0.35))
        banner(ctx, 540, Y1, 860 * k, 108, GOLD)
        text(ctx, s, 540, Y1, fit(ctx, s, 76, 780) * k, INK)
        lab = [lb for lb in LABELS if lb[0] <= t]
        if lab:
            lt, name, size = lab[-1]
            done = len([st for st in STEPS if st[0] <= t and st[3] == len(lab) - 1])
            s2 = "%s: %d" % (name, done)
            kk = ease_out_back(clamp((t - lt) / 0.3))
            text(ctx, s2, 540, Y2, fit(ctx, s2, 64, 900) * kk, (1.0, 0.95, 0.55), stroke=INK, sw=7)
    elif t < ANS_T:
        k = ease_out_back(clamp((t - SUM_T) / 0.3))
        banner(ctx, 540, Y1, 860 * k, 108, GOLD)
        text(ctx, "ADD THEM UP...", 540, Y1, 76 * k, INK)
        text(ctx, SUM_TXT, 540, Y2, 70 * k, WHITE, stroke=INK, sw=8)
    elif t < PROMPT_T:
        k = ease_out_back(clamp((t - ANS_T) / 0.35))
        s = "ANSWER: 3) %d TRIANGLES" % COUNT
        banner(ctx, 540, Y1, 900 * k, 112, (0.45, 0.92, 0.55))
        text(ctx, s, 540, Y1, fit(ctx, s, 76, 830) * k, INK)
        text(ctx, SUM_TXT, 540, Y2, 70, WHITE, stroke=INK, sw=8, alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back(clamp((t - PROMPT_T) / 0.35))
        pulse = 1 + 0.03 * math.sin(t * 6)
        s = "HOW MANY DID YOU GET?"
        banner(ctx, 540, Y1, 880 * k * pulse, 112, GOLD)
        text(ctx, s, 540, Y1, fit(ctx, s, 78, 800) * k * pulse, INK)
        s2 = "1, 2, 3 OR 4? COMMENT BELOW"
        text(ctx, s2, 540, Y2, fit(ctx, s2, 58, 960), (1.0, 0.95, 0.55), stroke=INK, sw=7,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=112, d=96)


# ----------------------------------------------------------------- camera + frame
def cam(t):
    """(scale, focus x, focus y). Scale never below 1, so the painted world always fills the frame."""
    if t < PICK_END:
        return 1.0 + 0.05 * ease(t / PICK_END), 540 + 40 * math.sin(t * 0.5), 760
    fx0 = 540 + 40 * math.sin(PICK_END * 0.5)
    if t < ANS_T:
        u = ease(clamp((t - PICK_END) / 0.8))
        return 1.05 + 0.03 * u, fx0 + (540 - fx0) * u, 760
    s_hi = 1.30 + 0.01 * (PROMPT_T - 0.6 - ANS_T)
    if t < PROMPT_T - 0.6:
        u = ease(clamp((t - ANS_T) / 0.4))
        return 1.08 + (1.30 + 0.01 * (t - ANS_T) - 1.08) * u, 540, 760 + (1110 - 760) * u
    u = ease(clamp((t - (PROMPT_T - 0.6)) / 0.6))
    s_end = 1.06 + 0.01 * max(0.0, t - PROMPT_T)
    return s_hi + (s_end - s_hi) * u, 540, 1110 + (760 - 1110) * u


def draw_world(ctx, t):
    s, fx, fy = cam(t)
    pan = 14 * math.sin(t * 0.35)
    ctx.save()
    ctx.translate(fx, fy)
    ctx.scale(s, s)
    ctx.translate(-fx, -fy)
    blit(ctx, "far", paint_far, -pan * 0.4)
    ctx.save()
    ctx.translate(-pan * 0.4, 0)
    blit(ctx, "glass", paint_glass)
    counting = PICK_END <= t < SUM_T
    dim = clamp((t - PICK_END) / 0.4) * (1 - clamp((t - SUM_T) / 0.4))
    glass_glow(ctx, t, dim if counting or t < SUM_T + 0.4 else 0)
    lead_lines(ctx)
    highlight(ctx, t)
    ctx.restore()
    blit(ctx, "floor", paint_floor)
    # coloured light pools on the floor
    for i, col in enumerate(PANE_COL[:4]):
        soft(ctx, 300 + i * 160, 1330 + 30 * math.sin(t * 0.5 + i), 160, 50, col, 0.16 + 0.05 * math.sin(t + i))
    rays(ctx, t)
    motes(ctx, t)
    counter_plaque(ctx, t)
    blit(ctx, "pillars", paint_pillars, pan * 0.3)
    for x, y, sc, seed in CANDLES_MID:
        candle(ctx, x + pan * 0.3, y - 60 * sc + (0 if sc >= 1 else 40), sc * 0.9, t, seed)
    for x, y, sc, seed in CANDLES_FRONT:
        candle(ctx, x + pan * 0.8, y - 80 * sc, sc, t, seed)
    ctx.restore()


def draw_raw(ctx, t):
    draw_world(ctx, t)
    draw_choices(ctx, t)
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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=21,
                    breaks=[(SUM_T, ANS_T + 0.3)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for ts, tr, num, gi in STEPS:                             # rising glass chime per counted triangle
        f = 660 * (2 ** (num / 12))
        put(tone([f, f * 1.5], 0.35, 9, 0.28), ts)
    for lt, _, _ in LABELS:
        put(tone([520, 780], 0.25, 12, 0.22), lt)
    d = 0.45                                                  # whoosh into the punch-in
    tt = np.arange(int(SR * d)) / SR
    put(ln.noise(d, 30, 5) * np.sin(np.pi * tt / d), ANS_T - 0.2, 0.5)
    for j in range(4):
        if j == ANS_IDX:
            continue
        put(tone([300, 210], 0.25, 12, 0.3), ANS_T + 0.25 * j)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.75, 5, 0.32), ANS_T + 0.1 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_count", 3.5), ("p02_small", 8.0), ("p03_small2", 10.0),
             ("p04_double", 11.5), ("p05_big", 14.0), ("p06_sum", 14.9), ("p07_answer", 17.0),
             ("p08_prompt", 22.0), ("p09_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: How Many Triangles? 90% Say 6! #shorts\n\n"
            "DESCRIPTION:\n"
            "Most people count only the small pieces — but the line across the middle hides a lot more!\n"
            "Comment 1 (6), 2 (9), 3 (12) or 4 (10)!\n\n"
            "#shorts #puzzle #trianglepuzzle #brainteaser #riddle #iqtest\n\n"
            "TAGS: how many triangles, triangle puzzle, count the triangles, brain teaser, iq test, 90 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you stop at 6 or find all 12? Comment your number below!\n"
        )
    print("triangles:", COUNT, "points:", len(POINTS), "sum:", SUM_TXT, "SUM_T %.2f ANS_T %.2f" % (SUM_T, ANS_T))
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
