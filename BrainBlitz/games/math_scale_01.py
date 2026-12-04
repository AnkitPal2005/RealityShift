"""Brain Blitz math_scale_01 - "90% FAIL THIS PEMDAS TRAP!" Visual Algebra (10.0s, Global English)."""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402

NAME = "math_scale_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 33
STYLE = "chiptune"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.25, 0.32)
BLUE = (0.24, 0.68, 1.00)
GOLD = (1.00, 0.84, 0.18)
GREEN = (0.20, 0.88, 0.48)
ANS_T, LOOP_T = 6.0, 9.0
_FIRST = []


def orb(ctx, x, y, r, col):
    ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()


def tri(ctx, x, y, r, col):
    ctx.move_to(x, y - r)
    ctx.line_to(x + r, y + r * 0.85)
    ctx.line_to(x - r, y + r * 0.85)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()


def sq(ctx, x, y, r, col):
    rrect(ctx, x - r, y - r, r * 2, r * 2, 10)
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.06, 0.08, 0.15)
    g.add_color_stop_rgb(1.0, 0.10, 0.13, 0.24)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "90% PICK 45!", W / 2, 185, 76, RED, stroke=(0, 0, 0), sw=7)
    text(ctx, "USE BODMAS / PEMDAS!", W / 2, 265, 42, GOLD, stroke=(0, 0, 0), sw=4)

    # Timer bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 325, 800, 34, 17)
    ctx.set_source_rgb(0.16, 0.20, 0.30)
    ctx.fill()
    if rem > 0.0:
        rrect(ctx, 140, 325, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
        ctx.fill()
    text(ctx, f"{max(0, math.ceil(ANS_T - t))}s" if t < ANS_T else "TIME'S UP!", W / 2, 342, 26, WHITE, stroke=(0, 0, 0), sw=3)

    bob = math.sin(t * 4.5) * 5.0
    rows_y = [500, 680, 860, 1060]
    for ry in rows_y:
        rrect(ctx, 90, ry - 64, 900, 128, 22)
        fill_outline(ctx, (0.12, 0.16, 0.26), 3.5)

    # Row 1: R + R + R = 30
    orb(ctx, 210, rows_y[0] + bob, 32, RED)
    text(ctx, "+", 300, rows_y[0], 54, WHITE)
    orb(ctx, 390, rows_y[0] - bob, 32, RED)
    text(ctx, "+", 480, rows_y[0], 54, WHITE)
    orb(ctx, 570, rows_y[0] + bob, 32, RED)
    text(ctx, "= 30", 760, rows_y[0], 62, GOLD)

    # Row 2: R + B + B = 20
    orb(ctx, 210, rows_y[1] + bob, 32, RED)
    text(ctx, "+", 300, rows_y[1], 54, WHITE)
    tri(ctx, 390, rows_y[1] - bob, 32, BLUE)
    text(ctx, "+", 480, rows_y[1], 54, WHITE)
    tri(ctx, 570, rows_y[1] + bob, 32, BLUE)
    text(ctx, "= 20", 760, rows_y[1], 62, GOLD)

    # Row 3: B + Y * Y = 14
    tri(ctx, 210, rows_y[2] + bob, 32, BLUE)
    text(ctx, "+", 300, rows_y[2], 54, WHITE)
    sq(ctx, 390, rows_y[2] - bob, 28, GOLD)
    text(ctx, "×", 480, rows_y[2], 54, WHITE)
    sq(ctx, 570, rows_y[2] + bob, 28, GOLD)
    text(ctx, "= 14", 760, rows_y[2], 62, GOLD)

    # Row 4: R + B * Y = ?
    orb(ctx, 210, rows_y[3] + bob, 32, RED)
    text(ctx, "+", 300, rows_y[3], 54, WHITE)
    tri(ctx, 390, rows_y[3] - bob, 32, BLUE)
    text(ctx, "×", 480, rows_y[3], 54, RED if t >= ANS_T else WHITE)
    sq(ctx, 570, rows_y[3] + bob, 28, GOLD)
    text(ctx, "= 25!" if t >= ANS_T else "= ?", 760, rows_y[3], 66, GREEN if t >= ANS_T else WHITE)

    # 4 Choices
    opts = [("1) 45", False), ("2) 25", True), ("3) 30", False), ("4) 18", False)]
    for i, (lbl, ok) in enumerate(opts):
        ox = 165 + i * 250
        bg = (0.12, 0.36, 0.22) if (t >= ANS_T and ok) else (0.14, 0.18, 0.28)
        rrect(ctx, ox - 108, 1270, 216, 110, 18)
        fill_outline(ctx, bg, 4.0)
        text(ctx, lbl, ox, 1325, 44, GREEN if (t >= ANS_T and ok) else WHITE, stroke=(0, 0, 0), sw=4)

    msg = "COMMENT 1, 2, 3 OR 4!" if t < ANS_T else "10 + (5 × 3) = 25! (PEMDAS)"
    text(ctx, msg, W / 2, 1475, 44, GOLD if t < ANS_T else GREEN, stroke=(0, 0, 0), sw=4)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=103,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(3.5, ANS_T))
    put(bed, 0, 0.55)
    for k in range(6):
        put(tone([1200], 0.08, 28, 0.24), 0.05 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.34), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 3.0), ("p02_ans", 7.2)]:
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
    for f in range(int(DUR * FPS)):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
