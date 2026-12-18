"""Brain Blitz cups_five_01 - "ONLY 1% CAN TRACK IT! WHERE IS THE BUNNY?" (13.2s, English-only, 5-hat shell game).

New world: a magician's theatre stage. Red velvet curtains, gold fringe, two sweeping spotlights, a star-cloth
table. Five identical purple top hats sit brim-down on the table, a white bunny hides under the middle hat.
The hats swap 18 times and the shuffle speeds up (0.60 s -> 0.24 s per move, double swaps at the end).
The answer is computed from SWAPS (no hand-picked number), printed at render time.

Timeline:
  0.0 - 0.9    hat 3 is up, bunny visible (motion from frame 0), the hat drops
  1.0 - 7.5    18 shuffle moves, "FASTER!" pops when the speed goes up
  7.5 - 10.4   "PICK 1, 2, 3, 4 OR 5!" + 3-2-1 countdown, slot numbers pulse
 10.4 - 12.6   the right hat lifts, bunny hops, "ANSWER: N!" + "1, 2, 3, 4 OR 5?"
 12.6 - 13.2   fade to frame 0 (loop)

Usage:  python games/cups_five_01.py [--preview]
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
from lanes import INK, clamp, ease, ease_out_back, rrect, text  # noqa: E402
from shade import box, darker, form, lighter, line, orb, soft, tube  # noqa: E402

NAME = "cups_five_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.2
BEAT_NO = 67
STYLE = "phonk"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.26, 0.26), (0.20, 0.86, 0.46)
HAT, BAND = (0.30, 0.16, 0.50), (0.86, 0.14, 0.22)
SLOT_X = [160, 350, 540, 730, 920]
TABLE_Y = 1080                                  # hat brims rest here
START_SLOT = 2                                  # bunny starts under hat 3
DROP_T, SHUF_T, ANS_T, LOOP_T = 0.9, 1.0, 10.4, 12.6
MOVES = [
    (0.60, [(2, 3)]), (0.55, [(1, 3)]), (0.52, [(0, 4)]), (0.48, [(2, 4)]), (0.45, [(1, 2)]), (0.42, [(3, 4)]),
    (0.38, [(0, 1), (3, 4)]), (0.36, [(2, 4)]), (0.34, [(1, 3)]), (0.32, [(0, 2), (3, 4)]), (0.30, [(1, 4)]),
    (0.28, [(2, 3)]), (0.27, [(0, 1), (2, 4)]), (0.26, [(3, 4)]), (0.25, [(1, 2)]), (0.25, [(0, 3)]),
    (0.24, [(2, 4), (0, 1)]), (0.24, [(3, 4)]),
]
SWAPS = []
_t = SHUF_T
for d, pairs in MOVES:
    SWAPS.append((_t, _t + d, pairs))
    _t += d
SHUF_END = _t
FASTER_AT = [SWAPS[6][0], SWAPS[12][0]]


def final_order():
    order = list(range(5))                     # order[slot] = hat id
    for _, _, pairs in SWAPS:
        for a, b in pairs:
            order[a], order[b] = order[b], order[a]
    return order


BALL_HAT = START_SLOT                           # hat ids start equal to their slot
ANS_SLOT = final_order().index(BALL_HAT)
ANSWER = ANS_SLOT + 1

SPARK = [(random.Random(k).uniform(60, 1020), random.Random(k + 20).uniform(380, 1000), random.Random(k + 40).uniform(0, 6.3))
         for k in range(36)]
CONF = [(random.Random(k).uniform(-600, 600), random.Random(k + 50).uniform(-900, -250),
         random.Random(k + 9).choice((GOLD, RED, GREEN, (0.3, 0.7, 1), (1, 0.5, 0.8)))) for k in range(80)]


def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def hat_positions(t):
    """Position (x, y) of every hat id at time t, plus the slot order."""
    order = list(range(5))
    pos = {h: (SLOT_X[s], TABLE_Y) for s, h in enumerate(order)}
    for t0, t1, pairs in SWAPS:
        if t >= t1:
            for a, b in pairs:
                order[a], order[b] = order[b], order[a]
            pos = {h: (SLOT_X[s], TABLE_Y) for s, h in enumerate(order)}
            continue
        if t > t0:
            u = ease((t - t0) / (t1 - t0))
            for a, b in pairs:
                ha, hb = order[a], order[b]
                xa, xb = SLOT_X[a], SLOT_X[b]
                arc = math.sin(u * math.pi)
                span = abs(xb - xa) / 190
                pos[ha] = (xa + (xb - xa) * u, TABLE_Y - arc * (60 + 30 * span))   # goes over the back
                pos[hb] = (xb + (xa - xb) * u, TABLE_Y + arc * 26)                 # comes round the front
        break
    return pos, order


# ---------------------------------------------------------------- stage
def stage(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.18, 0.03, 0.08)
    g.add_color_stop_rgb(0.55, 0.34, 0.06, 0.12)
    g.add_color_stop_rgb(1, 0.10, 0.02, 0.05)
    ctx.set_source(g)
    ctx.paint()
    soft(ctx, 540, 900, 520, 420, (1, 0.75, 0.45), 0.35)
    # back wall stars
    for k in range(14):
        x, y = 100 + (k * 173) % 900, 420 + (k * 97) % 420
        a = 0.35 + 0.35 * math.sin(t * 3 + k)
        soft(ctx, x, y, 10, 10, GOLD, a)
    # floor boards
    g = cairo.LinearGradient(0, 1180, 0, H)
    g.add_color_stop_rgb(0, 0.52, 0.30, 0.16)
    g.add_color_stop_rgb(1, 0.22, 0.11, 0.06)
    ctx.set_source(g)
    ctx.rectangle(0, 1180, W, H - 1180)
    ctx.fill()
    for k in range(-8, 9):
        ctx.move_to(540 + k * 40, 1180)
        ctx.line_to(540 + k * 170, H)
        ctx.set_source_rgba(0.15, 0.07, 0.03, 0.5)
        ctx.set_line_width(3)
        ctx.stroke()
    # spotlight cones sweeping
    for side in (-1, 1):
        sx = 540 + side * 560
        ang = math.pi / 2 + side * (0.55 + 0.18 * math.sin(t * 1.4 + (0 if side < 0 else 1.7)))
        ctx.save()
        ctx.move_to(sx, 330)
        for a in (ang - 0.16, ang + 0.16):
            ctx.line_to(sx + 1400 * math.cos(a), 330 + 1400 * math.sin(a))
        ctx.close_path()
        gg = cairo.RadialGradient(sx, 330, 10, sx, 330, 1300)
        gg.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.30)
        gg.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.0)
        ctx.set_source(gg)
        ctx.fill()
        ctx.restore()
    # curtains
    for side in (-1, 1):
        x0 = 0 if side < 0 else W
        for k in range(5):
            x = x0 - side * (k * 34)
            sway = 6 * math.sin(t * 1.3 + k)
            pts = [(x, 330), (x - side * 40, 330), (x - side * (30 + k * 6) + sway, 1000), (x - side * (60 + k * 10), 1200),
                   (x + sway, 1200)]
            form(ctx, pts, (0.62 - 0.05 * (k % 2), 0.06, 0.12), edge=1.5, k=0.12)
    # valance with gold fringe
    for k in range(9):
        x = k * 120
        form(ctx, [(x - 6, 320), (x + 126, 320), (x + 126, 380), (x + 60, 420), (x - 6, 380)], (0.70, 0.08, 0.14),
             edge=1.5, k=0.12)
        for j in range(8):
            fx = x + 4 + j * 15
            fy = 380 + 40 * (1 - abs(j - 3.5) / 3.5)
            line(ctx, [(fx, fy - 6), (fx, fy + 14)], 4, GOLD)
    for k in range(9):                                          # audience heads (under the Shorts UI, decoration)
        x = 60 + k * 120 + (30 if k % 2 else 0)
        y = 1800 + (40 if k % 2 else 0) + 4 * math.sin(t * 3 + k)
        orb(ctx, x, y, 48, 54, (0.08, 0.03, 0.05), edge=0, shine=0.1)
        orb(ctx, x, y + 120, 90, 80, (0.08, 0.03, 0.05), edge=0, shine=0.1)
    for x, y, ph in SPARK:                                      # floating magic sparkles
        a = 0.5 + 0.5 * math.sin(t * 4 + ph)
        yy = y - 30 * ((t * 0.3 + ph) % 1)
        soft(ctx, x, yy, 9, 9, (1, 0.95, 0.7), 0.7 * a)


def table(ctx, t):
    box(ctx, 30, TABLE_Y - 8, 1020, 26, 10, (0.36, 0.12, 0.52), edge=2)
    box(ctx, 50, TABLE_Y + 14, 980, 150, 16, (0.24, 0.08, 0.36), edge=2)
    for k in range(12):                                         # little stars on the cloth
        x = 90 + k * 82
        y = TABLE_Y + 60 + 30 * (k % 2)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(t * 0.8 + k)
        ctx.move_to(0, -9)
        for j in range(1, 10):
            r = 9 if j % 2 == 0 else 4
            a = -math.pi / 2 + j * math.pi / 5
            ctx.line_to(r * math.cos(a), r * math.sin(a))
        ctx.close_path()
        ctx.set_source_rgba(*GOLD, 0.7)
        ctx.fill()
        ctx.restore()
    for k in range(40):                                         # fringe
        x = 54 + k * 24.5
        line(ctx, [(x, TABLE_Y + 164), (x, TABLE_Y + 186)], 6, GOLD)


def slot_numbers(ctx, t):
    for s, x in enumerate(SLOT_X):
        win = t >= ANS_T and s == ANS_SLOT
        pick = SHUF_END <= t < ANS_T
        sc = 1 + (0.10 * abs(math.sin(t * 5 + s * 0.6)) if pick else 0)
        if win:
            sc = 1 + 0.15 * ease_out_back(clamp((t - ANS_T) / 0.3))
        ctx.save()
        ctx.translate(x, TABLE_Y + 100)
        ctx.scale(sc, sc)
        orb(ctx, 0, 0, 42, 42, GREEN if win else GOLD, edge=3)
        text(ctx, str(s + 1), 0, 2, 58, INK)
        ctx.restore()


def bunny(ctx, x, y, t, hop=0.0):
    y = y - hop
    soft(ctx, x, y + 4, 60, 10, (0, 0, 0), 0.4)
    orb(ctx, x, y - 42, 50, 44, (0.97, 0.97, 1.0), edge=2.5)              # body
    for s in (-1, 1):                                                       # ears
        wig = 0.12 * math.sin(t * 7 + s)
        ctx.save()
        ctx.translate(x + s * 16, y - 108)
        ctx.rotate(s * 0.18 + wig)
        orb(ctx, 0, -40, 15, 44, (0.97, 0.97, 1.0), edge=2.5)
        orb(ctx, 0, -38, 7, 32, (1.0, 0.62, 0.72), edge=0, shine=0.2)
        ctx.restore()
    orb(ctx, x, y - 100, 40, 34, (0.98, 0.98, 1.0), edge=2.5)             # head
    for s in (-1, 1):
        orb(ctx, x + s * 15, y - 106, 7, 9, INK, edge=0, shine=0.6)
        orb(ctx, x + s * 13, y - 109, 2.5, 2.5, WHITE, edge=0, shine=0)
        soft(ctx, x + s * 26, y - 92, 10, 6, (1, 0.5, 0.6), 0.7)
    orb(ctx, x, y - 94, 6, 4.5, (1.0, 0.45, 0.6), edge=0, shine=0.3)
    for s in (-1, 1):
        orb(ctx, x + s * 26, y - 6, 18, 10, WHITE, edge=2)


def top_hat(ctx, x, y, lift=0.0, glow=False, rot=0.0):
    """Top hat sitting brim-down: brim at y, crown rising above."""
    ctx.save()
    ctx.translate(x, y - lift)
    ctx.rotate(rot)
    if glow:
        soft(ctx, 0, -80, 150, 150, GREEN, 0.6)
    soft(ctx, 0, 6, 90, 14, (0, 0, 0), 0.35 * (1 - clamp(lift / 120)))
    form(ctx, [(-62, -168), (62, -168), (58, -14), (-58, -14)], HAT,
         [(-30, -120, 22, 60, lighter(HAT, 0.5), 0.5)], edge=2.5, k=0.0)
    orb(ctx, 0, -168, 62, 15, lighter(HAT, 0.15), edge=2.5)
    form(ctx, [(-60, -58), (60, -58), (59, -28), (-59, -28)], BAND, edge=2, k=0.0)
    orb(ctx, 32, -43, 10, 12, GOLD, edge=1.5)
    orb(ctx, 0, -10, 92, 16, darker(HAT, 0.2), edge=2.5)
    ctx.restore()


def draw_scene(ctx, t):
    stage(ctx, t)
    table(ctx, t)
    pos, order = hat_positions(t)

    # bunny: visible at the start under the lifted hat, and at the reveal
    if t < DROP_T:
        bunny(ctx, SLOT_X[START_SLOT], TABLE_Y - 2, t)
    elif t >= ANS_T:
        q = t - ANS_T - 0.25
        hop = 70 * abs(math.sin(q * 2.6 * math.pi / 2)) if q > 0 else 0
        bunny(ctx, SLOT_X[ANS_SLOT], TABLE_Y - 2, t, hop)

    for h in sorted(range(5), key=lambda h: pos[h][1]):          # back first, front last
        x, y = pos[h]
        lift, rot, glow = 0.0, 0.0, False
        if h == BALL_HAT and t < DROP_T:
            lift = 220 * (1 - ease(clamp((t - 0.30) / (DROP_T - 0.30))))
            rot = 0.12 * (1 - ease(clamp((t - 0.30) / (DROP_T - 0.30))))
        if h == BALL_HAT and t >= ANS_T:
            lift = 250 * ease_out_back(clamp((t - ANS_T) / 0.35))
            rot = 0.15 * ease(clamp((t - ANS_T) / 0.35))
            glow = True
        top_hat(ctx, x, y, lift, glow, rot)
    slot_numbers(ctx, t)

    # header
    soft(ctx, 540, 190, 640, 180, (0.08, 0.0, 0.04), 0.6)
    pop(ctx, "ONLY 1% CAN TRACK IT!", 540, 158, 100, GOLD, 1 + 0.03 * math.sin(t * 6), 14)
    text(ctx, "WHERE IS THE BUNNY?", 540, 262, 66, WHITE, stroke=INK, sw=11)

    # mid messages (above the hats, y 480 - 640)
    if t < SHUF_T + 0.3:
        pop(ctx, "WATCH THE BUNNY HAT!", 540, 560, 70, WHITE, 1 + 0.04 * math.sin(t * 8), 11)
    for k, at in enumerate(FASTER_AT):
        if at <= t < at + 0.9:
            u = ease_out_back(clamp((t - at) / 0.2))
            pop(ctx, "FASTER!" if k == 0 else "MAX SPEED!", 540, 560, 96, (1, 0.5, 0.35), u * (1 + 0.05 * math.sin(t * 20)), 14)
    if SHUF_END <= t < ANS_T:
        u = ease_out_back(clamp((t - SHUF_END) / 0.3))
        pop(ctx, "PICK 1, 2, 3, 4 OR 5!", 540, 520, 82, WHITE, u, 13)
        left = ANS_T - t
        if left <= 3:
            n = int(math.ceil(left))
            pop(ctx, str(n), 540, 660, 120, GOLD, 1 + 0.25 * (left % 1), 14)
        rem = clamp((ANS_T - t) / (ANS_T - SHUF_END))
        rrect(ctx, 140, 316, 800, 26, 13)
        ctx.set_source_rgba(1, 1, 1, 0.25)
        ctx.fill()
        rrect(ctx, 140, 316, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()
    if t >= ANS_T:
        u = ease_out_back(clamp((t - ANS_T) / 0.3))
        soft(ctx, 540, 560, 520, 130, (0.1, 0, 0.05), 0.6 * min(1, u))
        pop(ctx, f"ANSWER: {ANSWER}!", 540, 500, 124, (0.45, 1.0, 0.60), u, 16)
        pop(ctx, "DID YOU KEEP UP? 1, 2, 3, 4 OR 5?", 540, 610, 54, WHITE,
            ease_out_back(clamp((t - ANS_T - 0.3) / 0.3)), 11)
        for k, (vx, vy, c) in enumerate(CONF):
            q = t - ANS_T
            ctx.save()
            ctx.translate(SLOT_X[ANS_SLOT] + vx * q * (1 - 0.2 * q), 900 + vy * q + 620 * q * q)
            ctx.rotate(q * 7 + k)
            ctx.scale(1, max(0.15, abs(math.cos(q * 9 + k))))
            ctx.rectangle(-11, -7, 22, 14)
            ctx.set_source_rgba(*c, clamp((1.8 - q) / 0.5))
            ctx.fill()
            ctx.restore()


_FIRST = []


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_scene(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=67, breaks=[(ANS_T - 0.25, ANS_T + 0.15)],
                  build=(SHUF_T, SHUF_END)), 0, 0.46)
    put(tone([1318.5, 1568.0], 0.4, 6, 0.28), 0.05)              # magic twinkle on the reveal of the bunny
    put(noise(0.25, 4, 2) * np.linspace(1, 0, int(SR * 0.25)), DROP_T - 0.1, 0.3)
    for k, (t0, _, pairs) in enumerate(SWAPS):                   # whoosh per move, rising pitch
        d = int(SR * 0.16)
        put(noise(0.16, 6, 100 + k)[:d] * np.sin(np.linspace(0, math.pi, d)), t0, 0.22)
        put(tone([700 + 30 * k], 0.07, 30, 0.16), t0)
    for at in FASTER_AT:
        put(tone([660, 990], 0.25, 8, 0.3), at)
    for k in range(3):
        put(tone([980], 0.09, 28, 0.26), ANS_T - 3 + k + 0.02)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.6, 6, 0.30), ANS_T + j * 0.07)
    put(noise(0.7, 3, 8) * np.linspace(1, 0, int(SR * 0.7)) ** 2, ANS_T - 0.1, 0.3)
    ln._lane_finish(out, path)


def main():
    print(f"bunny starts under {START_SLOT + 1}, ends under {ANSWER}; shuffle {SHUF_T:.2f}-{SHUF_END:.2f}s, "
          f"{len(SWAPS)} moves")
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for nm, t in (("p00_hook", 0.0), ("p01_swap", 1.3), ("p02_fast", 6.5), ("p03_pick", 8.5), ("p04_ans", 11.3),
                  ("p05_loop", 13.0)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, nm + ".png"))
    draw_frame(ctx, 0.15)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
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
