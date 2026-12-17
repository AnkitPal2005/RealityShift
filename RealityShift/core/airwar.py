"""Painted air-war kit for Reality Shift (17 Dec 2026): Gnat and Sabre from the side and head-on, Srinagar airfield in fog,
the sky over the valley, bomb bursts, smoke trails, tracers, the cockpit frame and the pilot's helmet."""

import math

import cairo

from core import figures as fg
from core import himalaya as hm
from core.engine import H, W, circle, clamp, glow, hexc, lerp, line, rgba, rnd, rrect
from core.figures import form, mix, smooth, soft, stroke, tube, vgrad

STEEL = (hexc("#F2F6FA"), hexc("#A9B6C4"), hexc("#4A5868"))
SABRE = (hexc("#C9CFC0"), hexc("#7E8A72"), hexc("#2E3A2C"))
GLASS = (hexc("#BFE8FF"), hexc("#3E7EA8"), hexc("#0E2A44"))


def tricolour(c, x, y, w, h, kind="india"):
    cols = ("#FF8F1F", "#FFFFFF", "#128A2E") if kind == "india" else ("#FFFFFF", "#0E6A3A", "#0E6A3A")
    for k, col in enumerate(cols):
        c.rectangle(x + w * k / 3, y, w / 3 + .6, h)
        rgba(c, hexc(col))
        c.fill()


def wheel(c, x, y, r, top):
    line(c, [(x, top), (x, y)], hexc("#C8D0D8"), 8)
    line(c, [(x + 2, top), (x + 2, y)], hexc("#5A6672"), 3)
    circle(c, x, y, r, hexc("#14161A"))
    circle(c, x, y, r * .5, hexc("#9AA6B2"))


def flame(c, x, y, ln, r, t):
    for k, (col, a) in enumerate((("#FF7A1A", .7), ("#FFC04A", .8), ("#FFF4D0", .95))):
        q = ln * (1 - .26 * k) * (.9 + .12 * math.sin(t * 40 + k))
        soft(c, x - q * .5, y, q * .62, r * (1 - .25 * k), hexc(col), a)


def gnat(ctx, x, y, s, t=0.0, ang=0.0, flip=False, gear=False, burn=True, tanks=True, pilot=True):
    """Folland Gnat from the side, nose along +x, about 620 long."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(ang)
    L, B, D = STEEL
    if burn:
        flame(ctx, -296, 0, 120, 20, t)
    form(ctx, [(60, -26), (-70, -78), (-128, -80), (-70, -20)], B, D, (60, -80), (-70, 0), k=.05, w=2)          # far wing
    form(ctx, [(-172, -30), (-250, -150), (-304, -154), (-292, -20)], L, D, (-180, -150), (-300, -20), k=.04, w=2)  # fin
    tricolour(ctx, -286, -128, 36, 26)
    body = [(306, 8), (262, -14), (204, -34), (120, -48), (0, -50), (-120, -42), (-240, -30), (-300, -20), (-304, 18), (-220, 32), (-60, 44), (90, 42), (210, 30), (276, 20)]

    def paint():
        for k in range(9):                                     # soft green-grey camouflage over the top
            soft(ctx, -260 + 64 * k, -40 + 12 * rnd(k, 2), 52, 22, hexc("#5E6E56"), .75)
        for k in range(7):
            line(ctx, [(-230 + 70 * k, -60), (-236 + 70 * k, 60)], D, 1.6, .5)
        line(ctx, [(-290, 4), (280, 8)], D, 1.4, .4)
        soft(ctx, 0, 40, 300, 16, (0, 0, 0), .45)
        soft(ctx, 120, -22, 190, 7, (1, 1, 1), .5)
    form(ctx, body, L, mix(B, D, .4), (0, -50), (0, 46), k=.15, w=2.4, inside=paint)
    form(ctx, [(206, -32), (172, -62), (118, -80), (66, -72), (26, -48), (110, -44)], GLASS[0], GLASS[1], (120, -80), (110, -40), k=.15, w=2.6, edge=hexc("#22303E"),
         inside=(lambda: (circle(ctx, 112, -56, 15, hexc("#F4F6F8")), soft(ctx, 118, -50, 12, 8, hexc("#1A2430"), .9), line(ctx, [(60, -70), (84, -48)], (1, 1, 1), 5, .7))) if pilot else None)
    line(ctx, [(150, -74), (158, -44)], hexc("#22303E"), 3.6)
    form(ctx, [(92, -22), (66, -30), (44, -20), (40, 10), (62, 24), (88, 18)], hexc("#2A323C"), hexc("#050608"), (90, 0), (40, 0), k=.16, w=3, edge=L)   # intake
    form(ctx, [(54, -24), (-66, 70), (-132, 74), (-104, 10), (-92, -24)], mix(L, B, .2), mix(B, D, .55), (0, -24), (-90, 74), k=.05, w=2.2,
         inside=lambda: [line(ctx, [(20 - 40 * k, -24), (-60 - 26 * k, 74)], D, 1.5, .45) for k in range(3)])
    circle(ctx, -66, 34, 17, hexc("#FF8F1F"))
    circle(ctx, -66, 34, 11.5, (1, 1, 1))
    circle(ctx, -66, 34, 6, hexc("#128A2E"))
    form(ctx, [(-228, -4), (-300, 24), (-334, 24), (-294, -8)], L, D, (-228, 0), (-330, 24), k=.04, w=2)
    if tanks:
        form(ctx, [(40, 72), (10, 58), (-70, 58), (-124, 72), (-70, 88), (10, 88)], L, D, (0, 56), (0, 90), k=.16, w=2)
        line(ctx, [(-30, 40), (-34, 60)], D, 8)
    for k, col in enumerate(("#FF8F1F", "#FFFFFF", "#128A2E")):
        circle(ctx, -150, -4, 20 - 6.4 * k, hexc(col))
    if gear:
        wheel(ctx, 196, 92, 15, 28)
        wheel(ctx, -20, 98, 20, 40)
        wheel(ctx, -60, 98, 20, 40)
    ctx.restore()


def sabre(ctx, x, y, s, t=0.0, ang=0.0, flip=False, bombs=False, burn=True):
    """F-86 Sabre from the side: open nose, swept wings, bubble canopy; about 700 long."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(ang)
    L, B, D = SABRE
    if burn:
        flame(ctx, -330, 2, 130, 24, t)
    form(ctx, [(70, 0), (-110, -92), (-176, -94), (-70, 4)], B, D, (60, -90), (-100, 0), k=.04, w=2)
    form(ctx, [(-190, -44), (-292, -190), (-356, -194), (-326, -30)], L, D, (-200, -180), (-340, -20), k=.04, w=2.2)
    tricolour(ctx, -336, -164, 42, 30, "pak")
    body = [(344, -32), (290, -44), (180, -58), (40, -64), (-120, -58), (-260, -42), (-336, -24), (-340, 26), (-240, 46), (-60, 62), (140, 62), (280, 48), (346, 34)]

    def paint():
        for k in range(10):
            soft(ctx, -300 + 70 * k, -30 + 50 * rnd(k, 4), 60, 26, hexc(("#4E6044", "#8A7A52")[k % 2]), .8)
        for k in range(8):
            line(ctx, [(-270 + 74 * k, -80), (-276 + 74 * k, 80)], D, 1.6, .5)
        soft(ctx, 0, 58, 340, 20, (0, 0, 0), .55)
        soft(ctx, 60, -38, 250, 9, (1, 1, 1), .4)
    form(ctx, body, L, mix(B, D, .6), (0, -64), (0, 66), k=.13, w=2.6, inside=paint)
    form(ctx, [(352, 0), (346, -34), (332, -36), (322, 0), (332, 36), (346, 34)], hexc("#3A424A"), hexc("#040506"), (352, 0), (322, 0), k=.16, w=4, edge=hexc("#E4E8E0"))
    for k in range(3):                                         # gun ports
        line(ctx, [(268 - 5 * k, -20 + 15 * k), (298 - 5 * k, -20 + 15 * k)], hexc("#0A0C0E"), 5)
    form(ctx, [(214, -54), (176, -96), (112, -112), (50, -96), (14, -60), (110, -58)], GLASS[0], GLASS[1], (120, -110), (110, -54), k=.15, w=3, edge=hexc("#1E2A22"),
         inside=lambda: (circle(ctx, 118, -78, 17, hexc("#D8D2BC")), soft(ctx, 126, -72, 13, 9, hexc("#141A16"), .95), line(ctx, [(58, -96), (84, -66)], (1, 1, 1), 5, .6)))
    form(ctx, [(74, 18), (-120, 96), (-190, 100), (-118, 22)], mix(L, B, .3), mix(B, D, .7), (0, 10), (-120, 100), k=.04, w=2.4,
         inside=lambda: [line(ctx, [(20 - 46 * k, 10), (-120 - 30 * k, 104)], D, 1.6, .5) for k in range(3)])
    form(ctx, [(-236, -14), (-326, 20), (-372, 20), (-318, -18)], L, D, (-236, 0), (-370, 20), k=.04, w=2)
    circle(ctx, -170, -4, 22, hexc("#0E6A3A"))
    circle(ctx, -166, -6, 13, (1, 1, 1))
    circle(ctx, -161, -9, 11, hexc("#0E6A3A"))
    if bombs:
        form(ctx, [(60, 106), (30, 92), (-40, 94), (-84, 106), (-40, 120), (30, 120)], hexc("#7A7E5A"), hexc("#22241A"), (0, 90), (0, 122), k=.16, w=2)
        line(ctx, [(-84, 92), (-70, 106), (-84, 120)], hexc("#2A2C20"), 6)
        line(ctx, [(0, 70), (0, 94)], D, 10)
    ctx.restore()


def bomb(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    for d in (-1, 1):
        form(ctx, [(-50, 0), (-92, d * 26), (-104, d * 26), (-88, 0)], hexc("#6A6E4E"), hexc("#1E2016"), (-50, 0), (-100, 26), k=.03, w=2)
    form(ctx, [(80, 0), (46, -24), (-30, -24), (-92, -5), (-92, 5), (-30, 24), (46, 24)], hexc("#A0A478"), hexc("#26281C"), (0, -24), (0, 26), k=.16, w=2.4)
    line(ctx, [(34, -25), (34, 25)], hexc("#E8C83A"), 7)
    ctx.restore()


def gnat_front(ctx, x, y, s, t=0.0, roll=0.0, gear=True, lamp=True):
    """Gnat coming straight at us."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(roll)
    ctx.scale(s, s)
    L, B, D = STEEL
    form(ctx, [(-7, -40), (-4, -206), (4, -206), (7, -40)], L, D, (-7, 0), (7, 0), k=.03, w=2)
    for d in (-1, 1):
        form(ctx, [(0, -24), (d * 120, -8), (d * 120, -2), (0, -8)], B, D, (0, -24), (0, 0), k=.03, w=2)
    for d in (-1, 1):                                          # wings with a slight droop
        form(ctx, [(d * 50, -44), (d * 330, 4), (d * 332, 13), (d * 50, -14)], mix(L, B, .2 if d < 0 else .6), D, (0, -44), (0, 14), k=.03, w=2.4)
        line(ctx, [(d * 170, -10), (d * 170, 24)], D, 9)
        form(ctx, [(d * 170 - 26, 46), (d * 170, 20), (d * 170 + 26, 46), (d * 170, 72)], L, D, (d * 170 - 26, 20), (d * 170 + 26, 72), k=.22, w=2.4)
        form(ctx, [(d * 40, -44), (d * 92, -38), (d * 98, 10), (d * 44, 36)], L, D, (d * 40, -44), (d * 90, 36), k=.12, w=2.6)     # intakes
        form(ctx, [(d * 54, -30), (d * 84, -26), (d * 88, 6), (d * 56, 22)], hexc("#2A3038"), hexc("#030405"), (d * 50, -30), (d * 90, 20), k=.12, w=2)
    form(ctx, [(0, -66), (44, -48), (62, 0), (44, 50), (0, 66), (-44, 50), (-62, 0), (-44, -48)], L, mix(B, D, .6), (-40, -60), (46, 60), k=.18, w=2.6,
         blobs=[(-18, -20, 34, 30, (1, 1, 1), .55), (30, 34, 40, 34, D, .6)])
    form(ctx, [(0, -124), (32, -110), (44, -66), (30, -40), (-30, -40), (-44, -66), (-32, -110)], GLASS[0], GLASS[1], (-30, -120), (30, -40), k=.16, w=3.4, edge=hexc("#22303E"),
         inside=lambda: (circle(ctx, 0, -78, 19, hexc("#F6F6F2")), form(ctx, [(-17, -82), (17, -82), (14, -68), (-14, -68)], hexc("#4A5A6A"), hexc("#0A1018"), (0, -82), (0, -68), k=.1, w=1),
                         line(ctx, [(-30, -104), (-14, -56)], (1, 1, 1), 5, .6)))
    form(ctx, [(0, -10), (14, 4), (14, 22), (0, 34), (-14, 22), (-14, 4)], mix(L, (1, 1, 1), .5), B, (-12, -8), (12, 30), k=.18, w=1.6)
    if gear:
        wheel(ctx, 0, 138, 18, 60)
        for d in (-1, 1):
            wheel(ctx, d * 66, 142, 22, 46)
        if lamp:
            glow(ctx, 0, 84, 120, hexc("#FFF4C8"), .95)
            circle(ctx, 0, 84, 11, (1, 1, 1))
    ctx.restore()


def sabre_front(ctx, x, y, s, t=0.0, roll=0.0, fire=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(roll)
    ctx.scale(s, s)
    L, B, D = SABRE
    form(ctx, [(-8, -50), (-4, -236), (4, -236), (8, -50)], L, D, (-8, 0), (8, 0), k=.03, w=2)
    for d in (-1, 1):
        form(ctx, [(0, -40), (d * 140, -64), (d * 140, -58), (0, -24)], B, D, (0, -60), (0, -20), k=.03, w=2)
        form(ctx, [(d * 50, 26), (d * 390, -22), (d * 392, -12), (d * 50, 58)], mix(L, B, .3 if d < 0 else .7), D, (0, -20), (0, 60), k=.03, w=2.4)
        line(ctx, [(d * 200, 12), (d * 200, 40)], D, 10)
        form(ctx, [(d * 200 - 30, 62), (d * 200, 32), (d * 200 + 30, 62), (d * 200, 92)], L, D, (d * 200 - 30, 32), (d * 200 + 30, 92), k=.22, w=2.4)
    form(ctx, [(0, -82), (54, -60), (76, 0), (56, 62), (0, 84), (-56, 62), (-76, 0), (-54, -60)], L, mix(B, D, .7), (-50, -76), (56, 76), k=.18, w=3,
         blobs=[(-30, -44, 34, 26, (1, 1, .9), .5), (40, 40, 46, 40, D, .7)])
    form(ctx, [(0, -150), (36, -134), (50, -84), (34, -56), (-34, -56), (-50, -84), (-36, -134)], GLASS[0], GLASS[1], (-30, -146), (34, -50), k=.16, w=3.4, edge=hexc("#1E2A22"),
         inside=lambda: (circle(ctx, 0, -98, 21, hexc("#CFC8AE")), form(ctx, [(-19, -102), (19, -102), (16, -84), (-16, -84)], hexc("#3A4A44"), hexc("#060A08"), (0, -102), (0, -84), k=.1, w=1)))
    form(ctx, [(0, -40), (34, -28), (46, 4), (32, 38), (0, 50), (-32, 38), (-46, 4), (-34, -28)], hexc("#20262A"), hexc("#020303"), (0, -40), (0, 50), k=.18, w=7, edge=hexc("#E8ECE2"))
    if fire:
        for d in (-1, 1):
            for j in range(3):
                q = .5 + .5 * math.sin(t * 70 + j * 2 + d)
                glow(ctx, d * 62, -26 + 24 * j, 26 + 34 * q, hexc("#FFD060"), .95)
                circle(ctx, d * 62, -26 + 24 * j, 6 + 5 * q, (1, 1, .85))
    ctx.restore()


def tracers(ctx, t, x0, y0, x1, y1, n=9, spread=40, w=6, col="#FFD86A"):
    for k in range(n):
        q = (t * 2.6 + k / n) % 1
        ox, oy = (rnd(k, 5) - .5) * spread, (rnd(k, 6) - .5) * spread
        xa, ya = lerp(x0, x1 + ox, q), lerp(y0, y1 + oy, q)
        xb, yb = lerp(x0, x1 + ox, min(1, q + .07)), lerp(y0, y1 + oy, min(1, q + .07))
        line(ctx, [(xa, ya), (xb, yb)], hexc("#FF7A1A"), w * 1.9, .55)
        line(ctx, [(xa, ya), (xb, yb)], hexc(col), w)


def smoke(ctx, t, x, y, dx, dy, n=16, r=40, col="#15130F", a=.8, fire=True):
    """Trail streaming away from (x, y) along (dx, dy)."""
    for k in range(n - 1, -1, -1):
        q = ((k / n) + t * .9) % 1
        soft(ctx, x + dx * q + 16 * math.sin(t * 5 + k), y + dy * q + 14 * math.cos(t * 4 + k * 2), r * (.6 + 2.4 * q), r * (.6 + 2.1 * q), hexc(col), a * (1 - q) ** .7)
    if fire:
        soft(ctx, x, y, r * 1.5, r * 1.2, hexc("#FF6A1A"), .9)
        soft(ctx, x, y, r * .8, r * .7, hexc("#FFE08A"), .95)


def blast(ctx, x, y, q, s=1.0):
    """Bomb burst on the ground; q 0..1."""
    if q <= 0:
        return
    p = 1 - (1 - min(q, 1)) ** 3
    for k in range(16):
        a = -math.pi * (.06 + .88 * rnd(k, 2))
        ln = s * (220 + 330 * rnd(k, 3)) * p
        px, py = x + ln * math.cos(a), y + ln * math.sin(a) + 260 * s * q * q
        line(ctx, [(x + .5 * ln * math.cos(a), y + .5 * ln * math.sin(a)), (px, py)], hexc("#3A2A1E"), 7 * s, .55 * (1 - q))
        circle(ctx, px, py, 8 * s * rnd(k, 5) + 3, hexc("#2A1E16"), 1 - q * .6)
    for k in range(14):
        a = -math.pi * k / 13
        r = s * 210 * p
        soft(ctx, x + r * math.cos(a) * .9, y + r * math.sin(a) * 1.2 - 90 * s * q, 130 * s * (.6 + q), 120 * s * (.6 + q), hexc("#3E342C" if k % 2 else "#6A5A4A"), .85 * (1 - q * .55))
    f = max(0.0, 1 - q * 1.9)
    soft(ctx, x, y - 80 * s * p, 250 * s * p, 230 * s * p, hexc("#FF6A14"), f)
    soft(ctx, x, y - 80 * s * p, 150 * s * p, 150 * s * p, hexc("#FFF0B0"), f)


def fog(ctx, t, y0=560, y1=1300, a=.6, n=12, col="#E4EAF2"):
    for k in range(n):
        y = lerp(y0, y1, k / max(1, n - 1))
        x = (rnd(k, 11) * ((fg.SPAN[1] - fg.SPAN[0]) + 400) + t * (26 + 30 * rnd(k, 12)) * (1 if k % 2 else -1)) % ((fg.SPAN[1] - fg.SPAN[0]) + 400) + fg.SPAN[0] - 200
        soft(ctx, x, y, 460, 90 + 50 * rnd(k, 13), hexc(col), a)
        soft(ctx, (x + 700) % ((fg.SPAN[1] - fg.SPAN[0]) + 400) + fg.SPAN[0] - 200, y + 30, 420, 80, hexc(col), a)


def poplar(c, x, y, h, col, lit):
    form(c, [(x - h * .07, y), (x - h * .10, y - h * .4), (x - h * .04, y - h * .86), (x, y - h), (x + h * .04, y - h * .86), (x + h * .10, y - h * .4), (x + h * .07, y)], lit, col,
         (x - h * .1, 0), (x + h * .1, 0), k=.14, w=0)


def airfield(ctx, t, mood="storm", fogged=.5, vx=540, vy=880):
    """Srinagar: snow ridges, poplars, control tower, blast pens and the runway running into the fog."""
    sky, (sx, sy), sc, ((l1, d1), (l2, d2)), _, haze = hm.MOODS[mood]

    def base(c):
        vgrad(c, sky)
        glow(c, sx, sy, 560, hexc(sc), .75)
        for k, (x, y, s) in enumerate(((180, 320, 1.0), (800, 260, 1.2), (500, 480, .9))):
            fg.cloud(c, x, y, s, mix(hexc(haze), (1, 1, 1), .5), mix(hexc(d1), hexc(haze), .4), k)
        hm.ridge(c, vy - 60, 430, hexc(l1), hexc(d1), 5, 6, hexc(haze))
        hm.ridge(c, vy - 6, 260, hexc(l2), hexc(d2), 15, 6, hexc(haze))
        for k in range(int((fg.SPAN[1] - fg.SPAN[0]) / 43.5)):
            poplar(c, fg.SPAN[0] + 140 + (36 if fg.SPAN[0] > -300 else 43) * k + 10 * rnd(k, 2), vy + 8, 74 + 50 * rnd(k, 3), hexc("#26323A"), hexc("#5E6E72"))
        g = cairo.LinearGradient(0, vy, 0, H)
        for at, col in ((0, "#C2CCD4"), (.25, "#8E9A96"), (1, "#3E463E")):
            g.add_color_stop_rgb(at, *hexc(col))
        c.rectangle(fg.SPAN[0], vy, (fg.SPAN[1] - fg.SPAN[0]), H)
        c.set_source(g)
        c.fill()
        for k in range(60):                                    # snow patches on the grass
            u = rnd(k, 8) ** 1.6
            soft(c, fg.SPAN[0] + 200 + rnd(k, 9) * ((fg.SPAN[1] - fg.SPAN[0]) - 400), vy + 20 + (H - vy) * u, 50 + 190 * u, 8 + 30 * u, (1, 1, 1), .55)
        for d in (-1, 1):                                      # blast pens
            for j in range(3):
                x, y, q = 540 + d * (250 + 150 * j), vy + 26 + 30 * j, .6 + .35 * j
                form(c, [(x - 70 * q, y + 20 * q), (x - 62 * q, y - 34 * q), (x - 24 * q, y - 62 * q), (x + 24 * q, y - 62 * q), (x + 62 * q, y - 34 * q), (x + 70 * q, y + 20 * q)],
                     hexc("#A8B0A4"), hexc("#3E463E"), (x, y - 60 * q), (x, y + 20 * q), k=.1, w=2)
                form(c, [(x - 34 * q, y + 20 * q), (x - 30 * q, y - 22 * q), (x, y - 36 * q), (x + 30 * q, y - 22 * q), (x + 34 * q, y + 20 * q)], hexc("#2A302E"), hexc("#0A0C0C"), (x, y - 30 * q), (x, y + 20 * q), k=.1, w=0)
        pts = [(vx - 26, vy + 6), (vx + 26, vy + 6), (vx + 760, H + 60), (vx - 760, H + 60)]
        form(c, pts, hexc("#8A9098"), hexc("#34383E"), (0, vy), (0, H), k=0, w=3)
        for k in range(11):
            a, b = (k / 11) ** 2.1, ((k + .5) / 11) ** 2.1
            ya, yb = vy + 10 + (H - vy) * a, vy + 10 + (H - vy) * b
            form(c, [(vx - 1.5 - 20 * a, ya), (vx + 1.5 + 20 * a, ya), (vx + 1.5 + 20 * b, yb), (vx - 1.5 - 20 * b, yb)], hexc("#F6F6EE"), hexc("#C8CCC8"), (0, ya), (0, yb), k=0, w=0)
        x, y = 890, vy + 30                                    # control tower
        form(c, [(x - 40, y), (x - 34, y - 190), (x + 34, y - 190), (x + 40, y)], hexc("#E4DCC8"), hexc("#7A7464"), (x - 40, 0), (x + 40, 0), k=.01, w=2)
        form(c, [(x - 64, y - 190), (x - 74, y - 258), (x + 74, y - 258), (x + 64, y - 190)], hexc("#9ED0E8"), hexc("#2A4A60"), (x, y - 258), (x, y - 190), k=.01, w=4)
        for k in range(4):
            line(c, [(x - 44 + 29 * k, y - 190), (x - 50 + 33 * k, y - 258)], hexc("#3A3A34"), 5)
        form(c, [(x - 84, y - 258), (x - 70, y - 278), (x + 70, y - 278), (x + 84, y - 258)], hexc("#C04A3A"), hexc("#5A1A14"), (x, y - 278), (x, y - 258), k=.02, w=2)
        line(c, [(x, y - 278), (x, y - 350)], hexc("#3A3A34"), 5)
    fg.stamp(ctx, fg.cached(("airfield", mood, vy), base))
    for k in range(9):                                         # edge lights
        a = ((k + .5) / 9) ** 2
        for d in (-1, 1):
            glow(ctx, vx + d * (30 + 735 * a), vy + 10 + (H - vy) * a, 12 + 40 * a, hexc("#FFD88A"), .8)
    if fogged:
        fog(ctx, t, vy - 330, vy + 130, fogged)


def air(ctx, t, mood="storm", spd=500, low=False, haze=.5):
    """High above the valley; spd moves the clouds, low = skimming the tree tops."""
    sky, (sx, sy), sc, ((l1, d1), (l2, d2)), _, hz = hm.MOODS[mood]
    y0 = 1330 if not low else 1180

    def base(c):
        vgrad(c, sky)
        glow(c, sx, sy, 640, hexc(sc), .8)
        hm.ridge(c, y0 - 120, 520, hexc(l1), hexc(d1), 8, 6, hexc(hz))
        hm.ridge(c, y0 - 10, 330, hexc(l2), hexc(d2), 21, 5, hexc(hz))
        g = cairo.LinearGradient(0, y0, 0, H)
        for at, col in ((0, "#A8B8B4"), (.3, "#6E8274"), (1, "#26362C")):
            g.add_color_stop_rgb(at, *hexc(col))
        c.rectangle(fg.SPAN[0], y0, (fg.SPAN[1] - fg.SPAN[0]), H)
        c.set_source(g)
        c.fill()
        for k in range(26):                                    # fields and the winding Jhelum
            u = rnd(k, 5)
            soft(c, fg.SPAN[0] + 200 + rnd(k, 6) * ((fg.SPAN[1] - fg.SPAN[0]) - 400), y0 + 30 + (H - y0) * u, 120 + 100 * u, 12 + 24 * u, hexc(("#8E9A7A", "#4E6450", "#E8EEF0")[k % 3]), .6)
        smooth(c, [(fg.SPAN[0], y0 + 120), (-60, y0 + 150), (240, y0 + 90), (460, y0 + 170), (760, y0 + 110), (1160, y0 + 200), (fg.SPAN[1] + 60, y0 + 130)], closed=False)
        stroke(c, hexc("#C8DCEA"), 24, .9)
    fg.stamp(ctx, fg.cached(("air", mood, low), base))
    for k in range(9):
        z = .5 + .9 * rnd(k, 3)
        x = (rnd(k, 4) * ((fg.SPAN[1] - fg.SPAN[0]) + 420) - t * spd * z) % ((fg.SPAN[1] - fg.SPAN[0]) + 420) + fg.SPAN[0] - 200
        fg.cloud(ctx, x, 260 + 1050 * rnd(k, 7), z * 1.1, (1, 1, 1), hexc("#9AACC0"), k)
    if haze:
        fog(ctx, t * 3, 900, 1400, haze, 7)
    if low:
        n = int(((fg.SPAN[1] - fg.SPAN[0]) + 600) / 130)
        for k in range(n):
            x = (k * 130 + 60 * rnd(k, 2) - t * spd * 2.4) % (130 * n) + fg.SPAN[0] - 200
            poplar(ctx, x, H + 30, 560 + 330 * rnd(k, 3), hexc("#182420"), hexc("#4A6250"))


def helmet(ctx, who_dark=False, mask=False, visor=True):
    """Flying helmet over the head of person(); call it inside front= (rig units)."""
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    l, d = (hexc("#FFFFFF"), hexc("#8A98A8")) if not who_dark else (hexc("#D8CFA8"), hexc("#5A5236"))
    form(ctx, [(-45, 34), (-62, 16), (-66, -34), (-50, -84), (0, -108), (50, -84), (66, -34), (62, 16), (45, 34), (46, -8), (42, -34), (28, -44), (0, -48), (-28, -44), (-42, -34), (-46, -8)],
         l, d, (-50, -100), (60, 30), k=.15, w=2.4, blobs=[(-24, -84, 30, 16, (1, 1, 1), .9), (52, -30, 20, 60, (0, 0, 0), .3)])
    if visor:
        form(ctx, [(-56, -42), (-30, -56), (0, -60), (30, -56), (56, -42), (50, -70), (28, -90), (0, -96), (-28, -90), (-50, -70)], hexc("#5A6E86"), hexc("#0A1018"), (-40, -92), (50, -44), k=.15, w=3,
             edge=hexc("#10141A"), blobs=[(-24, -78, 26, 7, (1, 1, 1), .8)])
    for s in (-1, 1):
        form(ctx, [(s * 46, -8), (s * 60, -12), (s * 64, 10), (s * 56, 28), (s * 46, 22)], hexc("#4A525C"), hexc("#14181C"), (s * 46, -10), (s * 64, 28), k=.16, w=2)
    if mask:
        form(ctx, [(-26, 2), (0, -6), (26, 2), (34, 26), (22, 52), (0, 62), (-22, 52), (-34, 26)], hexc("#5E6A60"), hexc("#141A16"), (-26, 0), (30, 60), k=.16, w=2.4, blobs=[(-10, 14, 12, 18, (1, 1, 1), .3)])
        circle(ctx, 0, 38, 12, hexc("#1A201C"))
        circle(ctx, 0, 38, 7, hexc("#5A665C"))
        tube(ctx, [(0, 54), (16, 90), (54, 120)], [9, 9, 9], (hexc("#7A867C"), hexc("#3A443C"), hexc("#10140F")), 6, 1)
        for s in (-1, 1):
            line(ctx, [(s * 32, 16), (s * 56, 8)], hexc("#22281F"), 6)
    else:
        form(ctx, [(-70, 40), (-50, 30), (-38, 52), (-44, 82), (-66, 88), (-78, 66)], hexc("#6A7680"), hexc("#1A2026"), (-74, 40), (-40, 84), k=.16, w=2)
        tube(ctx, [(-62, 84), (-60, 130), (-30, 160)], [8, 8, 8], (hexc("#8A96A0"), hexc("#4A545E"), hexc("#14181C")), 6, 1)
    ctx.restore()


def canopy(ctx, t, x=540, y=1220, z=1.0):
    """Cockpit frame in front of a close-up: bow, sills, gunsight and instrument coaming."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(z, z)
    for k, (w, c) in enumerate(((66, "#1C242C"), (44, "#5E6C7A"), (18, "#A8B6C2"))):
        ctx.move_to(-620, 500)
        ctx.curve_to(-600, -700, -330, -1010, 0, -1010)
        ctx.curve_to(330, -1010, 600, -700, 620, 500)
        stroke(ctx, hexc(c), w)
    for d in (-1, 1):
        ctx.move_to(d * 330, -800)
        ctx.curve_to(d * 400, -640, d * 420, -420, d * 400, -260)
        stroke(ctx, (1, 1, 1), 26, .20)
    form(ctx, [(-760, 190), (-420, 60), (-170, 24), (170, 24), (420, 60), (760, 190), (760, 900), (-760, 900)], hexc("#46525E"), hexc("#0A0E12"), (0, 24), (0, 420), k=.12, w=6)
    for k in range(5):
        cx, cy, r = -360 + 180 * k, 210 - 30 * math.cos((k - 2) * .8), 62
        circle(ctx, cx, cy, r + 10, hexc("#0A0C0E"))
        circle(ctx, cx, cy, r, hexc("#1E2A30"))
        for j in range(8):
            a = j * math.tau / 8
            line(ctx, [(cx + .74 * r * math.cos(a), cy + .74 * r * math.sin(a)), (cx + .92 * r * math.cos(a), cy + .92 * r * math.sin(a))], hexc("#D8F0E0"), 4)
        a = -1 + .9 * math.sin(t * (1.4 + .5 * k) + k)
        line(ctx, [(cx, cy), (cx + .7 * r * math.cos(a), cy + .7 * r * math.sin(a))], hexc("#FFB040"), 6)
    ctx.restore()
