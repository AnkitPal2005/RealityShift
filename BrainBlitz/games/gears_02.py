"""Brain Blitz gears_01 - "UP OR DOWN?" gear + belt puzzle (new format: gears, not BODMAS/pipes/maze).

A kitten sits in a bucket at the bottom of a well. A crank turns gear 1 CLOCKWISE (big arrow).
  Gear 1 (crank) cw -> meshes gear 2 -> ccw -> meshes gear 3 -> cw
  Gear 3 carries a small pulley (same axle, cw). A CROSSED belt runs from that pulley to the well drum.
  A crossed belt reverses direction -> the drum turns COUNTER-clockwise.
  The rope hangs from the RIGHT side of the drum; a ccw drum moves its right side UP -> bucket goes UP.
Traps: (a) the crossed belt (miss it -> drum cw -> "DOWN"),
       (b) a fourth gear top-right that does NOT touch gear 3 (count it -> parity flips).
Answer: UP (the kitten is saved).

Timeline: 0-6 countdown | 6-15.5 gears turn, arrows pop gear by gear, bucket rises |
          15.5-20.5 answer | 20.5-25 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/gears_01.py            -> output/gears_01/gears_01.mp4
        python games/gears_01.py --preview  -> preview stills only
"""
import os
import sys
import math
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, text, rrect, fill_outline, INK  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "gears_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 10
STYLE = "chiptune"      # maze_01 used phonk - never the same style twice in a row
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.80, 0.45)
YEL = (1.0, 0.92, 0.35)
BELT = (0.22, 0.20, 0.26)
WOOD = (0.62, 0.42, 0.24)
STONE = (0.70, 0.70, 0.74)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 6.0, 15.6, 20.6, 25.0
MOVE0, MOVE1 = 11.7, 15.0          # crank turns only after the arrows explain

PITCH = 26.0


def rad(n):
    return n * PITCH / (2 * math.pi)


# gears: centre, teeth, colour
G = [
    dict(c=(200, 560), n=24, col=(1.00, 0.62, 0.15)),          # 1 crank
    dict(c=None, n=18, col=(0.20, 0.55, 0.95)),                # 2
    dict(c=None, n=26, col=(0.62, 0.38, 0.90)),                # 3 (+ pulley)
]
for g in G:
    g["r"] = rad(g["n"])
G[1]["c"] = (G[0]["c"][0] + G[0]["r"] + G[1]["r"], 560)
G[2]["c"] = (G[1]["c"][0] + G[1]["r"] + G[2]["r"], 560)
DECOY = dict(n=16, col=(0.95, 0.30, 0.45))
DECOY["r"] = rad(DECOY["n"])
_gap = 26                           # visible gap between tooth tips of gear 3 and the decoy
_d = G[2]["r"] + DECOY["r"] + 2 * 9 + _gap
_phi = math.radians(-35)
DECOY["c"] = (G[2]["c"][0] + _d * math.cos(_phi), G[2]["c"][1] + _d * math.sin(_phi))

PUL_R = 60                          # pulley on gear 3's axle
DRUM_C, DRUM_R = (G[2]["c"][0], 1010), 60
ROPE_X = DRUM_C[0] + DRUM_R
WELL_L, WELL_R, RIM_Y, SHAFT_BOT = 470, 790, 1330, 1800
BUCKET_W, BUCKET_H = 130, 110
BUCKET_Y0, BUCKET_Y1 = 1640, 1170   # bucket top y: start (deep) and end (lifted)

# total pulley turn so the bucket rises BUCKET_Y0 - BUCKET_Y1 (rope on the drum: rise = PUL_R * theta3)
TH3_TOTAL = (BUCKET_Y0 - BUCKET_Y1) / PUL_R
TH1_TOTAL = TH3_TOTAL * G[2]["r"] / G[0]["r"]


def motion(t):
    return ease((t - MOVE0) / (MOVE1 - MOVE0))


def theta1(t):
    return TH1_TOTAL * motion(t)          # positive = clockwise on screen


def mesh_phase(a, b, th_a0):
    """Start angle of gear b so its gaps sit on gear a's teeth at the contact point."""
    ax, ay = a["c"]
    bx, by = b["c"]
    phi = math.atan2(by - ay, bx - ax)
    return phi + math.pi - math.pi / b["n"] - (a["r"] / b["r"]) * (th_a0 - phi)


TH0 = [0.0, 0.0, 0.0]
TH0[1] = mesh_phase(G[0], G[1], TH0[0])
TH0[2] = mesh_phase(G[1], G[2], TH0[1])
DECOY_TH = 0.37


def gear_angles(t):
    a1 = theta1(t)
    a2 = -a1 * G[0]["r"] / G[1]["r"]
    a3 = a1 * G[0]["r"] / G[2]["r"]
    drum = -a3 * PUL_R / DRUM_R          # crossed belt: opposite direction
    return [TH0[0] + a1, TH0[1] + a2, TH0[2] + a3], drum, a3


def bucket_top(t):
    return BUCKET_Y0 - PUL_R * gear_angles(t)[2]


# sanity checks of the logic
_a, _drum, _a3 = gear_angles(MOVE1)
assert _a[0] - TH0[0] > 0 and _a[1] - TH0[1] < 0 and _a3 > 0 and _drum < 0
assert bucket_top(MOVE1) < bucket_top(MOVE0)          # up
assert math.hypot(DECOY["c"][0] - G[2]["c"][0], DECOY["c"][1] - G[2]["c"][1]) > G[2]["r"] + DECOY["r"] + 18

# arrows pop one by one during the reveal
STEP_T = [6.4, 7.4, 8.4, 9.4, 10.4, 11.3]


# ----------------------------------------------------------------- drawing
def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


def gear_path(ctx, cx, cy, r, n, th):
    ro, ri = r + 9, r - 9
    ctx.new_path()
    for k in range(n):
        a0 = th + 2 * math.pi * k / n
        hw = math.pi / n
        pts = [(ri, a0 - hw * 1.0), (ro, a0 - hw * 0.55), (ro, a0 + hw * 0.55), (ri, a0 + hw * 1.0)]
        for j, (rr, aa) in enumerate(pts):
            x, y = cx + rr * math.cos(aa), cy + rr * math.sin(aa)
            if k == 0 and j == 0:
                ctx.move_to(x, y)
            else:
                ctx.line_to(x, y)
    ctx.close_path()


def draw_gear(ctx, g, th, label=None, dim=False):
    cx, cy = g["c"]
    r, n = g["r"], g["n"]
    gear_path(ctx, cx, cy, r, n, th)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    fill_outline(ctx, g["col"], 5)
    ctx.new_path()                                   # inner ring
    ctx.arc(cx, cy, r * 0.62, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.28)
    ctx.fill()
    for k in range(4):                               # spoke holes (show rotation)
        a = th + k * math.pi / 2 + math.pi / 4
        ctx.new_path()
        ctx.arc(cx + r * 0.42 * math.cos(a), cy + r * 0.42 * math.sin(a), r * 0.13, 0, 2 * math.pi)
        ctx.set_source_rgb(*ln.PAPER)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3.5)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(cx, cy, 14, 0, 2 * math.pi)
    fill_outline(ctx, (0.85, 0.85, 0.9), 4)
    if label:
        ctx.new_path()
        ctx.arc(cx, cy, 0, 0, 1)


def badge(ctx, x, y, s, col, rr=30):
    ctx.new_path()
    ctx.arc(x, y, rr, 0, 2 * math.pi)
    fill_outline(ctx, col, 4)
    text(ctx, s, x, y + 2, rr * 1.25, WHITE, stroke=INK, sw=5)


def curved_arrow(ctx, cx, cy, r, a0, a1, col, w=12, alpha=1.0):
    """Arc arrow from a0 to a1 (a1 > a0 = clockwise on screen)."""
    ctx.save()
    ctx.new_path()
    if a1 > a0:
        ctx.arc(cx, cy, r, a0, a1)
    else:
        ctx.arc_negative(cx, cy, r, a0, a1)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*INK, alpha)
    ctx.set_line_width(w + 8)
    ctx.stroke_preserve()
    ctx.set_source_rgba(*col, alpha)
    ctx.set_line_width(w)
    ctx.stroke()
    sgn = 1 if a1 > a0 else -1
    tx, ty = cx + r * math.cos(a1), cy + r * math.sin(a1)
    dx, dy = -math.sin(a1) * sgn, math.cos(a1) * sgn          # tangent in travel direction
    nx, ny = math.cos(a1), math.sin(a1)
    s = w * 2.3
    ctx.new_path()
    ctx.move_to(tx + dx * s, ty + dy * s)
    ctx.line_to(tx + nx * s * 0.9, ty + ny * s * 0.9)
    ctx.line_to(tx - nx * s * 0.9, ty - ny * s * 0.9)
    ctx.close_path()
    ctx.set_source_rgba(*col, alpha)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, alpha)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()


def internal_tangents(c1, r1, c2, r2):
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    al = math.atan2(dy, dx)
    be = math.acos((r1 + r2) / d)
    out = []
    for s in (1, -1):
        a = al + s * be
        p1 = (c1[0] + r1 * math.cos(a), c1[1] + r1 * math.sin(a))
        p2 = (c2[0] + r2 * math.cos(a + math.pi), c2[1] + r2 * math.sin(a + math.pi))
        out.append((p1, p2))
    return out


def draw_belt(ctx, t, a3):
    lines = internal_tangents(G[2]["c"], PUL_R + 6, DRUM_C, DRUM_R + 6)
    for p1, p2 in lines:
        for lw, c in ((22, INK), (14, BELT)):
            ctx.new_path()
            ctx.move_to(*p1)
            ctx.line_to(*p2)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_source_rgb(*c)
            ctx.set_line_width(lw)
            ctx.stroke()
        # moving dashes show the belt running
        ctx.new_path()
        ctx.move_to(*p1)
        ctx.line_to(*p2)
        ctx.set_dash([14, 22], -a3 * PUL_R)
        ctx.set_source_rgba(1, 1, 1, 0.55)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.set_dash([])


def draw_pulley(ctx, cx, cy, r, th, col):
    ctx.new_path()
    ctx.arc(cx, cy, r + 6, 0, 2 * math.pi)
    ctx.set_source_rgb(*BELT)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(cx, cy, r - 4, 0, 2 * math.pi)
    fill_outline(ctx, col, 4)
    for k in range(3):
        a = th + k * 2 * math.pi / 3
        ctx.new_path()
        ctx.move_to(cx, cy)
        ctx.line_to(cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a))
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(6)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(cx, cy, 10, 0, 2 * math.pi)
    fill_outline(ctx, (0.85, 0.85, 0.9), 3)


def draw_well_back(ctx):
    # shaft (cut-away view)
    ctx.new_path()
    ctx.rectangle(WELL_L, RIM_Y, WELL_R - WELL_L, SHAFT_BOT - RIM_Y)
    ctx.set_source_rgb(0.30, 0.27, 0.32)
    ctx.fill()
    for row, y in enumerate(range(RIM_Y + 20, SHAFT_BOT, 52)):     # bricks inside
        off = 0 if row % 2 else 40
        for x in range(WELL_L - 40 + off, WELL_R, 80):
            ctx.new_path()
            rrect(ctx, max(WELL_L + 4, x), y, 72 - max(0, WELL_L + 4 - x), 44, 6)
            ctx.set_source_rgba(1, 1, 1, 0.06)
            ctx.fill()
    ctx.new_path()                                    # water at the bottom
    ctx.rectangle(WELL_L, SHAFT_BOT - 70, WELL_R - WELL_L, 70)
    ctx.set_source_rgb(0.22, 0.55, 0.92)
    ctx.fill()
    # posts + cross beam (drum axle)
    for x in (WELL_L - 10, WELL_R - 30):
        ctx.new_path()
        rrect(ctx, x, DRUM_C[1] - 40, 40, RIM_Y - DRUM_C[1] + 40, 8)
        fill_outline(ctx, WOOD, 5)
    ctx.new_path()
    rrect(ctx, WELL_L - 30, DRUM_C[1] - 14, WELL_R - WELL_L + 60, 28, 10)
    fill_outline(ctx, (0.52, 0.34, 0.18), 5)


def draw_well_front(ctx):
    for x0, x1 in ((WELL_L - 70, WELL_L), (WELL_R, WELL_R + 70)):     # side walls
        ctx.new_path()
        ctx.rectangle(x0, RIM_Y - 40, x1 - x0, SHAFT_BOT - RIM_Y + 60)
        fill_outline(ctx, STONE, 5)
        for y in range(RIM_Y, SHAFT_BOT, 70):
            ctx.new_path()
            ctx.move_to(x0, y)
            ctx.line_to(x1, y)
            ctx.set_source_rgba(*INK, 0.35)
            ctx.set_line_width(3)
            ctx.stroke()
    ctx.new_path()                                                    # ground line
    ctx.rectangle(0, SHAFT_BOT + 20, W, H - SHAFT_BOT - 20)
    ctx.set_source_rgb(0.55, 0.78, 0.42)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.new_path()
    ctx.rectangle(0, RIM_Y + 20, WELL_L - 70, SHAFT_BOT - RIM_Y)
    ctx.set_source_rgb(0.55, 0.78, 0.42)
    ctx.fill()
    ctx.new_path()
    ctx.rectangle(WELL_R + 70, RIM_Y + 20, W - WELL_R - 70, SHAFT_BOT - RIM_Y)
    ctx.set_source_rgb(0.55, 0.78, 0.42)
    ctx.fill()
    for x0, x1 in ((0, WELL_L - 70), (WELL_R + 70, W)):
        ctx.new_path()
        ctx.move_to(x0, RIM_Y + 20)
        ctx.line_to(x1, RIM_Y + 20)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5)
        ctx.stroke()


def draw_kitten(ctx, cx, cy, t, happy):
    fur = (0.98, 0.70, 0.35)
    for s in (-1, 1):                                             # ears
        ctx.new_path()
        ctx.move_to(cx + s * 18, cy - 30)
        ctx.line_to(cx + s * 40, cy - 66)
        ctx.line_to(cx + s * 48, cy - 18)
        ctx.close_path()
        fill_outline(ctx, fur, 4)
    ctx.new_path()
    ctx.arc(cx, cy, 44, 0, 2 * math.pi)
    fill_outline(ctx, fur, 4.5)
    for s in (-1, 1):
        ex, ey = cx + s * 17, cy - 6
        if happy:
            ctx.new_path()
            ctx.arc(ex, ey + 4, 9, math.pi * 1.1, math.pi * 1.9)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(4.5)
            ctx.stroke()
        else:
            ctx.new_path()
            ctx.arc(ex, ey, 9, 0, 2 * math.pi)
            ctx.set_source_rgb(*INK)
            ctx.fill()
            ctx.new_path()
            ctx.arc(ex + 3, ey - 3, 3, 0, 2 * math.pi)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
            # tear
            ctx.new_path()
            ctx.arc(ex + s * 4, ey + 16 + 4 * ((t * 1.3) % 1), 4, 0, 2 * math.pi)
            ctx.set_source_rgba(0.35, 0.65, 1.0, 0.9)
            ctx.fill()
    ctx.new_path()
    ctx.arc(cx, cy + 10, 5, 0, 2 * math.pi)
    ctx.set_source_rgb(0.95, 0.45, 0.55)
    ctx.fill()
    ctx.new_path()
    if happy:
        ctx.arc(cx, cy + 14, 13, 0.1 * math.pi, 0.9 * math.pi)
    else:
        ctx.arc(cx, cy + 30, 10, 1.15 * math.pi, 1.85 * math.pi)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4)
    ctx.stroke()
    for s in (-1, 1):                                             # whiskers
        for k in (-1, 1):
            ctx.new_path()
            ctx.move_to(cx + s * 26, cy + 12)
            ctx.line_to(cx + s * 62, cy + 6 + k * 10)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(2.5)
            ctx.stroke()
    if happy:
        for s in (-1, 1):                                        # paws up
            ctx.new_path()
            ctx.arc(cx + s * 62, cy - 30 - 6 * math.sin(t * 9 + s), 16, 0, 2 * math.pi)
            fill_outline(ctx, fur, 4)


def draw_bucket(ctx, t):
    top = bucket_top(t)
    cx = ROPE_X
    happy = t >= MOVE1
    draw_kitten(ctx, cx, top - 18, t, happy)
    ctx.new_path()                                                 # bucket body
    ctx.move_to(cx - BUCKET_W / 2, top)
    ctx.line_to(cx + BUCKET_W / 2, top)
    ctx.line_to(cx + BUCKET_W / 2 - 16, top + BUCKET_H)
    ctx.line_to(cx - BUCKET_W / 2 + 16, top + BUCKET_H)
    ctx.close_path()
    fill_outline(ctx, (0.40, 0.66, 0.85), 5)
    for y in (top + 28, top + 78):
        ctx.new_path()
        ctx.move_to(cx - BUCKET_W / 2 + 6, y)
        ctx.line_to(cx + BUCKET_W / 2 - 6, y)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.new_path()                                                 # handle
    ctx.arc(cx, top, BUCKET_W / 2 - 4, math.pi, 2 * math.pi)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    return top


def draw_rope(ctx, top):
    ctx.new_path()
    ctx.move_to(ROPE_X, DRUM_C[1])
    ctx.line_to(ROPE_X, top - BUCKET_W / 2 + 4)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(9)
    ctx.stroke_preserve()
    ctx.set_source_rgb(0.86, 0.74, 0.50)
    ctx.set_line_width(5)
    ctx.stroke()


def draw_drum(ctx, th):
    cx, cy = DRUM_C
    ctx.new_path()
    ctx.arc(cx, cy, DRUM_R + 6, 0, 2 * math.pi)
    ctx.set_source_rgb(*BELT)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(cx, cy, DRUM_R - 4, 0, 2 * math.pi)
    fill_outline(ctx, WOOD, 4)
    for k in range(5):                                             # rope coils + spokes rotate
        a = th + k * 2 * math.pi / 5
        ctx.new_path()
        ctx.move_to(cx, cy)
        ctx.line_to(cx + (DRUM_R - 8) * math.cos(a), cy + (DRUM_R - 8) * math.sin(a))
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(cx, cy, 12, 0, 2 * math.pi)
    fill_outline(ctx, (0.85, 0.85, 0.9), 3)


def draw_crank(ctx, th1, t):
    cx, cy = G[0]["c"]
    hr = 66
    hx, hy = cx + hr * math.cos(th1 - math.pi / 2), cy + hr * math.sin(th1 - math.pi / 2)
    ctx.new_path()
    ctx.move_to(cx, cy)
    ctx.line_to(hx, hy)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(22)
    ctx.stroke_preserve()
    ctx.set_source_rgb(0.85, 0.85, 0.9)
    ctx.set_line_width(13)
    ctx.stroke()
    ctx.new_path()
    ctx.arc(hx, hy, 22, 0, 2 * math.pi)
    fill_outline(ctx, RED, 5)
    # cartoon glove on the knob
    ctx.new_path()
    ctx.arc(hx - 4, hy - 30, 24, 0, 2 * math.pi)
    fill_outline(ctx, WHITE, 4.5)
    for k in range(3):
        ctx.new_path()
        ctx.move_to(hx - 16 + k * 11, hy - 48)
        ctx.line_to(hx - 16 + k * 11, hy - 36)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3)
        ctx.stroke()


def draw_kid(ctx, t):
    """Worried kid next to the well; cheers when the kitten comes up."""
    cheer = t >= MOVE1
    hx, hy = 210, 1575
    ctx.new_path()
    rrect(ctx, hx - 90, hy + 45, 180, 160, 40)
    fill_outline(ctx, (0.95, 0.40, 0.45), 5)
    if cheer:
        for sgn in (-1, 1):
            ln.limb(ctx, [(hx + sgn * 70, hy + 70), (hx + sgn * 120, hy - 0),
                          (hx + sgn * 128, hy - 70 - 8 * math.sin(t * 10))], (0.80, 0.58, 0.42), 22)
    else:
        for sgn in (-1, 1):                                       # hands on cheeks
            ln.limb(ctx, [(hx + sgn * 72, hy + 80), (hx + sgn * 98, hy + 40), (hx + sgn * 52, hy + 18)],
                    (0.80, 0.58, 0.42), 22)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.scale(2.0, 2.0)
    ctx.translate(-hx, -hy)
    ctx.new_path()
    ctx.arc(hx, hy, 30, 0, 2 * math.pi)
    fill_outline(ctx, (0.80, 0.58, 0.42), 3.5)
    if t < PICK_END:
        look = (0.6 + 0.4 * math.sin(t * 1.4), -0.6)
        expr = ((4, -2), "wavy")
    elif not cheer:
        look = (1.0, 0.3)
        expr = ((4, -2), "o")
    else:
        look = (0.6, 0.1)
        expr = ((2, 0), "grin")
    ln.draw_face(ctx, hx - 7, hy, look, expr, False)
    ln.draw_hair(ctx, "spiky", hx, hy, (0.12, 0.10, 0.14))
    ctx.restore()


def sticker(ctx, x, y, s, col, k=1.0, size=40):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = ln.text_w(ctx, s, size) + 34
    ctx.new_path()
    rrect(ctx, -w / 2, -size * 0.75, w, size * 1.5, 16)
    fill_outline(ctx, col, 4)
    text(ctx, s, 0, 2, size, WHITE, stroke=INK, sw=5)
    ctx.restore()


def draw_reveal_marks(ctx, t, ang, drum_th):
    """Direction arrows pop gear by gear, the decoy gets an X, the belt gets a CROSSED tag."""
    if t < STEP_T[0] or t >= PROMPT_T:
        return
    k = [ease_out_back((t - s) / 0.35) for s in STEP_T]
    spin = (t * 1.5) % (2 * math.pi)
    # gear 1 cw, gear 2 ccw, gear 3 cw
    dirs = [1, -1, 1]
    for i in range(3):
        if k[i] <= 0:
            continue
        cx, cy = G[i]["c"]
        r = G[i]["r"] + 34
        a0 = -2.4 if i != 1 else 2.2
        span = 1.5 * dirs[i]
        curved_arrow(ctx, cx, cy, r, a0, a0 + span, GREEN if i != 1 else (0.98, 0.55, 0.15), w=10,
                     alpha=min(1, k[i]))
    if k[3] > 0:                                                    # decoy NOT touching
        dx, dy = DECOY["c"]
        ctx.save()
        ctx.translate(dx, dy)
        ctx.scale(k[3], k[3])
        for s in (-1, 1):
            ctx.new_path()
            ctx.move_to(-46, -46 * s)
            ctx.line_to(46, 46 * s)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(24)
            ctx.stroke_preserve()
            ctx.set_source_rgb(*RED)
            ctx.set_line_width(14)
            ctx.stroke()
        ctx.restore()
        sticker(ctx, min(W - 160, DECOY["c"][0] + 120), DECOY["c"][1] + DECOY["r"] + 50, "NOT TOUCHING", RED,
                k[3], 34)
    if k[4] > 0:                                                    # crossed belt flips it
        cross_y = (G[2]["c"][1] * DRUM_R + DRUM_C[1] * PUL_R) / (PUL_R + DRUM_R)
        ctx.new_path()
        ctx.arc(DRUM_C[0], cross_y, 52 + 4 * math.sin(t * 8), 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.85, 0.1, min(1, k[4]))
        ctx.set_line_width(9)
        ctx.stroke()
        sticker(ctx, DRUM_C[0] - 225, cross_y, "CROSSED = FLIP!", (0.98, 0.55, 0.15), k[4], 36)
    if k[5] > 0:                                                    # drum counter-clockwise -> rope up
        curved_arrow(ctx, DRUM_C[0], DRUM_C[1], DRUM_R + 34, 0.9, -0.6, GREEN, w=10, alpha=min(1, k[5]))
        ax = ROPE_X + 70
        ay = 1150 - 30 * ((t * 1.5) % 1)
        ctx.save()
        ctx.translate(ax, ay)
        ctx.scale(min(1, k[5]), min(1, k[5]))
        ctx.new_path()
        ctx.move_to(0, -50)
        ctx.line_to(34, 0)
        ctx.line_to(12, 0)
        ctx.line_to(12, 50)
        ctx.line_to(-12, 50)
        ctx.line_to(-12, 0)
        ctx.line_to(-34, 0)
        ctx.close_path()
        fill_outline(ctx, GREEN, 5)
        ctx.restore()


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 500, 100, 640 * pulse, 110)
        text(ctx, "UP OR DOWN?", 500, 98, 96 * pulse, INK)
        s = "WHICH WAY WILL THE BUCKET GO?"
        text(ctx, s, 500, 200, fit(ctx, s, 52, 780), YEL, stroke=INK, sw=6)
        left = PICK_END - t
        cx, cy, r = 985, 205, 58
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(6, max(1, math.ceil(left)))), cx, cy + 3, 60, INK)
    elif t < ANS_T:
        s = "FOLLOW THE TURNS..." if t < MOVE0 else "NOW TURN THE CRANK!"
        hl(ctx, 540, 100, 680, 100)
        text(ctx, s, 540, 98, fit(ctx, s, 72, 640), INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 100, 680 * k, 110, col=(0.55, 0.95, 0.60))
        text(ctx, "IT GOES UP!", 540, 98, 92 * k, INK)
        s = "THE CROSSED BELT FLIPS THE TURN"
        text(ctx, s, 540, 200, fit(ctx, s, 50, 960), WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 100, 820 * k * pulse, 110)
        s = "DID YOU SAY UP OR DOWN?"
        text(ctx, s, 540, 98, fit(ctx, s, 76, 780) * k * pulse, INK)
        text(ctx, "COMMENT BELOW", 540, 200, 54, YEL, stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=232, d=96)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    ang, drum_th, a3 = gear_angles(t)
    draw_well_back(ctx)
    top = bucket_top(t)
    draw_rope(ctx, top)
    draw_bucket(ctx, t)
    draw_well_front(ctx)
    draw_belt(ctx, t, a3)
    # decoy (never turns), gears 1-3, pulley on gear 3, drum
    draw_gear(ctx, DECOY, DECOY_TH)
    for i in range(3):
        draw_gear(ctx, G[i], ang[i])
    draw_pulley(ctx, G[2]["c"][0], G[2]["c"][1], PUL_R, ang[2], (0.85, 0.80, 0.95))
    draw_drum(ctx, TH0[0] + drum_th)
    draw_crank(ctx, ang[0], t)
    for i in range(3):                                              # gear number badges
        cx, cy = G[i]["c"]
        bx, by = (cx, cy + G[i]["r"] + 44) if i < 2 else (cx + G[i]["r"] * 0.78, cy + G[i]["r"] * 0.95)
        badge(ctx, bx, by, str(i + 1), G[i]["col"])
    badge(ctx, DECOY["c"][0] + DECOY["r"] + 36, DECOY["c"][1] - 20, "4", DECOY["col"])
    if t < PICK_END:                                                # crank direction hint
        curved_arrow(ctx, G[0]["c"][0], G[0]["c"][1], G[0]["r"] + 40, -2.6, -1.0, RED, w=12)
        sticker(ctx, G[0]["c"][0], G[0]["c"][1] + G[0]["r"] + 118, "TURN THIS WAY", RED, 1.0, 34)
    draw_reveal_marks(ctx, t, ang, drum_th)
    draw_kid(ctx, t)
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
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=10,
                    breaks=[(MOVE1 - 0.3, MOVE1 + 0.3)], build=(4.5, 6.0))
    put(bed, 0, 0.5)
    for k in range(6):                                         # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    # gear clicks: one per tooth of gear 1 passing
    last = 0
    for f in range(int(MOVE0 * 100), int(MOVE1 * 100) + 1):
        tt = f / 100
        teeth = int(theta1(tt) / (2 * math.pi / G[0]["n"]))
        if teeth != last:
            put(tone([2400, 3100], 0.03, 120, 0.10), tt)
            last = teeth
    for s in STEP_T:                                           # pop on each arrow
        put(tone([880, 1320], 0.18, 18, 0.28), s)
    put(tone([300, 200], 0.35, 10, 0.35), STEP_T[3])           # "nope" on the decoy
    # kitten meow (glide) when it comes up
    tt = np.arange(int(SR * 0.5)) / SR
    f = 700 + 500 * np.sin(np.pi * tt / 0.5)
    meow = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3) * np.clip(tt / 0.03, 0, 1) * 0.35
    put(meow, MOVE1 + 0.1)
    for j, fq in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):  # fanfare
        put(tone([fq], 0.75, 5, 0.32), MOVE1 + 0.5 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_g1", 7.0), ("p02_g3", 9.0), ("p03_decoy", 10.0), ("p04_belt", 11.0),
             ("p05_drum", 13.4), ("p05b_up", 15.2), ("p06_answer", 17.0), ("p07_prompt", 22.0), ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    print("radii", [round(g["r"], 1) for g in G], "decoy", round(DECOY["r"], 1), DECOY["c"],
          "bucket", bucket_top(0), "->", round(bucket_top(DUR), 1))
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
