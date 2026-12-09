"""Brain Blitz odd_bot_01 - "98% MISS THE FAKE! SPOT THE DIFFERENT ROBOT!" (10.0s, English-only).

4x4 grid of 16 hovering, blinking animated Cyber-Bots from t=0.0.
15 bots are identical; 1 bot at (row 2, col 2) has a subtle flaw (missing left ear-pod + tilted antenna).
At 5.5s, a glowing radar ring zooms onto the odd bot and reveals ROW 3, COL 3!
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

NAME = "odd_bot_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 38
STYLE = "dnb"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.14, 0.88, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.88, 0.48)
BOT_BLUE = (0.28, 0.62, 0.98)

REVEAL_T = 5.5
HIT_T = 7.6
LOOP_T = 9.4

ODD_R, ODD_C = 2, 2  # Row 3, Col 3


def _draw_bot(ctx, cx, cy, t, odd=False, highlight=0.0):
    bob = math.sin(t * 4.5 + cx * 0.01) * 5.0
    ctx.save()
    ctx.translate(cx, cy + bob)

    if highlight > 0.01:
        g = cairo.RadialGradient(0, 0, 20, 0, 0, 115)
        g.add_color_stop_rgba(0, GREEN[0], GREEN[1], GREEN[2], 0.65 * highlight)
        g.add_color_stop_rgba(1, GREEN[0], GREEN[1], GREEN[2], 0.0)
        ctx.set_source(g)
        ctx.arc(0, 0, 115, 0, math.tau)
        ctx.fill()

    # Antenna (tilted on the odd bot!)
    ctx.save()
    if odd:
        ctx.rotate(0.45)
    ctx.rectangle(-3, -78, 6, 26)
    ctx.set_source_rgb(*GOLD)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.arc(0, -82, 8, 0, math.tau)
    ctx.set_source_rgb(*(RED if (odd and highlight > 0.2) else GOLD))
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()

    # Ear pods (missing left ear pod on odd bot!)
    if not odd:
        rrect(ctx, -64, -20, 16, 36, 7)
        fill_outline(ctx, GOLD, 4)
    rrect(ctx, 48, -20, 16, 36, 7)
    fill_outline(ctx, GOLD, 4)

    # Head
    rrect(ctx, -50, -52, 100, 92, 24)
    fill_outline(ctx, BOT_BLUE, 5)

    # Visor screen
    rrect(ctx, -38, -36, 76, 46, 14)
    fill_outline(ctx, (0.08, 0.12, 0.22), 4)

    # Eyes (blinking subtly)
    blink = 0.2 if (int(t * 2.1) % 7 == 0 and (t * 2.1) % 1 < 0.15) else 1.0
    for ex in (-18, 18):
        ctx.save()
        ctx.translate(ex, -14)
        ctx.scale(1.0, blink)
        ctx.arc(0, 0, 10, 0, math.tau)
        ctx.set_source_rgb(*(GOLD if (odd and highlight > 0.2) else CYAN))
        ctx.fill()
        ctx.restore()

    # Mouth bar
    rrect(ctx, -20, 20, 40, 8, 4)
    ctx.set_source_rgb(*WHITE)
    ctx.fill()

    if highlight > 0.1:
        ctx.arc(0, -10, 92, 0, math.tau)
        ctx.set_source_rgba(*GREEN, highlight)
        ctx.set_line_width(8)
        ctx.stroke()

    ctx.restore()


def draw_scene(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.06, 0.15)
    g.add_color_stop_rgb(0.55, 0.08, 0.10, 0.22)
    g.add_color_stop_rgb(1.0, 0.04, 0.05, 0.11)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Hook
    rrect(ctx, 130, 115, 820, 92, 24)
    fill_outline(ctx, RED, 6)
    text(ctx, "98% MISS THE FAKE!", 540, 178, 54, WHITE)
    text(ctx, "SPOT THE DIFFERENT ROBOT!", 540, 272, 48, GOLD, stroke=INK, sw=6)

    # 4x4 Grid of Robots
    gx0, gy0 = 200, 470
    dx, dy = 226, 226
    hi = clamp((t - REVEAL_T) / 0.5) if t >= REVEAL_T else 0.0

    for r in range(4):
        for c in range(4):
            is_odd = (r == ODD_R and c == ODD_C)
            cx = gx0 + c * dx
            cy = gy0 + r * dy
            ctx.save()
            if t >= REVEAL_T and not is_odd:
                # Dim normal bots during reveal so odd bot pops!
                _draw_bot(ctx, cx, cy, t, odd=False, highlight=0.0)
                ctx.set_source_rgba(0.05, 0.06, 0.14, 0.62 * hi)
                ctx.rectangle(cx - 95, cy - 100, 190, 175)
                ctx.fill()
            else:
                _draw_bot(ctx, cx, cy, t, odd=is_odd, highlight=(hi if is_odd else 0.0))
            ctx.restore()

    # Countdown / Answer bar
    if t < REVEAL_T:
        u = clamp(t / REVEAL_T)
        rrect(ctx, 160, 1345, 760, 32, 16)
        fill_outline(ctx, (0.14, 0.18, 0.28), 4)
        rrect(ctx, 166, 1351, max(12, 748 * (1.0 - u)), 20, 10)
        ctx.set_source_rgb(*(CYAN if u < 0.7 else RED))
        ctx.fill()
        text(ctx, "COMMENT ROW & COLUMN!", 540, 1435, 42, GOLD, stroke=INK, sw=5)
    elif t >= HIT_T:
        u = ease_out_back(clamp((t - HIT_T) / 0.4))
        ctx.save()
        ctx.translate(540, 1395)
        ctx.scale(u, u)
        rrect(ctx, -360, -52, 720, 104, 24)
        fill_outline(ctx, GREEN, 6)
        text(ctx, "ROW 3, COL 3! DID YOU SPOT IT?", 0, 16, 44, INK)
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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=38,
                    breaks=[(HIT_T - 0.25, HIT_T + 0.20)], build=(3.8, REVEAL_T))
    put(bed, 0, 0.52)

    for k in range(5):
        put(tone([980 if k < 3 else 1360], 0.08, 28, 0.24), 0.1 + k * 1.05)

    put(tone([780, 1280], 0.24, 14, 0.28), REVEAL_T)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.32), HIT_T + j * 0.06)

    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_mid", 6.5), ("p02_hit", 8.2)):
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
