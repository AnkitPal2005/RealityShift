"""Brain Blitz cube_solve_5min - "How to Solve a 3x3 Rubik's Cube in 5 Minutes!" (16:9, 5:00 / 300s, English-only).

Mathematically real 3D-projected 27-cubie Rubik's Cube renderer in PyCairo:
  - Smooth 3D slice rotations (R, R', U, U', L, L', D, D', F, F'), back-face culling & Z-sorting.
  - 8 clear Chapters (~5:00 total) teaching the beginner Layer-by-Layer method with live move pills,
    curved turn arrows, step progress tracker, and a final 7-step cheat sheet.
  - Generates output/cube_solve_5min/cube_solve_5min.mp4, thumbnail.png, and chapters.txt.

Usage:  python games/cube_solve_5min.py --preview   -> 8 chapter preview stills + thumbnail.png
        python games/cube_solve_5min.py             -> full 5-minute 1920x1080 MP4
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
from lanes import clamp, ease, ease_out_back, fill_outline, rrect, text  # noqa: E402
from shade import box, orb, soft  # noqa: E402

NAME = "cube_solve_5min"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
SR = ln.SR

WHITE = (0.98, 0.98, 0.97)
YELLOW = (1.00, 0.85, 0.14)
GREEN = (0.14, 0.78, 0.38)
BLUE = (0.16, 0.48, 0.94)
RED = (0.92, 0.20, 0.24)
ORANGE = (1.00, 0.50, 0.10)
PLASTIC = (0.08, 0.09, 0.13)
CYAN = (0.26, 0.88, 1.00)
GOLD = (1.00, 0.85, 0.18)
INK = (0.06, 0.07, 0.12)

FACE_COL = {"U": WHITE, "D": YELLOW, "F": GREEN, "B": BLUE, "R": RED, "L": ORANGE}
FACE_NORM = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}

# =============================================================================
# Real 27-Cubie 3D Rubik's Cube Engine
# =============================================================================

def make_solved_cube():
    """Returns list of 26 outer cubies: {'pos': (x,y,z), 'faces': {dir: col}}."""
    cubies = []
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            for z in (-1, 0, 1):
                if (x, y, z) == (0, 0, 0):
                    continue
                faces = {}
                if y == 1:
                    faces["U"] = WHITE
                if y == -1:
                    faces["D"] = YELLOW
                if z == 1:
                    faces["F"] = GREEN
                if z == -1:
                    faces["B"] = BLUE
                if x == 1:
                    faces["R"] = RED
                if x == -1:
                    faces["L"] = ORANGE
                cubies.append({"pos": (x, y, z), "faces": faces})
    return cubies


def clone_cube(c):
    return [{"pos": cu["pos"], "faces": dict(cu["faces"])} for cu in c]


def _rot_vec(v, axis, sign):
    x, y, z = v
    if axis == "x":
        return (x, -sign * z, sign * y)
    if axis == "y":
        return (sign * z, y, -sign * x)
    return (-sign * y, sign * x, z)


MOVE_SPEC = {
    "R": ("x", 1, -1), "R'": ("x", 1, 1),
    "L": ("x", -1, 1), "L'": ("x", -1, -1),
    "U": ("y", 1, -1), "U'": ("y", 1, 1),
    "D": ("y", -1, 1), "D'": ("y", -1, -1),
    "F": ("z", 1, -1), "F'": ("z", 1, 1),
    "B": ("z", -1, 1), "B'": ("z", -1, -1),
}


def inv_move(mv):
    return mv[:-1] if mv.endswith("'") else mv + "'"


def apply_move(cube, mv):
    if mv.endswith("2"):
        apply_move(cube, mv[:-1])
        apply_move(cube, mv[:-1])
        return
    axis, layer, sign = MOVE_SPEC[mv]
    idx = {"x": 0, "y": 1, "z": 2}[axis]
    norm_to_dir = {v: k for k, v in FACE_NORM.items()}
    for cu in cube:
        if cu["pos"][idx] == layer:
            cu["pos"] = _rot_vec(cu["pos"], axis, sign)
            new_f = {}
            for d, col in cu["faces"].items():
                nd = norm_to_dir[_rot_vec(FACE_NORM[d], axis, sign)]
                new_f[nd] = col
            cu["faces"] = new_f


def apply_seq(cube, seq):
    for mv in seq:
        apply_move(cube, mv)


def _rot3d(pt, ax, ay, az):
    x, y, z = pt
    if ax:
        c, s = math.cos(ax), math.sin(ax)
        y, z = y * c - z * s, y * s + z * c
    if ay:
        c, s = math.cos(ay), math.sin(ay)
        x, z = x * c + z * s, -x * s + z * c
    if az:
        c, s = math.cos(az), math.sin(az)
        x, y = x * c - y * s, x * s + y * c
    return (x, y, z)


def _slice_rot(pt, axis, ang):
    x, y, z = pt
    c, s = math.cos(ang), math.sin(ang)
    if axis == "x":
        return (x, y * c - z * s, y * s + z * c)
    if axis == "y":
        return (x * c + z * s, y, -x * s + z * c)
    return (x * c - y * s, x * s + y * c, z)


def draw_cube(ctx, cube, cx, cy, size=140.0, yaw=0.58, pitch=-0.46, active_mv=None, mv_u=0.0, flip_y=False):
    """3D perspective projection of 26 cubies with live animated slice rotation."""
    half = 0.48
    st = 0.39
    ax_slice, layer_slice, ang_slice = None, None, 0.0
    if active_mv:
        base_mv = active_mv[:-1] if active_mv.endswith("2") else active_mv
        ax_slice, layer_slice, sign = MOVE_SPEC[base_mv]
        total_ang = math.pi * (1.0 if active_mv.endswith("2") else 0.5) * sign
        ang_slice = total_ang * ease(clamp(mv_u))

    idx_map = {"x": 0, "y": 1, "z": 2}
    quads = []

    for cu in cube:
        px, py, pz = cu["pos"]
        in_slice = ax_slice is not None and cu["pos"][idx_map[ax_slice]] == layer_slice
        for d, col in FACE_NORM.items():
            # Draw black plastic inner face + colored sticker if present
            nx, ny, nz = FACE_NORM[d]
            # 4 corners of cubie face in local cubie space
            if abs(nx) == 1:
                pts_local = [(px + nx * half, py + dy, pz + dz) for dy, dz in ((-half, -half), (half, -half), (half, half), (-half, half))]
                stk_local = [(px + nx * (half + 0.01), py + dy, pz + dz) for dy, dz in ((-st, -st), (st, -st), (st, st), (-st, st))]
            elif abs(ny) == 1:
                pts_local = [(px + dx, py + ny * half, pz + dz) for dx, dz in ((-half, -half), (half, -half), (half, half), (-half, half))]
                stk_local = [(px + dx, py + ny * (half + 0.01), pz + dz) for dx, dz in ((-st, -st), (st, -st), (st, st), (-st, st))]
            else:
                pts_local = [(px + dx, py + dy, pz + nz * half) for dx, dy in ((-half, -half), (half, -half), (half, half), (-half, half))]
                stk_local = [(px + dx, py + dy, pz + nz * (half + 0.01)) for dx, dy in ((-st, -st), (st, -st), (st, st), (-st, st))]

            n_vec = (nx, ny, nz)
            if in_slice:
                pts_local = [_slice_rot(p, ax_slice, ang_slice) for p in pts_local]
                stk_local = [_slice_rot(p, ax_slice, ang_slice) for p in stk_local]
                n_vec = _slice_rot(n_vec, ax_slice, ang_slice)

            if flip_y:
                pts_local = [(p[0], -p[1], -p[2]) for p in pts_local]
                stk_local = [(p[0], -p[1], -p[2]) for p in stk_local]
                n_vec = (n_vec[0], -n_vec[1], -n_vec[2])

            # World camera rotation
            n_w = _rot3d(_rot3d(n_vec, 0, yaw, 0), pitch, 0, 0)
            if n_w[2] <= 0.02:
                continue

            pts_w = [_rot3d(_rot3d(p, 0, yaw, 0), pitch, 0, 0) for p in pts_local]
            stk_w = [_rot3d(_rot3d(p, 0, yaw, 0), pitch, 0, 0) for p in stk_local]
            z_avg = sum(p[2] for p in pts_w) / 4.0

            def proj(p):
                dist = 9.0
                sc = dist / (dist - p[2])
                return (cx + p[0] * size * sc, cy - p[1] * size * sc)

            shade = 0.72 + 0.28 * max(0.0, n_w[2])
            scol = cu["faces"].get(d)
            quads.append((z_avg, [proj(p) for p in pts_w], [proj(p) for p in stk_w], scol, shade))

    quads.sort(key=lambda q: q[0])
    for _, b_pts, s_pts, scol, shade in quads:
        ctx.new_path()
        ctx.move_to(*b_pts[0])
        for p in b_pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        ctx.set_source_rgb(*PLASTIC)
        ctx.fill_preserve()
        ctx.set_source_rgb(0.03, 0.04, 0.06)
        ctx.set_line_width(2.0)
        ctx.stroke()

        if scol is not None:
            ctx.new_path()
            ctx.move_to(*s_pts[0])
            for p in s_pts[1:]:
                ctx.line_to(*p)
            ctx.close_path()
            ctx.set_source_rgb(*(min(1.0, c * shade) for c in scol))
            ctx.fill()


# =============================================================================
# 8 Chapters (Exact 300.0 s = 5:00)
# =============================================================================

# Helper: build a cube that ends in `target_state` AFTER running `moves` (so every demo ends cleanly!)
def cube_before(target_cube, moves):
    c = clone_cube(target_cube)
    for mv in reversed(moves):
        if mv.endswith("2"):
            apply_move(c, mv)
        else:
            apply_move(c, inv_move(mv))
    return c


def mask_cube(cube, keep_fn):
    """Dulls non-relevant stickers to dark slate so viewers focus ONLY on the active step's pieces."""
    c = clone_cube(cube)
    for cu in c:
        for d, col in list(cu["faces"].items()):
            if not keep_fn(cu, d, col):
                cu["faces"][d] = (0.20, 0.23, 0.30)
    return c


SOLVED = make_solved_cube()

# Chapter timeline definitions: (title, duration, step_num, subtitle)
CHAPTERS = [
    ("INTRO: SOLVE IN 7 STEPS", 18.0, 0, "NO GENIUS MEMORY NEEDED!"),
    ("CUBE BASICS & MOVES", 30.0, 1, "CENTERS NEVER MOVE  •  R  U  F"),
    ("STEP 1: WHITE CROSS", 36.0, 2, "MATCH WHITE EDGES TO CENTERS"),
    ("STEP 2: WHITE CORNERS", 42.0, 3, "MAGIC 4 MOVES:  R  U  R'  U'"),
    ("STEP 3: MIDDLE LAYER", 42.0, 4, "FLIP YELLOW UP  •  T-MATCH"),
    ("STEP 4: YELLOW CROSS", 36.0, 5, "FORMULA:  F  (R U R' U')  F'"),
    ("STEP 5: YELLOW EDGES", 36.0, 6, "FORMULA:  R  U  R'  U  R  U2  R'"),
    ("STEP 6-7: FINAL CORNERS", 36.0, 7, "CORNER FLIP:  R'  D'  R  D"),
    ("7-STEP CHEAT SHEET", 24.0, 8, "SAVE THIS FOR PRACTICE!"),
]

CH_STARTS = []
_acc = 0.0
for _, dur, _, _ in CHAPTERS:
    CH_STARTS.append(_acc)
    _acc += dur
DUR = _acc  # 300.0 s = 5:00 exact!

# Precompute move sequences per chapter
SCRAMBLE = ["R", "U", "F'", "L", "D", "R'", "U2", "F", "B'", "R", "U'"]
CUBE_SCRAMBLED = clone_cube(SOLVED)
apply_seq(CUBE_SCRAMBLED, SCRAMBLE)

# Step 2 (White Cross target: only white cross + side centers visible)
CUBE_WHITE_CROSS = mask_cube(SOLVED, lambda cu, d, col: (
    col == WHITE and sum(abs(v) for v in cu["pos"]) <= 1
) or (sum(abs(v) for v in cu["pos"]) == 1) or (cu["pos"][1] == 1 and sum(abs(v) for v in cu["pos"]) == 2))
CROSS_MOVES = ["F'", "U'", "R", "U", "F", "R'", "U2", "F2"] if False else ["F", "R", "U", "R'", "F'", "U'", "R", "U"]
CUBE_CH2_START = cube_before(CUBE_WHITE_CROSS, CROSS_MOVES)

# Step 3 (White Face complete via R U R' U')
RIGHT_TRIGGER = ["R", "U", "R'", "U'"]
CUBE_WHITE_DONE = mask_cube(SOLVED, lambda cu, d, col: cu["pos"][1] == 1 or sum(abs(v) for v in cu["pos"]) == 1)
CUBE_CH3_START = cube_before(CUBE_WHITE_DONE, RIGHT_TRIGGER * 2)

# Step 4 (First 2 layers complete, Yellow on top!)
F2L_SEQ = ["U", "R", "U'", "R'", "U'", "F'", "U", "F"]
CUBE_F2L_DONE = mask_cube(SOLVED, lambda cu, d, col: cu["pos"][1] >= 0 or sum(abs(v) for v in cu["pos"]) == 1)
CUBE_CH4_START = cube_before(CUBE_F2L_DONE, F2L_SEQ)

# Step 5 (Yellow Cross on top)
YCROSS_SEQ = ["F", "R", "U", "R'", "U'", "F'"]
CUBE_YCROSS = mask_cube(SOLVED, lambda cu, d, col: cu["pos"][1] <= 0 or (cu["pos"][1] == 1 and sum(abs(v) for v in cu["pos"]) <= 2))
CUBE_CH5_START = cube_before(CUBE_YCROSS, YCROSS_SEQ)

# Step 6 (Match Yellow Edges: Sune R U R' U R U2 R')
SUNE_SEQ = ["R", "U", "R'", "U", "R", "U2", "R'"]
CUBE_YEDGES = clone_cube(SOLVED)
CUBE_CH6_START = cube_before(CUBE_YEDGES, SUNE_SEQ)

# Step 7 (Final Corner Flip R' D' R D -> SOLVED!)
FINAL_SEQ = ["R'", "D'", "R", "D", "R'", "D'", "R", "D"]
CUBE_CH7_START = cube_before(SOLVED, FINAL_SEQ)


def play_sequence(start_cube, moves, t_rel, total_dur, repeat_pause=1.5):
    """Returns (current_cube_state, active_mv, mv_u, active_idx) over t_rel in [0, total_dur)."""
    if not moves:
        return start_cube, None, 0.0, -1
    usable = max(1.0, total_dur - repeat_pause)
    step_t = usable / len(moves)
    idx = min(len(moves) - 1, int(t_rel / step_t))
    c = clone_cube(start_cube)
    if t_rel >= usable:
        apply_seq(c, moves)
        return c, None, 0.0, len(moves)
    for k in range(idx):
        apply_move(c, moves[k])
    mv_u = clamp((t_rel - idx * step_t) / (step_t * 0.72))
    return c, moves[idx], mv_u, idx


def bg_studio(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0.0, 0.05, 0.07, 0.14)
    g.add_color_stop_rgb(0.5, 0.08, 0.12, 0.22)
    g.add_color_stop_rgb(1.0, 0.04, 0.05, 0.10)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    # Subtle studio grid
    ctx.set_source_rgba(0.55, 0.75, 1.0, 0.04)
    ctx.set_line_width(1.5)
    for x in range(80, W, 160):
        ctx.move_to(x, 0)
        ctx.line_to(x, H)
        ctx.stroke()
    for y in range(80, H, 160):
        ctx.move_to(0, y)
        ctx.line_to(W, y)
        ctx.stroke()


def ttext(ctx, s, x, y, size, fill, stroke=INK, sw=5, align="c"):
    if align == "l":
        x += ln.text_w(ctx, s, size) / 2
    elif align == "r":
        x -= ln.text_w(ctx, s, size) / 2
    return text(ctx, s, x, y, size, fill, stroke=stroke, sw=sw)


def draw_header_and_progress(ctx, ch_idx, t):
    title, dur, step_num, sub = CHAPTERS[ch_idx]
    # Top bar
    box(ctx, 48, 32, W - 96, 118, 24, (0.09, 0.13, 0.23), edge=3.0)
    ttext(ctx, title, 90, 74, 46, GOLD, stroke=INK, sw=5, align="l")
    ttext(ctx, sub, 90, 122, 28, CYAN, stroke=INK, sw=3, align="l")
    # Overall progress pill on top right
    prog = clamp(t / DUR)
    ttext(ctx, f"STEP {step_num}/7" if 1 <= step_num <= 7 else "BRAIN BLITZ", W - 96, 72, 34, WHITE, stroke=INK, sw=4, align="r")
    rrect(ctx, W - 460, 100, 364, 22, 11)
    ctx.set_source_rgb(0.16, 0.22, 0.36)
    ctx.fill()
    rrect(ctx, W - 456, 104, max(20, 356 * prog), 14, 7)
    ctx.set_source_rgb(*GREEN)
    ctx.fill()


def draw_move_pills(ctx, moves, active_idx, x0=980, y0=360):
    """Right-panel live algorithm pills highlighting the current move."""
    box(ctx, x0 - 40, 210, 860, 760, 32, (0.08, 0.12, 0.21), edge=4.0)
    text(ctx, "LIVE MOVES", x0 + 390, 272, 42, GOLD, stroke=INK, sw=5)
    cols = 4
    pw, ph, gx, gy = 175, 108, 20, 20
    for i, mv in enumerate(moves):
        r, c = divmod(i, cols)
        px = x0 + c * (pw + gx)
        py = y0 + r * (ph + gy)
        done = i < active_idx
        cur = i == active_idx
        col = GREEN if done else (GOLD if cur else (0.14, 0.19, 0.32))
        txt_col = INK if (done or cur) else WHITE
        box(ctx, px, py, pw, ph, 20, col, edge=4.0 if cur else 2.0)
        text(ctx, mv, px + pw / 2, py + ph / 2, 54, txt_col, stroke=None if (done or cur) else INK, sw=4)


def draw_frame(ctx, t):
    bg_studio(ctx, t)
    # Find active chapter
    ch_idx = 0
    for i, st in enumerate(CH_STARTS):
        if t >= st:
            ch_idx = i
    title, dur, step_num, sub = CHAPTERS[ch_idx]
    tl = t - CH_STARTS[ch_idx]
    draw_header_and_progress(ctx, ch_idx, t)

    if ch_idx == 0:
        # Intro: scrambled cube spinning into solved preview
        yaw = 0.55 + t * 0.65
        draw_cube(ctx, CUBE_SCRAMBLED if tl < 9.0 else SOLVED, 520, 610, 155, yaw=yaw, pitch=-0.46)
        box(ctx, 960, 230, 880, 720, 34, (0.08, 0.12, 0.22), edge=4.0)
        text(ctx, "SOLVE THE 3×3 CUBE!", 1400, 340, 56, GOLD, stroke=INK, sw=6)
        bullets = [
            "1. KNOW THE 6 CENTERS",
            "2. WHITE CROSS",
            "3. WHITE CORNERS (4 MOVES)",
            "4. MIDDLE LAYER EDGES",
            "5. YELLOW CROSS",
            "6. YELLOW EDGES",
            "7. FINAL CORNERS & SOLVE!",
        ]
        for k, b in enumerate(bullets):
            hi = int(tl / 2.2) == k
            text(ctx, b, 1400, 445 + k * 68, 36, GREEN if hi else WHITE, stroke=INK, sw=4)

    elif ch_idx == 1:
        # Chapter 1: Basics & R U F demo
        demo_moves = ["R", "R'", "U", "U'", "F", "F'"]
        c_state, mv, mv_u, idx = play_sequence(SOLVED, demo_moves, tl, dur, repeat_pause=3.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58 + 0.12 * math.sin(tl), pitch=-0.46, active_mv=mv, mv_u=mv_u)
        draw_move_pills(ctx, demo_moves, idx)
        notes = {
            "R": "R = RIGHT SIDE UP (CLOCKWISE)",
            "R'": "R' = RIGHT SIDE DOWN (COUNTER)",
            "U": "U = TOP LAYER LEFT",
            "U'": "U' = TOP LAYER RIGHT",
            "F": "F = FRONT CLOCKWISE",
            "F'": "F' = FRONT COUNTER-CLOCKWISE",
        }
        msg = notes.get(mv, "CENTERS NEVER MOVE — THEY SET EACH FACE COLOR!")
        text(ctx, msg, 1370, 860, 34, CYAN, stroke=INK, sw=4)

    elif ch_idx == 2:
        c_state, mv, mv_u, idx = play_sequence(CUBE_CH2_START, CROSS_MOVES, tl, dur, repeat_pause=4.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58, pitch=-0.44, active_mv=mv, mv_u=mv_u)
        draw_move_pills(ctx, CROSS_MOVES, idx)
        text(ctx, "MATCH EACH WHITE EDGE TO ITS SIDE CENTER!", 1370, 860, 32, GREEN, stroke=INK, sw=4)

    elif ch_idx == 3:
        seq = RIGHT_TRIGGER * 2
        c_state, mv, mv_u, idx = play_sequence(CUBE_CH3_START, seq, tl, dur, repeat_pause=4.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58, pitch=-0.44, active_mv=mv, mv_u=mv_u)
        draw_move_pills(ctx, seq, idx)
        text(ctx, "REPEAT  R  U  R'  U'  UNTIL CORNER DROPS IN!", 1370, 860, 32, GOLD, stroke=INK, sw=4)

    elif ch_idx == 4:
        c_state, mv, mv_u, idx = play_sequence(CUBE_CH4_START, F2L_SEQ, tl, dur, repeat_pause=4.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58, pitch=-0.44, active_mv=mv, mv_u=mv_u, flip_y=True)
        draw_move_pills(ctx, F2L_SEQ, idx)
        text(ctx, "YELLOW ON TOP!  PUSH EDGE INTO MIDDLE SLOT", 1370, 860, 32, CYAN, stroke=INK, sw=4)

    elif ch_idx == 5:
        c_state, mv, mv_u, idx = play_sequence(CUBE_CH5_START, YCROSS_SEQ, tl, dur, repeat_pause=4.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58, pitch=-0.44, active_mv=mv, mv_u=mv_u, flip_y=True)
        draw_move_pills(ctx, YCROSS_SEQ, idx)
        text(ctx, "DOT -> L-SHAPE -> LINE -> YELLOW CROSS!", 1370, 860, 34, YELLOW, stroke=INK, sw=4)

    elif ch_idx == 6:
        c_state, mv, mv_u, idx = play_sequence(CUBE_CH6_START, SUNE_SEQ, tl, dur, repeat_pause=4.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58, pitch=-0.44, active_mv=mv, mv_u=mv_u, flip_y=True)
        draw_move_pills(ctx, SUNE_SEQ, idx)
        text(ctx, "ALIGN ALL 4 YELLOW SIDE EDGES!", 1370, 860, 36, GREEN, stroke=INK, sw=4)

    elif ch_idx == 7:
        c_state, mv, mv_u, idx = play_sequence(CUBE_CH7_START, FINAL_SEQ, tl, dur, repeat_pause=4.0)
        draw_cube(ctx, c_state, 520, 610, 155, yaw=0.58 + (0.5 * (tl - 30) if tl > 30 else 0), pitch=-0.44, active_mv=mv, mv_u=mv_u)
        draw_move_pills(ctx, FINAL_SEQ, idx)
        text(ctx, "KEEP BOTTOM STILL — ONLY TURN TOP TO NEXT CORNER!" if mv else "CUBE SOLVED! 🎉",
             1370, 860, 32, GREEN if not mv else GOLD, stroke=INK, sw=4)

    else:
        # Chapter 8: 7-Step Cheat Sheet & Outro
        draw_cube(ctx, SOLVED, 480, 600, 155, yaw=0.6 + tl * 0.7, pitch=-0.44)
        box(ctx, 920, 210, 940, 780, 34, (0.08, 0.12, 0.22), edge=4.0)
        text(ctx, "COMPLETE 7-STEP CHEAT SHEET", 1390, 280, 44, GOLD, stroke=INK, sw=5)
        rows = [
            ("1. WHITE CROSS", "Match side centers"),
            ("2. WHITE CORNERS", "R  U  R'  U'"),
            ("3. MIDDLE LAYER", "U  R  U'  R'  U'  F'  U  F"),
            ("4. YELLOW CROSS", "F  R  U  R'  U'  F'"),
            ("5. YELLOW EDGES", "R  U  R'  U  R  U2  R'"),
            ("6. PLACE CORNERS", "U  R  U'  L'  U  R'  U'  L"),
            ("7. TWIST CORNERS", "R'  D'  R  D  (SOLVED!)"),
        ]
        for k, (st, alg) in enumerate(rows):
            yy = 370 + k * 78
            ttext(ctx, st, 970, yy, 30, CYAN, stroke=INK, sw=3, align="l")
            ttext(ctx, alg, 1820, yy, 30, WHITE, stroke=INK, sw=3, align="r")
        text(ctx, "SAVE THIS VIDEO  &  SUBSCRIBE FOR MORE!", 1390, 935, 34, GREEN, stroke=INK, sw=4)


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
    from beats import music_bed
    wav = os.path.join(OUT, "audio.wav")
    n = int(DUR * SR)
    mix = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix[i:j] += sig[:j - i] * vol

    bed = music_bed(DUR, style="marimba", beat_no=72, seed=333, breaks=[], build=None)
    put(bed, 0, 0.45)
    for st in CH_STARTS[1:]:
        put(ln.tone([1046.5], 0.25, 10, 0.30), st)
        put(ln.tone([1318.5], 0.30, 8, 0.26), st + 0.08)
    ln._lane_finish(mix, wav)
    return wav


def render():
    write_chapters()
    wav = build_audio()
    mp4 = os.path.join(OUT, f"{NAME}.mp4")
    frames = int(DUR * FPS)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgra",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(frames):
        draw_frame(ctx, i / FPS)
        proc.stdin.write(surf.get_data())
    proc.stdin.close()
    proc.wait()
    print(f"wrote {mp4} ({DUR:.1f}s)")


def preview():
    write_chapters()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for idx, st in enumerate(CH_STARTS):
        draw_frame(ctx, st + 6.0)
        p = os.path.join(OUT, f"preview_ch{idx}.png")
        surf.write_to_png(p)
        print(f"wrote {p}")
    # Thumbnail
    bg_studio(ctx, 0.0)
    draw_cube(ctx, CUBE_SCRAMBLED, 540, 665, 148, yaw=0.62, pitch=-0.46)
    draw_cube(ctx, SOLVED, 1380, 665, 148, yaw=0.62, pitch=-0.46)
    text(ctx, "->", 960, 665, 110, GOLD, stroke=INK, sw=12)
    text(ctx, "SOLVE THE RUBIK'S CUBE", W / 2, 160, 108, GOLD, stroke=INK, sw=14)
    text(ctx, "7 EASY STEPS  •  5 MINUTES!", W / 2, 275, 58, WHITE, stroke=INK, sw=8)
    tp = os.path.join(OUT, "thumbnail.png")
    surf.write_to_png(tp)
    print(f"wrote {tp}")


if __name__ == "__main__":
    if "--preview" in sys.argv:
        preview()
    else:
        render()
