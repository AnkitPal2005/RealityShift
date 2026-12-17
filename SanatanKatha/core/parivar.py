"""Ankit, Maa and their home in the shaded art standard of core/murti.py (16 Dec 2026), for the Geeta Niyam series.

Same rig as murti: feet at y = 0, head centre about -800, face +-46 wide so it holds up in close-ups.
    ankit(ctx, x, y, s, t, pose, mood)   pose: stand | carry | hug | paper | namaste | read;  down = 1 on his knees
    maa(ctx, x, y, s, t, pose, mood)     pose: shelter (flame in her palms) | sir (hand on a head to her left) | stand
    room(ctx, t, dark, wind, bolt)       full-bleed home; lamplight() is the candle-light pass over a finished shot"""

import math

import cairo

from core.engine import H, W, circle, clamp, glow, hexc, lerp, line, rgba, rnd, rrect
from core.devta import gem, group, smooth
from core.kurukshetra import cached, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, eye, form, hand, joined_hands, krishna, mix, soft, stroke, tube

ANKIT_SKIN = (hexc("#F0BE94"), hexc("#CB8C60"), hexc("#774529"))
MAA_SKIN = (hexc("#F3C49A"), hexc("#D0946A"), hexc("#7C4A30"))
HAIR = hexc("#17120F")
SHIRT = (hexc("#7DB4E6"), hexc("#2F6FB0"), hexc("#12305A"))
JEANS = (hexc("#5A6684"), hexc("#2E3752"), hexc("#11162A"))
SARI = (hexc("#E8596A"), hexc("#B3202F"), hexc("#520A18"))
BLOUSE = (hexc("#3FB08A"), hexc("#14765A"), hexc("#053528"))

# mood: eye opening, brow lift, worry, frown, mouth opening, mouth bend (+ = corners down)
MOODS = {
    "calm": (0.50, 0, 0, 0, 0.0, -1.0), "sad": (0.36, 0, 5, 0, 0.0, 2.6), "cry": (0.28, 0, 7, 0, 2.2, 3.4),
    "shock": (1.10, 5, 3, 0, 5.5, 1.0), "hope": (0.62, 2, 3, 0, 1.0, -1.6), "smile": (0.34, 1, 1.5, 0, 1.2, -4.2),
    "firm": (0.46, 0, 4.5, 1.0, 0.0, 1.8), "anger": (0.72, -1, 0, 7.0, 0.0, 2.6), "bhav": (0.80, 3, 2.5, 0, 1.4, -3.2), "joy": (0.50, 5, -1.0, 0, 5.5, -5.5),
}
# who -> skin, sari, blouse. A new person also registers hair in HEADS; "maa" alone gets the lines of age.
CAST = {"maa": (MAA_SKIN, SARI, BLOUSE), "ankit": (ANKIT_SKIN, SARI, BLOUSE)}
WOMEN = {"maa"}
HEADS = {}


# =============================================================================
# Faces
# =============================================================================
def face(ctx, t, who, mood="calm", look=(0, 0), tear=0.0, talk=False, lit=0.0):
    """lit = warm light from a flame under the chin."""
    woman = who in WOMEN
    (light, base, dark), SARI, _ = CAST[who]
    wide, up, worry, frown, op, bend = MOODS[mood]
    if talk:
        op = 1.0 + 4.0 * abs(math.sin(t * 10)) * (0.5 + 0.5 * math.sin(t * 3.7))
    if woman:                                                                 # inside of the pallu behind her head
        form(ctx, [(0, -84), (-46, -70), (-68, -24), (-70, 34), (-64, 82), (0, 66), (64, 82), (70, 34), (68, -24), (46, -70)], SARI[1], SARI[2],
             (-60, -60), (60, 80), w=1.4, blobs=[(0, 30, 62, 60, (0.10, 0, 0.03), 0.75)])
    nw = 16 if woman else 20
    neck_pts = [(-nw, 34), (nw, 34), (nw + 3, 66), (nw + 8, 86), (0, 98), (-nw - 8, 86), (-nw - 3, 66)] if woman else [(-nw, 34), (nw, 34), (nw + 3, 66), (nw + 12, 92), (-nw - 12, 92), (-nw - 3, 66)]
    form(ctx, neck_pts, mix(base, light, 0.25) if woman else base, dark, (0, 40), (0, 92),
         blobs=[(0, 46, 26, 14, dark, 0.48 if woman else 0.9), (-8, 72, 6, 18, light, 0.4)], k=0.08, w=0.0 if woman else 1.2)
    for d in (-1, 1):
        form(ctx, [(d * 43, -8), (d * 53, -14), (d * 54, 4), (d * 48, 20), (d * 42, 16)], base, dark, (-50, 0), (54, 20), w=1.1)
    jaw = 3 * op / 5
    jx = 37 if woman else 40
    form(ctx, [(-44, -30), (-46, 0), (-jx, 27), (-22, 47 + jaw), (-9, 56 + jaw), (9, 56 + jaw), (22, 47 + jaw), (jx, 27), (46, 0), (44, -30),
               (28, -58), (-28, -58)], mix(base, light, 0.60), mix(base, dark, 0.30), (-40, -40), (44, 46), k=0.16, w=1.5, blobs=[
        (-16, -30, 34, 20, light, 0.5), (-27, 14, 17, 12, light, 0.62), (27, 14, 15, 11, light, 0.34), (40, 14, 20, 46, dark, 0.58),
        (-44, 22, 12, 34, dark, 0.38), (-27, 33, 15, 10, dark, 0.22), (27, 33, 15, 10, dark, 0.28), (0, 50 + jaw, 16, 8, light, 0.35),
        (-19, -5, 17, 10, dark, 0.34), (19, -5, 17, 10, dark, 0.40), (0, -50, 48, 18, dark, 0.65),
        (-27, 15, 14, 9, (0.92, 0.30, 0.26), 0.26), (27, 15, 14, 9, (0.92, 0.30, 0.26), 0.26)])
    if who == "maa":                                                          # the years on her face
        for d in (-1, 1):
            for pts, w, a in ((((10, 9), (15, 13), (24, 13), (30, 8)), 1.1, 0.28), (((12, 20), (19, 25), (22, 32), (21, 40)), 1.3, 0.24),
                              (((35, 0), (38, 1), (40, 2), (42, 4)), 0.9, 0.3), (((35, -3), (38, -4), (40, -5), (42, -6)), 0.9, 0.3)):
                ctx.move_to(d * pts[0][0], pts[0][1])
                ctx.curve_to(*[v for p in pts[1:] for v in (d * p[0], p[1])])
                stroke(ctx, dark, w, a)
        for j in range(2):
            ctx.move_to(-18, -31 + 5 * j)
            ctx.curve_to(-7, -34 + 5 * j, 7, -34 + 5 * j, 18, -31 + 5 * j)
            stroke(ctx, dark, 0.9, 0.2)
    elif who == "ankit":
        soft(ctx, 0, 46, 30, 12, (0.30, 0.24, 0.24), 0.30)                    # a day-old stubble
    blink = (t * 0.31 + (0.4 if woman else 0)) % 1 > 0.965 and mood != "shock"
    for d in (-1, 1):
        if blink:
            ctx.move_to(d * 19 - 12, -1)
            ctx.curve_to(d * 19 - 5, 4, d * 19 + 5, 4, d * 19 + 12, -1)
            stroke(ctx, hexc("#1A0C0C"), 2.2)
        else:
            eye(ctx, d * 19, -2, d, hexc("#5A3416"), wide, look, w=12.8 if woman else 12.2)
            if mood in ("cry", "sad", "firm") or tear > 0:                    # wet lower lid, reddened
                ctx.move_to(d * 19 - 10, 3.6 + wide * 2)
                ctx.curve_to(d * 19 - 4, 6.4 + wide * 3, d * 19 + 4, 6.4 + wide * 3, d * 19 + 10, 3.2 + wide * 2)
                stroke(ctx, (0.96, 0.98, 1), 1.5, 0.75)
                soft(ctx, d * 19, 9, 13, 5, (0.85, 0.22, 0.20), 0.30)
        inner, outer = -17 - worry - up + frown, -17 + worry * 0.6 - up - frown * 0.3
        th = 2.4 if woman else 4.2
        ctx.move_to(d * 6, inner + 2)
        ctx.curve_to(d * 13, inner - th, d * 25, outer - 6, d * 35, outer + 2)
        ctx.curve_to(d * 25, outer - 1, d * 14, inner + 2, d * 6, inner + 2 + th)
        ctx.close_path()
        rgba(ctx, HAIR)
        ctx.fill()
        if worry or frown:
            ctx.move_to(d * 3.5, -21)
            ctx.curve_to(d * 5, -17, d * 5, -13, d * 4, -10)
            stroke(ctx, dark, 1.3, 0.6)
    soft(ctx, 5, 10, 6, 18, dark, 0.42)                                       # nose
    soft(ctx, -2, 4, 3.4, 18, light, 0.8)
    soft(ctx, -1, 18, 6, 5, light, 0.6)
    for d in (-1, 1):
        ctx.move_to(d * 8, 17)
        ctx.curve_to(d * 10, 21, d * 8, 25, d * 3, 24)
        stroke(ctx, dark, 1.5)
    if woman:
        circle(ctx, -9, 18, 1.7, GOLD_L)
    my, hw = 37, (11.5 if woman else 12.5) - (1.5 if op > 3 else 0)
    if op > 0.3:
        ctx.move_to(-hw, my + bend)
        ctx.curve_to(-5, my - 2, 5, my - 2, hw, my + bend)
        ctx.curve_to(6, my + op * 1.9 + 1, -6, my + op * 1.9 + 1, -hw, my + bend)
        rgba(ctx, hexc("#3A0E10"))
        ctx.fill()
        if op > 1:
            line(ctx, [(-6, my + 0.6), (6, my + 0.6)], hexc("#F4E8DC"), 2.2)
    l1, l2 = (hexc("#A03C3C"), hexc("#CC6660")) if woman else (hexc("#9A4A3A"), hexc("#B86450"))
    for c, pts in ((l1, ((-hw - 1, bend), (-5, -4), (0, -2.6), (5, -4), (hw + 1, bend), (4, -0.2), (-4, -0.2))),
                   (l2, ((-hw, bend + .6), (-5, op * 1.4 + .6), (5, op * 1.4 + .6), (hw, bend + .6), (6, op * 1.5 + 4.8), (-6, op * 1.5 + 4.8)))):
        smooth(ctx, [(x, my + y) for x, y in pts], k=0.12)
        rgba(ctx, c)
        ctx.fill()
    soft(ctx, -2, my + op * 1.5 + 2.8, 5, 1.5, (1, .85, .75), 0.6)
    if mood == "smile":
        for d in (-1, 1):
            ctx.move_to(d * 17, my - 9)
            ctx.curve_to(d * 21, my - 6, d * 21, my - 1, d * 18, my + 2)
            stroke(ctx, dark, 1.3, 0.55)
    if tear > 0:
        for d, dl in ((-1, 0.0), (1, 0.22)):
            q = clamp((tear - dl) / 0.78)
            if q > 0:
                y1 = lerp(6, 43, q)
                line(ctx, [(d * 21, 6), (d * 25, lerp(6, y1, .6)), (d * 25.5, y1)], (0.90, 0.96, 1), 1.8, 0.45)
                soft(ctx, d * 25.5, y1, 4.2, 5.0, (0.95, 0.98, 1), 1.0)
                circle(ctx, d * 25.5 - 0.8, y1 - 1, 1.1, (1, 1, 1))
    if who in HEADS:
        HEADS[who](ctx, t)
    elif woman:
        maa_hair(ctx)
    else:
        ankit_hair(ctx)
    if lit > 0:                                                               # flame light rises from below
        ctx.save()
        smooth(ctx, [(-50, -50), (-46, 0), (-40, 26), (-10, 60), (10, 60), (40, 26), (46, 0), (50, -50), (0, -66)], k=0.16)
        ctx.clip()
        soft(ctx, 0, 46, 60, 62, hexc("#FFB347"), 0.50 * lit)
        soft(ctx, 0, -58, 70, 40, hexc("#1A0A1E"), 0.45 * lit)
        ctx.restore()


def ankit_hair(ctx):
    hi = hexc("#4A3A34")
    form(ctx, [(-47, -6), (-53, -34), (-46, -66), (-22, -86), (10, -90), (38, -78), (52, -50), (49, -8), (44, -26), (38, -42), (26, -36), (18, -46),
               (4, -34), (-4, -46), (-18, -34), (-26, -44), (-38, -30), (-43, -22)], hi, HAIR, (-36, -84), (40, -24), k=0.15, w=1)
    for k in range(13):                                                       # tousled strands
        x0 = -40 + 6.8 * k
        ctx.move_to(x0 * 0.72 + 2, -84 + abs(x0) * 0.28)
        ctx.curve_to(x0 * 0.9 - 5, -70, x0 - 7, -56, x0 * 0.98 - 2, -42 + 4 * math.sin(k * 2.3))
        stroke(ctx, hexc("#7A6256") if k % 3 == 0 else hexc("#30241F"), 1.5, 0.6)
    soft(ctx, -14, -72, 22, 8, hexc("#A08878"), 0.40)


def maa_hair(ctx):
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hexc("#43343A"), HAIR, (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(5):
            ctx.move_to(d * 2, -58 + 1.6 * k)
            ctx.curve_to(d * (16 + k), -58 + 3 * k, d * (34 + k * 1.5), -46 + 3 * k, d * (43 + k), -12 + 5 * k)
            stroke(ctx, hexc("#C8C2C0") if k in (1, 4) else hexc("#5E4C50"), 1.3, 0.65)
        form(ctx, [(d * 47, 16), (d * 54, 24), (d * 47, 40), (d * 40, 24)], GOLD_L, GOLD_D, (40, 14), (56, 42), k=0.2, w=1)
        gem(ctx, d * 47, 26, 3, hexc("#D8323E"))
    line(ctx, [(0, -60), (0, -47)], hexc("#D81E2A"), 4.4)                     # sindoor and bindi
    circle(ctx, 0, -23, 5.0, hexc("#8A0E18"))
    circle(ctx, -0.6, -23.6, 4.2, hexc("#E02834"))
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, SARI[0], SARI[2], (-60, -80), (70, 70), k=0.15, w=1.4, blobs=[(-40, -62, 26, 20, hexc("#FF9AA2"), 0.6), (62, 40, 16, 60, SARI[2], 0.8)])
    for w, c in ((8, GOLD_D), (6, GOLD), (1.8, GOLD_L)):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


# =============================================================================
# Hands and the lamp
# =============================================================================
def flame(ctx, h, t, wind=0.0, seed=0):
    lean = 0.42 * h * wind + 0.05 * h * math.sin(t * 13 + seed)
    for k, c in ((1.0, "#FF6A12"), (0.74, "#FFB02E"), (0.46, "#FFE27A"), (0.24, "#FFFDF0")):
        hh = h * k * (1 + 0.06 * math.sin(t * 17 + seed + k * 4))
        w = h * 0.24 * k ** 0.7
        ctx.move_to(0, 2)
        ctx.curve_to(-w * 1.5, -hh * 0.12, -w * 1.1 + lean * 0.3, -hh * 0.52, lean * k, -hh)
        ctx.curve_to(w * 0.9 + lean * 0.4, -hh * 0.52, w * 1.5, -hh * 0.12, 0, 2)
        ctx.close_path()
        rgba(ctx, hexc(c), 0.93)
        ctx.fill()


def diya(ctx, x, y, s, t, lit=1.0, wind=0.0, halo=0.6, seed=0):
    """Shaded clay lamp, about 100 wide at s = 1. lit 0 leaves only smoke."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if lit > 0.02:
        glow(ctx, 0, -44, 210, hexc("#FFB04A"), halo * lit)
    form(ctx, [(-54, -14), (-46, 10), (-22, 27), (0, 30), (22, 27), (46, 10), (54, -14), (30, -6), (0, -3), (-30, -6)], hexc("#F0A066"),
         hexc("#6E2C12"), (-40, -10), (44, 26), k=0.16, w=2, blobs=[(-24, 6, 20, 10, hexc("#FFD9A8"), 0.6)])
    for k in range(-3, 4):
        circle(ctx, k * 12, 12 - 0.5 * k * k, 2.6, hexc("#FFF0C8"))
    ctx.save()
    ctx.translate(0, -14)
    ctx.scale(1, 0.2)
    circle(ctx, 0, 0, 54, hexc("#B05A2A"))
    circle(ctx, 0, 4, 45, hexc("#FFC860") if lit > 0.02 else hexc("#7A4A1E"))
    ctx.restore()
    line(ctx, [(0, -12), (0, -24)], hexc("#3A2A1E"), 5)
    if lit > 0.02:
        ctx.translate(0, -20)
        flame(ctx, 92 * lit, t, wind, seed)
    else:
        circle(ctx, 0, -25, 3, hexc("#FF6A2A"), 0.6 + 0.4 * math.sin(t * 9))
        for k in range(6):
            q = (t * 0.55 + k / 6) % 1
            soft(ctx, 30 * wind * q + 8 * math.sin(q * 8 + k), -30 - 120 * q, 8 + 14 * q, 14 + 14 * q, hexc("#C8C8D8"), 0.40 * (1 - q))
    ctx.restore()


def cup(ctx, x, y, s, skin, gap=0.0, hot=0.0, bangle=True, front=False):
    """Two palms standing around a flame; the lamp sits at (x, y). front = only the near fingers that hold the bowl."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if hot > 0:
        red = (1.0, 0.36, 0.18)
        skin = (mix(skin[0], (1, 0.70, 0.50), 0.6 * hot), mix(skin[1], red, 0.50 * hot), mix(skin[2], (0.60, 0.05, 0.02), 0.5 * hot))
    for d in (-1, 1):
        g = d * gap
        if not front:
            form(ctx, [(d * 1 + g, 46), (d * 2 + g, 66), (d * 40 + g, 84), (d * 72 + g, 56), (d * 80 + g, 6), (d * 74 + g, -24), (d * 54 + g, -24), (d * 46 + g, 8),
                       (d * 32 + g, 34)], skin[0] if d < 0 else mix(skin[0], skin[1], 0.4), skin[2], (-70, -30), (80, 80), k=0.16, w=1.5,
                 blobs=[(d * 54 + g, 14, 16, 40, skin[0], 0.7), (d * 30 + g, 62, 30, 12, skin[2], 0.35)])
            for k in range(4):                                                # fingers curve in over the flame
                bx, tx = 74 - 7 * k, 40 - 3.5 * k
                top = -92 + 13 * k
                tube(ctx, [(d * bx + g, -16 + 4 * k), (d * (bx + 3) + g, top * 0.52), (d * (bx - 8) + g, top * 0.84), (d * tx + g, top)],
                     [9.5, 9, 8, 6.2], skin, 9, 1.2)
                form(ctx, [(d * (tx + 9) + g, top - 1), (d * (tx + 2) + g, top - 4), (d * (tx - 3) + g, top + 2), (d * (tx + 4) + g, top + 5)],
                     mix(skin[0], (1, 0.85, 0.82), 0.6), mix(skin[0], (1, 0.6, 0.55), 0.4), (0, top - 5), (0, top + 5), w=0.7)
        else:
            tube(ctx, [(d * 66 + g, 46), (d * 50 + g, 36), (d * 34 + g, 20)], [13, 11, 7.5], skin, 12, 1.3)        # thumb on the rim
    ctx.restore()


def held_lamp(ctx, x, y, s, t, skin, lit=1.0, wind=0.0, hot=0.0, halo=0.55, outer=None, outer_gap=0.0):
    """Lamp in two sheltering palms. outer = second pair of hands closing over them (Shri Krishna's)."""
    if outer:
        cup(ctx, x, y + 6 * s, s * 1.30, outer, outer_gap)
    cup(ctx, x, y, s, skin, 4, hot)
    diya(ctx, x, y + 12 * s, s * 0.62, t, lit, wind, halo)
    cup(ctx, x, y, s, skin, 4, hot, front=True)
    if outer:
        cup(ctx, x, y + 14 * s, s * 1.30, outer, outer_gap, front=True)
    if hot > 0:
        for d in (-1, 1):
            soft(ctx, x + d * 50 * s, y - 30 * s, 40 * s, 62 * s, (1.0, 0.30, 0.10), 0.42 * hot)


# =============================================================================
# Figures
# =============================================================================
def kitab(ctx, x, y, s=1.0, ang=0.0, rope=True):
    """Four books tied with a red thread; the knot is at (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if rope:
        for d in (-1, 1):
            line(ctx, [(0, 0), (d * 30, 36)], hexc("#7A0E1A"), 6)
            line(ctx, [(0, 0), (d * 30, 36)], hexc("#E0384A"), 3.4)
    for k, (c, w) in enumerate((("#3E7AB8", 136), ("#D8862A", 122), ("#3E8A5C", 140), ("#8A3E7E", 126))):
        yy, c = 36 + 29 * k, hexc(c)
        form(ctx, [(-w / 2, yy), (w / 2, yy), (w / 2, yy + 28), (-w / 2, yy + 28)], mix(c, (1, 1, 1), 0.28), mix(c, (0, 0, 0), 0.45), (-w / 2, yy), (w / 2, yy + 28),
             k=0.012, w=1.5)
        rrect(ctx, w / 2 - 20, yy + 4, 20, 20, 2)
        rgba(ctx, hexc("#FBF0D2"))
        ctx.fill()
        for j in range(3):
            line(ctx, [(w / 2 - 18, yy + 8 + 6 * j), (w / 2 - 1, yy + 8 + 6 * j)], hexc("#B8A478"), 1.2)
        line(ctx, [(-w / 2 + 12, yy + 6), (-w / 2 + 12, yy + 22)], GOLD_L, 2.5, 0.8)
    for d in (-1, 1):
        line(ctx, [(d * 30, 36), (d * 30, 152)], hexc("#7A0E1A"), 6)
        line(ctx, [(d * 30 - 1, 36), (d * 30 - 1, 152)], hexc("#E0384A"), 3.4)
    ctx.restore()


def open_book(ctx, x, y, s, t, shine=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -30, 250, GOLD_L, 0.55 * shine)
    for d in (-1, 1):
        form(ctx, [(0, 10), (d * 60, -14), (d * 128, -20), (d * 134, 18), (d * 64, 26), (0, 40)], hexc("#C8323E"), hexc("#5A0A18"), (-120, -20), (120, 40), k=0.06)
        for j in range(3):
            o = 5 * (2 - j)
            form(ctx, [(0, -10 + o), (d * 30, -32 + o), (d * 80, -36 + o), (d * 124, -26 + o), (d * 126, 6 + o), (d * 70, 0 + o), (d * 30, 4 + o), (0, 24 + o)],
                 hexc("#FFFDF0"), hexc("#E2C890"), (d * 120, -30), (0, 10), k=0.12, w=1)
        for j in range(5):
            ctx.move_to(d * 16, -14 + 6 * j)
            ctx.curve_to(d * 40, -28 + 6 * j, d * 80, -30 + 6 * j, d * 112, -21 + 5.4 * j)
            stroke(ctx, hexc("#8A6A3A"), 1.8, 0.65)
    ctx.restore()


def shirt(ctx, t):
    L, B, D = SHIRT
    pts = [(-32, -728), (-84, -714), (-100, -684), (-84, -600), (-74, -520), (-76, -418), (76, -418), (74, -520), (84, -600), (100, -684), (84, -714), (32, -728)]

    def checks():
        for k in range(-4, 5):
            for dx, c, w, a in ((0, D, 5, 0.42), (9, hexc("#E8F2FF"), 2, 0.42)):
                ctx.move_to(k * 24 + dx, -740)
                ctx.curve_to(k * 22 + dx, -620, k * 19 + dx, -520, k * 20 + dx, -410)
                stroke(ctx, c, w, a)
        for k in range(13):
            for dy, c, w, a in ((0, D, 5, 0.36), (9, hexc("#E8F2FF"), 2, 0.36)):
                y = -720 + 26 * k + dy
                ctx.move_to(-110, y - 4)
                ctx.curve_to(-40, y + 8, 40, y + 8, 110, y - 4)
                stroke(ctx, c, w, a)
        for x, y, rx, ry, c, a in ((-46, -650, 40, 54, L, 0.55), (72, -560, 34, 150, D, 0.85), (-84, -560, 18, 120, D, 0.45), (0, -700, 60, 24, D, 0.45),
                                   (-20, -470, 50, 18, D, 0.35), (26, -520, 44, 14, D, 0.35), (-24, -540, 30, 12, L, 0.30)):
            soft(ctx, x, y, rx, ry, c, a)

    form(ctx, pts, mix(B, L, 0.45), mix(B, D, 0.55), (-80, -700), (80, -440), k=0.12, w=1.8, inside=checks)
    line(ctx, [(2, -704), (5, -560), (3, -420)], D, 3, 0.8)
    line(ctx, [(-9, -700), (-6, -560), (-8, -420)], L, 1.6, 0.6)
    for k in range(5):
        circle(ctx, -2, -668 + 56 * k, 4.2, hexc("#F4F8FF"))
        circle(ctx, -2, -668 + 56 * k, 1.4, D)
    rrect(ctx, 28, -640, 40, 46, 5)
    rgba(ctx, mix(B, D, 0.25), 0.55)
    ctx.fill_preserve()
    stroke(ctx, D, 1.8, 0.8)
    for d in (-1, 1):                                                         # open collar
        form(ctx, [(d * 2, -694), (d * 14, -738), (d * 36, -744), (d * 50, -716), (d * 24, -682)], L if d < 0 else mix(B, L, .4), B if d < 0 else D, (-40, -740), (46, -684),
             k=0.06, w=1.6)


def fore(ctx, el, wr, cloth, skin, kind="relaxed", side=1, full=0.40, hs=1.0):
    """Forearm out of a rolled cuff, with the hand."""
    end = (lerp(el[0], wr[0], full), lerp(el[1], wr[1], full))
    ang = math.atan2(wr[1] - el[1], wr[0] - el[0])
    tube(ctx, [end, ((end[0] + wr[0]) / 2, (end[1] + wr[1]) / 2), wr], [17, 15, 11], skin, 16, 1.5)
    if kind:
        hand(ctx, wr[0], wr[1], ang + math.pi / 2, skin, kind, hs, side)
    ctx.save()
    ctx.translate(*end)
    ctx.rotate(ang)
    form(ctx, [(-10, -24), (9, -23), (9, 23), (-10, 24)], cloth[0], cloth[2], (0, -24), (0, 24), k=0.06, w=1.4)
    ctx.restore()


def sleeves(ctx, joints, cloth, body, r=(27, 26, 24, 22), full=0.40, hole=76):
    """Both upper sleeves; the chest is painted again over their tops so they grow out of the shoulders."""
    for sh, el, wr in joints:
        end = (lerp(el[0], wr[0], full), lerp(el[1], wr[1], full))
        tube(ctx, [sh, ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2), el, end], r, cloth, 14, 1.8)
        for k in range(3):                                                    # creases at the elbow
            u = 0.80 + 0.09 * k
            x, y = lerp(sh[0], el[0], u), lerp(sh[1], el[1], u)
            line(ctx, [(x - 16, y - 5), (x, y + 2), (x + 15, y - 3)], cloth[2], 1.8, 0.45)
    hole_l = [(-hole + 12, -760), (-hole - 4, -712), (-hole + 4, -672), (-hole - 2, -634)]
    ctx.save()
    ctx.move_to(*hole_l[0])
    for p in hole_l[1:] + [(-x, y) for x, y in hole_l[::-1]]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.clip()
    body()
    ctx.restore()
    for d in (-1, 1):
        smooth(ctx, [(d * -x, y) for x, y in hole_l[1:]], closed=False)
        stroke(ctx, cloth[2], 2.2, 0.75)


def ankit(ctx, x, y, s, t, pose="stand", mood="sad", a=1.0, flip=False, down=0.0, walk=0.0, shiver=0.0, joints=None, kind="relaxed", front=None, **kw):
    """joints = (elbow, wrist) of the screen left arm, mirrored, for any other gesture; front(ctx) draws a prop over the hands."""
    def draw():
        ctx.save()
        ctx.translate(x + shiver * 3 * math.sin(t * 44), y - abs(math.sin(t * 6)) * 9 * s * walk)
        ctx.scale(-s if flip else s, s)
        if down > 0.5:
            for d in (1, -1):
                form(ctx, [(d * 2, -216), (d * 62, -218), (d * 104, -120), (d * 112, -36), (d * 96, 8), (d * 20, 8), (d * 4, -80)], mix(JEANS[1], JEANS[0], .5), JEANS[2],
                     (-100, -200), (100, 0), k=0.15, w=1.8, blobs=[(d * 56 - 10, -70, 40, 46, JEANS[0], 0.8), (d * 16, -50, 22, 90, JEANS[2], 0.8)])
            ctx.translate(0, 226)
        else:
            st = 16 * math.sin(t * 6) * walk
            for d in (1, -1):
                lift = max(0, d * math.sin(t * 6)) * 26 * walk
                tube(ctx, [(d * 34, -440), (d * 38, -240 - lift * 0.4), (d * 38, -34 - lift)], [42, 33, 25], JEANS, 16, 1.8)
                for k in range(3):
                    ctx.move_to(d * 38 - 22, -74 - lift + 14 * k)
                    ctx.curve_to(d * 38 - 8, -66 - lift + 14 * k, d * 38 + 8, -68 - lift + 14 * k, d * 38 + 20, -76 - lift + 14 * k)
                    stroke(ctx, JEANS[2], 2, 0.7)
                form(ctx, [(d * 38 - 22, -30 - lift), (d * 38 + 22, -30 - lift), (d * 46 + 28, -4 - lift), (d * 44 + 18, 8 - lift), (d * 38 - 24, 8 - lift), (d * 38 - 28, -8 - lift)],
                     hexc("#F0F0F4"), hexc("#8A8C9C"), (-40, -30), (60, 8), k=0.12)
            ctx.rotate(0.0006 * st)
        E, F = {"carry": ((-124, -566), (-114, -450)), "hug": ((-122, -570), (4, -562)), "paper": ((-130, -580), (-82, -600)),
                "namaste": ((-122, -568), (-15, -606)), "read": ((-130, -572), (-74, -594))}.get(pose, ((-124, -566), (-114, -450)))
        if joints:
            E, F = joints
        full = 0.40 if pose in ("stand", "carry") else 0.30
        shirt(ctx, t)
        sleeves(ctx, [((d * 88, -684), (-d * E[0], E[1]), (-d * F[0], F[1])) for d in (-1, 1)], SHIRT, lambda: shirt(ctx, t), full=full)
        ctx.save()
        ctx.translate(0, -800 + (4 if mood in ("sad", "cry") else 0))
        ctx.rotate(0.02 * math.sin(t * 1.4) + (0.05 if mood in ("sad", "cry") else 0))
        face(ctx, t, "ankit", mood, **kw)
        ctx.restore()
        def haath(d, kind="relaxed", side=1):
            fore(ctx, (-d * E[0], E[1]), (-d * F[0], F[1]), SHIRT, ANKIT_SKIN, kind, side, full)

        if joints:
            haath(-1, kind, -1)
            haath(1, kind)
        elif pose == "carry":
            haath(-1)
            kitab(ctx, 118, -418, 0.98, 0.07 * math.sin(t * 3) + 0.10 * math.sin(t * 6) * walk)
            haath(1, "fist", -1)
        elif pose == "hug":
            kitab(ctx, 0, -690, 1.05, -0.06, rope=False)
            haath(-1, side=-1)
            ctx.translate(0, 34)
            haath(1)
        elif pose == "paper":
            haath(-1, None)
            haath(1, None)
            marksheet(ctx, 0, -588, 0.94, 0.02 * math.sin(t * 9))
            for d in (-1, 1):
                for k in range(3):
                    tube(ctx, [(d * 84, -618 + 13 * k), (d * 60, -620 + 13 * k)], [7.5, 6.2], ANKIT_SKIN, 8, 1.2)
        elif pose == "read":
            haath(-1, None)
            haath(1, None)
            open_book(ctx, 0, -606, 0.78, t, 0.45)
            for d in (-1, 1):
                for k in range(3):
                    tube(ctx, [(d * 104, -618 + 11 * k), (d * 84, -616 + 11 * k)], [7, 5.8], ANKIT_SKIN, 8, 1.2)
        elif pose == "namaste":
            haath(-1, None)
            haath(1, None)
            joined_hands(ctx, 0, -616, ANKIT_SKIN, 1.12)
        else:
            haath(-1)
            haath(1, side=-1)
        if front:
            front(ctx)
        ctx.restore()
    group(ctx, a, draw)


def marksheet(ctx, x, y, s, ang):
    """The result paper: rows of marks and a red FAIL stamp."""
    from core.engine import CAPTION_FONT, text
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-82, -70), (0, -74), (82, -69), (80, 0), (84, 78), (6, 74), (-80, 80), (-84, 0)], hexc("#FFFDF4"), hexc("#CFC4AE"), (-80, -70), (84, 80), k=0.04, w=1.6)
    text(ctx, "RESULT", 0, -44, 22, hexc("#2A3450"), font=CAPTION_FONT, bold=False)
    for k in range(5):
        line(ctx, [(-62, -22 + 18 * k), (28, -22 + 18 * k)], hexc("#8A90A0"), 3, 0.7)
        line(ctx, [(44, -22 + 18 * k), (62, -22 + 18 * k)], hexc("#C8323E"), 4, 0.8)
    ctx.rotate(-0.22)
    rrect(ctx, -54, -8, 108, 50, 7)
    stroke(ctx, hexc("#D01E2A"), 4.5)
    text(ctx, "FAIL", 0, 17, 46, hexc("#D01E2A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def maa(ctx, x, y, s, t, pose="shelter", mood="sad", a=1.0, flip=False, shiver=0.0, hot=0.0, lit_lamp=1.0, wind=0.0, outer=None, outer_gap=0.0,
        halo=0.55, who="maa", joints=None, kinds=("relaxed", "relaxed"), sit=False, front=None, **kw):
    """joints = (elbow, wrist, elbow, wrist) overrides the pose (screen left arm first); front(ctx) draws a prop over the hands."""
    MAA_SKIN, SARI, BLOUSE = CAST[who]
    L, B, D = SARI

    def draw():
        ctx.save()
        ctx.translate(x + shiver * 2.4 * math.sin(t * 41), y)
        ctx.scale(-s if flip else s, s)
        sway = 5 * math.sin(t * 1.6)
        # falling end of the pallu behind her
        form(ctx, [(50, -724), (92, -700), (118, -560), (126 + sway, -360), (134 + sway, -330 if sit else -200), (84 + sway, -326 if sit else -190), (78, -380), (56, -560)], B, D, (50, -600), (134, -300), k=0.14)

        def pleats():
            for k in range(-3, 4):
                for dx, c, w, al in ((0, D, 7, 0.55), (-6, L, 3, 0.50)):
                    ctx.move_to(k * 13 + dx, -456)
                    ctx.curve_to(k * 17 + dx, -320, k * 25 + dx, -180, k * 29 + dx + sway, -20)
                    stroke(ctx, c, w, al)
            for px in range(-4, 5):
                for py in range(6):
                    circle(ctx, px * 26 + (13 if py % 2 else 0), -400 + 62 * py, 3.4, GOLD_L, 0.75)

        if sit:                                                               # folded legs under the sari
            form(ctx, [(-60, -470), (60, -470), (124, -424), (186, -366), (178, -322), (0, -314), (-178, -322), (-186, -366), (-124, -424)], mix(B, L, 0.45), D,
                 (-120, -450), (120, -320), k=0.15, w=1.8, blobs=[(-110, -396, 60, 34, L, 0.6), (110, -396, 56, 30, L, 0.25), (0, -360, 50, 60, D, 0.6)],
                 inside=lambda: [(ctx.move_to(q * 12, -462), ctx.curve_to(q * 30, -420, q * 46, -380, q * 44, -318), stroke(ctx, D, 5, 0.45)) for q in range(-4, 5)])
            for w, c in ((13, GOLD_D), (9, GOLD), (2, GOLD_L)):
                ctx.move_to(-176, -328)
                ctx.curve_to(-70, -312, 70, -312, 176, -328)
                stroke(ctx, c, w)
        else:
            form(ctx, [(-58, -460), (58, -460), (80, -330), (96, -140), (108 + sway, -14), (0, -4), (-108 + sway, -14), (-96, -140), (-80, -330)], mix(B, L, 0.4), D, (-90, -300), (100, -200),
                 k=0.10, w=1.8, inside=pleats, blobs=[(-44, -280, 30, 170, L, 0.5), (80, -220, 30, 220, D, 0.8)])
            for w, c in ((17, GOLD_D), (13, GOLD), (3, GOLD_L)):
                ctx.move_to(-105 + sway, -26)
                ctx.curve_to(-50, -12, 50, -12, 105 + sway, -26)
                stroke(ctx, c, w)
        def body():
            form(ctx, [(-30, -728), (-78, -712), (-88, -682), (-74, -620), (-62, -556), (-58, -450), (58, -450), (62, -556), (74, -620), (88, -682), (78, -712), (30, -728)], BLOUSE[1], BLOUSE[2],
                 (-70, -700), (70, -500), k=0.13, blobs=[(-40, -650, 34, 40, BLOUSE[0], 0.8), (70, -600, 26, 90, BLOUSE[2], 0.8)])
            form(ctx, [(-28, -730), (0, -700), (28, -730), (22, -690), (0, -672), (-22, -690)], MAA_SKIN[1], MAA_SKIN[2], (-20, -730), (24, -680), w=1)

            def drape():
                for k in range(6):
                    for dy, c, w, al in ((0, D, 6, 0.55), (-5, L, 3, 0.55)):
                        ctx.move_to(90 - 11 * k, -730 + dy)
                        ctx.curve_to(44 - 12 * k, -640 + 10 * k + dy, -20 - 8 * k, -560 + 14 * k + dy, -80, -486 + 12 * k + dy)
                        stroke(ctx, c, w, al)

            form(ctx, [(34, -734), (90, -716), (96, -670), (70, -560), (62, -440), (-64, -440), (-72, -520), (-30, -580), (10, -640)], mix(B, L, 0.35), D, (-40, -640), (90, -480), k=0.12,
                 w=1.8, inside=drape)
            for w, c in ((11, GOLD_D), (8, GOLD), (2, GOLD_L)):                   # gold border of the pallu
                ctx.move_to(34, -732)
                ctx.curve_to(12, -650, -20, -590, -72, -520)
                stroke(ctx, c, w)
            for r, w in ((36, 4), (50, 3)):
                ctx.new_sub_path()
                ctx.arc(0, -734, r, 0.5, math.pi - 0.5)
                stroke(ctx, GOLD, w)

        J = {"shelter": ((-128, -566), (-62, -516), (128, -566), (62, -516)),
             "hold": ((-128, -566), (-42, -548), (128, -566), (42, -548)),
             "sir": ((-166, -764), (-218, -900), (120, -570), (40, -530))}.get(
            pose, ((-118, -566), (-18, -536), (118, -566), (18, -536)))
        J = joints or J
        body()
        sleeves(ctx, [((-80, -684), J[0], J[1]), ((80, -684), J[2], J[3])], BLOUSE, body, r=(24, 22, 20, 18), full=0.0, hole=68)
        ctx.save()
        ctx.translate(0, -800 + (3 if mood in ("sad", "cry", "firm") else 0))
        ctx.rotate(0.015 * math.sin(t * 1.2) + (-0.07 if pose == "sir" else 0))
        face(ctx, t, who, mood, **kw)
        ctx.restore()

        def haath(el, wr, kind, side=1, hs=0.9):
            tube(ctx, [el, (lerp(el[0], wr[0], .4), lerp(el[1], wr[1], .4)), wr], [16, 15, 10], MAA_SKIN, 16, 1.5)
            if kind:
                hand(ctx, wr[0], wr[1], -1.75 if pose == "sir" and wr[0] < 0 else math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2, MAA_SKIN, kind, hs, side)
            an = math.atan2(wr[1] - el[1], wr[0] - el[0])
            ctx.save()
            ctx.translate(lerp(el[0], wr[0], .10), lerp(el[1], wr[1], .10))
            ctx.rotate(an)
            form(ctx, [(-16, -22), (5, -21), (5, 21), (-16, 22)], GOLD_L, GOLD_D, (0, -22), (0, 22), k=0.05, w=1.2)
            ctx.restore()
            an = math.atan2(wr[1] - el[1], wr[0] - el[0])
            for k in range(4):                                                # red and gold bangles
                q = 0.66 + 0.075 * k
                ctx.save()
                ctx.translate(lerp(el[0], wr[0], q), lerp(el[1], wr[1], q))
                ctx.rotate(an)
                rrect(ctx, -3, -15, 6, 30, 3)
                rgba(ctx, GOLD if k % 2 else hexc("#D81E34"))
                ctx.fill_preserve()
                stroke(ctx, hexc("#4A0A0A"), 1)
                ctx.restore()

        if joints:
            haath(J[0], J[1], kinds[0], side=-1)
            haath(J[2], J[3], kinds[1], side=1)
        elif pose == "shelter":
            haath(J[0], J[1], None)
            haath(J[2], J[3], None)
            held_lamp(ctx, 0, -572, 0.86, t, MAA_SKIN, lit_lamp, wind, hot, halo, outer, outer_gap)
        elif pose == "hold":
            haath(J[0], J[1], "relaxed", side=-1, hs=0.85)
            haath(J[2], J[3], "relaxed", side=1, hs=0.85)
            diya(ctx, 0, -556, 0.62, t, lit_lamp, wind, halo)
        elif pose == "sir":
            haath(J[2], J[3], "relaxed", side=-1)
            haath(J[0], J[1], "relaxed", side=1, hs=1.05)
        else:
            haath(J[0], J[1], "relaxed", side=-1)
            haath(J[2], J[3], "relaxed")
        if front:
            front(ctx)
        ctx.restore()
    group(ctx, a, draw)


# =============================================================================
# The home
# =============================================================================
NICHE = (800, 560)


def _room(ctx, night):
    top, mid, low = (("#16243E", "#223A58", "#101A2C") if night else ("#B8743E", "#E8A862", "#9A5A34"))
    g = cairo.LinearGradient(0, 0, W * 0.3, 1200)
    for at, c in ((0, top), (0.5, mid), (1, low)):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.paint()
    for k in range(70):                                                       # old lime plaster
        c = (0, 0, 0) if k % 2 else (1, 0.95, 0.85)
        soft(ctx, rnd(k, 1) * W, rnd(k, 2) * 1150, 60 + 150 * rnd(k, 3), 30 + 90 * rnd(k, 4), c, 0.06)
    for pts in ([(700, 60), (716, 130), (704, 190), (730, 260)], [(40, 800), (66, 850), (54, 910)]):
        line(ctx, pts, (0.1, 0.05, 0.05), 2, 0.35)
    for k in range(10):                                                       # painted border
        x = 54 + 108 * k
        for j in range(6):
            an = j * math.tau / 6
            circle(ctx, x + 11 * math.cos(an), 1002 + 11 * math.sin(an), 6.5, hexc("#F6D898") if not night else hexc("#6E7C90"), 0.85)
        circle(ctx, x, 1002, 5, hexc("#C8402E") if not night else hexc("#4A3448"))
    for y in (970, 1034):
        line(ctx, [(-100, y), (W + 100, y)], hexc("#C8402E") if not night else hexc("#4A3448"), 8, 0.8)
    soft(ctx, 540, 1160, 900, 90, (0, 0, 0), 0.5)
    g = cairo.LinearGradient(0, 1140, 0, H)                                   # floor
    g.add_color_stop_rgb(0, *hexc("#1A1420" if night else "#7A4226")[:3])
    g.add_color_stop_rgb(0.35, *hexc("#33222A" if night else "#B06A3C")[:3])
    g.add_color_stop_rgb(1, *hexc("#0A070C" if night else "#4A2412")[:3])
    ctx.rectangle(-100, 1140, W + 200, H)
    ctx.set_source(g)
    ctx.fill()
    for k in range(-9, 10):
        line(ctx, [(540 + k * 80, 1140), (540 + k * 260, H + 80)], (0.06, 0.02, 0.02), 3, 0.5)
    for k in range(5):
        y = 1180 + 50 * k * (1 + 0.45 * k)
        line(ctx, [(-100, y), (W + 100, y)], (0.06, 0.02, 0.02), 2.5, 0.4)
    form(ctx, [(150, 1250), (930, 1250), (1130, 1640), (-50, 1640)], hexc("#A03A3A" if not night else "#3E1E2E"), hexc("#4A1420" if not night else "#1A0C16"), (200, 1250), (900, 1640), k=0.01, w=3)
    form(ctx, [(196, 1274), (884, 1274), (1040, 1600), (40, 1600)], hexc("#D8A04A" if not night else "#54404A"), hexc("#8A4A2A" if not night else "#2A1A26"), (200, 1250), (900, 1640), k=0.01, w=2)
    form(ctx, [(226, 1292), (854, 1292), (986, 1570), (94, 1570)], hexc("#B04040" if not night else "#42202E"), hexc("#5A1620" if not night else "#1E0E18"), (200, 1250), (900, 1640), k=0.01, w=2)
    ctx.rectangle(-100, 1112, W + 200, 30)
    rgba(ctx, hexc("#5A2E1A" if not night else "#241A26"))
    ctx.fill()
    # window frame
    for o, c in ((22, "#2A140C"), (16, "#7A4A28" if not night else "#3A2A2A")):
        rrect(ctx, 70 - o, 330 - o, 270 + 2 * o, 400 + 2 * o, 8)
        rgba(ctx, hexc(c))
        ctx.fill()
    rrect(ctx, 34, 742, 342, 26, 6)
    rgba(ctx, hexc("#8A5630" if not night else "#42302E"))
    ctx.fill()
    # family photo
    for o, c in ((10, "#3A1C0C"), (5, "#C8923A")):
        rrect(ctx, 468 - o, 386 - o, 120 + 2 * o, 150 + 2 * o, 5)
        rgba(ctx, hexc(c))
        ctx.fill()
    rrect(ctx, 468, 386, 120, 150, 2)
    rgba(ctx, hexc("#E8D6B4" if not night else "#8A7E7A"))
    ctx.fill_preserve()
    ctx.save()
    ctx.clip()
    maa(ctx, 552, 800, 0.40, 0.0, pose="stand", mood="smile")
    ankit(ctx, 506, 812, 0.40, 0.0, mood="smile")
    ctx.restore()
    if night:
        rrect(ctx, 468, 386, 120, 150, 2)
        rgba(ctx, hexc("#101C34"), 0.45)
        ctx.fill()


def niche(ctx, t, a=1.0):
    """Home temple in the wall: Shri Krishna with the flute and one small lamp."""
    x, y = NICHE
    glow(ctx, x, y - 40, 300, hexc("#FFC25A"), 0.60 * a)
    for o, c in ((18, "#3A1A0A"), (12, "#C8862E"), (4, "#7A4216")):
        ctx.move_to(x - 92 - o, y + 130 + o)
        ctx.line_to(x - 92 - o, y - 60)
        ctx.curve_to(x - 92 - o, y - 150, x - 30, y - 168 - o, x, y - 200 - o)
        ctx.curve_to(x + 30, y - 168 - o, x + 92 + o, y - 150, x + 92 + o, y - 60)
        ctx.line_to(x + 92 + o, y + 130 + o)
        ctx.close_path()
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.save()
    ctx.rectangle(x - 90, y - 190, 180, 318)
    ctx.clip()
    soft(ctx, x, y - 20, 130, 190, hexc("#FFD98A"), 0.9)
    krishna(ctx, x, y + 118, 0.265, t, pose="flute")
    ctx.restore()
    rrect(ctx, x - 124, y + 126, 248, 24, 5)
    g = cairo.LinearGradient(0, y + 126, 0, y + 150)
    g.add_color_stop_rgb(0, *GOLD_L[:3])
    g.add_color_stop_rgb(1, *GOLD_D[:3])
    ctx.set_source(g)
    ctx.fill()
    diya(ctx, x - 74, y + 112, 0.42, t, halo=0.5)
    diya(ctx, x + 74, y + 112, 0.42, t + 1, halo=0.5)
    for k in range(11):                                                       # marigold garland
        u = k / 10
        c = hexc("#FF8A1E") if k % 2 else hexc("#FFC62E")
        cx, cy = x - 104 + 208 * u, y - 108 - 70 * math.sin(math.pi * u) * 0.2 + 46 * math.sin(math.pi * u)
        circle(ctx, cx + 1, cy + 2, 11, mix(c, (0, 0, 0), 0.5))
        circle(ctx, cx, cy, 10, c)
        soft(ctx, cx - 3, cy - 3, 5, 5, (1, 1, 0.8), 0.7)


def curtain(ctx, d, t, wind, dark):
    """One curtain; the storm throws it into the room."""
    x0 = 70 if d < 0 else 340
    blow = wind * (190 + 40 * math.sin(t * 6.5 + d))
    L, D = mix(hexc("#F2A24A"), hexc("#5E5470"), dark), mix(hexc("#8A3A16"), hexc("#1C1626"), dark)
    lift = -0.45 * blow
    pts = [(x0 - 44, 300), (x0 + 44, 300), (x0 + 40 + blow * 0.45, 500), (x0 + 56 + blow * 1.1, 700 + lift), (x0 + 30 + blow * 1.35, 800 + lift),
           (x0 - 30 + blow * 1.05, 812 + lift * 0.7), (x0 - 50 + blow * 0.55, 660), (x0 - 46 + blow * 0.15, 480)]

    def folds():
        for k in range(5):
            u = k / 4
            ctx.move_to(x0 - 40 + 80 * u, 296)
            ctx.curve_to(x0 - 42 + 80 * u + blow * 0.2, 480, x0 - 46 + 92 * u + blow * 0.7, 640 + lift * 0.5, x0 - 30 + 60 * u + blow * 1.15, 810 + lift)
            stroke(ctx, D, 10, 0.5)
            ctx.move_to(x0 - 50 + 80 * u, 296)
            ctx.curve_to(x0 - 52 + 80 * u + blow * 0.2, 480, x0 - 56 + 92 * u + blow * 0.7, 640 + lift * 0.5, x0 - 40 + 60 * u + blow * 1.15, 810 + lift)
            stroke(ctx, mix(L, (1, 1, 1), 0.3), 5, 0.5)
    ctx.save()
    ctx.rectangle(-300, 298, W + 600, H)
    ctx.clip()
    form(ctx, pts, L, D, (x0 - 40, 300), (x0 + 60 + blow, 800), k=0.16, w=2, inside=folds)
    ctx.restore()


def room(ctx, t, dark=0.0, wind=0.0, bolt=0.0, altar=1.0):
    stamp(ctx, cached("ghar_day", lambda c: _room(c, False)))
    if dark > 0.01:
        stamp(ctx, cached("ghar_night", lambda c: _room(c, True)), min(1, dark))
    ctx.save()                                                                # what the window shows
    ctx.rectangle(70, 330, 270, 400)
    ctx.clip()
    g = cairo.LinearGradient(0, 330, 0, 730)
    g.add_color_stop_rgb(0, *mix(hexc("#5E4A9A"), hexc("#0A1026"), dark))
    g.add_color_stop_rgb(1, *mix(hexc("#FFB068"), hexc("#2A3A5E"), dark))
    ctx.set_source(g)
    ctx.paint()
    for k in range(5):
        soft(ctx, 60 + 80 * k, 400 + 50 * rnd(k, 8), 110, 40, mix(hexc("#FFD0A0"), hexc("#3A4668"), dark), 0.6)
    form(ctx, [(40, 740), (60, 640), (110, 600), (160, 650), (230, 590), (300, 640), (370, 610), (380, 740)], mix(hexc("#4A3A5E"), hexc("#0E1424"), dark), hexc("#05070E"), (0, 600), (0, 740))
    if bolt > 0:
        rgba(ctx, hexc("#CFE0FF"), 0.75 * bolt)
        ctx.paint()
        for w, c in ((16, hexc("#9AC0FF")), (6, (1, 1, 1))):
            line(ctx, [(230, 320), (190, 420), (236, 450), (170, 560), (204, 590), (160, 730)], c, w, bolt)
    if dark > 0.4:
        for k in range(44):
            q = (t * 1.9 + rnd(k, 1)) % 1
            rx = 40 + rnd(k, 2) * 330 + 70 * q
            line(ctx, [(rx, 320 + q * 430), (rx + 9, 320 + q * 430 + 44)], hexc("#C0D6F4"), 2.4, 0.55 * dark)
    ctx.restore()
    for k in (1, 2, 3):
        for o, c in ((3, hexc("#1E0E08")), (0, hexc("#6A4226"))):
            line(ctx, [(70 + 67.5 * k + o, 330), (70 + 67.5 * k + o, 730)], c, 8)
    if bolt > 0:
        soft(ctx, 205, 560, 700, 800, hexc("#A8C8FF"), 0.40 * bolt)
    if altar > 0:
        niche(ctx, t, altar)
    for d in (-1, 1):
        curtain(ctx, d, t, wind, dark)
    for w, c in ((14, hexc("#5A3010")), (8, hexc("#D8A24A"))):
        line(ctx, [(0, 298), (410, 298)], c, w)
    if wind > 0.05:
        storm(ctx, t, wind)


def storm(ctx, t, wind, n=9, y0=420, y1=1200):
    """Streaks of wind and torn notebook pages."""
    for k in range(14):
        q = (t * (1.0 + 0.5 * rnd(k, 3)) + rnd(k, 4)) % 1
        x, y = lerp(-260, W + 160, q), lerp(y0 - 60, y1, rnd(k, 5))
        line(ctx, [(x, y), (x + 110, y - 12), (x + 230, y + 6)], hexc("#DCE8FA"), 2.6, 0.30 * wind)
    for k in range(n):
        q = (t * (0.5 + 0.25 * rnd(k, 9)) + rnd(k, 6)) % 1
        ctx.save()
        ctx.translate(lerp(90, W + 120, q), lerp(y0, y1, rnd(k, 7)) - 150 * math.sin(math.pi * q))
        ctx.rotate(t * 2.6 + k)
        ctx.scale(1, 0.35 + 0.65 * abs(math.sin(t * 3.4 + k * 2)))
        form(ctx, [(-30, -40), (30, -38), (32, 40), (-28, 38)], hexc("#FFFDF2"), hexc("#B8B4B0"), (-30, -40), (32, 40), k=0.05, w=1.2)
        for j in range(5):
            line(ctx, [(-20, -24 + 12 * j), (20, -23 + 12 * j)], hexc("#7A90B8"), 2, 0.7)
        ctx.restore()


def lamplight(ctx, x, y, r, dark=0.85, tint=(1.0, 0.80, 0.56)):
    """Multiply pass: warm near the flame, deep blue night away from it."""
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_MULTIPLY)
    g = cairo.RadialGradient(x, y, r * 0.10, x, y, r)
    far = mix((1, 1, 1), (0.10, 0.12, 0.24), dark)
    g.add_color_stop_rgb(0, *mix((1, 1, 1), (1.0, 0.95, 0.82), dark))
    g.add_color_stop_rgb(0.45, *mix((1, 1, 1), tint, dark))
    g.add_color_stop_rgb(1, *far)
    ctx.set_source(g)
    ctx.rectangle(-400, -400, W + 800, H + 800)
    ctx.fill()
    ctx.restore()
