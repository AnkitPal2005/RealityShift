"""Brain Blitz lift_01 - "WHICH LIFT REACHES FLOOR 10?" BODMAS / PEMDAS in a 4-shaft elevator building.

Every lift shows a sum on its door. The answer (BODMAS) = the floor it rides to.
  1) 1 + 4 x 2  = 9   (left-to-right 10 -> THE TRAP: races ahead, stops one floor short at 9)
  2) 8 - 2 x 3  = 2   (left-to-right 18)
  3) 16 - 3 x 2 = 10  (left-to-right 26 -> looks too big, but it is the ONLY one that reaches 10)
  4) 2 x 4 - 1  = 7   (same both ways)

Timeline: 0-6 countdown | 6-15.2 lifts ride | 15.5-20.5 answer | 20.5-25 comment prompt | 25-26.5 loop fade.

Usage:  python games/lift_01.py            -> output/lift_01/lift_01.mp4
        python games/lift_01.py --preview  -> preview stills only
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
from lanes import clamp, ease, ease_out_back, text, text_w, rrect, fill_outline, INK  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "lift_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 12
STYLE = "marimba"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.78, 0.42)
GOLD = (1.0, 0.84, 0.22)
WALL = (0.96, 0.80, 0.62)
SHAFT = (0.86, 0.88, 0.92)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 6.0, 15.5, 20.5, 25.0
TARGET = 10
BASE_Y = 1660          # floor 0 line (car bottom sits here)
FH = 116               # px per floor
SHAFT_X = [150, 370, 590, 810]
SHAFT_W = 200
CAR_H = 140
SKIN = [(0.98, 0.80, 0.64), (0.72, 0.50, 0.34), (0.90, 0.68, 0.52), (0.55, 0.36, 0.24)]
HAIR = ["spiky", "cap", "neat", "messy"]

LIFTS = [
    dict(q="1 + 4 x 2", ans=9, col=(1.00, 0.58, 0.15),
         key=[(6.0, 0.0), (8.6, 5.0), (11.2, 9.0)]),
    dict(q="8 - 2 x 3", ans=2, col=(0.62, 0.38, 0.92),
         key=[(6.0, 0.0), (8.2, 2.0)]),
    dict(q="16 - 3 x 2", ans=10, col=(0.20, 0.58, 0.96),
         key=[(6.0, 0.0), (9.0, 2.5), (12.0, 5.5), (15.0, 10.0)]),
    dict(q="2 x 4 - 1", ans=7, col=(0.95, 0.28, 0.45),
         key=[(6.0, 0.0), (10.2, 7.0)]),
]


def bodmas(q):
    return eval(q.replace("x", "*"))


def left_to_right(q):
    tok = q.split()
    v = float(tok[0])
    for op, n in zip(tok[1::2], tok[2::2]):
        n = float(n)
        v = v + n if op == "+" else v - n if op == "-" else v * n
    return v


# puzzle sanity: exactly one lift reaches the target, and the trap's left-to-right value is the target
for L in LIFTS:
    assert bodmas(L["q"]) == L["ans"] == L["key"][-1][1], L
assert [L["ans"] for L in LIFTS].count(TARGET) == 1
assert left_to_right(LIFTS[0]["q"]) == TARGET
WINNER = [L["ans"] for L in LIFTS].index(TARGET)
STOP_T = [L["key"][-1][0] for L in LIFTS]
WIN_T = STOP_T[WINNER]


def floor_pos(i, t):
    key = LIFTS[i]["key"]
    if t <= key[0][0]:
        return 0.0
    for (t0, f0), (t1, f1) in zip(key, key[1:]):
        if t <= t1:
            return f0 + (f1 - f0) * ease((t - t0) / (t1 - t0))
    return key[-1][1]


def fy(f):
    return BASE_Y - f * FH


# ----------------------------------------------------------------- drawing
def draw_building(ctx, t):
    top = fy(TARGET) - CAR_H - 30
    ctx.new_path()
    rrect(ctx, 60, top, 960, BASE_Y - top + 40, 18)
    fill_outline(ctx, WALL, 6)
    # roof with a party flag line on floor 10
    ctx.new_path()
    rrect(ctx, 40, top - 26, 1000, 34, 10)
    fill_outline(ctx, (0.55, 0.35, 0.28), 5)
    flags = [(1.0, 0.36, 0.36), GOLD, (0.30, 0.75, 0.95), (0.40, 0.85, 0.45)]
    for k in range(14):
        x = 70 + k * 70
        ctx.new_path()
        ctx.move_to(x, top - 26)
        ctx.line_to(x + 50, top - 26)
        ctx.line_to(x + 25, top - 64 + 4 * math.sin(t * 5 + k))
        ctx.close_path()
        fill_outline(ctx, flags[k % 4], 3)
    # gold band on the target floor
    pulse = 0.35 + 0.15 * math.sin(t * 5)
    ctx.rectangle(64, fy(TARGET) - FH, 952, FH)
    ctx.set_source_rgba(*GOLD, pulse)
    ctx.fill()
    # floor slabs + numbers
    for f in range(TARGET + 1):
        y = fy(f)
        ctx.set_source_rgba(*INK, 0.5)
        ctx.set_line_width(3)
        ctx.move_to(64, y)
        ctx.line_to(1016, y)
        ctx.stroke()
        big = f == TARGET
        text(ctx, str(f), 104, y - FH / 2, 58 if big else 40, RED if big else INK,
             stroke=WHITE if big else None, sw=6)
    # shafts
    for i, x in enumerate(SHAFT_X):
        ctx.new_path()
        ctx.rectangle(x, top + 10, SHAFT_W, BASE_Y - top - 10)
        ctx.set_source_rgba(*SHAFT, 0.85)
        ctx.fill()
        for dx in (14, SHAFT_W - 14):                      # rails
            ctx.set_source_rgba(0.45, 0.48, 0.55, 0.8)
            ctx.set_line_width(5)
            ctx.move_to(x + dx, top + 10)
            ctx.line_to(x + dx, BASE_Y)
            ctx.stroke()
    # ground
    ctx.new_path()
    ctx.rectangle(0, BASE_Y + 40, W, H - BASE_Y - 40)
    ctx.set_source_rgb(0.62, 0.80, 0.50)
    ctx.fill()


def draw_car(ctx, i, t):
    L = LIFTS[i]
    x = SHAFT_X[i]
    f = floor_pos(i, t)
    yb = fy(f)
    stopped = t >= STOP_T[i]
    # cable
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4)
    ctx.move_to(x + SHAFT_W / 2, fy(TARGET) - CAR_H - 20)
    ctx.line_to(x + SHAFT_W / 2, yb - CAR_H)
    ctx.stroke()
    shake = 0
    if i == 0 and STOP_T[0] <= t < STOP_T[0] + 0.5:          # trap lift jolts to a stop
        shake = 6 * math.sin((t - STOP_T[0]) * 60) * (1 - (t - STOP_T[0]) / 0.5)
    cx0 = x + 4 + shake
    ctx.new_path()
    rrect(ctx, cx0, yb - CAR_H, SHAFT_W - 8, CAR_H, 14)
    fill_outline(ctx, L["col"], 6)
    # window with the kid
    ctx.new_path()
    rrect(ctx, cx0 + 14, yb - CAR_H + 12, SHAFT_W - 36, 72, 10)
    fill_outline(ctx, (0.85, 0.95, 1.0), 4)
    ctx.save()
    ctx.new_path()
    rrect(ctx, cx0 + 14, yb - CAR_H + 12, SHAFT_W - 36, 72, 10)
    ctx.clip()
    hx, hy = cx0 + SHAFT_W / 2 - 4, yb - CAR_H + 58
    ctx.new_path()
    rrect(ctx, hx - 34, hy + 26, 68, 40, 16)
    fill_outline(ctx, (0.25, 0.25, 0.32), 3)
    ctx.new_path()
    ctx.arc(hx, hy, 28, 0, 2 * math.pi)
    fill_outline(ctx, SKIN[i], 3.5)
    if t < PICK_END:
        look, expr = (math.sin(t * 1.5 + i), -0.6), ((2, 0), "smile")
    elif not stopped:
        look, expr = (0, -1), ((4, 0), "open")
    elif L["ans"] == TARGET:
        look, expr = (0, 0.2), ((2, 0), "grin")
    else:
        look, expr = (0, 0.5), ((5, -3), "frown")
    ln.draw_face(ctx, hx - 7, hy, look, expr, i == 2)
    ln.draw_hair(ctx, HAIR[i], hx, hy, L["col"])
    ctx.restore()
    # sum panel on the door
    ctx.new_path()
    rrect(ctx, cx0 + 10, yb - 60, SHAFT_W - 28, 50, 10)
    fill_outline(ctx, WHITE, 4)
    size = 44
    while text_w(ctx, L["q"], size) > SHAFT_W - 44:
        size -= 2
    text(ctx, L["q"], cx0 + SHAFT_W / 2 - 4, yb - 35, size, INK)
    # floor display above the car
    num = int(round(f))
    dcol = (0.10, 0.10, 0.14)
    ctx.new_path()
    rrect(ctx, cx0 + SHAFT_W / 2 - 46, yb - CAR_H - 52, 84, 46, 10)
    fill_outline(ctx, dcol, 4)
    if stopped:
        lcol = GREEN if L["ans"] == TARGET else RED
    else:
        lcol = (1.0, 0.75, 0.2)
    if t >= PICK_END:
        text(ctx, str(num), cx0 + SHAFT_W / 2 - 4, yb - CAR_H - 29, 38, lcol)
    else:
        text(ctx, "?", cx0 + SHAFT_W / 2 - 4, yb - CAR_H - 29, 38, lcol)
    # number badge at the bottom
    ctx.new_path()
    ctx.arc(x + SHAFT_W / 2, BASE_Y + 100, 44, 0, 2 * math.pi)
    fill_outline(ctx, L["col"], 5)
    text(ctx, str(i + 1), x + SHAFT_W / 2, BASE_Y + 102, 56, WHITE, stroke=INK, sw=6)
    # result stamps
    if stopped and t >= STOP_T[i] + 0.15:
        k = ease_out_back((t - STOP_T[i] - 0.15) / 0.3)
        if L["ans"] == TARGET:
            ctx.save()
            ctx.translate(x + SHAFT_W / 2, yb - CAR_H - 90)
            ctx.scale(k, k)
            ctx.new_path()
            ctx.move_to(-50, 22)
            for dx, dy in ((-50, -26), (-24, 0), (0, -38), (24, 0), (50, -26), (50, 22)):
                ctx.line_to(dx, dy)
            ctx.close_path()
            fill_outline(ctx, GOLD, 5)
            ctx.restore()
        elif i == 0 and t >= ANS_T:                            # trap explained
            text(ctx, "NOT 10!", x + SHAFT_W / 2, yb - CAR_H - 86, 46 * k, WHITE, stroke=RED, sw=10)
            text(ctx, "4 x 2 FIRST:", x + SHAFT_W / 2, yb + 50, 36 * k, RED, stroke=WHITE, sw=6)
            text(ctx, "1 + 8 = 9", x + SHAFT_W / 2, yb + 96, 46 * k, RED, stroke=WHITE, sw=6)


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 520, 92, 860 * pulse, 100)
        text(ctx, "WHICH LIFT REACHES FLOOR 10?", 520, 90, 64 * pulse, INK)
        text(ctx, "1, 2, 3 OR 4?", 470, 182, 56, (1.0, 0.92, 0.35), stroke=INK, sw=6)
        text(ctx, "BODMAS / PEMDAS", 470, 240, 34, WHITE, stroke=INK, sw=5)
        left = PICK_END - t
        cx, cy, r = 985, 205, 58
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(6, max(1, math.ceil(left)))), cx, cy + 3, 60, INK)
    elif t < ANS_T:
        hl(ctx, 540, 92, 560, 96)
        text(ctx, "GOING UP...", 540, 90, 72, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 92, 600 * k, 100, col=(0.55, 0.95, 0.60))
        text(ctx, "LIFT 3 WINS!", 540, 90, 82 * k, INK)
        a = clamp((t - ANS_T - 0.3) / 0.3)
        text(ctx, "3 x 2 FIRST: 16 - 6 = 10", 540, 184, 50, WHITE, stroke=INK, sw=6, alpha=a)
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 92, 800 * k * pulse, 100)
        text(ctx, "WHICH LIFT DID YOU PICK?", 540, 90, 68 * k * pulse, INK)
        text(ctx, "1, 2, 3 OR 4? COMMENT BELOW", 540, 186, 48, (1.0, 0.92, 0.35), stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=150, d=84)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    draw_building(ctx, t)
    for i in range(4):
        draw_car(ctx, i, t)
    header(ctx, t)


_FIRST = []


def draw_frame(ctx, t):
    draw_raw(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_raw(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.15)))


# ----------------------------------------------------------------- audio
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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=12,
                    breaks=[(WIN_T - 0.4, WIN_T + 0.2)], build=(4.5, 6.0))
    put(bed, 0, 0.5)
    for k in range(6):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    ride = WIN_T - PICK_END                                    # soft motor hum while lifts ride
    tt = np.arange(int(SR * ride)) / SR
    hum = np.sin(2 * np.pi * 90 * tt) * 0.5 + noise(ride, 40, 3) * 0.6
    put(hum * np.minimum(1, tt / 0.3) * np.minimum(1, (ride - tt) / 0.3) * 0.12, PICK_END)
    for i, st in enumerate(STOP_T):                            # ding on every stop
        if i == WINNER:
            continue
        if i == 0:
            put(tone([150, 110], 0.4, 10, 0.5), st)            # trap clunk
        put(tone([1318.5], 0.35, 9, 0.28), st + 0.05)
        put(tone([1046.5], 0.5, 7, 0.28), st + 0.22)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):  # winner fanfare
        put(tone([f], 0.75, 5, 0.32), WIN_T + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_ride", 8.0), ("p02_trap", 11.6), ("p03_climb", 13.5),
             ("p04_win", 15.3), ("p05_answer", 17.5), ("p06_prompt", 22.0), ("p07_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    print("stops:", {i + 1: (LIFTS[i]["ans"], STOP_T[i]) for i in range(4)}, "winner lift", WINNER + 1)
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
        if f % 150 == 0:
            print(f"frame {f}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
