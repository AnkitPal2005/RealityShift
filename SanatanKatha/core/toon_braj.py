"""Braj cast + sets for the "Bal Leela" toon series (flat kit, see core/toon.py).

gwala (cowherd boys), bachda (calf), maiya (Gokul mother), brahma (four-headed, respectful), and painted sets
that run down to the bottom edge: braj_meadow, van (forest), gokul_shaam, sky_lok. Feet at (x, y).
"""
import math

import cairo

from core.toon import (GOLD, INK, LW, bal_kanha, ell, face, fill_line, hexc, limb, poly, shade)

SKINS = [hexc("#D9A070"), hexc("#C48858"), hexc("#E6B488"), hexc("#B87A4E"), hexc("#D49464")]
DHOTI = [hexc("#F2B532"), hexc("#F7F2E4"), hexc("#E8743A"), hexc("#F7D84A"), hexc("#E9E1C8")]
PATTI = [hexc("#D9261E"), hexc("#2E8B57"), hexc("#3466C8"), hexc("#C2306E"), hexc("#E8743A")]


def rnd(i, salt=0.0):
    x = math.sin(i * 12.9898 + salt * 78.233) * 43758.5453
    return x - math.floor(x)


def glow(ctx, x, y, r, c, a=0.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *c, a)
    g.add_color_stop_rgba(1, *c, 0)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source(g)
    ctx.fill()


# ---------------------------------------------------------------- gwal-baal

def gwala(ctx, x, y, s=1.0, kind=0, mood="happy", arms=("down", "down"), look=(0, 0), flip=False, stick=False,
          step=0.0, kanha_glow=0.0):
    """kind picks skin / dhoti / headband colour and hair. step = walking phase (radians)."""
    skin, dh, pt = SKINS[kind % 5], DHOTI[kind % 5], PATTI[kind % 5]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    if kanha_glow > 0:                                   # the secret: this boy is Kanha
        glow(ctx, 0, -330, 330, hexc("#7FB2FF"), 0.45 * kanha_glow)
    hip, sh_y = -150, -320
    for side in (-1, 1):
        sw = 14 * math.sin(step + (0 if side < 0 else math.pi))
        limb(ctx, [(side * 24, hip + 40), (side * 26 + sw, -26)], skin, 22)
        ell(ctx, side * 30 + sw, -12, 26, 13)
        fill_line(ctx, skin, LW * 0.8)
        ctx.rectangle(side * 26 + sw - 14, -46, 28, 8)      # anklet thread
        ctx.set_source_rgb(*hexc("#2A1E1A"))
        ctx.fill()
    poly(ctx, [(-62, hip - 34), (62, hip - 34), (70, hip + 70), (8, hip + 76), (0, hip + 40), (-8, hip + 76),
               (-70, hip + 70)], dh)                       # knee-length dhoti
    ctx.move_to(0, hip - 30)
    ctx.line_to(4, hip + 50)
    ctx.set_source_rgb(*shade(dh, 0.75))
    ctx.set_line_width(5)
    ctx.stroke()
    hands = []
    for side, kind_a in zip((-1, 1), arms):
        s0 = (side * 54, sh_y + 30)
        if kind_a == "up":
            pts = [s0, (side * 95, sh_y - 60), (side * 90, sh_y - 150)]
        elif kind_a == "eat":                           # morsel to the mouth
            pts = [s0, (side * 80, sh_y + 100), (side * 22, sh_y - 40)]
        elif kind_a == "plate":                         # leaf plate held in front
            pts = [s0, (side * 80, sh_y + 110), (side * 30, sh_y + 120)]
        elif kind_a == "eyes":                          # hand over the eyes, searching
            pts = [s0, (side * 110, sh_y + 40), (side * 30, sh_y - 128)]
        elif kind_a == "hug":
            pts = [s0, (side * 100, sh_y + 70), (side * 70, sh_y + 20)]
        else:
            pts = [s0, (side * 74, sh_y + 95), (side * 78, sh_y + 165)]
        limb(ctx, pts, skin, 20)
        hands.append(pts[-1])
    poly(ctx, [(-52, sh_y), (52, sh_y), (60, hip - 30), (-60, hip - 30)], skin)        # bare torso
    ctx.move_to(-50, sh_y + 4)                           # angavastra across the chest
    ctx.line_to(-28, sh_y)
    ctx.line_to(60, hip - 34)
    ctx.line_to(36, hip - 28)
    ctx.close_path()
    fill_line(ctx, pt, LW * 0.7)
    ctx.move_to(-30, sh_y + 4)                           # tulsi mala
    ctx.curve_to(-26, sh_y + 70, 26, sh_y + 70, 30, sh_y + 4)
    ctx.set_source_rgb(*hexc("#6B4A2A"))
    ctx.set_line_width(5)
    ctx.stroke()
    if stick:
        hx, hy = hands[1]
        ctx.move_to(hx + 4, hy - 180)
        ctx.line_to(hx - 4, hy + 150)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(16)
        ctx.stroke()
        ctx.move_to(hx + 4, hy - 180)
        ctx.line_to(hx - 4, hy + 150)
        ctx.set_source_rgb(*hexc("#9A6234"))
        ctx.set_line_width(8)
        ctx.stroke()
    for (hx, hy) in hands:
        ell(ctx, hx, hy, 17, 17)
        fill_line(ctx, skin, LW * 0.8)
    ctx.rectangle(-15, sh_y - 30, 30, 34)
    fill_line(ctx, skin, LW * 0.8)
    _gwala_head(ctx, 0, sh_y - 128, kind, mood, look)
    ctx.restore()


def _gwala_head(ctx, cx, cy, kind, mood, look):
    r = 120
    skin, pt = SKINS[kind % 5], PATTI[kind % 5]
    hair = hexc("#1E1712")
    if kind % 3 == 2:                                    # top-knot
        ell(ctx, cx, cy - 1.05 * r, 34, 30)
        fill_line(ctx, hair)
    for side in (-1, 1):
        ell(ctx, side * r * 0.95, cy + 8, 22, 28)
        fill_line(ctx, skin)
    ell(ctx, cx, cy, r, r * (1.0 if kind % 2 else 0.95))
    fill_line(ctx, skin)
    ctx.move_to(-r * 1.02, cy + 0.05 * r)
    if kind % 3 == 1:                                    # wavy fringe
        ctx.curve_to(-r * 1.1, cy - 1.2 * r, r * 1.1, cy - 1.2 * r, r * 1.02, cy + 0.05 * r)
        for i in range(5, -1, -1):
            ctx.line_to(-r + i * r * 0.4, cy - (0.45 if i % 2 else 0.6) * r)
    else:
        ctx.curve_to(-r * 1.1, cy - 1.2 * r, r * 1.1, cy - 1.2 * r, r * 1.02, cy + 0.05 * r)
        ctx.curve_to(r * 0.7, cy - 0.5 * r, -r * 0.7, cy - 0.5 * r, -r * 1.02, cy + 0.05 * r)
    ctx.close_path()
    fill_line(ctx, hair)
    ctx.move_to(-r * 0.98, cy - 0.32 * r)                # cloth headband with a knot
    ctx.curve_to(-r * 0.5, cy - 0.62 * r, r * 0.5, cy - 0.62 * r, r * 0.98, cy - 0.32 * r)
    ctx.line_to(r * 0.98, cy - 0.16 * r)
    ctx.curve_to(r * 0.5, cy - 0.46 * r, -r * 0.5, cy - 0.46 * r, -r * 0.98, cy - 0.16 * r)
    ctx.close_path()
    fill_line(ctx, pt, LW * 0.8)
    poly(ctx, [(r * 0.9, cy - 0.26 * r), (r * 1.25, cy - 0.05 * r), (r * 1.2, cy + 0.15 * r)], pt, LW * 0.7)
    ctx.rectangle(-5, cy - 0.12 * r, 10, 0.14 * r)        # tilak
    ctx.set_source_rgb(*hexc("#E0322E"))
    ctx.fill()
    face(ctx, cx, cy + 0.14 * r, r, mood, look)


# ---------------------------------------------------------------- calf

def bachda(ctx, x, y, s=1.0, kind=0, flip=False, step=0.0, look=0.0, mood="happy"):
    cols = [hexc("#F1E6D2"), hexc("#D9A46A"), hexc("#FFFFFF"), hexc("#B98352")]
    c = cols[kind % 4]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    for k, lx in enumerate((-90, -60, 60, 90)):           # legs
        sw = 10 * math.sin(step + k * math.pi / 2)
        limb(ctx, [(lx, -110), (lx + sw, -14)], c, 20)
        ell(ctx, lx + sw, -10, 14, 10)
        ctx.set_source_rgb(*hexc("#3A2A20"))
        ctx.fill()
    ctx.move_to(-130, -160)                               # tail
    ctx.curve_to(-170, -150, -175 + 8 * math.sin(step * 2), -90, -160, -70)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(7)
    ctx.stroke()
    ell(ctx, 0, -150, 140, 70)
    fill_line(ctx, c)
    if kind % 2 == 0:
        for (sx, sy, rr) in ((-50, -170, 28), (30, -140, 22), (80, -175, 16)):
            ell(ctx, sx, sy, rr, rr * 0.8)
            ctx.set_source_rgb(*hexc("#8A5A3A"))
            ctx.fill()
    hx, hy = 150, -230 + 6 * math.sin(look)
    for side in (-1, 1):                                  # ears
        ctx.save()
        ctx.translate(hx + side * 52, hy - 30)
        ctx.rotate(side * 0.5)
        ell(ctx, 0, 0, 34, 16)
        fill_line(ctx, c, LW * 0.8)
        ctx.restore()
    ell(ctx, hx, hy, 66, 72)
    fill_line(ctx, c)
    ell(ctx, hx, hy + 42, 46, 32)                         # pink snout
    fill_line(ctx, hexc("#F4B6A6"), LW * 0.8)
    for side in (-1, 1):
        ell(ctx, hx + side * 16, hy + 44, 6, 8)
        ctx.set_source_rgb(*INK)
        ctx.fill()
        ell(ctx, hx + side * 26, hy - 14, 15, 18)
        fill_line(ctx, (1, 1, 1), 4)
        ell(ctx, hx + side * 26 + 3, hy - 10, 7, 9)
        ctx.set_source_rgb(*INK)
        ctx.fill()
    ctx.move_to(hx - 50, hy + 60)                         # bell on a red string
    ctx.curve_to(hx - 30, hy + 90, hx + 10, hy + 90, hx + 30, hy + 64)
    ctx.set_source_rgb(*hexc("#D9261E"))
    ctx.set_line_width(7)
    ctx.stroke()
    ell(ctx, hx - 10, hy + 98, 14, 14)
    fill_line(ctx, GOLD, 4)
    ctx.restore()


# ---------------------------------------------------------------- Gokul maiya

def maiya(ctx, x, y, s=1.0, kind=0, mood="happy", arms=("down", "down"), look=(0, 0), flip=False):
    skin = [hexc("#E3AE84"), hexc("#D29A6A"), hexc("#C98B5E")][kind % 3]
    saree = [hexc("#D9306A"), hexc("#E8743A"), hexc("#7A3FB0")][kind % 3]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    sh_y = -560
    poly(ctx, [(-70, -330), (70, -330), (120, -10), (-120, -10)], saree)              # pleated skirt of the saree
    for k in range(-2, 3):
        ctx.move_to(k * 22, -320)
        ctx.line_to(k * 40, -20)
        ctx.set_source_rgb(*shade(saree, 0.8))
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.rectangle(-120, -40, 240, 26)
    fill_line(ctx, GOLD, LW * 0.6)
    hands = []
    for side, kind_a in zip((-1, 1), arms):
        s0 = (side * 56, sh_y + 34)
        if kind_a == "hug":
            pts = [s0, (side * 110, sh_y + 150), (side * 40, sh_y + 190)]
        elif kind_a == "up":
            pts = [s0, (side * 110, sh_y - 30), (side * 100, sh_y - 150)]
        else:
            pts = [s0, (side * 76, sh_y + 140), (side * 80, sh_y + 250)]
        limb(ctx, pts, skin, 22)
        for k in range(3):                               # bangles
            bx = pts[1][0] + (pts[2][0] - pts[1][0]) * (0.7 + 0.08 * k)
            by = pts[1][1] + (pts[2][1] - pts[1][1]) * (0.7 + 0.08 * k)
            ell(ctx, bx, by, 13, 6)
            ctx.set_source_rgb(*hexc("#D9261E") if k % 2 else GOLD)
            ctx.fill()
        hands.append(pts[-1])
    poly(ctx, [(-56, sh_y), (56, sh_y), (64, -320), (-64, -320)], hexc("#F2B532"))       # choli + waist
    ctx.move_to(-60, sh_y - 10)                          # pallu over the shoulder
    ctx.line_to(30, sh_y - 10)
    ctx.line_to(80, -330)
    ctx.line_to(20, -300)
    ctx.close_path()
    fill_line(ctx, saree, LW * 0.8)
    for (hx, hy) in hands:
        ell(ctx, hx, hy, 18, 18)
        fill_line(ctx, skin, LW * 0.8)
    ctx.rectangle(-16, sh_y - 30, 32, 34)
    fill_line(ctx, skin, LW * 0.8)
    r, cy = 112, sh_y - 128
    hair = hexc("#1E1712")
    ell(ctx, 0, cy - 0.85 * r, 46, 40)                    # bun
    fill_line(ctx, hair)
    ell(ctx, 0, cy, r * 0.92, r)
    fill_line(ctx, skin)
    ctx.move_to(-r * 0.95, cy + 0.2 * r)
    ctx.curve_to(-r * 1.05, cy - 1.15 * r, r * 1.05, cy - 1.15 * r, r * 0.95, cy + 0.2 * r)
    ctx.curve_to(r * 0.6, cy - 0.55 * r, 0, cy - 0.7 * r, 0, cy - 0.7 * r)
    ctx.curve_to(0, cy - 0.7 * r, -r * 0.6, cy - 0.55 * r, -r * 0.95, cy + 0.2 * r)
    ctx.close_path()
    fill_line(ctx, hair)
    ctx.move_to(0, cy - 0.7 * r)                         # sindoor line
    ctx.line_to(0, cy - 0.95 * r)
    ctx.set_source_rgb(*hexc("#D9261E"))
    ctx.set_line_width(6)
    ctx.stroke()
    ell(ctx, 0, cy - 0.3 * r, 9, 9)                       # bindi
    ctx.set_source_rgb(*hexc("#D9261E"))
    ctx.fill()
    face(ctx, 0, cy + 0.12 * r, r, mood, look)
    for side in (-1, 1):
        ell(ctx, side * r * 0.9, cy + 0.35 * r, 9, 12)    # jhumke
        fill_line(ctx, GOLD, 3)
    ctx.restore()


# ---------------------------------------------------------------- Brahma ji (four heads, calm, never comic)

BRAHMA_SKIN = hexc("#F0B878")


def _brahma_head(ctx, cx, cy, r, mood, look, crown=True):
    ell(ctx, cx, cy, r * 0.9, r)
    fill_line(ctx, BRAHMA_SKIN)
    ctx.move_to(cx - r * 0.85, cy + 0.15 * r)            # long white beard
    ctx.curve_to(cx - r * 0.9, cy + 1.4 * r, cx - r * 0.2, cy + 1.9 * r, cx, cy + 1.95 * r)
    ctx.curve_to(cx + r * 0.2, cy + 1.9 * r, cx + r * 0.9, cy + 1.4 * r, cx + r * 0.85, cy + 0.15 * r)
    ctx.curve_to(cx + r * 0.5, cy + 0.75 * r, cx - r * 0.5, cy + 0.75 * r, cx - r * 0.85, cy + 0.15 * r)
    ctx.close_path()
    fill_line(ctx, hexc("#F4F1EA"))
    face(ctx, cx, cy - 0.02 * r, r, mood, look, blush=False)
    ctx.move_to(cx - 0.3 * r, cy + 0.44 * r)             # moustache
    ctx.curve_to(cx - 0.1 * r, cy + 0.3 * r, cx + 0.1 * r, cy + 0.3 * r, cx + 0.3 * r, cy + 0.44 * r)
    ctx.set_source_rgb(*hexc("#F4F1EA"))
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.rectangle(cx - 0.18 * r, cy - 0.5 * r, 0.36 * r, 0.07 * r)   # tripundra
    ctx.rectangle(cx - 0.18 * r, cy - 0.4 * r, 0.36 * r, 0.07 * r)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    if crown:
        poly(ctx, [(cx - 0.7 * r, cy - 0.6 * r), (cx - 0.55 * r, cy - 1.5 * r), (cx - 0.2 * r, cy - 1.1 * r),
                   (cx, cy - 1.75 * r), (cx + 0.2 * r, cy - 1.1 * r), (cx + 0.55 * r, cy - 1.5 * r),
                   (cx + 0.7 * r, cy - 0.6 * r)], GOLD, LW * 0.8)
        ell(ctx, cx, cy - 0.95 * r, 0.11 * r, 0.11 * r)
        fill_line(ctx, hexc("#D9261E"), 3)


def _lids(ctx, cx, cy, r):
    """Half-closed calm eyelids over face()'s eyes (Brahma ji is serene, never goggle-eyed)."""
    for side in (-1, 1):
        ex, ey = cx + side * 0.36 * r, cy - 0.04 * r
        ctx.save()
        ell(ctx, ex, ey, 0.23 * r, 0.28 * r)
        ctx.clip()
        ctx.rectangle(ex - 0.3 * r, ey - 0.4 * r, 0.6 * r, 0.42 * r)
        ctx.set_source_rgb(*BRAHMA_SKIN)
        ctx.fill()
        ctx.restore()
        ctx.move_to(ex - 0.22 * r, ey + 0.02 * r)
        ctx.curve_to(ex - 0.1 * r, ey - 0.06 * r, ex + 0.1 * r, ey - 0.06 * r, ex + 0.22 * r, ey + 0.02 * r)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(LW)
        ctx.stroke()


def brahma(ctx, x, y, s=1.0, pose="sit", mood="calm", look=(0, 0), a=1.0, t=0.0):
    """pose sit = on the lotus; kneel = on his knees, palms joined, heads bowed (pranam at Kanha's feet)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if a < 1.0:
        ctx.push_group()
    kneel = pose == "kneel"
    if kneel:
        ctx.move_to(-200, 0)                               # folded legs under the robe, side view
        ctx.curve_to(-210, -170, 150, -190, 190, -40)
        ctx.line_to(200, 0)
        ctx.close_path()
        fill_line(ctx, hexc("#C8401E"))
        ctx.rotate(0.10)                                   # the whole upper body bows a little
    else:
        for k in range(10):                                # lotus seat
            an = math.pi * (0.05 + 0.9 * k / 9)
            ctx.save()
            ctx.translate(math.cos(an) * -190, -20 - math.sin(an) * 30)
            ctx.rotate(-math.cos(an) * 0.9)
            ell(ctx, 0, -40, 48, 74)
            fill_line(ctx, hexc("#F59AB8") if k % 2 else hexc("#F7B8CC"), LW * 0.7)
            ctx.restore()
        ctx.move_to(-230, -40)                             # crossed legs
        ctx.curve_to(-240, -180, 240, -180, 230, -40)
        ctx.close_path()
        fill_line(ctx, hexc("#C8401E"))
    sh = -500
    up = [((-100, sh + 40), (-210, sh - 40), (-230, sh - 170)), ((100, sh + 40), (210, sh - 40), (230, sh - 170))]
    for pts in up:                                         # upper arms: Veda and kamandal, well clear of the heads
        limb(ctx, list(pts), BRAHMA_SKIN, 26)
    hx, hy = up[0][2]
    ctx.save()
    ctx.translate(hx, hy - 30)
    ctx.rotate(-0.2)
    ctx.rectangle(-60, -46, 120, 76)
    fill_line(ctx, hexc("#E9D4A0"), LW * 0.8)
    ctx.move_to(0, -46)
    ctx.line_to(0, 30)
    ctx.set_source_rgb(*hexc("#8A5428"))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    hx, hy = up[1][2]
    ell(ctx, hx, hy - 44, 44, 48)
    fill_line(ctx, hexc("#B07A3E"), LW * 0.8)
    ctx.move_to(hx + 40, hy - 60)
    ctx.line_to(hx + 80, hy - 96)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(14)
    ctx.stroke()
    for (_, _, (hx, hy)) in up:
        ell(ctx, hx, hy, 24, 24)
        fill_line(ctx, BRAHMA_SKIN, LW * 0.8)
    poly(ctx, [(-100, sh), (100, sh), (120, -150), (-120, -150)], hexc("#E8743A"))      # robe
    ctx.move_to(-96, sh + 4)
    ctx.line_to(110, -160)
    ctx.set_source_rgb(*GOLD)
    ctx.set_line_width(20)
    ctx.stroke()
    for side in (-1, 1):                                   # front arms: palms joined (kneel) or lotus in lap
        if kneel:
            limb(ctx, [(side * 92, sh + 40), (side * 110, sh + 170), (side * 14, sh + 120)], BRAHMA_SKIN, 26)
        else:
            limb(ctx, [(side * 92, sh + 40), (side * 120, sh + 200), (side * 34, sh + 250)], BRAHMA_SKIN, 26)
    if kneel:
        ctx.move_to(0, sh + 40)
        ctx.curve_to(-34, sh + 70, -30, sh + 140, 0, sh + 150)
        ctx.curve_to(30, sh + 140, 34, sh + 70, 0, sh + 40)
        fill_line(ctx, BRAHMA_SKIN, LW * 0.8)
    else:
        ell(ctx, 0, sh + 250, 40, 28)
        fill_line(ctx, hexc("#F59AB8"), LW * 0.7)
        for side in (-1, 1):
            ell(ctx, side * 40, sh + 250, 22, 22)
            fill_line(ctx, BRAHMA_SKIN, LW * 0.8)
    ctx.rectangle(-22, sh - 36, 44, 40)
    fill_line(ctx, BRAHMA_SKIN, LW * 0.8)
    for side in (-1, 1):                                   # the two side faces, turned outward
        _brahma_head(ctx, side * 128, sh - 150, 76, mood, (side * 0.9, 0.2))
        _lids(ctx, side * 128, sh - 150 - 0.02 * 76, 76)
    _brahma_head(ctx, 0, sh - 170, 104, mood, look)
    if mood not in ("shock",):
        _lids(ctx, 0, sh - 170 - 0.02 * 104, 104)
    if a < 1.0:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    ctx.restore()


# ---------------------------------------------------------------- sets

def _sky(ctx, w, h, stops):
    g = cairo.LinearGradient(0, 0, 0, h)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.rectangle(-200, -200, w + 400, h + 400)
    ctx.set_source(g)
    ctx.fill()


def kadamb(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-30, 0), (30, 0), (20, -300), (-20, -300)], hexc("#7A4A24"))
    for (cx, cy, r) in ((-110, -320, 120), (100, -330, 120), (0, -430, 140), (-60, -250, 90), (80, -250, 90)):
        ell(ctx, cx + 4 * math.sin(t + cx), cy, r + LW, r * 0.85 + LW)
        ctx.set_source_rgb(*INK)
        ctx.fill()
    for (cx, cy, r) in ((-110, -320, 120), (100, -330, 120), (0, -430, 140), (-60, -250, 90), (80, -250, 90)):
        ell(ctx, cx + 4 * math.sin(t + cx), cy, r, r * 0.85)
        ctx.set_source_rgb(*hexc("#4E9A3E"))
        ctx.fill()
    for i in range(14):                                    # round kadamb flowers
        ell(ctx, -180 + 360 * rnd(i, 1), -480 + 300 * rnd(i, 2), 14, 14)
        ctx.set_source_rgb(*hexc("#F7D84A"))
        ctx.fill()
    ctx.restore()


def braj_meadow(ctx, t, w=1080, h=1920, river=True, sun=True):
    _sky(ctx, w, h, [(0, "#8FD3F5"), (0.45, "#CDEBF7"), (0.6, "#F7E7B8")])
    if sun:
        glow(ctx, 860, 360, 220, hexc("#FFE08A"), 0.7)
        ell(ctx, 860, 360, 70, 70)
        ctx.set_source_rgb(*hexc("#FFE89A"))
        ctx.fill()
    for i in range(3):                                      # clouds drifting
        cx = (150 + 380 * i + 14 * t) % (w + 300) - 150
        for dx, r in ((-50, 40), (0, 56), (50, 40)):
            ell(ctx, cx + dx, 250 + 60 * i, r * 1.3, r)
            ctx.set_source_rgba(1, 1, 1, 0.9)
            ctx.fill()
    ctx.move_to(-200, 860)                                  # Govardhan-like hills
    ctx.curve_to(200, 700, 420, 760, 600, 850)
    ctx.curve_to(780, 760, 1000, 720, w + 200, 860)
    ctx.line_to(w + 200, 1000)
    ctx.line_to(-200, 1000)
    ctx.close_path()
    fill_line(ctx, hexc("#8CC46A"))
    if river:
        ctx.rectangle(-200, 930, w + 400, 120)              # Yamuna
        ctx.set_source_rgb(*hexc("#3F7FD0"))
        ctx.fill()
        for i in range(10):
            xx = (i * 140 + 40 * t) % (w + 200) - 100
            ctx.move_to(xx, 970 + 30 * (i % 3))
            ctx.line_to(xx + 60, 970 + 30 * (i % 3))
            ctx.set_source_rgba(1, 1, 1, 0.6)
            ctx.set_line_width(5)
            ctx.stroke()
    ctx.rectangle(-200, 1040, w + 400, h)                    # grass to the bottom edge
    ctx.set_source_rgb(*hexc("#9BD26E"))
    ctx.fill()
    for i in range(70):
        gx, gy = rnd(i, 3) * w, 1080 + rnd(i, 4) * (h - 1100)
        ctx.move_to(gx, gy)
        ctx.line_to(gx - 6, gy - 22)
        ctx.move_to(gx, gy)
        ctx.line_to(gx + 8, gy - 20)
        ctx.set_source_rgba(0.25, 0.5, 0.2, 0.55)
        ctx.set_line_width(4)
        ctx.stroke()
    for i in range(12):
        ell(ctx, rnd(i, 5) * w, 1120 + rnd(i, 6) * 700, 9, 9)
        ctx.set_source_rgb(*hexc("#F7D84A" if i % 2 else "#FFFFFF"))
        ctx.fill()


def van(ctx, t, w=1080, h=1920):
    _sky(ctx, w, h, [(0, "#6FB86A"), (0.5, "#A9D88A"), (1, "#5E8F3E")])
    for layer, (col, y0, n) in enumerate((("#3E7A3A", 760, 6), ("#4E9A3E", 900, 5))):
        for i in range(n):
            x = -100 + i * (w + 200) / (n - 1) + 60 * rnd(i, layer)
            poly(ctx, [(x - 24, y0 + 300), (x + 24, y0 + 300), (x + 16, y0), (x - 16, y0)], hexc("#6B4423"), LW * 0.8)
            ell(ctx, x, y0 - 60, 150, 190)
            fill_line(ctx, hexc(col))
    ctx.rectangle(-200, 1180, w + 400, h)
    ctx.set_source_rgb(*hexc("#8CBF5A"))
    ctx.fill()
    for i in range(20):                                    # forest path
        ell(ctx, 540 + 260 * math.sin(i * 0.5), 1900 - i * 40, 150 - i * 5, 30)
        ctx.set_source_rgba(0.85, 0.7, 0.45, 0.9)
        ctx.fill()


def gokul_shaam(ctx, t, w=1080, h=1920):
    _sky(ctx, w, h, [(0, "#3A3C8A"), (0.3, "#D8587A"), (0.5, "#F7A65A"), (0.62, "#F7D08A")])
    glow(ctx, 540, 900, 300, hexc("#FFB347"), 0.6)
    ell(ctx, 540, 900, 90, 90)
    ctx.set_source_rgb(*hexc("#FFD06A"))
    ctx.fill()
    for i, x in enumerate((60, 300, 780, 1010)):            # mud huts with thatch
        yb = 1120
        poly(ctx, [(x - 110, yb), (x + 110, yb), (x + 110, yb - 200), (x - 110, yb - 200)], hexc("#C88A5A"))
        poly(ctx, [(x - 140, yb - 190), (x + 140, yb - 190), (x, yb - 330)], hexc("#B8913A"))
        poly(ctx, [(x - 30, yb), (x + 30, yb), (x + 30, yb - 110), (x - 30, yb - 110)], hexc("#5A3A22"), LW * 0.7)
        ell(ctx, x + 70, yb - 120, 12, 12)                 # a little diya in the niche
        ctx.set_source_rgb(*hexc("#FFD15C"))
        ctx.fill()
    ctx.rectangle(-200, 1100, w + 400, h)
    ctx.set_source_rgb(*hexc("#C9925E"))
    ctx.fill()
    for i in range(30):                                     # dust of the cows coming home (godhuli)
        q = (t * 0.2 + rnd(i, 1)) % 1
        ell(ctx, rnd(i, 2) * w, 1180 + 120 * rnd(i, 3) - 40 * q, 60 * (0.5 + q), 24 * (0.5 + q))
        ctx.set_source_rgba(1, 0.85, 0.6, 0.25 * (1 - q))
        ctx.fill()


def sky_lok(ctx, t, w=1080, h=1920):
    _sky(ctx, w, h, [(0, "#F7C86A"), (0.5, "#FBE6B0"), (1, "#F7D08A")])
    for i in range(16):                                     # rays
        an = i * math.pi / 8 + t * 0.05
        ctx.move_to(540, 700)
        ctx.line_to(540 + 1600 * math.cos(an - 0.05), 700 + 1600 * math.sin(an - 0.05))
        ctx.line_to(540 + 1600 * math.cos(an + 0.05), 700 + 1600 * math.sin(an + 0.05))
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.22)
        ctx.fill()
    for i in range(8):
        cx = rnd(i, 1) * w
        cy = 900 + rnd(i, 2) * 900
        for dx, r in ((-80, 60), (0, 90), (80, 60)):
            ell(ctx, cx + dx + 10 * math.sin(t + i), cy, r * 1.4, r)
            ctx.set_source_rgba(1, 1, 1, 0.95)
            ctx.fill()


# ---------------------------------------------------------------- more Braj cast for the long Bal Leela cut

BALRAM_SKIN = hexc("#F4E2C8")


def bal_balram(ctx, x, y, s=1.0, mood="proud", look=(0, 0), flip=False, glow_a=0.4):
    """Dau: fair, blue (neelambar) cloth, no mor-pankh, a little hal (plough) on the shoulder."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.move_to(120, -720)
    ctx.line_to(60, -200)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(16)
    ctx.stroke()
    ctx.move_to(120, -720)
    ctx.line_to(60, -200)
    ctx.set_source_rgb(*hexc("#9A6234"))
    ctx.set_line_width(8)
    ctx.stroke()
    poly(ctx, [(100, -740), (170, -760), (176, -730), (110, -705)], hexc("#B8B8C0"), LW * 0.7)
    ctx.restore()
    bal_kanha(ctx, x, y, s, mood=mood, flute=False, glow=glow_a, flip=flip, look=look, skin=BALRAM_SKIN,
              dhoti=hexc("#3466C8"), feather=False)


def chaturbhuj(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Four-armed Vishnu form of a boy: extra arms with spinning chakra and shankh, crown without mor-pankh."""
    ctx.save()
    if a < 1.0:
        ctx.push_group()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -420, 420, hexc("#FFE08A"), 0.6)
    sk = hexc("#4F86D6")
    for side in (-1, 1):
        limb(ctx, [(side * 50, -280), (side * 150, -380), (side * 160, -520)], sk, 22)
    cx, cy = -160, -560                                   # sudarshan chakra
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(t * 4)
    ell(ctx, 0, 0, 52, 52)
    fill_line(ctx, GOLD, LW * 0.8)
    for k in range(8):
        an = k * math.pi / 4
        ctx.move_to(0, 0)
        ctx.line_to(52 * math.cos(an), 52 * math.sin(an))
    ctx.set_source_rgb(*hexc("#C88A1E"))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    ctx.move_to(130, -540)                                # shankh
    ctx.curve_to(200, -600, 220, -520, 180, -480)
    ctx.curve_to(150, -470, 120, -500, 130, -540)
    fill_line(ctx, hexc("#FFFDF4"), LW * 0.8)
    ctx.restore()
    bal_kanha(ctx, x, y, s, mood="happy_closed", flute=False, glow=0.0, feather=False)
    if a < 1.0:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


def hans(ctx, x, y, s=1.0, t=0.0, flip=False):
    """Brahma ji's swan (vahan), large enough to carry him."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.move_to(-260, -60)                                # body
    ctx.curve_to(-280, -220, 160, -240, 220, -110)
    ctx.curve_to(240, -40, 120, 0, -60, 0)
    ctx.curve_to(-200, 0, -250, -20, -260, -60)
    fill_line(ctx, hexc("#FFFFFF"))
    ctx.move_to(-120, -160)                               # wing
    ctx.curve_to(-60, -300 - 20 * math.sin(t * 3), 120, -280, 140, -150)
    ctx.curve_to(60, -170, -40, -150, -120, -160)
    fill_line(ctx, hexc("#F1EEE6"), LW * 0.8)
    ctx.move_to(170, -150)                                # neck + head
    ctx.curve_to(260, -260, 180, -360, 240, -420)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(46)
    ctx.stroke()
    ctx.move_to(170, -150)
    ctx.curve_to(260, -260, 180, -360, 240, -420)
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(32)
    ctx.stroke()
    ell(ctx, 250, -430, 34, 28)
    fill_line(ctx, (1, 1, 1))
    poly(ctx, [(276, -440), (330, -428), (276, -414)], hexc("#F29A1E"), LW * 0.6)
    ell(ctx, 254, -438, 6, 6)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    ctx.move_to(-60, -110)                                # a gold saddle cloth
    ctx.curve_to(0, -60, 80, -70, 120, -120)
    ctx.set_source_rgb(*GOLD)
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.restore()


def gufa(ctx, x, y, s=1.0, inside=None, t=0.0):
    """A rock cave in the hill; inside(ctx) draws what Brahma ji hid there (clipped to the mouth)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-420, 0)
    ctx.curve_to(-430, -380, 430, -420, 420, 0)
    ctx.close_path()
    fill_line(ctx, hexc("#9C8670"))
    for (rx, ry, rr) in ((-250, -150, 60), (220, -200, 50), (60, -320, 40)):
        ell(ctx, rx, ry, rr, rr * 0.7)
        ctx.set_source_rgba(0.45, 0.35, 0.28, 0.5)
        ctx.fill()
    ctx.move_to(-220, 0)
    ctx.curve_to(-230, -260, 230, -260, 220, 0)
    ctx.close_path()
    ctx.set_source_rgb(*hexc("#2A2030"))
    ctx.fill_preserve()
    ctx.save()
    ctx.clip()
    glow(ctx, 0, -100, 260, hexc("#FFE08A"), 0.35 + 0.1 * math.sin(t * 3))
    if inside:
        inside(ctx)
    ctx.restore()
    ctx.restore()


def agha(ctx, x, y, s=1.0, t=0.0, free=0.0):
    """Aghasura as a huge green python whose open mouth looks like a cave; free = 0..1 he turns into light (no gore)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if free < 1:
        ctx.push_group()
        pts = [(-700 + k * 40, -90 + 70 * math.sin(k * 0.45 + t * 2)) for k in range(24)]
        for col, w in ((INK, 130), (hexc("#4E9A3E"), 112)):        # smooth thick body
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            ctx.set_source_rgb(*col)
            ctx.set_line_width(w)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
        for k in range(2, 22, 2):                                   # belly spots
            ell(ctx, pts[k][0], pts[k][1] + 20, 18, 12)
            ctx.set_source_rgb(*hexc("#A6D86E"))
            ctx.fill()
        ell(ctx, 260, -200, 240, 190)                               # big head
        fill_line(ctx, hexc("#4E9A3E"))
        ctx.move_to(330, -150)                                      # the cave-like open mouth
        ctx.curve_to(420, -250, 520, -230, 520, -120)
        ctx.curve_to(520, -10, 420, 0, 330, -60)
        ctx.close_path()
        fill_line(ctx, hexc("#5A1424"))
        for k in range(4):                                          # small blunt teeth
            poly(ctx, [(380 + k * 34, -205 + k * 6), (396 + k * 34, -175 + k * 6), (410 + k * 34, -210 + k * 6)],
                 (1, 1, 1), 3)
        for ex in (180, 290):                                       # eyes on top of the head
            ell(ctx, ex, -330, 44, 40)
            fill_line(ctx, hexc("#F7D84A"))
            ell(ctx, ex + 6, -326, 10, 26)
            ctx.set_source_rgb(*INK)
            ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - free)
    if free > 0:                                                    # the jyoti leaves and rises
        glow(ctx, 260, -260 - 700 * free, 220, hexc("#FFE08A"), 0.9 * (1 - abs(free - 0.5)))
        ell(ctx, 260, -260 - 700 * free, 44, 44)
        ctx.set_source_rgba(1, 1, 0.9, 1 - free * 0.6)
        ctx.fill()
    ctx.restore()
