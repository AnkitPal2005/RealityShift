"""Flat 2D cartoon kit (thick outline, big heads, paper look) for the Raghav-Mohan + Bal Kanha series.

Original designs only. Every figure is drawn with its feet at (x, y); at s=1.0 a kid is ~640 px tall.
Each draw call wraps itself in ctx.save()/ctx.restore() so no transform leaks.
"""
import math
import random

import cairo

INK = (0.17, 0.11, 0.08)
LW = 7.0


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def shade(c, k):
    return tuple(max(0.0, min(1.0, v * k)) for v in c)


def ell(ctx, x, y, rx, ry):
    ctx.new_sub_path()          # never join a stray line from the last text/point
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def fill_line(ctx, col, lw=LW):
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(lw)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def poly(ctx, pts, col, lw=LW):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    fill_line(ctx, col, lw)


def limb(ctx, pts, col, w):
    """Outlined tube: thick ink stroke, then a thinner colour stroke on top."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for c, lw in ((INK, w + LW * 2), (col, w)):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgb(*c)
        ctx.set_line_width(lw)
        ctx.stroke()


# ---------------------------------------------------------------- face

def face(ctx, cx, cy, r, mood="happy", look=(0.0, 0.0), blush=True):
    ex, ey = 0.36 * r, cy - 0.02 * r
    erx, ery = 0.22 * r, 0.27 * r
    if mood == "shock":
        erx, ery = 0.25 * r, 0.31 * r
    for side in (-1, 1):
        x = cx + side * ex
        if mood == "happy_closed":
            ctx.arc(x, ey + 0.05 * r, 0.16 * r, math.pi * 1.1, math.pi * 1.9)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(LW)
            ctx.stroke()
        else:
            ell(ctx, x, ey, erx, ery)
            fill_line(ctx, (1, 1, 1), LW * 0.8)
            pr = 0.075 * r if mood == "shock" else 0.11 * r
            px = x + look[0] * 0.08 * r
            py = ey + 0.04 * r + look[1] * 0.08 * r
            ell(ctx, px, py, pr, pr * 1.15)
            ctx.set_source_rgb(*INK)
            ctx.fill()
            ell(ctx, px - pr * 0.35, py - pr * 0.4, pr * 0.32, pr * 0.32)
            ctx.set_source_rgb(1, 1, 1)
            ctx.fill()
        # eyebrows
        inner = {"sad": -0.14, "cry": -0.16, "angry": 0.1, "shock": -0.1, "moved": -0.13}.get(mood, -0.02)
        bx0, bx1 = x - side * 0.17 * r, x + side * 0.17 * r
        by = ey - 0.40 * r
        ctx.move_to(bx1, by + 0.02 * r)
        ctx.line_to(bx0, by + inner * r)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(LW * 1.2)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    # nose
    ctx.arc(cx + 0.03 * r, cy + 0.2 * r, 0.07 * r, math.pi * 0.2, math.pi * 1.0)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(LW * 0.7)
    ctx.stroke()
    my = cy + 0.46 * r
    if blush and mood in ("happy", "happy_closed", "proud"):
        for side in (-1, 1):
            ell(ctx, cx + side * 0.55 * r, cy + 0.3 * r, 0.12 * r, 0.07 * r)
            ctx.set_source_rgba(0.95, 0.45, 0.45, 0.45)
            ctx.fill()
    if mood in ("happy", "happy_closed"):
        ctx.move_to(cx - 0.28 * r, my - 0.06 * r)
        ctx.curve_to(cx - 0.2 * r, my + 0.3 * r, cx + 0.2 * r, my + 0.3 * r, cx + 0.28 * r, my - 0.06 * r)
        ctx.close_path()
        fill_line(ctx, hexc("#7A1E1E"), LW * 0.8)
        ell(ctx, cx, my + 0.13 * r, 0.11 * r, 0.06 * r)
        ctx.set_source_rgb(*hexc("#E96A6A"))
        ctx.fill()
    elif mood == "proud":
        ctx.move_to(cx - 0.22 * r, my)
        ctx.curve_to(cx - 0.1 * r, my + 0.12 * r, cx + 0.12 * r, my + 0.1 * r, cx + 0.26 * r, my - 0.06 * r)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(LW)
        ctx.stroke()
    elif mood in ("sad", "angry"):
        ctx.move_to(cx - 0.2 * r, my + 0.1 * r)
        ctx.curve_to(cx - 0.1 * r, my - 0.04 * r, cx + 0.1 * r, my - 0.04 * r, cx + 0.2 * r, my + 0.1 * r)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(LW)
        ctx.stroke()
    elif mood == "cry":
        ctx.move_to(cx - 0.24 * r, my + 0.2 * r)
        ctx.curve_to(cx - 0.18 * r, my - 0.08 * r, cx + 0.18 * r, my - 0.08 * r, cx + 0.24 * r, my + 0.2 * r)
        ctx.close_path()
        fill_line(ctx, hexc("#7A1E1E"), LW * 0.8)
        for side in (-1, 1):  # tear streams
            x = cx + side * ex
            ctx.move_to(x - 0.06 * r, ey + 0.22 * r)
            ctx.curve_to(x - 0.1 * r, ey + 0.6 * r, x + 0.0 * r, ey + 0.8 * r, x - 0.02 * r, ey + 1.05 * r)
            ctx.line_to(x + 0.08 * r, ey + 1.05 * r)
            ctx.curve_to(x + 0.1 * r, ey + 0.8 * r, x + 0.12 * r, ey + 0.5 * r, x + 0.06 * r, ey + 0.22 * r)
            ctx.close_path()
            ctx.set_source_rgba(0.55, 0.8, 1.0, 0.9)
            ctx.fill_preserve()
            ctx.set_source_rgb(*hexc("#3C7CC0"))
            ctx.set_line_width(LW * 0.5)
            ctx.stroke()
    elif mood == "moved":
        ctx.move_to(cx - 0.18 * r, my)
        ctx.curve_to(cx - 0.08 * r, my + 0.09 * r, cx + 0.08 * r, my + 0.09 * r, cx + 0.18 * r, my)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(LW)
        ctx.stroke()
        for side in (-1, 1):
            x = cx + side * ex + side * 0.12 * r
            ctx.move_to(x, ey + 0.24 * r)
            ctx.curve_to(x - 0.07 * r, ey + 0.36 * r, x - 0.06 * r, ey + 0.46 * r, x, ey + 0.46 * r)
            ctx.curve_to(x + 0.06 * r, ey + 0.46 * r, x + 0.07 * r, ey + 0.36 * r, x, ey + 0.24 * r)
            ctx.set_source_rgba(0.55, 0.8, 1.0, 0.95)
            ctx.fill_preserve()
            ctx.set_source_rgb(*hexc("#3C7CC0"))
            ctx.set_line_width(3)
            ctx.stroke()
    elif mood == "shock":
        ell(ctx, cx, my + 0.06 * r, 0.09 * r, 0.12 * r)
        fill_line(ctx, hexc("#7A1E1E"), LW * 0.8)
    else:
        ctx.move_to(cx - 0.2 * r, my)
        ctx.curve_to(cx - 0.1 * r, my + 0.1 * r, cx + 0.1 * r, my + 0.1 * r, cx + 0.2 * r, my)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(LW)
        ctx.stroke()


# ---------------------------------------------------------------- shared kid body

UNIFORM = dict(shirt=hexc("#8FD0F2"), shorts=hexc("#2E3F78"), sock=hexc("#FFFFFF"), shoe=hexc("#2A2A2A"))


def kid_body(ctx, skin, tall=1.0, arms=("down", "down"), shirt=None, shorts=None, bag=None, thread=False):
    shirt = shirt or UNIFORM["shirt"]
    shorts = shorts or UNIFORM["shorts"]
    leg = 120 * tall
    hip = -leg - 20
    sh_y = hip - 165 * tall
    # legs
    for side in (-1, 1):
        x = side * 28
        limb(ctx, [(x, hip + 20), (x, -30)], skin, 22)
        ctx.rectangle(x - 15, -62, 30, 34)
        fill_line(ctx, UNIFORM["sock"], LW * 0.8)
        ell(ctx, x + side * 10, -14, 34, 18)
        fill_line(ctx, UNIFORM["shoe"], LW * 0.8)
    # shorts
    poly(ctx, [(-62, hip - 30), (62, hip - 30), (68, hip + 45), (6, hip + 45), (0, hip + 20),
               (-6, hip + 45), (-68, hip + 45)], shorts)
    # bag strap behind
    if bag:
        ctx.rectangle(-72, sh_y + 10, 20, 150 * tall)
        fill_line(ctx, bag, LW * 0.8)
    # arms (drawn before the shirt so sleeves cover the shoulders)
    hands = []
    for side, kind in zip((-1, 1), arms):
        s0 = (side * 58, sh_y + 30)
        if kind == "wave":
            pts = [s0, (side * 105, sh_y - 30), (side * 120, sh_y - 120)]
        elif kind == "up":
            pts = [s0, (side * 95, sh_y - 60), (side * 90, sh_y - 150)]
        elif kind == "hip":
            pts = [s0, (side * 105, sh_y + 80), (side * 62, sh_y + 150)]
        elif kind == "hold":     # both hands in front of the chest (paper, copy, slate)
            pts = [s0, (side * 84, sh_y + 120), (side * 40, sh_y + 105)]
        elif kind == "write":    # hand down on the desk
            pts = [s0, (side * 86, sh_y + 105), (side * 34, sh_y + 150)]
        elif kind == "chest":
            pts = [s0, (side * 80, sh_y + 110), (side * 10, sh_y + 75)]
        else:
            pts = [s0, (side * 76, sh_y + 95), (side * 80, sh_y + 165)]
        limb(ctx, pts, skin, 22)
        hands.append(pts[-1])
    # shirt
    poly(ctx, [(-56, sh_y), (56, sh_y), (66, hip - 22), (-66, hip - 22)], shirt)
    for side in (-1, 1):  # sleeves
        poly(ctx, [(side * 50, sh_y), (side * 84, sh_y + 18), (side * 76, sh_y + 62), (side * 52, sh_y + 52)], shirt)
    # collar + buttons
    poly(ctx, [(-26, sh_y - 4), (0, sh_y + 28), (26, sh_y - 4), (14, sh_y - 10), (-14, sh_y - 10)],
         shade(shirt, 1.12), LW * 0.7)
    for i in range(3):
        ell(ctx, 0, sh_y + 50 + i * 40, 5, 5)
        ctx.set_source_rgb(*INK)
        ctx.fill()
    for (hx, hy) in hands:
        ell(ctx, hx, hy, 18, 18)
        fill_line(ctx, skin, LW * 0.8)
    if thread:
        hx, hy = hands[1]
        ctx.move_to(hx - 14, hy - 22)
        ctx.line_to(hx + 14, hy - 26)
        ctx.set_source_rgb(*hexc("#D4202A"))
        ctx.set_line_width(7)
        ctx.stroke()
    # neck
    ctx.rectangle(-16, sh_y - 30, 32, 34)
    fill_line(ctx, skin, LW * 0.8)
    return sh_y


# ---------------------------------------------------------------- Raghav (topper, short, neat)

RAGHAV_SKIN = hexc("#F1C196")


def _raghav_head(ctx, cx, cy, mood, look):
    r = 150
    for side in (-1, 1):
        ell(ctx, side * r * 0.95, cy + 10, 26, 34)
        fill_line(ctx, RAGHAV_SKIN)
    ell(ctx, cx, cy, r, r * 0.98)
    fill_line(ctx, RAGHAV_SKIN)
    # hair: neat side-parted helmet with one cowlick
    hair = hexc("#1E1A24")
    ctx.move_to(-r * 1.03, cy + 0.05 * r)
    ctx.curve_to(-r * 1.1, cy - 1.15 * r, r * 1.1, cy - 1.2 * r, r * 1.03, cy + 0.05 * r)
    ctx.curve_to(r * 0.95, cy - 0.3 * r, r * 0.7, cy - 0.45 * r, r * 0.35, cy - 0.5 * r)
    ctx.curve_to(r * 0.1, cy - 0.38 * r, -r * 0.2, cy - 0.62 * r, -r * 0.3, cy - 0.66 * r)
    ctx.curve_to(-r * 0.6, cy - 0.5 * r, -r * 0.9, cy - 0.4 * r, -r * 1.03, cy + 0.05 * r)
    ctx.close_path()
    fill_line(ctx, hair)
    ctx.move_to(-r * 0.32, cy - 0.66 * r)  # side part line
    ctx.curve_to(-r * 0.3, cy - 0.85 * r, -r * 0.25, cy - 0.92 * r, -r * 0.2, cy - 0.98 * r)
    ctx.set_source_rgb(*hexc("#4A4458"))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.move_to(r * 0.05, cy - 0.98 * r)  # cowlick
    ctx.curve_to(r * 0.0, cy - 1.35 * r, r * 0.35, cy - 1.3 * r, r * 0.28, cy - 1.1 * r)
    ctx.curve_to(r * 0.22, cy - 1.18 * r, r * 0.12, cy - 1.12 * r, r * 0.18, cy - 0.97 * r)
    ctx.close_path()
    fill_line(ctx, hair, LW * 0.8)
    # tilak
    ctx.rectangle(-7, cy - 0.46 * r, 14, 0.2 * r)
    ctx.set_source_rgb(*hexc("#E0322E"))
    ctx.fill()
    face(ctx, cx, cy + 0.08 * r, r, mood, look)


def raghav_head(ctx, x, y, s=1.0, mood="happy", look=(0, 0), rot=0.0, flip=False):
    """Head only (close-ups, sleeping on the desk); (x, y) = head centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(-s if flip else s, s)
    _raghav_head(ctx, 0, 0, mood, look)
    ctx.restore()


def raghav(ctx, x, y, s=1.0, mood="happy", arms=("down", "wave"), look=(0, 0), flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    sh_y = kid_body(ctx, RAGHAV_SKIN, tall=0.9, arms=arms, bag=hexc("#E07A2C"), thread=True)
    _raghav_head(ctx, 0, sh_y - 160, mood, look)
    ctx.restore()


# ---------------------------------------------------------------- Mohan (tall, curly hair, big ears)

MOHAN_SKIN = hexc("#C98B5E")


def _mohan_head(ctx, cx, cy, mood, look):
    r = 128
    for side in (-1, 1):  # big ears
        ell(ctx, side * r * 1.0, cy + 8, 40, 46)
        fill_line(ctx, MOHAN_SKIN)
        ell(ctx, side * r * 1.03, cy + 8, 16, 22)
        ctx.set_source_rgb(*shade(MOHAN_SKIN, 0.8))
        ctx.fill()
    ell(ctx, cx, cy, r * 0.94, r * 1.05)
    fill_line(ctx, MOHAN_SKIN)
    # curly hair cloud
    curls = []
    for i in range(11):
        a = math.pi * (1.02 + 0.96 * i / 10)
        curls.append((cx + math.cos(a) * r * 0.9, cy - 0.1 * r + math.sin(a) * r * 0.95, r * 0.3))
    curls += [(cx - 0.35 * r, cy - 0.95 * r, 0.32 * r), (cx + 0.3 * r, cy - 1.0 * r, 0.32 * r),
              (cx, cy - 1.1 * r, 0.3 * r)]
    for (hx, hy, hr) in curls:
        ell(ctx, hx, hy, hr + LW, hr + LW)
        ctx.set_source_rgb(*INK)
        ctx.fill()
    for (hx, hy, hr) in curls:
        ell(ctx, hx, hy, hr, hr)
        ctx.set_source_rgb(*hexc("#241A16"))
        ctx.fill()
    for (hx, hy, hr) in curls[::2]:
        ctx.arc(hx, hy, hr * 0.5, math.pi * 1.1, math.pi * 1.8)
        ctx.set_source_rgb(*hexc("#4A3A33"))
        ctx.set_line_width(4)
        ctx.stroke()
    face(ctx, cx, cy + 0.12 * r, r, mood, look)
    if mood in ("happy",):  # gap tooth
        ctx.rectangle(cx - 0.12 * r, cy + 0.53 * r, 0.1 * r, 0.08 * r)
        ctx.rectangle(cx + 0.02 * r, cy + 0.53 * r, 0.1 * r, 0.08 * r)
        ctx.set_source_rgb(1, 1, 1)
        ctx.fill()


def mohan_head(ctx, x, y, s=1.0, mood="happy", look=(0, 0), rot=0.0, flip=False):
    """Head only (close-ups, sleeping on the desk); (x, y) = head centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(-s if flip else s, s)
    _mohan_head(ctx, 0, 0, mood, look)
    ctx.restore()


def mohan(ctx, x, y, s=1.0, mood="happy", arms=("down", "down"), look=(0, 0), flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    sh_y = kid_body(ctx, MOHAN_SKIN, tall=1.3, arms=arms, shirt=hexc("#9AD6F5"), bag=hexc("#3F8C4A"))
    _mohan_head(ctx, 0, sh_y - 142, mood, look)
    ctx.restore()


# ---------------------------------------------------------------- Sharma sir (thin, tall, kind)

SIR_SKIN = hexc("#E3AE84")


def _sir_head(ctx, cx, cy, mood, look):
    r = 112
    for side in (-1, 1):
        ell(ctx, side * r * 0.96, cy + 8, 22, 30)
        fill_line(ctx, SIR_SKIN)
    ell(ctx, cx, cy, r * 0.9, r * 1.08)
    fill_line(ctx, SIR_SKIN)
    grey = hexc("#9C9CA6")
    ctx.move_to(-r * 0.92, cy - 0.05 * r)          # neat grey hair, side part
    ctx.curve_to(-r * 1.0, cy - 1.25 * r, r * 1.0, cy - 1.3 * r, r * 0.92, cy - 0.05 * r)
    ctx.curve_to(r * 0.8, cy - 0.55 * r, r * 0.2, cy - 0.7 * r, -r * 0.25, cy - 0.78 * r)
    ctx.curve_to(-r * 0.6, cy - 0.6 * r, -r * 0.85, cy - 0.45 * r, -r * 0.92, cy - 0.05 * r)
    ctx.close_path()
    fill_line(ctx, grey)
    face(ctx, cx, cy + 0.06 * r, r, mood, look, blush=False)
    for side in (-1, 1):                            # round glasses
        ctx.arc(cx + side * 0.36 * r, cy + 0.04 * r, 0.3 * r, 0, 2 * math.pi)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.move_to(cx - 0.06 * r, cy + 0.04 * r)
    ctx.line_to(cx + 0.06 * r, cy + 0.04 * r)
    ctx.stroke()
    ctx.move_to(cx - 0.34 * r, cy + 0.42 * r)       # thick white mustache
    ctx.curve_to(cx - 0.2 * r, cy + 0.26 * r, cx + 0.2 * r, cy + 0.26 * r, cx + 0.34 * r, cy + 0.42 * r)
    ctx.curve_to(cx + 0.15 * r, cy + 0.36 * r, cx - 0.15 * r, cy + 0.36 * r, cx - 0.34 * r, cy + 0.42 * r)
    ctx.close_path()
    fill_line(ctx, hexc("#EDEDED"), LW * 0.7)


def sharma_sir(ctx, x, y, s=1.0, mood="calm", arms=("down", "down"), look=(0, 0), flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    leg, hip = 330, -330
    sh_y = hip - 290
    for side in (-1, 1):
        poly(ctx, [(side * 8, hip), (side * 58, hip), (side * 52, -30), (side * 14, -30)], hexc("#56586A"))
        ell(ctx, side * 40, -16, 40, 18)
        fill_line(ctx, hexc("#5A3A22"), LW * 0.8)
    hands = []
    for side, kind in zip((-1, 1), arms):
        s0 = (side * 62, sh_y + 34)
        if kind == "hold":
            pts = [s0, (side * 100, sh_y + 170), (side * 46, sh_y + 150)]
        elif kind == "up":
            pts = [s0, (side * 120, sh_y - 20), (side * 110, sh_y - 150)]
        elif kind == "eyes":    # wiping the eyes
            pts = [s0, (side * 120, sh_y + 110), (side * 40, sh_y - 100)]
        else:
            pts = [s0, (side * 82, sh_y + 160), (side * 86, sh_y + 290)]
        limb(ctx, pts, hexc("#F3EEDD"), 26)
        hands.append(pts[-1])
    poly(ctx, [(-62, sh_y), (62, sh_y), (70, hip + 30), (-70, hip + 30)], hexc("#F3EEDD"))   # kurta
    poly(ctx, [(-62, sh_y), (-12, sh_y), (-12, hip + 10), (-66, hip + 10)], hexc("#7A2E3A"))  # nehru jacket halves
    poly(ctx, [(62, sh_y), (12, sh_y), (12, hip + 10), (66, hip + 10)], hexc("#7A2E3A"))
    for i in range(4):
        ell(ctx, 20, sh_y + 40 + i * 55, 5, 5)
        ctx.set_source_rgb(*GOLD)
        ctx.fill()
    ell(ctx, -40, sh_y + 60, 14, 5)                                                          # pen in the pocket
    ctx.rectangle(-44, sh_y + 30, 7, 34)
    ctx.set_source_rgb(*hexc("#2E5BD8"))
    ctx.fill()
    for (hx, hy) in hands:
        ell(ctx, hx, hy, 20, 20)
        fill_line(ctx, SIR_SKIN, LW * 0.8)
    ctx.rectangle(-18, sh_y - 34, 36, 38)
    fill_line(ctx, SIR_SKIN, LW * 0.8)
    _sir_head(ctx, 0, sh_y - 150, mood, look)
    ctx.restore()


def sir_head(ctx, x, y, s=1.0, mood="calm", look=(0, 0), rot=0.0, flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(-s if flip else s, s)
    _sir_head(ctx, 0, 0, mood, look)
    ctx.restore()


# ---------------------------------------------------------------- classmates (small, background)

def classmate(ctx, x, y, s=1.0, kind=0, mood="happy_closed", arms=("down", "down"), flip=False):
    """kind 0 = girl with two plaits, 1 = boy with spiky hair, 2 = girl with a bob, 3 = boy with a cap of hair."""
    skins = [hexc("#E8B48A"), hexc("#D29A6A"), hexc("#F0C8A0"), hexc("#B8805A")]
    skin = skins[kind % 4]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    sh_y = kid_body(ctx, skin, tall=1.0 + 0.08 * (kind % 3), arms=arms,
                    shirt=hexc("#8FD0F2") if kind % 2 else hexc("#A9DAF3"))
    r = 130
    cy = sh_y - r - 12
    hair = hexc("#2A1E1A")
    if kind % 2 == 0:  # girls: plaits / bob behind the head
        if kind % 4 == 0:
            for side in (-1, 1):
                ell(ctx, side * r * 1.0, cy + 0.7 * r, 26, 70)
                fill_line(ctx, hair)
                ell(ctx, side * r * 1.0, cy + 1.25 * r, 20, 14)
                fill_line(ctx, hexc("#E0322E"), LW * 0.7)
        else:
            ell(ctx, 0, cy + 0.15 * r, r * 1.12, r * 1.0)
            fill_line(ctx, hair)
    for side in (-1, 1):
        ell(ctx, side * r * 0.95, cy + 8, 22, 30)
        fill_line(ctx, skin)
    ell(ctx, 0, cy, r, r)
    fill_line(ctx, skin)
    if kind % 2 == 1:  # boys: spiky / flat hair
        ctx.move_to(-r * 1.0, cy - 0.1 * r)
        n = 7 if kind % 4 == 1 else 3
        for i in range(n + 1):
            a = math.pi * (1.0 + i / n)
            rr = r * (1.25 if (i % 2 and kind % 4 == 1) else 1.05)
            ctx.line_to(math.cos(a) * rr, cy - 0.1 * r + math.sin(a) * rr)
        ctx.curve_to(r * 0.6, cy - 0.6 * r, -r * 0.6, cy - 0.6 * r, -r * 1.0, cy - 0.1 * r)
        ctx.close_path()
        fill_line(ctx, hair)
    else:
        ctx.move_to(-r * 1.02, cy)
        ctx.curve_to(-r * 1.1, cy - 1.2 * r, r * 1.1, cy - 1.2 * r, r * 1.02, cy)
        ctx.curve_to(r * 0.5, cy - 0.7 * r, -r * 0.5, cy - 0.7 * r, -r * 1.02, cy)
        ctx.close_path()
        fill_line(ctx, hair)
        if kind % 4 == 0:
            ell(ctx, r * 0.55, cy - 0.75 * r, 30, 20)
            fill_line(ctx, hexc("#E0322E"), LW * 0.7)
    face(ctx, 0, cy + 0.1 * r, r, mood)
    ctx.restore()


# ---------------------------------------------------------------- Bal Kanha (respectful, glowing)

KANHA_SKIN = hexc("#4F86D6")
GOLD = hexc("#F2B532")


def halo(ctx, x, y, r, a=1.0):
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.55, 0.85 * a)
    g.add_color_stop_rgba(0.6, 1.0, 0.8, 0.3, 0.35 * a)
    g.add_color_stop_rgba(1, 1.0, 0.75, 0.2, 0.0)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source(g)
    ctx.fill()
    ctx.arc(x, y, r * 0.62, 0, 2 * math.pi)
    ctx.set_source_rgba(1.0, 0.82, 0.3, 0.9 * a)
    ctx.set_line_width(6)
    ctx.stroke()


def mor_pankh(ctx, x, y, s=1.0, ang=-0.25):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ctx.move_to(0, 0)
    ctx.curve_to(-6, -60, 4, -120, 0, -170)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(6)
    ctx.stroke()
    ell(ctx, 0, -150, 34, 52)
    fill_line(ctx, hexc("#2FA36B"), LW * 0.8)
    ell(ctx, 0, -146, 22, 32)
    ctx.set_source_rgb(*hexc("#E2B83A"))
    ctx.fill()
    ell(ctx, 0, -144, 15, 22)
    ctx.set_source_rgb(*hexc("#1E8FB8"))
    ctx.fill()
    ell(ctx, 0, -140, 8, 11)
    ctx.set_source_rgb(*hexc("#13235E"))
    ctx.fill()
    ctx.restore()


def bal_kanha(ctx, x, y, s=1.0, mood="proud", flute=True, glow=1.0, flip=False, look=(0, 0), skin=None, dhoti=None,
              feather=True, food=False):
    """skin/dhoti/feather let the same child rig draw Bal Balram (fair, blue cloth, no mor-pankh).
    food = a morsel (kaur) in the raised hand instead of the open palm."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    halo(ctx, 0, -470, 260, glow)
    skin = skin or KANHA_SKIN
    hip = -150
    sh_y = hip - 150
    for side in (-1, 1):  # legs + anklets
        limb(ctx, [(side * 26, hip), (side * 28, -24)], skin, 24)
        ctx.rectangle(side * 28 - 17, -46, 34, 9)
        fill_line(ctx, GOLD, LW * 0.6)
        ell(ctx, side * 34, -12, 28, 14)
        fill_line(ctx, skin, LW * 0.8)
    # pitambar dhoti
    poly(ctx, [(-66, hip - 30), (66, hip - 30), (78, -70), (10, -78), (0, -95), (-10, -78), (-78, -70)],
         dhoti or hexc("#F7C928"))
    ctx.move_to(-76, -76)
    ctx.line_to(76, -76)
    ctx.set_source_rgb(*hexc("#D9461E"))
    ctx.set_line_width(10)
    ctx.stroke()
    # torso
    poly(ctx, [(-56, sh_y), (56, sh_y), (64, hip - 24), (-64, hip - 24)], skin)
    ctx.move_to(-52, sh_y + 6)  # orange dupatta sash
    ctx.line_to(-30, sh_y)
    ctx.line_to(62, hip - 30)
    ctx.line_to(40, hip - 22)
    ctx.close_path()
    fill_line(ctx, hexc("#EE6A2A"), LW * 0.8)
    ctx.rectangle(-64, hip - 40, 128, 20)  # kamarband
    fill_line(ctx, GOLD, LW * 0.7)
    ctx.move_to(-44, sh_y + 6)  # vaijayanti mala
    ctx.curve_to(-40, sh_y + 140, 40, sh_y + 140, 44, sh_y + 6)
    ctx.set_source_rgb(*hexc("#E0322E"))
    ctx.set_line_width(9)
    ctx.stroke()
    for i in range(9):
        u = i / 8
        bx = -40 + 80 * u
        by = sh_y + 10 + 110 * math.sin(math.pi * u)
        ell(ctx, bx, by, 7, 7)
        fill_line(ctx, (1, 1, 1), 3)
    ctx.rectangle(-15, sh_y - 30, 30, 34)
    fill_line(ctx, skin, LW * 0.8)
    # head
    r = 132
    cx, cy = 0, sh_y - r - 8
    for side in (-1, 1):
        ell(ctx, side * r * 0.94, cy + 10, 22, 30)
        fill_line(ctx, skin)
        ell(ctx, side * r * 0.96, cy + 48, 9, 12)  # kundal
        fill_line(ctx, GOLD, LW * 0.6)
    for side in (-1, 1):  # long hair locks behind the ears
        ctx.move_to(side * r * 0.7, cy - 0.6 * r)
        ctx.curve_to(side * r * 1.35, cy - 0.2 * r, side * r * 1.25, cy + 0.9 * r, side * r * 1.0, cy + 1.25 * r)
        ctx.curve_to(side * r * 0.85, cy + 1.0 * r, side * r * 0.95, cy + 0.6 * r, side * r * 0.6, cy + 0.2 * r)
        ctx.close_path()
        fill_line(ctx, hexc("#151225"))
    ell(ctx, cx, cy, r, r)
    fill_line(ctx, skin)
    # hair with mukut band
    ctx.move_to(-r * 1.02, cy + 0.1 * r)
    ctx.curve_to(-r * 1.05, cy - 1.1 * r, r * 1.05, cy - 1.1 * r, r * 1.02, cy + 0.1 * r)
    ctx.curve_to(r * 0.75, cy - 0.95 * r, -r * 0.75, cy - 0.95 * r, -r * 1.02, cy + 0.1 * r)
    ctx.close_path()
    fill_line(ctx, hexc("#151225"))
    if feather:
        mor_pankh(ctx, r * 0.35, cy - 0.78 * r, 1.0, 0.3)
    ctx.move_to(-r * 0.85, cy - 0.45 * r)
    for i in range(5):
        px = -r * 0.85 + (i + 0.5) * r * 0.34
        ctx.line_to(px, cy - (0.95 if i % 2 == 0 else 0.78) * r)
        ctx.line_to(-r * 0.85 + (i + 1) * r * 0.34, cy - 0.6 * r)
    ctx.line_to(r * 0.85, cy - 0.45 * r)
    ctx.curve_to(r * 0.4, cy - 0.62 * r, -r * 0.4, cy - 0.62 * r, -r * 0.85, cy - 0.45 * r)
    ctx.close_path()
    fill_line(ctx, GOLD, LW * 0.8)
    ell(ctx, 0, cy - 0.68 * r, 12, 12)
    fill_line(ctx, hexc("#E0322E"), 3)
    # tilak (U-shape)
    ctx.move_to(-10, cy - 0.42 * r)
    ctx.curve_to(-10, cy - 0.18 * r, 10, cy - 0.18 * r, 10, cy - 0.42 * r)
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(5)
    ctx.stroke()
    face(ctx, cx, cy + 0.1 * r, r, mood, look)
    if mood != "happy_closed":  # kajal on the upper lids
        for side in (-1, 1):
            ex, ey = cx + side * 0.36 * r, cy + 0.08 * r
            ctx.arc(ex, ey + 0.02 * r, 0.25 * r, math.pi * 1.12, math.pi * 1.88)
            ctx.set_source_rgb(*INK)
            ctx.set_line_width(LW * 1.5)
            ctx.stroke()
    # arms + flute after the head so the flute sits at the lips
    if flute:
        arm_l = [(-56, sh_y + 30), (-10, sh_y + 70), (75, sh_y - 52)]
        arm_r = [(56, sh_y + 30), (150, sh_y + 60), (150, sh_y - 30)]
        ctx.save()
        ctx.translate(18, sh_y - 72)
        ctx.rotate(0.22)
        ctx.rectangle(0, -9, 200, 18)
        fill_line(ctx, hexc("#8A5A2B"), LW * 0.7)
        for k in range(4):
            ell(ctx, 95 + k * 24, 0, 4, 4)
            ctx.set_source_rgb(*INK)
            ctx.fill()
        ctx.restore()
    else:  # abhaya mudra
        arm_l = [(-56, sh_y + 30), (-84, sh_y + 110), (-70, sh_y + 170)]
        arm_r = [(56, sh_y + 30), (110, sh_y + 60), (112, sh_y - 30)]
    for pts in (arm_l, arm_r):
        limb(ctx, pts, skin, 22)
        bx, by = pts[1]
        ell(ctx, bx, by, 15, 10)  # bajuband
        fill_line(ctx, GOLD, LW * 0.6)
        hx, hy = pts[-1]
        ell(ctx, hx, hy, 18, 18)
        fill_line(ctx, skin, LW * 0.8)
        if not flute and pts is arm_r and food:  # a morsel of curd-rice in the hand
            ell(ctx, hx, hy - 26, 20, 16)
            fill_line(ctx, hexc("#F7F2E4"), LW * 0.6)
        elif not flute and pts is arm_r:  # open palm
            ctx.rectangle(hx - 16, hy - 36, 32, 30)
            fill_line(ctx, skin, LW * 0.7)
    ctx.restore()


# ---------------------------------------------------------------- paper look + labels

def paper_bg(ctx, w, h, col="#F2E5C9", seed=3):
    ctx.rectangle(0, 0, w, h)
    ctx.set_source_rgb(*hexc(col))
    ctx.fill()
    rnd = random.Random(seed)
    for _ in range(int(w * h / 900)):
        ctx.rectangle(rnd.uniform(0, w), rnd.uniform(0, h), 2, 2)
        ctx.set_source_rgba(0.35, 0.25, 0.15, rnd.uniform(0.03, 0.09))
        ctx.fill()


def vignette(ctx, w, h, a=0.45):
    g = cairo.RadialGradient(w / 2, h / 2, min(w, h) * 0.35, w / 2, h / 2, max(w, h) * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0.2, 0.1, 0.0, a)
    ctx.rectangle(0, 0, w, h)
    ctx.set_source(g)
    ctx.fill()


def paper_label(ctx, cx, cy, words, red=(), size=64, bg=(1, 1, 1), rot=-0.02, seed=1, font="Impact"):
    """Torn-paper subtitle label: Roman words, the ones in `red` drawn red."""
    ctx.save()
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    space = size * 0.28
    widths = [ctx.text_extents(wd).x_advance for wd in words]
    tw = sum(widths) + space * (len(words) - 1)
    pw, ph = tw + size * 0.8, size * 1.45
    ctx.translate(cx, cy)
    ctx.rotate(rot)
    rnd = random.Random(seed)
    pts = []
    n = 18
    for i in range(n + 1):
        pts.append((-pw / 2 + pw * i / n, -ph / 2 + rnd.uniform(-4, 4)))
    for i in range(n + 1):
        pts.append((pw / 2 - pw * i / n, ph / 2 + rnd.uniform(-4, 4)))
    for dx, dy, c in ((7, 8, (0, 0, 0, 0.35)), (0, 0, None)):
        ctx.move_to(pts[0][0] + dx, pts[0][1] + dy)
        for p in pts[1:]:
            ctx.line_to(p[0] + dx, p[1] + dy)
        ctx.close_path()
        if c:
            ctx.set_source_rgba(*c)
        else:
            ctx.set_source_rgb(*bg)
        ctx.fill()
    x = -tw / 2
    for wd, wdt in zip(words, widths):
        ctx.move_to(x, size * 0.36)
        ctx.set_source_rgb(*(hexc("#E3261E") if wd in red else (0.08, 0.08, 0.08)))
        ctx.show_text(wd)
        x += wdt + space
    ctx.restore()
