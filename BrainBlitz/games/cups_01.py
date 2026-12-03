"""Brain Blitz cups_01 - "WHICH CUP FILLS FIRST?" water-pipe puzzle (new format, not BODMAS).

A tap feeds a pipe network down to 4 cups. Two pipes are shut by small red valves, the others take
different lengths of winding route. Viewers pick 1-4 in the 6 s countdown, then the water really flows.
  Cup 1: shortest-looking pipe, but a red valve shuts it          -> never fills (THE TRAP)
  Cup 2: medium zigzag (1150 px)                                   -> FILLS FIRST (answer)
  Cup 3: long zigzag (1470 px)                                     -> fills second
  Cup 4: straight pipe, red valve half-way                         -> never fills

Timeline: 0-6 countdown | 6-15.5 flow | 15.5-20.5 answer (valves circled) | 20.5-25 comment prompt |
          25-26.5 loop fade to frame 0.

Usage:  python games/cups_01.py            -> output/cups_01/cups_01.mp4
        python games/cups_01.py --preview  -> preview stills only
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

NAME = "cups_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 26.5
BEAT_NO = 8
STYLE = "marimba"       # lanes_04 used dnb - never the same style twice in a row
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
WATER = (0.22, 0.62, 0.98)
WATER_HI = (0.62, 0.86, 1.0)
PIPE = (0.72, 0.76, 0.82)
GREEN = (0.20, 0.80, 0.45)

PICK_END, FLOW_END, ANS_T, PROMPT_T, LOOP_T = 6.0, 15.5, 15.5, 20.5, 25.0
SPEED = 330.0            # px of pipe per second
FILL_TIME = 2.4          # seconds to fill a cup
CUP_TOP, CUP_BOT, CUP_W = 1350, 1585, 170
CUP_X = [160, 420, 660, 920]
CUP_COL = [(1.00, 0.62, 0.15), (0.20, 0.55, 0.95), (0.62, 0.38, 0.90), (0.95, 0.30, 0.45)]

S = (540, 450)
J0 = (540, 560)
J1 = (300, 700)
J2 = (780, 700)
# pipe polylines (each starts where its parent ends); "block" = distance along this pipe where a valve shuts it
PIPES = {
    "main": dict(parent=None, pts=[S, J0]),
    "L": dict(parent="main", pts=[J0, (300, 560), J1]),
    "R": dict(parent="main", pts=[J0, (780, 560), J2]),
    "c1": dict(parent="L", pts=[J1, (160, 700), (160, CUP_TOP - 20)], block=520, cup=0),
    "c2": dict(parent="L", pts=[J1, (420, 700), (420, 820), (520, 820), (520, 940), (420, 940), (420, 1060),
                               (520, 1060), (520, 1180), (420, 1180), (420, CUP_TOP - 20)], cup=1),
    "c3": dict(parent="R", pts=[J2, (660, 700), (660, 820), (740, 820), (740, 900), (600, 900), (600, 980),
                               (740, 980), (740, 1060), (600, 1060), (600, 1140), (740, 1140), (740, 1220),
                               (660, 1220), (660, CUP_TOP - 20)], cup=2),
    "c4": dict(parent="R", pts=[J2, (920, 700), (920, CUP_TOP - 20)], block=390, cup=3),
}


def plen(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def point_at(pts, d):
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if d <= L:
            k = d / L if L else 0
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        d -= L
    return pts[-1]


def sub_poly(pts, d):
    """Polyline from the start up to distance d."""
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if d >= L:
            out.append(b)
            d -= L
        else:
            k = d / L if L else 0
            out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            break
    return out


# when water reaches the start of every pipe
START = {}
for key in ("main", "L", "R", "c1", "c2", "c3", "c4"):
    p = PIPES[key]
    START[key] = 0.0 if p["parent"] is None else START[p["parent"]] + plen(PIPES[p["parent"]]["pts"])
ARRIVE = {}          # cup index -> time the water reaches it (blocked cups: never)
for key in ("c1", "c2", "c3", "c4"):
    p = PIPES[key]
    if "block" not in p:
        ARRIVE[p["cup"]] = PICK_END + (START[key] + plen(p["pts"])) / SPEED
WINNER = min(ARRIVE, key=ARRIVE.get)          # = 1 (cup 2)
assert WINNER == 1, ARRIVE
BLOCK_T = {key: PICK_END + (START[key] + PIPES[key]["block"]) / SPEED for key in ("c1", "c4")}


def front(t):
    return max(0.0, (t - PICK_END) * SPEED)


def cup_level(i, t):
    if i not in ARRIVE:
        return 0.0
    return clamp((t - ARRIVE[i]) / FILL_TIME)


def winner_full_t():
    return ARRIVE[WINNER] + FILL_TIME


# ----------------------------------------------------------------- drawing
def stroke_poly(ctx, pts, col, w):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(w)
    ctx.stroke()


def draw_tap(ctx, t):
    ctx.new_path()
    rrect(ctx, 400, 268, 160, 46, 14)                        # wall pipe
    fill_outline(ctx, PIPE, 5)
    ctx.new_path()
    rrect(ctx, 510, 290, 60, 110, 16)                        # spout
    fill_outline(ctx, PIPE, 5)
    ctx.new_path()
    rrect(ctx, 470, 240, 140, 30, 12)                        # handle
    fill_outline(ctx, RED, 5)
    ctx.new_path()                                           # funnel
    ctx.move_to(470, 400)
    ctx.line_to(610, 400)
    ctx.line_to(560, 452)
    ctx.line_to(520, 452)
    ctx.close_path()
    fill_outline(ctx, PIPE, 5)
    if t >= PICK_END - 0.3:                                  # stream from the tap
        ctx.new_path()
        rrect(ctx, 530, 400, 20, 40, 8)
        ctx.set_source_rgb(*WATER)
        ctx.fill()
    else:                                                    # a drip during the countdown
        ph = (t * 1.2) % 1
        ctx.arc(540, 405 + 40 * ph, 7, 0, 2 * math.pi)
        ctx.set_source_rgba(*WATER, 1 - ph)
        ctx.fill()


def draw_valve(ctx, x, y, t, ring=0.0):
    if ring > 0:
        k = 1 + 0.06 * math.sin(t * 8)
        ctx.new_path()
        ctx.arc(x, y, 62 * k, 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.92, 0.25, 0.9 * ring)
        ctx.set_line_width(9)
        ctx.stroke()
    ctx.new_path()
    ctx.arc(x, y, 30, 0, 2 * math.pi)
    fill_outline(ctx, RED, 5)
    ctx.new_path()
    rrect(ctx, x - 22, y - 6, 44, 12, 5)                     # handle across the pipe = shut
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()


def draw_pipes(ctx, t):
    f = front(t)
    for key, p in PIPES.items():
        stroke_poly(ctx, p["pts"], INK, 44)                  # all outlines first, so joints are seamless
    for key, p in PIPES.items():
        stroke_poly(ctx, p["pts"], PIPE, 34)
    for key, p in PIPES.items():                             # water inside
        d = f - START[key]
        if d <= 0:
            continue
        lim = p.get("block", plen(p["pts"]))
        part = sub_poly(p["pts"], min(d, lim))
        if len(part) > 1:
            stroke_poly(ctx, part, WATER, 22)
            stroke_poly(ctx, part, WATER_HI, 6)
        if "block" in p and d >= lim:                       # water pushing against the valve
            bx, by = point_at(p["pts"], lim)
            ph = (t * 3) % 1
            ctx.arc(bx, by - 30 - 20 * ph, 8, 0, 2 * math.pi)
            ctx.set_source_rgba(*WATER_HI, 1 - ph)
            ctx.fill()
    ring = clamp((t - ANS_T - 0.3) / 0.3) if ANS_T <= t < PROMPT_T else 0.0
    for key in ("c1", "c4"):
        bx, by = point_at(PIPES[key]["pts"], PIPES[key]["block"])
        draw_valve(ctx, bx, by, t, ring)


def draw_cup(ctx, i, t):
    cx = CUP_X[i]
    lvl = cup_level(i, t)
    top_w, bot_w = CUP_W, CUP_W - 40
    shape = [(cx - top_w / 2, CUP_TOP), (cx + top_w / 2, CUP_TOP), (cx + bot_w / 2, CUP_BOT),
             (cx - bot_w / 2, CUP_BOT)]
    # pouring stream
    if i in ARRIVE and ARRIVE[i] <= t < ARRIVE[i] + FILL_TIME + 0.2:
        ctx.new_path()
        rrect(ctx, cx - 9, CUP_TOP - 22, 18, (CUP_BOT - CUP_TOP) * (1 - lvl) + 20, 8)
        ctx.set_source_rgb(*WATER)
        ctx.fill()
    ctx.save()
    ctx.new_path()
    ctx.move_to(*shape[0])
    for p in shape[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ctx.fill_preserve()
    ctx.clip()
    if lvl > 0:
        wy = CUP_BOT - (CUP_BOT - CUP_TOP - 12) * ease(lvl)
        ctx.rectangle(cx - top_w, wy + 4 * math.sin(t * 6 + i), top_w * 2, CUP_BOT - wy + 10)
        ctx.set_source_rgb(*WATER)
        ctx.fill()
    ctx.restore()
    ctx.new_path()
    ctx.move_to(*shape[0])
    for p in shape[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(6)
    ctx.stroke()
    # number badge under the cup
    ctx.new_path()
    ctx.arc(cx, CUP_BOT + 58, 40, 0, 2 * math.pi)
    fill_outline(ctx, CUP_COL[i], 5)
    text(ctx, str(i + 1), cx, CUP_BOT + 60, 50, WHITE, stroke=INK, sw=6)
    # winner crown
    if i == WINNER and t >= winner_full_t():
        k = ease_out_back((t - winner_full_t()) / 0.35)
        ctx.save()
        ctx.translate(cx, CUP_TOP - 70)
        ctx.scale(k, k)
        ctx.new_path()
        ctx.move_to(-46, 20)
        for dx, dy in ((-46, -24), (-22, 0), (0, -34), (22, 0), (46, -24), (46, 20)):
            ctx.line_to(dx, dy)
        ctx.close_path()
        fill_outline(ctx, (1.0, 0.86, 0.20), 5)
        ctx.restore()


def draw_kid(ctx, t):
    """A cartoon kid at the bottom watching the cups: nervous, then cheering when cup 2 fills."""
    cheer = t >= winner_full_t()
    hx, hy = 540, 1790
    ctx.new_path()                                           # shoulders / t-shirt
    rrect(ctx, hx - 90, hy + 40, 180, 120, 40)
    fill_outline(ctx, (0.15, 0.72, 0.42), 5)
    if cheer:                                                # arms up
        for sgn in (-1, 1):
            ln.limb(ctx, [(hx + sgn * 70, hy + 60), (hx + sgn * 120, hy - 10),
                          (hx + sgn * 130, hy - 70 - 8 * math.sin(t * 10))], (0.92, 0.72, 0.56), 22)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.scale(2.0, 2.0)
    ctx.translate(-hx, -hy)
    ctx.new_path()
    ctx.arc(hx, hy, 30, 0, 2 * math.pi)
    fill_outline(ctx, (0.92, 0.72, 0.56), 3.5)
    look = (0, -1) if not cheer else (0, 0.2)
    if t < PICK_END:
        look = (math.sin(t * 1.6), -0.8)                     # eyes scanning the pipes
    expr = ((2, 0), "grin") if cheer else ((4, -2), "wavy")
    ln.draw_face(ctx, hx - 7, hy, look, expr, False)
    ln.draw_hair(ctx, "messy", hx, hy, (0.16, 0.12, 0.20))
    ctx.restore()


def hl(ctx, cx, cy, w, h, col=(1.0, 0.92, 0.28)):
    ctx.new_path()
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 24)
    fill_outline(ctx, col, 6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.02 * math.sin(t * 4)
        hl(ctx, 520, 100, 760 * pulse, 104)
        text(ctx, "WHICH CUP FILLS FIRST?", 520, 98, 74 * pulse, INK)
        text(ctx, "1, 2, 3 OR 4?", 520, 196, 56, (1.0, 0.92, 0.35), stroke=INK, sw=6)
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
        hl(ctx, 540, 100, 640, 100)
        text(ctx, "WATCH THE WATER...", 540, 98, 72, INK)
    elif t < PROMPT_T:
        k = ease_out_back((t - ANS_T) / 0.35)
        hl(ctx, 540, 100, 620 * k, 104, col=(0.55, 0.95, 0.60))
        text(ctx, "CUP 2 WINS!", 540, 98, 84 * k, INK)
        text(ctx, "PIPES 1 AND 4 ARE SHUT", 540, 196, 52, WHITE, stroke=INK, sw=6,
             alpha=clamp((t - ANS_T - 0.3) / 0.3))
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        pulse = 1 + 0.03 * math.sin(t * 6)
        hl(ctx, 540, 100, 760 * k * pulse, 104)
        text(ctx, "WHICH CUP DID YOU PICK?", 540, 98, 70 * k * pulse, INK)
        text(ctx, "1, 2, 3 OR 4? COMMENT BELOW", 540, 196, 48, (1.0, 0.92, 0.35), stroke=INK, sw=6,
             alpha=clamp((t - PROMPT_T - 0.2) / 0.3))
    ln.brand_badge(ctx, x=20, y=232, d=96)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    draw_tap(ctx, t)
    draw_pipes(ctx, t)
    for i in range(4):
        draw_cup(ctx, i, t)
    draw_kid(ctx, t)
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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=8,
                    breaks=[(winner_full_t() - 0.4, winner_full_t() + 0.2)], build=(4.5, 6.0))
    put(bed, 0, 0.5)
    for k in range(6):                                        # countdown ticks
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    tt = np.arange(int(SR * (FLOW_END - PICK_END))) / SR        # water rushing (soft filtered noise)
    put(noise(FLOW_END - PICK_END, 18, 5) * np.minimum(1, tt / 0.3) * 0.22, PICK_END)
    for key, bt in BLOCK_T.items():                           # clunk on each shut valve
        put(tone([180, 120], 0.3, 14, 0.5), bt)
    for i, at in ARRIVE.items():                              # rising "glug" as each cup fills
        for k in range(6):
            put(tone([300 + 80 * k], 0.12, 20, 0.2), at + k * FILL_TIME / 6)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):  # winner fanfare
        put(tone([f], 0.75, 5, 0.32), winner_full_t() + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_flow", 8.0), ("p02_valve", 9.5), ("p03_cup2", 11.8),
             ("p04_cup3", 13.0), ("p05_win", 14.6), ("p06_answer", 17.0), ("p07_prompt", 22.0),
             ("p08_loop", 26.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    print("arrive:", {k + 1: round(v, 2) for k, v in ARRIVE.items()}, "valves:",
          {k: round(v, 2) for k, v in BLOCK_T.items()}, "winner full at", round(winner_full_t(), 2))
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
