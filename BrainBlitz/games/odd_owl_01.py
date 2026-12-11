"""Brain Blitz odd_owl_01 - "99% MISS THIS! FIND THE ODD OWL" (10.0s, Global English).

Moonlit forest, 6x6 grid of 36 animated owls (bobbing + blinking from t=0.0).
35 owls are identical; 1 owl (row 5, col 2) is missing its LEFT ear tuft.
At 5.5s a moon-glow ring zooms onto it: "ROW 5, COL 2!". Loop fade back to frame 0.

Usage:  python games/odd_owl_01.py   -> output/odd_owl_01/odd_owl_01.mp4 (+ stills, thumbnail)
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
from lanes import clamp, ease, ease_out_back, rrect, text  # noqa: E402

NAME = "odd_owl_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 48
STYLE = "chiptune"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.25, 0.32)
GREEN = (0.20, 0.88, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.40, 0.90, 1.00)
INK = (0.04, 0.04, 0.08)

ANS_T, LOOP_T = 5.5, 9.0
ODD_IDX = 4 * 6 + 1          # row 5, col 2 (1-indexed)
CELL = 150
GX0 = (W - 6 * CELL) / 2
GY0 = 560                    # grid 560..1460, centre ~1010 (eye zone)
_FIRST = []


def owl(ctx, cx, cy, s, t, seed, odd=False, glow=False):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    body = (0.62, 0.42, 0.26) if not glow else (0.95, 0.72, 0.30)
    dark = (0.40, 0.26, 0.15)
    # ear tufts (odd owl: left tuft missing)
    ctx.set_source_rgb(*dark)
    if not odd:
        ctx.move_to(-34, -30); ctx.line_to(-40, -62); ctx.line_to(-16, -40); ctx.close_path(); ctx.fill()
    ctx.move_to(34, -30); ctx.line_to(40, -62); ctx.line_to(16, -40); ctx.close_path(); ctx.fill()
    # body
    ctx.save(); ctx.scale(1.0, 1.15); ctx.arc(0, 4, 42, 0, math.tau); ctx.restore()
    ctx.set_source_rgb(*body); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    # belly
    ctx.save(); ctx.scale(0.8, 0.9); ctx.arc(0, 34, 28, 0, math.tau); ctx.restore()
    ctx.set_source_rgb(0.92, 0.82, 0.62); ctx.fill()
    for k in range(3):
        ctx.arc(-10 + k * 10, 34 + (k % 2) * 8, 3.2, 0, math.pi)
        ctx.set_source_rgb(*dark); ctx.set_line_width(2); ctx.stroke()
    # wings
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 38, 14); ctx.rotate(sx * 0.25 + 0.08 * math.sin(t * 6 + seed))
        ctx.scale(0.45, 1.0); ctx.arc(0, 0, 22, 0, math.tau); ctx.restore()
        ctx.set_source_rgb(*dark); ctx.fill()
    # eyes (blink every few seconds, staggered)
    blink = ((t * 0.7 + seed * 0.137) % 1.0) < 0.06
    for sx in (-1, 1):
        ctx.arc(sx * 17, -8, 15, 0, math.tau)
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(2.5); ctx.stroke()
        if blink:
            ctx.move_to(sx * 17 - 12, -8); ctx.line_to(sx * 17 + 12, -8)
            ctx.set_line_width(4); ctx.stroke()
        else:
            look = 3.5 * math.sin(t * 1.3 + seed)
            ctx.arc(sx * 17 + look, -7, 7.5, 0, math.tau)
            ctx.set_source_rgb(0.98, 0.70, 0.10); ctx.fill()
            ctx.arc(sx * 17 + look, -7, 4, 0, math.tau)
            ctx.set_source_rgb(*INK); ctx.fill()
    # beak
    ctx.move_to(-6, 6); ctx.line_to(6, 6); ctx.line_to(0, 18); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.62, 0.12); ctx.fill()
    # feet on branch
    ctx.set_source_rgb(0.98, 0.62, 0.12)
    for sx in (-1, 1):
        ctx.rectangle(sx * 12 - 5, 50, 10, 7); ctx.fill()
    ctx.restore()


def background(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.03, 0.04, 0.14)
    g.add_color_stop_rgb(0.45, 0.07, 0.10, 0.26)
    g.add_color_stop_rgb(1.0, 0.02, 0.08, 0.10)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()
    # moon
    rg = cairo.RadialGradient(900, 470, 10, 900, 470, 160)
    rg.add_color_stop_rgba(0, 1, 0.97, 0.82, 0.9); rg.add_color_stop_rgba(1, 1, 0.97, 0.82, 0)
    ctx.set_source(rg); ctx.arc(900, 470, 160, 0, math.tau); ctx.fill()
    ctx.arc(900, 470, 55, 0, math.tau); ctx.set_source_rgb(1, 0.97, 0.84); ctx.fill()
    # stars
    r = np.random.RandomState(7)
    for _ in range(60):
        x, y = r.uniform(0, W), r.uniform(0, 520)
        a = 0.4 + 0.6 * abs(math.sin(t * 2 + x))
        ctx.set_source_rgba(1, 1, 1, a); ctx.arc(x, y, r.uniform(1, 2.6), 0, math.tau); ctx.fill()
    # tree silhouettes
    ctx.set_source_rgb(0.02, 0.05, 0.06)
    for x0, h in [(-40, 900), (120, 700), (960, 820), (1080, 640)]:
        ctx.move_to(x0 - 120, H); ctx.line_to(x0, H - h - 900); ctx.line_to(x0 + 120, H); ctx.close_path(); ctx.fill()


def draw_raw(ctx, t):
    background(ctx, t)
    pulse = 1 + 0.03 * math.sin(t * 6)
    ctx.save(); ctx.translate(W / 2, 180); ctx.scale(pulse, pulse)
    text(ctx, "99% MISS THIS!", 0, 0, 84, RED, stroke=(0, 0, 0), sw=8)
    ctx.restore()
    text(ctx, "FIND THE ODD OWL IN 5 SECONDS!", W / 2, 272, 44, GOLD, stroke=(0, 0, 0), sw=5)

    # timer bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 345, 800, 36, 18); ctx.set_source_rgb(0.15, 0.19, 0.30); ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 345, max(36, 800 * rem), 36, 18)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED)); ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "TIME'S UP!", W / 2, 363, 28, WHITE, stroke=(0, 0, 0), sw=3)

    # branches (one per row)
    for row in range(6):
        y = GY0 + (row + 0.5) * CELL + 58
        ctx.set_source_rgb(0.30, 0.19, 0.10)
        rrect(ctx, GX0 - 20, y - 6, 6 * CELL + 40, 14, 7); ctx.fill()

    reveal = t >= ANS_T
    for idx in range(36):
        row, col = divmod(idx, 6)
        cx = GX0 + (col + 0.5) * CELL
        cy = GY0 + (row + 0.5) * CELL + 3.0 * math.sin(t * 4 + row * 0.7 + col * 0.9)
        odd = idx == ODD_IDX
        s = 1.0
        if reveal and odd:
            s = 1.0 + 0.25 * ease_out_back(clamp((t - ANS_T) / 0.35)) + 0.05 * math.sin(t * 9)
        if reveal and not odd:
            ctx.push_group()
            owl(ctx, cx, cy, 1.0, t, idx)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35)
            continue
        owl(ctx, cx, cy, s, t, idx, odd=odd, glow=reveal and odd)

    if reveal:
        row, col = divmod(ODD_IDX, 6)
        cx = GX0 + (col + 0.5) * CELL
        cy = GY0 + (row + 0.5) * CELL
        u = ease(clamp((t - ANS_T) / 0.4))
        rad = 300 - 210 * u
        ctx.set_source_rgba(*GREEN, 0.95); ctx.set_line_width(9)
        ctx.arc(cx, cy, rad, 0, math.tau); ctx.stroke()
        # arrow to the missing tuft
        if t > ANS_T + 0.5:
            ctx.set_source_rgb(*GOLD); ctx.set_line_width(7)
            ctx.move_to(cx - 150, cy - 170); ctx.line_to(cx - 52, cy - 72); ctx.stroke()
            ctx.move_to(cx - 52, cy - 72); ctx.line_to(cx - 80, cy - 78); ctx.line_to(cx - 60, cy - 98)
            ctx.close_path(); ctx.fill()

    if not reveal:
        rrect(ctx, 120, 1515, 840, 100, 22)
        ctx.set_source_rgb(0.10, 0.14, 0.26); ctx.fill()
        text(ctx, "COMMENT ROW & COLUMN!", W / 2, 1565, 44, CYAN, stroke=(0, 0, 0), sw=4)
    else:
        u = ease_out_back(clamp((t - ANS_T) / 0.3))
        rrect(ctx, 100, 1500, 880, 140, 22)
        ctx.set_source_rgb(0.07, 0.22, 0.14); ctx.fill()
        text(ctx, "ROW 5, COL 2: NO LEFT EAR!", W / 2, 1545, max(1, int(46 * u)), GREEN, stroke=(0, 0, 0), sw=4)
        text(ctx, "GOT IT IN 5s? COMMENT YES OR NO!", W / 2, 1605, 34, GOLD, stroke=(0, 0, 0), sw=3)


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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=148,
                  breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(3.0, ANS_T)), 0, 0.55)
    for k in range(6):
        put(tone([1320], 0.08, 28, 0.25), 0.05 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.32), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def render(draw, dur, build_audio_fn, stills):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in stills:
        draw(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    if "--preview" in sys.argv:
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio_fn(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)):
        draw(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    render(draw_frame, DUR, build_audio,
           [("p00_first", 0.0), ("p01_mid", 2.8), ("p02_ans", 7.0), ("thumbnail", 1.2)])
