"""Brain Blitz missing_num_01 - "FIND THE MISSING NUMBER IN 6 SECONDS!" (12.0s, Language-Free).

6x6 grid with numbers 1..36 shuffled, EXCEPT 27 is missing and 28 appears twice!
Ultra-tight 12s runtime for 130%+ APV loops.
"""
import os
import sys
import math
import random
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, text, rrect, fill_outline  # noqa: E402

NAME = "missing_num_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 12.0
BEAT_NO = 25
STYLE = "chiptune"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.95, 0.24, 0.30)
GREEN = (0.20, 0.86, 0.46)
GOLD = (1.00, 0.82, 0.18)
CYAN = (0.24, 0.84, 1.00)
BG_TOP = (0.06, 0.08, 0.15)
BG_BOT = (0.12, 0.10, 0.22)

rng = random.Random(2026)
NUMS = list(range(1, 37))
NUMS[NUMS.index(27)] = 28  # 27 is missing, 28 appears twice!
rng.shuffle(NUMS)
DUP_INDICES = [i for i, v in enumerate(NUMS) if v == 28]

ANS_T, LOOP_T = 6.0, 10.8
CELL = 148
GX0 = (W - 6 * CELL) / 2
GY0 = 460

_FIRST = []


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, *BG_TOP)
    g.add_color_stop_rgb(1.0, *BG_BOT)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "1 NUMBER IS MISSING!", W / 2, 185, 62, RED, stroke=(0, 0, 0), sw=6)
    text(ctx, "NUMBERS 1 TO 36 — ONLY 6s!", W / 2, 265, 42, GOLD, stroke=(0, 0, 0), sw=4)

    # Timer bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 325, 800, 34, 17)
    ctx.set_source_rgb(0.16, 0.20, 0.30)
    ctx.fill()
    if rem > 0.0:
        rrect(ctx, 140, 325, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
        ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "TIME'S UP!", W / 2, 342, 26, WHITE, stroke=(0, 0, 0), sw=3)

    # 6x6 Number Grid with subtle wave motion from t=0.0
    for idx, val in enumerate(NUMS):
        r, c = divmod(idx, 6)
        cx = GX0 + (c + 0.5) * CELL
        cy = GY0 + (r + 0.5) * CELL + 4.0 * math.sin(t * 4.0 + r * 0.6 + c * 0.5)
        is_dup = idx in DUP_INDICES
        if t >= ANS_T and is_dup:
            bg = (0.14, 0.36, 0.22)
            col = GREEN
        elif t >= ANS_T:
            bg = (0.10, 0.12, 0.20)
            col = (0.45, 0.48, 0.58)
        else:
            bg = (0.14, 0.18, 0.28)
            col = WHITE
        rrect(ctx, cx - CELL * 0.43, cy - CELL * 0.43, CELL * 0.86, CELL * 0.86, 16)
        fill_outline(ctx, bg, 3.0)
        text(ctx, str(val), cx, cy, 48, col, stroke=(0, 0, 0), sw=4)

    if t < ANS_T:
        rrect(ctx, 140, 1410, 800, 105, 22)
        fill_outline(ctx, (0.12, 0.16, 0.26), 4)
        text(ctx, "COMMENT THE MISSING NUMBER!", W / 2, 1462, 42, CYAN, stroke=(0, 0, 0), sw=4)
    else:
        u = ease_out_back(clamp((t - ANS_T) / 0.3, 0.0, 1.0))
        rrect(ctx, 140, 1400, 800, 125, 22)
        fill_outline(ctx, (0.09, 0.24, 0.16), 4)
        text(ctx, "27 IS MISSING! (28 WAS TWICE)", W / 2, 1442, int(42 * u), GREEN, stroke=(0, 0, 0), sw=4)
        text(ctx, "DID YOU FIND 27 IN 6s? COMMENT!", W / 2, 1495, 32, GOLD, stroke=(0, 0, 0), sw=3)


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.15)))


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=77,
                    breaks=[(ANS_T - 0.3, ANS_T + 0.2)], build=(4.0, ANS_T))
    put(bed, 0, 0.5)
    for k in range(6):
        put(tone([1250], 0.08, 28, 0.25), 0.05 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.65, 5, 0.32), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 3.0), ("p02_ans", 7.5)]:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(DUR * FPS)
    for f in range(total):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
