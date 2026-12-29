"""Bajrangbali: the muscular Hanuman ji rig (user, 28 Dec 2026: "hanuman ji new banao muscular se").

Same rig units as the murti kit (feet at y = 0, face centre at y = -806), so existing scenes keep their scale; the body is
about 1.6 times as broad. Joints are (left elbow, left wrist, right elbow, right wrist), screen left first.
moods: calm | smile | firm | roar.
"""

import math

import cairo

from core import murti as m
from core.devta import gem
from core.engine import circle, hexc, lerp, line, rgba
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft, stroke

SKIN = (hexc("#FFC27E"), hexc("#E07E34"), hexc("#7C3210"))
CLOTH = (hexc("#FF6A4A"), hexc("#CC2418"), hexc("#560808"))
UTTARIYA = (hexc("#FFD36A"), hexc("#F0901E"), hexc("#8A3A06"))
FUR = (hexc("#8A4A22"), hexc("#30140A"))
MUZZLE = (hexc("#FFE6C0"), hexc("#F0B070"))
SINDOOR = hexc("#E8361A")

SH = (142, -672)
STAND = ((-214, -540), (-206, -410), (214, -540), (206, -410))
HIPS = ((-250, -566), (-112, -478), (250, -566), (112, -478))
BLESS = ((-214, -540), (-206, -410), (222, -590), (238, -738))
FINGER = ((-250, -566), (-112, -478), (206, -590), (268, -710))
GADA = ((-250, -566), (-112, -478), (232, -570), (258, -684))
NAMASTE = ((-206, -566), (-20, -616), (206, -566), (20, -616))
WINDUP = ((-214, -600), (-150, -716), (262, -640), (176, -738))
PUNCH = ((-250, -566), (-130, -520), (262, -662), (398, -664))


def head(ctx, t, mood="calm"):
    """Vanar face with a lion's jaw: fur mane, light heart-shaped muzzle, heavy brows, Ram tilak, royal mukut."""
    hi, lo = FUR
    for d in (-1, 1):                                        # mane to the shoulders
        form(ctx, [(d * 26, -56), (d * 62, -40), (d * 74, 4), (d * 90, 52), (d * 84, 104), (d * 62, 118), (d * 50, 84), (d * 44, 30)], hi, lo, (d * 40, -50), (d * 80, 118),
             k=0.18, w=1.4)
        for k in range(3):
            ctx.move_to(d * (54 + 6 * k), -20 + 10 * k)
            ctx.curve_to(d * (62 + 8 * k), 20, d * (72 + 5 * k), 50, d * (66 + 6 * k), 98 - 8 * k)
            stroke(ctx, mix(hi, (1, 0.8, 0.5), 0.25), 2, 0.55)
        form(ctx, [(d * 46, -18), (d * 64, -26), (d * 74, -8), (d * 66, 14), (d * 48, 16)], SKIN[1], SKIN[2], (d * 46, -24), (d * 72, 16), k=0.2, w=1.4)      # ear
        soft(ctx, d * 60, -5, 8, 11, hexc("#FFB090"), 0.6)
        ctx.new_sub_path()
        ctx.arc(d * 62, 32, 13, 0, math.tau)
        stroke(ctx, GOLD_D, 8)
        ctx.new_sub_path()
        ctx.arc(d * 62, 32, 13, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
        gem(ctx, d * 62, 46, 5, hexc("#D81E24"))
    roar = mood == "roar"
    jaw = 13 if roar else 0
    form(ctx, [(-48, -50), (-54, -8), (-52, 26), (-36, 52 + jaw), (-14, 66 + jaw), (14, 66 + jaw), (36, 52 + jaw), (52, 26), (54, -8), (48, -50), (0, -66)], SKIN[0], SKIN[2],
         (-40, -50), (66, 90), k=0.14, w=1.8, blobs=[(-18, -34, 30, 16, (1, 0.93, 0.78), 0.5), (46, 14, 18, 40, SKIN[2], 0.45)])
    for d in (-1, 1):                                        # fur along the jaw: strong square chin
        form(ctx, [(d * 52, 2), (d * 58, 30), (d * 44, 60 + jaw), (d * 18, 76 + jaw), (d * 0, 80 + jaw), (d * 0, 64 + jaw), (d * 24, 56 + jaw), (d * 40, 36), (d * 46, 12)], hi, lo,
             (d * 50, 0), (0, 80 + jaw), k=0.1, w=1.1)
    # light muzzle: two cheeks meeting under the brow
    form(ctx, [(0, -8), (-16, -10), (-34, 4), (-40, 24), (-28, 46 + jaw), (0, 57 + jaw), (28, 46 + jaw), (40, 24), (34, 4), (16, -10)], *MUZZLE, (-30, -10), (34, 60), k=0.18, w=1.3,
         blobs=[(0, 50 + jaw, 24, 9, SKIN[1], 0.4)])
    for d in (-1, 1):
        soft(ctx, d * 29, 16, 10, 8, hexc("#F08050"), 0.4)
    form(ctx, [(-6, -16), (6, -16), (9, 2), (16, 11), (9, 18), (0, 16), (-9, 18), (-16, 11), (-9, 2)], mix(SKIN[0], MUZZLE[0], 0.4), SKIN[1], (-8, -14), (12, 18), k=0.2, w=1.2)
    for d in (-1, 1):
        m.soft(ctx, d * 7.5, 13.5, 4.2, 2.8, hexc("#3A1006"), 1.0)
    # eyes and brows
    blink = (t * 0.31) % 1 > 0.965 and not roar
    fr = {"calm": 2.5, "smile": 0.0, "firm": 6.0, "roar": 9.0}[mood]
    for d in (-1, 1):
        ex = d * 22
        soft(ctx, ex, -14, 17, 10, SKIN[2], 0.5)
        if blink:
            ctx.move_to(ex - 12, -14)
            ctx.curve_to(ex - 5, -9, ex + 5, -9, ex + 12, -14)
            stroke(ctx, lo, 3)
        else:
            m.eye(ctx, ex, -15, d, hexc("#A85A12"), {"smile": 0.36, "roar": 0.75}.get(mood, 0.45), w=12.5)
        form(ctx, [(d * 5, -25 + fr), (d * 12, -34 + fr * 0.6), (d * 30, -38), (d * 44, -27), (d * 28, -29), (d * 12, -25 + fr * 0.8)], hi, lo, (d * 5, -36), (d * 40, -22), k=0.12, w=0.8)
    if fr >= 6:
        for d in (-1, 1):
            line(ctx, [(d * 4, -26), (d * 5, -16)], SKIN[2], 2, 0.8)
    # mouth
    if roar:
        form(ctx, [(-22, 27), (0, 23), (22, 27), (18, 46), (0, 54), (-18, 46)], hexc("#7A1410"), hexc("#2A0404"), (0, 24), (0, 54), k=0.14, w=1.6)
        form(ctx, [(-18, 27), (0, 24), (18, 27), (14, 32), (-14, 32)], (1, 1, 0.96), hexc("#E0D8C0"), (0, 24), (0, 32), k=0.05, w=0.6)
        for d in (-1, 1):
            form(ctx, [(d * 12, 29), (d * 18, 28), (d * 14, 41)], (1, 1, 0.96), hexc("#D8D0B8"), (0, 28), (0, 41), k=0.03, w=0.6)
    else:
        lift = {"smile": 7, "calm": 3, "firm": -2}[mood]
        ctx.move_to(-20, 33 - lift)
        ctx.curve_to(-9, 38, 9, 38, 20, 33 - lift)
        stroke(ctx, hexc("#6A1C0C"), 3.6)
        soft(ctx, 0, 43, 11, 3, SKIN[1], 0.5)
        if mood == "smile":
            for d in (-1, 1):
                ctx.move_to(d * 22, 21)
                ctx.curve_to(d * 26, 25, d * 26, 30, d * 22, 33)
                stroke(ctx, SKIN[1], 2, 0.8)
    # hair line, tilak, crown
    m.fringe(ctx, hi, lo)
    for d in (-1, 1):
        line(ctx, [(d * 6.5, -46), (d * 5, -26)], hexc("#FFF6DE"), 3.4)
    line(ctx, [(0, -46), (0, -24)], SINDOOR, 4.4)
    ctx.save()
    ctx.scale(1.10, 1.0)
    mukut(ctx, h=112, stone="#E8361A")
    ctx.restore()


def _tail(ctx, t, w=1.0):
    sw = 18 * math.sin(t * 2.4)
    pts = [(-40, -430), (-170, -400), (-262 + sw, -500), (-268 + sw, -660), (-300 + sw * 1.2, -800), (-262 + sw * 1.4, -880), (-222 + sw * 1.4, -838)]
    m.tube(ctx, pts, [24 * w, 23 * w, 21 * w, 19 * w, 17 * w, 15 * w, 13 * w], SKIN, layers=12, edge=1.6)
    form(ctx, [(-246 + sw * 1.4, -860), (-206 + sw * 1.4, -862), (-188 + sw * 1.4, -812), (-212 + sw * 1.4, -790), (-236 + sw * 1.4, -826)], *FUR, (-240, -860), (-200, -790), k=0.2, w=1.2)


def _legs(ctx, t):
    L, B, D = SKIN
    for d in (-1, 1):
        m.tube(ctx, [(d * 50, -440), (d * 78, -340), (d * 74, -238)], [64, 62, 42], SKIN, layers=14)
        m.tube(ctx, [(d * 74, -236), (d * 86, -160), (d * 76, -92), (d * 74, -44)], [37, 45, 30, 24], SKIN, layers=14)
        form(ctx, [(d * 50, -258), (d * 74, -270), (d * 98, -258), (d * 94, -224), (d * 74, -212), (d * 54, -224)], mix(L, B, 0.2), mix(B, D, 0.4), (d * 60, -266), (d * 90, -214), k=0.18, w=1)
        for q in (0, 1):                                     # split of the calf
            ctx.move_to(d * (66 + 24 * q), -196)
            ctx.curve_to(d * (62 + 38 * q), -166, d * (66 + 30 * q), -130, d * (72 + 12 * q), -106)
            stroke(ctx, D, 2.4, 0.45)
        form(ctx, [(d * 50, -46), (d * 98, -46), (d * 112, -16), (d * 120, 2), (d * 46, 2), (d * 48, -20)], L, D, (d * 50, -46), (d * 100, 2), k=0.12, w=1.6)
        for k in range(4):
            line(ctx, [(d * (70 + 13 * k), -12), (d * (72 + 13 * k), 0)], D, 2, 0.7)
        m.band(ctx, d * 74, -62, math.pi / 2, 31, 15, True)
    # short warrior dhoti
    Lc, Bc, Dc = CLOTH
    wv = 7 * math.sin(t * 2.0)
    for d in (1, -1):
        def folds(d=d):
            for k in range(5):
                ctx.move_to(d * (14 + 4 * k), -480)
                ctx.curve_to(d * (40 + 18 * k), -430, d * (56 + 18 * k), -380, d * (40 + 24 * k), -300)
                stroke(ctx, Dc, 5, 0.42)
                ctx.move_to(d * (10 + 4 * k), -480)
                ctx.curve_to(d * (36 + 18 * k), -430, d * (52 + 18 * k), -380, d * (36 + 24 * k), -300)
                stroke(ctx, Lc, 2.4, 0.5)
        form(ctx, [(0, -492), (d * 84, -492), (d * 116, -420), (d * 140, -330), (d * 134, -300), (d * 70, -286), (d * 8, -300)], Lc if d < 0 else Bc, Dc, (d * 10 - 60, -480), (d * 130, -300), k=0.12,
             w=1.8, inside=folds)
        ctx.move_to(d * 10, -306)
        ctx.curve_to(d * 50, -286, d * 100, -292, d * 136, -308)
        stroke(ctx, GOLD_D, 13)
        ctx.move_to(d * 10, -306)
        ctx.curve_to(d * 50, -286, d * 100, -292, d * 136, -308)
        stroke(ctx, GOLD_L, 7)
    form(ctx, [(-30, -486), (30, -486), (40 + wv * 0.4, -330), (28 + wv, -236), (0 + wv, -218), (-28 + wv, -236), (-40 + wv * 0.4, -330)], UTTARIYA[0], UTTARIYA[2], (-30, -480), (36, -230), k=0.1, w=1.8)
    for k in (-1, 0, 1):
        ctx.move_to(k * 13, -480)
        ctx.curve_to(k * 16, -400, k * 18 + wv * 0.5, -320, k * 14 + wv, -240)
        stroke(ctx, UTTARIYA[2], 3, 0.5)


def _torso(ctx):
    L, B, D = SKIN
    dk = mix(D, B, 0.25)
    m.tube(ctx, [(0, -676), (0, -770)], [58, 47], (mix(L, B, 0.5), mix(B, D, 0.35), D), layers=12)
    # traps, lats and the V down to the waist
    form(ctx, [(-44, -752), (-100, -722), (-158, -700), (-172, -650), (-150, -590), (-122, -540), (-88, -478), (88, -478), (122, -540), (150, -590), (172, -650), (158, -700), (100, -722),
               (44, -752)], mix(L, B, 0.35), mix(B, D, 0.55), (-120, -720), (110, -480), k=0.13, w=2)
    for d in (-1, 1):
        for k in range(3):                                   # serratus: finger-like ridges on the ribs
            x, y = d * (112 - 9 * k), -574 + 27 * k
            form(ctx, [(x + d * 14, y - 12), (x - d * 20, y - 2), (x - d * 22, y + 9), (x + d * 9, y + 10)], L, dk, (x, y - 12), (x, y + 12), k=0.2, w=0.6)
    for r in range(4):                                       # abdominals
        y0, w = -592 + 29 * r, 39 - 3 * r
        for d in (-1, 1):
            form(ctx, [(d * 3, y0), (d * w, y0 - 3 + r), (d * (w + 1), y0 + 22), (d * 3, y0 + 25)], L if d < 0 else mix(L, B, 0.45), dk, (d * 4 - 12, y0 - 2), (d * 4 + 16, y0 + 30), k=0.2, w=1)
    for d in (1, -1):                                        # pectorals: big, square, lit from the left
        form(ctx, [(d * 3, -692), (d * 60, -706), (d * 128, -690), (d * 146, -652), (d * 126, -612), (d * 78, -590), (d * 26, -594), (d * 3, -612)], L if d < 0 else mix(L, B, 0.4), D,
             (d * 60 - 60, -704), (d * 60 + 66, -570), k=0.16, w=1.8, blobs=[(d * 64 - 14, -668, 44, 22, (1, 0.93, 0.78), 0.62 if d < 0 else 0.36), (d * 74, -600, 58, 11, D, 0.55)])
        circle(ctx, d * 100, -622, 5.5, mix(D, B, 0.3))
        ctx.move_to(d * 8, -704)
        ctx.curve_to(d * 40, -722, d * 90, -718, d * 132, -702)
        stroke(ctx, dk, 3, 0.7)
    line(ctx, [(0, -690), (0, -500)], dk, 3, 0.75)


def _arm(ctx, d, el, wr, kind, hs):
    L, B, D = SKIN
    sh = (d * SH[0], SH[1])
    mid = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2)
    m.tube(ctx, [sh, mid, el], [48, 50, 33], SKIN, layers=16, edge=1.8)
    a0 = math.atan2(el[1] - sh[1], el[0] - sh[0])
    soft(ctx, mid[0] - 10, mid[1] - 12, 26, 15, (1, 0.93, 0.78), 0.6, a0)                       # biceps shine and its lower line
    nx, ny = -math.sin(a0), math.cos(a0)
    ctx.move_to(lerp(sh[0], el[0], .28) + nx * 14, lerp(sh[1], el[1], .28) + ny * 14)
    ctx.curve_to(mid[0] + nx * 26, mid[1] + ny * 26, mid[0] + nx * 26, mid[1] + ny * 26, lerp(sh[0], el[0], .86) + nx * 8, lerp(sh[1], el[1], .86) + ny * 8)
    stroke(ctx, D, 3, 0.5)
    a1 = math.atan2(wr[1] - el[1], wr[0] - el[0])
    m.tube(ctx, [el, (lerp(el[0], wr[0], .35), lerp(el[1], wr[1], .35)), wr], [33, 40, 24], SKIN, layers=16, edge=1.8)
    for off in (-10, 8):                                     # forearm cords
        ox, oy = -math.sin(a1) * off, math.cos(a1) * off
        line(ctx, [(lerp(el[0], wr[0], .2) + ox, lerp(el[1], wr[1], .2) + oy), (lerp(el[0], wr[0], .62) + ox * 0.6, lerp(el[1], wr[1], .62) + oy * 0.6)], D, 2.4, 0.4)
    # deltoid cap over the joint
    form(ctx, [(sh[0] - d * 40, sh[1] - 34), (sh[0] + d * 6, sh[1] - 50), (sh[0] + d * 46, sh[1] - 24), (sh[0] + d * 52, sh[1] + 20), (sh[0] + d * 22, sh[1] + 46), (sh[0] - d * 20, sh[1] + 30)],
         L, mix(B, D, 0.6), (sh[0] - 44, sh[1] - 46), (sh[0] + 44, sh[1] + 48), k=0.2, w=1.8, blobs=[(sh[0] - 10, sh[1] - 20, 24, 14, (1, 0.93, 0.78), 0.65)])
    m.band(ctx, lerp(sh[0], el[0], .66), lerp(sh[1], el[1], .66), a0, 47, 20, True)
    for u, w in ((0.76, 26), (0.90, 8)):
        m.band(ctx, lerp(el[0], wr[0], u), lerp(el[1], wr[1], u), a1, 31 if u < 0.8 else 29, w, u < 0.8)
    if kind:
        m.hand(ctx, wr[0], wr[1], a1 + math.pi / 2, SKIN, kind, hs, d)


def _ornaments(ctx, t):
    for r, w, y in ((52, 11, -734), (92, 9, -730)):           # two gold haars and a tulsi mala
        for ww, c in ((w + 4, GOLD_D), (w, GOLD), (w * 0.4, GOLD_L)):
            ctx.save()
            ctx.translate(0, y)
            ctx.scale(1, 0.95)
            ctx.new_sub_path()
            ctx.arc(0, 0, r, 0.12, math.pi - 0.12)
            ctx.restore()
            stroke(ctx, c, ww)
    gem(ctx, 0, -734 + 50, 11, hexc("#1E9E5A"))
    form(ctx, [(-24, -648), (24, -648), (16, -614), (0, -598), (-16, -614)], GOLD_L, GOLD_D, (0, -648), (0, -598), k=0.14, w=1.6)
    gem(ctx, 0, -628, 11, hexc("#D81E24"))
    for w, c in ((6, hexc("#A87A3A")), (3.6, hexc("#FFF6DC"))):                                     # janeu
        ctx.move_to(-92, -716)
        ctx.curve_to(-60, -640, 20, -560, 80, -486)
        stroke(ctx, c, w)
    m.belt(ctx, y=-486, half=92)


def draw_gada(ctx, x, y, s, rot):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    form(ctx, [(-13, 90), (13, 90), (13, -230), (-13, -230)], GOLD_L, GOLD_D, (-13, 0), (13, 0), k=0.03, w=1.8)
    for k in range(5):
        m.band(ctx, 0, 70 - 72 * k, math.pi / 2, 18, 9)
    form(ctx, [(-34, -226), (34, -226), (46, -250), (-46, -250)], GOLD_L, GOLD_D, (-40, 0), (40, 0), k=0.08, w=1.6)
    form(ctx, [(-50, -248), (-92, -300), (-92, -360), (-56, -412), (0, -430), (56, -412), (92, -360), (92, -300), (50, -248)], hexc("#FFF0A8"), hexc("#94600A"), (-70, -410), (80, -250), k=0.18, w=2.4,
         blobs=[(-36, -360, 26, 40, (1, 1, 1), 0.6)])
    for k in (-2, -1, 0, 1, 2):
        ctx.move_to(k * 20, -250)
        ctx.curve_to(k * 42, -300, k * 42, -360, k * 16, -424)
        stroke(ctx, hexc("#7A4A06"), 3.4, 0.65)
    form(ctx, [(-16, -426), (0, -474), (16, -426)], GOLD_L, GOLD_D, (0, -474), (0, -426), k=0.06, w=1.6)
    gem(ctx, 0, -334, 16, hexc("#D81E24"))
    ctx.restore()


def bajrang(ctx, x, y, s, t, mood="calm", joints=HIPS, kinds=("fist", "fist"), flip=False, finger=False, gada=False, tail_on=True, lean=0.0, fist=1.5, gada_rot=0.12):
    """fist = size of the right fist (a punch swells it toward the viewer); lean tilts the body about the feet."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    if lean:
        ctx.rotate(lean)
    if tail_on:
        _tail(ctx, t)
    wv = 14 * math.sin(t * 2.2)                              # uttariya streaming behind both shoulders
    for d in (-1, 1):
        form(ctx, [(d * 60, -730), (d * 150, -700), (d * (196 + wv * d * 0.4), -560), (d * 206 + wv, -400), (d * 236 + wv * 1.5, -250), (d * 180 + wv * 1.3, -276), (d * 130 + wv, -400), (d * 96, -560)],
             UTTARIYA[0] if d < 0 else UTTARIYA[1], UTTARIYA[2], (d * 60, -720), (d * 220, -250), k=0.14, w=1.8)
    _legs(ctx, t)
    _torso(ctx)
    _ornaments(ctx, t)
    br = 3 * math.sin(t * 1.9)
    ctx.save()
    ctx.translate(0, -808 + br * 0.5)
    ctx.scale(1.10, 1.10)
    ctx.rotate(0.014 * math.sin(t * 1.5) - lean * 0.6)
    head(ctx, t, mood)
    ctx.restore()
    J = joints
    if gada:
        draw_gada(ctx, J[3][0], J[3][1] - 10, 0.86, gada_rot)
    _arm(ctx, -1, J[0], J[1], kinds[0], 1.5)
    _arm(ctx, 1, J[2], J[3], kinds[1], fist)
    if kinds[0] is None:
        m.joined_hands(ctx, 0, J[1][1] - 12, SKIN, 1.55)
    if finger:
        a = math.atan2(J[3][1] - J[2][1], J[3][0] - J[2][0])
        ux, uy = math.cos(a), math.sin(a)
        wx, wy = J[3]
        m.tube(ctx, [(wx + 26 * ux, wy + 26 * uy), (wx + 60 * ux, wy + 60 * uy), (wx + 92 * ux, wy + 92 * uy)], [13.5, 12, 9.5], SKIN, layers=10)
    ctx.restore()


def finger_tip(x, y, s):
    """Screen position of the raised finger's tip in the FINGER pose (no flip)."""
    a = math.atan2(FINGER[3][1] - FINGER[2][1], FINGER[3][0] - FINGER[2][0])
    return x + s * (FINGER[3][0] + 100 * math.cos(a)), y + s * (FINGER[3][1] + 100 * math.sin(a))
