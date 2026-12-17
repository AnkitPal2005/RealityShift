"""Shaded figure kit for Reality Shift (16 Dec 2026, same standard as SanatanKatha/core/murti.py): rounded limbs lit from
the upper left, real hands, expressive close-up faces, cloth with folds. Use with FULL_BLEED = True.

Rig units: feet at y = 0, head centre about -805, figure about 940 tall. person(ctx, x, y, s, t, who, pose, mood)."""

import math

import cairo

from core.engine import H, W, circle, clamp, hexc, lerp, line, rgba, rnd, rrect

GOLD, GOLD_L, GOLD_D = hexc("#E0A92E"), hexc("#FFE9A0"), hexc("#7A500C")
TAN = (hexc("#EDBB90"), hexc("#C48A5E"), hexc("#70432A"))          # light, base, dark
FAIR = (hexc("#F6CCA6"), hexc("#D59E74"), hexc("#83513A"))
DEEP = (hexc("#D9A274"), hexc("#A66E46"), hexc("#55321E"))
OLIVE = (hexc("#8E9A60"), hexc("#5D6B3A"), hexc("#2A331A"))
KHAKI = (hexc("#D8C08A"), hexc("#AD9158"), hexc("#5A4724"))
NAVY = (hexc("#FFFFFF"), hexc("#DDE4EE"), hexc("#7F8CA4"))
COAT = (hexc("#FFFFFF"), hexc("#DCE6EE"), hexc("#7E93A6"))
PARKA = (hexc("#FFFFFF"), hexc("#D8E2EE"), hexc("#7488A6"))
PARKA_K = (hexc("#E8C88A"), hexc("#B88E50"), hexc("#5A3E1E"))
GLOVE = (hexc("#6A5A4A"), hexc("#3E342C"), hexc("#16120E"))
CAMO = (hexc("#D0C49A"), hexc("#A39A6E"), hexc("#4A4830"))
CAMO_BITS = (hexc("#3E6A48"), hexc("#A8683E"), hexc("#2E3A2A"), hexc("#D6CCA4"))
HAIR = hexc("#17131C")
_CACHE = {}
SPAN = [-200, W + 200]      # painted width of every place; core/widescreen.py widens it for 16:9
MARGIN = [100]


def mix(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a[:3], b[:3]))


def cached(key, draw):
    """Heavy static art is drawn once (100 px margin) and reused in every frame."""
    if key not in _CACHE:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * MARGIN[0], H + 200)
        c = cairo.Context(sf)
        c.translate(MARGIN[0], 100)
        draw(c)
        _CACHE[key] = sf
    return _CACHE[key]


def stamp(ctx, sf, a=1.0):
    ctx.set_source_surface(sf, -MARGIN[0], -100)
    ctx.paint_with_alpha(a)


def vgrad(ctx, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.rectangle(SPAN[0], y0 - (200 if y0 == 0 else 0), SPAN[1] - SPAN[0], y1 - y0 + 400)
    ctx.fill()


def camera(ctx, z, fx=540, fy=700, sx=None, sy=None):
    """World point (fx, fy) lands on screen point (sx, sy) at zoom z."""
    ctx.translate(fx if sx is None else sx, fy if sy is None else sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def smooth(ctx, pts, closed=True, k=1 / 6):
    n = len(pts)
    ctx.move_to(*pts[0])
    for i in range(n if closed else n - 1):
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else pts[-1]
        ctx.curve_to(p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k,
                     p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k, *p2)
    if closed:
        ctx.close_path()


def soft(ctx, x, y, rx, ry, c, a, rot=0.0):
    """Feathered ellipse: the brush for every highlight and shadow."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(max(rx, .1), max(ry, .1))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *c[:3], a)
    g.add_color_stop_rgba(0.5, *c[:3], a * 0.55)
    g.add_color_stop_rgba(1, *c[:3], 0)
    ctx.set_source(g)
    ctx.rectangle(-1, -1, 2, 2)
    ctx.fill()
    ctx.restore()


def stroke(ctx, c, w, a=1.0):
    rgba(ctx, c, a)
    ctx.set_line_width(w)
    ctx.stroke()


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
        stroke(ctx, edge or mix(dark, (0, 0, 0), 0.45), w, 0.85)


def tube(ctx, pts, radii, skin, layers=14, edge=1.4):
    """A rounded limb (or sleeve) through pts with the given radii, lit from the upper left."""
    P = []
    for i in range(len(pts) - 1):
        for j in range(9):
            u = j / 9
            P.append((lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u), lerp(radii[i], radii[i + 1], u)))
    P.append((*pts[-1], radii[-1]))
    for _ in range(3):
        P = [P[0]] + [tuple((P[i - 1][n] + 2 * P[i][n] + P[i + 1][n]) / 4 for n in range(3))
                      for i in range(1, len(P) - 1)] + [P[-1]]
    N = []
    for i in range(len(P)):
        x0, y0, _ = P[max(0, i - 1)]
        x1, y1, _ = P[min(len(P) - 1, i + 1)]
        d = math.hypot(x1 - x0, y1 - y0) or 1
        N.append((-(y1 - y0) / d, (x1 - x0) / d))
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
        for (x, y, r) in (P[0], P[-1]):
            circle(ctx, x - 0.34 * r * (1 - f), y - 0.22 * r * (1 - f), r * f + e, col)


def hand(ctx, x, y, ang, skin, kind="relaxed", s=1.0, side=1):
    """Wrist at (x, y); fingers point along ang (0 = up). kind: open | relaxed | fist. side = thumb side."""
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


def silhouette(ctx, draw, col, rim=None, dx=-4, dy=-3):
    """Any figure as a dark cut-out with a thin lit edge."""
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


# ============================================================ people

WHO = {
    "jacob": {"skin": FAIR, "cloth": OLIVE, "hat": "peaked", "hatc": OLIVE, "band": "#B3202A", "tache": "#5A5450",
              "hair": "#6A6460", "age": 0.8, "rank": True, "iris": "#4A3A22", "medals": 3},
    "niazi": {"skin": TAN, "cloth": KHAKI, "hat": "beret", "hatc": (hexc("#3E4A3A"), hexc("#1E2A22"), hexc("#0A100C")), "tache": "#1C1614",
              "hair": "#1E1A1C", "age": 0.7, "rank": True, "iris": "#3A2414", "medals": 4, "full": True},
    "aurora": {"skin": TAN, "cloth": OLIVE, "hat": "turban", "hatc": OLIVE, "tache": "#B8B2A8", "beard": "#C8C2B8",
               "hair": "#8A857E", "age": 0.8, "rank": True, "iris": "#3A2414", "medals": 4},
    "jawan": {"skin": DEEP, "cloth": OLIVE, "hat": "helmet", "hatc": OLIVE, "tache": "#17131C", "hair": "#17131C", "age": 0.1,
              "iris": "#3A2414"},
    "jawan2": {"skin": TAN, "cloth": OLIVE, "hat": "turban", "hatc": OLIVE, "tache": "#17131C", "beard": "#1E181C",
               "hair": "#17131C", "age": 0.1, "iris": "#3A2414"},
    "guard": {"skin": TAN, "cloth": KHAKI, "hat": "helmet", "hatc": KHAKI, "tache": "#17131C", "hair": "#17131C", "age": 0.2,
              "iris": "#3A2414"},
    "captain": {"skin": FAIR, "cloth": NAVY, "hat": "peaked", "hatc": NAVY, "band": "#151A28", "hair": "#3A2A20", "age": 0.45,
                "rank": True, "iris": "#3E5A6A", "medals": 2, "beard": "#4A3628", "tache": "#4A3628"},
    "snow": {"skin": DEEP, "cloth": PARKA, "hat": "hood", "hatc": PARKA, "tache": "#17131C", "hair": "#17131C", "age": 0.1, "iris": "#3A2414",
             "glove": GLOVE},
    "snow2": {"skin": TAN, "cloth": PARKA, "hat": "hood", "hatc": PARKA, "tache": "#17131C", "beard": "#1E181C", "hair": "#17131C", "age": 0.2,
              "iris": "#3A2414", "glove": GLOVE},
    "snow_pak": {"skin": FAIR, "cloth": PARKA_K, "hat": "hood", "hatc": PARKA_K, "tache": "#2A1E18", "hair": "#2A1E18", "age": 0.5, "iris": "#4A3A22",
                 "glove": GLOVE, "full": True},
    "hoon": {"skin": TAN, "cloth": OLIVE, "hat": "peaked", "hatc": OLIVE, "band": "#B3202A", "tache": "#3A3430", "hair": "#4A4440", "age": 0.7,
             "rank": True, "iris": "#3A2414", "medals": 3},
    "pak_gen": {"skin": FAIR, "cloth": KHAKI, "hat": "peaked", "hatc": KHAKI, "band": "#8A1A22", "tache": "#1C1614", "hair": "#2A2424", "age": 0.6,
                "rank": True, "iris": "#3A2414", "medals": 3, "full": True},
    "tailor": {"skin": (hexc("#FBDCC4"), hexc("#E4B294"), hexc("#96604A")), "cloth": (hexc("#7A8AA8"), hexc("#4A5874"), hexc("#1E2638")), "hat": "hair",
               "tache": "#A89A88", "hair": "#A89A88", "age": 1.0, "iris": "#4A7A9A", "medals": 0},
    "colonel": {"skin": TAN, "cloth": CAMO, "hat": "beret", "hatc": (hexc("#3E8A5A"), hexc("#1A5436"), hexc("#08281A")), "tache": "#17131C",
                "hair": "#17131C", "age": 0.4, "rank": True, "iris": "#3A2414", "medals": 0, "camo": True},
    "fauji": {"skin": DEEP, "cloth": CAMO, "hat": "helmet", "hatc": (hexc("#A8A070"), hexc("#6E6A44"), hexc("#34331E")), "tache": "#17131C",
              "hair": "#17131C", "age": 0.1, "iris": "#3A2414", "camo": True},
    "fauji2": {"skin": TAN, "cloth": CAMO, "hat": "turban", "hatc": (hexc("#5A8A5A"), hexc("#2E5A38"), hexc("#12281A")), "tache": "#17131C",
               "beard": "#1E181C", "hair": "#17131C", "age": 0.1, "iris": "#3A2414", "camo": True},
    "engineer": {"skin": TAN, "cloth": COAT, "hat": "bun", "hair": "#1A1418", "age": 0.0, "iris": "#3A2212", "woman": True,
                 "glasses": True, "medals": 0},
}
MOODS = {   # eye opening, brow raise, worry (inner brow up), frown (inner brow down), mouth
    "calm": (.45, 0, 0, 0, 0), "firm": (.40, 0, 0, 4.5, 0), "speak": (.5, 1, 0, 2.5, 1), "fear": (1.1, 3, 6, 0, 5),
    "awe": (1.0, 5, 1, 0, 6), "sad": (.28, 0, 6, 0, 1), "smile": (.42, 1.5, 0, 0, -1), "strain": (.62, 0, 5, 1, 1.4),
}


def eye(ctx, x, y, side, iris, wide=0.5, look=(0, 0), w=12.2, woman=False):
    h = 3.6 + 4.6 * wide
    ctx.save()
    ctx.move_to(x - w, y + 1)
    ctx.curve_to(x - w * 0.5, y - h * 1.35, x + w * 0.5, y - h * 1.35, x + w, y - 0.5)
    ctx.curve_to(x + w * 0.5, y + h * 0.95, x - w * 0.5, y + h * 0.95, x - w, y + 1)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.clip()
    rgba(ctx, hexc("#F8F0E8"))
    ctx.paint()
    soft(ctx, x, y - h, w * 1.1, h * 0.9, hexc("#6A4A48"), 0.65)
    ix, iy, r = x + look[0] * 4.5, y - 0.5 + look[1] * 3, 5.4
    circle(ctx, ix, iy, r, mix(iris, (0, 0, 0), 0.55))
    circle(ctx, ix, iy, r * 0.82, iris)
    soft(ctx, ix, iy + 2, r * 0.8, r * 0.6, mix(iris, (1, 0.9, 0.6), 0.6), 0.8)
    circle(ctx, ix, iy, r * 0.42, hexc("#0A0608"))
    circle(ctx, ix - 2, iy - 2.2, 1.5, (1, 1, 1))
    ctx.restore()
    ctx.new_path()
    ctx.append_path(path)
    stroke(ctx, hexc("#2A1612"), 0.7, 0.5)
    s, e = side, 4 if woman else 1.5
    ctx.move_to(x - s * w * 1.02, y + 0.6)
    ctx.curve_to(x - s * w * 0.5, y - h * 1.38, x + s * w * 0.5, y - h * 1.38, x + s * (w + e), y - (2.5 if woman else 1))
    ctx.curve_to(x + s * w * 0.5, y - h * 1.12, x - s * w * 0.5, y - h * 1.12, x - s * w * 1.02, y + 0.6)
    rgba(ctx, hexc("#140A0C"))
    ctx.fill()
    ctx.move_to(x - s * w * 0.8, y - h * 0.9 - 2.4)
    ctx.curve_to(x - s * w * 0.3, y - h * 1.5 - 2.6, x + s * w * 0.5, y - h * 1.5 - 2.4, x + s * w * 1.05, y - h * 0.5 - 2.6)
    stroke(ctx, hexc("#3A1E18"), 0.9, 0.5)


def star(ctx, x, y, r, c):
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    ctx.close_path()
    rgba(ctx, c)
    ctx.fill()


def camo(ctx, x0, y0, x1, y1, seed=0, n=90, s=1.0):
    """Digital camouflage: clusters of small squares (the caller sets the clip)."""
    for k in range(n):
        x, y = lerp(x0, x1, rnd(k, seed)), lerp(y0, y1, rnd(k, seed + 1))
        c = CAMO_BITS[k % 4]
        for j in range(5):
            q = 5 * s * (1 + int(2.6 * rnd(j, k)))
            ctx.rectangle(5 * s * round((x + 16 * s * (rnd(j, k + 1) - .5)) / (5 * s)), 5 * s * round((y + 12 * s * (rnd(j, k + 2) - .5)) / (5 * s)), q * 1.5, q * .8)
        rgba(ctx, c, .62)
        ctx.fill()


def hat(ctx, p, t):
    kind = p["hat"]
    if kind == "hair":
        hi, lo = mix(hexc(p["hair"]), (1, 1, 1), .3), mix(hexc(p["hair"]), (0, 0, 0), .25)
        form(ctx, [(-47, 0), (-51, -30), (-36, -60), (-4, -70), (32, -62), (50, -32), (47, 0), (42, -24), (26, -44), (-14, -42), (-38, -30)], hi, lo,
             (-40, -64), (44, 0), k=.17, w=1)
        return
    if kind == "hood":                                                         # fur-edged parka hood with snow goggles pushed up
        light, base, dark = p["hatc"]
        ctx.save()
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        smooth(ctx, [(-66, 64), (-72, 10), (-66, -46), (-40, -84), (0, -98), (40, -84), (66, -46), (72, 10), (66, 64), (40, 100), (-40, 100)], k=.17)
        smooth(ctx, [(-44, 24), (-47, -8), (-42, -36), (0, -48), (42, -36), (47, -8), (44, 24), (26, 56), (0, 66), (-26, 56)], k=.17)
        g = cairo.LinearGradient(-60, -80, 66, 70)
        g.add_color_stop_rgb(0, *light)
        g.add_color_stop_rgb(.5, *base)
        g.add_color_stop_rgb(1, *dark)
        ctx.set_source(g)
        ctx.fill_preserve()
        stroke(ctx, mix(dark, (0, 0, 0), .4), 1.6, .8)
        ctx.restore()
        for j, (rx, ry, c) in enumerate(((55, 68, "#5A3E28"), (52, 64, "#8A6644"), (49, 60, "#B8946A"), (46, 57, "#E2C8A0"))):
            for k in range(90):
                an = (k + .8 * rnd(k, j + 8)) * math.tau / 90
                x, y = rx * math.cos(an), 6 + ry * math.sin(an)
                ln, an2 = 8 + 8 * rnd(k, j), an + 1.1 * (rnd(k, j + 4) - .5) + .08 * math.sin(t * 5 + k)
                ctx.move_to(x - 4 * math.cos(an), y - 4 * math.sin(an))
                ctx.curve_to(x + ln * .4 * math.cos(an), y + ln * .4 * math.sin(an), x + ln * .7 * math.cos(an2), y + ln * .7 * math.sin(an2),
                             x + ln * math.cos(an2), y + ln * math.sin(an2))
                stroke(ctx, hexc(c), 1.9, .9)
        form(ctx, [(-40, -44), (0, -52), (40, -44), (38, -24), (8, -24), (0, -29), (-8, -24), (-38, -24)], hexc("#FFB04A"), hexc("#6A1E3A"), (-34, -50), (34, -22),
             k=.12, w=3.4, edge=hexc("#1A1A22"), blobs=[(-20, -40, 14, 4, (1, 1, 1), .85)])
        return
    if kind == "bun":
        hi, lo = mix(hexc(p["hair"]), (1, .8, .8), .22), hexc(p["hair"])
        form(ctx, [(-48, 6), (-52, -30), (-34, -62), (0, -70), (34, -62), (52, -30), (48, 6), (40, -20), (22, -40), (-4, -46),
                   (-28, -36), (-42, -16)], hi, lo, (-40, -64), (44, 0), k=.17, w=1)
        return
    light, base, dark = p["hatc"]
    if kind == "peaked":
        form(ctx, [(-50, -40), (-68, -66), (-60, -86), (-24, -98), (0, -104), (24, -98), (60, -86), (68, -66), (50, -40)], light, dark,
             (-50, -100), (60, -46), k=.17, w=1.4, blobs=[(-26, -82, 30, 14, light, .8), (30, -60, 34, 14, dark, .6)])
        form(ctx, [(-50, -56), (0, -66), (50, -56), (49, -36), (0, -46), (-49, -36)], hexc(p["band"]), mix(hexc(p["band"]), (0, 0, 0), .5),
             (-50, 0), (50, 0), k=.14, w=1)
        form(ctx, [(-48, -38), (0, -48), (48, -38), (40, -24), (18, -18), (-18, -18), (-40, -24)], hexc("#3A3A42"), hexc("#08080C"),
             (-30, -44), (30, -18), k=.16, w=1, blobs=[(-18, -34, 22, 5, (1, 1, 1), .4)])
        ctx.move_to(-46, -40)
        ctx.curve_to(-20, -48, 20, -48, 46, -40)
        stroke(ctx, GOLD, 3)
        circle(ctx, 0, -74, 10, GOLD_D)
        circle(ctx, -1, -75, 8.4, GOLD)
        star(ctx, 0, -75, 7, GOLD_L)
    elif kind == "beret":
        form(ctx, [(-49, -30), (-52, -52), (-38, -78), (-4, -90), (36, -84), (66, -62), (72, -38), (60, -28), (48, -36), (0, -48)], light, dark,
             (-40, -84), (60, -36), k=.17, w=1.4, blobs=[(-16, -70, 26, 12, light, .8), (56, -46, 20, 16, dark, .8)])
        form(ctx, [(-49, -42), (0, -54), (48, -42), (48, -32), (0, -44), (-49, -30)], hexc("#2A1C14"), hexc("#0E0806"), (-40, 0), (40, 0), k=.14, w=.8)
        circle(ctx, -24, -60, 8, GOLD_D)
        star(ctx, -24, -60, 7, GOLD_L)
    elif kind == "helmet":
        form(ctx, [(-56, -22), (-58, -48), (-44, -80), (0, -96), (44, -80), (58, -48), (56, -22), (30, -34), (0, -38), (-30, -34)], light, dark,
             (-44, -90), (50, -30), k=.17, w=1.6, blobs=[(-20, -70, 24, 16, light, .9), (36, -50, 24, 30, dark, .7)],
             inside=lambda: [line(ctx, [(-60 + 12 * j, -20), (-84 + 12 * j + 60, -100)], dark, 1.3, .55) for j in range(12)] +
                            [line(ctx, [(70 - 12 * j, -20), (30 - 12 * j, -100)], dark, 1.3, .55) for j in range(12)])
        ctx.move_to(-57, -22)
        ctx.curve_to(-30, -37, 30, -37, 57, -22)
        stroke(ctx, dark, 4)
        for d in (-1, 1):
            line(ctx, [(d * 47, -24), (d * 43, 24), (d * 20, 54)], mix(dark, (0, 0, 0), .4), 3)
    elif kind == "turban":
        tb = [(-50, -16), (-60, -44), (-48, -82), (-8, -104), (34, -92), (60, -54), (52, -16), (34, -34), (2, -52), (-32, -36)]
        form(ctx, tb, light, dark, (-46, -96), (56, -30), k=.17, w=1.6)
        ctx.save()
        smooth(ctx, tb, k=.17)
        ctx.clip()
        for j in range(6):
            y = -24 - 11 * j
            ctx.move_to(-54 + 2 * j, y + 2)
            ctx.curve_to(-30, y - 22, -6, y - 30, 4, y - 34)
            stroke(ctx, dark, 2.2, .7)
            ctx.move_to(55 - 2 * j, y + 2)
            ctx.curve_to(34, y - 22, 14, y - 30, 0, y - 32)
            stroke(ctx, dark, 2.2, .7)
            ctx.move_to(-53 + 2 * j, y - 2)
            ctx.curve_to(-30, y - 26, -6, y - 34, 4, y - 38)
            stroke(ctx, light, 1.6, .6)
        ctx.restore()
        form(ctx, [(-13, -46), (0, -60), (13, -46), (0, -42)], hexc("#C0303A"), hexc("#6A1018"), (-8, -56), (10, -44), k=.1, w=.8)


def face(ctx, t, who, mood="calm", look=(0, 0), tear=0.0, sweat=0.0, talk=False, lit=None, lit_a=0.4):
    """Head centred on (0, 0), +-46 wide: built for close-ups."""
    p = WHO[who]
    light, base, dark = p["skin"]
    wide, up, worry, frown, mouth = MOODS[mood]
    woman, age = p.get("woman", False), p["age"]
    blink = (t * 0.31 + len(who) * .17) % 1 > 0.965 and mood not in ("fear", "awe")
    hair = hexc(p["hair"])
    if woman:
        form(ctx, [(20, -50), (60, -44), (66, -8), (46, 10), (30, 0)], mix(hair, (1, .8, .8), .2), hair, (30, -50), (60, 0), w=1)
    form(ctx, [(-19, 34), (19, 34), (23, 66), (34, 92), (-34, 92), (-23, 66)] if not woman else
         [(-15, 34), (15, 34), (17, 66), (28, 92), (-28, 92), (-17, 66)], base, dark, (0, 40), (0, 92),
         blobs=[(0, 48, 30, 18, dark, 0.9), (-12, 74, 6, 20, light, 0.4)], k=0.08, w=1.2)
    for d in (-1, 1):
        form(ctx, [(d * 43, -8), (d * 53, -14), (d * 54, 4), (d * 48, 20), (d * 42, 16)], base, dark, (-50, 0), (54, 20), w=1.1)
        if woman:
            circle(ctx, d * 48, 21, 3.4, GOLD_L)
        else:
            form(ctx, [(d * 41, -44), (d * 50, -34), (d * 48, -2), (d * 43, 4), (d * 40, -20)], mix(hair, (1, 1, 1), .12), hair, (-50, 0), (50, 0), w=.6)
    jaw = 3 * max(0, mouth) / 5
    jx = 36 if woman else 40
    form(ctx, [(-44, -30), (-46, 0), (-jx, 26), (-24 if not woman else -20, 46 + jaw), (-9, 56 + jaw), (9, 56 + jaw), (24 if not woman else 20, 46 + jaw),
               (jx, 26), (46, 0), (44, -30), (28, -58), (-28, -58)],
         mix(base, light, 0.55), mix(base, dark, 0.35), (-40, -40), (44, 46), k=0.16, w=1.5, blobs=[
        (-16, -30, 34, 20, light, 0.5), (-27, 14, 17, 12, light, 0.60), (27, 14, 15, 11, light, 0.30),
        (40, 14, 20, 46, dark, 0.60), (-44, 22, 12, 34, dark, 0.40), (-27, 33, 15, 10, dark, 0.28), (27, 33, 15, 10, dark, 0.34),
        (0, 50 + jaw, 16, 8, light, 0.35), (-19, -5, 17, 10, dark, 0.40), (19, -5, 17, 10, dark, 0.46), (0, -46, 48, 18, dark, 0.7)])
    if age > .3:                                                              # bags, smile folds, forehead lines
        for d in (-1, 1):
            ctx.move_to(d * 10, 8)
            ctx.curve_to(d * 15, 12, d * 24, 12, d * 30, 7)
            stroke(ctx, dark, 1.3, .55 * age)
            ctx.move_to(d * 12, 19)
            ctx.curve_to(d * 19, 24, d * 22, 32, d * 21, 40)
            stroke(ctx, dark, 1.6, .6 * age)
        for j in range(2):
            ctx.move_to(-22, -29 + 5 * j)
            ctx.curve_to(-8, -32 + 5 * j, 8, -32 + 5 * j, 22, -29 + 5 * j)
            stroke(ctx, dark, 1.1, .4 * age)
    if not p.get("beard") and not woman:
        soft(ctx, 0, 44, 32, 13, mix(dark, (.2, .25, .3), .5), .30)           # shaved jaw
    for d in (-1, 1):
        lk = (look[0] + (0.22 * math.sin(t * 21) if mood == "fear" else 0), look[1])
        if blink:
            ctx.move_to(d * 19 - 12, -1)
            ctx.curve_to(d * 19 - 5, 4, d * 19 + 5, 4, d * 19 + 12, -1)
            stroke(ctx, hexc("#1A0C0C"), 2.2)
        else:
            eye(ctx, d * 19, -2, d, hexc(p["iris"]), wide, lk, woman=woman)
        inner, outer = -17 - worry - up + frown, -17 + worry * 0.6 - up - frown * .3
        th = 4 if not woman else 2.2
        ctx.move_to(d * 6, inner + 2)
        ctx.curve_to(d * 13, inner - th, d * 25, outer - 6, d * 35, outer + 2)
        ctx.curve_to(d * 25, outer - 1, d * 14, inner + 2, d * 6, inner + 2 + th)
        ctx.close_path()
        rgba(ctx, mix(hair, (.3, .25, .25), .2))
        ctx.fill()
        if worry or frown:
            ctx.move_to(d * 3.5, -21)
            ctx.curve_to(d * 5, -17, d * 5, -13, d * 4, -10)
            stroke(ctx, dark, 1.4, 0.7)
    soft(ctx, 5, 10, 6, 18, dark, 0.45)
    soft(ctx, -2, 4, 3.4, 18, light, 0.8)
    soft(ctx, -1, 18, 6, 5, light, 0.6)
    for d in (-1, 1):
        ctx.move_to(d * 8, 17)
        ctx.curve_to(d * 10.5, 21, d * 8, 25, d * 3, 24)
        stroke(ctx, dark, 1.5)
    if p.get("beard"):
        bc = hexc(p["beard"])
        b1, b2 = mix(bc, (1, 1, 1), .25), mix(bc, (0, 0, 0), .45)
        form(ctx, [(-44, 2), (-42, 30), (-28, 56), (-10, 68 + jaw), (10, 68 + jaw), (28, 56), (42, 30), (44, 2), (34, 22), (19, 30), (12, 46), (0, 48),
                   (-12, 46), (-19, 30), (-34, 22)], b1, b2, (-40, 10), (40, 60), w=1)
        for k in range(-4, 5):
            ctx.move_to(k * 5, 51)
            ctx.curve_to(k * 5.2, 56, k * 4.6, 60, k * 4, 65)
            stroke(ctx, b2, 1, .6)
    op = max(0.0, mouth)
    if talk:
        op = 1.2 + 3.6 * abs(math.sin(t * 11)) * (0.5 + .5 * math.sin(t * 3.7))
    my, hw = 37, (12.5 if op < 3 else 10.8) - (1.5 if woman else 0)
    bend = 2.5 if worry else (-3.2 if mood == "smile" else (1.2 if frown else -.8))
    if op > 0.3:
        ctx.move_to(-hw, my + bend)
        ctx.curve_to(-5, my - 2, 5, my - 2, hw, my + bend)
        ctx.curve_to(6, my + op * 1.9, -6, my + op * 1.9, -hw, my + bend)
        rgba(ctx, hexc("#3A0E10"))
        ctx.fill()
        if op > 2.4:
            line(ctx, [(-6, my + 0.6), (6, my + 0.6)], hexc("#F4E8DC"), 2.2)
    l1, l2 = (hexc("#9A4038"), hexc("#C4605A")) if woman else (mix(base, hexc("#8A3A30"), .6), mix(base, hexc("#B05A48"), .55))
    for c, pts in ((l1, ((-hw - 1, bend), (-5, -4), (0, -2.6), (5, -4), (hw + 1, bend), (4, -0.2), (-4, -0.2))),
                   (l2, ((-hw, bend + .6), (-5, op * 1.4 + .6), (5, op * 1.4 + .6), (hw, bend + .6), (6, op * 1.5 + 4.6), (-6, op * 1.5 + 4.6)))):
        smooth(ctx, [(x, my + y) for x, y in pts], k=0.12)
        rgba(ctx, c)
        ctx.fill()
    if p.get("tache"):
        tc, f = hexc(p["tache"]), 1.35 if p.get("full") or p.get("beard") else 1.0
        for d in (-1, 1):
            form(ctx, [(0, my - 9.5 * f), (d * 8, my - 10.5 * f), (d * 17, my - 6), (d * 22, my - 1 + bend * .5), (d * 14, my - 2.5), (d * 6, my - 3.4), (0, my - 4)],
                 mix(tc, (1, 1, 1), .15), mix(tc, (0, 0, 0), .3), (0, my - 10), (0, my), w=.6, k=.14)
    if p.get("glasses"):
        for d in (-1, 1):
            rrect(ctx, d * 19 - 15, -13, 30, 23, 9)
            rgba(ctx, (1, .7, .35) if lit else (.8, .9, 1), .16)
            ctx.fill_preserve()
            stroke(ctx, hexc("#22202A"), 2.4)
            line(ctx, [(d * 19 - 8, 4), (d * 19 + 1, -9)], (1, 1, 1), 2.2, .5)
        line(ctx, [(-4, -4), (4, -4)], hexc("#22202A"), 2.4)
        for d in (-1, 1):
            line(ctx, [(d * 34, -5), (d * 48, -8)], hexc("#22202A"), 2.2)
        circle(ctx, 0, -23, 2.8, hexc("#B01E2E"))
    for k in range(5 if sweat else 0):
        q = (t * 0.42 + k * 0.23) % 1
        soft(ctx, (-36, 33, -29, 38, 20)[k], lerp(-24, 30, q), 2.3, 4.2, (0.94, 0.98, 1), sweat * math.sin(math.pi * q))
        soft(ctx, (-36, 33, -29, 38, 20)[k] - .6, lerp(-24, 30, q) - 1, .9, 1.6, (1, 1, 1), sweat * math.sin(math.pi * q))
    if tear > 0:
        for d, dl in ((-1, 0.0), (1, 0.22)):
            q = clamp((tear - dl) / 0.78)
            soft(ctx, d * 19, 4, 11, 3, (0.92, 0.97, 1), 0.8 * clamp(tear * 3))
            if q > 0:
                y1 = lerp(5, 40, q)
                line(ctx, [(d * 21, 6), (d * 24, lerp(6, y1, .6)), (d * 25, y1)], (0.88, 0.95, 1), 1.8, 0.65)
                circle(ctx, d * 25, y1, 2.8, (0.93, 0.97, 1), 0.95)
    hat(ctx, p, t)
    if lit:
        ctx.save()
        smooth(ctx, [(-50, -50), (-46, 0), (-40, 26), (-10, 58), (10, 58), (40, 26), (46, 0), (50, -50), (0, -90)], k=0.16)
        ctx.clip()
        soft(ctx, -20, -2, 66, 80, hexc(lit) if isinstance(lit, str) else lit, lit_a)
        ctx.restore()


def torso(ctx, p, t, medals=True, epaulettes=True):
    light, base, dark = p["cloth"]
    sh = 84 if p.get("woman") else 96
    wa = 54 if p.get("woman") else 66
    form(ctx, [(-26, -722), (-sh + 8, -706), (-sh - 8, -674), (-sh + 6, -600), (-wa - 4, -520), (-wa - 2, -440), (wa + 2, -440), (wa + 4, -520),
               (sh - 6, -600), (sh + 8, -674), (sh - 8, -706), (26, -722)], mix(base, light, .45), mix(base, dark, .6), (-80, -700), (80, -450), k=.13, w=1.8,
         blobs=[(-44, -660, 46, 34, light, .55), (34, -655, 36, 30, light, .3), (76, -560, 34, 130, dark, .7), (0, -600, 8, 140, dark, .35),
                (-60, -500, 12, 70, dark, .4), (-30, -470, 40, 14, dark, .35), (30, -480, 40, 12, dark, .35), (-20, -545, 30, 10, light, .3)])
    line(ctx, [(0, -700), (0, -446)], dark, 2.4, .7)
    for k in range(5):
        circle(ctx, 0, -672 + 46 * k, 4.2, mix(dark, (0, 0, 0), .3))
        circle(ctx, -.8, -673 + 46 * k, 3, GOLD if p.get("rank") else light)
    for d in (-1, 1):
        form(ctx, [(d * 2, -700), (d * 26, -730), (d * 44, -716), (d * 34, -682), (d * 14, -668)], mix(base, light, .65 if d < 0 else .35), mix(base, dark, .4),
             (d * 8, -726), (d * 40, -676), k=.07, w=1.3)
        if not p.get("woman"):
            form(ctx, [(d * 22, -640), (d * 66, -640), (d * 66, -586), (d * 44, -578), (d * 22, -586)], mix(base, light, .3), mix(base, dark, .35),
                 (d * 22, -640), (d * 66, -580), k=.03, w=1.3)
            form(ctx, [(d * 20, -644), (d * 68, -644), (d * 67, -626), (d * 44, -618), (d * 21, -626)], mix(base, light, .5), mix(base, dark, .25),
                 (d * 22, -644), (d * 66, -618), k=.03, w=1.3)
            circle(ctx, d * 44, -626, 3, GOLD if p.get("rank") else dark)
            if p.get("rank") and epaulettes:
                form(ctx, [(d * 38, -716), (d * 90, -708), (d * 96, -690), (d * 44, -698)], mix(base, light, .4), mix(base, dark, .3),
                     (d * 40, -714), (d * 94, -690), k=.05, w=1.2)
                for j in range(3):
                    star(ctx, d * (54 + 14 * j), -705 + 2.4 * j, 5.5, GOLD_L)
                form(ctx, [(d * 22, -716), (d * 34, -710), (d * 30, -690), (d * 20, -698)], hexc("#D83A40"), hexc("#7A1016"), (d * 20, -716), (d * 34, -690), k=.05, w=1)
    if p.get("camo"):
        ctx.save()
        smooth(ctx, [(-26, -722), (-sh + 8, -706), (-sh - 8, -674), (-sh + 6, -600), (-wa - 4, -520), (-wa - 2, -440), (wa + 2, -440), (wa + 4, -520),
                     (sh - 6, -600), (sh + 8, -674), (sh - 8, -706), (26, -722)], k=.13)
        ctx.clip()
        camo(ctx, -110, -724, 110, -440, 5, 110)
        soft(ctx, 80, -560, 40, 150, dark, .6)
        ctx.restore()
    if medals:
        cols = ("#C8323E", "#2E6AB8", "#E8B030", "#2E8A4E", "#E8E2D4", "#7A3E9A")
        for k in range(p.get("medals", 0) * 2):
            x, y = 26 + 13 * (k % 3), -664 + 8 * (k // 3)
            ctx.rectangle(x, y, 12, 7)
            rgba(ctx, hexc(cols[k % 6]))
            ctx.fill_preserve()
            stroke(ctx, (0, 0, 0), .7, .5)
    if not p.get("woman"):
        form(ctx, [(-wa - 4, -462), (wa + 4, -462), (wa + 4, -432), (-wa - 4, -432)], hexc("#7A5A34"), hexc("#2E1E10"), (-60, -462), (60, -432), k=.02, w=1.3)
        rrect(ctx, -16, -465, 32, 36, 4)
        rgba(ctx, GOLD)
        ctx.fill_preserve()
        stroke(ctx, GOLD_D, 2)
        line(ctx, [(-10, -454), (-10, -440)], GOLD_L, 3)


def sleeve(ctx, p, sh, el, wr, kind="relaxed", side=1, hs=1.0):
    """Arm in a full sleeve with a cuff and a bare hand."""
    cl = p["cloth"]
    ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
    if kind:
        hand(ctx, wr[0], wr[1], ang, p.get("glove", p["skin"]), kind, hs, side)
    cx, cy = lerp(el[0], wr[0], .92), lerp(el[1], wr[1], .92)
    P = [sh, (lerp(sh[0], el[0], .4), lerp(sh[1], el[1], .4))]
    a, b = (lerp(sh[0], el[0], .72), lerp(sh[1], el[1], .72)), (lerp(el[0], cx, .28), lerp(el[1], cy, .28))
    for j in range(5):                                                        # rounded elbow
        u = j / 4
        P.append(tuple((1 - u) ** 2 * a[n] + 2 * u * (1 - u) * el[n] + u * u * b[n] for n in (0, 1)))
    P.append((cx, cy))
    tube(ctx, P, [27, 27, 25, 24.5, 24, 23, 22, 17], cl)
    if p.get("camo"):
        for i in range(len(P) - 1):
            for j in range(4):
                u, v = rnd(j, i + 7), (rnd(j, i + 9) - .5) * 26
                x, y = lerp(P[i][0], P[i + 1][0], u), lerp(P[i][1], P[i + 1][1], u)
                a = math.atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0]) + math.pi / 2
                x, y = x + v * math.cos(a), y + v * math.sin(a)
                for q in range(3):
                    ctx.rectangle(x - 7 + 5 * q, y - 4 + 4 * (q % 2), 9, 5)
                rgba(ctx, CAMO_BITS[(i + j) % 4], .62)
                ctx.fill()
    nx, ny = math.cos(ang), math.sin(ang)
    line(ctx, [(cx - nx * 17, cy - ny * 17), (cx + nx * 17, cy + ny * 17)], cl[2], 3, .8)
    for q in (.35, .7):                                                       # creases at the elbow
        x, y = lerp(sh[0], el[0], q), lerp(sh[1], el[1], q)
        ctx.move_to(x - 16, y - 4)
        ctx.curve_to(x - 4, y + 5, x + 6, y + 5, x + 15, y - 3)
        stroke(ctx, cl[2], 1.8, .5)


def legs(ctx, p, walk=0.0):
    light, base, dark = p["cloth"] if not p.get("woman") else (hexc("#5A6A8A"), hexc("#34425E"), hexc("#161E30"))
    if p["hat"] == "peaked" and p["cloth"] is NAVY:
        light, base, dark = NAVY
    for d in (1, -1):
        st = walk * d
        ft = -18 * max(0, st)
        x = d * 36 + 6 * st
        form(ctx, [(d * -4, -446), (d * 68, -446), (x + d * 34, -240), (x + d * 25, -70 + ft), (x - d * 22, -70 + ft), (x - d * 26, -240)],
             mix(base, light, .4 if d < 0 else .1), mix(base, dark, .6), (x - 34, 0), (x + 36, 0), k=.10, w=1.6,
             blobs=[(x - 8, -300, 12, 130, light, .35), (d * 6, -320, 16, 150, dark, .6), (x, -230, 34, 12, dark, .4), (x, -110 + ft, 30, 10, dark, .4)])
        if p.get("camo"):
            ctx.save()
            smooth(ctx, [(d * -4, -446), (d * 68, -446), (x + d * 34, -240), (x + d * 25, -70 + ft), (x - d * 22, -70 + ft), (x - d * 26, -240)], k=.10)
            ctx.clip()
            camo(ctx, x - 50, -446, x + 50, -70, 11 + d, 60)
            ctx.restore()
        form(ctx, [(x - 24, -78 + ft), (x + 24, -78 + ft), (x + 26, -30 + ft), (x + 30 + d * 6, -2 + ft), (x - 30 + d * 6, -2 + ft), (x - 26, -30 + ft)],
             hexc("#4A3A30"), hexc("#0E0A08"), (x - 24, -70 + ft), (x + 30, ft), k=.10, w=1.6, blobs=[(x - 8, -24 + ft, 12, 9, (1, 1, 1), .4)])


def rifle(ctx, x, y, ang, s=1.0):
    """Wood-and-steel self-loading rifle, muzzle along +x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-190, -6), (-186, 26), (-120, 12), (-60, 10), (-60, -12), (-120, -12)], hexc("#B0743C"), hexc("#4A2810"), (0, -12), (0, 26), k=.06, w=1.6)
    form(ctx, [(-66, -16), (40, -16), (40, 8), (-66, 8)], hexc("#5A6068"), hexc("#14161A"), (0, -16), (0, 8), k=.03, w=1.6)
    form(ctx, [(-30, 6), (2, 6), (12, 52), (-16, 54)], hexc("#4A5058"), hexc("#101216"), (-30, 0), (12, 0), k=.04, w=1.5)
    form(ctx, [(38, -10), (150, -8), (150, 6), (38, 8)], hexc("#A86A34"), hexc("#4A2810"), (0, -10), (0, 8), k=.04, w=1.4)
    line(ctx, [(40, -13), (240, -11)], hexc("#24282E"), 6)
    line(ctx, [(40, -14.5), (238, -12.5)], hexc("#8A929C"), 1.6)
    line(ctx, [(222, -12), (222, -24)], hexc("#24282E"), 4)
    ctx.restore()


def paper(ctx, x, y, ang, s=1.0, sign=0.0):
    """The typed document; sign 0..1 draws the signature."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    soft(ctx, 6, 8, 84, 110, (0, 0, 0), .4)
    form(ctx, [(-66, -90), (66, -92), (68, 90), (-64, 92)], hexc("#FFF9E8"), hexc("#D8C8A0"), (-60, -90), (70, 90), k=.02, w=1.4)
    for k in range(9):
        w = 96 if k else 60
        line(ctx, [(-w / 2, -70 + 13 * k + (4 if k else 0)), (w / 2 - (24 if k == 8 else 0), -70 + 13 * k + (4 if k else 0))], hexc("#3A342C"), 3 if k else 5, .75)
    for d in (-1, 1):
        line(ctx, [(d * 34 - 22, 76), (d * 34 + 22, 76)], hexc("#3A342C"), 1.6, .7)
    if sign > 0:
        n = int(24 * clamp(sign))
        pts = [(14 + 1.8 * j, 68 + 8 * math.sin(j * 1.5) * (1 - j / 40)) for j in range(n + 1)]
        if len(pts) > 1:
            line(ctx, pts, hexc("#1A2A8A"), 3)
    ctx.restore()


def person(ctx, x, y, s, t, who, pose="stand", mood="calm", flip=False, walk=False, a=1.0, shiver=0.0, full=True, epaulettes=True, skip=0, arms=None, front=None,
           **fk):
    """pose: stand | attention | salute | show (holds the paper high) | guard (rifle across) | behind (hands back) | cheer | point | none.
    arms / front: own drawing in rig units, after the body / after the face (use with pose="none")."""
    p = WHO[who]
    ctx.save()
    br = 2.2 * math.sin(t * 1.9 + len(who))
    ctx.translate(x + shiver * 3 * math.sin(t * 43), y)
    ctx.scale(-s if flip else s, s)
    if a < 1:
        ctx.push_group()
    if full:
        legs(ctx, p, math.sin(t * 7.5) if walk else 0.0)
    ctx.translate(0, br + (3 * abs(math.sin(t * 7.5)) if walk else 0))
    ls, rs = (-88, -676), (88, -676)
    sw = 34 * math.sin(t * 7.5) if walk else 0
    if pose == "behind":
        sleeve(ctx, p, ls, (-122, -560), (-60, -470), None)
        sleeve(ctx, p, rs, (122, -560), (60, -470), None)
    if pose == "stand":
        if skip != -1:                                                        # skip = the side whose arm the scene draws itself
            sleeve(ctx, p, ls, (-118, -560), (-108 - sw * .5, -446), "relaxed", 1)
        if skip != 1:
            sleeve(ctx, p, rs, (118, -560), (108 - sw * .5, -446), "relaxed", -1)
    elif pose == "attention":
        sleeve(ctx, p, ls, (-110, -556), (-96, -440), "fist", 1)
        sleeve(ctx, p, rs, (110, -556), (96, -440), "fist", -1)
    elif pose == "salute":
        sleeve(ctx, p, ls, (-110, -556), (-96, -440), "fist", 1)
        sleeve(ctx, p, rs, (170, -650), (78, -776), "relaxed", 1, 1.05)
    elif pose == "show":
        sleeve(ctx, p, ls, (-118, -560), (-106, -446), "fist", 1)
        paper(ctx, 172, -868, 0.06 + .02 * math.sin(t * 5), 1.05)
        sleeve(ctx, p, rs, (160, -620), (168, -762), "fist", 1, 1.05)
    elif pose == "point":
        sleeve(ctx, p, ls, (-118, -560), (-106, -446), "fist", 1)
        sleeve(ctx, p, rs, (150, -620), (206, -690), "relaxed", 1, 1.05)
    elif pose == "cheer":
        w = 10 * math.sin(t * 8)
        sleeve(ctx, p, ls, (-140, -744), (-128 + w, -872), "fist", 1)
        sleeve(ctx, p, rs, (140, -744), (128 + w, -872), "fist", -1)
    torso(ctx, p, t, epaulettes=epaulettes)
    if p.get("woman"):
        line(ctx, [(-8, -690), (0, -600), (8, -690)], hexc("#2E6AB8"), 4)
        rrect(ctx, -15, -602, 30, 40, 4)
        rgba(ctx, (1, 1, 1))
        ctx.fill_preserve()
        stroke(ctx, hexc("#2E6AB8"), 3)
    if pose == "guard":
        rifle(ctx, 4, -560, -0.62, 0.95)
        sleeve(ctx, p, ls, (-128, -560), (-58, -512), "fist", -1)
        sleeve(ctx, p, rs, (124, -570), (70, -616), "fist", 1)
    if arms:
        arms()
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    face(ctx, t, who, mood, **fk)
    ctx.restore()
    if front:
        front()
    if a < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    ctx.restore()


def contact(ctx, x, y, rx=95, a=.5):
    soft(ctx, x, y, rx, rx * .2, (0, 0, 0), a)


def crowd(ctx, y, n, h, col, t=0.0, seed=0, arms=0.0, helmets=False, rim=None):
    """A dense far crowd in silhouette; arms 0..1 raises waving hands."""
    for k in range(n):
        x = -60 + (W + 120) * (k + .5 * rnd(k, seed)) / n
        hh = h * (.85 + .3 * rnd(k, seed + 1))
        yy = y - (arms * 5 * abs(math.sin(t * 6 + k)))
        for c, dx in (((rim, -2.5), (col, 0)) if rim else ((col, 0),)):
            rgba(ctx, c)
            ctx.move_to(x - h * .30 + dx, yy + 6)
            ctx.curve_to(x - h * .30 + dx, yy - hh * .64, x - h * .12 + dx, yy - hh * .66, x + dx, yy - hh * .66)
            ctx.curve_to(x + h * .12 + dx, yy - hh * .66, x + h * .30 + dx, yy - hh * .64, x + h * .30 + dx, yy + 6)
            ctx.fill()
            circle(ctx, x + dx, yy - hh * .82, h * .125, c)
            if helmets:
                ctx.move_to(x - h * .19 + dx, yy - hh * .83)
                ctx.curve_to(x - h * .17 + dx, yy - hh * 1.06, x + h * .17 + dx, yy - hh * 1.06, x + h * .19 + dx, yy - hh * .83)
                ctx.close_path()
                ctx.fill()
                if k % 2:
                    line(ctx, [(x + h * .2 + dx, yy - hh * .2), (x + h * .28 + dx, yy - hh * 1.25)], c, max(1.6, h * .04))
            elif rnd(k, seed + 5) < arms:
                w = h * .06 * math.sin(t * 7 + k)
                d = 1 if k % 2 else -1
                line(ctx, [(x + d * h * .22 + dx, yy - hh * .55), (x + d * h * .30 + dx, yy - hh * .9), (x + d * h * .26 + w + dx, yy - hh * 1.25)], c, h * .09)


def cloud(ctx, x, y, s, lit, shade, seed=0):
    for c, dx0, dy0, k0, a in ((shade, 6, 10, 1.0, 0.70), (lit, -8, -8, 0.66, 0.50)):
        for k in range(13):
            u = k / 12
            h = math.sin(math.pi * u) ** 0.7 * (0.55 + 0.6 * rnd(k, seed))
            r = (26 + 46 * h) * s * k0
            soft(ctx, x + (u - .5) * 400 * s + dx0 * s, y - 44 * h * s + dy0 * s, r * 1.5, r, c, a)
    soft(ctx, x, y + 24 * s, 260 * s, 16 * s, shade, 0.6)


def flag(ctx, x, y, t, kind="india", s=1.0, h=360):
    """Waving cloth on a pole with its foot at (x, y). kind: india | bangla (the 1971 flag with the golden map)."""
    line(ctx, [(x + 2, y), (x + 2, y - h * s)], hexc("#3A3026"), 11 * s)
    line(ctx, [(x, y), (x, y - h * s)], hexc("#D8D0C0"), 6 * s)
    circle(ctx, x, y - h * s, 9 * s, GOLD)
    w, fh, top, n = 210 * s, 138 * s, y - h * s + 10 * s, 110

    def wav(u):
        return 13 * s * math.sin(t * 4 - u * 7) * (0.25 + u)
    for i in range(n):
        u = i / n
        sh = .5 + .5 * math.cos(t * 4 - u * 7)
        yy = top + wav(u)
        stripes = ((0, 1 / 3, "#FF8F1F"), (1 / 3, 1 / 3, "#FFFFFF"), (2 / 3, 1 / 3, "#128A2E")) if kind == "india" else ((0, 1, "#0B6B45"),)
        for a0, a1, c in stripes:
            ctx.rectangle(x + w * u, yy + fh * a0, w / n + 1.2, fh * a1 + .8)
            rgba(ctx, mix(hexc(c), (0, 0, 0), .30 * sh))
            ctx.fill()
    cx, cy = x + w * .5, top + fh / 2 + wav(.5)
    if kind == "india":
        ctx.new_sub_path()
        ctx.arc(cx, cy, 18 * s, 0, math.tau)
        stroke(ctx, hexc("#12308A"), 2.6 * s)
        for k in range(24):
            an = k * math.tau / 24
            line(ctx, [(cx, cy), (cx + 17 * s * math.cos(an), cy + 17 * s * math.sin(an))], hexc("#12308A"), 1.1 * s)
    else:
        circle(ctx, cx, cy, 42 * s, hexc("#E0303A"))
        smooth(ctx, [(cx + dx * s, cy + dy * s) for dx, dy in ((-14, -26), (-2, -18), (12, -14), (18, -2), (10, 6), (16, 24), (6, 14), (-6, 22), (-12, 8), (-18, -6))], k=.12)
        rgba(ctx, hexc("#FFC92E"))
        ctx.fill()


def sparks(ctx, t, n, c, y0=1300, y1=200, seed=0, a=1.0, r=1.0):
    for i in range(n):
        q = (t * (0.18 + 0.2 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        circle(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q), r * (2 + 3.5 * rnd(i, seed + 3)), c, a * math.sin(math.pi * q))


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(SPAN[0], -200, SPAN[1] - SPAN[0], H + 400)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


def dust(ctx, t, y, c, a=.3, n=8, r=230):
    for k in range(n):
        x = (k * (W + 400) / n + t * (14 + 10 * rnd(k, 2))) % (W + 400) - 200
        soft(ctx, x, y + 14 * math.sin(t * .7 + k), r, r * .34, c, a)
