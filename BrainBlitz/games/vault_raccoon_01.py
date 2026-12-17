"""Brain Blitz vault_raccoon_01 - "ONE LOCK IS OPEN!" (12.4s, English-only).

New world: a raccoon burglar sweeps a flashlight over a bank vault with 49 padlocks (7 x 7, columns A-G, rows 1-7).
  ANSWER F5: its shackle is out of the body.      TRAP B2: another colour, but still locked.

Timeline:
  0.0 - 6.0    the light sweeps from frame 0, countdown bar
  6.1 - 7.4    trap: the light jumps to the silver lock, "WRONG COLOR... STILL LOCKED!"
  7.5 - 9.3    the light finds F5, a magnifier shows the open shackle
  9.3 - 10.7   the door swings open, gold coins pour out
  10.7 - 11.8  alarm: red lights, the raccoon puts its hands up
  11.8 - 12.4  fade to frame 0

Usage:  python games/vault_raccoon_01.py [--preview]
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
from shade import box, form, line, orb, soft, tube  # noqa: E402

NAME = "vault_raccoon_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 12.4
BEAT_NO = 58
STYLE = "marimba"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.26, 0.26), (0.20, 0.86, 0.46)
BRASS, SILVER = (0.93, 0.66, 0.20), (0.70, 0.76, 0.84)
STEEL, FUR, FUR_D = (0.36, 0.43, 0.54), (0.55, 0.56, 0.62), (0.17, 0.17, 0.22)

END_T, TRAP_T, ANS_T, DOOR_T, ALARM_T, LOOP_T = 6.0, 6.1, 7.5, 9.3, 10.7, 11.8
N, X0, Y0, CW, CH = 7, 92, 440, 137, 137
ANSWER, TRAP = (5, 4), (1, 1)                                  # (column, row), from 0


def cell(c, r):
    return X0 + CW * (c + 0.5), Y0 + CH * (r + 0.5)


def name(p):
    return "ABCDEFG"[p[0]] + str(p[1] + 1)


# ---------------------------------------------------------------- padlocks
def padlock(ctx, col, opened):
    """Centre of the body at (0, 12); the shackle hangs from the hasp at (0, -34)."""
    metal = (0.80, 0.84, 0.90)
    if opened:                                                 # right leg free, above the body
        tube(ctx, [(-17, 0), (-18, -32), (-7, -50), (9, -47), (18, -31), (18, -23)], 9, metal, 2)
        soft(ctx, 17, -13, 8, 4, (0, 0, 0), 0.9)
    else:
        tube(ctx, [(-17, 0), (-17, -20), (-9, -36), (9, -36), (17, -20), (17, 0)], 9, metal, 2)
    box(ctx, -31, -10, 62, 50, 10, col, [(-12, 2, 20, 12, (1, 1, 0.9), 0.75), (22, 32, 26, 16, (0.2, 0.05, 0.0), 0.35)], edge=2.4)
    line(ctx, [(-24, -2), (24, -2)], 2, (1, 1, 0.9), 0.6)
    ctx.new_path()
    ctx.arc(0, 11, 7, 0, math.tau)
    ctx.rectangle(-3, 12, 6, 15)
    ctx.set_source_rgb(0.12, 0.08, 0.08)
    ctx.fill()


_SPR = {}


def lock_sprite(col, opened):
    key = (col, opened)
    if key not in _SPR:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 560, 560)
        c = cairo.Context(s)
        c.scale(4, 4)
        c.translate(70, 80)
        padlock(c, col, opened)
        _SPR[key] = s
    return _SPR[key]


def put_lock(ctx, x, y, col, opened, rot=0.0, s=1.0):
    ctx.save()
    ctx.translate(x, y - 34)
    ctx.rotate(rot)
    ctx.scale(s / 4, s / 4)
    ctx.set_source_surface(lock_sprite(col, opened), -70 * 4, -80 * 4 + 34 * 4)
    ctx.paint()
    ctx.restore()


# ---------------------------------------------------------------- the vault (drawn once)
_BG = []


def vault(ctx):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, (0.10, 0.11, 0.22)), (0.5, (0.20, 0.25, 0.38)), (1, (0.07, 0.08, 0.15))):
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    for k in range(5):                                         # big steel plates above and below the doors
        box(ctx, k * 226 - 30, -20, 220, 420, 10, (0.17, 0.20, 0.32), edge=3)
    box(ctx, 14, 388, W - 28, 1030, 30, (0.50, 0.38, 0.20), edge=5)    # brass frame
    box(ctx, 34, 408, W - 68, 990, 18, (0.12, 0.15, 0.22), edge=3)
    for x in range(40, W, 100):
        for y in (398, 1408):
            orb(ctx, x, y, 7, 7, (0.95, 0.75, 0.35), edge=1.5)
    for r in range(N):
        for c in range(N):
            x, y = cell(c, r)
            door(ctx, x, y)
    for c in range(N):
        text(ctx, "ABCDEFG"[c], cell(c, 0)[0], 424, 36, GOLD, stroke=INK, sw=7)
    for r in range(N):
        text(ctx, str(r + 1), 63, cell(0, r)[1], 40, GOLD, stroke=INK, sw=7)
    g = cairo.LinearGradient(0, 1424, 0, H)                    # polished floor
    g.add_color_stop_rgb(0, 0.10, 0.11, 0.18)
    g.add_color_stop_rgb(0.2, 0.30, 0.32, 0.46)
    g.add_color_stop_rgb(1, 0.10, 0.10, 0.20)
    ctx.set_source(g)
    ctx.rectangle(0, 1424, W, H)
    ctx.fill()
    for k in range(-6, 7):
        line(ctx, [(540 + k * 110, 1430), (540 + k * 300, H)], 3, (0.05, 0.05, 0.12), 0.6)
    for y in (1490, 1590, 1740):
        line(ctx, [(0, y), (W, y)], 3, (0.05, 0.05, 0.12), 0.6)


def door(ctx, x, y):
    w = CW - 10
    box(ctx, x - w / 2, y - w / 2, w, w, 9, STEEL, [(x - 34, y - 40, 60, 30, (0.8, 0.9, 1), 0.30), (x + 40, y + 44, 50, 34, (0, 0, 0.1), 0.35)], edge=3)
    rrect(ctx, x - w / 2 + 8, y - w / 2 + 8, w - 16, w - 16, 6)
    ctx.set_source_rgba(0.05, 0.07, 0.14, 0.55)
    ctx.set_line_width(2.5)
    ctx.stroke()
    for dx in (-1, 1):
        for dy in (-1, 1):
            orb(ctx, x + dx * 48, y + dy * 48, 4.5, 4.5, (0.75, 0.80, 0.88), edge=1)
    box(ctx, x - 24, y - 50, 48, 16, 5, (0.62, 0.68, 0.78), edge=2)      # hasp


def background(ctx):
    if not _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        vault(cairo.Context(s))
        _BG.append(s)
    ctx.set_source_surface(_BG[0], 0, 0)
    ctx.paint()


# ---------------------------------------------------------------- raccoon
def raccoon(ctx, t, aim, scared, happy):
    """Burglar at the lower left; aim = point lit by the flashlight."""
    bob = 5 * math.sin(t * 5)
    sh = 5 * math.sin(t * 60) * scared
    ctx.save()
    ctx.translate(300 + sh, 1700)
    soft(ctx, 0, 190, 250, 40, (0, 0, 0.05), 0.7)
    tail = [(90, 130), (190, 150), (262, 90 + 12 * math.sin(t * 4)), (250, -10 + 16 * math.sin(t * 4))]   # ringed tail
    tube(ctx, tail, 66, FUR)
    for u in (0.35, 0.55, 0.75, 0.97):
        k = min(2, int(u * 3))
        f = u * 3 - k
        x, y = (p + (q - p) * f for p, q in zip(tail[k], tail[k + 1]))
        orb(ctx, x, y, 33, 20, FUR_D, 0.9 * (1 - u) * -1 + 0.1, edge=0, shine=0.15)
    form(ctx, [(-160, 190), (-210, 110), (-196, 20), (-150, -20), (-112, 0), (-84, 80), (-92, 190)], (0.72, 0.53, 0.32),
         [(-170, 60, 30, 60, (1, 0.9, 0.7), 0.5)])             # loot bag
    tube(ctx, [(-168, -8), (-130, 2)], 12, (0.45, 0.28, 0.14))
    text(ctx, "$", -150, 110, 78, (0.22, 0.14, 0.08))

    def stripes():
        for k in range(7):
            line(ctx, [(-120, -10 + 34 * k), (0, 4 + 34 * k), (120, -10 + 34 * k)], 17, (0.10, 0.10, 0.16))
        soft(ctx, 70, 120, 60, 130, (0, 0, 0.1), 0.45)
        soft(ctx, -50, 40, 40, 90, (1, 1, 1), 0.35)
    form(ctx, [(0, -50), (-66, -30), (-98, 60), (-92, 170), (0, 196), (92, 170), (98, 60), (66, -30)], (0.94, 0.94, 0.96), inside=stripes)
    for s in (-1, 1):
        orb(ctx, s * 50, 192, 44, 20, FUR_D)
    up = ease(scared)
    lh = (-96 - 60 * up - 10 * happy, 70 - 190 * up + 10 * math.sin(t * 12) * happy)            # left hand
    tube(ctx, [(-70, 0), (-128 - 26 * up, 60 - 50 * up), lh], 40, FUR)
    orb(ctx, *lh, 24, 22, FUR_D)
    rh = (128 + 20 * up, -30 - 100 * up)                       # right hand holds the flashlight
    tube(ctx, [(70, 0), (124 + 20 * up, 40 - 60 * up), rh], 40, FUR)
    ang = math.atan2(aim[1] - 1700 - rh[1], aim[0] - 300 - rh[0])
    ctx.save()
    ctx.translate(*rh)
    ctx.rotate(ang)
    tube(ctx, [(-34, 0), (46, 0)], 27, (0.90, 0.26, 0.22))
    form(ctx, [(44, -14), (76, -27), (76, 27), (44, 14)], (0.30, 0.32, 0.38), k=0.04)
    orb(ctx, 78, 0, 8, 25, (1, 0.97, 0.72), edge=1.5)
    ctx.restore()
    orb(ctx, *rh, 23, 22, FUR_D)
    # head
    ctx.translate(0, -132 + bob)
    look = max(-1, min(1, (aim[0] - 300) / 500)), max(-1, min(1, (aim[1] - 1560) / 700))
    ctx.rotate(0.06 * look[0])
    for s in (-1, 1):
        orb(ctx, s * 84, -84, 34, 38, FUR, s * 0.4)
        orb(ctx, s * 84, -80, 19, 23, (0.95, 0.68, 0.68), s * 0.4, edge=0)
    form(ctx, [(0, -98), (-78, -80), (-118, -16), (-136, 26), (-88, 62), (-34, 88), (0, 94), (34, 88), (88, 62), (136, 26), (118, -16), (78, -80)], FUR,
         [(-40, -60, 60, 34, (1, 1, 1), 0.45), (70, 50, 60, 40, (0.1, 0.1, 0.2), 0.4)])
    for s in (-1, 1):
        form(ctx, [(s * 12, -34), (s * 60, -44), (s * 112, -10), (s * 118, 24), (s * 66, 40), (s * 22, 14)], FUR_D, edge=0)
        line(ctx, [(s * 18, -46), (s * 62, -60), (s * 106, -34)], 12, (0.94, 0.94, 0.97))
    orb(ctx, 0, 52, 46, 34, (0.95, 0.94, 0.96), edge=0)
    wide = 1 + 0.35 * max(scared, happy)
    blink = 0.12 if 1.9 < t % 2.7 < 2.02 and not scared else 1.0
    for s in (-1, 1):
        orb(ctx, s * 52, -6, 24 * wide, 25 * wide * blink, WHITE, edge=2, shine=0)
        if blink == 1:
            r = 13 - 5 * scared + 2 * happy
            orb(ctx, s * 52 + 9 * look[0], -6 + 10 * look[1] * (1 - scared), r, r + 1, (0.08, 0.06, 0.08), edge=0, shine=0)
            orb(ctx, s * 52 + 9 * look[0] - 4, -11 + 10 * look[1] * (1 - scared), 4, 4, WHITE, edge=0, shine=0)
    orb(ctx, 0, 34, 16, 12, (0.10, 0.08, 0.10), shine=0.7)
    if scared > 0.5 or happy > 0.5:
        orb(ctx, 0, 68, 20, 17 if scared > 0.5 else 13, (0.45, 0.08, 0.12), edge=2, shine=0)
    else:
        line(ctx, [(-20, 60), (-8, 67), (0, 58), (8, 67), (20, 60)], 4, (0.12, 0.08, 0.10))
    form(ctx, [(-92, -72), (-84, -122), (-40, -152), (40, -152), (84, -122), (92, -72), (0, -92)], (0.16, 0.18, 0.30),
         [(-40, -126, 40, 16, (0.7, 0.8, 1), 0.5)])            # beanie
    box(ctx, -98, -94, 196, 32, 14, (0.88, 0.22, 0.26))
    ctx.restore()


# ---------------------------------------------------------------- light
def aim_at(t):
    free = (540 + 350 * math.sin(t * 2.092 + 3.563), 900 + 370 * math.sin(t * 2.398 + 6.182))   # never lights the answer before 5 s
    if t < TRAP_T:
        return free
    tx, ty = cell(*TRAP)
    if t < ANS_T - 0.15:
        fx, fy = aim_at(TRAP_T - 1e-6)
        u = ease(clamp((t - TRAP_T) / 0.3))
        return fx + (tx - fx) * u, fy + (ty - fy) * u
    ax, ay = cell(*ANSWER)
    u = ease(clamp((t - ANS_T + 0.15) / 0.4))
    return tx + (ax - tx) * u, ty + (ay - ty) * u


def darkness(ctx, aim, a, r):
    ctx.push_group()
    ctx.set_source_rgba(0.01, 0.01, 0.06, a)
    ctx.rectangle(0, 376, W, 1054)
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_DEST_OUT)
    g = cairo.RadialGradient(*aim, r * 0.55, *aim, r)
    g.add_color_stop_rgba(0, 0, 0, 0, 1)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g)
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()


def beam(ctx, aim, r, up=0.0, a=0.17):
    hx, hy = 428 + 20 * up, 1670 - 100 * up                    # the hand, then the lens of the flashlight
    d = math.atan2(aim[1] - hy, aim[0] - hx)
    sx, sy = hx + 80 * math.cos(d), hy + 80 * math.sin(d)
    nx, ny = -math.sin(d), math.cos(d)
    ctx.move_to(sx + 20 * nx, sy + 20 * ny)
    ctx.line_to(aim[0] + r * nx, aim[1] + r * ny)
    ctx.line_to(aim[0] - r * nx, aim[1] - r * ny)
    ctx.line_to(sx - 20 * nx, sy - 20 * ny)
    ctx.close_path()
    g = cairo.LinearGradient(sx, sy, *aim)
    g.add_color_stop_rgba(0, 1, 0.97, 0.7, a * 2.6)
    g.add_color_stop_rgba(1, 1, 0.97, 0.7, a * 0.2)
    ctx.set_source(g)
    ctx.fill()


def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def ring(ctx, x, y, r, col):
    for w, k in ((26, 0.22), (15, 0.40), (8, 1.0)):
        ctx.new_path()
        ctx.arc(x, y, r, 0, math.tau)
        ctx.set_source_rgba(*col, k)
        ctx.set_line_width(w)
        ctx.stroke()


COINS = [(random.Random(k).uniform(-420, 260), random.Random(k + 99).uniform(-760, -180), random.Random(k + 7).uniform(0, 1.0)) for k in range(60)]


def draw_scene(ctx, t):
    background(ctx)
    aim = aim_at(t)
    dt = clamp((t - DOOR_T) / 0.45)
    for r in range(N):
        for c in range(N):
            if (c, r) == ANSWER and dt > 0:
                continue
            x, y = cell(c, r)
            soft(ctx, x + 8, y + 24, 44, 36, (0, 0, 0.06), 0.6)
            rot = 0.055 * math.sin(t * 3.1 + c * 1.7 + r * 2.3)
            put_lock(ctx, x, y, SILVER if (c, r) == TRAP else BRASS, (c, r) == ANSWER, rot)
    ax, ay = cell(*ANSWER)
    if dt > 0:                                                 # open box full of gold
        w = CW - 16
        rrect(ctx, ax - w / 2, ay - w / 2, w, w, 8)
        ctx.set_source_rgb(0.20, 0.10, 0.03)
        ctx.fill()
        soft(ctx, ax, ay + 10, 70, 62, (1, 0.75, 0.2), 1)
        for k in range(9):
            orb(ctx, ax - 40 + 20 * (k % 5), ay + 48 - 18 * (k // 5), 14, 9, (1.0, 0.80, 0.22), edge=1.5)
        sq = math.cos(dt * 2.2)
        ctx.save()
        ctx.translate(ax + w / 2, ay)
        ctx.scale(-sq if abs(sq) > 0.08 else 0.08, 1)
        ctx.translate(w / 2, 0)
        door(ctx, 0, 0)
        ctx.restore()
    lit = clamp((t - DOOR_T) / 0.5)
    r = 190 + 8 * math.sin(t * 9)
    darkness(ctx, aim, 0.40 * (1 - lit * 0.7), r)
    soft(ctx, *aim, r, r, (1, 0.96, 0.70), 0.28)
    beam(ctx, aim, r * 0.72, ease(clamp((t - ALARM_T) / 0.15)))
    if dt > 0:
        soft(ctx, ax, ay, 330 * dt, 330 * dt, (1, 0.82, 0.3), 0.55)
    raccoon(ctx, t, aim, clamp((t - ALARM_T) / 0.15), clamp((t - DOOR_T) / 0.2) * (t < ALARM_T))
    if dt > 0:
        for k, (vx, vy, d0) in enumerate(COINS):
            q = t - DOOR_T - 0.15 - d0
            if q > 0:
                y = ay + vy * q + 1300 * q * q
                y = min(y, 1780 + (k % 5) * 24)
                x = ax + vx * min(q, 1.1)
                orb(ctx, x, y, 22 * max(0.25, abs(math.cos(q * 9 + k))) if y < 1780 else 22, 22 if y < 1780 else 12, (1.0, 0.80, 0.20), edge=2, shine=0.8)
    if t >= ALARM_T:
        p = 0.5 + 0.5 * math.sin((t - ALARM_T) * 18 - 1.5)
        ctx.set_source_rgba(1, 0.05, 0.08, 0.14 + 0.24 * p)
        ctx.paint()
        for x in (70, W - 70):
            soft(ctx, x, 120, 200, 200, (1, 0.15, 0.12), 0.5 + 0.5 * p)
            box(ctx, x - 38, 140, 76, 22, 6, (0.25, 0.26, 0.32))
            orb(ctx, x, 122, 32, 34, (1.0, 0.16, 0.14), shine=0.8)

    # header, clock and messages
    soft(ctx, 540, 190, 640, 180, (0, 0, 0.03), 0.6)
    if t < ALARM_T:
        pop(ctx, "ONE LOCK IS OPEN!", 540, 168, 112, GOLD, 1 + 0.025 * math.sin(t * 5), 15)
        text(ctx, "FIND IT IN 6 SECONDS", 540, 270, 64, WHITE, stroke=INK, sw=12)
    else:
        pop(ctx, "BUSTED!", 540, 200, 170, WHITE, ease_out_back(clamp((t - ALARM_T) / 0.25)), 18)
    rem = clamp(1 - t / END_T)
    rrect(ctx, 140, 326, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.20)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 326, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()
    if t < END_T:
        text(ctx, "COMMENT LIKE: A1", 740, 1500, 58, WHITE, stroke=INK, sw=11)
    elif TRAP_T + 0.3 <= t < ANS_T - 0.1:
        x, y = cell(*TRAP)
        ring(ctx, x, y - 4, 74, RED)
        u = ease_out_back(clamp((t - TRAP_T - 0.3) / 0.25))
        pop(ctx, name(TRAP) + "? IT'S A TRAP!", 560, y + 190, 92, (1.0, 0.45, 0.40), u, 15)
        pop(ctx, "NEW COLOR... BUT LOCKED", 560, y + 280, 58, WHITE, u)
    elif ANS_T + 0.25 <= t < DOOR_T:
        u = ease_out_back(clamp((t - ANS_T - 0.25) / 0.3))
        ring(ctx, ax, ay - 4, 76, GREEN)
        mx, my = 380, 800                                      # magnifier
        ctx.move_to(mx + 120, my + 120)
        ctx.line_to(ax - 50, ay - 56)
        ctx.set_source_rgba(*WHITE, 0.9)
        ctx.set_line_width(7)
        ctx.stroke()
        ctx.save()
        ctx.translate(mx, my)
        ctx.scale(u, u)
        soft(ctx, 14, 22, 250, 250, (0, 0, 0), 0.7)
        ctx.new_path()
        ctx.arc(0, 0, 205, 0, math.tau)
        ctx.save()
        ctx.clip()
        ctx.scale(2.9, 2.9)
        door(ctx, 0, 0)
        put_lock(ctx, 0, 14, BRASS, True, 0)
        ctx.restore()
        ring(ctx, 0, 0, 205, GREEN)
        ctx.restore()
        pop(ctx, "ANSWER: " + name(ANSWER) + "!", 560, 1180, 130, (0.45, 1.0, 0.60), u, 18)
    elif DOOR_T + 0.2 <= t < ALARM_T:
        pop(ctx, "DID YOU FIND IT?", 560, 600, 108, GOLD, ease_out_back(clamp((t - DOOR_T - 0.2) / 0.3)), 16)
        pop(ctx, "YES OR NO? BE HONEST!", 560, 712, 66, WHITE, ease_out_back(clamp((t - DOOR_T - 0.35) / 0.3)), 12)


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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=58, breaks=[(END_T, TRAP_T + 0.5), (ANS_T - 0.1, ANS_T + 0.3)],
                  build=(4.0, END_T)), 0, 0.50)
    for k in range(6):
        put(tone([980 if k < 4 else 1320], 0.09, 28, 0.24), k + 0.02)
    sw = noise(0.3, 12, 2) * np.hanning(int(SR * 0.3))
    put(sw, TRAP_T, 1.6)
    put(tone([220, 233], 0.5, 6, 0.36), TRAP_T + 0.3)
    put(sw, ANS_T - 0.1, 1.6)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.28), ANS_T + 0.25 + j * 0.06)
    put(tone([2400, 3100], 0.06, 60, 0.5), DOOR_T - 0.08)      # click, then the hinge
    put(noise(0.35, 30, 5) * np.linspace(1, 0, int(SR * 0.35)), DOOR_T, 2.0)
    r = random.Random(5)
    for _ in range(34):
        put(tone([r.choice((2637, 3136, 3520, 4186)) * r.uniform(0.98, 1.02)], 0.18, 22, 0.16), DOOR_T + 0.25 + 1.15 * r.random())
    tt = np.arange(int(SR * 1.2)) / SR                         # two-tone alarm
    f = np.where((tt * 5).astype(int) % 2 == 0, 880, 660)
    siren = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.13 * np.clip((1.2 - tt) / 0.3, 0, 1)
    put(siren, ALARM_T)
    out = np.tanh(out / (np.max(np.abs(out)) + 1e-9) * 1.7)      # soft limit: same loudness as the other Shorts
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for nm, t in (("p00_hook", 0.0), ("p01_trap", 6.9), ("p02_ans", 8.6), ("p03_gold", 10.4), ("p04_alarm", 11.3)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, nm + ".png"))
    draw_frame(ctx, 1.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if "--preview" in sys.argv:
        print("previews in", OUT)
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
