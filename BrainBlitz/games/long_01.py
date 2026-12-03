"""Brain Blitz long_01 - "Can You Pass This Brain Test? 30 Puzzles, 4 Levels" (16:9, ~9 min, no voice).

8 puzzle types, all drawn procedurally and checked in code: math (BODMAS), sequence, number grid, odd one out,
balance scale, gears, water cups, tangled-line mouse maze. Levels: EASY 8 s | MEDIUM 10 s | HARD 12 s |
GENIUS 14 s to think, then a 5 s animated reveal and "+1 POINT". Intro, level cards, score table, end screen.
No invented statistics anywhere (no "only 2% pass").

Usage:  python games/long_01.py            -> output/long_01/long_01.mp4 (+ thumbnail.png, chapters.txt)
        python games/long_01.py --preview  -> one still per puzzle + sheet
"""
import os
import sys
import math
import random
import bisect
import subprocess

import numpy as np
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling games (maze_01, cups_01...)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "core"))  # shared engine
import lanes as ln  # noqa: E402
from lanes import clamp, ease, ease_out_back, rrect, fill_outline, INK  # noqa: E402
import cups_01 as cp  # noqa: E402   (pipe/valve helpers)
import maze_01 as mz  # noqa: E402   (mouse, cat, trap, cheese, hole, catmull)

NAME = "long_01"
OUT = os.path.join(ln.BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
SR = ln.SR
WHITE = (1, 1, 1)
RED = (0.88, 0.20, 0.25)
GREEN = (0.20, 0.78, 0.42)
YELLOW = (1.0, 0.92, 0.28)
WATER = (0.22, 0.62, 0.98)
WATER_HI = (0.62, 0.86, 1.0)
PIPE = (0.72, 0.76, 0.82)
NUM_COL = [(1.00, 0.62, 0.15), (0.20, 0.55, 0.95), (0.62, 0.38, 0.90), (0.95, 0.30, 0.45)]
LEVELS = [
    dict(name="EASY", col=(0.30, 0.80, 0.45), think=8.0, style="marimba", beat=10),
    dict(name="MEDIUM", col=(0.25, 0.60, 0.98), think=10.0, style="chiptune", beat=11),
    dict(name="HARD", col=(1.00, 0.58, 0.15), think=12.0, style="house", beat=12),
    dict(name="GENIUS", col=(0.90, 0.25, 0.40), think=14.0, style="dnb", beat=13),
]
REVEAL = 5.0
INTRO, LEVEL_CARD, OUTRO, ENDSCREEN = 7.0, 3.5, 16.0, 20.0
SHAPE_COL = {"circle": (0.95, 0.35, 0.35), "square": (0.25, 0.55, 0.95), "triangle": (0.25, 0.75, 0.40),
             "star": (1.0, 0.80, 0.15)}


def text(ctx, s, x, y, size, fill, stroke=None, sw=8, alpha=1.0, maxw=None):
    if maxw:
        while size > 20 and ln.text_w(ctx, s, size) > maxw:
            size -= 2
    return ln.text(ctx, s, x, y, size, fill, stroke=stroke, sw=sw, alpha=alpha)


# =============================================================================================== PUZZLES
def M(q, expr, opts, ans, why):
    return dict(kind="math", q=q, expr=expr, opts=opts, ans=ans, why=why)


PUZZLES = [
    # ------------------------------------------------------------------ LEVEL 1 EASY
    [M("SOLVE IT", "6 + 4 × 2 = ?", ["20", "14", "16", "12"], 1, "× FIRST: 4 × 2 = 8, THEN 6 + 8 = 14"),
     dict(kind="cups", q="WHICH CUP FILLS FIRST?", zigs=[0, 1, 2, 0], valves=[0, 0, 0, 1], amp=[80] * 4),
     dict(kind="seq", q="WHAT COMES NEXT?", seq=["2", "4", "6", "8", "?"], opts=["9", "12", "10", "16"], ans=2,
          why="+2 EVERY TIME: 8 + 2 = 10"),
     dict(kind="gears", q="WHICH WAY DOES THE LAST GEAR TURN?", n=3, first=1, loop=False),
     dict(kind="odd", q="WHICH ONE IS THE ODD ONE OUT?", opts=["CAT", "DOG", "CAR", "COW"], ans=2,
          why="CAR IS NOT AN ANIMAL"),
     dict(kind="maze", q="WHICH MOUSE GETS THE CHEESE?", rows=4, ans=3, seed=11),
     dict(kind="scale", q="WHICH IS THE HEAVIEST?",
          pans=[("circle", 1, "square", 1, 1), ("square", 1, "star", 1, 1)],
          opts=["circle", "square", "star"], ans=2, why="STAR > SQUARE > CIRCLE")],
    # ------------------------------------------------------------------ LEVEL 2 MEDIUM
    [M("CAREFUL...", "10 - 2 × 3 + 1 = ?", ["25", "13", "5", "3"], 2, "2 × 3 = 6 FIRST: 10 - 6 + 1 = 5"),
     dict(kind="seq", q="WHAT COMES NEXT?", seq=["3", "6", "12", "24", "?"], opts=["36", "48", "30", "42"], ans=1,
          why="DOUBLE EVERY TIME: 24 × 2 = 48"),
     dict(kind="grid", q="FIND THE MISSING NUMBER", grid=[[4, 9, 2], [3, 5, 7], [8, 1, None]],
          opts=["5", "6", "7", "9"], ans=1, why="EVERY ROW ADDS UP TO 15: 8 + 1 + 6"),
     dict(kind="cups", q="WHICH CUP FILLS FIRST?", zigs=[1, 0, 2, 1], valves=[0, 1, 0, 0], amp=[80] * 4),
     dict(kind="gears", q="WHICH WAY DOES THE LAST GEAR TURN?", n=5, first=-1, loop=False),
     dict(kind="odd", q="WHICH NUMBER IS THE ODD ONE OUT?", opts=["21", "35", "49", "50"], ans=3,
          why="21, 35 AND 49 ARE ALL IN THE 7 TIMES TABLE"),
     dict(kind="maze", q="WHICH MOUSE GETS THE CHEESE?", rows=6, ans=0, seed=23),
     dict(kind="scale", q="WHICH IS THE HEAVIEST?",
          pans=[("square", 1, "circle", 1, 1), ("circle", 1, "triangle", 1, 1), ("star", 1, "square", 1, 1)],
          opts=["star", "square", "circle", "triangle"], ans=3, why="TRIANGLE > CIRCLE > SQUARE > STAR")],
    # ------------------------------------------------------------------ LEVEL 3 HARD
    [M("NO CALCULATOR", "(8 + 4) ÷ 3 × 2 = ?", ["2", "6", "8", "16"], 2, "BRACKETS = 12, THEN 12 ÷ 3 = 4, 4 × 2 = 8"),
     dict(kind="seq", q="WHAT COMES NEXT?", seq=["1", "1", "2", "3", "5", "8", "?"], opts=["11", "12", "13", "16"],
          ans=2, why="ADD THE LAST TWO: 5 + 8 = 13"),
     dict(kind="grid", q="FIND THE MISSING NUMBER", grid=[[2, 3, 6], [4, 5, 20], [3, 7, None]],
          opts=["10", "21", "24", "17"], ans=1, why="FIRST × SECOND = THIRD: 3 × 7 = 21"),
     dict(kind="cups", q="WHICH CUP FILLS FIRST?", zigs=[1, 2, 0, 1], valves=[0, 0, 1, 1], amp=[80] * 4),
     dict(kind="gears", q="WHICH WAY DOES THE LAST GEAR TURN?", n=6, first=1, loop=False, jam_opt=True),
     dict(kind="odd", q="WHICH NUMBER IS THE ODD ONE OUT?", opts=["2", "9", "5", "7"], ans=1,
          why="2, 5 AND 7 ARE PRIME. 9 = 3 × 3"),
     dict(kind="maze", q="WHICH MOUSE GETS THE CHEESE?", rows=7, ans=2, seed=37),
     dict(kind="scale", q="4 CIRCLES = HOW MANY TRIANGLES?",
          pans=[("circle", 2, "square", 1, 0), ("square", 1, "triangle", 3, 0)],
          opts=["4", "6", "8", "12"], ans=1, why="4 CIRCLES = 2 SQUARES = 6 TRIANGLES")],
    # ------------------------------------------------------------------ LEVEL 4 GENIUS
    [M("THE CLASSIC TRAP", "8 ÷ 2 × 4 = ?", ["1", "16", "4", "8"], 1, "× AND ÷ GO LEFT TO RIGHT: 8 ÷ 2 = 4, 4 × 4 = 16"),
     dict(kind="seq", q="WHAT COMES NEXT?", seq=["2", "5", "10", "17", "?"], opts=["24", "25", "26", "27"], ans=2,
          why="+3, +5, +7, +9: 17 + 9 = 26"),
     dict(kind="gears", q="WHICH WAY DOES THE GREEN GEAR TURN?", n=3, first=1, loop=True, jam_opt=True),
     dict(kind="cups", q="WHICH CUP FILLS FIRST?", zigs=[0, 1, 1, 0], valves=[0, 1, 0, 0], amp=[80, 80, 120, 80]),
     dict(kind="grid", q="FIND THE MISSING NUMBER", grid=[[2, 3, 7], [3, 1, 10], [4, 2, None]],
          opts=["12", "14", "18", "20"], ans=2, why="FIRST × FIRST + SECOND: 4 × 4 + 2 = 18"),
     dict(kind="maze", q="WHICH MOUSE GETS THE CHEESE?", rows=8, ans=1, seed=53),
     dict(kind="scale", q="1 STAR = HOW MANY CIRCLES?",
          pans=[("star", 3, "square", 2, 0), ("square", 1, "circle", 6, 0)],
          opts=["2", "3", "4", "6"], ans=2, why="3 STARS = 2 SQUARES = 12 CIRCLES, SO 1 STAR = 4")],
]


# =============================================================================================== geometry builders
CUP_XS = [480, 800, 1120, 1440]
MAN_Y, CUP_TOP, CUP_BOT = 290, 720, 880
TAP = (960, 210)


def build_cups(p):
    pipes = []
    for i, x in enumerate(CUP_XS):
        pts = [(x, MAN_Y)]
        y = MAN_Y
        A = p["amp"][i]
        for z in range(p["zigs"][i]):
            pts += [(x, y + 35), (x + A, y + 35), (x + A, y + 105), (x, y + 105)]
            y += 140
        pts.append((x, CUP_TOP - 14))
        L = cp.plen(pts)
        d0 = (MAN_Y - TAP[1]) + abs(x - TAP[0])
        pipes.append(dict(pts=pts, len=L, d0=d0, valve=bool(p["valves"][i]), block=L * 0.42))
    open_d = {i: q["d0"] + q["len"] for i, q in enumerate(pipes) if not q["valve"]}
    best = min(open_d.values())
    winners = [i for i, d in open_d.items() if abs(d - best) < 1e-6]
    assert len(winners) == 1, (p, open_d)
    p["pipes"], p["ans"], p["arrive_d"] = pipes, winners[0], open_d
    p["speed"] = best / 2.4
    shut = [str(i + 1) for i in range(4) if pipes[i]["valve"]]
    p["why"] = (("PIPES " + " AND ".join(shut) + " ARE SHUT") if len(shut) > 1 else ("PIPE " + shut[0] + " IS SHUT")) \
        + f" - CUP {p['ans'] + 1} HAS THE SHORTEST OPEN ROUTE"
    p["n_opts"] = 0


MAZE_X = [600, 840, 1080, 1320]
MAZE_TOP, MAZE_BOT = 300, 860
SWAPS = [[(0, 1)], [(1, 2)], [(2, 3)], [(0, 1), (2, 3)]]


def chaikin(pts, it=3):
    for _ in range(it):
        new = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            new.append((0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]))
            new.append((0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1]))
        new.append(pts[-1])
        pts = new
    return pts


def build_maze(p):
    """Braid maze: each row swaps neighbouring lines (clean X crossings, never parallel overlaps)."""
    r = random.Random(p["seed"])
    occ = list(range(4))                 # occ[col] = mouse in that column
    rows = [list(occ)]
    last = None
    for k in range(p["rows"]):
        while True:
            sw = r.choice(SWAPS)
            if sw != last:
                break
        if k in (p["rows"] // 2, p["rows"] - 2) and p["rows"] >= 4:
            sw = [(1, 2)]                    # force the middle pair to cross so all four lines mix
        last = sw
        for a, b in sw:
            occ[a], occ[b] = occ[b], occ[a]
        rows.append(list(occ))
    col_of = [rows[-1].index(m) for m in range(4)]
    ends = [None] * 4
    ends[col_of[p["ans"]]] = "cheese"
    rest = ["cat", "trap", "hole"]
    r.shuffle(rest)
    for c in range(4):
        if ends[c] is None:
            ends[c] = rest.pop()
    n = len(rows)
    curves = []
    for m in range(4):
        pts = [(MAZE_X[m], MAZE_BOT + 20)]
        for k, row in enumerate(rows):
            y = MAZE_BOT - (MAZE_BOT - MAZE_TOP) * (k + 0.5) / n
            pts.append((MAZE_X[row.index(m)], y))
        pts.append((MAZE_X[col_of[m]], MAZE_TOP - 30))
        c = chaikin(pts)
        seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(c, c[1:])]
        cum = np.concatenate([[0], np.cumsum(seg)])
        curves.append(dict(curve=c, cum=cum, len=cum[-1], end=ends[col_of[m]], endx=MAZE_X[col_of[m]]))
    p["ends"], p["curves"] = ends, curves
    assert curves[p["ans"]]["end"] == "cheese"
    order = [i for i in range(4) if i != p["ans"]]
    p["arrive"] = {i: 2.4 + 0.5 * k for k, i in enumerate(order)}
    p["arrive"][p["ans"]] = 4.1
    culprit = [i for i in range(4) if curves[i]["end"] == "cat"][0]
    p["why"] = f"MOUSE {p['ans'] + 1} WINS - MOUSE {culprit + 1} RAN TO THE CAT"
    p["n_opts"] = 0


def build_gears(p):
    n = p["n"]
    k_s = 1.7 if n <= 3 else 1.35
    rs = [int(v * k_s) for v in [70, 55, 80, 60, 75, 58][:n]] if not p["loop"] else [110, 110, 110]
    centers = []
    if p["loop"]:
        cx, cy, R = 960, 470, (110 + 110 - 10) / math.sqrt(3)
        for k in range(3):
            a = -math.pi / 2 + k * 2 * math.pi / 3
            centers.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    else:
        total = sum(2 * r for r in rs) - 12 * (n - 1)
        x = 960 - total / 2 + rs[0]
        y = 520
        centers.append((x, y))
        for k in range(1, n):
            d = rs[k - 1] + rs[k] - 12
            ang = (0.45 if k % 2 else -0.45) if n > 3 else 0.0
            x += d * math.cos(ang)
            y += d * math.sin(ang)
            centers.append((x, y))
        sx = 960 - (centers[0][0] + centers[-1][0]) / 2
        centers = [(cx + sx, cy) for cx, cy in centers]
    p["rs"] = rs
    p["centers"] = centers
    if p["loop"]:
        p["ans"] = 2
        p["why"] = "3 GEARS IN A RING CAN'T TURN - THEY JAM!"
    else:
        last_cw = p["first"] * (1 if (n - 1) % 2 == 0 else -1)
        p["ans"] = 0 if last_cw == 1 else 1
        p["why"] = ("TOUCHING GEARS TURN OPPOSITE WAYS - " + str(n) + " GEARS: LAST ONE TURNS " +
                    ("CLOCKWISE" if last_cw == 1 else "ANTI-CLOCKWISE"))
    p["opts"] = ["CLOCKWISE", "ANTI-CLOCKWISE"] + (["IT JAMS"] if p.get("jam_opt") else [])
    p["n_opts"] = len(p["opts"])


for lv in PUZZLES:
    for p in lv:
        if p["kind"] == "cups":
            build_cups(p)
        elif p["kind"] == "maze":
            build_maze(p)
        elif p["kind"] == "gears":
            build_gears(p)
        else:
            p["n_opts"] = len(p["opts"])
assert sum(len(lv) for lv in PUZZLES) == 30


# =============================================================================================== timeline
SEGS = []          # (start, dur, kind, data)
t0 = 0.0


def add(dur, kind, data=None):
    global t0
    SEGS.append((t0, dur, kind, data))
    t0 += dur


add(INTRO, "intro")
n = 0
CHAPTERS = [(0.0, "Intro")]
for li, lv in enumerate(PUZZLES):
    CHAPTERS.append((t0, f"Level {li + 1} - {LEVELS[li]['name'].title()}"))
    add(LEVEL_CARD, "level", li)
    for p in lv:
        n += 1
        p["no"], p["lv"] = n, li
        add(LEVELS[li]["think"] + REVEAL, "puzzle", p)
CHAPTERS.append((t0, "Your Score"))
add(OUTRO, "outro")
add(ENDSCREEN, "end")
DUR = t0
STARTS = [s[0] for s in SEGS]


# =============================================================================================== drawing helpers
def pill(ctx, cx, cy, label, col, size=40, fg=WHITE, padx=28, k=1.0):
    w = ln.text_w(ctx, label, size) + 2 * padx
    h = size * 1.45
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(k, k)
    ctx.new_path()
    rrect(ctx, -w / 2, -h / 2, w, h, h / 2)
    fill_outline(ctx, col, 5)
    text(ctx, label, 0, 1, size, fg, stroke=INK if fg == WHITE else None, sw=5)
    ctx.restore()
    return w


def badge(ctx, x, y, num, r=34, col=None):
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    fill_outline(ctx, col or NUM_COL[(num - 1) % 4], 5)
    text(ctx, str(num), x, y + 2, r * 1.25, WHITE, stroke=INK, sw=5)


def draw_shape(ctx, kind, x, y, s=40):
    col = SHAPE_COL[kind]
    ctx.new_path()
    if kind == "circle":
        ctx.arc(x, y, s, 0, 2 * math.pi)
    elif kind == "square":
        rrect(ctx, x - s, y - s, 2 * s, 2 * s, 8)
    elif kind == "triangle":
        ctx.move_to(x, y - s * 1.1)
        ctx.line_to(x + s * 1.1, y + s * 0.85)
        ctx.line_to(x - s * 1.1, y + s * 0.85)
        ctx.close_path()
    else:
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            rr = s * 1.15 if k % 2 == 0 else s * 0.5
            (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
        ctx.close_path()
    fill_outline(ctx, col, 4)


def options_row(ctx, p, t_rel, think, y=920):
    opts = p["opts"]
    k = len(opts)
    bw = 380 if k == 4 else (460 if k == 3 else 520)
    gap = 40
    x0 = W / 2 - (k * bw + (k - 1) * gap) / 2
    rv = clamp((t_rel - think) / 0.35)
    for i, o in enumerate(opts):
        x = x0 + i * (bw + gap)
        correct = i == p["ans"]
        col = WHITE
        a = 1.0
        if rv > 0:
            col = GREEN if correct else (0.92, 0.92, 0.92)
            a = 1.0 if correct else 0.55
        ctx.save()
        if rv > 0 and correct:
            s = 1 + 0.06 * math.sin(min(1, rv) * math.pi)
            ctx.translate(x + bw / 2, y)
            ctx.scale(s, s)
            ctx.translate(-(x + bw / 2), -y)
        ctx.push_group()
        ctx.new_path()
        rrect(ctx, x, y - 62, bw, 124, 26)
        fill_outline(ctx, col, 6)
        if o in SHAPE_COL:
            draw_shape(ctx, o, x + bw / 2 + 20, y, 38)
        else:
            text(ctx, o, x + bw / 2 + 22, y + 2, 62 if len(o) < 6 else 44, INK, maxw=bw - 110)
        badge(ctx, x + 10, y - 58, i + 1, r=32)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
        ctx.restore()


def why_line(ctx, p, t_rel, think, y):
    k = clamp((t_rel - think - 0.5) / 0.4)
    if k <= 0:
        return
    w = ln.text_w(ctx, p["why"], 46) + 60
    w = min(w, 1760)
    ctx.new_path()
    rrect(ctx, W / 2 - w / 2, y - 38, w, 76, 22)
    ctx.set_source_rgba(1, 1, 1, 0.92 * k)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, k)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, p["why"], W / 2, y + 1, 46, INK, alpha=k, maxw=1700)


def header(ctx, p, t_rel):
    lv = LEVELS[p["lv"]]
    think = lv["think"]
    pill(ctx, 230, 70, f"LEVEL {p['lv'] + 1} | {lv['name']}", lv["col"], size=36)
    ctx.new_path()
    rrect(ctx, 430, 22, 1060, 100, 24)
    fill_outline(ctx, YELLOW, 6)
    text(ctx, p["q"], 960, 72, 60, INK, maxw=1000)
    text(ctx, f"{p['no']} / 30", 1565, 70, 46, INK)
    if t_rel < think:                                        # timer ring
        left = think - t_rel
        cx, cy, r = 1790, 72, 50
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, 2 * math.pi)
        fill_outline(ctx, WHITE, 5)
        ctx.new_path()
        ctx.arc(cx, cy, r - 9, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / think)
        ctx.set_source_rgb(*(RED if left < 3 else lv["col"]))
        ctx.set_line_width(11)
        ctx.stroke()
        text(ctx, str(max(1, math.ceil(left))), cx, cy + 3, 52, INK)
    else:                                                    # +1 point chip
        k = ease_out_back((t_rel - think - 0.3) / 0.35)
        if k > 0:
            pill(ctx, 1745, 72, "+1 POINT?", GREEN, size=34, k=k)
    ln.brand_badge(ctx, x=1800, y=960, d=96)


# ----------------------------------------------------------------- puzzle renderers
def draw_math(ctx, p, tr, think):
    ctx.new_path()
    rrect(ctx, 360, 210, 1200, 460, 30)
    fill_outline(ctx, (0.16, 0.36, 0.28), 10)
    for k in range(3):
        ctx.new_path()
        ctx.move_to(400, 260 + k * 7)
        ctx.line_to(1520, 260 + k * 7)
        ctx.set_source_rgba(1, 1, 1, 0.04)
        ctx.stroke()
    expr = p["expr"]
    if tr >= think + 0.4:
        expr = expr.replace("?", p["opts"][p["ans"]])
    text(ctx, expr, 960, 440, 150, (0.97, 0.97, 0.93), maxw=1100)
    text(ctx, p.get("q2", ""), 960, 610, 40, WHITE)
    why_line(ctx, p, tr, think, 760)
    options_row(ctx, p, tr, think)


def draw_seq(ctx, p, tr, think):
    seq = p["seq"]
    k = len(seq)
    bw, gap = 190, 26
    x0 = W / 2 - (k * bw + (k - 1) * gap) / 2
    for i, s in enumerate(seq):
        x = x0 + i * (bw + gap)
        q = s == "?"
        ctx.new_path()
        rrect(ctx, x, 330, bw, 210, 26)
        fill_outline(ctx, YELLOW if q else WHITE, 6)
        if q and tr >= think + 0.4:
            kk = ease_out_back((tr - think - 0.4) / 0.35)
            text(ctx, p["opts"][p["ans"]], x + bw / 2, 437, 110 * kk, GREEN, stroke=INK, sw=6)
        else:
            text(ctx, s, x + bw / 2, 437, 110, INK, maxw=bw - 20)
        if i < k - 1:
            text(ctx, ",", x + bw + gap / 2, 480, 70, INK)
    why_line(ctx, p, tr, think, 700)
    options_row(ctx, p, tr, think)


def draw_grid(ctx, p, tr, think):
    g = p["grid"]
    cs = 150
    x0, y0 = W / 2 - 1.5 * cs, 200
    for r in range(3):
        for c in range(3):
            v = g[r][c]
            x, y = x0 + c * cs, y0 + r * cs
            ctx.new_path()
            rrect(ctx, x + 6, y + 6, cs - 12, cs - 12, 18)
            fill_outline(ctx, YELLOW if v is None else WHITE, 5)
            if v is None:
                if tr >= think + 0.4:
                    kk = ease_out_back((tr - think - 0.4) / 0.35)
                    text(ctx, p["opts"][p["ans"]], x + cs / 2, y + cs / 2 + 2, 80 * kk, GREEN, stroke=INK, sw=6)
                else:
                    text(ctx, "?", x + cs / 2, y + cs / 2 + 2, 84, INK)
            else:
                text(ctx, str(v), x + cs / 2, y + cs / 2 + 2, 76, INK)
    why_line(ctx, p, tr, think, 735)
    options_row(ctx, p, tr, think)


def draw_odd(ctx, p, tr, think):
    k = len(p["opts"])
    bw, gap = 330, 50
    x0 = W / 2 - (k * bw + (k - 1) * gap) / 2
    rv = clamp((tr - think) / 0.35)
    for i, o in enumerate(p["opts"]):
        x = x0 + i * (bw + gap)
        correct = i == p["ans"]
        col = WHITE if rv <= 0 else ((1.0, 0.86, 0.86) if correct else WHITE)
        ctx.new_path()
        rrect(ctx, x, 280, bw, 330, 30)
        fill_outline(ctx, col, 7)
        text(ctx, o, x + bw / 2, 445, 120 if len(o) < 4 else 90, INK, maxw=bw - 40)
        badge(ctx, x + bw / 2, 640, i + 1, r=40)
        if rv > 0 and correct:                               # red circle around the odd one
            ctx.new_path()
            ctx.arc(x + bw / 2, 445, 200 * (0.8 + 0.2 * rv), 0, 2 * math.pi)
            ctx.set_source_rgba(*RED, rv)
            ctx.set_line_width(10)
            ctx.stroke()
    why_line(ctx, p, tr, think, 790)


def draw_scale_unit(ctx, cx, cy, left, nl, right, nr, heavy, tt, narrow=False):
    """Balance scale; heavy = 1 left side down, -1 right down, 0 level."""
    ang = 0.0 if heavy == 0 else (-0.16 if heavy > 0 else 0.16) * (0.85 + 0.15 * math.sin(tt * 2))
    ctx.new_path()                                           # stand
    ctx.move_to(cx - 70, cy + 210)
    ctx.line_to(cx + 70, cy + 210)
    ctx.line_to(cx, cy + 10)
    ctx.close_path()
    fill_outline(ctx, (0.62, 0.45, 0.30), 5)
    bl = 220 if not narrow else 165
    lx, rx = cx - bl * math.cos(ang), cx + bl * math.cos(ang)
    ly, ry = cy - bl * math.sin(ang), cy + bl * math.sin(ang)
    ln.limb(ctx, [(lx, ly), (rx, ry)], (0.85, 0.70, 0.40), 14)
    ctx.new_path()
    ctx.arc(cx, cy, 14, 0, 2 * math.pi)
    fill_outline(ctx, (0.85, 0.70, 0.40), 4)
    for px, py, kind, cnt in ((lx, ly, left, nl), (rx, ry, right, nr)):
        ctx.new_path()
        ctx.move_to(px, py)
        ctx.line_to(px - 70, py + 90)
        ctx.move_to(px, py)
        ctx.line_to(px + 70, py + 90)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.new_path()
        rrect(ctx, px - 95, py + 88, 190, 18, 8)
        fill_outline(ctx, (0.80, 0.82, 0.86), 4)
        s = 28 if cnt <= 2 else 20
        tot = cnt * (2 * s + 8) - 8
        for j in range(cnt):
            draw_shape(ctx, kind, px - tot / 2 + s + j * (2 * s + 8), py + 88 - s - 4, s)


def draw_scale(ctx, p, tr, think):
    pans = p["pans"]
    k = len(pans)
    xs = [960] if k == 1 else ([620, 1300] if k == 2 else [370, 960, 1550])
    for (left, nl, right, nr, rel), x in zip(pans, xs):
        heavy = 0 if rel == 0 else -1                       # rel 1 = right side is heavier
        draw_scale_unit(ctx, x, 360, left, nl, right, nr, heavy, tr, narrow=k == 3)
    why_line(ctx, p, tr, think, 760)
    options_row(ctx, p, tr, think)


def gear(ctx, x, y, r, ang, col, teeth=None):
    teeth = teeth or max(8, int(r / 7))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.new_path()
    for k in range(teeth * 2):
        a0 = k * math.pi / teeth
        rr = r + 12 if k % 2 == 0 else r - 4
        ctx.line_to(rr * math.cos(a0 - 0.12), rr * math.sin(a0 - 0.12))
        ctx.line_to(rr * math.cos(a0 + math.pi / teeth - 0.12), rr * math.sin(a0 + math.pi / teeth - 0.12))
    ctx.close_path()
    fill_outline(ctx, col, 4)
    ctx.new_path()
    ctx.arc(0, 0, r * 0.35, 0, 2 * math.pi)
    fill_outline(ctx, WHITE, 4)
    ctx.new_path()
    ctx.move_to(0, -r * 0.35)
    ctx.line_to(0, -r + 6)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


def arrow_arc(ctx, x, y, r, cw, col):
    a0, a1 = (-2.4, -0.7) if cw else (-0.7, -2.4)
    ctx.new_path()
    if cw:
        ctx.arc(x, y, r, a0, a1)
    else:
        ctx.arc_negative(x, y, r, a0, a1)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(12)
    ctx.stroke()
    ex, ey = x + r * math.cos(a1), y + r * math.sin(a1)
    tang = a1 + (math.pi / 2 if cw else -math.pi / 2)
    ctx.new_path()
    ctx.move_to(ex + 26 * math.cos(tang), ey + 26 * math.sin(tang))
    ctx.line_to(ex + 18 * math.cos(tang + 2.3), ey + 18 * math.sin(tang + 2.3))
    ctx.line_to(ex + 18 * math.cos(tang - 2.3), ey + 18 * math.sin(tang - 2.3))
    ctx.close_path()
    ctx.fill()


def draw_gears(ctx, p, tr, think):
    rs, cs = p["rs"], p["centers"]
    n = len(cs)
    spin = max(0.0, tr - think - 0.3)
    jam = p["loop"]
    for k, ((x, y), r) in enumerate(zip(cs, rs)):
        col = (0.70, 0.74, 0.80)
        if k == 0:
            col = (1.0, 0.70, 0.25)
        if (k == n - 1 and not jam) or (jam and k == 2):
            col = (0.35, 0.80, 0.45)
        if jam:
            ang = 0.05 * math.sin(spin * 40) * clamp(spin * 3) if spin > 0 else 0.0
        else:
            ang = p["first"] * (1 if k % 2 == 0 else -1) * spin * 1.6 * rs[0] / r
        gear(ctx, x, y, r, ang + k * 0.3, col)
    arrow_arc(ctx, cs[0][0], cs[0][1], rs[0] + 40, p["first"] == 1, RED)
    lx, ly = cs[-1] if not jam else cs[2]
    lr = rs[-1] if not jam else rs[2]
    text(ctx, "?", lx, ly + 2, 60, INK)
    if tr >= think + 0.4 and jam:
        kk = ease_out_back((tr - think - 0.4) / 0.35)
        pill(ctx, 1480, 470, "JAMMED!", RED, size=60, k=kk)
    why_line(ctx, p, tr, think, 790 if not jam else 805)
    options_row(ctx, p, tr, think, y=935)


def draw_cups(ctx, p, tr, think):
    pipes = p["pipes"]
    f = max(0.0, (tr - think - 0.2) * p["speed"])
    ctx.new_path()                                           # tap
    rrect(ctx, 880, 150, 160, 40, 12)
    fill_outline(ctx, PIPE, 5)
    ctx.new_path()
    rrect(ctx, 935, 170, 50, 60, 12)
    fill_outline(ctx, PIPE, 5)
    ctx.new_path()
    rrect(ctx, 900, 128, 120, 24, 10)
    fill_outline(ctx, RED, 4)
    feed = [(960, 230), (960, MAN_Y)]
    man = [(CUP_XS[0], MAN_Y), (CUP_XS[-1], MAN_Y)]
    for pts in [feed, man] + [q["pts"] for q in pipes]:
        cp.stroke_poly(ctx, pts, INK, 40)
    for pts in [feed, man] + [q["pts"] for q in pipes]:
        cp.stroke_poly(ctx, pts, PIPE, 30)
    if f > 0:                                                # water: feed, manifold both ways, drops
        fd = min(f, 70)
        cp.stroke_poly(ctx, cp.sub_poly(feed, fd), WATER, 20)
        rest = f - 70
        if rest > 0:
            for xend in (CUP_XS[0], CUP_XS[-1]):
                L = abs(xend - 960)
                d = min(rest, L)
                xx = 960 + (d if xend > 960 else -d)
                cp.stroke_poly(ctx, [(960, MAN_Y), (xx, MAN_Y)], WATER, 20)
    for i, q in enumerate(pipes):
        d = f - q["d0"]
        if d > 0:
            lim = q["block"] if q["valve"] else q["len"]
            part = cp.sub_poly(q["pts"], min(d, lim))
            if len(part) > 1:
                cp.stroke_poly(ctx, part, WATER, 20)
                cp.stroke_poly(ctx, part, WATER_HI, 5)
    ring = clamp((tr - think - 3.0) / 0.3)
    for q in pipes:
        if q["valve"]:
            bx, by = cp.point_at(q["pts"], q["block"])
            cp.draw_valve(ctx, bx, by, tr, ring)
    for i, x in enumerate(CUP_XS):                           # cups
        q = pipes[i]
        lvl = 0.0
        if not q["valve"]:
            arr = (q["d0"] + q["len"]) / p["speed"] + think + 0.2
            lvl = clamp((tr - arr) / 1.2)
        ctx.save()
        ctx.new_path()
        ctx.move_to(x - 80, CUP_TOP)
        ctx.line_to(x + 80, CUP_TOP)
        ctx.line_to(x + 62, CUP_BOT)
        ctx.line_to(x - 62, CUP_BOT)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.6)
        ctx.fill_preserve()
        ctx.clip()
        if lvl > 0:
            wy = CUP_BOT - (CUP_BOT - CUP_TOP - 8) * lvl
            ctx.rectangle(x - 100, wy, 200, CUP_BOT - wy + 5)
            ctx.set_source_rgb(*WATER)
            ctx.fill()
        ctx.restore()
        ctx.new_path()
        ctx.move_to(x - 80, CUP_TOP)
        ctx.line_to(x + 80, CUP_TOP)
        ctx.line_to(x + 62, CUP_BOT)
        ctx.line_to(x - 62, CUP_BOT)
        ctx.close_path()
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5)
        ctx.stroke()
        badge(ctx, x, CUP_BOT + 50, i + 1, r=34)
        if i == p["ans"] and lvl >= 1:
            pill(ctx, x, CUP_TOP - 40, "FIRST!", GREEN, size=34)
    why_line(ctx, p, tr, think, 1035)


def draw_maze(ctx, p, tr, think):
    cvs = p["curves"]
    for c in cvs:
        mz.stroke_pts(ctx, c["curve"], INK, 14)
        mz.stroke_pts(ctx, c["curve"], (0.94, 0.92, 0.86), 5)
    run = tr - think - 0.2
    for i, c in enumerate(cvs):
        pr = clamp(run / p["arrive"][i]) if run > 0 else 0.0
        if pr > 0:
            dd = c["len"] * ease(pr)
            idx = max(1, int(np.searchsorted(c["cum"], dd)))
            mz.stroke_pts(ctx, c["curve"][:idx + 1], NUM_COL[i], 10)
    react = {}
    for i, c in enumerate(cvs):
        react[c["end"]] = clamp((run - p["arrive"][i]) / 0.3) if run > 0 else 0.0
    for col_i, end in enumerate(p["ends"]):
        x = MAZE_X[col_i]
        ctx.save()
        ctx.translate(x, MAZE_TOP - 80)
        ctx.scale(0.75, 0.75)
        ctx.translate(-x, -(MAZE_TOP - 80))
        if end == "cat":
            mz.draw_cat(ctx, x, MAZE_TOP - 60, tr, pounce=react[end])
        elif end == "trap":
            mz.draw_trap(ctx, x, MAZE_TOP - 60, tr, snap=react[end])
        elif end == "cheese":
            mz.draw_cheese(ctx, x, MAZE_TOP - 60, tr, win=react[end])
        else:
            mz.draw_hole(ctx, x, MAZE_TOP - 60, tr)
        ctx.restore()
    for i, c in enumerate(cvs):
        pr = clamp(run / p["arrive"][i]) if run > 0 else 0.0
        d = c["len"] * ease(pr)
        j = max(1, min(int(np.searchsorted(c["cum"], d)), len(c["curve"]) - 1))
        a, b = c["curve"][j - 1], c["curve"][j]
        ang = math.atan2(b[1] - a[1], b[0] - a[0]) if pr > 0 else -math.pi / 2
        mz.draw_mouse(ctx, a[0], a[1], ang, NUM_COL[i], tr if 0 < pr < 1 else 0.0,
                      scared=pr >= 1 and c["end"] != "cheese", s=0.8)
        badge(ctx, MAZE_X[i], MAZE_BOT + 95, i + 1, r=32)
    why_line(ctx, p, tr, think, 1035)


RENDER = {"math": draw_math, "seq": draw_seq, "grid": draw_grid, "odd": draw_odd, "scale": draw_scale,
          "gears": draw_gears, "cups": draw_cups, "maze": draw_maze}


# ----------------------------------------------------------------- non-puzzle segments
def draw_intro(ctx, t):
    k = ease_out_back(t / 0.6)
    ctx.new_path()
    rrect(ctx, 260, 170, 1400, 170, 36)
    fill_outline(ctx, YELLOW, 8)
    text(ctx, "CAN YOU PASS THIS BRAIN TEST?", 960, 258, 100 * k, INK, maxw=1320)
    text(ctx, "30 PUZZLES  |  4 LEVELS", 960, 430, 76, WHITE, stroke=INK, sw=9,
         alpha=clamp((t - 0.6) / 0.4))
    for i, lv in enumerate(LEVELS):
        kk = ease_out_back((t - 1.2 - 0.35 * i) / 0.4)
        if kk > 0:
            pill(ctx, 420 + i * 360, 600, f"{i + 1}. {lv['name']}", lv["col"], size=46, k=kk)
    kk = clamp((t - 3.0) / 0.4)
    text(ctx, "+1 POINT FOR EVERY RIGHT ANSWER - KEEP COUNT!", 960, 760, 54, INK, alpha=kk)
    if t > 5.2:
        pill(ctx, 960, 900, "LET'S GO!", GREEN, size=64, k=ease_out_back((t - 5.2) / 0.4))
    ln.brand_badge(ctx, x=1800, y=960, d=96)


def draw_level(ctx, li, t):
    lv = LEVELS[li]
    k = ease_out_back(t / 0.5)
    pill(ctx, 960, 400, f"LEVEL {li + 1}", lv["col"], size=130, k=k)
    text(ctx, lv["name"], 960, 600, 110, INK, alpha=clamp((t - 0.4) / 0.3))
    sub = {0: "WARM UP", 1: "GETTING TRICKY", 2: "THINK CAREFULLY", 3: "THE FINAL LEVEL"}[li]
    text(ctx, f"{sub}  |  {int(lv['think'])} SECONDS EACH", 960, 740, 52, WHITE, stroke=INK, sw=7,
         alpha=clamp((t - 0.8) / 0.3))
    ln.brand_badge(ctx, x=1800, y=960, d=96)


def draw_outro(ctx, t):
    k = ease_out_back(t / 0.5)
    ctx.new_path()
    rrect(ctx, 560, 90, 800, 150, 36)
    fill_outline(ctx, YELLOW, 8)
    text(ctx, "WHAT'S YOUR SCORE?", 960, 166, 96 * k, INK)
    rows = [("0 - 10", "BEGINNER", (0.80, 0.80, 0.84)), ("11 - 20", "SMART", LEVELS[1]["col"]),
            ("21 - 26", "BRILLIANT", LEVELS[2]["col"]), ("27 - 30", "GENIUS", LEVELS[3]["col"])]
    for i, (rng, lab, col) in enumerate(rows):
        kk = ease_out_back((t - 0.8 - 0.5 * i) / 0.4)
        if kk <= 0:
            continue
        y = 330 + i * 140
        ctx.save()
        ctx.translate(960, y)
        ctx.scale(kk, kk)
        ctx.new_path()
        rrect(ctx, -520, -55, 1040, 110, 28)
        fill_outline(ctx, col, 6)
        text(ctx, rng, -300, 2, 66, INK)
        text(ctx, lab, 200, 2, 66, WHITE, stroke=INK, sw=7)
        ctx.restore()
    if t > 3.5:
        a = clamp((t - 3.5) / 0.4)
        text(ctx, "COMMENT YOUR SCORE BELOW!", 960, 930, 70, RED, stroke=WHITE, sw=8, alpha=a)
        text(ctx, "WHICH PUZZLE TRICKED YOU?", 960, 1020, 48, INK, alpha=a)
    ln.brand_badge(ctx, x=1800, y=960, d=96)


def draw_end(ctx, t):
    text(ctx, "THANKS FOR PLAYING!", 960, 140, 90, INK)
    text(ctx, "WATCH NEXT", 520, 330, 56, WHITE, stroke=INK, sw=7)
    text(ctx, "SUBSCRIBE FOR DAILY PUZZLES", 1400, 330, 48, WHITE, stroke=INK, sw=7)
    ln.brand_badge(ctx, x=1800, y=960, d=96)


def draw_raw(ctx, t):
    ln.paper_bg(ctx, 0, 0, W, H)
    i = max(0, bisect.bisect_right(STARTS, t) - 1)
    st, dur, kind, data = SEGS[i]
    tr = t - st
    if kind == "intro":
        draw_intro(ctx, tr)
    elif kind == "level":
        draw_level(ctx, data, tr)
    elif kind == "puzzle":
        think = LEVELS[data["lv"]]["think"]
        RENDER[data["kind"]](ctx, data, tr, think)
        header(ctx, data, tr)
    elif kind == "outro":
        draw_outro(ctx, tr)
    else:
        draw_end(ctx, tr)
    # quick white flash between segments
    if tr < 0.12 and i > 0:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(1, 1, 1, 1 - tr / 0.12)
        ctx.fill()


def draw_frame(ctx, t):
    draw_raw(ctx, t)


# =============================================================================================== audio
def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n_s = int(SR * DUR)
    mix = np.zeros(n_s)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n_s, i + len(sig))
        if 0 <= i < n_s:
            mix[i:j] += sig[:j - i] * vol

    from beats import music_bed
    # one bed per level (intro joins level 1, outro gets a calm marimba)
    bounds = [(0.0, "marimba", 10)]
    for st, dur, kind, data in SEGS:
        if kind == "level" and data > 0:
            bounds.append((st, LEVELS[data]["style"], LEVELS[data]["beat"]))
        if kind == "outro":
            bounds.append((st, "marimba", 14))
    bounds.append((DUR, None, None))
    for (a, style, beat), (b, _, _) in zip(bounds, bounds[1:]):
        bed = music_bed(b - a + 0.5, style=style, beat_no=beat, seed=beat)
        fade = int(SR * 0.4)
        bed[:fade] *= np.linspace(0, 1, fade)
        bed[-fade:] *= np.linspace(1, 0, fade)
        put(bed, a, 0.32)
    for st, dur, kind, data in SEGS:
        if kind == "level":
            tt = np.arange(int(SR * 0.6)) / SR
            put(noise(0.6, 6, 7) * np.minimum(1, tt / 0.3) * np.exp(-tt * 3) * 0.5, st)
            put(tone([523, 659, 784], 0.6, 4, 0.35), st + 0.3)
        if kind == "puzzle":
            think = LEVELS[data["lv"]]["think"]
            put(tone([880, 1320], 0.18, 12, 0.2), st + 0.05)            # new puzzle blip
            for k in range(3):                                         # last 3 seconds ticking
                put(tone([1400], 0.08, 35, 0.3), st + think - 3 + k)
            put(tone([300, 200], 0.25, 10, 0.25), st + think)           # time up
            for j, f in enumerate([1046.5, 1318.5, 1568.0]):            # reveal chime
                put(tone([f], 0.5, 6, 0.22), st + think + 0.4 + j * 0.07)
        if kind == "outro":
            put(tone([784, 988, 1175], 1.4, 3, 0.3), st + 0.2)
    ln._lane_finish(mix, path)


# =============================================================================================== main
def thumbnail(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    ln.paper_bg(ctx, 0, 0, W, H)
    p = PUZZLES[3][2]                                        # the gear ring (genius) as the picture
    ctx.save()
    ctx.translate(1350, 560)
    ctx.scale(1.25, 1.25)
    ctx.translate(-960, -520)
    for (x, y), r, col in zip(p["centers"], p["rs"], [(1.0, 0.70, 0.25), (0.70, 0.74, 0.80), (0.35, 0.80, 0.45)]):
        gear(ctx, x, y, r, 0.4, col)
    text(ctx, "?", p["centers"][2][0], p["centers"][2][1] + 2, 70, INK)
    ctx.restore()
    ctx.new_path()
    rrect(ctx, 80, 150, 960, 420, 40)
    fill_outline(ctx, YELLOW, 10)
    text(ctx, "CAN YOU", 560, 270, 150, INK)
    text(ctx, "PASS?", 560, 450, 190, RED, stroke=INK, sw=10)
    for i, lv in enumerate(LEVELS):
        pill(ctx, 230 + i * 250, 700, lv["name"], lv["col"], size=44)
    text(ctx, "30 PUZZLES", 560, 860, 110, WHITE, stroke=INK, sw=12)
    ln.brand_badge(ctx, x=1760, y=40, d=120)
    s.write_to_png(path)


def main():
    preview = "--preview" in sys.argv
    print(f"duration {DUR:.1f}s ({DUR / 60:.2f} min)")
    with open(os.path.join(OUT, "chapters.txt"), "w") as f:
        for st, lab in CHAPTERS:
            f.write(f"{int(st // 60)}:{int(st % 60):02d} {lab}\n")
    print(open(os.path.join(OUT, "chapters.txt")).read())
    for lv in PUZZLES:
        for p in lv:
            ans = p["opts"][p["ans"]] if p.get("opts") else f"#{p['ans'] + 1}"
            print(f"  {p['no']:2d} L{p['lv'] + 1} {p['kind']:5s} ans={ans}")
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    thumbnail(os.path.join(OUT, "thumbnail.png"))
    if preview:
        shots = []
        for st, dur, kind, data in SEGS:
            if kind == "puzzle":
                think = LEVELS[data["lv"]]["think"]
                shots += [(f"q{data['no']:02d}a", st + 1.0), (f"q{data['no']:02d}b", st + think + 4.6)]
            else:
                shots.append((f"{kind}_{int(st)}", st + min(dur - 0.1, 6.0)))
        for name, t in shots:
            draw_frame(ctx, t)
            surf.write_to_png(os.path.join(OUT, name + ".png"))
        print("previews in", OUT)
        return
    wav = os.path.join(OUT, "audio.wav")
    build_audio(wav)
    mp4 = os.path.join(OUT, NAME + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    total = int(DUR * FPS)
    for fr in range(total):
        draw_frame(ctx, fr / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
        if fr % 900 == 0:
            print(f"frame {fr}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
