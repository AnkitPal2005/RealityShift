"""Brain Blitz hidden_path_01 - "ONLY 3% ESCAPE! WHICH PORTAL EXITS?" Teleport Maze (10.0s, English-only).

6x6 cyber maze with 3 color-coded teleport portal pairs (CYAN, PURPLE, GREEN decoy):
  Ball drops at (1,0) -> (3,0) -> (3,1) [CYAN IN] -> teleports to (0,3) -> (2,3) -> (2,4) [PURPLE IN]
  -> teleports to (4,2) -> (5,2) -> (5,5) -> shoots out EXIT 4!
"""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease_out_back, fill_outline, rrect, text  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "hidden_path_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 35
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.14, 0.88, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.88, 0.48)
PURPLE = (0.74, 0.40, 1.0)

GO_T = 5.5
HIT_T = 8.0
LOOP_T = 9.4

COLS, ROWS = 6, 6
CELL = 136
MX = (W - COLS * CELL) // 2   # 132
MY = 450


def cell_xy(c, r):
    return MX + (c + 0.5) * CELL, MY + (r + 0.5) * CELL


# Walls: (c1, r1, c2, r2) solid barriers between adjacent cells, plus open outer exits
EXITS = [(0, "1"), (2, "2"), (3, "3"), (5, "4")]  # col -> label

# Path segments (continuous runs separated by teleports)
SEG1 = [(1, -0.7), (1, 0), (3, 0), (3, 1)]       # enters CYAN at (3,1)
SEG2 = [(0, 3), (2, 3), (2, 4)]                  # exits CYAN at (0,3) -> enters PURPLE at (2,4)
SEG3 = [(4, 2), (5, 2), (5, 5), (5, 6.2)]        # exits PURPLE at (4,2) -> EXIT 4

PORTALS = [
    ((3, 1), CYAN, "A"),
    ((0, 3), CYAN, "A"),
    ((2, 4), PURPLE, "B"),
    ((4, 2), PURPLE, "B"),
    ((5, 0), GREEN, "C"),   # decoy pair
    ((1, 5), GREEN, "C"),
]

# Internal walls that guide/block the maze cleanly
WALLS_H = [  # horizontal wall BELOW cell (c, r)
    (0, 0), (1, 0), (2, 0), (4, 0),
    (1, 1), (2, 1), (3, 1), (5, 1),
    (0, 2), (1, 2), (3, 2), (4, 2),
    (0, 3), (1, 3), (3, 3), (4, 3),
    (1, 4), (2, 4), (4, 4),
]
WALLS_V = [  # vertical wall RIGHT of cell (c, r)
    (0, 0), (3, 0),
    (1, 1), (3, 1), (4, 1),
    (0, 2), (2, 2), (3, 2),
    (2, 3), (4, 3),
    (0, 4), (2, 4), (3, 4),
    (1, 5), (3, 5), (4, 5),
]


def _seg_pos(seg, u):
    pts = [cell_xy(c, r) for c, r in seg]
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts[:-1], pts[1:])]
    tot = sum(lens)
    target = tot * clamp(u)
    acc = 0.0
    for (x1, y1), (x2, y2), L in zip(pts[:-1], pts[1:], lens):
        if acc + L >= target:
            r = (target - acc) / max(1.0, L)
            return x1 + (x2 - x1) * r, y1 + (y2 - y1) * r
        acc += L
    return pts[-1]


def _draw_portal(ctx, c, r, col, t):
    px, py = cell_xy(c, r)
    g = cairo.RadialGradient(px, py, 8, px, py, 56)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], 0.75)
    g.add_color_stop_rgba(1, col[0], col[1], col[2], 0.0)
    ctx.set_source(g)
    ctx.arc(px, py, 56, 0, math.tau)
    ctx.fill()

    ctx.save()
    ctx.translate(px, py)
    ctx.rotate(t * 2.8)
    for k in range(3):
        a0 = k * math.tau / 3
        ctx.arc(0, 0, 34, a0, a0 + 1.35)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(7)
        ctx.stroke()
    ctx.restore()
    ctx.arc(px, py, 16, 0, math.tau)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()


def draw_scene(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.06, 0.14)
    g.add_color_stop_rgb(0.55, 0.08, 0.10, 0.20)
    g.add_color_stop_rgb(1.0, 0.04, 0.05, 0.10)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Hook
    rrect(ctx, 140, 115, 800, 92, 24)
    fill_outline(ctx, RED, 6)
    text(ctx, "ONLY 3% SOLVE THIS!", 540, 178, 54, WHITE)
    text(ctx, "MATCHING COLORS TELEPORT", 540, 260, 42, CYAN, stroke=INK, sw=5)
    text(ctx, "WHICH EXIT DOES THE BALL HIT?", 540, 318, 44, GOLD, stroke=INK, sw=5)

    # Maze board
    rrect(ctx, MX - 14, MY - 14, COLS * CELL + 28, ROWS * CELL + 28, 22)
    fill_outline(ctx, (0.09, 0.12, 0.22), 6)

    # Subtle grid
    ctx.set_source_rgba(0.35, 0.55, 0.9, 0.12)
    ctx.set_line_width(2)
    for c in range(1, COLS):
        ctx.move_to(MX + c * CELL, MY)
        ctx.line_to(MX + c * CELL, MY + ROWS * CELL)
        ctx.stroke()
    for r in range(1, ROWS):
        ctx.move_to(MX, MY + r * CELL)
        ctx.line_to(MX + COLS * CELL, MY + r * CELL)
        ctx.stroke()

    # Outer maze border (with entrance at col 1, exits at EXITS)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(0.75, 0.85, 1.0)
    ctx.set_line_width(10)
    # Left & Right walls
    ctx.move_to(MX, MY)
    ctx.line_to(MX, MY + ROWS * CELL)
    ctx.move_to(MX + COLS * CELL, MY)
    ctx.line_to(MX + COLS * CELL, MY + ROWS * CELL)
    ctx.stroke()
    # Top wall (gap at col 1)
    for c in range(COLS):
        if c != 1:
            ctx.move_to(MX + c * CELL, MY)
            ctx.line_to(MX + (c + 1) * CELL, MY)
    # Bottom wall (gaps at EXITS)
    exit_cols = {c for c, _ in EXITS}
    for c in range(COLS):
        if c not in exit_cols:
            ctx.move_to(MX + c * CELL, MY + ROWS * CELL)
            ctx.line_to(MX + (c + 1) * CELL, MY + ROWS * CELL)
    ctx.stroke()

    # Internal walls
    for c, r in WALLS_H:
        ctx.move_to(MX + c * CELL, MY + (r + 1) * CELL)
        ctx.line_to(MX + (c + 1) * CELL, MY + (r + 1) * CELL)
    for c, r in WALLS_V:
        ctx.move_to(MX + (c + 1) * CELL, MY + r * CELL)
        ctx.line_to(MX + (c + 1) * CELL, MY + (r + 1) * CELL)
    ctx.set_source_rgb(0.75, 0.85, 1.0)
    ctx.set_line_width(10)
    ctx.stroke()

    # Portals
    for (pc, pr), pcol, _ in PORTALS:
        _draw_portal(ctx, pc, pr, pcol, t)

    # Start arrow
    sx, sy = cell_xy(1, -0.55)
    text(ctx, "START", sx, sy - 38, 30, GOLD, stroke=INK, sw=4)

    # Exits 1, 2, 3, 4
    for ec, elbl in EXITS:
        ex, ey = cell_xy(ec, 6.25)
        win = (t >= HIT_T and elbl == "4")
        rrect(ctx, ex - 52, ey - 44, 104, 88, 18)
        fill_outline(ctx, GREEN if win else (0.16, 0.21, 0.34), 5)
        text(ctx, elbl, ex, ey + 18, 48, INK if win else WHITE)

    # Ball motion: hovers/pulses at start 0..GO_T, then zips through SEG1 -> SEG2 -> SEG3
    if t < GO_T:
        bx, by = cell_xy(1, -0.45 + 0.06 * math.sin(t * 6.0))
    else:
        u = clamp((t - GO_T) / (HIT_T - GO_T))
        if u < 0.36:
            bx, by = _seg_pos(SEG1, u / 0.36)
        elif u < 0.66:
            bx, by = _seg_pos(SEG2, (u - 0.36) / 0.30)
        else:
            bx, by = _seg_pos(SEG3, (u - 0.66) / 0.34)

    g2 = cairo.RadialGradient(bx, by, 6, bx, by, 44)
    g2.add_color_stop_rgba(0, GOLD[0], GOLD[1], GOLD[2], 0.9)
    g2.add_color_stop_rgba(1, GOLD[0], GOLD[1], GOLD[2], 0.0)
    ctx.set_source(g2)
    ctx.arc(bx, by, 44, 0, math.tau)
    ctx.fill()
    ctx.arc(bx, by, 22, 0, math.tau)
    ctx.set_source_rgb(*GOLD)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4)
    ctx.stroke()

    # Countdown / Answer bar
    if t < GO_T:
        u = clamp(t / GO_T)
        rrect(ctx, 160, 1465, 760, 32, 16)
        fill_outline(ctx, (0.14, 0.18, 0.28), 4)
        rrect(ctx, 166, 1471, max(12, 748 * (1.0 - u)), 20, 10)
        ctx.set_source_rgb(*(GOLD if u < 0.7 else RED))
        ctx.fill()
        text(ctx, "COMMENT 1, 2, 3 OR 4!", 540, 1555, 42, GOLD, stroke=INK, sw=5)
    elif t >= HIT_T:
        u = ease_out_back(clamp((t - HIT_T) / 0.4))
        ctx.save()
        ctx.translate(540, 1515)
        ctx.scale(u, u)
        rrect(ctx, -330, -52, 660, 104, 24)
        fill_outline(ctx, GREEN, 6)
        text(ctx, "EXIT 4! DID YOU TRACE IT?", 0, 16, 46, INK)
        ctx.restore()


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        u = clamp((t - LOOP_T) / (DUR - LOOP_T))
        ctx.push_group()
        draw_scene(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(u)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=35,
                    breaks=[(HIT_T - 0.25, HIT_T + 0.20)], build=(3.8, GO_T))
    put(bed, 0, 0.52)

    for k in range(5):
        put(tone([980 if k < 3 else 1360], 0.08, 28, 0.24), 0.1 + k * 1.05)

    # Teleport zaps
    put(tone([1500, 620], 0.22, 14, 0.30), GO_T + 0.36 * (HIT_T - GO_T))
    put(tone([1700, 740], 0.22, 14, 0.30), GO_T + 0.66 * (HIT_T - GO_T))

    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.32), HIT_T + j * 0.06)

    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_mid", 6.8), ("p02_hit", 8.6)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    if preview:
        print("previews in", OUT)
        return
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
