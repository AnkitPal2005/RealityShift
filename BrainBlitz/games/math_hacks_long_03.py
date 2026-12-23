"""Brain Blitz math_hacks_long_03 - "5 Genius Percentage & Square Tricks!" (Sun 27 Dec 2026, 3:20, 1920x1080)."""
import os
import sys

import cairo

_GAMES_DIR = os.path.dirname(os.path.abspath(__file__))
if _GAMES_DIR not in sys.path:
    sys.path.insert(0, _GAMES_DIR)

import math_hacks_long_01 as base  # noqa: E402

base.NAME = "math_hacks_long_03"
base.OUT = os.path.join(base._BASE, "output", base.NAME)
os.makedirs(base.OUT, exist_ok=True)

base.HACKS[:] = [
    {
        "title": "HACK 1: SQUARE 50s FAST",
        "rule": "25 + LAST DIGIT, THEN SQUARE THE LAST DIGIT!",
        "ex_q": "54^2 = ?",
        "step1": "STEP 1:  25 + 4  =  29  (FIRST TWO DIGITS)",
        "step2": "STEP 2:  4^2 = 16   ->   2,916!",
        "ex_a": "54^2 = 2,916",
        "try_q": "YOUR TURN:  57^2 = ?",
        "try_a": "3,249!  (25+7=32 | 7^2=49)",
        "col": base.CYAN,
    },
    {
        "title": "HACK 2: 15% TIP IN 2 SEC",
        "rule": "FIND 10%, THEN ADD HALF OF THAT!",
        "ex_q": "15% of 80 = ?",
        "step1": "STEP 1:  10% OF 80  =  8",
        "step2": "STEP 2:  8 + HALF(4)   ->   12!",
        "ex_a": "15% of 80 = 12",
        "try_q": "YOUR TURN:  15% of 140 = ?",
        "try_a": "21!  (14 + 7 = 21)",
        "col": base.GOLD,
    },
    {
        "title": "HACK 3: MULTIPLY BY 9",
        "rule": "MULTIPLY BY 10, THEN SUBTRACT THE NUMBER!",
        "ex_q": "47 x 9 = ?",
        "step1": "STEP 1:  47 x 10  =  470",
        "step2": "STEP 2:  470 - 47   ->   423!",
        "ex_a": "47 x 9 = 423",
        "try_q": "YOUR TURN:  63 x 9 = ?",
        "try_a": "567!  (630 - 63 = 567)",
        "col": base.GREEN,
    },
    {
        "title": "HACK 4: DOUBLE & HALVE",
        "rule": "HALVE ONE NUMBER, DOUBLE THE OTHER!",
        "ex_q": "16 x 35 = ?",
        "step1": "STEP 1:  HALF(16) = 8,  DOUBLE(35) = 70",
        "step2": "STEP 2:  8 x 70   ->   560!",
        "ex_a": "16 x 35 = 560",
        "try_q": "YOUR TURN:  14 x 25 = ?",
        "try_a": "350!  (7 x 50 = 350)",
        "col": base.PINK,
    },
    {
        "title": "HACK 5: SQUARE 40s FAST",
        "rule": "15 + LAST DIGIT, THEN (10 - LAST DIGIT)^2!",
        "ex_q": "46^2 = ?",
        "step1": "STEP 1:  15 + 6 = 21   |   10 - 6 = 4",
        "step2": "STEP 2:  4^2 = 16   ->   2,116!",
        "ex_a": "46^2 = 2,116",
        "try_q": "YOUR TURN:  43^2 = ?",
        "try_a": "1,849!  (15+3=18 | 7^2=49)",
        "col": base.CYAN,
    },
]

base.UPLOAD.update({
    "title": "5 Genius Percentage & Square Tricks That Save Hours!",
    "description": (
        "5 fast mental math tricks for percentages, squares, and multiplication!\n\n"
        "Chapters:\n"
        "0:00 Hack 1: Square 50s Fast\n"
        "0:40 Hack 2: 15% Tip in 2 Sec\n"
        "1:20 Hack 3: Multiply by 9\n"
        "2:00 Hack 4: Double & Halve\n"
        "2:40 Hack 5: Square 40s Fast\n\n"
        "How many did you solve out of 5? Comment below!"
    ),
    "tags": ["math tricks", "mental math", "square tricks", "percentage tricks", "brain blitz", "speed math"],
    "pinned": "Which trick was your favourite (1-5), and how many YOUR TURN questions did you get right?",
})


def preview_03():
    base.write_meta()
    for i in range(len(base.HACKS)):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, base.W, base.H)
        base.draw_frame(cairo.Context(s), i * base.CH_DUR + 19.0)
        s.write_to_png(os.path.join(base.OUT, f"ch{i + 1}_preview.png"))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, base.W, base.H)
    ctx = cairo.Context(s)
    base._bg(ctx, 1.0, base.GOLD)
    base.text(ctx, "5 GENIUS MATH TRICKS", 960, 290, 132, base.GOLD, stroke=(0, 0, 0), sw=22)
    base.text(ctx, "SOLVE IN 2 SECONDS!", 960, 460, 114, base.WHITE, stroke=(0, 0, 0), sw=18)
    base.box(ctx, 480, 560, 960, 230, 30, (0.10, 0.14, 0.28), edge=3.0)
    base.text(ctx, "54^2 = 2,916  (NO CALC!)", 960, 705, 82, base.GREEN, stroke=(0, 0, 0), sw=14)
    s.write_to_png(os.path.join(base.OUT, "thumbnail.png"))
    print(f"preview saved in {base.OUT}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        preview_03()
    else:
        preview_03()
        base.render()
