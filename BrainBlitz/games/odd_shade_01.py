"""Brain Blitz odd_shade_01 - "ONLY 1% SPOT THE ODD COLOR IN 5s!" (10.5s, English-only global). 21 Dec 2026, Day 13/37.

Rich 6x6 grid of glossy, beveled emerald-teal tiles (core/shade.py) with columns A-F and rows 1-6.
One tile (E4: col 5, row 4) is a subtly shifted shade. Motion starts at t=0.0: tiles gently breathe in a diagonal
wave, a light sheen sweeps across the board, and the countdown bar ticks down in real time.

Timeline:
  0.0 - 5.5   shimmering 6x6 color-shade grid + 5 s countdown bar
  5.5 - 9.8   spotlight zooms onto E4, rings pulse, side-by-side shade comparison card pops in
  9.8 - 10.5  smooth cross-fade back to frame 0

Usage:  python games/odd_shade_01.py [--preview]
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

NAME = "odd_shade_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.5
BEAT_NO = 66
STYLE = "house"
SR = ln.SR

WHITE = (0.99, 0.99, 0.98)
RED = (0.98, 0.28, 0.34)
GREEN = (0.20, 0.90, 0.52)
GOLD = (1.00, 0.85, 0.18)
CYAN = (0.26, 0.88, 1.00)

ANS_T, LOOP_T = 5.5, 9.8
N = 6
ODD_C, ODD_R = 4, 3  # E4 (0-indexed: col 4, row 3)
COLS = "ABCDEF"

# Base teal-emerald vs subtle brighter lime-teal odd shade (visible to sharp eyes, tricky on scroll)
BASE_COL = (0.12, 0.58, 0.54)
ODD_COL = (0.24, 0.72, 0.55)

CELL = 136
GX0 = (W - N * CELL) / 2 + 24
GY0 = 510

UPLOAD = {
    "title": "Only 1% Spot The Odd Color Shade in 5 Seconds! | Day 13/37 #shorts",
    "description": (
        "Can your eyes catch the ONE different color shade in just 5 seconds? "
        "Most people fail on their first try!\n\n"
        "Comment the tile coordinate (like A1, C4, E4) before the timer runs out!\n\n"
        "Day 13 of 37 - a new brain puzzle every day. Subscribe to sharpen your focus.\n\n"
        "#colortest #spottheodd #brainteaser #puzzle #shorts"
    ),
    "tags": [
        "odd color shade", "spot the odd one out", "color test", "eye test",
        "only 1 percent can solve", "brain games", "visual puzzle", "focus test",
        "find the different color", "brain blitz", "shorts",
    ],
    "pinned": "Day 13/37: Did you spot E4 in under 5 seconds? Comment FAST or MISS - be honest!",
}

_RNG = random.Random(21)
_BOKEH = [(_RNG.uniform(0, W), _RNG.uniform(0, H), _RNG.uniform(16, 46), _RNG.uniform(0.3, 1.0),
           _RNG.choice([(0.20, 0.88, 0.78), (0.35, 0.95, 0.65), (1.0, 0.86, 0.30)]))
          for _ in range(18)]
_FIRST = []


def draw_tile(ctx, cx, cy, sz, col, odd_hi=False, dim=False, sheen=0.0):
    ctx.save()
    ctx.translate(cx, cy)
    half = sz / 2
    if dim:
        pass
    # Soft drop shadow
    soft(ctx, 0, 8, half * 1.08, half * 0.96, (0, 0, 0), 0.32 if not dim else 0.14)
    # Beveled shaded gem tile
    tile_col = col if not dim else tuple(c * 0.42 for c in col)
    box(ctx, -half, -half, sz, sz, 22, tile_col,
        [(-half * 0.25, -half * 0.42, half * 0.78, half * 0.42, lighter(tile_col, 0.45), 0.38)],
        edge=4.0 if odd_hi else 2.2)
    # Inner bevel ring
    rrect(ctx, -half + 9, -half + 9, sz - 18, sz - 18, 16)
    ctx.set_source_rgba(1, 1, 1, 0.22 if not dim else 0.08)
    ctx.set_line_width(2.0)
    ctx.stroke()
    # Moving diagonal sheen highlight
    if sheen > 0 and not dim:
        rrect(ctx, -half + 3, -half + 3, sz - 6, sz - 6, 20)
        ctx.clip()
        sx = -sz * 0.9 + sheen * sz * 2.2
        ctx.set_source_rgba(1, 1, 1, 0.18)
        ctx.move_to(sx - 24, -half)
        ctx.line_to(sx + 18, -half)
        ctx.line_to(sx - 22, half)
        ctx.line_to(sx - 64, half)
        ctx.close_path()
        ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    # Deep teal-navy radial mood background
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.04, 0.10, 0.14)
    g.add_color_stop_rgb(0.5, 0.06, 0.15, 0.19)
    g.add_color_stop_rgb(1.0, 0.03, 0.07, 0.11)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Floating bokeh orbs (motion from frame 0)
    for bx, by, br, sp, bcol in _BOKEH:
        yy = (by - t * 48 * sp) % (H + 100) - 50
        xx = bx + 18 * math.sin(t * 1.4 * sp + by * 0.01)
        soft(ctx, xx, yy, br, br, bcol, 0.10)

    # Top hook (scroll-stopping)
    pulse = 1.0 + 0.03 * math.sin(t * 6.0)
    text(ctx, "99% MISS THIS!", W / 2, 165, int(84 * pulse), GOLD, stroke=(0, 0, 0), sw=10)
    text(ctx, "SPOT THE ODD COLOR IN 5 SEC", W / 2, 248, 42, WHITE, stroke=(0, 0, 0), sw=6)

    # Countdown progress bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 130, 316, 820, 40, 20)
    ctx.set_source_rgb(0.10, 0.18, 0.24)
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(0.28, 0.45, 0.52)
    ctx.stroke()
    if rem > 0.0:
        rrect(ctx, 134, 320, max(36, 812 * rem), 32, 16)
        ctx.set_source_rgb(*(GREEN if rem > 0.45 else (GOLD if rem > 0.20 else RED)))
        ctx.fill()
    secs = min(5, max(0, math.ceil(ANS_T - t)))
    text(ctx, f"{secs}s" if t < ANS_T else "TIME'S UP!", W / 2, 336, 28, WHITE, stroke=(0, 0, 0), sw=4)

    # Board panel backing
    bx0, by0 = GX0 - 66, GY0 - 66
    bw, bh = N * CELL + 88, N * CELL + 88
    box(ctx, bx0, by0, bw, bh, 32, (0.07, 0.13, 0.18), edge=4.0)

    # Column labels (A-F) and Row labels (1-6)
    for c in range(N):
        lx = GX0 + (c + 0.5) * CELL
        text(ctx, COLS[c], lx, GY0 - 30, 32, CYAN if (t >= ANS_T and c == ODD_C) else (0.72, 0.86, 0.90),
             stroke=(0, 0, 0), sw=3)
    for r in range(N):
        ly = GY0 + (r + 0.5) * CELL
        text(ctx, str(r + 1), GX0 - 34, ly, 32, CYAN if (t >= ANS_T and r == ODD_R) else (0.72, 0.86, 0.90),
             stroke=(0, 0, 0), sw=3)

    rev = clamp((t - ANS_T) / 0.35, 0.0, 1.0)
    odd_cx = GX0 + (ODD_C + 0.5) * CELL
    odd_cy = GY0 + (ODD_R + 0.5) * CELL

    # Draw all normal tiles first
    for r in range(N):
        for c in range(N):
            if c == ODD_C and r == ODD_R:
                continue
            cx = GX0 + (c + 0.5) * CELL
            cy = GY0 + (r + 0.5) * CELL + 4.0 * math.sin(t * 4.2 + r * 0.55 + c * 0.65)
            wave = (t * 0.85 - (r + c) * 0.09) % 2.4
            sh = wave if 0.0 < wave < 1.0 else 0.0
            scale = 1.0 + 0.015 * math.sin(t * 5.0 + r + c)
            draw_tile(ctx, cx, cy, (CELL - 16) * scale, BASE_COL, dim=(t >= ANS_T), sheen=sh)

    # Draw odd tile on top
    odd_scale = 1.0 + 0.015 * math.sin(t * 5.0 + ODD_R + ODD_C)
    if t >= ANS_T:
        odd_scale = 1.0 + 0.16 * ease_out_back(rev) + 0.04 * math.sin(t * 10.0)
    draw_tile(ctx, odd_cx, odd_cy + (0.0 if t >= ANS_T else 4.0 * math.sin(t * 4.2 + ODD_R * 0.55 + ODD_C * 0.65)),
              (CELL - 16) * odd_scale, ODD_COL, odd_hi=(t >= ANS_T), sheen=0.0)

    # Reveal ring + arrow around E4
    if t >= ANS_T:
        rp = 84 + 10 * math.sin(t * 9.0)
        soft(ctx, odd_cx, odd_cy, rp * 1.35, rp * 1.35, GOLD, 0.25 * rev)
        ctx.new_path()
        ctx.arc(odd_cx, odd_cy, rp, 0, math.tau)
        ctx.set_source_rgba(*GOLD, 0.95)
        ctx.set_line_width(9)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(odd_cx, odd_cy, rp + 14, 0, math.tau)
        ctx.set_source_rgba(*WHITE, 0.65 * (0.5 + 0.5 * math.sin(t * 10)))
        ctx.set_line_width(4)
        ctx.stroke()

    # Bottom panel: prompt during countdown, side-by-side comparison after reveal
    if t < ANS_T:
        rrect(ctx, 110, 1410, 860, 128, 26)
        fill_outline(ctx, (0.08, 0.16, 0.22), 4)
        text(ctx, "COMMENT THE TILE! (e.g. A1, C4)", W / 2, 1456, 40, CYAN, stroke=(0, 0, 0), sw=4)
        text(ctx, "DAY 13/37  |  VISUAL SPEED TEST", W / 2, 1506, 28, (0.80, 0.90, 0.94), stroke=(0, 0, 0), sw=3)
    else:
        u = ease_out_back(rev)
        rrect(ctx, 100, 1390, 880, 200, 28)
        fill_outline(ctx, (0.07, 0.20, 0.18), 5)
        text(ctx, "ANSWER:  E4 !", W / 2, 1440, int(56 * u), GOLD, stroke=(0, 0, 0), sw=6)
        # Side-by-side swatch comparison
        box(ctx, 250, 1480, 96, 54, 12, BASE_COL, edge=2.5)
        text(ctx, "NORMAL", 298, 1554, 22, (0.78, 0.88, 0.90), stroke=(0, 0, 0), sw=2)
        text(ctx, "VS", W / 2, 1508, 30, WHITE, stroke=(0, 0, 0), sw=3)
        box(ctx, 734, 1480, 96, 54, 12, ODD_COL, edge=3.0)
        text(ctx, "ODD (E4)", 782, 1554, 22, GOLD, stroke=(0, 0, 0), sw=2)
        text(ctx, "DAY 13/37  |  FAST OR MISS?", W / 2, 1632, 34, WHITE, stroke=(0, 0, 0), sw=4)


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

    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=210,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(2.6, ANS_T))
    put(bed, 0, 0.55)
    for k in range(5):
        put(ln.tone([1320 if k < 4 else 1568], 0.08, 28, 0.24), 0.15 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(ln.tone([f], 0.55, 5, 0.30), ANS_T + j * 0.08)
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
    for label, tt in (("t0", 0.0), ("mid", 2.8), ("reveal", 6.5)):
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
