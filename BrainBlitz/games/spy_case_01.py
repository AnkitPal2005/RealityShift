"""Brain Blitz spy_case_01 - "CRACK THE SPY BRIEFCASE: 3-DIGIT CODE" (14.0s, Global English).

Laser-guarded spy room. A briefcase with 3 rolling number dials (spinning from t=0.0).
Code = A B C. Clues (eye zone):
  1) A + B + C = 13
  2) A = 2 x C      (first digit is DOUBLE the last)
  3) B = C + 1
-> 4C + 1 = 13 -> C = 3, A = 6, B = 4 -> CODE 643 (unique).
Options: 1) 346  2) 634  3) 643  4) 436  - all sum to 13 (sum alone does not help).
Trap = #1 (346: doubles the wrong way).

Timeline: 0-8 s clues + countdown | 8-9.5 s dials lock 6-4-3 | 9.5 s case opens | 12.8-14 s loop fade.
Usage:  python games/spy_case_01.py [--preview]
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

NAME = "spy_case_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 14.0
BEAT_NO = 49
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.22, 0.28)
GREEN = (0.20, 0.90, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.40, 0.90, 1.00)
INK = (0.04, 0.04, 0.08)

ANS_T, OPEN_T, LOOP_T = 8.0, 9.6, 12.8
CODE = [6, 4, 3]
LOCK_T = [8.15, 8.65, 9.15]
OPTIONS = ["346", "634", "643", "436"]
RIGHT, TRAP = 2, 0
_FIRST = []

# solution check at import: exactly one option fits every clue
_fits = [o for o in OPTIONS if (lambda a, b, c: a + b + c == 13 and a == 2 * c and b == c + 1)(*map(int, o))]
assert _fits == ["643"], _fits


def background(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.03, 0.03, 0.07)
    g.add_color_stop_rgb(0.5, 0.06, 0.05, 0.12)
    g.add_color_stop_rgb(1.0, 0.02, 0.02, 0.05)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()
    # floor grid
    ctx.set_line_width(1.5)
    for k in range(14):
        ctx.set_source_rgba(0.3, 0.5, 1.0, 0.10)
        ctx.move_to(k * 90 - 60, 1500); ctx.line_to(540 + (k * 90 - 600) * 2.4, H); ctx.stroke()
    # sweeping red security lasers (motion from frame 0)
    for k in range(4):
        y0 = 400 + k * 120 + 80 * math.sin(t * (1.2 + 0.3 * k) + k)
        y1 = 1500 - k * 160 + 90 * math.cos(t * (1.0 + 0.25 * k) + 2 * k)
        for w_, a in [(14, 0.10), (6, 0.25), (2.2, 0.9)]:
            ctx.set_source_rgba(1, 0.12, 0.15, a); ctx.set_line_width(w_)
            ctx.move_to(-20, y0); ctx.line_to(W + 20, y1); ctx.stroke()


def dial_digit(t, i):
    if t < LOCK_T[i]:
        return (t * (11 + 3 * i)) % 10, False
    return CODE[i], True


def briefcase(ctx, t):
    cx, cy = W / 2, 560
    opened = clamp((t - OPEN_T) / 0.45)
    # glow when open
    if opened > 0:
        rg = cairo.RadialGradient(cx, cy - 60, 20, cx, cy - 60, 420)
        rg.add_color_stop_rgba(0, 1, 0.85, 0.3, 0.75 * opened); rg.add_color_stop_rgba(1, 1, 0.85, 0.3, 0)
        ctx.set_source(rg); ctx.arc(cx, cy - 60, 420, 0, math.tau); ctx.fill()
    # handle
    ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.set_line_width(18)
    ctx.arc(cx, cy - 150, 60, math.pi, 0); ctx.stroke()
    # lid (lifts on open)
    ctx.save(); ctx.translate(0, -70 * ease(opened))
    rrect(ctx, cx - 300, cy - 140, 600, 70, 18)
    ctx.set_source_rgb(0.18, 0.18, 0.21); ctx.fill_preserve()
    ctx.set_source_rgb(0.55, 0.55, 0.60); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # body
    rrect(ctx, cx - 300, cy - 70, 600, 230, 22)
    g = cairo.LinearGradient(0, cy - 70, 0, cy + 160)
    g.add_color_stop_rgb(0, 0.24, 0.24, 0.28); g.add_color_stop_rgb(1, 0.10, 0.10, 0.12)
    ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgb(0.60, 0.60, 0.66); ctx.set_line_width(4); ctx.stroke()
    if opened > 0:
        for k in range(6):  # gold bars peeking out
            rrect(ctx, cx - 210 + k * 70, cy - 95 - 30 * ease(opened), 60, 34, 5)
            ctx.set_source_rgb(1, 0.80, 0.20); ctx.fill_preserve()
            ctx.set_source_rgb(0.6, 0.42, 0.05); ctx.set_line_width(2); ctx.stroke()
    # 3 dials
    for i in range(3):
        dx = cx - 150 + i * 150
        val, locked = dial_digit(t, i)
        rrect(ctx, dx - 52, cy - 20, 104, 140, 14)
        ctx.set_source_rgb(0.05, 0.05, 0.07); ctx.fill_preserve()
        ctx.set_source_rgb(*(GREEN if locked else (0.7, 0.7, 0.75))); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); rrect(ctx, dx - 50, cy - 18, 100, 136, 12); ctx.clip()
        base_d = int(math.floor(val)); frac = val - base_d
        for k in (-1, 0, 1):
            d = (base_d + k) % 10
            y = cy + 50 + (k - frac) * 96
            text(ctx, str(d), dx, y, 88, GREEN if locked and k == 0 else WHITE, stroke=(0, 0, 0), sw=4)
        ctx.restore()
        if locked:
            u = clamp((t - LOCK_T[i]) / 0.3)
            ctx.set_source_rgba(*GREEN, 0.6 * (1 - u)); ctx.set_line_width(10 + 30 * u)
            rrect(ctx, dx - 52, cy - 20, 104, 140, 14); ctx.stroke()


def draw_raw(ctx, t):
    background(ctx, t)
    pulse = 1 + 0.03 * math.sin(t * 6)
    ctx.save(); ctx.translate(W / 2, 165); ctx.scale(pulse, pulse)
    text(ctx, "95% PICK WRONG!", 0, 0, 84, RED, stroke=(0, 0, 0), sw=8)
    ctx.restore()
    text(ctx, "CRACK THE SPY BRIEFCASE CODE", W / 2, 250, 46, GOLD, stroke=(0, 0, 0), sw=5)
    rem = clamp(1.0 - t / ANS_T)
    rrect(ctx, 140, 300, 800, 34, 17); ctx.set_source_rgb(0.15, 0.17, 0.26); ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 300, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED)); ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "UNLOCKING...", W / 2, 317, 26, WHITE, stroke=(0, 0, 0), sw=3)

    briefcase(ctx, t)

    # clues panel (eye zone)
    rrect(ctx, 80, 810, 920, 400, 26)
    ctx.set_source_rgba(0.06, 0.08, 0.16, 0.92); ctx.fill_preserve()
    ctx.set_source_rgb(*CYAN); ctx.set_line_width(4); ctx.stroke()
    text(ctx, "CODE = A B C", W / 2, 865, 50, CYAN, stroke=(0, 0, 0), sw=4)
    clues = ["A + B + C = 13", "A = 2 x C", "B = C + 1"]
    for k, c in enumerate(clues):
        y = 960 + k * 88
        a = clamp((t - 0.15 - 0.35 * k) / 0.3)
        ctx.save(); ctx.translate(-60 * (1 - ease(a)), 0)
        text(ctx, f"{k + 1})", 175, y, 50, GOLD, stroke=(0, 0, 0), sw=4, alpha=a)
        text(ctx, c, 580, y, 58, WHITE, stroke=(0, 0, 0), sw=5, alpha=a)
        ctx.restore()

    # options
    reveal = t >= OPEN_T
    for i, o in enumerate(OPTIONS):
        ox = 150 + i * 260
        col_bg = (0.13, 0.16, 0.26)
        if reveal and i == RIGHT:
            col_bg = (0.10, 0.42, 0.22)
        elif reveal and i == TRAP:
            col_bg = (0.45, 0.10, 0.12)
        s = 1.0 + (0.10 * ease_out_back(clamp((t - OPEN_T) / 0.3)) if reveal and i == RIGHT else 0.0)
        ctx.save(); ctx.translate(ox, 1335); ctx.scale(s, s)
        rrect(ctx, -110, -70, 220, 140, 20)
        ctx.set_source_rgb(*col_bg); ctx.fill_preserve()
        ctx.set_source_rgb(*WHITE); ctx.set_line_width(4); ctx.stroke()
        text(ctx, f"{i + 1}", -80, -42, 34, GOLD, stroke=(0, 0, 0), sw=3)
        text(ctx, o, 0, 12, 76, WHITE, stroke=(0, 0, 0), sw=5)
        ctx.restore()
        if reveal and i == TRAP:
            text(ctx, "TRAP!", ox, 1440, 40, RED, stroke=(0, 0, 0), sw=4)

    if not reveal:
        text(ctx, "1, 2, 3 OR 4? COMMENT NOW!", W / 2, 1530, 52, CYAN, stroke=(0, 0, 0), sw=5)
    else:
        u = ease_out_back(clamp((t - OPEN_T) / 0.3))
        text(ctx, "CODE 643! ANSWER = 3", W / 2, 1520, max(1, int(62 * u)), GREEN, stroke=(0, 0, 0), sw=6)
        text(ctx, "DID #1 FOOL YOU? COMMENT!", W / 2, 1595, 40, GOLD, stroke=(0, 0, 0), sw=4)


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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=149,
                  breaks=[(ANS_T - 0.2, ANS_T + 0.1)], build=(5.0, ANS_T)), 0, 0.55)
    for k in range(8):
        put(tone([1320], 0.08, 28, 0.25), 0.05 + k)
    for lt in LOCK_T:
        put(tone([880, 1320], 0.18, 18, 0.5), lt)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.32), OPEN_T + j * 0.07)
    ln._lane_finish(mix, path)


if __name__ == "__main__":
    base.NAME, base.OUT, base.W, base.H, base.FPS = NAME, OUT, W, H, FPS
    base.render(draw_frame, DUR, build_audio,
                [("p00_first", 0.0), ("p01_mid", 4.0), ("p02_lock", 8.9), ("p03_ans", 11.0), ("thumbnail", 2.0)])
