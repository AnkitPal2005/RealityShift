"""Brain Blitz optics_laser_01 - "WHICH TARGET GETS HIT?" 6-Mirror Laser Ricochet Trap (10.0s, English-only).

Cannon at (180, 520) shoots RIGHT (+x):
  M1 (860, 520)  '\' -> reflects DOWN
  M2 (860, 820)  '/' -> reflects LEFT
  M3 (300, 820)  '/' -> reflects DOWN
  M4 (300, 1080) '\' -> reflects RIGHT
  M5 (640, 1080) '/' -> reflects UP
  M6 (640, 680)  '/' -> reflects RIGHT -> hits TARGET 4 at (920, 680)!
Decoy mirrors + 4 perimeter targets (1, 2, 3, 4) create realistic mental-trace traps.

Timeline (10.0s):
  0.0 - 5.5s: Pulsing cannon, shimmering mirrors, 5.5s countdown bar
  5.5 - 8.0s: High-speed laser beam zips through all 6 mirrors with bounce sparks, hitting Target 4!
  8.0 - 9.4s: Answer reveal ("TARGET 4 HIT! DID YOU TRACE IT?")
  9.4 - 10.0s: Smooth loop fade to frame 0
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

NAME = "optics_laser_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 32
STYLE = "dnb"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
CYAN = (0.14, 0.88, 1.0)
RED = (0.95, 0.24, 0.28)
GREEN = (0.18, 0.88, 0.48)

FIRE_T = 5.5
HIT_T = 8.0
LOOP_T = 9.4

CANNON = (170, 520)
PATH = [
    (170, 520),
    (860, 520),
    (860, 820),
    (300, 820),
    (300, 1080),
    (640, 1080),
    (640, 680),
    (920, 680),
]

MIRRORS = [
    (860, 520, "\\"),
    (860, 820, "/"),
    (300, 820, "/"),
    (300, 1080, "\\"),
    (640, 1080, "/"),
    (640, 680, "/"),
    # Decoys
    (480, 520, "/"),   # slightly above/below beam? Put at y=430 so beam passes cleanly below!
    (480, 680, "\\"),
    (860, 1080, "/"),
]
# Adjust decoy 1 so it doesn't sit on the beam (y=520)
MIRRORS[6] = (480, 420, "/")
MIRRORS[7] = (460, 680, "\\")
MIRRORS[8] = (860, 960, "/")

TARGETS = [
    (160, 680, "1", (0.98, 0.48, 0.22)),
    (160, 1080, "2", (0.68, 0.42, 0.98)),
    (920, 1080, "3", (0.95, 0.30, 0.50)),
    (920, 680, "4", (0.18, 0.84, 0.54)),
]
ANSWER_IDX = 3  # Target 4

SEG_LENS = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(PATH, PATH[1:])]
TOTAL_LEN = sum(SEG_LENS)


def point_along(dist):
    pts = [PATH[0]]
    for (a, b), L in zip(zip(PATH, PATH[1:]), SEG_LENS):
        if dist >= L:
            pts.append(b)
            dist -= L
        else:
            k = dist / L if L else 0.0
            pts.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            break
    return pts


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.04, 0.06, 0.11)
    g.add_color_stop_rgb(0.5, 0.07, 0.11, 0.19)
    g.add_color_stop_rgb(1, 0.04, 0.05, 0.10)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    ctx.set_source_rgba(0.18, 0.85, 1.0, 0.05)
    ctx.set_line_width(2)
    for x in range(80, W, 80):
        ctx.move_to(x, 380)
        ctx.line_to(x, 1260)
    for y in range(400, 1260, 80):
        ctx.move_to(60, y)
        ctx.line_to(W - 60, y)
    ctx.stroke()


def draw_mirror(ctx, x, y, kind, t, lit=False):
    ang = math.pi / 4 if kind == "\\" else -math.pi / 4
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    # Backing + reflective silver-cyan face
    rrect(ctx, -46, -10, 92, 20, 6)
    fill_outline(ctx, (0.30, 0.36, 0.48), 4)
    rrect(ctx, -42, -5, 84, 10, 4)
    shimmer = 0.78 + 0.22 * math.sin(t * 5.0 + x * 0.02)
    ctx.set_source_rgb(0.55 * shimmer, 0.92 * shimmer, 1.0)
    ctx.fill()
    if lit:
        ctx.arc(0, 0, 26, 0, math.tau)
        ctx.set_source_rgba(0.2, 0.95, 1.0, 0.45)
        ctx.fill()
    ctx.restore()


def draw_scene(ctx, t):
    draw_bg(ctx, t)

    # Top hook
    text(ctx, "98% TRACE THIS WRONG!", 540, 165, 62, GOLD, stroke=INK, sw=12)
    text(ctx, "WHICH TARGET GETS HIT?", 540, 248, 56, WHITE, stroke=INK, sw=10)

    # Countdown bar
    rem = clamp(1.0 - t / FIRE_T)
    rrect(ctx, 140, 305, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.14)
    ctx.fill()
    if rem > 0:
        bar_c = GREEN if rem > 0.4 else (GOLD if rem > 0.2 else RED)
        rrect(ctx, 140, 305, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*bar_c)
        ctx.fill()

    # Arena frame
    rrect(ctx, 70, 370, 940, 860, 30)
    ctx.set_source_rgba(0.05, 0.08, 0.15, 0.75)
    ctx.fill()
    rrect(ctx, 70, 370, 940, 860, 30)
    ctx.set_source_rgba(0.25, 0.75, 1.0, 0.35)
    ctx.set_line_width(4)
    ctx.stroke()

    # Laser progress
    beam_u = clamp((t - FIRE_T) / (HIT_T - FIRE_T)) if t >= FIRE_T else 0.0
    dist_now = beam_u * TOTAL_LEN

    # Mirrors
    cum = 0.0
    for i, (mx, my, kind) in enumerate(MIRRORS):
        lit = False
        if i < len(SEG_LENS) - 1:
            cum += SEG_LENS[i]
            lit = dist_now >= cum - 10
        draw_mirror(ctx, mx, my, kind, t, lit=lit)

    # Laser beam
    if beam_u > 0:
        pts = point_along(dist_now)
        for lw, col, a in ((24, CYAN, 0.25), (12, CYAN, 0.65), (5, WHITE, 1.0)):
            ctx.new_path()
            ctx.move_to(*pts[0])
            for px, py in pts[1:]:
                ctx.line_to(px, py)
            ctx.set_source_rgba(col[0], col[1], col[2], a)
            ctx.set_line_width(lw)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
        hx, hy = pts[-1]
        ctx.arc(hx, hy, 18, 0, math.tau)
        ctx.set_source_rgba(1, 1, 1, 0.9)
        ctx.fill()

    # Cannon (left top)
    pulse = 1.0 + 0.07 * math.sin(t * 7.0)
    ctx.save()
    ctx.translate(*CANNON)
    ctx.scale(pulse, pulse)
    rrect(ctx, -56, -34, 96, 68, 16)
    fill_outline(ctx, (0.20, 0.32, 0.52), 5)
    rrect(ctx, 24, -18, 36, 36, 8)
    fill_outline(ctx, CYAN, 4)
    ctx.restore()

    # 4 Targets
    for i, (tx, ty, lbl, col) in enumerate(TARGETS):
        hit = (t >= HIT_T and i == ANSWER_IDX)
        sc = 1.0 + (0.22 * ease_out_back(clamp((t - HIT_T) / 0.3)) if hit else 0.04 * math.sin(t * 4 + i))
        ctx.save()
        ctx.translate(tx, ty)
        ctx.scale(sc, sc)
        if hit:
            ctx.arc(0, 0, 72, 0, math.tau)
            ctx.set_source_rgba(0.2, 1.0, 0.55, 0.42)
            ctx.fill()
        ctx.arc(0, 0, 48, 0, math.tau)
        fill_outline(ctx, GREEN if hit else col, 5)
        ctx.arc(0, 0, 32, 0, math.tau)
        ctx.set_source_rgba(0, 0, 0, 0.35)
        ctx.fill()
        text(ctx, lbl, 0, 16, 46, WHITE, stroke=INK, sw=7)
        ctx.restore()

    # Bottom verdict / prompt
    if t >= HIT_T:
        u = ease_out_back(clamp((t - HIT_T) / 0.3))
        ctx.save()
        ctx.translate(540, 1340)
        ctx.scale(u, u)
        text(ctx, "TARGET 4 HIT!", 0, 0, 62, GOLD, stroke=INK, sw=10)
        text(ctx, "COMMENT YOUR ANSWER!", 0, 72, 42, WHITE, stroke=INK, sw=8)
        ctx.restore()
    else:
        text(ctx, "1, 2, 3 OR 4? COMMENT!", 540, 1350, 46, CYAN, stroke=INK, sw=8)


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        u = clamp((t - LOOP_T) / (DUR - LOOP_T))
        ctx.push_group()
        draw_scene(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(u)


def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=32,
                    breaks=[(HIT_T - 0.25, HIT_T + 0.20)], build=(3.8, FIRE_T))
    put(bed, 0, 0.52)

    for k in range(5):
        put(tone([1020 if k < 3 else 1380], 0.08, 28, 0.24), 0.1 + k * 1.05)

    # Laser zap + bounce zaps
    put(tone([1600, 900], 0.22, 14, 0.32), FIRE_T)
    cum = 0.0
    for L in SEG_LENS[:-1]:
        cum += L
        bt = FIRE_T + (cum / TOTAL_LEN) * (HIT_T - FIRE_T)
        put(tone([1450], 0.07, 25, 0.22), bt)

    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.32), HIT_T + j * 0.06)

    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_mid", 6.5), ("p02_hit", 8.5)):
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
