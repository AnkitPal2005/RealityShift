"""Brain Blitz train_switch_01 - "WHERE WILL THE TRAIN STOP?" (13.0s, English-only).

New world: a toy-like valley seen from above. A steam train rolls towards three switches and one crossing.
  Switches: first RIGHT, second (right side) LEFT, then the two tracks cross.
  ANSWER B: a train goes straight over a crossing.   TRAP C: following the bend to the nearer station.

Timeline:
  0.0 - 6.0    the train creeps up the line from frame 0, countdown bar
  6.1 - 7.5    trap: a red line bends at the crossing to C
  7.6 - 10.4   the train runs the real route to B
  10.4 - 12.4  the fox at B jumps, confetti
  12.4 - 13.0  fade to frame 0

Usage:  python games/train_switch_01.py [--preview]
"""
import bisect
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
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

NAME = "train_switch_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.0
BEAT_NO = 59
STYLE = "phonk"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.26, 0.26), (0.20, 0.86, 0.46)
END_T, TRAP_T, GO_T, ARR_T, LOOP_T = 6.0, 6.1, 7.6, 10.4, 12.4

S1, S2, S3, X = (540, 1440), (280, 1190), (800, 1190), (540, 980)
STOPS = {"A": (140, 700), "B": (402, 700), "C": (678, 700), "D": (940, 700)}
ROOFS = {"A": (0.30, 0.55, 0.92), "B": (0.96, 0.55, 0.16), "C": (0.90, 0.26, 0.34), "D": (0.56, 0.36, 0.84)}


# ---------------------------------------------------------------- track geometry
def bez(p0, p1, p2, p3, n=60):
    out = []
    for i in range(n + 1):
        u = i / n
        v = 1 - u
        out.append(tuple(v ** 3 * a + 3 * v * v * u * b + 3 * v * u * u * c + u ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)))
    return out


def down(p, d):
    return p[0], p[1] + d


MAIN = [(540, 2300), (540, 1900), S1]
TO2 = bez(S1, down(S1, -130), down(S2, 130), S2)
TO3 = bez(S1, down(S1, -130), down(S3, 130), S3)
TO_A = bez(S2, down(S2, -170), down(STOPS["A"], 270), STOPS["A"])
TO_D = bez(S3, down(S3, -170), down(STOPS["D"], 270), STOPS["D"])
TO_C = bez(S2, down(S2, -190), down(STOPS["C"], 230), STOPS["C"])      # these two cross at x = 540
TO_B = bez(S3, down(S3, -190), down(STOPS["B"], 230), STOPS["B"])
ROUTE = MAIN + TO3[1:] + TO_B[1:]
cross = min(TO_B, key=lambda p: abs(p[0] - 540))
CROSS = (540, cross[1])
HALF_B = [p for p in TO_B if p[0] >= 540]
HALF_C = [p for p in TO_C if p[0] > 540]
WRONG = [S1] + TO3[1:] + HALF_B[1:-2] + bez(HALF_B[-3], (585, CROSS[1] - 14), (612, CROSS[1] - 60), HALF_C[10], 14) + HALF_C[11:]


class Path:
    def __init__(self, pts):
        self.p, self.s = pts, [0.0]
        for a, b in zip(pts, pts[1:]):
            self.s.append(self.s[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        self.len = self.s[-1]

    def at(self, s):
        s = max(0.0, min(self.len, s))
        i = max(1, min(len(self.s) - 1, bisect.bisect_left(self.s, s)))
        d = self.s[i] - self.s[i - 1] or 1
        u = (s - self.s[i - 1]) / d
        return tuple(a + (b - a) * u for a, b in zip(self.p[i - 1], self.p[i]))

    def upto(self, s):
        return [p for p, q in zip(self.p, self.s) if q <= s] + [self.at(s)]


R, BAD = Path(ROUTE), Path(WRONG)
S_SW = 2300 - S1[1]                                            # distance of the first switch
S0, S_WAIT, S_END = 570.0, S_SW - 75, R.len - 12


def train_s(t):
    if t < END_T:
        return S0 + (S_WAIT - 34 - S0) * t / END_T
    if t < GO_T:
        return S_WAIT - 34 + 22 * (t - END_T) / (GO_T - END_T)
    u = clamp((t - GO_T) / (ARR_T - GO_T))
    return S_WAIT - 12 + (S_END - S_WAIT + 12) * (u * u * (3 - 2 * u))


# ---------------------------------------------------------------- scenery (drawn once)
def poly(ctx, pts, w, col, a=1.0, cap=cairo.LINE_CAP_BUTT):
    ctx.new_path()
    for p in pts:
        ctx.line_to(*p)
    ctx.set_line_cap(cap)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*col, a)
    ctx.set_line_width(w)
    ctx.stroke()


def offset(pts, d):
    out = []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        out.append((p[0] - (b[1] - a[1]) / L * d, p[1] + (b[0] - a[0]) / L * d))
    return out


def ballast(ctx, pts):
    poly(ctx, [(x + 7, y + 12) for x, y in pts], 92, (0.05, 0.20, 0.08), 0.30)
    poly(ctx, pts, 88, (0.52, 0.45, 0.38))
    poly(ctx, pts, 78, (0.70, 0.63, 0.54))
    rnd, P = random.Random(len(pts)), Path(pts)
    for _ in range(int(P.len * 0.9)):
        x, y = P.at(rnd.uniform(0, P.len))
        g = rnd.uniform(0.45, 0.88)
        ctx.arc(x + rnd.uniform(-37, 37), y + rnd.uniform(-37, 37), rnd.uniform(1.5, 3.6), 0, math.tau)
        ctx.set_source_rgba(g, g * 0.93, g * 0.84, 0.7)
        ctx.fill()


def sleepers(ctx, pts):
    P = Path(pts)
    s = 10.0
    while s < P.len:
        (x, y), (x2, y2) = P.at(s), P.at(min(P.len, s + 2))
        (x0, y0) = P.at(max(0, s - 2))
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(math.atan2(y2 - y0, x2 - x0))
        box(ctx, -6, -33, 12, 66, 3, (0.45, 0.27, 0.16), edge=1.5)
        ctx.restore()
        s += 26


def rails(ctx, pts):
    for d in (-19, 19):
        q = offset(pts, d)
        poly(ctx, [(x + 3, y + 4) for x, y in q], 8, (0.10, 0.08, 0.10), 0.5)
        poly(ctx, q, 9, (0.26, 0.28, 0.34))
        poly(ctx, q, 5, (0.74, 0.79, 0.86))
        poly(ctx, [(x - 1, y - 1) for x, y in q], 1.8, (1, 1, 1), 0.9)


def cut(pts, a):
    """Branch without its first a pixels: the gap shows the switch is set the other way."""
    P = Path(pts)
    return [P.at(a)] + [p for p, s in zip(P.p, P.s) if s > a]


def tree(ctx, x, y, r, kind):
    soft(ctx, x + r * 0.5, y + r * 0.55, r * 1.25, r * 1.0, (0.02, 0.16, 0.08), 0.55)
    if kind % 3 == 0:                                          # pine from above
        for k, q in enumerate((1.0, 0.72, 0.42)):
            pts = []
            for j in range(16):
                a = j * math.tau / 16 + k * 0.2
                pts.append((x + r * q * (1.0 if j % 2 else 0.72) * math.cos(a), y - k * r * 0.10 + r * q * (1.0 if j % 2 else 0.72) * math.sin(a)))
            form(ctx, pts, (0.10 + 0.06 * k, 0.44 + 0.09 * k, 0.28 + 0.03 * k), edge=1.6, k=0.04)
    else:
        col = ((0.28, 0.62, 0.22), (0.44, 0.70, 0.24), (0.92, 0.62, 0.22))[kind % 5 % 3 if kind % 7 else 2]
        rnd = random.Random(kind)
        for j in range(8):
            a = j * math.tau / 7
            q = 0.55 if j < 7 else 0
            orb(ctx, x + r * q * math.cos(a), y + r * q * math.sin(a), r * rnd.uniform(0.46, 0.58), r * rnd.uniform(0.44, 0.54), col, edge=1.4 if j < 7 else 0, shine=0.45)


def station(ctx, k):
    x, y = STOPS[k]
    roof = ROOFS[k]
    soft(ctx, x + 18, y - 70, 130, 130, (0.02, 0.16, 0.08), 0.6)
    box(ctx, x - 104, y - 66, 208, 78, 10, (0.80, 0.76, 0.70), edge=3)          # platform
    line(ctx, [(x - 94, y + 2), (x + 94, y + 2)], 6, (1.0, 0.84, 0.20))
    box(ctx, x - 92, y - 196, 184, 146, 8, (0.98, 0.92, 0.80), edge=3)          # house front
    box(ctx, x - 26, y - 112, 52, 62, 6, (0.50, 0.30, 0.18), edge=2)
    for dx in (-62, 62):
        box(ctx, x + dx - 20, y - 112, 40, 36, 5, (0.55, 0.82, 0.98), [(x + dx - 8, y - 104, 12, 10, WHITE, 0.9)], edge=2.5)
        line(ctx, [(x + dx, y - 110), (x + dx, y - 78)], 3, (0.98, 0.95, 0.9))

    def tiles():
        for r in range(6):
            for c in range(-7, 8):
                cx, cy = x + c * 30 + (15 if r % 2 else 0), y - 228 + r * 18
                ctx.new_path()
                ctx.arc(cx, cy, 15, 0, math.pi)
                ctx.set_source_rgba(*darker(roof, 0.5), 0.7)
                ctx.set_line_width(2)
                ctx.stroke()
    form(ctx, [(x - 112, y - 126), (x - 82, y - 226), (x + 82, y - 226), (x + 112, y - 126)], roof, [(x - 50, y - 210, 60, 22, WHITE, 0.45)], tiles, 3, k=0.02)
    soft(ctx, x, y - 120, 100, 12, (0.2, 0.1, 0.1), 0.45)


_BG = []


def valley(ctx):
    g = cairo.LinearGradient(0, 380, 0, H)
    for at, c in ((0, (0.62, 0.84, 0.42)), (0.5, (0.46, 0.75, 0.34)), (1, (0.28, 0.58, 0.28))):
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    rnd = random.Random(11)
    for _ in range(90):
        soft(ctx, rnd.uniform(0, W), rnd.uniform(380, H), rnd.uniform(50, 170), rnd.uniform(24, 70), rnd.choice(((0.75, 0.92, 0.45), (0.24, 0.56, 0.26))), 0.30)
    for _ in range(1500):
        x, y = rnd.uniform(0, W), rnd.uniform(380, H)
        line(ctx, [(x, y), (x + rnd.uniform(-4, 4), y - rnd.uniform(6, 13))], 2, rnd.choice(((0.24, 0.52, 0.20), (0.72, 0.90, 0.42))), 0.55)
    for _ in range(120):
        x, y = rnd.uniform(0, W), rnd.uniform(400, H)
        c = rnd.choice(((1, 1, 1), (1, 0.85, 0.25), (1, 0.50, 0.60)))
        for k in range(5):
            orb(ctx, x + 4.5 * math.cos(k * 1.257), y + 4.5 * math.sin(k * 1.257), 3.2, 3.2, c, edge=0)
        orb(ctx, x, y, 2.6, 2.6, (1, 0.7, 0.1), edge=0)
    for x0, y0, w, h, c in ((60, 1360, 230, 210, (0.88, 0.74, 0.30)), (820, 1390, 230, 190, (0.60, 0.42, 0.26))):     # fields
        box(ctx, x0, y0, w, h, 16, c, edge=3)
        for k in range(9):
            line(ctx, [(x0 + 14, y0 + 16 + k * (h - 30) / 8), (x0 + w - 14, y0 + 16 + k * (h - 30) / 8)], 7, darker(c, 0.25), 0.6)
            for j in range(10):
                orb(ctx, x0 + 20 + j * (w - 40) / 9, y0 + 14 + k * (h - 30) / 8, 7, 6, lighter(c, 0.25) if c[0] > 0.7 else (0.34, 0.66, 0.26), edge=0)
    pond = [(540, 1090), (632, 1112), (664, 1190), (618, 1262), (540, 1286), (462, 1262), (416, 1190), (448, 1112)]                  # pond inside the loop
    form(ctx, [(540 + (x - 540) * 1.12, 1188 + (y - 1188) * 1.12) for x, y in pond], (0.86, 0.78, 0.54), edge=0)
    form(ctx, pond, (0.20, 0.62, 0.86), [(500, 1150, 90, 40, (0.8, 1, 1), 0.6), (590, 1250, 70, 30, (0.0, 0.2, 0.5), 0.4)], edge=3)
    for x, y in ((470, 1150), (616, 1210), (520, 1262)):
        orb(ctx, x, y, 17, 12, (0.36, 0.72, 0.30), edge=1.5)
    orb(ctx, 616, 1205, 7, 6, (1, 0.6, 0.75), edge=1)
    branches = [(TO_A, 0), (TO_C, 1), (TO_D, 0), (TO_B, 1), (TO2, 0), (TO3, 1), (MAIN, 1)]
    for pts, _ in branches:
        ballast(ctx, pts)
    for pts, _ in branches:
        sleepers(ctx, pts)
    for pts, on in branches:
        rails(ctx, pts if on else cut(pts, 118))
    for x, y in ((540, CROSS[1]),):                            # timber deck of the crossing
        pass
    rnd = random.Random(21)
    spots = []
    tracks = [p for pts, _ in branches for p in pts]
    tries = 0
    while len(spots) < 46 and tries < 6000:
        tries += 1
        x, y, r = rnd.uniform(0, W), rnd.uniform(790, H - 20), rnd.uniform(26, 48)
        if min(math.hypot(x - a, y - b) for a, b in tracks) < 66 + r or any(math.hypot(x - a, y - b) < (r + c) * 0.95 for a, b, c in spots):
            continue
        if (430 - r < x < 650 + r and 1080 - r < y < 1300 + r) or (40 < x < 310 and 1340 < y < 1590) or (800 < x and 1370 < y < 1600):
            continue
        if any(math.hypot(x - px, y - py) < 110 + r for px, py in PLATES) or abs(x - 540) < 80 + r and y > 1440:
            continue
        spots.append((x, y, r))
    for k, (x, y, r) in enumerate(sorted(spots, key=lambda p: p[1])):
        tree(ctx, x, y, r, k)
    for k in "ABCD":
        station(ctx, k)
    g = cairo.LinearGradient(0, 0, 0, 420)                     # sky band for the header
    g.add_color_stop_rgba(0, 0.10, 0.22, 0.46, 1)
    g.add_color_stop_rgba(0.82, 0.16, 0.38, 0.62, 1)
    g.add_color_stop_rgba(1, 0.16, 0.38, 0.62, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 420)
    ctx.fill()


PLATES = [(652, 1476), (172, 1228), (908, 1228)]               # arrow plates of the switches
TURN = [0.75, 0.75, -0.75]                                     # direction each switch is set to


def background(ctx):
    if not _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        valley(cairo.Context(s))
        _BG.append(s)
    ctx.set_source_surface(_BG[0], 0, 0)
    ctx.paint()


# ---------------------------------------------------------------- moving parts
def plate(ctx, k, t):
    x, y = PLATES[k]
    p = 0.5 + 0.5 * math.sin(t * 6 - k * 1.2)
    soft(ctx, x, y, 92 + 14 * p, 92 + 14 * p, (0.4, 1, 0.5), 0.55)
    soft(ctx, x + 8, y + 14, 66, 62, (0, 0.1, 0.05), 0.6)
    orb(ctx, x, y, 55, 55, (0.16, 0.19, 0.27), edge=3)
    orb(ctx, x, y, 45, 45, (0.12, 0.66, 0.34), edge=2)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(TURN[k])
    ctx.scale(1 + 0.07 * p, 1 + 0.07 * p)
    ctx.new_path()
    for px, py in ((0, -34), (25, -6), (10, -6), (10, 30), (-10, 30), (-10, -6), (-25, -6)):
        ctx.line_to(px, py)
    ctx.close_path()
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()


def critter(ctx, k, t, joy):
    """Passenger in front of each station: rabbit, fox, bear, panda."""
    x, y = STOPS[k][0] + (64 if k in "AB" else -64), STOPS[k][1] - 26
    col = {"A": (0.94, 0.92, 0.95), "B": (0.98, 0.52, 0.16), "C": (0.62, 0.40, 0.24), "D": (0.97, 0.97, 0.98)}[k]
    i = "ABCD".index(k)
    hop = abs(math.sin(t * 9)) * 46 * joy + 5 * abs(math.sin(t * 3 + i))
    soft(ctx, x, y + 34, 34, 10, (0, 0.05, 0.1), 0.6)
    ctx.save()
    ctx.translate(x, y - hop)
    ctx.rotate(0.05 * math.sin(t * 4 + i))
    form(ctx, [(0, 0), (-24, 12), (-22, 36), (22, 36), (24, 12)], ROOFS[k], edge=2)
    arm = -34 if joy else 16 + 12 * math.sin(t * 8 + i)        # waving
    tube(ctx, [(-20, 12), (-36, 10), (-42, arm)], 11, col)
    tube(ctx, [(20, 12), (36, 10), (42, arm if joy else 26)], 11, col)
    if k == "A":
        for s in (-1, 1):
            tube(ctx, [(s * 9, -36), (s * 14, -72)], 13, col)
            line(ctx, [(s * 10, -44), (s * 14, -68)], 5, (1, 0.65, 0.72))
    elif k == "B":
        for s in (-1, 1):
            form(ctx, [(s * 5, -38), (s * 26, -64), (s * 30, -26)], col, edge=2, k=0.04)
    else:
        for s in (-1, 1):
            orb(ctx, s * 22, -44, 11, 11, (0.12, 0.12, 0.16) if k == "D" else col)
    orb(ctx, 0, -20, 32, 28, col)
    if k == "B":
        for s in (-1, 1):
            orb(ctx, s * 13, -9, 13, 11, (1, 0.95, 0.90), edge=0)
    else:
        orb(ctx, 0, -10, 15, 11, (1, 0.95, 0.90), edge=0)
    for s in (-1, 1):
        if k == "D":
            orb(ctx, s * 13, -22, 10, 11, (0.12, 0.12, 0.16), edge=0)
        orb(ctx, s * 12, -22, 5.5, 6.5, (0.05, 0.04, 0.08) if k != "D" else (1, 1, 1), edge=0, shine=0)
        orb(ctx, s * 12 - 1.5, -24, 2, 2.2, (1, 1, 1) if k != "D" else (0.05, 0.04, 0.08), edge=0, shine=0)
    orb(ctx, 0, -14, 5, 4, (0.12, 0.06, 0.08), edge=0)
    if joy:
        orb(ctx, 0, -3, 8, 6, (0.55, 0.10, 0.14), edge=1, shine=0)
    ctx.restore()


def sign(ctx, k, t):
    x, y = STOPS[k]
    y -= 258 + 5 * abs(math.sin(t * 3.6 - "ABCD".index(k) * 0.7))
    col = RED if k == "C" and TRAP_T + 0.7 < t < GO_T else GREEN if k == "B" and t > ARR_T - 0.3 else GOLD
    soft(ctx, x + 6, y + 12, 62, 56, (0, 0.1, 0.1), 0.5)
    box(ctx, x - 48, y - 44, 96, 88, 22, col, [(x - 16, y - 28, 34, 16, WHITE, 0.8)], edge=5)
    text(ctx, k, x, y + 1, 72, INK)


def car(ctx, s, kind, t):
    """Vehicle seen from above, nose towards +x."""
    L = 132 if kind == 0 else 104
    a, b = R.at(s - L * 0.34), R.at(s + L * 0.34)
    ctx.save()
    ctx.translate((a[0] + b[0]) / 2 + 12, (a[1] + b[1]) / 2 + 18)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    ctx.rotate(ang)
    soft(ctx, 0, 0, L * 0.66, 46, (0, 0.06, 0.06), 0.75)
    ctx.restore()
    ctx.save()
    ctx.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    ctx.rotate(ang)
    h = L / 2
    if kind == 0:
        red = (0.88, 0.16, 0.18)
        form(ctx, [(h - 8, -28), (h + 18, 0), (h - 8, 28)], (0.98, 0.78, 0.22), edge=3, k=0.04)     # cow catcher
        for s_ in (-1, 1):
            for x in (-40, -8, 24):
                box(ctx, x - 11, s_ * 34 - 6, 24, 12, 5, (0.18, 0.18, 0.24), edge=2)
        box(ctx, -h, -31, L - 4, 62, 12, red, edge=3)
        box(ctx, -18, -23, h + 12, 46, 22, (0.20, 0.24, 0.34), [(14, -12, 60, 10, (0.8, 0.9, 1), 0.75)], edge=3)      # boiler
        for x in (4, 30):
            line(ctx, [(x, -22), (x, 22)], 6, (0.98, 0.78, 0.22))
        orb(ctx, 14, 0, 11, 11, (0.98, 0.78, 0.22))
        orb(ctx, 44, 0, 15, 15, (0.14, 0.14, 0.20), edge=3)
        orb(ctx, 44, 0, 8, 8, (0.03, 0.03, 0.05), edge=0, shine=0)
        box(ctx, -h - 4, -36, 52, 72, 10, red, [(-h + 14, -18, 24, 18, (1, 0.8, 0.8), 0.6)], edge=3)
        line(ctx, [(-h + 6, -24), (-h + 6, 24)], 5, (0.98, 0.78, 0.22))
        orb(ctx, h - 4, 0, 8, 10, (1, 0.97, 0.7), edge=2)
    else:
        col = ((0.20, 0.52, 0.88), (0.98, 0.70, 0.16), (0.26, 0.70, 0.40))[kind - 1]
        line(ctx, [(h - 6, 0), (h + 18, 0)], 9, (0.16, 0.16, 0.20))
        for s_ in (-1, 1):
            for x in (-28, 28):
                box(ctx, x - 11, s_ * 33 - 5, 24, 11, 5, (0.18, 0.18, 0.24), edge=2)
        box(ctx, -h, -31, L, 62, 9, col, edge=3)
        box(ctx, -h + 9, -22, L - 18, 44, 6, darker(col, 0.45), edge=2)
        rnd = random.Random(kind)
        for k in range(13):
            x, y = rnd.uniform(-h + 20, h - 20), rnd.uniform(-13, 13)
            if kind == 1:
                orb(ctx, x, y, 11, 10, (0.24, 0.22, 0.26), edge=1.5)
            elif kind == 2:
                orb(ctx, x, y, 11, 10, rnd.choice(((0.90, 0.20, 0.18), (0.55, 0.80, 0.22))), edge=1.5)
        if kind == 3:
            for j in range(3):
                tube(ctx, [(-h + 16, -13 + 13 * j), (h - 16, -13 + 13 * j)], 13, (0.68, 0.43, 0.24))
    ctx.restore()


def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def route_line(ctx, pts, col, t):
    poly(ctx, pts, 40, col, 0.28, cairo.LINE_CAP_ROUND)
    ctx.set_dash([34, 26], -t * 150)
    poly(ctx, pts, 17, INK, 0.8)
    poly(ctx, pts, 11, col)
    ctx.set_dash([])
    x, y = pts[-1]
    orb(ctx, x, y, 17, 17, col, edge=3)


CONF = [(random.Random(k).uniform(-620, 620), random.Random(k + 50).uniform(-900, -250), random.Random(k + 9).choice((GOLD, RED, GREEN, (0.3, 0.7, 1), (1, 0.5, 0.8)))) for k in range(90)]


def draw_scene(ctx, t):
    background(ctx)
    for k in range(9):                                         # glints on the pond
        a = 0.5 + 0.5 * math.sin(t * 3 + k * 2.1)
        x, y = 462 + (k * 61) % 150, 1140 + (k * 37) % 110
        line(ctx, [(x, y), (x + 13, y - 3), (x + 26, y)], 3, WHITE, 0.75 * a)
    for k in range(2):                                         # duck circling
        a = t * 0.6 + k * 0.5
        x, y = 540 + 62 * math.cos(a), 1190 + 44 * math.sin(a)
        r = 1 if k == 0 else 0.65
        orb(ctx, x, y, 17 * r, 13 * r, (1, 0.97, 0.9), a + 1.57, edge=1.5)
        orb(ctx, x - 14 * r * math.sin(a), y + 11 * r * math.cos(a), 8 * r, 8 * r, (1, 0.97, 0.9), edge=1.5)
        orb(ctx, x - 22 * r * math.sin(a), y + 18 * r * math.cos(a), 4 * r, 4 * r, (1, 0.6, 0.1), edge=1)
    arrived = t >= ARR_T - 0.15
    for k in "ABCD":
        critter(ctx, k, t, 1.0 if k == "B" and arrived else 0.0)
        sign(ctx, k, t)
    for k in range(3):
        plate(ctx, k, t)
    s = train_s(t)
    if TRAP_T <= t < GO_T:
        route_line(ctx, BAD.upto(40 + (BAD.len - 50) * ease(clamp((t - TRAP_T) / 0.75))), RED, t)
    elif t >= GO_T and t < ARR_T:
        route_line(ctx, [R.at(s + 40)] + [p for p, q in zip(R.p, R.s) if q > s + 40], GREEN, t)
    shk = 1.5 * math.sin(t * 40)
    ctx.save()
    ctx.translate(shk * 0.6, 0)
    back = [(3, 372), (2, 250), (1, 128), (0, 0)]
    for kind, d in back:
        car(ctx, s - d, kind, t)
    ctx.restore()
    for k in range(16):                                        # smoke left behind along the track
        age = (t * 1.5 + k / 16 * 1.6) % 1.6
        when = t - age / 1.5 * 1.0
        x, y = R.at(train_s(max(0, when)) + 44) if when > 0 else R.at(S0 + (when) * 60 + 44)
        q = age / 1.6
        soft(ctx, x + 12 + 80 * q + 8 * math.sin(k * 3), y - 20 - 60 * q, 12 + 46 * q, 11 + 40 * q, (1, 1, 1), 0.62 * (1 - q))
    for k in range(3):                                         # cloud shadows
        x = (k * 520 + t * 46) % 1700 - 300
        soft(ctx, x, 900 + 330 * k, 260, 120, (0, 0.10, 0.12), 0.16)

    soft(ctx, 540, 190, 640, 180, (0, 0.05, 0.15), 0.45)
    pop(ctx, "WHERE WILL IT STOP?", 540, 168, 106, GOLD, 1 + 0.025 * math.sin(t * 5), 15)
    text(ctx, "STATION A, B, C OR D?", 540, 268, 66, WHITE, stroke=INK, sw=12)
    rem = clamp(1 - t / END_T)
    rrect(ctx, 140, 326, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.22)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 326, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()
    if TRAP_T + 0.6 <= t < GO_T:
        u = ease_out_back(clamp((t - TRAP_T - 0.6) / 0.25))
        pop(ctx, "C? WRONG!", 540, 1190, 128, (1.0, 0.45, 0.40), u, 18)
        pop(ctx, "IT CAN'T TURN AT A CROSSING", 540, 1296, 66, WHITE, u, 13)
    if t >= ARR_T:
        u = ease_out_back(clamp((t - ARR_T) / 0.3))
        pop(ctx, "ANSWER: B!", 540, 1180, 150, (0.45, 1.0, 0.60), u, 20)
        pop(ctx, "WHAT DID YOU PICK?", 540, 1300, 80, WHITE, ease_out_back(clamp((t - ARR_T - 0.25) / 0.3)), 14)
        for k, (vx, vy, c) in enumerate(CONF):
            q = t - ARR_T
            ctx.save()
            ctx.translate(402 + vx * q * (1 - 0.2 * q), 560 + vy * q + 620 * q * q)
            ctx.rotate(q * 7 + k)
            ctx.scale(1, max(0.15, abs(math.cos(q * 9 + k))))
            ctx.rectangle(-11, -7, 22, 14)
            ctx.set_source_rgba(*c, clamp((2.0 - q) / 0.5))
            ctx.fill()
            ctx.restore()


_FIRST = []


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_scene(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(clamp((t - LOOP_T) / (DUR - LOOP_T - 0.04)))


def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    out = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            out[i:j] += sig[:j - i] * vol

    from beats import music_bed
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=59, breaks=[(END_T, TRAP_T + 0.5), (GO_T - 0.2, GO_T + 0.25)],
                  build=(4.0, END_T)), 0, 0.44)
    for k in range(6):
        put(tone([980 if k < 4 else 1320], 0.09, 28, 0.24), k + 0.02)

    def whistle(at, d, vol):
        tt = np.arange(int(SR * d)) / SR
        env = np.clip(tt / 0.05, 0, 1) * np.clip((d - tt) / 0.12, 0, 1)
        sig = sum(np.sin(2 * np.pi * f * tt * (1 + 0.004 * np.sin(2 * np.pi * 6 * tt))) for f in (587, 740, 880)) / 3
        put((sig + 0.25 * noise(d, 2, 3)[:len(tt)]) * env, at, vol)

    def chuff(at, vol):
        put(noise(0.12, 5, int(at * 100)) * np.exp(-np.arange(int(SR * 0.12)) / SR * 26), at, vol)

    t = 0.1
    while t < ARR_T - 0.1:                                     # chuffs follow the speed
        v = (train_s(t + 0.05) - train_s(t)) / 0.05
        chuff(t, 0.55 if v < 200 else 0.9)
        t += max(0.10, min(0.42, 46 / max(60, v) + 0.06))
    whistle(0.0, 0.45, 0.30)
    put(tone([220, 233], 0.5, 6, 0.36), TRAP_T + 0.6)
    whistle(GO_T - 0.1, 0.5, 0.42)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.6, 6, 0.30), ARR_T + j * 0.07)
    put(noise(0.7, 3, 8) * np.linspace(1, 0, int(SR * 0.7)) ** 2, ARR_T - 0.1, 0.35)
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for nm, t in (("p00_hook", 0.0), ("p01_mid", 5.0), ("p02_trap", 7.3), ("p03_run", 9.2), ("p04_ans", 11.2)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, nm + ".png"))
    draw_frame(ctx, 3.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if "--preview" in sys.argv:
        print("previews in", OUT, "crossing", CROSS)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
