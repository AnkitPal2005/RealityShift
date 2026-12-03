"""Brain Blitz vault_bodmas_01 - "CRACK THE 4-DIGIT VAULT (BODMAS)" (17.0s, English-only, Hard Traps).

4 hard BODMAS/PEMDAS mini-equations in the middle eye-zone (y=750..1200) that unlock a 4-digit steel vault:
  1) 12 - 3 x 2 + 1  = 7    (Trap: 12-3=9 -> 19)
  2) 18 / 3 x 2 - 4  = 8    (Trap: 3x2=6 -> 18/6-4 = -1; left-to-right rule!)
  3) 4^2 / 2 - 5     = 3    (Trap: exponent before division)
  4) 5 + 4 x (3-1)-7 = 6    (Trap: 5+4=9 first)
Final Code: 7836

Timeline (17.0 s):
  0.0 -  7.0 s: 7s countdown + spinning vault gears + 4 equations live
  7.0 - 12.2 s: digits lock in one by one (7 -> 8 -> 3 -> 6)
 12.2 - 15.6 s: vault unlocks! ("CODE: 7836! DID YOU FALL FOR #2?")
 15.6 - 17.0 s: smooth loop fade to frame 0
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

NAME = "vault_bodmas_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 17.0
BEAT_NO = 23
STYLE = "chiptune"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.94, 0.22, 0.28)
GREEN = (0.20, 0.86, 0.48)
GOLD = (1.0, 0.84, 0.22)
CYAN = (0.24, 0.84, 1.0)
BG_TOP = (0.05, 0.08, 0.14)
BG_BOT = (0.09, 0.13, 0.22)
STEEL = (0.26, 0.31, 0.40)
STEEL_L = (0.42, 0.48, 0.58)

EQS = [
    ("12 - 3 x 2 + 1", "7"),
    ("18 / 3 x 2 - 4", "8"),
    ("4^2 / 2 - 5", "3"),
    ("5 + 4 x (3 - 1) - 7", "6"),
]
CODE = "7836"

ANS_T, OPEN_T, LOOP_T = 7.0, 12.2, 15.6
STEP_T = [7.2, 8.4, 9.6, 10.8]


def draw_gear(ctx, cx, cy, r, teeth, ang, col):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(ang)
    for i in range(teeth):
        a = i * math.tau / teeth
        ctx.save()
        ctx.rotate(a)
        rrect(ctx, -r * 0.14, -r * 1.18, r * 0.28, r * 0.35, 4)
        fill_outline(ctx, col, 2.5)
        ctx.restore()
    ctx.arc(0, 0, r * 0.92, 0, math.tau)
    fill_outline(ctx, col, 3.0)
    ctx.arc(0, 0, r * 0.35, 0, math.tau)
    ctx.set_source_rgb(*BG_TOP)
    ctx.fill()
    ctx.restore()


_FIRST = []


def draw_raw(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, *BG_TOP)
    g.add_color_stop_rgb(1.0, *BG_BOT)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Background spinning gears (motion from t=0.0!)
    draw_gear(ctx, 180, 460, 95, 10, t * 0.8, (0.14, 0.19, 0.28))
    draw_gear(ctx, 900, 460, 95, 10, -t * 0.8, (0.14, 0.19, 0.28))
    draw_gear(ctx, 540, 1460, 110, 12, t * 0.6, (0.14, 0.19, 0.28))

    # Top ego hook
    text(ctx, "95% FAIL DIGIT #2!", W / 2, 185, 64, RED, stroke=(0, 0, 0), sw=6)
    text(ctx, "BODMAS / PEMDAS — CRACK THE SAFE", W / 2, 268, 40, GOLD, stroke=(0, 0, 0), sw=4)

    # Timer bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 140, 325, 800, 34, 17)
    ctx.set_source_rgb(0.16, 0.20, 0.30)
    ctx.fill()
    if rem > 0.0:
        rrect(ctx, 140, 325, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED))
        ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "LOCKING DIGITS...", W / 2, 342, 26, WHITE, stroke=(0, 0, 0), sw=3)

    # 4-Digit Vault Display
    box_w, gap = 155, 28
    sx = (W - (4 * box_w + 3 * gap)) / 2
    for i in range(4):
        bx = sx + i * (box_w + gap)
        unlocked = t >= STEP_T[i]
        rrect(ctx, bx, 430, box_w, 165, 20)
        fill_outline(ctx, (0.08, 0.26, 0.16) if unlocked else (0.13, 0.16, 0.24), 4.0)
        val = EQS[i][1] if unlocked else "?"
        col = GREEN if unlocked else GOLD
        text(ctx, val, bx + box_w / 2, 512, 84, col, stroke=(0, 0, 0), sw=5)

    # Middle Eye-Zone Equations (y=670..1250)
    for i, (eq, ans) in enumerate(EQS):
        yy = 690 + i * 142
        active = t >= STEP_T[i]
        rrect(ctx, 100, yy, 880, 116, 20)
        fill_outline(ctx, (0.12, 0.24, 0.20) if active else (0.13, 0.17, 0.26), 3.5)
        text(ctx, f"{i + 1})", 165, yy + 58, 42, CYAN, stroke=(0, 0, 0), sw=3)
        text(ctx, f"{eq} = {ans if active else '?'}", 565, yy + 58, 46,
             GREEN if active else WHITE, stroke=(0, 0, 0), sw=4)

    # Bottom result / comment hook
    if t < OPEN_T:
        rrect(ctx, 140, 1340, 800, 110, 22)
        fill_outline(ctx, (0.12, 0.15, 0.24), 4)
        text(ctx, "COMMENT YOUR 4-DIGIT CODE!", W / 2, 1395, 44, GOLD, stroke=(0, 0, 0), sw=4)
    else:
        u = ease_out_back(clamp((t - OPEN_T) / 0.35, 0.0, 1.0))
        rrect(ctx, 120, 1330, 840, 145, 24)
        fill_outline(ctx, (0.08, 0.22, 0.15), 4.5)
        text(ctx, f"SAFE UNLOCKED: {CODE}!", W / 2, 1380, int(52 * u), GREEN, stroke=(0, 0, 0), sw=5)
        text(ctx, "DID YOU MISS DIGIT #2? COMMENT!", W / 2, 1438, 34, WHITE, stroke=(0, 0, 0), sw=3)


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=53,
                    breaks=[(OPEN_T - 0.3, OPEN_T + 0.2)], build=(5.0, ANS_T))
    put(bed, 0, 0.5)
    for k in range(7):
        put(tone([1200], 0.08, 28, 0.25), 0.05 + k)
    for st in STEP_T:
        put(tone([880, 1320], 0.18, 12, 0.35), st)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.65, 5, 0.32), OPEN_T + j * 0.07)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in [("p00_first", 0.0), ("p01_mid", 4.0), ("p02_lock", 10.0), ("p03_open", 13.5)]:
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
