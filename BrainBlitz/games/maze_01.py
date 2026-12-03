"""Brain Blitz maze_01 - "WHICH MOUSE GETS THE CHEESE?" tangled-path puzzle (new format).

Four mice at the bottom, four tangled lines that cross each other, four things at the top:
CAT | MOUSETRAP | CHEESE | EMPTY HOLE. All lines are the same ink colour, so viewers must trace them.
  Mouse 1 (far left)            -> CHEESE  (answer, arrives last)
  Mouse 2                       -> EMPTY HOLE
  Mouse 3 (right under cheese)  -> CAT     (THE TRAP: everyone picks the mouse under the cheese)
  Mouse 4                       -> MOUSETRAP

Timeline: 0-7 countdown | 7-15.6 mice run, trails light up, wrong ones arrive first |
          15.6-20.6 answer | 20.6-25 comment prompt | 25-26.5 loop fade to frame 0.

Usage:  python games/maze_01.py            -> output/maze_01/maze_01.mp4
        python games/maze_01.py --preview  -> preview stills only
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

NAME = "maze_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 9
STYLE = "phonk"          # cups_01 used marimba - never the same style twice in a row
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.80, 0.45)
CHEESE = (1.0, 0.82, 0.22)

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 15.6, 20.6, 25.0
TOP_Y, START_Y = 470, 1560
ENDS = {180: "cat", 420: "trap", 660: "cheese", 900: "hole"}
MICE = [
    dict(col=(1.00, 0.62, 0.15), end=660, arrive=15.2,
         pts=[(180, 1560), (180, 1430), (330, 1330), (620, 1250), (880, 1120), (800, 930), (540, 820),
              (600, 640), (660, TOP_Y)]),
    dict(col=(0.20, 0.55, 0.95), end=900, arrive=13.8,
         pts=[(420, 1560), (420, 1430), (240, 1300), (200, 1120), (420, 1000), (720, 960), (940, 800),
              (860, 620), (900, TOP_Y)]),
    dict(col=(0.62, 0.38, 0.90), end=180, arrive=11.0,
         pts=[(660, 1560), (660, 1430), (960, 1340), (1000, 1180), (760, 1030), (340, 900), (380, 720),
              (220, 600), (180, TOP_Y)]),
    dict(col=(0.95, 0.30, 0.45), end=420, arrive=12.4,
         pts=[(900, 1560), (900, 1430), (700, 1350), (440, 1170), (160, 980), (300, 800), (520, 700),
              (400, 580), (420, TOP_Y)]),
]
WINNER = 0
assert ENDS[MICE[WINNER]["end"]] == "cheese"


def catmull(pts, n=28):
    """Smooth Catmull-Rom curve through the waypoints -> dense point list."""
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n
            u2, u3 = u * u, u * u * u
            x = 0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            out.append((x, y))
    out.append(pts[-1])
    return out


for m in MICE:
    m["curve"] = catmull(m["pts"])
    seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(m["curve"], m["curve"][1:])]
    m["cum"] = np.concatenate([[0], np.cumsum(seg)])
    m["len"] = m["cum"][-1]


def at_dist(m, d):
    d = clamp(d, 0, m["len"])
    i = int(np.searchsorted(m["cum"], d))
    i = max(1, min(i, len(m["curve"]) - 1))
    a, b = m["curve"][i - 1], m["curve"][i]
    L = m["cum"][i] - m["cum"][i - 1] or 1
    k = (d - m["cum"][i - 1]) / L
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), math.atan2(b[1] - a[1], b[0] - a[0]), i


def prog(m, t):
    if t <= PICK_END:
        return 0.0
    return clamp((t - PICK_END) / (m["arrive"] - PICK_END))


# ----------------------------------------------------------------- drawing
def stroke_pts(ctx, pts, col, w, alpha=1.0):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*col, alpha)
    ctx.set_line_width(w)
    ctx.stroke()


def draw_mouse(ctx, x, y, ang, col, t, scared=False, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang + math.pi / 2)        # nose points along the path (up = forward)
    ctx.scale(s, s)
    wig = 6 * math.sin(t * 14)
    ctx.new_path()                       # tail
    ctx.move_to(0, 30)
    ctx.curve_to(16 + wig, 50, -14 - wig, 66, 6, 84)
    ctx.set_source_rgb(0.95, 0.62, 0.68)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.save()                           # body
    ctx.scale(1, 1.35)
    ctx.new_path()
    ctx.arc(0, 4, 26, 0, 2 * math.pi)
    ctx.restore()
    fill_outline(ctx, (0.66, 0.68, 0.74), 4)
    for sgn in (-1, 1):                  # ears
        ctx.new_path()
        ctx.arc(sgn * 20, -24, 13, 0, 2 * math.pi)
        fill_outline(ctx, (0.95, 0.66, 0.72), 3.5)
    ctx.new_path()                       # head
    ctx.arc(0, -22, 19, 0, 2 * math.pi)
    fill_outline(ctx, (0.74, 0.76, 0.82), 3.5)
    for sgn in (-1, 1):
        ctx.new_path()
        ctx.arc(sgn * 8, -28, 6 if not scared else 7.5, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(2)
        ctx.stroke()
        ctx.arc(sgn * 8, -30, 2.8, 0, 2 * math.pi)
        ctx.fill()
    ctx.arc(0, -40, 4.5, 0, 2 * math.pi)  # pink nose
    ctx.set_source_rgb(0.95, 0.45, 0.55)
    ctx.fill()
    ctx.new_path()                       # coloured scarf = his number colour
    rrect(ctx, -18, -8, 36, 10, 4)
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.restore()


def draw_cat(ctx, x, y, t, pounce=0.0):
    s = 1.0 + 0.25 * pounce
    ctx.save()
    ctx.translate(x, y - 20 * pounce)
    ctx.scale(s, s)
    orange = (0.98, 0.58, 0.20)
    for sgn in (-1, 1):
        ctx.new_path()
        ctx.move_to(sgn * 18, -38)
        ctx.line_to(sgn * 48, -78)
        ctx.line_to(sgn * 54, -26)
        ctx.close_path()
        fill_outline(ctx, orange, 4)
    ctx.new_path()
    ctx.arc(0, -20, 54, 0, 2 * math.pi)
    fill_outline(ctx, orange, 4)
    for sgn in (-1, 1):
        ctx.new_path()
        ctx.save()
        ctx.translate(sgn * 20, -28)
        ctx.scale(1, 1.4 if pounce > 0.3 else 0.5)
        ctx.arc(0, 0, 10, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgb(0.65, 0.95, 0.35)
        ctx.fill_preserve()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(2.5)
        ctx.stroke()
        ctx.new_path()
        ctx.move_to(sgn * 20, -36)
        ctx.line_to(sgn * 20, -20)
        ctx.set_line_width(3)
        ctx.stroke()
        for k in (-1, 0, 1):             # whiskers
            ctx.new_path()
            ctx.move_to(sgn * 22, -6 + 6 * k)
            ctx.line_to(sgn * 64, -10 + 10 * k)
            ctx.set_line_width(2)
            ctx.stroke()
    ctx.new_path()
    if pounce > 0.3:                     # open mouth with teeth
        ctx.arc(0, 0, 14, 0, math.pi)
        fill_outline(ctx, (0.55, 0.12, 0.15), 3)
    else:
        ctx.move_to(-10, -2)
        ctx.curve_to(-4, 6, 4, 6, 10, -2)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.restore()


def draw_trap(ctx, x, y, t, snap=0.0):
    ctx.new_path()
    rrect(ctx, x - 70, y - 18, 140, 36, 6)
    fill_outline(ctx, (0.80, 0.56, 0.32), 4)
    ang = math.pi * (1 - clamp(snap))    # the bar flips over on snap
    ctx.save()
    ctx.translate(x - 40, y - 18)
    ctx.rotate(-ang)
    ctx.new_path()
    rrect(ctx, 0, -5, 90, 10, 4)
    fill_outline(ctx, (0.75, 0.78, 0.84), 3)
    ctx.restore()
    ctx.new_path()
    ctx.arc(x + 30, y - 22, 9, 0, 2 * math.pi)
    fill_outline(ctx, CHEESE, 3)
    if snap > 0:
        for k in range(6):
            a = k * math.pi / 3
            ctx.new_path()
            ctx.move_to(x + 40 * math.cos(a), y - 30 + 40 * math.sin(a))
            ctx.line_to(x + 64 * math.cos(a), y - 30 + 64 * math.sin(a))
            ctx.set_source_rgba(1.0, 0.85, 0.2, 1 - clamp(snap - 0.6))
            ctx.set_line_width(5)
            ctx.stroke()


def draw_cheese(ctx, x, y, t, win=0.0):
    if win > 0:
        ctx.new_path()
        ctx.arc(x, y - 20, 90 + 10 * math.sin(t * 6), 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.92, 0.3, 0.35 * win)
        ctx.fill()
    ctx.new_path()
    ctx.move_to(x - 66, y + 10)
    ctx.line_to(x + 66, y + 10)
    ctx.line_to(x + 66, y - 34)
    ctx.line_to(x - 66, y - 50)
    ctx.close_path()
    fill_outline(ctx, CHEESE, 4)
    ctx.new_path()
    ctx.move_to(x - 66, y - 50)
    ctx.line_to(x + 66, y - 34)
    ctx.line_to(x + 30, y - 70)
    ctx.close_path()
    fill_outline(ctx, (1.0, 0.90, 0.45), 4)
    for hx, hy, r in ((-30, -12, 9), (12, -4, 7), (40, -18, 6)):
        ctx.new_path()
        ctx.arc(x + hx, y + hy, r, 0, 2 * math.pi)
        ctx.set_source_rgb(0.90, 0.66, 0.12)
        ctx.fill()


def draw_hole(ctx, x, y, t, peek=0.0):
    ctx.new_path()
    ctx.move_to(x - 60, y + 10)
    ctx.line_to(x - 60, y - 30)
    ctx.arc(x, y - 30, 60, math.pi, 2 * math.pi)
    ctx.line_to(x + 60, y + 10)
    ctx.close_path()
    fill_outline(ctx, (0.18, 0.16, 0.22), 4)


def draw_ends(ctx, t):
    react = {}
    for i, m in enumerate(MICE):
        react[m["end"]] = clamp((t - m["arrive"]) / 0.3)
    draw_cat(ctx, 180, TOP_Y - 70, t, pounce=react[180])
    draw_trap(ctx, 420, TOP_Y - 50, t, snap=react[420])
    draw_cheese(ctx, 660, TOP_Y - 50, t, win=react[660])
    draw_hole(ctx, 900, TOP_Y - 50, t, peek=react[900])


def tag(ctx, x, y, label, bg, fg, k):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = ln.text_w(ctx, label, 34) + 36
    ctx.new_path()
    rrect(ctx, -w / 2, -26, w, 52, 16)
    fill_outline(ctx, bg, 4)
    text(ctx, label, 0, 1, 34, fg)
    ctx.restore()


def draw_paths(ctx, t):
    for m in MICE:                                            # all lines the same ink colour
        stroke_pts(ctx, m["curve"], INK, 16)
        stroke_pts(ctx, m["curve"], (0.94, 0.92, 0.86), 6)
    for i, m in enumerate(MICE):                              # coloured trail behind each running mouse
        p = prog(m, t)
        if p <= 0:
            continue
        _, _, idx = at_dist(m, m["len"] * ease(p))
        stroke_pts(ctx, m["curve"][:idx + 1], m["col"], 12)


def draw_mice(ctx, t):
    labels = {"cat": ("CAUGHT!", RED, WHITE), "trap": ("SNAP!", RED, WHITE),
              "hole": ("DEAD END", (0.35, 0.35, 0.42), WHITE), "cheese": ("CHEESE!", GREEN, WHITE)}
    for i, m in enumerate(MICE):
        p = prog(m, t)
        (x, y), ang, _ = at_dist(m, m["len"] * ease(p))
        if p <= 0:
            ang = -math.pi / 2
        arrived = t >= m["arrive"]
        end = ENDS[m["end"]]
        if arrived and end == "cat":                          # runs back a little, scared
            back = clamp((t - m["arrive"]) / 0.5)
            y += 70 * back
            ang = math.pi / 2
        draw_mouse(ctx, x, y + (0 if p > 0 else -10), ang, m["col"], t if 0 < p < 1 else 0.0,
                   scared=arrived and end != "cheese", s=1.15)
        if arrived:
            lab, bg, fg = labels[end]
            tag(ctx, m["end"], TOP_Y + 70 if end != "cheese" else TOP_Y + 80, lab, bg, fg,
                ease_out_back((t - m["arrive"]) / 0.3))
        # number badge at the start
        bx = m["pts"][0][0]
        ctx.new_path()
        ctx.arc(bx, START_Y + 90, 40, 0, 2 * math.pi)
        fill_outline(ctx, m["col"], 5)
        text(ctx, str(i + 1), bx, START_Y + 92, 50, WHITE, stroke=INK, sw=6)
    if t >= MICE[WINNER]["arrive"]:                           # crown on the winner
        k = ease_out_back((t - MICE[WINNER]["arrive"]) / 0.35)
        ctx.save()
        ctx.translate(660, TOP_Y - 150)
        ctx.scale(k, k)
        ctx.new_path()
        ctx.move_to(-46, 20)
        for dx, dy in ((-46, -24), (-22, 0), (0, -34), (22, 0), (46, -24), (46, 20)):
            ctx.line_to(dx, dy)
        ctx.close_path()
        fill_outline(ctx, (1.0, 0.86, 0.20), 5)
        ctx.restore()


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 520, 100, 820 * pulse, 104)
        text(ctx, "WHICH MOUSE GETS THE CHEESE?", 520, 98, 62 * pulse, INK)
        text(ctx, "1, 2, 3 OR 4?", 520, 196, 56, (1.0, 0.92, 0.35), stroke=INK, sw=6)
        left = PICK_END - t
        cx, cy, r = 990, 205, 56
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 3, 58, INK)
    elif t < ANS_T:
        hl(ctx, 540, 100, 520, 100)
        text(ctx, "GO GO GO!", 540, 98, 76, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 100, 640 * k, 104, col=(0.55, 0.95, 0.60))
        text(ctx, "MOUSE 1 WINS!", 540, 98, 82 * k, INK)
        text(ctx, "MOUSE 3 RAN TO THE CAT", 540, 196, 50, WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 100, 780 * k * pulse, 104)
        text(ctx, "WHICH MOUSE DID YOU PICK?", 540, 98, 66 * k * pulse, INK)
        text(ctx, "1, 2, 3 OR 4? COMMENT BELOW", 540, 196, 48, (1.0, 0.92, 0.35), stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=232, d=96)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    draw_paths(ctx, t)
    draw_ends(ctx, t)
    draw_mice(ctx, t)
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
    win_t = MICE[WINNER]["arrive"]
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=9, breaks=[(win_t - 0.5, win_t + 0.1)],
                    build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    for i, m in enumerate(MICE):                              # tiny footstep patter while running
        k = PICK_END
        while k < m["arrive"]:
            put(tone([2400 + 200 * i], 0.03, 60, 0.06), k)
            k += 0.18
        end = ENDS[m["end"]]
        if end == "cat":                                      # hiss / growl
            tt = np.arange(int(SR * 0.6)) / SR
            put(noise(0.6, 2, 31 + i) * np.exp(-tt * 4) * 0.5, m["arrive"])
        elif end == "trap":                                   # snap
            tt = np.arange(int(SR * 0.2)) / SR
            put(noise(0.2, 1, 41) * np.exp(-tt * 30) * 0.8, m["arrive"])
        elif end == "hole":                                   # sad wah-wah
            put(tone([392, 370, 349], 0.5, 6, 0.25), m["arrive"])
        else:                                                 # cheese fanfare
            for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
                put(tone([f], 0.75, 5, 0.32), m["arrive"] + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_run", 9.0), ("p02_cat", 11.4), ("p03_trap", 12.8),
             ("p04_hole", 14.2), ("p05_cheese", 15.4), ("p06_answer", 17.5), ("p07_prompt", 22.0),
             ("p08_loop", 26.4)]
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
