"""Mohalla Jugaad: the 2.4 s TV-style title intro with its own jingle, reused by every episode.

    python intro.py <episode_name> "EP 1"      ->  output/<episode>/<episode>_tv.mp4 (intro + episode)

Uncle, Bhaiya and Chotu pop up one by one on a sunburst, the MOHALLA JUGAAD logo slams in, the episode badge
lands, a white flash cuts into the episode. The jingle is synthesised here, so the tune is ours."""
import math
import os
import subprocess
import sys
import wave

import cairo
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
import dr_cast as dc  # noqa: E402
from dr_cast import person  # noqa: E402
from hackguy import GOLD, INK, WHITE, clamp, ease, sh, text  # noqa: E402
from lanes import SR, ease_out_back, noise, tone  # noqa: E402
from core.engine import glow, hexc  # noqa: E402

W, H, FPS, DUR = 1080, 1920, 30, 2.4
POPS = ((0.00, "uncle", 220, 2080), (0.12, "chotu", 870, 2110), (0.26, "hacker", 540, 2150))
T_LOGO, T_BADGE, T_FLASH = 0.55, 0.95, 2.10


def burst(ctx, t):
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 1300)
    for at, c in ((0, "#FFB04A"), (0.35, "#E0508A"), (0.75, "#4A2A8A"), (1, "#1A1440")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.paint()
    ctx.save()
    ctx.translate(540, 900)
    ctx.rotate(t * 0.35)
    for k in range(18):                                                       # turning rays
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 1800, k * math.tau / 18, k * math.tau / 18 + math.tau / 36)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.07)
        ctx.fill()
    ctx.restore()
    for k in range(26):                                                       # floating sparks
        u = (t * 0.5 + k / 26) % 1
        sh.soft(ctx, (k * 197) % W, 1900 - 1700 * u, 6, 6, (1, 0.95, 0.8), 0.7 * (1 - u))


def logo(ctx, t):
    q = t - T_LOGO
    if q < 0:
        return
    s = 2.4 - 1.4 * ease_out_back(clamp(q / 0.28))                            # slams down from big
    ctx.save()
    ctx.translate(540, 470)
    ctx.scale(s * 1.25, s * 1.25)
    ctx.rotate(-0.05)
    sh.soft(ctx, 0, 0, 470, 170, (0.05, 0.02, 0.12), 0.75)
    text(ctx, "MOHALLA", 0, -62, 104, WHITE, INK, 20)
    text(ctx, "JUGAAD", 0, 54, 168, GOLD, INK, 24)
    sw = clamp((q - 0.30) / 0.45)                                             # light sweep across the letters
    if 0 < sw < 1:
        sh.soft(ctx, -420 + 840 * sw, 0, 60, 150, (1, 1, 1), 0.55, 0.4)
    for x, ang in ((-330, 0), (330, math.pi)):                                # </> brackets
        ctx.save()
        ctx.translate(x, 54)
        ctx.rotate(ang)
        for w, c in ((22, INK), (12, hexc("#3ADFFF"))):
            ctx.move_to(24, -46)
            ctx.line_to(-20, 0)
            ctx.line_to(24, 46)
            ctx.set_source_rgb(*c)
            ctx.set_line_width(w)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
        ctx.restore()
    ctx.restore()


def badge(ctx, t, ep):
    q = t - T_BADGE
    if q < 0:
        return
    s = ease_out_back(clamp(q / 0.3))
    ctx.save()
    ctx.translate(820, 720)
    ctx.rotate(0.12)
    ctx.scale(s, s)
    sh.box(ctx, -120, -50, 240, 100, 50, (0.90, 0.16, 0.22), edge=0)
    text(ctx, ep, 0, 2, 70, WHITE, INK, 12)
    ctx.restore()


def frame(ctx, t, ep):
    burst(ctx, t)
    glow(ctx, 540, 1250, 700, hexc("#FFE6A0"), 0.35)
    for at, who, x, base in POPS:                                                # waist-up pop-ups, last one in front
        q = t - at
        if q < 0:
            continue
        rise = ease_out_back(clamp(q / 0.35))
        sc = {"hacker": 1.35, "uncle": 1.25, "chotu": 1.15}[who]
        mood = {"hacker": "joy", "uncle": "firm", "chotu": "joy"}[who]
        arms = {"hacker": ("wave", "stand"), "uncle": ("hips", "hips"), "chotu": ("cheer", "cheer")}[who]
        kinds = {"hacker": ("open", "relaxed"), "uncle": ("relaxed", "relaxed"), "chotu": ("fist", "fist")}[who]
        y = base + 1100 * (1 - rise)
        person(ctx, x, y, sc, t, who, mood, arms[0], arms[1], kinds, look=(0, 0))
    logo(ctx, t)
    badge(ctx, t, ep)
    if t >= T_FLASH:                                                          # white flash into the episode
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(1, 1, 1, clamp((t - T_FLASH) / 0.2))
        ctx.fill()


def jingle(path):
    n = int(SR * DUR)
    out = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        out[i:j] += sig[:j - i] * vol

    sw = noise(0.5, 6, 3)
    put(sw * np.linspace(0, 1, len(sw)) ** 2, 0.0, 0.35)                      # rising whoosh
    for (at, *_), f in zip(POPS, (523, 659, 784)):                            # pop per character: C5 E5 G5
        put(tone([f, f * 2], 0.22, 14, 0.8), at, 0.9)
    put(tone([131, 262], 0.9, 3.5, 1.0, 0.6), T_LOGO, 1.0)                    # logo hit: bass + C major chord
    put(tone([523, 659, 784, 1047], 0.9, 3.0, 1.0, 0.4), T_LOGO, 0.9)
    put(noise(0.12, 2, 7) * np.exp(-np.arange(int(SR * 0.12)) / SR * 30), T_LOGO, 0.6)
    put(tone([1568, 2093], 0.5, 7, 0.8), T_BADGE, 0.7)                        # badge ding
    for k, f in enumerate((784, 880, 1047, 1319)):                            # little tag melody: G A C E
        put(tone([f], 0.24, 9, 0.8, 0.5), 1.25 + 0.15 * k, 0.75)
    for k in range(int(DUR / 0.125)):                                         # shaker on eighths
        put(noise(0.05, 1, k) * np.exp(-np.arange(int(SR * 0.05)) / SR * 80), 0.125 * k, 0.18)
    out = np.tanh(out / (np.max(np.abs(out)) + 1e-9) * 1.3)
    out *= np.clip(np.linspace(DUR, 0, n) / 0.12, 0, 1)
    with wave.open(path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((out / np.max(np.abs(out)) * 0.9 * 32767).astype(np.int16).tobytes())


def render(episode, ep):
    out = os.path.join(BASE, "output", episode)
    wav, mp4 = os.path.join(out, "intro.wav"), os.path.join(out, "intro.mp4")
    jingle(wav)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-2:LRA=9", "-ar", "48000",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", mp4], stdin=subprocess.PIPE)
    for f in range(round(DUR * FPS)):
        frame(ctx, f / FPS, ep)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    frame(ctx, 1.6, ep)
    surf.write_to_png(os.path.join(out, "intro_still.png"))
    body = os.path.join(out, episode + ".mp4")
    tv = os.path.join(out, episode + "_tv.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-i", body, "-filter_complex", "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]",
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-movflags", "+faststart", tv], check=True)
    print("done:", tv)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "EP 0")
