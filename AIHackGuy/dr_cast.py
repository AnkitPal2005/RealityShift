"""AI Hack Guy cast in the DR shaded kit (core/murti.py + core/parivar.py): the hoodie coder, Chotu, Uncle, his room, the balcony.

Run directly for a 4-shot character sheet. Reels import person(), room(), desk(), balcony(), router()."""
import math
import sys
from pathlib import Path

ROOT = Path(r"C:/Users/WottaCore - 01/Desktop/Youtube-Agent/story-pipeline/SanatanKatha")
sys.path.insert(0, str(ROOT))

import cairo

from core.engine import H, W, circle, clamp, glow, hexc, lerp, line, rgba, rrect
from core.devta import group, smooth
from core import murti as m
from core import parivar as p
from core.kurukshetra import cloud
from core.murti import form, mix, soft, stroke, tube
from kathas.daadi_morpankh import FEET
from kathas.geeta_niyam_07_fal import _contact_shadow

CYAN_L = hexc("#7FF4FF")
# ------------------------------------------------------------------ cast colours
HACK_SKIN = (hexc("#EDB98E"), hexc("#C4865A"), hexc("#6E3E22"))
CHOTU_SKIN = (hexc("#D9A070"), hexc("#A86C40"), hexc("#55301A"))
UNCLE_SKIN = (hexc("#E0A678"), hexc("#B0744A"), hexc("#5E3418"))
HOODIE = (hexc("#FFB04A"), hexc("#F07A12"), hexc("#7A3204"))
TEE = (hexc("#FFE36A"), hexc("#E8B414"), hexc("#7A5604"))
KURTA = (hexc("#FFFFFF"), hexc("#E4E2D8"), hexc("#8A8676"))
JEANS = p.JEANS
SHORTS = (hexc("#6FA0D8"), hexc("#2E5E9E"), hexc("#10284A"))
PAJAMA = (hexc("#FFFFFF"), hexc("#DCDAD0"), hexc("#8A8676"))


# ------------------------------------------------------------------ heads (own face for each person)
def head_hacker(ctx, t):
    """Thick wavy hair with a side fringe, round glasses, glowing over-ear headphones."""
    hi, lo = hexc("#3A2C2E"), hexc("#0C080A")
    form(ctx, [(-50, -4), (-56, -40), (-46, -74), (-18, -96), (16, -98), (46, -82), (58, -48), (52, -4), (46, -30), (34, -50), (10, -56), (-8, -44),
               (-24, -52), (-38, -40), (-44, -20)], hi, lo, (-40, -96), (40, -30), k=0.17, w=1.1)
    for k in range(5):                                                       # fringe sweep across the forehead
        x = -30 + 14 * k
        ctx.move_to(x - 10, -88)
        ctx.curve_to(x + 4, -70, x + 14, -56, x + 22, -46 + 3 * (k % 2))
        stroke(ctx, hexc("#5A4648") if k % 2 else hexc("#1A1214"), 3, 0.7)
    soft(ctx, -10, -82, 26, 9, hexc("#8A7476"), 0.45)
    for d in (-1, 1):                                                         # round glasses
        ctx.new_path()
        ctx.arc(d * 19, -2, 16, 0, math.tau)
        rgba(ctx, (0.80, 0.95, 1.0), 0.16)
        ctx.fill_preserve()
        stroke(ctx, hexc("#141418"), 3.4)
        ctx.new_path()
        ctx.arc(d * 19, -2, 16, math.pi * 1.1, math.pi * 1.45)
        stroke(ctx, (1, 1, 1), 2, 0.75)
        line(ctx, [(d * 35, -4), (d * 46, -8)], hexc("#141418"), 3)
    ctx.move_to(-3, -4)
    ctx.curve_to(-1, -9, 1, -9, 3, -4)
    stroke(ctx, hexc("#141418"), 3)
    ctx.new_path()                                                            # headphone band over the hair
    ctx.arc(0, -10, 66, math.pi * 1.06, math.pi * 1.94)
    stroke(ctx, hexc("#0E1018"), 13)
    ctx.new_path()
    ctx.arc(0, -10, 66, math.pi * 1.10, math.pi * 1.90)
    stroke(ctx, hexc("#3A4256"), 4, 0.8)
    pulse = 0.55 + 0.35 * math.sin(t * 4)
    for d in (-1, 1):
        form(ctx, [(d * 46, -26), (d * 66, -30), (d * 72, 0), (d * 66, 30), (d * 46, 26), (d * 42, 0)], hexc("#2E3446"), hexc("#06080E"), (d * 44, -30), (d * 70, 30),
             k=0.2, w=1.4)
        ctx.save()
        ctx.translate(d * 58, 0)
        ctx.scale(0.5, 1)
        ctx.new_path()
        ctx.arc(0, 0, 22, 0, math.tau)
        ctx.restore()
        stroke(ctx, CYAN_L, 3.5, pulse)
        soft(ctx, d * 58, 0, 20, 30, CYAN_L, 0.25 * pulse)


def head_chotu(ctx, t):
    """Messy spiky kid hair standing up, a missing-tooth grin is in the mouth already; big ears read young."""
    hi, lo = hexc("#2E2220"), hexc("#060404")
    form(ctx, [(-50, -6), (-56, -44), (-40, -80), (-6, -94), (30, -88), (52, -60), (52, -6), (42, -34), (24, -46), (4, -40), (-16, -48), (-34, -36), (-44, -22)],
         hi, lo, (-40, -94), (40, -30), k=0.16, w=1)
    for k in range(9):
        x = -44 + 11 * k
        form(ctx, [(x - 8, -72), (x + 2 - 6 * math.sin(k), -110 - 8 * (k % 3)), (x + 10, -74)], hi, lo, (x, -110), (x, -72), k=0.2, w=0.6)
    soft(ctx, 10, -78, 24, 8, hexc("#7A6460"), 0.4)


def head_uncle(ctx, t):
    """Bald crown, grey side hair, thick grey moustache, reading glasses low on the nose."""
    grey, dk = hexc("#D8D6D2"), hexc("#7A7672")
    soft(ctx, -8, -66, 30, 14, (1, 1, 1), 0.35)                               # shine on the bald top
    for d in (-1, 1):
        form(ctx, [(d * 40, -40), (d * 52, -30), (d * 56, -6), (d * 50, 6), (d * 44, -12), (d * 40, -26)], grey, dk, (d * 40, -40), (d * 56, 6), k=0.2, w=0.8)
        ctx.move_to(d * 2, 28)                                                # moustache
        ctx.curve_to(d * 14, 20, d * 28, 24, d * 34, 36)
        ctx.curve_to(d * 22, 34, d * 10, 33, d * 2, 32)
        ctx.close_path()
        rgba(ctx, grey)
        ctx.fill_preserve()
        stroke(ctx, dk, 1.2, 0.8)
        rrect(ctx, d * 19 - 15, 4, 30, 16, 5)                                 # half-moon readers
        rgba(ctx, (0.9, 0.95, 1), 0.18)
        ctx.fill_preserve()
        stroke(ctx, hexc("#5A3A1A"), 2.6)
    line(ctx, [(-4, 9), (4, 9)], hexc("#5A3A1A"), 2.6)
    for d in (-1, 1):                                                         # grey brows over the face brows
        line(ctx, [(d * 8, -22), (d * 22, -27), (d * 34, -22)], grey, 4.5)
    circle(ctx, 0, -40, 4, hexc("#D81E2A"))                                   # small tilak


p.CAST.update({"hacker": (HACK_SKIN, p.SARI, p.BLOUSE), "chotu": (CHOTU_SKIN, p.SARI, p.BLOUSE), "uncle": (UNCLE_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"hacker": head_hacker, "chotu": head_chotu, "uncle": head_uncle})


# ------------------------------------------------------------------ clothes
def hoodie(ctx, t):
    L, B, D = HOODIE
    pts = [(-34, -730), (-90, -716), (-106, -684), (-92, -600), (-84, -500), (-90, -410), (90, -410), (84, -500), (92, -600), (106, -684), (90, -716), (34, -730)]

    def inside():
        for x, y, rx, ry, c, a in ((-50, -650, 44, 56, L, 0.55), (76, -560, 34, 150, D, 0.8), (-88, -560, 18, 120, D, 0.4), (0, -710, 70, 26, D, 0.5)):
            soft(ctx, x, y, rx, ry, c, a)
        for k in range(4):                                                    # soft fabric folds
            ctx.move_to(-60 + 36 * k, -470)
            ctx.curve_to(-58 + 36 * k, -520, -50 + 34 * k, -560, -54 + 34 * k, -600)
            stroke(ctx, D, 2, 0.25)

    form(ctx, pts, mix(B, L, 0.40), mix(B, D, 0.55), (-80, -700), (80, -440), k=0.13, w=1.8, inside=inside)
    form(ctx, [(-92, -440), (92, -440), (90, -404), (-90, -404)], mix(B, D, 0.2), D, (0, -440), (0, -404), k=0.04, w=1.5)   # ribbed hem
    for k in range(18):
        line(ctx, [(-86 + 10 * k, -436), (-86 + 10 * k, -408)], D, 1.2, 0.4)
    form(ctx, [(-62, -540), (62, -540), (76, -450), (-76, -450)], mix(B, L, 0.2), D, (0, -540), (0, -450), k=0.08, w=1.5)   # kangaroo pocket
    form(ctx, [(-50, -744), (-30, -770), (30, -770), (50, -744), (34, -716), (0, -700), (-34, -716)], mix(B, D, 0.3), D, (0, -770), (0, -700), k=0.14, w=1.6)  # hood ring
    for d in (-1, 1):                                                         # drawstrings with metal tips
        line(ctx, [(d * 14, -712), (d * 18, -660), (d * 14, -610)], hexc("#FFF6E8"), 4)
        rrect(ctx, d * 14 - 3.5, -612, 7, 14, 3)
        rgba(ctx, hexc("#C8CCD4"))
        ctx.fill()
    for pts2 in (((-30, -600), (-44, -586), (-30, -572)), ((-8, -568), (6, -604)), ((22, -600), (36, -586), (22, -572))):   # </> logo
        line(ctx, list(pts2), hexc("#3A1402"), 7, 0.6)
        line(ctx, list(pts2), (1, 1, 1), 4)


def tee(ctx, t):
    L, B, D = TEE
    pts = [(-30, -728), (-82, -714), (-98, -684), (-82, -600), (-74, -520), (-78, -430), (78, -430), (74, -520), (82, -600), (98, -684), (82, -714), (30, -728)]
    form(ctx, pts, mix(B, L, 0.45), mix(B, D, 0.5), (-80, -700), (80, -440), k=0.12, w=1.8,
         inside=lambda: [soft(ctx, x, y, rx, ry, c, a) for x, y, rx, ry, c, a in ((-46, -650, 40, 54, L, 0.6), (70, -560, 30, 140, D, 0.7))])
    ctx.new_path()
    ctx.arc(0, -726, 30, 0.1, math.pi - 0.1)
    stroke(ctx, D, 5)
    circle(ctx, 0, -590, 34, hexc("#E83A3A"))                                 # cricket ball print
    ctx.new_path()
    ctx.arc(-40, -590, 34, -0.7, 0.7)
    stroke(ctx, (1, 1, 1), 3)
    ctx.new_path()
    ctx.arc(40, -590, 34, math.pi - 0.7, math.pi + 0.7)
    stroke(ctx, (1, 1, 1), 3)


def kurta(ctx, t):
    L, B, D = KURTA
    pts = [(-32, -728), (-86, -714), (-102, -684), (-90, -560), (-92, -420), (-104, -300), (104, -300), (92, -420), (90, -560), (102, -684), (86, -714), (32, -728)]
    form(ctx, pts, L, mix(B, D, 0.35), (-80, -700), (80, -320), k=0.12, w=1.6,
         inside=lambda: [soft(ctx, x, y, rx, ry, c, a) for x, y, rx, ry, c, a in ((80, -520, 30, 200, D, 0.45), (-30, -400, 20, 100, D, 0.2), (30, -380, 16, 90, D, 0.2))])
    line(ctx, [(0, -726), (0, -600)], D, 2.4, 0.7)
    for k in range(4):
        circle(ctx, 4, -710 + 30 * k, 3.6, hexc("#C8A24A"))
    form(ctx, [(-30, -740), (30, -740), (28, -724), (-28, -724)], L, D, (0, -740), (0, -724), k=0.05, w=1.2)   # band collar
    soft(ctx, 54, -600, 20, 26, B, 0.5)                                       # pen in the pocket
    line(ctx, [(60, -640), (60, -606)], hexc("#1A3A8A"), 4)


# ------------------------------------------------------------------ legs
def legs_jeans(ctx, t, walk=0.0):
    for d in (1, -1):
        lift = max(0, d * math.sin(t * 6)) * 26 * walk
        tube(ctx, [(d * 34, -440), (d * 38, -240 - lift * 0.4), (d * 38, -34 - lift)], [42, 33, 25], JEANS, 16, 1.8)
        sneaker(ctx, d * 38, -lift, d)


def legs_shorts(ctx, t, walk=0.0):
    for d in (1, -1):
        lift = max(0, d * math.sin(t * 7)) * 30 * walk
        tube(ctx, [(d * 30, -260), (d * 34, -150 - lift * 0.4), (d * 34, -34 - lift)], [24, 20, 16], CHOTU_SKIN, 14, 1.5)
        tube(ctx, [(d * 34, -440), (d * 40, -300), (d * 42, -240)], [44, 42, 40], SHORTS, 14, 1.6)
        sneaker(ctx, d * 34, -lift, d, (hexc("#FF5A5A"), hexc("#C8202A"), hexc("#5A0A10")))


def legs_pajama(ctx, t, walk=0.0):
    for d in (1, -1):
        tube(ctx, [(d * 34, -330), (d * 40, -200), (d * 42, -40)], [40, 36, 30], PAJAMA, 14, 1.5)
        form(ctx, [(d * 42 - 24, -26), (d * 42 + 28, -26), (d * 50 + 30, 2), (d * 42 - 26, 8)], hexc("#8A5A2A"), hexc("#3A2010"), (0, -26), (0, 8), k=0.15, w=1.2)  # chappal
        tube(ctx, [(d * 42, -40), (d * 44, -18)], [18, 18], UNCLE_SKIN, 10, 1.2)


def sneaker(ctx, x, lift, d, col=(hexc("#FFFFFF"), hexc("#D8DAE4"), hexc("#6A6C7C"))):
    form(ctx, [(x - 24, -34 - lift), (x + 20, -34 - lift), (x + d * 10 + 32, -6 - lift), (x + d * 8 + 30, 10 - lift), (x - 28, 10 - lift), (x - 30, -10 - lift)],
         col[0], col[2], (-40, -34), (60, 10), k=0.14, w=1.6)
    line(ctx, [(x - 28, 4 - lift), (x + d * 8 + 30, 4 - lift)], hexc("#3A3C48"), 3, 0.7)
    for k in range(3):
        line(ctx, [(x - 8 + 7 * k, -30 - lift), (x - 2 + 7 * k, -24 - lift)], hexc("#3A3C48"), 2, 0.7)


# ------------------------------------------------------------------ one rig for all three
LOOK = {"hacker": (hoodie, HOODIE, HACK_SKIN, legs_jeans, 0.78, 1.0),
        "chotu": (tee, TEE, CHOTU_SKIN, legs_shorts, 0.0, 1.22),
        "uncle": (kurta, KURTA, UNCLE_SKIN, legs_pajama, 0.62, 1.0)}
POSE = {"stand": ((-124, -566), (-114, -450)), "point": ((-150, -640), (-210, -720)), "think": ((-120, -560), (-40, -700)),
        "cheer": ((-170, -760), (-150, -900)), "type": ((-120, -560), (-60, -500)), "shrug": ((-160, -600), (-210, -620)),
        "hips": ((-170, -560), (-96, -470)), "wave": ((-170, -720), (-190, -880))}


def person(ctx, x, y, s, t, who, mood="smile", left="stand", right="stand", kinds=("relaxed", "relaxed"), look=(0, 0), talk=False, walk=0.0, flip=False, a=1.0,
           bob=0.0, front=None):
    top, cloth, skin, legs, full, hs = LOOK[who]

    def draw():
        ctx.save()
        ctx.translate(x, y - abs(math.sin(t * 6)) * 9 * s * walk - bob)
        ctx.scale(-s if flip else s, s)
        legs(ctx, t, walk)
        E = [POSE[left], POSE[right]]
        joints = [((-88, -684), E[0][0], E[0][1]), ((88, -684), (-E[1][0][0], E[1][0][1]), (-E[1][1][0], E[1][1][1]))]
        top(ctx, t)
        p.sleeves(ctx, joints, cloth, lambda: top(ctx, t), full=full)
        ctx.save()
        ctx.translate(0, -800 - 40 * (hs - 1))
        ctx.scale(hs, hs)
        ctx.rotate(0.02 * math.sin(t * 1.4))
        p.face(ctx, t, who, mood, look=look, talk=talk)
        ctx.restore()
        for (sh, el, wr), kd, side in zip(joints, kinds, (1, -1)):
            p.fore(ctx, el, wr, cloth, skin, kd, side, full)
        if front:
            front(ctx)
        ctx.restore()
    group(ctx, a, draw)


# ------------------------------------------------------------------ places
def room(ctx, t, glow_a=1.0):
    """The coder's bedroom at night: window with the city, LED strip, posters, desk with two screens, wooden floor to the bottom."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, "#1C1638"), (.45, "#2C2458"), (.62, "#3A2E66"), (.63, "#4A2E22"), (1, "#22140E")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.paint()
    for k in range(9):                                                        # wall panel lines
        line(ctx, [(60 + 120 * k, 160), (60 + 120 * k, 1200)], hexc("#3E3474"), 2, 0.35)
    line(ctx, [(0, 150), (W, 150)], hexc("#C86AFF"), 8, 0.9)                  # LED strip
    soft(ctx, 540, 170, 700, 60, hexc("#C86AFF"), 0.35)
    rrect(ctx, 70, 300, 360, 470, 14)                                         # window
    g2 = cairo.LinearGradient(0, 300, 0, 770)
    g2.add_color_stop_rgb(0, *hexc("#0A1240"))
    g2.add_color_stop_rgb(1, *hexc("#3A2A6A"))
    ctx.set_source(g2)
    ctx.fill()
    ctx.save()
    rrect(ctx, 70, 300, 360, 470, 14)
    ctx.clip()
    circle(ctx, 340, 390, 40, hexc("#FFF4D0"))
    glow(ctx, 340, 390, 140, hexc("#FFF4D0"), 0.35)
    for k in range(10):                                                       # city towers with lit windows
        bx, bh = 70 + 38 * k, 120 + (k * 67) % 200
        rgba(ctx, hexc("#141A3A"))
        ctx.rectangle(bx, 770 - bh, 34, bh)
        ctx.fill()
        for j in range(int(bh / 26)):
            if (k * 7 + j * 3) % 4:
                rgba(ctx, hexc("#FFD27A"), 0.8)
                ctx.rectangle(bx + 8 + 12 * (j % 2), 770 - bh + 12 + 26 * j, 6, 8)
                ctx.fill()
    ctx.restore()
    for x0 in (70, 250):
        line(ctx, [(x0 + 180 * (x0 == 70), 300), (x0 + 180 * (x0 == 70), 770)], hexc("#B8B0D8"), 8)
    form(ctx, [(60, 290), (440, 290), (440, 310), (60, 310)], hexc("#D8D0F0"), hexc("#6A6090"), (0, 290), (0, 310), k=0.02, w=1)
    form(ctx, [(60, 770), (440, 770), (450, 796), (50, 796)], hexc("#D8D0F0"), hexc("#6A6090"), (0, 770), (0, 796), k=0.02, w=1)
    for k, (x, y, c) in enumerate(((560, 300, "#FF4A7A"), (760, 340, "#3ADFFF"))):   # posters
        form(ctx, [(x, y), (x + 150, y), (x + 150, y + 200), (x, y + 200)], mix(hexc(c), (1, 1, 1), 0.2), mix(hexc(c), (0, 0, 0), 0.5), (x, y), (x + 150, y + 200), k=0.02, w=1.4)
        for j in range(3):
            line(ctx, [(x + 24, y + 130 + 18 * j), (x + 126 - 30 * j, y + 130 + 18 * j)], (1, 1, 1), 5, 0.8)
        circle(ctx, x + 75, y + 70, 36, (1, 1, 1), 0.85)
    line(ctx, [(582, 365), (606, 375), (582, 385)], hexc("#FF4A7A"), 5)       # </> and robot marks on the posters
    line(ctx, [(620, 395), (636, 355)], hexc("#FF4A7A"), 5)
    line(ctx, [(650, 365), (674, 375), (650, 385)], hexc("#FF4A7A"), 5)
    for d in (-1, 1):
        circle(ctx, 835 + d * 12, 410, 7, hexc("#0A6A8A"))
    form(ctx, [(-40, 1200), (W + 40, 1200), (W + 40, H + 10), (-40, H + 10)], hexc("#7A4A2A"), hexc("#2A160C"), (0, 1200), (0, H), k=0.0, w=0)   # floor
    for k in range(9):
        line(ctx, [(540 + (k - 4) * 60, 1200), (540 + (k - 4) * 330, H)], hexc("#3A2010"), 3, 0.5)
    for k in range(6):
        y = 1200 + 40 * (1.5 ** k)
        line(ctx, [(0, y), (W, y)], hexc("#3A2010"), 2, 0.35)
    soft(ctx, 540, 1600, 520, 150, hexc("#5A2A6A"), 0.55)                     # rug
    soft(ctx, 540, 1600, 380, 100, hexc("#8A4AA0"), 0.35)
    soft(ctx, 540, 1215, 700, 30, (0, 0, 0), 0.35)


def desk(ctx, x, y, t, s=1.0):
    """Desk with a laptop and a big monitor full of glowing code; (x, y) is the desk top centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -200, 420, hexc("#3ADFFF"), 0.35 + 0.05 * math.sin(t * 3))
    form(ctx, [(-260, 0), (260, 0), (260, 30), (-260, 30)], hexc("#8A6A52"), hexc("#3A2618"), (0, 0), (0, 30), k=0.02, w=1.6)
    for d in (-1, 1):
        form(ctx, [(d * 230 - 14, 30), (d * 230 + 14, 30), (d * 230 + 14, 330), (d * 230 - 14, 330)], hexc("#6A4A36"), hexc("#2A180E"), (0, 30), (0, 330), k=0.02, w=1.2)
    form(ctx, [(-10, -10), (10, -10), (14, -90), (-14, -90)], hexc("#3A3E4A"), hexc("#0A0C12"), (0, -90), (0, 0), k=0.05, w=1)
    rrect(ctx, -190, -330, 380, 250, 14)
    rgba(ctx, hexc("#0A0E1A"))
    ctx.fill_preserve()
    stroke(ctx, hexc("#2A3040"), 6)
    for j in range(8):                                                        # code lines scroll
        q = (j + t * 1.5) % 8
        w = 60 + (j * 53) % 220
        col = (hexc("#3ADFFF"), hexc("#FFD27A"), hexc("#C86AFF"), hexc("#6AFF9A"))[j % 4]
        line(ctx, [(-160 + 20 * (j % 3), -306 + 28 * q), (-160 + 20 * (j % 3) + w, -306 + 28 * q)], col, 7, 0.9)
    form(ctx, [(-200, -6), (-40, -6), (-30, 4), (-210, 4)], hexc("#C8CCD4"), hexc("#5A5E6A"), (0, -6), (0, 4), k=0.02, w=1)   # laptop
    form(ctx, [(-196, -10), (-44, -10), (-54, -110), (-186, -110)], hexc("#2A2E3A"), hexc("#06080E"), (0, -110), (0, -10), k=0.02, w=1.2)
    for j in range(4):
        line(ctx, [(-176, -94 + 20 * j), (-120 + 10 * j, -94 + 20 * j)], hexc("#6AFF9A"), 4, 0.9)
    form(ctx, [(120, -50), (150, -50), (146, 0), (124, 0)], hexc("#FF6A4A"), hexc("#7A1A0A"), (120, -50), (150, 0), k=0.08, w=1.2)   # mug
    for k in range(3):
        q = (t * 0.6 + k / 3) % 1
        soft(ctx, 135 + 6 * math.sin(q * 7 + k), -60 - 60 * q, 6 + 6 * q, 10 + 8 * q, (1, 1, 1), 0.3 * (1 - q))
    ctx.restore()


def balcony(ctx, t):
    """Evening outside: the next building, Uncle's balcony with a plant and a hanging WiFi router."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, "#2A3A7A"), (.35, "#E07A6A"), (.55, "#FFC080"), (.56, "#C8A080"), (1, "#3A2A2A")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.paint()
    for k, (x, y, s) in enumerate(((180, 300, 1.1), (860, 220, 1.3))):
        cloud(ctx, x, y, s, hexc("#FFD8C0"), hexc("#8A5A8A"), k)
    for k in range(6):                                                        # buildings across the lane
        bx, bh = -40 + 200 * k, 500 + (k * 97) % 300
        form(ctx, [(bx, 1100 - bh), (bx + 180, 1100 - bh), (bx + 180, 1100), (bx, 1100)], hexc("#B8907A"), hexc("#5A3A3A"), (bx, 1100 - bh), (bx + 180, 1100), k=0.0, w=1)
        for j in range(int(bh / 90)):
            for i in range(3):
                rgba(ctx, hexc("#FFE2A0") if (k + j + i) % 3 else hexc("#4A3A4A"), 0.9)
                ctx.rectangle(bx + 20 + 54 * i, 1100 - bh + 30 + 90 * j, 34, 46)
                ctx.fill()
    form(ctx, [(-40, 1100), (W + 40, 1100), (W + 40, H + 10), (-40, H + 10)], hexc("#C8A888"), hexc("#5A4038"), (0, 1100), (0, H), k=0.0, w=0)   # balcony floor
    for k in range(12):
        line(ctx, [(-20 + 100 * k, 1100), (-260 + 140 * k, H)], hexc("#8A6A5A"), 2, 0.5)
    for k in range(14):                                                       # railing in front
        line(ctx, [(20 + 80 * k, 1330), (20 + 80 * k, 1560)], hexc("#2A2A34"), 10)
    form(ctx, [(-40, 1310), (W + 40, 1310), (W + 40, 1340), (-40, 1340)], hexc("#4A4A58"), hexc("#14141C"), (0, 1310), (0, 1340), k=0.0, w=1)
    form(ctx, [(820, 1080), (920, 1080), (900, 1180), (840, 1180)], hexc("#C86A3A"), hexc("#5A2410"), (820, 1080), (920, 1180), k=0.05, w=1.4)   # tulsi pot
    for k in range(7):
        soft(ctx, 870 + 30 * math.sin(k * 1.7), 1040 - 14 * k, 26, 14, hexc("#3A8A3A"), 0.9)


def router(ctx, x, y, t, on=True):
    form(ctx, [(x - 70, y), (x + 70, y), (x + 70, y + 40), (x - 70, y + 40)], hexc("#F4F4F8"), hexc("#7A7C88"), (x, y), (x, y + 40), k=0.05, w=1.4)
    for d in (-1, 1):
        line(ctx, [(x + d * 50, y), (x + d * 60, y - 70)], hexc("#2A2C34"), 7)
    for k in range(4):
        circle(ctx, x - 40 + 22 * k, y + 22, 5, hexc("#3AFF7A") if on and (int(t * 6) + k) % 3 else hexc("#1A4A2A"))


# ------------------------------------------------------------------ sheet
def frame(kind):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(sf)
    t = 0.9
    if kind == "wide":
        room(ctx, t)
        desk(ctx, 900, 1130, t, 0.8)
        _contact_shadow(ctx, 360, FEET + 130, rx=130, a=0.5)
        person(ctx, 360, FEET + 130, 0.88, t, "hacker", "smile", "point", "stand", ("open", "relaxed"), look=(0.3, 0))
        _contact_shadow(ctx, 760, FEET + 230, rx=100, a=0.5)
        person(ctx, 760, FEET + 230, 0.70, t, "chotu", "shock", "cheer", "cheer", ("open", "open"), look=(-0.6, 0))
    elif kind == "close":
        room(ctx, t)
        desk(ctx, 860, 1500, t, 1.6)
        s = 2.3
        person(ctx, 500, 820 + 800 * s, s, t, "hacker", "joy", "think", "stand", ("fist", "relaxed"), look=(0.4, 0))
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, hexc("#3ADFFF"), 0.06)
        ctx.fill()
    elif kind == "uncle":
        balcony(ctx, t)
        router(ctx, 300, 760, t)
        _contact_shadow(ctx, 600, 1300, rx=120, a=0.5)
        person(ctx, 600, 1300, 0.90, t, "uncle", "anger", "point", "hips", ("open", "relaxed"), look=(-0.5, 0))
    else:
        room(ctx, t)
        desk(ctx, 940, 1130, t, 0.6)
        for x, sc, who, md, l, r, k in ((230, 0.84, "uncle", "smile", "stand", "hips", ("relaxed", "relaxed")),
                                        (540, 0.90, "hacker", "joy", "wave", "stand", ("open", "relaxed")),
                                        (850, 0.68, "chotu", "joy", "cheer", "cheer", ("fist", "fist"))):
            _contact_shadow(ctx, x, FEET + 180, rx=100, a=0.5)
            person(ctx, x, FEET + 180, sc, t, who, md, l, r, k)
    return sf


if __name__ == "__main__":
    out = Path(__file__).parent / "output"
    kinds = ("wide", "close", "uncle", "trio")
    sheet = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540 * 4 + 30, 960)
    c = cairo.Context(sheet)
    c.set_source_rgb(0.1, 0.1, 0.1)
    c.paint()
    for i, k in enumerate(kinds):
        c.save()
        c.translate(550 * i, 0)
        c.scale(0.5, 0.5)
        c.set_source_surface(frame(k), 0, 0)
        c.paint()
        c.restore()
    sheet.write_to_png(str(out / "hackguy_dr_sheet.png"))
    print("ok")
