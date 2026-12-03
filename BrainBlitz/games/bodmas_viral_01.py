"""Brain Blitz - Viral Tricky BODMAS / PEMDAS Equation in 6 Seconds (14.0s hard-cut loop, English only).

Equation: 8 / 2(2 + 2) = ?
Options : A) 1   B) 16   C) 8   D) 4
Timeline:
  0.0 - 2.0 : Instant hook ("95% FAIL THIS!") + equation + 4 options
  2.0 - 8.0 : 6-second ticking countdown (6 -> 1)
  8.0 - 10.0: Step 1 (Brackets first: 8 / 2(4))
 10.0 - 14.0: Step 2 (Left to right: 4 x 4 = 16) + B) 16 green glow + "1 OR 16? COMMENT BELOW!" + hard cut

Usage:
  python games/bodmas_viral_01.py --preview
  python games/bodmas_viral_01.py
"""
import math
import os
import subprocess
import sys
import wave

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import beats  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "bodmas_viral_01"
OUT = os.path.join(BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)

W, H, FPS, DUR = 1080, 1920, 30, 14.0
FONT = "Impact"
SR = 44100


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def text_c(ctx, s, x, y, size, col, sw=10, scale=1.0, alpha=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    ctx.move_to(-ext.width / 2 - ext.x_bearing, -ext.height / 2 - ext.y_bearing)
    ctx.text_path(s)
    if sw > 0:
        ctx.set_source_rgba(0, 0, 0, 0.9 * alpha)
        ctx.set_line_width(sw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    ctx.set_source_rgba(col[0], col[1], col[2], alpha)
    ctx.fill()
    ctx.restore()


def draw_frame(ctx, t):
    # Deep dark charcoal-blue background
    bg = cairo.LinearGradient(0, 0, 0, H)
    bg.add_color_stop_rgb(0.0, 0.04, 0.06, 0.14)
    bg.add_color_stop_rgb(0.5, 0.07, 0.10, 0.22)
    bg.add_color_stop_rgb(1.0, 0.03, 0.05, 0.11)
    ctx.set_source(bg)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    # Subtle animated grid
    ctx.set_source_rgba(0.25, 0.55, 0.95, 0.07)
    ctx.set_line_width(2)
    off = (t * 24) % 90
    for gx in range(-90, W + 90, 90):
        ctx.move_to(gx + off, 0)
        ctx.line_to(gx + off, H)
    for gy in range(0, H + 90, 90):
        ctx.move_to(0, gy)
        ctx.line_to(W, gy)
    ctx.stroke()

    # Floating subtle math symbols
    syms = ["+", "÷", "×", "=", "()", "÷", "+", "×"]
    for i, sym in enumerate(syms):
        sx = 110 + (i * 135) % 880
        sy = 260 + ((i * 210 + int(t * 28)) % 1350)
        text_c(ctx, sym, sx, sy, 54, (0.35, 0.65, 1.0), sw=0, alpha=0.10)

    # Top Hook (instant at t=0.0)
    pulse = 1.0 + 0.03 * math.sin(t * 6)
    text_c(ctx, "95% FAIL THIS!", W / 2, 215, 108, (1.0, 0.86, 0.12), sw=14, scale=pulse)
    text_c(ctx, "SOLVE IN 6 SECONDS!", W / 2, 315, 52, (1.0, 1.0, 1.0), sw=8)

    # Circular 6-second countdown timer (y=515)
    cx, cy, tr = W / 2, 515, 102
    if t < 8.0:
        rem = 6.0 if t < 2.0 else max(0.0, 8.0 - t)
        frac = rem / 6.0
        col = (0.20, 0.92, 0.55) if rem > 2.5 else (1.0, 0.28, 0.30)
        ctx.arc(cx, cy, tr + 10, 0, 2 * math.pi)
        ctx.set_source_rgb(0.10, 0.13, 0.24)
        ctx.fill()
        ctx.arc(cx, cy, tr, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(16)
        ctx.stroke()
        num = str(max(1, math.ceil(rem))) if t >= 2.0 else "6"
        text_c(ctx, num, cx, cy, 96, (1, 1, 1), sw=8)
    else:
        ctx.arc(cx, cy, tr + 10, 0, 2 * math.pi)
        ctx.set_source_rgb(0.12, 0.36, 0.22)
        ctx.fill()
        text_c(ctx, "ANSWER", cx, cy, 46, (0.45, 1.0, 0.65), sw=6)

    # Main Equation Card (y=700..975)
    rrect(ctx, 70, 700, W - 140, 275, 28)
    ctx.set_source_rgba(0.11, 0.15, 0.28, 0.96)
    ctx.fill_preserve()
    ctx.set_source_rgb(0.32, 0.65, 1.0)
    ctx.set_line_width(6)
    ctx.stroke()

    if t < 8.0:
        text_c(ctx, "8 ÷ 2(2 + 2) = ?", W / 2, 838, 102, (1.0, 1.0, 1.0), sw=10)
    elif t < 10.0:
        text_c(ctx, "STEP 1: BRACKETS FIRST", W / 2, 765, 44, (1.0, 0.86, 0.18), sw=6)
        text_c(ctx, "8 ÷ 2(4)", W / 2, 875, 112, (0.45, 0.92, 1.0), sw=10)
    else:
        text_c(ctx, "STEP 2: LEFT TO RIGHT (BODMAS)", W / 2, 765, 38, (1.0, 0.86, 0.18), sw=6)
        text_c(ctx, "4 × 4 = 16", W / 2, 875, 118, (0.35, 1.0, 0.55), sw=10)

    # 4 Clean Options (2x2 grid, y=1060..1360)
    opts = [
        ("A)  1", 110, 1060, False),
        ("B)  16", 570, 1060, True),
        ("C)  8", 110, 1230, False),
        ("D)  4", 570, 1230, False),
    ]
    for label, ox, oy, is_correct in opts:
        win = (t >= 10.0 and is_correct)
        dim = (t >= 10.0 and not is_correct)
        rrect(ctx, ox, oy, 400, 130, 22)
        if win:
            ctx.set_source_rgb(0.12, 0.62, 0.30)
            ctx.fill_preserve()
            ctx.set_source_rgb(0.45, 1.0, 0.65)
            ctx.set_line_width(8)
        elif dim:
            ctx.set_source_rgba(0.10, 0.13, 0.22, 0.55)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.30, 0.35, 0.48, 0.5)
            ctx.set_line_width(4)
        else:
            ctx.set_source_rgb(0.13, 0.17, 0.30)
            ctx.fill_preserve()
            ctx.set_source_rgb(0.45, 0.58, 0.82)
            ctx.set_line_width(5)
        ctx.stroke()
        text_c(ctx, label, ox + 200, oy + 65, 64, (1, 1, 1), sw=6, alpha=0.45 if dim else 1.0)

    # Bottom CTA (t >= 10.8)
    if t >= 10.8:
        text_c(ctx, "1 OR 16? COMMENT NOW!", W / 2, 1480, 64, (1.0, 0.86, 0.12), sw=10)


def env_tone(freqs, dur, decay, vol=1.0, harm=0.25):
    t = np.arange(int(SR * dur)) / SR
    s = sum(np.sin(2 * np.pi * f * t) + harm * np.sin(4 * np.pi * f * t) for f in freqs)
    return s * np.exp(-t * decay) * np.clip(t / 0.004, 0, 1) * vol / max(1, len(freqs))


def build_audio(wav_path):
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if i < n:
            mix[i:j] += sig[:j - i] * vol

    bed = beats.music_bed(DUR, style="marimba", beat_no=10, seed=4, breaks=[(8.0, 10.0)], build=(6.0, 8.0))
    put(bed, 0.0, 0.50)
    # Ticking clock during 6s countdown (t=2..7)
    for sec in range(2, 8):
        hi = sec >= 6
        put(env_tone([2400 if hi else 1750], 0.08, 70, 0.32, harm=0.5), sec)
    # Step 1 & Answer dings
    put(env_tone([880, 1320], 0.35, 8, 0.35), 8.0)
    put(env_tone([1046.5, 1318.5, 1568.0], 0.55, 6, 0.45), 10.0)

    peak = np.max(np.abs(mix)) or 1.0
    if peak > 0.92:
        mix = mix / peak * 0.92
    pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2")
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def render(preview=False):
    if preview:
        for name, ts in [("p00_hook.png", 0.0), ("p01_timer.png", 5.0), ("p02_step1.png", 8.5), ("p03_ans.png", 12.0)]:
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_frame(cairo.Context(surf), ts)
            surf.write_to_png(os.path.join(OUT, name))
        print(f"previews in {OUT}")
        return

    wav_path = os.path.join(OUT, f"{NAME}.wav")
    mp4_path = os.path.join(OUT, f"{NAME}.mp4")
    build_audio(wav_path)

    total = int(FPS * DUR)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", wav_path, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-shortest", mp4_path,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for fi in range(total):
        draw_frame(ctx, fi / FPS)
        proc.stdin.write(surf.get_data())
        if fi % 60 == 0:
            print(f"frame {fi}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    if proc.returncode:
        raise SystemExit(proc.returncode)
    print(f"done: {mp4_path}")


if __name__ == "__main__":
    render(preview="--preview" in sys.argv)
