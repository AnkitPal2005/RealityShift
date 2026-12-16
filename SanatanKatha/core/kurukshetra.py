"""Kurukshetra as a full-frame painted battlefield: lit clouds, far armies, and a ground with stones, cracks, broken
wheels, shields and arrows that runs down to the bottom edge (use with FULL_BLEED = True in the katha module)."""

import math

import cairo

from core.engine import W, H, circle, glow, hexc, line, rgba, rnd
from core.murti import form, mix, soft, stroke

_CACHE = {}


def cached(key, draw):
    """Heavy static art is drawn once (with a 100 px margin) and reused in every frame."""
    if key not in _CACHE:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 200, H + 200)
        c = cairo.Context(sf)
        c.translate(100, 100)
        draw(c)
        _CACHE[key] = sf
    return _CACHE[key]


def stamp(ctx, sf, a=1.0):
    ctx.set_source_surface(sf, -100, -100)
    ctx.paint_with_alpha(a)


def vgrad(ctx, stops):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.paint()


def cloud(ctx, x, y, s, lit, shade, seed=0):
    """Flat-bottomed cumulus: shaded puffs below, sunlit caps above."""
    for c, dx0, dy0, k0, a in ((shade, 6, 10, 1.0, 0.70), (lit, -8, -8, 0.66, 0.50)):
        for k in range(13):
            u = k / 12
            h = math.sin(math.pi * u) ** 0.7 * (0.55 + 0.6 * rnd(k, seed))
            r = (26 + 46 * h) * s * k0
            soft(ctx, x + (u - .5) * 400 * s + dx0 * s, y - 44 * h * s + dy0 * s, r * 1.5, r, c, a)
    soft(ctx, x, y + 24 * s, 260 * s, 16 * s, shade, 0.6)


def wheel(ctx, x, y, r, ang=0.3, sq=0.42):
    """Broken chariot wheel lying on the ground."""
    ctx.save()
    ctx.translate(x, y)
    soft(ctx, 10, 12 * sq, r * 1.25, r * sq * 1.2, (0, 0, 0), 0.6)
    ctx.scale(1, sq)
    ctx.rotate(ang)
    for k in range(10):
        if k != 3:
            an = k * math.tau / 10
            for w, c in ((r * .11, hexc("#2A140A")), (r * .075, hexc("#A8703A"))):
                line(ctx, [(0, 0), (r * .9 * math.cos(an), r * .9 * math.sin(an))], c, w)
    for w, c in ((r * .22, hexc("#2A140A")), (r * .16, hexc("#8A5628")), (r * .05, hexc("#D8A05A"))):
        ctx.new_sub_path()
        ctx.arc(0, 0, r * .92, 0.45, math.tau - 0.15)
        stroke(ctx, c, w)
    circle(ctx, 0, 0, r * .2, hexc("#6A4020"))
    circle(ctx, -r * .03, -r * .04, r * .12, hexc("#D8A04A"))
    ctx.restore()


def stuck_arrow(ctx, x, y, ln, ang, w=4):
    c, s = math.sin(ang), -math.cos(ang)
    soft(ctx, x + 8, y + 3, 24, 6, (0, 0, 0), 0.5)
    x1, y1 = x + ln * c, y + ln * s
    line(ctx, [(x, y), (x1, y1)], hexc("#2A160C"), w + 2)
    line(ctx, [(x - 1, y), (x1 - 1, y1)], hexc("#C89860"), w * .6)
    for d in (-1, 1):                                                         # fletching
        px, py = -s * 11 * d, c * 11 * d
        ctx.move_to(x1 - c * 4, y1 - s * 4)
        ctx.line_to(x1 + px, y1 + py)
        ctx.line_to(x1 + px - c * 32, y1 + py - s * 32)
        ctx.line_to(x1 - c * 42, y1 - s * 42)
        ctx.close_path()
        rgba(ctx, hexc("#E8DCC8") if d < 0 else hexc("#B03A2E"))
        ctx.fill()


def shield_prop(ctx, x, y, r, rot=0.2):
    ctx.save()
    ctx.translate(x, y)
    soft(ctx, 8, 14, r * 1.25, r * .6, (0, 0, 0), 0.6)
    ctx.rotate(rot)
    ctx.scale(1, 0.55)
    g = cairo.RadialGradient(-r * .4, -r * .4, 2, 0, 0, r)
    for at, c in ((0, "#FFE7A8"), (0.5, "#B8782A"), (1, "#4A2A0C")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.new_sub_path()
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill_preserve()
    stroke(ctx, hexc("#2A1608"), 4)
    for rr in (.78, .4):
        ctx.new_sub_path()
        ctx.arc(0, 0, r * rr, 0, math.tau)
        stroke(ctx, hexc("#F2C860"), 3, 0.8)
    for k in range(8):
        an = k * math.tau / 8
        circle(ctx, r * .6 * math.cos(an), r * .6 * math.sin(an), r * .06, hexc("#FFE7A8"))
    circle(ctx, 0, 0, r * .16, hexc("#FFE7A8"))
    ctx.restore()


def rock(ctx, x, y, r, seed, lit, base):
    pts = [(x + r * (0.8 + .35 * rnd(seed, j)) * math.cos(j * math.tau / 7),
            y + r * .62 * (0.8 + .35 * rnd(seed, j + 9)) * math.sin(j * math.tau / 7)) for j in range(7)]
    soft(ctx, x + r * .3, y + r * .5, r * 1.5, r * .5, (0, 0, 0), 0.55)
    form(ctx, pts, lit, mix(base, (0, 0, 0), 0.5), (x - r * .6, y - r * .6), (x + r * .6, y + r * .6), k=0.08, w=1.2)


def war_ground(c, lit, mid, dark, y0=1094, seed=1, props=True):
    g = cairo.LinearGradient(0, y0, 0, H + 60)
    g.add_color_stop_rgb(0, *lit[:3])
    g.add_color_stop_rgb(0.30, *mid[:3])
    g.add_color_stop_rgb(1, *dark[:3])
    c.move_to(-200, y0)
    for x in range(-200, W + 201, 40):
        c.line_to(x, y0 - 8 * math.sin(x * .013 + seed) - 4 * math.sin(x * .05))
    c.line_to(W + 200, H + 200)
    c.line_to(-200, H + 200)
    c.close_path()
    c.set_source(g)
    c.fill()
    for k in range(60):                                                       # uneven earth, bigger towards the viewer
        u = rnd(k, seed + 3)
        soft(c, rnd(k, seed + 4) * W, y0 + 30 + (H - y0) * u, 60 + 200 * u, 8 + 26 * u, lit if k % 2 else dark, 0.30)
    for k in range(11):                                                       # cracks
        pts = [(rnd(k, seed + 5) * W, y0 + 60 + (H - y0 - 60) * rnd(k, seed + 6))]
        for j in range(5):
            pts.append((pts[-1][0] + 16 + 34 * rnd(k, j + 20), pts[-1][1] + 22 * (rnd(k, j + 30) - .5)))
        line(c, pts, mix(dark, (0, 0, 0), .5), 3, 0.7)
        line(c, [(px, py + 3) for px, py in pts], lit, 1.4, 0.35)
    for k in range(46):
        u = rnd(k, seed + 7) ** 0.8
        rock(c, rnd(k, seed + 8) * (W + 80) - 40, y0 + 20 + (H - y0) * u, 5 + 24 * u * rnd(k, seed + 9), k + seed * 50, mix(lit, (1, 1, 1), .25), mid)
    for k in range(30):
        u = rnd(k, seed + 11)
        x, y, h = rnd(k, seed + 12) * W, y0 + 24 + (H - y0) * u, 14 + 34 * u
        for j in range(5):
            line(c, [(x + 4 * j, y), (x + 4 * j + (j - 2) * h * .22, y - h * (.7 + .3 * rnd(j, k)))], mix(dark, hexc("#8A7A3A"), .55), 2.2, 0.9)
    if props:
        wheel(c, 880, 1500, 150, 0.5)
        shield_prop(c, 215, 1430, 92, -0.25)
        wheel(c, 130, 1770, 120, 1.9, 0.36)
        shield_prop(c, 760, 1800, 80, 0.3)
        for x, y, ln, an in ((90, 1300, 120, .35), (330, 1560, 170, -.3), (420, 1540, 150, .12), (1000, 1340, 130, -.42), (640, 1640, 190, .28),
                             (985, 1690, 190, -.2), (520, 1800, 210, -.38), (40, 1590, 160, .2), (700, 1420, 130, .45)):
            stuck_arrow(c, x, y, ln, an, 4 + 2 * (y - 1300) / 500)


def army(c, y, n, h, col, seed=0):
    """A dense far army in silhouette: helmets, shoulders, spears."""
    for k in range(n):
        x = -60 + (W + 120) * (k + .5 * rnd(k, seed)) / n
        hh = h * (.85 + .3 * rnd(k, seed + 1))
        rgba(c, col)
        c.move_to(x - h * .30, y + 4)
        c.curve_to(x - h * .30, y - hh * .62, x - h * .12, y - hh * .66, x, y - hh * .66)
        c.curve_to(x + h * .12, y - hh * .66, x + h * .30, y - hh * .62, x + h * .30, y + 4)
        c.fill()
        circle(c, x, y - hh * .82, h * .13, col)
        c.move_to(x - h * .10, y - hh * .88)
        c.line_to(x, y - hh * 1.10)
        c.line_to(x + h * .10, y - hh * .88)
        c.fill()
        if k % 2:
            ln = h * (1.5 + .6 * rnd(k, seed + 2))
            line(c, [(x + h * .22, y), (x + h * .28, y - ln)], col, max(1.6, h * .035))
            c.move_to(x + h * .22, y - ln)
            c.line_to(x + h * .28, y - ln - h * .24)
            c.line_to(x + h * .35, y - ln)
            c.fill()


def banners(ctx, t, y, n, h, cols, pole, seed=0):
    for k in range(n):
        x = 20 + (W - 10) * (k + .6 * rnd(k, seed)) / n
        hh = h * (.8 + .5 * rnd(k, seed + 1))
        line(ctx, [(x, y), (x, y - hh)], pole, 4)
        ctx.move_to(x, y - hh)
        for j in range(1, 7):
            ctx.line_to(x + j * h * .085, y - hh + j * h * .02 + 5 * math.sin(t * 5 + k + j * .9))
        ctx.line_to(x, y - hh + h * .26)
        ctx.close_path()
        rgba(ctx, cols[k % len(cols)], .95)
        ctx.fill()


def dust(ctx, t, y, c, a=.3, n=8, r=230):
    for k in range(n):
        x = (k * (W + 400) / n + t * (14 + 10 * rnd(k, 2))) % (W + 400) - 200
        soft(ctx, x, y + 14 * math.sin(t * .7 + k), r, r * .34, c, a)


SKY = {
    "dusk": ((0, "#1E1640"), (.22, "#6A2C58"), (.42, "#D8603A"), (.56, "#FFB45A"), (.62, "#B85A34"), (1, "#1A0A0C")),
    "gold": ((0, "#4A1C0E"), (.25, "#A84A16"), (.45, "#F29A2A"), (.57, "#FFDC82"), (.64, "#C86A22"), (1, "#240E06")),
    "night": ((0, "#0A1030"), (.25, "#1C2C66"), (.45, "#4A5AA0"), (.57, "#A8A0D0"), (.64, "#4A4A80"), (1, "#0A0A1E")),
}
TINT = {   # far army, near army, ground lit / mid / dark, cloud light / shade
    "dusk": ("#7A3A4A", "#34162A", "#A85C38", "#5A2C20", "#160A0C", "#FFC07A", "#6A2C50"),
    "gold": ("#B8662A", "#5A260E", "#DC8E3C", "#7A3E18", "#221006", "#FFF0B0", "#A8501A"),
    "night": ("#4A5490", "#1C2248", "#7078AC", "#343A68", "#0C0E22", "#D8DCF8", "#2A3870"),
}


def kurukshetra(ctx, t, mood="dusk", sun=True, flags=True):
    """mood: dusk | gold (lit by the cosmic form) | night (moonlit, gentle)."""
    far, near, lit, mid, dark, cl, cs = (hexc(x) for x in TINT[mood])
    night = mood == "night"

    def base(c):
        vgrad(c, SKY[mood])
        if night:
            for k in range(90):
                circle(c, rnd(k, 1) * W, rnd(k, 2) * 860, 1 + 2.2 * rnd(k, 3), (1, 1, .94), .35 + .6 * rnd(k, 4))
        if sun:
            sx, sy, r = (800, 400, 74) if night else (540, 800, 120)
            glow(c, sx, sy, 420 if night else 620, hexc("#DCE4FF") if night else hexc("#FFE6A0"), .7)
            circle(c, sx, sy, r, hexc("#F6F4E8") if night else hexc("#FFF6D0"))
            if night:
                for mx, my, mr in ((-20, -14, 14), (18, 16, 20), (22, -24, 9)):
                    soft(c, sx + mx, sy + my, mr, mr, hexc("#B8B4C8"), .6)
        for k, (x, y, s) in enumerate(((170, 330, 1.1), (900, 250, 1.3), (520, 480, .9), (90, 620, .8), (1010, 600, .9))):
            cloud(c, x, y, s, cl, cs, k)
        for col, y0, amp, f in ((mix(far, cl, .35), 960, 60, .006), (far, 1020, 40, .010)):
            c.move_to(-200, y0)
            for x in range(-200, W + 201, 30):
                c.line_to(x, y0 - amp * math.sin(x * f + y0) - 10 * math.sin(x * .04))
            c.line_to(W + 200, H)
            c.line_to(-200, H)
            c.close_path()
            rgba(c, col)
            c.fill()
        army(c, 1066, 64, 34, mix(far, near, .45), 1)
        soft(c, 540, 1060, 760, 46, cl, .55)
        army(c, 1100, 34, 62, near, 5)
        war_ground(c, lit, mid, dark)

    stamp(ctx, cached(("kuru", mood, sun), base))
    if flags:
        cols = ("#8A6AB0", "#5A6AC0", "#B08AA0") if night else ("#FF9A2E", "#D8323E", "#F2C23A")
        banners(ctx, t, 1092, 9, 150, [hexc(x) for x in cols], near)
    dust(ctx, t, 1110, cl, .22)
