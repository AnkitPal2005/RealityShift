"""Brain Blitz odd_cat_01 - "FIND THE FAKE CAT IN 7 SECONDS!" (5x5 Hard Grid, 16.5s, English-only).

25 animated orange cats in a 5x5 grid (Rows 1-5, Cols 1-5), bobbing from t=0.0 so frame 0 is immediately alive.
Target: Row 4, Col 3 (0-indexed r=3, c=2) has subtle differences:
  - Missing left whiskers
  - Blue collar bell instead of gold
  - Reversed ear notch on right ear
Timeline (16.5 s):
  0.0 -  7.0 s: 7s countdown bar + bobbing 5x5 cat grid
  7.0 - 11.5 s: spotlight & red ring lock onto Row 4, Col 3 ("ROW 4, COL 3!")
 11.5 - 15.2 s: comment prompt ("DID YOU SPOT IT? COMMENT R4 C3!")
 15.2 - 16.5 s: smooth loop fade to frame 0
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
from lanes import clamp, ease, ease_out_back, text, rrect, fill_outline, INK  # noqa: E402

NAME = "odd_cat_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 16.5
BEAT_NO = 22
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.94, 0.22, 0.28)
GREEN = (0.20, 0.84, 0.45)
GOLD = (1.0, 0.84, 0.22)
CYAN = (0.22, 0.82, 1.0)
BG_TOP = (0.07, 0.08, 0.16)
BG_BOT = (0.14, 0.10, 0.24)
CAT_ORG = (1.00, 0.62, 0.20)
CAT_EAR = (1.00, 0.78, 0.82)
COLLAR = (0.90, 0.22, 0.28)

ANS_R, ANS_C = 3, 2  # Row 4, Col 3 (1-based)
ANS_T, PROMPT_T, LOOP_T = 7.0, 11.5, 15.2


def draw_cat(ctx, cx, cy, r, bob, fake=False):
    ctx.save()
    ctx.translate(cx, cy + bob)

    # Ears
    for side in (-1, 1):
        ctx.move_to(side * r * 0.62, -r * 0.38)
        ctx.line_to(side * r * 0.78, -r * 0.96)
        ctx.line_to(side * r * 0.18, -r * 0.70)
        ctx.close_path()
        fill_outline(ctx, CAT_ORG, 3.0)
        # Inner ear
        ctx.move_to(side * r * 0.56, -r * 0.46)
        ctx.line_to(side * r * 0.68, -r * 0.82)
        ctx.line_to(side * r * 0.28, -r * 0.65)
        ctx.close_path()
        ctx.set_source_rgb(*CAT_EAR)
        ctx.fill()
        if fake and side == 1:
            # Subtle ear notch on fake cat's right ear
            ctx.set_source_rgb(*BG_TOP)
            ctx.arc(side * r * 0.72, -r * 0.72, r * 0.11, 0, math.tau)
            ctx.fill()

    # Head
    ctx.arc(0, -r * 0.12, r * 0.68, 0, math.tau)
    fill_outline(ctx, CAT_ORG, 3.2)

    # Forehead stripes
    ctx.set_source_rgb(0.82, 0.40, 0.10)
    ctx.set_line_width(3.0)
    for dx in (-0.18, 0.0, 0.18):
        ctx.move_to(r * dx, -r * 0.72)
        ctx.line_to(r * dx, -r * 0.50)
        ctx.stroke()

    # Eyes
    for side in (-1, 1):
        ex, ey = side * r * 0.26, -r * 0.18
        ctx.arc(ex, ey, r * 0.14, 0, math.tau)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()
        ctx.arc(ex, ey, r * 0.08, 0, math.tau)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        ctx.arc(ex - r * 0.03, ey - r * 0.03, r * 0.03, 0, math.tau)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()

    # Nose & mouth
    ctx.move_to(-r * 0.08, -r * 0.02)
    ctx.line_to(r * 0.08, -r * 0.02)
    ctx.line_to(0, r * 0.06)
    ctx.close_path()
    ctx.set_source_rgb(1.0, 0.45, 0.55)
    ctx.fill()

    ctx.set_source_rgb(*INK)
    ctx.set_line_width(2.5)
    ctx.move_to(0, r * 0.06)
    ctx.line_to(0, r * 0.14)
    ctx.stroke()
    ctx.arc(-r * 0.08, r * 0.14, r * 0.08, 0, math.pi)
    ctx.stroke()
    ctx.arc(r * 0.08, r * 0.14, r * 0.08, 0, math.pi)
    ctx.stroke()

    # Whiskers (fake cat is missing left whiskers!)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(2.2)
    sides = (1,) if fake else (-1, 1)
    for side in sides:
        for wy in (-0.04, 0.05):
            ctx.move_to(side * r * 0.36, r * wy)
            ctx.line_to(side * r * 0.72, r * (wy - 0.04))
            ctx.stroke()

    # Collar & Bell (fake cat has blue bell instead of gold!)
    ctx.set_source_rgb(*COLLAR)
    ctx.set_line_width(8.0)
    ctx.move_to(-r * 0.36, r * 0.54)
    ctx.line_to(r * 0.36, r * 0.54)
    ctx.stroke()
    ctx.arc(0, r * 0.62, r * 0.11, 0, math.tau)
    fill_outline(ctx, CYAN if fake else GOLD, 2.5)

    ctx.restore()


_FIRST = []


def draw_raw(ctx, t):
    # Background gradient
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, *BG_TOP)
    g.add_color_stop_rgb(1.0, *BG_BOT)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Header hook (Frame 0 visible!)
    text(ctx, "99% MISS THE FAKE CAT!", W / 2, 185, 62, RED, stroke=(0, 0, 0), sw=6)
    text(ctx, "ONLY 7 SECONDS — ROW & COL?", W / 2, 268, 42, GOLD, stroke=(0, 0, 0), sw=4)

    # Timer bar (0..7s)
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 325, 800, 34, 17)
    ctx.set_source_rgb(0.18, 0.20, 0.30)
    ctx.fill()
    if rem > 0.0:
        rrect(ctx, 140, 325, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
        ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "TIME'S UP!", W / 2, 342, 26, WHITE, stroke=(0, 0, 0), sw=3)

    # Column & Row labels
    gx0, gy0 = 155, 510
    step_x, step_y = 192, 205
    for c in range(5):
        text(ctx, f"C{c + 1}", gx0 + c * step_x, gy0 - 95, 32, CYAN, stroke=(0, 0, 0), sw=3)
    for r in range(5):
        text(ctx, f"R{r + 1}", 58, gy0 + r * step_y, 32, CYAN, stroke=(0, 0, 0), sw=3)

    # 5x5 Cat Grid with live motion from t=0.0
    for r in range(5):
        for c in range(5):
            cx = gx0 + c * step_x
            cy = gy0 + r * step_y
            is_fake = (r == ANS_R and c == ANS_C)
            bob = 7.0 * math.sin(t * 4.5 + r * 0.7 + c * 0.9)
            dim = 1.0
            if t >= ANS_T and not is_fake:
                dim = 0.28
            ctx.save()
            if dim < 1.0:
                ctx.push_group()
            draw_cat(ctx, cx, cy, 68, bob, fake=is_fake)
            if dim < 1.0:
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(dim)
            ctx.restore()

            # Highlight answer ring at t >= ANS_T
            if is_fake and t >= ANS_T:
                pulse = 1.0 + 0.08 * math.sin((t - ANS_T) * 10)
                ctx.save()
                ctx.set_source_rgb(*GREEN)
                ctx.set_line_width(9)
                ctx.arc(cx, cy + bob, 88 * pulse, 0, math.tau)
                ctx.stroke()
                ctx.restore()

    # Reveal & Prompt banners
    if ANS_T <= t < PROMPT_T:
        u = ease_out_back(clamp((t - ANS_T) / 0.35, 0.0, 1.0))
        rrect(ctx, 180, 1520, 720, 110, 22)
        fill_outline(ctx, (0.08, 0.14, 0.22), 4)
        text(ctx, f"FAKE CAT: ROW 4, COL 3!", W / 2, 1575, int(52 * u), GREEN, stroke=(0, 0, 0), sw=5)
    elif t >= PROMPT_T:
        rrect(ctx, 140, 1510, 800, 125, 22)
        fill_outline(ctx, (0.10, 0.12, 0.24), 4)
        text(ctx, "DID YOU SPOT IT IN 7s?", W / 2, 1552, 44, GOLD, stroke=(0, 0, 0), sw=4)
        text(ctx, "COMMENT R4 C3 OR BE HONEST!", W / 2, 1605, 34, WHITE, stroke=(0, 0, 0), sw=3)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=41,
                    breaks=[(ANS_T - 0.3, ANS_T + 0.2)], build=(5.0, ANS_T))
    put(bed, 0, 0.5)
    for k in range(7):
        put(tone([1250], 0.08, 28, 0.25), 0.05 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.65, 5, 0.32), ANS_T + j * 0.07)
    put(tone([784, 988, 1175], 1.0, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 4.0), ("p02_ans", 8.5), ("p03_prompt", 12.5)]:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.5)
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
