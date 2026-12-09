"""Brain Blitz shadow_hard_01 - "97% PICK WRONG! FIND THE EXACT SHADOW!" (10.0s, English-only).

Floating Space Rocket with distinct silhouette features (top antenna, right booster pod,
angled fins, thruster nozzle). 4 shadow cards below:
  1: Missing top antenna
  2: Left fin angled wrong
  3: EXACT MATCH!
  4: Extra left booster pod
Motion starts at t=0.0 (rocket hovering + glowing exhaust + pulsing shadow cards).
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

NAME = "shadow_hard_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 37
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


def _draw_rocket(ctx, cx, cy, s, t=0.0, shadow=False, variant=0):
    """Draw Space Rocket. variant: 0=real, 1=no antenna, 2=short left fin, 4=extra left booster."""
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)

    col_body = INK if shadow else (0.94, 0.96, 1.0)
    col_nose = INK if shadow else RED
    col_fin = INK if shadow else ORANGE
    col_pod = INK if shadow else CYAN
    sw = 0 if shadow else 5

    def fill_or_stroke():
        if shadow:
            ctx.set_source_rgb(*INK)
            ctx.fill()
        else:
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(sw)
            ctx.stroke()

    # Top antenna (omitted in variant 1)
    if variant != 1:
        ctx.rectangle(-4, -155, 8, 36)
        ctx.set_source_rgb(*(INK if shadow else GOLD))
        fill_or_stroke()
        ctx.arc(0, -162, 11, 0, math.tau)
        ctx.set_source_rgb(*(INK if shadow else RED))
        fill_or_stroke()

    # Left fin (smaller/higher in variant 2)
    ctx.move_to(-46, 20)
    if variant == 2:
        ctx.line_to(-82, 50)
        ctx.line_to(-46, 62)
    else:
        ctx.line_to(-98, 92)
        ctx.line_to(-46, 80)
    ctx.close_path()
    ctx.set_source_rgb(*col_fin)
    fill_or_stroke()

    # Right fin
    ctx.move_to(46, 20)
    ctx.line_to(98, 92)
    ctx.line_to(46, 80)
    ctx.close_path()
    ctx.set_source_rgb(*col_fin)
    fill_or_stroke()

    # Right side booster pod (always present)
    rrect(ctx, 48, -18, 24, 72, 10)
    ctx.set_source_rgb(*col_pod)
    fill_or_stroke()

    # Extra left booster pod (ONLY in variant 4!)
    if variant == 4:
        rrect(ctx, -72, -18, 24, 72, 10)
        ctx.set_source_rgb(*col_pod)
        fill_or_stroke()

    # Main fuselage
    ctx.move_to(0, -125)
    ctx.curve_to(42, -75, 50, -10, 46, 82)
    ctx.line_to(-46, 82)
    ctx.curve_to(-50, -10, -42, -75, 0, -125)
    ctx.close_path()
    ctx.set_source_rgb(*col_body)
    fill_or_stroke()

    # Nose cone (only colored when not shadow)
    if not shadow:
        ctx.save()
        ctx.move_to(0, -125)
        ctx.curve_to(42, -75, 50, -10, 46, 82)
        ctx.line_to(-46, 82)
        ctx.curve_to(-50, -10, -42, -75, 0, -125)
        ctx.clip()
        ctx.rectangle(-60, -130, 120, 62)
        ctx.set_source_rgb(*col_nose)
        ctx.fill()
        ctx.restore()
        # Porthole window
        ctx.arc(0, -18, 22, 0, math.tau)
        ctx.set_source_rgb(*CYAN)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5)
        ctx.stroke()

    # Bottom thruster nozzle
    ctx.move_to(-26, 82)
    ctx.line_to(26, 82)
    ctx.line_to(36, 110)
    ctx.line_to(-36, 110)
    ctx.close_path()
    ctx.set_source_rgb(*(INK if shadow else (0.32, 0.36, 0.45)))
    fill_or_stroke()

    # Animated flame (hero only)
    if not shadow:
        fh = 45 + 14 * math.sin(t * 18.0)
        ctx.move_to(-22, 110)
        ctx.line_to(0, 110 + fh)
        ctx.line_to(22, 110)
        ctx.close_path()
        ctx.set_source_rgb(*GOLD)
        ctx.fill()

    ctx.restore()


CARDS = [
    (305, 1020, "1", 1),
    (775, 1020, "2", 2),
    (305, 1345, "3", 0),   # EXACT MATCH!
    (775, 1345, "4", 4),
]


def draw_scene(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.06, 0.15)
    g.add_color_stop_rgb(0.5, 0.09, 0.11, 0.24)
    g.add_color_stop_rgb(1.0, 0.04, 0.05, 0.12)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Top hook
    rrect(ctx, 130, 115, 820, 92, 24)
    fill_outline(ctx, RED, 6)
    text(ctx, "97% PICK WRONG!", 540, 178, 56, WHITE)
    text(ctx, "FIND THE EXACT SHADOW!", 540, 272, 50, GOLD, stroke=INK, sw=6)

    # Hero rocket hovering from t=0.0
    bob = math.sin(t * 4.2) * 12.0
    g2 = cairo.RadialGradient(540, 540 + bob, 20, 540, 540 + bob, 250)
    g2.add_color_stop_rgba(0, CYAN[0], CYAN[1], CYAN[2], 0.35)
    g2.add_color_stop_rgba(1, CYAN[0], CYAN[1], CYAN[2], 0.0)
    ctx.set_source(g2)
    ctx.arc(540, 540 + bob, 250, 0, math.tau)
    ctx.fill()
    _draw_rocket(ctx, 540, 540 + bob, 1.28, t=t, shadow=False, variant=0)

    # 4 Shadow Cards
    for idx, (cx, cy, lbl, var) in enumerate(CARDS):
        win = (t >= HIT_T and var == 0)
        eliminated = (t >= SCAN_T + idx * 0.55 and var != 0)
        sc = 1.0 + (0.06 * ease_out_back(clamp((t - HIT_T) / 0.35)) if win else 0.0)
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(sc, sc)
        rrect(ctx, -190, -135, 380, 270, 26)
        bg = GREEN if win else ((0.30, 0.16, 0.20) if eliminated else (0.86, 0.90, 0.96))
        fill_outline(ctx, bg, 6)
        _draw_rocket(ctx, 0, 12, 0.80, shadow=True, variant=var)

        # Number badge
        rrect(ctx, -172, -118, 62, 54, 14)
        fill_outline(ctx, GOLD if win else (0.14, 0.18, 0.28), 4)
        text(ctx, lbl, -141, -78, 36, INK if win else WHITE)

        if eliminated:
            text(ctx, "X", 125, -72, 56, RED, stroke=INK, sw=5)
        ctx.restore()

    # Countdown / Answer bar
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
        text(ctx, "ONLY #3 MATCHES! DID YOU?", 0, 16, 46, INK)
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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=37,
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
