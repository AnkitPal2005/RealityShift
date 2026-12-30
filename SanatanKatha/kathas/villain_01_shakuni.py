"""Villain Ki Side, Episode 1: Main Shakuni Hoon (~30 s, 9 scenes). PAPER CUT-OUT, the villain tells it himself.

Slot: Wed 30 Dec 2026. New daily series after Geeta Niyam (user, 29 Dec 2026). Script approved in chat.

  1. hook   - One lamp in a dark room: Shakuni's face, the ivory dice turning in his fingers
  2. byah   - Wedding canopy: young Gandhari and the prince; NETRAHEEN: his closed eyes
  3. patti  - Close: the cloth crosses Gandhari's eyes; JEEVAN: she stands in the dark of her choice
  4. bhai   - Moonlit gallery: she feels her way along the wall, her brother watches from the shadow
  5. paase  - The dice hall: the throw; RAAJYA: the crown slides across the board to him
  6. badla  - His smile; NAHI: the light goes and so does the smile
  7. sau    - Night field, a hundred lamps: they go out row by row before Gandhari
  8. god    - Gandhari seated, her hands empty; the two dice drop into her lap
  9. sawaal - His face half warm, half red: brother or culprit?
"""

import math
from pathlib import Path
import random
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_24_himmat import DHRITA_SKIN
from kathas.geeta_niyam_25_waqt import chausar, crown, paasa
from kathas.geeta_niyam_25_waqt import sabha as dyut_sabha
from kathas.krishna_dwarka_doobi import _veil

# ============================================================ settings
TOPIC = "VILLAIN KI SIDE 1 MAIN SHAKUNI HOON GANDHARI KA BHAI"
OUTPUTS = {"edge": "villain_01_shakuni_short.mp4", "files": "villain_01_shakuni_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 70
MUSIC_SEED = 3001
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42      # planned ~30 s; the 29 Dec recording is slow on purpose and runs 39 s, kept at its own speed
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Mahabharata, Adi Parva (Sambhava Parva): Gandhari is married to the blind Dhritarashtra and covers her own eyes; her brother "
    "Shakuni accompanies her to Hastinapura (read via the Wikipedia articles 'Gandhari' and 'Shakuni', 29 Dec 2026).",
    "Mahabharata, Sabha Parva: Shakuni plays the dice for Duryodhana against Yudhishthira (Wikipedia 'Shakuni', 29 Dec 2026).",
    "Note: revenge for his sister as Shakuni's motive comes from later retellings and folk tradition, not from the Mahabharata's own "
    "account; the description says so. The first-person voice is imagined.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "One lamp in a dark room; Shakuni's face, ivory dice turning in his fingers",
     "vo": [("open", [("मैं शकुनि हूं।", "MAIN SHAKUNI HOON."), ("मेरी भी सुनो।", "MERI BHI SUNO.")], 0.12)]},
    {"key": "byah", "text": "", "visual": "Wedding canopy: young Gandhari beside the prince; his closed eyes",
     "vo": [("tell", [("मेरी बहन गांधारी का ब्याह,", "MERI BEHEN GANDHARI KA BYAAH,"),
                      ("एक नेत्रहीन राजकुमार से कर दिया गया।", "EK NETRAHEEN RAAJKUMAR SE KAR DIYA GAYA.")], 0.10)]},
    {"key": "patti", "text": "", "visual": "The cloth crosses Gandhari's eyes; she stands alone with her eyes bound",
     "vo": [("low", [("उसने अपनी आंखों पर पट्टी बांध ली,", "USNE APNI AANKHON PAR PATTI BAANDH LI,"),
                     ("जीवन भर के लिए।", "JEEVAN BHAR KE LIYE.")], 0.12)]},
    {"key": "bhai", "text": "", "visual": "Gandhari feels her way along a moonlit gallery; Shakuni watches from the shadow",
     "vo": [("low", [("मैं भाई था।", "MAIN BHAI THA."), ("वह पट्टी मुझे रोज़ चुभती थी।", "WAH PATTI MUJHE ROZ CHUBHTI THI.")], 0.12)]},
    {"key": "paase", "text": "", "visual": "The dice hall: Shakuni throws, the crown slides across the board to him",
     "vo": [("build", [("फिर मैंने पासे उठाए।", "PHIR MAINE PAASE UTHAAYE."), ("एक ही सभा में,", "EK HI SABHA MEIN,"),
                       ("पांडवों का राज्य और मान, सब छीन लिया।", "PAANDAVON KA RAAJYA AUR MAAN, SAB CHHEEN LIYA.")], 0.12)]},
    {"key": "badla", "text": "", "visual": "Shakuni's cold smile; the light goes out and the smile with it",
     "vo": [("tell", [("तुम कहोगे, बदला पूरा हुआ।", "TUM KAHOGE, BADLA POORA HUA.")], 0.20), ("punch", [("नहीं।", "NAHI.")], 0.20)]},
    {"key": "sau", "text": "", "visual": "Night field with a hundred lamps going out row by row before Gandhari",
     "vo": [("low", [("उसी आग में,", "USI AAG MEIN,"), ("मेरी बहन के सौ बेटे जल गए।", "MERI BEHEN KE SAU BETE JAL GAYE.")], 0.14)]},
    {"key": "god", "text": "", "visual": "Gandhari seated with empty hands; the two dice drop into her lap",
     "vo": [("low", [("जिस बहन के लिए लड़ा,", "JIS BEHEN KE LIYE LADA,"), ("उसी की गोद सूनी कर दी।", "USI KI GOD SOONI KAR DI.")], 0.14)]},
    {"key": "sawaal", "text": "", "visual": "Shakuni's face half warm, half red: brother or culprit",
     "vo": [("open", [("मैं शकुनि हूं।", "MAIN SHAKUNI HOON.")], 0.10),
            ("ask", [("बताओ, मैं भाई था, या अपराधी?", "BATAAO, MAIN BHAI THA, YA APRADHI?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"SHAKUNI": hexc("#FF8A80"), "GANDHARI": GOLD_A, "PAASE": GOLD_A, "BADLA": hexc("#FF8A80")})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast (keys suffixed _v1: CAST/HEADS are global)
SH_SKIN = (hexc("#E2AE82"), hexc("#A86E44"), hexc("#4C2A16"))
SH_ROBE = (hexc("#4E9A72"), hexc("#17573C"), hexc("#04211A"))
SH_CAPE = (hexc("#3A3346"), hexc("#17121F"))
DP_ROBE = (hexc("#FFE09A"), hexc("#DE9A34"), hexc("#74430C"))
BRIDE_SKIN = (hexc("#F8D2AC"), hexc("#D8A274"), hexc("#865232"))
BRIDE_SARI = (hexc("#F4566A"), hexc("#BC1630"), hexc("#4C0412"))
BRIDE_BLOUSE = (hexc("#FFD466"), hexc("#D09424"), hexc("#6A4008"))
MA_SARI = (hexc("#FBFAF6"), hexc("#D8D6E0"), hexc("#6E6C84"))
STATE = {"patti": 1.0}        # how much of the cloth is across Gandhari's eyes; every draw sets it first

p.MOODS.setdefault("smirk", (0.34, 0.0, -1.0, 4.5, 0.0, -3.6))
p.MOODS.setdefault("hollow", (0.42, 0.0, 6.0, 0.0, 0.0, 2.4))
p.MOODS.setdefault("shut", (0.04, 0, 5, 0, 0.0, 2.2))


def head_shakuni(ctx, t):
    """Shakuni: dark emerald Gandhara turban with a black plume, grey at the temples, thin curled moustache, pointed beard."""
    hi, lo = hexc("#3A3034"), hexc("#0C080C")
    for d in (-1, 1):
        form(ctx, [(d * 40, -40), (d * 54, -20), (d * 58, 16), (d * 54, 48), (d * 43, 34), (d * 43, 0)], hi, lo, (-56, -40), (56, 46), w=0.9)
        for k in range(3):                                   # grey streaks at the temples
            line(ctx, [(d * (45 + 3 * k), -24), (d * (47 + 3 * k), 22)], hexc("#A8A2AC"), 1.7, 0.75)
    form(ctx, [(-40, 8), (-37, 32), (-19, 50), (-9, 78), (0, 96), (9, 78), (19, 50), (37, 32), (40, 8), (31, 29), (16, 44), (0, 47), (-16, 44), (-31, 29)],
         hi, lo, (-36, 10), (34, 90), k=0.13, w=0.9)
    for k in (-1, 0, 1):
        line(ctx, [(k * 5, 56), (k * 2, 86)], hexc("#A8A2AC"), 1.4, 0.7)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 12, 23), (d * 26, 27), (d * 38, 17), (d * 42, 5), (d * 41, 20), (d * 28, 32), (d * 11, 31), (0, 29)],
             hi, lo, (0, 18), (0, 34), k=0.14, w=0.7)
        circle(ctx, d * 50, 23, 5.2, GOLD_L)
        gem(ctx, d * 50, 34, 4.4, hexc("#C81E2A"))
    tur, tur_d = hexc("#3E9A70"), hexc("#062A1E")
    form(ctx, [(-56, -26), (-68, -62), (-50, -98), (-8, -116), (40, -106), (68, -72), (58, -26), (32, -42), (0, -46), (-32, -42)],
         tur, tur_d, (-56, -112), (56, -22), k=0.17, w=1.5,
         inside=lambda: [(ctx.move_to(-66, -34 - 15 * k), ctx.curve_to(-24, -56 - 16 * k, 20, -46 - 15 * k, 66, -76 - 10 * k),
                          stroke(ctx, GOLD if k == 1 else hexc("#04201A"), 3 if k == 1 else 3.6, 0.7)) for k in range(5)])
    form(ctx, [(2, -92), (-16, -132), (-10, -176), (18, -204), (16, -168), (22, -130), (12, -92)], hexc("#4A4452"), hexc("#0A070E"),
         (-14, -200), (18, -92), k=0.2, w=1)
    form(ctx, [(0, -90), (13, -73), (0, -54), (-13, -73)], GOLD_L, GOLD_D, (0, -90), (0, -54), k=0.12, w=1)
    gem(ctx, 0, -72, 6.5, hexc("#C81E2A"))
    line(ctx, [(0, -40), (0, -24)], hexc("#B81420"), 4)


def head_dhrita_young(ctx, t):
    """Prince Dhritarashtra: black beard, gold crown, lids closed over eyes that never saw."""
    light, base, dark = DHRITA_SKIN
    for d in (-1, 1):
        form(ctx, [(d * 6, -12), (d * 33, -12), (d * 33, 9), (d * 6, 9)], mix(base, light, 0.6), mix(base, dark, 0.15), (0, -12), (0, 9), k=0.3, w=0)
        ctx.move_to(d * 8, 1)
        ctx.curve_to(d * 14, 6, d * 26, 6, d * 31, 0)
        stroke(ctx, hexc("#2A1410"), 2.6)
        form(ctx, [(0, 24), (d * 14, 21), (d * 30, 24), (d * 40, 14), (d * 36, 28), (d * 12, 31), (0, 29)], hexc("#3A2A26"), hexc("#0C0808"),
             (0, 18), (0, 34), k=0.14, w=0.7)
        circle(ctx, d * 49, 24, 5, GOLD_L)
    form(ctx, [(-44, 0), (-42, 32), (-26, 56), (0, 64), (26, 56), (42, 32), (44, 0), (34, 26), (18, 43), (0, 47), (-18, 43), (-34, 26)],
         hexc("#3A2A26"), hexc("#0C0808"), (-40, 10), (40, 64), k=0.15, w=0.9)
    m.fringe(ctx, hexc("#3A2A26"), p.HAIR)
    m.mukut(ctx, h=112, stone="#2E7EDC")


def _patti(ctx, u):
    """The silk band across the eyes, drawn from her right to her left as u goes 0..1, then the knot."""
    if u <= 0:
        return
    ctx.save()
    ctx.rectangle(-70, -50, 140 * clamp(u), 90)
    ctx.clip()
    form(ctx, [(-56, -20), (-28, -25), (0, -26), (28, -25), (56, -20), (58, 10), (28, 14), (0, 15), (-28, 14), (-58, 10)],
         hexc("#FFFFFF"), hexc("#A8A2B8"), (0, -26), (0, 15), k=0.12, w=1.6,
         inside=lambda: [(ctx.move_to(-60, -13 + 8 * k), ctx.curve_to(-20, -17 + 8 * k, 20, -17 + 8 * k, 60, -13 + 8 * k),
                          stroke(ctx, hexc("#8A84A0"), 1.8, 0.6)) for k in range(3)])
    ctx.restore()
    if u >= 1:
        sw = 3 * math.sin(t_sway[0] * 2)
        form(ctx, [(54, -8), (80, 10), (90 + sw, 58), (76 + sw, 62), (68, 22), (54, 8)], hexc("#FFFFFF"), hexc("#9A94AC"), (54, -8), (90, 60), k=0.18, w=1.3)


t_sway = [0.0]


def head_bride(ctx, t):
    t_sway[0] = t
    _veil(ctx, BRIDE_SARI, GOLD, hexc("#43343A"), hexc("#120C10"))
    line(ctx, [(0, -62), (0, -44)], GOLD_L, 3)
    circle(ctx, 0, -40, 5.5, GOLD_L)
    _patti(ctx, STATE["patti"])


def head_maa_g(ctx, t):
    t_sway[0] = t
    _veil(ctx, MA_SARI, hexc("#B8B8D0"), hexc("#B8B4BC"), hexc("#6A666E"), sindoor=False, bindi=False)
    _patti(ctx, 1.0)


p.CAST.update({"shakuni_v1": (SH_SKIN, p.SARI, p.BLOUSE), "dhrita_v1": (DHRITA_SKIN, p.SARI, p.BLOUSE),
               "bride_v1": (BRIDE_SKIN, BRIDE_SARI, BRIDE_BLOUSE), "gandhari_v1": (BRIDE_SKIN, MA_SARI, (hexc("#E8E6F0"), hexc("#A8A6BC"), hexc("#4A4862")))})
p.HEADS.update({"shakuni_v1": head_shakuni, "dhrita_v1": head_dhrita_young, "bride_v1": head_bride, "gandhari_v1": head_maa_g})
p.WOMEN.update({"bride_v1", "gandhari_v1"})

REST = ((-126, -570), (-110, -464), (126, -570), (110, -464))
DICE = ((-150, -580), (-62, -520), (172, -574), (150, -704))            # right hand up beside the shoulder, the dice in its fingers
THROW = ((-150, -580), (-62, -500), (170, -650), (268, -580))
GRAB = ((-140, -580), (-58, -500), (140, -560), (196, -450))
LIMP = ((-122, -570), (-104, -452), (122, -570), (104, -452))
FEEL = ((-118, -566), (-60, -520), (150, -650), (236, -700))            # one palm on the wall
TIE = ((-128, -640), (-66, -770), (128, -640), (66, -770))              # both hands at the cloth
LAP = ((-134, -560), (-58, -424), (134, -560), (58, -424))


def two_dice(c, x, y, t, s=0.62, spin=1.0):
    for k in (0, 1):
        paasa(c, x + 26 * k, y - 30 * k, s, ang=0.5 - 0.9 * k + 0.25 * spin * math.sin(t * 5 + 2 * k), face=int(t * 4 * spin + k * 2))


def shakuni(ctx, x, s, t, mood="smirk", joints=DICE, kinds=("relaxed", "fist"), flip=False, down=False, feet=FG, dice=True, look=(0, 0)):
    """The dark shawl hangs behind him; dice = the pair in his raised right hand."""
    ctx.save()
    ctx.translate(x, feet + (226 * s if down else 0))
    ctx.scale(-s if flip else s, s)
    wv = 8 * math.sin(t * 1.7)
    form(ctx, [(-58, -724), (58, -724), (128, -668), (150 + wv, -420), (146 + wv, -230 if down else -90), (0, -250 if down else -70),
               (-146 + wv, -230 if down else -90), (-150 + wv, -420), (-128, -668)], *SH_CAPE, (-120, -700), (120, -200), k=0.12, w=1.6)
    for d in (-1, 1):
        line(ctx, [(d * 128, -664), (d * 148 + wv, -420), (d * 142 + wv, -236 if down else -98)], GOLD_D, 6)
    ctx.restore()

    def front(c):
        for d in (-1, 1):                                    # shawl over both shoulders
            form(c, [(d * 34, -730), (d * 92, -716), (d * 118, -660), (d * 104, -588), (d * 80, -640), (d * 48, -690)], *SH_CAPE, (0, -730), (0, -590), k=0.16, w=1.4)
        circle(c, 0, -640, 15, GOLD_D)
        circle(c, 0, -640, 12, GOLD_L)
        gem(c, 0, -640, 7, hexc("#C81E2A"))
        if dice:
            hx, hy = joints[3]                               # the hand again, over the shawl: fingers closed under the dice
            two_dice(c, hx - 12, hy - 46, t, s=0.56)
            m.hand(c, hx, hy, math.atan2(hy - joints[2][1], hx - joints[2][0]) + math.pi / 2, SH_SKIN, "fist", 1.05, 1)
    purush(ctx, x, feet, s, t, "shakuni_v1", mood=mood, robe=SH_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, down=down,
           front=front, look=look)


def gandhari(ctx, x, s, t, who="bride_v1", mood="calm", joints=NAMASTE, kinds=("relaxed", "relaxed"), flip=False, sit=False, feet=FG, patti=1.0, front=None, **kw):
    STATE["patti"] = patti
    p.maa(ctx, x, feet + (m.SIT * s if sit else 0), s, t, pose="stand", who=who, mood=mood, joints=joints, kinds=kinds, flip=flip, sit=sit, front=front, **kw)


def rajkumar(ctx, x, s, t, mood="calm", flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "dhrita_v1", mood=mood, robe=DP_ROBE, border=hexc("#B8142E"), joints=REST, flip=flip)


def yudhishthir(ctx, x, s, t, mood="bhakti", feet=FG, **kw):
    m.arjun(ctx, x, feet, s, t, pose="stand", mood=mood, who="yudhishthir", **kw)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 330 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 60))


def dim(ctx, a, col=(0.02, 0.02, 0.05)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ paper worlds
def kaksh(ctx, tq, warm=1.0, red=0.0):
    """Shakuni's own room at night: near-black green walls, a jaali window with moonlight, one lamp on a brass stand."""
    top = mix(hexc("#10241F"), hexc("#2A0A10"), red)
    ctx.set_source_rgb(*top)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(4):
        pc.torn_layer(ctx, 260 + 270 * k, mix(mix(hexc("#16332B"), hexc("#0A1614"), k / 3), hexc("#3A0C14"), red * 0.8), seed=301 + k, amp=12, jag=4, shadow=0.3)
    x0, y0, w, h = 60, 470, 300, 470                         # jaali window
    ctx.rectangle(x0 - 16, y0 - 16, w + 32, h + 32)
    rgba(ctx, hexc("#6A4A1E"))
    ctx.fill()
    ctx.rectangle(x0, y0, w, h)
    rgba(ctx, mix(hexc("#5A78B8"), hexc("#A83A3A"), red))
    ctx.fill()
    for i in range(7):
        for j in range(10):
            ctx.save()
            ctx.translate(x0 + 25 + i * 41.6, y0 + 24 + j * 47)
            ctx.rotate(math.pi / 4)
            ctx.rectangle(-19, -19, 38, 38)
            rgba(ctx, hexc("#2A1C10"))
            ctx.set_line_width(8)
            ctx.stroke()
            ctx.restore()
    glow(ctx, 880, 1040, 620, hexc("#FF9A3A"), 0.55 * warm * (0.94 + 0.06 * math.sin(tq * 11)))
    if warm > 0.03:
        line(ctx, [(880, 1110), (880, 1500)], GOLD_D, 20)
        line(ctx, [(876, 1110), (876, 1500)], GOLD_L, 5)
    p.diya(ctx, 880, 1096, 1.5, tq, lit=warm, halo=0.7)
    pc.torn_layer(ctx, 1490, mix(hexc("#2C221C"), hexc("#300A10"), red), seed=306, amp=7, jag=4, shadow=0.45)


def garland(ctx, x0, x1, y, sag, tq, n=20, cols=("#FFA21E", "#FFD24A")):
    for j in range(n + 1):
        u = j / n
        gx, gy = lerp(x0, x1, u), y + sag * math.sin(math.pi * u) + 3 * math.sin(tq * 2 + x0)
        circle(ctx, gx, gy, 17, hexc("#A84A0A"))
        circle(ctx, gx - 1, gy - 2, 13.5, hexc(cols[j % 2]))


def mandap(ctx, tq):
    """The wedding canopy at dusk: teal sky, four red pillars, marigold swags, a sacred fire in front."""
    pc.paper_sky(ctx, ("#17405A", "#2E7A86", "#E8A45A", "#FFDB94"), seed=311, top=120, span=900)
    glow(ctx, 540, 900, 620, GOLD_A, 0.6)
    pc.torn_layer(ctx, 1080, "#2E6E5A", seed=312, amp=30, jag=4)
    pc.torn_layer(ctx, 1290, "#D89A5A", seed=313, amp=8, jag=4, shadow=0.3)

    def tent():
        form(ctx, [(-60, 700), (60, 610), (540, 480), (1020, 610), (1140, 700), (1140, 800), (-60, 800)], hexc("#E8384A"), hexc("#7A0A1E"),
             (540, 480), (540, 800), k=0.08, w=2)
        for k in range(13):
            x = -40 + 97 * k
            form(ctx, [(x, 790), (x + 97, 790), (x + 48, 870)], hexc("#FFC83A") if k % 2 else hexc("#F2F0E4"), hexc("#B87A14") if k % 2 else hexc("#B8B09A"),
                 (x, 790), (x, 870), k=0.04, w=1)
        for x in (70, 1010):
            form(ctx, [(x - 32, 800), (x + 32, 800), (x + 32, 1500), (x - 32, 1500)], hexc("#D82A44"), hexc("#6A0818"), (x - 32, 0), (x + 32, 0), k=0.02, w=2)
            for k in range(8):
                line(ctx, [(x - 32, 860 + 84 * k), (x + 32, 830 + 84 * k)], GOLD_L, 8)
    pc.cutout(ctx, tent, edge=5)
    for k in range(3):
        garland(ctx, 100 + 293 * k, 100 + 293 * (k + 1), 880, 110, tq)
    pc.torn_layer(ctx, 1500, "#B8643E", seed=314, amp=7, jag=4, shadow=0.35)


def agni(ctx, x, y, tq, s=1.0):
    glow(ctx, x, y - 90 * s, 300 * s, hexc("#FF9A3A"), 0.6)
    form(ctx, [(x - 130 * s, y - 40 * s), (x + 130 * s, y - 40 * s), (x + 100 * s, y + 60 * s), (x - 100 * s, y + 60 * s)], hexc("#D8703A"), hexc("#6A220C"),
         (x, y - 40 * s), (x, y + 60 * s), k=0.04, w=2)
    for k, dx in enumerate((-50, 50, 0)):
        ctx.save()
        ctx.translate(x + dx * s, y - 34 * s)
        p.flame(ctx, (150 if k < 2 else 210) * s, tq, seed=k)
        ctx.restore()


def galiyara(ctx, tq):
    """A long palace gallery by moonlight: blue arches, silver floor, shutters of shadow."""
    pc.paper_sky(ctx, ("#0A1230", "#16245A", "#2C4486", "#6A86C0"), seed=321, top=120, span=900)
    glow(ctx, 640, 640, 340, hexc("#E4ECFF"), 0.6)
    pc.disc(ctx, 640, 640, 92, "#F4F2E6")
    pc.torn_layer(ctx, 1030, "#1C2E5E", seed=322, amp=40, jag=4)

    def wall():
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.rectangle(-300, -300, W + 600, 1660)
        for cx in (150, 540, 930):
            ctx.new_sub_path()
            ctx.move_to(cx - 140, 1290)
            ctx.line_to(cx - 140, 720)
            for k in range(1, 8):
                an = math.pi + k * math.pi / 8
                ctx.curve_to(cx + 140 * math.cos(an - 0.26), 720 + 200 * math.sin(an - 0.26) - 26, cx + 140 * math.cos(an - 0.13), 720 + 200 * math.sin(an - 0.13) - 26,
                             cx + 140 * math.cos(an), 720 + 200 * math.sin(an))
            ctx.line_to(cx + 140, 720)
            ctx.line_to(cx + 140, 1290)
            ctx.close_path()
        rgba(ctx, hexc("#4A5688"))
        ctx.fill()
        ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
        for y in (1290, 1330):
            ctx.rectangle(-300, y, W + 600, 14)
            rgba(ctx, hexc("#8A9AD0"))
            ctx.fill()
    pc.cutout(ctx, wall, edge=4)
    pc.torn_layer(ctx, 1360, "#5A6AA0", seed=323, amp=5, jag=3, shadow=0.4)
    for cx in (150, 540, 930):                               # moonlight through each arch on the floor
        ctx.move_to(cx - 120, 1400)
        ctx.line_to(cx + 120, 1400)
        ctx.line_to(cx - 40, 1960)
        ctx.line_to(cx - 380, 1960)
        ctx.close_path()
        rgba(ctx, hexc("#DCE6FF"), 0.24)
        ctx.fill()


def lamp_spots():
    """A hundred places, ten rows of ten, small and close at the horizon, wide at the front."""
    out = []
    for r in range(10):
        u = r / 9
        y, sc = lerp(1130, 1810, u ** 1.35), lerp(0.20, 0.56, u)
        for c in range(10):
            out.append((540 + (c - 4.5) * lerp(82, 122, u), y, sc))
    return out


def sau_diye(ctx, tq, gone):
    """The hundred lamps, one for each son; the first `gone` of them (front row first) have gone out."""
    order = list(range(100))
    random.Random(100).shuffle(order)
    rank = {i: k for k, i in enumerate(sorted(order, key=lambda i: (9 - i // 10) * 6 + order.index(i) * 0.45))}
    for i, (x, y, s) in enumerate(lamp_spots()):
        lit = 1.0 - clamp(gone - rank[i])
        if lit > 0.02:
            glow(ctx, x, y - 34 * s, 105 * s, hexc("#FFB04A"), 0.6 * lit)
        form(ctx, [(x - 50 * s, y - 12 * s), (x - 24 * s, y + 24 * s), (x + 24 * s, y + 24 * s), (x + 50 * s, y - 12 * s)],
             mix(hexc("#5A4648"), hexc("#F0A066"), lit), mix(hexc("#1E1418"), hexc("#6E2C12"), lit), (x, y - 12 * s), (x, y + 24 * s), k=0.16, w=1.2)
        if lit > 0.02:
            ctx.save()
            ctx.translate(x, y - 10 * s)
            p.flame(ctx, 100 * s * lit, tq, seed=i)
            ctx.restore()
        else:
            q = (tq * 0.5 + i * 0.37) % 1
            circle(ctx, x + 10 * s * math.sin(q * 7 + i), y - (20 + 130 * q) * s, (7 + 10 * q) * s, hexc("#A8A8C0"), 0.35 * (1 - q))


def raat_maidan(ctx, tq, gone=0.0):
    """The field after the war at night, with broken spears on the horizon."""
    a = clamp(gone / 100)
    pc.paper_sky(ctx, tuple(mix(hexc(c), hexc("#06070F"), 0.55 * a) for c in ("#0C0E24", "#1C1A40", "#4A2448", "#8A3A3E")), seed=331, top=140, span=860)
    r = random.Random(332)
    for k in range(40):
        circle(ctx, r.uniform(0, W), r.uniform(60, 760), r.uniform(1.4, 3.4), (1, 0.97, 0.9), 0.4 + 0.4 * math.sin(tq * 2 + k))
    pc.torn_layer(ctx, 1050, mix(hexc("#2A1A2C"), hexc("#0C0A14"), a), seed=333, amp=22, jag=4)
    for k in range(13):
        x, an = r.uniform(0, W), r.uniform(-0.45, 0.45)
        ln = r.uniform(120, 230)
        line(ctx, [(x, 1080), (x + ln * math.sin(an), 1080 - ln * math.cos(an))], hexc("#120C14"), 7)
    pc.torn_layer(ctx, 1090, mix(hexc("#3A2430"), hexc("#12101C"), a), seed=334, amp=8, jag=4, shadow=0.3)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: his face by one lamp, eyes on us, the dice turning; MERI: the camera leans in."""

    def beats(self, d):
        return {"m": self.cue("MERI", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (0.35, "tick"), (0.7, "tick"), (b["m"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        near = _ease((tq - b["m"]) / 0.4)
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 90, lerp(2.1, 2.6, near) + 0.05 * tq / d, k=1.0, ay=1090)
        kaksh(ctx, tq)
        piece(ctx, lambda: shakuni(ctx, 540, s, tq), 540, tq, s=s, seed=1)
        ctx.restore()
        pc.label(ctx, 540, 320, ["MAIN", "SHAKUNI", "HOON"], t + 0.3, red=("SHAKUNI",), size=112, seed=1)
        pc.label(ctx, 540, 1470, ["MERI", "BHI", "SUNO"], t - b["m"], red=("BHI",), size=112, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Byah(Cued):
    """Under the canopy she looks at him, he looks at nothing; NETRAHEEN: close on his shut eyes."""

    def beats(self, d):
        return {"n": self.cue("NETRAHEEN", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (0.3, "ghanti"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["n"]:
            pc.cam(ctx, 540, 1080, lerp(1.02, 1.12, clamp(tq / b["n"])), k=0.2)
            mandap(ctx, tq)
            piece(ctx, lambda: gandhari(ctx, 310, 0.98, tq, mood="smile", patti=0, look=(0.7, 0)), 310, tq, s=0.98, seed=2)
            piece(ctx, lambda: rajkumar(ctx, 770, 1.0, tq), 770, tq, s=1.0, seed=4)
            agni(ctx, 540, 1740, tq)
            ctx.restore()
            pc.bits(ctx, tq, n=26, seed=30, cols=("#FFA21E", "#FFD24A", "#F0566A"), size=(8, 16))
            pc.label(ctx, 540, 320, ["BEHEN", "GANDHARI"], t - 0.02, red=("GANDHARI",), size=116, seed=3)
        else:
            u = tq - b["n"]
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 60, lerp(2.0, 2.35, clamp(u / 2.4)), k=1.0, ay=1080)
            mandap(ctx, tq)
            dim(ctx, 0.40)
            piece(ctx, lambda: gandhari(ctx, 330, 0.94, tq, mood="shock", patti=0, look=(0.9, 0)), 330, tq, s=0.94, seed=2)
            piece(ctx, lambda: rajkumar(ctx, 640, s, tq), 640, tq, s=s, seed=4)
            ctx.restore()
            pc.label(ctx, 540, 320, ["NETRAHEEN"], u, red=("NETRAHEEN",), size=140, seed=4)
            pc.label(ctx, 540, 480, ["RAAJKUMAR"], u - 0.35, size=100, bg="#FFF2D0", seed=5)
            pc.tear_in(ctx, u, col="#7A0A1E")
        pc.tear_in(ctx, t, col="#10241F")
        pc.grain(ctx)


class Patti(Cued):
    """Her own hands draw the cloth across; JEEVAN: the wedding colour drains and she is alone in it."""

    def beats(self, d):
        return {"j": self.cue("JEEVAN", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["j"] - 0.35, "whoosh"), (b["j"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        ctx.save()
        if tq < b["j"]:
            u = clamp((tq - 0.35) / max(0.5, b["j"] - 0.75))
            pc.cam(ctx, 540, head_y(s) + 40, lerp(2.3, 2.7, clamp(tq / b["j"])), k=1.0, ay=1030)
            mandap(ctx, tq)
            dim(ctx, 0.34 + 0.2 * u)
            glow(ctx, 540, head_y(s), 300, GOLD_A, 0.5 * (1 - u))
            hx = lerp(-60, 62, u)
            J = ((-128, -640), (-66, -774), (128, -640), (hx if hx > 20 else 66, -774))
            piece(ctx, lambda: gandhari(ctx, 540, s, tq, mood="cry", patti=min(u, 0.999), joints=J, tear=clamp(tq / 1.0) * (1 - u)), 540, tq, s=s, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 320, ["AANKHON", "PAR", "PATTI"], t - 0.1, red=("PATTI",), size=108, seed=6)
        else:
            u = tq - b["j"]
            pc.cam(ctx, 540, 1040, lerp(1.25, 1.08, _ease(u / 1.4)), k=0.4)
            mandap(ctx, tq)
            dim(ctx, 0.72)
            glow(ctx, 540, 1000, 520, hexc("#C8D4FF"), 0.35)
            piece(ctx, lambda: gandhari(ctx, 540, 1.12, tq, mood="hollow", patti=1), 540, tq, s=1.12, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 320, ["JEEVAN", "BHAR"], u, red=("BHAR",), size=136, seed=7)
            pc.tear_in(ctx, u, col="#4C0412")
        pc.tear_in(ctx, t, col="#8A1424")
        pc.grain(ctx)


class Bhai(Cued):
    """She feels for the wall in the moonlight, he stands in the dark in front; WAH: his face, the smirk is not there."""

    def beats(self, d):
        return {"w": self.cue("WAH", d * 0.36)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.5, "tick"), (1.0, "tick"), (b["w"], "thud"), (b["w"] + 0.9, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        gx = 700 + 34 * tq
        if tq < b["w"]:
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.08, clamp(tq / b["w"])), k=0.1)
            galiyara(ctx, tq)
            piece(ctx, lambda: gandhari(ctx, gx, 0.86, tq, mood="hollow", joints=FEEL, kinds=("relaxed", "open"), feet=1590), gx, tq, s=0.86, wide=1.2, feet=1590, seed=2)
            piece(ctx, lambda: shakuni(ctx, 270, 1.14, tq, mood="hollow", joints=LIMP, kinds=("fist", "fist"), dice=False, look=(0.8, 0), feet=1800), 270, tq,
                  s=1.14, feet=1800, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["MAIN", "BHAI", "THA"], t - 0.02, red=("BHAI",), size=124, seed=8)
        else:
            u = tq - b["w"]
            s = 1.0
            hit = pc.shake(tq, b["w"] + 0.9, amp=10)
            ctx.translate(*hit)
            pc.cam(ctx, 500, head_y(s) + 60, lerp(1.75, 2.05, clamp(u / 2.4)), k=1.0, ay=1080)
            galiyara(ctx, tq)
            dim(ctx, 0.30)
            piece(ctx, lambda: gandhari(ctx, 700, 0.60, tq, mood="hollow", joints=FEEL, kinds=("relaxed", "open"), feet=1420), 700, tq, s=0.60, wide=1.2, feet=1420, seed=2)
            piece(ctx, lambda: shakuni(ctx, 410, s, tq, mood="firm", joints=LIMP, kinds=("fist", "fist"), dice=False, look=(0.7, 0)), 410, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["ROZ", "CHUBHTI", "THI"], u - 0.1, red=("CHUBHTI",), size=116, seed=9)
            pc.pulse(ctx, (tq - b["w"] - 0.9) / 0.6)
            pc.tear_in(ctx, u, col="#0A1230")
        pc.tear_in(ctx, t, col="#14101C")
        pc.grain(ctx)


class Paase(Cued):
    """The throw; EK: the dice land big on the board; RAAJYA: the crown slides to him and Yudhishthir's head goes down."""

    def beats(self, d):
        e = self.cue("SABHA", d * 0.30)
        return {"e": e, "r": self.cue("RAAJYA", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["e"] - 0.4, "arrow"), (b["e"], "thud"), (b["e"] + 0.2, "thud"), (b["r"], "boom"), (b["r"] + 0.5, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["e"]:
            v = clamp((tq - b["e"] + 0.45) / 0.45)
            s = 1.0
            J = tuple((lerp(a[0], c[0], _ease(v)), lerp(a[1], c[1], _ease(v))) for a, c in zip(DICE, THROW))
            pc.cam(ctx, 540, head_y(s) + 190, lerp(1.45, 1.6, clamp(tq / b["e"])), k=1.0, ay=1080)
            dyut_sabha(ctx, tq, dim=0.35)
            piece(ctx, lambda: shakuni(ctx, 480, s, tq, joints=J, kinds=("relaxed", "fist" if v < 0.4 else "open"), dice=v < 0.4), 480, tq, s=s, wide=1.1, seed=1)
            if v >= 0.4:
                q = (v - 0.4) / 0.6
                two_dice(ctx, lerp(720, 900, q), lerp(1010, 1240, q * q) - 60 * math.sin(math.pi * q), tq * 3, s=lerp(0.7, 1.5, q), spin=2)
            ctx.restore()
            pc.label(ctx, 540, 320, ["PHIR", "PAASE", "UTHAAYE"], t - 0.02, red=("PAASE",), size=108, seed=10)
        elif tq < b["r"]:
            u = tq - b["e"]
            ctx.translate(*pc.shake(tq, b["e"], amp=16))
            pc.cam(ctx, 540, 1300, lerp(1.15, 1.25, u), k=0.6)
            dyut_sabha(ctx, tq, dim=0.45)
            chausar(ctx, 540, 1480, 1.65)
            roll = 1 - _ease(u / 0.35)
            for k, (x, y, an) in enumerate(((400, 1420, -0.25), (670, 1500, 0.32))):
                pc.cutout(ctx, lambda x=x, y=y, an=an, k=k: paasa(ctx, x - 160 * roll, y - 180 * roll, 2.5, an + 5 * roll, face=3 if k else 1), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 320, ["EK", "HI", "SABHA"], u, red=("EK",), size=128, seed=11)
        else:
            u = tq - b["r"]
            q = _ease((u - 0.25) / 0.7)
            pc.cam(ctx, 540, 1140, lerp(1.0, 1.06, clamp(u / 2.6)), k=0.1)
            dyut_sabha(ctx, tq, dim=0.25)
            piece(ctx, lambda: purush(ctx, 470, 1500, 0.92, tq, "duryodhan", mood="smile", joints=REST), 470, tq, s=0.92, feet=1500, seed=6)
            piece(ctx, lambda: shakuni(ctx, 250, 1.12, tq, joints=GRAB, kinds=("relaxed", "open"), dice=False, down=True, look=(0.7, 0.2), feet=1560), 250, tq,
                  s=1.12, wide=1.1, feet=1700, seed=1)
            piece(ctx, lambda: yudhishthir(ctx, 850, 1.04, tq, mood="bhakti", down=1.0, look=(-0.4, 0.9), feet=1690), 850, tq, s=1.04, wide=1.1, feet=1700, seed=5)
            chausar(ctx, 540, 1740, 1.15)
            for x, y, an in ((620, 1740, -0.3), (700, 1790, 0.3)):
                paasa(ctx, x, y, 1.1, an, face=3)
            pc.cutout(ctx, lambda: crown(ctx, lerp(800, 440, q), 1700 - 90 * math.sin(math.pi * q), 1.7, rot=-0.25 * math.sin(math.pi * q), cushion=False, stone="#2E7EDC"), edge=5)
            ctx.restore()
            pc.label(ctx, 300, 320, ["RAAJYA"], u, red=("RAAJYA",), size=112, seed=12)
            pc.label(ctx, 790, 340, ["MAAN"], u - 0.6, red=("MAAN",), size=112, seed=13)
            pc.label(ctx, 540, 500, ["SAB", "CHHEEN", "LIYA"], u - 1.15, red=("SAB",), size=104, bg="#FFF2D0", seed=14)
        pc.tear_in(ctx, t, col="#16245A")
        pc.grain(ctx)


class Badla(Cued):
    """The smile we expect of him; NAHI: the lamp dies, the smile is gone, only his face in cold light."""

    def beats(self, d):
        return {"n": self.cue("NAHI", d * 0.68)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        off = tq >= b["n"]
        ctx.save()
        z = lerp(1.9, 2.15, clamp(tq / b["n"])) if not off else lerp(2.6, 2.75, clamp((tq - b["n"]) / 1.2))
        pc.cam(ctx, 540, head_y(s) + (70 if not off else 40), z, k=1.0, ay=1040)
        if not off:
            kaksh(ctx, tq, red=0.75)
            glow(ctx, 540, head_y(s), 330, hexc("#FF5A3A"), 0.4)
            piece(ctx, lambda: shakuni(ctx, 540, s, tq), 540, tq, s=s, seed=1)
        else:
            kaksh(ctx, tq, warm=0.0)
            dim(ctx, 0.6)
            piece(ctx, lambda: shakuni(ctx, 540, s, tq, mood="hollow", joints=LIMP, dice=False), 540, tq, s=s, seed=1)
            g = cairo.LinearGradient(400, 0, 700, 0)         # cold moonlight from one side
            g.add_color_stop_rgba(0, 0.02, 0.03, 0.10, 0.05)
            g.add_color_stop_rgba(1, 0.02, 0.03, 0.10, 0.88)
            ctx.set_source(g)
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
        ctx.restore()
        if not off:
            pc.label(ctx, 540, 320, ["BADLA", "POORA?"], t - 0.1, red=("BADLA",), size=130, seed=15)
        else:
            pc.label(ctx, 540, 330, ["NAHI."], tq - b["n"] + 0.1, red=("NAHI.",), size=190, bg="#FFF2D0", seed=16)
        pc.tear_in(ctx, t, col="#3A0610")
        pc.grain(ctx)


class Sau(Cued):
    """A hundred lamps on the field, one for each son; from MERI on they go out, front rows first."""

    def beats(self, d):
        return {"b": self.cue("SAU", d * 0.3)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom")] + [(b["b"] + 0.28 * k, "whoosh" if k % 2 else "soft_thud") for k in range(5)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        gone = 101 * clamp((tq - b["b"]) / max(1.0, d - b["b"] - 0.35)) ** 0.9
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        raat_maidan(ctx, tq, gone)
        glow(ctx, 540, 900, 380, hexc("#FFB04A") if gone < 60 else hexc("#A8B8E8"), 0.35)
        piece(ctx, lambda: gandhari(ctx, 540, 0.62, tq, who="gandhari_v1", mood="hollow", joints=NAMASTE, feet=1122), 540, tq, s=0.62, feet=1122, seed=2)
        sau_diye(ctx, tq, gone)
        ctx.restore()
        n = max(0, 100 - int(gone))
        pc.label(ctx, 540, 320, [str(n), "BETE"], t + 0.2, red=(str(n),), size=160, seed=17)
        pc.tear_in(ctx, t, col="#0A1614")
        pc.grain(ctx)


class God(Cued):
    """She sits with open, empty hands among the dead lamps; USI: the pair of dice falls into her lap."""

    def beats(self, d):
        return {"u": self.cue("USI", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["u"] + 0.42, "thud"), (b["u"] + 0.55, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s, feet = 1.3, 1640
        lap = feet + (m.SIT - 416) * s
        ctx.save()
        z = _ease((tq - b["u"]) / 1.2)
        ctx.translate(*pc.shake(tq, b["u"] + 0.42, amp=12))
        pc.cam(ctx, 540, lerp(1180, 1330, z), lerp(1.05, 1.45, z), k=0.55, ay=1120)
        raat_maidan(ctx, tq, 100)
        glow(ctx, 540, 1150, 560, hexc("#A8B8E8"), 0.45)
        piece(ctx, lambda: gandhari(ctx, 540, s, tq, who="gandhari_v1", mood="hollow", sit=True, joints=LAP, kinds=("open", "open"), feet=feet,
                                    tear=clamp((tq - 0.4) / 1.4)), 540, tq, s=s, feet=feet, seed=2)
        f = clamp((tq - b["u"]) / 0.42)
        if f > 0:
            for k, (x, an) in enumerate(((504, -0.35), (582, 0.4))):
                y = lerp(500, lap + 10 * k, f * f)
                pc.cutout(ctx, lambda x=x, y=y, an=an, k=k: paasa(ctx, x, y, 0.95, an + 6 * (1 - f), face=k), edge=4)
        ctx.restore()
        pc.label(ctx, 540, 320, ["JIS", "BEHEN", "KE", "LIYE"], t - 0.02, red=("BEHEN",), size=100, seed=19)
        pc.label(ctx, 540, 470, ["USI", "KI", "GOD", "SOONI"], t - b["u"] - 0.3, red=("SOONI",), size=108, bg="#FFF2D0", seed=20)
        pc.tear_in(ctx, t, col="#06070F")
        pc.grain(ctx)


class Sawaal(Cued):
    """Back in the room: one half of his face warm, the other red; the dice lie still. Brother or culprit?"""

    def beats(self, d):
        return {"b": self.cue("BATAAO", d * 0.34)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["b"] + 0.5, "thud"), (b["b"] + 1.1, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        sp = _ease((tq - b["b"]) / 0.5)
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 80, lerp(2.2, 2.5, clamp(tq / d)), k=1.0, ay=1080)
        kaksh(ctx, tq, warm=0.8)
        piece(ctx, lambda: shakuni(ctx, 540, s, tq, mood="hollow"), 540, tq, s=s, seed=1)
        ctx.restore()
        if sp > 0:                                           # torn light: gold on the left, red on the right
            for x0, w, c in ((-20, 560, (1.0, 0.76, 0.30)), (540, 560, (0.75, 0.02, 0.06))):
                ctx.rectangle(x0, 0, w, H)
                ctx.set_source_rgba(*c, (0.16 if x0 < 0 else 0.42) * sp)
                ctx.fill()
            r = random.Random(61)
            pts = [(540 + r.uniform(-9, 9), y) for y in range(-20, H + 60, 44)]
            yy = int(len(pts) * sp)
            line(ctx, pts[:max(2, yy)], (0.98, 0.96, 0.90), 9)
        pc.label(ctx, 540, 320, ["MAIN", "SHAKUNI", "HOON"], t - 0.02, red=("SHAKUNI",), size=108, seed=21)
        pc.label(ctx, 270, 1400, ["BHAI?"], t - b["b"] - 0.4, size=128, seed=22)
        pc.label(ctx, 790, 1500, ["APRADHI?"], t - b["b"] - 1.0, red=("APRADHI?",), size=104, bg="#FFF2D0", seed=23)
        pc.tear_in(ctx, t, col="#0A0A14")
        pc.grain(ctx)


SCENES = [Hook, Byah, Patti, Bhai, Paase, Badla, Sau, God, Sawaal]
SCENE_CLASSES = {"hook": Hook, "byah": Byah, "patti": Patti, "bhai": Bhai, "paase": Paase, "badla": Badla, "sau": Sau, "god": God, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Main Shakuni Hoon. Meri Bhi Suno | Villain Ki Side 1 #shorts",
        "Shakuni Ne Mahabharat Kyun Karwaya? Uski Side Suno #shorts",
        "Shakuni: Gandhari Ka Bhai Ya Apradhi? Villain Ki Side 1 #shorts",
    ],
    "thumb_text": "MERI BHI SUNO",
    "queries": ["shakuni kaun tha", "shakuni ne mahabharat kyun karwaya", "shakuni aur gandhari"],
    "description": (
        "Shakuni ki kahani, uski apni zubaani: Gandhari ka bhai Shakuni Mahabharat ka villain kaise bana?\n"
        "Villain Ki Side, Episode 1: Shakuni aur Gandhari.\n\n"
        "Behen Gandhari ka byaah netraheen Dhritarashtra se hua, aur usne jeevan bhar ke liye aankhon par patti baandh li. "
        "Phir Shakuni ne paase uthaaye, aur aakhir mein usi behen ke sau bete yuddh mein maare gaye.\n\n"
        "Srot: Mahabharat, Adi Parva (Gandhari ka vivaah aur patti) aur Sabha Parva (dyut sabha). Behen ke liye badla lene wali wajah "
        "baad ki lok-kathaon mein milti hai, mool Mahabharat mein nahi. Shakuni ki zubaani wala andaaz kalpanik hai.\n\n"
        "Shakuni bhai tha, ya apradhi? Comment mein likhiye."
    ),
    "tags": ["shakuni", "shakuni ki kahani", "shakuni kaun tha", "gandhari ki patti", "shakuni aur gandhari", "mahabharat villain", "villain ki side",
             "shakuni ke paase", "शकुनि की कहानी", "गांधारी", "महाभारत", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahabharat", "#Shakuni"],
    "pinned_comment": "Shakuni bhai tha, ya apradhi? Ek shabd mein likhiye. Aur agla villain kaun: Duryodhan ya Kansa? 👇",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 80, 2.5, k=1.0, ay=1150)
    kaksh(ctx, tq, red=0.35)
    glow(ctx, 540, head_y(s), 330, hexc("#FF7A3A"), 0.45)
    piece(ctx, lambda: shakuni(ctx, 540, s, tq), 540, 0.0, s=s, seed=1)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.88)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 620)
    ctx.fill()
    for txt, y, size, c, sw in (("MERI BHI", 200, 210, (1, 1, 1), 18), ("SUNO!", 410, 240, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["VILLAIN", "KI", "SIDE", "1"], 1.0, red=("VILLAIN",), size=92, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
