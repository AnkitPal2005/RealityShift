"""Painted high Himalaya for Reality Shift: layered snow peaks, a glacier, falling snow and the Cheetah light helicopter."""

import math

import cairo

from core import figures as fg
from core.engine import H, W, circle, glow, hexc, lerp, line, rgba, rnd
from core.figures import form, mix, soft, stroke, tube, vgrad

MOODS = {   # sky, sun, sun colour, peak lit / shade (far, near), snow lit / shade, haze
    "dawn": (((0, "#1C2A5E"), (.18, "#5A5A9A"), (.34, "#E88A8A"), (.47, "#FFD29A"), (1, "#FFE8C0")), (250, 620), "#FFE8B0",
             (("#F4B8B0", "#7A78AA"), ("#FFDCC0", "#4A5A92")), ("#FFF2E6", "#CBCBE6", "#7484B8"), "#FFD0B0"),
    "day": (((0, "#134A92"), (.22, "#3E86C8"), (.42, "#A8D8F0"), (1, "#E8F6FC")), (840, 330), "#FFFFFF",
            (("#DCECF6", "#7CA0C8"), ("#FFFFFF", "#4676AC")), ("#FFFFFF", "#D6E6F4", "#86A8CC"), "#E4F4FF"),
    "storm": (((0, "#1E2A3E"), (.25, "#4A5E78"), (.45, "#90A6BA"), (1, "#C0D0DC")), (540, 420), "#DCE8F0",
              (("#A8B8C8", "#5E7288"), ("#D0DCE6", "#42566E")), ("#EEF3F8", "#BCCAD8", "#6E8298"), "#C8D6E2"),
}


def ridge(c, y, hgt, lit, shade, seed, n=7, haze=None, rock="#4A4E62"):
    """A row of sharp snow peaks: lit left faces, shaded right faces, rock showing through."""
    step = (W + 360) / n
    for k in range(n + 1):
        px = -180 + step * (k + .5 * rnd(k, seed))
        h = hgt * (.6 + .6 * rnd(k, seed + 1))
        w = step * (.85 + .4 * rnd(k, seed + 2))
        top = (px, y - h)
        L, R = [(px - w, y + 30)], [(px + w, y + 30)]
        for j in range(1, 6):                                   # jagged outline
            u = j / 6
            L.append((lerp(px - w, px, u) + 16 * (rnd(j, seed + k) - .5), lerp(y + 30, y - h, u ** 1.15) + 22 * (rnd(j, seed + k + 3) - .5)))
            R.append((lerp(px + w, px, u) + 16 * (rnd(j, seed + k + 5) - .5), lerp(y + 30, y - h, u ** 1.15) + 22 * (rnd(j, seed + k + 6) - .5)))
        mid = [(px + 10, y - h * .75), (px - 22, y - h * .5), (px + 26, y - h * .28), (px - 6, y + 30)]
        for pts, a, b in ((L + [top] + mid, lit, mix(lit, shade, .45)), (R + [top] + mid, mix(lit, shade, .7), shade)):
            c.move_to(*pts[0])
            for p in pts[1:]:
                c.line_to(*p)
            c.close_path()
            g = cairo.LinearGradient(0, y - h, 0, y + 30)
            g.add_color_stop_rgb(0, *a)
            g.add_color_stop_rgb(1, *b)
            c.set_source(g)
            c.fill()
        for j in range(16):                                     # rock ribs
            u = .18 + .75 * rnd(j, seed + k + 9)
            d = (rnd(j, seed + k + 10) - .5) * 1.5 * u
            x0, y0 = px + w * d, y - h * (1 - u)
            ln = h * .10 * (1 + rnd(j, k))
            c.move_to(x0, y0)
            c.line_to(x0 + ln * (.30 if d > 0 else -.42), y0 + ln)
            c.line_to(x0 + ln * (.05 if d > 0 else -.10), y0 + ln * .8)
            c.close_path()
            rgba(c, mix(hexc(rock), shade, .4), .55)
            c.fill()
    if haze:
        soft(c, W / 2, y + 20, 900, hgt * .34, haze, .75)


def snowfield(c, y0, lit, mid, dark, seed=1):
    g = cairo.LinearGradient(0, y0, 0, H + 40)
    for at, col in ((0, lit), (.35, mid), (1, dark)):
        g.add_color_stop_rgb(at, *hexc(col))
    c.move_to(-200, y0 + 20)
    c.curve_to(150, y0 - 34, 420, y0 + 40, 640, y0 + 6)
    c.curve_to(860, y0 - 26, 1060, y0 + 22, W + 200, y0 - 10)
    c.line_to(W + 200, H + 200)
    c.line_to(-200, H + 200)
    c.close_path()
    c.set_source(g)
    c.fill()
    for k in range(15):                                        # rolling drifts: shaded hollow below a bright crest
        u = (k + .6 * rnd(k, seed + 3)) / 15
        x, y = rnd(k, seed + 4) * (W + 200) - 100, y0 + 40 + (H - y0) * u ** 1.3
        w, h = 260 + 420 * u, 26 + 80 * u
        c.move_to(x - w, y + h)
        c.curve_to(x - w * .5, y + h * .7, x - w * .25, y - h * .2, x + w * .05, y)
        c.curve_to(x + w * .4, y + h * .25, x + w * .6, y + h * .8, x + w, y + h)
        c.curve_to(x + w * .4, y + h * 1.5, x - w * .4, y + h * 1.5, x - w, y + h)
        g = cairo.LinearGradient(x - w * .2, y, x + w * .2, y + h * 1.3)
        g.add_color_stop_rgba(0, *hexc(lit), .95)
        g.add_color_stop_rgba(.5, *mix(hexc(lit), hexc(mid), .7), .55)
        g.add_color_stop_rgba(1, *hexc(mid), 0)
        c.set_source(g)
        c.fill()
        soft(c, x + w * .45, y + h * .95, w * .5, h * .4, hexc(dark), .32, .12)
    for k in range(150):                                       # sparkle and pits
        u = rnd(k, seed + 30)
        x, y = rnd(k, seed + 31) * W, y0 + 40 + (H - y0) * u
        soft(c, x, y, 3 + 7 * u, 1.6 + 3 * u, (1, 1, 1) if k % 3 else hexc(dark), .8 if k % 3 else .5)


def glacier(ctx, t, mood="dawn", y0=1030, key=""):
    sky, (sx, sy), sc, ((l1, d1), (l2, d2)), snow, haze = MOODS[mood]

    def base(c):
        vgrad(c, sky)
        glow(c, sx, sy, 620, hexc(sc), .85)
        if mood != "storm":
            circle(c, sx, sy, 74, mix(hexc(sc), (1, 1, 1), .6))
        for k, (x, y, s) in enumerate(((160, 300, .9), (700, 210, 1.1), (960, 480, .8))):
            fg.cloud(c, x, y, s, mix(hexc(haze), (1, 1, 1), .5), mix(hexc(d1), hexc(haze), .4), k)
        ridge(c, y0 - 60, 480, hexc(l1), hexc(d1), 3, 6, hexc(haze))
        ridge(c, y0 - 6, 330, hexc(l2), hexc(d2), 12, 5, hexc(haze))
        snowfield(c, y0, *snow)
    fg.stamp(ctx, fg.cached(("glacier", mood, y0), base))
    for k in range(6):                                         # spindrift
        x = (k * 260 + t * (70 + 30 * k)) % (W + 600) - 300
        soft(ctx, x, y0 - 10 + 60 * k, 260, 22 + 6 * k, (1, 1, 1), .28)


def snowfall(ctx, t, n=90, wind=260, a=.9, seed=0):
    for k in range(n):
        z = .4 + 1.3 * rnd(k, seed + 3)
        q = (t * (.22 + .18 * z) + rnd(k, seed + 1)) % 1
        x = (rnd(k, seed + 2) * (W + 300) + q * wind * 2 + 24 * math.sin(t * 2 + k)) % (W + 300) - 150
        soft(ctx, x, lerp(-40, H, q), 5.5 * z, 5.5 * z, (1, 1, 1), a)


def cheetah(ctx, x, y, s, t, flip=False, tilt=0.0, door=True):
    """HAL Cheetah: glass bubble, engine on top, bare lattice tail, skids. Nose along +x; about 620 long."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(tilt)
    ol, ob, od = hexc("#A8AE78"), hexc("#6E7848"), hexc("#262C18")
    st = (hexc("#C8CEC0"), hexc("#7A8270"), hexc("#2A3024"))
    up, lo = [(-40, -34), (-400, -62)], [(-30, 44), (-400, -34)]    # lattice tail boom
    for a, b in (up, lo):
        tube(ctx, [a, b], [6, 4.5], st, 6, 1)
    for k in range(10):
        u, v = k / 10, (k + 1) / 10
        a = (lerp(up[0][0], up[1][0], u), lerp(up[0][1], up[1][1], u))
        b = (lerp(lo[0][0], lo[1][0], v), lerp(lo[0][1], lo[1][1], v))
        c = (lerp(up[0][0], up[1][0], v), lerp(up[0][1], up[1][1], v))
        line(ctx, [a, b], st[1], 4)
        line(ctx, [b, c], st[2], 3.4)
    form(ctx, [(-408, -60), (-380, -66), (-396, -128), (-424, -128)], ol, od, (-424, 0), (-380, 0), k=.05, w=1.6)
    form(ctx, [(-400, -34), (-376, -34), (-392, 14), (-414, 14)], ol, od, (-414, 0), (-376, 0), k=.05, w=1.6)
    soft(ctx, -398, -50, 46, 46, hexc("#E8F0F8"), .55)
    for k in range(3):
        an = t * 43 + k * math.tau / 3
        line(ctx, [(-398, -50), (-398 + 42 * math.cos(an), -50 + 42 * math.sin(an))], hexc("#2A2E30"), 5, .6)
    form(ctx, [(-96, -70), (-60, -104), (30, -104), (56, -74), (40, -50), (-90, -46)], ol, od, (0, -104), (0, -46), k=.12, w=2)   # engine
    form(ctx, [(-128, -92), (-84, -96), (-84, -66), (-128, -70)], hexc("#8A8A88"), hexc("#1E1E20"), (0, -96), (0, -66), k=.08, w=1.6)
    for k in range(4):
        line(ctx, [(-50 + 22 * k, -96), (-50 + 22 * k, -62)], od, 3, .6)
    form(ctx, [(-84, -52), (40, -56), (120, -44), (182, 0), (194, 46), (150, 78), (20, 84), (-70, 72), (-96, 10)], ol, od, (-40, -50), (40, 90), k=.15, w=2.2,
         blobs=[(-40, -30, 70, 16, (1, 1, .9), .4)])
    form(ctx, [(34, -44), (112, -34), (168, 4), (180, 42), (138, 56), (40, 52)], hexc("#E4F6FF"), hexc("#2A567A"), (60, -44), (150, 60), k=.14, w=3, edge=od,
         blobs=[(80, -22, 44, 12, (1, 1, 1), .9), (140, 30, 30, 20, hexc("#FFD8A0"), .5)])
    circle(ctx, 98, 6, 15, hexc("#2E3A2A"))                     # pilot
    form(ctx, [(78, 50), (84, 22), (112, 22), (120, 50)], hexc("#4A5A3A"), hexc("#1A2214"), (78, 22), (120, 50), k=.1, w=1)
    for px in (74, 128):
        line(ctx, [(px - 4, -38 + (px - 74) * .5), (px + 4, 54)], od, 5)
    if door:
        form(ctx, [(-58, -38), (22, -42), (26, 58), (-56, 56)], hexc("#3A3A30"), hexc("#0E100A"), (0, -40), (0, 58), k=.04, w=2.4)
    circle(ctx, -74, 26, 15, hexc("#FF8F1F"))                    # roundel
    circle(ctx, -74, 26, 10, (1, 1, 1))
    circle(ctx, -74, 26, 5.4, hexc("#128A2E"))
    for px in (-50, 100):
        tube(ctx, [(px, 72), (px - 6, 128)], [5, 5], st, 5, 1)
    tube(ctx, [(-120, 130), (130, 130), (166, 112)], [6, 6, 5], st, 6, 1)
    tube(ctx, [(-12, -100), (-12, -138)], [9, 7], st, 6, 1)     # mast and rotor blur
    for k in range(3):
        an = t * 31 + k * math.tau / 3
        line(ctx, [(-12, -138), (-12 + 350 * math.cos(an), -138 + 20 * math.sin(an))], hexc("#1E2224"), 9, .8)
    ctx.save()
    ctx.translate(-12, -138)
    ctx.scale(350, 21)
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#E8F2FA"), .30)
    ctx.fill_preserve()
    stroke(ctx, hexc("#FFFFFF"), 2, .5)
    ctx.restore()
