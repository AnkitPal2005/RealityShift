"""Brain Blitz pin_riddle_01 - "CRACK THE 4-DIGIT PIN!" (13.8s, English-only global). 21 Dec 2026, Day 13/37.

Brushed-steel digital vault with 4 animated rolling brass dials + 4 crystal-clear logic clues.
Unique mathematical solution verified:
  Clue 1: D1 + D2 = 9
  Clue 2: D3 = 2 x D2
  Clue 3: D4 = D1 - 2
  Clue 4: D1 + D2 + D3 + D4 = 20  (all 4 digits different)

Proof:
  D1 = 9 - D2, D3 = 2*D2, D4 = D1 - 2 = 7 - D2.
  Sum = (9 - D2) + D2 + 2*D2 + (7 - D2) = 16 + D2 = 20  =>  D2 = 4.
  Therefore D1 = 5, D2 = 4, D3 = 8, D4 = 3.  Check: 5+4=9, 8=2*4, 3=5-2, 5+4+8+3=20, all distinct.
  PIN = 5 4 8 3.

Timeline:
  0.0 - 7.8   dials spin softly from frame 0, laser scanner sweeps, 4 clues glow, countdown bar
  7.8 - 11.0  step-by-step lock reveal: D2=4 -> D1=5 -> D3=8 -> D4=3 (each dial snaps green)
  11.0 - 13.1 vault flashes green: UNLOCKED 5483!
  13.1 - 13.8 smooth cross-fade loop to frame 0

Usage:  python games/pin_riddle_01.py [--preview]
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

NAME = "pin_riddle_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.8
BEAT_NO = 68
STYLE = "marimba"
SR = ln.SR

WHITE = (0.99, 0.99, 0.98)
GOLD = (1.00, 0.85, 0.18)
GREEN = (0.18, 0.92, 0.50)
RED = (0.98, 0.30, 0.34)
CYAN = (0.28, 0.88, 1.00)
STEEL = (0.16, 0.21, 0.30)

PIN = (5, 4, 8, 3)
CLUES = [
    ("D1 + D2 = 9", "First two add to 9"),
    ("D3 = 2 × D2", "Third is double the second"),
    ("D4 = D1 − 2", "Fourth is first minus 2"),
    ("SUM = 20", "All 4 digits are different"),
]
# Reveal order: D2 (index 1) -> D1 (0) -> D3 (2) -> D4 (3)
REV_TIMES = {1: 7.8, 0: 8.6, 2: 9.4, 3: 10.2}
ANS_T = 7.8
UNLOCK_T = 11.0
LOOP_T = 13.1

UPLOAD = {
    "title": "Only Geniuses Crack This 4-Digit PIN in 8 Seconds! | Day 13/37 #shorts",
    "description": (
        "Can you crack the 4-digit vault PIN using only 4 clues before time runs out?\n\n"
        "Clues:\n"
        "1) D1 + D2 = 9\n"
        "2) D3 = 2 x D2\n"
        "3) D4 = D1 - 2\n"
        "4) Sum of all 4 digits = 20 (all different)\n\n"
        "Comment your 4-digit guess BEFORE the lock opens!\n\n"
        "Day 13 of 37 - subscribe for daily brain puzzles.\n\n"
        "#riddle #mathpuzzle #brainteaser #pin #shorts"
    ),
    "tags": [
        "4 digit pin riddle", "crack the code", "math riddle", "vault puzzle",
        "logic puzzle", "brain teaser", "genius test", "daily riddle",
        "number puzzle", "brain blitz", "shorts",
    ],
    "pinned": "Day 13/37: Pause & drop your 4-digit PIN before 8 seconds! Did you solve 5483 or get stuck?",
}

_RNG = random.Random(5483)
_SPARKS = [(_RNG.uniform(0, W), _RNG.uniform(0, H), _RNG.uniform(10, 26), _RNG.uniform(0.4, 1.1))
           for _ in range(20)]
_FIRST = []


def draw_dial(ctx, cx, cy, idx, t):
    rev_t = REV_TIMES[idx]
    unlocked = t >= rev_t
    glow_t = clamp((t - rev_t) / 0.28, 0.0, 1.0) if unlocked else 0.0
    col = GREEN if unlocked else (0.12, 0.16, 0.24)

    # Dial outer housing
    soft(ctx, cx, cy + 12, 92, 118, (0, 0, 0), 0.45)
    box(ctx, cx - 82, cy - 106, 164, 212, 24, (0.36, 0.42, 0.54) if not unlocked else (0.14, 0.42, 0.28),
        [(-34, -50, 70, 50, (1, 1, 1), 0.18)], edge=4.0)
    box(ctx, cx - 68, cy - 88, 136, 176, 16, col, edge=3.0)

    # Label D1..D4 above dial
    lbl_col = GREEN if unlocked else GOLD
    text(ctx, f"D{idx + 1}", cx, cy - 134, 34, lbl_col, stroke=(0, 0, 0), sw=4)

    if unlocked:
        s = 1.0 + 0.18 * (1.0 - ease(glow_t)) + 0.04 * math.sin(t * 10.0)
        soft(ctx, cx, cy, 80, 95, GREEN, 0.30 * glow_t)
        text(ctx, str(PIN[idx]), cx, cy, int(112 * s), WHITE, stroke=(0, 0, 0), sw=7)
    else:
        # Spinning "?" tumbler effect from t=0.0
        spin = int(t * 4.5 + idx * 2.1) % 10
        text(ctx, str(spin), cx, cy - 58, 34, (0.42, 0.52, 0.66), alpha=0.45)
        text(ctx, "?", cx, cy + 2, int(104 * (1.0 + 0.04 * math.sin(t * 5.0 + idx))), GOLD, stroke=(0, 0, 0), sw=6)
        text(ctx, str((spin + 1) % 10), cx, cy + 62, 34, (0.42, 0.52, 0.66), alpha=0.45)


def draw_raw(ctx, t):
    # Dark brushed-steel blue vault backdrop
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.07, 0.13)
    g.add_color_stop_rgb(0.5, 0.09, 0.13, 0.22)
    g.add_color_stop_rgb(1.0, 0.04, 0.06, 0.11)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Subtle steel panel grid
    ctx.set_source_rgba(0.55, 0.68, 0.88, 0.06)
    ctx.set_line_width(2)
    for x in range(120, W, 180):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
        ctx.stroke()
    for y in range(160, H, 220):
        ctx.move_to(0, y)
        ctx.line_to(W, y)
        ctx.stroke()

    # Ambient particles
    for sx, sy, sr, sp in _SPARKS:
        yy = (sy - t * 40 * sp) % (H + 60) - 30
        soft(ctx, sx + 14 * math.sin(t * 1.5 + sy), yy, sr, sr,
             GREEN if t >= UNLOCK_T else CYAN, 0.08 if t < UNLOCK_T else 0.16)

    # Top hook
    pulse = 1.0 + 0.03 * math.sin(t * 6.0)
    text(ctx, "CRACK THE PIN!", W / 2, 152, int(82 * pulse), GOLD, stroke=(0, 0, 0), sw=10)
    text(ctx, "4 CLUES  •  ONLY 1 RIGHT CODE", W / 2, 232, 38, WHITE, stroke=(0, 0, 0), sw=5)

    # Countdown bar
    rem = clamp(1.0 - t / ANS_T, 0.0, 1.0)
    rrect(ctx, 120, 294, 840, 38, 19)
    ctx.set_source_rgb(0.10, 0.14, 0.24)
    ctx.fill_preserve()
    ctx.set_line_width(3)
    ctx.set_source_rgb(0.32, 0.44, 0.62)
    ctx.stroke()
    if rem > 0.0:
        rrect(ctx, 124, 298, max(36, 832 * rem), 30, 15)
        ctx.set_source_rgb(*(GREEN if rem > 0.45 else (GOLD if rem > 0.20 else RED)))
        ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s LEFT" if t < ANS_T else ("UNLOCKED!" if t >= UNLOCK_T else "SOLVING..."),
         W / 2, 313, 25, WHITE, stroke=(0, 0, 0), sw=4)

    # Vault dial deck
    deck_col = (0.10, 0.24, 0.18) if t >= UNLOCK_T else (0.13, 0.18, 0.28)
    box(ctx, 64, 388, W - 128, 344, 34, deck_col, edge=5.0)
    for k in range(4):
        cx = 212 + k * 218
        draw_dial(ctx, cx, 578, k, t)

    # Moving laser scan bar over dials during countdown
    if t < ANS_T:
        lx = 110 + ((t * 420) % (W - 220))
        soft(ctx, lx, 560, 22, 148, CYAN, 0.28)

    # 4 Clue Cards (middle eye-zone y=790..1360)
    solve_step = -1
    if t >= 7.8:
        solve_step = 0
    if t >= 8.6:
        solve_step = 1
    if t >= 9.4:
        solve_step = 2
    if t >= 10.2:
        solve_step = 3

    step_notes = [
        "16 + D2 = 20  →  D2 = 4",
        "D1 = 9 − 4  →  D1 = 5",
        "D3 = 2 × 4  →  D3 = 8",
        "D4 = 5 − 2  →  D4 = 3",
    ]
    for i, (eq, sub) in enumerate(CLUES):
        y = 795 + i * 144
        active = (t >= ANS_T and i == solve_step)
        done = (t >= ANS_T and solve_step >= i)
        bg = (0.10, 0.30, 0.22) if done else (0.11, 0.15, 0.25)
        edge_c = GREEN if done else (0.28, 0.38, 0.56)
        rrect(ctx, 96, y, W - 192, 118, 22)
        ctx.set_source_rgb(*bg)
        ctx.fill_preserve()
        ctx.set_line_width(5.0 if active else 3.0)
        ctx.set_source_rgb(*(GOLD if active else edge_c))
        ctx.stroke()

        # Badge number
        orb(ctx, 162, y + 59, 32, 32, GREEN if done else GOLD, edge=2.5)
        text(ctx, str(i + 1), 162, y + 59, 34, (0.06, 0.08, 0.12), sw=0)

        # Clue equation + note
        text(ctx, eq, 520, y + 44, 48, WHITE if not done else (0.88, 1.0, 0.92), stroke=(0, 0, 0), sw=5)
        hint = step_notes[i] if (t >= ANS_T and solve_step >= i) else sub
        hint_c = GOLD if (t >= ANS_T and solve_step >= i) else (0.70, 0.82, 0.94)
        text(ctx, hint, 520, y + 90, 27, hint_c, stroke=(0, 0, 0), sw=3)

    # Bottom callout bar
    if t < ANS_T:
        rrect(ctx, 96, 1408, W - 192, 134, 26)
        fill_outline(ctx, (0.10, 0.16, 0.28), 4)
        text(ctx, "COMMENT YOUR 4-DIGIT PIN!", W / 2, 1456, 44, CYAN, stroke=(0, 0, 0), sw=5)
        text(ctx, "DAY 13/37  |  LOGIC LOCK CHALLENGE", W / 2, 1508, 28, (0.80, 0.88, 0.96), stroke=(0, 0, 0), sw=3)
    elif t < UNLOCK_T:
        rrect(ctx, 96, 1408, W - 192, 134, 26)
        fill_outline(ctx, (0.16, 0.22, 0.14), 4)
        text(ctx, "D1+D2+2(D2)+(D1−2) = 20", W / 2, 1458, 38, GOLD, stroke=(0, 0, 0), sw=4)
        text(ctx, "16 + D2 = 20   →   D2 = 4 !", W / 2, 1510, 34, GREEN, stroke=(0, 0, 0), sw=4)
    else:
        u = ease_out_back(clamp((t - UNLOCK_T) / 0.30, 0.0, 1.0))
        rrect(ctx, 96, 1396, W - 192, 158, 28)
        fill_outline(ctx, (0.08, 0.30, 0.18), 5)
        text(ctx, "UNLOCKED:  5 4 8 3 !", W / 2, 1452, int(58 * u), GOLD, stroke=(0, 0, 0), sw=6)
        text(ctx, "DID YOU CRACK IT? COMMENT!", W / 2, 1516, 32, WHITE, stroke=(0, 0, 0), sw=4)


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

    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=5483,
                    breaks=[(ANS_T - 0.25, ANS_T + 0.15)], build=(4.0, ANS_T))
    put(bed, 0, 0.55)
    for k in range(7):
        put(ln.tone([988 if k < 6 else 1318.5], 0.07, 28, 0.22), 0.25 + k)
    for k, tt in enumerate((7.8, 8.6, 9.4, 10.2)):
        put(ln.tone([587 + k * 140], 0.18, 12, 0.30), tt)
    for j, f in enumerate((784.0, 987.8, 1174.7, 1568.0)):
        put(ln.tone([f], 0.50, 5, 0.30), UNLOCK_T + j * 0.09)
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
    for label, tt in (("t0", 0.0), ("mid", 4.0), ("solve", 9.6), ("unlock", 12.0)):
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
