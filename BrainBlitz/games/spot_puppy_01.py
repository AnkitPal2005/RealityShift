"""Brain Blitz - Spot 3 Tiny Differences in a Busy Puppy Scene (8s countdown, ~16s loop, English only).

Differences (Panel B vs Panel A):
  1. EASY   (210, 545): Food bowl color changes from red to blue
  2. MEDIUM (415, 360): Brown ear spot missing on the Golden Puppy
  3. HARD   (825, 165): One petal missing on the windowsill flower

Usage:  python games/spot_puppy_01.py            -> output/spot_puppy_01/spot_puppy_01.mp4
        python games/spot_puppy_01.py --preview  -> preview stills only
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import spot_diff as sd  # noqa: E402

sd.NAME = "spot_puppy_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
sd.BEAT_NO = 9
sd.PUZZLE_END = 8.0
sd.PROMPT_TIMER = "DID YOU SPOT ALL 3?"
sd.PROMPT_END = "DID YOU CATCH #3? COMMENT 1, 2, OR 3!"
sd.DIFFS = [
    (210, 545, 58, 9.0, "EASY"),
    (417, 411, 40, 10.2, "MEDIUM"),
    (825, 165, 34, 11.4, "HARD #3!"),
]
sd.MAG_POS = (685, 225)

lin, rrect, text_c, FONT = sd.lin, sd.rrect, sd.text_c, sd.FONT


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "FIND 3 DIFFERENCES IN 8s!", sd.W / 2, 128, 74, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "ONLY SHARP EYES SPOT #3!", sd.W / 2, 205, 48, (1, 1, 1), sw=8, alpha=alpha)


def draw_puppy(ctx, x, y, s, fur, ear_col, collar_col, t, seed=0, ear_spot=False, corgi=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * (1 + 0.015 * math.sin(t * 3 + seed)))

    # Wagging tail
    wag = 0.25 * math.sin(t * 9 + seed)
    ctx.save()
    ctx.translate(45, 15)
    ctx.rotate(-0.6 + wag)
    ctx.set_source_rgb(*fur)
    rrect(ctx, -8, -42, 16, 46, 8)
    ctx.fill()
    ctx.restore()

    # Body + paws
    ctx.set_source_rgb(*fur)
    rrect(ctx, -46, -15, 92, 74, 34)
    ctx.fill()
    ctx.set_source_rgb(0.15, 0.12, 0.10)
    ctx.set_line_width(3)
    rrect(ctx, -46, -15, 92, 74, 34)
    ctx.stroke()
    for px in (-26, 26):
        ctx.save()
        ctx.translate(px, 52)
        ctx.scale(1.2, 0.75)
        ctx.arc(0, 0, 14, 0, 2 * math.pi)
        ctx.set_source_rgb(*fur)
        ctx.fill_preserve()
        ctx.set_source_rgb(0.15, 0.12, 0.10)
        ctx.stroke()
        ctx.restore()

    # Collar + gold tag
    ctx.set_source_rgb(*collar_col)
    rrect(ctx, -36, -18, 72, 14, 6)
    ctx.fill()
    ctx.arc(0, -4, 7, 0, 2 * math.pi)
    ctx.set_source_rgb(1.0, 0.85, 0.2)
    ctx.fill()

    # Head
    ctx.save()
    ctx.translate(0, -52)
    # Ears
    if corgi:
        for side in (-1, 1):
            ctx.move_to(side * 16, -24)
            ctx.line_to(side * 42, -64)
            ctx.line_to(side * 44, -12)
            ctx.close_path()
            ctx.set_source_rgb(*ear_col)
            ctx.fill_preserve()
            ctx.set_source_rgb(0.15, 0.12, 0.10)
            ctx.stroke()
    else:
        for side in (-1, 1):
            ctx.save()
            ctx.translate(side * 40, -6)
            ctx.rotate(side * 0.25)
            ctx.scale(0.55, 1.15)
            ctx.arc(0, 0, 24, 0, 2 * math.pi)
            ctx.set_source_rgb(*ear_col)
            ctx.fill_preserve()
            ctx.set_source_rgb(0.15, 0.12, 0.10)
            ctx.stroke()
            ctx.restore()
            if ear_spot and side == 1:
                ctx.arc(side * 40, -4, 9, 0, 2 * math.pi)
                ctx.set_source_rgb(0.32, 0.18, 0.08)
                ctx.fill()

    # Face circle
    ctx.arc(0, 0, 40, 0, 2 * math.pi)
    ctx.set_source_rgb(*fur)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.15, 0.12, 0.10)
    ctx.stroke()

    # Muzzle
    ctx.save()
    ctx.translate(0, 12)
    ctx.scale(1.25, 0.85)
    ctx.arc(0, 0, 16, 0, 2 * math.pi)
    ctx.set_source_rgb(0.98, 0.94, 0.88)
    ctx.fill()
    ctx.restore()

    # Eyes + nose + happy tongue
    for ex in (-15, 15):
        ctx.arc(ex, -8, 6.5, 0, 2 * math.pi)
        ctx.set_source_rgb(0.10, 0.08, 0.08)
        ctx.fill()
        ctx.arc(ex - 2, -10, 2.2, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()
    ctx.arc(0, 6, 6, 0, 2 * math.pi)
    ctx.set_source_rgb(0.15, 0.10, 0.10)
    ctx.fill()
    # Tongue
    ctx.arc(0, 20, 6, 0, math.pi)
    ctx.set_source_rgb(0.95, 0.42, 0.48)
    ctx.fill()
    ctx.restore()
    ctx.restore()


def draw_scene(ctx, variant, t=0.0):
    """Busy cozy puppy living room (960x640 local space)."""
    A = variant == "A"

    # Warm living room wall + wooden floor
    ctx.set_source(lin(ctx, 0, 0, 0, 420, [(0.0, (0.98, 0.92, 0.82)), (1.0, (0.92, 0.82, 0.68))]))
    ctx.rectangle(0, 0, 960, 420)
    ctx.fill()
    ctx.set_source_rgb(0.62, 0.44, 0.28)
    ctx.rectangle(0, 405, 960, 18)
    ctx.fill()
    ctx.set_source(lin(ctx, 0, 420, 0, 640, [(0.0, (0.76, 0.56, 0.36)), (1.0, (0.58, 0.40, 0.24))]))
    ctx.rectangle(0, 420, 960, 220)
    ctx.fill()

    # Framed wall picture (left)
    rrect(ctx, 90, 80, 150, 120, 8)
    ctx.set_source_rgb(0.42, 0.25, 0.14)
    ctx.fill()
    rrect(ctx, 102, 92, 126, 96, 4)
    ctx.set_source_rgb(0.96, 0.95, 0.90)
    ctx.fill()
    ctx.arc(165, 145, 18, 0, 2 * math.pi)
    ctx.set_source_rgb(0.85, 0.45, 0.35)
    ctx.fill()

    # Sunny window (right) + potted flower (DIFF 3: 5 petals vs 4 petals)
    rrect(ctx, 680, 45, 220, 190, 10)
    ctx.set_source_rgb(0.55, 0.82, 0.98)
    ctx.fill()
    ctx.set_line_width(8)
    ctx.set_source_rgb(0.45, 0.28, 0.15)
    rrect(ctx, 680, 45, 220, 190, 10)
    ctx.stroke()
    ctx.move_to(790, 45)
    ctx.line_to(790, 235)
    ctx.stroke()
    # Windowsill + flower pot
    rrect(ctx, 665, 228, 250, 18, 4)
    ctx.set_source_rgb(0.52, 0.33, 0.18)
    ctx.fill()
    ctx.move_to(806, 185)
    ctx.line_to(844, 185)
    ctx.line_to(838, 228)
    ctx.line_to(812, 228)
    ctx.close_path()
    ctx.set_source_rgb(0.82, 0.38, 0.22)
    ctx.fill()
    ctx.set_line_width(4)
    ctx.set_source_rgb(0.22, 0.62, 0.25)
    ctx.move_to(825, 185)
    ctx.line_to(825, 165)
    ctx.stroke()
    n_petals = 5 if A else 4                                       # DIFFERENCE 3 (HARD)
    for k in range(n_petals):
        ang = 2 * math.pi * k / 5 - math.pi / 2
        px = 825 + 12 * math.cos(ang)
        py = 165 + 12 * math.sin(ang)
        ctx.arc(px, py, 7, 0, 2 * math.pi)
        ctx.set_source_rgb(1.0, 0.42, 0.58)
        ctx.fill()
    ctx.arc(825, 165, 6, 0, 2 * math.pi)
    ctx.set_source_rgb(1.0, 0.85, 0.15)
    ctx.fill()

    # Cozy sofa
    rrect(ctx, 290, 250, 390, 175, 24)
    ctx.set_source_rgb(0.32, 0.52, 0.66)
    ctx.fill()
    rrect(ctx, 270, 320, 430, 115, 20)
    ctx.set_source_rgb(0.38, 0.60, 0.74)
    ctx.fill()
    # Cushion on sofa
    rrect(ctx, 315, 285, 90, 75, 16)
    ctx.set_source_rgb(0.98, 0.72, 0.28)
    ctx.fill()

    # Round woven rug
    ctx.save()
    ctx.translate(480, 520)
    ctx.scale(290, 82)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.set_source_rgb(0.95, 0.82, 0.58)
    ctx.fill_preserve()
    ctx.set_line_width(0.03)
    ctx.set_source_rgb(0.84, 0.58, 0.34)
    ctx.stroke()
    ctx.restore()

    # Puppies!
    # 1. Corgi on sofa
    draw_puppy(ctx, 560, 345, 0.85, (0.85, 0.52, 0.24), (0.62, 0.34, 0.14), (0.20, 0.75, 0.45), t, seed=1, corgi=True)
    # 2. Golden puppy (center-left) - DIFF 2: ear spot in A, missing in B
    draw_puppy(ctx, 375, 470, 1.05, (0.94, 0.74, 0.38), (0.76, 0.54, 0.22), (0.90, 0.22, 0.25), t, seed=2, ear_spot=A)
    # 3. Cream puppy (right)
    draw_puppy(ctx, 725, 485, 0.96, (0.96, 0.92, 0.86), (0.28, 0.24, 0.22), (0.18, 0.52, 0.92), t, seed=3)

    # Foreground props:
    # Food bowl (DIFF 1: EASY - Red in A, Blue in B)
    bowl_col = (0.90, 0.20, 0.22) if A else (0.16, 0.50, 0.92)
    ctx.move_to(165, 535)
    ctx.line_to(255, 535)
    ctx.line_to(245, 575)
    ctx.line_to(175, 575)
    ctx.close_path()
    ctx.set_source_rgb(*bowl_col)
    ctx.fill()
    ctx.save()
    ctx.translate(210, 535)
    ctx.scale(45, 11)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.set_source_rgb(0.45, 0.25, 0.12)
    ctx.fill()
    ctx.restore()

    # Yellow tennis ball
    ctx.arc(525, 555, 22, 0, 2 * math.pi)
    ctx.set_source_rgb(0.84, 0.96, 0.20)
    ctx.fill_preserve()
    ctx.set_line_width(2.5)
    ctx.set_source_rgb(1, 1, 1)
    ctx.stroke()

    # Toy bone
    rrect(ctx, 595, 560, 62, 16, 8)
    ctx.set_source_rgb(0.98, 0.96, 0.92)
    ctx.fill()
    for bx in (595, 657):
        for by in (560, 576):
            ctx.arc(bx, by, 8, 0, 2 * math.pi)
            ctx.fill()


sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header

if __name__ == "__main__":
    sd.main()
