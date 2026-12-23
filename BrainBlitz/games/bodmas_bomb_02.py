"""Brain Blitz bodmas_bomb_01 - "6 - 1 x 0 + 2 / 2 = ?" (Bomb Defusal Wires, English-only global).

4 colored defusal wires connected to a ticking cartoon Bomb:
  Wire 1: 1  (left-to-right trap: 6-1=5, x0=0, +2=2, /2=1)
  Wire 2: 7  (BODMAS / PEMDAS correct answer: 6 - 0 + 1 = 7) -> ANSWER
  Wire 3: 5  (forgetting + 2 / 2)
  Wire 4: 8  (6 + 2 before dividing)

Timeline (16.0 s):
  0.0 -  6.0 s: 6s countdown + pulsing bomb + sparks racing along 4 wires + equation in eye-zone
  6.0 -  9.4 s: step-by-step BODMAS / PEMDAS breakdown (1x0 -> 0, 2/2 -> 1, 6 - 0 + 1 = 7)
  9.4 - 12.6 s: wire #2 (7) snipped -> BOMB DEFUSED! Green glow + confetti
 12.6 - 14.8 s: comment prompt ("WHAT DID YOU GET FIRST TRY?")
 14.8 - 16.0 s: smooth loop fade to frame 0

Usage:  python games/bodmas_bomb_01.py            -> output/bodmas_bomb_01/bodmas_bomb_01.mp4
        python games/bodmas_bomb_01.py --preview  -> preview stills only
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

NAME = "bodmas_bomb_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 16.0
BEAT_NO = 29
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.92, 0.20, 0.25)
GREEN = (0.18, 0.82, 0.44)
GOLD = (1.0, 0.85, 0.22)
CYAN = (0.20, 0.82, 0.98)
DARK_BG = (0.08, 0.10, 0.18)

COUNT_END = 6.0
SNIP_T = 9.4
PROMPT_T = 12.6
LOOP_T = 14.8

OPTIONS = ["11", "2", "4", "8"]
WIRE_COLS = [
    (1.00, 0.56, 0.14),  # 1: Orange
    (0.20, 0.62, 0.98),  # 2: Blue
    (0.66, 0.36, 0.94),  # 3: Purple (Answer = 4)
    (0.95, 0.26, 0.42),  # 4: Red
]
ANSWER = 2  # index 2 -> value "4"


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def draw_bomb(ctx, cx, cy, t):
    """Draw animated cartoon defusal bomb with live digital timer & pulsing LED."""
    defused = t >= SNIP_T
    shake = 0.0
    if not defused:
        freq = 22.0 if t < 4.0 else 42.0
        amp = 3.0 if t < 4.0 else 6.0
        shake = amp * math.sin(t * freq)

    ctx.save()
    ctx.translate(cx + shake, cy)

    # Top fuse cap & glowing spark
    ctx.new_path()
    rrect(ctx, -38, -172, 76, 36, 10)
    fill_outline(ctx, (0.45, 0.50, 0.60), 5)

    # Fuse cord
    ctx.new_path()
    ctx.move_to(0, -172)
    ctx.curve_to(12, -215, 58, -225, 76, -198)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(10)
    ctx.stroke()

    if not defused:
        # Animated spark at fuse tip
        sp = 0.7 + 0.35 * math.sin(t * 32)
        for ang in range(0, 360, 45):
            r1 = 10 * sp
            r2 = 28 * sp
            a = math.radians(ang + t * 180)
            ctx.move_to(76 + r1 * math.cos(a), -198 + r1 * math.sin(a))
            ctx.line_to(76 + r2 * math.cos(a), -198 + r2 * math.sin(a))
        ctx.set_source_rgb(*GOLD)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(76, -198, 12 * sp, 0, 2 * math.pi)
        fill_outline(ctx, (1.0, 0.45, 0.12), 3)

    # Main bomb sphere
    ctx.new_path()
    ctx.arc(0, 0, 148, 0, 2 * math.pi)
    fill_outline(ctx, (0.18, 0.22, 0.32), 6)

    # Highlight arc
    ctx.new_path()
    ctx.arc(0, 0, 122, math.radians(205), math.radians(255))
    ctx.set_source_rgba(1, 1, 1, 0.22)
    ctx.set_line_width(12)
    ctx.stroke()

    # Digital timer plate on bomb
    ctx.new_path()
    rrect(ctx, -104, -46, 208, 92, 16)
    fill_outline(ctx, (0.06, 0.08, 0.12), 5)

    if defused:
        text(ctx, "SAFE!", 0, 2, 54, GREEN)
    elif t < COUNT_END:
        left = max(0.0, COUNT_END - t)
        secs = f"00:0{min(6, max(1, math.ceil(left)))}"
        col = RED if (left < 2.5 and math.sin(t * 16) > 0) else (1.0, 0.35, 0.30)
        text(ctx, secs, 0, 2, 54, col)
    else:
        text(ctx, "00:00", 0, 2, 54, GOLD)

    # Status LED above screen
    led_col = GREEN if defused else (RED if math.sin(t * 14) > 0 else (0.45, 0.10, 0.12))
    ctx.new_path()
    ctx.arc(0, -82, 16, 0, 2 * math.pi)
    fill_outline(ctx, led_col, 4)

    ctx.restore()


def draw_equation_zone(ctx, t):
    """Draw the math equation clearly in the middle eye-zone (y=720..980)."""
    ex, ey, ew, eh = 60, 720, 960, 260
    ctx.new_path()
    rrect(ctx, ex, ey, ew, eh, 28)
    fill_outline(ctx, (0.12, 0.15, 0.26), 6)

    # Subtle BODMAS / PEMDAS tag
    ctx.new_path()
    rrect(ctx, 330, ey - 26, 420, 50, 16)
    fill_outline(ctx, CYAN, 4)
    text(ctx, "BODMAS / PEMDAS", 540, ey - 1, 30, INK)

    # Equation text
    # "6  -  1 x 0  +  2 / 2  =  ?"
    if t < COUNT_END:
        pulse = 1.0 + 0.02 * math.sin(t * 6.0)
        text(ctx, "8 - 2 × 3 + 4 ÷ 2 = ?", 540, ey + 135, 84 * pulse, WHITE, stroke=INK, sw=8)
    elif t < SNIP_T:
        # Step-by-step visual breakdown
        u1 = clamp((t - COUNT_END) / 0.8)
        u2 = clamp((t - (COUNT_END + 1.2)) / 0.8)
        u3 = clamp((t - (COUNT_END + 2.3)) / 0.7)

        text(ctx, "8 - 2 × 3 + 4 ÷ 2 = ?", 540, ey + 92, 70, (0.75, 0.80, 0.90), stroke=INK, sw=6)

        # Highlight 2x3 -> 6 and 4/2 -> 2
        if u1 > 0:
            ctx.new_path()
            rrect(ctx, 365, ey + 50, 125, 82, 14)
            ctx.set_source_rgba(*CYAN, 0.85 * u1)
            ctx.set_line_width(6)
            ctx.stroke()
            text(ctx, "2×3 = 6", 360, ey + 195, 42 * ease_out_back(u1), CYAN, stroke=INK, sw=5)

        if u2 > 0:
            ctx.new_path()
            rrect(ctx, 562, ey + 50, 125, 82, 14)
            ctx.set_source_rgba(*GREEN, 0.85 * u2)
            ctx.set_line_width(6)
            ctx.stroke()
            text(ctx, "4÷2 = 2", 720, ey + 195, 42 * ease_out_back(u2), GREEN, stroke=INK, sw=5)

        if u3 > 0:
            text(ctx, "→", 540, ey + 195, 44, GOLD, alpha=u3)
    else:
        k = ease_out_back((t - SNIP_T) / 0.35)
        text(ctx, "8  -  6  +  2  =  4", 540, ey + 135, 88 * k, GREEN, stroke=INK, sw=8)


def draw_wires_and_cards(ctx, t):
    """Draw 4 animated wires leading from the equation box to 4 option cards."""
    cards = [
        (55, 1140, 225, 430),
        (305, 1140, 225, 430),
        (555, 1140, 225, 430),
        (805, 1140, 225, 430),
    ]

    for i, (cx, cy, cw, ch) in enumerate(cards):
        col = WIRE_COLS[i]
        wx = cx + cw / 2
        top_y = 980
        bot_y = cy

        # Wire path from equation box to card
        snipped = (t >= SNIP_T) and (i == ANSWER)
        ctx.save()
        if snipped:
            # Snipped gap in middle of wire
            ctx.move_to(wx, top_y)
            ctx.line_to(wx - 12, (top_y + bot_y) / 2 - 22)
            ctx.move_to(wx + 12, (top_y + bot_y) / 2 + 22)
            ctx.line_to(wx, bot_y)
        else:
            ctx.move_to(wx, top_y)
            ctx.line_to(wx, bot_y)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(22)
        ctx.stroke()

        if snipped:
            ctx.move_to(wx, top_y)
            ctx.line_to(wx - 12, (top_y + bot_y) / 2 - 22)
            ctx.move_to(wx + 12, (top_y + bot_y) / 2 + 22)
            ctx.line_to(wx, bot_y)
        else:
            ctx.move_to(wx, top_y)
            ctx.line_to(wx, bot_y)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(12)
        ctx.stroke()

        # Live energy pulse racing down each wire before snip
        if t < SNIP_T:
            p = (t * 1.4 + i * 0.25) % 1.0
            py = top_y + (bot_y - top_y) * p
            ctx.new_path()
            ctx.arc(wx, py, 11, 0, 2 * math.pi)
            fill_outline(ctx, GOLD, 3)
        ctx.restore()

        # Card
        is_ans = (i == ANSWER)
        ok_glow = (t >= SNIP_T) and is_ans
        wrong_dim = (t >= SNIP_T) and not is_ans

        ctx.new_path()
        rrect(ctx, cx, cy, cw, ch, 26)
        fill_col = (0.78, 0.98, 0.80) if ok_glow else ((0.86, 0.88, 0.92) if wrong_dim else WHITE)
        fill_outline(ctx, fill_col, 6)

        if ok_glow:
            ctx.new_path()
            rrect(ctx, cx - 7, cy - 7, cw + 14, ch + 14, 30)
            ctx.set_source_rgba(*GREEN, 0.65 + 0.3 * math.sin(t * 7))
            ctx.set_line_width(11)
            ctx.stroke()

        # Top colored wire terminal badge (A, B, C, D or 1, 2, 3, 4)
        ctx.new_path()
        rrect(ctx, cx + 22, cy + 20, cw - 44, 54, 14)
        fill_outline(ctx, col, 4)
        text(ctx, f"WIRE {i + 1}", cx + cw / 2, cy + 47, 32, WHITE, stroke=INK, sw=5)

        # Big option number
        num_col = GREEN if ok_glow else (RED if wrong_dim else INK)
        text(ctx, OPTIONS[i], cx + cw / 2, cy + 235, 165, num_col, stroke=INK if ok_glow else None, sw=6)

        # Verdict badge at bottom of card
        if t >= SNIP_T:
            k = ease_out_back((t - SNIP_T) / 0.3)
            ctx.save()
            ctx.translate(cx + cw / 2, cy + ch - 52)
            ctx.scale(k, k)
            if is_ans:
                ctx.new_path()
                ctx.arc(0, 0, 34, 0, 2 * math.pi)
                fill_outline(ctx, GREEN, 5)
                ctx.move_to(-15, 2)
                ctx.line_to(-3, 14)
                ctx.line_to(17, -12)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(8)
                ctx.stroke()
            else:
                ctx.new_path()
                ctx.arc(0, 0, 34, 0, 2 * math.pi)
                fill_outline(ctx, RED, 5)
                ctx.set_source_rgb(1, 1, 1)
                ctx.set_line_width(8)
                for sx in (-1, 1):
                    ctx.move_to(-12 * sx, -12)
                    ctx.line_to(12 * sx, 12)
                ctx.stroke()
            ctx.restore()


def header(ctx, t):
    if t < COUNT_END:
        pulse = 1 + 0.025 * math.sin(t * 5.0)
        hl(ctx, 540, 88, 900 * pulse, 92, col=RED)
        text(ctx, "90% PICK WRONG! DEFUSE IT!", 540, 88, 58 * pulse, WHITE, stroke=INK, sw=7)
        text(ctx, "CUT WIRE 1, 2, 3 OR 4?", 540, 194, 52, GOLD, stroke=INK, sw=6)

        # Countdown bar
        left = clamp((COUNT_END - t) / COUNT_END)
        ctx.new_path()
        rrect(ctx, 130, 248, 820, 28, 14)
        fill_outline(ctx, (0.15, 0.18, 0.28), 4)
        if left > 0.02:
            ctx.new_path()
            rrect(ctx, 134, 252, max(20, 812 * left), 20, 10)
            ctx.set_source_rgb(*(GOLD if left > 0.4 else RED))
            ctx.fill()
    elif t < SNIP_T:
        hl(ctx, 540, 88, 780, 92, col=CYAN)
        text(ctx, "BODMAS / PEMDAS CHECK...", 540, 88, 60, INK)
        text(ctx, "MULTIPLY & DIVIDE FIRST!", 540, 194, 48, WHITE, stroke=INK, sw=6)
    elif t < PROMPT_T:
        k = ease_out_back((t - SNIP_T) / 0.35)
        hl(ctx, 540, 88, 840 * k, 96, col=GREEN)
        text(ctx, "WIRE 3 (4) DEFUSED IT!", 540, 88, 64 * k, WHITE, stroke=INK, sw=7)
        text(ctx, "DID YOU FALL FOR 11?", 540, 194, 50, GOLD, stroke=INK, sw=6)
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 88, 860 * k * pulse, 96)
        text(ctx, "WHAT DID YOU GET FIRST TRY?", 540, 88, 56 * k * pulse, INK)
        text(ctx, "11, 2, 4 OR 8? COMMENT!", 540, 194, 52, GOLD, stroke=INK, sw=6)

    ln.brand_badge(ctx, x=24, y=150, d=82)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    draw_bomb(ctx, 540, 510, t)
    draw_equation_zone(ctx, t)
    draw_wires_and_cards(ctx, t)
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
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.12)))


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=27,
                    breaks=[(SNIP_T - 0.35, SNIP_T + 0.25)], build=(4.2, COUNT_END))
    put(bed, 0, 0.5)

    # 6-second countdown ticks
    for k in range(6):
        freq = 1100 if k < 4 else 1480
        put(tone([freq], 0.09, 30, 0.28), 0.05 + k)

    # BODMAS step chimes
    put(tone([880], 0.25, 10, 0.28), COUNT_END + 0.1)
    put(tone([1046.5], 0.25, 10, 0.28), COUNT_END + 1.25)

    # Wire snip + Victory chime at SNIP_T
    sw = noise(0.20, 20, 77) * np.linspace(1, 0, int(SR * 0.20)) * 0.45
    put(sw, SNIP_T - 0.05)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.65, 5, 0.34), SNIP_T + j * 0.07)

    put(tone([784, 988, 1175], 1.0, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [
        ("p00_first", 0.0),
        ("p01_count", 3.2),
        ("p02_bodmas", 8.6),
        ("p03_defused", 10.5),
        ("p04_prompt", 13.5),
        ("p05_loop", 15.9),
    ]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: 8 - 2 x 3 + 4 / 2 = ? Defuse The Bomb! #shorts\n\n"
            "DESCRIPTION:\n"
            "90% solve left-to-right and pick 11 — use BODMAS / PEMDAS to cut the right wire!\n"
            "Comment Wire 1 (11), Wire 2 (2), Wire 3 (4) or Wire 4 (8)!\n\n"
            "#shorts #puzzle #mathpuzzle #bodmas #brainteaser #iqtest\n\n"
            "TAGS: bodmas puzzle, pemdas math riddle, defuse the bomb math, 8 - 2 x 3 + 4 / 2, viral math puzzle, iq test shorts, 90 percent fail, brainblitz\n\n"
            "PINNED COMMENT: Did you get 4 or fall for 11 on your first try? Comment below!\n"
        )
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
