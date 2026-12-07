"""Brain Blitz cups_03 - "WHICH GLASS HAS THE BALL?" Neon Arcade 4-Glass Shell Game (10.5s, Global English)."""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402

NAME = "cups_03"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.5
BEAT_NO = 37
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.98, 0.25, 0.35)
GREEN = (0.18, 0.92, 0.52)
GOLD = (1.00, 0.86, 0.20)
CYAN = (0.20, 0.90, 1.00)
NEON_PINK = (1.00, 0.22, 0.68)

SLOT_X = [175, 418, 662, 905]
BASE_Y = 1030
# Ball starts in cup index 2 (Slot 3): 2 -> 3 -> 0 -> 1 -> 2 -> 1 -> 3 -> 0 (Final = Slot 0, Glass #1!)
SWAPS = [
    (0.65, 1.40, 2, 3),
    (1.40, 2.15, 0, 3),
    (2.15, 2.90, 0, 1),
    (2.90, 3.65, 1, 2),
    (3.65, 4.40, 2, 1),
    (4.40, 5.15, 1, 3),
    (5.15, 5.90, 3, 0),
]
ANS_T, LOOP_T = 7.7, 9.7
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
            arc = math.sin(u * math.pi) * 150
            pos[ca] = (xa + (xb - xa) * u, BASE_Y - arc)
            pos[cb] = (xb + (xa - xb) * u, BASE_Y + arc)
            break
    return pos, order


def draw_glow_ball(ctx, x, y, r=30):
    g = cairo.RadialGradient(x - 6, y - 6, 4, x, y, r * 1.6)
    g.add_color_stop_rgba(0.0, 1.0, 1.0, 0.85, 1.0)
    g.add_color_stop_rgba(0.45, 1.0, 0.80, 0.15, 0.95)
    g.add_color_stop_rgba(1.0, 1.0, 0.55, 0.05, 0.0)
    ctx.set_source(g)
    ctx.arc(x, y, r * 1.6, 0, math.tau)
    ctx.fill()

    ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source_rgb(*GOLD)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()


def draw_glass(ctx, x, y, lift=0.0, tint=(0.20, 0.72, 0.96)):
    ctx.save()
    ctx.translate(x, y - lift)
    # Frosted neon glass body
    ctx.move_to(-72, -92)
    ctx.line_to(72, -92)
    ctx.line_to(56, 78)
    ctx.line_to(-56, 78)
    ctx.close_path()
    ctx.set_source_rgba(tint[0], tint[1], tint[2], 0.88)
    ctx.fill_preserve()
    ctx.set_line_width(5)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()
    # Specular glass highlight stripe
    ctx.move_to(-48, -76)
    ctx.line_to(-32, -76)
    ctx.line_to(-22, 62)
    ctx.line_to(-36, 62)
    ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.35)
    ctx.fill()
    # Neon rim
    rrect(ctx, -78, -104, 156, 18, 9)
    ctx.set_source_rgb(*CYAN)
    ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.04, 0.05, 0.14)
    g.add_color_stop_rgb(0.55, 0.07, 0.10, 0.24)
    g.add_color_stop_rgb(1.0, 0.03, 0.04, 0.10)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Subtle neon grid lines
    ctx.set_source_rgba(0.20, 0.85, 1.0, 0.08)
    ctx.set_line_width(2)
    for gx in range(90, W, 180):
        ctx.move_to(gx, 0)
        ctx.line_to(gx, H)
    ctx.stroke()

    text(ctx, "WHICH GLASS HAS THE BALL?", W / 2, 185, 62, GOLD, stroke=(0, 0, 0), sw=7)
    text(ctx, "95% LOSE TRACK!", W / 2, 265, 46, NEON_PINK, stroke=(0, 0, 0), sw=5)

    # Neon arcade table
    rrect(ctx, 50, BASE_Y + 72, 980, 38, 16)
    ctx.set_source_rgb(0.12, 0.16, 0.30)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*CYAN)
    ctx.stroke()

    pos, _ = cup_positions(t)
    bx, _ = pos[2]
    if t < 0.65 or t >= ANS_T:
        draw_glow_ball(ctx, bx, BASE_Y + 34, 30)

    tints = [(0.18, 0.68, 0.96), (0.94, 0.24, 0.56), (0.58, 0.32, 0.96), (0.16, 0.82, 0.64)]
    for i in range(4):
        cx, cy = pos[i]
        lift = 0.0
        if t < 0.65 and i == 2:
            lift = 120.0 * (1.0 - clamp((t - 0.30) / 0.35, 0.0, 1.0))
        elif t >= ANS_T and i == 2:
            lift = 140.0 * ease_out_back(clamp((t - ANS_T) / 0.35, 0.0, 1.0))
        draw_glass(ctx, cx, cy, lift=lift, tint=tints[i])

    for idx, sx in enumerate(SLOT_X):
        col = GREEN if (t >= ANS_T and idx == 0) else WHITE
        rrect(ctx, sx - 46, BASE_Y + 140, 92, 74, 16)
        fill_outline(ctx, (0.10, 0.14, 0.26), 3)
        text(ctx, str(idx + 1), sx, BASE_Y + 177, 46, col, stroke=(0, 0, 0), sw=4)

    if t < 5.9:
        text(ctx, "DON'T BLINK...", W / 2, 1445, 48, CYAN, stroke=(0, 0, 0), sw=5)
    elif t < ANS_T:
        text(ctx, "1, 2, 3 OR 4? COMMENT!", W / 2, 1445, 54, GOLD, stroke=(0, 0, 0), sw=5)
    else:
        text(ctx, "GLASS #1 HAD THE BALL!", W / 2, 1445, 52, GREEN, stroke=(0, 0, 0), sw=5)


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
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(4.8, ANS_T))
    put(bed, 0, 0.55)
    for t0, _, _, _ in SWAPS:
        put(tone([720, 1080], 0.08, 24, 0.25), t0)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.34), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    raw = os.path.join(OUT, "raw.mp4")
    aud = os.path.join(OUT, "audio.wav")
    final = os.path.join(OUT, f"{NAME}_short.mp4")
    build_audio(aud)
    import subprocess
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", raw,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(FPS * DUR)):
        draw_frame(ctx, f / FPS)
        proc.stdin.write(surf.get_data())
    proc.stdin.close()
    proc.wait()
    subprocess.run([
        "ffmpeg", "-y", "-i", raw, "-i", aud,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final,
    ], check=True)
    print(f"DONE: {final}")


if __name__ == "__main__":
    main()
