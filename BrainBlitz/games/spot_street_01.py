"""Brain Blitz - Busy Street Spot the Difference (17s, English-only global).

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (475, 480): Center car changes color (Red -> Teal-Blue)
  2. MEDIUM (215, 250): Left cafe sign missing 'E' ("CAFE" -> "CAF")
  3. HARD   (785, 118): Tiny yellow bird on upper-right wire missing in Panel B

Usage:  python games/spot_street_01.py            -> output/spot_street_01/spot_street_01.mp4
        python games/spot_street_01.py --preview  -> preview stills only
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402

sd.NAME = "spot_street_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
sd.BEAT_NO = 11
sd.DUR = 17.0
sd.PUZZLE_END = 8.0
sd.PROMPT_TIMER = "HOW MANY DID YOU SPOT? 1, 2 OR 3?"
sd.PROMPT_END = "SPOT ALL 3? COMMENT BELOW!"
sd.DIFFS = [
    (475, 480, 78, 9.2, "EASY"),
    (215, 250, 58, 10.5, "MEDIUM"),
    (785, 118, 36, 11.8, "99% MISS #3!"),
]
sd.MAG_POS = (520, 145)

lin, rrect, text_c = sd.lin, sd.rrect, sd.text_c


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "FIND 3 DIFFERENCES", sd.W / 2, 128, 92, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "ONLY 1% SPOT #3 IN 8 SECONDS!", sd.W / 2, 205, 48, (1, 1, 1), sw=8, alpha=alpha)


def _building(ctx, x, y, w, h, wall_c, roof_c, win_rows=3, win_cols=3):
    ctx.set_source_rgb(*wall_c)
    ctx.rectangle(x, y, w, h)
    ctx.fill()
    ctx.set_source_rgb(*roof_c)
    ctx.rectangle(x - 6, y - 14, w + 12, 16)
    ctx.fill()
    ww, wh = 26, 32
    gx = (w - win_cols * ww) / (win_cols + 1)
    gy = 24
    for r in range(win_rows):
        for c in range(win_cols):
            wx = x + gx + c * (ww + gx)
            wy = y + 20 + r * (wh + gy)
            if wy + wh < y + h - 90:
                ctx.set_source_rgb(0.95, 0.88, 0.55)
                ctx.rectangle(wx, wy, ww, wh)
                ctx.fill()
                ctx.set_source_rgb(0.25, 0.25, 0.30)
                ctx.set_line_width(2)
                ctx.rectangle(wx, wy, ww, wh)
                ctx.stroke()


def _person(ctx, x, y, shirt_c, walk_t=0.0):
    bob = 2.5 * abs(math.sin(walk_t))
    ctx.set_source_rgb(0.18, 0.20, 0.26)
    ctx.set_line_width(5)
    ctx.move_to(x - 5, y - 18)
    ctx.line_to(x - 8, y)
    ctx.move_to(x + 5, y - 18)
    ctx.line_to(x + 8, y)
    ctx.stroke()
    ctx.set_source_rgb(*shirt_c)
    rrect(ctx, x - 11, y - 42 - bob, 22, 26, 5)
    ctx.fill()
    ctx.set_source_rgb(0.86, 0.68, 0.52)
    ctx.arc(x, y - 51 - bob, 9, 0, math.tau)
    ctx.fill()


def draw_scene(ctx, variant, t=0.0):
    """Colorful busy city street, 960x640 local space."""
    A = variant == "A"
    # Sky gradient + moving clouds
    ctx.set_source(lin(ctx, 0, 0, 0, 390, [(0.0, (0.28, 0.58, 0.92)), (1.0, (0.68, 0.86, 0.98))]))
    ctx.rectangle(0, 0, 960, 390)
    ctx.fill()
    for cx, cy in ((140 + (t * 14) % 900, 68), (520 + (t * 10) % 900, 52), (810, 84)):
        cx = cx % 960
        ctx.set_source_rgba(1, 1, 1, 0.85)
        for ox, oy, r in ((-24, 4, 18), (0, -4, 24), (26, 4, 18)):
            ctx.arc(cx + ox, cy + oy, r, 0, math.tau)
            ctx.fill()

    # Buildings along street
    _building(ctx, 30, 120, 230, 275, (0.85, 0.55, 0.42), (0.60, 0.28, 0.22), win_rows=2, win_cols=3)
    _building(ctx, 270, 90, 200, 305, (0.48, 0.66, 0.78), (0.26, 0.40, 0.52), win_rows=3, win_cols=3)
    _building(ctx, 480, 110, 210, 285, (0.88, 0.76, 0.48), (0.58, 0.45, 0.22), win_rows=2, win_cols=3)
    _building(ctx, 700, 130, 230, 265, (0.62, 0.54, 0.74), (0.38, 0.30, 0.48), win_rows=2, win_cols=3)

    # Power wire on upper right + DIFF 3 (HARD): tiny yellow bird on wire
    ctx.set_source_rgb(0.18, 0.18, 0.22)
    ctx.set_line_width(3)
    ctx.move_to(690, 130)
    ctx.curve_to(760, 114, 830, 114, 930, 130)
    ctx.stroke()
    if A:
        ctx.set_source_rgb(1.0, 0.84, 0.12)
        ctx.arc(785, 114, 8, 0, math.tau)
        ctx.fill()
        ctx.arc(793, 108, 5, 0, math.tau)
        ctx.fill()
        ctx.set_source_rgb(0.95, 0.45, 0.1)
        ctx.move_to(798, 108)
        ctx.line_to(805, 110)
        ctx.line_to(798, 112)
        ctx.fill()

    # Cafe awning + DIFF 2 (MEDIUM): "CAFE" vs "CAF"
    for sx in range(45, 250, 28):
        ctx.set_source_rgb(0.88, 0.22, 0.22) if (sx // 28) % 2 == 0 else ctx.set_source_rgb(1, 1, 1)
        ctx.rectangle(sx, 278, 28, 26)
        ctx.fill()
    rrect(ctx, 135, 224, 155, 48, 8)
    ctx.set_source_rgb(0.15, 0.12, 0.18)
    ctx.fill()
    rrect(ctx, 135, 224, 155, 48, 8)
    ctx.set_source_rgb(1.0, 0.82, 0.2)
    ctx.set_line_width(3)
    ctx.stroke()
    text_c(ctx, "CAFE" if A else "CAF", 212, 248, 34, (1.0, 0.82, 0.2), sw=2)

    # Bookshop sign on right (same in both)
    rrect(ctx, 515, 232, 145, 44, 8)
    ctx.set_source_rgb(0.12, 0.26, 0.36)
    ctx.fill()
    text_c(ctx, "BOOKS", 587, 254, 30, (0.4, 0.95, 0.85), sw=2)

    # Sidewalk + Road + Crosswalk
    ctx.set_source_rgb(0.76, 0.74, 0.70)
    ctx.rectangle(0, 388, 960, 48)
    ctx.fill()
    ctx.set_source_rgb(0.22, 0.24, 0.28)
    ctx.rectangle(0, 436, 960, 204)
    ctx.fill()
    ctx.set_source_rgb(0.95, 0.95, 0.95)
    for cy in range(452, 620, 34):
        ctx.rectangle(680, cy, 88, 16)
        ctx.fill()
    ctx.set_source_rgb(0.96, 0.80, 0.22)
    for lx in range(20, 640, 80):
        ctx.rectangle(lx, 532, 46, 8)
        ctx.fill()

    # Streetlamps & trees
    for lx in (95, 410, 880):
        ctx.set_source_rgb(0.20, 0.22, 0.26)
        ctx.rectangle(lx - 4, 245, 8, 150)
        ctx.fill()
        ctx.set_source_rgb(1.0, 0.92, 0.55)
        ctx.arc(lx, 242, 13, 0, math.tau)
        ctx.fill()

    # Pedestrians
    _person(ctx, 155, 422, (0.92, 0.32, 0.35), t * 6)
    _person(ctx, 640, 424, (0.28, 0.62, 0.92), t * 5 + 1.2)
    _person(ctx, 835, 422, (0.35, 0.78, 0.45), t * 5.5 + 2.4)

    # Background yellow taxi (same in both)
    rrect(ctx, 70, 452, 150, 44, 12)
    ctx.set_source_rgb(0.96, 0.78, 0.14)
    ctx.fill()
    rrect(ctx, 98, 430, 86, 26, 8)
    ctx.set_source_rgb(0.85, 0.94, 1.0)
    ctx.fill()
    for wx in (102, 186):
        ctx.set_source_rgb(0.12, 0.12, 0.14)
        ctx.arc(wx, 498, 14, 0, math.tau)
        ctx.fill()

    # Foreground center car — DIFF 1 (EASY): Red in A vs Teal-Blue in B
    car_c = (0.90, 0.20, 0.24) if A else (0.14, 0.68, 0.88)
    rrect(ctx, 370, 468, 210, 56, 14)
    ctx.set_source_rgb(*car_c)
    ctx.fill()
    rrect(ctx, 412, 434, 122, 38, 10)
    ctx.set_source_rgb(*car_c)
    ctx.fill()
    rrect(ctx, 424, 441, 44, 24, 5)
    ctx.set_source_rgb(0.82, 0.94, 1.0)
    ctx.fill()
    rrect(ctx, 476, 441, 46, 24, 5)
    ctx.set_source_rgb(0.82, 0.94, 1.0)
    ctx.fill()
    for wx in (418, 532):
        ctx.set_source_rgb(0.10, 0.10, 0.12)
        ctx.arc(wx, 526, 19, 0, math.tau)
        ctx.fill()
        ctx.set_source_rgb(0.75, 0.78, 0.82)
        ctx.arc(wx, 526, 9, 0, math.tau)
        ctx.fill()


sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header

if __name__ == "__main__":
    sd.main()
