"""Brain Blitz scale_01 - "WHICH IS THE HEAVIEST?" balance-scale logic puzzle (new format: scales).

Four cute animals: 1 PANDA (biggest), 2 CAT, 3 BUNNY (smallest), 4 PUPPY. Three balance scales:
  Scale A: PANDA (left)  vs CAT (right)    -> left side down   => PANDA > CAT
  Scale B: PUPPY (left)  vs PANDA (right)  -> right side down  => PANDA > PUPPY
  Scale C: PANDA (left)  vs BUNNY (right)  -> right side down  => BUNNY > PANDA
So BUNNY > PANDA > CAT and PUPPY  -> heaviest = 3 BUNNY (answer).
Trap: the panda is the biggest AND wins two scales, so most people pick 1.

Timeline: 0-7 countdown | 7-15.5 scales checked one by one, then the choice row is stamped |
          15.5-20.5 answer | 20.5-25 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/scale_01.py            -> output/scale_01/scale_01.mp4
        python games/scale_01.py --preview  -> preview stills only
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

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "scale_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 15
STYLE = "phonk"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.80, 0.45)
YEL = (1.0, 0.92, 0.35)
METAL = (0.72, 0.76, 0.84)
BRASS = (0.95, 0.74, 0.30)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 15.5, 20.5, 25.0
STEP_T = [7.3, 9.2, 11.1]          # each scale is checked
STAMP_T = 13.2                     # choice row gets X / crown

ANIMALS = {
    "panda": dict(no=1, r=74, label="PANDA"),
    "cat": dict(no=2, r=56, label="CAT"),
    "bunny": dict(no=3, r=44, label="BUNNY"),
    "puppy": dict(no=4, r=58, label="PUPPY"),
}
NO_COL = [(1.00, 0.62, 0.15), (0.20, 0.55, 0.95), (0.62, 0.38, 0.90), (0.95, 0.30, 0.45)]
# (left, right, heavier side)
SCALES = [("panda", "bunny", "L"), ("puppy", "panda", "R"), ("panda", "cat", "R")]
PIVOT_Y = [545, 890, 1235]
HALF = 270
TILT = 0.21
POST = 30

# logic check: build the order from the scales and make sure exactly one animal beats everyone it is linked to
_beats = {(l if s == "L" else r, r if s == "L" else l) for l, r, s in SCALES}
_heavier = {a: set() for a in ANIMALS}
for big, small in _beats:
    _heavier[small].add(big)
changed = True
while changed:                                  # transitive closure
    changed = False
    for a in ANIMALS:
        extra = set().union(*[_heavier[b] for b in _heavier[a]]) - _heavier[a]
        if extra:
            _heavier[a] |= extra
            changed = True
TOP = [a for a in ANIMALS if not _heavier[a] and all(a in _heavier[b] for b in ANIMALS if b != a)]
assert TOP == ["cat"], TOP


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


# ----------------------------------------------------------------- animals
def eye(ctx, x, y, r, look=(0, 0), closed=False):
    if closed:
        ctx.new_path()
        ctx.arc(x, y + 3, r, math.pi * 1.1, math.pi * 1.9)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(r * 0.55)
        ctx.stroke()
        return
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    ctx.new_path()
    ctx.arc(x + r * 0.35 + look[0] * 2, y - r * 0.35 + look[1] * 2, r * 0.35, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()


def mouth(ctx, x, y, w, mood):
    ctx.new_path()
    if mood == "smug":
        ctx.arc(x, y - w * 0.3, w, 0.15 * math.pi, 0.85 * math.pi)
    elif mood == "o":
        ctx.arc(x, y + w * 0.2, w * 0.38, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        return
    elif mood == "sad":
        ctx.arc(x, y + w * 0.9, w * 0.8, 1.2 * math.pi, 1.8 * math.pi)
    else:
        ctx.arc(x, y - w * 0.4, w * 0.8, 0.2 * math.pi, 0.8 * math.pi)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(4)
    ctx.stroke()


def draw_animal(ctx, kind, cx, bottom, mood="smile", k=1.0, t=0.0):
    """Animal sitting with its bottom at y=bottom. mood: smile | smug | o | sad."""
    r = ANIMALS[kind]["r"] * k
    cy = bottom - r
    ctx.save()
    if kind == "panda":
        for s in (-1, 1):
            ctx.new_path()
            ctx.arc(cx + s * r * 0.68, cy - r * 0.72, r * 0.3, 0, 2 * math.pi)
            fill_outline(ctx, (0.15, 0.15, 0.18), 4)
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, (0.98, 0.98, 0.98), 5)
        for s in (-1, 1):
            ctx.save()
            ctx.translate(cx + s * r * 0.34, cy - r * 0.08)
            ctx.rotate(s * 0.5)
            ctx.scale(1, 1.3)
            ctx.new_path()
            ctx.arc(0, 0, r * 0.2, 0, 2 * math.pi)
            ctx.restore()
            ctx.set_source_rgb(0.15, 0.15, 0.18)
            ctx.fill()
            eye(ctx, cx + s * r * 0.34, cy - r * 0.1, r * 0.09, closed=mood == "smug")
            if mood != "smug":
                ctx.new_path()
                ctx.arc(cx + s * r * 0.34 + r * 0.03, cy - r * 0.13, r * 0.05, 0, 2 * math.pi)
                ctx.set_source_rgb(1, 1, 1)
                ctx.fill()
        ctx.new_path()
        ctx.arc(cx, cy + r * 0.16, r * 0.09, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        mouth(ctx, cx, cy + r * 0.34, r * 0.18, mood)
    elif kind == "cat":
        col = (0.98, 0.62, 0.28)
        for s in (-1, 1):
            ctx.new_path()
            ctx.move_to(cx + s * r * 0.3, cy - r * 0.8)
            ctx.line_to(cx + s * r * 0.85, cy - r * 1.35)
            ctx.line_to(cx + s * r * 0.95, cy - r * 0.45)
            ctx.close_path()
            fill_outline(ctx, col, 4)
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, col, 5)
        for s in (-1, 1):                                 # stripes
            ctx.new_path()
            ctx.move_to(cx + s * r * 0.15, cy - r * 0.95)
            ctx.line_to(cx + s * r * 0.15, cy - r * 0.65)
            ctx.set_source_rgb(0.85, 0.40, 0.15)
            ctx.set_line_width(6)
            ctx.stroke()
            eye(ctx, cx + s * r * 0.36, cy - r * 0.1, r * 0.13, closed=mood == "smug")
            for d in (-1, 1):
                ctx.new_path()
                ctx.move_to(cx + s * r * 0.5, cy + r * 0.22)
                ctx.line_to(cx + s * r * 1.15, cy + r * 0.14 + d * r * 0.14)
                ctx.set_source_rgb(*INK)
                ctx.set_line_width(2.5)
                ctx.stroke()
        ctx.new_path()
        ctx.arc(cx, cy + r * 0.15, r * 0.08, 0, 2 * math.pi)
        ctx.set_source_rgb(0.95, 0.45, 0.55)
        ctx.fill()
        mouth(ctx, cx, cy + r * 0.36, r * 0.2, mood)
    elif kind == "bunny":
        col = (0.96, 0.93, 0.98)
        for s in (-1, 1):
            wig = 0.08 * math.sin(t * 5 + s)
            ctx.save()
            ctx.translate(cx + s * r * 0.4, cy - r * 0.7)
            ctx.rotate(s * 0.18 + wig)
            ctx.new_path()
            ctx.save()
            ctx.scale(0.38, 1.0)
            ctx.arc(0, -r * 0.95, r, 0, 2 * math.pi)
            ctx.restore()
            fill_outline(ctx, col, 4)
            ctx.new_path()
            ctx.save()
            ctx.scale(0.18, 0.7)
            ctx.arc(0, -r * 1.3, r, 0, 2 * math.pi)
            ctx.restore()
            ctx.set_source_rgb(0.98, 0.70, 0.78)
            ctx.fill()
            ctx.restore()
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, col, 5)
        for s in (-1, 1):
            eye(ctx, cx + s * r * 0.36, cy - r * 0.08, r * 0.15, closed=mood == "smug")
            ctx.new_path()
            ctx.arc(cx + s * r * 0.62, cy + r * 0.25, r * 0.14, 0, 2 * math.pi)
            ctx.set_source_rgba(0.98, 0.55, 0.65, 0.6)
            ctx.fill()
        ctx.new_path()
        ctx.arc(cx, cy + r * 0.15, r * 0.09, 0, 2 * math.pi)
        ctx.set_source_rgb(0.95, 0.45, 0.55)
        ctx.fill()
        mouth(ctx, cx, cy + r * 0.38, r * 0.2, mood)
        # carrot in its paws (hint: it eats a lot)
        ctx.save()
        ctx.translate(cx + r * 0.75, cy + r * 0.55)
        ctx.rotate(-0.6)
        ctx.new_path()
        ctx.move_to(-8, 0)
        ctx.line_to(8, 0)
        ctx.line_to(0, 34)
        ctx.close_path()
        fill_outline(ctx, (1.0, 0.55, 0.15), 3)
        ctx.new_path()
        ctx.arc(0, -6, 7, 0, 2 * math.pi)
        fill_outline(ctx, (0.25, 0.70, 0.30), 3)
        ctx.restore()
    elif kind == "puppy":
        col = (0.80, 0.60, 0.40)
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, col, 5)
        ctx.new_path()                                    # eye patch
        ctx.arc(cx + r * 0.36, cy - r * 0.1, r * 0.28, 0, 2 * math.pi)
        ctx.set_source_rgb(0.55, 0.38, 0.24)
        ctx.fill()
        for s in (-1, 1):                                 # floppy ears
            ctx.save()
            ctx.translate(cx + s * r * 0.9, cy - r * 0.35)
            ctx.rotate(s * 0.35 + 0.06 * math.sin(t * 4 + s))
            ctx.new_path()
            ctx.save()
            ctx.scale(0.45, 1.0)
            ctx.arc(0, r * 0.35, r * 0.62, 0, 2 * math.pi)
            ctx.restore()
            fill_outline(ctx, (0.50, 0.33, 0.20), 4)
            ctx.restore()
            eye(ctx, cx + s * r * 0.36, cy - r * 0.1, r * 0.13, closed=mood == "smug")
        ctx.new_path()
        ctx.save()
        ctx.translate(cx, cy + r * 0.2)
        ctx.scale(1.3, 1)
        ctx.arc(0, 0, r * 0.12, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgb(*INK)
        ctx.fill()
        mouth(ctx, cx, cy + r * 0.4, r * 0.2, mood)
        if mood in ("smile", "smug"):
            ctx.new_path()
            rrect(ctx, cx - r * 0.1, cy + r * 0.42, r * 0.2, r * 0.26, r * 0.1)
            fill_outline(ctx, (0.95, 0.45, 0.55), 3)
    ctx.restore()


# ----------------------------------------------------------------- scale
def beam_angle(i, t):
    left, right, side = SCALES[i]
    base = -TILT if side == "L" else TILT
    if t < STEP_T[i] or t >= PROMPT_T:
        return base
    u = t - STEP_T[i]
    # lifted to level, then drops back down with a wobble
    if u < 0.35:
        return base * (1 - ease(u / 0.35))
    v = u - 0.35
    return base * (1 - math.exp(-v * 3.2) * math.cos(v * 9))


def draw_scale(ctx, i, t):
    left, right, side = SCALES[i]
    px, py = 540, PIVOT_Y[i]
    base_y = py + 165
    a = beam_angle(i, t)
    active = STEP_T[i] <= t < (STEP_T[i + 1] if i < 2 else STAMP_T)
    if active:
        ctx.new_path()
        rrect(ctx, 60, py - 240, 960, 450, 40)
        ctx.set_source_rgba(1.0, 0.92, 0.28, 0.45)
        ctx.fill()
    # stand
    ctx.new_path()
    rrect(ctx, px - 120, base_y - 6, 240, 34, 14)
    fill_outline(ctx, BRASS, 5)
    ctx.new_path()
    ctx.move_to(px - 18, base_y)
    ctx.line_to(px + 18, base_y)
    ctx.line_to(px + 10, py)
    ctx.line_to(px - 10, py)
    ctx.close_path()
    fill_outline(ctx, BRASS, 5)
    # beam ends
    ends = []
    for s in (-1, 1):
        ends.append((px + s * HALF * math.cos(a), py + s * HALF * math.sin(a)))
    ctx.save()
    ctx.translate(px, py)
    ctx.rotate(a)
    ctx.new_path()
    rrect(ctx, -HALF - 14, -12, 2 * HALF + 28, 24, 12)
    fill_outline(ctx, METAL, 5)
    ctx.restore()
    ctx.new_path()
    ctx.arc(px, py, 18, 0, 2 * math.pi)
    fill_outline(ctx, RED, 4)
    moods = {}
    heavy, light = (left, right) if side == "L" else (right, left)
    settled = not active or (t - STEP_T[i]) > 1.0
    moods[heavy] = "smug" if settled else "o"
    moods[light] = "o" if settled else "smile"
    if t < PICK_END:
        moods[heavy], moods[light] = "smug", "o"
    for (ex, ey), kind in zip(ends, (left, right)):
        pan_y = ey - POST                                 # pan sits on a short post on the beam end
        ctx.new_path()
        rrect(ctx, ex - 9, pan_y, 18, POST + 4, 6)
        fill_outline(ctx, BRASS, 4)
        ctx.new_path()                                    # pan (bowl)
        ctx.move_to(ex - 96, pan_y - 14)
        ctx.line_to(ex + 96, pan_y - 14)
        ctx.curve_to(ex + 84, pan_y + 14, ex - 84, pan_y + 14, ex - 96, pan_y - 14)
        ctx.close_path()
        fill_outline(ctx, BRASS, 5)
        draw_animal(ctx, kind, ex, pan_y - 4, moods[kind], t=t)
        no = ANIMALS[kind]["no"]
        bx = ex - 112 if ex < px else ex + 112
        ctx.new_path()
        ctx.arc(bx, pan_y - 50, 26, 0, 2 * math.pi)
        fill_outline(ctx, NO_COL[no - 1], 4)
        text(ctx, str(no), bx, pan_y - 48, 34, WHITE, stroke=INK, sw=5)
    # after its check, a sticker shows the result
    if STEP_T[i] + 0.9 <= t < PROMPT_T:
        k = ease_out_back((t - STEP_T[i] - 0.9) / 0.3)
        s = ANIMALS[heavy]["label"] + " > " + ANIMALS[light]["label"]
        sticker(ctx, px, base_y + 2, s, GREEN if heavy != "cat" else (0.62, 0.38, 0.90), k, 36)


def sticker(ctx, x, y, s, col, k=1.0, size=40):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = ln.text_w(ctx, s, size) + 34
    ctx.new_path()
    rrect(ctx, -w / 2, -size * 0.75, w, size * 1.5, 16)
    fill_outline(ctx, col, 4)
    text(ctx, s, 0, 2, size, WHITE, stroke=INK, sw=5)
    ctx.restore()


CHOICE_X = [150, 403, 677, 930]
CHOICE_Y = 1690
ORDER = ["panda", "cat", "bunny", "puppy"]


def draw_choices(ctx, t):
    ctx.new_path()
    rrect(ctx, 22, CHOICE_Y - 175, W - 44, 300, 36)
    ctx.set_source_rgba(1, 1, 1, 0.7)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    for j, kind in enumerate(ORDER):
        x = CHOICE_X[j]
        win = kind == "cat"
        stamped = t >= STAMP_T + 0.25 * j and t < PROMPT_T
        bounce = 0
        if win and t >= STAMP_T + 0.8 and t < PROMPT_T:
            bounce = -abs(math.sin((t - STAMP_T) * 6)) * 18
        mood = "smile"
        if stamped:
            mood = "smug" if win else "sad"
        draw_animal(ctx, kind, x, CHOICE_Y + 30 + bounce, mood, k=0.95, t=t)
        ctx.new_path()
        ctx.arc(x, CHOICE_Y + 82, 32, 0, 2 * math.pi)
        fill_outline(ctx, NO_COL[j], 4)
        text(ctx, str(j + 1), x, CHOICE_Y + 84, 42, WHITE, stroke=INK, sw=5)
        if stamped:
            k = ease_out_back((t - STAMP_T - 0.25 * j) / 0.3)
            if win:
                ctx.save()
                ctx.translate(x, CHOICE_Y - 150 + bounce)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.move_to(-46, 20)
                for dx, dy in ((-46, -24), (-22, 0), (0, -34), (22, 0), (46, -24), (46, 20)):
                    ctx.line_to(dx, dy)
                ctx.close_path()
                fill_outline(ctx, (1.0, 0.86, 0.20), 5)
                ctx.restore()
            else:
                ctx.save()
                ctx.translate(x, CHOICE_Y - 20)
                ctx.scale(k, k)
                for s in (-1, 1):
                    ctx.new_path()
                    ctx.move_to(-50, -50 * s)
                    ctx.line_to(50, 50 * s)
                    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                    ctx.set_source_rgba(*INK, 0.9)
                    ctx.set_line_width(24)
                    ctx.stroke_preserve()
                    ctx.set_source_rgba(*RED, 0.9)
                    ctx.set_line_width(14)
                    ctx.stroke()
                ctx.restore()


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


STEP_TXT = ["PANDA BEATS BUNNY", "PANDA BEATS PUPPY", "BUT CAT BEATS PANDA!", "SO THE HEAVIEST IS..."]


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        s = "WHICH IS THE HEAVIEST?"
        hl(ctx, 500, 100, 800 * pulse, 110)
        text(ctx, s, 500, 98, fit(ctx, s, 76, 760) * pulse, INK)
        text(ctx, "1, 2, 3 OR 4?", 500, 200, 58, YEL, stroke=INK, sw=6)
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
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 60, INK)
    elif t < ANS_T:
        idx = 0
        for j, s in enumerate(STEP_T + [STAMP_T]):
            if t >= s:
                idx = j
        s = STEP_TXT[idx]
        hl(ctx, 540, 100, 860, 104)
        text(ctx, s, 540, 98, fit(ctx, s, 70, 800), INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        s = "NUMBER 2: THE CAT!"
        hl(ctx, 540, 100, 860 * k, 110, col=(0.55, 0.95, 0.60))
        text(ctx, s, 540, 98, fit(ctx, s, 80, 800) * k, INK)
        s2 = "CAT > PANDA > BUNNY AND PUPPY"
        text(ctx, s2, 540, 200, fit(ctx, s2, 50, 960), WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        s = "WHICH ONE DID YOU PICK?"
        hl(ctx, 540, 100, 860 * k * pulse, 110)
        text(ctx, s, 540, 98, fit(ctx, s, 76, 800) * k * pulse, INK)
        s2 = "1, 2, 3 OR 4? COMMENT BELOW"
        text(ctx, s2, 540, 200, fit(ctx, s2, 52, 960), YEL, stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=232, d=96)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    for i in range(3):
        draw_scale(ctx, i, t)
    draw_choices(ctx, t)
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
    tone = ln.tone
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=11,
                    breaks=[(STAMP_T + 0.6, STAMP_T + 1.2)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, s in enumerate(STEP_T):
        put(tone([660, 990], 0.25, 14, 0.25), s)              # lift
        put(tone([140, 95], 0.4, 9, 0.6), s + 0.4)            # thump when it drops
        put(tone([1320 if i < 2 else 1760], 0.3, 10, 0.3), s + 0.9)   # sticker ding
    for j in range(4):
        if ORDER[j] == "cat":
            continue
        put(tone([300, 210], 0.25, 12, 0.3), STAMP_T + 0.25 * j)       # X stamps
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):           # crown fanfare
        put(tone([f], 0.75, 5, 0.32), STAMP_T + 0.5 + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_s1", 7.5), ("p02_s1b", 8.6), ("p03_s2", 10.2), ("p04_s3", 12.3),
             ("p05_stamp", 14.5), ("p06_answer", 17.0), ("p07_prompt", 22.0), ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Which Animal Is Heaviest? 90% Pick Panda! #shorts\n\n"
            "DESCRIPTION:\n"
            "Panda is the biggest and wins 2 scales — but look closely at Scale 3!\n"
            "Comment 1 (Panda), 2 (Cat), 3 (Bunny) or 4 (Puppy)!\n\n"
            "#shorts #puzzle #logicpuzzle #brainteaser #riddle #iqtest\n\n"
            "TAGS: balance scale puzzle, which is heaviest, logic riddle shorts, brain teaser, iq test, 90 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you fall for the Panda trap or pick #2 Cat? Comment below!\n"
        )
    print("heaviest:", TOP)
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
