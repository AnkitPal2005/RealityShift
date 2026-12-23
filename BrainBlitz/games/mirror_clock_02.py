"""Brain Blitz mirror_clock_02 - "MIRROR TIME IQ TEST: 95% FAIL!" (10.0s, Global English)."""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, fill_outline, rrect, text  # noqa: E402

NAME = "mirror_clock_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 10.0
BEAT_NO = 36
STYLE = "house"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.25, 0.32)
GREEN = (0.20, 0.88, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.24, 0.86, 1.00)
ANS_T, LOOP_T = 6.0, 9.0
_FIRST = []


def draw_clock(ctx, cx, cy, r, hour, minute, mirror=False, col=CYAN):
    ctx.save()
    ctx.translate(cx, cy)
    if mirror:
        ctx.scale(-1, 1)
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.set_source_rgb(0.11, 0.15, 0.25)
    ctx.fill_preserve()
    ctx.set_line_width(10)
    ctx.set_source_rgb(*col)
    ctx.stroke()

    for k in range(12):
        ang = k * math.tau / 12 - math.pi / 2
        r0 = r * (0.78 if k % 3 == 0 else 0.86)
        ctx.move_to(math.cos(ang) * r0, math.sin(ang) * r0)
        ctx.line_to(math.cos(ang) * (r * 0.93), math.sin(ang) * (r * 0.93))
        ctx.set_line_width(6 if k % 3 == 0 else 3)
        ctx.set_source_rgb(*WHITE)
        ctx.stroke()

    m_ang = (minute / 60.0) * math.tau - math.pi / 2
    h_ang = ((hour + minute / 60.0) / 12.0) * math.tau - math.pi / 2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, 0)
    ctx.line_to(math.cos(h_ang) * r * 0.52, math.sin(h_ang) * r * 0.52)
    ctx.set_line_width(14)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()

    ctx.move_to(0, 0)
    ctx.line_to(math.cos(m_ang) * r * 0.76, math.sin(m_ang) * r * 0.76)
    ctx.set_line_width(9)
    ctx.set_source_rgb(*WHITE)
    ctx.stroke()

    ctx.arc(0, 0, 12, 0, math.tau)
    ctx.set_source_rgb(*RED)
    ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.07, 0.14)
    g.add_color_stop_rgb(1.0, 0.12, 0.09, 0.22)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "95% PICK WRONG!", W / 2, 185, 76, RED, stroke=(0, 0, 0), sw=7)
    text(ctx, "MIRROR TIME OF 4:25?", W / 2, 265, 44, GOLD, stroke=(0, 0, 0), sw=4)

    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 325, 800, 34, 17)
    ctx.set_source_rgb(0.16, 0.20, 0.30)
    ctx.fill()
    if rem > 0.0:
        rrect(ctx, 140, 325, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
        ctx.fill()
    text(ctx, f"{max(0, math.ceil(ANS_T - t))}s" if t < ANS_T else "TIME'S UP!", W / 2, 342, 26, WHITE, stroke=(0, 0, 0), sw=3)

    draw_clock(ctx, 275, 760, 195, 4, 25 + math.sin(t * 6) * 0.25, mirror=False, col=CYAN)
    text(ctx, "REAL: 4:25", 275, 1010, 42, CYAN, stroke=(0, 0, 0), sw=4)

    ctx.set_line_width(6)
    ctx.set_source_rgb(*GOLD)
    ctx.move_to(540, 510)
    ctx.line_to(540, 1020)
    ctx.stroke()
    text(ctx, "MIRROR", 540, 470, 32, GOLD)

    if t < ANS_T:
        draw_clock(ctx, 805, 760, 195, 4, 25, mirror=True, col=(0.35, 0.40, 0.55))
        text(ctx, "?", 805, 760, 140, GOLD, stroke=(0, 0, 0), sw=10)
    else:
        draw_clock(ctx, 805, 760, 195, 4, 25, mirror=True, col=GREEN)
        text(ctx, "7:35!", 805, 1010, 46, GREEN, stroke=(0, 0, 0), sw=4)

    opts = [("A) 7:25", False), ("B) 7:35", True), ("C) 8:35", False), ("D) 6:35", False)]
    for i, (lbl, ok) in enumerate(opts):
        ox = 165 + i * 250
        bg = (0.12, 0.36, 0.22) if (t >= ANS_T and ok) else (0.14, 0.18, 0.28)
        rrect(ctx, ox - 108, 1220, 216, 110, 18)
        fill_outline(ctx, bg, 4.0)
        text(ctx, lbl, ox, 1275, 42, GREEN if (t >= ANS_T and ok) else WHITE, stroke=(0, 0, 0), sw=4)

    msg = "COMMENT A, B, C OR D!" if t < ANS_T else "ANSWER: B) 7:35! (11:60 - 4:25)"
    text(ctx, msg, W / 2, 1445, 44, GOLD if t < ANS_T else GREEN, stroke=(0, 0, 0), sw=4)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=108,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(3.5, ANS_T))
    put(bed, 0, 0.55)
    for k in range(6):
        put(tone([1280], 0.08, 28, 0.24), 0.05 + k)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.34), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 3.0), ("p02_ans", 7.2)]:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Mirror Time IQ Test: 95% Fail 4:25! #shorts\n\n"
            "DESCRIPTION:\n"
            "A real clock shows 4:25. What time does its mirror image show?\n"
            "Most people guess wrong in 6 seconds — comment A, B, C or D!\n\n"
            "#shorts #puzzle #brainteaser #iqtest #riddle #mathpuzzle\n\n"
            "TAGS: mirror clock puzzle, brain teaser, iq test shorts, clock reasoning, math riddle, 95 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you get 7:35 on your first try? Comment A, B, C or D!\n"
        )
    if "--preview" in sys.argv:
        print("previews in", OUT)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(DUR * FPS)):
        draw_frame(ctx, f / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
