"""Brain Blitz matchstick_01 - "MOVE 1 STICK TO FIX IT" at a night campfire (13.5s, English-only).

New puzzle type and world: matchsticks laid on a wooden plank beside a campfire spell 9 + 4 = 5.
Four sticks carry numbers; the viewer comments which one has to move.

Checked with tools/matchstick_solver.py: exactly one solution with standard 7-segment digits.
  ANSWER stick 2: the top-right stick of the 9 moves to the top-right of the 5 -> 5 + 4 = 9
  TRAP   stick 3: lifting it out of the plus reads 9 - 4 = 5, but then one stick is left over

Timeline:
  0.0 - 6.0   fire, sparks and bouncing number tags from frame 0, countdown bar
  6.1 - 8.4   trap: stick 3 lifts out, "1 STICK LEFT OVER!", and drops back
  8.5 - 9.4   stick 2 flies from the 9 to the 5
  9.4 - 12.8  5 + 4 = 9, every match lights up, "ANSWER: STICK 2!"
  12.8 - 13.5 fade to frame 0

Usage:  python games/matchstick_01.py [--preview]
"""
import math
import os
import random
import subprocess
import sys

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _d in ("tools", "core", "games"):
    sys.path.insert(0, os.path.join(_BASE, _d))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402
from matchstick_solver import DIG, solve  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "matchstick_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.5
BEAT_NO = 57
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
GOLD = (1.0, 0.85, 0.18)
RED = (0.96, 0.26, 0.26)
GREEN = (0.20, 0.86, 0.46)

END_T = 6.0
TRAP_T, TRAP_BACK = 6.1, 8.0
MOVE_T, ANS_T = 8.5, 9.4
LOOP_T = 12.8

assert solve((8, "-", 3, 9)) == {(6, "+", 3, 9): ((0, "b"), (1, "v"))}, "the puzzle must have exactly one answer"

# ---------------------------------------------------------------- the sticks
L = 152                        # stick length; a digit is L wide and 2L tall
Y0 = 640                       # top of the digits
X_9, X_4, X_5 = 92, 450, 836
GAP = 19


def seg(x, s):
    """(x0, y0, x1, y1) of a segment, match head at the second point."""
    y = Y0
    return {"a": (x + GAP, y, x + L - GAP, y), "g": (x + GAP, y + L, x + L - GAP, y + L),
            "d": (x + GAP, y + 2 * L, x + L - GAP, y + 2 * L),
            "f": (x, y + L - GAP, x, y + GAP), "b": (x + L, y + L - GAP, x + L, y + GAP),
            "e": (x, y + 2 * L - GAP, x, y + L + GAP), "c": (x + L, y + 2 * L - GAP, x + L, y + L + GAP)}[s]


PX, PY = 347, Y0 + L           # plus centre
EX = 718                       # equals centre
STICKS = {}
for _tag, _x, _d in (("8", X_9, 8), ("3", X_4, 3), ("9", X_5, 9)):
    for _s in DIG[_d]:
        STICKS[_tag + _s] = seg(_x, _s)
STICKS["-h"] = (PX - 58, PY, PX + 58, PY)
STICKS["=1"] = (EX - 56, PY - 28, EX + 56, PY - 28)
STICKS["=2"] = (EX - 56, PY + 28, EX + 56, PY + 28)
TARGET = (PX, PY + 58, PX, PY - 58)
TAGS = {"8f": 1, "8b": 2, "3b": 3, "9f": 4}
ANSWER = 2
TAG_OFF = {1: (0, 0), 2: (0, 0), 3: (0, 0), 4: (0, 0)}


def mix(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def stick_pos(name, t):
    p = STICKS[name]
    if name == "9f" and TRAP_T <= t < TRAP_BACK + 0.45:
        u = ease(clamp((t - TRAP_T) / 0.45)) * (1 - ease(clamp((t - TRAP_BACK) / 0.4)))
        sway = 10 * math.sin(t * 6) * u
        return mix(p, (X_5 - 20 + sway, Y0 - 150, X_5 + 20 + sway, Y0 - 250), u)
    if name == "8b" and t >= MOVE_T:
        u = ease(clamp((t - MOVE_T) / (ANS_T - MOVE_T - 0.08)))
        x0, y0, x1, y1 = mix(p, TARGET, u)
        lift = 250 * math.sin(math.pi * u)
        a = math.tau * u                                       # one full spin on the way
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 - lift
        dx, dy = (x1 - x0) / 2, (y1 - y0) / 2
        rx, ry = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        return (cx - rx, cy - ry, cx + rx, cy + ry)
    return p


def flame(ctx, x, y, h, t, seed=0):
    """Teardrop flame standing on (x, y), height h."""
    g = cairo.RadialGradient(x, y - h * 0.4, 0, x, y - h * 0.4, h * 1.3)
    g.add_color_stop_rgba(0, 1.0, 0.65, 0.2, 0.45)
    g.add_color_stop_rgba(1, 1.0, 0.45, 0.1, 0)
    ctx.set_source(g)
    ctx.new_path()
    ctx.arc(x, y - h * 0.4, h * 1.3, 0, math.tau)
    ctx.fill()
    for k, c in ((1.0, (1.0, 0.42, 0.08)), (0.68, (1.0, 0.74, 0.15)), (0.36, (1.0, 0.97, 0.75))):
        hh = h * k * (1 + 0.14 * math.sin(t * 17 + seed * 2.1))
        sw = 0.16 * h * math.sin(t * 11 + seed)
        ctx.move_to(x, y)
        ctx.curve_to(x - hh * 0.52, y - hh * 0.15, x - hh * 0.30, y - hh * 0.62, x + sw, y - hh)
        ctx.curve_to(x + hh * 0.30, y - hh * 0.62, x + hh * 0.52, y - hh * 0.15, x, y)
        ctx.close_path()
        ctx.set_source_rgba(*c, 0.95)
        ctx.fill()


def draw_stick(ctx, p, lit=0.0, t=0.0, glow=None, seed=0):
    x0, y0, x1, y1 = p

    def bar(dx, dy, w):
        ctx.set_line_width(w)
        ctx.move_to(x0 + dx, y0 + dy)
        ctx.line_to(x1 + dx, y1 + dy)
        ctx.stroke()

    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(0, 0, 0, 0.35)
    bar(5, 9, 22)
    if glow:
        for w, a in ((62, 0.16), (44, 0.28)):
            ctx.set_source_rgba(*glow, a)
            bar(0, 0, w)
    for c, w in (((0.30, 0.18, 0.08), 23), ((0.97, 0.83, 0.56), 16)):
        ctx.set_source_rgb(*c)
        bar(0, 0, w)
    ctx.set_source_rgba(1, 1, 1, 0.45)
    bar(-3, -3, 4)
    ctx.save()                                                 # match head
    ctx.translate(x1, y1)
    ctx.rotate(math.atan2(y1 - y0, x1 - x0))
    ctx.scale(1.35, 1.0)
    ctx.new_path()
    ctx.arc(0, 0, 15, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(0.86, 0.14, 0.12)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.36, 0.05, 0.05)
    ctx.set_line_width(4)
    ctx.stroke()
    if lit > 0:
        flame(ctx, x1, y1 + 6, 46 * lit, t, seed)


# ---------------------------------------------------------------- the campsite
_R = random.Random(8)
STARS = [(_R.uniform(0, W), _R.uniform(0, 620), _R.uniform(1.2, 3.4), _R.uniform(0, 6)) for _ in range(90)]
SPARKS = [(_R.uniform(-150, 150), _R.uniform(0.35, 0.75), _R.random(), _R.uniform(3, 7)) for _ in range(46)]
PINES = [(_R.uniform(-40, W + 40), _R.uniform(0.75, 1.35)) for _ in range(17)]
SKY = ((0, (0.03, 0.05, 0.17)), (0.35, (0.10, 0.11, 0.32)), (0.62, (0.30, 0.17, 0.30)), (1, (0.05, 0.04, 0.08)))


def draw_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in SKY:
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    for x, y, r, p in STARS:
        ctx.set_source_rgba(1, 1, 0.92, 0.45 + 0.4 * math.sin(t * 3 + p))
        ctx.arc(x, y, r, 0, math.tau)
        ctx.fill()
    for x, s in PINES:                                         # pine forest silhouette
        ctx.set_source_rgb(0.05, 0.09 + 0.02 * s, 0.14)
        for k in range(4):
            w, y = (60 + 34 * k) * s, 1190 - (330 - 78 * k) * s
            ctx.move_to(x, y - 70 * s)
            ctx.line_to(x - w, y + 72 * s)
            ctx.line_to(x + w, y + 72 * s)
            ctx.close_path()
            ctx.fill()
        ctx.rectangle(x - 10, 1150, 20, 90)
        ctx.fill()
    ctx.set_source_rgb(0.10, 0.08, 0.09)
    ctx.rectangle(0, 1200, W, H)
    ctx.fill()
    ctx.move_to(770, 1500)                                     # tent on the right, lit from inside
    ctx.line_to(930, 1250)
    ctx.line_to(1120, 1500)
    ctx.close_path()
    g = cairo.LinearGradient(0, 1250, 0, 1500)
    g.add_color_stop_rgb(0, 0.82, 0.34, 0.16)
    g.add_color_stop_rgb(1, 1.0, 0.66, 0.26)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.22, 0.10, 0.08)
    ctx.set_line_width(7)
    ctx.stroke()
    ctx.move_to(930, 1262)
    ctx.line_to(893, 1500)
    ctx.line_to(975, 1500)
    ctx.close_path()
    ctx.set_source_rgb(0.26, 0.11, 0.10)
    ctx.fill()
    fx, fy = 400, 1560                                         # campfire
    f = 0.9 + 0.1 * math.sin(t * 13) * math.sin(t * 5)
    g = cairo.RadialGradient(fx, fy - 60, 20, fx, fy - 60, 640)
    g.add_color_stop_rgba(0, 1.0, 0.58, 0.18, 0.60 * f)
    g.add_color_stop_rgba(1, 1.0, 0.40, 0.10, 0)
    ctx.set_source(g)
    ctx.arc(fx, fy - 60, 640, 0, math.tau)
    ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b in (((-130, 34), (110, -14)), ((130, 34), (-110, -14)), ((-150, 8), (150, 14))):
        for c, w in (((0.16, 0.08, 0.04), 44), ((0.46, 0.27, 0.14), 34)):
            ctx.set_source_rgb(*c)
            ctx.set_line_width(w)
            ctx.move_to(fx + a[0], fy + a[1])
            ctx.line_to(fx + b[0], fy + b[1])
            ctx.stroke()
    for dx, h, sd_ in ((-72, 150, 1), (70, 165, 2), (-28, 235, 3), (34, 215, 4), (0, 285, 5)):
        flame(ctx, fx + dx, fy + 8, h, t * 0.8, sd_)
    for k in range(11):                                        # ring of stones in front
        a = math.pi * k / 10
        ctx.save()
        ctx.translate(fx + 195 * math.cos(a), fy + 38 + 34 * math.sin(a))
        ctx.scale(34, 24)
        ctx.new_path()
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        ctx.set_source_rgb(0.34 + 0.03 * (k % 3), 0.30, 0.31)
        ctx.fill()
    for dx, sp, ph, r in SPARKS:
        u = (t * sp + ph) % 1.0
        ctx.set_source_rgba(1.0, 0.70 - 0.3 * u, 0.2, (1 - u) * 0.95)
        ctx.new_path()
        ctx.arc(fx + dx * (0.4 + u) + 26 * math.sin(t * 4 + ph * 9), fy - 120 - 620 * u, r * (1 - 0.6 * u), 0, math.tau)
        ctx.fill()


def draw_plank(ctx, t):
    x, y, w, h = 28, 500, W - 56, 520
    rrect(ctx, x + 8, y + 16, w, h, 34)
    ctx.set_source_rgba(0, 0, 0, 0.45)
    ctx.fill()
    rrect(ctx, x, y, w, h, 34)
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgb(0, 0.40, 0.24, 0.14)
    g.add_color_stop_rgb(1, 0.30, 0.17, 0.10)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.15, 0.08, 0.04)
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.save()
    rrect(ctx, x, y, w, h, 34)
    ctx.clip()
    ctx.set_line_width(4)
    for k in range(11):
        yy = y + 24 + k * 48
        ctx.set_source_rgba(0.14, 0.07, 0.03, 0.40)
        ctx.move_to(x, yy)
        ctx.curve_to(x + 300, yy + 16 * math.sin(k), x + 640, yy - 18 * math.cos(k * 2), x + w, yy + 6)
        ctx.stroke()
    g = cairo.RadialGradient(400, y + h + 60, 40, 400, y + h + 60, 620)     # warm light from the fire below
    g.add_color_stop_rgba(0, 1.0, 0.55, 0.15, 0.40 + 0.08 * math.sin(t * 12))
    g.add_color_stop_rgba(1, 1.0, 0.50, 0.12, 0)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()


def badge(ctx, n, x, y, col=GOLD, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.new_path()
    ctx.arc(0, 0, 33, 0, math.tau)
    fill_outline(ctx, col, 5)
    text(ctx, str(n), 0, 1, 42, INK)
    ctx.restore()


def pop_text(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def draw_scene(ctx, t):
    draw_bg(ctx, t)
    pop_text(ctx, "90% PICK WRONG!", 540, 190, 92, GOLD, 1 + 0.025 * math.sin(t * 5), 14)
    text(ctx, "MOVE 1 STICK TO FIX IT", 540, 282, 64, WHITE, stroke=INK, sw=12)

    rem = clamp(1.0 - t / END_T)
    rrect(ctx, 140, 350, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.16)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 350, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()

    draw_plank(ctx, t)
    won = t >= ANS_T
    trap = TRAP_T + 0.4 <= t < TRAP_BACK
    order = [k for k in STICKS if k not in ("9f", "8b")] + ["9f", "8b"]     # moving sticks stay on top
    for i, name in enumerate(order):
        glow = RED if name == "9f" and trap else GREEN if name == "8b" and t >= MOVE_T - 0.2 else None
        lit = ease_out_back(clamp((t - ANS_T - 0.03 * i) / 0.3)) if won else 0.0
        draw_stick(ctx, stick_pos(name, t), lit, t, glow, i)
    for name, n in TAGS.items():
        if t >= MOVE_T - 0.2 and (n != ANSWER or won):
            continue
        x0, y0, x1, y1 = stick_pos(name, t)
        dx, dy = TAG_OFF[n]
        if n == 4:
            dy += 34 * clamp((t - TRAP_T) / 0.4) * (t < TRAP_BACK)
        hop = 7 * abs(math.sin(t * 4.2 - n * 0.8)) if t < END_T else 0
        col = GREEN if t >= MOVE_T - 0.2 else RED if n == 4 and t >= TRAP_T else GOLD
        badge(ctx, n, (x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy - hop, col, 1 + 0.05 * math.sin(t * 6 + n))

    y = 1130                                                   # message line under the plank
    if t < END_T:
        text(ctx, "WHICH STICK? 1, 2, 3 OR 4", 540, y, 64, WHITE, stroke=INK, sw=12)
    elif t < MOVE_T - 0.1:
        pop_text(ctx, "STICK 4? 1 STICK LEFT OVER!", 540, y, 60, (1.0, 0.50, 0.44),
                 ease_out_back(clamp((t - TRAP_T - 0.35) / 0.3)))
    elif won:
        pop_text(ctx, "ANSWER: STICK 2!", 540, y, 86, (0.45, 1.0, 0.60), ease_out_back(clamp((t - ANS_T) / 0.35)), 14)
        pop_text(ctx, "DID YOU PICK 4? BE HONEST!", 540, y + 80, 48, GOLD,
                 ease_out_back(clamp((t - ANS_T - 0.8) / 0.3)), 10)


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        ctx.push_group()
        draw_scene(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(clamp((t - LOOP_T) / (DUR - LOOP_T - 0.04)))


def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    out = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            out[i:j] += sig[:j - i] * vol

    from beats import music_bed
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=55, breaks=[(END_T, TRAP_T + 0.5), (MOVE_T - 0.2, ANS_T)],
                  build=(4.0, END_T)), 0, 0.46)
    crackle = np.zeros(n)                                      # fire crackle under everything
    r = np.random.RandomState(5)
    for _ in range(int(DUR * 16)):
        i = r.randint(0, n - 900)
        crackle[i:i + 800] += r.uniform(-1, 1, 800) * np.exp(-np.arange(800) / 90) * r.uniform(0.04, 0.16)
    put(crackle, 0)
    for k in range(6):
        put(tone([980 if k < 4 else 1320], 0.09, 28, 0.24), k + 0.02)
    sw = noise(0.35, 25, 3)
    sw = sw * np.linspace(0, 1, len(sw)) * 0.30
    put(sw, TRAP_T)
    put(tone([220, 233], 0.5, 6, 0.34), TRAP_T + 0.45)         # wrong buzz
    put(tone([160, 240], 0.14, 18, 0.30), TRAP_BACK + 0.38)
    put(sw, MOVE_T)
    put(tone([180, 270], 0.14, 18, 0.34), ANS_T - 0.06)
    fl = noise(0.7, 6, 9)
    put(fl * np.exp(-np.arange(len(fl)) / SR * 5) * 0.28, ANS_T)     # matches flare
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.55, 6, 0.30), ANS_T + j * 0.06)
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for name, t in (("p00_hook", 0.0), ("p01_trap", 7.2), ("p02_move", 8.9), ("p03_ans", 11.0)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 1.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Move 1 Matchstick: 8 - 3 = 9! 90% Fail #shorts\n\n"
            "DESCRIPTION:\n"
            "Move just 1 matchstick to make 8 - 3 = 9 true!\n"
            "Only 1 stick works — comment 1, 2, 3 or 4 before the reveal!\n\n"
            "#shorts #puzzle #matchstickpuzzle #brainteaser #riddle #mathpuzzle\n\n"
            "TAGS: matchstick puzzle, move 1 stick, 8 - 3 = 9, math riddle, brain teaser, iq test shorts, 90 percent fail, brainblitz\n\n"
            "PINNED COMMENT: Did you spot Stick 2 turning 8 into 6 and - into +? Comment 1, 2, 3 or 4!\n"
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
