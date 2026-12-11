"""Brain Blitz farm_buckets_01 - "WHICH BUCKET FILLS FIRST?" farm cascade puzzle (14.5s, Global English).

A farm tap pours into bucket A (water runs from t=0.0). Water leaves a bucket only through a side pipe
once the water level reaches that pipe's hole:
  A: low hole (right)  -> C   BUT that pipe has a red CAP (blocked)  -> trap
     high hole (left)  -> B
  B: low hole          -> bucket 3 (long pipe that crosses to the right) -> FILLS FIRST
     high hole         -> bucket 1 (never reached: water leaves B through the low hole)
  C: (never gets water) -> buckets 2 and 4 stay empty
Answer = 3. The flow is SIMULATED below, so the animation cannot disagree with the answer.

Timeline: 0-6.5 s countdown (A fills slowly) | 6.5 s TIME'S UP, flow speeds up | ~9.7 s bucket 3 full |
13.3-14.5 s loop fade.  Usage:  python games/farm_buckets_01.py [--preview]
"""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, rrect, text  # noqa: E402
import odd_owl_01 as base  # noqa: E402  (shared render loop)

NAME = "farm_buckets_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 14.5
BEAT_NO = 50
STYLE = "marimba"
SR = ln.SR

WHITE = (1, 1, 1)
RED = (0.96, 0.22, 0.28)
GREEN = (0.20, 0.90, 0.48)
GOLD = (1.00, 0.84, 0.18)
WATER = (0.20, 0.62, 1.00)
WATER_HI = (0.55, 0.85, 1.00)
INK = (0.06, 0.05, 0.05)

ANS_T, LOOP_T = 6.5, 13.3

# bucket geometry: cx, top, bottom, top half-width, bottom half-width
BUCKETS = {
    "A": (540, 470, 640, 110, 80),
    "B": (250, 760, 920, 105, 78),
    "C": (830, 760, 920, 105, 78),
    "1": (150, 1180, 1340, 95, 70),
    "2": (410, 1180, 1340, 95, 70),
    "3": (670, 1180, 1340, 95, 70),
    "4": (930, 1180, 1340, 95, 70),
}


def wall_pt(name, h, side):
    cx, top, bot, tw, bw = BUCKETS[name]
    return cx + side * (bw + h * (tw - bw)), bot - h * (bot - top)


# outlets: (source, hole height, side, target, blocked, path after the hole)
def _pipes():
    out = []
    ax, ay = wall_pt("A", 0.55, -1); out.append(("A", 0.55, "B", False, [(ax, ay), (250, ay), (250, 735)]))
    ax, ay = wall_pt("A", 0.25, 1); out.append(("A", 0.25, "C", True, [(ax, ay), (830, ay), (830, 735)]))
    bx, by = wall_pt("B", 0.70, -1); out.append(("B", 0.70, "1", False, [(bx, by), (120, by), (120, 1155)]))
    bx, by = wall_pt("B", 0.35, 1)
    out.append(("B", 0.35, "3", False, [(bx, by), (560, by), (560, 1010), (670, 1010), (670, 1155)]))
    cx_, cy_ = wall_pt("C", 0.30, 1); out.append(("C", 0.30, "4", False, [(cx_, cy_), (950, cy_), (950, 1155)]))
    cx_, cy_ = wall_pt("C", 0.60, -1)
    out.append(("C", 0.60, "2", False, [(cx_, cy_), (640, cy_), (640, 960), (410, 960), (410, 1155)]))
    return out


PIPES = _pipes()


def tap_rate(t):
    return 0.0835 if t < ANS_T else 0.46     # bucket volumes per second


def simulate():
    lv = {k: 0.0 for k in BUCKETS}
    start = {}                                 # pipe index -> time water entered it
    frames = []
    dt = 1.0 / FPS / 4
    n = int(DUR * FPS) + 2
    t = 0.0
    for f in range(n):
        frames.append((dict(lv), dict(start)))
        for _ in range(4):
            inflow = {k: 0.0 for k in BUCKETS}
            inflow["A"] = tap_rate(t) * dt
            # resolve in order A -> B, C -> bottoms
            for src in ["A", "B", "C", "1", "2", "3", "4"]:
                lv[src] += inflow[src]
                outs = sorted([(h, i) for i, (s, h, tg, blk, _) in enumerate(PIPES) if s == src and not blk])
                for h, i in outs:
                    if lv[src] > h:
                        excess = lv[src] - h
                        lv[src] = h
                        inflow[PIPES[i][2]] += excess
                        start.setdefault(i, t)
                lv[src] = min(lv[src], 1.0)
            t += dt
    return frames


SIM = simulate()
FULL_T = next(f / FPS for f, (lv, _) in enumerate(SIM) if lv["3"] >= 0.999)
assert all(SIM[-1][0][k] < 0.01 for k in "124"), "only bucket 3 may get water"
REVEAL_T = FULL_T + 0.1
_FIRST = []


def bucket_path(ctx, name):
    cx, top, bot, tw, bw = BUCKETS[name]
    ctx.move_to(cx - tw, top); ctx.line_to(cx + tw, top); ctx.line_to(cx + bw, bot); ctx.line_to(cx - bw, bot)
    ctx.close_path()


def draw_bucket(ctx, name, level, t, glow=False):
    cx, top, bot, tw, bw = BUCKETS[name]
    if glow:
        rg = cairo.RadialGradient(cx, (top + bot) / 2, 10, cx, (top + bot) / 2, 200)
        rg.add_color_stop_rgba(0, *GREEN, 0.7); rg.add_color_stop_rgba(1, *GREEN, 0)
        ctx.set_source(rg); ctx.arc(cx, (top + bot) / 2, 200, 0, math.tau); ctx.fill()
    bucket_path(ctx, name)
    ctx.set_source_rgb(0.80, 0.83, 0.88); ctx.fill()
    if level > 0.003:
        ctx.save(); bucket_path(ctx, name); ctx.clip()
        y = bot - level * (bot - top)
        ctx.move_to(cx - tw - 5, bot + 5)
        for k in range(0, 2 * tw + 11, 10):
            ctx.line_to(cx - tw - 5 + k, y + 3 * math.sin(t * 8 + k * 0.12))
        ctx.line_to(cx + tw + 5, bot + 5); ctx.close_path()
        ctx.set_source_rgb(*WATER); ctx.fill()
        ctx.restore()
    bucket_path(ctx, name)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgb(0.55, 0.58, 0.64); ctx.set_line_width(3)   # rim bands
    for h in (0.33, 0.66):
        l = wall_pt(name, h, -1); r = wall_pt(name, h, 1)
        ctx.move_to(l[0] + 6, l[1]); ctx.line_to(r[0] - 6, r[1]); ctx.stroke()


def poly_len(pts):
    return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def poly_part(ctx, pts, frac):
    total = poly_len(pts) * frac
    ctx.move_to(*pts[0])
    for i in range(len(pts) - 1):
        seg = math.dist(pts[i], pts[i + 1])
        if total <= 0:
            break
        k = min(1.0, total / seg)
        ctx.line_to(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k)
        total -= seg


def draw_pipe(ctx, pts, flow_since, t):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke_preserve()
    ctx.set_source_rgb(0.62, 0.48, 0.34); ctx.set_line_width(18); ctx.stroke()
    if flow_since is not None:
        frac = clamp((t - flow_since) / 0.35)
        poly_part(ctx, pts, frac)
        ctx.set_source_rgb(*WATER); ctx.set_line_width(12); ctx.stroke()
        if frac >= 1.0:  # falling stream out of the pipe end
            ex, ey = pts[-1]
            ctx.set_source_rgb(*WATER_HI); ctx.set_line_width(8)
            ctx.move_to(ex, ey); ctx.line_to(ex + 2 * math.sin(t * 20), ey + 30); ctx.stroke()


def background(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.42, 0.72, 0.98)
    g.add_color_stop_rgb(0.40, 0.72, 0.88, 1.00)
    g.add_color_stop_rgb(0.62, 0.55, 0.80, 0.40)
    g.add_color_stop_rgb(1.0, 0.30, 0.55, 0.22)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()
    ctx.set_source_rgb(1, 0.92, 0.45); ctx.arc(120, 420, 60, 0, math.tau); ctx.fill()
    for k, (x, y) in enumerate([(300, 400), (860, 340)]):          # drifting clouds
        x = (x + t * 18 * (k + 1)) % (W + 200) - 100
        ctx.set_source_rgba(1, 1, 1, 0.85)
        for dx, r in [(-40, 30), (0, 42), (40, 32)]:
            ctx.arc(x + dx, y, r, 0, math.tau); ctx.fill()
    ctx.set_source_rgb(0.38, 0.62, 0.28)                             # hills
    ctx.move_to(0, 1450)
    for x in range(0, W + 41, 40):
        ctx.line_to(x, 1430 - 40 * math.sin(x / 170.0))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(0.55, 0.36, 0.20)                             # wooden fence
    for x in range(20, W, 90):
        rrect(ctx, x, 1600, 22, 110, 4); ctx.fill()
    ctx.rectangle(0, 1625, W, 14); ctx.fill(); ctx.rectangle(0, 1670, W, 14); ctx.fill()


def draw_raw(ctx, t):
    f = min(len(SIM) - 1, int(round(t * FPS)))
    lv, start = SIM[f]
    background(ctx, t)
    pulse = 1 + 0.03 * math.sin(t * 6)
    ctx.save(); ctx.translate(W / 2, 140); ctx.scale(pulse, pulse)
    text(ctx, "90% PICK WRONG!", 0, 0, 84, RED, stroke=(0, 0, 0), sw=8)
    ctx.restore()
    text(ctx, "WHICH BUCKET FILLS FIRST?", W / 2, 228, 56, WHITE, stroke=(0, 0, 0), sw=6)
    rem = clamp(1.0 - t / ANS_T)
    rrect(ctx, 140, 280, 800, 34, 17); ctx.set_source_rgba(0.1, 0.12, 0.2, 0.8); ctx.fill()
    if rem > 0:
        rrect(ctx, 140, 280, max(34, 800 * rem), 34, 17)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else RED)); ctx.fill()
    secs = max(0, math.ceil(ANS_T - t))
    text(ctx, f"{secs}s" if t < ANS_T else "TIME'S UP! WATCH...", W / 2, 297, 26, WHITE, stroke=(0, 0, 0), sw=3)

    # tap + falling stream into A (moving from frame 0)
    rrect(ctx, 470, 340, 120, 36, 10); ctx.set_source_rgb(0.55, 0.57, 0.62); ctx.fill()
    rrect(ctx, 520, 370, 40, 40, 8); ctx.fill()
    ctx.set_source_rgb(*WATER); ctx.set_line_width(16 if t < ANS_T else 24)
    ctx.move_to(540, 410)
    for k in range(1, 9):
        ctx.line_to(540 + 3 * math.sin(t * 25 + k), 410 + k * (BUCKETS["A"][2] - 30 - 410) / 8)
    ctx.stroke()

    for i, (src, h, tg, blk, pts) in enumerate(PIPES):
        if i != 3:
            draw_pipe(ctx, pts, start.get(i), t)
    draw_pipe(ctx, PIPES[3][4], start.get(3), t)   # B -> 3 drawn on top at the crossing
    # red cap on A -> C
    cx_, cy_ = PIPES[1][4][0][0] + 34, PIPES[1][4][0][1]
    blink = 1.0 if t < ANS_T else 1.0 + 0.25 * abs(math.sin(t * 8))
    ctx.save(); ctx.translate(cx_, cy_); ctx.scale(blink, blink)
    rrect(ctx, -14, -22, 28, 44, 6); ctx.set_source_rgb(*RED); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    if t >= ANS_T:
        text(ctx, "CAPPED!", cx_ + 70, cy_ - 52, 40, RED, stroke=(0, 0, 0), sw=5)

    for name in BUCKETS:
        draw_bucket(ctx, name, lv[name], t, glow=(name == "3" and t >= REVEAL_T))
    for name in "ABC":
        cx, top, bot, _, _ = BUCKETS[name]
        text(ctx, name, cx, (top + bot) / 2 + 10, 54, INK, stroke=WHITE, sw=6)
    for name in "1234":
        cx, top, bot, _, _ = BUCKETS[name]
        hi = t >= REVEAL_T and name == "3"
        rrect(ctx, cx - 42, bot + 22, 84, 76, 16)
        ctx.set_source_rgb(*(GREEN if hi else (0.12, 0.14, 0.22))); ctx.fill()
        text(ctx, name, cx, bot + 60, 58, WHITE, stroke=(0, 0, 0), sw=5)

    if t < ANS_T:
        rrect(ctx, 110, 1475, 860, 100, 24); ctx.set_source_rgba(0.08, 0.10, 0.18, 0.9); ctx.fill()
        text(ctx, "1, 2, 3 OR 4? COMMENT NOW!", W / 2, 1525, 50, GOLD, stroke=(0, 0, 0), sw=5)
    elif t >= REVEAL_T:
        u = ease_out_back(clamp((t - REVEAL_T) / 0.3))
        rrect(ctx, 90, 1460, 900, 135, 24); ctx.set_source_rgba(0.05, 0.22, 0.12, 0.92); ctx.fill()
        text(ctx, "BUCKET 3 FILLS FIRST!", W / 2, 1505, max(1, int(60 * u)), GREEN, stroke=(0, 0, 0), sw=6)
        text(ctx, "A TO C WAS CAPPED. DID YOU SEE IT?", W / 2, 1562, 34, WHITE, stroke=(0, 0, 0), sw=4)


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
    tone = ln.tone
    n = int(SR * DUR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    put(music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=150,
                  breaks=[(ANS_T - 0.2, ANS_T + 0.1)], build=(3.5, ANS_T)), 0, 0.55)
    for k in range(7):
        put(tone([1320], 0.08, 28, 0.25), 0.05 + k)
    for i, st in SIM[-1][1].items():
        put(tone([520, 780], 0.25, 10, 0.35), st)
    put(tone([300], 0.3, 12, 0.5), ANS_T + 0.05)          # cap thunk
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
        put(tone([f], 0.55, 5, 0.32), REVEAL_T + j * 0.07)
    ln._lane_finish(mix, path)


if __name__ == "__main__":
    print("bucket 3 full at %.2f s, pipe start times:" % FULL_T, {k: round(v, 2) for k, v in SIM[-1][1].items()})
    base.NAME, base.OUT, base.W, base.H, base.FPS = NAME, OUT, W, H, FPS
    base.render(draw_frame, DUR, build_audio,
                [("p00_first", 0.0), ("p01_mid", 4.0), ("p02_flow", 8.0), ("p03_ans", 11.0), ("thumbnail", 3.0)])
