"""Brain Blitz connect_lines_01 - "CONNECT 1-4 WITHOUT CROSSING!" (15.0s, Language-Free Visual Puzzle).

5x5 Numberlink grid with 4 pairs (1=Red, 2=Blue, 3=Gold, 4=Green).
Disjoint verified paths:
  1: (0,0)->(1,0)->(2,0)->(3,0)->(3,1)
  2: (1,1)->(0,1)->(0,2)->(0,3)->(1,3)->(2,3)->(3,3)->(4,3)->(4,2)->(4,1)->(4,0)
  3: (1,2)->(2,2)->(3,2)
  4: (0,4)->(1,4)->(2,4)->(3,4)->(4,4)
"""
import os
import sys
import math
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, text, rrect, fill_outline  # noqa: E402

NAME = "connect_lines_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 15.0
BEAT_NO = 24
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.95, 0.24, 0.30)
BLUE = (0.22, 0.62, 1.00)
GOLD = (1.00, 0.82, 0.18)
GREEN = (0.20, 0.86, 0.46)
BG_TOP = (0.06, 0.08, 0.14)
BG_BOT = (0.11, 0.14, 0.24)

PATHS = [
    ("1", RED, [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1)]),
    ("2", BLUE, [(1, 1), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (4, 0)]),
    ("3", GOLD, [(1, 2), (2, 2), (3, 2)]),
    ("4", GREEN, [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4)]),
]
# Verify zero overlapping cells
_used = [pt for _, _, p in PATHS for pt in p]
assert len(_used) == len(set(_used)), "Overlapping cells in Numberlink!"

ANS_T, PROMPT_T, LOOP_T = 7.0, 12.2, 13.8
CELL = 165
GX0 = (W - 5 * CELL) / 2
GY0 = 490


def cell_center(r, c):
    return GX0 + (c + 0.5) * CELL, GY0 + (r + 0.5) * CELL


def draw_partial_path(ctx, pts, prog, col):
    if prog <= 0.0 or len(pts) < 2:
        return
    segs = len(pts) - 1
    exact = prog * segs
    full = int(exact)
    frac = exact - full
    ctx.save()
    ctx.set_source_rgb(*col)
    ctx.set_line_width(22)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    x0, y0 = cell_center(*pts[0])
    ctx.move_to(x0, y0)
    for i in range(1, min(full + 1, len(pts))):
        xi, yi = cell_center(*pts[i])
        ctx.line_to(xi, yi)
    if full < segs and frac > 0:
        ax, ay = cell_center(*pts[full])
        bx, by = cell_center(*pts[full + 1])
        ctx.line_to(ax + (bx - ax) * frac, ay + (by - ay) * frac)
    ctx.stroke()
    ctx.restore()


_FIRST = []


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, *BG_TOP)
    g.add_color_stop_rgb(1.0, *BG_BOT)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "CONNECT 1 TO 4", W / 2, 185, 68, GOLD, stroke=(0, 0, 0), sw=6)
    text(ctx, "NO CROSSING LINES!", W / 2, 265, 44, RED, stroke=(0, 0, 0), sw=4)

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
    text(ctx, f"{secs}s" if t < ANS_T else "SOLUTION!", W / 2, 342, 26, WHITE, stroke=(0, 0, 0), sw=3)

    # 5x5 board
    rrect(ctx, GX0 - 16, GY0 - 16, 5 * CELL + 32, 5 * CELL + 32, 24)
    fill_outline(ctx, (0.09, 0.12, 0.20), 4.0)
    for r in range(5):
        for c in range(5):
            rrect(ctx, GX0 + c * CELL + 8, GY0 + r * CELL + 8, CELL - 16, CELL - 16, 16)
            ctx.set_source_rgb(0.13, 0.17, 0.27)
            ctx.fill()

    # Draw animated paths for t >= ANS_T
    for i, (_, col, pts) in enumerate(PATHS):
        p0 = ANS_T + i * 1.15
        if t >= p0:
            draw_partial_path(ctx, pts, clamp((t - p0) / 1.0, 0.0, 1.0), col)

    # Draw number nodes (always pulsing from t=0.0!)
    for idx, (label, col, pts) in enumerate(PATHS):
        pulse = 1.0 + 0.06 * math.sin(t * 5.0 + idx)
        for end_pt in (pts[0], pts[-1]):
            cx, cy = cell_center(*end_pt)
            ctx.arc(cx, cy, 48 * pulse, 0, math.tau)
            fill_outline(ctx, col, 4.0)
            text(ctx, label, cx, cy, 46, WHITE, stroke=(0, 0, 0), sw=4)

    # Bottom CTA
    if t < PROMPT_T:
        rrect(ctx, 140, 1410, 800, 105, 22)
        fill_outline(ctx, (0.12, 0.16, 0.26), 4)
        text(ctx, "CAN YOU TRACE ALL 4?", W / 2, 1462, 44, WHITE, stroke=(0, 0, 0), sw=4)
    else:
        u = ease_out_back(clamp((t - PROMPT_T) / 0.3, 0.0, 1.0))
        rrect(ctx, 140, 1410, 800, 105, 22)
        fill_outline(ctx, (0.09, 0.24, 0.16), 4)
        text(ctx, "SOLVED IT? COMMENT YES / NO!", W / 2, 1462, int(42 * u), GREEN, stroke=(0, 0, 0), sw=4)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=61,
                    breaks=[(ANS_T - 0.3, ANS_T + 0.2)], build=(5.0, ANS_T))
    put(bed, 0, 0.5)
    for k in range(7):
        put(tone([1200], 0.08, 28, 0.25), 0.05 + k)
    for i in range(4):
        put(tone([784 + i * 160], 0.22, 10, 0.32), ANS_T + i * 1.15)
    put(tone([1046.5, 1318.5, 1568.0], 0.8, 4, 0.32), PROMPT_T)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_solve", 9.5), ("p02_end", 12.8)]:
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
