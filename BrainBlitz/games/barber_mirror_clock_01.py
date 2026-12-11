"""Brain Blitz barber_mirror_clock_01 - "THIS CLOCK IS IN A MIRROR: REAL TIME?" (12.0s, Global English).

Barber shop. We only see the wall clock INSIDE the barber's mirror (no numbers, like a real wall clock).
The real time is 4:15, so the mirror shows hands at the 7:45 position (12:00 - 4:15 = 7:45).
Options: 1) 7:45 (trap: reading the mirror as-is)  2) 4:15 (CORRECT)  3) 8:15  4) 3:45
Motion from t=0.0: barber pole stripes scroll, mirrored second hand runs BACKWARDS, steam/shine sweep.
At 6.5 s the clock flips out of the mirror (scale x -1 -> 1) and reads 4:15.

Usage:  python games/barber_mirror_clock_01.py [--preview]
"""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, rrect, text  # noqa: E402
import odd_owl_01 as base  # noqa: E402  (shared render loop)

NAME = "barber_mirror_clock_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 12.0
BEAT_NO = 51
STYLE = "dnb"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.22, 0.28)
GREEN = (0.20, 0.90, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.40, 0.90, 1.00)
INK = (0.06, 0.05, 0.05)

ANS_T, FLIP_D, LOOP_T = 6.5, 0.9, 10.9
REVEAL_T = ANS_T + FLIP_D
REAL_H, REAL_M = 4, 15
OPTIONS = ["7:45", "4:15", "8:15", "3:45"]
RIGHT, TRAP = 1, 0
CX, CY, R = 540, 840, 235
_FIRST = []

assert (12 * 60 - (REAL_H * 60 + REAL_M)) == 7 * 60 + 45   # mirror of 4:15 = 7:45


def background(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.20, 0.12, 0.10)
    g.add_color_stop_rgb(0.55, 0.32, 0.20, 0.14)
    g.add_color_stop_rgb(1.0, 0.12, 0.08, 0.07)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()
    # checkered barber floor
    for r in range(6):
        for c in range(12):
            if (r + c) % 2 == 0:
                ctx.set_source_rgb(0.85, 0.85, 0.82)
            else:
                ctx.set_source_rgb(0.10, 0.10, 0.12)
            ctx.rectangle(c * 90, 1640 + r * 50, 90, 50); ctx.fill()
    # barber poles on both sides (stripes scroll from frame 0)
    for px in (70, 1010):
        ctx.save()
        rrect(ctx, px - 32, 520, 64, 640, 30); ctx.clip()
        ctx.set_source_rgb(1, 1, 1); ctx.paint()
        off = (t * 120) % 120
        for k in range(-2, 9):
            y = 520 + k * 120 + off
            for col, d in [((0.85, 0.12, 0.15), 0), ((0.12, 0.25, 0.75), 60)]:
                ctx.set_source_rgb(*col)
                ctx.move_to(px - 40, y + d); ctx.line_to(px + 40, y + d - 50)
                ctx.line_to(px + 40, y + d - 25); ctx.line_to(px - 40, y + d + 25); ctx.close_path(); ctx.fill()
        ctx.restore()
        for yy in (500, 1160):
            rrect(ctx, px - 42, yy - 20, 84, 40, 12); ctx.set_source_rgb(0.75, 0.62, 0.25); ctx.fill()


def clock(ctx, t, sx):
    """Clock at the real time; sx = -1 draws the mirror image, +1 the real clock."""
    ctx.save()
    ctx.translate(CX, CY); ctx.scale(sx, 1)
    ctx.arc(0, 0, R + 18, 0, math.tau); ctx.set_source_rgb(0.20, 0.13, 0.08); ctx.fill()
    ctx.arc(0, 0, R, 0, math.tau); ctx.set_source_rgb(0.97, 0.95, 0.88); ctx.fill()
    for k in range(60):
        a = k / 60 * math.tau
        big = k % 15 == 0
        mid = k % 5 == 0
        r0 = R - (46 if big else (28 if mid else 14))
        ctx.set_line_width(12 if big else (6 if mid else 2.5))
        ctx.set_source_rgb(*INK)
        ctx.move_to(r0 * math.sin(a), -r0 * math.cos(a)); ctx.line_to((R - 8) * math.sin(a), -(R - 8) * math.cos(a))
        ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ha = (REAL_H + REAL_M / 60) / 12 * math.tau
    ma = REAL_M / 60 * math.tau
    for ang, ln_, w_ in [(ha, R * 0.52, 18), (ma, R * 0.80, 11)]:
        ctx.set_source_rgb(*INK); ctx.set_line_width(w_)
        ctx.move_to(0, 0); ctx.line_to(ln_ * math.sin(ang), -ln_ * math.cos(ang)); ctx.stroke()
    sa = (t * 6) / 60 * math.tau          # running second hand (looks backwards in the mirror)
    ctx.set_source_rgb(0.85, 0.12, 0.15); ctx.set_line_width(4)
    ctx.move_to(-30 * math.sin(sa), 30 * math.cos(sa)); ctx.line_to(R * 0.86 * math.sin(sa), -R * 0.86 * math.cos(sa))
    ctx.stroke()
    ctx.arc(0, 0, 12, 0, math.tau); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    background(ctx, t)
    pulse = 1 + 0.03 * math.sin(t * 6)
    ctx.save(); ctx.translate(W / 2, 150); ctx.scale(pulse, pulse)
    text(ctx, "95% PICK WRONG!", 0, 0, 84, RED, stroke=(0, 0, 0), sw=8)
    ctx.restore()
    text(ctx, "THIS CLOCK IS IN A MIRROR.", W / 2, 236, 50, WHITE, stroke=(0, 0, 0), sw=5)
    text(ctx, "WHAT IS THE REAL TIME?", W / 2, 300, 50, GOLD, stroke=(0, 0, 0), sw=5)
    rem = clamp(1.0 - t / ANS_T)
    rrect(ctx, 140, 350, 800, 34, 17); ctx.set_source_rgb(0.15, 0.12, 0.12); ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 350, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED)); ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "FLIP IT OUT OF THE MIRROR!", W / 2, 367, 26, WHITE,
         stroke=(0, 0, 0), sw=3)

    # mirror frame
    rrect(ctx, 150, 470, 780, 740, 40); ctx.set_source_rgb(0.75, 0.60, 0.22); ctx.fill()
    rrect(ctx, 175, 495, 730, 690, 30)
    g = cairo.LinearGradient(175, 495, 905, 1185)
    g.add_color_stop_rgb(0, 0.62, 0.74, 0.80); g.add_color_stop_rgb(1, 0.38, 0.50, 0.58)
    ctx.set_source(g); ctx.fill()

    flip = clamp((t - ANS_T) / FLIP_D)
    sx = -1.0 + 2.0 * ease(flip)
    if abs(sx) < 0.03:
        sx = 0.03
    clock(ctx, t, sx)
    # moving glass shine
    ctx.save(); rrect(ctx, 175, 495, 730, 690, 30); ctx.clip()
    sh = ((t * 0.35) % 1.6 - 0.3) * 1100
    ctx.set_source_rgba(1, 1, 1, 0.16)
    ctx.move_to(sh, 495); ctx.line_to(sh + 120, 495); ctx.line_to(sh - 280, 1185); ctx.line_to(sh - 400, 1185)
    ctx.close_path(); ctx.fill()
    ctx.restore()
    tag = "MIRROR" if t < ANS_T + FLIP_D / 2 else "REAL TIME"
    rrect(ctx, 400, 1105, 280, 58, 14); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.fill()
    text(ctx, tag, 540, 1134, 38, CYAN if tag == "MIRROR" else GREEN, stroke=(0, 0, 0), sw=3)

    reveal = t >= REVEAL_T
    for i, o in enumerate(OPTIONS):
        ox = 150 + i * 260
        col_bg = (0.16, 0.12, 0.12)
        if reveal and i == RIGHT:
            col_bg = (0.10, 0.42, 0.22)
        elif reveal and i == TRAP:
            col_bg = (0.45, 0.10, 0.12)
        s = 1.0 + (0.10 * ease_out_back(clamp((t - REVEAL_T) / 0.3)) if reveal and i == RIGHT else 0.0)
        ctx.save(); ctx.translate(ox, 1335); ctx.scale(s, s)
        rrect(ctx, -110, -70, 220, 140, 20)
        ctx.set_source_rgb(*col_bg); ctx.fill_preserve()
        ctx.set_source_rgb(*WHITE); ctx.set_line_width(4); ctx.stroke()
        text(ctx, f"{i + 1}", -80, -42, 34, GOLD, stroke=(0, 0, 0), sw=3)
        text(ctx, o, 0, 12, 72, WHITE, stroke=(0, 0, 0), sw=5)
        ctx.restore()
        if reveal and i == TRAP:
            text(ctx, "TRAP!", ox, 1440, 40, RED, stroke=(0, 0, 0), sw=4)

    if not reveal:
        text(ctx, "1, 2, 3 OR 4? COMMENT NOW!", W / 2, 1530, 52, CYAN, stroke=(0, 0, 0), sw=5)
    else:
        u = ease_out_back(clamp((t - REVEAL_T) / 0.3))
        text(ctx, "REAL TIME = 4:15 (ANSWER 2)", W / 2, 1520, max(1, int(56 * u)), GREEN, stroke=(0, 0, 0), sw=6)
        text(ctx, "DID 7:45 FOOL YOU? COMMENT!", W / 2, 1592, 40, GOLD, stroke=(0, 0, 0), sw=4)


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.1)))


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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=151,
                  breaks=[(ANS_T - 0.2, ANS_T + 0.1)], build=(3.5, ANS_T)), 0, 0.55)
    for k in range(7):
        put(tone([1320], 0.08, 28, 0.25), 0.05 + k)
    put(ln.noise(0.5, smooth=6, seed=3) * np.linspace(0, 1, int(SR * 0.5)), ANS_T, 0.35)   # flip whoosh
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.32), REVEAL_T + j * 0.07)
    ln._lane_finish(mix, path)


if __name__ == "__main__":
    base.NAME, base.OUT, base.W, base.H, base.FPS = NAME, OUT, W, H, FPS
    base.render(draw_frame, DUR, build_audio,
                [("p00_first", 0.0), ("p01_mid", 3.0), ("p02_flip", 6.95), ("p03_ans", 9.0), ("thumbnail", 1.5)])
