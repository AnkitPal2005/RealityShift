"""Brain Blitz - Rainy Neon Night Street Spot the Difference (12s, English-only global).

A new world (not the daytime cafe street of spot_street_01): a rainy night street with neon signs,
a noodle cart, wet road reflections and falling rain from frame 0.

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (480, 150): Big centre neon heart sign changes colour (Hot Pink -> Electric Cyan)
  2. MEDIUM (178, 352): Red paper lantern hanging from the noodle cart missing in Panel B
  3. HARD   (800, 236): Tiny black cat sitting on the right balcony ledge missing in Panel B

Usage:  python games/spot_neon_01.py            -> output/spot_neon_01/spot_neon_01.mp4
        python games/spot_neon_01.py --preview  -> preview stills only
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402

sd.NAME = "spot_neon_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
sd.BEAT_NO = 52
sd.DUR = 12.0
sd.PUZZLE_END = 6.5
sd.PROMPT_TIMER = "HOW MANY DID YOU SPOT? 1, 2 OR 3?"
sd.PROMPT_END = "SPOT ALL 3? COMMENT 1, 2 OR 3!"
sd.DIFFS = [
    (480, 150, 92, 7.2, "EASY"),
    (178, 352, 50, 8.2, "MEDIUM"),
    (800, 236, 36, 9.2, "99% MISS #3!"),
]
sd.MAG_POS = (800, 236)

lin, rrect, text_c = sd.lin, sd.rrect, sd.text_c

PINK = (1.0, 0.22, 0.62)
CYAN = (0.12, 0.92, 1.0)
LIME = (0.62, 1.0, 0.22)
AMBER = (1.0, 0.70, 0.16)


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "90% MISS #3!", sd.W / 2, 128, 96, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "FIND 3 DIFFERENCES IN 6 SECONDS", sd.W / 2, 205, 46, (1, 1, 1), sw=8, alpha=alpha)


def _neon_stroke(ctx, col, width, flick=1.0):
    """Stroke the current path as a neon tube: wide soft glow, then a bright core."""
    path = ctx.copy_path()
    for w, a in ((width * 4.0, 0.10), (width * 2.2, 0.22), (width, 0.95)):
        ctx.new_path()
        ctx.append_path(path)
        ctx.set_source_rgba(*col, a * flick)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
    ctx.new_path()
    ctx.append_path(path)
    ctx.set_source_rgba(1, 1, 1, 0.55 * flick)
    ctx.set_line_width(width * 0.35)
    ctx.stroke()


def _heart_path(ctx, cx, cy, s):
    ctx.new_path()
    ctx.move_to(cx, cy + 0.9 * s)
    ctx.curve_to(cx - 1.6 * s, cy - 0.2 * s, cx - 0.9 * s, cy - 1.3 * s, cx, cy - 0.45 * s)
    ctx.curve_to(cx + 0.9 * s, cy - 1.3 * s, cx + 1.6 * s, cy - 0.2 * s, cx, cy + 0.9 * s)
    ctx.close_path()


def _building(ctx, x, y, w, h, col, t, seed):
    ctx.set_source_rgb(*col)
    ctx.rectangle(x, y, w, h)
    ctx.fill()
    for r in range(int(h // 46)):
        for c in range(int(w // 38)):
            on = ((r * 7 + c * 3 + seed) % 5) < 2
            if on:
                ctx.set_source_rgba(1.0, 0.82, 0.48, 0.75)
            else:
                ctx.set_source_rgba(0.20, 0.22, 0.38, 0.9)
            ctx.rectangle(x + 10 + c * 38, y + 14 + r * 46, 20, 26)
            ctx.fill()


def _cat(ctx, x, y, s):
    """Tiny black cat sitting, seen from the front, with two glowing eyes."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.set_source_rgb(0.04, 0.04, 0.06)
    ctx.save()
    ctx.scale(1.0, 1.25)
    ctx.arc(0, 4, 11, 0, math.tau)
    ctx.restore()
    ctx.fill()
    ctx.arc(0, -14, 8, 0, math.tau)
    ctx.fill()
    for side in (-1, 1):
        ctx.move_to(side * 3, -20)
        ctx.line_to(side * 8, -27)
        ctx.line_to(side * 8, -16)
        ctx.close_path()
        ctx.fill()
    ctx.set_line_width(3)
    ctx.move_to(9, 14)
    ctx.curve_to(20, 12, 20, -2, 14, -6)
    ctx.stroke()
    ctx.set_source_rgb(0.75, 1.0, 0.3)
    for side in (-1, 1):
        ctx.arc(side * 3.2, -14, 1.6, 0, math.tau)
        ctx.fill()
    ctx.restore()


def _lantern(ctx, x, y, t):
    sway = math.sin(t * 2.2) * 0.12
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sway)
    ctx.set_source_rgb(0.3, 0.2, 0.1)
    ctx.set_line_width(2)
    ctx.move_to(0, -18)
    ctx.line_to(0, -4)
    ctx.stroke()
    g = cairo.RadialGradient(0, 18, 2, 0, 18, 46)
    g.add_color_stop_rgba(0, 1, 0.4, 0.2, 0.55)
    g.add_color_stop_rgba(1, 1, 0.3, 0.1, 0.0)
    ctx.set_source(g)
    ctx.arc(0, 18, 46, 0, math.tau)
    ctx.fill()
    ctx.save()
    ctx.translate(0, 18)
    ctx.scale(1.0, 1.25)
    ctx.arc(0, 0, 17, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(0.92, 0.12, 0.14)
    ctx.fill()
    ctx.set_source_rgb(1.0, 0.82, 0.2)
    ctx.rectangle(-9, -5, 18, 5)
    ctx.rectangle(-9, 37, 18, 5)
    ctx.fill()
    ctx.restore()


def draw_scene(ctx, variant, t=0.0):
    """Rainy neon night street, 960x640 local space."""
    A = variant == "A"
    flick = 0.85 + 0.15 * math.sin(t * 23) * math.sin(t * 7)

    # Night sky
    ctx.set_source(lin(ctx, 0, 0, 0, 640, [
        (0.0, (0.06, 0.03, 0.16)),
        (0.5, (0.14, 0.06, 0.28)),
        (1.0, (0.05, 0.04, 0.12)),
    ]))
    ctx.rectangle(0, 0, 960, 640)
    ctx.fill()
    for i in range(22):
        ctx.set_source_rgba(1, 1, 1, 0.35 + 0.3 * math.sin(t * 2 + i))
        ctx.arc((i * 97) % 960, (i * 53) % 130 + 8, 1.6, 0, math.tau)
        ctx.fill()

    # Buildings (back and front rows)
    _building(ctx, -10, 60, 230, 420, (0.10, 0.08, 0.20), t, 1)
    _building(ctx, 740, 40, 230, 440, (0.10, 0.08, 0.20), t, 4)
    _building(ctx, 300, 110, 360, 370, (0.13, 0.10, 0.24), t, 2)

    # Right balcony ledge (identical) + DIFF 3 (HARD): tiny cat only in A
    ctx.set_source_rgb(0.30, 0.28, 0.42)
    ctx.rectangle(752, 252, 110, 10)
    ctx.fill()
    for bx in range(758, 862, 14):
        ctx.rectangle(bx, 262, 4, 28)
        ctx.fill()
    if A:
        _cat(ctx, 800, 236, 0.85)

    # Big centre neon heart sign — DIFF 1 (EASY): pink in A, cyan in B
    heart_c = PINK if A else CYAN
    ctx.set_source_rgba(0.05, 0.04, 0.10, 0.85)
    rrect(ctx, 395, 80, 170, 140, 16)
    ctx.fill()
    _heart_path(ctx, 480, 158, 52)
    _neon_stroke(ctx, heart_c, 7, flick)

    # Small identical neon signs: lime arrow (left building) and amber "OPEN" bars (right)
    ctx.new_path()
    ctx.move_to(60, 150)
    ctx.line_to(160, 150)
    ctx.move_to(130, 125)
    ctx.line_to(160, 150)
    ctx.line_to(130, 175)
    _neon_stroke(ctx, LIME, 5, 1.0)
    ctx.new_path()
    for k in range(3):
        ctx.move_to(780, 110 + k * 30)
        ctx.line_to(920 - k * 25, 110 + k * 30)
    _neon_stroke(ctx, AMBER, 5, flick)

    # Wet road with neon reflections
    ctx.set_source(lin(ctx, 0, 480, 0, 640, [(0.0, (0.10, 0.08, 0.18)), (1.0, (0.03, 0.03, 0.08))]))
    ctx.rectangle(0, 480, 960, 160)
    ctx.fill()
    for rx, col, w in ((480, (0.72, 0.45, 1.0), 70), (110, LIME, 40), (850, AMBER, 50)):
        ctx.set_source_rgba(*col, 0.18 * flick)
        ctx.rectangle(rx - w / 2, 490, w, 140)
        ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25)
    for k in range(6):
        ctx.rectangle(80 + k * 160, 568, 80, 8)
        ctx.fill()

    # Noodle cart on the left (identical) with striped awning
    rrect(ctx, 90, 400, 200, 100, 10)
    ctx.set_source_rgb(0.62, 0.20, 0.16)
    ctx.fill()
    for k in range(6):
        ctx.set_source_rgb(*((1, 0.95, 0.85) if k % 2 else (0.85, 0.12, 0.18)))
        ctx.rectangle(80 + k * 37, 330, 37, 34)
        ctx.fill()
    ctx.set_source_rgb(0.3, 0.2, 0.15)
    ctx.set_line_width(6)
    for px in (96, 284):
        ctx.move_to(px, 364)
        ctx.line_to(px, 400)
    ctx.stroke()
    for wx in (130, 250):
        ctx.set_source_rgb(0.12, 0.12, 0.14)
        ctx.arc(wx, 505, 20, 0, math.tau)
        ctx.fill()
    # steam from the noodle pot
    for k in range(3):
        sy = 390 - ((t * 40 + k * 30) % 70)
        ctx.set_source_rgba(1, 1, 1, 0.35)
        ctx.arc(220 + math.sin(t * 3 + k) * 6, sy, 8 + k * 2, 0, math.tau)
        ctx.fill()
    # DIFF 2 (MEDIUM): red paper lantern hanging from the awning — only in A
    if A:
        _lantern(ctx, 178, 352, t)

    # Scooter on the road (identical)
    ctx.set_source_rgb(0.20, 0.70, 0.95)
    rrect(ctx, 560, 470, 130, 40, 16)
    ctx.fill()
    ctx.set_source_rgb(0.08, 0.08, 0.1)
    for wx in (575, 680):
        ctx.arc(wx, 520, 20, 0, math.tau)
        ctx.fill()
    ctx.set_source_rgb(1, 0.95, 0.6)
    ctx.arc(700, 478, 8, 0, math.tau)
    ctx.fill()

    # Rain streaks (animated from t = 0)
    ctx.set_source_rgba(0.75, 0.85, 1.0, 0.35)
    ctx.set_line_width(2)
    for i in range(46):
        rx = (i * 83 + t * 60) % 980 - 10
        ry = (i * 137 + t * 900) % 700 - 40
        ctx.move_to(rx, ry)
        ctx.line_to(rx - 6, ry + 26)
    ctx.stroke()


sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header

if __name__ == "__main__":
    sd.main()
