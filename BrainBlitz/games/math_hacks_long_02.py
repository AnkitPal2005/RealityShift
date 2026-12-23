"""Brain Blitz math_hacks_long_02 - "5 Speed Math Tricks Schools Never Taught You!" (16:9, 3:20 / 200s, English-only).

5-Chapter interactive 1920x1080 mental math masterclass:
  1. Hack 1 (0:00 - 0:40): Divide Any Number by 5          (142 / 5 -> 28.4, Try: 324 / 5)
  2. Hack 2 (0:40 - 1:20): Multiply Any Number by 25       (36 x 25 -> 900, Try: 48 x 25)
  3. Hack 3 (1:20 - 2:00): Subtract From 1,000 Instantly   (1000 - 473 -> 527, Try: 1000 - 638)
  4. Hack 4 (2:00 - 2:40): Multiply Numbers Near 100       (97 x 94 -> 9,118, Try: 98 x 92)
  5. Hack 5 (2:40 - 3:20): Divide Any Number by 25         (210 / 25 -> 8.4, Try: 130 / 25)

Usage:  python games/math_hacks_long_02.py --preview   -> 5 chapter stills + thumbnail.png + chapters.txt
        python games/math_hacks_long_02.py             -> full 3:20 1920x1080 MP4
"""
import os
import sys

import cairo

_GAMES_DIR = os.path.dirname(os.path.abspath(__file__))
if _GAMES_DIR not in sys.path:
    sys.path.insert(0, _GAMES_DIR)

import math_hacks_long_01 as base  # noqa: E402

base.NAME = "math_hacks_long_02"
base.OUT = os.path.join(base._BASE, "output", base.NAME)
os.makedirs(base.OUT, exist_ok=True)

base.HACKS[:] = [
    {
        "title": "HACK 1: DIVIDE BY 5 FAST",
        "rule": "DOUBLE THE NUMBER, THEN SHIFT THE DECIMAL 1 LEFT!",
        "ex_q": "142 / 5 = ?",
        "step1": "STEP 1:  DOUBLE  142  ->  284",
        "step2": "STEP 2:  SHIFT DECIMAL  ->  28.4!",
        "ex_a": "142 / 5 = 28.4",
        "try_q": "YOUR TURN:  324 / 5 = ?",
        "try_a": "64.8!  (324 x 2 = 648 -> 64.8)",
        "col": base.CYAN,
    },
    {
        "title": "HACK 2: MULTIPLY BY 25",
        "rule": "DIVIDE BY 4, THEN ATTACH TWO ZEROS!",
        "ex_q": "36 x 25 = ?",
        "step1": "STEP 1:  36 / 4  =  9",
        "step2": "STEP 2:  ATTACH  00  ->  900!",
        "ex_a": "36 x 25 = 900",
        "try_q": "YOUR TURN:  48 x 25 = ?",
        "try_a": "1,200!  (48 / 4 = 12 -> 1,200)",
        "col": base.GOLD,
    },
    {
        "title": "HACK 3: SUBTRACT FROM 1,000",
        "rule": "ALL DIGITS FROM 9, LAST DIGIT FROM 10!",
        "ex_q": "1000 - 473 = ?",
        "step1": "STEP 1:  9 - 4 = 5   |   9 - 7 = 2",
        "step2": "STEP 2:  10 - 3 = 7   ->   527!",
        "ex_a": "1000 - 473 = 527",
        "try_q": "YOUR TURN:  1000 - 638 = ?",
        "try_a": "362!  (9-6=3, 9-3=6, 10-8=2)",
        "col": base.GREEN,
    },
    {
        "title": "HACK 4: MULTIPLY NEAR 100",
        "rule": "FIND DEFICITS FROM 100, SUBTRACT & MULTIPLY!",
        "ex_q": "97 x 94 = ?",
        "step1": "STEP 1:  100-97 = 3,  100-94 = 6  ->  97-6 = 91",
        "step2": "STEP 2:  3 x 6 = 18   ->   9,118!",
        "ex_a": "97 x 94 = 9,118",
        "try_q": "YOUR TURN:  98 x 92 = ?",
        "try_a": "9,016!  (98-8=90 | 2x8=16)",
        "col": base.PINK,
    },
    {
        "title": "HACK 5: DIVIDE BY 25 FAST",
        "rule": "MULTIPLY BY 4, THEN SHIFT DECIMAL 2 LEFT!",
        "ex_q": "210 / 25 = ?",
        "step1": "STEP 1:  210 x 4  =  840",
        "step2": "STEP 2:  SHIFT 2 LEFT  ->  8.4!",
        "ex_a": "210 / 25 = 8.4",
        "try_q": "YOUR TURN:  130 / 25 = ?",
        "try_a": "5.2!  (130 x 4 = 520 -> 5.2)",
        "col": base.CYAN,
    },
]

base.UPLOAD.update({
    "title": "5 Speed Math Tricks Schools Never Taught You! (Solve in 2 Seconds)",
    "description": (
        "5 mental math shortcuts you can use immediately for tests, daily life, and brain training!\n\n"
        "Chapters:\n"
        "0:00 Hack 1: Divide Any Number by 5\n"
        "0:40 Hack 2: Multiply Any Number by 25\n"
        "1:20 Hack 3: Subtract From 1,000 Instantly\n"
        "2:00 Hack 4: Multiply Numbers Near 100\n"
        "2:40 Hack 5: Divide Any Number by 25\n\n"
        "Which hack surprised you the most? Drop your score in the comments!"
    ),
    "tags": [
        "math tricks", "mental math", "speed math", "division tricks",
        "brain blitz", "vedic math", "math hacks",
    ],
    "pinned": "How many 'YOUR TURN' challenges did you solve before the timer ran out? Comment your score out of 5!",
})


def preview_02():
    base.write_meta()
    for i in range(len(base.HACKS)):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, base.W, base.H)
        base.draw_frame(cairo.Context(s), i * base.CH_DUR + 19.0)
        s.write_to_png(os.path.join(base.OUT, f"ch{i + 1}_preview.png"))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, base.W, base.H)
    ctx = cairo.Context(s)
    base._bg(ctx, 1.0, base.CYAN)
    base.text(ctx, "5 SPEED MATH TRICKS", 960, 290, 134, base.GOLD, stroke=(0, 0, 0), sw=22)
    base.text(ctx, "SCHOOL NEVER TAUGHT YOU!", 960, 460, 108, base.WHITE, stroke=(0, 0, 0), sw=18)
    base.box(ctx, 480, 560, 960, 230, 30, (0.10, 0.14, 0.28), edge=3.0)
    base.text(ctx, "97 x 94 = 9,118  (2 SEC!)", 960, 705, 82, base.GREEN, stroke=(0, 0, 0), sw=14)
    s.write_to_png(os.path.join(base.OUT, "thumbnail.png"))
    print(f"preview saved in {base.OUT}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        preview_02()
    else:
        preview_02()
        base.render()
