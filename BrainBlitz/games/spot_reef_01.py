"""Brain Blitz - Underwater Reef Spot the Difference (12s, English-only global).

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (475, 360): Center sea turtle shell changes color (Emerald Green -> Coral Orange)
  2. MEDIUM (190, 520): Left treasure chest missing gold coins on top
  3. HARD   (815, 195): Small yellow starfish on upper-right coral missing in Panel B

Usage:  python games/spot_reef_01.py            -> output/spot_reef_01/spot_reef_01.mp4
        python games/spot_reef_01.py --preview  -> preview stills only
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402

sd.NAME = "spot_reef_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
sd.BEAT_NO = 35
sd.DUR = 12.0
sd.PUZZLE_END = 6.5
sd.PROMPT_TIMER = "HOW MANY DID YOU SPOT? 1, 2 OR 3?"
sd.PROMPT_END = "DAY 3/37 | SPOT ALL 3? COMMENT!"
sd.DIFFS = [
    (475, 360, 76, 7.2, "EASY"),
    (190, 520, 56, 8.2, "MEDIUM"),
    (815, 195, 38, 9.2, "99% MISS #3!"),
]
sd.MAG_POS = (310, 130)

lin, rrect, text_c = sd.lin, sd.rrect, sd.text_c


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "FIND 3 DIFFERENCES", sd.W / 2, 128, 92, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "ONLY 1% SPOT #3 IN 6 SECONDS!", sd.W / 2, 205, 48, (1, 1, 1), sw=8, alpha=alpha)


def _coral_branch(ctx, x, y, h, col):
    ctx.set_source_rgb(*col)
    ctx.set_line_width(18)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, y)
    ctx.line_to(x, y - h)
    ctx.move_to(x, y - h * 0.45)
    ctx.line_to(x - 36, y - h * 0.82)
    ctx.move_to(x, y - h * 0.62)
    ctx.line_to(x + 34, y - h * 0.92)
    ctx.stroke()


def _clownfish(ctx, x, y, s, flip=1, swim=0.0):
    ctx.save()
    ctx.translate(x, y + math.sin(swim) * 5)
    ctx.scale(s * flip, s)
    # Tail
    ctx.set_source_rgb(0.98, 0.44, 0.12)
    ctx.move_to(-28, 0)
    ctx.line_to(-46, -15)
    ctx.line_to(-46, 15)
    ctx.close_path()
    ctx.fill()
    # Body
    ctx.save()
    ctx.scale(1.35, 0.85)
    ctx.arc(0, 0, 24, 0, math.tau)
    ctx.restore()
    ctx.fill()
    # White stripes
    ctx.set_source_rgb(1, 1, 1)
    rrect(ctx, -6, -19, 9, 38, 4)
    ctx.fill()
    rrect(ctx, 12, -14, 7, 28, 3)
    ctx.fill()
    # Eye
    ctx.set_source_rgb(0.08, 0.08, 0.12)
    ctx.arc(20, -4, 4, 0, math.tau)
    ctx.fill()
    ctx.restore()


def _starfish(ctx, cx, cy, r, col):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.set_source_rgb(*col)
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        px, py = math.cos(ang) * rad, math.sin(ang) * rad
        ctx.line_to(px, py) if i else ctx.move_to(px, py)
    ctx.close_path()
    ctx.fill()
    ctx.set_source_rgb(0.95, 0.65, 0.12)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def draw_scene(ctx, variant, t=0.0):
    """Colorful underwater coral reef, 960x640 local space."""
    A = variant == "A"

    # Deep ocean gradient
    ctx.set_source(lin(ctx, 0, 0, 0, 640, [
        (0.0, (0.04, 0.42, 0.72)),
        (0.55, (0.04, 0.28, 0.56)),
        (1.0, (0.02, 0.16, 0.36)),
    ]))
    ctx.rectangle(0, 0, 960, 640)
    ctx.fill()

    # Animated sunbeams from surface
    for bx in (150, 380, 630, 820):
        sway = math.sin(t * 1.8 + bx * 0.01) * 18
        ctx.set_source_rgba(0.62, 0.92, 1.0, 0.12)
        ctx.move_to(bx - 30, 0)
        ctx.line_to(bx + 30, 0)
        ctx.line_to(bx + 110 + sway, 640)
        ctx.line_to(bx - 60 + sway, 640)
        ctx.close_path()
        ctx.fill()

    # Sandy seabed
    ctx.set_source(lin(ctx, 0, 510, 0, 640, [(0.0, (0.90, 0.78, 0.52)), (1.0, (0.76, 0.62, 0.38))]))
    ctx.move_to(0, 535)
    ctx.curve_to(260, 505, 620, 555, 960, 520)
    ctx.line_to(960, 640)
    ctx.line_to(0, 640)
    ctx.close_path()
    ctx.fill()

    # Swaying kelp / seaweed
    for kx, kh, kcol in ((65, 220, (0.14, 0.68, 0.38)), (110, 170, (0.18, 0.76, 0.44)),
                         (890, 200, (0.14, 0.68, 0.38)), (670, 160, (0.16, 0.72, 0.42))):
        sway = math.sin(t * 2.4 + kx * 0.05) * 14
        ctx.set_source_rgb(*kcol)
        ctx.set_line_width(14)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(kx, 545)
        ctx.curve_to(kx - 18 + sway * 0.5, 545 - kh * 0.4, kx + 18 + sway, 545 - kh * 0.75, kx + sway, 545 - kh)
        ctx.stroke()

    # Coral formations
    _coral_branch(ctx, 310, 530, 130, (0.94, 0.36, 0.48))
    _coral_branch(ctx, 815, 530, 355, (0.92, 0.32, 0.56))
    _coral_branch(ctx, 735, 535, 110, (0.62, 0.38, 0.86))

    # DIFF 3 (HARD): Small yellow starfish on upper-right pink coral (present in A, missing in B)
    if A:
        _starfish(ctx, 815, 195, 16, (1.0, 0.86, 0.16))

    # Treasure chest on left seabed — DIFF 2 (MEDIUM): gold coins on top in A, missing in B
    rrect(ctx, 135, 505, 110, 66, 10)
    ctx.set_source_rgb(0.48, 0.26, 0.12)
    ctx.fill()
    rrect(ctx, 130, 488, 120, 26, 8)
    ctx.set_source_rgb(0.58, 0.34, 0.16)
    ctx.fill()
    ctx.set_source_rgb(0.95, 0.78, 0.18)
    ctx.set_line_width(4)
    ctx.rectangle(182, 488, 16, 83)
    ctx.stroke()
    if A:
        for cx, cy in ((165, 484), (190, 480), (214, 484)):
            ctx.set_source_rgb(1.0, 0.85, 0.14)
            ctx.arc(cx, cy, 10, 0, math.tau)
            ctx.fill()
            ctx.set_source_rgb(0.75, 0.52, 0.06)
            ctx.set_line_width(2)
            ctx.stroke()

    # Jellyfish (left-top, identical in both)
    jy = 165 + math.sin(t * 2.2) * 8
    ctx.set_source_rgba(0.92, 0.52, 0.98, 0.82)
    ctx.arc(210, jy, 38, math.pi, 0)
    ctx.close_path()
    ctx.fill()
    ctx.set_line_width(4)
    for tx in (185, 200, 215, 230):
        ctx.move_to(tx, jy)
        ctx.curve_to(tx - 8, jy + 25, tx + 8, jy + 45, tx, jy + 68)
        ctx.stroke()

    # Clownfish pair (identical in both)
    _clownfish(ctx, 645, 195, 0.95, flip=-1, swim=t * 3.0)
    _clownfish(ctx, 330, 275, 0.80, flip=1, swim=t * 3.4 + 1.1)

    # Center Sea Turtle — DIFF 1 (EASY): Emerald Green shell in A vs Coral Orange shell in B
    shell_c = (0.16, 0.74, 0.38) if A else (0.96, 0.44, 0.18)
    tx, ty = 475, 360 + math.sin(t * 2.0) * 5
    # Flippers
    ctx.set_source_rgb(0.24, 0.62, 0.42)
    for fx, fy, rx, ry in ((tx + 28, ty + 22, 16, 28), (tx - 38, ty + 20, 14, 24), (tx + 22, ty - 26, 15, 22)):
        ctx.save()
        ctx.translate(fx, fy)
        ctx.rotate(0.4)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        ctx.fill()
    # Head
    ctx.set_source_rgb(0.26, 0.68, 0.44)
    ctx.arc(tx + 68, ty - 4, 22, 0, math.tau)
    ctx.fill()
    ctx.set_source_rgb(0.06, 0.08, 0.10)
    ctx.arc(tx + 76, ty - 9, 4.5, 0, math.tau)
    ctx.fill()
    # Shell
    ctx.save()
    ctx.translate(tx, ty)
    ctx.scale(1.35, 0.85)
    ctx.arc(0, 0, 44, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(*shell_c)
    ctx.fill()
    ctx.set_source_rgb(0.12, 0.24, 0.18)
    ctx.set_line_width(4)
    ctx.stroke()

    # Rising bubbles (animated from t=0.0)
    for bx, speed, phase, br in ((140, 42, 0.1, 7), (410, 55, 0.4, 9), (560, 48, 0.7, 6), (760, 50, 0.2, 8)):
        by = 520 - ((t * speed + phase * 450) % 480)
        ctx.set_source_rgba(0.82, 0.96, 1.0, 0.68)
        ctx.arc(bx + math.sin(t * 3 + phase * 6) * 8, by, br, 0, math.tau)
        ctx.fill()


sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header

if __name__ == "__main__":
    sd.main()
