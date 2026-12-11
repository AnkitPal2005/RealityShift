"""Brain Blitz astro_shadow_01 - "98% PICK WRONG! FIND THE EXACT SHADOW!" (10.0s, English-only).

Floating Space Astronaut with distinct silhouette features (helmet antenna, right-hand wrench,
left oxygen hose, jetpack thrusters). 4 shadow cards below:
  1: Missing helmet antenna
  2: EXACT MATCH!
  3: Missing right-hand wrench
  4: Extra left jetpack fin
Motion starts at t=0.0 (astronaut floating + twinkling stars + pulsing shadow cards).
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

NAME = "astro_shadow_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 43
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.14, 0.88, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.88, 0.48)
ORANGE = (1.0, 0.52, 0.16)

SCAN_T = 5.5
HIT_T = 8.0
LOOP_T = 9.4


def _draw_astronaut(ctx, cx, cy, s, t=0.0, shadow=False, variant=0):
    """Draw Space Astronaut. variant: 0=real, 1=no antenna, 3=no wrench, 4=extra left fin."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)

    suit = INK if shadow else (0.94, 0.96, 1.0)
    pack = INK if shadow else (0.76, 0.82, 0.90)
    visor = INK if shadow else CYAN
    accent = INK if shadow else ORANGE
    gold = INK if shadow else GOLD

    def finish():
        if shadow:
            ctx.set_source_rgb(*INK)
            ctx.fill()
        else:
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(5)
            ctx.stroke()

    # Backpack / Jetpack
    rrect(ctx, -64, -45, 128, 108, 18)
    ctx.set_source_rgb(*pack)
    finish()

    # Extra left fin in variant 4
    if variant == 4:
        ctx.move_to(-64, -20)
        ctx.line_to(-118, -50)
        ctx.line_to(-64, 24)
        ctx.close_path()
        ctx.set_source_rgb(*accent)
        finish()

    # Helmet antenna (omitted in variant 1)
    if variant != 1:
        ctx.rectangle(26, -152, 8, 42)
        ctx.set_source_rgb(*gold)
        finish()
        ctx.arc(30, -158, 11, 0, math.tau)
        ctx.set_source_rgb(*(INK if shadow else RED))
        finish()

    # Left curved oxygen hose
    ctx.move_to(-48, -32)
    ctx.curve_to(-96, -10, -96, 48, -46, 56)
    ctx.line_to(-46, 40)
    ctx.curve_to(-78, 36, -78, 2, -48, -16)
    ctx.close_path()
    ctx.set_source_rgb(*accent)
    finish()

    # Legs & Boots
    for lx, ang in ((-24, -0.18), (24, 0.14)):
        ctx.save()
        ctx.translate(lx, 62)
        ctx.rotate(ang)
        rrect(ctx, -18, 0, 36, 72, 12)
        ctx.set_source_rgb(*suit)
        finish()
        rrect(ctx, -22, 62, 46, 26, 10)
        ctx.set_source_rgb(*accent)
        finish()
        ctx.restore()

    # Torso
    rrect(ctx, -48, -52, 96, 122, 24)
    ctx.set_source_rgb(*suit)
    finish()
    if not shadow:
        rrect(ctx, -28, -22, 56, 36, 8)
        fill_outline(ctx, (0.20, 0.28, 0.42), 3)
        ctx.arc(-10, -4, 7, 0, math.tau)
        ctx.set_source_rgb(*RED)
        ctx.fill()
        ctx.arc(10, -4, 7, 0, math.tau)
        ctx.set_source_rgb(*GREEN)
        ctx.fill()

    # Left arm
    ctx.save()
    ctx.translate(-48, -36)
    ctx.rotate(0.45)
    rrect(ctx, -16, 0, 32, 76, 14)
    ctx.set_source_rgb(*suit)
    finish()
    ctx.restore()

    # Right arm raised + wrench (wrench omitted in variant 3)
    ctx.save()
    ctx.translate(48, -36)
    ctx.rotate(-2.25)
    rrect(ctx, -16, 0, 32, 78, 14)
    ctx.set_source_rgb(*suit)
    finish()
    if variant != 3:
        # Wrench in hand
        rrect(ctx, -7, 68, 14, 62, 5)
        ctx.set_source_rgb(*gold)
        finish()
        ctx.arc(0, 134, 18, 0.5, math.tau - 0.5)
        ctx.set_source_rgb(*gold)
        finish()
    ctx.restore()

    # Helmet
    ctx.arc(0, -88, 54, 0, math.tau)
    ctx.set_source_rgb(*suit)
    finish()
    if not shadow:
        rrect(ctx, -36, -112, 72, 44, 18)
        fill_outline(ctx, visor, 4)
        ctx.arc(-14, -98, 9, 0, math.tau)
        ctx.set_source_rgba(1, 1, 1, 0.55)
        ctx.fill()

    ctx.restore()


CARDS = [
    (290, 960, "1", 1),
    (790, 960, "2", 0),   # EXACT MATCH!
    (290, 1280, "3", 3),
    (790, 1280, "4", 4),
]


def draw_scene(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.04, 0.05, 0.14)
    g.add_color_stop_rgb(0.5, 0.09, 0.08, 0.24)
    g.add_color_stop_rgb(1.0, 0.04, 0.05, 0.12)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Twinkling stars
    for i in range(42):
        sx = (i * 197 + 43) % W
        sy = (i * 313 + 71) % H
        a = 0.28 + 0.55 * abs(math.sin(t * 2.5 + i))
        ctx.arc(sx, sy, 2 + (i % 3), 0, math.tau)
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.fill()

    # Top Hook Banner
    rrect(ctx, 130, 115, 820, 92, 24)
    fill_outline(ctx, RED, 6)
    text(ctx, "98% PICK WRONG!", 540, 178, 56, WHITE)
    text(ctx, "FIND THE EXACT SHADOW!", 540, 272, 50, GOLD, stroke=INK, sw=6)

    # Hero Astronaut floating from t=0.0
    bob = math.sin(t * 4.0) * 14.0
    g2 = cairo.RadialGradient(540, 520 + bob, 20, 540, 520 + bob, 240)
    g2.add_color_stop_rgba(0, CYAN[0], CYAN[1], CYAN[2], 0.35)
    g2.add_color_stop_rgba(1, CYAN[0], CYAN[1], CYAN[2], 0.0)
    ctx.set_source(g2)
    ctx.arc(540, 520 + bob, 240, 0, math.tau)
    ctx.fill()
    _draw_astronaut(ctx, 540, 535 + bob, 1.24, t=t, shadow=False, variant=0)

    # 4 Shadow Cards
    for idx, (cx, cy, lbl, var) in enumerate(CARDS):
        win = (t >= HIT_T and var == 0)
        eliminated = (t >= SCAN_T + idx * 0.55 and var != 0)
        sc = 1.0 + (0.06 * ease_out_back(clamp((t - HIT_T) / 0.35)) if win else 0.0)
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(sc, sc)
        rrect(ctx, -190, -135, 380, 270, 26)
        bg = GREEN if win else ((0.30, 0.16, 0.20) if eliminated else (0.88, 0.92, 0.98))
        fill_outline(ctx, bg, 6)
        _draw_astronaut(ctx, 0, 18, 0.78, shadow=True, variant=var)

        rrect(ctx, -172, -118, 62, 54, 14)
        fill_outline(ctx, GOLD if win else (0.14, 0.18, 0.28), 4)
        text(ctx, lbl, -141, -78, 36, INK if win else WHITE)

        if eliminated:
            text(ctx, "X", 125, -72, 56, RED, stroke=INK, sw=5)
        ctx.restore()

    if t < SCAN_T:
        u = clamp(t / SCAN_T)
        rrect(ctx, 160, 1525, 760, 32, 16)
        fill_outline(ctx, (0.14, 0.18, 0.28), 4)
        rrect(ctx, 166, 1531, max(12, 748 * (1.0 - u)), 20, 10)
        ctx.set_source_rgb(*(GOLD if u < 0.7 else RED))
        ctx.fill()
        text(ctx, "COMMENT 1, 2, 3 OR 4!", 540, 1615, 42, GOLD, stroke=INK, sw=5)
    elif t >= HIT_T:
        u = ease_out_back(clamp((t - HIT_T) / 0.4))
        ctx.save()
        ctx.translate(540, 1575)
        ctx.scale(u, u)
        rrect(ctx, -350, -52, 700, 104, 24)
        fill_outline(ctx, GREEN, 6)
        text(ctx, "ONLY #2 MATCHES! DID YOU?", 0, 16, 46, INK)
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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=43,
                    breaks=[(HIT_T - 0.25, HIT_T + 0.20)], build=(3.8, SCAN_T))
    put(bed, 0, 0.52)

    for k in range(5):
        put(tone([980 if k < 3 else 1360], 0.08, 28, 0.24), 0.1 + k * 1.05)

    for idx, (_, _, _, var) in enumerate(CARDS):
        if var != 0:
            put(tone([420, 280], 0.12, 16, 0.24), SCAN_T + idx * 0.55)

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
    mp4 = os.path.join(OUT, NAME + "_short.mp4")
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
    print("DONE:", mp4)


if __name__ == "__main__":
    main()
