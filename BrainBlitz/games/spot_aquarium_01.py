"""Brain Blitz - Aquarium Fish Spot the Difference (11.5s, English-only global). 22 Dec 2026, Day 14/37.

Deep-blue coral reef aquarium drawn with core/shade.py: sunbeams shimmer from the water surface,
clownfish & blue tang gently swim, bubbles rise from an air-stone, seaweed sways, and a treasure chest glows,
all moving from frame 0.

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (290, 520): the treasure chest is open with gold coins in A, closed in B
  2. MEDIUM (680, 260): the angelfish tailfin is bright gold in A, coral pink in B
  3. HARD   (835, 550): the open clam shell has a glowing white pearl in A, empty in B

Usage:  python games/spot_aquarium_01.py            -> output/spot_aquarium_01/spot_aquarium_01.mp4
        python games/spot_aquarium_01.py --preview  -> preview stills only
"""
import math
import os
import random
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

sd.NAME = "spot_aquarium_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
BEAT_NO = 74
STYLE = "house"
sd.DUR = 11.5
sd.PUZZLE_END = 6.0
LOOP_T = 10.9
sd.PROMPT_TIMER = "HOW MANY DID YOU FIND? 1, 2 OR 3?"
sd.PROMPT_END = "DAY 14/37 | COMMENT 1, 2 OR 3!"
sd.DIFFS = [
    (290, 520, 62, 6.6, "EASY"),
    (680, 260, 52, 7.6, "MEDIUM"),
    (835, 550, 32, 8.6, "HARD!"),
]
sd.MAG_POS = (700, 150)

UPLOAD = {
    "title": "Only 1% Spot All 3! Aquarium Fish Spot the Difference | Day 14/37 #shorts",
    "description": (
        "Can you spot all 3 differences in this animated aquarium in just 6 seconds? Most people miss the "
        "hardest one at the bottom! Comment how many you found: 1, 2 or 3.\n\n"
        "Day 14 of 37 - a new brain puzzle every day. Subscribe to train your eyes and brain.\n\n"
        "#spotthedifference #puzzle #braingame #aquarium #shorts"
    ),
    "tags": [
        "spot the difference", "find the difference", "spot 3 differences", "brain games", "puzzle",
        "visual puzzle", "brain teaser", "eye test", "aquarium puzzle", "brain blitz", "shorts",
    ],
    "pinned": "Day 14/37: How many did you find in 6 seconds - 1, 2 or 3? Did anyone catch the pearl?",
}

text_c = sd.text_c
WHITE = (0.98, 0.99, 1.0)
GOLD = (1.00, 0.84, 0.22)
PINK = (0.98, 0.38, 0.56)
_lin = sd.lin


def ocean_lin(ctx, x0, y0, x1, y1, stops):
    if y1 == sd.H:
        stops = [(0, (0.04, 0.14, 0.30)), (0.5, (0.06, 0.22, 0.42)), (1, (0.03, 0.09, 0.20))]
    return _lin(ctx, x0, y0, x1, y1, stops)


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "99% MISS THE LAST ONE!", sd.W / 2, 128, 78, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "FIND 3 DIFFERENCES IN 6 SECONDS", sd.W / 2, 205, 46, (1, 1, 1), sw=8, alpha=alpha)


def _still(ctx):
    # deep ocean water gradient
    ctx.set_source(_lin(ctx, 0, 0, 0, 640, [(0, (0.06, 0.48, 0.72)), (0.55, (0.04, 0.28, 0.50)), (1, (0.02, 0.14, 0.30))]))
    ctx.rectangle(0, 0, 960, 640)
    ctx.fill()
    # sunbeams from surface
    for bx, bw in ((180, 90), (430, 120), (700, 100)):
        ctx.save()
        ctx.move_to(bx, 0)
        ctx.line_to(bx + bw, 0)
        ctx.line_to(bx + bw + 110, 560)
        ctx.line_to(bx + 40, 560)
        ctx.close_path()
        ctx.set_source_rgba(0.65, 0.94, 1.0, 0.10)
        ctx.fill()
        ctx.restore()
    # distant reef silhouettes
    form(ctx, [(0, 480), (140, 380), (310, 440), (500, 360), (720, 420), (960, 370), (960, 560), (0, 560)],
         (0.04, 0.16, 0.30), edge=0)
    # sandy seabed floor
    ctx.set_source(_lin(ctx, 0, 520, 0, 640, [(0, (0.86, 0.74, 0.48)), (1, (0.58, 0.44, 0.24))]))
    ctx.rectangle(0, 520, 960, 120)
    ctx.fill()
    # rocks & coral
    orb(ctx, 130, 540, 72, 42, (0.34, 0.38, 0.46), edge=1.5, shine=0.2)
    orb(ctx, 540, 555, 58, 30, (0.30, 0.34, 0.42), edge=1.5, shine=0.2)
    # pink branching coral on left
    for dx, dy in ((-18, -50), (0, -70), (20, -48)):
        tube(ctx, [(125, 515), (125 + dx, 515 + dy)], 14, (0.86, 0.30, 0.48), edge=1)


_STILL_SURF = []


def _draw_kelp(ctx, x, base_y, h, t, phase=0.0):
    pts = []
    for k in range(6):
        q = k / 5.0
        pts.append((x + 14 * math.sin(t * 2.2 + phase + q * 2.5), base_y - h * q))
    tube(ctx, pts, 14, (0.16, 0.62, 0.26), edge=1)


def _draw_clownfish(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y + 6 * math.sin(t * 3.0))
    ctx.scale(s, s)
    wiggle = 0.14 * math.sin(t * 7.0)
    # tail fin
    ctx.save()
    ctx.translate(-42, 0)
    ctx.rotate(wiggle)
    form(ctx, [(0, 0), (-26, -22), (-26, 22)], (0.98, 0.45, 0.10), edge=1.2)
    ctx.restore()
    # body
    orb(ctx, 0, 0, 44, 26, (0.98, 0.44, 0.10), edge=1.5, shine=0.3)
    # white stripes
    for sx, sw in ((-12, 9), (14, 8)):
        box(ctx, sx, -22, sw, 44, 4, WHITE, edge=1.0)
    # eye
    orb(ctx, 24, -6, 7, 7, WHITE, edge=1.0)
    orb(ctx, 26, -6, 3.5, 3.5, (0.06, 0.06, 0.08), edge=0)
    ctx.restore()


def _draw_angelfish(ctx, x, y, s, t, tail_col):
    ctx.save()
    ctx.translate(x, y + 7 * math.cos(t * 2.5))
    ctx.scale(s, s)
    wiggle = 0.12 * math.sin(t * 6.0)
    # tailfin (DIFF 2: gold vs pink)
    ctx.save()
    ctx.translate(-46, 0)
    ctx.rotate(wiggle)
    form(ctx, [(0, 0), (-30, -24), (-30, 24)], tail_col, edge=1.4)
    ctx.restore()
    # diamond body
    form(ctx, [(-46, 0), (-6, -48), (44, 0), (-6, 48)], (0.16, 0.48, 0.84), edge=1.5)
    # eye
    orb(ctx, 22, -6, 7, 7, WHITE, edge=1.0)
    orb(ctx, 24, -6, 3.5, 3.5, (0.06, 0.06, 0.08), edge=0)
    ctx.restore()


def _draw_chest(ctx, x, y, open_lid=True):
    # base box
    box(ctx, x - 48, y - 16, 96, 48, 8, (0.56, 0.30, 0.14), edge=1.6)
    box(ctx, x - 48, y - 16, 96, 10, 3, GOLD, edge=1.2)
    if open_lid:
        # open lid + glowing gold coins (DIFF 1)
        form(ctx, [(x - 48, y - 16), (x - 40, y - 54), (x + 40, y - 54), (x + 48, y - 16)],
             (0.58, 0.32, 0.14), edge=1.6)
        soft(ctx, x, y - 22, 58, 30, GOLD, 0.55)
        for cx, cy in ((-22, -20), (-6, -24), (10, -22), (24, -18)):
            orb(ctx, x + cx, y + cy, 10, 8, GOLD, edge=1.0, shine=0.4)
    else:
        # closed lid
        form(ctx, [(x - 48, y - 16), (x - 44, y - 34), (x + 44, y - 34), (x + 48, y - 16)],
             (0.58, 0.32, 0.14), edge=1.6)


def _draw_clam(ctx, x, y, has_pearl=True):
    # bottom shell
    form(ctx, [(x - 36, y), (x + 36, y), (x + 26, y + 18), (x - 26, y + 18)],
         (0.72, 0.54, 0.64), edge=1.4)
    # top shell
    form(ctx, [(x - 34, y - 2), (x - 22, y - 28), (x + 22, y - 28), (x + 34, y - 2)],
         (0.84, 0.64, 0.74), edge=1.4)
    if has_pearl:
        # glowing white pearl (DIFF 3)
        soft(ctx, x, y - 4, 20, 20, WHITE, 0.5)
        orb(ctx, x, y - 4, 9, 9, WHITE, edge=1.0, shine=0.6)


def draw_scene(ctx, side, t):
    if not _STILL_SURF:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
        _still(cairo.Context(s))
        _STILL_SURF.append(s)
    ctx.set_source_surface(_STILL_SURF[0], 0, 0)
    ctx.paint()

    # swaying kelp
    _draw_kelp(ctx, 72, 540, 210, t, 0.0)
    _draw_kelp(ctx, 102, 545, 165, t, 1.2)
    _draw_kelp(ctx, 895, 535, 220, t, 2.4)

    # rising bubbles
    for i in range(12):
        q = (t * 0.32 + i * 0.09) % 1.0
        bx = 440 + 28 * math.sin(t * 2 + i) + (i % 3 - 1) * 18
        by = 530 - q * 500
        orb(ctx, bx, by, 6 + (i % 4) * 2.5, 6 + (i % 4) * 2.5, (0.80, 0.96, 1.0), edge=0.8, shine=0.5)

    # swimming fish
    _draw_clownfish(ctx, 360 + 28 * math.sin(t * 1.4), 240, 1.15, t)
    _draw_clownfish(ctx, 520 + 22 * math.cos(t * 1.2), 390, 0.85, t + 1.1)
    _draw_angelfish(ctx, 680 + 24 * math.sin(t * 1.1), 260, 1.15, t, GOLD if side == "A" else PINK)

    # treasure chest (DIFF 1)
    _draw_chest(ctx, 290, 520, open_lid=(side == "A"))

    # clam with pearl (DIFF 3)
    _draw_clam(ctx, 835, 550, has_pearl=(side == "A"))


_FIRST = []
_base_frame = sd.draw_frame


def draw_frame(ctx, t, sa, sb):
    _base_frame(ctx, t, sa, sb)
    if t >= LOOP_T:
        if not _FIRST:
            a = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
            b = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
            f = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.W, sd.H)
            _base_frame(cairo.Context(f), 0.0, sd.paint_scene(a, "A", 0.0), sd.paint_scene(b, "B", 0.0))
            _FIRST.append(f)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(sd.clamp((t - LOOP_T) / (sd.DUR - LOOP_T - 0.04)))


def build_audio(path, music=None):
    from beats import music_bed
    n = int(sd.SR * sd.DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * sd.SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    put(music_bed(sd.DUR, style=STYLE, beat_no=BEAT_NO, seed=74, breaks=[(sd.PUZZLE_END, sd.DIFFS[0][3])],
                  build=(4.0, sd.PUZZLE_END)), 0, 0.50)
    for s in range(int(sd.PUZZLE_END)):
        put(sd.env_tone([1800 if s < 3 else 2400], 0.08, 70, 0.35, harm=0.5), s)
    sd._sfx(put)
    sd._finish(mix, path)


def write_upload():
    with open(os.path.join(sd.OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write("TITLE:\n" + UPLOAD["title"] + "\n\nDESCRIPTION:\n" + UPLOAD["description"] + "\n\nTAGS:\n"
                + ", ".join(UPLOAD["tags"]) + "\n\nPINNED COMMENT:\n" + UPLOAD["pinned"] + "\n")


sd.lin = ocean_lin
sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header
sd.draw_frame = draw_frame
sd.build_audio = build_audio

if __name__ == "__main__":
    write_upload()
    sd.main()
