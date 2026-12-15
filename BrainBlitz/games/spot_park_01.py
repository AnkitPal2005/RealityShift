"""Brain Blitz - Puppy Park Spot the Difference (11.5s, English-only global).

A new world (not the living room with sitting puppies of spot_puppy_01): a sunny park where the dogs are seen from the
side and keep moving from frame 0 - one sprints after a ball, one leaps for a frisbee, one naps under the tree.

Tiered 3 differences (Easy -> Medium -> Hard):
  1. EASY   (300, 120): the kite is red in A, blue in B
  2. MEDIUM (466, 442): the sprinting dog's yellow bandana is missing in B
  3. HARD   (872, 556): the last duckling on the pond is missing in B

Usage:  python games/spot_park_01.py            -> output/spot_park_01/spot_park_01.mp4
        python games/spot_park_01.py --preview  -> preview stills only
"""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import spot_diff as sd  # noqa: E402

sd.NAME = "spot_park_01"
sd.OUT = os.path.join(sd.BASE, "output", sd.NAME)
os.makedirs(sd.OUT, exist_ok=True)
BEAT_NO = 54
STYLE = "marimba"
sd.DUR = 11.5
sd.PUZZLE_END = 6.0
LOOP_T = 10.9
sd.PROMPT_TIMER = "HOW MANY DID YOU FIND? 1, 2 OR 3?"
sd.PROMPT_END = "COMMENT 1, 2 OR 3!"
sd.DIFFS = [
    (300, 120, 78, 6.6, "EASY"),
    (466, 442, 52, 7.6, "MEDIUM"),
    (872, 556, 34, 8.6, "HARD!"),
]
sd.MAG_POS = (800, 250)

lin, rrect, text_c = sd.lin, sd.rrect, sd.text_c
INK = (0.16, 0.11, 0.08)


def puzzle_header(ctx, t, alpha=1.0):
    pulse = 1 + 0.025 * math.sin(t * 5)
    text_c(ctx, "99% MISS #3!", sd.W / 2, 128, 96, (1, 0.88, 0.15), sw=12, scale=pulse, alpha=alpha)
    text_c(ctx, "FIND 3 DIFFERENCES IN 6 SECONDS", sd.W / 2, 205, 46, (1, 1, 1), sw=8, alpha=alpha)


def oval(ctx, x, y, rx, ry, col, lw=3.5, a=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.scale(rx, ry)
    ctx.new_path()
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(*col)
    if lw:
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(lw)
        ctx.stroke()
    else:
        ctx.fill()


def leg(ctx, x, y, a, ln, col, w=15):
    """One leg from the hip, swung by angle a, outlined."""
    ex, ey = x + ln * math.sin(a), y + ln * math.cos(a)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for c, lw in ((INK, w + 7), (col, w)):
        ctx.set_source_rgb(*c)
        ctx.set_line_width(lw)
        ctx.move_to(x, y)
        ctx.line_to(ex, ey)
        ctx.stroke()


def dog(ctx, x, y, s, fur, light, ear, t, mode="run", flip=False, bandana=None, floppy=True, tilt=0.0):
    """Side-view cartoon dog facing +x. mode: run (legs gallop) | leap (legs stretched)."""
    dark = tuple(c * 0.82 for c in fur)
    bob = 5 * math.sin(t * 16) if mode == "run" else 0
    ctx.save()
    ctx.translate(x, y + bob)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(tilt)
    g = math.sin(t * 16 + 1.2)                                # already mid-stride at t = 0
    swing = {"run": (0.85 * g, -0.75 * g, -0.85 * g, 0.75 * g), "leap": (-1.15, -0.95, 1.1, 0.9)}[mode]
    leg(ctx, -48, 18, swing[1], 46, dark)                      # far legs
    leg(ctx, 44, 18, swing[3], 46, dark)
    wag = 0.35 * math.sin(t * 14)                              # tail
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for c, lw in ((INK, 20), (fur, 13)):
        ctx.set_source_rgb(*c)
        ctx.set_line_width(lw)
        ctx.move_to(-66, -6)
        ctx.curve_to(-88, -18, -98, -38, -92 + 22 * wag, -62)
        ctx.stroke()
    oval(ctx, 0, 0, 72, 34, fur)                               # body, pale belly
    ctx.save()
    ctx.translate(4, 15)
    ctx.scale(50, 14)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(*light)
    ctx.fill()
    leg(ctx, -42, 18, swing[0], 48, fur)                       # near legs
    leg(ctx, 50, 18, swing[2], 48, fur)
    oval(ctx, 64, -22, 24, 26, fur, 0)                         # neck
    oval(ctx, 86, -48, 35, 32, fur)                            # head
    oval(ctx, 114, -38, 21, 15, light)                         # snout
    oval(ctx, 131, -45, 7.5, 6.5, (0.10, 0.08, 0.08), 0)
    ctx.move_to(112, -28)                                      # open mouth and tongue
    ctx.curve_to(120, -14, 106, -6, 104, -26)
    ctx.close_path()
    ctx.set_source_rgb(0.96, 0.42, 0.50)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(2.5)
    ctx.stroke()
    oval(ctx, 94, -56, 5.5, 7, (0.08, 0.06, 0.06), 0)
    oval(ctx, 96, -59, 2, 2.4, (1, 1, 1), 0)
    if floppy:
        oval(ctx, 66, -46, 12, 25, ear, 3.5, 0.35 + 0.22 * math.sin(t * 16 + 1))
    else:
        ctx.move_to(60, -66)
        ctx.line_to(64, -104)
        ctx.line_to(88, -78)
        ctx.close_path()
        ctx.set_source_rgb(*ear)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3.5)
        ctx.stroke()
    if bandana:
        ctx.move_to(44, -32)
        ctx.curve_to(54, -16, 70, -10, 88, -14)
        ctx.line_to(62, 22)
        ctx.close_path()
        ctx.set_source_rgb(*bandana)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.restore()


def sleeper(ctx, x, y, s, t):
    """Grey puppy curled up asleep; only the breathing moves."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * (1 + 0.03 * math.sin(t * 2.4)))
    oval(ctx, 0, -24, 66, 34, (0.62, 0.64, 0.70))
    oval(ctx, -40, -4, 30, 10, (0.52, 0.54, 0.60))
    oval(ctx, 48, -20, 32, 27, (0.70, 0.72, 0.78))
    oval(ctx, 70, -10, 16, 11, (0.94, 0.94, 0.96))
    oval(ctx, 82, -14, 6, 5, (0.1, 0.08, 0.08), 0)
    oval(ctx, 30, -30, 11, 22, (0.42, 0.44, 0.50), 3.5, 0.5)
    ctx.arc(58, -27, 7, 0.2, math.pi - 0.2)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.restore()


def tree(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-20, 0)
    ctx.curve_to(-10, -60, -12, -120, -16, -170)
    ctx.line_to(18, -170)
    ctx.curve_to(12, -110, 12, -50, 26, 0)
    ctx.close_path()
    ctx.set_source_rgb(0.50, 0.33, 0.20)
    ctx.fill()
    for dx, dy, r, c in ((-56, -185, 56, (0.22, 0.52, 0.26)), (58, -190, 58, (0.22, 0.52, 0.26)),
                         (0, -235, 72, (0.28, 0.62, 0.31)), (-24, -180, 50, (0.28, 0.62, 0.31)),
                         (28, -205, 46, (0.38, 0.72, 0.38))):
        oval(ctx, dx, dy, r, r * 0.88, c, 0)
    ctx.restore()


def kite(ctx, x, y, t, c1, c2):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.35 + 0.07 * math.sin(t * 2.2))
    ctx.set_line_width(3)
    ctx.set_source_rgba(1, 1, 1, 0.9)
    ctx.move_to(0, 58)
    ctx.curve_to(16, 90, -14, 110, 6, 140)
    ctx.stroke()
    for k, yy in enumerate((82, 108, 134)):
        oval(ctx, 2 + 6 * math.sin(t * 4 + k), yy, 9, 5, c2, 0)
    pts = ((0, -56), (42, -6), (0, 58), (-42, -6))
    for a, b, c in ((0, 1, c1), (1, 2, c2), (2, 3, c1), (3, 0, c2)):
        ctx.move_to(0, -6)
        ctx.line_to(*pts[a])
        ctx.line_to(*pts[b])
        ctx.close_path()
        ctx.set_source_rgb(*c)
        ctx.fill()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.restore()


def duck(ctx, x, y, s, t, seed, col, beak=(1.0, 0.55, 0.12)):
    y += 1.5 * math.sin(t * 2.5 + seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-27, -10)
    ctx.line_to(-38, -22)
    ctx.line_to(-12, -16)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    oval(ctx, 0, -6, 28, 15, col, 2.5)
    oval(ctx, 20, -27, 13, 13, col, 2.5)
    ctx.move_to(31, -30)
    ctx.line_to(46, -24)
    ctx.line_to(31, -20)
    ctx.close_path()
    ctx.set_source_rgb(*beak)
    ctx.fill()
    oval(ctx, 23, -30, 2.4, 2.8, (0.05, 0.05, 0.05), 0)
    ctx.restore()


def draw_scene(ctx, variant, t=0.0):
    """Sunny dog park, 960x640 local space."""
    A = variant == "A"
    ctx.set_source(lin(ctx, 0, 0, 0, 330, [(0.0, (0.35, 0.70, 0.97)), (1.0, (0.80, 0.94, 1.0))]))
    ctx.rectangle(0, 0, 960, 640)
    ctx.fill()
    g = cairo.RadialGradient(860, 70, 10, 860, 70, 150)
    g.add_color_stop_rgba(0, 1, 0.96, 0.6, 0.9)
    g.add_color_stop_rgba(1, 1, 0.96, 0.6, 0)
    ctx.set_source(g)
    ctx.arc(860, 70, 150, 0, math.tau)
    ctx.fill()
    oval(ctx, 860, 70, 40, 40, (1.0, 0.90, 0.35), 0)
    for i, (cx, cy) in enumerate(((470, 70), (640, 130), (60, 60))):
        x = cx + 10 * math.sin(t * 0.8 + i)
        for dx, r in ((-38, 20), (-8, 30), (28, 25), (54, 16)):
            oval(ctx, x + dx, cy - r * 0.4, r, r * 0.85, (1, 1, 1), 0)
        rrect(ctx, x - 58, cy - 10, 128, 20, 10)
        ctx.fill()
    # far hills, fence, meadow
    oval(ctx, 200, 380, 380, 130, (0.58, 0.80, 0.48), 0)
    oval(ctx, 760, 390, 420, 140, (0.50, 0.75, 0.43), 0)
    for i in range(16):                                        # white picket fence along the back
        rrect(ctx, 330 + i * 41, 290, 13, 48, 5)
        ctx.set_source_rgb(0.98, 0.97, 0.94)
        ctx.fill()
    ctx.rectangle(326, 304, 640, 7)
    ctx.rectangle(326, 322, 640, 7)
    ctx.fill()
    ctx.set_source(lin(ctx, 0, 325, 0, 640, [(0.0, (0.56, 0.82, 0.38)), (1.0, (0.36, 0.64, 0.26))]))
    ctx.rectangle(0, 334, 960, 310)
    ctx.fill()
    # sandy path
    ctx.move_to(0, 470)
    ctx.curve_to(260, 420, 420, 530, 620, 500)
    ctx.curve_to(740, 480, 820, 420, 960, 410)
    ctx.line_to(960, 440)
    ctx.curve_to(840, 455, 760, 520, 630, 545)
    ctx.curve_to(420, 585, 240, 480, 0, 535)
    ctx.close_path()
    ctx.set_source_rgb(0.94, 0.84, 0.62)
    ctx.fill()
    tree(ctx, 110, 440, 1.0)
    # DIFF 1 (EASY): kite colour; its string runs to the fence
    ctx.move_to(300, 130)
    ctx.curve_to(350, 220, 380, 260, 412, 296)
    ctx.set_source_rgba(1, 1, 1, 0.85)
    ctx.set_line_width(2)
    ctx.stroke()
    kite(ctx, 300, 110, t, (0.94, 0.22, 0.24) if A else (0.16, 0.42, 0.95), (1.0, 0.82, 0.20))
    # bench and fire hydrant
    for yy in (350, 368, 388):
        rrect(ctx, 800, yy, 130, 12, 4)
        ctx.set_source_rgb(0.66, 0.40, 0.22)
        ctx.fill()
    for xx in (812, 910):
        ctx.rectangle(xx, 350, 8, 72)
        ctx.set_source_rgb(0.25, 0.26, 0.30)
        ctx.fill()
    rrect(ctx, 246, 352, 34, 56, 8)
    ctx.set_source_rgb(0.90, 0.22, 0.18)
    ctx.fill()
    oval(ctx, 263, 352, 17, 12, (0.90, 0.22, 0.18), 0)
    rrect(ctx, 238, 368, 50, 13, 5)
    ctx.set_source_rgb(0.98, 0.80, 0.22)
    ctx.fill()
    # pond with the duck family; DIFF 3 (HARD): the last duckling
    oval(ctx, 775, 575, 178, 52, (0.80, 0.86, 0.55), 0)
    oval(ctx, 775, 575, 165, 44, (0.32, 0.68, 0.90), 0)
    for k in range(5):
        x = 660 + (k * 53 + t * 14) % 205
        ctx.set_source_rgba(1, 1, 1, 0.5)
        ctx.set_line_width(3)
        ctx.move_to(x, 566 + (k % 3) * 14)
        ctx.line_to(x + 22, 566 + (k % 3) * 14)
        ctx.stroke()
    duck(ctx, 680, 584, 0.95, t, 0, (1, 1, 1))
    for k, dx in enumerate((748, 810, 872)):
        if k < 2 or A:
            duck(ctx, dx, 566 + (6 if k == 1 else 0), 0.50, t, k + 1, (1.0, 0.86, 0.22))
    # napping puppy under the tree
    sleeper(ctx, 130, 462, 0.95, t)
    for k in range(3):
        u = (t * 0.45 + k / 3) % 1.0
        text_c(ctx, "z", 205 + 26 * u, 415 - 60 * u, 20 + 14 * u, (1, 1, 1), sw=4, alpha=1 - u)
    # leaping dog and its frisbee
    hop = abs(math.sin(t * 2.6))
    dog(ctx, 690, 400 - 26 * hop, 0.80, (0.98, 0.95, 0.90), (1, 1, 1), (0.55, 0.36, 0.22), t, "leap", flip=True,
        tilt=-0.28)
    oval(ctx, 545, 306 - 14 * hop, 27, 9, (0.98, 0.42, 0.12), 3, -0.15)
    # sprinting dog, ball bouncing ahead; DIFF 2 (MEDIUM): bandana
    for k in range(4):
        u = (t * 1.8 + k / 4) % 1.0
        oval(ctx, 318 - 60 * u, 532 - 22 * u, 8 + 12 * u, 6 + 9 * u, (0.97, 0.91, 0.76), 0)
    dog(ctx, 400, 462, 1.02, (0.90, 0.56, 0.24), (1.0, 0.90, 0.76), (0.66, 0.36, 0.14), t, "run",
        bandana=(1.0, 0.86, 0.10) if A else None, floppy=False)
    ctx.save()
    ctx.translate(590, 520 - 16 * abs(math.sin(t * 7)))
    ctx.rotate(t * 9)
    oval(ctx, 0, 0, 17, 17, (0.80, 0.95, 0.20))
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(3)
    ctx.arc(-15, 0, 15, -0.9, 0.9)
    ctx.stroke()
    ctx.restore()
    # foreground flowers
    for i in range(12):
        x, y = 24 + i * 46 + 9 * math.sin(i * 3), 600 + 14 * math.sin(i * 2.1)
        sway = 2.5 * math.sin(t * 2.5 + i)
        ctx.set_source_rgb(0.22, 0.50, 0.20)
        ctx.set_line_width(3)
        ctx.move_to(x, y + 20)
        ctx.line_to(x + sway, y)
        ctx.stroke()
        col = ((1, 0.45, 0.60), (1, 1, 1), (0.75, 0.50, 0.98))[i % 3]
        for k in range(5):
            a = k * math.tau / 5
            oval(ctx, x + sway + 6 * math.cos(a), y + 6 * math.sin(a), 5, 5, col, 0)
        oval(ctx, x + sway, y, 4, 4, (1.0, 0.82, 0.15), 0)


_base_frame = sd.draw_frame
_FIRST = []


def draw_frame(ctx, t, sa, sb):
    """Shared engine frame plus a real fade back to frame 0 (the engine's own loop is fixed at 15.5 s)."""
    _base_frame(ctx, t, sa, sb)
    if t >= LOOP_T:
        if not _FIRST:
            a = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
            b = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.PW, sd.PH)
            f = cairo.ImageSurface(cairo.FORMAT_ARGB32, sd.W, sd.H)
            _base_frame(cairo.Context(f), 0.0, sd.paint_scene(a, "A", 0.0), sd.paint_scene(b, "B", 0.0))
            _FIRST.append(f)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(sd.clamp((t - LOOP_T) / (sd.DUR - LOOP_T - 0.04)))


def build_audio(path, music=None):
    from beats import music_bed
    n = int(sd.SR * sd.DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * sd.SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    put(music_bed(sd.DUR, style=STYLE, beat_no=BEAT_NO, seed=54, breaks=[(sd.PUZZLE_END, sd.DIFFS[0][3])],
                  build=(4.0, sd.PUZZLE_END)), 0, 0.50)
    for s in range(int(sd.PUZZLE_END)):                        # ticks only while the clock runs
        put(sd.env_tone([1800 if s < 3 else 2400], 0.08, 70, 0.35, harm=0.5), s)
    sd._sfx(put)
    sd._finish(mix, path)


sd.draw_scene = draw_scene
sd.puzzle_header = puzzle_header
sd.draw_frame = draw_frame
sd.build_audio = build_audio

if __name__ == "__main__":
    sd.main()
