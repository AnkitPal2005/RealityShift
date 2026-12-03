"""Mahadev Ka Kuan (Karm Aur Kripa): in a drought a farmer, Mahadev's bhakt, digs a well for forty days and finds
not one drop; the village laughs, he quietly offers his last lota of water to the village shivling; that night he
folds his hands - "Mahadev, kal phir khodunga"; next morning the first stroke of the kudal bursts a stream of water
out of the earth, and in that water Mahadev is smiling (~24 s, 6 scenes). Kalpanik prerak katha.

Usage (from SanatanKatha/):
  python make.py mahadev_kuan --preview
  python make.py mahadev_kuan --kiki-split --check-voice
  python make.py mahadev_kuan --engine files

The farmer does the hard work (forty days of digging, he digs again); Mahadev is present in every scene (shivling
under the peepal, trishul with damru, rudraksh, blue light) and gives his darshan in the water - the payoff.
CTA test (28 Nov): this Short ENDS with the spoken "जो मानता है वो लिखे हर हर महादेव".
Frame 0 = the payoff picture (water stream + Mahadev), dissolving into the dry well.
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core import engine, katha, upload_kit  # noqa: F401
from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import smooth, ink, ell, limb, hand, place, group  # noqa: F401

from kathas.daadi_morpankh import GOLDEN, FEET
from kathas.ravan import mahadev, shivling
from kathas.eklavya_krishna import sparkle_burst
from kathas.bees_baar_reject import rudraksh, SHIV_BLUE
from longform import rickshaw_bharosa as rb

TOPIC = "KARM AUR KRIPA MAHADEV KA KUAN SOOKHA CHAALEES DIN KISAAN AAKHRI LOTA PAANI KI DHAAR"
OUTPUTS = {"edge": "mahadev_kuan_short.mp4"}
MUSIC_STYLE = "ambient"   # devotional pad; papa_se_lada pulse 88, beti_fees ambient 80
MUSIC_BPM = 94            # >= 6 BPM away from 88
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22           # same breath settings as papa_se_lada (27 Nov)
MAX_GAP = 0.25
SCENE_WHOOSH = False
SFX_SCALE = 0.5

FS = 0.74                 # farmer
WELL_X = 650
WELL_Y = FEET - 10
WATER = hexc("#8FD4FF")
WATER_HI = hexc("#E8F8FF")
EARTH = hexc("#B07A44")
EARTH_DK = hexc("#7A5030")
PAGDI = hexc("#F2EEE2")
SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Mahadev's form (jatajuta with Ganga and crescent, Neelkanth, trishul, damru, rudraksha) and jal on the shivling "
    "follow common Shaiva bhakti iconography; Ganga flowing from Shiva's jata is the well-known Gangavataran image.",
]

# extra arm poses for the farmer rig (new keys only - existing poses untouched)
rb.SHAMBHU_ARMS.setdefault("pour", ((-120, -430, 90, -470), (130, -450, 200, -500)))
rb.SHAMBHU_ARMS.setdefault("joy", ((-190, -620, -200, -770), (190, -620, 200, -770)))
rb.SHAMBHU_ARMS.setdefault("bucket", ((-120, -470, 130, -560), (140, -470, 210, -560)))


# =============================================================================
# Camera
# =============================================================================
def cam_begin(ctx, cx, cy, zoom, tx=W / 2, ty=None):
    """Zoom about (cx, cy); the focus stays at its own screen height unless ty is given."""
    ty = cy if ty is None else ty
    ctx.save()
    ctx.translate(tx, ty)
    ctx.scale(zoom, zoom)
    ctx.translate(-cx, -cy)


def cam_end(ctx):
    ctx.restore()


# =============================================================================
# Places and props
# =============================================================================
def village(ctx, t, mode="day", shrine_x=170, glow_a=0.0, green=0.0):
    """Drought village: 4-stop sky (hot day / night / dawn), sun or moon, three hill layers, huts, a peepal with
    the village shivling and a trishul+damru on a platform, cracked earth (greener as `green` grows)."""
    if mode == "night":
        stops = ("#0B1030", "#1C2A5A", "#33406E", "#1A1A2A")
    elif mode == "dawn":
        stops = ("#3A5A9A", "#F2A86A", "#FFD69A", "#C8885A")
    else:
        stops = ("#E8B070", "#F6D08A", "#FBE2A8", "#E0A868")
    g = cairo.LinearGradient(0, 0, 0, GROUND)
    for k, c in enumerate(stops):
        g.add_color_stop_rgb(k / 3, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    if mode == "night":
        for p in range(40):
            circle(ctx, rnd(p, 1) * W, rnd(p, 2) * 700, 1.5 + 2 * rnd(p, 3), hexc("#FFFFFF"),
                   0.4 + 0.5 * abs(math.sin(t * 2 + p)))
        circle(ctx, 820, 300, 56, hexc("#F2F0E0"), 0.95)
        glow(ctx, 820, 300, 200, hexc("#C8D8FF"), 0.35)
    elif mode == "dawn":
        dv.sun_disc(ctx, 860, 720, 70, t, a=0.9, rays=16)
    else:
        dv.sun_disc(ctx, 840, 260, 80, t, a=1.0, rays=24)
        for k in range(4):                                       # heat shimmer
            y = 760 + 40 * k
            line(ctx, [(x, y + 6 * math.sin(x / 40 + t * 3 + k)) for x in range(-80, W + 81, 40)],
                 hexc("#FFF2D0"), 3, 0.25)
    for k, (base, amp, col) in enumerate(((760, 70, "#B88A6A"), (820, 50, "#9A7050"), (880, 34, "#7E5A3E"))):
        c = hexc(col)
        if mode == "night":
            c = shade(c, 0.35)
        elif mode == "dawn":
            c = shade(c, 0.75)
        pts = [(-80, GROUND)] + [(x, base - amp * (0.5 + 0.5 * math.sin(x / (160 + 40 * k) + k * 1.7)))
                                 for x in range(-80, W + 81, 40)] + [(W + 80, GROUND)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        rgba(ctx, c)
        ctx.fill()
    for hx in (560, 980):                                        # mud huts
        hy = 900
        rrect(ctx, hx - 70, hy - 80, 140, 80, 4)
        rgba(ctx, shade(hexc("#C89A6A"), 0.4 if mode == "night" else 0.9))
        ctx.fill()
        ctx.move_to(hx - 90, hy - 76)
        ctx.line_to(hx, hy - 140)
        ctx.line_to(hx + 90, hy - 76)
        ctx.close_path()
        rgba(ctx, shade(hexc("#8A6A3A"), 0.4 if mode == "night" else 0.9))
        ctx.fill()
    # ground
    gc = hexc("#C8955A") if mode != "night" else hexc("#4A3A30")
    if green > 0:
        gc = tuple(lerp(a, b, green * 0.6) for a, b in zip(gc, hexc("#7AA84A")))
    ctx.rectangle(-80, GROUND - 120, W + 160, H)
    rgba(ctx, gc)
    ctx.fill()
    for k in range(18):                                          # cracks in the dry earth
        x0 = -40 + 70 * k + 30 * rnd(k, 4)
        y0 = GROUND - 80 + 300 * rnd(k, 5)
        line(ctx, [(x0, y0), (x0 + 30, y0 + 18), (x0 + 22, y0 + 46), (x0 + 50, y0 + 60)],
             shade(gc, 0.6), 3, 0.7 * (1 - green))
    if green > 0:                                                # sprouts after the water
        for k in range(26):
            x0 = -40 + 44 * k
            y0 = GROUND - 60 + 220 * rnd(k, 7)
            h = 30 * green * (0.6 + 0.6 * rnd(k, 8))
            line(ctx, [(x0, y0), (x0 - 8, y0 - h)], hexc("#4FA83A"), 5, green)
            line(ctx, [(x0, y0), (x0 + 9, y0 - h * 0.8)], hexc("#6CC04A"), 5, green)
    shrine(ctx, shrine_x, t, mode, glow_a)


def shrine(ctx, x, t, mode, glow_a=0.0):
    """Peepal tree with a stone platform, the village shivling and a trishul carrying a damru."""
    dv.peepal(ctx, x, GROUND - 100, 0.62, t)
    rrect(ctx, x - 150, GROUND - 160, 300, 60, 6)
    rgba(ctx, shade(hexc("#B8AE9E"), 0.5 if mode == "night" else 1.0))
    ctx.fill()
    tx = x + 110
    line(ctx, [(tx, GROUND - 160), (tx, GROUND - 470)], dv.OUTLINE, 12)
    line(ctx, [(tx, GROUND - 160), (tx, GROUND - 470)], hexc("#C8CED8"), 7)
    dv.trishul(ctx, tx, GROUND - 470, 0.55, t)
    damru(ctx, tx, GROUND - 380, t)
    if glow_a > 0:
        glow(ctx, x, GROUND - 230, 260, SHIV_BLUE, 0.6 * glow_a)
    shivling(ctx, x - 10, GROUND - 160, 0.62, t)
    if mode == "night":
        diya(ctx, x - 110, GROUND - 168, t)


def damru(ctx, x, y, t):
    sw = 0.25 * math.sin(t * 5)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    smooth(ctx, [(-16, -26), (16, -26), (3, 0), (16, 26), (-16, 26), (-3, 0)], k=0.1)
    ink(ctx, hexc("#B8642A"), 3)
    line(ctx, [(-8, 0), (8, 0)], hexc("#C8282A"), 5)
    ctx.restore()


def diya(ctx, x, y, t):
    ell(ctx, x, y, 20, 8)
    rgba(ctx, hexc("#B8642A"))
    ctx.fill()
    f = 1 + 0.15 * math.sin(t * 13)
    glow(ctx, x, y - 20, 50, GOLDEN, 0.6)
    smooth(ctx, [(x, y - 34 * f), (x + 8, y - 12), (x, y - 5), (x - 8, y - 12)], k=0.3)
    ink(ctx, hexc("#FFB23A"))


def well_back(ctx, x, y, w=340, depth=1.0):
    """The dug pit seen from the front: dark hole, brick ring, dirt mound behind."""
    smooth(ctx, [(x + 120, y - 60), (x + 210, y - 170), (x + 300, y - 160), (x + 360, y - 60)], k=0.3)
    ink(ctx, EARTH_DK)                                              # dug-out mound
    for k in range(8):
        circle(ctx, x + 190 + 18 * k, y - 120 + 30 * rnd(k, 3), 10, shade(EARTH, 0.8))
    ell(ctx, x, y - 40, w / 2, 60)
    rgba(ctx, hexc("#1A100A"))
    ctx.fill()
    g = cairo.RadialGradient(x, y - 40, 10, x, y - 40, w / 2)
    g.add_color_stop_rgba(0, 0.05, 0.02, 0.0, depth)
    g.add_color_stop_rgba(1, 0.25, 0.15, 0.08, 0.6)
    ctx.set_source(g)
    ell(ctx, x, y - 40, w / 2, 60)
    ctx.fill()


def well_front(ctx, x, y, w=340, water=0.0):
    """Front lip of the brick ring (drawn after a figure standing in/behind the hole)."""
    if water > 0:
        ell(ctx, x, y - 40, w / 2 - 10, 54)
        rgba(ctx, WATER, water)
        ctx.fill()
    for k in range(9):
        a0 = math.pi * k / 9
        a1 = math.pi * (k + 1) / 9
        pts = [(x + w / 2 * math.cos(a0), y - 40 + 60 * math.sin(a0)),
               (x + w / 2 * math.cos(a1), y - 40 + 60 * math.sin(a1)),
               (x + (w / 2 + 26) * math.cos(a1), y - 40 + 86 * math.sin(a1)),
               (x + (w / 2 + 26) * math.cos(a0), y - 40 + 86 * math.sin(a0))]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        rgba(ctx, hexc("#A8503A") if k % 2 else hexc("#BC5E44"))
        ctx.fill_preserve()
        rgba(ctx, hexc("#5A2A1A"))
        ctx.set_line_width(3)
        ctx.stroke()


def bucket(ctx, x, y, ang=0.0, dust=0.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    smooth(ctx, [(-40, -50), (40, -50), (30, 30), (-30, 30)], k=0.05)
    ink(ctx, hexc("#8A8E96"), 3)
    line(ctx, [(-40, -50), (0, -90), (40, -50)], hexc("#4A4E56"), 4)
    ctx.restore()
    if dust > 0:                                                    # only dry dust falls out
        for k in range(14):
            fu = (t * 1.4 + k / 14) % 1
            circle(ctx, x + 40 * math.sin(k * 2.1) * fu + 40, y + 20 + 200 * fu, 6 + 10 * fu, hexc("#D8B888"),
                   0.7 * dust * (1 - fu))


def lota(ctx, x, y, pour=0.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(1.1 * pour)
    smooth(ctx, [(-34, -20), (34, -20), (44, 14), (24, 40), (-24, 40), (-44, 14)], k=0.2)
    ink(ctx, hexc("#D89A3A"), 3)
    rrect(ctx, -22, -34, 44, 16, 6)
    ink(ctx, hexc("#E8B050"), 3)
    ctx.restore()
    if pour > 0.6:                                                  # the last few drops
        for k in range(5):
            fu = (t * 1.8 + k / 5) % 1
            circle(ctx, x + 40, y - 10 + 150 * fu, 6, WATER, 0.9 * (1 - fu * 0.5))


def water_jet(ctx, x, yb, h, t, a=1.0, w=120):
    """A stream of water bursting up out of the well: tapered column, ripples, a crown of spray, falling drops."""
    if a <= 0 or h <= 0:
        return
    glow(ctx, x, yb - h * 0.6, h * 0.7, WATER, 0.35 * a)
    top = yb - h
    wob = 10 * math.sin(t * 9)
    ctx.move_to(x - w / 2, yb)
    ctx.curve_to(x - w * 0.42, yb - h * 0.5, x - w * 0.3 + wob, top + 60, x - w * 0.22 + wob, top)
    ctx.line_to(x + w * 0.22 + wob, top)
    ctx.curve_to(x + w * 0.3 + wob, top + 60, x + w * 0.42, yb - h * 0.5, x + w / 2, yb)
    ctx.close_path()
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0)
    g.add_color_stop_rgba(0, *WATER, 0.75 * a)
    g.add_color_stop_rgba(0.45, *WATER_HI, 0.95 * a)
    g.add_color_stop_rgba(1, *WATER, 0.75 * a)
    ctx.set_source(g)
    ctx.fill()
    for k in range(7):                                              # streaks moving up
        fu = (t * 2.2 + k / 7) % 1
        yy = yb - h * fu
        line(ctx, [(x - w * 0.18 + 12 * k / 7 * w / 10, yy), (x - w * 0.18 + 12 * k / 7 * w / 10, yy - 50)],
             hexc("#FFFFFF"), 4, 0.6 * a)
    for k in range(22):                                             # crown of spray falling back
        fu = (t * 1.3 + rnd(k, 1)) % 1
        side = -1 if k % 2 else 1
        dx = side * (40 + 220 * fu * (0.5 + rnd(k, 2)))
        dy = -60 * math.sin(fu * math.pi) + 420 * fu * fu
        circle(ctx, x + dx, top + 20 + dy, 6 + 6 * rnd(k, 3), WATER_HI, 0.85 * a * (1 - fu * 0.6))
    glow(ctx, x, top, 120, WATER_HI, 0.6 * a)


def farmer(ctx, x, y, s, t, pose="stand", mood="neutral", look=(0.0, 0.0), flip=False, a=1.0, dig=None, wet=0.0):
    """Village farmer: the working-man rig with a white pagdi and a rudraksh on the wrist.
    dig = 0..1 swings the kudal (0 = raised over the head, 1 = blade in the ground)."""
    if dig is not None:
        u = clamp(dig)
        rb.SHAMBHU_ARMS["_dig"] = ((-130, lerp(-560, -430, u), lerp(-20, 120, u), lerp(-760, -380, u)),
                                   (140, lerp(-560, -430, u), lerp(40, 190, u), lerp(-740, -360, u)))
        pose = "_dig"

    def draw():
        rb.shambhu(ctx, x, y, s, t, pose=pose, mood=mood, look=look, flip=flip, wet=wet)
        kneel = pose in ("kneel", "kneelcry")
        place(ctx, x, y, s, t, flip)
        if kneel:
            ctx.translate(0, 250)
        smooth(ctx, [(-92, -770), (-60, -830), (40, -840), (96, -780), (70, -752), (-70, -752)], k=0.25)
        ink(ctx, PAGDI, 3)                                          # white pagdi
        for k in range(3):
            line(ctx, [(-80 + 10 * k, -770 - 16 * k), (80 - 6 * k, -790 - 14 * k)], shade(PAGDI, 0.8), 3)
        ell(ctx, 70, -800, 22, 18)
        ink(ctx, hexc("#E8741E"), 2)
        ctx.restore()
        if dig is not None:                                         # the kudal in both hands
            u = clamp(dig)
            hx, hy = lerp(40, 190, u), lerp(-740, -360, u)
            ang = lerp(-2.2, 0.95, ease_in_out(u))
            L = 360
            bx, by = hx + L * math.cos(ang), hy + L * math.sin(ang)
            sx = -1 if flip else 1
            p0 = (x + sx * hx * s, y + hy * s)
            p1 = (x + sx * bx * s, y + by * s)
            line(ctx, [p0, p1], hexc("#3A2412"), 16 * s + 4)
            line(ctx, [p0, p1], hexc("#9A6A3A"), 16 * s)
            ctx.save()
            ctx.translate(*p1)
            ctx.rotate(math.atan2(p1[1] - p0[1], p1[0] - p0[0]) + (math.pi / 2 if sx > 0 else -math.pi / 2))
            smooth(ctx, [(-14, -10), (14, -10), (22, 70), (-22, 70)], k=0.1)
            ink(ctx, hexc("#7A8088"), 3)
            ctx.restore()
    group(ctx, a, draw)


def shiv_darshan(ctx, x, s, t, a=1.0, y=FEET, pose="bless"):
    if a <= 0:
        return
    glow(ctx, x, y - 520 * s, 480 * s, SHIV_BLUE, 0.5 * a)
    mahadev(ctx, x, y, s, t, pose=pose, a=a)


def payoff_picture(ctx, t, jet=1.0, shiv=1.0):
    """The payoff (also frame 0): a stream of water out of the well and Mahadev smiling inside it; the farmer
    kneels with folded hands, drenched and happy."""
    village(ctx, t, mode="dawn", glow_a=0.6)
    well_back(ctx, WELL_X, WELL_Y)
    water_jet(ctx, WELL_X, WELL_Y - 40, 1050 * jet, t, a=jet, w=200)
    shiv_darshan(ctx, WELL_X, 0.70, t, a=0.82 * shiv, y=WELL_Y - 120)
    water_jet(ctx, WELL_X, WELL_Y - 40, 1050 * jet, t + 0.3, a=0.28 * jet, w=150)   # veil of water over him
    well_front(ctx, WELL_X, WELL_Y, water=jet)
    farmer(ctx, 230, FEET, FS, t, pose="kneel", mood="joy", look=(0.8, -0.6), wet=1.0)
    rudraksh_wrist(ctx, 236, FEET - 360 * FS + 250 * FS * 0.0 + 70, t, 0.8)


def rudraksh_wrist(ctx, x, y, t, a=0.6):
    for k in range(5):
        circle(ctx, x - 20 + 10 * k, y + 3 * math.sin(k), 6, hexc("#6A3A1E"), a)
    glow(ctx, x, y, 40, SHIV_BLUE, 0.4 * a)


# =============================================================================
# Script: 6 lines = 6 scenes, single narrator, AGENTS.md #18 line rules, ~68 words (same text as kiki_narrator.txt)
# =============================================================================
SPEC = [
    {"key": "khoda", "text": "SOOKHA KUAN",
     "visual": "Frame 0 = the payoff (water stream + Mahadev) dissolving into the dry well: the farmer swings his "
               "kudal in the pit, days flicker past, then he pulls up a bucket and only dust falls out",
     "vo": [("build", [("महादेव के भक्त ने", "MAHADEV KE BHAKT NE"), ("चालीस दिन कुआं खोदा", "CHAALEES DIN KUAAN KHODA"),
                       ("पर एक बूंद पानी", "PAR EK BOOND PAANI"), ("नहीं निकला।", "NAHI NIKLA.")], 0.04)]},

    {"key": "lota", "text": "AAKHRI LOTA",
     "visual": "Villagers laugh and point as silhouettes; the farmer walks quietly to the shivling under the peepal "
               "and pours his last lota of water on it",
     "vo": [("low", [("गांव वाले हंसे", "GAANV WALE HANSE"), ("तो वो चुपचाप", "TO WO CHUPCHAAP"),
                     ("शिवलिंग पर अपना", "SHIVLING PAR APNA"), ("आखिरी लोटा चढ़ा आया।", "AAKHRI LOTA CHADHA AAYA.")],
            0.04)]},

    {"key": "raat", "text": "MAIN PHIR KHODUNGA",
     "visual": "Night: he kneels by the pit with folded hands, diya at the shivling, the shivling glows blue on "
               "'Mahadev', rudraksh on his wrist glows",
     "vo": [("low", [("उस रात उसने", "US RAAT USNE"), ("हाथ जोड़कर कहा कि", "HAATH JODKAR KAHA KI"),
                     ("महादेव मैं कल", "MAHADEV MAIN KAL"), ("फिर खोदूंगा।", "PHIR KHODUNGA.")], 0.04)]},

    {"key": "dhaar", "text": "PAANI KI DHAAR",
     "visual": "Dawn: he raises the kudal and strikes; the ground shakes and a stream of water bursts up out of the "
               "well; he is thrown back with arms up in joy",
     "vo": [("build", [("सुबह पहली कुदाल मारी", "SUBAH PEHLI KUDAAL MAARI"), ("तो धरती से", "TO DHARTI SE"),
                       ("पानी की धार", "PAANI KI DHAAR"), ("फूट पड़ी।", "PHOOT PADI.")], 0.04)]},

    {"key": "darshan", "text": "MAHADEV",
     "visual": "Payoff: Mahadev rises inside the stream of water, blue and golden, smiling and blessing; the farmer "
               "kneels with folded hands",
     "vo": [("awe", [("और उस पानी में", "AUR US PAANI MEIN"), ("जटाओं वाले महादेव", "JATAAON WALE MAHADEV"),
                     ("मुस्कुरा रहे थे।", "MUSKURA RAHE THE.")], 0.04)]},

    {"key": "har", "text": "HAR HAR MAHADEV",
     "visual": "Wide: water runs into the field and sprouts rise, villagers fold their hands, Mahadev blesses from the "
               "water; cross-fade into frame 0",
     "vo": [("punch", [("जो मानता है वो लिखे", "JO MAANTA HAI WO LIKHE"), ("हर हर महादेव।", "HAR HAR MAHADEV.")], 0.0)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "MAHADEV": SHIV_BLUE, "CHAALEES": hexc("#FFB347"), "KUAAN": hexc("#FFB347"), "BOOND": WATER, "NAHI": hexc("#FF5A5A"),
    "HANSE": hexc("#FF5A5A"), "CHUPCHAAP": GOLD_HI, "SHIVLING": SHIV_BLUE, "AAKHRI": GOLD_HI, "LOTA": GOLD_HI,
    "HAATH": GOLD_HI, "PHIR": hexc("#9BE07A"), "KHODUNGA.": hexc("#9BE07A"), "KUDAAL": hexc("#FFB347"),
    "DHAAR": WATER, "PHOOT": WATER, "PAANI": WATER, "JATAAON": SHIV_BLUE, "MUSKURA": GOLD_HI, "HAR": SHIV_BLUE,
    "MAHADEV.": SHIV_BLUE,
})


# =============================================================================
# Scenes
# =============================================================================
class Khoda(Cued):
    def beats(self, d):
        return {"din": self.cue("CHAALEES", d * 0.25), "boond": self.cue("BOOND", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "shimmer")] + [(b["din"] + 0.45 * k, "thud") for k in range(3)] + [(b["boond"] + 0.2, "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        cam_begin(ctx, 560, FEET - 420, 1.05 + 0.04 * clamp(t / max(d, 0.1)))
        flick = 0.0
        if b["din"] <= t < b["boond"]:                               # forty days flicker past
            flick = 0.5 + 0.5 * math.sin((t - b["din"]) * 14)
        village(ctx, t, mode="day")
        if flick > 0:
            rgba(ctx, hexc("#0B1030"), 0.45 * flick)
            ctx.paint()
        well_back(ctx, WELL_X, WELL_Y)
        if t < b["boond"]:
            dig = (t * 1.6) % 1
            dig = ease_in_out(clamp(dig * 1.6)) if dig < 0.62 else 1 - clamp((dig - 0.62) / 0.38)
            farmer(ctx, 430, FEET, FS, t, mood="tired", look=(0.6, 0.5), dig=dig)
            if dig > 0.92:
                for k in range(7):
                    circle(ctx, 640 + 40 * math.cos(k), FEET - 70 - 40 * abs(math.sin(k * 2)), 12, hexc("#C8A070"), 0.7)
        else:
            u = clamp((t - b["boond"]) / 0.6)
            farmer(ctx, 430, FEET, FS, t, pose="bucket", mood="sad", look=(0.2, -0.8))
            bucket(ctx, 430 + 190 * FS, FEET - 600 * FS, ang=math.pi * 0.8 * ease_out_cubic(u), dust=u, t=t)
        well_front(ctx, WELL_X, WELL_Y)
        cam_end(ctx)
        f = clamp(1 - t / 0.7)                                       # frame 0 = the payoff, dissolving away
        if f > 0:
            ctx.push_group()
            payoff_picture(ctx, t)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(f)


class Lota(Cued):
    def beats(self, d):
        return {"hanse": self.cue("HANSE", d * 0.05), "chadha": self.cue("AAKHRI", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["hanse"] + 0.1, "pop"), (b["chadha"] + 0.3, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        walk = ease_in_out(clamp((t - 0.4) / max(b["chadha"] - 0.4, 0.3)))
        cam_begin(ctx, lerp(560, 380, walk), FEET - 400, lerp(1.0, 1.18, walk))
        village(ctx, t, mode="day", shrine_x=230, glow_a=0.4 * clamp((t - b["chadha"]) / 0.5))
        well_back(ctx, 980, WELL_Y, w=260)
        well_front(ctx, 980, WELL_Y, w=260)
        laugh = 1.0 - 0.6 * walk
        rb.relatives(ctx, 760, t, n=3, laugh=laugh, point=True, a=0.9)
        pouring = t >= b["chadha"]
        fx = lerp(700, 420, walk)
        farmer(ctx, fx, FEET, FS, t * (1.0 if walk < 1 else 0.3), pose="pour" if pouring else "stand",
               mood="sad", look=(-0.6, 0.3), flip=True)
        pu = clamp((t - b["chadha"]) / 0.6)
        lota(ctx, fx - 170 * FS, FEET - 480 * FS if pouring else FEET - 330 * FS, pour=pu, t=t)
        if pu > 0:
            sparkle_burst(ctx, 220, GROUND - 250, pu, c=SHIV_BLUE, n=8, r=90)
        cam_end(ctx)


class Raat(Cued):
    def beats(self, d):
        return {"mahadev": self.cue("MAHADEV", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "tick"), (b["mahadev"], "ghanti"), (b["mahadev"] + 0.25, "tock")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = clamp((t - b["mahadev"]) / 0.6)
        cam_begin(ctx, 420, FEET - 360, 1.12 + 0.06 * clamp(t / max(d, 0.1)))
        village(ctx, t, mode="night", shrine_x=170, glow_a=0.3 + 0.7 * g)
        well_back(ctx, WELL_X + 60, WELL_Y)
        well_front(ctx, WELL_X + 60, WELL_Y)
        farmer(ctx, 430, FEET, FS, t, pose="kneel", mood="cry" if g < 0.5 else "neutral", look=(-0.8, -0.4),
               flip=True)
        rudraksh_wrist(ctx, 430, FEET - 250, t, 0.3 + 0.7 * g)
        glow(ctx, 430, FEET - 400, 220, SHIV_BLUE, 0.25 * g)
        cam_end(ctx)


class Dhaar(Cued):
    def beats(self, d):
        return {"kudal": self.cue("KUDAAL", d * 0.12), "dhaar": self.cue("PAANI", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(b["kudal"] + 0.55, "thud"), (b["dhaar"], "boom"), (b["dhaar"] + 0.1, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        hit = b["kudal"] + 0.55
        burst = clamp((t - b["dhaar"]) / 0.5)
        shk = 14 * math.sin(t * 46) * math.exp(-max(0.0, t - b["dhaar"]) * 3) if t > b["dhaar"] else 0.0
        if hit <= t < b["dhaar"]:
            shk = 6 * math.sin(t * 50) * math.exp(-(t - hit) * 6)
        cam_begin(ctx, 560 + shk, FEET - 460, lerp(1.08, 0.98, burst))
        village(ctx, t, mode="dawn", glow_a=0.3 + 0.5 * burst)
        well_back(ctx, WELL_X, WELL_Y)
        if t < hit:
            dig = ease_in_out(clamp((t - b["kudal"] + 0.4) / 0.95)) * 0.0 + clamp((t - (hit - 0.35)) / 0.35)
            farmer(ctx, 430, FEET, FS, t, mood="neutral", look=(0.6, 0.5), dig=dig)
        elif t < b["dhaar"]:
            farmer(ctx, 430, FEET, FS, t, mood="shock", look=(0.8, 0.6), dig=1.0)
            for k in range(6):                                       # first wet crack
                circle(ctx, 640 + 30 * math.cos(k * 1.3), FEET - 60, 10, WATER, 0.7)
        else:
            back = ease_out_cubic(burst)
            farmer(ctx, lerp(430, 280, back), FEET, FS, t, pose="joy", mood="shock" if burst < 0.6 else "joy",
                   look=(0.8, -0.8), wet=burst)
        water_jet(ctx, WELL_X, WELL_Y - 40, 1050 * ease_out_back(burst, 1.2), t, a=burst, w=200)
        well_front(ctx, WELL_X, WELL_Y, water=burst)
        cam_end(ctx)
        if 0 < t - b["dhaar"] < 0.35:
            rgba(ctx, WATER_HI, 0.5 * (1 - (t - b["dhaar"]) / 0.35))
            ctx.paint()


class Darshan(Cued):
    def beats(self, d):
        return {"mahadev": self.cue("JATAAON", d * 0.3), "muskura": self.cue("MUSKURA", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["mahadev"], "shimmer"), (b["muskura"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rise = ease_out_cubic(clamp((t - b["mahadev"] + 0.5) / 1.0))
        z = 1.0 + 0.06 * clamp(t / max(d, 0.1))
        cam_begin(ctx, 560, FEET - 520, z)
        village(ctx, t, mode="dawn", glow_a=0.6)
        well_back(ctx, WELL_X, WELL_Y)
        water_jet(ctx, WELL_X, WELL_Y - 40, 1050, t, a=1.0, w=200)
        shiv_darshan(ctx, WELL_X, 0.70, t, a=0.82 * rise, y=WELL_Y - 120 + 120 * (1 - rise))
        water_jet(ctx, WELL_X, WELL_Y - 40, 1050, t + 0.3, a=0.28, w=150)
        well_front(ctx, WELL_X, WELL_Y, water=1.0)
        farmer(ctx, 230, FEET, FS, t, pose="kneel", mood="joy", look=(0.8, -0.6), wet=1.0)
        sm = clamp((t - b["muskura"]) / 0.4)
        if sm > 0:
            sparkle_burst(ctx, WELL_X, WELL_Y - 120 - 700 * 0.7, sm, c=GOLDEN, n=14, r=180)
        cam_end(ctx)


class Har(Cued):
    def beats(self, d):
        return {"har": self.cue("HAR", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "tick"), (0.3, "tock"), (b["har"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        gr = ease_out_cubic(clamp(t / max(d * 0.7, 0.3)))
        cam_begin(ctx, 540, FEET - 520, 0.92)
        village(ctx, t, mode="dawn", glow_a=0.8, green=gr)
        well_back(ctx, WELL_X, WELL_Y)
        water_jet(ctx, WELL_X, WELL_Y - 40, 900, t, a=0.9, w=180)
        shiv_darshan(ctx, WELL_X, 0.70, t, a=0.85, y=WELL_Y - 120)
        water_jet(ctx, WELL_X, WELL_Y - 40, 900, t + 0.3, a=0.25, w=140)
        well_front(ctx, WELL_X, WELL_Y, water=1.0)
        for k in range(3):                                           # streams into the field
            line(ctx, [(WELL_X - 120 - 30 * k, WELL_Y + 30), (WELL_X - 300 - 140 * k, H)], WATER, 14, 0.7 * gr)
        rb.relatives(ctx, 880, t, n=2, laugh=0.0, point=False, a=0.85 * gr)       # the village now stands quiet
        farmer(ctx, 260, FEET, FS, t, pose="namaste", mood="joy", look=(0.8, -0.6), wet=0.6)
        dv.petals(ctx, t, n=22, seed=6, a=0.8 * clamp((t - b["har"] + 0.3) / 0.4))
        cam_end(ctx)
        x = clamp((t - (d - 0.45)) / 0.45)                           # loop into frame 0 (the payoff picture)
        if x > 0:
            ctx.push_group()
            Khoda().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(x)


SCENE_CLASSES = {"khoda": Khoda, "lota": Lota, "raat": Raat, "dhaar": Dhaar, "darshan": Darshan, "har": Har}

UPLOAD = {
    "titles": [
        "40 Din Kuan Khoda... Ek Boond Nahi Nikli, Phir Mahadev Ne #shorts",
        "Gaanv Hansa Kisan Par... Agli Subah Kuen Se Mahadev Nikle #shorts",
        "Aakhri Lota Shivling Par Chadhaya... Aur Dharti Se Paani Phoot Pada #shorts",
    ],
    "thumb_text": "40 DIN KA KUAN",
    "queries": [
        "mahadev ki kahani",
        "mahadev chamatkar",
        "kisan ki kahani",
    ],
    "description": """
Sookhe gaanv mein Mahadev ke ek bhakt ne chaalees din kuan khoda... par ek boond paani nahi nikla. Gaanv hansa, aur
usne chupchaap apna aakhri lota shivling par chadha diya. Us raat bas itna kaha - Mahadev, main kal phir khodunga.
Agli subah pehli kudaal maari... aur jo hua wo dekhiye.

Mehnat usne ki, himmat Bholenath ne di. Har Har Mahadev.

Kalpanik prerak katha (fictional inspirational story).

Aapko kya lagta hai - paani uski mehnat se nikla ya Mahadev ki kripa se? Comment mein likho.
""",
    "tags": [
        "mahadev ki kahani", "har har mahadev", "bholenath", "shiv ji", "mahadev chamatkar", "kisan ki kahani",
        "kuan", "shivling", "mahadev bhakt", "divya rahasya", "karm aur kripa", "prerak katha",
        "emotional story hindi", "shorts",
    ],
    "hashtags": ["#Shorts", "#HarHarMahadev", "#Mahadev"],
    "pinned_comment": "Paani kisne nikala - 40 din ki mehnat ne ya Mahadev ki kripa ne? 🤔 Apna jawab likho. "
                      "Aur agar aap bhi kisi mushkil se lad rahe ho to neeche likho - hum sab milke Bholenath se "
                      "aapke liye prarthana karenge. HAR HAR MAHADEV 🙏",
}


def thumbnail(ctx):
    payoff_picture(ctx, 0.6)
    text(ctx, "40 DIN KA", 540, 1330, 116, hexc("#FFFFFF"), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "KUAN", 540, 1470, 150, SHIV_BLUE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
