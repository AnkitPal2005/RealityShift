"""Brain Blitz cube_net_01 - "90% FAIL THIS! WHICH NET FOLDS INTO A CUBE?" (spatial net puzzle, English only).

Four 6-square cardboard nets pinned on blueprint boards in a toy-factory warehouse:
  1: a row of 4 with two flaps on the SAME side (cols 1 and 3)  -> both flaps fold onto the back face
  2: a "cross" with a 6th square that makes a 2x2 block          -> two squares overlap
  3: the 2-2-2 ZIGZAG staircase                                  -> folds into a closed cube (ANSWER)
  4: a row of 4 with a 2-square tail under the first square      -> the tail lands on square 3 of the row
Correctness is checked in code twice: a cube is rolled across every net (BFS, tracking which cube face touches each
square) and every net is also folded with real 3D hinges; exactly one net gives 6 distinct faces and it is net 3.

World: a cardboard-box warehouse. Far layer = back wall, high windows, swinging lamps, an upper conveyor belt
carrying boxes. Mid layer = box racks, a forklift lifting a box, an idling robot arm. Near layer = concrete floor with
yellow safety stripes and the four blueprint boards. Camera drifts, punches in on each net and on the folding cube.

Timeline: 0-7 countdown | 7.5-10.4 net 1 folds and crashes (red flash) | 10.9-12.3 net 2 | 12.8-14.0 net 4 |
          14.5-20.3 punch-in, net 3 folds into a 3D cube, ANSWER: 3 | 20.5-24 comment prompt | 24-25.5 loop fade.

Usage:  python games/cube_net_01.py            -> output/cube_net_01/cube_net_01.mp4
        python games/cube_net_01.py --preview  -> preview stills only
"""
import math
import os
import subprocess
import sys
from collections import deque

import cairo
import numpy as np

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_BASE, "core"))
import lanes as ln  # noqa: E402
from lanes import INK, clamp, ease, ease_out_back, rrect, text  # noqa: E402
from shade import box, darker, form, lighter, mix, orb, soft, tube  # noqa: E402

try:
    os.rmdir(ln.OUT)
except OSError:
    pass

NAME = "cube_net_01"
OUT = os.path.join(_BASE, "output", NAME)
os.makedirs(OUT, exist_ok=True)
W, H, FPS, DUR = 1080, 1920, 30, 25.5
BEAT_NO = 87
STYLE = "phonk"
SR = ln.SR

WHITE, GOLD = (1, 1, 1), (1.0, 0.85, 0.18)
RED, GREEN = (0.96, 0.24, 0.24), (0.22, 0.88, 0.48)
INNER = (0.95, 0.83, 0.60)        # top side of the cardboard (inside of the cube)
OUTER = (0.84, 0.56, 0.30)        # under side (outside of the cube)
BOARD = (0.17, 0.33, 0.56)
NO_COL = [(1.00, 0.58, 0.15), (0.25, 0.62, 0.98), (0.62, 0.40, 0.92), (0.95, 0.32, 0.48)]

PICK_END, ANS_T, PROMPT_T, LOOP_T = 7.0, 14.5, 20.5, 24.0
F1 = dict(fold=(7.6, 8.9), crash=8.9, x=9.5, unfold=(9.9, 10.4))
FLASH = {1: (11.0, 11.6), 3: (12.9, 13.4)}      # net index -> (flash start, X stamp)
ANS_FOLD = (14.8, 16.7)

# ----------------------------------------------------------------- the nets  (col, row) squares, fold root
NETS = [
    dict(cells=[(0, 1), (1, 1), (2, 1), (3, 1), (1, 0), (3, 0)], root=(1, 1), nick="T-SHAPE"),
    dict(cells=[(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2)], root=(1, 1), nick="CROSS"),
    dict(cells=[(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], root=(1, 1), nick="ZIGZAG"),
    dict(cells=[(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (0, 2)], root=(1, 0), nick="L-SHAPE"),
]
ANSWER = 3                                       # 1-based net number
DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def bfs_tree(cells, root):
    cs = set(cells)
    order, depth, seen = [], {root: 0}, {root}
    q = deque([root])
    while q:
        c = q.popleft()
        for d in DIRS:
            n = (c[0] + d[0], c[1] + d[1])
            if n in cs and n not in seen:
                seen.add(n)
                depth[n] = depth[c] + 1
                order.append((n, c, d))
                q.append(n)
    assert len(seen) == 6, "net is not connected"
    return order, depth


# rolling a cube one square: +x tips the top face to +x and +x to the bottom; +y likewise
ROLL = {(1, 0): np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]), (0, 1): np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]])}
ROLL[(-1, 0)] = ROLL[(1, 0)].T
ROLL[(0, -1)] = ROLL[(0, 1)].T


def roll_faces(cells, root):
    """Roll a cube over the net from the root square; return {square: cube face (local normal) that touches it}."""
    order, _ = bfs_tree(cells, root)
    R = {root: np.eye(3, dtype=int)}
    for n, c, d in order:
        R[n] = ROLL[d] @ R[c]
    return {c: tuple(int(v) for v in R[c].T @ np.array([0, 0, -1])) for c in cells}


def rot(k, a):
    k = np.array(k, float)
    k /= np.linalg.norm(k)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K


def fold_mats(G, angs):
    """4x4 transform per square; each child is hinged on its parent's shared edge and lifted by angs[c]*90deg."""
    M = {G["root"]: np.eye(4)}
    for n, c, d in G["order"]:
        P = np.array([c[0] + 0.5 + d[0] * 0.5, c[1] + 0.5 + d[1] * 0.5, 0.0])
        Rm = rot((d[1], -d[0], 0), angs[n] * math.pi / 2)        # (dy,-dx,0) x d = +z, so the child lifts up
        L = np.eye(4)
        L[:3, :3] = Rm
        L[:3, 3] = P - Rm @ P
        M[n] = M[c] @ L
    return M


def collisions_3d(G):
    M = fold_mats(G, {c: 1.0 for c in G["cells"]})
    cen = {c: tuple(np.round((M[c] @ np.array([c[0] + 0.5, c[1] + 0.5, 0, 1]))[:3], 6)) for c in G["cells"]}
    pairs = [(a, b) for i, a in enumerate(G["cells"]) for b in G["cells"][i + 1:] if cen[a] == cen[b]]
    return pairs


for _n in NETS:
    _n["order"], _n["depth"] = bfs_tree(_n["cells"], _n["root"])
    xs, ys = [c[0] for c in _n["cells"]], [c[1] for c in _n["cells"]]
    _n["center"] = ((min(xs) + max(xs) + 1) / 2, (min(ys) + max(ys) + 1) / 2)
    _f = roll_faces(_n["cells"], _n["root"])
    _n["valid"] = len(set(_f.values())) == 6
    _n["pairs"] = collisions_3d(_n)
    assert _n["valid"] == (not _n["pairs"]), "rolling and hinge folding disagree"
    # the same verdict from every possible starting square (folding must not depend on the root)
    for _r in _n["cells"]:
        assert (len(set(roll_faces(_n["cells"], _r).values())) == 6) == _n["valid"]
VALID = [i + 1 for i, n in enumerate(NETS) if n["valid"]]
assert VALID == [ANSWER], VALID
print("valid nets:", VALID, "| collisions:", [n["pairs"] for n in NETS])

# boards (world coords)
CARD_C = [(285, 800), (795, 800), (285, 1230), (795, 1230)]
CW, CH = 450, 400
SQ = 82


# ----------------------------------------------------------------- 3D net renderer
def render_net(ctx, G, cx, cy, s, fold=0.0, pitch=0.0, yaw=0.0, shift=0.0, red=(), red_a=0.0, shadow=True, over=None):
    maxd = max(G["depth"].values())
    st = 0.12
    angs = {c: ease(clamp((fold * (1 + st * maxd) - st * G["depth"].get(c, 0)))) for c in G["cells"]}
    if over:
        angs.update({c: angs[c] * v for c, v in over.items()})
    M = fold_mats(G, angs)
    rx, ry = G["root"][0] + 0.5, G["root"][1] + 0.5
    ncx, ncy = G["center"]
    ox, oy = cx + (rx - ncx) * s * (1 - shift), cy + (ry - ncy) * s * (1 - shift)
    cp, sp, cyw, syw = math.cos(pitch), math.sin(pitch), math.cos(yaw), math.sin(yaw)
    FOC = 1500.0
    L = np.array([-0.42, -0.30, 0.86])
    L /= np.linalg.norm(L)

    def proj(p):
        x, y, z = p[0] - rx, p[1] - ry, p[2]
        x, y = x * cyw - y * syw, x * syw + y * cyw
        X, Y, Z = x * s, y * s, z * s
        d = Y * sp + Z * cp
        f = FOC / (FOC - d)
        return ox + X * f, oy + (Y * cp - Z * sp) * f, d

    if shadow:
        ext = 1.6 + 1.2 * (1 - fold)
        soft(ctx, ox + 14, oy + 18 + 0.25 * s * fold, s * ext, s * ext * (0.9 - 0.4 * fold), (0.02, 0.04, 0.10), 0.45)
    faces = []
    for c in G["cells"]:
        m = M[c]
        pts = [proj(m @ np.array([c[0] + a, c[1] + b, 0, 1])) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
        n = m[:3, :3] @ np.array([0, 0, 1.0])
        n = np.array([n[0] * cyw - n[1] * syw, n[0] * syw + n[1] * cyw, n[2]])
        faces.append((sum(p[2] for p in pts) / 4, c, pts, n))
    faces.sort(key=lambda f: f[0])
    V = np.array([0, sp, cp])
    for _, c, pts, n in faces:
        top = float(n @ V) >= 0
        nv = n if top else -n
        lam = 0.66 + 0.40 * max(0.0, float(nv @ L)) - 0.12 * max(0.0, -float(nv @ L))
        base = tuple(min(1, v * lam) for v in (INNER if top else OUTER))
        ctx.new_path()
        ctx.move_to(pts[0][0], pts[0][1])
        for p in pts[1:]:
            ctx.line_to(p[0], p[1])
        ctx.close_path()
        g = cairo.LinearGradient(pts[0][0], pts[0][1], pts[2][0], pts[2][1])
        g.add_color_stop_rgb(0, *lighter(base, 0.28))
        g.add_color_stop_rgb(0.5, *base)
        g.add_color_stop_rgb(1, *darker(base, 0.25))
        ctx.set_source(g)
        ctx.fill_preserve()
        if c in red and red_a > 0:
            ctx.set_source_rgba(*RED, red_a)
            ctx.fill_preserve()
        ctx.set_source_rgba(*darker(OUTER, 0.75), 0.95)
        ctx.set_line_width(max(2.0, s * 0.04))
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
        # printed inset (cardboard flute line) + a soft sheen
        mx, my = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
        ins = [(p[0] + (mx - p[0]) * 0.2, p[1] + (my - p[1]) * 0.2) for p in pts]
        ctx.new_path()
        ctx.move_to(*ins[0])
        for p in ins[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        ctx.set_source_rgba(*lighter(base, 0.5), 0.55)
        ctx.set_line_width(max(1.5, s * 0.025))
        ctx.stroke()
    # dashed fold lines while flat
    fa = 1 - clamp(fold * 6)
    if fa > 0:
        cs = set(G["cells"])
        ctx.save()
        ctx.set_dash([s * 0.09, s * 0.07])
        ctx.set_line_width(max(2, s * 0.035))
        ctx.set_source_rgba(*darker(OUTER, 0.6), 0.85 * fa)
        for c in G["cells"]:
            for d in ((1, 0), (0, 1)):
                if (c[0] + d[0], c[1] + d[1]) in cs:
                    a = (c[0] + 1, c[1]) if d == (1, 0) else (c[0], c[1] + 1)
                    b = (c[0] + 1, c[1] + 1)
                    p, q = proj(M[c] @ np.array([*a, 0, 1])), proj(M[c] @ np.array([*b, 0, 1]))
                    ctx.move_to(p[0], p[1])
                    ctx.line_to(q[0], q[1])
                    ctx.stroke()
        ctx.restore()


def cell_screen(G, c, cx, cy, s):
    ncx, ncy = G["center"]
    return cx + (c[0] + 0.5 - ncx) * s, cy + (c[1] + 0.5 - ncy) * s


# ----------------------------------------------------------------- camera
OVER = (540, 1015, 1.0, 1015)


def cam_key(t):
    def on(i, z=1.35):
        return (CARD_C[i][0], CARD_C[i][1], z, 730 if z < 1.5 else 700)
    keys = [(0.0, OVER), (7.0, (540, 1015, 1.05, 1015)), (7.5, on(0)), (10.4, on(0)), (10.9, on(1)), (12.3, on(1)),
            (12.8, on(3)), (14.0, on(3)), (14.45, on(2, 1.55)), (20.3, on(2, 1.55)), (20.9, OVER),
            (DUR, (540, 1015, 1.03, 1015))]
    for (ta, a), (tb, b) in zip(keys, keys[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta)
            if a == b or (a[2] == b[2] and a[:2] == b[:2]):
                u = u
            else:
                u = ease(u)
            return tuple(p + (q - p) * u for p, q in zip(a, b))
    return keys[-1][1]


def apply_cam(ctx, t, k):
    fx, fy, z, ty = cam_key(t)
    z *= 1 + 0.008 * math.sin(t * 0.9)
    if ANS_T <= t < ANS_T + 0.6:                      # punch-in kick
        z *= 1 + 0.06 * math.sin(clamp((t - ANS_T) / 0.6) * math.pi)
    zk = 1 + (z - 1) * k
    fxk, fyk = 540 + (fx - 540) * k, 1015 + (fy - 1015) * k
    tyk = 1015 + (ty - 1015) * k
    ctx.translate(540 + 6 * math.sin(t * 0.5) * k, tyk)
    ctx.scale(zk, zk)
    ctx.translate(-fxk, -fyk)


# ----------------------------------------------------------------- far layer: wall, windows, lamps, conveyor
def far_layer(ctx, t):
    g = cairo.LinearGradient(0, -700, 0, 1500)
    g.add_color_stop_rgb(0, 0.20, 0.25, 0.34)
    g.add_color_stop_rgb(0.5, 0.36, 0.42, 0.50)
    g.add_color_stop_rgb(1, 0.50, 0.52, 0.55)
    ctx.set_source(g)
    ctx.rectangle(-700, -900, 2480, 2500)
    ctx.fill()
    ctx.set_line_width(5)
    for x in range(-700, 1780, 38):                         # corrugated wall panels
        ctx.set_source_rgba(1, 1, 1, 0.05)
        ctx.move_to(x, -900)
        ctx.line_to(x, 1500)
        ctx.stroke()
        ctx.set_source_rgba(0, 0, 0, 0.07)
        ctx.move_to(x + 9, -900)
        ctx.line_to(x + 9, 1500)
        ctx.stroke()
    for i, wx in enumerate((-260, 60, 400, 740, 1080)):      # high windows
        box(ctx, wx - 12, -8, 284, 236, 10, (0.30, 0.33, 0.38), edge=3)
        ctx.save()
        ctx.rectangle(wx, 4, 260, 212)
        ctx.clip()
        gg = cairo.LinearGradient(0, 4, 0, 216)
        gg.add_color_stop_rgb(0, 0.62, 0.80, 0.96)
        gg.add_color_stop_rgb(1, 0.98, 0.90, 0.72)
        ctx.set_source(gg)
        ctx.paint()
        soft(ctx, wx + 60 + 30 * math.sin(t * 0.2 + i), 70, 90, 30, (1, 1, 1), 0.7)     # drifting cloud
        soft(ctx, wx + 190 - 25 * math.sin(t * 0.17 + i), 140, 70, 22, (1, 1, 1), 0.55)
        ctx.restore()
        ctx.set_source_rgb(0.26, 0.28, 0.33)
        ctx.set_line_width(8)
        for k in (1, 2):
            ctx.move_to(wx + 260 * k / 3, 4)
            ctx.line_to(wx + 260 * k / 3, 216)
        ctx.move_to(wx, 110)
        ctx.line_to(wx + 260, 110)
        ctx.stroke()
        ctx.save()                                          # light shaft
        ctx.move_to(wx, 216)
        ctx.line_to(wx + 260, 216)
        ctx.line_to(wx + 420, 1100)
        ctx.line_to(wx + 120, 1100)
        ctx.close_path()
        sh = cairo.LinearGradient(0, 216, 0, 1100)
        sh.add_color_stop_rgba(0, 1, 0.96, 0.8, 0.16 + 0.03 * math.sin(t * 0.8 + i))
        sh.add_color_stop_rgba(1, 1, 0.96, 0.8, 0)
        ctx.set_source(sh)
        ctx.fill()
        ctx.restore()
    tube(ctx, [(-700, 250), (1780, 250)], 22, (0.38, 0.40, 0.46))       # ceiling truss
    for x in range(-640, 1780, 200):
        tube(ctx, [(x, 250), (x + 100, -40)], 10, (0.36, 0.38, 0.44), edge=1.5)
    # hanging lamps (swing)
    for i, lx in enumerate((150, 540, 930)):
        a = 0.13 * math.sin(t * 1.4 + i * 1.9)
        top = (lx, -60)
        Lh = 330
        bx, by = lx + Lh * math.sin(a), -60 + Lh * math.cos(a)
        ctx.save()
        ctx.move_to(bx, by)
        ctx.line_to(bx - 200 + 600 * a, by + 900)
        ctx.line_to(bx + 200 + 600 * a, by + 900)
        ctx.close_path()
        cg = cairo.LinearGradient(0, by, 0, by + 900)
        cg.add_color_stop_rgba(0, 1.0, 0.92, 0.6, 0.30)
        cg.add_color_stop_rgba(1, 1.0, 0.92, 0.6, 0)
        ctx.set_source(cg)
        ctx.fill()
        ctx.restore()
        ctx.set_source_rgb(0.12, 0.12, 0.14)
        ctx.set_line_width(4)
        ctx.move_to(*top)
        ctx.line_to(bx, by - 30)
        ctx.stroke()
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(-a)
        soft(ctx, 0, 14, 70, 40, (1.0, 0.9, 0.5), 0.9)
        form(ctx, [(-14, -38), (14, -38), (24, -16), (66, 14), (0, 22), (-66, 14), (-24, -16)], (0.20, 0.50, 0.40),
             blobs=[(-20, -14, 26, 12, (1, 1, 1), 0.45)], edge=2.5, k=1 / 9)
        orb(ctx, 0, 16, 18, 10, (1.0, 0.96, 0.70), shine=0.9, edge=0)
        ctx.restore()
    # upper conveyor belt carrying boxes
    by = 540
    for lx in range(-560, 1700, 280):
        box(ctx, lx - 8, by + 20, 16, 560, 4, (0.30, 0.32, 0.36), edge=2)
    sp = 95
    for k in range(-3, 12):
        x = ((k * 230 + t * sp) % 2760) - 700
        box(ctx, x, by - 66, 104, 70, 6, (0.80, 0.56, 0.30),
            blobs=[(x + 30, by - 50, 40, 14, (1, 1, 1), 0.3)], edge=2.5)
        ctx.set_source_rgba(0.95, 0.88, 0.62, 0.9)
        ctx.rectangle(x + 44, by - 66, 16, 70)
        ctx.fill()
    box(ctx, -700, by, 2480, 26, 8, (0.28, 0.29, 0.33), edge=2.5)
    ctx.set_source_rgba(1, 1, 1, 0.18)
    ctx.set_line_width(3)
    for x in range(-700, 1780, 40):
        xx = x + (t * sp) % 40
        ctx.move_to(xx, by + 3)
        ctx.line_to(xx - 8, by + 23)
    ctx.stroke()
    for x in range(-680, 1780, 70):
        orb(ctx, x, by + 30, 11, 11, (0.62, 0.64, 0.70), edge=1.5)
        ang = t * sp / 11
        ctx.set_source_rgba(0.2, 0.2, 0.25, 0.8)
        ctx.set_line_width(2)
        ctx.move_to(x, by + 30)
        ctx.line_to(x + 9 * math.cos(ang), by + 30 + 9 * math.sin(ang))
        ctx.stroke()


# ----------------------------------------------------------------- mid layer: floor, racks, forklift, robot arm
def floor(ctx, t):
    g = cairo.LinearGradient(0, 1440, 0, 2600)
    g.add_color_stop_rgb(0, 0.58, 0.58, 0.57)
    g.add_color_stop_rgb(1, 0.38, 0.39, 0.41)
    ctx.set_source(g)
    ctx.rectangle(-700, 1440, 2480, 1300)
    ctx.fill()
    for k in range(-9, 10):                                  # perspective slab joints
        ctx.move_to(540 + k * 120, 1440)
        ctx.line_to(540 + k * 420, 2600)
    for y in (1540, 1690, 1900, 2200):
        ctx.move_to(-700, y)
        ctx.line_to(1780, y)
    ctx.set_source_rgba(0.2, 0.2, 0.22, 0.25)
    ctx.set_line_width(3)
    ctx.stroke()
    for i, (sx, sy, r) in enumerate(((180, 1620, 90), (760, 1800, 120), (420, 2000, 80), (980, 1560, 60))):
        soft(ctx, sx, sy, r, r * 0.35, (0.25, 0.24, 0.22), 0.18)
    for lx in (150, 540, 930):                               # lamp light pools
        soft(ctx, lx + 40 * math.sin(t * 1.4), 1560, 260, 60, (1.0, 0.92, 0.6), 0.16)
    # hazard band along the wall base
    ctx.save()
    ctx.rectangle(-700, 1440, 2480, 34)
    ctx.clip()
    ctx.set_source_rgb(0.98, 0.80, 0.10)
    ctx.paint()
    ctx.set_source_rgb(0.10, 0.10, 0.12)
    for x in range(-700, 1780, 60):
        ctx.move_to(x, 1474)
        ctx.line_to(x + 30, 1474)
        ctx.line_to(x + 64, 1440)
        ctx.line_to(x + 34, 1440)
        ctx.close_path()
    ctx.fill()
    ctx.restore()
    for y, w in ((1600, 16), (1860, 22)):                    # yellow lane lines
        ctx.save()
        ctx.rectangle(-700, y, 2480, w)
        g2 = cairo.LinearGradient(0, y, 0, y + w)
        g2.add_color_stop_rgb(0, 1.0, 0.88, 0.25)
        g2.add_color_stop_rgb(1, 0.85, 0.65, 0.05)
        ctx.set_source(g2)
        ctx.fill()
        ctx.restore()


def rack(ctx, x, w, t, seed):
    for yy in (1440, 1180, 920, 660):
        box(ctx, x, yy - 14, w, 14, 3, (0.85, 0.40, 0.15), edge=2)
        for j in range(3):
            bw = w / 3 - 10
            bh = 120 + 40 * ((seed + j + yy // 260) % 3) * 0.5
            bx = x + 5 + j * (w / 3)
            box(ctx, bx, yy - 14 - bh, bw, bh, 5, mix((0.80, 0.56, 0.30), (0.95, 0.80, 0.55), ((seed + j) % 3) * 0.3),
                blobs=[(bx + bw * 0.3, yy - bh, bw * 0.4, 18, (1, 1, 1), 0.25)], edge=2)
    for xx in (x - 6, x + w - 6):
        box(ctx, xx, 560, 12, 900, 3, (0.25, 0.40, 0.70), edge=2)


def forklift(ctx, t):
    x0, y0 = 60, 1700
    soft(ctx, x0 + 170, y0 + 10, 230, 26, (0, 0, 0), 0.4)
    lift = 70 + 60 * (0.5 + 0.5 * math.sin(t * 1.1))
    box(ctx, x0 + 300, y0 - 330, 18, 330, 4, (0.30, 0.30, 0.34), edge=2)        # mast
    box(ctx, x0 + 330, y0 - 330, 18, 330, 4, (0.30, 0.30, 0.34), edge=2)
    fy = y0 - 20 - lift
    box(ctx, x0 + 340, fy, 140, 12, 3, (0.25, 0.25, 0.28), edge=2)              # forks
    box(ctx, x0 + 350, fy - 100, 120, 100, 6, (0.82, 0.58, 0.32),
        blobs=[(x0 + 380, fy - 80, 40, 16, (1, 1, 1), 0.3)], edge=2.5)
    ctx.set_source_rgba(0.96, 0.88, 0.62, 0.9)
    ctx.rectangle(x0 + 400, fy - 100, 18, 100)
    ctx.fill()
    tube(ctx, [(x0 + 150, y0 - 150), (x0 + 160, y0 - 270), (x0 + 290, y0 - 280)], 12, (0.25, 0.25, 0.28))  # roof cage
    form(ctx, [(x0, y0 - 40), (x0 + 10, y0 - 150), (x0 + 130, y0 - 160), (x0 + 200, y0 - 110), (x0 + 300, y0 - 100),
               (x0 + 310, y0 - 30), (x0 + 290, y0 - 20)], (0.98, 0.72, 0.12),
         blobs=[(x0 + 80, y0 - 130, 80, 20, (1, 1, 1), 0.5)], edge=3, k=1 / 10)
    orb(ctx, x0 + 200, y0 - 205, 26, 24, (0.95, 0.80, 0.20))                    # driver helmet
    for wx, r in ((x0 + 70, 42), (x0 + 250, 36)):
        orb(ctx, wx, y0 - 8, r, r, (0.16, 0.16, 0.18), edge=2)
        orb(ctx, wx, y0 - 8, r * 0.45, r * 0.45, (0.70, 0.72, 0.76), edge=1.5)
        ctx.set_source_rgba(0.9, 0.9, 0.95, 0.8)
        ctx.set_line_width(3)
        a = t * 0.8
        ctx.move_to(wx, y0 - 8)
        ctx.line_to(wx + r * 0.4 * math.cos(a), y0 - 8 + r * 0.4 * math.sin(a))
        ctx.stroke()
    soft(ctx, x0 + 20, y0 - 120, 20, 14, (1.0, 0.5, 0.1), 0.6 + 0.4 * (math.sin(t * 6) > 0))   # warning light


def robot_arm(ctx, t):
    bx, by = 900, 1720
    soft(ctx, bx, by + 6, 120, 20, (0, 0, 0), 0.4)
    box(ctx, bx - 80, by - 40, 160, 46, 10, (0.30, 0.32, 0.38), edge=2.5)
    orb(ctx, bx, by - 60, 56, 36, (0.95, 0.50, 0.12))
    a1 = -1.95 + 0.22 * math.sin(t * 1.1)
    a2 = a1 + 1.35 + 0.30 * math.sin(t * 1.1 + 1.2)
    j1 = (bx + 190 * math.cos(a1), by - 70 + 190 * math.sin(a1))
    j2 = (j1[0] + 150 * math.cos(a2), j1[1] + 150 * math.sin(a2))
    tube(ctx, [(bx, by - 70), ((bx + j1[0]) / 2, (by - 70 + j1[1]) / 2), j1], 40, (0.97, 0.55, 0.14))
    orb(ctx, *j1, 26, 26, (0.32, 0.34, 0.40))
    tube(ctx, [j1, ((j1[0] + j2[0]) / 2, (j1[1] + j2[1]) / 2), j2], 30, (0.97, 0.55, 0.14))
    orb(ctx, *j2, 20, 20, (0.32, 0.34, 0.40))
    op = 0.35 + 0.25 * math.sin(t * 2.2)
    for s in (-1, 1):
        ca = a2 + s * op
        tip = (j2[0] + 60 * math.cos(ca), j2[1] + 60 * math.sin(ca))
        tip2 = (tip[0] + 30 * math.cos(a2), tip[1] + 30 * math.sin(a2))
        tube(ctx, [j2, tip, tip2], 12, (0.55, 0.58, 0.64))
    soft(ctx, bx + 30, by - 70, 10, 8, (0.3, 1.0, 0.5), 0.5 + 0.5 * (math.sin(t * 3) > 0))


def mid_layer(ctx, t):
    floor(ctx, t)
    rack(ctx, -260, 330, t, 0)
    rack(ctx, 1010, 330, t, 1)
    forklift(ctx, t)
    robot_arm(ctx, t)


# ----------------------------------------------------------------- near layer: boards with the nets
def x_mark(ctx, x, y, k, size=110):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for s in (-1, 1):
        ctx.move_to(-size, -size * s)
        ctx.line_to(size, size * s)
        ctx.set_source_rgba(*INK, 0.9)
        ctx.set_line_width(40)
        ctx.stroke_preserve()
        ctx.set_source_rgba(*RED, 0.92)
        ctx.set_line_width(26)
        ctx.stroke()
    ctx.restore()


def board_state(i, t):
    """Fold parameters of net i at time t."""
    p = dict(fold=0.0, pitch=0.0, yaw=0.0, shift=0.0, s=SQ, red=(), red_a=0.0, over=None)
    if i == 0:
        f0, f1 = F1["fold"]
        u0, u1 = F1["unfold"]
        u = clamp((t - f0) / (f1 - f0)) * (1 - ease(clamp((t - u0) / (u1 - u0))))
        yaw = (math.pi + 0.45) * ease(u)
        q = t - F1["crash"]
        if q >= 0:                                    # the 2nd flap bounces off the taken face, box spins to show the hole
            a, b = NETS[0]["pairs"][0]
            late = b if NETS[0]["depth"][b] >= NETS[0]["depth"][a] else a
            p["over"] = {late: 1 - 0.38 * clamp(q / 0.2) + 0.08 * math.exp(-q * 4) * math.sin(q * 16)}
            yaw = math.pi + 0.45 + (math.pi - 0.15) * ease(clamp((q - 0.35) / 0.6))
            if t >= u0:
                yaw = 0.3 * ease(u)
        p.update(fold=u, pitch=0.62 * ease(u), yaw=yaw, shift=ease(u), s=SQ * (1 + 0.5 * ease(u)))
        if F1["crash"] <= t < u0 + 0.2:
            p["red"] = {c for pr in NETS[0]["pairs"] for c in pr}
            p["red_a"] = 0.45 + 0.35 * abs(math.sin((t - F1["crash"]) * 9))
    elif i == ANSWER - 1 and t >= ANS_FOLD[0]:
        u = clamp((t - ANS_FOLD[0]) / (ANS_FOLD[1] - ANS_FOLD[0]))
        e = ease(u)
        spin = 0.55 * max(0.0, t - ANS_FOLD[1])
        p.update(fold=u, pitch=0.60 * e, yaw=0.55 * e + spin, shift=e, s=SQ * (1 + 0.55 * e))
    elif i in FLASH and t >= FLASH[i][0]:
        p["red"] = {c for pr in NETS[i]["pairs"][:1] for c in pr}
        p["red_a"] = 0.30 + 0.30 * abs(math.sin((t - FLASH[i][0]) * 8)) if t < PROMPT_T else 0.35
    return p


def draw_board(ctx, i, t):
    cx, cy = CARD_C[i]
    cy += 5 * math.sin(t * 1.8 + i * 1.3)
    ang = 0.012 * math.sin(t * 1.3 + i)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(ang)
    soft(ctx, 14, 24, CW * 0.56, CH * 0.56, (0.02, 0.03, 0.08), 0.5)
    box(ctx, -CW / 2, -CH / 2, CW, CH, 22, BOARD,
        blobs=[(-CW * 0.25, -CH * 0.35, CW * 0.4, CH * 0.2, (1, 1, 1), 0.18)], edge=4)
    ctx.save()
    rrect(ctx, -CW / 2 + 10, -CH / 2 + 10, CW - 20, CH - 20, 16)
    ctx.clip()
    ctx.set_source_rgba(1, 1, 1, 0.10)
    ctx.set_line_width(2)
    for g in range(-240, 241, 30):
        ctx.move_to(g, -CH / 2)
        ctx.line_to(g, CH / 2)
        ctx.move_to(-CW / 2, g)
        ctx.line_to(CW / 2, g)
    ctx.stroke()
    ctx.restore()
    box(ctx, -50, -CH / 2 - 16, 100, 30, 8, (0.70, 0.72, 0.78), edge=2.5)     # binder clip
    G = NETS[i]
    p = board_state(i, t)
    render_net(ctx, G, 0, 18, p["s"], p["fold"], p["pitch"], p["yaw"], p["shift"], p["red"], p["red_a"], over=p["over"])
    # "lands on" arc between the colliding squares of nets 2 and 4
    if i in FLASH and FLASH[i][0] <= t < PROMPT_T:
        a, b = G["pairs"][0]
        pa, pb = cell_screen(G, a, 0, 18, SQ), cell_screen(G, b, 0, 18, SQ)
        u = ease(clamp((t - FLASH[i][0]) / 0.5))
        mx, my = (pa[0] + pb[0]) / 2, min(pa[1], pb[1]) - 110
        ctx.save()
        ctx.set_dash([18, 12])
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(*pa)
        steps = 24
        for k in range(1, int(steps * u) + 1):
            v = k / steps
            x = (1 - v) ** 2 * pa[0] + 2 * (1 - v) * v * mx + v * v * pb[0]
            y = (1 - v) ** 2 * pa[1] + 2 * (1 - v) * v * my + v * v * pb[1]
            ctx.line_to(x, y)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(14)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*RED)
        ctx.set_line_width(8)
        ctx.stroke()
        ctx.restore()
        for q in (pa, pb):
            ctx.new_path()
            ctx.arc(q[0], q[1], 16 * u, 0, math.tau)
            ctx.set_source_rgb(*RED)
            ctx.fill_preserve()
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(4)
            ctx.stroke()
    # number badge
    orb(ctx, -CW / 2 + 46, -CH / 2 + 46, 34, 34, NO_COL[i], edge=4, shine=0.6)
    text(ctx, str(i + 1), -CW / 2 + 46, -CH / 2 + 48, 50, WHITE, stroke=INK, sw=7)
    # verdict marks
    xt = F1["x"] if i == 0 else FLASH[i][1] if i in FLASH else None
    if xt is not None and t >= xt:
        x_mark(ctx, CW / 2 - 66, CH / 2 - 62, ease_out_back((t - xt) / 0.3), 46)
    if i == ANSWER - 1 and t >= ANS_FOLD[1]:
        k = ease_out_back((t - ANS_FOLD[1]) / 0.35)
        ctx.save()
        ctx.translate(CW / 2 - 66, CH / 2 - 62)
        ctx.scale(k, k)
        orb(ctx, 0, 0, 44, 44, GREEN, edge=4)
        ctx.move_to(-22, 0)
        ctx.line_to(-6, 18)
        ctx.line_to(24, -18)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgb(*WHITE)
        ctx.set_line_width(11)
        ctx.stroke()
        ctx.restore()
        for j in range(10):                                   # sparkle burst when the cube closes
            q = t - ANS_FOLD[1]
            if q < 1.2:
                a = j * math.tau / 10
                r = 80 + 260 * ease(q / 1.2)
                soft(ctx, r * math.cos(a), 0 + r * math.sin(a) * 0.8, 16, 16, (1.0, 0.95, 0.5), 1 - q / 1.2)
    if i == 0 and F1["crash"] + 0.8 <= t < F1["unfold"][0]:
        pop(ctx, "OPEN SIDE = NO CUBE", -10, 150, 52, GOLD, ease_out_back((t - F1["crash"] - 0.8) / 0.3), 10)
    if i == 0 and F1["crash"] <= t < F1["crash"] + 0.5:     # crash burst
        q = (t - F1["crash"]) / 0.5
        soft(ctx, 0, -40, 240 * q + 40, 160 * q + 30, (1.0, 0.3, 0.25), 0.7 * (1 - q))
    ctx.restore()


def near_layer(ctx, t):
    order = [0, 1, 3, 2] if t >= ANS_T else [0, 1, 2, 3]
    for i in order:
        draw_board(ctx, i, t)


# ----------------------------------------------------------------- screen-space text
def pop(ctx, s, x, y, size, col, u, sw=12):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(u, u)
    text(ctx, s, 0, 0, size, col, stroke=INK, sw=sw)
    ctx.restore()


def fit(ctx, s, size, maxw):
    w = ln.text_w(ctx, s, size)
    return size if w <= maxw else size * maxw / w


def plate(ctx, y, h, a=0.62):
    soft(ctx, 540, y, 640, h, (0.03, 0.04, 0.10), a)


STEPS = [
    (F1["crash"], "NET 1", "BOTH FLAPS HIT THE SAME SIDE!"),
    (10.9, "NET 2", "TWO SQUARES LAND ON ONE FACE!"),
    (12.8, "NET 4", "THE TAIL CRASHES INTO THE ROW!"),
]


def overlay(ctx, t):
    if t < PICK_END:
        plate(ctx, 350, 170)
        pop(ctx, "90% FAIL THIS!", 540, 290, fit(ctx, "90% FAIL THIS!", 108, 900), GOLD, 1 + 0.03 * math.sin(t * 6), 15)
        s = "WHICH NET FOLDS INTO A CUBE?"
        text(ctx, s, 540, 392, fit(ctx, s, 66, 980), WHITE, stroke=INK, sw=11)
        rem = clamp(1 - t / PICK_END)
        rrect(ctx, 170, 452, 740, 24, 12)
        ctx.set_source_rgba(1, 1, 1, 0.3)
        ctx.fill()
        rrect(ctx, 170, 452, max(24, 740 * rem), 24, 12)
        ctx.set_source_rgb(*(GREEN if rem > 0.4 else GOLD if rem > 0.2 else RED))
        ctx.fill()
        sec = int(math.ceil(PICK_END - t - 1e-6))
        cx, cy = 980, 464
        orb(ctx, cx, cy, 52, 52, WHITE, edge=4)
        pop(ctx, str(max(1, sec)), cx, cy + 2, 64, INK, 1 + 0.15 * (1 - ((PICK_END - t) % 1)), 0)
        if t > 5.0:
            pop(ctx, "1, 2, 3 OR 4?", 540, 1080, 84, WHITE, ease_out_back((t - 5.0) / 0.3) * (1 + 0.04 * math.sin(t * 8)), 13)
    elif t < ANS_T:
        idx = max(j for j, s in enumerate(STEPS) if t >= s[0] or j == 0)
        st, a, b = STEPS[idx]
        u = ease_out_back((t - st) / 0.3) if t >= st else ease_out_back((t - PICK_END) / 0.3)
        plate(ctx, 300, 90)
        pop(ctx, "TIME UP! LET'S FOLD THEM", 540, 300, fit(ctx, "TIME UP! LET'S FOLD THEM", 70, 940), WHITE,
            ease_out_back((t - PICK_END) / 0.3), 11)
        if t >= st:
            plate(ctx, 1110, 130, 0.7)
            pop(ctx, a + ": NO CUBE!", 540, 1070, 92, (1.0, 0.45, 0.42), u, 14)
            pop(ctx, b, 540, 1170, fit(ctx, b, 64, 980), WHITE, ease_out_back((t - st - 0.2) / 0.3), 11)
    elif t < PROMPT_T:
        plate(ctx, 300, 100)
        pop(ctx, "WATCH NET 3 FOLD...", 540, 300, 72, WHITE, ease_out_back((t - ANS_T) / 0.3), 11)
        if t >= ANS_FOLD[1]:
            k = ease_out_back((t - ANS_FOLD[1]) / 0.35)
            plate(ctx, 1150, 150, 0.7)
            pop(ctx, "ANSWER: 3!", 540, 1110, 130 * (1 + 0.03 * math.sin(t * 7)), GREEN, k, 16)
            s = "THE ZIGZAG MAKES A PERFECT CUBE"
            pop(ctx, s, 540, 1225, fit(ctx, s, 62, 980), WHITE, ease_out_back((t - ANS_FOLD[1] - 0.3) / 0.3), 11)
    else:
        k = ease_out_back((t - PROMPT_T) / 0.35)
        plate(ctx, 320, 160)
        pop(ctx, "DID YOU GET IT?", 540, 280, 104 * (1 + 0.03 * math.sin(t * 6)), GOLD, k, 15)
        pop(ctx, "ONLY THE ZIGZAG (3) FOLDS", 540, 385, fit(ctx, "ONLY THE ZIGZAG (3) FOLDS", 62, 960), WHITE,
            ease_out_back((t - PROMPT_T - 0.2) / 0.3), 11)
        plate(ctx, 1015, 90, 0.9)
        s = "COMMENT 1, 2, 3 OR 4!"
        pop(ctx, s, 540, 1015, fit(ctx, s, 84, 960), WHITE, ease_out_back((t - PROMPT_T - 0.4) / 0.3), 13)
    ln.brand_badge(ctx, x=22, y=1490, d=88)


def draw_scene(ctx, t):
    for k, layer in ((0.35, far_layer), (0.7, mid_layer), (1.0, near_layer)):
        ctx.save()
        apply_cam(ctx, t, k)
        layer(ctx, t)
        ctx.restore()
    v = cairo.RadialGradient(540, 960, 500, 540, 960, 1250)        # vignette
    v.add_color_stop_rgba(0, 0, 0, 0, 0)
    v.add_color_stop_rgba(1, 0, 0, 0.05, 0.45)
    ctx.set_source(v)
    ctx.paint()
    if ANS_FOLD[1] <= t < ANS_FOLD[1] + 0.25:                       # white flash when the cube closes
        ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - (t - ANS_FOLD[1]) / 0.25))
        ctx.paint()
    if F1["crash"] <= t < F1["crash"] + 0.3:                        # red flash on the crash
        ctx.set_source_rgba(1, 0.1, 0.1, 0.30 * (1 - (t - F1["crash"]) / 0.3))
        ctx.paint()
    overlay(ctx, t)


_FIRST = []


def draw_frame(ctx, t):
    draw_scene(ctx, t)
    if t >= LOOP_T:
        if not _FIRST:
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            draw_scene(cairo.Context(s), 0.0)
            _FIRST.append(s)
        ctx.set_source_surface(_FIRST[0], 0, 0)
        ctx.paint_with_alpha(ease((t - LOOP_T) / (DUR - LOOP_T - 0.15)))


# ----------------------------------------------------------------- audio
def build_audio(path):
    tone, noise = ln.tone, ln.noise
    n = int(SR * DUR)
    mix_ = np.zeros(n)

    def put(sig, at, vol=1.0):
        i = int(at * SR)
        j = min(n, i + len(sig))
        if 0 <= i < n:
            mix_[i:j] += sig[:j - i] * vol

    from beats import music_bed
    bed = music_bed(DUR, style=STYLE, beat_no=BEAT_NO, seed=21,
                    breaks=[(F1["crash"], F1["crash"] + 0.6), (ANS_FOLD[1] - 0.1, ANS_FOLD[1] + 0.6)], build=(5.5, 7.0))
    put(bed, 0, 0.5)
    for k in range(7):                                         # countdown ticks
        put(tone([1200 if k < 4 else 1500], 0.1, 30, 0.25), 0.05 + k)
    whoosh = noise(0.9, 4, 3) * np.sin(np.linspace(0, math.pi, int(SR * 0.9)))
    put(whoosh, F1["fold"][0], 0.35)
    put(whoosh, ANS_FOLD[0], 0.35)
    put(whoosh, ANS_FOLD[0] + 0.9, 0.3)
    put(tone([140, 90], 0.45, 9, 0.7), F1["crash"])            # crash thud
    put(noise(0.3, 1, 5) * np.linspace(1, 0, int(SR * 0.3)), F1["crash"], 0.45)
    for xt in [F1["x"]] + [v[1] for v in FLASH.values()]:
        put(tone([220, 233], 0.3, 8, 0.34), xt)                # wrong buzz
    for v in FLASH.values():
        put(tone([880, 660], 0.2, 14, 0.25), v[0])
    for j in range(5):                                         # cardboard folding clicks
        put(tone([520 + 90 * j], 0.08, 40, 0.3), ANS_FOLD[0] + 0.3 + j * 0.3)
    for j, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):   # fanfare when the cube closes
        put(tone([f], 0.75, 5, 0.32), ANS_FOLD[1] + j * 0.07)
    put(tone([784, 988, 1175], 1.2, 3, 0.3), PROMPT_T)
    ln._lane_finish(mix_, path)


# ----------------------------------------------------------------- main
def main():
    preview = "--preview" in sys.argv
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    shots = [("p00_hook", 0.0), ("p01_count", 5.5), ("p02_fold1", 8.4), ("p03_crash", 9.1), ("p03b_hole", 9.8), ("p04_net2", 11.8),
             ("p05_net4", 13.6), ("p06_fold3", 15.6), ("p07_answer", 18.0), ("p08_prompt", 22.0), ("p09_loop", 25.4)]
    for name, t in shots:
        draw_frame(ctx, t)
        surf.write_to_png(os.path.join(OUT, name + ".png"))
    draw_frame(ctx, 2.5)
    surf.write_to_png(os.path.join(OUT, "thumbnail.png"))
    with open(os.path.join(OUT, "upload.txt"), "w", encoding="utf-8") as f:
        f.write(
            "TITLE: Which Net Folds Into a Cube? 90% Fail! #shorts\n\n"
            "DESCRIPTION:\n"
            "Only ONE of these 4 cardboard nets folds into a closed cube — net 2 looks like the classic cross, but fold it in your head first!\n"
            "Comment 1 (T-Shape), 2 (Cross), 3 (Zigzag) or 4 (L-Shape)!\n\n"
            "#shorts #puzzle #cubenet #brainteaser #spatialreasoning #iqtest\n\n"
            "TAGS: cube net puzzle, which net folds into a cube, spatial reasoning test, brain teaser, iq test, 90 percent fail, visual puzzle, brainblitz\n\n"
            "PINNED COMMENT: Did you fall for the Cross (#2) or spot the Zigzag (#3)? Comment below!\n"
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
    for fr in range(total):
        draw_frame(ctx, fr / FPS)
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
        if fr % 150 == 0:
            print(f"frame {fr}/{total}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", mp4)


if __name__ == "__main__":
    main()
