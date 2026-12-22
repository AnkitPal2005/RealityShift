"""Brain Blitz math_hacks_long_01 - "5 Mental Math Hacks That Feel Illegal!" (16:9, 3:20 / 200s, English-only).

5-Chapter interactive 1920x1080 mental math masterclass:
  1. Hack 1 (0:00 - 0:40): Multiply Any 2-Digit Number by 11  (35 x 11 -> 385, Try: 62 x 11)
  2. Hack 2 (0:40 - 1:20): Square Numbers Ending in 5         (75^2 -> 5625, Try: 85^2)
  3. Hack 3 (1:20 - 2:00): Multiply Any Even Number by 5      (48 x 5 -> 240, Try: 64 x 5)
  4. Hack 4 (2:00 - 2:40): Multiply Any 2-Digit Number by 99  (46 x 99 -> 4554, Try: 73 x 99)
  5. Hack 5 (2:40 - 3:20): The Percentage Swap Trick          (16% of 50 = 50% of 16 = 8, Try: 12% of 25)

Usage:  python games/math_hacks_long_01.py --preview   -> 5 chapter stills + thumbnail.png + chapters.txt
        python games/math_hacks_long_01.py             -> full 3:20 1920x1080 MP4
"""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_BASE, "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402
from shade import box, orb, soft  # noqa: E402

NAME = "math_hacks_long_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
SR = ln.SR

WHITE = (0.98, 0.99, 1.00)
GOLD = (1.00, 0.85, 0.18)
CYAN = (0.26, 0.88, 1.00)
GREEN = (0.20, 0.90, 0.52)
PINK = (0.98, 0.36, 0.58)
INK = (0.04, 0.06, 0.12)

HACKS = [
    {
        "title": "HACK 1: MULTIPLY BY 11",
        "rule": "SPLIT THE DIGITS, ADD THEM IN THE MIDDLE!",
        "ex_q": "35 x 11 = ?",
        "step1": "STEP 1: SPLIT  3  and  5   ->   3  [ _ ]  5",
        "step2": "STEP 2: ADD  3 + 5 = 8   ->   385!",
        "ex_a": "35 x 11 = 385",
        "try_q": "YOUR TURN:  62 x 11 = ?",
        "try_a": "682!  (6 + 2 = 8)",
        "col": CYAN,
    },
    {
        "title": "HACK 2: SQUARE ENDING IN 5",
        "rule": "MULTIPLY FIRST DIGIT BY (ITSELF + 1), THEN ADD 25!",
        "ex_q": "75^2 = ?",
        "step1": "STEP 1:  7 x (7 + 1)  =  7 x 8  =  56",
        "step2": "STEP 2:  ATTACH  25  AT THE END   ->   5625!",
        "ex_a": "75^2 = 5,625",
        "try_q": "YOUR TURN:  85^2 = ?",
        "try_a": "7,225!  (8 x 9 = 72 | 25)",
        "col": GOLD,
    },
    {
        "title": "HACK 3: MULTIPLY BY 5 FAST",
        "rule": "CUT THE NUMBER IN HALF, THEN ADD A ZERO!",
        "ex_q": "48 x 5 = ?",
        "step1": "STEP 1:  HALF OF 48  =  24",
        "step2": "STEP 2:  ADD A ZERO   ->   240!",
        "ex_a": "48 x 5 = 240",
        "try_q": "YOUR TURN:  64 x 5 = ?",
        "try_a": "320!  (Half of 64 = 32 -> 320)",
        "col": GREEN,
    },
    {
        "title": "HACK 4: MULTIPLY BY 99",
        "rule": "SUBTRACT 1, THEN SUBTRACT FROM 99!",
        "ex_q": "46 x 99 = ?",
        "step1": "STEP 1:  46 - 1  =  45  (FIRST TWO DIGITS)",
        "step2": "STEP 2:  99 - 45  =  54   ->   4554!",
        "ex_a": "46 x 99 = 4,554",
        "try_q": "YOUR TURN:  73 x 99 = ?",
        "try_a": "7,227!  (72 | 99 - 72 = 27)",
        "col": PINK,
    },
    {
        "title": "HACK 5: PERCENTAGE SWAP",
        "rule": "X% OF Y  IS ALWAYS EQUAL TO  Y% OF X!",
        "ex_q": "16% of 50 = ?",
        "step1": "STEP 1:  SWAP IT  ->  50% OF 16",
        "step2": "STEP 2:  HALF OF 16   ->   8!",
        "ex_a": "16% of 50 = 8",
        "try_q": "YOUR TURN:  12% of 25 = ?",
        "try_a": "3!  (25% of 12 = 12 / 4 = 3)",
        "col": CYAN,
    },
]

CH_DUR = 40.0
DUR = CH_DUR * len(HACKS)  # 200.0 s = 3:20

UPLOAD = {
    "title": "5 Mental Math Hacks That Feel Illegal! (No Calculator) | Brain Blitz",
    "description": (
        "Stop reaching for a calculator! Learn 5 fast mental math tricks in 3 minutes with live practice challenges:\n"
        "0:00 Hack 1 - Multiply Any 2-Digit Number by 11\n"
        "0:40 Hack 2 - Square Any Number Ending in 5\n"
        "1:20 Hack 3 - Multiply by 5 in 1 Second\n"
        "2:00 Hack 4 - Multiply Any Number by 99\n"
        "2:40 Hack 5 - The Percentage Swap Trick\n\n"
        "How many practice challenges did you solve before the timer ran out? Comment your score out of 5!\n\n"
        "#mathtricks #mentalmath #brainblitz #studyhacks #vedicmath"
    ),
    "tags": [
        "mental math tricks", "math hacks", "multiply by 11 trick", "percentage trick",
        "fast calculation", "no calculator math", "brain blitz", "study hacks", "vedic math",
    ],
    "pinned": "Score check! How many of the 5 'YOUR TURN' challenges did you solve before the 5-second timer ended? (0-5)",
}


def _bg(ctx, t, col):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.04, 0.05, 0.11)
    g.add_color_stop_rgb(0.55, 0.07, 0.10, 0.20)
    g.add_color_stop_rgb(1, 0.03, 0.04, 0.09)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    soft(ctx, 960, 480, 620, 320, col, 0.14 + 0.04 * math.sin(t * 2))
    # subtle moving grid
    ctx.set_source_rgba(1, 1, 1, 0.03)
    ctx.set_line_width(1.5)
    off = (t * 24) % 96
    for gx in range(-96, W + 96, 96):
        ctx.move_to(gx + off, 0)
        ctx.line_to(gx + off, H)
    for gy in range(0, H + 96, 96):
        ctx.move_to(0, gy)
        ctx.line_to(W, gy)
    ctx.stroke()


def draw_frame(ctx, t):
    idx = min(len(HACKS) - 1, int(t // CH_DUR))
    lt = t - idx * CH_DUR
    h = HACKS[idx]
    col = h["col"]
    _bg(ctx, t, col)

    # Top progress bar across all 5 hacks
    for i in range(len(HACKS)):
        bx = 160 + i * 326
        active = 1.0 if i < idx else (clamp(lt / CH_DUR, 0, 1) if i == idx else 0.0)
        box(ctx, bx, 38, 306, 14, 7, (0.14, 0.18, 0.28), edge=0)
        if active > 0:
            box(ctx, bx, 38, 306 * active, 14, 7, col if i == idx else GREEN, edge=0)

    # Header
    text(ctx, h["title"], 960, 128, 72, col, stroke=(0, 0, 0), sw=10)
    text(ctx, h["rule"], 960, 198, 36, WHITE, stroke=(0, 0, 0), sw=6)

    # Main Card
    box(ctx, 180, 250, 1560, 680, 28, (0.09, 0.12, 0.22), edge=2.0)

    if lt < 24.0:
        # Example Walkthrough (0 - 24s)
        text(ctx, h["ex_q"], 960, 365, 96, GOLD, stroke=(0, 0, 0), sw=12)
        if lt >= 5.0:
            a1 = clamp((lt - 5.0) / 0.5, 0, 1)
            box(ctx, 280, 440, 1360, 110, 18, (0.14, 0.18, 0.32), edge=1.5)
            text(ctx, h["step1"], 960, 508, 44, WHITE, stroke=(0, 0, 0), sw=6)
        if lt >= 11.5:
            a2 = clamp((lt - 11.5) / 0.5, 0, 1)
            box(ctx, 280, 585, 1360, 110, 18, (0.14, 0.22, 0.34), edge=1.5)
            text(ctx, h["step2"], 960, 653, 44, col, stroke=(0, 0, 0), sw=6)
        if lt >= 18.0:
            s = ease_out_back(clamp((lt - 18.0) / 0.45, 0, 1))
            ctx.save()
            ctx.translate(960, 815)
            ctx.scale(s, s)
            box(ctx, -380, -64, 760, 128, 22, (0.12, 0.36, 0.24), edge=2.0)
            text(ctx, h["ex_a"], 0, 22, 68, GREEN, stroke=(0, 0, 0), sw=10)
            ctx.restore()
    else:
        # Practice Challenge (24 - 40s)
        text(ctx, h["try_q"], 960, 385, 86, GOLD, stroke=(0, 0, 0), sw=12)
        if lt < 33.0:
            # 9-second countdown bar
            rem = clamp(1.0 - (lt - 24.0) / 9.0, 0, 1)
            secs = max(1, int(math.ceil(9.0 - (lt - 24.0))))
            box(ctx, 360, 515, 1200, 56, 28, (0.14, 0.16, 0.26), edge=1.5)
            if rem > 0.01:
                box(ctx, 364, 519, 1192 * rem, 48, 24, col if secs > 3 else PINK, edge=0)
            text(ctx, f"SOLVE IN {secs}...", 960, 665, 58, WHITE, stroke=(0, 0, 0), sw=8)
        else:
            s = ease_out_back(clamp((lt - 33.0) / 0.45, 0, 1))
            ctx.save()
            ctx.translate(960, 635)
            ctx.scale(s, s)
            box(ctx, -560, -90, 1120, 180, 24, (0.12, 0.36, 0.24), edge=2.0)
            text(ctx, h["try_a"], 0, 22, 64, GREEN, stroke=(0, 0, 0), sw=10)
            ctx.restore()

    text(ctx, f"BRAIN BLITZ  |  HACK {idx + 1} OF 5", 960, 1020, 34, (0.72, 0.78, 0.90), stroke=(0, 0, 0), sw=5)


def build_audio(path):
    from beats import music_bed
    import wave
    n = int(SR * DUR)
    mix = np.zeros(n)
    mix += music_bed(DUR, style="house", beat_no=75, seed=75) * 0.35

    def add_tone(freq, at, dur_s, vol=0.22):
        i = int(at * SR)
        m = int(dur_s * SR)
        if i + m >= n:
            return
        tt = np.arange(m) / SR
        env = np.exp(-tt * 6.0)
        mix[i:i + m] += np.sin(2 * np.pi * freq * tt) * env * vol

    for idx in range(len(HACKS)):
        b = idx * CH_DUR
        add_tone(660, b + 5.0, 0.18)
        add_tone(784, b + 11.5, 0.18)
        add_tone(1046, b + 18.0, 0.35, 0.28)
        for s in range(9):
            add_tone(1600 if s < 6 else 2200, b + 24.0 + s, 0.08, 0.18)
        add_tone(1046, b + 33.0, 0.40, 0.30)

    peak = np.max(np.abs(mix))
    if peak > 0.95:
        mix = mix * (0.95 / peak)
    pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def write_meta():
    with open(os.path.join(OUT, "chapters.txt"), "w", encoding="utf-8") as f:
        for i, h in enumerate(HACKS):
            mm, ss = divmod(int(i * CH_DUR), 60)
            f.write(f"{mm}:{ss:02d} {h['title']}\n")
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write("TITLE:\n" + UPLOAD["title"] + "\n\nDESCRIPTION:\n" + UPLOAD["description"] + "\n\nTAGS:\n"
                + ", ".join(UPLOAD["tags"]) + "\n\nPINNED COMMENT:\n" + UPLOAD["pinned"] + "\n")


def preview():
    write_meta()
    for i in range(len(HACKS)):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        draw_frame(cairo.Context(s), i * CH_DUR + 19.0)
        s.write_to_png(os.path.join(OUT, f"ch{i + 1}_preview.png"))
    # thumbnail
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    _bg(ctx, 1.0, GOLD)
    text(ctx, "5 MATH HACKS", 960, 290, 148, GOLD, stroke=(0, 0, 0), sw=22)
    text(ctx, "THAT FEEL ILLEGAL!", 960, 460, 118, WHITE, stroke=(0, 0, 0), sw=18)
    box(ctx, 480, 560, 960, 230, 30, (0.10, 0.14, 0.28), edge=3.0)
    text(ctx, "35 x 11 = 385  (2 SEC!)", 960, 705, 84, GREEN, stroke=(0, 0, 0), sw=14)
    s.write_to_png(os.path.join(OUT, "thumbnail.png"))
    print(f"preview saved in {OUT}")


def render():
    write_meta()
    wav = os.path.join(OUT, f"{NAME}_audio.wav")
    mp4 = os.path.join(OUT, f"{NAME}.mp4")
    build_audio(wav)
    total = int(DUR * FPS)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for f in range(total):
        draw_frame(ctx, f / FPS)
        proc.stdin.write(surf.get_data())
    proc.stdin.close()
    proc.wait()
    if os.path.exists(wav):
        os.remove(wav)
    print(f"rendered: {mp4}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        preview()
    else:
        render()
