"""Shaded figure kit (user, 16 Dec 2026: make the art richer). Rounded limbs lit from the upper left, clean skin-toned
hands, expressive close-up faces, and cloth with real folds. Backgrounds live in core/kurukshetra.py.

Rig units are the same as longform.mahabharat_3_shrap: feet at y = 0, head centre about -805, crown about -960."""

import math

import cairo

from core.devta import gem, group, smooth
from core.engine import circle, clamp, glow, hexc, lerp, line, rgba, rrect

GOLD, GOLD_L, GOLD_D = hexc("#E8AE2E"), hexc("#FFEBA0"), hexc("#8A5A0C")
WARM = (hexc("#F2C096"), hexc("#CF9064"), hexc("#7E4A30"))          # light, base, dark
BLUE = (hexc("#9CCBF8"), hexc("#4A86D8"), hexc("#1E3F82"))
HAIR = hexc("#17131C")
EDGE_G = hexc("#4A2E06")


def mix(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a[:3], b[:3]))


def soft(ctx, x, y, rx, ry, c, a, rot=0.0):
    """Feathered ellipse: the brush used for every highlight and shadow."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *c[:3], a)
    g.add_color_stop_rgba(0.5, *c[:3], a * 0.55)
    g.add_color_stop_rgba(1, *c[:3], 0)
    ctx.set_source(g)
    ctx.rectangle(-1, -1, 2, 2)
    ctx.fill()
    ctx.restore()


def form(ctx, pts, light, dark, p0, p1, blobs=(), k=0.16, w=1.6, edge=None, inside=None):
    """Filled spline with a gradient, soft blobs clipped inside it, optional drawing inside, and a thin edge."""
    ctx.save()
    smooth(ctx, pts, k=k)
    ctx.clip()
    g = cairo.LinearGradient(*p0, *p1)
    g.add_color_stop_rgb(0, *light[:3])
    g.add_color_stop_rgb(1, *dark[:3])
    ctx.set_source(g)
    ctx.paint()
    for b in blobs:
        soft(ctx, *b)
    if inside:
        inside()
    ctx.restore()
    if w:
        smooth(ctx, pts, k=k)
        rgba(ctx, edge or mix(dark, (0, 0, 0), 0.45), 0.85)
        ctx.set_line_width(w)
        ctx.stroke()


def stroke(ctx, c, w, a=1.0):
    rgba(ctx, c, a)
    ctx.set_line_width(w)
    ctx.stroke()


def tube(ctx, pts, radii, skin, layers=16, edge=1.4):
    """A rounded limb through pts with the given radii, lit from the upper left."""
    P = []
    for i in range(len(pts) - 1):
        for j in range(9):
            u = j / 9
            P.append((lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u), lerp(radii[i], radii[i + 1], u)))
    P.append((*pts[-1], radii[-1]))
    for _ in range(3):                                                        # rounds the elbow
        P = [P[0]] + [tuple((P[i - 1][n] + 2 * P[i][n] + P[i + 1][n]) / 4 for n in range(3))
                      for i in range(1, len(P) - 1)] + [P[-1]]
    N = []
    for i in range(len(P)):
        x0, y0, _ = P[max(0, i - 1)]
        x1, y1, _ = P[min(len(P) - 1, i + 1)]
        d = math.hypot(x1 - x0, y1 - y0) or 1
        N.append((-(y1 - y0) / d, (x1 - x0) / d))
    bend = []                                                                 # a sharply folded elbow gets a round cap
    for i in range(3, len(P) - 3):
        a0 = math.atan2(P[i][1] - P[i - 3][1], P[i][0] - P[i - 3][0])
        a1 = math.atan2(P[i + 3][1] - P[i][1], P[i + 3][0] - P[i][0])
        if abs((a1 - a0 + math.pi) % math.tau - math.pi) > 0.9:
            bend.append(P[i])
    light, base, dark = skin
    for q in range(-1, layers):
        f = 1.0 if q < 0 else 1 - 0.80 * q / (layers - 1)
        u = max(q, 0) / (layers - 1)
        col = mix(dark, (0, 0, 0), 0.45) if q < 0 else (mix(dark, base, u * 2) if u < 0.5 else mix(base, light, u * 2 - 1))
        e = edge if q < 0 else 0
        left, right = [], []
        for (x, y, r), (nx, ny) in zip(P, N):
            rr = r * f + e
            sx, sy = x - 0.34 * r * (1 - f), y - 0.22 * r * (1 - f)
            left.append((sx + nx * rr, sy + ny * rr))
            right.append((sx - nx * rr, sy - ny * rr))
        ctx.move_to(*left[0])
        for p in left[1:] + right[::-1]:
            ctx.line_to(*p)
        ctx.close_path()
        rgba(ctx, col)
        ctx.fill()
        for (x, y, r) in (P[0], P[-1], *bend):
            circle(ctx, x - 0.34 * r * (1 - f), y - 0.22 * r * (1 - f), r * f + e, col)


def hand(ctx, x, y, ang, skin, kind="relaxed", s=1.0, side=1):
    """Wrist at (x, y); fingers point along ang (0 = up). kind: open (blessing) | relaxed | fist. side = thumb side."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s * side, s)
    n = 5
    if kind == "open":
        tube(ctx, [(9, -8), (21, -20), (25, -31)], [6, 5, 3.8], skin, n, 1)
        for fx, ln in ((-11, 25), (-4, 31), (3.5, 30), (10.5, 24)):
            tube(ctx, [(fx * 0.9, -26), (fx * 1.12, -32 - ln * 0.5), (fx * 1.2, -32 - ln)], [4.9, 4.4, 3.5], skin, n, 1)
        form(ctx, [(-10, 2), (-15, -14), (-15, -31), (0, -36), (14, -31), (15, -14), (10, 2)], skin[0], skin[1],
             (-12, -34), (14, 4), blobs=[(4, -12, 12, 12, skin[2], 0.30)], w=1)
        ctx.move_to(-10, -22)
        ctx.curve_to(-4, -16, 4, -18, 11, -25)
        stroke(ctx, skin[2], 1.2, 0.6)
    elif kind == "fist":
        form(ctx, [(-10, 2), (-16, -12), (-14, -28), (0, -32), (14, -28), (16, -12), (10, 2)], skin[0], skin[1],
             (-12, -30), (14, 4), w=1)
        for k in range(4):
            tube(ctx, [(-12, -27 + 7 * k), (10, -26 + 7 * k)], [4.4, 4.2], skin, n, 0.8)
        tube(ctx, [(-10, -4), (-2, -14), (6, -18)], [5, 5, 4], skin, n, 1)
    else:
        for fx, ln in ((-9, 20), (-3, 25), (3.5, 24), (9.5, 19)):
            tube(ctx, [(fx, -22), (fx * 0.9 + 1, -26 - ln * 0.5), (fx * 0.55 + 4, -26 - ln)], [4.8, 4.3, 3.4], skin, n, 1)
        form(ctx, [(-9, 2), (-13, -12), (-12, -26), (0, -30), (12, -26), (13, -12), (9, 2)], skin[0], skin[1],
             (-12, -28), (12, 2), w=1)
        tube(ctx, [(9, -8), (16, -20), (14, -32)], [5.6, 4.8, 3.6], skin, n, 1)
    ctx.restore()


def joined_hands(ctx, x, y, skin, s=1.0):
    """Namaste: two palms pressed together, finger tips up."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (1, -1):
        form(ctx, [(d * 1, 14), (d * 17, 10), (d * 19, -12), (d * 13, -34), (d * 8, -60), (d * 3, -70), (d * 0.5, -66)],
             skin[0] if d < 0 else skin[1], skin[1] if d < 0 else skin[2], (-18, -60), (18, 10), k=0.15, w=1.2)
        for k in (0, 1):
            ctx.move_to(d * (5 + 5 * k), -58 + 16 * k)
            ctx.curve_to(d * (8 + 5 * k), -40, d * (9 + 5 * k), -28, d * (9 + 4 * k), -16)
            stroke(ctx, skin[2], 1.1, 0.55)
        tube(ctx, [(d * 9, 2), (d * 7, -16), (d * 2.5, -30)], [4.8, 4.2, 3.2], skin, 4, 0.8)
    ctx.restore()


def band(ctx, x, y, ang, half, w, jewel=False):
    """Gold ring across a limb."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    g = cairo.LinearGradient(0, -half, 0, half)
    for at, c in ((0, GOLD), (0.35, GOLD_L), (0.65, GOLD), (1, GOLD_D)):
        g.add_color_stop_rgb(at, *c[:3])
    rrect(ctx, -w / 2, -half, w, half * 2, w * 0.4)
    ctx.set_source(g)
    ctx.fill_preserve()
    stroke(ctx, EDGE_G, 1.2)
    if jewel:
        gem(ctx, 0, 0, w * 0.42, hexc("#D8323E"))
    ctx.restore()


def arm(ctx, sh, el, wr, skin, r=(22, 17, 10), kind="relaxed", side=1, hs=0.95, bangle=True, armlet=True, layers=16):
    tube(ctx, [sh, ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2), el, (lerp(el[0], wr[0], .35), lerp(el[1], wr[1], .35)), wr],
         [r[0], r[0] * 0.97, r[1] * 0.92, r[1] * 1.02, r[2]], skin, layers)
    ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
    if kind:
        hand(ctx, wr[0], wr[1], ang, skin, kind, hs, side)
    if armlet:
        band(ctx, lerp(sh[0], el[0], .52), lerp(sh[1], el[1], .52), math.atan2(el[1] - sh[1], el[0] - sh[0]), r[0] * 1.06, 12, True)
    if bangle:
        band(ctx, lerp(el[0], wr[0], .90), lerp(el[1], wr[1], .90), ang - math.pi / 2, r[2] * 1.28, 9)


# =============================================================================
# Cloth and body
# =============================================================================
def wrap(ctx, d, i, top, spread, dark, light):
    """One curved fold running round a wrapped leg."""
    y = top + 40 + i * 62
    for dy, c, w, a in ((0, dark, 3.4, 0.55), (-6, light, 2.0, 0.5)):
        ctx.move_to(d * 7, y - 26 + dy)
        ctx.curve_to(d * 30, y + 18 + dy, d * 60, y + 34 + dy, d * (spread + 6), y + 22 + dy)
        stroke(ctx, c, w, a)


def dhoti(ctx, t, light, base, dark, top=-452, hem=-46, spread=86, waist=60, border=GOLD):
    """Pleated dhoti: two wrapped legs with a fan of pleats hanging in the middle."""
    sway = 4 * math.sin(t * 1.7)
    for d in (1, -1):
        form(ctx, [(d * -8, top), (d * waist, top), (d * (spread - 4), (top + hem) / 2), (d * spread + sway, hem - 30),
                   (d * (spread - 18) + sway, hem), (d * 16, hem + 4), (d * 2, (top + hem) / 2)],
             light if d < 0 else base, base if d < 0 else dark, (-spread, 0), (spread, 0),
             blobs=[(d * 44 - 10, -300, 26, 130, light, 0.5), (d * 12, -200, 24, 190, dark, 0.45)], k=0.12,
             inside=lambda d=d: [wrap(ctx, d, i, top, spread, dark, light) for i in range(5)])
        ctx.move_to(d * (spread - 1) + sway, hem - 24)
        ctx.curve_to(d * (spread - 20) + sway, hem - 8, d * 40, hem - 8, d * 16, hem - 5)
        stroke(ctx, border, 7)
    for k in range(5):
        x0, x1 = -12 + 6 * k, -28 + 14 * k + sway
        form(ctx, [(x0 - 4, top + 6), (x0 + 5, top + 6), (x1 + 9, hem + 10), (x1 - 8, hem + 10)], light, dark if k % 2 else base,
             (x1 - 8, 0), (x1 + 12, 0), k=0.04, w=1.1)
        line(ctx, [(x1 - 7, hem + 5), (x1 + 8, hem + 5)], border, 6)


def leg(ctx, x, skin, flare=1):
    tube(ctx, [(x, -150), (x + flare * 2, -70), (x + flare * 2, -22)], [21, 16, 11], skin)
    form(ctx, [(x - 10, -24), (x + 11, -24), (x + flare * 12 + 11, -5), (x + flare * 14 + 8, 4), (x - 12, 4), (x - 14, -6)],
         skin[0], skin[2], (x - 14, -20), (x + 22, 6), k=0.12)
    band(ctx, x + flare * 2, -34, math.pi / 2, 15, 9)


def belt(ctx, y=-452, half=64):
    g = cairo.LinearGradient(0, y - 12, 0, y + 14)
    for at, c in ((0, GOLD_L), (0.5, GOLD), (1, GOLD_D)):
        g.add_color_stop_rgb(at, *c[:3])
    rrect(ctx, -half, y - 12, half * 2, 25, 7)
    ctx.set_source(g)
    ctx.fill_preserve()
    stroke(ctx, EDGE_G, 1.4)
    for k in range(-4, 5):
        if k:
            circle(ctx, k * 13.5, y, 3.6, hexc("#2E9E74") if k % 2 else hexc("#FFF6DC"))
    for k in range(-3, 4):                                                    # hanging chains
        ctx.move_to(k * 17 - 8.5, y + 12)
        ctx.curve_to(k * 17 - 6, y + 26, k * 17 + 6, y + 26, k * 17 + 8.5, y + 12)
        stroke(ctx, GOLD, 2.4)
        circle(ctx, k * 17, y + 24, 3.2, GOLD_L)
    gem(ctx, 0, y, 10, hexc("#D8323E"))


def torso(ctx, skin, waist=56, sh=90):
    light, base, dark = skin
    pts = [(-30, -728), (-sh + 10, -712), (-sh - 6, -684), (-sh + 8, -620), (-waist - 8, -540), (-waist, -446), (waist, -446),
           (waist + 8, -540), (sh - 8, -620), (sh + 6, -684), (sh - 10, -712), (30, -728)]
    form(ctx, pts, mix(base, light, 0.35), mix(base, dark, 0.55), (-70, -700), (70, -470), k=0.15, blobs=[
        (-40, -660, 44, 34, light, 0.85), (34, -660, 40, 32, light, 0.50),       # chest
        (0, -640, 12, 50, dark, 0.50), (-38, -622, 46, 12, dark, 0.50), (38, -622, 46, 12, dark, 0.55),
        (0, -540, 9, 80, dark, 0.50), (-22, -578, 20, 16, light, 0.42), (22, -578, 20, 16, light, 0.28),
        (-20, -538, 18, 15, light, 0.36), (20, -538, 18, 15, light, 0.22), (70, -560, 30, 120, dark, 0.75),
        (-66, -520, 16, 90, dark, 0.35), (0, -722, 46, 16, dark, 0.65)])
    for d in (-1, 1):                                                         # collar bones
        ctx.move_to(d * 8, -700)
        ctx.curve_to(d * 26, -708, d * 46, -706, d * 64, -698)
        stroke(ctx, dark, 2, 0.55)


def haar(ctx, r, w, col=GOLD, y=-728, beads=0):
    for ww, c in ((w + 2.4, EDGE_G), (w, col), (w * 0.35, GOLD_L)):
        ctx.new_sub_path()
        ctx.arc(0, y, r, 0.25, math.pi - 0.25)
        stroke(ctx, c, ww)
    for k in range(beads):
        an = 0.35 + (math.pi - 0.7) * k / max(1, beads - 1)
        circle(ctx, r * math.cos(an), y + (r + w * 0.9) * math.sin(an), w * 0.52, GOLD_L if k % 2 else hexc("#D8323E"))


def flower_mala(ctx, t, bottom=-400, half=62, n=34):
    """Vaijayanti mala: a long garland of small flowers."""
    for k in range(n):
        an = math.pi * k / (n - 1)
        x = -half * math.cos(an) + 2 * math.sin(t * 1.6) * math.sin(an)
        y = -706 + (bottom + 706) * max(0.0, math.sin(an)) ** 0.75
        c = (hexc("#FF8A1E"), hexc("#FFD24A"), hexc("#F25C6A"), hexc("#FFF3DC"), hexc("#3FA06A"))[k % 5]
        circle(ctx, x + 1.2, y + 1.8, 8.6, mix(c, (0, 0, 0), 0.6), 0.8)
        for j in range(5):
            a2 = j * math.tau / 5 + k
            circle(ctx, x + 4.2 * math.cos(a2), y + 4.2 * math.sin(a2), 4, c)
        circle(ctx, x, y, 2.4, GOLD_L)


# =============================================================================
# Faces (drawn around the head centre, +-46 wide, so they hold up in close-ups)
# =============================================================================
def eye(ctx, x, y, side, iris, wide=0.5, look=(0, 0), w=12.5, shine=0.0):
    h = 3.6 + 4.6 * wide
    ctx.save()
    ctx.move_to(x - w, y + 1)
    ctx.curve_to(x - w * 0.5, y - h * 1.35, x + w * 0.5, y - h * 1.35, x + w, y - 0.5)
    ctx.curve_to(x + w * 0.5, y + h * 0.95, x - w * 0.5, y + h * 0.95, x - w, y + 1)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.clip()
    rgba(ctx, hexc("#FBF4EC"))
    ctx.paint()
    soft(ctx, x, y - h, w * 1.1, h * 0.9, hexc("#6A4A52"), 0.6)
    ix, iy, r = x + look[0] * 4, y - 0.5 + look[1] * 3, 5.6
    circle(ctx, ix, iy, r, mix(iris, (0, 0, 0), 0.55))
    circle(ctx, ix, iy, r * 0.82, iris)
    soft(ctx, ix, iy + 2, r * 0.8, r * 0.6, mix(iris, (1, 0.9, 0.6), 0.6), 0.8)
    circle(ctx, ix, iy, r * 0.42, hexc("#0A0608"))
    circle(ctx, ix - 2, iy - 2.2, 1.5, (1, 1, 1))
    circle(ctx, ix + 2, iy + 2, 0.7, (1, 1, 1), 0.8)
    if shine > 0:
        soft(ctx, x, y, w * 1.2, h * 1.6, GOLD_L, shine)
        circle(ctx, ix, iy, r * 0.5, (1, 1, 0.92), shine)
    ctx.restore()
    ctx.new_path()
    ctx.append_path(path)
    stroke(ctx, hexc("#2A1612"), 0.7, 0.5)
    s = side
    ctx.move_to(x - s * w * 1.02, y + 0.6)                                    # upper lid line with a flick
    ctx.curve_to(x - s * w * 0.5, y - h * 1.38, x + s * w * 0.5, y - h * 1.38, x + s * (w + 3), y - 2)
    ctx.curve_to(x + s * w * 0.5, y - h * 1.08, x - s * w * 0.5, y - h * 1.08, x - s * w * 1.02, y + 0.6)
    rgba(ctx, hexc("#140A0C"))
    ctx.fill()
    ctx.move_to(x - s * w * 0.8, y - h * 0.9 - 2.4)                           # lid crease
    ctx.curve_to(x - s * w * 0.3, y - h * 1.5 - 2.4, x + s * w * 0.5, y - h * 1.5 - 2.2, x + s * w * 1.05, y - h * 0.5 - 2.6)
    stroke(ctx, hexc("#3A1E18"), 0.9, 0.5)


def mukut(ctx, h=118, stone="#2E7EDC"):
    """Layered royal crown sitting on the hair line (about y = -50)."""
    light, base, dark = GOLD_L, GOLD, GOLD_D
    for d, x, top in ((-1, -33, 0.62), (1, 33, 0.62), (-1, -18, 0.82), (1, 18, 0.82), (0, 0, 1.0)):
        form(ctx, [(x - 17, -40), (x - 19, -62), (x - 9, -40 - h * top * 0.72), (x, -40 - h * top), (x + 9, -40 - h * top * 0.72),
                   (x + 19, -62), (x + 17, -40)], light, dark, (x - 20, -90), (x + 22, -50),
             blobs=[(x - 6, -70, 7, 34, (1, 1, 0.9), 0.7)], k=0.12, w=1.2, edge=EDGE_G)
        circle(ctx, x, -42 - h * top, 3.2, light)
        gem(ctx, x, -66 - 8 * top, 4.2 if d else 7.5, hexc("#D8323E") if d else hexc(stone))
        for j in range(3):
            circle(ctx, x, -40 - h * top * (0.62 + 0.11 * j), 1.5, hexc("#FFF6DC"))
    g = cairo.LinearGradient(-50, 0, 50, 0)
    for at, c in ((0, base), (0.3, light), (0.6, base), (1, dark)):
        g.add_color_stop_rgb(at, *c[:3])
    ctx.move_to(-50, -34)
    ctx.curve_to(-30, -46, 30, -46, 50, -34)
    ctx.line_to(49, -50)
    ctx.curve_to(30, -62, -30, -62, -49, -50)
    ctx.close_path()
    ctx.set_source(g)
    ctx.fill_preserve()
    stroke(ctx, EDGE_G, 1.2)
    for k in range(-5, 6):
        yy = -50.5 + 0.34 * k * k
        if k % 2:
            circle(ctx, k * 8.6, yy, 2.5, hexc("#FFF6DC"))
        else:
            gem(ctx, k * 8.6, yy, 2.8, hexc("#D8323E") if k % 4 else hexc("#2E9E74"))


def fringe(ctx, hi, lo):
    form(ctx, [(-47, -20), (-50, -40), (-30, -60), (0, -64), (30, -60), (50, -40), (47, -20), (38, -36), (20, -43), (0, -40),
               (-20, -43), (-38, -36)], hi, lo, (-40, -60), (40, -20), w=0.8)


def arjun_face(ctx, t, mood="calm", tear=0.0, shine=0.0, lit=0.0, look=(0, 0)):
    """mood: calm | awe (wide eyes, parted lips) | fear | bhakti (soft, wet eyes)."""
    light, base, dark = WARM
    fear = mood == "fear"
    wide = {"calm": 0.45, "awe": 1.0, "fear": 1.15, "bhakti": 0.42}[mood]
    for d in (-1, 1):                                                         # long locks behind the ears
        form(ctx, [(d * 30, -44), (d * 52, -30), (d * 58, 4), (d * 66, 40), (d * 58, 76), (d * 44, 70), (d * 44, 30), (d * 36, 0)],
             hexc("#3A2C34"), HAIR, (-60, -40), (60, 70), w=1.0)
        for k in range(3):
            ctx.move_to(d * (47 + 3 * k), -16 + 8 * k)
            ctx.curve_to(d * (56 + 2 * k), 12 + 8 * k, d * (50 + 3 * k), 34 + 6 * k, d * (54 + 2 * k), 60 + 4 * k)
            stroke(ctx, hexc("#6A5460"), 1.2, 0.55)
    form(ctx, [(-20, 34), (20, 34), (24, 66), (32, 90), (-32, 90), (-24, 66)], base, dark, (0, 40), (0, 92),
         blobs=[(0, 48, 30, 18, dark, 0.9), (-12, 74, 6, 20, light, 0.4)], k=0.08, w=1.2)
    for d in (-1, 1):
        form(ctx, [(d * 43, -8), (d * 53, -14), (d * 54, 4), (d * 48, 20), (d * 42, 16)], base, dark, (-50, 0), (54, 20), w=1.1)
        circle(ctx, d * 49, 22, 4, GOLD)
        ctx.new_sub_path()
        ctx.arc(d * 49, 33, 8, 0, math.tau)
        stroke(ctx, GOLD, 4)
        gem(ctx, d * 49, 42, 3.2, hexc("#2E9E74"))
    form(ctx, [(-44, -30), (-46, 0), (-40, 26), (-24, 46), (-9, 55), (9, 55), (24, 46), (40, 26), (46, 0), (44, -30), (28, -58), (-28, -58)],
         mix(base, light, 0.55), mix(base, dark, 0.30), (-40, -40), (44, 46), k=0.16, w=1.5, blobs=[
        (-16, -30, 34, 20, light, 0.55), (-27, 14, 17, 12, light, 0.60), (27, 14, 15, 11, light, 0.32),
        (40, 14, 20, 46, dark, 0.60), (-44, 22, 12, 34, dark, 0.40), (-27, 33, 15, 10, dark, 0.28), (27, 33, 15, 10, dark, 0.34),
        (0, 50, 16, 8, light, 0.35), (-19, -5, 17, 10, dark, 0.36), (19, -5, 17, 10, dark, 0.42), (0, -52, 46, 16, dark, 0.65)])
    worry = 4 * (mood == "bhakti") + 5 * fear
    up = 5 * (mood == "awe")
    for d in (-1, 1):
        eye(ctx, d * 19, -2, d, hexc("#5A3416"), wide, (look[0] + (0.25 * math.sin(t * 21) if fear else 0), look[1]), shine=shine)
        inner, outer = -17 - worry - up, -17 + worry * 0.6 - up
        ctx.move_to(d * 6, inner + 3)                                         # tapered brow
        ctx.curve_to(d * 13, inner - 4, d * 25, outer - 6, d * 35, outer + 2)
        ctx.curve_to(d * 25, outer - 1, d * 14, inner + 2, d * 6, inner + 7)
        ctx.close_path()
        rgba(ctx, HAIR)
        ctx.fill()
        if worry:
            ctx.move_to(d * 3.5, -21)
            ctx.curve_to(d * 5, -17, d * 5, -13, d * 4, -10)
            stroke(ctx, dark, 1.2, 0.6)
    soft(ctx, 5, 10, 6, 18, dark, 0.45)                                       # nose: side shadow, bridge light, nostrils
    soft(ctx, -2, 4, 3.4, 18, light, 0.8)
    soft(ctx, -1, 18, 6, 5, light, 0.6)
    for d in (-1, 1):
        ctx.move_to(d * 8, 17)
        ctx.curve_to(d * 10, 21, d * 8, 25, d * 3, 24)
        stroke(ctx, dark, 1.5)
    op = {"awe": 6.5, "fear": 5.0 + 1.2 * math.sin(t * 27), "bhakti": 1.2, "calm": 0}[mood]
    my, hw = 36, 12.5 if op < 3 else 10.5
    sad = 2.5 if worry else -1.2
    if op > 0.3:
        ctx.move_to(-hw, my + sad)
        ctx.curve_to(-5, my - 2, 5, my - 2, hw, my + sad)
        ctx.curve_to(6, my + op * 1.9, -6, my + op * 1.9, -hw, my + sad)
        rgba(ctx, hexc("#3A0E10"))
        ctx.fill()
        if op > 3:
            line(ctx, [(-6, my + 0.6), (6, my + 0.6)], hexc("#F4E8DC"), 2.2)
    for c, pts in ((hexc("#A8503E"), ((-hw - 1, sad), (-5, -5), (0, -3.2), (5, -5), (hw + 1, sad), (4, -0.4), (-4, -0.4))),
                   (hexc("#C4705A"), ((-hw, sad + .6), (-5, op * 1.4 + .6), (5, op * 1.4 + .6), (hw, sad + .6),
                                      (6, op * 1.5 + 5.2), (-6, op * 1.5 + 5.2)))):
        smooth(ctx, [(x, my + y) for x, y in pts], k=0.12)
        rgba(ctx, c)
        ctx.fill()
    soft(ctx, -2, my + op * 1.5 + 3, 5, 1.6, (1, .85, .75), 0.6)
    for d in (-1, 1):                                                         # thin young warrior's moustache
        ctx.move_to(d * 1, my - 7.6)
        ctx.curve_to(d * 7, my - 9.6, d * 13, my - 6, d * 19, my - 6.8)
        ctx.curve_to(d * 13, my - 2.6, d * 7, my - 4.8, d * 1, my - 5)
        ctx.close_path()
        rgba(ctx, HAIR, 0.92)
        ctx.fill()
    line(ctx, [(0, -33), (0, -19)], hexc("#E8501E"), 4)
    if fear:                                                                  # sweat
        for k in range(4):
            q = (t * 0.55 + k * 0.27) % 1
            soft(ctx, (-36, 33, -29, 38)[k], lerp(-30, 26, q), 2.4, 4.2, (0.92, 0.97, 1), 0.95 * math.sin(math.pi * q))
    if tear > 0:
        for d, dl in ((-1, 0.0), (1, 0.22)):
            q = clamp((tear - dl) / 0.78)
            soft(ctx, d * 19, 4, 11, 3, (0.92, 0.97, 1), 0.8 * clamp(tear * 3))
            if q > 0:
                y1 = lerp(5, 40, q)
                line(ctx, [(d * 21, 6), (d * 24, lerp(6, y1, .6)), (d * 25, y1)], (0.88, 0.95, 1), 1.8, 0.65)
                circle(ctx, d * 25, y1, 2.8, (0.93, 0.97, 1), 0.95)
    fringe(ctx, hexc("#3A2C34"), HAIR)
    mukut(ctx)
    if lit > 0:                                                               # golden light falling on his face
        ctx.save()
        smooth(ctx, [(-50, -40), (-46, 0), (-40, 26), (-10, 56), (10, 56), (40, 26), (46, 0), (50, -40), (0, -60)], k=0.16)
        ctx.clip()
        soft(ctx, -14, -2, 62, 70, hexc("#FFC84A"), 0.42 * lit)
        ctx.restore()


def ugra_face(ctx, t, op=1.0):
    """The blazing face of the Virat Roop: golden eyes, fire inside the open mouth. Always majestic, never ugly."""
    light, base, dark = BLUE
    ink_c = hexc("#0A0D1E")
    for d in (-1, 1):
        form(ctx, [(d * 30, -44), (d * 56, -34), (d * 66, 4), (d * 78, 48), (d * 66, 92), (d * 46, 80), (d * 42, 30)],
             hexc("#2A3460"), ink_c, (-60, -40), (60, 80), w=1)
        form(ctx, [(d * 43, -8), (d * 54, -16), (d * 55, 4), (d * 48, 20), (d * 42, 16)], base, dark, (-50, 0), (54, 20), w=1.1)
        form(ctx, [(d * 49, 18), (d * 60, 32), (d * 49, 54), (d * 38, 32)], GOLD_L, GOLD_D, (40, 20), (60, 54), k=0.2)
        gem(ctx, d * 49, 34, 5, hexc("#D8323E"))
    jaw = 9 * op
    form(ctx, [(-45, -30), (-47, 2), (-42, 30), (-27, 52 + jaw * .6), (-10, 62 + jaw), (10, 62 + jaw), (27, 52 + jaw * .6), (42, 30),
               (47, 2), (45, -30), (28, -58), (-28, -58)], mix(base, light, 0.5), mix(base, dark, 0.45), (-40, -40), (44, 56), k=0.16, w=1.6,
         blobs=[(-18, -30, 34, 18, light, 0.6), (-29, 12, 16, 11, light, 0.7), (29, 12, 15, 10, light, 0.4), (42, 14, 20, 50, dark, 0.7),
                (-46, 22, 12, 36, dark, 0.45), (-20, -6, 19, 12, dark, 0.6), (20, -6, 19, 12, dark, 0.65), (0, -52, 46, 16, dark, 0.7),
                (0, 62 + jaw, 22, 10, light, 0.4 * op)])
    for d in (-1, 1):
        soft(ctx, d * 20, -3, 24, 15, hexc("#FFC24A"), 0.45)
        eye(ctx, d * 20, -3, d, hexc("#FFB020"), 0.75, w=13.5, shine=0.35 + 0.2 * math.sin(t * 7))
        ctx.move_to(d * 5, -12)
        ctx.curve_to(d * 13, -19, d * 26, -28, d * 39, -23)
        ctx.curve_to(d * 26, -22, d * 14, -13, d * 5, -6)
        ctx.close_path()
        rgba(ctx, ink_c)
        ctx.fill()
        ctx.move_to(d * 9, 14)
        ctx.curve_to(d * 11, 18, d * 9, 22, d * 3, 21)
        stroke(ctx, dark, 1.7)
    soft(ctx, 5, 8, 6, 17, dark, 0.5)
    soft(ctx, -2, 3, 3.4, 18, light, 0.9)
    top, bot, hw = 31 - 2 * op, 34 + 22 * op, 15 + 3 * op
    lips = [(-hw, 34 + 3 * op), (-hw * .55, top), (0, top + 1.5), (hw * .55, top), (hw, 34 + 3 * op), (hw * .62, bot - 3), (0, bot), (-hw * .62, bot - 3)]
    smooth(ctx, lips, k=0.16)
    stroke(ctx, hexc("#6E2448"), 3.6)
    ctx.save()
    smooth(ctx, lips, k=0.16)
    ctx.clip()
    rgba(ctx, hexc("#5A0A06"))
    ctx.paint()
    soft(ctx, 0, 44 + 2 * op, 30, 24, hexc("#FF6A14"), 1.0)
    for k in range(7):                                                        # tongues of fire
        x = -15 + 5 * k
        h = (11 + 6 * math.sin(t * 9 + k * 2)) * op
        smooth(ctx, [(x - 4.5, bot + 2), (x - 2, bot - h * .6), (x + math.sin(t * 8 + k), bot - h * 1.5), (x + 3, bot - h * .6), (x + 4.5, bot + 2)], k=0.15)
        rgba(ctx, hexc("#FFC23A"), 0.85)
        ctx.fill()
    soft(ctx, 0, 45 + 2 * op, 17, 14, hexc("#FFF6CC"), 1.0)
    ctx.restore()
    ctx.move_to(-5.5, -40)                                                    # tilak
    ctx.line_to(-5.5, -22)
    ctx.curve_to(-5.5, -15, 5.5, -15, 5.5, -22)
    ctx.line_to(5.5, -40)
    stroke(ctx, hexc("#FFF3DC"), 3)
    line(ctx, [(0, -38), (0, -22)], hexc("#E8501E"), 2.4)
    fringe(ctx, hexc("#2A3460"), ink_c)
    mukut(ctx, stone="#D8323E")


# =============================================================================
# Full figures
# =============================================================================
def krishna_head(ctx, t, look=0.0):
    from longform.mahabharat_3_shrap import _sundar_krishna_head
    _sundar_krishna_head(ctx, t, hexc("#14192E"), look=look)
    ctx.save()
    ctx.translate(0, -744)
    ctx.scale(1.12, 1.12)
    ctx.translate(0, -68)
    soft(ctx, 34, 10, 14, 40, BLUE[2], 0.45)                                  # cheek and jaw shadow on the far side
    soft(ctx, -14, -20, 22, 12, BLUE[0], 0.45)
    soft(ctx, -26, 10, 12, 9, BLUE[0], 0.45)
    soft(ctx, 0, 50, 26, 7, BLUE[2], 0.35)
    mukut(ctx, h=116, stone="#D8323E")
    ctx.restore()


def prabha(ctx, x, y, r, t, a=1.0):
    """Round golden halo with rays, like a temple murti."""
    glow(ctx, x, y, r * 2.3, GOLD_L, 0.40 * a)
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.97, 0.80, 0.85 * a)
    g.add_color_stop_rgba(0.75, 1, 0.82, 0.36, 0.55 * a)
    g.add_color_stop_rgba(1, 1, 0.70, 0.20, 0.25 * a)
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()
    for k in range(40):
        an = k * math.tau / 40 + t * 0.08
        r2 = r * (1.20 if k % 2 else 1.11)
        ctx.move_to(x + r * math.cos(an - .05), y + r * math.sin(an - .05))
        ctx.line_to(x + r2 * math.cos(an), y + r2 * math.sin(an))
        ctx.line_to(x + r * math.cos(an + .05), y + r * math.sin(an + .05))
        ctx.close_path()
        rgba(ctx, GOLD, 0.85 * a)
        ctx.fill()
    for rr, w in ((r, 5), (r * 0.92, 2)):
        ctx.new_sub_path()
        ctx.arc(x, y, rr, 0, math.tau)
        stroke(ctx, GOLD, w, 0.95 * a)


def krishna_mouth(ctx, t, op):
    """Moving lips over the painted smile: op 0..1 (talking or eating)."""
    soft(ctx, 0, -779, 26, 15, mix(BLUE[1], BLUE[0], 0.45), 1.0)
    soft(ctx, 0, -779, 20, 11, mix(BLUE[1], BLUE[0], 0.45), 1.0)
    h = 1 + 7 * op
    form(ctx, [(-13, -785.5), (-6, -785.6), (0, -784.6), (6, -785.6), (13, -785.5), (7, -779.5 + h), (0, -778 + h), (-7, -779.5 + h)], hexc("#C25A7C"), hexc("#A84468"),
         (0, -787), (0, -770), k=0.14, w=0.8)
    if op > 0.15:
        form(ctx, [(-9, -783.5), (0, -783), (9, -783.5), (5, -782 + h * 0.8), (-5, -782 + h * 0.8)], hexc("#4A0E1E"), hexc("#2A060E"), (0, -784), (0, -774), k=0.14, w=0)


def seat(ctx, skin, light, base, dark, border, feet=True):
    """Crossed legs on the ground: hips at y = -452, ground at y = -322."""
    for d in (1, -1):
        form(ctx, [(d * -12, -474), (d * 62, -474), (d * 138, -432), (d * 184, -378), (d * 168, -334), (d * 60, -322), (d * -12, -340)], light if d < 0 else mix(base, light, 0.4),
             base if d < 0 else dark, (-160, -450), (160, -330), k=0.15, w=1.8, blobs=[(d * 104 - 10, -408, 60, 34, light, 0.6), (d * 14, -360, 40, 50, dark, 0.5)],
             inside=lambda d=d: [(ctx.move_to(d * 20, -468 + 14 * k), ctx.curve_to(d * 70, -452 + 22 * k, d * 120, -420 + 18 * k, d * 170, -380 + 12 * k),
                                  stroke(ctx, dark, 3, 0.45)) for k in range(4)])
        ctx.move_to(d * 168, -336)
        ctx.curve_to(d * 110, -322, d * 60, -322, d * 8, -334)
        stroke(ctx, border, 7)
    if feet:
        for d in (-1, 1):
            form(ctx, [(d * 14, -352), (d * 48, -358), (d * 76, -344), (d * 74, -326), (d * 40, -320), (d * 12, -326)], skin[0], skin[2], (-70, -356), (70, -320), k=0.16, w=1.2)


SIT = 322          # a seated figure is lowered by SIT * s so that it rests on the same ground y


def krishna(ctx, x, y, s, t, pose="bless", a=1.0, flip=False, joints=None, kinds=("relaxed", "relaxed"), sit=False, front=None, look=0.0, mouth=None, halo=1.0):
    """Gentle Shri Krishna. pose: bless | flute | stand. joints = (elbow, wrist, elbow, wrist), screen left arm first, for any other
    gesture; front(ctx) draws a prop in his hand; mouth 0..1 moves the lips."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        if sit:
            ctx.translate(0, SIT)
        if halo > 0:
            prabha(ctx, 0, -812, 118, t, halo)
        form(ctx, [(-52, -850), (-76, -740), (-84, -620), (-50, -604), (50, -604), (84, -620), (76, -740), (52, -850)],
             hexc("#26305A"), hexc("#080B18"), (-80, -800), (80, -620))
        sway = 10 * math.sin(t * 1.3)
        for d in (-1, 1):                                                     # red-gold uttariya hanging from both arms
            form(ctx, [(d * 92, -640), (d * 118, -560), (d * 128 + sway, -420 if sit else -330), (d * 138 + sway * 2, -350 if sit else -170), (d * 108 + sway * 2, -346 if sit else -160),
                       (d * 98 + sway, -430 if sit else -340), (d * 84, -560)], hexc("#FF9A5A"), hexc("#B02A1E"), (d * 84, 0), (d * 138, 0), k=0.14)
            if not sit:
                leg(ctx, d * 34, BLUE, d)
        if sit:
            seat(ctx, BLUE, hexc("#FFF0A0"), hexc("#FFC52E"), hexc("#B4690A"), hexc("#D8323E"))
        else:
            dhoti(ctx, t, hexc("#FFF0A0"), hexc("#FFC52E"), hexc("#B4690A"), border=hexc("#D8323E"))
        torso(ctx, BLUE)
        belt(ctx)
        haar(ctx, 44, 8, beads=9)
        haar(ctx, 74, 6, beads=13)
        flower_mala(ctx, t)
        if joints:
            krishna_head(ctx, t, look)
            if mouth is not None:
                krishna_mouth(ctx, t, mouth)
            arm(ctx, (-86, -690), joints[0], joints[1], BLUE, kind=kinds[0], side=-1)
            arm(ctx, (86, -690), joints[2], joints[3], BLUE, kind=kinds[1])
        elif pose == "flute":
            krishna_head(ctx, t)
            arm(ctx, (-86, -690), (-122, -604), (-40, -718), BLUE, kind="fist", side=-1, hs=0.8)
            arm(ctx, (86, -690), (132, -612), (66, -712), BLUE, kind="fist", hs=0.8)
            tube(ctx, [(-70, -762), (136, -744)], [5.5, 5.5], (hexc("#FFE2A0"), hexc("#C98A34"), hexc("#6A3E10")))
            for k in range(5):
                circle(ctx, -8 + 22 * k, -757 + 2 * k, 2, hexc("#3A1E08"))
        else:
            arm(ctx, (-86, -690), (-124, -570), (-106, -466), BLUE)
            if pose == "bless":
                arm(ctx, (86, -690), (136, -596), (134, -700), BLUE, kind="open", side=-1, hs=1.15)
                soft(ctx, 134, -738, 60, 60, GOLD_L, 0.35 + 0.1 * math.sin(t * 4))
            else:
                arm(ctx, (86, -690), (124, -570), (106, -466), BLUE, side=-1)
            krishna_head(ctx, t, look)
            if mouth is not None:
                krishna_mouth(ctx, t, mouth)
        if front:
            front(ctx)
        ctx.restore()
    group(ctx, a, draw)


def kavach(ctx, c1=hexc("#5C86D8"), c2=hexc("#111E4A"), hi=hexc("#B8D0FF")):
    """Royal breast plate with gold bands over the torso (Arjun: blue steel)."""
    pts = [(-32, -722), (-76, -704), (-84, -668), (-72, -600), (-62, -520), (-58, -450), (58, -450), (62, -520), (72, -600), (84, -668),
           (76, -704), (32, -722), (0, -690)]
    form(ctx, pts, c1, c2, (-70, -700), (70, -470), k=0.10, blobs=[
        (-38, -656, 36, 30, hi, 0.75), (36, -656, 32, 26, hi, 0.30), (0, -600, 12, 90, mix(c2, (0, 0, 0), .4), 0.6),
        (68, -570, 26, 120, mix(c2, (0, 0, 0), .5), 0.7)])
    for k in range(4):
        y = -604 + 40 * k
        for c, w in ((GOLD_D, 7), (GOLD, 4.4)):
            ctx.move_to(-70 + 4 * k, y - 12)
            ctx.curve_to(-30, y + 10, 30, y + 10, 70 - 4 * k, y - 12)
            stroke(ctx, c, w)
    smooth(ctx, pts, k=0.10)
    stroke(ctx, GOLD, 4.5)
    for j in range(12):                                                       # gold sun crest
        an = j * math.tau / 12
        line(ctx, [(14 * math.cos(an), -640 + 14 * math.sin(an)), (25 * math.cos(an), -640 + 25 * math.sin(an))], GOLD, 4)
    circle(ctx, 0, -640, 16, GOLD)
    gem(ctx, 0, -640, 9, hexc("#D8323E"))
    for d in (-1, 1):                                                         # shoulder guards
        for k in range(3):
            form(ctx, [(d * 60, -716 + 13 * k), (d * 92, -716 + 14 * k), (d * (112 - 3 * k), -680 + 15 * k), (d * 84, -684 + 15 * k),
                       (d * 62, -694 + 14 * k)], GOLD_L if d < 0 else GOLD, GOLD_D, (d * 60 - 20, -716), (d * 60 + 60, -670), k=0.14, w=1.2)


def white_beard(ctx):
    """Pitamah: long white beard, moustache, brows and locks."""
    w1, w2 = hexc("#FFFFFF"), hexc("#A8B0C2")
    for d in (-1, 1):
        form(ctx, [(d * 40, -34), (d * 54, -28), (d * 60, 4), (d * 68, 42), (d * 58, 80), (d * 45, 72), (d * 45, 30), (d * 42, 0)], w1, w2,
             (-60, -40), (60, 70), w=1.0)
        form(ctx, [(d * 6, -17), (d * 22, -25), (d * 37, -17), (d * 22, -18)], w1, w2, (0, -25), (0, -14), w=0.8)
    form(ctx, [(-43, 6), (-42, 34), (-34, 70), (-16, 112), (0, 130), (16, 112), (34, 70), (42, 34), (43, 6), (31, 26), (14, 46), (0, 48), (-14, 46), (-31, 26)],
         w1, w2, (-40, 20), (44, 90), w=1.2)
    for k in range(-4, 5):
        ctx.move_to(k * 8, 50)
        ctx.curve_to(k * 8.5, 74, k * 6, 92, k * 3, 112)
        stroke(ctx, hexc("#7A8498"), 1.3, 0.55)
    for d in (-1, 1):
        form(ctx, [(0, 26), (d * 14, 26), (d * 30, 38), (d * 24, 40), (d * 10, 35), (0, 33)], w1, w2, (0, 24), (0, 42), w=0.9)


def dark_beard(ctx):
    """Dharmaraj: short, neat black beard and moustache."""
    d1, d2 = hexc("#3A2C34"), HAIR
    form(ctx, [(-40, 10), (-38, 34), (-28, 56), (-12, 70), (0, 74), (12, 70), (28, 56), (38, 34), (40, 10), (28, 26), (12, 40), (0, 42),
               (-12, 40), (-28, 26)], d1, d2, (-40, 20), (40, 70), w=1.0)
    for d in (-1, 1):
        form(ctx, [(0, 26), (d * 14, 26), (d * 28, 36), (d * 22, 38), (d * 10, 34), (0, 32)], d1, d2, (0, 24), (0, 40), w=0.8)


def cape_fold(ctx, k, wv, light, dark):
    x0, x1 = -70 + 28 * k, -92 + 37 * k + wv
    for dx, c, w, al in ((0, dark, 8, 0.6), (-7, light, 4, 0.45)):
        ctx.move_to(x0 + dx, -700)
        ctx.curve_to(x0 + dx - 6, -520, x1 + dx + 10, -330, x1 + dx, -130)
        stroke(ctx, c, w, al)


def hair_strand(ctx, k):
    ctx.move_to(-40 + 10 * k, -846)
    ctx.curve_to(-46 + 11 * k, -790, -40 + 10 * k, -740, -46 + 11.5 * k, -680)
    stroke(ctx, hexc("#7A6472"), 1.8, 0.45)


def arjun(ctx, x, y, s, t, pose="namaste", mood="calm", down=0.0, a=1.0, shiver=0.0, back=False, flip=False, who="arjun", **face):
    """pose: namaste | shield | stand. down = 1 on his knees. back = seen from behind. who: arjun | bhishma | karna | yudhishthir."""
    W1, W2, W3 = hexc("#FFFFFF"), hexc("#E4E2EE"), hexc("#8A86A8")
    blue_l, blue_b, blue_d = {"arjun": (hexc("#6AC0F2"), hexc("#1F78C4"), hexc("#0A2C58")),
                              "bhishma": (hexc("#FFFFFF"), hexc("#D4DAE6"), hexc("#6A7488")),
                              "karna": (hexc("#FF8A5A"), hexc("#C8281E"), hexc("#4A0A0E")),
                              "yudhishthir": (hexc("#CDEBFF"), hexc("#74B4E8"), hexc("#244E7E"))}[who]
    plate = {"arjun": (), "bhishma": (hexc("#E6ECF6"), hexc("#5A6680"), hexc("#FFFFFF")),
             "karna": (hexc("#FFD75A"), hexc("#8A4A06"), hexc("#FFF6C0")),
             "yudhishthir": (hexc("#F6F0DE"), hexc("#9A8A60"), hexc("#FFFFFF"))}[who]
    if who == "karna":
        W2, W3 = hexc("#F08A3A"), hexc("#7A1E12")
        W1 = hexc("#FFB45A")

    def draw():
        ctx.save()
        ctx.translate(x + shiver * 4 * math.sin(t * 46), y)
        ctx.scale(-s if flip else s, s)
        drop = 226 * down
        wv = 14 * math.sin(t * 2.4)
        if not back:
            form(ctx, [(-60, -708 + drop), (60, -708 + drop), (128 + wv, -360 + drop), (150 + wv * 1.6, -150 + drop * .62), (40, -190 + drop * .7),
                       (-120 + wv, -150 + drop * .62), (-104 + wv, -380 + drop)], blue_b, blue_d, (-100, -600), (120, -200), k=0.12)
        if down < 0.55:
            for d in (-1, 1):
                leg(ctx, d * 34, WARM, d)
            ctx.save()
            ctx.translate(0, drop * 0.1)
            ctx.scale(1, 1 - 0.45 * down)
            dhoti(ctx, t, W1, W2, W3)
            ctx.restore()
        else:
            for d in (1, -1):                                                 # folded thighs under the cloth
                form(ctx, [(d * 4, -236), (d * 56, -240), (d * 98, -130), (d * 112, -44), (d * 98, 6), (d * 20, 8), (d * 6, -90)],
                     W1 if d < 0 else W2, hexc("#B4B0C8") if d < 0 else W3, (-100, -200), (100, 0), k=0.15,
                     blobs=[(d * 62 - 10, -60, 42, 40, W1, 0.8), (d * 20, -60, 24, 120, hexc("#6A668E"), 0.6)],
                     inside=lambda d=d: [wrap(ctx, d, i, -270, 104, hexc("#7A769A"), W1) for i in range(4)])
                line(ctx, [(d * 18, 3), (d * 60, 5), (d * 98, 1)], GOLD, 7)
            for k in range(4):
                form(ctx, [(-9 + 5 * k, -230), (-3 + 5 * k, -230), (-20 + 14 * k, 10), (-32 + 14 * k, 10)], W1, hexc("#A09CBC"),
                     (-30 + 14 * k, 0), (-18 + 14 * k, 0), k=0.04, w=1)
        ctx.translate(0, drop)
        if back:
            for d in (-1, 1):
                tube(ctx, [(d * 88, -688), (d * 122, -590), (d * 58, -600)], [23, 18, 13], WARM)
                band(ctx, d * 106, -638, math.atan2(98, d * 34), 23, 12)
            form(ctx, [(-40, -724), (-92, -704), (-104, -600), (-96 + wv * .3, -380), (-112 + wv, -150), (-40, -128), (30 + wv, -140),
                       (116 + wv, -156), (100 + wv * .3, -380), (104, -600), (92, -704), (40, -724)], blue_l, blue_d, (-100, -600), (110, -300), k=0.12,
                 blobs=[(-50, -600, 40, 90, blue_l, 0.6), (70, -400, 46, 240, blue_d, 0.8)],
                 inside=lambda: [cape_fold(ctx, k, wv, blue_l, blue_d) for k in range(6)])
            for d in (-1, 1):
                form(ctx, [(d * 52, -722), (d * 90, -716), (d * 112, -676), (d * 78, -678)], GOLD_L if d < 0 else GOLD, GOLD_D,
                     (d * 50, -720), (d * 112, -676), k=0.14, w=1.2)
            tube(ctx, [(0, -770), (0, -716)], [19, 24], WARM)
            form(ctx, [(-46, -846), (-52, -800), (-58, -730), (-44, -684), (-14, -676), (14, -676), (44, -684), (58, -730), (52, -800), (46, -846)],
                 hexc("#4A3A44"), HAIR, (-50, -800), (50, -700), inside=lambda: [hair_strand(ctx, k) for k in range(9)])
            ctx.save()
            ctx.translate(0, -800)
            mukut(ctx)
            ctx.restore()
            ctx.restore()
            return
        torso(ctx, WARM)
        kavach(ctx, *plate)
        belt(ctx)
        ctx.save()
        ctx.translate(0, -800)
        arjun_face(ctx, t, mood, **face)
        if who == "bhishma":
            white_beard(ctx)
        elif who == "yudhishthir":
            dark_beard(ctx)
        ctx.restore()
        haar(ctx, 40, 7, beads=7)
        ls, rs = (-92, -686), (92, -686)
        if pose == "namaste":
            arm(ctx, ls, (-120, -570), (-15, -606), WARM, kind=None)
            arm(ctx, rs, (120, -570), (15, -606), WARM, kind=None)
            joined_hands(ctx, 0, -616, WARM, 1.12)
        elif pose == "shield":
            arm(ctx, ls, (-122, -572), (-30, -600), WARM, kind="fist", side=-1)
            arm(ctx, rs, (152, -742), (78, -846), WARM, kind="open", side=-1, hs=1.1)
        else:
            arm(ctx, ls, (-124, -570), (-108, -464), WARM)
            arm(ctx, rs, (124, -570), (108, -464), WARM, side=-1)
        ctx.restore()
    group(ctx, a, draw)


def silhouette(ctx, draw, col, rim=None, dx=-4, dy=-3):
    """Any figure as a dark cut-out with a thin burning edge."""
    ctx.push_group()
    draw()
    pat = ctx.pop_group()
    if rim:
        ctx.save()
        ctx.translate(dx, dy)
        rgba(ctx, rim)
        ctx.mask(pat)
        ctx.restore()
    rgba(ctx, col)
    ctx.mask(pat)
