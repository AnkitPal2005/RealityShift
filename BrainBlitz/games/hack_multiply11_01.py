"""Brain Blitz hack_multiply11_01 - "MULTIPLY ANY 2-DIGIT NUMBER BY 11 IN 2 SECONDS!" (13.5s, English-only global).

Educational Brain Hack Short:
  0.0 - 2.6   Hook: "35 x 11 = ?" (NO CALCULATOR! 2-SECOND TRICK)
  2.6 - 5.2   Step 1: SPLIT 3 and 5 apart ->  3   [ _ ]   5
  5.2 - 7.8   Step 2: ADD 3 + 5 = 8, drop 8 in the middle ->  385!
  7.8 - 11.4  YOUR TURN: "62 x 11 = ?" (3-second countdown bar + animated split hint)
  11.4 - 12.9 Answer pops: "682! SAVE THIS TRICK!"
  12.9 - 13.5 Smooth cross-fade loop back to frame 0

Usage:  python games/hack_multiply11_01.py [--preview]
"""
import math
import os
import random
import subprocess
import sys

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_BASE, "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402
from shade import box, darker, lighter, orb, soft  # noqa: E402

NAME = "hack_multiply11_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.5
BEAT_NO = 70
STYLE = "house"
SR = ln.SR

WHITE = (0.99, 0.99, 0.98)
GOLD = (1.00, 0.85, 0.18)
GREEN = (0.18, 0.92, 0.50)
RED = (0.98, 0.28, 0.34)
CYAN = (0.28, 0.88, 1.00)

T_SPLIT, T_ADD, T_YOUR, T_ANS, LOOP_T = 2.6, 5.2, 7.8, 11.4, 12.9

UPLOAD = {
    "title": "Multiply By 11 in 2 Seconds! (No Calculator) | Brain Hack #shorts",
    "description": (
        "Stop using a calculator for x11! Here is the fastest 2-second mental math trick:\n"
        "Example: 35 x 11\n"
        "1) Split 3 and 5 apart: 3 _ 5\n"
        "2) Add them (3 + 5 = 8) and put it in the middle: 385!\n\n"
        "Try 62 x 11 in your head and comment your answer! Save this video so you never forget.\n\n"
        "#mathtricks #mentalmath #brainhack #studyhacks #shorts"
    ),
    "tags": [
        "math tricks", "multiply by 11 trick", "mental math", "fast calculation",
        "math hack", "brain blitz", "study tips", "speed math", "vedic math", "shorts",
    ],
    "pinned": "Test yourself: What is 43 x 11 using this trick? Comment in 2 seconds! (Save this for exams!)",
}

_RNG = random.Random(11)
_SPARKS = [(_RNG.uniform(0, W), _RNG.uniform(0, H), _RNG.uniform(12, 32), _RNG.uniform(0.4, 1.1))
           for _ in range(18)]
_FIRST = []


def digit_tile(ctx, cx, cy, ch, col, sz=156, pulse=1.0):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(pulse, pulse)
    soft(ctx, 0, 14, sz * 0.65, sz * 0.65, (0, 0, 0), 0.42)
    box(ctx, -sz / 2, -sz / 2, sz, sz, 28, col, [(-sz * 0.25, -sz * 0.35, sz * 0.6, sz * 0.35, (1, 1, 1), 0.22)], edge=4.0)
    text(ctx, ch, 0, 4, 96, WHITE, stroke=(0, 0, 0), sw=7)
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.08, 0.16)
    g.add_color_stop_rgb(0.5, 0.08, 0.14, 0.26)
    g.add_color_stop_rgb(1.0, 0.04, 0.06, 0.12)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    for sx, sy, sr, sp in _SPARKS:
        yy = (sy - t * 44 * sp) % (H + 80) - 40
        soft(ctx, sx + 16 * math.sin(t * 1.4 + sy), yy, sr, sr, GOLD if t >= T_ANS else CYAN, 0.09)

    pulse = 1.0 + 0.03 * math.sin(t * 6.0)
    text(ctx, "2-SECOND MATH HACK!", W / 2, 160, int(74 * pulse), GOLD, stroke=(0, 0, 0), sw=9)
    text(ctx, "MULTIPLY BY 11  (NO CALCULATOR)", W / 2, 240, 38, WHITE, stroke=(0, 0, 0), sw=5)

    # Main stage card
    box(ctx, 64, 340, W - 128, 920, 36, (0.08, 0.12, 0.22), edge=5.0)

    if t < T_YOUR:
        # Part 1: Teaching 35 x 11 = 385
        text(ctx, "EXAMPLE:   35 × 11", W / 2, 430, 54, CYAN, stroke=(0, 0, 0), sw=5)

        split_u = ease(clamp((t - T_SPLIT) / 0.55)) if t >= T_SPLIT else 0.0
        add_u = ease_out_back(clamp((t - T_ADD) / 0.45)) if t >= T_ADD else 0.0

        x3 = 540 - 90 - 110 * split_u
        x5 = 540 + 90 + 110 * split_u
        digit_tile(ctx, x3, 660, "3", (0.20, 0.48, 0.88))
        digit_tile(ctx, x5, 660, "5", (0.20, 0.48, 0.88))

        if t < T_SPLIT:
            text(ctx, "×   11   =   ?", W / 2, 850, 66, GOLD, stroke=(0, 0, 0), sw=6)
        elif t < T_ADD:
            # Middle empty slot pulsing
            rrect(ctx, 540 - 78, 660 - 78, 156, 156, 28)
            ctx.set_source_rgba(*GOLD, 0.18 + 0.12 * math.sin(t * 8))
            ctx.fill_preserve()
            ctx.set_source_rgb(*GOLD)
            ctx.set_line_width(5)
            ctx.stroke()
            text(ctx, "?", 540, 664, 88, GOLD, stroke=(0, 0, 0), sw=5)
            text(ctx, "STEP 1:  SPLIT  3  &  5", W / 2, 880, 50, GOLD, stroke=(0, 0, 0), sw=5)
            text(ctx, "Leave a space in the middle!", W / 2, 950, 34, (0.80, 0.90, 0.96), stroke=(0, 0, 0), sw=3)
        else:
            # Middle 8 pops in green!
            digit_tile(ctx, 540, 660, "8", GREEN, pulse=max(0.2, add_u))
            text(ctx, "STEP 2:  ADD  3 + 5 = 8", W / 2, 880, 52, GREEN, stroke=(0, 0, 0), sw=5)
            text(ctx, "35 × 11 = 385!", W / 2, 980, 74, GOLD, stroke=(0, 0, 0), sw=7)
    else:
        # Part 2: Viewer 3-second test (62 x 11 = 682)
        text(ctx, "NOW YOUR TURN!", W / 2, 430, 58, GOLD, stroke=(0, 0, 0), sw=6)
        # Countdown bar
        rem = clamp(1.0 - (t - T_YOUR) / (T_ANS - T_YOUR), 0.0, 1.0)
        rrect(ctx, 160, 500, 760, 34, 17)
        ctx.set_source_rgb(0.14, 0.18, 0.30)
        ctx.fill()
        if rem > 0:
            rrect(ctx, 164, 504, max(32, 752 * rem), 26, 13)
            ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
            ctx.fill()

        digit_tile(ctx, 340, 720, "6", (0.24, 0.52, 0.92))
        digit_tile(ctx, 740, 720, "2", (0.24, 0.52, 0.92))
        if t < T_ANS:
            rrect(ctx, 540 - 78, 720 - 78, 156, 156, 28)
            ctx.set_source_rgba(*CYAN, 0.20)
            ctx.fill_preserve()
            ctx.set_source_rgb(*CYAN)
            ctx.set_line_width(5)
            ctx.stroke()
            text(ctx, "?", 540, 724, 88, CYAN, stroke=(0, 0, 0), sw=5)
            text(ctx, "62 × 11 = ?", W / 2, 930, 72, WHITE, stroke=(0, 0, 0), sw=7)
            text(ctx, "6 + 2 = ?", W / 2, 1020, 48, GOLD, stroke=(0, 0, 0), sw=5)
        else:
            u = ease_out_back(clamp((t - T_ANS) / 0.35))
            digit_tile(ctx, 540, 720, "8", GREEN, pulse=max(0.2, u))
            text(ctx, "62 × 11 = 682!", W / 2, 940, int(78 * u), GREEN, stroke=(0, 0, 0), sw=7)
            text(ctx, "6 + 2 = 8  IN THE MIDDLE!", W / 2, 1030, 42, GOLD, stroke=(0, 0, 0), sw=4)

    # Bottom bar
    rrect(ctx, 96, 1340, W - 192, 150, 28)
    fill_outline(ctx, (0.10, 0.16, 0.28) if t < T_ANS else (0.08, 0.28, 0.18), 4)
    if t < T_YOUR:
        text(ctx, "WAIT FOR YOUR TEST!", W / 2, 1415, 44, CYAN, stroke=(0, 0, 0), sw=4)
    elif t < T_ANS:
        text(ctx, "COMMENT YOUR ANSWER!", W / 2, 1415, 46, GOLD, stroke=(0, 0, 0), sw=5)
    else:
        text(ctx, "SAVE THIS FOR EXAMS!", W / 2, 1415, 48, WHITE, stroke=(0, 0, 0), sw=5)


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.05)))


def build_audio():
    from beats import music_bed
    wav = os.path.join(OUT, "audio.wav")
    n = int(DUR * SR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=1111,
                    breaks=[(T_ANS - 0.2, T_ANS + 0.15)], build=(T_YOUR, T_ANS))
    put(bed, 0, 0.55)
    for tt in (T_SPLIT, T_ADD, T_YOUR):
        put(ln.tone([987.8], 0.14, 16, 0.30), tt)
    for k in range(3):
        put(ln.tone([1174.7], 0.08, 28, 0.22), T_YOUR + 0.4 + k)
    for j, f in enumerate((1046.5, 1318.5, 1568.0)):
        put(ln.tone([f], 0.45, 5, 0.32), T_ANS + j * 0.08)
    ln._lane_finish(mix, wav)
    return wav


def render():
    wav = build_audio()
    mp4 = os.path.join(OUT, f"{NAME}.mp4")
    frames = int(DUR * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(frames):
        draw_frame(ctx, i / FPS)
        proc.stdin.write(surf.get_data())
    proc.stdin.close()
    proc.wait()
    print(f"wrote {mp4}")


def preview():
    for label, tt in (("t0", 0.0), ("step1", 3.4), ("step2", 6.2), ("test", 9.0), ("ans", 12.2)):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        draw_frame(cairo.Context(surf), tt)
        p = os.path.join(OUT, f"preview_{label}.png")
        surf.write_to_png(p)
        print(f"wrote {p}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        preview()
    else:
        render()
