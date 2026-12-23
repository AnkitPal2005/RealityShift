"""Hastinapur kit (16 Dec 2026), shaded like core/murti.py: Duryodhan, Vidur and Vidur's wife, the royal hall with its feast,
Vidur's mud hut inside and outside, and the bananas.

    purush(ctx, x, y, s, t, who, mood)     who: duryodhan | vidur;  joints / kinds / front as in murti.krishna;  down = kneeling
    vidurani(ctx, x, y, s, t, mood, ...)   parivar.maa rig with her own face, hair and green cotton sari"""

import math

import cairo

from core import murti as m
from core import parivar as p
from core.devta import gem, group, smooth
from core.engine import H, W, circle, glow, hexc, lerp, line, rgba, rnd, rrect
from core.kurukshetra import cached, cloud, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, arm, band, belt, dhoti, form, haar, kavach, leg, mix, mukut, seat, soft, stroke, torso, tube, wrap

D_SKIN = (hexc("#E8B084"), hexc("#B87848"), hexc("#5E3218"))
V_SKIN = (hexc("#F0C29A"), hexc("#C98E62"), hexc("#74462C"))
R_SKIN = (hexc("#F6CCA4"), hexc("#D69C70"), hexc("#84502F"))
GREEN = (hexc("#7CC47A"), hexc("#2E7D46"), hexc("#0C3A20"))
MUSTARD = (hexc("#F6C65A"), hexc("#C07C1C"), hexc("#5A3206"))
CREAM = (hexc("#FFFDF2"), hexc("#EADFC4"), hexc("#9A8660"))
WINE = (hexc("#C8506E"), hexc("#7E1638"), hexc("#2C0416"))


# =============================================================================
# Heads
# =============================================================================
def _duryodhan_head(ctx, t):
    """Royal crown, heavy brows already in the mood, upturned moustache, big ear-rings."""
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 53, -32), (d * 58, 4), (d * 68, 40), (d * 60, 78), (d * 44, 70), (d * 45, 30), (d * 42, -4)], hexc("#3A2A26"), p.HAIR, (-60, -40), (60, 70), w=1)
        for k in range(3):
            ctx.move_to(d * (48 + 3 * k), -12 + 8 * k)
            ctx.curve_to(d * (57 + 2 * k), 14 + 8 * k, d * (51 + 3 * k), 36 + 6 * k, d * (55 + 2 * k), 62 + 4 * k)
            stroke(ctx, hexc("#6A5046"), 1.3, 0.5)
        circle(ctx, d * 49, 20, 4.4, GOLD)
        form(ctx, [(d * 49, 22), (d * 58, 34), (d * 49, 50), (d * 40, 34)], GOLD_L, GOLD_D, (40, 20), (60, 50), k=0.2, w=1)
        gem(ctx, d * 49, 35, 4, hexc("#2E9E74"))
        form(ctx, [(0, 25), (d * 10, 23), (d * 22, 28), (d * 33, 22), (d * 39, 11), (d * 37, 25), (d * 27, 35), (d * 12, 33), (0, 30)], hexc("#3A2A26"), hexc("#0C0808"), (0, 20), (0, 36),
             k=0.15, w=0.8)                                                   # the proud moustache
        form(ctx, [(d * 43, 4), (d * 41, 28), (d * 30, 42), (d * 37, 24), (d * 39, 4)], hexc("#3A2A26"), hexc("#15100E"), (30, 4), (44, 42), w=0)
    line(ctx, [(0, -34), (0, -18)], hexc("#D81E2A"), 5)
    m.fringe(ctx, hexc("#3A2A26"), p.HAIR)
    mukut(ctx, h=128, stone="#D8323E")


def _vidur_head(ctx, t):
    """Silver hair tied in a top knot, short silver beard, sandal tilak."""
    w1, w2 = hexc("#F2F2F4"), hexc("#8A8E9C")
    form(ctx, [(-46, 0), (-42, 30), (-26, 56), (0, 70), (26, 56), (42, 30), (46, 0), (36, 22), (20, 29), (0, 27), (-20, 29), (-36, 22)], w1, w2, (-40, 10), (36, 66), k=0.15, w=1.1,
         blobs=[(0, 40, 15, 8, hexc("#5A3A34"), 0.35)])
    for k in range(-5, 6):
        ctx.move_to(k * 6.5, 44 - abs(k) * 2)
        ctx.curve_to(k * 6.5, 52 - abs(k) * 2, k * 5.5, 58 - abs(k) * 2, k * 4.5, 64 - abs(k) * 3.4)
        stroke(ctx, hexc("#7A7E8C"), 1.1, 0.6)
    form(ctx, [(-11, 36), (0, 34), (11, 36), (5, 41), (-5, 41)], hexc("#B8685A"), hexc("#8A4038"), (0, 34), (0, 42), w=0.6)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 12, 25), (d * 25, 33), (d * 20, 36), (d * 9, 33), (0, 31)], w1, w2, (0, 24), (0, 38), w=0.7)
        form(ctx, [(d * 5, -15), (d * 20, -24), (d * 36, -15), (d * 21, -18)], w1, w2, (0, -25), (0, -13), w=0.7)
    form(ctx, [(-20, -84), (-24, -106), (0, -122), (24, -106), (20, -84), (0, -78)], w1, w2, (-20, -116), (22, -84), k=0.17, w=1.2)
    form(ctx, [(-48, -8), (-51, -38), (-34, -70), (0, -84), (34, -70), (51, -38), (48, -8), (43, -28), (28, -47), (0, -53), (-28, -47), (-43, -28)], w1, w2, (-40, -70), (44, -20), k=0.15, w=1.2)
    for k in range(-6, 7):
        ctx.move_to(k * 7.0, -48 + 0.30 * k * k)
        ctx.curve_to(k * 6.4, -62, k * 4, -74, k * 2, -82)
        stroke(ctx, hexc("#7A7E8C"), 1.2, 0.5)
    rrect(ctx, -21, -90, 42, 9, 4)
    rgba(ctx, hexc("#E0762A"))
    ctx.fill()
    for dx in (-6, 6):
        line(ctx, [(dx, -42), (dx * 0.8, -20)], hexc("#FFF0C8"), 3)
    line(ctx, [(0, -40), (0, -20)], hexc("#D8401E"), 3)


def _vidurani_head(ctx, t):
    """Parted black hair, a jasmine string, small nose ring, and the pallu resting on the back of her head."""
    SL, SB, SD = GREEN
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -44), (d * 51, -4), (d * 45, 16), (d * 42, -12), (d * 32, -35), (d * 12, -47), (0, -51)], hexc("#3E2E36"), p.HAIR, (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(4):
            ctx.move_to(d * 2, -58 + 1.8 * k)
            ctx.curve_to(d * (16 + k), -58 + 3 * k, d * (35 + k * 1.5), -47 + 3 * k, d * (45 + k), -10 + 5 * k)
            stroke(ctx, hexc("#6A5460"), 1.2, 0.6)
        circle(ctx, d * 48, 21, 3.6, GOLD)
        ctx.new_sub_path()
        ctx.arc(d * 48, 31, 7.5, 0, math.tau)
        stroke(ctx, GOLD, 3)
    line(ctx, [(0, -60), (0, -48)], hexc("#D81E2A"), 4)
    circle(ctx, 0, -22, 5.2, hexc("#8A0E18"))
    circle(ctx, -0.6, -22.6, 4.3, hexc("#E02834"))
    ctx.new_sub_path()
    ctx.arc(-10, 23, 5, 0, math.tau)
    stroke(ctx, GOLD_L, 1.7)
    edge = [(-60, 84), (-58, 40), (-55, 0), (-50, -46), (-28, -76), (0, -83), (28, -76), (50, -46), (55, 0), (58, 40), (60, 84)]
    outer = [(80, 88), (74, 34), (70, -28), (50, -82), (0, -102), (-50, -82), (-70, -28), (-74, 34), (-80, 88)]
    form(ctx, edge + outer, SL, SD, (-60, -90), (70, 70), k=0.15, w=1.4, blobs=[(-40, -72, 26, 20, hexc("#B8F0A8"), 0.5), (64, 40, 16, 60, SD, 0.8)])
    for w, c in ((7, MUSTARD[2]), (5, MUSTARD[0])):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)
    for k in range(9):                                                        # jasmine in her hair
        an = math.pi * (0.16 + 0.085 * k)
        x, y = 50 * math.cos(an), -10 - 62 * math.sin(an)
        circle(ctx, x + 0.8, y + 1.4, 4.6, hexc("#8A8468"), 0.7)
        for j in range(5):
            circle(ctx, x + 2.6 * math.cos(j * 1.257 + k), y + 2.6 * math.sin(j * 1.257 + k), 2.5, hexc("#FFFEF4"))


p.CAST.update({"duryodhan": (D_SKIN, p.SARI, p.BLOUSE), "vidur": (V_SKIN, p.SARI, p.BLOUSE), "vidurani": (R_SKIN, GREEN, MUSTARD)})
p.WOMEN.add("vidurani")
p.HEADS.update({"duryodhan": _duryodhan_head, "vidur": _vidur_head, "vidurani": _vidurani_head})


def vidurani(ctx, x, y, s, t, mood="smile", **kw):
    p.maa(ctx, x, y + (m.SIT * s if kw.get("sit") else 0), s, t, mood=mood, who="vidurani", **kw)


# =============================================================================
# Men
# =============================================================================
# who wears the royal kavach + cape (a katha may add its own kings, e.g. Ravan)
KINGS = {"duryodhan"}


def purush(ctx, x, y, s, t, who, mood="calm", joints=None, kinds=("relaxed", "relaxed"), front=None, down=False, flip=False, a=1.0, shiver=0.0, robe=None, border=None, **face):
    """robe / border recolour a commoner's cloth (default: Vidur's cream with an orange edge)."""
    CLOTH = robe or CREAM
    king = who in KINGS
    skin = p.CAST[who][0]

    def draw():
        ctx.save()
        ctx.translate(x + shiver * 3 * math.sin(t * 44), y + (226 * s if down else 0))
        ctx.scale(-s if flip else s, s)
        wv = 10 * math.sin(t * 2.0)
        if king:
            L, B, D = WINE
            form(ctx, [(-60, -712), (60, -712), (132 + wv, -360), (156 + wv * 1.6, -130), (40, -160), (-128 + wv, -130), (-108 + wv, -380)], B, D, (-100, -600), (120, -200), k=0.12)
            cloth = (hexc("#FFD98A"), hexc("#D8963A"), hexc("#6E3A0A"))
            bord = hexc("#8A1638")
        else:
            cloth, bord = CLOTH, border or hexc("#E0762A")
        if down:
            for d in (1, -1):
                form(ctx, [(d * 4, -462), (d * 60, -464), (d * 100, -356), (d * 114, -270), (d * 100, -222), (d * 20, -218), (d * 6, -316)], cloth[0] if d < 0 else cloth[1], cloth[2], (-100, -430),
                     (110, -230), k=0.15, inside=lambda d=d: [wrap(ctx, d, i, -496, 104, cloth[2], cloth[0]) for i in range(4)])
                line(ctx, [(d * 18, -223), (d * 60, -221), (d * 100, -225)], bord, 7)
        else:
            for d in (-1, 1):
                leg(ctx, d * 34, skin, d)
            dhoti(ctx, t, *cloth, border=bord)
        torso(ctx, skin, waist=64 if king else 58, sh=98 if king else 86)
        if king:
            ctx.save()
            ctx.translate(0, -590)
            ctx.scale(1.10, 1.03)
            ctx.translate(0, 590)
            kavach(ctx, hexc("#C8445E"), hexc("#3A0618"), hexc("#FFB0B8"))
            ctx.restore()
            belt(ctx, half=70)
            haar(ctx, 46, 9, beads=9)
            haar(ctx, 78, 7, beads=13)
        else:
            rrect(ctx, -62, -462, 124, 22, 8)
            rgba(ctx, bord)
            ctx.fill()
            for k in range(21):                                               # tulsi beads
                an = math.pi * k / 20
                circle(ctx, -46 * math.cos(an), -706 + 118 * math.sin(an) ** 0.8, 5.6, hexc("#4A2410"))
                circle(ctx, -46 * math.cos(an) - 1.4, -707.6 + 118 * math.sin(an) ** 0.8, 2.6, hexc("#B8783E"))

            def folds():
                for k in range(5):
                    ctx.move_to(-88 + 12 * k, -730)
                    ctx.curve_to(-40 + 12 * k, -640, 20 + 10 * k, -540, 60 + 4 * k, -440 + 6 * k)
                    stroke(ctx, CLOTH[2], 4, 0.4)
            form(ctx, [(-96, -712), (-58, -732), (-34, -728), (10, -620), (70, -520), (74, -440), (34, -440), (-30, -540), (-84, -640)], CLOTH[0], mix(CLOTH[1], CLOTH[2], 0.5), (-80, -700), (70, -450),
                 k=0.12, w=1.6, inside=folds)
            for w, c in ((7, hexc("#8A3A10")), (5, bord)):
                ctx.move_to(-36, -728)
                ctx.curve_to(-6, -650, 30, -570, 72, -516)
                stroke(ctx, c, w)
        ctx.save()
        ctx.translate(0, -800)
        ctx.rotate(0.018 * math.sin(t * 1.5))
        p.face(ctx, t, who, mood, **face)
        ctx.restore()
        J = joints or ((-126, -570), (-110, -464), (126, -570), (110, -464))
        sh = 98 if king else 86
        r = (25, 20, 12) if king else (20, 16, 10)
        arm(ctx, (-sh, -686), J[0], J[1], skin, r=r, kind=kinds[0], side=-1 if joints else 1, armlet=king, bangle=king)
        arm(ctx, (sh, -686), J[2], J[3], skin, r=r, kind=kinds[1], side=1 if joints else -1, armlet=king, bangle=king)
        if kinds[0] is None and kinds[1] is None and front is None:
            m.joined_hands(ctx, 0, J[1][1] - 10, skin, 1.1)
        if front:
            front(ctx)
        ctx.restore()
    group(ctx, a, draw)


NAMASTE = ((-120, -570), (-15, -606), (120, -570), (15, -606))


# =============================================================================
# Bananas
# =============================================================================
PEEL = (hexc("#FFE66A"), hexc("#F2B61E"), hexc("#9A5E08"))
PULP = (hexc("#FFFCEA"), hexc("#FBE9B8"), hexc("#D0A862"))


def _curve(ctx, n, r0, skin, bend=26):
    P = [(lerp(-n / 2, n / 2, k / 8), bend * (1 - (k / 4 - 1) ** 2)) for k in range(9)]
    tube(ctx, P, [r0 * v for v in (0.30, 0.74, 0.95, 1, 1, 1, 0.95, 0.74, 0.34)], skin, 14, 1.4)
    return P


def banana(ctx, x, y, s=1.0, ang=0.0, peeled=False):
    """A whole banana, or the soft white fruit, about 120 long at s = 1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    P = _curve(ctx, 120, 17, PULP if peeled else PEEL)
    if peeled:
        for k in range(3):
            smooth(ctx, [(px, py - 7 + 7 * k) for px, py in P[1:-1]], closed=False)
            stroke(ctx, PULP[2], 1.2, 0.4)
    else:
        smooth(ctx, [(px, py + 3) for px, py in P[1:-1]], closed=False)
        stroke(ctx, PEEL[2], 2, 0.5)
        line(ctx, [P[-1], (P[-1][0] + 12, P[-1][1] - 12)], hexc("#7A6A1E"), 7)
        circle(ctx, P[0][0], P[0][1], 4, hexc("#3A2408"))
    ctx.restore()


def bunch(ctx, x, y, s=1.0, n=5):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(n):
        banana(ctx, (k - (n - 1) / 2) * 24, 6 * abs(k - (n - 1) / 2), 1.0, math.pi / 2 - 0.20 * (k - (n - 1) / 2) + math.pi)
    form(ctx, [(-34, -66), (0, -84), (34, -66), (24, -50), (-24, -50)], hexc("#8A7A2A"), hexc("#4A3A0E"), (0, -80), (0, -50), w=1.2)
    ctx.restore()


def peel(ctx, x, y, s=1.0, ang=0.0, t=0.0, bite=0.0):
    """Empty skin held by its stem at (x, y): four limp strips, yellow outside, cream inside. bite 0..1 shortens it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ln = 92 * (1 - 0.55 * bite)
    for k, (dx, inner) in enumerate(((-34, 1), (30, 1), (-12, 0), (13, 0))):
        sw = 3 * math.sin(t * 3 + k * 1.7)
        c = PULP if inner else PEEL
        x1 = dx * 1.15 + sw
        form(ctx, [(-7, 4), (7, 4), (dx * 0.8 + 12, ln * 0.45), (x1 + 9, ln * 0.85), (x1 + 1, ln + 8), (x1 - 8, ln * 0.85), (dx * 0.8 - 11, ln * 0.45)], c[0], mix(c[1], c[2], 0.45),
             (x1 - 12, 0), (x1 + 14, ln), k=0.15, w=1.5, edge=hexc("#6E4206"))
        ctx.move_to(0, 12)
        ctx.curve_to(dx * 0.5, ln * 0.3, dx, ln * 0.6, x1, ln * 0.9)
        stroke(ctx, c[2], 1.4, 0.5)
    tube(ctx, [(0, -20), (0, 8)], [5, 8], (hexc("#D8C04A"), hexc("#9A8A1E"), hexc("#4A3A0A")), 8, 1.2)
    ctx.restore()


# =============================================================================
# The royal hall and its feast
# =============================================================================
def _mahal(ctx):
    g = cairo.LinearGradient(0, -100, 0, 1200)
    for at, c in ((0, "#2A0A1E"), (0.45, "#7A2430"), (1, "#B8603A")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.paint()
    for k in range(3):                                                        # arches open to the night city
        x = 80 + 460 * k
        for o, c in ((34, "#4A1A14"), (26, "#E8B04A"), (14, "#8A4A16"), (0, "#141A46")):
            ctx.move_to(x - 130 - o, 1120)
            ctx.line_to(x - 130 - o, 560)
            ctx.curve_to(x - 130 - o, 440, x - 60, 420 - o, x, 330 - o)
            ctx.curve_to(x + 60, 420 - o, x + 130 + o, 440, x + 130 + o, 560)
            ctx.line_to(x + 130 + o, 1120)
            ctx.close_path()
            if o:
                rgba(ctx, hexc(c))
                ctx.fill()
        ctx.save()
        ctx.clip()
        g = cairo.LinearGradient(0, 330, 0, 1120)
        for at, c in ((0, "#0E1440"), (0.6, "#4A3A8A"), (1, "#D87A5A")):
            g.add_color_stop_rgb(at, *hexc(c)[:3])
        ctx.set_source(g)
        ctx.paint()
        for j in range(24):
            circle(ctx, x - 130 + 260 * rnd(j, k + 1), 340 + 400 * rnd(j, k + 5), 1.5 + 2 * rnd(j, k + 9), hexc("#FFF4D0"), 0.8)
        for j in range(5):                                                    # domes of Hastinapur
            dx, dy, r = x - 130 + 65 * j, 1010 + 30 * rnd(j, k), 34 + 18 * rnd(j, k + 3)
            ctx.move_to(dx - r, dy)
            ctx.curve_to(dx - r * 1.2, dy - r * 1.1, dx - 6, dy - r * 1.3, dx, dy - r * 2.1)
            ctx.curve_to(dx + 6, dy - r * 1.3, dx + r * 1.2, dy - r * 1.1, dx + r, dy)
            ctx.line_to(dx + r, 1130)
            ctx.line_to(dx - r, 1130)
            ctx.close_path()
            rgba(ctx, hexc("#2A1C4A"))
            ctx.fill()
            soft(ctx, dx, dy + 40, 8, 14, hexc("#FFC45A"), 0.9)
        ctx.restore()
    for k in range(4):                                                        # carved pillars
        x = -150 + 460 * k
        g = cairo.LinearGradient(x - 44, 0, x + 44, 0)
        for at, c in ((0, "#F0B45A"), (0.3, "#FFE2A0"), (0.65, "#B86A2A"), (1, "#5A2210")):
            g.add_color_stop_rgb(at, *hexc(c)[:3])
        ctx.rectangle(x - 42, 120, 84, 1030)
        ctx.set_source(g)
        ctx.fill()
        for j in range(22):
            yy = 210 + 42 * j
            ctx.move_to(x - 42, yy)
            ctx.curve_to(x - 14, yy + 22, x + 14, yy + 22, x + 42, yy)
            stroke(ctx, hexc("#7A3A14"), 4, 0.45)
        for yy, w, h in ((150, 148, 44), (200, 116, 22), (1040, 120, 26), (1080, 150, 54)):
            rrect(ctx, x - w / 2, yy, w, h, 10)
            ctx.set_source(g)
            ctx.fill_preserve()
            stroke(ctx, hexc("#4A1E0A"), 3)
            for j in range(5):
                gem(ctx, x - w / 2 + w * (j + .5) / 5, yy + h / 2, 5, hexc("#D8323E") if j % 2 else hexc("#2E9E74"))
    for k in range(7):                                                        # swagged silk along the ceiling
        x = -60 + 200 * k
        form(ctx, [(x - 104, -100), (x + 104, -100), (x + 100, 90), (x + 54, 160), (x, 184), (x - 54, 160), (x - 100, 90)], WINE[0], WINE[2], (x - 90, -40), (x + 90, 170), k=0.14, w=2,
             inside=lambda x=x: [(ctx.move_to(x - 100, 80 - 44 * j), ctx.curve_to(x - 50, 170 - 44 * j, x + 50, 170 - 44 * j, x + 100, 80 - 44 * j), stroke(ctx, WINE[2], 7, 0.5)) for j in range(5)])
        ctx.move_to(x - 100, 90)
        ctx.curve_to(x - 50, 206, x + 50, 206, x + 100, 90)
        stroke(ctx, GOLD, 9)
    g = cairo.LinearGradient(0, 1130, 0, H)                                   # polished floor
    for at, c in ((0, "#5A2018"), (0.4, "#8A3A26"), (1, "#2A0A0E")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.rectangle(-100, 1130, W + 200, H)
    ctx.set_source(g)
    ctx.fill()
    for k in range(-9, 10):
        line(ctx, [(540 + k * 78, 1130), (540 + k * 250, H + 80)], hexc("#E8B04A"), 3, 0.25)
    for k in range(6):
        y = 1160 + 46 * k * (1 + 0.4 * k)
        line(ctx, [(-100, y), (W + 100, y)], hexc("#E8B04A"), 2.5, 0.22)
    for k in range(3):
        soft(ctx, 80 + 460 * k, 1260, 150, 120, hexc("#FFB878"), 0.35)


def mahal(ctx, t, dim=0.0):
    stamp(ctx, cached("mahal", _mahal))
    for k in range(3):                                                        # hanging lamps
        x = 310 + 460 * k - 460 * (k == 2) * 2 + (0 if k < 2 else 230)
        line(ctx, [(x, -100), (x, 300)], GOLD_D, 5)
        glow(ctx, x, 330, 200, hexc("#FFC25A"), 0.6 * (1 - dim))
        form(ctx, [(x - 46, 320), (x - 30, 350), (x, 362), (x + 30, 350), (x + 46, 320), (x, 314)], GOLD_L, GOLD_D, (x - 40, 310), (x + 40, 360), w=2)
        for dx in (-26, 0, 26):
            ctx.save()
            ctx.translate(x + dx, 322)
            p.flame(ctx, 38, t, 0, dx)
            ctx.restore()
    if dim > 0:
        ctx.rectangle(-400, -400, W + 800, H + 800)
        rgba(ctx, hexc("#14061A"), dim)
        ctx.fill()


def katori(ctx, x, y, r, food, metal=None, steam=None, t=0.0, seed=0):
    """A golden bowl of food seen from slightly above."""
    L, B, D = metal or (GOLD_L, GOLD, GOLD_D)
    soft(ctx, x + 4, y + r * 0.62, r * 1.3, r * 0.3, (0, 0, 0), 0.5)
    form(ctx, [(x - r, y), (x - r * .78, y + r * .55), (x - r * .4, y + r * .74), (x + r * .4, y + r * .74), (x + r * .78, y + r * .55), (x + r, y)], L, D, (x - r, y), (x + r, y + r * .7), k=0.12, w=1.8,
         blobs=[(x - r * .5, y + r * .3, r * .3, r * .25, (1, 1, .9), 0.7)])
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.40)
    circle(ctx, 0, 0, r, D)
    circle(ctx, 0, -2, r * 0.96, L)
    circle(ctx, 0, 2, r * 0.82, mix(food, (0, 0, 0), 0.35))
    ctx.restore()
    soft(ctx, x, y - 1, r * .80, r * .30, food, 1)
    for k in range(9):
        soft(ctx, x + (rnd(k, seed) - .5) * r * 1.3, y + (rnd(k, seed + 1) - .6) * r * .42, r * .17, r * .12, mix(food, (1, 1, .8), 0.55 * rnd(k, seed + 2)), 0.95)
    if steam:
        for k in range(3):
            q = (t * 0.4 + k / 3 + rnd(seed, 4)) % 1
            soft(ctx, x + 12 * math.sin(q * 6 + k), y - r * .3 - 130 * q, 14 + 18 * q, 26 + 26 * q, (1, 0.97, 0.9), 0.22 * steam * math.sin(math.pi * q))


def laddu(ctx, x, y, r, n=4, c="#F2A01E", metal=None):
    """A pyramid of sweets on a golden stand."""
    L, B, D = metal or (GOLD_L, GOLD, GOLD_D)
    form(ctx, [(x - r * (n * .62 + .5), y), (x + r * (n * .62 + .5), y), (x + r * .6, y + r * .9), (x + r * .9, y + r * 1.6), (x - r * .9, y + r * 1.6), (x - r * .6, y + r * .9)], L, D,
         (x - r * n * .6, y), (x + r * n * .6, y + r), k=0.06, w=1.8)
    c = hexc(c)
    for row in range(n):
        for j in range(n - row):
            xx, yy = x + (j - (n - row - 1) / 2) * r * 1.22, y - r * .55 - row * r * 1.0
            circle(ctx, xx + 1.5, yy + 2, r * .66, mix(c, (0, 0, 0), 0.6))
            circle(ctx, xx, yy, r * .62, c)
            soft(ctx, xx - r * .18, yy - r * .2, r * .42, r * .38, mix(c, (1, 1, .8), 0.7), 0.9)
            soft(ctx, xx + r * .25, yy + r * .3, r * .4, r * .3, mix(c, (0, 0, 0), 0.6), 0.6)
            for q in range(4):
                circle(ctx, xx + (rnd(q, j + row) - .5) * r * .8, yy + (rnd(q, j + row + 4) - .5) * r * .8, r * .06, mix(c, (0.3, 0.05, 0), 0.6))


FOODS = ("#F2C22E", "#E86A1E", "#6FA03A", "#FFF6DC", "#C8381E", "#E8A86A", "#F6E08A", "#8A3A1A")


def bhog(ctx, t, y=1330, rows=3, grey=0.0, steam=1.0):
    """The royal table: rows of golden bowls and sweets on red silk. grey 1 = the gold has lost its shine."""
    def dull(c):
        c = hexc(c) if isinstance(c, str) else c
        v = 0.30 * c[0] + 0.55 * c[1] + 0.15 * c[2]
        return mix(c, (v * 0.75, v * 0.74, v * 0.80), grey)
    metal = tuple(dull(c) for c in (GOLD_L, GOLD, GOLD_D))
    form(ctx, [(-60, y - 60), (1140, y - 60), (1240, H + 60), (-160, H + 60)], dull("#C8283E"), dull("#4A0818"), (200, y), (800, H), k=0.01, w=3)
    line(ctx, [(-70, y - 52), (1150, y - 52)], metal[1], 12)
    for r in range(rows):
        n, sc = 7 - r, 1 + 0.42 * r
        yy = y + 8 + 150 * r * (1 + 0.16 * r)
        for k in range(n):
            x = 540 + (k - (n - 1) / 2) * 172 * sc
            c = dull(FOODS[(k * 3 + r * 5) % 8])
            if (k + r) % 3 == 1:
                laddu(ctx, x, yy + 10, 27 * sc, 4, "#%02x%02x%02x" % tuple(int(255 * v) for v in dull(("#F2A01E", "#FFF0D0", "#E8785A")[(k + r) % 2 + (r > 1)])), metal)
            else:
                katori(ctx, x, yy, 62 * sc, c, metal, steam * (1 - grey), t, k + 9 * r)


# =============================================================================
# Vidur's hut
# =============================================================================
def _mitti(ctx, x0, y0, x1, y1, n, seed):
    for k in range(n):
        c = (0.1, 0.03, 0) if k % 2 else (1, 0.85, 0.6)
        soft(ctx, lerp(x0, x1, rnd(k, seed)), lerp(y0, y1, rnd(k, seed + 1)), 40 + 130 * rnd(k, seed + 2), 24 + 70 * rnd(k, seed + 3), c, 0.07)


def _kutiya(ctx):
    g = cairo.LinearGradient(0, 100, W * 0.4, 1200)
    for at, c in ((0, "#8A4E2A"), (0.45, "#C98850"), (1, "#7A4022")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.paint()
    _mitti(ctx, -80, 200, W + 80, 1150, 90, 3)
    for k in range(13):                                                       # rice-paste drawings
        x = 10 + 90 * k
        ctx.move_to(x - 45, 1010)
        ctx.line_to(x, 960)
        ctx.line_to(x + 45, 1010)
        stroke(ctx, hexc("#FFF2DC"), 5, 0.75)
        circle(ctx, x, 994, 6, hexc("#FFF2DC"), 0.8)
    for y in (940, 1026):
        line(ctx, [(-100, y), (W + 100, y)], hexc("#FFF2DC"), 4, 0.7)
    for j, x in enumerate((440, 520, 600)):                                   # small dancing figures
        y = 880
        for a, b in (((0, 0), (-16, -30)), ((0, 0), (16, -30)), ((-16, -30), (16, -30)), ((0, 0), (-14, 26)), ((0, 0), (14, 26)), ((-14, 26), (14, 26)), ((-12, 26), (-18, 52)), ((12, 26), (18, 52)),
                     ((-16, -30), (-34, -46)), ((16, -30), (34, -10))):
            line(ctx, [(x + a[0], y + a[1]), (x + b[0], y + b[1])], hexc("#FFF2DC"), 3.5, 0.75)
        circle(ctx, x, y - 42, 8, hexc("#FFF2DC"), 0.8)
    for k in range(22):                                                       # thatch and bamboo overhead
        x = -90 + 60 * k
        form(ctx, [(x - 40, -100), (x + 44, -100), (x + 36 + 10 * rnd(k, 1), 150 + 50 * rnd(k, 2)), (x - 6, 180 + 46 * rnd(k, 3)), (x - 34, 140 + 40 * rnd(k, 4))], hexc("#D8A04E"), hexc("#5A3210"),
             (x - 40, -60), (x + 30, 190), k=0.08, w=1.4)
        for j in range(4):
            line(ctx, [(x - 28 + 16 * j, -100), (x - 24 + 15 * j, 140)], hexc("#7A4A18"), 2, 0.5)
    for y, r in ((212, 15), (90, 12)):
        tube(ctx, [(-120, y), (400, y + 5), (W + 120, y - 3)], [r, r, r], (hexc("#D8A85A"), hexc("#8A5A22"), hexc("#3E2208")), 10)
        for k in range(7):
            line(ctx, [(40 + 170 * k, y - r), (40 + 170 * k, y + r + 4)], hexc("#3E2208"), 5, 0.7)
    # the doorway, dusk outside
    for o, c in ((26, "#3E1E0C"), (16, "#8A5426")):
        rrect(ctx, 60 - o, 400 - o, 270 + 2 * o, 760 + o, 10)
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.save()
    ctx.rectangle(60, 400, 270, 750)
    ctx.clip()
    g = cairo.LinearGradient(0, 400, 0, 1150)
    for at, c in ((0, "#3A3A86"), (0.5, "#E07A6A"), (0.75, "#FFC66A"), (1, "#8A5A3A")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.paint()
    circle(ctx, 250, 900, 40, hexc("#FFF0C0"))
    glow(ctx, 250, 900, 200, hexc("#FFD27A"), 0.7)
    form(ctx, [(40, 1000), (130, 930), (230, 980), (350, 930), (350, 1160), (40, 1160)], hexc("#5A5A3E"), hexc("#2A2A1C"), (0, 940), (0, 1150))
    form(ctx, [(150, 1020), (220, 1020), (330, 1160), (70, 1160)], hexc("#E0B07A"), hexc("#8A5A34"), (0, 1020), (0, 1160), k=0.05, w=0)
    ctx.restore()
    tube(ctx, [(820, 600), (930, 602), (1060, 600)], [10, 10, 10], (hexc("#C89050"), hexc("#7A4A1E"), hexc("#3A1E08")), 8)       # shelf with clay pots
    for x, r, c in ((852, 40, "#B85A2E"), (940, 50, "#C87040"), (1024, 38, "#A84E28")):
        form(ctx, [(x - r * .5, 590 - r * 1.75), (x + r * .5, 590 - r * 1.75), (x + r * .42, 590 - r * 1.45), (x + r, 590 - r * .75), (x + r * .6, 588), (x - r * .6, 588), (x - r, 590 - r * .75), (x - r * .42, 590 - r * 1.45)],
             mix(hexc(c), (1, 1, 1), .35), mix(hexc(c), (0, 0, 0), .6), (x - r, 520), (x + r, 590), k=0.14, w=1.8)
        for k in range(-3, 4):
            circle(ctx, x + k * r * .24, 590 - r * .86 + abs(k), 2.6, hexc("#FFF2DC"), 0.85)
    soft(ctx, 540, 1150, 900, 70, (0, 0, 0), 0.55)
    g = cairo.LinearGradient(0, 1140, 0, H)                                   # beaten-earth floor
    for at, c in ((0, "#6A3A1E"), (0.35, "#A2683C"), (1, "#3E1E0E")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.rectangle(-100, 1140, W + 200, H)
    ctx.set_source(g)
    ctx.fill()
    _mitti(ctx, -80, 1180, W + 80, H, 50, 11)
    quad = [(120, 1270), (960, 1270), (1150, 1700), (-70, 1700)]              # woven mat

    def weave():
        for k in range(30):
            u = k / 29
            line(ctx, [(lerp(120, 960, u), 1270), (lerp(-70, 1150, u), 1700)], hexc("#8A5A1E"), 3, 0.55)
        for k in range(17):
            y = 1270 + 430 * (k / 16) ** 1.35
            line(ctx, [(-90, y), (1170, y)], hexc("#FFE8A8") if k % 2 else hexc("#8A5A1E"), 4, 0.5)
    form(ctx, quad, hexc("#E8C276"), hexc("#9A6A2E"), (200, 1270), (900, 1700), k=0.008, w=3, inside=weave)
    for a, b in ((quad[0], quad[1]), (quad[3], quad[2])):
        line(ctx, [a, b], hexc("#B8382A"), 14)


def kutiya(ctx, t, gold=0.0):
    """Inside the hut. gold 1 = filled with divine light."""
    stamp(ctx, cached("kutiya", _kutiya))
    for k in range(3):                                                        # wall niche with a lamp and tulsi
        pass
    form(ctx, [(660, 800), (660, 690), (700, 640), (740, 690), (740, 800)], hexc("#5A2C12"), hexc("#2A1206"), (660, 640), (740, 800), k=0.1, w=3)
    p.diya(ctx, 700, 776, 0.55, t, halo=0.8)
    soft(ctx, 700, 740, 330, 330, hexc("#FFB04A"), 0.40)
    soft(ctx, 200, 1180, 260, 120, hexc("#FFC07A"), 0.35)
    if gold > 0:
        ctx.rectangle(-400, -400, W + 800, H + 800)
        rgba(ctx, hexc("#FFB03A"), 0.20 * gold)
        ctx.fill()


def _gaon(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1150)
    for at, c in ((0, "#1E1E5A"), (0.35, "#6A3E8A"), (0.62, "#E8745E"), (0.85, "#FFC46A"), (1, "#FFDE9A")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.paint()
    for k in range(60):
        circle(ctx, rnd(k, 1) * (W + 200) - 100, rnd(k, 2) * 460, 1.4 + 2 * rnd(k, 3), hexc("#FFF4D0"), 0.7)
    circle(ctx, 250, 880, 78, hexc("#FFF2C8"))
    glow(ctx, 250, 880, 420, hexc("#FFD27A"), 0.8)
    for k in range(4):
        cloud(ctx, 60 + 330 * k, 500 + 130 * rnd(k, 5), 0.8, hexc("#FFD0A0"), hexc("#8A4A8A"), seed=k)
    for pts, a, b in (([(-120, 1000), (160, 900), (460, 960), (760, 880), (1200, 970), (1200, 1200), (-120, 1200)], "#7A5A7A", "#4A3A52"),
                      ([(-120, 1070), (240, 1000), (620, 1040), (980, 990), (1200, 1040), (1200, 1240), (-120, 1240)], "#5E6A42", "#2E3620")):
        form(ctx, pts, hexc(a), hexc(b), (0, 880), (0, 1200), k=0.14, w=0)
    g = cairo.LinearGradient(0, 1110, 0, H)
    for at, c in ((0, "#6A7238"), (0.4, "#4A5428"), (1, "#1C2410")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.rectangle(-100, 1110, W + 200, H)
    ctx.set_source(g)
    ctx.fill()
    form(ctx, [(700, 1150), (810, 1150), (760, 1330), (800, 1560), (1000, H + 100), (80, H + 100), (330, 1560), (560, 1330)], hexc("#E8BE86"), hexc("#7A5030"), (500, 1150), (500, H), k=0.13, w=0)
    for k in range(80):                                                       # grass
        x, y = rnd(k, 21) * (W + 160) - 80, 1150 + rnd(k, 22) * 760
        if abs(x - 560) > 110 + (y - 1150) * 0.45:
            for j in range(4):
                ctx.move_to(x + 7 * j, y)
                ctx.curve_to(x + 7 * j, y - 18, x + 12 * j - 10, y - 32, x + 15 * j - 18, y - 44 - 10 * rnd(k, j))
                stroke(ctx, hexc("#9AAE4E") if j % 2 else hexc("#3A4A1C"), 3.4, 0.85)
    # the hut
    hx, hy = 770, 1150
    form(ctx, [(hx - 220, hy - 300), (hx + 250, hy - 300), (hx + 262, hy + 6), (hx - 232, hy + 6)], hexc("#D89A62"), hexc("#7A4424"), (hx - 220, hy - 250), (hx + 250, hy), k=0.01, w=3)
    for k in range(12):
        x = hx - 204 + 40 * k
        line(ctx, [(x, hy - 24), (x + 20, hy - 52), (x + 40, hy - 24)], hexc("#FFF2DC"), 4, 0.8)
    for o, c in ((14, "#4A2410"), (0, "#FFB85A")):
        rrect(ctx, hx - 66 - o, hy - 238 - o, 132 + 2 * o, 244 + o, 8)
        rgba(ctx, hexc(c))
        ctx.fill()
    glow(ctx, hx, hy - 110, 260, hexc("#FFC25A"), 0.7)
    for side, x in ((-1, hx - 160), (1, hx + 168)):
        rrect(ctx, x - 30, hy - 210, 60, 60, 6)
        rgba(ctx, hexc("#FFC86A"))
        ctx.fill_preserve()
        stroke(ctx, hexc("#4A2410"), 8)
        line(ctx, [(x, hy - 210), (x, hy - 150)], hexc("#4A2410"), 5)
    roof = [(hx - 320, hy - 262), (hx - 150, hy - 430), (hx, hy - 520), (hx + 170, hy - 430), (hx + 345, hy - 262), (hx + 200, hy - 280), (hx, hy - 288), (hx - 180, hy - 280)]

    def straw():
        for k in range(60):
            u = k / 59
            ctx.move_to(hx - 40 + 80 * u, hy - 516)
            ctx.curve_to(hx - 130 + 280 * u, hy - 430, hx - 240 + 500 * u, hy - 340, hx - 330 + 690 * u, hy - 250)
            stroke(ctx, hexc("#FFE09A") if k % 3 == 0 else hexc("#7A4A18"), 3, 0.55)
    form(ctx, roof, hexc("#E8B45E"), hexc("#7A4818"), (hx - 250, hy - 480), (hx + 250, hy - 260), k=0.08, w=3, inside=straw)
    # tulsi on its stand
    tx, ty = 330, 1270
    soft(ctx, tx, ty + 8, 110, 20, (0, 0, 0), 0.45)
    form(ctx, [(tx - 62, ty - 120), (tx + 62, ty - 120), (tx + 50, ty - 100), (tx + 50, ty - 24), (tx + 70, ty), (tx - 70, ty), (tx - 50, ty - 24), (tx - 50, ty - 100)], hexc("#E8905A"), hexc("#7A3416"),
         (tx - 60, ty - 120), (tx + 60, ty), k=0.04, w=2.5)
    for k in range(46):
        an, r = rnd(k, 31) * math.tau, 66 * rnd(k, 32) ** 0.5
        soft(ctx, tx + r * math.cos(an), ty - 180 + r * 0.95 * math.sin(an), 17, 12, hexc("#7AB84A") if k % 3 else hexc("#2E6A2A"), 1, rot=an)
    # old tree
    tube(ctx, [(40, 1330), (30, 1000), (70, 760), (-10, 560)], [54, 40, 32, 20], (hexc("#8A5A3A"), hexc("#4A2A1A"), hexc("#1A0C08")), 14)
    for k in range(60):
        x, y = -90 + 330 * rnd(k, 41), 330 + 400 * rnd(k, 42)
        soft(ctx, x, y, 66, 44, hexc("#2E4A2A") if k % 2 else hexc("#5A7A36"), 0.8)


def gaon(ctx, t):
    """The path to Vidur's hut at dusk."""
    stamp(ctx, cached("gaon", _gaon))
    p.diya(ctx, 330, 1140, 0.5, t, halo=0.7)
    for k in range(16):                                                       # fireflies
        q = t * 0.5 + k
        soft(ctx, rnd(k, 51) * W + 30 * math.sin(q), 1000 + 560 * rnd(k, 52) + 24 * math.cos(q * 1.3), 9, 9, hexc("#FFF08A"), 0.4 + 0.5 * math.sin(t * 3 + k * 2) ** 2)
