"""Brain Blitz shadow_01 - "WHICH SHADOW IS CORRECT?" (new format: shadow match, not BODMAS).

A cartoon dino kid on a skateboard (cap, balloon, 5 back spikes, 2 wheels) and 4 shadows.
  Shadow 1: only 4 back spikes            (one missing)
  Shadow 2: 3 skateboard wheels           (one extra)
  Shadow 3: cap brim points backwards     (front brim missing)
  Shadow 4: exact match                   -> ANSWER

Timeline: 0-6 countdown | 6-13 the dino is laid over each shadow (X, X, X, check) |
          13-18 answer | 18-22.5 comment prompt | 22.5-24 loop fade.

Usage:  python games/shadow_01.py            -> output/shadow_01/shadow_01.mp4
        python games/shadow_01.py --preview  -> preview stills only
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

NAME = "shadow_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 24.0
BEAT_NO = 13
STYLE = "dnb"          # lift_01 (same day) uses marimba
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.78, 0.42)
GOLD = (1.0, 0.84, 0.22)
SHADOW = (0.20, 0.21, 0.30)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 6.0, 13.0, 18.0, 22.5
CHECK_T = [6.4, 8.0, 9.6, 11.2]          # when the dino is laid over shadow 1..4
CHECK_LEN = 1.4

SPIKE_ANG = [195, 213, 231, 249, 267]    # degrees on the body ellipse (y down: 180 = left, 270 = up)
BODY = (0, -170, 85, 95)                 # cx, cy, rx, ry
FULL = dict(spikes=(0, 1, 2, 3, 4), wheels=(-80, 80), cap_back=False)
SHADOWS = [
    dict(FULL, spikes=(0, 1, 3, 4)),
    dict(FULL, wheels=(-80, 0, 80)),
    dict(FULL, cap_back=True),
    dict(FULL),
]
ANSWER = 3
assert [s == FULL for s in SHADOWS].count(True) == 1 and SHADOWS[ANSWER] == FULL
# where (dino-local coords) each wrong shadow differs, and what to call it
DIFF = [(None, "MISSING SPIKE"), ((0, -4), "EXTRA WHEEL"), ((-25, -362), "CAP IS BACKWARDS"), (None, "")]


def spike_point(k, out=0.0):
    cx, cy, rx, ry = BODY
    a = math.radians(SPIKE_ANG[k])
    return cx + (rx + out) * math.cos(a), cy + (ry + out) * math.sin(a)


DIFF[0] = (spike_point(2, 20), "MISSING SPIKE")

# ----------------------------------------------------------------- the dino kid
GREEN_D = (0.36, 0.78, 0.40)
BELLY = (0.80, 0.94, 0.62)
SPIKE_C = (1.0, 0.58, 0.18)
CAP_C = (0.90, 0.24, 0.30)
BALLOON_C = (1.0, 0.82, 0.20)
DECK_C = (0.22, 0.52, 0.95)


def dino(ctx, x, y, s, f, shadow=False, alpha=1.0):
    """Draw the dino kid with features f at (x, y) = skateboard bottom centre, scale s."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if shadow:
        ctx.push_group()

    def paint(col, lw=4.0):
        if shadow:
            ctx.set_source_rgb(*SHADOW)
            ctx.fill_preserve()
            ctx.set_line_width(lw)
            ctx.stroke()
        else:
            fill_outline(ctx, col, lw)

    # balloon string + balloon
    ctx.new_path()
    ctx.move_to(92, -252)
    ctx.curve_to(120, -300, 110, -340, 150, -375)
    ctx.set_source_rgb(*(SHADOW if shadow else INK))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.new_path()
    ctx.save()
    ctx.translate(150, -425)
    ctx.scale(1.0, 1.15)
    ctx.arc(0, 0, 44, 0, 2 * math.pi)
    ctx.restore()
    paint(BALLOON_C)
    ctx.new_path()
    ctx.move_to(142, -372)
    ctx.line_to(158, -372)
    ctx.line_to(150, -382)
    ctx.close_path()
    paint(BALLOON_C, 3)
    # tail
    ctx.new_path()
    ctx.move_to(-50, -190)
    ctx.curve_to(-120, -170, -170, -130, -205, -70)
    ctx.curve_to(-170, -95, -110, -110, -40, -110)
    ctx.close_path()
    paint(GREEN_D)
    # back spikes
    for k in f["spikes"]:
        a = math.radians(SPIKE_ANG[k])
        bx, by = spike_point(k, -6)
        tx, ty = spike_point(k, 34)
        px, py = -math.sin(a) * 18, math.cos(a) * 18
        ctx.new_path()
        ctx.move_to(bx + px, by + py)
        ctx.line_to(tx, ty)
        ctx.line_to(bx - px, by - py)
        ctx.close_path()
        paint(SPIKE_C, 3.5)
    # legs
    for lx in (-32, 34):
        ctx.new_path()
        rrect(ctx, lx - 18, -110, 36, 86, 14)
        paint(GREEN_D)
    # body
    cx, cy, rx, ry = BODY
    ctx.new_path()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    paint(GREEN_D)
    if not shadow:
        ctx.new_path()
        ctx.save()
        ctx.translate(26, -160)
        ctx.scale(44, 66)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgb(*BELLY)
        ctx.fill()
    # arm holding the string
    ctx.new_path()
    ctx.move_to(40, -205)
    ctx.line_to(92, -252)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if shadow:
        ctx.set_source_rgb(*SHADOW)
        ctx.set_line_width(26)
        ctx.stroke()
    else:
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(26)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*GREEN_D)
        ctx.set_line_width(18)
        ctx.stroke()
    # head + snout
    ctx.new_path()
    ctx.arc(30, -300, 62, 0, 2 * math.pi)
    paint(GREEN_D)
    ctx.new_path()
    ctx.save()
    ctx.translate(92, -282)
    ctx.scale(52, 38)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    paint(GREEN_D)
    if not shadow:
        ctx.new_path()                       # cover the seam between head and snout
        ctx.arc(52, -290, 30, 0, 2 * math.pi)
        ctx.set_source_rgb(*GREEN_D)
        ctx.fill()
        ctx.new_path()
        ctx.arc(52, -312, 13, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(56, -312, 6, 0, 2 * math.pi)
        ctx.fill()
        ctx.new_path()
        ctx.arc(100, -275, 22, 0.25, math.pi - 0.6)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(122, -294, 3.5, 0, 2 * math.pi)
        ctx.fill()
    # cap (dome + brim; brim forward normally, backwards on shadow 3)
    ctx.new_path()
    ctx.arc(28, -330, 56, math.pi + 0.15, 2 * math.pi - 0.15)
    ctx.close_path()
    paint(CAP_C)
    ctx.new_path()
    if f["cap_back"]:
        rrect(ctx, -70, -350, 72, 20, 9)
    else:
        rrect(ctx, 56, -350, 72, 20, 9)
    paint(CAP_C, 3.5)
    # skateboard
    for wx in f["wheels"]:
        ctx.new_path()
        ctx.arc(wx, -16, 17, 0, 2 * math.pi)
        paint((0.25, 0.25, 0.30))
    ctx.new_path()
    rrect(ctx, -135, -50, 270, 24, 12)
    paint(DECK_C)
    if shadow:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    ctx.restore()


# ----------------------------------------------------------------- layout
TOP_CARD = (60, 300, 960, 600)
DINO_TOP = (540, 860, 1.15)
CARDS = [(40, 940, 490, 390), (550, 940, 490, 390), (40, 1350, 490, 390), (550, 1350, 490, 390)]
CARD_COL = [(1.00, 0.58, 0.15), (0.62, 0.38, 0.92), (0.20, 0.58, 0.96), (0.95, 0.28, 0.45)]
SHS = 0.72


def card_dino_pos(i):
    x, y, w, h = CARDS[i]
    return x + w / 2 + 10, y + h - 24


def draw_cards(ctx, t):
    # top card: the dino kid on a sunny strip
    x, y, w, h = TOP_CARD
    ctx.new_path()
    rrect(ctx, x, y, w, h, 28)
    fill_outline(ctx, (0.86, 0.94, 1.0), 6)
    ctx.new_path()
    ctx.arc(x + 110, y + 100, 52, 0, 2 * math.pi)
    fill_outline(ctx, GOLD, 4)
    ctx.new_path()
    ctx.rectangle(x + 3, y + h - 60, w - 6, 57)
    ctx.set_source_rgb(0.62, 0.80, 0.50)
    ctx.fill()
    bob = 6 * math.sin(t * 3)
    roll = 40 * math.sin(t * 1.3)
    dino(ctx, DINO_TOP[0] + roll, DINO_TOP[1] + bob, DINO_TOP[2], FULL)
    for i, (cx, cy, cw, ch) in enumerate(CARDS):
        res = None
        if t >= CHECK_T[i] + 0.7:
            res = i == ANSWER
        ok_glow = res is True and t >= CHECK_T[i] + 0.7
        ctx.new_path()
        rrect(ctx, cx, cy, cw, ch, 24)
        fill_outline(ctx, (0.93, 0.93, 0.90) if not ok_glow else (0.80, 0.97, 0.80), 6)
        if ok_glow:
            ctx.new_path()
            rrect(ctx, cx - 6, cy - 6, cw + 12, ch + 12, 28)
            ctx.set_source_rgba(*GREEN, 0.6 + 0.3 * math.sin(t * 6))
            ctx.set_line_width(10)
            ctx.stroke()
        px, py = card_dino_pos(i)
        dino(ctx, px, py, SHS, SHADOWS[i], shadow=True, alpha=0.95)
        # dino laid over the shadow (ghost) during its check
        u = (t - CHECK_T[i]) / CHECK_LEN
        if 0 <= u < 1.0 or (i == ANSWER and CHECK_T[i] <= t < PROMPT_T):
            a = ease(u / 0.3) * (1 if i == ANSWER else ease((1 - u) / 0.25)) * 0.55
            ctx.push_group()
            dino(ctx, px, py - 60 * (1 - ease(u / 0.3)), SHS, FULL)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
        # badge
        ctx.new_path()
        ctx.arc(cx + 50, cy + 50, 38, 0, 2 * math.pi)
        fill_outline(ctx, CARD_COL[i], 5)
        text(ctx, str(i + 1), cx + 50, cy + 52, 50, WHITE, stroke=INK, sw=6)
        # verdict marks
        if res is not None:
            k = ease_out_back((t - CHECK_T[i] - 0.7) / 0.3)
            if res:
                ctx.save()
                ctx.translate(cx + cw - 60, cy + 58)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.arc(0, 0, 40, 0, 2 * math.pi)
                fill_outline(ctx, GREEN, 5)
                ctx.move_to(-18, 2)
                ctx.line_to(-4, 16)
                ctx.line_to(20, -14)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(9)
                ctx.stroke()
                ctx.restore()
            else:
                (dx, dy), label = DIFF[i]
                ring_x, ring_y = px + dx * SHS, py + dy * SHS
                ctx.new_path()
                ctx.arc(ring_x, ring_y, 46 * k, 0, 2 * math.pi)
                ctx.set_source_rgb(*RED)
                ctx.set_line_width(8)
                ctx.stroke()
                ctx.save()
                ctx.translate(cx + cw - 60, cy + 58)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.arc(0, 0, 40, 0, 2 * math.pi)
                fill_outline(ctx, RED, 5)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(9)
                for sx in (-1, 1):
                    ctx.move_to(-15 * sx, -15)
                    ctx.line_to(15 * sx, 15)
                ctx.stroke()
                ctx.restore()
                text(ctx, label, cx + cw / 2 + 4, cy + 50, 30 * k, RED, stroke=WHITE, sw=7)


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 520, 92, 850 * pulse, 100)
        text(ctx, "WHICH SHADOW IS CORRECT?", 520, 90, 68 * pulse, INK)
        text(ctx, "1, 2, 3 OR 4?", 520, 196, 58, (1.0, 0.92, 0.35), stroke=INK, sw=6)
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
        hl(ctx, 540, 92, 640, 96)
        text(ctx, "LET'S CHECK...", 540, 90, 72, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 92, 820 * k, 100, col=(0.55, 0.95, 0.60))
        text(ctx, "SHADOW 4 IS CORRECT!", 540, 90, 74 * k, INK)
        text(ctx, "DID YOU SPOT ALL 3 MISTAKES?", 540, 196, 48, WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 92, 820 * k * pulse, 100)
        text(ctx, "WHICH ONE DID YOU PICK?", 540, 90, 68 * k * pulse, INK)
        text(ctx, "1, 2, 3 OR 4? COMMENT BELOW", 540, 196, 48, (1.0, 0.92, 0.35), stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=150, d=84)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    draw_cards(ctx, t)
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
    win = CHECK_T[ANSWER] + 0.7
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=13,
                    breaks=[(win - 0.4, win + 0.2)], build=(4.5, 6.0))
    put(bed, 0, 0.5)
    for k in range(6):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, ct in enumerate(CHECK_T):
        sw = noise(0.35, 30, i) * np.linspace(0, 1, int(SR * 0.35)) * 0.25   # whoosh as the dino drops in
        put(sw, ct)
        if i == ANSWER:
            for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
                put(tone([f], 0.75, 5, 0.32), win + j * 0.07)
        else:
            put(tone([220, 233], 0.35, 8, 0.45), ct + 0.7)       # wrong buzz
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_check1", 7.4), ("p02_check3", 10.5), ("p03_check4", 12.4),
             ("p04_answer", 15.0), ("p05_prompt", 20.0), ("p06_loop", 23.9)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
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
        if f % 150 == 0:
            print(f"frame {f}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
