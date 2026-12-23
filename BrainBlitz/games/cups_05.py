"""Brain Blitz cups_04 - "TRACK THE RED BALL!" Royal Casino 4-Cup Fast Shell Game (11.0s, Global English)."""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402

NAME = "cups_05"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 11.0
BEAT_NO = 43
STYLE = "house"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.20, 0.26)
GREEN = (0.20, 0.90, 0.48)
GOLD = (1.00, 0.84, 0.18)
CYAN = (0.24, 0.86, 1.00)

SLOT_X = [175, 418, 662, 905]
BASE_Y = 1030
# Ball starts in cup index 0 (Slot 1): 0 -> 3 -> 2 -> 0 -> 1 -> 3 -> 2 -> 0 -> 1 (Final = Slot 1, Glass #2!)
SWAPS = [
    (0.70, 1.40, 0, 3),
    (1.40, 2.05, 3, 2),
    (2.05, 2.70, 2, 0),
    (2.70, 3.35, 0, 1),
    (3.35, 4.00, 1, 3),
    (4.00, 4.65, 3, 2),
    (4.65, 5.30, 2, 0),
    (5.30, 6.00, 0, 1),
]
ANS_T, LOOP_T = 8.0, 10.1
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
            arc = math.sin(u * math.pi) * 155
            pos[ca] = (xa + (xb - xa) * u, BASE_Y - arc)
            pos[cb] = (xb + (xa - xb) * u, BASE_Y + arc)
            break
    return pos, order


def draw_red_ball(ctx, x, y, r=32):
    g = cairo.RadialGradient(x - 8, y - 8, 4, x, y, r)
    g.add_color_stop_rgb(0.0, 1.0, 0.55, 0.55)
    g.add_color_stop_rgb(0.55, 0.94, 0.14, 0.20)
    g.add_color_stop_rgb(1.0, 0.55, 0.04, 0.08)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, math.tau)
    ctx.fill_preserve()
    ctx.set_line_width(4)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()


def draw_royal_cup(ctx, x, y, lift=0.0, col=(0.76, 0.16, 0.22)):
    ctx.save()
    ctx.translate(x, y - lift)
    ctx.move_to(-66, -90)
    ctx.line_to(66, -90)
    ctx.line_to(84, 76)
    ctx.line_to(-84, 76)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_line_width(5)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()
    # Gold band + top knob
    rrect(ctx, -74, -20, 148, 16, 6)
    ctx.set_source_rgb(*GOLD)
    ctx.fill()
    ctx.arc(0, -104, 16, 0, math.tau)
    ctx.set_source_rgb(*GOLD)
    ctx.fill()
    ctx.restore()


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.04, 0.12, 0.08)
    g.add_color_stop_rgb(0.55, 0.06, 0.22, 0.14)
    g.add_color_stop_rgb(1.0, 0.02, 0.08, 0.05)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    text(ctx, "TRACK THE RED BALL!", W / 2, 185, 66, GOLD, stroke=(0, 0, 0), sw=7)
    text(ctx, "ONLY SHARP EYES WIN!", W / 2, 265, 44, WHITE, stroke=(0, 0, 0), sw=5)

    # Royal velvet table
    rrect(ctx, 50, BASE_Y + 72, 980, 42, 16)
    ctx.set_source_rgb(0.08, 0.34, 0.20)
    ctx.fill_preserve()
    ctx.set_line_width(5)
    ctx.set_source_rgb(*GOLD)
    ctx.stroke()

    pos, _ = cup_positions(t)
    bx, _ = pos[0]
    if t < 0.70 or t >= ANS_T:
        draw_red_ball(ctx, bx, BASE_Y + 34, 32)

    cup_cols = [(0.74, 0.16, 0.22), (0.16, 0.34, 0.74), (0.48, 0.18, 0.66), (0.82, 0.44, 0.12)]
    for i in range(4):
        cx, cy = pos[i]
        lift = 0.0
        if t < 0.70 and i == 0:
            lift = 125.0 * (1.0 - clamp((t - 0.32) / 0.38, 0.0, 1.0))
        elif t >= ANS_T and i == 0:
            lift = 145.0 * ease_out_back(clamp((t - ANS_T) / 0.35, 0.0, 1.0))
        draw_royal_cup(ctx, cx, cy, lift=lift, col=cup_cols[i])

    for idx, sx in enumerate(SLOT_X):
        col = GREEN if (t >= ANS_T and idx == 1) else WHITE
        rrect(ctx, sx - 46, BASE_Y + 140, 92, 74, 16)
        fill_outline(ctx, (0.06, 0.20, 0.12), 3)
        text(ctx, str(idx + 1), sx, BASE_Y + 177, 46, col, stroke=(0, 0, 0), sw=4)

    if t < 6.0:
        text(ctx, "SPEEDING UP...", W / 2, 1445, 48, GOLD, stroke=(0, 0, 0), sw=5)
    elif t < ANS_T:
        text(ctx, "1, 2, 3 OR 4? COMMENT!", W / 2, 1445, 54, GOLD, stroke=(0, 0, 0), sw=5)
    else:
        text(ctx, "CUP #2 HAD THE BALL!", W / 2, 1445, 52, GREEN, stroke=(0, 0, 0), sw=5)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=104,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(4.8, ANS_T))
    put(bed, 0, 0.55)
    for t0, _, _, _ in SWAPS:
        put(tone([820, 1180], 0.08, 24, 0.24), t0)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.34), ANS_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    draw_frame(ctx, 0.2)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Track The Red Ball! Only 5% Win #shorts\n\n"
            "DESCRIPTION:\n"
            "Keep your eyes locked on Cup #1 as the casino cups shuffle fast!\n"
            "Comment 1, 2, 3 or 4 before the final reveal!\n\n"
            "#shorts #puzzle #shellgame #eyetest #brainteaser #riddle\n\n"
            "TAGS: track the red ball, cup shuffle game, shell game puzzle, eye test shorts, brain teaser, focus test, 5 percent win, brainblitz\n\n"
            "PINNED COMMENT: Did you track it to Cup #2 without blinking? Comment 1, 2, 3 or 4!\n"
        )
    if "--preview" in sys.argv:
        for name, tt in [("p00_start", 0.2), ("p01_mid", 3.2), ("p02_ans", 9.0)]:
            draw_frame(ctx, tt)
            surf.write_to_png(os.path.join(OUT, name + ".png"))
        print("previews in", OUT)
        return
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
