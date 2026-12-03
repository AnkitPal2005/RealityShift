"""Brain Blitz shadow_02 - "WHICH SHADOW MATCHES?" (Space Astronaut Cat, English-only global).

A cartoon Space Astronaut Cat (2 helmet ears, star flag in paw, curly tail, jetpack) and 4 shadows:
  Shadow 1: missing right helmet ear      (MISSING EAR)
  Shadow 2: missing cat tail              (MISSING TAIL)
  Shadow 3: exact match                   -> ANSWER
  Shadow 4: missing star flag             (MISSING FLAG)

Timeline (20.0 s):
  0.0 -  5.0 s: 5s countdown + floating astronaut cat
  5.0 - 11.5 s: cat overlays shadow 1..4 (X, X, check, X)
 11.5 - 15.5 s: answer reveal ("SHADOW 3 IS CORRECT!")
 15.5 - 18.7 s: comment prompt ("WHICH ONE DID YOU PICK?")
 18.7 - 20.0 s: smooth loop fade to frame 0

Usage:  python games/shadow_02.py            -> output/shadow_02/shadow_02.mp4
        python games/shadow_02.py --preview  -> preview stills only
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

NAME = "shadow_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 20.0
BEAT_NO = 21
STYLE = "chiptune"
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.78, 0.42)
GOLD = (1.0, 0.84, 0.22)
SHADOW = (0.18, 0.20, 0.30)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 5.0, 11.5, 15.5, 18.7
CHECK_T = [5.3, 6.8, 8.3, 9.8]
CHECK_LEN = 1.35

FULL = dict(ears=("left", "right"), tail=True, flag=True)
SHADOWS = [
    dict(FULL, ears=("left",)),
    dict(FULL, tail=False),
    dict(FULL),
    dict(FULL, flag=False),
]
ANSWER = 2
assert [s == FULL for s in SHADOWS].count(True) == 1 and SHADOWS[ANSWER] == FULL

# Local coordinates on the astronaut cat where each wrong shadow differs
DIFF = [
    ((56, -385), "MISSING EAR"),
    ((128, -180), "MISSING TAIL"),
    (None, ""),
    ((-175, -345), "MISSING FLAG"),
]

# ----------------------------------------------------------------- Space Cat palette
SUIT_W = (0.96, 0.97, 1.00)
SUIT_SHADE = (0.82, 0.86, 0.94)
VISOR_C = (0.16, 0.24, 0.44)
CAT_ORANGE = (1.00, 0.62, 0.22)
CAT_EAR_IN = (1.00, 0.78, 0.82)
PACK_C = (0.28, 0.56, 0.95)
FLAG_C = (0.94, 0.24, 0.34)
BOOT_C = (0.98, 0.54, 0.16)


def draw_star(ctx, cx, cy, r_out, r_in, col, lw=3.0):
    ctx.new_path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        px = cx + r * math.cos(ang)
        py = cy + r * math.sin(ang)
        if i == 0:
            ctx.move_to(px, py)
        else:
            ctx.line_to(px, py)
    ctx.close_path()
    fill_outline(ctx, col, lw)


def astro_cat(ctx, x, y, s, f, shadow=False, alpha=1.0):
    """Draw Space Astronaut Cat at (x, y) = boots bottom centre, scale s."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if shadow:
        ctx.push_group()

    def paint(col, lw=4.5):
        if shadow:
            ctx.set_source_rgb(*SHADOW)
            ctx.fill_preserve()
            ctx.set_line_width(lw)
            ctx.stroke()
        else:
            fill_outline(ctx, col, lw)

    # 1. Curly cat tail (right side)
    if f["tail"]:
        ctx.new_path()
        ctx.move_to(52, -110)
        ctx.curve_to(115, -105, 165, -145, 160, -195)
        ctx.curve_to(156, -225, 125, -225, 122, -200)
        ctx.curve_to(120, -172, 140, -172, 134, -150)
        ctx.curve_to(124, -125, 88, -128, 52, -135)
        ctx.close_path()
        paint(CAT_ORANGE, 4.0)

    # 2. Jetpack (behind torso) + dual thrusters
    ctx.new_path()
    rrect(ctx, -82, -215, 164, 110, 24)
    paint(PACK_C, 4.5)
    for tx in (-58, 26):
        ctx.new_path()
        rrect(ctx, tx, -108, 32, 24, 6)
        paint((0.40, 0.44, 0.54), 3.5)
        # flame
        ctx.new_path()
        ctx.move_to(tx + 4, -84)
        ctx.line_to(tx + 16, -42)
        ctx.line_to(tx + 28, -84)
        ctx.close_path()
        paint(GOLD, 3.0)

    # 3. Star flag in left paw
    if f["flag"]:
        # pole
        ctx.new_path()
        rrect(ctx, -145, -385, 12, 235, 6)
        paint((0.78, 0.82, 0.88), 3.5)
        # finial ball
        ctx.new_path()
        ctx.arc(-139, -390, 10, 0, 2 * math.pi)
        paint(GOLD, 3.0)
        # pennant pointing left
        ctx.new_path()
        ctx.move_to(-145, -380)
        ctx.line_to(-242, -348)
        ctx.line_to(-145, -312)
        ctx.close_path()
        paint(FLAG_C, 4.0)
        if not shadow:
            draw_star(ctx, -178, -347, 14, 6, GOLD, lw=2.0)

    # 4. Legs & chunky space boots
    for lx in (-34, 34):
        ctx.new_path()
        rrect(ctx, lx - 22, -108, 44, 68, 16)
        paint(SUIT_W, 4.5)
        ctx.new_path()
        rrect(ctx, lx - 28, -46, 56, 46, 18)
        paint(BOOT_C, 4.5)

    # 5. Torso spacesuit
    ctx.new_path()
    rrect(ctx, -64, -222, 128, 128, 38)
    paint(SUIT_W, 4.5)
    if not shadow:
        ctx.new_path()
        rrect(ctx, -36, -192, 72, 46, 12)
        fill_outline(ctx, PACK_C, 3.5)
        ctx.new_path()
        ctx.arc(-14, -169, 8, 0, 2 * math.pi)
        fill_outline(ctx, RED, 2.5)
        ctx.new_path()
        ctx.arc(14, -169, 8, 0, 2 * math.pi)
        fill_outline(ctx, GREEN, 2.5)

    # 6. Arms (left holding flag pole, right waving)
    ctx.new_path()
    ctx.move_to(-56, -196)
    ctx.line_to(-134, -170)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if shadow:
        ctx.set_source_rgb(*SHADOW)
        ctx.set_line_width(34)
        ctx.stroke()
    else:
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(34)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*SUIT_W)
        ctx.set_line_width(25)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(-138, -168, 18, 0, 2 * math.pi)
    paint(BOOT_C, 3.5)

    ctx.new_path()
    ctx.move_to(56, -196)
    ctx.line_to(108, -238)
    if shadow:
        ctx.set_source_rgb(*SHADOW)
        ctx.set_line_width(34)
        ctx.stroke()
    else:
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(34)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*SUIT_W)
        ctx.set_line_width(25)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(112, -242, 18, 0, 2 * math.pi)
    paint(BOOT_C, 3.5)

    # 7. Helmet cat ears (left and/or right)
    if "left" in f["ears"]:
        ctx.new_path()
        ctx.move_to(-66, -340)
        ctx.line_to(-58, -415)
        ctx.line_to(-16, -365)
        ctx.close_path()
        paint(SUIT_W, 4.5)
        if not shadow:
            ctx.new_path()
            ctx.move_to(-58, -348)
            ctx.line_to(-54, -396)
            ctx.line_to(-26, -364)
            ctx.close_path()
            fill_outline(ctx, CAT_EAR_IN, 2.5)

    if "right" in f["ears"]:
        ctx.new_path()
        ctx.move_to(66, -340)
        ctx.line_to(58, -415)
        ctx.line_to(16, -365)
        ctx.close_path()
        paint(SUIT_W, 4.5)
        if not shadow:
            ctx.new_path()
            ctx.move_to(58, -348)
            ctx.line_to(54, -396)
            ctx.line_to(26, -364)
            ctx.close_path()
            fill_outline(ctx, CAT_EAR_IN, 2.5)

    # 8. Helmet dome + visor + cute cat face inside
    ctx.new_path()
    ctx.arc(0, -295, 78, 0, 2 * math.pi)
    paint(SUIT_W, 5.0)
    if not shadow:
        # Visor
        ctx.new_path()
        ctx.save()
        ctx.translate(0, -294)
        ctx.scale(58, 52)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()
        fill_outline(ctx, VISOR_C, 4.0)
        # Cute cat face inside visor
        ctx.new_path()
        ctx.arc(-20, -298, 9, 0, 2 * math.pi)
        ctx.arc(20, -298, 9, 0, 2 * math.pi)
        ctx.set_source_rgb(*GOLD)
        ctx.fill()
        ctx.new_path()
        ctx.arc(-18, -300, 4, 0, 2 * math.pi)
        ctx.arc(22, -300, 4, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        # pink nose + cat smile
        ctx.new_path()
        ctx.move_to(-5, -284)
        ctx.line_to(5, -284)
        ctx.line_to(0, -278)
        ctx.close_path()
        ctx.set_source_rgb(*CAT_EAR_IN)
        ctx.fill()
        ctx.new_path()
        ctx.arc(-6, -275, 6, 0.1, math.pi - 0.1)
        ctx.stroke_preserve()
        ctx.new_path()
        ctx.arc(6, -275, 6, 0.1, math.pi - 0.1)
        ctx.set_source_rgb(1, 1, 1)
        ctx.set_line_width(3.0)
        ctx.stroke()
        # visor shine
        ctx.new_path()
        ctx.arc(-28, -322, 10, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.35)
        ctx.fill()

    if shadow:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    ctx.restore()


# ----------------------------------------------------------------- layout
TOP_CARD = (60, 300, 960, 600)
CAT_TOP = (560, 845, 1.15)
CARDS = [(40, 940, 490, 390), (550, 940, 490, 390), (40, 1350, 490, 390), (550, 1350, 490, 390)]
CARD_COL = [(1.00, 0.58, 0.15), (0.62, 0.38, 0.92), (0.20, 0.58, 0.96), (0.95, 0.28, 0.45)]
SHS = 0.72


def card_cat_pos(i):
    x, y, w, h = CARDS[i]
    return x + w / 2 + 24, y + h - 28


def draw_cards(ctx, t):
    # Top card: Space scene with glowing planet & stars
    x, y, w, h = TOP_CARD
    ctx.new_path()
    rrect(ctx, x, y, w, h, 28)
    fill_outline(ctx, (0.10, 0.13, 0.26), 6)
    # twinkling stars inside top card
    for sx, sy, sr in [(130, 380, 5), (240, 460, 4), (860, 390, 6), (920, 520, 4), (180, 650, 5), (840, 720, 5)]:
        tw = 0.5 + 0.5 * math.sin(t * 4 + sx)
        ctx.new_path()
        ctx.arc(sx, sy, sr * (0.7 + 0.4 * tw), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 0.85, 0.4 + 0.5 * tw)
        ctx.fill()
    # planet in corner
    ctx.new_path()
    ctx.arc(x + w - 120, y + 115, 56, 0, 2 * math.pi)
    fill_outline(ctx, (0.95, 0.65, 0.22), 4)
    # moon surface strip
    ctx.new_path()
    ctx.rectangle(x + 3, y + h - 58, w - 6, 55)
    ctx.set_source_rgb(0.45, 0.50, 0.65)
    ctx.fill()

    bob = 12 * math.sin(t * 3.2)
    drift = 28 * math.sin(t * 1.4)
    astro_cat(ctx, CAT_TOP[0] + drift, CAT_TOP[1] + bob, CAT_TOP[2], FULL)

    # 4 shadow cards
    for i, (cx, cy, cw, ch) in enumerate(CARDS):
        res = None
        if t >= CHECK_T[i] + 0.65:
            res = i == ANSWER
        ok_glow = res is True and t >= CHECK_T[i] + 0.65
        ctx.new_path()
        rrect(ctx, cx, cy, cw, ch, 24)
        fill_outline(ctx, (0.93, 0.94, 0.96) if not ok_glow else (0.80, 0.97, 0.80), 6)
        if ok_glow:
            ctx.new_path()
            rrect(ctx, cx - 6, cy - 6, cw + 12, ch + 12, 28)
            ctx.set_source_rgba(*GREEN, 0.6 + 0.3 * math.sin(t * 6))
            ctx.set_line_width(10)
            ctx.stroke()
        px, py = card_cat_pos(i)
        astro_cat(ctx, px, py, SHS, SHADOWS[i], shadow=True, alpha=0.95)

        # Cat overlaid on shadow during check
        u = (t - CHECK_T[i]) / CHECK_LEN
        if 0 <= u < 1.0 or (i == ANSWER and CHECK_T[i] <= t < PROMPT_T):
            a = ease(u / 0.28) * (1 if i == ANSWER else ease((1 - u) / 0.22)) * 0.58
            ctx.push_group()
            astro_cat(ctx, px, py - 55 * (1 - ease(u / 0.28)), SHS, FULL)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)

        # Number badge
        ctx.new_path()
        ctx.arc(cx + 48, cy + 48, 36, 0, 2 * math.pi)
        fill_outline(ctx, CARD_COL[i], 5)
        text(ctx, str(i + 1), cx + 48, cy + 50, 48, WHITE, stroke=INK, sw=6)

        # Verdict marks
        if res is not None:
            k = ease_out_back((t - CHECK_T[i] - 0.65) / 0.3)
            if res:
                ctx.save()
                ctx.translate(cx + cw - 56, cy + 54)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.arc(0, 0, 38, 0, 2 * math.pi)
                fill_outline(ctx, GREEN, 5)
                ctx.move_to(-17, 2)
                ctx.line_to(-4, 15)
                ctx.line_to(19, -13)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(9)
                ctx.stroke()
                ctx.restore()
            else:
                (dx, dy), label = DIFF[i]
                ring_x, ring_y = px + dx * SHS, py + dy * SHS
                ctx.new_path()
                ctx.arc(ring_x, ring_y, 44 * k, 0, 2 * math.pi)
                ctx.set_source_rgb(*RED)
                ctx.set_line_width(8)
                ctx.stroke()
                ctx.save()
                ctx.translate(cx + cw - 56, cy + 54)
                ctx.scale(k, k)
                ctx.new_path()
                ctx.arc(0, 0, 38, 0, 2 * math.pi)
                fill_outline(ctx, RED, 5)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(9)
                for sx in (-1, 1):
                    ctx.move_to(-14 * sx, -14)
                    ctx.line_to(14 * sx, 14)
                ctx.stroke()
                ctx.restore()
                text(ctx, label, cx + cw / 2 + 6, cy + 48, 30 * k, RED, stroke=WHITE, sw=7)


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.025 * math.sin(t * 4.5)
        hl(ctx, 520, 92, 850 * pulse, 100)
        text(ctx, "WHICH SHADOW MATCHES?", 520, 90, 68 * pulse, INK)
        text(ctx, "99% MISS THIS! 1, 2, 3 OR 4?", 520, 196, 52, (1.0, 0.92, 0.35), stroke=INK, sw=6)
        left = PICK_END - t
        cx, cy, r = 985, 205, 56
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(5, max(1, math.ceil(left)))), cx, cy + 3, 58, INK)
    elif t < ANS_T:
        hl(ctx, 540, 92, 640, 96)
        text(ctx, "LET'S CHECK...", 540, 90, 72, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 92, 820 * k, 100, col=(0.55, 0.95, 0.60))
        text(ctx, "SHADOW 3 IS CORRECT!", 540, 90, 74 * k, INK)
        text(ctx, "DID YOU SPOT ALL 3?", 540, 196, 50, WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 92, 820 * k * pulse, 100)
        text(ctx, "WHICH ONE DID YOU PICK?", 540, 90, 68 * k * pulse, INK)
        text(ctx, "1, 2, 3 OR 4? COMMENT!", 540, 196, 50, (1.0, 0.92, 0.35), stroke=INK, sw=6,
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
    win = CHECK_T[ANSWER] + 0.65
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=21,
                    breaks=[(win - 0.35, win + 0.2)], build=(3.6, 5.0))
    put(bed, 0, 0.5)
    for k in range(5):
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, ct in enumerate(CHECK_T):
        sw = noise(0.32, 30, i) * np.linspace(0, 1, int(SR * 0.32)) * 0.25
        put(sw, ct)
        if i == ANSWER:
            for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
                put(tone([f], 0.70, 5, 0.32), win + j * 0.07)
        else:
            put(tone([220, 233], 0.32, 8, 0.45), ct + 0.65)
    put(tone([784, 988, 1175], 1.1, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_check1", 6.2), ("p02_check2", 7.7), ("p03_check3", 9.2),
             ("p04_answer", 13.0), ("p05_prompt", 16.5), ("p06_loop", 19.9)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.0)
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
