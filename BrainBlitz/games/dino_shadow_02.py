"""Brain Blitz dino_shadow_01 - "99% MISS THIS! WHICH SHADOW IS EXACT?" (10.5s, English-only, shadow match).

New world: a prehistoric jungle at dusk, a volcano puffing smoke and lava on the right, ferns and palms on the
left, a pterodactyl gliding across the sky. One cute teal dinosaur (5 orange back spikes, one nose horn, a curled
tail) bobs on the ground. 4 stone tablets in the eye-zone carry its shadows:
  1: only 4 back spikes      2: no nose horn      3: straight tail (no curl)      4: EXACT MATCH
Shadows are made by masking the real dinosaur drawing, so the exact one is the same shape pixel for pixel.

Timeline:
  0.0 - 6.0   countdown bar, dino bobs, smoke rises, pterodactyl flies (motion from frame 0)
  6.1 / 6.6 / 7.1   red X + circled detail on cards 1, 2, 3
  7.7 - 9.9   card 4 glows green, the real dino slides onto its shadow, "ANSWER: 4!" + "1, 2, 3 OR 4?"
  9.9 - 10.5  fade to frame 0 (loop)

Usage:  python games/dino_shadow_01.py [--preview]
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

NAME = "dino_shadow_02"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.5
BEAT_NO = 68
STYLE = "house"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.26, 0.26), (0.20, 0.86, 0.46)
SKIN, BELLY, SPIKE = (0.24, 0.70, 0.58), (0.88, 0.94, 0.70), (1.0, 0.55, 0.18)
SIL = (0.15, 0.09, 0.08)
END_T, ANS_T, LOOP_T = 6.0, 7.7, 9.9
X_T = {0: 6.1, 2: 6.6, 3: 7.1}
ANSWER = 2                                    # card number of the exact shadow
# variant per card: 1 = 4 spikes, 2 = no horn, 3 = straight tail, 0 = the real dino
CARD_VAR = [1, 0, 2, 3]
CARD_NOTE = {1: "4 SPIKES", 2: "NO HORN", 3: "NO CURL"}
DIFF_AT = {1: (-40, -290), 2: (258, -300), 3: (-295, -150)}    # dino-local point of each difference
CARDS = [(300, 1090), (780, 1090), (300, 1390), (780, 1390)]
CW, CH = 420, 280
SC = 0.58                                     # shadow scale on the cards
BBC = (-20, -160)                             # dino bbox centre (local)
SW_, SH_, OX, OY = 720, 470, 380, 430         # cached dino surface size and local origin inside it

EMBERS = [(random.Random(k).uniform(560, 1080), random.Random(k + 30).uniform(0, 1), random.Random(k + 60).uniform(2, 5),
           random.Random(k + 90).uniform(60, 140)) for k in range(40)]
CONF = [(random.Random(k).uniform(-600, 600), random.Random(k + 50).uniform(-900, -250),
         random.Random(k + 9).choice((GOLD, RED, GREEN, (0.3, 0.7, 1), (1, 0.5, 0.8)))) for k in range(80)]


def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


# ---------------------------------------------------------------- the dinosaur (local coords, feet at y=0, faces right)
def dino(ctx, var=0, blink=False):
    spikes = (-160, -128, -96, -64) if var == 1 else (-160, -136, -112, -88, -64)
    for d in spikes:                                           # back spikes, behind the body
        a = math.radians(d)
        bx, by = 150 * math.cos(a), -150 + 110 * math.sin(a)
        nx, ny = math.cos(a) / 150, math.sin(a) / 110
        L = math.hypot(nx, ny)
        nx, ny = nx / L, ny / L
        tx, ty = -ny, nx
        form(ctx, [(bx - tx * 26 - nx * 8, by - ty * 26 - ny * 8), (bx + nx * 66, by + ny * 66),
                   (bx + tx * 26 - nx * 8, by + ty * 26 - ny * 8)], SPIKE, edge=2.5, k=0.02)
    # tail
    if var == 3:
        pts = [(-120, -140), (-210, -122), (-290, -104), (-345, -94)]
    else:
        pts = [(-120, -140), (-210, -122), (-275, -110), (-318, -132), (-322, -172), (-292, -190), (-268, -170),
               (-280, -150)]
    tube(ctx, pts[:3], 58, SKIN)
    tube(ctx, pts[1:], 30, SKIN)
    # far legs
    for x in (-40, 110):
        tube(ctx, [(x, -90), (x + 2, -18)], 50, darker(SKIN, 0.25))
        orb(ctx, x + 6, -14, 34, 16, darker(SKIN, 0.25), edge=2)
    # body
    orb(ctx, 0, -150, 150, 110, SKIN, edge=3)
    soft(ctx, 10, -105, 110, 50, BELLY, 0.85)
    for sx, sy, r in ((-60, -200, 16), (-10, -222, 12), (40, -200, 14), (-90, -160, 11), (60, -168, 10)):
        orb(ctx, sx, sy, r, r * 0.8, darker(SKIN, 0.3), edge=0, shine=0.2)
    # near legs
    for x in (-90, 60):
        tube(ctx, [(x, -80), (x + 2, -18)], 56, SKIN)
        orb(ctx, x + 8, -14, 38, 17, SKIN, edge=2)
        for k in (-14, 4, 22):
            orb(ctx, x + 8 + k, -8, 6, 5, WHITE, edge=1, shine=0.2)
    # neck + head
    tube(ctx, [(90, -190), (150, -214)], 74, SKIN)
    if var != 2:                                               # nose horn
        form(ctx, [(222, -280), (268, -332), (252, -266)], (0.98, 0.92, 0.78), edge=2.5, k=0.02)
    orb(ctx, 185, -215, 88, 74, SKIN, edge=3)
    orb(ctx, 238, -198, 46, 38, lighter(SKIN, 0.18), edge=0, shine=0.3)
    orb(ctx, 268, -206, 4, 4, darker(SKIN, 0.6), edge=0, shine=0)
    soft(ctx, 214, -186, 20, 12, (1, 0.45, 0.5), 0.75)
    if blink:
        line(ctx, [(186, -236), (200, -230), (214, -236)], 5, INK)
    else:
        orb(ctx, 200, -236, 20, 24, WHITE, edge=2, shine=0)
        orb(ctx, 206, -234, 11, 14, INK, edge=0, shine=0.5)
        orb(ctx, 202, -240, 4, 4, WHITE, edge=0, shine=0)
    line(ctx, [(222, -180), (240, -172), (262, -178)], 4, darker(SKIN, 0.65))


_CACHE = {}


def dino_surf(var, blink=False):
    key = (var, blink)
    if key not in _CACHE:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW_, SH_)
        c = cairo.Context(s)
        c.translate(OX, OY)
        dino(c, var, blink)
        _CACHE[key] = s
    return _CACHE[key]


def put_dino(ctx, x, y, s, var=0, blink=False, sil=None, alpha=1.0, rot=0.0):
    """Place the cached dino with its local origin (feet) at x, y."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    surf = dino_surf(var, blink)
    if sil is None:
        ctx.set_source_surface(surf, -OX, -OY)
        ctx.paint_with_alpha(alpha)
    else:
        ctx.set_source_rgba(*sil, alpha)
        ctx.mask_surface(surf, -OX, -OY)
    ctx.restore()


def card_origin(k):
    cx, cy = CARDS[k]
    return cx - BBC[0] * SC, cy + 12 - BBC[1] * SC


# ---------------------------------------------------------------- world
def sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 980)
    g.add_color_stop_rgb(0, 0.22, 0.10, 0.36)
    g.add_color_stop_rgb(0.45, 0.78, 0.30, 0.38)
    g.add_color_stop_rgb(0.8, 1.0, 0.62, 0.32)
    g.add_color_stop_rgb(1, 1.0, 0.80, 0.46)
    ctx.set_source(g)
    ctx.paint()
    soft(ctx, 300, 700, 200, 200, (1, 0.9, 0.6), 0.6)
    orb(ctx, 300, 700, 70, 70, (1.0, 0.88, 0.55), edge=0, shine=0.4)
    # far mountains
    for pts, c in (([(0, 760), (160, 600), (300, 690), (420, 610), (560, 720), (560, 980), (0, 980)], (0.45, 0.22, 0.40)),
                   ([(0, 820), (220, 700), (380, 790), (520, 730), (640, 980), (0, 980)], (0.34, 0.18, 0.32))):
        form(ctx, pts, c, edge=0, k=0.12)
    # volcano
    form(ctx, [(520, 980), (760, 560), (860, 560), (1100, 980)], (0.30, 0.16, 0.18),
         [(820, 600, 60, 40, (1, 0.45, 0.1), 0.8)], edge=0, k=0.04)
    for k in range(3):                                         # lava streams
        ph = (t * 0.25 + k * 0.33) % 1
        x0 = 790 + k * 25
        line(ctx, [(x0, 570), (x0 - 30 + k * 30, 700), (x0 - 60 + k * 50, 860)], 10, (1, 0.42 + 0.1 * k, 0.08), 0.9)
        soft(ctx, x0 - 30 + k * 30 * ph, 570 + 290 * ph, 18, 18, (1, 0.9, 0.3), 0.8)
    soft(ctx, 810, 560, 120, 50, (1, 0.5, 0.1), 0.8 + 0.2 * math.sin(t * 6))
    for k in range(7):                                         # smoke puffs rising
        ph = (t * 0.22 + k / 7) % 1
        x = 810 + 60 * math.sin(k * 2.1 + ph * 3) + ph * 120
        y = 540 - ph * 420
        r = 40 + 80 * ph
        orb(ctx, x, y, r, r * 0.8, (0.40 + 0.2 * ph, 0.32 + 0.2 * ph, 0.36 + 0.2 * ph), edge=0, shine=0.25)
    for x0, ph0, r, sp in EMBERS:                              # embers drifting up
        ph = (ph0 + t * sp / 600) % 1
        x = x0 + 30 * math.sin(t * 2 + x0)
        y = 900 - ph * 760
        soft(ctx, x, y, r * 2, r * 2, (1, 0.6, 0.2), 0.7 * (1 - ph))


def pterodactyl(ctx, t):
    x = -120 + (t * 150) % 1400
    y = 470 + 30 * math.sin(t * 1.6)
    fl = math.sin(t * 9)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(0.8, 0.8)
    col = (0.55, 0.28, 0.42)
    for s in (-1, 1):
        form(ctx, [(0, 0), (s * 40, -10 - 30 * fl), (s * 110, -20 - 60 * fl), (s * 60, 12)], darker(col, 0.1 if s > 0 else 0.3),
             edge=1.5, k=0.08)
    orb(ctx, 0, 4, 34, 14, col, edge=1.5)
    form(ctx, [(28, -2), (62, -12), (92, -2), (60, 6)], (1, 0.78, 0.3), edge=1.5, k=0.05)
    form(ctx, [(30, -8), (10, -30), (24, -6)], col, edge=1.5, k=0.05)
    orb(ctx, 40, -4, 4, 4, WHITE, edge=0, shine=0)
    ctx.restore()


def jungle(ctx, t):
    # ground the dino stands on
    g = cairo.LinearGradient(0, 860, 0, H)
    g.add_color_stop_rgb(0, 0.40, 0.44, 0.18)
    g.add_color_stop_rgb(0.15, 0.28, 0.32, 0.14)
    g.add_color_stop_rgb(1, 0.10, 0.12, 0.06)
    ctx.set_source(g)
    form(ctx, [(0, 900), (200, 880), (500, 892), (800, 876), (1080, 890), (1080, H), (0, H)], (0.32, 0.36, 0.16),
         edge=0, k=0.1)
    # palm tree + ferns on the left
    sway = 0.04 * math.sin(t * 1.5)
    tube(ctx, [(70, 930), (90, 780), (120, 640), (150, 520)], 30, (0.45, 0.30, 0.18))
    ctx.save()
    ctx.translate(150, 520)
    ctx.rotate(sway)
    for a in (-2.8, -2.2, -1.5, -0.8, -0.2):
        line(ctx, [(0, 0), (110 * math.cos(a), 110 * math.sin(a) - 20), (190 * math.cos(a), 190 * math.sin(a) + 50)], 26,
             (0.14, 0.52, 0.26))
        line(ctx, [(0, 0), (110 * math.cos(a), 110 * math.sin(a) - 20), (190 * math.cos(a), 190 * math.sin(a) + 50)], 8,
             (0.30, 0.72, 0.36))
    ctx.restore()
    for fx, fy, sc in ((20, 930, 1.0), (980, 920, 0.9), (1060, 940, 1.1)):
        for k in range(6):
            a = -math.pi / 2 + (k - 2.5) * 0.38 + 0.05 * math.sin(t * 2 + k)
            line(ctx, [(fx, fy), (fx + 70 * sc * math.cos(a), fy + 70 * sc * math.sin(a) - 10),
                       (fx + 130 * sc * math.cos(a), fy + 130 * sc * math.sin(a) + 30)], 16, (0.16, 0.48, 0.24))
    # lower ground (under the Shorts UI, decoration only): rocks, ferns, footprints
    for rx, ry, r in ((120, 1640, 60), (300, 1760, 40), (860, 1700, 70), (620, 1840, 50)):
        orb(ctx, rx, ry, r * 1.4, r, (0.42, 0.38, 0.34), edge=2)
    for fx, fy in ((40, 1610), (1040, 1620), (480, 1700)):
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.45 + 0.05 * math.sin(t * 2 + k + fx)
            line(ctx, [(fx, fy), (fx + 60 * math.cos(a), fy + 60 * math.sin(a) - 10),
                       (fx + 110 * math.cos(a), fy + 110 * math.sin(a) + 25)], 14, (0.18, 0.44, 0.22))
    for k, (px, py) in enumerate(((200, 1580), (330, 1620), (460, 1580), (590, 1620), (720, 1580))):
        for d in (-14, 0, 14):
            orb(ctx, px + d, py - 18 + abs(d) * 0.5, 6, 9, (0.22, 0.24, 0.10), edge=0, shine=0)
        orb(ctx, px, py, 18, 14, (0.22, 0.24, 0.10), edge=0, shine=0)
    # bones + eggs nest for flavour (far from cards)
    for ex in (930, 960, 945):
        orb(ctx, ex, 905 - (10 if ex == 945 else 0), 16, 20, (0.96, 0.92, 0.80), edge=1.5)


def stone(ctx, k, t, state):
    """Stone tablet card with the shadow. state: 0 normal, 1 wrong, 2 right."""
    cx, cy = CARDS[k]
    bump = 1 + 0.025 * math.sin(t * 4 + k * 1.7) * (t < END_T)
    if state == 2:
        bump = 1 + 0.06 * ease_out_back(clamp((t - ANS_T) / 0.3))
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(bump, bump)
    ctx.translate(-cx, -cy)
    x, y = cx - CW / 2, cy - CH / 2
    if state == 2:
        soft(ctx, cx, cy, CW * 0.75, CH * 0.75, GREEN, 0.7)
    box(ctx, x, y, CW, CH, 28, (0.80, 0.70, 0.52), [(x + 80, y + 50, 120, 60, (1, 0.95, 0.8), 0.5)], edge=4)
    rrect(ctx, x + 12, y + 12, CW - 24, CH - 24, 20)
    ctx.set_source_rgba(0.35, 0.25, 0.15, 0.5)
    ctx.set_line_width(3)
    ctx.stroke()
    rnd = random.Random(k)
    for _ in range(3):                                         # cracks
        px, py = x + rnd.uniform(30, CW - 30), y + rnd.uniform(30, CH - 30)
        line(ctx, [(px, py), (px + rnd.uniform(-30, 30), py + rnd.uniform(10, 30)),
                   (px + rnd.uniform(-40, 40), py + rnd.uniform(30, 50))], 2, (0.45, 0.35, 0.22), 0.6)
    ox, oy = card_origin(k)
    put_dino(ctx, ox, oy, SC, CARD_VAR[k], sil=SIL)
    if state == 2 and t >= ANS_T + 0.15:                       # real dino lands on its shadow
        u = ease(clamp((t - ANS_T - 0.15) / 0.45))
        put_dino(ctx, ox, oy - 60 * (1 - u), SC, 0, alpha=u)
    # number badge
    col = GREEN if state == 2 else (0.6, 0.6, 0.6) if state == 1 else GOLD
    orb(ctx, x + 40, y + 40, 34, 34, col, edge=3)
    text(ctx, str(k + 1), x + 40, y + 42, 50, INK)
    if state == 1:
        dx, dy = DIFF_AT[CARD_VAR[k]]
        px, py = ox + dx * SC, oy + dy * SC
        u = clamp((t - X_T[k]) / 0.25)
        ctx.arc(px, py, 44, -math.pi / 2, -math.pi / 2 + math.tau * u)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(9)
        ctx.stroke()
        rrect(ctx, x + CW - 170, y + CH - 62, 150, 46, 14)
        ctx.set_source_rgba(0.55, 0.05, 0.08, 0.92 * u)
        ctx.fill()
        text(ctx, CARD_NOTE[CARD_VAR[k]], x + CW - 95, y + CH - 39, 34, WHITE, alpha=u)
    ctx.restore()
    if state == 1:                                             # red X over a wrong card
        u = clamp((t - X_T[k] - 0.15) / 0.2)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for a, b in (((x + 120, y + 60), (x + 300, y + 220)), ((x + 300, y + 60), (x + 120, y + 220))):
            ctx.move_to(*a)
            ctx.line_to(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            ctx.set_source_rgba(*RED, 0.85)
            ctx.set_line_width(14)
            ctx.stroke()


def draw_scene(ctx, t):
    sky(ctx, t)
    pterodactyl(ctx, t)
    jungle(ctx, t)
    # the real dino: bobbing walk in place, blinks, hops on the answer
    hop = 0.0
    if t >= ANS_T:
        q = (t - ANS_T) * 2.2
        hop = 50 * abs(math.sin(q * math.pi)) * (q < 4)
    bob = 7 * abs(math.sin(t * 5))
    blink = (t % 2.3) < 0.12 and t > 0.5
    ctx.save()
    soft(ctx, 540, 912, 220, 26, (0, 0, 0), 0.45)
    ctx.restore()
    put_dino(ctx, 548, 905 - bob - hop, 0.92, 0, blink=blink, rot=0.03 * math.sin(t * 5))

    # stone tablets
    for k in range(4):
        st = 0
        if k in X_T and t >= X_T[k]:
            st = 1
        if k == ANSWER - 1 and t >= ANS_T:
            st = 2
        stone(ctx, k, t, st)

    # header + timer
    soft(ctx, 540, 190, 640, 180, (0.08, 0.0, 0.1), 0.55)
    pop(ctx, "99% MISS THIS!", 540, 158, 122, GOLD, 1 + 0.03 * math.sin(t * 6), 15)
    text(ctx, "WHICH SHADOW IS EXACT?", 540, 262, 64, WHITE, stroke=INK, sw=11)
    rem = clamp(1 - t / END_T)
    rrect(ctx, 140, 316, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.25)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 316, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()
        sec = int(math.ceil(END_T - t))
        pop(ctx, str(sec), 540, 430, 90, WHITE, 1 + 0.12 * (1 - ((END_T - t) % 1)), 12)
    elif t < ANS_T:
        pop(ctx, "TIME UP!", 540, 430, 96, (1, 0.5, 0.4), ease_out_back(clamp((t - END_T) / 0.25)), 14)
    else:
        u = ease_out_back(clamp((t - ANS_T) / 0.3))
        soft(ctx, 540, 470, 520, 120, (0.1, 0, 0.1), 0.6 * min(1, u))
        pop(ctx, "ANSWER: 2!", 540, 420, 120, (0.45, 1.0, 0.60), u, 16)
        pop(ctx, "DID YOU GET IT? 1, 2, 3 OR 4?", 540, 515, 56, WHITE,
            ease_out_back(clamp((t - ANS_T - 0.3) / 0.3)), 11)
        for k, (vx, vy, c) in enumerate(CONF):
            q = t - ANS_T
            ctx.save()
            ctx.translate(780 + vx * q * (1 - 0.2 * q), 1300 + vy * q + 620 * q * q)
            ctx.rotate(q * 7 + k)
            ctx.scale(1, max(0.15, abs(math.cos(q * 9 + k))))
            ctx.rectangle(-11, -7, 22, 14)
            ctx.set_source_rgba(*c, clamp((1.8 - q) / 0.5))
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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=66, breaks=[(END_T, ANS_T)], build=(3.5, END_T)), 0, 0.46)
    for k in range(6):
        put(tone([980 if k < 3 else 1320], 0.09, 28, 0.24), k + 0.02)
    # little roar at the start
    d = int(SR * 0.5)
    tt = np.arange(d) / SR
    put((np.sin(2 * np.pi * (180 - 80 * tt) * tt) * 0.5 + noise(0.5, 6, 3)[:d] * 0.6) * np.exp(-tt * 5) *
        np.clip(tt / 0.03, 0, 1), 0.05, 0.35)
    for at in X_T.values():
        put(tone([220, 233], 0.28, 8, 0.32), at + 0.1)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.6, 6, 0.30), ANS_T + j * 0.07)
    put(noise(0.7, 3, 8) * np.linspace(1, 0, int(SR * 0.7)) ** 2, ANS_T - 0.1, 0.3)
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for nm, t in (("p00_hook", 0.0), ("p01_mid", 3.0), ("p02_marks", 7.4), ("p03_ans", 8.8), ("p04_loop", 10.3)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, nm + ".png"))
    draw_frame(ctx, 2.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: 99% Miss This! Which Dino Shadow Is Exact? #shorts\n\n"
            "DESCRIPTION:\n"
            "Look closely at the dinosaur's spikes, horn, and tail!\n"
            "Only 1 of the 4 shadows matches pixel-for-pixel — comment 1, 2, 3 or 4!\n\n"
            "#shorts #puzzle #shadowpuzzle #eyetest #brainteaser #riddle\n\n"
            "TAGS: dino shadow puzzle, find exact shadow, eye test shorts, spot the difference, brain teaser, visual riddle, 99 percent fail, brainblitz\n\n"
            "PINNED COMMENT: Did you spot the missing horn and extra spike before time ran out? Comment 1, 2, 3 or 4!\n"
        )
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
