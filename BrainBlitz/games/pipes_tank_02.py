"""Brain Blitz pipes_tank_01 - "WHICH TANK FILLS FIRST?" 4-option industrial water pipe puzzle (18.5s).

Smart traps (no pure luck):
  Tank 1: Shortest straight pipe, but a subtle sealed valve right before the tank -> TRAP!
  Tank 2: Extra-long winding route                                              -> arrives second
  Tank 3: Open broken side-pipe leak                                            -> leaks out, never fills
  Tank 4: Medium winding unobstructed path                                      -> FILLS FIRST!

Usage:  python games/pipes_tank_01.py            -> output/pipes_tank_01/pipes_tank_01.mp4
        python games/pipes_tank_01.py --preview  -> preview stills only
"""
import math
import os
import subprocess
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402

NAME = "pipes_tank_02"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 18.5
BEAT_NO = 14
STYLE = "phonk"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.95, 0.24, 0.28)
WATER = (0.16, 0.72, 1.0)
WATER_HI = (0.68, 0.92, 1.0)
PIPE_C = (0.45, 0.50, 0.58)
GREEN = (0.20, 0.88, 0.48)
GOLD = (1.0, 0.86, 0.18)

PICK_END, FLOW_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 13.0, 13.0, 15.2, 17.2
SPEED = 430.0
FILL_TIME = 1.6
TANK_TOP, TANK_BOT, TANK_W = 1340, 1575, 175
TANK_X = [155, 412, 668, 925]
TANK_COL = [(1.0, 0.55, 0.18), (0.62, 0.42, 0.96), (0.95, 0.30, 0.48), (0.18, 0.82, 0.52)]

S = (540, 420)
J0 = (540, 520)
J1 = (285, 650)
J2 = (795, 650)

PIPES = {
    "main": dict(parent=None, pts=[S, J0]),
    "L": dict(parent="main", pts=[J0, (285, 520), J1]),
    "R": dict(parent="main", pts=[J0, (795, 520), J2]),
    # Tank 1: Extra-long winding route (arrives second)
    "t1": dict(parent="L", pts=[J1, (155, 650), (155, 760), (75, 760), (75, 860), (225, 860),
                                (225, 960), (75, 960), (75, 1060), (225, 1060), (225, 1160),
                                (155, 1160), (155, TANK_TOP - 20)], tank=0),
    # Tank 2: Medium winding unobstructed path (FILLS FIRST!)
    "t2": dict(parent="L", pts=[J1, (412, 650), (412, 800), (322, 800), (322, 960),
                                (412, 960), (412, TANK_TOP - 20)], tank=1),
    # Tank 3: Shortest straight trap with sealed red valve near bottom
    "t3": dict(parent="R", pts=[J2, (668, 650), (668, TANK_TOP - 20)], block=590, tank=2),
    # Tank 4: Open broken side-pipe leak (water spills out)
    "t4": dict(parent="R", pts=[J2, (925, 650), (925, 860), (1005, 860)], block=390, leak=True, tank=3),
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


for _p in PIPES.values():
    _p["len"] = plen(_p["pts"])


def start_dist(k):
    p = PIPES[k]
    return 0.0 if p["parent"] is None else start_dist(p["parent"]) + PIPES[p["parent"]]["len"]


for _k, _p in PIPES.items():
    _p["t0"] = PICK_END + start_dist(_k) / SPEED

ARRIVE = {p["tank"]: p["t0"] + p["len"] / SPEED for p in PIPES.values() if "tank" in p and "block" not in p}
BLOCK_T = {k: p["t0"] + p["block"] / SPEED for k, p in PIPES.items() if "block" in p}
WINNER = min(ARRIVE, key=ARRIVE.get)


def winner_full_t():
    return ARRIVE[WINNER] + FILL_TIME


def dark_bg(ctx):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.06, 0.08, 0.14)
    g.add_color_stop_rgb(0.55, 0.09, 0.12, 0.20)
    g.add_color_stop_rgb(1.0, 0.05, 0.06, 0.11)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    ctx.set_source_rgba(0.25, 0.45, 0.70, 0.08)
    ctx.set_line_width(2)
    for x in range(0, W, 90):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
        ctx.stroke()
    for y in range(0, H, 90):
        ctx.move_to(0, y)
        ctx.line_to(W, y)
        ctx.stroke()


def stroke_poly(ctx, pts, width, col):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for pt in pts[1:]:
        ctx.line_to(*pt)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def draw_source_tank(ctx, t):
    rrect(ctx, 430, 310, 220, 115, 18)
    fill_outline(ctx, (0.20, 0.25, 0.34), 6)
    # Animated water slosh inside top tank even during countdown
    slosh = 6 * math.sin(t * 5.0)
    ctx.save()
    rrect(ctx, 438, 320, 204, 98, 12)
    ctx.clip()
    ctx.move_to(435, 355 + slosh)
    ctx.line_to(645, 355 - slosh)
    ctx.line_to(645, 425)
    ctx.line_to(435, 425)
    ctx.close_path()
    ctx.set_source_rgb(*WATER)
    ctx.fill()
    ctx.restore()
    text(ctx, "MAIN", 540, 368, 36, WHITE, stroke=INK, sw=6)


def draw_pipes(ctx, t):
    # Outer dark casing + inner hollow pipe
    for p in PIPES.values():
        stroke_poly(ctx, p["pts"], 34, (0.14, 0.17, 0.24))
        stroke_poly(ctx, p["pts"], 24, PIPE_C)
    # Faint unused lower stub for Tank 4 after leak
    stroke_poly(ctx, [(925, 860), (925, TANK_TOP - 20)], 34, (0.14, 0.17, 0.24))
    stroke_poly(ctx, [(925, 860), (925, TANK_TOP - 20)], 24, (0.28, 0.31, 0.38))

    # Animated water flow
    if t >= PICK_END:
        for k, p in PIPES.items():
            if t < p["t0"]:
                continue
            d = min(p["len"], p.get("block", p["len"]), (t - p["t0"]) * SPEED)
            if d > 1:
                wpts = sub_poly(p["pts"], d)
                stroke_poly(ctx, wpts, 20, WATER)
                stroke_poly(ctx, wpts, 7, WATER_HI)
            # Water spraying out of open leak on t4
            if p.get("leak") and t >= BLOCK_T[k]:
                dt = t - BLOCK_T[k]
                for i in range(5):
                    u = (dt * 2.4 + i * 0.2) % 1.0
                    dx = 1015 + u * 45
                    dy = 860 + u * u * 160
                    ctx.arc(dx, dy, 7 * (1.0 - 0.4 * u), 0, math.tau)
                    ctx.set_source_rgba(*WATER, 0.9 * (1.0 - u))
                    ctx.fill()

    # Sealed red valve on t3
    vx, vy = point_at(PIPES["t3"]["pts"], PIPES["t3"]["block"])
    rrect(ctx, vx - 22, vy - 12, 44, 24, 6)
    fill_outline(ctx, RED, 4)
    if t >= ANS_T:
        ctx.arc(vx, vy, 38, 0, math.tau)
        ctx.set_source_rgb(*GOLD)
        ctx.set_line_width(5)
        ctx.stroke()
    # Open leak ring on t4
    lx, ly = 1005, 860
    ctx.arc(lx, ly, 16, 0, math.tau)
    fill_outline(ctx, (0.1, 0.1, 0.14), 4)
    if t >= ANS_T:
        ctx.arc(lx, ly, 36, 0, math.tau)
        ctx.set_source_rgb(*GOLD)
        ctx.set_line_width(5)
        ctx.stroke()


def draw_tank(ctx, i, t):
    cx = TANK_X[i]
    col = TANK_COL[i]
    x0, y0 = cx - TANK_W / 2, TANK_TOP
    h = TANK_BOT - TANK_TOP
    rrect(ctx, x0, y0, TANK_W, h, 18)
    fill_outline(ctx, (0.15, 0.18, 0.25), 6)

    if i in ARRIVE and t >= ARRIVE[i]:
        fill_u = clamp((t - ARRIVE[i]) / FILL_TIME)
        fh = (h - 14) * fill_u
        ctx.save()
        rrect(ctx, x0 + 6, y0 + 6, TANK_W - 12, h - 12, 12)
        ctx.clip()
        ctx.rectangle(x0 + 6, TANK_BOT - 6 - fh, TANK_W - 12, fh + 8)
        ctx.set_source_rgb(*WATER)
        ctx.fill()
        ctx.restore()

    rrect(ctx, x0, y0, TANK_W, h, 18)
    ctx.set_source_rgb(*(GOLD if (t >= ANS_T and i == WINNER) else col))
    ctx.set_line_width(7 if (t >= ANS_T and i == WINNER) else 4)
    ctx.stroke()

    # Bold number badge
    ctx.arc(cx, TANK_BOT + 46, 34, 0, math.tau)
    fill_outline(ctx, col, 5)
    text(ctx, str(i + 1), cx, TANK_BOT + 46, 46, WHITE, stroke=INK, sw=6)


def header(ctx, t):
    if t < PICK_END:
        pulse = 1 + 0.025 * math.sin(t * 5)
        text(ctx, "WHICH TANK FILLS FIRST?", 500, 108, 72 * pulse, GOLD, stroke=INK, sw=10)
        text(ctx, "1, 2, 3 OR 4? (90% PICK #3!)", 500, 192, 46, WHITE, stroke=INK, sw=7)
        left = PICK_END - t
        cx, cy, r = 975, 145, 58
        ctx.arc(cx, cy, r, 0, math.tau)
        fill_outline(ctx, WHITE, 5)
        ctx.arc(cx, cy, r - 10, -math.pi / 2, -math.pi / 2 + math.tau * left / PICK_END)
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, str(min(7, max(1, math.ceil(left)))), cx, cy + 2, 58, INK)
    elif t < ANS_T:
        text(ctx, "TRACE THE FLOW...", 540, 118, 76, WATER_HI, stroke=INK, sw=10)
        text(ctx, "WATCH FOR TRAPS!", 540, 198, 46, GOLD, stroke=INK, sw=7)
    elif t < PROMPT_T:
        k = ease_out_back(clamp((t - ANS_T) / 0.35))
        text(ctx, "TANK 2 WINS!", 540, 115, 92 * k, GREEN, stroke=INK, sw=12)
        text(ctx, "PIPE 3 SEALED  •  PIPE 4 LEAKED", 540, 198, 44, GOLD, stroke=INK, sw=7)
    else:
        pulse = 1 + 0.03 * math.sin(t * 6)
        text(ctx, "DID YOU PICK #2?", 540, 115, 82 * pulse, GOLD, stroke=INK, sw=10)
        text(ctx, "COMMENT 1, 2, 3 OR 4 BELOW!", 540, 198, 46, WHITE, stroke=INK, sw=7)


def draw_raw(ctx, t):
    dark_bg(ctx)
    draw_pipes(ctx, t)
    draw_source_tank(ctx, t)
    for i in range(4):
        draw_tank(ctx, i, t)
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
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.1)))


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
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=12,
                    breaks=[(winner_full_t() - 0.3, winner_full_t() + 0.2)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):
        put(tone([1200], 0.1, 30, 0.25), 0.05 + k)
    tt = np.arange(int(SR * (FLOW_END - PICK_END))) / SR
    put(noise(FLOW_END - PICK_END, 18, 5) * np.minimum(1, tt / 0.3) * 0.20, PICK_END)
    for bt in BLOCK_T.values():
        put(tone([180, 120], 0.28, 14, 0.45), bt)
    for at in ARRIVE.values():
        for k in range(5):
            put(tone([320 + 90 * k], 0.12, 20, 0.20), at + k * FILL_TIME / 5)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.7, 5, 0.30), winner_full_t() + j * 0.07)
    put(tone([784, 988, 1175], 1.1, 3, 0.28), PROMPT_T)
    ln._lane_finish(mix, path)


def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_first", 0.0), ("p01_flow", 9.0), ("p02_win", 12.6), ("p03_ans", 14.0), ("p04_prompt", 16.0)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.0)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Which Tank Fills First? 90% Pick #3! #shorts\n\n"
            "DESCRIPTION:\n"
            "Water flows from the top tank — can you spot the sealed valve and open leak?\n"
            "Comment 1, 2, 3 or 4 before the water reaches the bottom!\n\n"
            "#shorts #puzzle #brainteaser #waterpuzzle #riddle #iqtest\n\n"
            "TAGS: which tank fills first, water pipe puzzle, brain teaser, visual riddle, iq test shorts, logic puzzle, 90 percent fail, brainblitz\n\n"
            "PINNED COMMENT: Did you spot the valve on #3 in time? Comment 1, 2, 3 or 4!\n"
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
