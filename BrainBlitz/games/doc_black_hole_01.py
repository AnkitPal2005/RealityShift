"""Brain Blitz doc_black_hole_01 - "What Happens Inside a Black Hole?" (16:9, 4:00 / 240s, English-only).

3D Blender Cycles / Zack D. Films-style Physics Mini-Documentary:
  Uses 6 1080p 3D-rendered physics simulation plates composited with smooth camera motion,
  animated volumetric particles, live telemetry HUD, animated chronometer hands, and callouts.

Usage:  python games/doc_black_hole_01.py --preview   -> 6 chapter stills + thumbnail.png + chapters.txt
        python games/doc_black_hole_01.py             -> full 4-minute 1920x1080 MP4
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
from lanes import clamp, ease, rrect, text  # noqa: E402
from shade import orb, soft  # noqa: E402

NAME = "doc_black_hole_01"
OUT = os.path.join(_BASE, "output", NAME)
ASSETS = os.path.join(OUT, "assets")
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
SR = ln.SR

WHITE = (0.96, 0.97, 0.99)
SILVER = (0.78, 0.84, 0.92)
GOLD = (1.00, 0.82, 0.28)
ORANGE = (1.00, 0.45, 0.14)
CRIMSON = (0.96, 0.24, 0.30)
CYAN = (0.24, 0.86, 1.00)
GREEN = (0.22, 0.88, 0.56)
INK = (0.02, 0.03, 0.06)

CHAPTERS = [
    ("1. THE FALL INTO NOTHINGNESS", 25.0, "WHAT IF YOU FELL INTO A BLACK HOLE?", "ch1_fall.png"),
    ("2. BENDING SPACETIME", 40.0, "MASS WARPS THE FABRIC OF THE UNIVERSE", "ch2_spacetime.png"),
    ("3. TIME DILATION", 45.0, "GRAVITY LITERALLY SLOWS DOWN TIME", "ch3_time_dilation.png"),
    ("4. THE EVENT HORIZON", 45.0, "EVEN LIGHT CANNOT ESCAPE PAST HERE", "ch4_event_horizon.png"),
    ("5. SPAGHETTIFICATION", 45.0, "TIDAL FORCES STRETCH MATTER INTO ATOMS", "ch5_spaghettification.png"),
    ("6. SINGULARITY & RECAP", 40.0, "WHERE KNOWN PHYSICS BREAKS DOWN", "ch6_singularity.png"),
]

CH_STARTS = []
_acc = 0.0
for _, d, _, _ in CHAPTERS:
    CH_STARTS.append(_acc)
    _acc += d
DUR = _acc  # 240.0 s = 4:00

_RNG = random.Random(77)
_DUST = [(_RNG.uniform(0, W), _RNG.uniform(0, H), _RNG.uniform(1.0, 2.8), _RNG.uniform(10, 32)) for _ in range(55)]

_SURFS = {}


def get_plate(fname):
    if fname not in _SURFS:
        _SURFS[fname] = cairo.ImageSurface.create_from_png(os.path.join(ASSETS, fname))
    return _SURFS[fname]


def ttext(ctx, s, x, y, size, fill, stroke=INK, sw=4, align="c"):
    if align == "l":
        x += ln.text_w(ctx, s, size) / 2
    elif align == "r":
        x -= ln.text_w(ctx, s, size) / 2
    return text(ctx, s, x, y, size, fill, stroke=stroke, sw=sw)


def glass_panel(ctx, x, y, w, h, rad=18, col=(0.04, 0.06, 0.12), alpha=0.78, border=CYAN):
    ctx.save()
    rrect(ctx, x, y, w, h, rad)
    g = cairo.LinearGradient(x, y, x, y + h)
    g.add_color_stop_rgba(0.0, col[0] + 0.04, col[1] + 0.05, col[2] + 0.08, alpha)
    g.add_color_stop_rgba(1.0, col[0], col[1], col[2], min(0.92, alpha + 0.10))
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgba(*border, 0.42)
    ctx.set_line_width(2.0)
    ctx.stroke()
    ctx.new_path()
    ctx.move_to(x + rad, y + 2)
    ctx.line_to(x + w - rad, y + 2)
    ctx.set_source_rgba(1, 1, 1, 0.18)
    ctx.set_line_width(1.5)
    ctx.stroke()
    ctx.restore()


def draw_plate(ctx, fname, zoom=1.0, pan_x=0.0, pan_y=0.0, alpha=1.0):
    surf = get_plate(fname)
    ctx.save()
    ctx.translate(W * 0.5 + pan_x, H * 0.5 + pan_y)
    ctx.scale(zoom, zoom)
    ctx.translate(-W * 0.5, -H * 0.5)
    ctx.set_source_surface(surf, 0, 0)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def draw_dust(ctx, t):
    for dx, dy, dr, sp in _DUST:
        px = (dx - t * sp) % W
        py = (dy + math.sin(t * 0.8 + dx) * 16) % H
        soft(ctx, px, py, dr * 2.2, dr * 2.2, GOLD if int(dx) % 3 == 0 else CYAN, 0.12)


def draw_arrow(ctx, x0, y0, x1, y1, col, lw=5.5):
    ctx.new_path()
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    hl = lw * 3.0
    ctx.new_path()
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - hl * math.cos(ang - 0.45), y1 - hl * math.sin(ang - 0.45))
    ctx.line_to(x1 - hl * math.cos(ang + 0.45), y1 - hl * math.sin(ang + 0.45))
    ctx.close_path()
    ctx.fill()


def callout(ctx, px, py, lx, ly, label, col=WHITE):
    soft(ctx, px, py, 14, 14, col, 0.6)
    ctx.new_path()
    ctx.arc(px, py, 5.5, 0, math.tau)
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.new_path()
    ctx.move_to(px, py)
    ctx.line_to(lx, ly)
    ctx.line_to(lx + (110 if lx >= px else -110), ly)
    ctx.set_source_rgba(*col, 0.88)
    ctx.set_line_width(2.5)
    ctx.stroke()
    align = "l" if lx >= px else "r"
    tx = lx + (12 if lx >= px else -12)
    ttext(ctx, label, tx, ly - 18, 25, col, stroke=INK, sw=4, align=align)


def draw_clock_hands(ctx, cx, cy, r, val, col):
    sec_ang = val * math.tau - math.pi / 2
    min_ang = (val / 60.0) * math.tau - math.pi / 2
    for ang, len_k, lw, c in ((min_ang, 0.52, 6.0, WHITE), (sec_ang, 0.74, 3.6, col)):
        ctx.new_path()
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.cos(ang) * (r * len_k), cy + math.sin(ang) * (r * len_k))
        ctx.set_source_rgb(*c)
        ctx.set_line_width(lw)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    orb(ctx, cx, cy, 8, 8, WHITE, edge=0)


def draw_header(ctx, ch_idx, t):
    title, _, sub, _ = CHAPTERS[ch_idx]
    glass_panel(ctx, 44, 24, W - 88, 102, rad=18, border=CYAN, alpha=0.72)
    ttext(ctx, title, 82, 60, 38, GOLD, stroke=INK, sw=5, align="l")
    ttext(ctx, sub, 82, 100, 24, CYAN, stroke=INK, sw=4, align="l")
    prog = clamp(t / DUR)
    ttext(ctx, "PHYSICS DOCUMENTARY", W - 82, 58, 23, SILVER, stroke=INK, sw=3, align="r")
    rrect(ctx, W - 420, 86, 338, 15, 7)
    ctx.set_source_rgba(0.14, 0.19, 0.30, 0.85)
    ctx.fill()
    rrect(ctx, W - 416, 89, max(16, 330 * prog), 9, 4)
    ctx.set_source_rgb(*ORANGE)
    ctx.fill()


def draw_frame(ctx, t):
    ch_idx = 0
    for i, st in enumerate(CH_STARTS):
        if t >= st:
            ch_idx = i
    tl = t - CH_STARTS[ch_idx]
    dur = CHAPTERS[ch_idx][1]
    u = clamp(tl / dur)
    fname = CHAPTERS[ch_idx][3]

    # Subtle 3D camera push-in / drift per chapter
    zoom = 1.0 + 0.065 * ease(u)
    pan_x = math.sin(tl * 0.18) * 14.0
    pan_y = math.cos(tl * 0.14) * 8.0
    if ch_idx == 4:
        # Micro-tremor in Spaghettification
        pan_x += math.sin(t * 28.0) * 2.2 * u
        pan_y += math.cos(t * 34.0) * 2.2 * u

    ctx.set_source_rgb(*INK)
    ctx.paint()
    draw_plate(ctx, fname, zoom=zoom, pan_x=pan_x, pan_y=pan_y, alpha=1.0)

    # Smooth 0.6s cross-fade from previous chapter
    if ch_idx > 0 and tl < 0.6:
        prev_fname = CHAPTERS[ch_idx - 1][3]
        draw_plate(ctx, prev_fname, zoom=1.065, alpha=1.0 - (tl / 0.6))

    draw_dust(ctx, t)
    draw_header(ctx, ch_idx, t)

    if ch_idx == 0:
        # Live Telemetry HUD on bottom-left
        glass_panel(ctx, 64, 845, 650, 170, rad=18, border=CYAN, alpha=0.80)
        ttext(ctx, "LIVE TELEMETRY  |  EVENT HORIZON APPROACH", 96, 882, 21, CYAN, stroke=INK, sw=3, align="l")
        vel = int(1400 + 52000 * ease(u))
        g_force = 14.2 + 920.0 * (u ** 2)
        dist_rs = 4.10 - 3.05 * ease(u)
        ttext(ctx, f"VELOCITY: {vel:,} KM/S", 96, 928, 27, GOLD, stroke=INK, sw=4, align="l")
        ttext(ctx, f"GRAVITY: {g_force:,.1f} G", 96, 974, 27, ORANGE, stroke=INK, sw=4, align="l")
        ttext(ctx, f"DISTANCE: {dist_rs:.2f} Rs", 430, 928, 27, WHITE, stroke=INK, sw=4, align="l")
        ttext(ctx, "ESCAPE: IMPOSSIBLE", 430, 974, 25, CRIMSON, stroke=INK, sw=4, align="l")

    elif ch_idx == 1:
        # Labels above the 3D Earth, Sun, and Black Hole
        labels = [
            (360, 255, "EARTH", "1.0 EARTH MASS", CYAN),
            (960, 215, "OUR SUN", "333,000 EARTH MASSES", GOLD),
            (1560, 255, "BLACK HOLE", "MILLIONS OF SUNS", ORANGE),
        ]
        for lx, ly, nm, sub, col in labels:
            text(ctx, nm, lx, ly, 40, col, stroke=INK, sw=6)
            text(ctx, sub, lx, ly + 44, 22, SILVER, stroke=INK, sw=4)
        glass_panel(ctx, 470, 955, 980, 68, rad=16, border=CYAN, alpha=0.76)
        text(ctx, "MORE MASS  =  DEEPER SPACETIME CURVATURE", 960, 989, 30, WHITE, stroke=INK, sw=4)

    elif ch_idx == 2:
        # Animated clock hands positioned inside the two 3D chronometer dials on the right
        my_sec = tl * 0.35
        earth_yrs = int(tl * 4.2)
        earth_days = int((tl * 4.2 * 365) % 365)
        # Dial centers follow subtle zoom/pan around (1258, 524) and (1642, 524)
        cx1 = W * 0.5 + (1258 - W * 0.5) * zoom + pan_x
        cy1 = H * 0.5 + (524 - H * 0.5) * zoom + pan_y
        cx2 = W * 0.5 + (1642 - W * 0.5) * zoom + pan_x
        cy2 = H * 0.5 + (524 - H * 0.5) * zoom + pan_y
        draw_clock_hands(ctx, cx1, cy1, 132 * zoom, my_sec / 60.0, CYAN)
        draw_clock_hands(ctx, cx2, cy2, 132 * zoom, tl * 1.4, GOLD)

        glass_panel(ctx, 1110, 745, 310, 108, rad=14, border=CYAN, alpha=0.82)
        text(ctx, "YOUR CLOCK (1.6 Rs)", 1265, 777, 24, CYAN, stroke=INK, sw=4)
        text(ctx, f"00:00:{my_sec:04.1f}", 1265, 820, 32, WHITE, stroke=INK, sw=4)

        glass_panel(ctx, 1480, 745, 310, 108, rad=14, border=GOLD, alpha=0.82)
        text(ctx, "EARTH CLOCK", 1635, 777, 24, GOLD, stroke=INK, sw=4)
        text(ctx, f"{earth_yrs:03d} YRS {earth_days:03d} D", 1635, 820, 30, WHITE, stroke=INK, sw=4)

        glass_panel(ctx, 790, 935, 980, 68, rad=16, border=GOLD, alpha=0.80)
        text(ctx, "STRONGER GRAVITY  =  SLOWER TIME  (RELATIVITY)", 1280, 969, 30, WHITE, stroke=INK, sw=4)

    elif ch_idx == 3:
        callout(ctx, 960, 315, 1280, 215, "PHOTON RING (LIGHT ORBITING)", GOLD)
        callout(ctx, 845, 455, 560, 215, "EVENT HORIZON (TRAPPED LIGHT)", CRIMSON)
        glass_panel(ctx, 360, 945, 1200, 70, rad=16, border=GOLD, alpha=0.80)
        text(ctx, "OUTSIDE: GRAVITY BENDS LIGHT  |  INSIDE: LIGHT CANNOT ESCAPE", 960, 980, 30, GOLD, stroke=INK, sw=4)

    elif ch_idx == 4:
        glass_panel(ctx, 54, 146, 760, 108, rad=18, border=CRIMSON, alpha=0.82)
        ttext(ctx, "TIDAL GRAVITY STRETCHES EVERY ATOM", 86, 184, 30, CRIMSON, stroke=INK, sw=4, align="l")
        ttext(ctx, "GRAVITY AT YOUR FEET IS 100X STRONGER THAN YOUR HEAD", 86, 224, 22, WHITE, stroke=INK, sw=4, align="l")

        draw_arrow(ctx, 180, 325, 290, 345, GOLD, lw=5.5)
        ttext(ctx, "HEAD PULL: 100 G", 170, 320, 24, GOLD, stroke=INK, sw=4, align="r")
        draw_arrow(ctx, 740, 815, 1020, 765, CRIMSON, lw=8.0)
        ttext(ctx, "FEET PULL: 10,000 G", 725, 822, 27, CRIMSON, stroke=INK, sw=4, align="r")

    else:
        callout(ctx, 572, 552, 460, 235, "SINGULARITY (INFINITE DENSITY)", WHITE)
        callout(ctx, 690, 785, 690, 905, "EVENT HORIZON", GOLD)

        glass_panel(ctx, 930, 195, 920, 795, rad=24, border=CYAN, alpha=0.84)
        text(ctx, "KEY PHYSICS TAKEAWAYS", 1390, 265, 40, GOLD, stroke=INK, sw=5)
        rows = [
            "1. MASS WARPS THE FABRIC OF SPACETIME",
            "2. EXTREME GRAVITY SLOWS DOWN TIME",
            "3. EVENT HORIZON TRAPS EVEN LIGHT",
            "4. TIDAL FORCES CAUSE SPAGHETTIFICATION",
            "5. SINGULARITY = INFINITE DENSITY CORE",
        ]
        for k, r in enumerate(rows):
            appear = clamp((tl - k * 1.4) / 0.8)
            if appear > 0.01:
                yy = 380 + k * 96 + (1.0 - appear) * 16
                orb(ctx, 990, yy, 10, 10, CYAN if k % 2 == 0 else GOLD, edge=0)
                ttext(ctx, r, 1022, yy, 29, WHITE if k % 2 else CYAN, stroke=INK, sw=4, align="l")
        text(ctx, "SUBSCRIBE FOR BIOLOGY, CHEMISTRY & MATH DOCS!", 1390, 920, 27, GREEN, stroke=INK, sw=4)


def write_chapters():
    lines = []
    for (title, _, _, _), st in zip(CHAPTERS, CH_STARTS):
        mm, ss = divmod(int(st), 60)
        lines.append(f"{mm:02d}:{ss:02d} {title}")
    p = os.path.join(OUT, "chapters.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"wrote {p}")


def build_audio():
    """Deep cinematic space ambient pad + subtle heartbeat pulse + chapter chimes."""
    wav = os.path.join(OUT, "audio.wav")
    n = int(DUR * SR)
    tt = np.arange(n, dtype=np.float64) / SR
    pad = (
        0.26 * np.sin(2 * np.pi * 73.42 * tt)
        + 0.18 * np.sin(2 * np.pi * 110.0 * tt + 0.4)
        + 0.12 * np.sin(2 * np.pi * 174.61 * tt + 0.9 * np.sin(2 * np.pi * 0.12 * tt))
        + 0.08 * np.sin(2 * np.pi * 261.63 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.08 * tt))
    )
    pulse = np.exp(-((tt % 1.2) * 8.0)) * np.sin(2 * np.pi * 55.0 * tt) * 0.28
    mix_arr = pad + pulse
    for st in CH_STARTS[1:]:
        sig = ln.tone([587.33, 880.0], 0.45, 6, 0.26)
        i = int(st * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix_arr[i:j] += sig[:j - i]
    ln._lane_finish(mix_arr, wav)
    return wav


def render():
    write_chapters()
    wav = build_audio()
    mp4 = os.path.join(OUT, f"{NAME}.mp4")
    frames = int(DUR * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", wav,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k", "-shortest", mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(frames):
        draw_frame(ctx, f / FPS)
        proc.stdin.write(surf.get_data())
        if f % (FPS * 30) == 0:
            print(f"  {f / FPS:5.1f}s / {DUR:.1f}s")
    proc.stdin.close()
    proc.wait()
    print(f"rendered {mp4}")


def preview():
    write_chapters()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for i, st in enumerate(CH_STARTS):
        draw_frame(ctx, st + 8.5)
        p = os.path.join(OUT, f"preview_ch{i}.png")
        surf.write_to_png(p)
        print(f"wrote {p}")

    # Dedicated high-contrast 16:9 3D thumbnail
    draw_plate(ctx, "ch1_fall.png", zoom=1.04)
    text(ctx, "INSIDE A BLACK HOLE", 960, 125, 108, GOLD, stroke=INK, sw=12)
    text(ctx, "WHAT REALLY HAPPENS?", 960, 232, 60, WHITE, stroke=INK, sw=9)
    tp = os.path.join(OUT, "thumbnail.png")
    surf.write_to_png(tp)
    print(f"wrote {tp}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        preview()
    else:
        render()
