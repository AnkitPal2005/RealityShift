"""AI Hack Guy kit: the hoodie boy, his room, the moon, the code editor. Every brush can also draw as wireframe."""
import math
import os
import random
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "BrainBlitz", "core"))
import shade as sh  # noqa: E402
from lanes import clamp, ease, ease_out_back, rrect, text  # noqa: E402,F401
from shade import darker, lighter, mix  # noqa: E402,F401

W, H = 1080, 1920
CYAN, WHITE, GOLD, INK = (0.25, 0.95, 1.0), (1, 1, 1), (1.0, 0.84, 0.2), (0.05, 0.05, 0.10)
HOODIE = {"chotu": (0.62, 0.20, 0.20), "blue": (0.20, 0.42, 0.92), "red": (0.92, 0.22, 0.26), "green": (0.14, 0.72, 0.40), "orange": (1.0, 0.54, 0.10), "violet": (0.60, 0.34, 0.90),
          "teal": (0.18, 0.50, 0.60), "kurta": (0.93, 0.91, 0.85), "mustard": (0.86, 0.64, 0.18), "olive": (0.40, 0.48, 0.26), "pink": (0.92, 0.46, 0.62), "suit": (0.14, 0.16, 0.26)}
SKIN, HAIR = (0.87, 0.63, 0.46), (0.13, 0.09, 0.11)
GIRL_SKIN, GIRL_HAIR = (0.95, 0.73, 0.56), (0.28, 0.13, 0.10)
CHOTU_SKIN, CHOTU_HAIR = (0.76, 0.52, 0.36), (0.07, 0.05, 0.05)
LOOKS = {"girl": (GIRL_SKIN, GIRL_HAIR), "chotu": (CHOTU_SKIN, CHOTU_HAIR), "man": ((0.84, 0.60, 0.44), (0.10, 0.07, 0.06)),
         "uncle": ((0.70, 0.47, 0.33), (0.66, 0.66, 0.68)), "man2": ((0.62, 0.42, 0.29), (0.06, 0.05, 0.05)),
         "suit": ((0.88, 0.66, 0.50), (0.12, 0.08, 0.05))}
SHIRT = ("chotu", "man", "man2", "uncle", "suit")                               # townsfolk in shirts: no glasses, no headphones
PANTS = {"chotu": (0.46, 0.38, 0.27), "man": (0.16, 0.18, 0.24), "uncle": (0.90, 0.88, 0.82), "man2": (0.30, 0.30, 0.36), "suit": (0.14, 0.16, 0.26)}
WIRE = [False]                                                 # True: draw the real control points instead of paint


def _dots(ctx, pts):
    for x, y in pts:
        ctx.rectangle(x - 3.6, y - 3.6, 7.2, 7.2)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()


def _wire(ctx, pts):
    sh.smooth(ctx, pts)
    ctx.set_source_rgba(*CYAN, 0.13)
    ctx.fill_preserve()
    ctx.set_source_rgba(*CYAN, 0.95)
    ctx.set_line_width(2.4)
    ctx.stroke()
    _dots(ctx, pts)


def F(ctx, pts, col, *a, **k):
    _wire(ctx, pts) if WIRE[0] else sh.form(ctx, pts, col, *a, **k)


def T(ctx, pts, w, col, edge=2.0):
    if not WIRE[0]:
        return sh.tube(ctx, pts, w, col, edge)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, al in ((w, 0.16), (2.2, 0.9)):
        sh.smooth(ctx, pts, closed=False)
        ctx.set_source_rgba(*CYAN, al)
        ctx.set_line_width(lw)
        ctx.stroke()
    _dots(ctx, pts)


def O(ctx, x, y, rx, ry, col, **k):
    if WIRE[0]:
        _wire(ctx, [(x + rx * math.cos(a * math.tau / 8), y + ry * math.sin(a * math.tau / 8)) for a in range(8)])
    else:
        sh.orb(ctx, x, y, rx, ry, col, **k)


def L(ctx, pts, w, col, a=1.0):
    sh.line(ctx, pts, 2.2 if WIRE[0] else w, CYAN if WIRE[0] else col, a)


def S(ctx, *a):
    if not WIRE[0]:
        sh.soft(ctx, *a)


# ---------------------------------------------------------------- the boy (origin = centre of the head)
def hand(ctx, x, y, ang, kind, side):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(side, 1)
    if kind == "open":
        for dx, a, ln in ((-21, -0.34, 46), (-7, -0.10, 55), (8, 0.10, 53), (22, 0.32, 43)):
            T(ctx, [(dx, -24), (dx + math.sin(a) * ln * 0.5, -24 - ln * 0.55), (dx + math.sin(a) * ln, -24 - ln)], 17, SKIN)
        T(ctx, [(-22, 2), (-44, -12), (-54, -32)], 18, SKIN)
        O(ctx, 0, -8, 32, 34, SKIN)
        S(ctx, -4, 2, 18, 20, (0.96, 0.52, 0.42), 0.35)
        L(ctx, [(-18, -14), (-2, -6), (18, -16)], 2, darker(SKIN, 0.35), 0.5)
    elif kind == "point":
        T(ctx, [(-12, -20), (-14, -52), (-15, -82)], 19, SKIN)
        O(ctx, 2, -8, 32, 32, SKIN)
        for j in range(3):
            O(ctx, 2 + 14 * j, -24 + 5 * j, 11, 14, SKIN, edge=1.6)
        T(ctx, [(-24, 4), (-10, -8), (12, -4)], 17, SKIN)
    else:
        for dx, ln in ((-16, 34), (-4, 40), (8, 38), (19, 30)):
            T(ctx, [(dx, -18), (dx + 2, -22 - ln * 0.6), (dx - 2, -22 - ln)], 16, SKIN)
        O(ctx, 0, -6, 29, 31, SKIN)
        T(ctx, [(-20, -2), (-30, -22), (-26, -42)], 17, SKIN)
    ctx.restore()


ARMS = {"down": ((214, 400), (196, 545), math.pi * 0.98, "relax"), "wave": ((286, 372), (300, 190), 0.12, "open"),
        "point": ((282, 356), (262, 150), -0.12, "point"), "show": ((262, 392), (352, 262), 0.55, "open"),
        "cup": ((270, 400), (182, 226), -0.75, "relax"),
        "hang": ((238, 70), (196, -160), -0.05, "relax"), "lift": ((268, 120), (250, -190), 0.0, "open"),
        "push": ((270, 250), (262, 30), 0.0, "open"), "up": ((280, 260), (286, 20), 0.0, "relax")}


def arm(ctx, side, pose, col, t, swing=0.0):
    (ex, ey), (wx, wy), a, kind = ARMS[pose]
    q = math.sin(t * 9) * swing
    wx, wy, a = wx + 34 * q, wy + 8 * abs(q), a + 0.28 * q
    S(ctx, side * (ex - 30), ey - 60, 70, 150, (0, 0, 0.1), 0.25)
    T(ctx, [(side * 152, 232), (side * (ex * 0.6 + 152 * 0.4 + 14), (232 + ey) / 2), (side * ex, ey), (side * (ex + wx) / 2, (ey + wy) / 2), (side * wx, wy)], 84, col)
    d = math.atan2(wy - ey, wx - ex)
    cx, cy = math.cos(d), math.sin(d)
    T(ctx, [(side * (wx - 10 * cx), wy - 10 * cy), (side * (wx + 12 * cx), wy + 12 * cy)], 66, darker(col, 0.25))
    hand(ctx, side * (wx + 42 * cx), wy + 42 * cy, side * a, kind, side)


def girl_top(ctx):
    """Fringe, side locks and earrings."""
    for s in (-1, 1):
        F(ctx, [(s * 60, -112), (s * 104, -60), (s * 112, 20), (s * 120, 110), (s * 106, 176), (s * 88, 120), (s * 92, 40), (s * 84, -30)], HAIR, [(s * 102, 10, 12, 70, (0.62, 0.36, 0.28), 0.7)], edge=2.4)
        O(ctx, s * 90, 58, 8, 11, (1, 0.82, 0.25), edge=1.6)
    F(ctx, [(-100, -22), (-112, -80), (-84, -136), (-30, -160), (36, -160), (88, -134), (112, -78), (100, -22), (78, -62), (34, -96), (-14, -104), (-44, -70), (-78, -42)], HAIR,
      [(-40, -126, 60, 18, (0.68, 0.42, 0.34), 0.8), (54, -124, 36, 14, (0.68, 0.42, 0.34), 0.6)], edge=2.5)
    for x1, y1, x2, y2 in ((-12, -106, -70, -64), (-4, -112, -88, -90), (0, -108, 66, -78), (6, -114, 92, -100)):
        L(ctx, [(x1, y1), ((x1 + x2) / 2, (y1 + y2) / 2 - 14), (x2, y2)], 3, (0.52, 0.29, 0.22), 0.7)


def head(ctx, t, mood, talk, look, helmet, who="guy"):
    for s in (-1, 1):
        O(ctx, s * 92, 14, 17, 25, SKIN)
    F(ctx, [(-88, -40), (-91, 10), (-80, 54), (-48, 92), (-16, 107), (16, 107), (48, 92), (80, 54), (91, 10), (88, -40), (58, -100), (-58, -100)], SKIN,
      [(-34, -30, 60, 46, (1, 0.90, 0.76), 0.45), (-52, 44, 28, 20, (0.98, 0.42, 0.36), 0.35), (52, 44, 28, 20, (0.98, 0.42, 0.36), 0.35),
       (84, 20, 30, 80, (0.50, 0.24, 0.22), 0.4), (0, 100, 50, 18, (0.5, 0.24, 0.2), 0.35)], edge=2.6)
    if who in ("chotu", "uncle", "man2"):                      # stubble / beard
        S(ctx, 0, 78, 74, 34, (0.22, 0.13, 0.10), 0.45)
        S(ctx, -58, 50, 26, 40, (0.22, 0.13, 0.10), 0.25)
        S(ctx, 58, 50, 26, 40, (0.22, 0.13, 0.10), 0.25)
    up = {"happy": 4, "wow": 15, "sus": 2, "scared": 12}[mood]
    blink = (t * 0.37 + 0.2) % 1 > 0.955
    for s in (-1, 1):
        x = s * 37
        if blink:
            L(ctx, [(x - 20, 8), (x, 15), (x + 20, 8)], 5, INK)
        else:
            ry = 30 if mood in ("wow", "scared") else 25
            O(ctx, x, 6, 22, ry, (0.97, 0.98, 1), edge=2, shine=0.9)
            lx, ly = x + look[0] * 7, 7 + look[1] * 8
            O(ctx, lx, ly, 13, 14, (0.40, 0.22, 0.10), edge=1.5, shine=0.3)
            O(ctx, lx, ly, 7, 8, (0.03, 0.02, 0.05), edge=0, shine=0)
            O(ctx, lx - 5, ly - 6, 4.2, 4.6, WHITE, edge=0, shine=0)
            L(ctx, [(x - 23, 0), (x - 12, 7 - ry), (x + 12, 7 - ry), (x + 23, 0)], 5, INK)
        if mood == "scared":                                   # inner ends of the brows go up
            L(ctx, [(s * 12, -58), (s * 34, -54), (s * 62, -36)], 6.5 if who == "girl" else 10, HAIR)
        else:
            L(ctx, [(s * 14, -38 - up), (s * 36, -48 - up - (8 if mood == "sus" and s > 0 else 0)), (s * 60, -38 - up)], 6.5 if who == "girl" else 10, HAIR)
        if who == "girl":
            L(ctx, [(x + s * 20, -2), (x + s * 28, -9), (x + s * 33, -18)], 4.5, INK)
            S(ctx, x + s * 18, 36, 20, 12, (1, 0.40, 0.45), 0.45)
            continue
        if who in SHIRT:
            continue
        ctx.new_path()                                         # glasses
        rrect(ctx, x - 33, -27, 66, 64, 24)
        ctx.set_source_rgba(0.7, 0.9, 1, 0.10)
        ctx.fill_preserve()
        ctx.set_source_rgb(*(CYAN if WIRE[0] else (0.10, 0.10, 0.17)))
        ctx.set_line_width(2.4 if WIRE[0] else 6)
        ctx.stroke()
        L(ctx, [(x - 22, -12), (x - 12, -20)], 4, WHITE, 0.8)
    if who == "guy":
        L(ctx, [(-5, 2), (0, -2), (5, 2)], 6, (0.10, 0.10, 0.17))
    S(ctx, 5, 34, 13, 17, (0.55, 0.26, 0.20), 0.45)
    L(ctx, [(-8, 41), (0, 46), (9, 41)], 3, darker(SKIN, 0.45))
    if who in ("chotu", "uncle", "man2"):                      # moustache
        F(ctx, [(-34, 56), (-16, 47), (0, 51), (16, 47), (34, 56), (16, 54), (0, 57), (-16, 54)], HAIR, edge=1.5, k=0.12)
    if talk > 0.06:
        h, w = 5 + 21 * talk, 27 - 6 * talk
        F(ctx, [(-w, 62), (0, 58), (w, 62), (w * 0.7, 62 + h), (0, 65 + h * 1.15), (-w * 0.7, 62 + h)], (0.38, 0.07, 0.10), [(0, 66 + h, 17, 9, (0.95, 0.42, 0.42), 0.9)], edge=2.5)
        L(ctx, [(-w * 0.6, 63), (0, 62), (w * 0.6, 63)], 6, WHITE)
    elif mood == "wow":
        O(ctx, 0, 72, 12, 14, (0.38, 0.07, 0.10), shine=0)
    elif mood == "scared":                                     # clenched, trembling teeth
        j = 1.5 * math.sin(t * 40)
        F(ctx, [(-30, 74 + j), (-16, 62), (0, 65), (16, 62), (30, 74 + j), (16, 82), (0, 79), (-16, 82)], (0.98, 0.98, 1), edge=3, k=0.12)
        L(ctx, [(-24, 73), (0, 71), (24, 73)], 2.5, (0.35, 0.2, 0.25))
    elif mood == "sus":
        L(ctx, [(-20, 70), (4, 70), (22, 64)], 5, (0.45, 0.14, 0.14))
    else:
        F(ctx, [(-32, 58), (0, 66), (32, 58), (20, 80), (0, 87), (-20, 80)], (0.40, 0.08, 0.10), [(0, 84, 16, 8, (0.95, 0.42, 0.42), 0.8)], edge=2.5, k=0.12)
        L(ctx, [(-21, 65), (0, 71), (21, 65)], 7, WHITE)
    if who == "girl":
        return girl_top(ctx)
    F(ctx, [(-96, -8), (-104, -62), (-88, -122), (-40, -156), (24, -166), (84, -142), (108, -84), (97, -8), (84, -50), (62, -76), (20, -66), (-30, -80), (-66, -62), (-84, -40)], HAIR,
      [(-30, -128, 60, 20, (0.45, 0.40, 0.60), 0.8), (40, -138, 40, 14, (0.45, 0.40, 0.60), 0.5)], edge=2.5, k=0.17)
    for x0, y0, x1, y1 in ((-60, -84, -20, -140), (-22, -86, 24, -148), (22, -76, 62, -136), (58, -80, 90, -112)):
        L(ctx, [(x0, y0), ((x0 + x1) / 2 - 8, (y0 + y1) / 2 - 8), (x1, y1)], 3, (0.36, 0.31, 0.46), 0.7)
    if who == "suit":                                          # gelled quiff
        F(ctx, [(-90, -90), (-60, -150), (10, -178), (80, -160), (104, -112), (60, -128), (0, -136), (-50, -118)], HAIR,
          [(10, -160, 60, 12, (0.6, 0.5, 0.45), 0.9)], edge=2, k=0.15)
        L(ctx, [(-40, -140), (20, -164), (76, -150)], 4, (0.75, 0.65, 0.55), 0.8)
    if who == "chotu":                                         # messy tufts on top
        for x0, a in ((-50, -0.5), (-10, -0.15), (30, 0.2), (66, 0.5)):
            F(ctx, [(x0 - 22, -130), (x0 + 60 * math.sin(a), -186 + 10 * abs(a)), (x0 + 24, -132)], HAIR, edge=2, k=0.1)
    if not helmet and who == "guy":                            # headphones
        T(ctx, [(-106, 2), (-120, -84), (-70, -164), (0, -186), (70, -164), (120, -84), (106, 2)], 17, (0.90, 0.92, 0.97))
        for s in (-1, 1):
            F(ctx, [(s * 88, -30), (s * 112, -38), (s * 132, -18), (s * 134, 24), (s * 114, 46), (s * 90, 38)], (0.16, 0.17, 0.26), edge=2.5)
            O(ctx, s * 120, 4, 10, 22, CYAN, edge=1.5)
            S(ctx, s * 122, 4, 34, 44, CYAN, 0.35)


def guy(ctx, x, y, s, t, hoodie="blue", left="down", right="down", mood="happy", talk=0.0, look=(0, 0), tilt=0.0, helmet=False, legs=False, swing=0.0, kick=0.0, who="guy"):
    global SKIN, HAIR
    if who in LOOKS and (SKIN, HAIR) != LOOKS[who]:          # same body, own skin and hair
        old = SKIN, HAIR
        SKIN, HAIR = LOOKS[who]
        try:
            return guy(ctx, x, y, s, t, hoodie, left, right, mood, talk, look, tilt, helmet, legs, swing, kick, who)
        finally:
            SKIN, HAIR = old
    col = HOODIE[hoodie]
    br = 3 * math.sin(t * 2.6)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if who == "girl":                                          # long hair behind the shoulders
        F(ctx, [(0, -158), (96, -126), (138, -20), (150, 130), (172, 270), (120, 350), (0, 300), (-120, 350), (-172, 270), (-150, 130), (-138, -20), (-96, -126)], darker(HAIR, 0.15), [(-130, 120, 30, 150, (0.60, 0.34, 0.26), 0.5)], edge=3)
    if legs:
        for d in (-1, 1):
            k = kick * d
            T(ctx, [(d * 74, 560), (d * 84 + 20 * k, 740 - 30 * abs(k)), (d * 84 - 24 * k, 940 - 50 * abs(k))], 112, PANTS.get(who, (0.20, 0.23, 0.40)))
            fx, fy = d * 92 - 26 * k, 990 - 54 * abs(k)
            if who in ("chotu", "uncle"):                      # chappal
                O(ctx, fx, fy + 10, 46, 26, SKIN, edge=2)
                F(ctx, [(fx - 64, fy + 22), (fx + 64, fy + 22), (fx + 60, fy + 40), (fx - 60, fy + 40)], (0.40, 0.24, 0.14), edge=2, k=0.05)
                L(ctx, [(fx - 30, fy + 20), (fx, fy - 6), (fx + 30, fy + 20)], 10, (0.40, 0.24, 0.14))
            else:
                shoe = (0.08, 0.06, 0.06) if who == "suit" else (0.94, 0.95, 0.98)
                F(ctx, [(fx - 54, fy - 34), (fx + 36, fy - 36), (fx + 60, fy + 12), (fx + 58, fy + 34), (fx - 58, fy + 34), (fx - 62, fy)], shoe, edge=3)
                if who != "suit":
                    L(ctx, [(fx - 56, fy + 26), (fx + 56, fy + 26)], 9, col)
    if who not in SHIRT:                                       # hood behind the neck
        F(ctx, [(-132, 168), (-140, 98), (-88, 56), (88, 56), (140, 98), (132, 168), (0, 220)], darker(col, 0.35), [(0, 120, 100, 60, (0, 0, 0.08), 0.6)], edge=3)
    for d, p in ((-1, left), (1, right)):
        if p == "down":
            arm(ctx, d, p, col, t)
    torso = [(-74, 146), (-148, 168), (-190, 226 + br), (-180, 400), (-172, 572), (0, 584), (172, 572), (180, 400), (190, 226 + br), (148, 168), (74, 146)]
    F(ctx, torso, col,
      [(-90, 250, 90, 120, lighter(col, 0.6), 0.35), (150, 430, 80, 190, (0, 0, 0.1), 0.35), (0, 200, 90, 40, (0, 0, 0.1), 0.4)], edge=3)
    if who in SHIRT:
        if who == "chotu" and not WIRE[0]:                     # checked shirt
            ctx.save()
            sh.smooth(ctx, torso)
            ctx.clip()
            for k in range(-5, 6):
                for a, w in ((0.30, 14), (0.18, 5)):
                    ctx.rectangle(k * 70 - w / 2 + (0 if w > 6 else 22), 120, w, 480)
                    ctx.rectangle(-200, 180 + (k + 5) * 70 - w / 2 + (0 if w > 6 else 22), 400, w)
                    ctx.set_source_rgba(1, 0.92, 0.80, a)
                    ctx.fill()
            ctx.restore()
        F(ctx, [(-38, 70), (38, 70), (46, 150), (22, 196), (0, 206), (-22, 196), (-46, 150)], SKIN, [(0, 104, 60, 28, (0.48, 0.22, 0.18), 0.75)], edge=2)
        for d in ((-1, 1) if who != "suit" else ()):            # shirt collar
            F(ctx, [(d * 30, 118), (d * 92, 128), (d * 74, 214), (d * 10, 184)], lighter(col, 0.18), edge=2.4, k=0.05)
        if who == "suit":
            F(ctx, [(-56, 130), (56, 130), (0, 330)], (0.96, 0.96, 0.98), edge=2, k=0.02)          # shirt
            F(ctx, [(-14, 150), (14, 150), (22, 300), (0, 336), (-22, 300)], (0.80, 0.12, 0.16), edge=2, k=0.05)   # tie
            O(ctx, 0, 146, 16, 12, (0.70, 0.10, 0.14), edge=1.5)
            for d in (-1, 1):                                  # lapels
                F(ctx, [(d * 58, 126), (d * 96, 134), (d * 62, 250), (d * 10, 350)], lighter(col, 0.10), edge=2.2, k=0.04)
            for y0 in (400, 470):
                O(ctx, 34, y0, 9, 9, (0.80, 0.70, 0.40), edge=1.5)
        else:
            for y0 in (250, 330, 410, 490):
                O(ctx, 0, y0, 9, 9, (0.95, 0.90, 0.80), edge=1.5)
        if who == "chotu":
            gam = [(-30, 132), (-100, 128), (-160, 150), (-196, 210), (-204, 330), (-196, 470), (-150, 478), (-148, 330), (-140, 226), (-110, 186), (-40, 176)]
            F(ctx, gam, (0.80, 0.20, 0.18), [(-170, 300, 30, 120, (0.4, 0.05, 0.05), 0.35)], edge=2.2, k=0.12)   # gamchha on the shoulder
            if not WIRE[0]:
                ctx.save()
                sh.smooth(ctx, gam, k=0.12)
                ctx.clip()
                for y0 in range(150, 480, 46):
                    ctx.rectangle(-220, y0, 200, 9)
                    ctx.set_source_rgba(1, 0.95, 0.85, 0.75)
                    ctx.fill()
                for x0 in (-186, -160):
                    ctx.rectangle(x0, 120, 7, 380)
                    ctx.set_source_rgba(1, 0.95, 0.85, 0.55)
                    ctx.fill()
                ctx.restore()
                for k in range(6):                                 # fringe
                    L(ctx, [(-194 + 8 * k, 474), (-195 + 8 * k, 494)], 3, (0.80, 0.20, 0.18))
    else:
        F(ctx, [(-104, 452), (104, 452), (138, 560), (-138, 560)], lighter(col, 0.08), [(0, 450, 120, 24, WHITE, 0.16)], edge=2.4, k=0.04)
        F(ctx, [(-38, 70), (38, 70), (46, 150), (22, 196), (0, 206), (-22, 196), (-46, 150)], SKIN, [(0, 104, 60, 28, (0.48, 0.22, 0.18), 0.75)], edge=2)
        for d in (-1, 1):
            F(ctx, [(d * 44, 112), (d * 100, 120), (d * 122, 166), (d * 60, 226), (d * 8, 236), (d * 30, 190)], lighter(col, 0.10), edge=2.6)
            L(ctx, [(d * 36, 214), (d * 42, 270), (d * 37, 318 + 4 * math.sin(t * 4 + d))], 6, (0.95, 0.96, 1))
    if who in SHIRT:
        pass
    elif who == "guy":
        text(ctx, "</>", 0, 382, 70, CYAN if WIRE[0] else WHITE, alpha=0.95)
    else:
        F(ctx, [(0, 416), (-42, 376), (-34, 344), (-10, 344), (0, 360), (10, 344), (34, 344), (42, 376)], (1, 0.86, 0.35), edge=2)
    ctx.save()
    ctx.translate(0, 80)
    ctx.rotate(tilt + 0.018 * math.sin(t * 2.1))
    ctx.translate(0, -80 + br * 0.6)
    head(ctx, t, mood, talk, look, helmet, who)
    ctx.restore()
    if helmet:
        ctx.new_path()
        ctx.arc(0, -14, 182, 0, math.tau)
        ctx.set_source_rgba(0.6, 0.85, 1, 0.14)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.92, 0.97, 1, 0.95)
        ctx.set_line_width(7)
        ctx.stroke()
        L(ctx, [(-136, -74), (-108, -122), (-64, -154)], 13, WHITE, 0.75)
        L(ctx, [(-150, -30), (-151, -12)], 11, WHITE, 0.6)
        sh.box(ctx, -126, 132, 252, 46, 22, (0.86, 0.88, 0.94), edge=3)
    for d, p in ((-1, left), (1, right)):
        if p != "down":
            arm(ctx, d, p, col, t, swing if d > 0 else 0)
    ctx.restore()


# ---------------------------------------------------------------- places
_BG = {}


def _room(ctx):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, (0.15, 0.10, 0.30)), (0.6, (0.28, 0.16, 0.46)), (1, (0.13, 0.08, 0.24))):
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    for k in range(6):                                         # acoustic panels
        for j in range(10):
            x, y = 8 + k * 178, 10 + j * 178
            sh.box(ctx, x, y, 168, 168, 14, mix((0.22, 0.14, 0.40), (0.33, 0.19, 0.52), (k * 3 + j * 5) % 4 / 3), edge=2)
    sh.box(ctx, 60, 470, 360, 460, 16, (0.10, 0.11, 0.24), edge=6)             # window, night city
    ctx.save()
    ctx.rectangle(76, 486, 328, 428)
    ctx.clip()
    g = cairo.LinearGradient(0, 486, 0, 914)
    g.add_color_stop_rgb(0, 0.10, 0.12, 0.36)
    g.add_color_stop_rgb(1, 0.95, 0.42, 0.52)
    ctx.set_source(g)
    ctx.paint()
    sh.orb(ctx, 330, 560, 30, 30, (1, 0.95, 0.80), edge=0)
    rnd = random.Random(4)
    for k in range(9):
        x, h = 66 + k * 42, rnd.uniform(120, 290)
        sh.box(ctx, x, 914 - h, 46, h + 8, 3, (0.13, 0.12, 0.28), edge=1)
        for j in range(int(h // 24)):
            for i in range(2):
                if rnd.random() < 0.6:
                    ctx.rectangle(x + 8 + 17 * i, 922 - h + 24 * j, 9, 12)
                    ctx.set_source_rgba(1, 0.84, 0.42, 0.9)
                    ctx.fill()
    ctx.restore()
    sh.box(ctx, 235, 480, 10, 440, 3, (0.22, 0.20, 0.36), edge=1)
    for y, items in ((640, 5), (850, 4)):                      # shelves with books and toys
        rnd = random.Random(y)
        x = 700
        for k in range(items):
            w, h = rnd.uniform(26, 44), rnd.uniform(84, 130)
            sh.box(ctx, x, y - h, w, h, 4, rnd.choice(((0.95, 0.42, 0.30), (0.22, 0.70, 0.82), (0.96, 0.76, 0.24), (0.50, 0.36, 0.86))), edge=2)
            x += w + 3
        if y == 640:
            sh.orb(ctx, 966, y - 40, 40, 40, (0.20, 0.72, 0.86))
            sh.box(ctx, 940, y - 8, 52, 8, 3, (0.3, 0.3, 0.4))
        else:
            for a in (-0.7, -0.3, 0.1, 0.5):
                sh.tube(ctx, [(950, y - 46), (950 + 40 * math.sin(a), y - 90), (950 + 80 * math.sin(a), y - 122)], 15, (0.22, 0.66, 0.36))
            sh.box(ctx, 918, y - 54, 64, 54, 10, (0.95, 0.94, 0.98))
        sh.box(ctx, 680, y, 350, 18, 5, (0.46, 0.28, 0.24), edge=2.5)
    for x, c in ((26, (1.0, 0.25, 0.75)), (1054, CYAN)):       # neon strips
        sh.soft(ctx, x, 900, 300, 900, c, 0.34)
        sh.line(ctx, [(x, 250), (x, 900), (x, 1500)], 13, c)
        sh.line(ctx, [(x, 250), (x, 900), (x, 1500)], 5, WHITE)
    sh.box(ctx, -20, 1560, 1120, 400, 10, (0.36, 0.22, 0.22), edge=4)          # desk
    for k in range(7):
        sh.line(ctx, [(0, 1600 + 48 * k), (500, 1606 + 48 * k), (1080, 1598 + 48 * k)], 3, (0.22, 0.12, 0.14), 0.5)


def _moon(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgb(0, 0.02, 0.02, 0.09)
    g.add_color_stop_rgb(1, 0.14, 0.12, 0.36)
    ctx.set_source(g)
    ctx.paint()
    rnd = random.Random(7)
    for _ in range(9):
        sh.soft(ctx, rnd.uniform(0, W), rnd.uniform(200, 1000), rnd.uniform(160, 380), rnd.uniform(60, 160), rnd.choice(((0.5, 0.2, 0.7), (0.1, 0.4, 0.7))), 0.28, -0.5)
    for _ in range(260):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, 1250), rnd.uniform(0.8, 3), 0, math.tau)
        ctx.set_source_rgba(1, 1, 0.95, rnd.uniform(0.4, 1))
        ctx.fill()
    sh.soft(ctx, 830, 720, 250, 250, (0.3, 0.6, 1), 0.55)      # earth
    sh.orb(ctx, 830, 720, 138, 138, (0.16, 0.46, 0.92), edge=3)
    ctx.save()
    ctx.translate(0, 20)
    ctx.arc(830, 700, 136, 0, math.tau)
    ctx.clip()
    for pts in ([(750, 620), (800, 596), (850, 620), (836, 670), (790, 690), (756, 668)], [(836, 720), (900, 700), (944, 740), (910, 800), (866, 820), (846, 770)], [(700, 720), (744, 730), (760, 780), (724, 796)]):
        sh.form(ctx, pts, (0.30, 0.70, 0.36), edge=1)
    for x, y, w in ((800, 740, 90), (880, 650, 70), (760, 800, 60)):
        sh.soft(ctx, x, y, w, 15, WHITE, 0.9, -0.15)
    sh.soft(ctx, 940, 790, 150, 190, (0, 0, 0.12), 0.8)
    ctx.restore()
    for y0, c in ((1180, (0.46, 0.46, 0.58)), (1290, (0.66, 0.66, 0.76))):
        pts = [(-60, y0 + 60)] + [(k * 190, y0 + 34 * math.sin(k * 1.9 + y0)) for k in range(7)] + [(1160, y0 + 40), (1160, 2000), (-60, 2000)]
        sh.form(ctx, pts, c, edge=3)
    for x, y, r in ((130, 1400, 80), (900, 1430, 110), (470, 1660, 130), (860, 1740, 80), (150, 1760, 100), (690, 1330, 44)):
        sh.orb(ctx, x, y, r, r * 0.36, (0.44, 0.44, 0.56), edge=2.5, shine=0.1)
        sh.soft(ctx, x - r * 0.1, y - r * 0.08, r * 0.8, r * 0.24, (0.16, 0.16, 0.30), 0.7)
        sh.line(ctx, [(x - r * 0.9, y + r * 0.16), (x, y + r * 0.38), (x + r * 0.9, y + r * 0.14)], 5, WHITE, 0.6)


def place(ctx, name):
    if name not in _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        {"room": _room, "moon": _moon}[name](cairo.Context(s))
        _BG[name] = s
    ctx.set_source_surface(_BG[name], 0, 0)
    ctx.paint()


def desk(ctx):
    """Front of the desk, drawn over the boy so that he sits behind it."""
    place(ctx, "room") if "room" not in _BG else None
    sh.soft(ctx, 540, 1556, 700, 34, (0, 0, 0.05), 0.6)
    ctx.set_source_surface(_BG["room"], 0, 0)
    ctx.rectangle(-20, 1558, W + 40, 400)
    ctx.fill()


def blueprint(ctx, t):
    ctx.set_source_rgb(0.03, 0.06, 0.15)
    ctx.paint()
    for k in range(-1, 41):
        a, d = 0.30 if k % 4 == 0 else 0.13, k * 54 + (t * 30) % 54
        for p, q in (((k * 54, 0), (k * 54, H)), ((0, d), (W, d))):
            ctx.move_to(*p)
            ctx.line_to(*q)
            ctx.set_source_rgba(*CYAN, a)
            ctx.set_line_width(1.6)
            ctx.stroke()


# ---------------------------------------------------------------- code editor
def mono(ctx, s, x, y, size, col):
    ctx.select_font_face("Consolas", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    ctx.move_to(x, y)
    ctx.set_source_rgb(*col)
    ctx.show_text(s)
    return ctx.text_extents(s)[4]


def editor(ctx, rows, t, hot, y=250, flash=0.0):
    """rows = [(key, value)], hot = row being edited."""
    h = 92 + 70 * len(rows)
    sh.soft(ctx, 520, y + h / 2 + 20, 560, h * 0.8, (0, 0, 0.05), 0.7)
    sh.box(ctx, 70, y, 880, h, 24, (0.10, 0.11, 0.19), edge=3)
    for k, c in enumerate(((1, 0.37, 0.34), (1, 0.75, 0.20), (0.2, 0.80, 0.35))):
        sh.orb(ctx, 108 + 38 * k, y + 36, 12, 12, c, edge=1)
    mono(ctx, "reel.py", 440, y + 48, 34, (0.62, 0.66, 0.82))
    for k, (a, b) in enumerate(rows):
        yy = y + 122 + 70 * k
        if k == hot:
            rrect(ctx, 82, yy - 48, 856, 66, 12)
            ctx.set_source_rgba(*mix((0.30, 0.38, 0.75), (0.3, 1, 0.6), flash), 0.38 + 0.4 * flash)
            ctx.fill()
        mono(ctx, str(k + 1), 102, yy, 36, (0.40, 0.44, 0.60))
        x = 160 + mono(ctx, a, 160, yy, 50, (0.48, 0.82, 1.0))
        x += mono(ctx, " = ", x, yy, 50, WHITE)
        x += mono(ctx, '"' + b, x, yy, 50, (1.0, 0.80, 0.38))
        if k == hot and (t * 2.4) % 1 < 0.6:
            ctx.rectangle(x + 2, yy - 40, 5, 50)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
        mono(ctx, '"', x + (6 if k == hot else 0), yy, 50, (1.0, 0.80, 0.38))


def typed(old, new, t, at):
    """Value text: old is deleted, then new is typed, ready just before the change at time `at`."""
    q = t - at
    if q < -0.75:
        return old
    if q < -0.40:
        return old[:max(0, len(old) - int((q + 0.75) / 0.35 * (len(old) + 1)))]
    return new[:int(clamp((q + 0.40) / 0.36) * len(new))]
