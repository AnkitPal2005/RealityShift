"""Reality Shift Short - "Ek MP5 ke daam mein teen Asmi" (~22 s, 5 scenes / 10 shots).

Angle: not a spec list but a price question. The opener puts the foreign MP5 and the Indian Asmi face to face; the
answer (three for the price of one) comes in the last line. Full-frame painted art (core/figures.py, core/himalaya.py).

Facts (see SOURCES): developed by the Army with ARDE (DRDO), designer Lt Col / Col Prasad Bansod; four months of
development; the magazine loads inside the grip; the semi-bullpup layout allows single-handed use; 550 guns with Northern
Command (Nov 2024); Assam Rifles ordered 1,013 (Feb 2026); cost put at under Rs 50,000, about a third of an MP5.
The gun is drawn from the public DRDO configuration photo.

Usage:
  python make.py asmi_pistol --check | --preview | --kiki-export
  python make.py asmi_pistol
"""

import importlib
import json
import math
import sys

import cairo

from core import delivery
from core import engine
from core import figures as fg
from core import himalaya as hm
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, flag, flash, form, mix, person, soft, sparks, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "ASMI MACHINE PISTOL VS MP5 PRICE"
OUTPUTS = {"edge": "asmi_pistol_short.mp4", "files": "asmi_pistol_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "intel", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.50
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "pulse"
MUSIC_VOLUME = 0.16
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 26.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "Janes (8 Nov 2024), quoting the Indian Army and PIB: 550 Asmi with Northern Command, developed by the Army and DRDO, "
    "single-handed operation, production cost under INR 50,000 - https://www.janes.com/osint-insights/defence-news/weapons/"
    "indian-army-inducts-asmi-sub-machine-guns",
    "ASMI (Wikipedia): four months of development, magazine inside the grip, about a third of the cost of an MP5 (India Today) - "
    "https://en.wikipedia.org/wiki/ASMI",
    "SSBCrack (Feb 2026): Assam Rifles order for 1,013; Col Prasad Bansod, ARDE Pune - https://www.ssbcrack.com/2026/02/"
    "assam-rifles-orders-1013-indigenous-asmi-smgs-in-boost-to-atmanirbharta.html",
    "News On AIR (6 Nov 2024): 550 inducted into Northern Command - https://www.newsonair.gov.in/"
    "indian-army-inducts-550-asmi-machine-pistols-into-northern-command",
]

SPEC = [
    {
        "key": "saamne", "accent": GOLD, "text": "",
        "visual": "Snow peaks: the MP5 and the Asmi face each other; close-up: a jawan raises the Asmi",
        "vo": [("hook", [("एम पी फाइव के सामने,", "MP5 KE SAAMNE,"), ("हमारी अस्मी", "HAMARI ASMI"),
                         ("चार महीने में", "CHAAR MAHINE MEIN"), ("तैयार हो गई।", "TAIYAAR HO GAYI.")])],
    },
    {
        "key": "colonel", "accent": SKY, "text": "",
        "visual": "Night desk: the colonel draws the gun on a blueprint; the lab: the drawing turns into metal",
        "vo": [("tell", [("सेना के एक कर्नल ने", "SENA KE EK COLONEL NE"), ("इसे सोचा,", "ISE SOCHA,"),
                         ("तो डी आर डी ओ ने", "TO DRDO NE"), ("साथ दिया।", "SAATH DIYA.")])],
    },
    {
        "key": "haath", "accent": SAFFRON, "text": "",
        "visual": "Macro: the magazine slides up into the grip and clicks; a jawan fires with one hand at the range",
        "vo": [("build", [("मैगजीन पकड़ के अंदर डाली,", "MAGAZINE PAKAD KE ANDAR DAALI,"), ("तो ये एक हाथ से", "TO YE EK HAATH SE"),
                          ("चलने लगी।", "CHALNE LAGI.")])],
    },
    {
        "key": "kamaan", "accent": GREEN, "text": "",
        "visual": "Racks full of guns in the armoury; then a patrol with the Asmi on the snow line",
        "vo": [("tell", [("सेना ने साढ़े पांच सौ लीं,", "SENA NE 550 LEEN,"), ("तो ये उत्तरी कमान", "TO YE UTTARI KAMAAN"),
                         ("पहुंच गई।", "PAHUNCH GAYI.")])],
    },
    {
        "key": "daam", "accent": GOLD, "text": "",
        "visual": "A big brass balance: one MP5 on one side, three Asmi on the other, level; jawan and tricolour; loop",
        "vo": [("punch", [("और जितने में", "AUR JITNE MEIN"), ("एक एम पी फाइव आए,", "EK MP5 AAYE,"),
                          ("उतने में", "UTNE MEIN"), ("तीन अस्मी आ जाती हैं।", "TEEN ASMI AA JAATI HAIN.")])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "MP5": RED, "ASMI": GREEN, "CHAAR": GOLD, "MAHINE": GOLD, "COLONEL": SKY, "DRDO": SAFFRON, "MAGAZINE": SAFFRON, "EK": GOLD, "HAATH": GOLD,
    "550": GREEN, "UTTARI": SKY, "KAMAAN": SKY, "TEEN": GREEN,
}


# ============================================================ the two guns (muzzle along +x)

INK, STEEL, EDGE = hexc("#0C0E12"), hexc("#3E444E"), hexc("#8C96A4")


def at(ctx, x, y, ang, s, flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(-s if flip else s, s)


def magazine(ctx, u=1.0):
    """Long straight magazine; u 1 = seated in the grip, 0 = well below it."""
    ctx.save()
    ctx.translate(-36, 64)
    ctx.rotate(.20)
    ctx.translate(0, 190 * (1 - u))
    form(ctx, [(-19, -20), (19, -20), (19, 178), (-19, 178)], hexc("#4A505C"), INK, (-19, 0), (24, 0), k=.02, w=2)
    for k in range(5):
        line(ctx, [(-11, 20 + 30 * k), (11, 20 + 30 * k)], INK, 3, .7)
    line(ctx, [(-14, -14), (-14, 172)], EDGE, 2, .6)
    form(ctx, [(-24, 172), (24, 172), (25, 200), (-25, 200)], hexc("#565E6A"), INK, (0, 172), (0, 200), k=.04, w=2)
    ctx.restore()


def asmi(ctx, x, y, s=1.0, ang=0.0, flip=False, mag=1.0, stock=True, scope=True, shadow=.45):
    at(ctx, x, y, ang, s, flip)
    if shadow:
        soft(ctx, -30, 40, 420, 120, (0, 0, 0), shadow)
    if stock:                                                  # side-folding skeleton stock
        tube(ctx, [(-246, -4), (-330, 0), (-372, 34), (-452, 40)], [10, 9, 9, 9], (EDGE, STEEL, INK), 8, 2)
        form(ctx, [(-440, 18), (-478, 14), (-520, 22), (-506, 60), (-494, 150), (-516, 154), (-530, 130), (-514, 78), (-462, 54)], STEEL, INK,
             (-440, 14), (-520, 154), k=.10, w=2)
    magazine(ctx, mag)
    form(ctx, [(-74, 48), (12, 48), (20, 70), (2, 96), (6, 112), (-6, 128), (-4, 144), (-16, 184), (-92, 180), (-84, 130)], hexc("#4A505C"), INK,
         (-70, 50), (0, 180), k=.10, w=2.2)                    # grip
    for k in range(9):
        line(ctx, [(-72 - k * .9, 80 + 11 * k), (-34 - k * .9, 82 + 11 * k)], INK, 3.4, .75)
    tube(ctx, [(16, 52), (24, 108), (62, 122), (112, 112), (122, 52)], [7, 7, 7, 7, 7], (EDGE, STEEL, INK), 6, 1.6)  # guard and trigger
    tube(ctx, [(66, 56), (58, 84), (48, 98)], [6, 5, 4], (EDGE, STEEL, INK), 5, 1)
    form(ctx, [(-238, 14), (140, 14), (134, 58), (-60, 60), (-232, 56)], hexc("#3A3E48"), INK, (0, 14), (0, 60), k=.02, w=2.2)   # carbon lower
    for k in range(26):
        line(ctx, [(-230 + 14 * k, 18), (-218 + 14 * k, 54)], (1, 1, 1), 1.4, .07)
    form(ctx, [(-250, -44), (-222, -56), (236, -56), (262, -38), (262, 22), (-250, 22)], hexc("#6A7280"), hexc("#15181E"), (0, -56), (0, 24), k=.02, w=2.4)
    line(ctx, [(-240, -46), (250, -46)], (1, 1, 1), 2.4, .5)
    for k in range(24):                                        # full-length rail
        ctx.rectangle(-226 + 19.6 * k, -70, 11, 15)
        rgba(ctx, hexc("#4E5662"))
        ctx.fill_preserve()
        stroke(ctx, INK, 1.4)
    for x0, w in ((34, 52), (110, 44), (180, 56)):            # slots and ejection port
        rrect(ctx, x0, -22, w, 18, 7)
        rgba(ctx, INK)
        ctx.fill()
        line(ctx, [(x0 + 5, -4), (x0 + w - 5, -4)], EDGE, 1.6, .6)
    rrect(ctx, -60, -30, 62, 24, 4)
    rgba(ctx, hexc("#0A0B0E"))
    ctx.fill()
    line(ctx, [(-56, -18), (-4, -18)], EDGE, 5, .8)
    circle(ctx, 2, 34, 9, INK)
    line(ctx, [(2, 34), (-16, 27)], EDGE, 5)
    text(ctx, "ASMI", -150, -14, 34, hexc("#D8DEE6"), font=CAPTION_FONT, bold=False, a=.9) if not flip else None
    tube(ctx, [(258, -8), (306, -8)], [13, 13], (EDGE, STEEL, INK), 7, 2)   # muzzle
    circle(ctx, 306, -8, 6, (0, 0, 0))
    tube(ctx, [(206, 24), (204, 60), (202, 134)], [16, 21, 22], (hexc("#6A7280"), hexc("#2E333C"), INK), 9, 2)   # front grip
    for k in range(6):
        line(ctx, [(186, 66 + 12 * k), (220, 66 + 12 * k)], INK, 3, .7)
    if scope:                                                  # red-dot sight
        form(ctx, [(-96, -72), (6, -72), (0, -98), (-90, -98)], STEEL, INK, (0, -98), (0, -70), k=.03, w=2)
        tube(ctx, [(-150, -126), (-96, -126)], [31, 27], (EDGE, STEEL, INK), 10, 2)
        tube(ctx, [(-96, -126), (34, -126)], [27, 27], (EDGE, STEEL, INK), 10, 2)
        tube(ctx, [(34, -126), (66, -126)], [31, 33], (EDGE, STEEL, INK), 10, 2)
        ctx.save()
        ctx.translate(82, -126)
        ctx.scale(9, 29)
        circle(ctx, 0, 0, 1, hexc("#D8463A"))
        ctx.restore()
        soft(ctx, 80, -138, 5, 12, (1, 1, 1), .9)
        circle(ctx, -32, -126, 15, INK)
        circle(ctx, -32, -126, 11, STEEL)
    ctx.restore()


def mp5(ctx, x, y, s=1.0, ang=0.0, flip=False, shadow=.45):
    """The German gun: round receiver, curved magazine ahead of the trigger, drum rear sight, hooded front sight."""
    at(ctx, x, y, ang, s, flip)
    if shadow:
        soft(ctx, -20, 40, 420, 120, (0, 0, 0), shadow)
    lt, md = hexc("#7E848E"), hexc("#34383F")
    form(ctx, [(-230, -34), (-330, -20), (-470, -14), (-480, 110), (-450, 112), (-330, 46), (-226, 26)], hexc("#4A4E56"), INK, (0, -34), (0, 110), k=.06, w=2.4)
    form(ctx, [(62, 44), (128, 44), (150, 130), (186, 214), (128, 232), (90, 150)], hexc("#6A7078"), INK, (62, 0), (170, 60), k=.14, w=2.2)
    for k in range(4):
        line(ctx, [(94 + 9 * k, 84 + 34 * k), (134 + 11 * k, 78 + 34 * k)], INK, 3, .6)
    form(ctx, [(-128, 40), (-44, 40), (-60, 92), (-92, 190), (-156, 178), (-132, 96)], hexc("#4A4E56"), INK, (-128, 40), (-60, 180), k=.12, w=2.2)
    tube(ctx, [(-50, 46), (-40, 100), (0, 108), (40, 96), (46, 46)], [6, 6, 6, 6, 6], (lt, md, INK), 6, 1.6)
    tube(ctx, [(0, 48), (-6, 72), (-14, 84)], [5, 5, 4], (lt, md, INK), 5, 1)
    form(ctx, [(-150, 8), (136, 8), (132, 48), (-146, 48)], hexc("#42464E"), INK, (0, 8), (0, 48), k=.03, w=2)
    tube(ctx, [(-232, -14), (150, -14)], [27, 27], (lt, md, INK), 12, 2.4)
    tube(ctx, [(120, -44), (300, -44)], [12, 10], (lt, md, INK), 7, 2)
    form(ctx, [(140, -30), (286, -28), (290, 14), (262, 30), (140, 30)], hexc("#50555E"), INK, (0, -30), (0, 30), k=.08, w=2.2)
    for k in range(6):
        line(ctx, [(160 + 20 * k, -18), (160 + 20 * k, 20)], INK, 4, .6)
    tube(ctx, [(286, -12), (356, -12)], [8, 8], (lt, md, INK), 6, 2)
    ctx.new_sub_path()
    ctx.arc(292, -62, 20, 0, math.tau)
    stroke(ctx, INK, 11)
    ctx.new_sub_path()
    ctx.arc(292, -62, 20, 0, math.tau)
    stroke(ctx, md, 6)
    line(ctx, [(292, -44), (292, -64)], lt, 4)
    form(ctx, [(-206, -40), (-166, -40), (-170, -74), (-202, -74)], lt, INK, (0, -74), (0, -38), k=.08, w=2)
    rrect(ctx, 0, -28, 64, 20, 4)
    rgba(ctx, INK)
    ctx.fill()
    ctx.save()
    ctx.translate(-96, -14)
    ctx.scale(-1 if flip else 1, 1)
    text(ctx, "MP5", 0, 0, 38, hexc("#E4E8EE"), font=CAPTION_FONT, bold=False, a=.95)
    ctx.restore()
    ctx.restore()


def muzzle_flash(ctx, x, y, s, t):
    q = (t * 10) % 1
    if q > .5:
        return
    glow(ctx, x, y, 240 * s, hexc("#FFC860"), .9)
    for k in range(9):
        an = (k - 4) * .30
        r = (150 - 24 * abs(k - 4)) * s * (.8 + .4 * rnd(k, int(t * 10)))
        line(ctx, [(x, y), (x + r * math.cos(an), y + r * math.sin(an))], hexc("#FFE9A0" if k % 2 else "#FF9A3A"), 13 * s * (1 - abs(k - 4) * .16))
    circle(ctx, x + 14 * s, y, 24 * s, (1, 1, .92))


# ============================================================ people with the gun

def vest(ctx):
    """Plate carrier in rig units."""
    form(ctx, [(-58, -694), (-30, -700), (-26, -652), (26, -652), (30, -700), (58, -694), (74, -610), (70, -478), (-70, -478), (-74, -610)], hexc("#7E7A56"), hexc("#2C2C1C"),
         (-70, -690), (70, -480), k=.06, w=2)
    for r_ in range(3):
        line(ctx, [(-66, -622 + 20 * r_), (66, -622 + 20 * r_)], hexc("#2C2C1C"), 4, .5)
    for k in range(3):
        x = -44 + 44 * k
        form(ctx, [(x - 19, -556), (x + 19, -556), (x + 19, -488), (x - 19, -488)], hexc("#8E8A62"), hexc("#3A3A26"), (x - 19, -556), (x + 19, -488), k=.04, w=1.6)
        form(ctx, [(x - 20, -560), (x + 20, -560), (x + 20, -534), (x - 20, -534)], hexc("#9A966C"), hexc("#4A4A30"), (x - 20, -560), (x + 20, -534), k=.04, w=1.4)
    for k, c in enumerate(("#FF8F1F", "#FFFFFF", "#128A2E")):
        ctx.rectangle(-18, -644 + 6 * k, 36, 6)
        rgba(ctx, hexc(c))
        ctx.fill()


def armed(ctx, x, y, s, t, who, pose="ready", mood="firm", flip=False, walk=False, kick=0.0, **kw):
    """A jawan with the Asmi. pose: ready (across the chest) | one (one-handed, arm out to +x)."""
    p = fg.WHO[who]

    def gun():
        vest(ctx)
        if pose == "ready":
            asmi(ctx, 14, -566, .36, -.34, shadow=0)
            fg.sleeve(ctx, p, (-88, -676), (-134, -560), (-2, -528), "fist", -1, 1.05)
            fg.sleeve(ctx, p, (88, -676), (142, -574), (92, -552), "fist", 1, 1.05)

    def aim():
        if pose == "one":
            fg.sleeve(ctx, p, (-88, -676), (-118, -560), (-106, -446), "fist", 1)
            k = 14 * kick
            asmi(ctx, 262 - k, -706, .42, -.03 - .03 * kick, shadow=0, stock=False)
            fg.sleeve(ctx, p, (88, -676), (168 - k * .5, -630), (238 - k, -654), "fist", 1, 1.15)
    person(ctx, x, y, s, t, who, "none", mood, flip=flip, walk=walk, arms=gun, front=aim, **kw)


def close_up(ctx, t, who, mood, s, cy, bg, x=540, tint="#081018", shade_a=.30, gun=False, **kw):
    ctx.save()
    camera(ctx, 1.5, 540, 700)
    bg(ctx, t)
    ctx.restore()
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc(tint), shade_a)
    ctx.fill()
    glow(ctx, x - 180, cy - 80, 640, hexc("#CFE8FF"), .30)
    person(ctx, x, cy + 800 * s, s, t, who, full=False, mood=mood, pose="none" if gun else "stand", arms=(lambda: vest(ctx)) if gun else None, **kw)


# ============================================================ places

def desk_room(ctx, t):
    """The colonel's study at night: shelves, window with stars, green lamp."""
    def base(c):
        vgrad(c, ((0, "#0E1626"), (.4, "#22324A"), (.7, "#1A2436"), (1, "#0A0E16")))
        c.rectangle(90, 260, 360, 420)
        g = cairo.LinearGradient(0, 260, 0, 680)
        g.add_color_stop_rgb(0, *hexc("#0A1438"))
        g.add_color_stop_rgb(1, *hexc("#3A5A9A"))
        c.set_source(g)
        c.fill()
        for k in range(40):
            circle(c, 96 + 348 * rnd(k, 1), 266 + 300 * rnd(k, 2), 1 + 2 * rnd(k, 3), (1, 1, 1), .8)
        circle(c, 350, 350, 34, hexc("#FFF4D0"))
        glow(c, 350, 350, 170, hexc("#CFE0FF"), .6)
        for d in (90, 270, 450):
            line(c, [(d, 254), (d, 686)], hexc("#4A3424"), 14)
        for d in (260, 470, 680):
            line(c, [(84, d), (456, d)], hexc("#4A3424"), 14)
        for r_ in range(4):                                    # book shelves
            y = 420 + 190 * r_
            c.rectangle(560, y - 170, 600, 170)
            rgba(c, hexc("#16100C"))
            c.fill()
            x, k = 572, 0
            while x < 1120:
                w, h = 18 + 26 * rnd(k, r_), 100 + 54 * rnd(k, r_ + 5)
                col = hexc(("#7A3A34", "#3A5A6A", "#8A6A3A", "#3E5A3E", "#5A4A6A")[int(5 * rnd(k, r_ + 9))])
                form(c, [(x, y - h), (x + w, y - h), (x + w, y), (x, y)], mix(col, (1, 1, 1), .2), mix(col, (0, 0, 0), .5), (x, 0), (x + w, 0), k=.01, w=1.4)
                line(c, [(x + 4, y - h + 18), (x + w - 4, y - h + 18)], hexc("#E0C080"), 3, .7)
                x += w + 2
                k += 1
            c.rectangle(548, y, 620, 18)
            rgba(c, hexc("#7A5232"))
            c.fill()
    fg.stamp(ctx, fg.cached("asmi_desk", base))


def blueprint(ctx, x, y, w, h, u, ang=0.0):
    """Blue sheet; u 0..1 draws the gun's outline on it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    soft(ctx, 10, 20, w * .62, h * .7, (0, 0, 0), .5)
    form(ctx, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], hexc("#2E74C0"), hexc("#123E78"), (-w / 2, -h / 2), (w / 2, h / 2), k=.005, w=3)
    for k in range(1, 16):
        line(ctx, [(-w / 2 + w * k / 16, -h / 2), (-w / 2 + w * k / 16, h / 2)], (1, 1, 1), 1.4, .16)
    for k in range(1, 9):
        line(ctx, [(-w / 2, -h / 2 + h * k / 9), (w / 2, -h / 2 + h * k / 9)], (1, 1, 1), 1.4, .16)
    q = w / 960
    P = [(-250, 22), (-250, -44), (-222, -56), (236, -56), (262, -38), (262, -20), (306, -20), (306, 4), (262, 4), (262, 22), (226, 24), (224, 134), (182, 134),
         (186, 24), (122, 24), (112, 112), (62, 122), (24, 108), (16, 60), (2, 96), (-16, 184), (-92, 180), (-74, 58), (-232, 56), (-250, 22), (-330, 0), (-372, 34),
         (-452, 40), (-500, 24), (-494, 150)]
    n = max(2, int(len(P) * clamp(u)))
    ctx.scale(q, q)
    ctx.translate(60, -10)
    line(ctx, P[:n], hexc("#EAF6FF"), 7)
    if u > .7:
        a = clamp((u - .7) / .3)
        for (x0, y0), (x1, y1) in (((-250, -110), (306, -110)), ((-250, -124), (-250, -96)), ((306, -124), (306, -96)), ((352, -56), (352, 184)), ((338, 184), (366, 184))):
            line(ctx, [(x0, y0), (x1, y1)], hexc("#FFE08A"), 4, a)
    ctx.restore()
    return


def lab(ctx, t):
    """Bright DRDO-style workshop: glass wall, machines, blue light strips."""
    def base(c):
        vgrad(c, ((0, "#0C1E34"), (.35, "#2A5A82"), (.6, "#6AA0C0"), (.62, "#3A5870"), (1, "#0E1824")))
        for k in range(8):
            x = -40 + 160 * k
            form(c, [(x, 260), (x + 148, 260), (x + 148, 1080), (x, 1080)], hexc("#4E86A8"), hexc("#1E4058"), (x, 260), (x + 148, 1080), k=.004, w=3)
            line(c, [(x + 22, 290), (x + 84, 1060)], (1, 1, 1), 18, .07)
        for y in (180, 226):
            line(c, [(-100, y), (W + 100, y)], hexc("#DFF6FF"), 13, .9)
            soft(c, W / 2, y, 760, 70, hexc("#9FE0FF"), .5)
        for x, w, h in ((-30, 220, 330), (880, 260, 420)):
            form(c, [(x, 1080 - h), (x + w, 1080 - h), (x + w, 1120), (x, 1120)], hexc("#D8E2EA"), hexc("#5A6E80"), (x, 0), (x + w, 0), k=.02, w=3)
            c.rectangle(x + 34, 1080 - h + 40, w - 68, 110)
            rgba(c, hexc("#0C2A3A"))
            c.fill()
            for k in range(4):
                line(c, [(x + 48, 1080 - h + 62 + 20 * k), (x + 60 + (w - 130) * rnd(k, w), 1080 - h + 62 + 20 * k)], hexc("#5FE0B0"), 6, .9)
        g = cairo.LinearGradient(0, 1110, 0, H)
        g.add_color_stop_rgb(0, *hexc("#8AA4B4"))
        g.add_color_stop_rgb(1, *hexc("#1A2632"))
        c.rectangle(-200, 1110, W + 400, H)
        c.set_source(g)
        c.fill()
        for k in range(-10, 11):
            line(c, [(540 + 90 * k, 1110), (540 + 290 * k, H + 80)], hexc("#24384A"), 3, .5)
    fg.stamp(ctx, fg.cached("asmi_lab", base))


def target_range(ctx, t):
    """Indoor firing range: lanes of light going to the far wall."""
    def base(c):
        vgrad(c, ((0, "#14161C"), (.36, "#3A3E48"), (.5, "#6A665A"), (1, "#16140F")))
        c.rectangle(420, 520, 440, 360)
        rgba(c, hexc("#B89A66"))
        c.fill()
        soft(c, 640, 690, 420, 330, hexc("#FFE2A0"), .7)
        for k in range(7):
            c.move_to(420 + 440 * k / 6, 880)
            c.line_to(-700 + 2700 * k / 6, H + 100)
            stroke(c, hexc("#0E0C0A"), 5, .6)
        for k in range(6):
            q = (k / 6) ** 1.6
            y = lerp(500, -260, q)
            w = lerp(430, 1900, q)
            line(c, [(640 - w / 2, y), (640 + w / 2, y)], hexc("#FFF2CC"), 8 + 26 * q, .9)
            soft(c, 640, y, w * .6, 40 + 80 * q, hexc("#FFE2A0"), .45)
        for d in (-1, 1):
            c.move_to(640 + d * 220, 500)
            c.line_to(640 + d * 1300, -320)
            c.line_to(640 + d * 1300, H + 300)
            c.line_to(640 + d * 220, 880)
            c.close_path()
            rgba(c, hexc("#20242C"), .75)
            c.fill()
    fg.stamp(ctx, fg.cached("asmi_range", base))


def armoury(ctx, t):
    def base(c):
        vgrad(c, ((0, "#1A1E16"), (.4, "#4A4E3A"), (.7, "#32362A"), (1, "#0E100A")))
        for k in range(9):
            line(c, [(k * 135, 120), (k * 135, 1240)], hexc("#23261C"), 5, .6)
        for x in (270, 810):
            soft(c, x, 230, 420, 260, hexc("#FFE6A0"), .55)
            form(c, [(x - 90, 150), (x + 90, 150), (x + 120, 196), (x - 120, 196)], hexc("#7A8068"), hexc("#23261C"), (0, 150), (0, 196), k=.04, w=2)
            line(c, [(x - 100, 200), (x + 100, 200)], hexc("#FFF8DC"), 11)
        g = cairo.LinearGradient(0, 1240, 0, H)
        g.add_color_stop_rgb(0, *hexc("#6A6A52"))
        g.add_color_stop_rgb(1, *hexc("#14150E"))
        c.rectangle(-200, 1240, W + 400, H)
        c.set_source(g)
        c.fill()
        for x, y, w, h in ((-70, 1330, 400, 210), (360, 1360, 400, 210), (790, 1320, 400, 210), (-160, 1580, 560, 360), (430, 1600, 620, 360), (1070, 1570, 400, 360)):
            soft(c, x + w / 2, y + h, w * .6, 50, (0, 0, 0), .6)                # wooden ammunition crates
            form(c, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], hexc("#8A8A56"), hexc("#34361E"), (x, y), (x + w, y + h), k=.003, w=3)
            for j in range(1, 4):
                line(c, [(x + 4, y + h * j / 4), (x + w - 4, y + h * j / 4)], hexc("#23261A"), 4, .7)
            for q in (.10, .90):
                c.rectangle(x + w * q - 16, y, 32, h)
                rgba(c, hexc("#A09A62"), .9)
                c.fill_preserve()
                stroke(c, hexc("#23261A"), 2.4)
                for j in range(3):
                    circle(c, x + w * q, y + h * (.15 + .35 * j), 5, hexc("#23261A"))
            text(c, "9 x 19 MM", x + w / 2, y + h * .38, h * .20, hexc("#F0E6B0"), font=CAPTION_FONT, bold=False, a=.75)
            line(c, [(x + w * .38, y + h * .70), (x + w * .62, y + h * .70)], hexc("#1A140C"), 12)
    fg.stamp(ctx, fg.cached("asmi_store", base))


# ============================================================ scenes: two shots each

class Saamne(Cued):
    def beats(self, d):
        return {"a": self.cue("ASMI", d * .42), "c": max(1.8, self.cue("CHAAR", d * .58) - .05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.04, "thud"), (max(.3, b["a"] - .25), "whoosh"), (b["a"], "boom"), (b["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            u = clamp(t / b["c"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, ease_in_out(u)), 540, 720)
            hm.glacier(ctx, t, "day")
            q = clamp((t - b["a"] + .1) / .3)                  # the Asmi pushes forward on its name
            soft(ctx, 540, 520, 560, 220, hexc("#FF8A7A"), .35)
            mp5(ctx, 560 + 26 * ease_out_cubic(q), 480 + 5 * math.sin(t * 2), .98, .04 * math.sin(t), flip=True)
            glow(ctx, 520, 900, 420 + 160 * q, hexc("#FFE08A"), .35 + .35 * q)
            asmi(ctx, 590 - 10 * q, 900 + 6 * math.sin(t * 2 + 1), 1.0 + .10 * ease_out_back(q), -.03)
            ctx.restore()
            hm.snowfall(ctx, t, 60)
            flash(ctx, t, b["a"], (1, .95, .8), .35, .2)
        else:
            u = clamp((t - b["c"]) / max(.6, d - b["c"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 540, 640)
            hm.glacier(ctx, t, "day")
            contact(ctx, 540, 2130, 240)
            armed(ctx, 540, 2130, 1.95, t, "fauji", "ready", lit="#FFF0D0", lit_a=.25)
            ctx.restore()
            hm.snowfall(ctx, t, 70, seed=4)


class Colonel(Cued):
    def beats(self, d):
        return {"l": max(1.6, self.cue("DRDO", d * .55) - .15)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2, "tick"), (0.7, "tick"), (1.2, "tick"), (b["l"], "whoosh"), (b["l"] + .55, "zap"), (b["l"] + 1.0, "shimmer")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["l"]
        if t < n:
            u = clamp(t / n)
            ctx.save()
            camera(ctx, lerp(1.0, 1.14, ease_in_out(u)), 540, 820)
            desk_room(ctx, t)
            glow(ctx, 860, 760, 520, hexc("#FFE09A"), .6)
            p = fg.WHO["colonel"]
            person(ctx, 500, 1700, 1.25, t, "colonel", "none", "firm", look=(.25, 1.0), lit="#FFD890", lit_a=.3)
            form(ctx, [(-60, 1150), (W + 60, 1150), (W + 200, 1420), (-200, 1420)], hexc("#A8703E"), hexc("#5A3418"), (0, 1150), (0, 1420), k=.004, w=3)
            form(ctx, [(-200, 1420), (W + 200, 1420), (W + 200, H + 100), (-200, H + 100)], hexc("#6A4020"), hexc("#180C06"), (0, 1420), (0, H), k=.004, w=3)
            ctx.save()
            ctx.translate(530, 1140)
            ctx.transform(cairo.Matrix(1, 0, -.10, .70, 0, 0))
            blueprint(ctx, 0, 0, 800, 400, .15 + .85 * u)
            ctx.restore()
            hx, hy = 620 + 60 * math.sin(t * 5), 1120 + 26 * math.sin(t * 7.3)
            fg.sleeve(ctx, p, (390, 856), (290, 1020), (350, 1130), "relaxed", -1, 1.3)
            fg.sleeve(ctx, p, (610, 856), (760, 1010), (hx + 20, hy - 14), "fist", -1, 1.3)
            line(ctx, [(hx - 22, hy + 20), (hx + 24, hy - 66)], hexc("#FFC83A"), 12)
            line(ctx, [(hx - 28, hy + 32), (hx - 20, hy + 16)], hexc("#1A1410"), 8)
            tube(ctx, [(940, 1170), (950, 900), (880, 790)], [10, 8, 8], (fg.GOLD_L, fg.GOLD, fg.GOLD_D), 6, 2)   # lamp
            form(ctx, [(800, 800), (900, 752), (950, 810), (820, 872)], hexc("#4ABF7A"), hexc("#0E4A2A"), (800, 760), (940, 860), k=.14, w=2)
            soft(ctx, 800, 900, 130, 90, hexc("#FFF2C0"), .7)
            ctx.restore()
        else:
            u = clamp((t - n) / max(.7, d - n))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(u)), 540, 800)
            lab(ctx, t)
            for x, w, m, lk in ((200, "colonel", "smile", (.8, .1)), (880, "engineer", "smile", (-.8, .1))):
                contact(ctx, x, 1630, 130)
                person(ctx, x, 1630, 1.0, t + x, w, "stand", m, look=lk)
            q = ease_in_out(clamp((t - n - .15) / .8))         # drawing turns into metal, left to right
            ctx.translate(0, -150)
            glow(ctx, 540, 660, 460, hexc("#8FE0FF"), .55)
            blueprint(ctx, 540, 640, 780, 380, 1)
            xs = lerp(130, 950, q)
            ctx.save()
            ctx.rectangle(-200, 0, xs + 200, H)
            ctx.clip()
            rgba(ctx, hexc("#0E2036"), .92)
            rrect(ctx, 150, 450, 780, 380, 6)
            ctx.fill()
            soft(ctx, 540, 640, 380, 180, hexc("#BFEAFF"), .5)
            asmi(ctx, 600, 634, .80, shadow=.2)
            ctx.restore()
            if 0 < q < 1:
                line(ctx, [(xs, 430), (xs, 850)], hexc("#E8FCFF"), 8)
                glow(ctx, xs, 640, 190, hexc("#8FE8FF"), .9)
                for k in range(16):
                    r = 30 + 110 * rnd(k, int(t * 20))
                    an = math.tau * rnd(k, int(t * 20) + 3)
                    line(ctx, [(xs, 640), (xs + r * math.cos(an), 640 + r * math.sin(an))], hexc("#FFE9A0"), 3, .8)
            ctx.restore()


class Haath(Cued):
    def beats(self, d):
        return {"m": max(1.0, self.cue("DAALI", d * .34)), "h": max(1.6, self.cue("YE", d * .52) - .05), "f": self.cue("CHALNE", d * .78)}

    def events(self, d):
        b = self.beats(d)
        f = [(b["h"] + .5 + .2 * k, "tock") for k in range(int(max(0, d - b["h"] - .6) / .2))]
        return [(max(.05, b["m"] - .3), "whoosh"), (b["m"] + .12, "thud")] + f

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["h"]:
            u = clamp(t / b["h"])
            q = ease_in_out(clamp((t - .25) / (b["m"] - .15)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 540, 760)
            armoury(ctx, t)
            glow(ctx, 540, 720, 640, hexc("#FFD890"), .5)
            sh = 7 * math.sin(t * 60) * clamp(1 - abs(t - b["m"] - .14) / .12)
            asmi(ctx, 590, 600 + sh, 1.5, -.05, mag=q, stock=False, shadow=.3)
            if q < 1:                                          # hand pushing the magazine up
                y = lerp(1290, 1010, q)
                ctx.save()
                ctx.translate(492, y + 50)
                ctx.scale(2.6, 2.6)
                fg.sleeve(ctx, fg.WHO["fauji"], (-96, 330), (-40, 190), (0, 0), "fist", -1, 1.1)
                ctx.restore()
            ctx.restore()
            if t > b["m"] + .12:
                k = clamp((t - b["m"] - .12) / .5)
                ctx.new_sub_path()
                ctx.arc(530, 830, 60 + 260 * k, 0, math.tau)
                stroke(ctx, hexc("#FFE08A"), 12 * (1 - k) + 1, 1 - k)
            flash(ctx, t, b["m"] + .12, (1, .9, .6), .4, .18)
        else:
            u = clamp((t - b["h"]) / max(.7, d - b["h"]))
            on = t > b["h"] + .45
            k = max(0, 1 - ((t * 10) % 1) * 2) if on else 0
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 520, 680)
            target_range(ctx, t)
            contact(ctx, 330, 2020, 220)
            armed(ctx, 330, 2020, 1.75, t, "fauji2", "one", kick=k, look=(.9, 0), lit="#FFE0A0", lit_a=.3)
            if on:
                mx, my = 330 + 1.75 * (262 - 14 * k + 306 * .42), 2020 - 1.75 * 718
                muzzle_flash(ctx, min(mx, 1010), my, 1.0, t)
                for j in range(7):                             # empty cases
                    q = (t * 1.6 + j / 7) % 1
                    ctx.save()
                    ctx.translate(760 - 190 * q - 40 * rnd(j, 1), my - 60 - 260 * q + 900 * q * q)
                    ctx.rotate(t * 14 + j)
                    ctx.rectangle(-13, -5, 26, 10)
                    rgba(ctx, hexc("#F2C24A"))
                    ctx.fill_preserve()
                    stroke(ctx, hexc("#6A4408"), 2)
                    ctx.restore()
            ctx.restore()


class Kamaan(Cued):
    def beats(self, d):
        return {"k": max(1.5, self.cue("UTTARI", d * .55) - .2)}

    def events(self, d):
        k = self.beats(d)["k"]
        return [(.12 + .17 * j, "tick") for j in range(int(min(k, 2) / .17))] + [(k, "whoosh"), (k + .5, "soft_thud"), (k + .95, "soft_thud")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["k"]
        if t < n:
            u = clamp(t / n)
            ctx.save()
            camera(ctx, lerp(1.28, 1.0, ease_in_out(u)), 540, 620)
            armoury(ctx, t)
            for r_ in range(6):                                # rows drop on to the racks one after another
                y = 330 + 158 * r_
                form(ctx, [(30, y + 66), (1050, y + 66), (1050, y + 84), (30, y + 84)], hexc("#9A7A4A"), hexc("#3A2A14"), (0, y + 66), (0, y + 84), k=.004, w=2)
                for c in range(3):
                    q = clamp((t - .02 - .045 * (r_ * 1.2 + c)) / .18)
                    if q > 0:
                        asmi(ctx, 220 + 340 * c, y - 60 * (1 - q) ** 2, .31, 0, shadow=.3)
            soft(ctx, 540, 250, 620, 240, hexc("#FFE8A8"), .25)
            ctx.restore()
        else:
            u = clamp((t - n) / max(.7, d - n))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 900)
            hm.glacier(ctx, t, "dawn")
            for j in range(7):                                 # patrol line along the ridge
                x, y = 1010 - 90 * j + 60 * u, 1080 + 5 * j
                fg.silhouette(ctx, lambda x=x, y=y, j=j: person(ctx, x, y, .17, t + j, "fauji", "guard", walk=True), hexc("#3A4068"), hexc("#FFE0C0"), -2, -2)
            for x, y, s, w in ((800, 1470, .92, "fauji2"), (270, 1590, 1.12, "fauji")):
                sx = x + 40 * u
                contact(ctx, sx, y, 150 * s, .35)
                armed(ctx, sx, y, s, t + x, w, "ready", walk=True, lit="#FFD8A8", lit_a=.3)
            ctx.restore()
            hm.snowfall(ctx, t, 110, 420)


def balance(ctx, t, left, right):
    """Brass balance; left / right 0..1 = how far each load has landed (the beam tips to the heavier side)."""
    tip = .16 * (right - left) + .010 * math.sin(t * 3)
    cx, cy = 540, 330
    form(ctx, [(cx - 170, 1180), (cx + 170, 1180), (cx + 210, 1236), (cx - 210, 1236)], fg.GOLD_L, fg.GOLD_D, (0, 1180), (0, 1236), k=.05, w=3)
    tube(ctx, [(cx, 1190), (cx, cy)], [26, 15], (fg.GOLD_L, fg.GOLD, fg.GOLD_D), 10, 2.4)
    pans = []
    for d in (-1, 1):
        ex, ey = cx + d * 290 * math.cos(tip), cy + d * 290 * math.sin(tip)
        px, py = cx + d * 280, ey + 590
        for q in (-1, 1):
            line(ctx, [(ex, ey), (px + q * 222, py)], fg.GOLD_D, 7)
            line(ctx, [(ex - 1, ey), (px + q * 222 - 1, py)], fg.GOLD_L, 3)
        pans.append((px, py))
    a, b = (cx - 300 * math.cos(tip), cy - 300 * math.sin(tip)), (cx + 300 * math.cos(tip), cy + 300 * math.sin(tip))
    tube(ctx, [a, (cx, cy - 10), b], [11, 20, 11], (fg.GOLD_L, fg.GOLD, fg.GOLD_D), 10, 2.4)
    circle(ctx, cx, cy - 8, 34, fg.GOLD_D)
    circle(ctx, cx - 2, cy - 10, 29, fg.GOLD)
    circle(ctx, cx - 8, cy - 18, 10, fg.GOLD_L)
    return pans


def pan(ctx, x, y):
    form(ctx, [(x - 240, y), (x + 240, y), (x + 170, y + 52), (x, y + 68), (x - 170, y + 52)], fg.GOLD_L, fg.GOLD_D, (x - 200, y), (x + 200, y + 66), k=.12, w=3)
    line(ctx, [(x - 236, y + 3), (x + 236, y + 3)], (1, 1, .9), 4, .8)


class Daam(Cued):
    def beats(self, d):
        c = self.cue
        return {"m": c("MP5", d * .28), "t": c("UTNE", d * .56), "s": max(2.6, min(d - .9, c("JAATI", d * .84)))}

    def events(self, d):
        b = self.beats(d)
        return [(b["m"] - .12, "pop")] + [(b["t"] + .10 + .2 * k, "pop") for k in range(3)] + [(b["s"], "boom"), (b["s"] + .1, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["s"]:
            u = clamp(t / b["s"])
            ctx.save()
            camera(ctx, lerp(1.06, 1.0, ease_in_out(u)), 540, 800)
            armoury(ctx, t)
            glow(ctx, 540, 700, 640, hexc("#FFE09A"), .55)
            form(ctx, [(-120, 1226), (W + 120, 1226), (W + 260, 1350), (-260, 1350)], hexc("#B88450"), hexc("#6A421E"), (0, 1226), (0, 1350), k=.003, w=3)
            form(ctx, [(-260, 1350), (W + 260, 1350), (W + 260, H + 100), (-260, H + 100)], hexc("#5E3A1C"), hexc("#180E06"), (0, 1350), (0, H), k=.003, w=3)
            for k in range(6):
                line(ctx, [(-60 + 230 * k, 1356), (-60 + 230 * k, H + 60)], hexc("#241408"), 6, .7)
            soft(ctx, 540, 1250, 420, 60, (0, 0, 0), .4)
            ql = ease_out_cubic(clamp((t - b["m"] + .2) / .3))
            qs = [ease_out_cubic(clamp((t - b["t"] + .15 - .2 * k) / .25)) for k in range(3)]
            (lx, ly), (rx, ry) = balance(ctx, t, ql, sum(qs) / 3)
            if ql > 0:
                mp5(ctx, lx + 24, ly - 100 - 600 * (1 - ql), .50, 0, shadow=.2)
            pan(ctx, lx, ly)
            for k, q in enumerate(qs):
                if q > 0:
                    asmi(ctx, rx + 48, ry - 72 - 124 * k - 600 * (1 - q), .50, 0, shadow=.2)
            pan(ctx, rx, ry)
            ctx.restore()
            sparks(ctx, t, 22, hexc("#FFE08A"))
        else:
            u = clamp((t - b["s"]) / max(.7, d - b["s"]))
            ctx.save()
            camera(ctx, lerp(1.10, 1.0, ease_in_out(u)), 540, 800)
            hm.glacier(ctx, t, "day")
            flag(ctx, 640, 1500, t, "india", 2.3, 480)
            for x, w, fl in ((200, "fauji2", False), (905, "colonel", False)):
                contact(ctx, x, 1600, 130)
                if w == "colonel":
                    person(ctx, x, 1600, 1.02, t + x, w, "salute", "smile")
                else:
                    armed(ctx, x, 1600, 1.02, t + x, w, "ready", "calm")
            contact(ctx, 530, 1800, 180)
            armed(ctx, 530, 1800, 1.36, t, "fauji", "ready", "smile", lit="#FFF0D0", lit_a=.3)
            ctx.restore()
            hm.snowfall(ctx, t, 60)
            flash(ctx, t, b["s"], (1, 1, .9), .6, .25)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Saamne().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"saamne": Saamne, "colonel": Colonel, "haath": Haath, "kamaan": Kamaan, "daam": Daam}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "MP5 vs ASMI: Ek Ke Daam Mein Teen Desi Gun? #shorts",
        "4 Mahine Mein Bani Desi Gun... MP5 Se Teen Guna Sasti #shorts",
        "ASMI Machine Pistol: Indian Army Ne 550 Kyun Li? #shorts",
    ],
    "title": "MP5 vs ASMI: Ek Ke Daam Mein Teen Desi Gun? #shorts",
    "thumb_text": "1 = 3",
    "queries": ["asmi machine pistol", "asmi vs mp5", "indian army gun", "drdo asmi"],
    "description": (
        "ASMI machine pistol vs MP5: Indian Army ki ye desi 9 mm gun sirf 4 mahine mein develop hui. Army officer Prasad "
        "Bansod ne ise DRDO ki ARDE (Pune) ke saath design kiya. Magazine grip ke andar lagti hai, isliye ise ek haath se "
        "bhi chalaya ja sakta hai. 550 ASMI Army ki Northern Command ko mil chuki hain, aur February 2026 mein Assam Rifles "
        "ne 1,013 ka order diya.\n\n"
        "Daam: PIB ke mutabik ek ASMI banane ka kharcha 50,000 rupaye se kam hai. Media reports ise MP5 ke daam ka karib ek "
        "tihai batati hain (ye anumaan hai, contract ka daam alag ho sakta hai).\n\n"
        "Aap kise chunoge: duniya bhar mein aazmayi MP5, ya teen desi ASMI? Comment mein likho.\n\n"
        "Sources: Janes, News On AIR, SSBCrack, Wikipedia (ASMI).\n\n"
        "#Shorts #ASMI #IndianArmy #DRDO #RealityShift"
    ),
    "tags": ["asmi machine pistol", "asmi vs mp5", "indian army", "drdo", "asmi gun", "mp5", "made in india gun", "lokesh machines",
             "northern command", "assam rifles", "reality shift"],
    "hashtags": ["#Shorts", "#ASMI", "#IndianArmy"],
    "pinned_comment": "Budget ek hi hai: 1 MP5 jo 60 saal se aazmayi hui hai, ya 3 desi ASMI? Aap kya loge aur kyun? 👇",
}


def thumbnail(ctx):
    ctx.save()
    hm.glacier(ctx, 1.0, "day", 1180)
    ctx.restore()
    soft(ctx, 540, 700, 620, 260, hexc("#FF6A5A"), .5)
    mp5(ctx, 560, 720, 1.05, .03, flip=True)
    glow(ctx, 540, 1330, 640, hexc("#FFE08A"), .8)
    for k in range(3):
        asmi(ctx, 590, 1070 + 290 * k, .95, -.03)
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .02, .05, .10, 1)
    g.add_color_stop_rgba(.7, .02, .05, .10, .8)
    g.add_color_stop_rgba(1, .02, .05, .10, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    text(ctx, "1 MP5 = 3 ASMI", 540, 230, 152, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "SACH MEIN?", 540, 430, 130, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.asmi_pistol")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
