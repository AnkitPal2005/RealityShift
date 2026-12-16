"""Brain Blitz pool_triangle_01 - "WHICH BALL IS MISSING?" on a pool table (13.2s, English-only).

New world and puzzle type: the triangle is a rack of pool balls 1 to 10. Every ball is the difference of the two balls
above it, and one ball is gone.

      6   1   10   8
        5   9    2
          4   ?
            3
  ANSWER C = 7 (9 - 2)      TRAP B = 11 (9 + 2, adding instead of subtracting)

Timeline:
  0.0 - 6.0    the cue takes aim from frame 0, countdown bar, choices A to D
  6.1 - 7.5    trap: ball 11 rolls into the gap, "9 + 2? WRONG!", and rolls back
  7.6 - 10.7   ball 7 rolls in, "9 - 2 = 7", then the other pairs light up one by one
  10.8 - 12.6  the cue ball smashes the rack (real collisions, simulated once)
  12.6 - 13.2  fade to frame 0

Usage:  python games/pool_triangle_01.py [--preview]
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
from lanes import INK, clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402
from shade import box, darker, lighter, soft, tube  # noqa: E402

NAME = "pool_triangle_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.2
BEAT_NO = 57
STYLE = "dnb"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.26, 0.26), (0.20, 0.86, 0.46)
IVORY = (0.98, 0.95, 0.87)
BALL = {1: (0.98, 0.76, 0.10), 2: (0.12, 0.32, 0.82), 3: (0.88, 0.14, 0.13), 4: (0.42, 0.16, 0.62),
        5: (0.97, 0.46, 0.08), 6: (0.05, 0.52, 0.28), 7: (0.58, 0.10, 0.14), 8: (0.09, 0.09, 0.11)}

END_T = 6.0
TRAP_T, TRAP_BACK = 6.1, 7.2
MOVE_T, ANS_T = 7.6, 8.1
SHOT_T = 10.8
LOOP_T = 12.6

ROWS = [[6, 1, 10, 8], [5, 9, 2], [4, 7], [3]]
GAP = (2, 1)
assert all(ROWS[r + 1][i] == abs(ROWS[r][i] - ROWS[r][i + 1]) for r in range(3) for i in range(3 - r))
assert sorted(sum(ROWS, [])) == list(range(1, 11)), "each ball 1 to 10 is used once"
CHOICES = [("A", 12), ("B", 11), ("C", 7), ("D", 13)]

R = 82
TOP = 560
CX = 540


def spot(r, i):
    return CX + (i - (3 - r) / 2) * 2 * (R + 1), TOP + r * (R + 1) * math.sqrt(3)


CH = [(195 + 230 * k, 1300) for k in range(4)]
CH_R = 72
CUE = (CX, 1610)
CUE_R = 60
# pairs that prove the rule: (row, index) of the left ball, words
PROOF = [(ANS_T, (1, 1), "9 - 2 = 7"), (9.0, (0, 0), "6 - 1 = 5"), (9.5, (0, 2), "10 - 8 = 2"), (10.0, (2, 0), "7 - 4 = 3")]


# ---------------------------------------------------------------- break shot
def simulate():
    """Positions of the 10 rack balls and the cue ball from the hit, one row per frame."""
    pos = [list(spot(r, i)) for r in range(4) for i in range(4 - r)] + [[CX - 5.0, float(CUE[1])]]
    rad = [R] * 10 + [CUE_R]
    vel = [[0.0, 0.0] for _ in pos]
    vel[10] = [0.0, -4600.0]
    sub, out, hit = 40, [], None
    dt = 1 / FPS / sub
    for f in range(int((DUR - SHOT_T) * FPS) + 2):
        out.append([tuple(p) for p in pos])
        for k in range(sub):
            for p, v in zip(pos, vel):
                p[0] += v[0] * dt
                p[1] += v[1] * dt
                v[0] *= 1 - 0.75 * dt
                v[1] *= 1 - 0.75 * dt
            for i, p in enumerate(pos):                        # cushions
                for ax, lo, hi in ((0, 92 + rad[i], W - 92 - rad[i]), (1, 452 + rad[i], 1900 - rad[i])):
                    if p[ax] < lo and vel[i][ax] < 0 or p[ax] > hi and vel[i][ax] > 0:
                        vel[i][ax] *= -0.8
            for i in range(11):
                for j in range(i):
                    dx, dy = pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]
                    d = math.hypot(dx, dy)
                    if d < rad[i] + rad[j]:
                        nx, ny = dx / d, dy / d
                        rel = (vel[i][0] - vel[j][0]) * nx + (vel[i][1] - vel[j][1]) * ny
                        if rel < 0:
                            hit = hit if hit is not None else f / FPS + k * dt
                            imp = -rel * 0.97
                            vel[i][0] += imp * nx
                            vel[i][1] += imp * ny
                            vel[j][0] -= imp * nx
                            vel[j][1] -= imp * ny
    return out, hit


SIM, HIT = simulate()
HIT_T = SHOT_T + HIT


# ---------------------------------------------------------------- drawing
def ball(ctx, x, y, r, n, t=0.0, roll=(0.0, 0.0), dim=0.0):
    """Pool ball seen from above; roll = (dx, dy) travelled, so the number disc turns with the ball."""
    soft(ctx, x + r * 0.30, y + r * 0.42, r * 1.22, r * 1.12, (0, 0.05, 0.03), 0.75)
    ctx.save()
    ctx.translate(x, y)
    ctx.new_path()
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.clip()
    base = IVORY if n is None or n > 8 else BALL[n]
    ctx.set_source_rgb(*base)
    ctx.paint()
    ax, ay = roll[0] / r, roll[1] / r                          # angles turned around the two axes
    if n is not None:
        if n > 8:                                              # striped ball
            ctx.save()
            ctx.rotate(0.10 * math.sin(ax))
            c = BALL[n - 8]
            yy = r * 0.9 * math.sin(ay)
            ctx.rectangle(-r, yy - r * 0.60, 2 * r, r * 1.20)
            ctx.set_source_rgb(*c)
            ctx.fill()
            ctx.restore()
        zx, zy = math.cos(ax), math.cos(ay)
        if zx > 0.1 and zy > 0.1:
            ctx.save()
            ctx.translate(r * math.sin(ax), r * math.sin(ay))
            ctx.scale(zx, zy)
            ctx.new_path()
            ctx.arc(0, 0, r * 0.52, 0, math.tau)
            ctx.set_source_rgb(0.99, 0.97, 0.91)
            ctx.fill()
            text(ctx, str(n), 0, 1, r * (0.78 if n < 10 else 0.68), (0.08, 0.07, 0.10))
            ctx.restore()
    g = cairo.RadialGradient(-r * 0.35, -r * 0.40, r * 0.15, 0, 0, r * 1.03)     # roundness
    g.add_color_stop_rgba(0, 1, 1, 1, 0.16)
    g.add_color_stop_rgba(0.45, 0, 0, 0, 0)
    g.add_color_stop_rgba(0.8, 0.03, 0.0, 0.05, 0.30)
    g.add_color_stop_rgba(1, 0.03, 0.0, 0.05, 0.72)
    ctx.set_source(g)
    ctx.paint()
    soft(ctx, r * 0.35, r * 0.72, r * 0.62, r * 0.24, (0.35, 0.95, 0.60), 0.38, -0.45)   # cloth bounce light
    soft(ctx, -r * 0.40, -r * 0.60, r * 0.40, r * 0.22, (1, 1, 1), 0.95, -0.6)           # lamp reflection
    soft(ctx, -r * 0.44, -r * 0.64, r * 0.17, r * 0.10, (1, 1, 1), 1.0, -0.6)
    if dim:
        ctx.set_source_rgba(0, 0.06, 0.05, dim)
        ctx.paint()
    ctx.restore()


_BG = []


def table(ctx):
    """Room, rails, cloth, pockets. Drawn once."""
    g = cairo.LinearGradient(0, 0, 0, 420)
    g.add_color_stop_rgb(0, 0.05, 0.03, 0.10)
    g.add_color_stop_rgb(1, 0.16, 0.07, 0.15)
    ctx.set_source(g)
    ctx.paint()
    rnd = random.Random(3)
    for r in range(11):                                        # dark brick wall of the pool hall
        for c in range(-1, 12):
            u = rnd.uniform(-0.02, 0.03)
            box(ctx, c * 104 + (52 if r % 2 else 0) + 2, r * 36 + 2, 100, 32, 4, (0.20 + u, 0.10 + u, 0.17 + u), edge=0)
    soft(ctx, 540, 190, 620, 230, (0.75, 0.25, 0.85), 0.30)
    soft(ctx, 540, 400, 700, 120, (0, 0, 0), 0.7)
    box(ctx, 8, 378, W - 16, 1600, 44, (0.46, 0.23, 0.12), [(300, 400, 420, 26, (1.0, 0.75, 0.45), 0.5)], edge=6)
    for k in range(14):
        ctx.set_source_rgba(0.20, 0.08, 0.03, 0.35)
        ctx.set_line_width(2)
        y = 386 + k * 4
        ctx.move_to(132, y)
        ctx.curve_to(340, y + 5 * math.sin(k), 720, y - 5 * math.cos(k), 948, y)
        ctx.stroke()
    for k in range(7):                                         # ivory diamonds on the rails
        for x, y in ((200 + k * 113, 412), (36, 560 + k * 210), (W - 36, 560 + k * 210)):
            if y == 412 and k == 3:
                continue
            ctx.move_to(x, y - 11)
            ctx.line_to(x + 8, y)
            ctx.line_to(x, y + 11)
            ctx.line_to(x - 8, y)
            ctx.close_path()
            ctx.set_source_rgb(0.97, 0.90, 0.74)
            ctx.fill()
    rrect(ctx, 64, 440, W - 128, 1560, 18)                     # cushions
    ctx.set_source_rgb(0.02, 0.30, 0.24)
    ctx.fill()
    rrect(ctx, 92, 468, W - 184, 1560, 8)
    ctx.save()
    ctx.clip()
    g = cairo.RadialGradient(500, 820, 60, 540, 980, 1060)     # cloth under the lamp
    g.add_color_stop_rgb(0, 0.13, 0.66, 0.49)
    g.add_color_stop_rgb(0.5, 0.05, 0.47, 0.36)
    g.add_color_stop_rgb(1, 0.01, 0.17, 0.16)
    ctx.set_source(g)
    ctx.paint()
    for _ in range(5200):
        ctx.set_source_rgba(*((1, 1, 1) if rnd.random() < 0.5 else (0, 0, 0)), 0.045)
        x, y = rnd.uniform(90, 990), rnd.uniform(466, H)
        ctx.rectangle(x, y, rnd.uniform(3, 11), 1.6)
        ctx.fill()
    for y0, y1, d in ((468, 510, 1),):
        g = cairo.LinearGradient(0, y0, 0, y1)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.50)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g)
        ctx.paint()
    for x0, x1 in ((92, 134), (W - 92, W - 124)):
        g = cairo.LinearGradient(x0, 0, x1, 0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.42)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g)
        ctx.paint()
    ctx.restore()
    for x, y in ((78, 456), (W - 78, 456), (58, 1180), (W - 58, 1180)):     # pockets with brass rims
        ctx.new_path()
        ctx.arc(x, y, 56, 0, math.tau)
        g = cairo.LinearGradient(x - 50, y - 50, x + 50, y + 50)
        g.add_color_stop_rgb(0, 1.0, 0.86, 0.48)
        g.add_color_stop_rgb(1, 0.42, 0.25, 0.07)
        ctx.set_source(g)
        ctx.fill()
        ctx.arc(x, y, 45, 0, math.tau)
        g = cairo.RadialGradient(x, y + 10, 6, x, y, 45)
        g.add_color_stop_rgb(0, 0, 0, 0)
        g.add_color_stop_rgb(1, 0.10, 0.06, 0.06)
        ctx.set_source(g)
        ctx.fill()


def background(ctx):
    if not _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        table(cairo.Context(s))
        _BG.append(s)
    ctx.set_source_surface(_BG[0], 0, 0)
    ctx.paint()


def rack_frame(ctx, a):
    """Wooden triangle around the balls; it is lifted away before the shot."""
    if a <= 0:
        return
    (x0, y0), (x1, _), (x2, y2) = spot(0, 0), spot(0, 3), spot(3, 0)
    ctx.push_group()
    ctx.save()
    ctx.translate(0, -70 * (1 - a))
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for c, w, d in (((0, 0.03, 0.02), 30, 16), ((0.20, 0.09, 0.04), 34, 0), ((0.60, 0.33, 0.16), 26, 0),
                    ((0.86, 0.57, 0.31), 12, -4), ((1.0, 0.82, 0.55), 4, -7)):
        e = R + 22
        s3 = math.sqrt(3)
        pts = [(x0 - e * 0.5 * s3 - e * 0.28, y0 - e), (x1 + e * 0.5 * s3 + e * 0.28, y0 - e), (x2 + e * 0.52, y2 + e * 0.98),
               (x2 - e * 0.52, y2 + e * 0.98)]
        pts = [(x0 - e * 1.12, y0 - e), (x1 + e * 1.12, y0 - e), (x1 + e * 1.06, y0 + e * 0.12), (x2 + e * 0.72, y2 + e * 0.75),
               (x2, y2 + e * 1.12), (x2 - e * 0.72, y2 + e * 0.75), (x0 - e * 1.06, y0 + e * 0.12)]
        ctx.new_path()
        for p in pts:
            ctx.line_to(p[0] + d * 0.5, p[1] + d)
        ctx.close_path()
        ctx.set_source_rgba(*c, 0.5 if d == 16 else 1)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.restore()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def pop_text(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def ring(ctx, x, y, r, col, a=1.0):
    for w, k in ((24, 0.22), (14, 0.40), (7, 1.0)):
        ctx.new_path()
        ctx.arc(x, y, r + 4, 0, math.tau)
        ctx.set_source_rgba(*col, k * a)
        ctx.set_line_width(w)
        ctx.stroke()


def choice_pos(k, t):
    """Position, radius and roll of choice ball k."""
    x, y = CH[k]
    gx, gy = spot(*GAP)
    u = 0.0
    if k == 1 and TRAP_T <= t < MOVE_T:
        u = ease(clamp((t - TRAP_T) / 0.45)) * (1 - ease(clamp((t - TRAP_BACK) / 0.35)))
    if k == 2 and t >= MOVE_T:
        u = ease(clamp((t - MOVE_T) / (ANS_T - MOVE_T)))
    px, py = x + (gx - x) * u, y + (gy - y) * u
    idle = math.sin(t * 3.2 + 1.2 + k * 1.3) * (1 - u)         # rocks in place from frame 0
    if k == 1 and TRAP_T + 0.45 <= t < TRAP_BACK:
        px += 7 * math.sin(t * 60)
    turns = math.hypot(gx - x, gy - y)
    full = math.tau * R * round(turns / (math.tau * R)) if turns > math.pi * R else 0
    full = full or math.tau * R
    return px, py, CH_R + (R - CH_R) * u, (idle * 20, -full * u)


def cue_stick(ctx, t):
    if t < SHOT_T - 0.25:
        pull = 34 + 30 * math.sin(t * 4.0 - 0.6)
    elif t < SHOT_T:
        pull = 34 + 110 * ease((t - SHOT_T + 0.25) / 0.17) if t < SHOT_T - 0.08 else 144 * (SHOT_T - t) / 0.08
    else:
        pull = 8 + 900 * ease(clamp((t - SHOT_T - 0.1) / 0.5))
    y = CUE[1] + CUE_R + pull
    if y > H:
        return
    soft(ctx, CX + 26, y + 260, 26, 290, (0, 0.04, 0.03), 0.6)
    tube(ctx, [(CX, y + 60), (CX, y + 560)], 26, (0.86, 0.62, 0.36))
    tube(ctx, [(CX, y + 14), (CX, y + 50)], 18, IVORY)
    tube(ctx, [(CX, y + 4), (CX, y + 10)], 16, (0.20, 0.45, 0.85))


def draw_scene(ctx, t):
    shake = 0.0
    if HIT_T <= t < HIT_T + 0.35:
        shake = 15 * (1 - (t - HIT_T) / 0.35)
    ctx.save()
    ctx.translate(shake * math.sin(t * 95), shake * math.cos(t * 80))
    background(ctx)
    sway = 60 * math.sin(t * 1.3)                              # lamp light moves over the cloth
    soft(ctx, 540 + sway, 800, 560, 470, (1.0, 0.98, 0.75), 0.17)
    playing = t >= SHOT_T
    fade = 1 - clamp((t - (SHOT_T - 0.45)) / 0.3)
    rack_frame(ctx, fade)
    gx, gy = spot(*GAP)
    cells = [(r, i) for r in range(4) for i in range(4 - r)]
    if playing:
        f = min(len(SIM) - 2, max(0, (t - SHOT_T) * FPS))
        k, u = int(f), f - int(f)
        for b in range(10):
            x, y = (p + (q - p) * u for p, q in zip(SIM[k][b], SIM[k + 1][b]))
            x0, y0 = SIM[0][b]
            ball(ctx, x, y, R, ROWS[cells[b][0]][cells[b][1]], t, (x - x0, y - y0))
        x, y = (p + (q - p) * u for p, q in zip(SIM[k][10], SIM[k + 1][10]))
        if t < HIT_T:
            soft(ctx, x, y + 90, 46, 150, (1, 1, 1), 0.5)
        ball(ctx, x, y, CUE_R, None)
    else:
        for r, i in cells:
            if (r, i) != GAP:
                x, y = spot(r, i)
                ball(ctx, x, y, R, ROWS[r][i], t)
        if t < MOVE_T + 0.3:                                   # the empty place
            p = 0.5 + 0.5 * math.sin(t * 6)
            soft(ctx, gx, gy, R * 1.1, R * 1.1, (0, 0.05, 0.04), 0.85)
            ctx.new_path()
            ctx.arc(gx, gy, R - 7, 0, math.tau)
            ctx.set_source_rgba(*GOLD, 0.65 + 0.35 * p)
            ctx.set_line_width(7)
            ctx.set_dash([26, 17], -t * 70)
            ctx.stroke()
            ctx.set_dash([])
            if t < TRAP_T + 0.25 or TRAP_BACK + 0.2 < t < MOVE_T + 0.2:
                text(ctx, "?", gx, gy + 2, 104 + 12 * p, GOLD, stroke=INK, sw=12)
        ball(ctx, *CUE, CUE_R, None)
    cue_stick(ctx, t)

    for k, (tag, n) in enumerate(CHOICES):                     # choices A to D
        x, y, r, roll = choice_pos(k, t)
        gone = clamp((t - MOVE_T - 0.2) / 0.4) if k != 2 else 0.0
        if k == 2 and playing:
            continue
        if gone < 1:
            ctx.push_group()
            ball(ctx, x, y, r, n, t, roll)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(1 - gone)
            if not (k == 2 and t >= MOVE_T):
                hop = 5 * abs(math.sin(t * 4.2 - k * 0.8)) if t < END_T else 0
                bx, by = CH[k][0], CH[k][1] - 112 - hop
                ctx.push_group()
                rrect(ctx, bx - 34, by - 32, 68, 64, 16)
                fill_outline(ctx, RED if k == 1 and TRAP_T < t < MOVE_T else GOLD, 5)
                text(ctx, tag, bx, by + 1, 48, INK)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(1 - gone)
    if TRAP_T + 0.45 <= t < TRAP_BACK:
        ring(ctx, gx, gy, R, RED)

    for j, (at, (r, i), words) in enumerate(PROOF):            # the rule, pair by pair
        stop = PROOF[j + 1][0] if j + 1 < len(PROOF) else SHOT_T - 0.35
        if at <= t < stop:
            a = clamp((t - at) / 0.12)
            p0, p1, p2 = spot(r, i), spot(r, i + 1), spot(r + 1, i)
            for p in (p0, p1):
                ring(ctx, *p, R, GOLD, a)
            ring(ctx, *p2, R, GREEN, a)
            pop_text(ctx, words, 540, 1230, 120, (0.45, 1.0, 0.60), ease_out_back(clamp((t - at) / 0.25)), 16)
    if HIT_T <= t < HIT_T + 0.3:
        u = (t - HIT_T) / 0.3
        soft(ctx, CX, spot(3, 0)[1] + R, 420 * (0.4 + u), 420 * (0.4 + u), (1, 1, 0.85), 0.9 * (1 - u))
    ctx.restore()

    # header, clock and messages
    soft(ctx, 540, 190, 640, 170, (0, 0, 0), 0.45)
    pop_text(ctx, "MOST PEOPLE FAIL THIS!", 540, 172, 92, GOLD, 1 + 0.025 * math.sin(t * 5), 14)
    text(ctx, "WHICH BALL IS MISSING?", 540, 268, 66, WHITE, stroke=INK, sw=12)
    rem = clamp(1.0 - t / END_T)
    rrect(ctx, 140, 326, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.20)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 326, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()
    y = 1444
    if t < END_T:
        text(ctx, "A, B, C OR D?", 540, y, 84, WHITE, stroke=INK, sw=14)
    elif TRAP_T + 0.4 <= t < MOVE_T:
        pop_text(ctx, "B? 9 + 2 IS THE TRAP!", 540, y, 76, (1.0, 0.50, 0.44), ease_out_back(clamp((t - TRAP_T - 0.4) / 0.25)))
    elif t >= ANS_T and t < SHOT_T - 0.1:
        pop_text(ctx, "ANSWER: C!", 540, 1360, 88, GOLD, ease_out_back(clamp((t - ANS_T) / 0.3)), 14)
        pop_text(ctx, "BIG BALL - SMALL BALL = BALL BELOW", 540, y, 54, WHITE, ease_out_back(clamp((t - ANS_T - 0.3) / 0.3)))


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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=57, breaks=[(END_T, TRAP_T + 0.5), (MOVE_T - 0.2, ANS_T)],
                  build=(4.0, END_T)), 0, 0.46)

    def click(at, vol):                                        # two balls touching
        put(tone([2100, 3350], 0.06, 75, 0.5), at, vol)
        put(noise(0.02, 160, 4), at, vol * 0.5)

    for k in range(6):
        put(tone([980 if k < 4 else 1320], 0.09, 28, 0.24), k + 0.02)
    rumble = noise(0.45, 4, 3)
    rumble = np.convolve(rumble, np.ones(60) / 60, mode="same") * np.linspace(0.3, 1, len(rumble))
    put(rumble, TRAP_T, 1.1)
    click(TRAP_T + 0.44, 0.9)
    put(tone([220, 233], 0.5, 6, 0.34), TRAP_T + 0.48)         # wrong buzz
    put(rumble, MOVE_T, 1.1)
    click(ANS_T - 0.02, 1.0)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.28), ANS_T + j * 0.06)
    for j, (at, _, _) in enumerate(PROOF[1:]):
        put(tone([1174.7 * 1.122 ** j, 1760.0 * 1.122 ** j], 0.4, 9, 0.30), at)
    click(SHOT_T, 1.0)
    click(HIT_T, 2.0)
    put(tone([90, 140], 0.25, 14, 0.7), HIT_T)
    r = random.Random(2)
    for _ in range(16):
        u = r.random() ** 1.6
        click(HIT_T + 0.03 + 1.1 * u, 0.9 * (1 - u) + 0.1)
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_trap", 6.9), ("p02_ans", 8.7), ("p03_proof", 9.8), ("p04_break", HIT_T + 0.25)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if "--preview" in sys.argv:
        print("previews in", OUT, "hit at", round(HIT_T, 2))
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
