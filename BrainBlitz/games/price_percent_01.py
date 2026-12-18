"""Brain Blitz price_percent_01 - "+10% THEN -10%: NEW PRICE?" (13.5s, English-only, percentage trap).

New world: a snowy winter jacket shop window at night. A price tag swings on the jacket, a parrot on the awning
watches, and two rubber stamps slam onto the glass: +10% then -10%.
  Question: a $100 jacket goes UP 10%, then DOWN 10%. New price?
  Choices: 1) $100   2) $99   3) $101   4) $90
  TRAP 1 ($100): "+10 -10 = 0".   ANSWER 2 ($99): 10% of 110 is 11, 110 - 11 = 99.

Timeline:
  0.0 - 0.5    tag swings, snow falls, price $100 (motion from frame 0)
  0.5 - 1.1    +10% stamp, price rolls to $110
  1.3 - 1.9    -10% stamp, price shows $???
  0.0 - 7.0    countdown bar, 4 choices live in the eye-zone
  7.0 - 8.3    trap: "$100? WRONG!" red cross on choice 1
  8.3 - 10.9   working: 100 + 10% = 110 -> 10% of 110 = 11 -> 110 - 11 = 99, choice 2 turns green
 10.9 - 12.9   "ANSWER: $99!" + "WHAT DID YOU PICK? 1, 2, 3 OR 4?", parrot dances, confetti
 12.9 - 13.5   fade to frame 0

Usage:  python games/price_percent_01.py [--preview]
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

NAME = "price_percent_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 13.5
BEAT_NO = 61
STYLE = "chiptune"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.26, 0.26), (0.20, 0.86, 0.46)
UP_T, DOWN_T, END_T, TRAP_T, WORK_T, ANS_T, LOOP_T = 0.5, 1.3, 7.0, 7.0, 8.3, 10.9, 12.9
STEPS = [(WORK_T, "100 + 10% = 110"), (WORK_T + 0.9, "10% OF 110 = 11"), (WORK_T + 1.8, "110 - 11 = 99")]
CHOICES = [("1", "$100"), ("2", "$99"), ("3", "$101"), ("4", "$90")]
JACKET = (0.86, 0.22, 0.24)
SNOW = [(random.Random(k).uniform(0, W), random.Random(k + 40).uniform(0, H), random.Random(k + 80).uniform(2, 6),
         random.Random(k + 120).uniform(40, 110)) for k in range(90)]
CONF = [(random.Random(k).uniform(-620, 620), random.Random(k + 50).uniform(-900, -250),
         random.Random(k + 9).choice((GOLD, RED, GREEN, (0.3, 0.7, 1), (1, 0.5, 0.8)))) for k in range(90)]


def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


# ---------------------------------------------------------------- shop window (y 380 - 950)
def street(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.05, 0.08, 0.20)
    g.add_color_stop_rgb(0.5, 0.10, 0.12, 0.28)
    g.add_color_stop_rgb(1, 0.04, 0.05, 0.12)
    ctx.set_source(g)
    ctx.paint()
    # brick shop front
    box(ctx, 40, 370, 1000, 610, 18, (0.46, 0.22, 0.20), edge=3)
    rnd = random.Random(3)
    for r in range(25):
        for c in range(-1, 12):
            x, y = 44 + c * 92 + (46 if r % 2 else 0), 376 + r * 24
            if x < 44 or x + 86 > 1036 or y + 20 > 976:
                continue
            u = rnd.uniform(-0.04, 0.04)
            box(ctx, x, y, 86, 20, 4, (0.56 + u, 0.27 + u, 0.22 + u), edge=0)
    # window
    box(ctx, 120, 470, 840, 470, 14, (0.30, 0.20, 0.14), edge=3)
    g = cairo.LinearGradient(0, 490, 0, 920)
    g.add_color_stop_rgb(0, 1.0, 0.92, 0.70)
    g.add_color_stop_rgb(1, 0.96, 0.70, 0.42)
    rrect(ctx, 140, 490, 800, 430, 8)
    ctx.set_source(g)
    ctx.fill()
    soft(ctx, 540, 700, 420, 260, (1, 1, 0.85), 0.55)
    # shelf with shoes and a hat
    box(ctx, 160, 860, 760, 20, 6, (0.56, 0.36, 0.22))
    for x, c in ((210, (0.25, 0.45, 0.80)), (290, (0.25, 0.45, 0.80)), (790, (0.95, 0.80, 0.30)), (870, (0.95, 0.80, 0.30))):
        form(ctx, [(x - 34, 860), (x - 32, 830), (x - 6, 826), (x + 12, 836), (x + 34, 846), (x + 36, 860)], c, edge=2)
        box(ctx, x - 36, 852, 72, 8, 3, WHITE, edge=1)
    # mannequin + jacket
    tube(ctx, [(540, 860), (540, 790)], 14, (0.70, 0.62, 0.52))
    orb(ctx, 540, 862, 60, 10, (0.50, 0.42, 0.34), edge=1.5)
    orb(ctx, 540, 556, 38, 44, (0.92, 0.86, 0.78), edge=2)
    tube(ctx, [(540, 596), (540, 616)], 24, (0.92, 0.86, 0.78))
    form(ctx, [(470, 630), (540, 612), (610, 630), (650, 700), (630, 800), (450, 800), (430, 700)], JACKET,
         [(500, 680, 40, 70, (1, 0.7, 0.7), 0.45), (600, 760, 50, 60, (0.3, 0, 0.05), 0.35)])
    for s in (-1, 1):
        tube(ctx, [(540 + s * 92, 640), (540 + s * 118, 720), (540 + s * 112, 790)], 46, JACKET)
        box(ctx, 540 + s * 112 - 24, 784, 48, 16, 6, WHITE, edge=1.5)
    line(ctx, [(540, 616), (540, 800)], 4, darker(JACKET, 0.5))
    for y in (650, 690, 730, 770):
        orb(ctx, 554, y, 6, 6, GOLD, edge=1)
    form(ctx, [(500, 612), (540, 634), (580, 612), (590, 600), (540, 612), (490, 600)], WHITE, edge=1.5)
    # awning with stripes and lights
    for k in range(10):
        x = 60 + k * 96
        col = (0.92, 0.20, 0.24) if k % 2 == 0 else (0.98, 0.96, 0.92)
        form(ctx, [(x, 400), (x + 96, 400), (x + 96, 454), (x + 48, 470), (x, 454)], col, edge=1.5, k=0.05)
    box(ctx, 50, 388, 980, 20, 6, (0.30, 0.20, 0.14))
    text(ctx, "WINTER SALE", 540, 438, 44, WHITE, stroke=INK, sw=8)


def lights(ctx, t):
    for k in range(18):
        x = 70 + k * 55
        y = 476 + 10 * math.sin(k * 0.9)
        c = [(1, 0.3, 0.3), (0.3, 1, 0.4), (1, 0.85, 0.2), (0.4, 0.7, 1)][k % 4]
        on = 0.55 + 0.45 * math.sin(t * 4 + k * 1.3)
        soft(ctx, x, y, 20, 20, c, 0.6 * on)
        orb(ctx, x, y, 6, 8, lighter(c, 0.3 * on), edge=1)


def parrot(ctx, t, joy):
    bob = 4 * math.sin(t * 3) + joy * 14 * abs(math.sin(t * 9))
    ctx.save()
    ctx.translate(996, 352 - bob)
    ctx.scale(0.72, 0.72)
    ctx.rotate(0.08 * math.sin(t * 2) + joy * 0.2 * math.sin(t * 9))
    tube(ctx, [(10, 30), (22, 80), (18, 110)], 14, (0.20, 0.45, 0.90))       # tail
    orb(ctx, 0, 0, 36, 44, (0.22, 0.75, 0.32), edge=2)
    orb(ctx, 10, 10, 18, 26, (0.16, 0.56, 0.26), rot=0.4, edge=1.5)            # wing
    orb(ctx, -4, -46, 28, 26, (0.96, 0.30, 0.26), edge=2)
    form(ctx, [(-30, -52), (-50, -40), (-44, -26), (-26, -36)], (1, 0.82, 0.24), edge=1.5, k=0.1)   # beak
    orb(ctx, -12, -54, 9, 9, WHITE, edge=1, shine=0)
    orb(ctx, -14, -54, 5, 5.5, INK, edge=0, shine=0.4)
    for s in (-10, 8):
        line(ctx, [(s, 40), (s - 4, 52)], 5, (0.95, 0.70, 0.30))
    ctx.restore()


def tag(ctx, t):
    """The swinging price tag: the number rolls 100 -> 110 -> ???"""
    sw = 0.10 * math.sin(t * 2.6) + 0.10 * math.exp(-3 * max(0, t - UP_T)) * math.sin(14 * (t - UP_T)) * (t > UP_T)
    ctx.save()
    ctx.translate(700, 640)
    ctx.rotate(sw)
    line(ctx, [(0, 0), (0, 40)], 3, (0.25, 0.20, 0.15))
    form(ctx, [(-120, 40), (120, 40), (150, 110), (120, 200), (-120, 200), (-150, 110)], (1.0, 0.96, 0.84), edge=3, k=0.04)
    orb(ctx, 0, 60, 9, 9, (0.6, 0.5, 0.4), edge=1.5)
    if t < UP_T + 0.25:
        val, col = "$100", INK
    elif t < DOWN_T + 0.25:
        u = clamp((t - UP_T - 0.25) / 0.35)
        val, col = f"${int(100 + 10 * ease(u))}", (0.10, 0.50, 0.20)
    elif t < ANS_T:
        val, col = "$???", RED
    else:
        val, col = "$99", (0.10, 0.50, 0.20)
    text(ctx, val, 0, 135, 92, col)
    ctx.restore()


def stamp(ctx, t, at, s, x, y, col):
    if t < at:
        return
    u = clamp((t - at) / 0.18)
    sc = 2.2 - 1.2 * ease(u)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.18 if s[0] == "+" else 0.16)
    ctx.scale(sc, sc)
    rrect(ctx, -110, -52, 220, 104, 16)
    ctx.set_source_rgba(*col, 0.88 * u)
    ctx.fill()
    rrect(ctx, -98, -40, 196, 80, 10)
    ctx.set_source_rgba(1, 1, 1, 0.9 * u)
    ctx.set_line_width(5)
    ctx.stroke()
    text(ctx, s, 0, 2, 70, WHITE, stroke=INK, sw=6, alpha=u)
    ctx.restore()
    if u >= 1 and t - at < 0.45:                               # impact ring
        q = (t - at - 0.18) / 0.27
        ctx.arc(x, y, 120 + 90 * q, 0, math.tau)
        ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - q))
        ctx.set_line_width(6)
        ctx.stroke()


def choice(ctx, k, t):
    num, val = CHOICES[k]
    x, y = 120 + (k % 2) * 440, 1190 + (k // 2) * 150
    wrong = k == 0 and t >= TRAP_T + 0.2
    right = k == 1 and t >= STEPS[2][0]
    bump = 1 + 0.04 * math.sin(t * 4 + k * 1.6) * (t < END_T)
    if right:
        bump = 1 + 0.10 * ease_out_back(clamp((t - STEPS[2][0]) / 0.3)) * (1 + 0.3 * math.sin(t * 8))
    fill = (0.12, 0.40, 0.22) if right else (0.40, 0.10, 0.12) if wrong else (0.14, 0.18, 0.34)
    ctx.save()
    ctx.translate(x + 200, y + 60)
    ctx.scale(bump, bump)
    rrect(ctx, -200, -60, 400, 120, 26)
    ctx.set_source_rgb(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*(GREEN if right else RED if wrong else (0.55, 0.62, 0.90)))
    ctx.set_line_width(6)
    ctx.stroke()
    orb(ctx, -140, 0, 40, 40, GOLD if not wrong else (0.6, 0.6, 0.6), edge=3)
    text(ctx, num, -140, 2, 56, INK)
    text(ctx, val, 40, 2, 84, WHITE, stroke=INK, sw=8)
    ctx.restore()
    if wrong:                                                  # red cross on the trap
        u = clamp((t - TRAP_T - 0.2) / 0.25)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for a, b in (((x + 60, y + 14), (x + 340, y + 106)), ((x + 340, y + 14), (x + 60, y + 106))):
            ctx.move_to(*a)
            ctx.line_to(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            ctx.set_source_rgba(*RED, 0.95)
            ctx.set_line_width(16)
            ctx.stroke()


def draw_scene(ctx, t):
    street(ctx, t)
    lights(ctx, t)
    tag(ctx, t)
    stamp(ctx, t, UP_T, "+10%", 300, 560, (0.12, 0.62, 0.30))
    stamp(ctx, t, DOWN_T, "-10%", 300, 760, (0.86, 0.18, 0.22))
    parrot(ctx, t, 1.0 if t >= ANS_T else 0.0)
    for x, y, r, sp in SNOW:                                   # snow over everything outside
        yy = (y + t * sp) % (H + 40) - 20
        xx = x + 18 * math.sin(t * 1.2 + y)
        soft(ctx, xx, yy, r * 1.6, r * 1.6, (1, 1, 1), 0.55)
        orb(ctx, xx, yy, r * 0.6, r * 0.6, WHITE, edge=0, shine=0)
    # snow bank along the bottom of the shop
    form(ctx, [(0, 1000), (120, 975), (300, 990), (520, 970), (760, 992), (960, 972), (1080, 990), (1080, 1030), (0, 1030)],
         (0.92, 0.95, 1.0), edge=0, k=0.12)

    # question strip in the eye-zone
    rrect(ctx, 60, 1040, 960, 120, 26)
    ctx.set_source_rgba(0.02, 0.03, 0.10, 0.88)
    ctx.fill()
    if t < WORK_T:
        text(ctx, "$100  +10%  -10%  =  ?", 540, 1100, 72, WHITE, stroke=INK, sw=8)
    else:
        cur = [s for at, s in STEPS if t >= at][-1]
        at = [a for a, s in STEPS if t >= a][-1]
        last = cur == STEPS[2][1]
        pop(ctx, cur, 540, 1100, 76, GREEN if last else GOLD, ease_out_back(clamp((t - at) / 0.25)), 9)
    for k in range(4):
        choice(ctx, k, t)

    # header + timer
    soft(ctx, 540, 190, 640, 180, (0, 0.03, 0.12), 0.5)
    pop(ctx, "90% SAY $100!", 540, 160, 118, GOLD, 1 + 0.025 * math.sin(t * 5), 15)
    text(ctx, "+10% THEN -10%. NEW PRICE?", 540, 262, 60, WHITE, stroke=INK, sw=11)
    rem = clamp(1 - t / END_T)
    rrect(ctx, 140, 316, 800, 26, 13)
    ctx.set_source_rgba(1, 1, 1, 0.22)
    ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 316, max(26, 800 * rem), 26, 13)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()

    if TRAP_T <= t < WORK_T:
        u = ease_out_back(clamp((t - TRAP_T) / 0.25))
        soft(ctx, 540, 700, 520, 160, (0, 0, 0.05), 0.65 * min(1, u))
        pop(ctx, "$100? WRONG!", 540, 680, 130, (1.0, 0.45, 0.40), u, 18)
        pop(ctx, "THE 2ND 10% IS OF $110", 540, 790, 64, WHITE, u, 12)
    if t >= ANS_T:
        u = ease_out_back(clamp((t - ANS_T) / 0.3))
        soft(ctx, 540, 720, 540, 170, (0, 0, 0.05), 0.65 * min(1, u))
        pop(ctx, "ANSWER: 2) $99!", 540, 680, 116, (0.45, 1.0, 0.60), u, 16)
        pop(ctx, "WHAT DID YOU PICK? 1, 2, 3 OR 4?", 540, 790, 58, WHITE,
            ease_out_back(clamp((t - ANS_T - 0.25) / 0.3)), 11)
        for k, (vx, vy, c) in enumerate(CONF):
            q = t - ANS_T
            ctx.save()
            ctx.translate(700 + vx * q * (1 - 0.2 * q), 640 + vy * q + 620 * q * q)
            ctx.rotate(q * 7 + k)
            ctx.scale(1, max(0.15, abs(math.cos(q * 9 + k))))
            ctx.rectangle(-11, -7, 22, 14)
            ctx.set_source_rgba(*c, clamp((2.0 - q) / 0.5))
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
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=61, breaks=[(END_T, WORK_T)], build=(4.5, END_T)), 0, 0.44)
    for k in range(7):
        put(tone([980 if k < 4 else 1320], 0.09, 28, 0.24), k + 0.02)

    def thud(at, f):
        d = int(SR * 0.3)
        tt = np.arange(d) / SR
        put(np.sin(2 * np.pi * f * tt * (1 - 0.5 * tt)) * np.exp(-tt * 14) + 0.4 * noise(0.3, 2, int(at * 10))[:d] *
            np.exp(-tt * 30), at, 0.8)
    thud(UP_T + 0.15, 120)
    put(tone([880, 1320], 0.2, 12, 0.3), UP_T + 0.3)
    thud(DOWN_T + 0.15, 100)
    put(tone([660, 440], 0.25, 10, 0.3), DOWN_T + 0.3)
    put(tone([220, 233], 0.5, 6, 0.36), TRAP_T + 0.2)
    for at, _ in STEPS:
        put(tone([880, 1320], 0.18, 12, 0.32), at)
    for j, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
        put(tone([f], 0.6, 6, 0.30), ANS_T + j * 0.07)
    put(noise(0.7, 3, 8) * np.linspace(1, 0, int(SR * 0.7)) ** 2, ANS_T - 0.1, 0.35)
    ln._lane_finish(out, path)


def main():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for nm, t in (("p00_hook", 0.0), ("p01_up", 0.9), ("p02_q", 3.0), ("p03_trap", 7.6), ("p04_work", 9.9),
                  ("p05_ans", 11.8)):
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, nm + ".png"))
    draw_frame(ctx, 3.0)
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
