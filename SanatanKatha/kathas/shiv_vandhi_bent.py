"""Shiv Ji Ne Ek Budhi Maa Ke Liye Bent Kyun Khaya? (~24 s, 5 scenes / 10 shots, loop). 18 Dec 2026.

Thiruvilaiyadal Puranam leela "Pittukku Man Sumandha": the Vaigai floods Madurai, every house must send one labourer to
the bank; old Vandhi, a puttu seller with no one to send, prays to Shiv; a young labourer works for her for puttu, then
sleeps instead of working; the Pandya king strikes his back with a cane and the blow lands on every back in the world -
the labourer was Shiv himself.

  1. kyun   - the king's cane over the labourer, a golden Shiv behind him -> close-up: the calm labourer, third eye glowing
  2. baadh  - the Vaigai floods Madurai -> the king on the bank sends every house's labourer, baskets of mud
  3. pukar  - Vandhi in her hut prays before a small Shivling -> a young labourer stands in the glowing doorway
  4. bent   - he sleeps under a palm by his empty basket -> the king swings the cane down on his back
  5. shiv   - the blow ripples through everyone, the king grabs his own back -> the labourer becomes Shiv; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back, rnd  # noqa: F401
from core.hook_text import hook_text
from core import murti as m
from core import parivar as p
import core.devta as dv
from core.kurukshetra import cached, cloud, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, soft, stroke, tube

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import camera, flash, rays, shade, sparkle_burst, sparks

TOPIC = "SHIV JI VANDHI MAA PITTU MAN SUMANDHA MADURAI VAIGAI BAADH RAJA KA BENT"
OUTPUTS = {"edge": "shiv_vandhi_bent_short.mp4", "files": "shiv_vandhi_bent_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 82
MUSIC_SEED = 1819
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45

SOURCES = [
    "Thiruvilaiyadal Puranam (Paranjothi Munivar), Man Sumandha Padalam: Shiva carries earth for the old woman Vandhi during the "
    "Vaigai flood and takes the Pandya king's cane blow, felt by all beings - https://en.wikipedia.org/wiki/Thiruvilaiyadal_Puranam",
    "Dinamalar temple news, 'Carrying the sand' (Man Sumantha Padalam) - https://temple.dinamalar.com/en/news_detail.php?id=2168",
    "Hindu Blog, the Avani Moolam puttu festival at Madurai - https://www.hindu-blog.com/2026/02/story-of-avani-moolam-puttu-festival-at.html",
    "Variants differ on details (idle or asleep, how the king learned of it); this Short keeps the common core.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("kyun", "The king's cane over a labourer with a basket, a golden Shiv behind him; close-up: his calm face, third eye glowing",
       [("शिव जी ने", "SHIV JI NE"), ("एक बूढ़ी मां के लिए,", "EK BOODHI MAA KE LIYE,"), ("मजदूर बनकर", "MAJDOOR BANKAR"), ("बेंत क्यों खाई।", "BENT KYUN KHAYI.")], "build"),
    _s("baadh", "The Vaigai floods Madurai; the king on the bank, every house sends a labourer with a basket",
       [("मदुरै में बाढ़ आई,", "MADURAI MEIN BAADH AAYI,"), ("तो हर घर से", "TO HAR GHAR SE"), ("एक मजदूर", "EK MAJDOOR"), ("मांगा गया।", "MAANGA GAYA.")]),
    _s("pukar", "Old Vandhi prays before a small Shivling in her hut; a young labourer appears in the glowing doorway",
       [("उस अकेली मां ने", "US AKELI MAA NE"), ("शिव को पुकारा,", "SHIV KO PUKAARA,"), ("तो एक युवक", "TO EK YUVAK"), ("मजदूर बनकर आ गया।", "MAJDOOR BANKAR AA GAYA.")], "low"),
    _s("bent", "He sleeps under a palm by his empty basket; the king swings the cane down on his back",
       [("पर वो काम छोड़कर", "PAR VO KAAM CHHODKAR"), ("सो गया,", "SO GAYA,"), ("तो राजा ने उसे", "TO RAJA NE USE"), ("बेंत मारा।", "BENT MAARA.")], "build"),
    _s("shiv", "The blow ripples through everyone, the king grabs his own back; the labourer becomes Shiv; cross-fade to scene 1",
       [("वो बेंत", "VO BENT"), ("पूरी दुनिया की पीठ पर लगा,", "POORI DUNIYA KI PEETH PAR LAGA,"), ("क्योंकि वो मजदूर", "KYUNKI VO MAJDOOR"), ("खुद शिव थे।", "KHUD SHIV THE.")], "awe"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "SHIV": hexc("#9AD0FF"), "BOODHI": SAFF, "MAA": SAFF, "MAJDOOR": GOLD_A, "BENT": hexc("#FF8A80"), "KYUN": SAFF, "MADURAI": GOLD_A,
    "BAADH": hexc("#82C4FF"), "AKELI": SAFF, "PUKAARA": GOLD_A, "YUVAK": GOLD_A, "SO": hexc("#FF8A80"), "RAJA": GOLD_A, "MAARA": hexc("#FF8A80"),
    "DUNIYA": hexc("#FF8A80"), "PEETH": hexc("#FF8A80"), "KHUD": GOLD_A,
})

# =============================================================================
# Cast (own faces and clothes, registered in the parivar face kit)
# =============================================================================
SHIV_SKIN = (hexc("#DCEAF8"), hexc("#8FB0D6"), hexc("#3A5680"))
MAJ_SKIN = (hexc("#D9A274"), hexc("#A66E46"), hexc("#55321E"))
RAJA_SKIN = (hexc("#EFC29A"), hexc("#C98E62"), hexc("#74462C"))
VAN_SKIN = (hexc("#E4B088"), hexc("#B27A52"), hexc("#5E3A22"))
VAN_SARI = (hexc("#F6F0E2"), hexc("#D8CCB0"), hexc("#7A6A4A"))
VAN_BLOUSE = (hexc("#7AB88A"), hexc("#3A7A4E"), hexc("#163A22"))
BROWN_HAIR = (hexc("#3A2A22"), hexc("#120C0A"))
SLEEP = [0.0]         # 1 = the labourer's eyes are shut
THIRD = [0.0]         # glow of the third eye on the labourer's forehead


def _lids(ctx, skin, q):
    """Close both eyes: skin lids over the painted eyes, lashes as a curve."""
    if q <= 0:
        return
    for d in (-1, 1):
        m.smooth(ctx, [(d * 19 - 14, -4), (d * 19, -12), (d * 19 + 14, -4), (d * 19 + 13, 3), (d * 19, 6), (d * 19 - 13, 3)], k=0.16)
        rgba(ctx, m.mix(skin[1], skin[0], 0.35), q)
        ctx.fill()
        ctx.move_to(d * 19 - 12, 1)
        ctx.curve_to(d * 19 - 5, 6, d * 19 + 5, 6, d * 19 + 12, 1)
        stroke(ctx, hexc("#1A0C0C"), 2.2, q)


def _tripundra(ctx, a=1.0, w=40):
    for k in range(3):
        y = -50 + 6 * k
        ctx.move_to(-w, y + 2)
        ctx.curve_to(-w / 2, y - 1, w / 2, y - 1, w, y + 2)
        stroke(ctx, hexc("#F4F2EE"), 3.0, 0.9 * a)


def head_shiv(ctx, t):
    hi, lo = BROWN_HAIR
    for d in (-1, 1):                                                         # long locks over the shoulders
        form(ctx, [(d * 44, -30), (d * 60, -12), (d * 68, 40), (d * 66, 100), (d * 52, 110), (d * 50, 50), (d * 44, 4)], hi, lo, (-60, -30), (60, 100), w=1.0)
    form(ctx, [(-47, -6), (-52, -36), (-44, -66), (-20, -82), (0, -84), (20, -82), (44, -66), (52, -36), (47, -6), (40, -30), (20, -46), (0, -50), (-20, -46), (-40, -30)],
         hi, lo, (-36, -84), (40, -24), k=0.15, w=1)
    form(ctx, [(-34, -72), (-42, -112), (-32, -152), (0, -176), (32, -152), (42, -112), (34, -72)], hi, lo, (-30, -170), (36, -80), k=0.18, w=1.2,
         inside=lambda: [(ctx.move_to(-30 + 10 * k, -80), ctx.curve_to(-34 + 11 * k, -120, -20 + 7 * k, -150, -4 + 3 * k, -172), stroke(ctx, hexc("#6A5040"), 1.6, 0.6))
                         for k in range(7)])
    for k in range(9):                                                        # rudraksh band round the jata
        circle(ctx, -32 + 8 * k, -92 + 0.9 * (k - 4) ** 2, 4.2, hexc("#7A3A1E"))
        circle(ctx, -33 + 8 * k, -93 + 0.9 * (k - 4) ** 2, 1.6, hexc("#C88A5A"))
    circle(ctx, -30, -140, 17, hexc("#FFFBEA"))                               # crescent moon
    circle(ctx, -22, -146, 15, lo)
    for k in range(5):                                                        # Ganga rising from the jata
        q = (t * 0.8 + k / 5) % 1
        ctx.move_to(4, -172)
        ctx.curve_to(18 + 8 * k, -210, 40 + 10 * k, -200, 54 + 14 * k + 6 * math.sin(t * 3 + k), -180 + 30 * q)
        stroke(ctx, hexc("#BFE6FF"), 3.2, 0.55)
    soft(ctx, 30, -196, 30, 16, hexc("#E8F6FF"), 0.6)
    _tripundra(ctx)
    m.smooth(ctx, [(0, -42), (5, -34), (0, -25), (-5, -34)], k=0.2)           # the third eye, calm and half open
    rgba(ctx, hexc("#FFE8C0"))
    ctx.fill()
    soft(ctx, 0, -34, 4, 6, hexc("#D8401E"), 0.9)
    circle(ctx, 0, -34, 1.6, hexc("#2A0A04"))


def head_maj(ctx, t):
    _lids(ctx, MAJ_SKIN, SLEEP[0])
    hi, lo = hexc("#3A2C26"), hexc("#100A08")
    form(ctx, [(-47, -6), (-53, -34), (-46, -66), (-22, -84), (10, -88), (38, -76), (52, -50), (49, -8), (44, -24), (30, -40), (0, -44), (-30, -40), (-43, -22)],
         hi, lo, (-36, -84), (40, -24), k=0.15, w=1)
    for k in range(10):                                                       # curls
        circle(ctx, -40 + 9 * k, -70 + 6 * math.sin(k * 1.7), 6, hexc("#2A1E1A"))
    band = [(-52, -40), (-48, -64), (0, -72), (48, -64), (52, -40), (0, -50)]
    form(ctx, band, hexc("#FFF4EE"), hexc("#D8C8C0"), (0, -72), (0, -40), k=0.12, w=1.2,
         inside=lambda: [line(ctx, [(-56 + 12 * k, -76), (-48 + 12 * k, -36)], hexc("#C8282E"), 3.4, 0.8) for k in range(10)])
    form(ctx, [(46, -58), (70, -66), (78, -48), (62, -38), (50, -44)], hexc("#FFF4EE"), hexc("#C8282E"), (46, -66), (78, -40), k=0.2, w=1.2)
    if THIRD[0] > 0:
        soft(ctx, 0, -34, 22, 22, hexc("#FFD27A"), 0.7 * THIRD[0])
        m.smooth(ctx, [(0, -42), (4, -34), (0, -26), (-4, -34)], k=0.2)
        rgba(ctx, hexc("#FFF4C8"), THIRD[0])
        ctx.fill()


def head_raja(ctx, t):
    hi, lo = hexc("#2E2626"), hexc("#0A0808")
    for d in (-1, 1):
        form(ctx, [(d * 42, -40), (d * 54, -20), (d * 56, 20), (d * 46, 30), (d * 44, 0)], hi, lo, (-50, -40), (50, 30), w=0.8)
        ctx.move_to(d * 2, 28)                                                # big curled moustache
        ctx.curve_to(d * 16, 22, d * 30, 26, d * 38, 18)
        ctx.curve_to(d * 44, 12, d * 46, 4, d * 40, 6)
        ctx.curve_to(d * 40, 14, d * 32, 32, d * 14, 34)
        ctx.close_path()
        rgba(ctx, hexc("#120C0C"))
        ctx.fill()
    m.fringe(ctx, hi, lo)
    m.mukut(ctx, h=108, stone="#2E9E74")
    line(ctx, [(0, -40), (0, -24)], hexc("#E8501E"), 4)


def head_vandhi(ctx, t):
    w1, w2 = hexc("#F2F0EC"), hexc("#A8A4A0")
    for d in (-1, 1):                                                         # white hair with a middle parting
        form(ctx, [(0, -62), (d * 26, -62), (d * 48, -42), (d * 51, -4), (d * 44, 12), (d * 41, -16), (d * 30, -36), (d * 12, -48), (0, -52)],
             w1, w2, (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(4):
            ctx.move_to(d * 2, -60 + 1.6 * k)
            ctx.curve_to(d * (16 + k), -60 + 3 * k, d * (34 + k * 1.5), -48 + 3 * k, d * (43 + k), -14 + 5 * k)
            stroke(ctx, hexc("#8A8680"), 1.2, 0.6)
    for d in (-1, 1):                                                         # the years on her face
        for pts in (((10, 9), (15, 13), (24, 13), (30, 8)), ((12, 20), (19, 26), (22, 34), (21, 42)), ((34, 0), (38, 2), (41, 3), (43, 5))):
            ctx.move_to(d * pts[0][0], pts[0][1])
            ctx.curve_to(*[v for q in pts[1:] for v in (d * q[0], q[1])])
            stroke(ctx, VAN_SKIN[2], 1.2, 0.35)
    for j in range(3):
        ctx.move_to(-20, -30 + 5 * j)
        ctx.curve_to(-7, -33 + 5 * j, 7, -33 + 5 * j, 20, -30 + 5 * j)
        stroke(ctx, VAN_SKIN[2], 0.9, 0.25)
    _tripundra(ctx, 0.8, 26)
    circle(ctx, 0, -32, 3.6, hexc("#C81E2A"))


p.CAST.update({"shiv": (SHIV_SKIN, p.SARI, p.BLOUSE), "maj": (MAJ_SKIN, p.SARI, p.BLOUSE), "raja": (RAJA_SKIN, p.SARI, p.BLOUSE),
               "vandhi": (VAN_SKIN, VAN_SARI, VAN_BLOUSE)})
p.WOMEN.add("vandhi")
p.HEADS.update({"shiv": head_shiv, "maj": head_maj, "raja": head_raja, "vandhi": head_vandhi})

DHOTI = {"maj": (hexc("#F4F0E6"), hexc("#D6CCB8"), hexc("#7A6E58"), hexc("#B8282E")),
         "raja": (hexc("#8AE0A8"), hexc("#2E9A5A"), hexc("#0E4A2A"), GOLD),
         "shiv": (hexc("#F6C46A"), hexc("#C8801E"), hexc("#5A3008"), hexc("#3A1E08"))}


def purush(ctx, x, y, s, t, who, mood="calm", joints=None, kinds=("relaxed", "relaxed"), look=(0, 0), flip=False, a=1.0, rot=0.0, front=None, back=None, tear=0.0):
    """A man in the murti kit with a parivar face: maj (the labourer), raja (the Pandya king), shiv."""
    skin = p.CAST[who][0]
    L, B, D, border = DHOTI[who]
    J = joints or ((-124, -570), (-108, -464), (124, -570), (108, -464))

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rot)
        ctx.scale(-s if flip else s, s)
        if back:
            back(ctx)
        if who == "raja":                                                     # royal cape
            form(ctx, [(-60, -708), (60, -708), (128, -360), (150, -150), (40, -190), (-120, -150), (-104, -380)], hexc("#2E9A5A"), hexc("#0A3A1E"), (-100, -600), (120, -200), k=0.12)
        for d in (-1, 1):
            m.leg(ctx, d * 34, skin, d)
        m.dhoti(ctx, t, L, B, D, hem=-150 if who == "maj" else -46, border=border)
        if who == "shiv":                                                     # tiger-skin spots
            for k in range(16):
                soft(ctx, -70 + 140 * rnd(k, 3), -420 + 330 * rnd(k, 4), 9, 5, hexc("#3A1E08"), 0.7)
        m.torso(ctx, skin)
        if who == "raja":
            m.kavach(ctx, hexc("#9AE8B4"), hexc("#0E4A2A"), hexc("#E8FFF0"))
            m.belt(ctx)
            m.haar(ctx, 44, 8, beads=9)
        elif who == "shiv":
            m.haar(ctx, 46, 5, col=hexc("#6A2E14"), beads=14)
            m.haar(ctx, 70, 5, col=hexc("#6A2E14"), beads=18)
            for k in range(3):                                                # vibhuti on the arms and chest
                line(ctx, [(-40, -650 + 10 * k), (40, -650 + 10 * k)], hexc("#F4F2EE"), 3, 0.55)
        else:
            form(ctx, [(-70, -712), (-40, -726), (40, -650), (70, -560), (50, -548), (20, -620)], hexc("#FFF4EE"), hexc("#B8A89E"), (-70, -720), (70, -550), k=0.14, w=1.2,
                 inside=lambda: [line(ctx, [(-80 + 14 * k, -740), (-40 + 14 * k, -540)], hexc("#C8282E"), 3, 0.7) for k in range(12)])
        ctx.save()
        ctx.translate(0, -800)
        p.face(ctx, t, who, mood, look=look, tear=tear)
        ctx.restore()
        if who == "shiv":                                                     # the snake round his neck
            pts = [(-60, -730), (-30, -706), (0, -700), (30, -706), (58, -724), (74, -760), (66, -790)]
            tube(ctx, pts, [9, 10, 10, 10, 9, 8, 7], (hexc("#9AD88A"), hexc("#3A8A4A"), hexc("#0E3A1A")), 10, 1)
            form(ctx, [(60, -786), (80, -812), (92, -800), (82, -780)], hexc("#9AD88A"), hexc("#1E5A2A"), (60, -810), (92, -780), k=0.2, w=1)
            circle(ctx, 84, -800, 2, hexc("#FFE040"))
        ls, rs = (-86, -690), (86, -690)
        arm_r = (24, 19, 12)
        m.arm(ctx, ls, J[0], J[1], skin, r=arm_r, kind=kinds[0], side=-1, bangle=who != "maj", armlet=who != "maj")
        m.arm(ctx, rs, J[2], J[3], skin, r=arm_r, kind=kinds[1], bangle=who != "maj", armlet=who != "maj")
        if front:
            front(ctx)
        ctx.restore()
    dv.group(ctx, a, draw)


def vandhi(ctx, x, y, s, t, mood="calm", namaste=False, joints=None, kinds=("relaxed", "relaxed"), front=None, look=(0, 0), tear=0.0, flip=False, shiver=0.0, a=1.0):
    if namaste:
        joints = ((-110, -600), (-14, -618), (110, -600), (14, -618))
        kinds = (None, None)
        f0 = front
        front = lambda c: (m.joined_hands(c, 0, -622, VAN_SKIN, 0.95), f0 and f0(c))
    p.maa(ctx, x, y, s, t, pose="stand", mood=mood, who="vandhi", joints=joints, kinds=kinds, front=front, look=look, tear=tear, flip=flip, shiver=shiver, a=a)


# =============================================================================
# Props
# =============================================================================
def tokri(ctx, x, y, s, mud=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if mud > 0:
        form(ctx, [(-70, -10), (-50, -44 * mud), (0, -62 * mud), (50, -44 * mud), (70, -10)], hexc("#A87A4E"), hexc("#4A2E16"), (0, -60), (0, 0), k=0.2, w=1.2)
    form(ctx, [(-86, -14), (86, -14), (62, 40), (-62, 40)], hexc("#D8B070"), hexc("#7A5222"), (0, -14), (0, 40), k=0.08, w=1.6,
         inside=lambda: [line(ctx, [(-90 + 12 * k, -20), (-70 + 10 * k, 44)], hexc("#6A4418"), 2, 0.6) for k in range(16)])
    ctx.restore()


def bent(ctx, x, y, ang, ln=300):
    """The king's cane from his fist at (x, y), along ang."""
    tube(ctx, [(x, y), (x + ln * math.cos(ang), y + ln * math.sin(ang))], [6, 4.5], (hexc("#E8C890"), hexc("#A8763A"), hexc("#4A2E10")), 6, 1)
    for k in range(1, 5):
        q = k / 5
        circle(ctx, x + ln * q * math.cos(ang), y + ln * q * math.sin(ang), 5.2, hexc("#8A5A28"))


def puttu(ctx, x, y, s):
    """Steamed puttu on a banana leaf."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-90, 0), (-40, -18), (60, -14), (100, 4), (40, 20), (-50, 16)], hexc("#7ADC6A"), hexc("#1E6A2A"), (0, -18), (0, 20), k=0.2, w=1.2)
    for k in range(3):
        form(ctx, [(-50 + 34 * k, 0), (-48 + 34 * k, -44), (-24 + 34 * k, -48), (-22 + 34 * k, 0)], hexc("#FFFFFF"), hexc("#D8D0C0"), (0, -48), (0, 0), k=0.3, w=1,
             blobs=[(-36 + 34 * k, -30, 6, 4, hexc("#C8A070"), 0.6)])
    ctx.restore()


def shivling(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -60, 160, GOLD_L, 0.35 + 0.1 * math.sin(t * 3))
    form(ctx, [(-90, 0), (90, 0), (100, -30), (130, -36), (130, -50), (-90, -50), (-100, -30)], hexc("#5A6070"), hexc("#14161E"), (0, -50), (0, 0), k=0.1, w=1.4)
    form(ctx, [(-40, -50), (-42, -110), (-30, -140), (0, -150), (30, -140), (42, -110), (40, -50)], hexc("#6A7284"), hexc("#14161E"), (-30, -150), (40, -50), k=0.2, w=1.4,
         blobs=[(-18, -110, 10, 30, hexc("#B8C0D0"), 0.6)])
    _tripundra_at(ctx, 0, -110)
    for d in (-1, 0, 1):                                                      # bel patra
        form(ctx, [(d * 14, -150), (d * 22 - 8, -178), (d * 22, -190), (d * 22 + 8, -178)], hexc("#7ADC6A"), hexc("#1E6A2A"), (0, -190), (0, -150), k=0.25, w=1)
    ctx.restore()


def _tripundra_at(ctx, x, y):
    for k in range(3):
        line(ctx, [(x - 28, y - 8 + 7 * k), (x + 28, y - 8 + 7 * k)], hexc("#F4F2EE"), 3, 0.85)
    circle(ctx, x, y + 2, 4, hexc("#C81E2A"))


def trishul(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    tube(ctx, [(0, 0), (0, -900)], [6, 6], (hexc("#FFF0C0"), hexc("#C8A04A"), hexc("#5A3E0A")), 8, 1)
    for d in (-1, 1):
        ctx.move_to(0, -880)
        ctx.curve_to(d * 60, -880, d * 70, -950, d * 50, -1010)
        ctx.curve_to(d * 46, -960, d * 30, -910, 0, -900)
        rgba(ctx, hexc("#E8ECF4"))
        ctx.fill_preserve()
        stroke(ctx, hexc("#4A5268"), 2)
    form(ctx, [(-10, -900), (10, -900), (6, -1040), (0, -1070), (-6, -1040)], hexc("#FFFFFF"), hexc("#8A92A8"), (0, -1070), (0, -900), k=0.1, w=2)
    form(ctx, [(-34, -780), (34, -780), (6, -740), (34, -700), (-34, -700), (-6, -740)], hexc("#D8A060"), hexc("#6A3A10"), (0, -780), (0, -700), k=0.05, w=1.4)
    ctx.restore()


# =============================================================================
# Places
# =============================================================================
def gopuram(c, x, base, w, h, col, edge):
    tiers = 7
    for k in range(tiers):
        y0, y1 = base - h * k / tiers, base - h * (k + 1) / tiers
        w0, w1 = w * (1 - 0.09 * k), w * (1 - 0.09 * (k + 1))
        c.move_to(x - w0 / 2, y0)
        c.line_to(x + w0 / 2, y0)
        c.line_to(x + w1 / 2, y1)
        c.line_to(x - w1 / 2, y1)
        c.close_path()
        rgba(c, m.mix(col, (1, 1, 1), 0.06 * (k % 2)))
        c.fill_preserve()
        stroke(c, edge, 2, 0.6)
        for j in range(5):
            circle(c, x - w1 / 2 + w1 * (j + .5) / 5, (y0 + y1) / 2, w * 0.025, edge, 0.5)
    top = base - h
    m.smooth(c, [(x - w * 0.3, top), (x - w * 0.24, top - w * 0.16), (x + w * 0.24, top - w * 0.16), (x + w * 0.3, top)], k=0.2)
    rgba(c, col)
    c.fill()
    for j in range(5):
        circle(c, x - w * 0.2 + w * 0.1 * j, top - w * 0.2, w * 0.03, hexc("#E8B040"))


def palm(c, x, y, h, col):
    tube(c, [(x, y), (x + 12, y - h * 0.5), (x - 6, y - h)], [12, 9, 7], (col, col, col), 4, 0)
    for k in range(7):
        an = -math.pi / 2 + (k - 3) * 0.5
        c.move_to(x - 6, y - h)
        c.curve_to(x - 6 + 70 * math.cos(an), y - h + 50 * math.sin(an) - 30, x - 6 + 130 * math.cos(an), y - h + 80 * math.sin(an), x - 6 + 150 * math.cos(an), y - h + 120 * math.sin(an) + 40)
        stroke(c, col, 10)


def _madurai(c, dusk):
    sky = ((0, "#284A8A"), (0.35, "#E89A70"), (0.55, "#FFD8A0"), (1, "#FFE8C8")) if dusk else ((0, "#3A7AC8"), (0.45, "#9ED0F0"), (0.7, "#F4E8C8"), (1, "#F8EED8"))
    g = cairo.LinearGradient(0, 0, 0, 1150)
    for at, col in sky:
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    c.rectangle(-200, -200, W + 400, 1500)
    c.set_source(g)
    c.fill()
    sx, sy = (760, 700) if dusk else (820, 300)
    glow(c, sx, sy, 520, hexc("#FFE0A0"), 0.8)
    circle(c, sx, sy, 70, hexc("#FFF4D0"))
    for k, (x, y, s) in enumerate(((160, 300, 0.9), (640, 220, 1.0), (980, 420, 0.7))):
        cloud(c, x, y, s, hexc("#FFF0E0"), hexc("#D8A890") if dusk else hexc("#B8CCE0"), seed=k)
    haze = hexc("#B88A7A") if dusk else hexc("#A8B4C4")
    gopuram(c, 300, 1000, 230, 430, m.mix(haze, (1, 1, 1), 0.2), m.mix(haze, (0, 0, 0), 0.3))
    gopuram(c, 780, 1010, 300, 560, haze, m.mix(haze, (0, 0, 0), 0.35))
    for k, x in enumerate((-20, 120, 520, 980, 1100)):
        palm(c, x, 1030, 260 + 60 * rnd(k, 2), m.mix(haze, (0, 0, 0), 0.4))
    c.rectangle(-200, 990, W + 400, 60)
    rgba(c, m.mix(haze, (0, 0, 0), 0.3))
    c.fill()


def madurai(ctx, t, flood=0.0, dusk=False, bank=True):
    """Madurai on the Vaigai: gopurams, palms, the river, and the mud bank in front (feet at about y = 1600)."""
    stamp(ctx, cached(("madurai", dusk), lambda c: _madurai(c, dusk)))
    top = 1060 - 120 * flood
    g = cairo.LinearGradient(0, top, 0, 1330 if bank else H)
    for at, col in ((0, "#6A8AA0"), (0.5, "#8A7A5A"), (1, "#5A4A30")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.move_to(-200, top)
    for k in range(29):
        x = -200 + 60 * k
        ctx.line_to(x, top + (10 + 22 * flood) * math.sin(x * 0.02 - t * (2 + 3 * flood)))
    bottom = 1340 if bank else H + 300
    ctx.line_to(W + 200, bottom)
    ctx.line_to(-200, bottom)
    ctx.close_path()
    ctx.set_source(g)
    ctx.fill()
    for k in range(14):                                                       # foam streaks
        x = (k * 130 + t * (120 + 260 * flood)) % (W + 300) - 150
        soft(ctx, x, top + 50 + 40 * (k % 5), 70 + 40 * flood, 6, (1, 1, 1), 0.35 + 0.3 * flood)
    if bank:
        g = cairo.LinearGradient(0, 1280, 0, H)
        for at, col in ((0, "#B8865A"), (0.3, "#8A5E38"), (1, "#3A2414")):
            g.add_color_stop_rgb(at, *hexc(col)[:3])
        ctx.move_to(-200, 1320)
        ctx.curve_to(200, 1280, 700, 1300, W + 200, 1290)
        ctx.line_to(W + 200, H + 200)
        ctx.line_to(-200, H + 200)
        ctx.close_path()
        ctx.set_source(g)
        ctx.fill()
        for k in range(30):
            u = rnd(k, 11)
            soft(ctx, rnd(k, 12) * W, 1340 + (H - 1340) * u, 20 + 40 * u, 6 + 10 * u, hexc("#2A180C"), 0.35)


def hut(ctx, t, door=0.0):
    """Vandhi's hut at dusk: mud walls, a doorway that fills with light."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, col in ((0, "#3A2418"), (0.6, "#6A4228"), (1, "#2A180C")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.set_source(g)
    ctx.paint()
    for k in range(24):
        soft(ctx, rnd(k, 1) * W, 200 + 1000 * rnd(k, 2), 60, 20, hexc("#8A5A34"), 0.3)
    dx, dy, dw, dh = 640, 380, 340, 860                                       # doorway
    rrect(ctx, dx, dy, dw, dh, 20)
    rgba(ctx, m.mix(hexc("#5A3A2A"), hexc("#FFE8B0"), 0.3 + 0.7 * door))
    ctx.fill()
    if door > 0:
        glow(ctx, dx + dw / 2, dy + dh / 2, 700, hexc("#FFD27A"), 0.8 * door)
        rays(ctx, dx + dw / 2, dy + dh * 0.4, t, 0.6 * door)
    for d in (0, 1):
        ctx.rectangle(dx - 26 + d * (dw + 6), dy - 20, 20, dh + 20)
        rgba(ctx, hexc("#4A2A14"))
        ctx.fill()
    ctx.rectangle(dx - 30, dy - 40, dw + 60, 30)
    rgba(ctx, hexc("#4A2A14"))
    ctx.fill()
    g = cairo.LinearGradient(0, 1300, 0, H)
    for at, col in ((0, "#7A5232"), (1, "#2A180C")):
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    ctx.rectangle(-200, 1300, W + 400, H)
    ctx.set_source(g)
    ctx.fill()


def villagers(ctx, t, y, n, s, seed=0, col="#3A2414"):
    """Far labourers carrying baskets of mud, as cut-outs."""
    for k in range(n):
        x = (k * 230 + 80 * rnd(k, seed) + t * 40) % (W + 300) - 150
        def one(x=x, k=k):
            purush(ctx, x, y + 20 * rnd(k, seed + 1), s, t + k, "maj", joints=((-120, -800), (-60, -900), (120, -800), (60, -900)),
                   front=lambda c: tokri(c, 0, -930, 1.0))
        m.silhouette(ctx, one, hexc(col), hexc("#FFC87A"))


def ripple(ctx, x, y, u, col="#FFD27A"):
    for k in range(3):
        q = clamp(u * 1.3 - 0.15 * k)
        if q > 0:
            ctx.new_sub_path()
            ctx.arc(x, y, 60 + 1100 * q, 0, math.tau)
            stroke(ctx, hexc(col), 14 * (1 - q) + 1, 0.8 * (1 - q))


# =============================================================================
# Shots
# =============================================================================
def hook_wide(ctx, t):
    """The king's cane above the labourer with his basket; a golden Shiv rises behind him."""
    madurai(ctx, t, flood=0.6)
    glow(ctx, 600, 760, 700, hexc("#FFD27A"), 0.55)
    m.prabha(ctx, 600, 560, 190, t, 0.55)
    purush(ctx, 600, 1500, 1.15, t, "shiv", "smile", a=0.42, joints=((-124, -570), (-108, -464), (136, -596), (134, -700)), kinds=("relaxed", "open"))
    glow(ctx, 600, 900, 420, hexc("#FFE6A8"), 0.35)
    soft(ctx, 380, 1690, 200, 30, (0, 0, 0), 0.5)
    purush(ctx, 380, 1690, 1.12, t, "maj", "calm", joints=((-120, -800), (-60, -900), (120, -800), (60, -900)), look=(0.3, -0.2),
           front=lambda c: tokri(c, 0, -930, 1.05))
    soft(ctx, 820, 1660, 200, 30, (0, 0, 0), 0.5)
    purush(ctx, 820, 1660, 1.08, t, "raja", "anger", flip=True, joints=((-124, -570), (-108, -464), (150, -780), (130, -920)), kinds=("relaxed", "fist"),
           look=(0.4, 0.1), front=lambda c: bent(c, 130, -930, -2.3, 320))
    sparks(ctx, t, 18, GOLD_L, a=0.7)


class Kyun(Cued):
    def beats(self, d):
        return {"c": max(1.3, self.cue("MAJDOOR", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["c"], "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(clamp(t / c))), 560, 900)
            hook_wide(ctx, t)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            ctx.save()
            camera(ctx, 1.8, 600, 700, 540, 760)
            madurai(ctx, t, flood=0.6)
            ctx.restore()
            shade(ctx, "#1A0E08", 0.25)
            glow(ctx, 540, 640, 620, hexc("#FFD27A"), 0.5)
            THIRD[0] = 0.4 + 0.4 * u + 0.2 * math.sin(t * 6)
            s = lerp(2.5, 2.75, u)
            purush(ctx, 540, 720 + 800 * s, s, t, "maj", "calm", look=(0.2, -0.3), joints=((-124, -570), (-108, -464), (124, -570), (108, -464)))
            THIRD[0] = 0.0
            bent(ctx, 1100, 160, 2.4, 520)
        hook_text(ctx, t, "SHIV JI NE BENT", "KYUN KHAYI?", hold=2.6, fade=0.3, y=196)
        _film_grain(ctx, t)


class Baadh(Cued):
    def beats(self, d):
        return {"h": max(1.3, self.cue("HAR", d * 0.4) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (0.4, "boom"), (self.beats(d)["h"], "ghanti")]

    def draw(self, ctx, t, d):
        h = self.beats(d)["h"]
        if t < h:
            u = clamp(t / h)
            ctx.save()
            camera(ctx, lerp(1.25, 1.05, ease_in_out(u)), 540, 1100)
            madurai(ctx, t, flood=lerp(0.3, 1.0, u), bank=False)
            for k in range(6):                                                # waves breaking
                q = (t * 0.9 + k / 6) % 1
                soft(ctx, 100 + 180 * k, 1100 - 60 * math.sin(math.pi * q), 120, 30, (1, 1, 1), 0.6 * math.sin(math.pi * q))
            ctx.restore()
            for k in range(50):                                               # rain
                q = (t * 1.8 + rnd(k, 1)) % 1
                x = rnd(k, 2) * W
                line(ctx, [(x, -60 + 2000 * q), (x - 14, 10 + 2000 * q)], hexc("#D8E8F8"), 2.4, 0.45)
        else:
            u = ease_in_out(clamp((t - h) / (d - h)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1100)
            madurai(ctx, t, flood=0.9)
            villagers(ctx, t, 1380, 6, 0.42, seed=3)
            soft(ctx, 760, 1700, 230, 32, (0, 0, 0), 0.5)
            purush(ctx, 760, 1700, 1.12, t, "raja", "firm", flip=True, joints=((-124, -570), (-108, -464), (150, -640), (250, -700)), kinds=("relaxed", "relaxed"), look=(0.6, -0.1))
            soft(ctx, 260, 1760, 200, 30, (0, 0, 0), 0.5)
            purush(ctx, 260, 1760, 1.0, t + 2, "maj", "calm", joints=((-120, -800), (-60, -900), (120, -800), (60, -900)), front=lambda c: tokri(c, 0, -930, 1.0))
            ctx.restore()
        _film_grain(ctx, t)


class Pukar(Cued):
    def beats(self, d):
        return {"y": max(1.5, self.cue("YUVAK", d * 0.5) - 0.1)}

    def events(self, d):
        return [(0.1, "ghanti"), (self.beats(d)["y"], "shimmer")]

    def draw(self, ctx, t, d):
        y = self.beats(d)["y"]
        if t < y:
            u = ease_in_out(clamp(t / y))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, u), 420, 1100)
            hut(ctx, t, 0.0)
            shivling(ctx, 820, 1460, 1.1, t)
            p.diya(ctx, 690, 1470, 0.9, t)
            puttu(ctx, 960, 1500, 0.8)
            soft(ctx, 360, 1700, 220, 30, (0, 0, 0), 0.5)
            vandhi(ctx, 360, 1700, 1.1, t, mood="cry", namaste=True, look=(0.7, -0.2), tear=clamp(t / 1.2))
            ctx.restore()
            p.lamplight(ctx, 690, 1300, 1200, dark=0.45)
        else:
            u = ease_in_out(clamp((t - y) / (d - y)))
            q = ease_out_back(clamp((t - y) / 0.6))
            hut(ctx, t, q)
            purush(ctx, 810, 1240, 0.86, t, "maj", "smile", a=clamp(q * 1.5), look=(-0.6, 0), joints=((-124, -570), (-108, -464), (136, -596), (134, -700)),
                   kinds=("relaxed", "open"))
            soft(ctx, 330, 1720, 230, 32, (0, 0, 0), 0.5)
            vandhi(ctx, 330, 1720, 1.18, t, mood="bhav" if u > 0.2 else "shock", look=(0.8, -0.3), tear=0.6,
                   joints=((-120, -600), (-40, -560), (130, -620), (210, -640)), kinds=("relaxed", "relaxed"),
                   front=lambda c: puttu(c, 230, -660, 0.8))
            sparkle_burst(ctx, 810, 800, clamp((t - y) / 0.9), n=24, r=500)
            flash(ctx, t, y, "#FFF6D0", 0.6, 0.3)
        _film_grain(ctx, t)


class Bent(Cued):
    HARD_CUT = True

    def beats(self, d):
        r = max(1.3, self.cue("RAJA", d * 0.5) - 0.1)
        return {"r": r, "h": max(r + 0.5, self.cue("MAARA", d * 0.8))}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["r"], "whoosh"), (b["h"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["r"]:
            u = ease_in_out(clamp(t / b["r"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, u), 540, 1500)
            madurai(ctx, t, flood=0.7)
            villagers(ctx, t, 1360, 5, 0.38, seed=9)
            tokri(ctx, 880, 1500, 1.0, mud=0.0)
            SLEEP[0] = 1.0
            ctx.save()                                                        # asleep on his side, head to the left
            ctx.translate(980, 1640)
            ctx.rotate(-math.pi / 2 + 0.06)
            purush(ctx, 0, 0, 1.0, t, "maj", "calm", joints=((-124, -570), (-70, -760), (124, -570), (108, -464)))
            ctx.restore()
            SLEEP[0] = 0.0
            for k in range(3):                                                # slow breaths rising
                q = (t * 0.6 + k / 3) % 1
                soft(ctx, 200 + 40 * q, 1440 - 160 * q, 16 * q + 4, 16 * q + 4, (1, 1, 1), 0.6 * (1 - q))
            ctx.restore()
        else:
            v = t - b["r"]
            swing = ease_in_out(clamp((t - b["h"] + 0.35) / 0.35))
            hit = t >= b["h"]
            sh = 12 * math.exp(-(t - b["h"]) * 6) * math.sin(t * 60) if hit else 0
            ctx.save()
            ctx.translate(sh, sh * 0.5)
            camera(ctx, lerp(1.45, 1.6, clamp(v / 2)), 600, 1050, 540, 980)
            madurai(ctx, t, flood=0.7)
            soft(ctx, 420, 1700, 220, 30, (0, 0, 0), 0.5)
            purush(ctx, 420, 1700, 1.12, t, "maj", "calm", rot=0.18, look=(-0.4, 0.4), joints=((-130, -560), (-60, -470), (124, -570), (70, -470)))
            ang = lerp(-2.6, -0.4, swing)
            el = (lerp(150, 170, swing), lerp(-780, -640, swing))
            wr = (lerp(120, 230, swing), lerp(-920, -640, swing))
            soft(ctx, 800, 1700, 220, 30, (0, 0, 0), 0.5)
            purush(ctx, 800, 1700, 1.12, t, "raja", "anger", flip=True, joints=((-124, -570), (-108, -464), el, wr), kinds=("relaxed", "fist"),
                   front=lambda c: bent(c, wr[0], wr[1] - 10, ang, 330))
            if hit:
                sparkle_burst(ctx, 470, 980, clamp((t - b["h"]) / 0.6), n=20, r=260)
            ctx.restore()
            flash(ctx, t, b["h"], "#FFFFFF", 0.7, 0.25)
        _film_grain(ctx, t)


class Shiv(Cued):
    def beats(self, d):
        s = max(1.6, self.cue("KYUNKI", d * 0.55) - 0.1)
        return {"s": s, "r": max(s + 0.4, self.cue("SHIV", d * 0.85) - 0.15)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "boom"), (b["s"], "whoosh"), (b["r"], "shimmer"), (b["r"] + 0.1, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["s"]:
            u = clamp(t / b["s"])
            sh = 10 * math.exp(-t * 3) * math.sin(t * 50)
            ctx.save()
            ctx.translate(sh, 0)
            camera(ctx, lerp(1.0, 1.05, u), 540, 1200)
            madurai(ctx, t, flood=0.7)
            for k in range(7):                                                # everyone flinches
                x = 60 + 160 * k
                m.silhouette(ctx, lambda x=x, k=k: purush(ctx, x, 1420, 0.4, t + k, "maj", rot=-0.12 * math.sin(math.pi * clamp(u * 2)),
                                                          joints=((-120, -560), (-40, -620), (120, -560), (40, -620))), hexc("#3A2414"), hexc("#FFC87A"))
            ripple(ctx, 420, 1100, u)
            soft(ctx, 420, 1720, 220, 30, (0, 0, 0), 0.5)
            purush(ctx, 420, 1720, 1.1, t, "maj", "calm", rot=0.1, look=(0.4, 0))
            soft(ctx, 820, 1720, 220, 30, (0, 0, 0), 0.5)
            purush(ctx, 820, 1720, 1.1, t, "raja", "shock", flip=True, rot=0.12 * math.sin(math.pi * clamp(u * 2)),
                   joints=((-150, -560), (-60, -520), (150, -560), (90, -500)), look=(0.2, -0.4))
            ctx.restore()
        else:
            q = clamp((t - b["s"]) / 0.9)
            r = ease_in_out(clamp((t - b["r"] + 0.3) / 0.6))
            ctx.save()
            camera(ctx, lerp(1.08, 1.0, ease_in_out(q)), 540, 1100)
            madurai(ctx, t, flood=lerp(0.7, 0.0, r))
            rays(ctx, 540, 760, t, 0.4 + 0.5 * r)
            glow(ctx, 540, 760, 820, hexc("#FFE6A8"), 0.4 + 0.4 * r)
            m.prabha(ctx, 540, 640, 170 + 40 * r, t, r)
            if r < 1:
                purush(ctx, 540, 1520, 1.12 + 0.1 * r, t, "maj", "smile", a=1 - r, look=(0, -0.2))
            if r > 0:
                purush(ctx, 540, 1520, 1.12 + 0.1 * r, t, "shiv", "smile", a=r, look=(0, -0.1), joints=((-124, -570), (-108, -464), (136, -596), (134, -700)),
                       kinds=("relaxed", "open"), back=lambda c: trishul(c, -160, -20, 1.0, t))
            soft(ctx, 150, 1800, 180, 28, (0, 0, 0), 0.5)
            vandhi(ctx, 150, 1800, 0.9, t, mood="bhav", namaste=True, look=(0.6, -0.4), tear=0.6)
            soft(ctx, 930, 1800, 180, 28, (0, 0, 0), 0.5)
            purush(ctx, 930, 1800, 0.9, t, "raja", "bhav", flip=True, joints=((-110, -600), (-14, -618), (110, -600), (14, -618)), kinds=(None, None),
                   front=lambda c: m.joined_hands(c, 0, -622, RAJA_SKIN, 1.0), look=(0.4, -0.4))
            ctx.restore()
            dv.petals(ctx, t, n=24, seed=19, a=0.9 * r)
            sparkle_burst(ctx, 540, 800, clamp((t - b["r"]) / 1.0), n=30, r=600)
            flash(ctx, t, b["r"], "#FFF6D0", 0.7, 0.35)
        sparks(ctx, t, 16, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "SHIV JI NE BENT", "KYUN KHAYI?", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Kyun, Baadh, Pukar, Bent, Shiv]
SCENE_CLASSES = {"kyun": Kyun, "baadh": Baadh, "pukar": Pukar, "bent": Bent, "shiv": Shiv}

UPLOAD = {
    "titles": [
        "Shiv Ji Ne Ek Budhi Maa Ke Liye Bent Kyun Khaya? #shorts",
        "Raja Ne Ek Majdoor Ko Maara... Chot Poori Duniya Ko Lagi #shorts",
        "Budhi Maa Ka Majdoor Khud Shiv The #shorts",
    ],
    "title": "Shiv Ji Ne Ek Budhi Maa Ke Liye Bent Kyun Khaya? #shorts",
    "thumb_text": "SHIV JI NE BENT KHAYA",
    "queries": ["shiv ji ki katha", "pittu ke liye mitti", "madurai shiv leela"],
    "description": (
        "Shiv ji ne ek budhi maa ke liye majdoor bankar bent kyun khaya? Madurai mein Vaigai nadi mein baadh aayi to Pandya raja ne har ghar se "
        "ek majdoor maanga. Akeli budhi maa Vandhi (jo puttu bechti thi) ke ghar koi nahi tha, to usne Shiv ji ko pukara. Ek yuvak majdoor "
        "aaya, puttu khaya aur kaam chhodkar so gaya. Raja ne uski peeth par bent maara, to wo chot poori duniya ki peeth par lagi, "
        "kyunki wo majdoor khud Shiv the.\n\n"
        "Ye leela Thiruvilaiyadal Puranam (Man Sumandha Padalam) mein hai; Madurai mein aaj bhi Avani Moolam par 'Puttu Thiruvizha' manaya jata hai. "
        "Alag alag sanskaranon mein kuch baatein badalti hain.\n\n"
        "Har Har Mahadev 🙏"
    ),
    "tags": ["shiv ji ki katha", "mahadev", "madurai", "pittu ke liye mitti", "vandhi maa", "thiruvilaiyadal", "shiv leela", "har har mahadev",
             "bholenath", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahadev", "#ShivLeela"],
    "pinned_comment": (
        "Raja ka bent sabko laga... kya raja ki galti thi, ya ye Shiv ji ki leela thi taaki sab Vandhi maa ki bhakti jaan sakein? 🙏 Apna jawab likho!"
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.4)
    hook_text(ctx, 0.0, "SHIV JI NE BENT", "KYUN KHAYI?", y=196)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
