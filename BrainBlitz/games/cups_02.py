"""Brain Blitz cups_02 - "WHICH CUP HAS THE DIAMOND?" 4-Cup Fast Shell Game (10.0s, Global English)."""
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

NAME = "cups_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 32
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.25, 0.32)
GREEN = (0.20, 0.88, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.24, 0.86, 1.00)

SLOT_X = [180, 420, 660, 900]
BASE_Y = 1040
SWAPS = [
    (0.8, 1.5, 1, 2),
    (1.6, 2.3, 0, 2),
    (2.4, 3.1, 2, 3),
    (3.2, 3.9, 1, 3),
    (4.0, 4.7, 0, 1),
    (4.8, 5.5, 1, 2),
]
# Cup 1 starts with diamond: 1 -> 2 -> 0 -> 0 -> 0 -> 1 -> 2 (Final slot = 2, i.e., Cup 3!)
ANS_T, LOOP_T = 7.2, 9.2
_FIRST = []


def cup_positions(t):
    order = [0, 1, 2, 3]
    pos = [(SLOT_X[i], BASE_Y) for i in range(4)]
    for t0, t1, a, b in SWAPS:
        if t >= t1:
            order[a], order[b] = order[b], order[a]
            pos[order[a]] = (SLOT_X[a], BASE_Y)
            pos[order[b]] = (SLOT_X[b], BASE_Y)
        elif t > t0:
            u = ease((t - t0) / (t1 - t0))
            ca, cb = order[a], order[b]
            xa, xb = SLOT_X[a], SLOT_X[b]
            arc = math.sin(u * math.pi) * 145
            pos[ca] = (xa + (xb - xa) * u, BASE_Y - arc)
            pos[cb] = (xb + (xa - xb) * u, BASE_Y + arc)
            break
    return pos, order


def draw_diamond(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(0, -34)
    ctx.line_to(32, -6)
    ctx.line_to(0, 36)
    ctx.line_to(-32, -6)
    ctx.close_path()
    ctx.set_source_rgb(*CYAN)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()
    ctx.restore()


def draw_cup(ctx, x, y, lift=0.0, col=(0.88, 0.26, 0.36)):
    ctx.save()
    ctx.translate(x, y - lift)
    ctx.move_to(-64, -85)
    ctx.line_to(64, -85)
    ctx.line_to(84, 75)
    ctx.line_to(-84, 75)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_line_width(5)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()
    rrect(ctx, -70, -96, 140, 20, 8)
    ctx.set_source_rgb(*GOLD)
    ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.06, 0.05, 0.14)
    g.add_color_stop_rgb(1.0, 0.14, 0.07, 0.18)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "FOLLOW THE DIAMOND!", W / 2, 185, 68, GOLD, stroke=(0, 0, 0), sw=7)
    text(ctx, "90% LOSE TRACK!", W / 2, 265, 44, RED, stroke=(0, 0, 0), sw=4)

    # Table surface
    rrect(ctx, 60, BASE_Y + 70, 960, 36, 14)
    ctx.set_source_rgb(0.20, 0.24, 0.36)
    ctx.fill()

    pos, _ = cup_positions(t)
    # Diamond sits under cup #1 (index 1)
    dx, dy = pos[1]
    if t < 0.8 or t >= ANS_T:
        draw_diamond(ctx, dx, BASE_Y + 28, 1.1)

    cup_cols = [(0.92, 0.26, 0.36), (0.24, 0.62, 0.96), (0.96, 0.56, 0.18), (0.58, 0.32, 0.92)]
    for i in range(4):
        cx, cy = pos[i]
        lift = 0.0
        if t < 0.8 and i == 1:
            lift = 110.0 * (1.0 - clamp((t - 0.45) / 0.35, 0.0, 1.0))
        elif t >= ANS_T and i == 1:
            lift = 135.0 * ease_out_back(clamp((t - ANS_T) / 0.35, 0.0, 1.0))
        draw_cup(ctx, cx, cy, lift=lift, col=cup_cols[i])

    # Slot numbers 1..4
    for idx, sx in enumerate(SLOT_X):
        col = GREEN if (t >= ANS_T and idx == 2) else WHITE
        rrect(ctx, sx - 46, BASE_Y + 135, 92, 74, 16)
        fill_outline(ctx, (0.14, 0.18, 0.28), 3)
        text(ctx, str(idx + 1), sx, BASE_Y + 172, 46, col, stroke=(0, 0, 0), sw=4)

    if t < 5.5:
        text(ctx, "WATCH CLOSELY...", W / 2, 1440, 46, CYAN, stroke=(0, 0, 0), sw=4)
    elif t < ANS_T:
        text(ctx, "1, 2, 3 OR 4? COMMENT!", W / 2, 1440, 52, GOLD, stroke=(0, 0, 0), sw=5)
    else:
        text(ctx, "CUP #3 HAD THE DIAMOND!", W / 2, 1440, 50, GREEN, stroke=(0, 0, 0), sw=5)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=102,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(4.5, ANS_T))
    put(bed, 0, 0.55)
    for t0, _, _, _ in SWAPS:
        put(tone([780, 1040], 0.09, 24, 0.24), t0)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.34), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 2.7), ("p02_ans", 8.0)]:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 6.0)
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
