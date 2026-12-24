"""Brain Blitz bus_direction_01 - "WHICH WAY IS THE BUS GOING?" (the classic kindergarten bus riddle).

New world: a rainy city street at night. Far layer: building silhouettes with lit windows under a hazy moon.
Mid layer: shopfronts with neon signs, street lamps whose glow pulses, a pavement (curb) running BEHIND the bus.
Near layer: wet asphalt road down to the bottom edge with lamp / bus reflections, puddle ripples and rain.
A shaded city bus is parked in the far lane. It looks the same at both ends and we see NO doors on our side.

Rule shown in the countdown: "IN THIS COUNTRY, CARS DRIVE ON THE RIGHT".
Logic (checked in code with a coordinate model below): bus doors open onto the pavement, which is on the bus's
RIGHT side when traffic drives on the right. The pavement is behind the bus, so the bus's right side faces away
from us and we are looking at its LEFT side. A vehicle showing us its left side is heading to OUR LEFT.
Answer: 1 LEFT.  Trap: people guess from the bus shape (or pick RIGHT because we read left-to-right).

Timeline: 0-0.5 ego hook | 0-7 countdown | 7-15.5 three solving steps (curb, x-ray doors, top-down map) |
          15.5-20.5 answer: punch-in on the front, bus drives off LEFT | 20.5-25 comment prompt, bus re-enters
          from the right and parks | 25-26.5 loop fade to frame 0.

Usage:  python games/bus_direction_01.py            -> output/bus_direction_01/bus_direction_01.mp4
        python games/bus_direction_01.py --preview  -> preview stills only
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
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "bus_direction_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 83
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.94, 0.24, 0.26)
GREEN = (0.22, 0.86, 0.46)
YEL = (1.0, 0.88, 0.25)
CYAN = (0.35, 0.85, 1.0)
BUSC = (0.12, 0.62, 0.62)          # teal bus
CREAM = (0.96, 0.92, 0.80)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 15.5, 20.5, 25.0
STEP_T = [7.5, 10.0, 12.7]
DRIVE_T = 16.6                     # bus pulls away to the left
RETURN_T = 21.6                    # bus re-enters from the right and parks again
PARK_DONE = 24.6

# ----------------------------------------------------------------- logic check (coordinate model)
# Ground plane: x = viewer's right, y = away from viewer (into the scene), z = up. The viewer stands in the road at
# y << 0 looking along +y. The pavement (curb) is behind the bus: direction +y.
CURB_DIR = (0, 1)
VIEW_DIR = (0, -1)                 # from the bus towards the viewer


def right_normal(h):
    """Right-hand side of a vehicle heading h on the ground with z up: h x z = (hy, -hx)."""
    return (h[1], -h[0])


DRIVE_SIDE = "RIGHT"               # traffic keeps right -> the curb is on each vehicle's right -> doors on the right
_cands = {"LEFT": (-1, 0), "RIGHT": (1, 0)}
_ok = []
for name, h in _cands.items():
    rn = right_normal(h)
    door_side = rn if DRIVE_SIDE == "RIGHT" else (-rn[0], -rn[1])
    doors_face_curb = door_side == CURB_DIR
    doors_hidden = door_side != VIEW_DIR          # we must not see the doors
    if doors_face_curb and doors_hidden:
        _ok.append(name)
assert _ok == ["LEFT"], _ok
ANSWER = _ok[0]
ANSWER_NO = 1
HEAD = _cands[ANSWER]
assert right_normal(HEAD) == CURB_DIR and (-right_normal(HEAD)[0], -right_normal(HEAD)[1]) == VIEW_DIR
FRONT_SIGN = HEAD[0]               # -1: the front of the bus is its left end on screen

# ----------------------------------------------------------------- layout
GROUND = 905                       # wheel bottoms (far lane)
CURB_Y = 846                       # curb edge (pavement ends, road starts)
PAVE_TOP = 760
BUS_X = 540
BUS_L = 840
BODY_H = 300

RNG = random.Random(7)
BUILDINGS = []
x = -120
while x < 1240:
    w = RNG.randint(110, 190)
    hgt = RNG.randint(260, 620)
    BUILDINGS.append((x, w, hgt, RNG.random()))
    x += w + RNG.randint(-20, 10)
RAIN = [(RNG.uniform(-200, 1280), RNG.uniform(0, 1), RNG.uniform(0.8, 1.6), RNG.choice((0, 0, 1))) for _ in range(220)]
PUDDLES = [(170, 1560, 160, 34), (820, 1500, 190, 38), (520, 1760, 230, 46), (930, 1820, 140, 30),
           (120, 1840, 120, 26), (420, 1290, 120, 22)]
DROPS = [(RNG.randrange(len(PUDDLES)), RNG.uniform(0, 1.3), RNG.uniform(-0.6, 0.6), RNG.uniform(-0.5, 0.5))
         for _ in range(26)]
LAMPS = [70, 540, 1010]
SHOPS = [(-40, 300, (0.55, 0.20, 0.30), "CAFE", (1.0, 0.45, 0.65)),
         (260, 280, (0.20, 0.28, 0.48), "BOOKS", (0.45, 0.85, 1.0)),
         (540, 280, (0.30, 0.22, 0.16), "PIZZA", (1.0, 0.75, 0.30)),
         (820, 300, (0.18, 0.36, 0.30), "OPEN", (0.45, 1.0, 0.55))]


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


def pop(ctx, s, x, y, size, col, u, sw=12, alpha=1.0):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw, alpha=alpha)
    ctx.restore()


# ----------------------------------------------------------------- bus position / state
def bus_x(t):
    if t < DRIVE_T:
        return BUS_X
    if t < RETURN_T:
        u = t - DRIVE_T
        return BUS_X - 260 * u * u                     # accelerates off to the left
    if t < PARK_DONE:
        u = clamp((t - RETURN_T) / (PARK_DONE - RETURN_T))
        return BUS_X + 1300 * (1 - u) ** 2             # glides in from the right, slowing down
    return BUS_X


def bus_moving(t):
    return DRIVE_T <= t < PARK_DONE


# ----------------------------------------------------------------- far layer: sky + skyline
def sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, PAVE_TOP)
    g.add_color_stop_rgb(0, 0.05, 0.06, 0.16)
    g.add_color_stop_rgb(0.6, 0.14, 0.12, 0.28)
    g.add_color_stop_rgb(1, 0.32, 0.20, 0.34)
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, PAVE_TOP + 260)
    ctx.fill()
    # hazy moon behind rain clouds
    soft(ctx, 820, 250, 260, 220, (0.75, 0.70, 0.95), 0.25)
    orb(ctx, 820, 250, 62, 62, (0.92, 0.90, 0.98), edge=0, shine=0.4)
    for k in range(4):                                  # drifting clouds
        cx = (k * 330 + t * 14) % 1500 - 200
        soft(ctx, cx, 170 + 60 * (k % 2), 300, 70, (0.30, 0.28, 0.45), 0.5)


def skyline(ctx, t):
    for i, (bx, bw, bh, r) in enumerate(BUILDINGS):
        top = PAVE_TOP - bh
        col = (0.10 + 0.05 * r, 0.10 + 0.03 * r, 0.20 + 0.05 * r)

        def win(bx=bx, bw=bw, top=top, i=i, r=r):
            for wy in range(int(top + 30), PAVE_TOP - 10, 46):
                for wx in range(int(bx + 16), int(bx + bw - 22), 34):
                    seed = (wx * 31 + wy * 17 + i) % 97
                    if seed % 3 == 0:
                        continue
                    flick = 0.75 + 0.25 * math.sin(t * (1.5 + seed % 5) + seed)
                    c = (1.0, 0.80, 0.42) if seed % 4 else (0.70, 0.85, 1.0)
                    ctx.rectangle(wx, wy, 16, 22)
                    ctx.set_source_rgba(*c, 0.55 * flick)
                    ctx.fill()
            soft(ctx, bx + bw * 0.3, top + 40, bw * 0.5, 60, (0.6, 0.5, 0.9), 0.18)
        box(ctx, bx, top, bw, bh + 40, 6, col, inside=win, edge=1.5)
        if r > 0.7:                                     # antenna with blinking red light
            line(ctx, [(bx + bw / 2, top), (bx + bw / 2, top - 60)], 4, (0.15, 0.13, 0.25))
            if (t + r * 3) % 1.6 < 0.8:
                soft(ctx, bx + bw / 2, top - 62, 22, 22, (1, 0.2, 0.2), 0.9)
    # mist in front of the skyline (separates depth)
    g = cairo.LinearGradient(0, PAVE_TOP - 260, 0, PAVE_TOP)
    g.add_color_stop_rgba(0, 0.35, 0.25, 0.45, 0)
    g.add_color_stop_rgba(1, 0.35, 0.25, 0.45, 0.55)
    ctx.set_source(g)
    ctx.rectangle(-200, PAVE_TOP - 260, W + 400, 262)
    ctx.fill()


# ----------------------------------------------------------------- mid layer: shops, pavement, lamps
def shops(ctx, t):
    for k, (sx, sw, col, sign, ncol) in enumerate(SHOPS):
        top = PAVE_TOP - 250

        def inside(sx=sx, sw=sw, top=top, k=k):
            # lit shop window
            g = cairo.LinearGradient(0, top + 110, 0, PAVE_TOP)
            g.add_color_stop_rgb(0, 1.0, 0.86, 0.55)
            g.add_color_stop_rgb(1, 0.80, 0.50, 0.25)
            ctx.set_source(g)
            rrect(ctx, sx + 26, top + 112, sw - 52, 128, 8)
            ctx.fill()
            for j in range(3):                          # shelves / silhouettes
                ctx.rectangle(sx + 40 + j * (sw - 80) / 3, top + 170 + 12 * (j % 2), (sw - 80) / 3 - 14, 70)
                ctx.set_source_rgba(0.35, 0.18, 0.12, 0.55)
                ctx.fill()
            soft(ctx, sx + sw * 0.35, top + 130, sw * 0.4, 30, (1, 1, 1), 0.35)
        box(ctx, sx, top, sw, 260, 4, col, inside=inside, edge=2)
        # awning stripes
        for j in range(int(sw / 40) + 1):
            c = lighter(col, 0.5) if j % 2 else darker(col, 0.2)
            ctx.rectangle(sx + j * 40, top + 76, 40, 26)
            ctx.set_source_rgb(*c)
            ctx.fill()
        # neon sign (OPEN blinks)
        on = 1.0
        if sign == "OPEN":
            on = 1.0 if (t % 1.4) < 1.0 else 0.25
        else:
            on = 0.85 + 0.15 * math.sin(t * 7 + k)
        cx = sx + sw / 2
        soft(ctx, cx, top + 40, sw * 0.45, 46, ncol, 0.45 * on)
        rrect(ctx, cx - 92, top + 12, 184, 56, 12)
        ctx.set_source_rgba(0.06, 0.05, 0.10, 0.85)
        ctx.fill()
        text(ctx, sign, cx, top + 41, 42, lighter(ncol, 0.5 * on), stroke=ncol, sw=3, alpha=0.35 + 0.65 * on)


def pavement(ctx, t, glow=0.0):
    # pavement slab with tile lines
    g = cairo.LinearGradient(0, PAVE_TOP, 0, CURB_Y)
    g.add_color_stop_rgb(0, 0.30, 0.28, 0.36)
    g.add_color_stop_rgb(1, 0.20, 0.19, 0.26)
    ctx.set_source(g)
    ctx.rectangle(-200, PAVE_TOP, W + 400, CURB_Y - PAVE_TOP)
    ctx.fill()
    for j in range(-4, 30):
        x0 = j * 70
        line(ctx, [(x0, PAVE_TOP), (x0 - 30, CURB_Y - 10)], 2, (0.14, 0.13, 0.20), 0.8)
    soft(ctx, 540, PAVE_TOP + 20, 700, 30, (1.0, 0.8, 0.5), 0.15)
    # curb stone
    box(ctx, -200, CURB_Y - 12, W + 400, 22, 4, (0.55, 0.54, 0.60), edge=1.5)
    if glow > 0:
        pulse = 0.6 + 0.4 * math.sin(t * 8)
        ctx.rectangle(-200, PAVE_TOP, W + 400, CURB_Y - PAVE_TOP + 10)
        ctx.set_source_rgba(1.0, 0.9, 0.2, 0.35 * glow * pulse)
        ctx.fill()


def lamp(ctx, x, t, k):
    base = CURB_Y - 20
    top = 360
    tube(ctx, [(x, base), (x, top + 30), (x + 6, top), (x + 60, top - 16)], 16, (0.24, 0.26, 0.32))
    box(ctx, x + 28, top - 30, 74, 26, 10, (0.30, 0.30, 0.36), edge=1.5)
    pulse = 0.82 + 0.18 * math.sin(t * 2.2 + k * 1.7)
    soft(ctx, x + 65, top + 4, 160, 120, (1.0, 0.82, 0.45), 0.42 * pulse)
    soft(ctx, x + 65, top - 2, 40, 18, (1.0, 0.97, 0.85), 0.95)
    # light cone through the rain
    g = cairo.LinearGradient(0, top, 0, CURB_Y)
    g.add_color_stop_rgba(0, 1.0, 0.85, 0.5, 0.22 * pulse)
    g.add_color_stop_rgba(1, 1.0, 0.85, 0.5, 0.0)
    ctx.set_source(g)
    ctx.move_to(x + 45, top)
    ctx.line_to(x + 85, top)
    ctx.line_to(x + 200, CURB_Y)
    ctx.line_to(x - 70, CURB_Y)
    ctx.close_path()
    ctx.fill()
    box(ctx, x - 16, base - 10, 32, 22, 6, (0.24, 0.26, 0.32), edge=1.5)


# ----------------------------------------------------------------- the bus (local: centre x=0, wheel bottom y=0)
WIN_X = [-300, -180, -60, 60, 180, 300]


def bus_local(ctx, t, lights=0.0, xray=0.0, driver=0.0, moving=False):
    L, Hb = BUS_L, BODY_H
    x0, y0 = -L / 2, -Hb - 30
    roll = (t * 9) if moving else 0.0

    def inside():
        # lower cream skirt + yellow stripe
        g = cairo.LinearGradient(0, -110, 0, -30)
        g.add_color_stop_rgb(0, *CREAM)
        g.add_color_stop_rgb(1, *darker(CREAM, 0.3))
        ctx.set_source(g)
        ctx.rectangle(x0, -125, L, 100)
        ctx.fill()
        ctx.rectangle(x0, -142, L, 16)
        ctx.set_source_rgb(*YEL)
        ctx.fill()
        # roof highlight
        soft(ctx, 0, y0 + 14, L * 0.48, 16, (1, 1, 1), 0.35)
        soft(ctx, 0, -40, L * 0.55, 26, (0, 0, 0), 0.25)
    box(ctx, x0, y0, L, Hb, 64, BUSC, inside=inside, edge=3)
    # roof unit (centred, symmetric)
    box(ctx, -170, y0 - 22, 340, 30, 12, darker(BUSC, 0.15), edge=2)
    # windows: identical, evenly spaced, both end windows the same shape
    for wx in WIN_X:
        def glass(wx=wx):
            g = cairo.LinearGradient(0, y0 + 40, 0, y0 + 150)
            g.add_color_stop_rgb(0, 1.0, 0.88, 0.60)
            g.add_color_stop_rgb(1, 0.85, 0.58, 0.32)
            ctx.set_source(g)
            ctx.paint()
            # passengers: round heads only (no facing direction)
            if wx in (-180, 60, 180):
                orb(ctx, wx + (12 if wx != 60 else -10), y0 + 120, 20, 22, (0.35, 0.22, 0.18), edge=0, shine=0.2)
                ctx.rectangle(wx - 20, y0 + 138, 60, 30)
                ctx.set_source_rgba(0.25, 0.15, 0.15, 0.8)
                ctx.fill()
            line(ctx, [(wx - 30, y0 + 140), (wx + 10, y0 + 40)], 10, (1, 1, 1), 0.28)
        box(ctx, wx - 50, y0 + 38, 100, 108, 14, (0.85, 0.60, 0.35), inside=glass, edge=3)
    for s in (-1, 1):                                   # end windows (mirror pair)
        def eglass(s=s):
            g = cairo.LinearGradient(0, y0 + 40, 0, y0 + 150)
            g.add_color_stop_rgb(0, 0.85, 0.78, 0.62)
            g.add_color_stop_rgb(1, 0.60, 0.45, 0.30)
            ctx.set_source(g)
            ctx.paint()
        box(ctx, s * (L / 2 - 66) - 32, y0 + 38, 64, 108, 14, (0.6, 0.5, 0.4), inside=eglass, edge=3)
    # driver (only on the reveal): sits in the FRONT end window, on the bus's left = our side
    if driver > 0:
        fx = FRONT_SIGN * (L / 2 - 66)
        ctx.save()
        ctx.push_group()
        orb(ctx, fx, y0 + 108, 21, 23, (0.85, 0.62, 0.45), edge=2)
        box(ctx, fx - 24, y0 + 80, 48, 14, 6, (0.15, 0.20, 0.35), edge=1.5)   # cap
        tube(ctx, [(fx - 26, y0 + 146), (fx, y0 + 132), (fx + 26, y0 + 146)], 18, (0.18, 0.28, 0.48))
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(driver)
        ctx.restore()
    # wheel arches + wheels (mirror pair)
    for s in (-1, 1):
        wx = s * 255
        ctx.new_path()
        ctx.arc(wx, -50, 66, math.pi, 2 * math.pi)
        ctx.close_path()
        ctx.set_source_rgb(0.06, 0.06, 0.09)
        ctx.fill()
        orb(ctx, wx, -50, 52, 52, (0.14, 0.14, 0.17), edge=2.5, shine=0.25)
        orb(ctx, wx, -50, 26, 26, (0.75, 0.76, 0.82), edge=2, shine=0.6)
        for j in range(5):
            a = roll * FRONT_SIGN * (-1 if t >= RETURN_T else 1) + j * math.tau / 5
            line(ctx, [(wx, -50), (wx + 20 * math.cos(a), -50 + 20 * math.sin(a))], 4, (0.35, 0.36, 0.42))
    # end lamps: identical amber markers until the reveal
    for s in (-1, 1):
        ex = s * (L / 2 - 14)
        is_front = s == FRONT_SIGN
        col = (1.0, 0.70, 0.20)
        if lights > 0:
            col = tuple(a + (b - a) * lights for a, b in zip(col, (1, 1, 0.92) if is_front else (1.0, 0.12, 0.12)))
        orb(ctx, ex, -98, 12, 18, col, edge=1.5, shine=0.7)
        if lights > 0:
            soft(ctx, ex, -98, 70, 50, col, 0.7 * lights)
    # hidden doors seen through the bus (x-ray): on the far (right) side, front door right behind the front
    if xray > 0:
        pulse = 0.75 + 0.25 * math.sin(t * 9)
        for dx in (FRONT_SIGN * (L / 2 - 150), FRONT_SIGN * -30):
            ctx.save()
            rrect(ctx, dx - 48, y0 + 30, 96, Hb - 52, 10)
            ctx.set_source_rgba(0.25, 1.0, 0.5, 0.30 * xray)
            ctx.fill_preserve()
            ctx.set_dash([16, 10], t * 30)
            ctx.set_line_width(7)
            ctx.set_source_rgba(0.35, 1.0, 0.55, xray * pulse)
            ctx.stroke()
            ctx.set_dash([])
            line(ctx, [(dx, y0 + 34), (dx, y0 + Hb - 26)], 4, (0.35, 1.0, 0.55), 0.8 * xray)
            ctx.restore()


_BUS_SURF = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1000, 520)
BS_OX, BS_OY = 500, 470          # local origin inside the bus surface


def bus_surface(t, **kw):
    c = cairo.Context(_BUS_SURF)
    c.set_operator(cairo.OPERATOR_CLEAR)
    c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    c.translate(BS_OX, BS_OY)
    bus_local(c, t, **kw)
    return _BUS_SURF


def bus_state(t):
    lights = clamp((t - STEP_T[2] - 0.6) / 0.4) if PICK_END <= t < PROMPT_T else 0.0
    if bus_moving(t):
        lights = 1.0
    xray = clamp((t - STEP_T[1] - 0.4) / 0.5) * (1 - clamp((t - ANS_T + 0.3) / 0.3)) if t >= STEP_T[1] else 0.0
    driver = clamp((t - STEP_T[2] - 0.6) / 0.4) if STEP_T[2] <= t < RETURN_T else 0.0
    return dict(lights=lights, xray=xray, driver=driver, moving=bus_moving(t))


def draw_bus(ctx, t):
    bx = bus_x(t)
    st = bus_state(t)
    surf = bus_surface(t, **st)
    bob = 2.5 * math.sin(t * 3.1) if not st["moving"] else 4 * math.sin(t * 22)    # idling engine shiver
    # shadow on the road
    soft(ctx, bx, GROUND + 4, BUS_L * 0.58, 26, (0, 0, 0), 0.6)
    # reflection on the wet road (flipped, fading)
    ctx.save()
    ctx.translate(bx - BS_OX, GROUND + BS_OY + 8)
    ctx.scale(1, -0.85)
    ctx.set_source_surface(surf, 0, 0)
    g = cairo.LinearGradient(0, BS_OY, 0, BS_OY - 360)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.42)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.mask(g)
    ctx.restore()
    # headlight beam on the road when lights are on
    if st["lights"] > 0:
        fx = bx + FRONT_SIGN * BUS_L / 2
        g = cairo.LinearGradient(fx, 0, fx + FRONT_SIGN * 420, 0)
        g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.45 * st["lights"])
        g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
        ctx.set_source(g)
        ctx.move_to(fx, GROUND - 105)
        ctx.line_to(fx + FRONT_SIGN * 440, GROUND - 40)
        ctx.line_to(fx + FRONT_SIGN * 440, GROUND + 70)
        ctx.line_to(fx, GROUND - 85)
        ctx.close_path()
        ctx.fill()
    ctx.set_source_surface(surf, bx - BS_OX, GROUND - BS_OY + bob)
    ctx.paint()
    if st["moving"]:                                    # spray behind the wheels
        back = -FRONT_SIGN if t < RETURN_T else -FRONT_SIGN
        for k in range(10):
            q = (t * 3 + k * 0.1) % 1
            soft(ctx, bx + back * (BUS_L / 2 + 40 + 160 * q), GROUND - 30 - 50 * q, 60 + 60 * q, 30 + 20 * q,
                 (0.8, 0.85, 0.95), 0.25 * (1 - q))


# ----------------------------------------------------------------- near layer: wet road, puddles, rain
def road(ctx, t):
    g = cairo.LinearGradient(0, CURB_Y, 0, H)
    g.add_color_stop_rgb(0, 0.10, 0.10, 0.15)
    g.add_color_stop_rgb(0.4, 0.13, 0.12, 0.19)
    g.add_color_stop_rgb(1, 0.07, 0.07, 0.11)
    ctx.set_source(g)
    ctx.rectangle(-200, CURB_Y, W + 400, H - CURB_Y + 200)
    ctx.fill()
    # wet streaks: reflections of the lamps and neon signs, wobbling
    for k, lx in enumerate(LAMPS):
        for j in range(12):
            y = CURB_Y + 40 + j * 70
            wob = 10 * math.sin(t * 3 + j * 1.3 + k)
            soft(ctx, lx + 70 + wob, y, 46 + j * 4, 22, (1.0, 0.80, 0.45), 0.28 * (1 - j / 12))
    for k, (sx, sw, col, sign, ncol) in enumerate(SHOPS):
        for j in range(8):
            y = CURB_Y + 60 + j * 60
            soft(ctx, sx + sw / 2 + 8 * math.sin(t * 2.5 + j + k), y, 60, 16, ncol, 0.16 * (1 - j / 8))
    # lane markings (centre dashed line in front of the bus lane), with perspective widening
    for j in range(-1, 9):
        x0 = j * 160 - 40
        box(ctx, x0, 1180, 90, 16, 6, (0.92, 0.90, 0.80), edge=0)
    soft(ctx, 540, 1188, 700, 20, (1, 1, 1), 0.04)
    # asphalt grain
    for k in range(70):
        gx = (k * 197) % W
        gy = CURB_Y + 40 + (k * 131) % (H - CURB_Y - 40)
        soft(ctx, gx, gy, 30, 6, (0.3, 0.3, 0.4), 0.12)


def puddles(ctx, t):
    for i, (px, py, rx, ry) in enumerate(PUDDLES):
        ctx.save()
        ctx.translate(px, py)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        g = cairo.LinearGradient(0, py - ry, 0, py + ry)
        g.add_color_stop_rgba(0, 0.40, 0.35, 0.55, 0.55)
        g.add_color_stop_rgba(1, 0.12, 0.12, 0.22, 0.55)
        ctx.set_source(g)
        ctx.fill()
        soft(ctx, px - rx * 0.3, py - ry * 0.3, rx * 0.5, ry * 0.4, (0.85, 0.80, 1.0), 0.25)
    for pi_, ph, ox, oy in DROPS:
        px, py, rx, ry = PUDDLES[pi_]
        q = ((t + ph) % 1.3) / 1.3
        ctx.save()
        ctx.translate(px + ox * rx, py + oy * ry)
        ctx.scale(1, 0.32)
        ctx.arc(0, 0, 8 + 60 * q, 0, math.tau)
        ctx.restore()
        ctx.set_source_rgba(0.85, 0.88, 1.0, 0.6 * (1 - q))
        ctx.set_line_width(2.5)
        ctx.stroke()


def rain(ctx, t, near=False):
    for x0, ph, sp, layer in RAIN:
        if (layer == 1) != near:
            continue
        speed = 2300 * sp if near else 1500 * sp
        y = ((ph * (H + 300) + t * speed) % (H + 300)) - 150
        x = x0 - (y + 150) * 0.18
        ln_ = 70 if near else 40
        ctx.move_to(x, y)
        ctx.line_to(x - ln_ * 0.18, y + ln_)
        ctx.set_source_rgba(0.80, 0.85, 1.0, 0.55 if near else 0.32)
        ctx.set_line_width(3.5 if near else 2)
        ctx.stroke()


# ----------------------------------------------------------------- camera
def camera(t):
    """zoom, focus x, focus y."""
    z = 1.0 + 0.05 * clamp(t / PICK_END) + 0.012 * math.sin(t * 0.9)
    fx, fy = 540 + 18 * math.sin(t * 0.35), 880
    if t >= ANS_T:
        fx_front = BUS_X + FRONT_SIGN * BUS_L * 0.32
        u_in = ease(clamp((t - ANS_T) / 0.35))
        u_out = ease(clamp((t - DRIVE_T - 0.4) / 0.9))
        k = u_in * (1 - u_out)
        z = z + 0.32 * k
        fx = fx + (fx_front - fx) * k
        fy = fy + (760 - fy) * k
    return z, fx, fy


def world(ctx, t, glow=0.0):
    z, fx, fy = camera(t)

    def cam(par):
        ctx.save()
        zz = 1 + (z - 1) * par
        ctx.translate(540, 900)
        ctx.scale(zz, zz)
        ctx.translate(-(540 + (fx - 540) * par), -(900 + (fy - 900) * par))
    cam(0.35)
    sky(ctx, t)
    skyline(ctx, t)
    ctx.restore()
    cam(0.75)
    rain(ctx, t, near=False)
    ctx.restore()
    cam(1.0)
    shops(ctx, t)
    pavement(ctx, t, glow)
    for k, lx in enumerate(LAMPS):
        lamp(ctx, lx, t, k)
    road(ctx, t)
    puddles(ctx, t)
    draw_bus(ctx, t)
    ctx.restore()
    rain(ctx, t, near=True)


# ----------------------------------------------------------------- HUD
def panel(ctx, cx, cy, w, h, col=(0.06, 0.06, 0.14), a=0.78, border=YEL):
    if a <= 0.01 or w <= 1:
        return
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 26)
    ctx.set_source_rgba(*col, a)
    ctx.fill_preserve()
    ctx.set_source_rgba(*border, min(1, a / 0.7))
    ctx.set_line_width(5)
    ctx.stroke()


def arrow(ctx, cx, cy, d, size, col):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(-d, 1)                                    # base shape points left; d=+1 -> right
    ctx.new_path()
    ctx.move_to(-size, 0)
    ctx.line_to(-size * 0.2, -size * 0.6)
    ctx.line_to(-size * 0.2, -size * 0.25)
    ctx.line_to(size, -size * 0.25)
    ctx.line_to(size, size * 0.25)
    ctx.line_to(-size * 0.2, size * 0.25)
    ctx.line_to(-size * 0.2, size * 0.6)
    ctx.close_path()
    ctx.restore()
    path = ctx.copy_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.append_path(path)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()


OPT_Y = 1320


def options(ctx, t):
    show = t < STEP_T[0] - 0.1 or t >= ANS_T
    if not show:
        return
    for j, (lab, d) in enumerate((("LEFT", -1), ("RIGHT", 1))):
        cx = 290 + 500 * j
        win = j == ANSWER_NO - 1
        k = 1.0
        if t >= ANS_T:
            k = ease_out_back(clamp((t - ANS_T - 0.15 * j) / 0.35))
        bob = 6 * math.sin(t * 3 + j * 1.5)
        col = (0.16, 0.18, 0.34)
        if t >= ANS_T and t < PROMPT_T:
            col = (0.12, 0.50, 0.28) if win else (0.38, 0.12, 0.14)
        ctx.save()
        ctx.translate(cx, OPT_Y + bob)
        ctx.scale(k, k)
        box(ctx, -210, -95, 420, 190, 34, col, edge=4)
        orb(ctx, -150, -40, 40, 40, (1.0, 0.62, 0.15) if j == 0 else (0.25, 0.60, 1.0), edge=3)
        text(ctx, str(j + 1), -150, -38, 52, WHITE, stroke=INK, sw=6)
        arrow(ctx, 20 + d * 8 * math.sin(t * 5), -38, d, 70, YEL)
        text(ctx, lab, 0, 50, 78, WHITE, stroke=INK, sw=8)
        if t >= ANS_T + 0.5 and t < PROMPT_T:
            u = ease_out_back(clamp((t - ANS_T - 0.5) / 0.3))
            if win:
                ctx.save()
                ctx.translate(150, -95)
                ctx.scale(u, u)
                orb(ctx, 0, 0, 44, 44, GREEN, edge=3)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(-20, 2)
                ctx.line_to(-5, 18)
                ctx.line_to(22, -16)
                ctx.set_source_rgb(*WHITE)
                ctx.set_line_width(10)
                ctx.stroke()
                ctx.restore()
            else:
                ctx.save()
                ctx.scale(u, u)
                for s in (-1, 1):
                    ctx.move_to(-120, -80 * s)
                    ctx.line_to(120, 80 * s)
                    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                    ctx.set_source_rgba(*INK, 0.9)
                    ctx.set_line_width(26)
                    ctx.stroke_preserve()
                    ctx.set_source_rgba(*RED, 0.95)
                    ctx.set_line_width(16)
                    ctx.stroke()
                ctx.restore()
        ctx.restore()


def map_card(ctx, t):
    """Top-down view: pavement on top, bus with doors on its top edge, the viewer at the bottom."""
    u = ease_out_back(clamp((t - STEP_T[2]) / 0.4))
    if u <= 0 or t >= ANS_T:
        return
    ctx.save()
    ctx.translate(540, 1350)
    ctx.scale(1.18 * u, 1.18 * u)
    box(ctx, -400, -150, 800, 300, 28, (0.14, 0.15, 0.26), edge=4)
    text(ctx, "SEEN FROM ABOVE", 0, -122, 34, CYAN, stroke=INK, sw=5)
    ctx.rectangle(-380, -100, 760, 44)                      # pavement
    ctx.set_source_rgb(0.45, 0.44, 0.52)
    ctx.fill()
    text(ctx, "PAVEMENT", -250, -78, 34, WHITE, stroke=INK, sw=5)
    # bus from above, front on the left (pointed nose)
    nose = FRONT_SIGN
    bx0, bx1, by0, by1 = -200, 200, -48, 18
    pts = [(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)]
    box(ctx, bx0, by0, bx1 - bx0, by1 - by0, 14, BUSC, edge=3)
    for dx in (nose * 120, nose * -10):                      # doors on the bus's right = pavement side
        ctx.rectangle(dx - 26, by0 - 8, 52, 12)
        ctx.set_source_rgb(0.3, 1.0, 0.5)
        ctx.fill()
    text(ctx, "DOORS", nose * 55, by0 + 22, 28, (0.3, 1.0, 0.5), stroke=INK, sw=4)
    del pts
    fx = nose * 200
    soft(ctx, fx + nose * 18, -24, 26, 20, (1, 1, 0.8), 0.9)
    text(ctx, "FRONT", fx + nose * 70, -15, 30, YEL, stroke=INK, sw=5)
    # motion arrow
    q = (t * 1.2) % 1
    arrow(ctx, nose * (-30 + 60 * q), 56, nose, 40, YEL)
    # viewer
    orb(ctx, 0, 118, 16, 16, (0.95, 0.75, 0.55), edge=2)
    text(ctx, "YOU", 70, 118, 34, WHITE, stroke=INK, sw=5)
    ctx.restore()


def header(ctx, t):
    if t < PICK_END:
        a = clamp((t - 0.35) / 0.25)
        pulse = 1 + 0.025 * math.sin(t * 5)
        panel(ctx, 540, 330, 1000, 200, a=0.72 * a)
        pop(ctx, "WHICH WAY IS", 540, 285, 92, WHITE, pulse * a, 11, alpha=a)
        pop(ctx, "THE BUS GOING?", 540, 380, 96, YEL, pulse * a, 11, alpha=a)
        # countdown bar + seconds
        rem = clamp(1 - t / PICK_END)
        rrect(ctx, 140, 455, 800, 24, 12)
        ctx.set_source_rgba(1, 1, 1, 0.25)
        ctx.fill()
        rrect(ctx, 140, 455, max(24, 800 * rem), 24, 12)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else YEL if rem > 0.2 else RED))
        ctx.fill()
        sec = int(math.ceil(PICK_END - t))
        pop(ctx, str(sec), 540, 540, 84, WHITE, 1 + 0.12 * (1 - ((PICK_END - t) % 1)), 11)
        # the rule, in the eye zone
        ra = clamp((t - 0.6) / 0.3)
        panel(ctx, 540, 1065, 960, 190, a=0.8 * ra, border=CYAN)
        text(ctx, "RULE: IN THIS COUNTRY,", 540, 1020, 60, WHITE, stroke=INK, sw=8, alpha=ra)
        s = "CARS DRIVE ON THE RIGHT"
        text(ctx, s, 540, 1105, fit(ctx, s, 76, 900), CYAN, stroke=INK, sw=9, alpha=ra)
        # ego hook (frame 0 to 0.55): big stamp in the middle
        if t < 0.6:
            k = 1.25 - 0.25 * ease(clamp(t / 0.15))
            ha = 1 - clamp((t - 0.42) / 0.18)
            soft(ctx, 540, 640, 620, 200, (0.05, 0.0, 0.1), 0.7 * ha)
            pop(ctx, "ONLY 5% GET THIS!", 540, 640, 112, YEL, k, 14, alpha=ha)
    elif t < ANS_T:
        idx = 0
        for j, s in enumerate(STEP_T):
            if t >= s:
                idx = j + 1
        if idx == 0:
            pop(ctx, "TIME UP!", 540, 330, 130, (1, 0.5, 0.4), ease_out_back(clamp((t - PICK_END) / 0.25)), 15)
            return
        heads = ["STEP 1: THE CURB", "STEP 2: THE DOORS", "STEP 3: THE FRONT"]
        lines = [("BUS DOORS ALWAYS OPEN", "ONTO THE PAVEMENT"),
                 ("PAVEMENT IS BEHIND THE BUS", "SO DOORS ARE ON THE FAR SIDE"),
                 ("DRIVING ON THE RIGHT: DOORS", "ON THE RIGHT, FRONT IS LEFT")]
        k = ease_out_back(clamp((t - STEP_T[idx - 1]) / 0.3))
        panel(ctx, 540, 320, 860 * k, 120, a=0.8)
        pop(ctx, heads[idx - 1], 540, 320, fit(ctx, heads[idx - 1], 84, 800), YEL, k, 11)
        l1, l2 = lines[idx - 1]
        panel(ctx, 540, 1065, 980, 190, a=0.82, border=GREEN)
        text(ctx, l1, 540, 1022, fit(ctx, l1, 66, 920), WHITE, stroke=INK, sw=8, alpha=k if k < 1 else 1)
        text(ctx, l2, 540, 1105, fit(ctx, l2, 66, 920), (0.55, 1.0, 0.65), stroke=INK, sw=8,
             alpha=clamp((t - STEP_T[idx - 1] - 0.35) / 0.3))
        if idx == 1:                                         # arrows pointing at the pavement behind the bus
            pu = 1 + 0.04 * math.sin(t * 8)
            pop(ctx, "PAVEMENT IS BEHIND THE BUS", 540, 470, 62, YEL, pu, 10)
            for ax in (75, 1005):
                arrow_down(ctx, ax, 700 + 10 * math.sin(t * 8), YEL)
        if idx == 2:
            pop(ctx, "HIDDEN DOORS!", 540, 470, 76, (0.4, 1.0, 0.6), ease_out_back(clamp((t - STEP_T[1] - 0.5) / 0.3)), 10)
        if idx == 3:
            u = clamp((t - STEP_T[2] - 0.6) / 0.3)
            text(ctx, "FRONT", BUS_X + FRONT_SIGN * 300, 470, 70, YEL, stroke=INK, sw=9, alpha=u)
            text(ctx, "BACK", BUS_X - FRONT_SIGN * 300, 470, 70, (1.0, 0.5, 0.5), stroke=INK, sw=9, alpha=u)
    elif t < PROMPT_T:
        k = ease_out_back(clamp((t - ANS_T) / 0.35))
        panel(ctx, 540, 330, 900 * k, 150, col=(0.05, 0.22, 0.12), a=0.85, border=GREEN)
        pop(ctx, "ANSWER: 1 - LEFT!", 540, 330, fit(ctx, "ANSWER: 1 - LEFT!", 104, 840), (0.55, 1.0, 0.65), k, 13)
        s2 = "IT DRIVES WITH ITS DOORS ON THE CURB"
        a2 = clamp((t - ANS_T - 0.4) / 0.3)
        panel(ctx, 540, 1065, 980, 130, a=0.8 * a2, border=GREEN)
        text(ctx, s2, 540, 1065, fit(ctx, s2, 60, 920), WHITE, stroke=INK, sw=8, alpha=a2)
    else:
        k = ease_out_back(clamp((t - PROMPT_T) / 0.35))
        pulse = 1 + 0.03 * math.sin(t * 6)
        panel(ctx, 540, 330, 900 * k * pulse, 150, a=0.82)
        pop(ctx, "DID YOU GET IT?", 540, 330, 104, YEL, k * pulse, 13)
        s2 = "COMMENT 1 (LEFT) OR 2 (RIGHT)!"
        a2 = clamp((t - PROMPT_T - 0.2) / 0.3)
        panel(ctx, 540, 1065, 980, 130, a=0.8 * a2, border=CYAN)
        text(ctx, s2, 540, 1065, fit(ctx, s2, 64, 920), WHITE, stroke=INK, sw=8, alpha=a2)


def arrow_down(ctx, x, y, col):
    ctx.new_path()
    ctx.move_to(x - 22, y - 30)
    ctx.line_to(x + 22, y - 30)
    ctx.line_to(x + 22, y)
    ctx.line_to(x + 44, y)
    ctx.line_to(x, y + 44)
    ctx.line_to(x - 44, y)
    ctx.line_to(x - 22, y)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.append_path(path)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()


def draw_raw(ctx, t):
    glow = clamp((t - STEP_T[0]) / 0.3) * (1 - clamp((t - STEP_T[1]) / 0.3)) if t >= STEP_T[0] else 0.0
    world(ctx, t, glow)
    # vignette
    g = cairo.RadialGradient(540, 960, 500, 540, 960, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0.05, 0.55)
    ctx.set_source(g)
    ctx.paint()
    options(ctx, t)
    map_card(ctx, t)
    header(ctx, t)
    ln.brand_badge(ctx, x=20, y=232, d=96)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=21,
                    breaks=[(ANS_T - 0.4, ANS_T + 0.3)], build=(5.5, 7.0))
    put(bed, 0, 0.45)
    # rain hiss under everything
    put(noise(DUR, 2, 5) * 0.12, 0, 1.0)
    put(tone([180, 120], 0.35, 8, 0.5), 0.02)                 # hook thump
    for k in range(7):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for s in STEP_T:
        put(tone([660, 990], 0.25, 14, 0.25), s)
        put(tone([1320], 0.3, 10, 0.25), s + 0.4)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):  # answer fanfare
        put(tone([f], 0.75, 5, 0.32), ANS_T + j * 0.07)
    put(tone([300, 210], 0.25, 12, 0.3), ANS_T + 0.65)        # X on RIGHT
    d = int(SR * 2.5)                                         # bus engine pulling away
    tt = np.arange(d) / SR
    eng = np.sin(2 * np.pi * (55 + 30 * tt) * tt) * 0.6 + noise(2.5, 4, 9)[:d] * 0.3
    put(eng * np.clip(tt / 0.2, 0, 1) * np.exp(-tt * 0.9), DRIVE_T, 0.5)
    put(eng * np.clip(tt / 0.3, 0, 1) * np.exp(-tt * 1.2), RETURN_T, 0.35)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_hook", 0.0), ("p01_count", 3.0), ("p02_step1", 8.5), ("p03_step2", 11.3), ("p04_step3", 14.3),
             ("p05_punch", 16.0), ("p06_drive", 18.0), ("p07_prompt", 23.0), ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Which Way Is The Bus Going? 90% Pick Wrong! #shorts\n\n"
            "DESCRIPTION:\n"
            "Cars drive on the RIGHT and you can't see any doors — so where are they?\n"
            "Comment 1 (Left) or 2 (Right)!\n\n"
            "#shorts #puzzle #logicpuzzle #brainteaser #riddle #iqtest\n\n"
            "TAGS: bus riddle, which way is the bus going, kindergarten riddle, logic riddle shorts, brain teaser, "
            "iq test, 90 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you guess from the bus shape or find the hidden doors? Comment 1 or 2!\n"
        )
    print("answer:", ANSWER)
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
