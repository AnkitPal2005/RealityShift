"""Brain Blitz cube_count_01 - "96% MISS HIDDEN CUBES! HOW MANY?" 3D Isometric Stack (10.0s, English-only).

3x3 isometric stack with hidden support cubes underneath:
  Heights:
    (0,0):4, (1,0):3, (2,0):1
    (0,1):2, (1,1):2, (2,1):1
    (0,2):1, (1,2):1, (2,2):1
  Total = 16 cubes! At t=5.5s, layers separate vertically & light up 1..16 so hidden cubes are revealed!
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

NAME = "cube_count_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 36
STYLE = "dnb"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.14, 0.88, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.88, 0.48)

GO_T = 5.5
HIT_T = 8.0
LOOP_T = 9.4

HEIGHTS = {
    (0, 0): 4, (1, 0): 3, (2, 0): 1,
    (0, 1): 2, (1, 1): 2, (2, 1): 1,
    (0, 2): 1, (1, 2): 1, (2, 2): 1,
}
# Build ordered list back-to-front, bottom-to-top for painter's algorithm
CUBES = []
for z in range(4):
    for y in range(3):
        for x in range(3):
            if z < HEIGHTS[(x, y)]:
                CUBES.append((x, y, z))
TOTAL_CUBES = len(CUBES)  # 16

LAYER_COLS = [
    ((0.20, 0.72, 0.98), (0.12, 0.50, 0.78), (0.08, 0.36, 0.60)),  # z=0 Cyan
    ((0.68, 0.42, 0.98), (0.50, 0.28, 0.78), (0.36, 0.18, 0.58)),  # z=1 Purple
    ((1.00, 0.56, 0.20), (0.82, 0.38, 0.12), (0.60, 0.26, 0.08)),  # z=2 Orange
    ((1.00, 0.85, 0.20), (0.84, 0.64, 0.10), (0.62, 0.46, 0.06)),  # z=3 Gold
]


def _draw_iso_cube(ctx, cx, cy, sz, cols, lit=False):
    top_c, left_c, right_c = cols
    dx = sz * 0.866
    dy = sz * 0.5

    # Top face
    ctx.move_to(cx, cy - sz)
    ctx.line_to(cx + dx, cy - dy)
    ctx.line_to(cx, cy)
    ctx.line_to(cx - dx, cy - dy)
    ctx.close_path()
    ctx.set_source_rgb(*(GOLD if lit else top_c))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4.5)
    ctx.stroke()

    # Left face
    ctx.move_to(cx - dx, cy - dy)
    ctx.line_to(cx, cy)
    ctx.line_to(cx, cy + sz)
    ctx.line_to(cx - dx, cy + dy)
    ctx.close_path()
    ctx.set_source_rgb(*(GOLD if lit else left_c))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4.5)
    ctx.stroke()

    # Right face
    ctx.move_to(cx + dx, cy - dy)
    ctx.line_to(cx, cy)
    ctx.line_to(cx, cy + sz)
    ctx.line_to(cx + dx, cy + dy)
    ctx.close_path()
    ctx.set_source_rgb(*(GOLD if lit else right_c))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4.5)
    ctx.stroke()


def draw_scene(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.06, 0.07, 0.16)
    g.add_color_stop_rgb(0.55, 0.10, 0.12, 0.24)
    g.add_color_stop_rgb(1.0, 0.04, 0.05, 0.11)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Top hook
    rrect(ctx, 110, 115, 860, 92, 24)
    fill_outline(ctx, RED, 6)
    text(ctx, "96% MISS HIDDEN CUBES!", 540, 178, 52, WHITE)
    text(ctx, "HOW MANY CUBES IN TOTAL?", 540, 272, 48, GOLD, stroke=INK, sw=6)

    # Explode/separate layers during solve (GO_T -> HIT_T)
    sep = clamp((t - GO_T) / 0.8) if t >= GO_T else 0.0
    bob = math.sin(t * 2.8) * 10.0
    ox, oy = 540, 880 + bob
    sz = 92
    dx = sz * 0.866
    dy = sz * 0.5

    counted = 0
    if t >= GO_T + 0.4:
        counted = min(TOTAL_CUBES, int(((t - (GO_T + 0.4)) / (HIT_T - GO_T - 0.5)) * TOTAL_CUBES) + 1)

    for idx, (x, y, z) in enumerate(CUBES):
        spread = 1.0 + 0.48 * sep
        cx = ox + (x - y) * dx * spread
        cy = oy + (x + y) * dy * spread - z * (sz + 65 * sep)
        _draw_iso_cube(ctx, cx, cy, sz, LAYER_COLS[z], lit=(idx < counted and t < HIT_T))

    if GO_T <= t < HIT_T and counted > 0:
        text(ctx, f"COUNT: {counted}", 540, 1265, 64, GOLD, stroke=INK, sw=7)

    # Countdown bar
    if t < GO_T:
        u = clamp(t / GO_T)
        rrect(ctx, 160, 1225, 760, 32, 16)
        fill_outline(ctx, (0.14, 0.18, 0.28), 4)
        rrect(ctx, 166, 1231, max(12, 748 * (1.0 - u)), 20, 10)
        ctx.set_source_rgb(*(CYAN if u < 0.7 else RED))
        ctx.fill()

    # 4 Options (12, 14, 16, 18)
    opts = [(180, "12", False), (420, "14", False), (660, "16", True), (900, "18", False)]
    a_sel = ease_out_back(clamp((t - HIT_T) / 0.35)) if t >= HIT_T else 0.0
    for bx, lbl, is_ans in opts:
        sc = 1.0 + (0.10 * a_sel if is_ans else 0.0)
        ctx.save()
        ctx.translate(bx, 1410)
        ctx.scale(sc, sc)
        rrect(ctx, -95, -62, 190, 124, 22)
        bg = GREEN if (is_ans and t >= HIT_T) else (0.16, 0.21, 0.33)
        fill_outline(ctx, bg, 6)
        text(ctx, lbl, 0, 18, 54, INK if (is_ans and t >= HIT_T) else WHITE)
        ctx.restore()

    if t >= HIT_T:
        u = ease_out_back(clamp((t - HIT_T) / 0.4))
        ctx.save()
        ctx.translate(540, 1555)
        ctx.scale(u, u)
        rrect(ctx, -360, -48, 720, 96, 22)
        fill_outline(ctx, GOLD, 6)
        text(ctx, "16 CUBES! (4 WERE HIDDEN!)", 0, 16, 46, INK)
        ctx.restore()
    else:
        text(ctx, "COMMENT 12, 14, 16 OR 18!", 540, 1560, 42, GOLD, stroke=INK, sw=5)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=36,
                    breaks=[(HIT_T - 0.25, HIT_T + 0.20)], build=(3.8, GO_T))
    put(bed, 0, 0.52)

    for k in range(5):
        put(tone([960 if k < 3 else 1320], 0.08, 28, 0.24), 0.1 + k * 1.05)

    for c in range(TOTAL_CUBES):
        ct = GO_T + 0.4 + (c / TOTAL_CUBES) * (HIT_T - GO_T - 0.5)
        put(tone([720 + c * 50], 0.06, 26, 0.18), ct)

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
