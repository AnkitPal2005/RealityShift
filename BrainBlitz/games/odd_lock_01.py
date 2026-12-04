"""Brain Blitz odd_lock_01 - "ONLY 1% SPOT THE UNLOCKED PADLOCK IN 5s!" (10.0s, Global English)."""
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

NAME = "odd_lock_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 31
STYLE = "house"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.25, 0.32)
GREEN = (0.20, 0.88, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.24, 0.86, 1.00)

ANS_T, LOOP_T = 5.5, 9.0
ODD_IDX = 22  # row 3, col 4 (0-indexed in 6x6)
CELL = 148
GX0 = (W - 6 * CELL) / 2
GY0 = 490
_FIRST = []


def draw_padlock(ctx, cx, cy, s, unlocked=False, highlight=False):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    col = GREEN if highlight else (GOLD if unlocked else (0.78, 0.85, 0.96))
    # Shackle
    ctx.set_line_width(9)
    ctx.set_source_rgb(*col)
    if unlocked:
        ctx.arc(8, -22, 20, math.pi * 1.05, math.pi * 1.95)
    else:
        ctx.arc(0, -16, 20, math.pi, 0)
    ctx.stroke()
    # Body
    rrect(ctx, -26, -12, 52, 42, 9)
    ctx.set_source_rgb(*(GREEN if highlight else (0.20, 0.28, 0.42)))
    ctx.fill_preserve()
    ctx.set_line_width(3.5)
    ctx.set_source_rgb(*col)
    ctx.stroke()
    # Keyhole
    ctx.arc(0, 6, 6, 0, math.tau)
    ctx.set_source_rgb(*(0.06, 0.08, 0.14))
    ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.07, 0.14)
    g.add_color_stop_rgb(1.0, 0.10, 0.08, 0.20)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "99% MISS THIS!", W / 2, 180, 74, RED, stroke=(0, 0, 0), sw=7)
    text(ctx, "FIND THE UNLOCKED PADLOCK!", W / 2, 265, 42, GOLD, stroke=(0, 0, 0), sw=4)

    # Timer bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 330, 800, 34, 17)
    ctx.set_source_rgb(0.15, 0.19, 0.30)
    ctx.fill()
    if rem > 0.0:
        rrect(ctx, 140, 330, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
        ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "TIME'S UP!", W / 2, 347, 26, WHITE, stroke=(0, 0, 0), sw=3)

    for idx in range(36):
        r, c = divmod(idx, 6)
        cx = GX0 + (c + 0.5) * CELL
        cy = GY0 + (r + 0.5) * CELL + 4.0 * math.sin(t * 4.5 + r * 0.6 + c * 0.5)
        is_odd = idx == ODD_IDX
        hi = is_odd and t >= ANS_T
        bg = (0.14, 0.36, 0.22) if hi else (0.13, 0.17, 0.27)
        rrect(ctx, cx - CELL * 0.43, cy - CELL * 0.43, CELL * 0.86, CELL * 0.86, 16)
        fill_outline(ctx, bg, 3.0)
        draw_padlock(ctx, cx, cy + 4, 1.0 + (0.12 * math.sin(t * 10) if hi else 0.0), unlocked=is_odd, highlight=hi)

    if t < ANS_T:
        rrect(ctx, 120, 1420, 840, 105, 22)
        fill_outline(ctx, (0.12, 0.16, 0.26), 4)
        text(ctx, "COMMENT ROW & COLUMN!", W / 2, 1472, 42, CYAN, stroke=(0, 0, 0), sw=4)
    else:
        u = ease_out_back(clamp((t - ANS_T) / 0.3, 0.0, 1.0))
        rrect(ctx, 120, 1410, 840, 125, 22)
        fill_outline(ctx, (0.09, 0.24, 0.16), 4)
        text(ctx, "ROW 4, COL 5 WAS UNLOCKED!", W / 2, 1452, int(42 * u), GREEN, stroke=(0, 0, 0), sw=4)
        text(ctx, "DID YOU SPOT IT? COMMENT!", W / 2, 1505, 32, GOLD, stroke=(0, 0, 0), sw=3)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=101,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(3.0, ANS_T))
    put(bed, 0, 0.55)
    for k in range(5):
        put(tone([1320], 0.08, 28, 0.25), 0.05 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.32), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 2.8), ("p02_ans", 7.0)]:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.2)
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
