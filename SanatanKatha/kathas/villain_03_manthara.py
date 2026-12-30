"""Villain Ki Side, Episode 3: Main Manthara Hoon (~38 s, 8 scenes). PAPER CUT-OUT, the villain tells it herself.

Slot: Fri 1 Jan 2027. Script given in chat 29 Dec 2026.

  1. hook    - A lane of windows at dusk: bent old Manthara on her stick; TAANE: her name flies at her from every window, she looks up
  2. dasi    - The queen's dressing room: Kaikeyi framed in a great round mirror, Manthara fixing her hair; that mirror is her whole world
  3. khabar  - Ayodhya in flags, Ram before the sun; RANI: Kaikeyi laughs and holds out a jewel
  4. darr    - The jewel in her hand turns red; on the wall she sees her queen bowed as a servant, the crown rolling off
  5. vardaan - The dark kop bhavan: a whisper at the queen's ear, two boons light up: a crown and a forest
  6. van     - Three silhouettes grow small on the forest path; RAAJA: Dasharath beside a lamp that goes out
  7. bharat  - The crown comes to Bharat; USNE: he turns it away, Ram's padukas glow on the throne
  8. sawaal  - Manthara between a diya in one palm and a bowl of poison in the other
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
from kathas.geeta_niyam_25_waqt import crown
from kathas.hanuman_sindoor import shriram  # registers shriram + sita
from kathas.krishna_dwarka_doobi import _veil

# ============================================================ settings
TOPIC = "VILLAIN KI SIDE 3 MAIN MANTHARA HOON PREM YA ZEHAR"
OUTPUTS = {"edge": "villain_03_manthara_short.mp4", "files": "villain_03_manthara_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 66
MUSIC_SEED = 3203
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42      # slow villain voice at its own speed, like Episode 1
LENGTH_TEST_WORDS = 110


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Valmiki Ramayana, Ayodhya Kanda, sargas 7-9: Manthara brings the news of Rama's coronation, Kaikeyi gives her a jewel (7.32), Manthara warns "
    "her for Bharata (sarga 8) and reminds her of two old boons: Bharata's anointing and fourteen years of exile for Rama (sarga 9) "
    "(valmikiramayan.net, read 29 Dec 2026).",
    "Valmiki Ramayana, Ayodhya Kanda, sarga 82: Bharata refuses to take the throne from Rama (valmikiramayan.net, chapter title, 29 Dec 2026).",
    "Note: the first-person voice, and love for her queen as Manthara's motive, are imagined.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Bent Manthara in a lane of windows; her name flies at her as a taunt",
     "vo": [("open", [("मैं मंथरा हूं।", "MAIN MANTHARA HOON."), ("मेरा नाम,", "MERA NAAM,"),
                      ("आज भी ताने की तरह लिया जाता है।", "AAJ BHI TAANE KI TARAH LIYA JAATA HAI.")], 0.12)]},
    {"key": "dasi", "text": "", "visual": "Kaikeyi before a great round mirror, Manthara fixing her hair",
     "vo": [("tell", [("मैं दासी थी।", "MAIN DAASI THI."), ("मेरी पूरी दुनिया,", "MERI POORI DUNIYA,"),
                      ("मेरी रानी कैकेयी थी।", "MERI RANI KAIKEYI THI.")], 0.12)]},
    {"key": "khabar", "text": "", "visual": "Ayodhya in flags, Ram before the sun; Kaikeyi gives Manthara a jewel",
     "vo": [("tell", [("राम के राजतिलक की खबर आई।", "RAM KE RAAJTILAK KI KHABAR AAYI."), ("रानी ने खुश होकर,", "RANI NE KHUSH HOKAR,"),
                      ("मुझे गहना दिया।", "MUJHE GEHNA DIYA.")], 0.12)]},
    {"key": "darr", "text": "", "visual": "The jewel turns red; on the wall the queen's shadow bows like a servant",
     "vo": [("low", [("पर मुझे डर दिखा।", "PAR MUJHE DARR DIKHA."), ("राम राजा बने,", "RAM RAAJA BANE,"),
                     ("तो मेरी रानी का क्या होगा?", "TOH MERI RANI KA KYA HOGA?")], 0.14)]},
    {"key": "vardaan", "text": "", "visual": "Dark kop bhavan: Manthara whispers, two boons light up",
     "vo": [("low", [("मैंने उसे,", "MAINE USE,"), ("दो पुराने वरदान याद दिला दिए।", "DO PURAANE VARDAAN YAAD DILA DIYE.")], 0.14)]},
    {"key": "van", "text": "", "visual": "Three silhouettes on the forest path; Dasharath beside a lamp that goes out",
     "vo": [("low", [("राम,", "RAM,"), ("चौदह साल के लिए वन गए।", "CHAUDAH SAAL KE LIYE VAN GAYE."),
                     ("राजा दशरथ के प्राण चले गए।", "RAAJA DASHARATH KE PRAAN CHALE GAYE.")], 0.16)]},
    {"key": "bharat", "text": "", "visual": "Bharat turns the crown away; Ram's padukas on the throne",
     "vo": [("tell", [("और जिस भरत के लिए यह सब किया,", "AUR JIS BHARAT KE LIYE YEH SAB KIYA,"),
                      ("उसने वह राज लिया ही नहीं।", "USNE WAH RAAJ LIYA HI NAHI.")], 0.16)]},
    {"key": "sawaal", "text": "", "visual": "Manthara, a diya in one palm, a bowl of poison in the other",
     "vo": [("ask", [("बताओ, वह मेरा प्रेम था,", "BATAAO, WAH MERA PREM THA,"), ("या मेरा ज़हर?", "YA MERA ZEHAR?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"MANTHARA": hexc("#FF8A80"), "KAIKEYI": GOLD_A, "VARDAAN": GOLD_A, "ZEHAR": hexc("#9CE07A")})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast (keys suffixed _v3: CAST/HEADS are global)
MN_SKIN = (hexc("#DDAE86"), hexc("#A8734C"), hexc("#54301C"))
MN_SARI = (hexc("#D89A4A"), hexc("#94591E"), hexc("#3C1E08"))
MN_BLOUSE = (hexc("#7E8A4A"), hexc("#48521E"), hexc("#1C2208"))
KK_SKIN = (hexc("#FAD6B0"), hexc("#DCA67A"), hexc("#8A5636"))
KK_SARI = (hexc("#C46AE0"), hexc("#7A269A"), hexc("#2C0640"))
KK_BLOUSE = (hexc("#FFD466"), hexc("#D09424"), hexc("#6A4008"))
DS_SKIN = (hexc("#F2C69C"), hexc("#CC9468"), hexc("#7A4A2C"))
DS_ROBE = (hexc("#FFC87A"), hexc("#D87A22"), hexc("#6E2E06"))
BH_SKIN = (hexc("#A8C8E8"), hexc("#6A94C4"), hexc("#2C4A78"))
BH_ROBE = (hexc("#C8F0B8"), hexc("#5EA864"), hexc("#1E4E2C"))

p.MOODS.setdefault("smirk", (0.34, 0.0, -1.0, 4.5, 0.0, -3.6))
p.MOODS.setdefault("hollow", (0.42, 0.0, 6.0, 0.0, 0.0, 2.4))
p.MOODS.setdefault("shut", (0.04, 0, 5, 0, 0.0, 2.2))


def head_manthara(ctx, t):
    """Manthara: grey hair under a rough ochre pallu, deep lines, a nose ring, one white brow higher than the other."""
    dark = MN_SKIN[2]
    for d in (-1, 1):
        for pts, w, a in ((((9, 9), (15, 15), (25, 15), (32, 8)), 1.9, 0.6), (((10, 13), (16, 20), (25, 20), (33, 13)), 1.4, 0.4),
                          (((11, 19), (20, 25), (24, 34), (21, 44)), 2.2, 0.62), (((28, 26), (33, 32), (32, 40), (27, 46)), 1.7, 0.45),
                          (((34, -3), (38, -6), (41, -8), (44, -11)), 1.4, 0.5), (((34, 1), (38, 2), (41, 4), (44, 7)), 1.4, 0.5)):
            ctx.move_to(d * pts[0][0], pts[0][1])
            ctx.curve_to(*[v for q in pts[1:] for v in (d * q[0], q[1])])
            stroke(ctx, dark, w, a)
        form(ctx, [(d * 7, -17), (d * 21, -26 - (3 if d > 0 else 0)), (d * 36, -17), (d * 21, -19)], hexc("#F0ECE8"), hexc("#A8A09C"), (0, -26), (0, -14), w=0.7)
    for j in range(3):
        ctx.move_to(-22, -31 - 6 * j)
        ctx.curve_to(-8, -35 - 6 * j, 8, -28 - 6 * j, 22, -32 - 6 * j)
        stroke(ctx, dark, 1.5, 0.45)
    _veil(ctx, MN_SARI, hexc("#6E2A1A"), hexc("#D8D4D0"), hexc("#7E7874"), sindoor=False, bindi=False)
    for k in range(4):                                       # loose grey strands
        ctx.move_to(-44 + 4 * k, -34)
        ctx.curve_to(-54 + 3 * k, -8, -40 + 3 * k, 12, -50 + 5 * k, 40 + 4 * math.sin(t * 2 + k))
        stroke(ctx, hexc("#D8D4D0"), 1.5, 0.8)
    ctx.new_sub_path()
    ctx.arc(9, 17, 5.5, 0, math.tau)
    stroke(ctx, GOLD, 1.8)


def head_kaikeyi(ctx, t):
    """Kaikeyi: black hair, violet pallu, a queen's crown and long jhumkas."""
    _veil(ctx, KK_SARI, GOLD, hexc("#43343A"), hexc("#120C10"))
    for d in (-1, 1):
        circle(ctx, d * 48, 22, 4.6, GOLD_L)
        form(ctx, [(d * 48, 24), (d * 58, 42), (d * 48, 48), (d * 38, 42)], GOLD_L, GOLD_D, (0, 22), (0, 48), k=0.12, w=1)
    ctx.save()
    ctx.translate(0, -30)
    ctx.scale(0.86, 0.8)
    ctx.translate(0, 18)
    m.mukut(ctx, h=104, stone="#D8285A")
    ctx.restore()


def head_dasharath(ctx, t):
    m.white_beard(ctx)
    m.mukut(ctx, h=112, stone="#D8323E")
    line(ctx, [(0, -40), (0, -22)], hexc("#D8541E"), 4)


def head_bharat(ctx, t):
    """Bharat: blue like Ram, clean face, long black hair, a leaf-green band instead of a crown."""
    hi, lo = hexc("#2A2430"), hexc("#08060C")
    for d in (-1, 1):
        form(ctx, [(d * 32, -46), (d * 55, -28), (d * 59, 8), (d * 68, 50), (d * 58, 84), (d * 44, 74), (d * 43, 20)], hi, lo, (-60, -40), (60, 84), w=1)
        circle(ctx, d * 49, 22, 5.4, GOLD_L)
    form(ctx, [(-48, -8), (-55, -38), (-44, -72), (0, -92), (44, -72), (55, -38), (48, -8), (36, -38), (0, -52), (-36, -38)], hi, lo, (-44, -90), (44, -10), k=0.16, w=1)
    circle(ctx, 0, -104, 21, lo)
    circle(ctx, -4, -108, 14, hi)
    form(ctx, [(-54, -46), (0, -62), (54, -46), (53, -32), (0, -48), (-53, -32)], hexc("#B8E888"), hexc("#3E7A34"), (0, -62), (0, -32), k=0.1, w=1.1)
    for d in (-1, 1):
        line(ctx, [(d * 6, -44), (d * 4, -22)], hexc("#FFE08A"), 3)
    line(ctx, [(0, -42), (0, -22)], hexc("#D8321E"), 3)


p.CAST.update({"manthara_v3": (MN_SKIN, MN_SARI, MN_BLOUSE), "kaikeyi_v3": (KK_SKIN, KK_SARI, KK_BLOUSE),
               "dasharath_v3": (DS_SKIN, p.SARI, p.BLOUSE), "bharat_v3": (BH_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"manthara_v3": head_manthara, "kaikeyi_v3": head_kaikeyi, "dasharath_v3": head_dasharath, "bharat_v3": head_bharat})
p.WOMEN.update({"manthara_v3", "kaikeyi_v3"})

LEAN, SQUASH = -0.16, 0.90                                   # how far Manthara bends forward, how much shorter that makes her
STICK = ((-126, -566), (-66, -470), (150, -560), (196, -470))
CLASP = ((-132, -566), (-22, -540), (132, -566), (22, -540))
COMB = ((-128, -566), (-70, -470), (156, -690), (128, -838))
TAKE = ((-126, -560), (-40, -520), (140, -590), (216, -600))
WHISPER = ((-126, -566), (-70, -480), (140, -640), (118, -770))
SCALES = ((-160, -590), (-236, -640), (160, -590), (236, -640))         # both palms up and out
REST = ((-118, -566), (-96, -462), (118, -566), (96, -462))
GIVE = ((-126, -566), (-60, -500), (150, -600), (236, -610))
LAP = ((-134, -560), (-58, -424), (134, -560), (58, -424))


def m_at(x, s, j, flip=False, feet=FG):
    """Screen position of a point of Manthara's rig (she is sheared and squashed)."""
    return x + (-1 if flip else 1) * s * (j[0] + LEAN * SQUASH * j[1]), feet + s * SQUASH * j[1]


def manthara(ctx, x, s, t, mood="firm", joints=CLASP, kinds=("relaxed", "relaxed"), flip=False, feet=FG, stick=False, front=None, lean=LEAN, **kw):
    """She bends to screen right (flip: left); a hump under the pallu, and a gnarled stick in the forward hand."""
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(-s if flip else s, s)
    ctx.transform(cairo.Matrix(1, 0, lean, 1, 0, 0))
    ctx.scale(1, SQUASH)
    form(ctx, [(-30, -790), (-86, -800), (-138, -752), (-150, -670), (-124, -580), (-70, -520), (0, -540), (20, -700)], mix(MN_SARI[1], MN_SARI[0], 0.45), MN_SARI[2],
         (-140, -790), (0, -540), k=0.16, w=2,
         inside=lambda: [(ctx.move_to(-20 - 6 * k, -800), ctx.curve_to(-96 - 6 * k, -770 + 20 * k, -120, -660 + 22 * k, -60, -540 + 6 * k), stroke(ctx, MN_SARI[2], 4, 0.4)) for k in range(5)])
    p.maa(ctx, 0, 0, 1.0, t, pose="stand", who="manthara_v3", mood=mood, joints=joints, kinds=kinds, front=front, **kw)
    ctx.restore()
    if stick:
        hx, hy = m_at(x, s, joints[3], flip, feet)
        d = -1 if flip else 1
        pts = [(hx + d * 6 * s, hy - 70 * s), (hx + d * 14 * s, hy + 60 * s), (hx + d * 4 * s, hy + 220 * s), (hx + d * 16 * s, feet + 6 * s)]
        for w, c in ((19, hexc("#2E1608")), (13, hexc("#7A4A22")), (4, hexc("#C08A4E"))):
            ctx.move_to(*pts[0])
            ctx.curve_to(*pts[1], *pts[2], *pts[3])
            stroke(ctx, c, w * s)
        circle(ctx, pts[0][0], pts[0][1], 17 * s, hexc("#2E1608"))
        circle(ctx, pts[0][0] - 2 * s, pts[0][1] - 3 * s, 13 * s, hexc("#8A5A2C"))
        m.hand(ctx, hx - d * 8 * s, hy + 22 * s, 0.25 * d, MN_SKIN, "fist", 0.95 * s, d)


def kaikeyi(ctx, x, s, t, mood="smile", joints=REST, kinds=("relaxed", "relaxed"), flip=False, sit=False, feet=FG, front=None, **kw):
    p.maa(ctx, x, feet + (m.SIT * s if sit else 0), s, t, pose="stand", who="kaikeyi_v3", mood=mood, joints=joints, kinds=kinds, flip=flip, sit=sit, front=front, **kw)


def dasharath(ctx, x, s, t, mood="hollow", feet=FG, down=False, joints=None, **kw):
    purush(ctx, x, feet, s, t, "dasharath_v3", mood=mood, robe=DS_ROBE, border=hexc("#8A1638"), joints=joints, down=down, **kw)


def bharat(ctx, x, s, t, mood="sad", feet=FG, down=False, joints=None, kinds=("relaxed", "relaxed"), **kw):
    purush(ctx, x, feet, s, t, "bharat_v3", mood=mood, robe=BH_ROBE, border=GOLD_L, joints=joints, kinds=kinds, down=down, **kw)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 350 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 60))


def fill(ctx, col):
    ctx.set_source_rgb(*hexc(col))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


def dim(ctx, a, col=(0.02, 0.02, 0.05)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ props
def gehna(ctx, x, y, s, red=0.0):
    """A queen's necklace hanging from a hand at (x, y); red turns its gold to blood-red."""
    a, b, c = (mix(k, r, red) for k, r in ((GOLD_L, hexc("#FF8A6A")), (GOLD, hexc("#D8242E")), (GOLD_D, hexc("#5A0410"))))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.translate(0, 74)
    for r, w in ((74, 12), (52, 8)):                          # both strands gather in the hand that holds it
        for d in (-1, 1):
            for ww, cc in ((w + 4, c), (w, b)):
                ctx.move_to(d * r, 2)
                ctx.curve_to(d * r, -34, d * r * 0.5, -58, 0, -74)
                stroke(ctx, cc, ww)
        ctx.save()
        ctx.scale(1, 1.35)
        ctx.new_sub_path()
        ctx.arc(0, 0, r, 0.0, math.pi)
        ctx.restore()
        stroke(ctx, c, w + 4)
        ctx.save()
        ctx.scale(1, 1.35)
        ctx.new_sub_path()
        ctx.arc(0, 0, r, 0.0, math.pi)
        ctx.restore()
        stroke(ctx, b, w)
    for k in range(9):
        an = math.pi * (k + 0.5) / 9
        px, py = 74 * math.cos(an), 100 * math.sin(an)
        circle(ctx, px, py, 11, c)
        circle(ctx, px - 1, py - 1, 8.5, a)
    form(ctx, [(0, 84), (32, 110), (20, 146), (0, 164), (-20, 146), (-32, 110)], a, c, (0, 84), (0, 164), k=0.14, w=1.8)
    gem(ctx, 0, 122, 16, mix(hexc("#2EA86A"), hexc("#FF2A2A"), red))
    ctx.restore()


def pedh(ctx, x, y, s, col, lean=0.0):
    """A forest tree as flat dark paper: trunk, two boughs, three crowns."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(lean)
    form(ctx, [(-40, 0), (-22, -300), (-30, -640), (30, -640), (24, -300), (46, 0)], col, mix(col, (0, 0, 0), 0.4), (-40, 0), (46, 0), k=0.08, w=0)
    line(ctx, [(0, -430), (-130, -580)], col, 24)
    line(ctx, [(0, -360), (140, -520)], col, 22)
    for cx, cy, r, li in ((-150, -640, 112, 0.0), (160, -600, 104, 0.0), (0, -760, 160, 0.0), (-70, -700, 110, 0.05), (90, -710, 104, 0.05), (-20, -830, 92, 0.09)):
        for k in range(13):                                  # leafy, scalloped edge
            an = k * math.tau / 13 + cx
            circle(ctx, cx + r * 0.9 * math.cos(an), cy + r * 0.9 * math.sin(an), r * 0.27, mix(col, (1, 1, 1), li))
        circle(ctx, cx, cy, r * 0.94, mix(col, (1, 1, 1), li))
    ctx.restore()


def paduka(ctx, x, y, s):
    """Ram's wooden sandals, side by side, seen from a little above."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        form(ctx, [(d * 12, 40), (d * 8, -10), (d * 14, -62), (d * 40, -80), (d * 64, -58), (d * 62, -8), (d * 58, 40), (d * 36, 54)], hexc("#E8A85A"), hexc("#7A3E12"),
             (d * 10, -80), (d * 60, 50), k=0.15, w=2.2)
        line(ctx, [(d * 36, -54), (d * 36, -34)], hexc("#5A2A0A"), 9)
        circle(ctx, d * 36, -58, 11, GOLD_D)
        circle(ctx, d * 35, -60, 8, GOLD_L)
        ctx.new_sub_path()
        ctx.arc(d * 36, 14, 13, 0, math.tau)
        stroke(ctx, hexc("#8A4A1A"), 3, 0.7)
    ctx.restore()


def surya_asan(ctx, x, y, s):
    """The Ayodhya throne: a tall gold back with a lotus, a sun rising behind it. Footed at (x, y); seat top at -300."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(24):
        an = k * math.tau / 24
        r = 300 if k % 2 else 262
        form(ctx, [(190 * math.cos(an - 0.09), -720 + 190 * math.sin(an - 0.09)), (r * math.cos(an), -720 + r * math.sin(an)), (190 * math.cos(an + 0.09), -720 + 190 * math.sin(an + 0.09))],
             GOLD_L, hexc("#D87A1E"), (0, -1000), (0, -440), k=0.02, w=1)
    circle(ctx, 0, -720, 204, GOLD_D)
    circle(ctx, 0, -720, 192, hexc("#FFD45A"))
    back = [(-168, -280), (-176, -640), (-150, -780), (-84, -860), (0, -900), (84, -860), (150, -780), (176, -640), (168, -280)]
    form(ctx, back, GOLD_L, GOLD_D, (-170, -900), (170, -280), k=0.12, w=2.2)     # tall lotus-petal back
    form(ctx, [(x * 0.80, -280 + (y + 280) * 0.91) for x, y in back], hexc("#E8604A"), hexc("#8A1A2A"), (-140, -850), (140, -280), k=0.12, w=1.6)
    for k in range(5):                                        # lotus on the back
        an = -math.pi / 2 + (k - 2) * 0.55
        form(ctx, [(0, -620), (46 * math.cos(an - 0.4), -620 + 46 * math.sin(an - 0.4)), (96 * math.cos(an), -620 + 96 * math.sin(an)), (46 * math.cos(an + 0.4), -620 + 46 * math.sin(an + 0.4))],
             GOLD_L, GOLD, (0, -720), (0, -610), k=0.14, w=1.2)
    for d in (-1, 1):                                         # curled arms on carved posts
        form(ctx, [(d * 176, -430), (d * 236, -440), (d * 262, -410), (d * 250, -376), (d * 222, -380), (d * 224, -230), (d * 178, -230)], GOLD_L, GOLD_D, (d * 176, -440), (d * 262, -230), k=0.14, w=1.8)
    form(ctx, [(-226, -300), (226, -300), (240, -236), (-240, -236)], hexc("#F07A5A"), hexc("#9A2430"), (0, -300), (0, -236), k=0.1, w=1.8)
    form(ctx, [(-236, -236), (236, -236), (206, -150), (226, -70), (-226, -70), (-206, -150)], hexc("#FFFFFF"), hexc("#C8B0A8"), (0, -236), (0, -70), k=0.08, w=1.8)
    for k in range(9):
        form(ctx, [(-196 + 49 * k - 20, -86), (-196 + 49 * k, -140), (-196 + 49 * k + 20, -86)], GOLD_L, GOLD_D, (0, -140), (0, -86), k=0.12, w=1)
    for k in range(2):
        form(ctx, [(-280 - 60 * k, -70 + 36 * k), (280 + 60 * k, -70 + 36 * k), (290 + 60 * k, -32 + 36 * k), (-290 - 60 * k, -32 + 36 * k)], hexc("#FFF4EC"), hexc("#C89A8A"),
             (0, -70 + 36 * k), (0, -32 + 36 * k), k=0.01, w=1.4)
    ctx.restore()


def zehar(ctx, x, y, s, t):
    """A dark bowl, green poison and slow green smoke."""
    glow(ctx, x, y - 40 * s, 230 * s, hexc("#5ADE4A"), 0.55)
    for k in range(6):
        q = (t * 0.35 + k / 6) % 1
        circle(ctx, x + (26 * math.sin(q * 7 + k * 2)) * s, y - (50 + 230 * q) * s, (14 + 30 * q) * s, hexc("#8AE86A"), 0.42 * (1 - q))
    form(ctx, [(x - 82 * s, y - 34 * s), (x - 58 * s, y + 34 * s), (x, y + 52 * s), (x + 58 * s, y + 34 * s), (x + 82 * s, y - 34 * s)], hexc("#6A6478"), hexc("#16121E"),
         (x - 80 * s, 0), (x + 80 * s, 0), k=0.13, w=2)
    ctx.save()
    ctx.translate(x, y - 34 * s)
    ctx.scale(1, 0.26)
    circle(ctx, 0, 0, 84 * s, hexc("#2A2434"))
    circle(ctx, 0, 0, 72 * s, hexc("#3EA82E"))
    circle(ctx, -14 * s, -14 * s, 42 * s, hexc("#8AE85A"))
    ctx.restore()
    for k in range(3):
        circle(ctx, x + (-34 + 32 * k) * s, y - 36 * s - 4 * s * abs(math.sin(t * 3 + k)), 6 * s, hexc("#D0FFA8"))


# ============================================================ paper worlds
WINDOWS = ((130, 640), (950, 640), (130, 1010), (950, 1010))


def gali(ctx, tq, lit=0.0):
    """A narrow lane at dusk: plum sky, terracotta houses, a gossiping head in each window."""
    pc.paper_sky(ctx, ("#3A2A5A", "#7A3E6E", "#D8706A", "#FFB87A"), seed=401, top=110, span=900)
    glow(ctx, 540, 1000, 420, hexc("#FFD08A"), 0.7)
    for d, seed in ((-1, 402), (1, 403)):
        def ghar(d=d):
            x0, x1, x2 = 540 + d * 900, 540 + d * 270, 540 + d * 210
            form(ctx, [(x0, 420), (x1, 500), (x2, 560), (x2, 1420), (x1, 1480), (x0, 1560)], hexc("#C86A48"), hexc("#6A2A2A"), (x0, 0), (x2, 0), k=0.01, w=2)
            for k in range(6):
                line(ctx, [(x0, 560 + 180 * k), (x2, 600 + 165 * k)], hexc("#8A3E30"), 5, 0.6)
        pc.cutout(ctx, ghar, edge=4)
    for k, (x, y) in enumerate(WINDOWS):
        form(ctx, [(x - 96, y + 130), (x - 96, y - 40), (x - 60, y - 112), (x, y - 140), (x + 60, y - 112), (x + 96, y - 40), (x + 96, y + 130)], hexc("#FFE2A0"), hexc("#F0A04A"),
             (x, y - 140), (x, y + 130), k=0.10, w=0)
        hop = 7 * math.sin(tq * (5 if lit else 1.5) + k * 1.9) * (0.4 + lit)
        col = hexc("#2A1430")
        d = 1 if x < 540 else -1
        form(ctx, [(x - 66, y + 128), (x - 52, y + 62), (x + 52, y + 62), (x + 66, y + 128)], col, col, (0, 0), (1, 1), k=0.12, w=0)
        circle(ctx, x + d * 8, y + 16 + hop, 44, col)
        form(ctx, [(x + d * 46, y + 2 + hop), (x + d * 68, y + 18 + hop), (x + d * 46, y + 26 + hop)], col, col, (0, 0), (1, 1), k=0.05, w=0)       # nose: they all face her
        if k % 2:
            circle(ctx, x - d * 30, y - 22 + hop, 22, col)
        else:
            form(ctx, [(x - 50, y + 6 + hop), (x - 40, y - 42 + hop), (x + 6, y - 60 + hop), (x + 48, y - 34 + hop), (x + 50, y - 4 + hop)], col, col, (0, 0), (1, 1), k=0.15, w=0)
        ctx.rectangle(x - 112, y + 126, 224, 24)
        rgba(ctx, hexc("#5A2424"))
        ctx.fill()
    pc.torn_layer(ctx, 1440, "#8A5A5E", seed=404, amp=6, jag=4, shadow=0.4)
    r = random.Random(405)
    for k in range(26):
        x, y = r.uniform(-40, 1120), r.uniform(1500, 1890)
        form(ctx, [(x - 52, y), (x - 30, y - 16), (x + 34, y - 14), (x + 54, y + 2), (x + 20, y + 14), (x - 34, y + 12)], hexc("#A87274"), hexc("#6A4248"), (x, y - 16), (x, y + 14), k=0.15, w=0)


def shringar(ctx, tq, world=0.0):
    """The queen's dressing room: deep teal walls, rose curtains, one great round mirror that shines like a world."""
    fill(ctx, "#0E4A52")
    for i in range(7):
        for j in range(9):
            x, y = 90 * (i * 2 + (j % 2)) - 20, 130 + 150 * j
            form(ctx, [(x, y - 34), (x + 20, y), (x, y + 34), (x - 20, y)], hexc("#1E6E74"), hexc("#13585F"), (x, y - 34), (x, y + 34), k=0.1, w=0)
    glow(ctx, 480, 900, 620, hexc("#FFD9A0"), 0.45 + 0.35 * world)
    if world > 0:
        pc.rays(ctx, 480, 900, 28, 1400, "#FFE9B0", "#1E8088", rot=tq * 0.1, a=0.30 * world)

    def darpan():
        circle(ctx, 480, 900, 400, GOLD_D)
        circle(ctx, 480, 900, 388, GOLD_L)
        circle(ctx, 480, 900, 352, GOLD_D)
        for k in range(28):
            an = k * math.tau / 28
            gem(ctx, 480 + 370 * math.cos(an), 900 + 370 * math.sin(an), 11, hexc(("#D8285A", "#2E9E8A")[k % 2]))
        circle(ctx, 480, 900, 344, mix(hexc("#A8DCE0"), hexc("#FFE8B8"), world))
        for k in range(3):
            line(ctx, [(250 + 60 * k, 1010 - 40 * k), (420 + 60 * k, 700 - 20 * k)], (1, 1, 1), 16 - 4 * k, 0.35)
    pc.cutout(ctx, darpan, edge=5)
    for d in (-1, 1):                                         # curtains
        x = 540 + d * 560
        form(ctx, [(x - 150, -100), (x + 150, -100), (x + 130, 700), (x - d * 60, 1050 + 10 * math.sin(tq * 1.4)), (x + d * 60, 1460), (x - 150 if d < 0 else x + 150, 1460)],
             hexc("#F07A98"), hexc("#7A1A42"), (x - 150, 0), (x + 150, 0), k=0.08, w=2)
    pc.torn_layer(ctx, 1430, "#D8A878", seed=411, amp=5, jag=3, shadow=0.4)
    pc.torn_layer(ctx, 1640, "#B8804E", seed=412, amp=7, jag=4, shadow=0.25)


def ayodhya(ctx, tq):
    """Ayodhya in festival colours: sky blue, white towers with saffron flags, strings of bunting."""
    pc.paper_sky(ctx, ("#3E9ADE", "#7AC4EE", "#C4E8F0", "#FFF2C8"), seed=421, top=110, span=840)
    for x, w, h in ((80, 190, 560), (300, 150, 380), (790, 150, 400), (1010, 200, 600)):
        def burj(x=x, w=w, h=h):
            form(ctx, [(x - w / 2, 1330), (x - w * 0.42, 1330 - h), (x + w * 0.42, 1330 - h), (x + w / 2, 1330)], hexc("#FFFFFF"), hexc("#B0BCDC"), (x - w / 2, 0), (x + w / 2, 0), k=0.01, w=1.5)
            form(ctx, [(x - w * 0.5, 1330 - h), (x - w * 0.36, 1330 - h - 70), (x, 1330 - h - 150), (x + w * 0.36, 1330 - h - 70), (x + w * 0.5, 1330 - h)], GOLD_L, hexc("#C8741A"),
                 (x - w / 2, 0), (x + w / 2, 0), k=0.16, w=1.5)
            for k in range(2):
                yy = 1330 - h + 80 + 160 * k
                form(ctx, [(x - 22, yy + 70), (x - 22, yy + 14), (x, yy - 14), (x + 22, yy + 14), (x + 22, yy + 70)], hexc("#3E5A9A"), hexc("#1E2E5E"), (x, yy), (x, yy + 70), k=0.08, w=1)
        pc.cutout(ctx, burj, edge=4)
        top, wv = 1330 - h - 150, 12 * math.sin(tq * 4 + x)
        line(ctx, [(x, top + 6), (x, top - 120)], hexc("#7A4A1E"), 7)
        form(ctx, [(x, top - 120), (x + 60, top - 108 + wv), (x + 116, top - 84 - wv), (x + 56, top - 66 + wv), (x, top - 56)], hexc("#FF9A2E"), hexc("#D8481A"), (x, 0), (x + 116, 0), k=0.12, w=1.4)
    for row, (y, sag) in enumerate(((560, 80), (690, 110))):
        for k in range(15):
            u = k / 14
            x, yy = -20 + 1120 * u, y + sag * math.sin(math.pi * u) + 4 * math.sin(tq * 3 + k)
            form(ctx, [(x - 30, yy), (x + 30, yy), (x, yy + 58)], hexc(("#E8384A", "#FFC83A", "#2EA86A")[(k + row) % 3]), hexc(("#A81A2E", "#D8902A", "#1A7A4A")[(k + row) % 3]), (x, yy), (x, yy + 58), k=0.02, w=1)
    pc.torn_layer(ctx, 1320, "#F0C47A", seed=422, amp=8, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1590, "#D89A54", seed=423, amp=8, jag=4, shadow=0.3)


def deewar(ctx, tq, red):
    """A bare wall with one square of lamplight, where the fear plays like a shadow show."""
    fill(ctx, "#1C1420")
    ctx.save()
    form(ctx, [(330, 330), (1130, 250), (1130, 1420), (330, 1360)], mix(hexc("#F0B45A"), hexc("#E8442E"), red), mix(hexc("#A8622A"), hexc("#6A0C18"), red), (700, 400), (700, 1420), k=0.02, w=0)
    ctx.restore()
    r = random.Random(431)
    for k in range(9):
        x, y = r.uniform(340, 1060), r.uniform(560, 1300)
        line(ctx, [(x, y), (x + 40, y + 22), (x + 66, y + 10)], hexc("#5A1A14"), 3, 0.45)
    pc.torn_layer(ctx, 1400, "#2E1C26", seed=432, amp=6, jag=4, shadow=0.45)


def kop_bhavan(ctx, tq, lit=0.0):
    """The chamber of anger: blue-black, drapes torn down, a barred moon, jewels thrown over the floor."""
    pc.paper_sky(ctx, ("#0A0E22", "#121A3A", "#1C2850", "#26366A"), seed=441, top=140, span=1000)
    form(ctx, [(380, 420), (700, 420), (700, 900), (380, 900)], hexc("#A8BCE8"), hexc("#5A74B0"), (380, 420), (700, 900), k=0.02, w=0)
    pc.disc(ctx, 590, 570, 66, "#F4F2E6")
    for k in range(5):
        line(ctx, [(380 + 80 * k, 410), (380 + 80 * k, 910)], hexc("#0E142C"), 20)
    for y in (410, 660, 906):
        line(ctx, [(366, y), (714, y)], hexc("#0E142C"), 20)
    for d in (-1, 1):
        x = 540 + d * 470
        form(ctx, [(x - 110, -60), (x + 120, -60), (x + 60 * d, 620), (x + 100, 1100), (x - 30, 1440), (x - 90, 1000)], hexc("#46307A"), hexc("#160C30"), (x - 110, 0), (x + 120, 0), k=0.1, w=1.6)
    glow(ctx, 540, 900, 620, GOLD_A, 0.35 * lit)
    pc.torn_layer(ctx, 1430, "#1A2044", seed=442, amp=6, jag=4, shadow=0.45)
    r = random.Random(443)
    for k in range(20):
        x, y = r.uniform(0, 1080), r.uniform(1560, 1880)
        circle(ctx, x, y, 11, GOLD_D)
        circle(ctx, x - 1, y - 2, 8, GOLD_L if k % 3 else hexc("#E84A6A"))


def jungle(ctx, tq, u):
    """A deep green forest with a pale path into the light."""
    pc.paper_sky(ctx, ("#0E3A36", "#1E6A54", "#6AAE6A", "#E8F0A0"), seed=451, top=130, span=880)
    glow(ctx, 540, 1010, 420, hexc("#FFF6B8"), 0.9)
    for k, (x, s) in enumerate(((180, 0.72), (400, 0.56), (700, 0.58), (920, 0.74))):
        pedh(ctx, x, 1170, s, hexc("#2E7A58"), 0.03 * math.sin(tq * 0.8 + k))
    pc.torn_layer(ctx, 1150, "#1E5A40", seed=452, amp=16, jag=5, shadow=0.3)
    form(ctx, [(500, 1150), (580, 1150), (690, 1400), (620, 1640), (900, 2000), (140, 2000), (420, 1640), (380, 1400)], hexc("#F0E4A0"), hexc("#A89A5A"), (540, 1150), (540, 2000), k=0.12, w=0)


def jungle_front(ctx, tq):
    for x, s, ln in ((-150, 1.7, 0.02), (1230, 1.75, -0.02)):
        pc.cutout(ctx, lambda x=x, s=s, ln=ln: pedh(ctx, x, 1900, s, hexc("#0A2A26"), ln + 0.008 * math.sin(tq)), edge=4)


def mahal_raat(ctx, tq, lit):
    """Dasharath's room: maroon dark, held up by one lamp."""
    fill(ctx, "#1E0A16")
    for k in range(5):
        x = 60 + 240 * k
        form(ctx, [(x - 84, 1420), (x - 84, 620), (x, 480), (x + 84, 620), (x + 84, 1420)], mix(hexc("#2A1020"), hexc("#7A2E3A"), lit), mix(hexc("#160812"), hexc("#3A1422"), lit), (x, 480), (x, 1420), k=0.08, w=0)
    glow(ctx, 790, 1180, 700, hexc("#FF9A3A"), 0.65 * lit)
    glow(ctx, 540, 500, 700, hexc("#5A7AC8"), 0.30 * (1 - lit))
    pc.torn_layer(ctx, 1420, mix(hexc("#1A0E1E"), hexc("#5A2A2A"), lit), seed=461, amp=6, jag=4, shadow=0.4)


def rajsabha(ctx, tq, warm=0.0):
    """Ayodhya's court: pale peach stone, tall windows of morning, a long blue carpet to the throne."""
    fill(ctx, "#F4D8BC")
    pc.rays(ctx, 540, 860, 26, 1700, "#FFF4D0", "#F0C8A8", rot=tq * 0.06, a=0.35 + 0.5 * warm)
    for d in (-1, 1):
        for k, off in enumerate((250, 430)):
            x = 540 + d * off
            def khamba(x=x):
                form(ctx, [(x - 34, 240), (x + 34, 240), (x + 28, 1380), (x - 28, 1380)], hexc("#FFFFFF"), hexc("#D0A890"), (x - 34, 0), (x + 34, 0), k=0.01, w=1.5)
                for y in (240, 1330):
                    form(ctx, [(x - 54, y), (x + 54, y), (x + 40, y + 52), (x - 40, y + 52)], GOLD_L, GOLD_D, (x, y), (x, y + 52), k=0.04, w=1.4)
            pc.cutout(ctx, khamba, edge=3)
    pc.torn_layer(ctx, 1380, "#D8A088", seed=471, amp=5, jag=3, shadow=0.35)
    form(ctx, [(380, 1380), (700, 1380), (960, 2000), (120, 2000)], hexc("#4A80D0"), hexc("#1E3A80"), (540, 1380), (540, 2000), k=0.01, w=2)
    for d in (-1, 1):
        line(ctx, [(540 + d * 146, 1384), (540 + d * 390, 2000)], GOLD_L, 9)


def do_rang(ctx, tq, ya):
    """Two halves of torn paper: warm saffron on the left, poison green on the right."""
    fill(ctx, "#6A2A14")
    pc.rays(ctx, 250, 960, 22, 1500, "#D8702A", "#8A3A16", rot=tq * 0.08, a=0.8)
    ctx.save()
    r = random.Random(481)
    pts = [(540 + r.uniform(-22, 22), -300 + 60 * k) for k in range(45)]
    for off, clip in ((-9, False), (0, True)):
        ctx.move_to(W + 600, -300)
        for x, y in pts:
            ctx.line_to(x + off, y)
        ctx.line_to(W + 600, 2400)
        ctx.close_path()
        if clip:
            ctx.clip()
        else:
            ctx.set_source_rgb(*pc._rgb("#F6EEDC"))
            ctx.fill()
    fill(ctx, "#0C2A1E")
    pc.rays(ctx, 830, 960, 22, 1500, "#1E6A3A", "#0A2A1C", rot=-tq * 0.08, a=0.35 + 0.6 * ya)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: she is already there, bent on her stick in the lane; TAANE: her own name comes at her from every window."""

    def beats(self, d):
        return {"n": self.cue("NAAM", d * 0.28), "a": self.cue("TAANE", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        gap = max(0.16, (d - b["n"] - 0.8) / 5)
        return [(0.0, "boom"), (0.40, "thud")] + [(b["n"] + gap * k, "pop") for k in range(5)] + [(b["a"] + 0.05, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["n"]
        near = _ease((tq - b["a"]) / 0.6)
        gap = max(0.16, (d - b["n"] - 0.8) / 5)
        x, s = 470, 1.24
        hx, hy = m_at(x, s, (0, -800))
        ctx.save()
        pc.cam(ctx, lerp(540, hx, near), lerp(1100, hy, near), lerp(1.0, 1.08, clamp(tq / 2)) + 0.42 * near, k=near, ay=1010)
        gali(ctx, tq, lit=1.0 if u > 0 else 0.0)
        dim(ctx, 0.28 * near, (0.10, 0.02, 0.12))
        look = (0, 0.7) if near < 0.9 else (0, -0.1)
        piece(ctx, lambda: manthara(ctx, x, s, tq, mood="sad" if near < 0.9 else "firm", joints=STICK, kinds=("relaxed", "fist"), stick=True, look=look), x, tq, s=s, wide=1.1, seed=1)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 320, ["MAIN", "MANTHARA", "HOON"], t + 0.3, red=("MANTHARA",), size=102, seed=71)
        else:
            pc.label(ctx, 540, 320, ["MERA", "NAAM", "=", "TAANA"], t - b["n"] + 0.1, red=("TAANA",), size=104, seed=72)
            for k, (lx, ly, sz, rot, bg) in enumerate(((190, 640, 62, -0.16, "#FFFFFF"), (850, 610, 70, 0.13, "#FFE2EC"), (222, 1240, 72, 0.12, "#E0F0FF"),
                                                      (900, 1190, 60, -0.12, "#FFFFFF"), (850, 1450, 78, 0.07, "#FFF2D0"))):
                j = 5 * math.sin(tq * 8 + k)
                pc.label(ctx, lx + j, ly, ["MANTHARA!"], u - gap * k, size=sz, bg=bg, rot=rot, seed=73 + k, red=("MANTHARA!",) if k in (1, 4) else ())
        pc.grain(ctx)


class Dasi(Cued):
    """Manthara at the queen's hair; DUNIYA: the mirror behind Kaikeyi lights up like a sun and everything else dims."""

    def beats(self, d):
        return {"w": self.cue("DUNIYA", d * 0.32), "k": self.cue("KAIKEYI", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["w"], "shimmer"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        w = _ease((tq - b["w"]) / 0.7)
        ctx.save()
        pc.cam(ctx, 540, 1030, lerp(1.04, 1.16, clamp(tq / d)), k=0.1)
        shringar(ctx, tq, w)
        s = 1.18
        piece(ctx, lambda: kaikeyi(ctx, 470, s, tq, mood="smile", joints=LAP, sit=True, feet=1480), 470, tq, s=s, feet=1520, seed=2)
        mx, ms = 850, 1.0
        J = tuple(COMB[:3]) + ((COMB[3][0] + 6 * math.sin(tq * 4), COMB[3][1] + 14 * math.sin(tq * 4)),)
        piece(ctx, lambda: manthara(ctx, mx, ms, tq, mood="hope" if w < 1 else "bhav", joints=J, kinds=("relaxed", "fist"), flip=True, feet=1700, look=(0.7, 0)), mx, tq, s=ms, wide=1.15, feet=1700, seed=1)
        cx, cy = m_at(mx, ms, J[3], True, 1700)

        def kanghi():                                         # the ivory comb
            form(ctx, [(cx - 52, cy - 44), (cx + 34, cy - 60), (cx + 38, cy - 34), (cx - 48, cy - 18)], hexc("#FFF6E0"), hexc("#C8A878"), (cx, cy - 60), (cx, cy - 18), k=0.06, w=1.5)
            for k in range(8):
                line(ctx, [(cx - 44 + 10 * k, cy - 20 - 2 * k), (cx - 41 + 10 * k, cy + 6 - 2 * k)], hexc("#E8D4AC"), 4)
        pc.cutout(ctx, kanghi, edge=3)
        ctx.restore()
        pc.bits(ctx, tq, n=int(18 * w), seed=80, cols=("#FFD9E4", "#FFE9B0", "#F07A98"), fall=70, drift=40)
        if tq < b["w"]:
            pc.label(ctx, 540, 320, ["MAIN", "DAASI", "THI"], t - 0.02, red=("DAASI",), size=122, seed=81)
        elif tq < b["k"]:
            pc.label(ctx, 540, 320, ["MERI", "POORI", "DUNIYA"], t - b["w"], red=("DUNIYA",), size=112, seed=82)
        else:
            pc.label(ctx, 540, 320, ["RANI", "KAIKEYI"], t - b["k"], red=("KAIKEYI",), size=136, bg="#FFF2D0", seed=83)
        pc.tear_in(ctx, t, col="#8A5A5E")
        pc.grain(ctx)


class Khabar(Cued):
    """Ram before the rising sun over the flags; RANI: Kaikeyi puts a jewel in the old woman's hands."""

    def beats(self, d):
        return {"r": self.cue("RANI", d * 0.48), "g": self.cue("GEHNA", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["r"], "whoosh"), (b["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["r"]:
            pc.cam(ctx, 540, 1050, lerp(1.0, 1.12, clamp(tq / b["r"])), k=0.1)
            ayodhya(ctx, tq)
            glow(ctx, 540, 860, 460, GOLD_A, 0.7)
            pc.rays(ctx, 540, 860, 28, 560, "#FFE07A", "#FFF6D0", rot=tq * 0.25, a=0.55)
            pc.disc(ctx, 540, 860, 250, "#FFC94A")
            pc.disc(ctx, 540, 860, 205, "#FFF0B4")
            s = 1.12
            piece(ctx, lambda: shriram(ctx, 540, FG + 60, s, tq, mood="smile", joints=((-126, -570), (-110, -464), (136, -590), (96, -700)), kinds=("relaxed", "open"), bow=True), 540, tq, s=s, wide=1.05, feet=FG + 60, seed=3)
            ctx.restore()
            pc.bits(ctx, tq, n=30, seed=84, cols=("#FF9A2E", "#FFD24A", "#E8384A"), fall=130, drift=40)
            pc.label(ctx, 540, 320, ["RAM", "KA", "RAAJTILAK"], t - 0.02, red=("RAAJTILAK",), size=112, seed=85)
        else:
            u = tq - b["r"]
            g = _ease((tq - b["g"] + 0.15) / 0.5)
            pc.cam(ctx, 560, 1010, lerp(1.14, 1.26, clamp(u / 2)), k=0.2)
            ayodhya(ctx, tq)
            dim(ctx, 0.14, (0.3, 0.05, 0.2))
            s, ms = 1.12, 1.06
            piece(ctx, lambda: kaikeyi(ctx, 310, s, tq, mood="smile", joints=GIVE, kinds=("relaxed", "open"), feet=FG + 40, look=(0.7, 0)), 310, tq, s=s, wide=1.15, feet=FG + 40, seed=2)
            piece(ctx, lambda: manthara(ctx, 830, ms, tq, mood="shock" if g < 1 else "hope", joints=TAKE, kinds=("relaxed", "open"), flip=True, feet=FG + 40, look=(0.7, 0)), 830, tq, s=ms, wide=1.15, feet=FG + 40, seed=1)
            x0, y0 = 310 + 236 * s, FG + 40 - 640 * s
            x1, y1 = m_at(830, ms, TAKE[3], True, FG + 40)
            jx, jy = lerp(x0, x1 + 6, g), lerp(y0, y1 + 4, g)
            glow(ctx, jx, jy + 70, 220, GOLD_A, 0.85)
            pc.cutout(ctx, lambda: gehna(ctx, jx, jy, 0.92), edge=4)
            ctx.restore()
            pc.label(ctx, 540, 320, ["RANI", "KHUSH", "HUI"], u, red=("KHUSH",), size=122, seed=86) if tq < b["g"] else \
                pc.label(ctx, 540, 320, ["GEHNA", "DIYA"], t - b["g"], red=("GEHNA",), size=136, bg="#FFF2D0", seed=87)
            pc.tear_in(ctx, u, col="#FFC94A")
        pc.tear_in(ctx, t, col="#0E4A52")
        pc.grain(ctx)


class Darr(Cued):
    """The jewel goes red in her hand; RAAJA: in the square of light her queen's shadow bows with a water pot, the crown rolls away."""

    def beats(self, d):
        return {"r": self.cue("RAAJA", d * 0.32), "q": self.cue("RANI", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["r"], "thud"), (b["q"], "whoosh"), (b["q"] + 0.7, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        red = _ease((tq - 0.25) / 0.8)
        rj = _ease((tq - b["r"]) / 0.4)
        q = _ease((tq - b["q"]) / 0.6)
        ctx.save()
        pc.cam(ctx, 480, 1060, lerp(1.02, 1.14, clamp(tq / d)), k=0.1)
        deewar(ctx, tq, red)
        ctx.save()
        ctx.rectangle(330, 200, 900, 1190)
        ctx.clip()
        shade = hexc("#1E060C")
        if rj > 0 and q < 1:                                  # a crowned king's shadow first
            ctx.push_group()
            m.silhouette(ctx, lambda: shriram(ctx, 800, 1640, 1.18, 0.3, bow=False), shade)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(rj * (1 - q))
        if q > 0:                                             # then the queen, bent low
            def jhuki():
                ctx.save()
                ctx.translate(880, 1400)
                ctx.transform(cairo.Matrix(1, 0, 0.34 * q, 1, 0, 0))
                ctx.scale(0.98, lerp(0.98, 0.86, q))
                p.maa(ctx, 0, 0, 1.0, 0.3, pose="stand", who="sita", mood="sad", joints=((-126, -560), (-190, -480), (126, -560), (-150, -470)))
                form(ctx, [(-250, -520), (-214, -540), (-130, -540), (-94, -520), (-76, -440), (-120, -380), (-224, -380), (-268, -440)], (0, 0, 0), (0, 0, 0), (0, 0), (1, 1), k=0.15, w=0)
                ctx.restore()
            ctx.push_group()
            m.silhouette(ctx, jhuki, shade)
            f = clamp((tq - b["q"] - 0.35) / 0.6)
            ctx.push_group()
            crown(ctx, lerp(640, 470, f), lerp(690, 1370, f * f), 0.9, rot=-2.0 * f, cushion=False)
            pat = ctx.pop_group()
            rgba(ctx, shade)
            ctx.mask(pat)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(q)
        ctx.restore()
        x, s, feet = 170, 1.42, 2010
        J = ((-126, -566), (-60, -480), (138, -580), (150, -690))
        hx, hy = m_at(x, s, J[3], False, feet)
        piece(ctx, lambda: manthara(ctx, x, s, tq, mood="shock", joints=J, kinds=("relaxed", "fist"), feet=feet, look=(0.75, 0.1)), x, tq, s=s, wide=1.1, feet=feet, seed=1)
        glow(ctx, hx, hy + 110, 260, mix(GOLD_A, hexc("#FF2A1E"), red), 0.7)
        pc.cutout(ctx, lambda: gehna(ctx, hx, hy - 14, 1.0, red), edge=4)
        m.hand(ctx, hx, hy + 14, 0.05, MN_SKIN, "fist", 1.35, 1)
        ctx.restore()
        if tq < b["r"]:
            pc.label(ctx, 540, 320, ["MUJHE", "DARR", "DIKHA"], t - 0.02, red=("DARR",), size=120, seed=88)
        elif tq < b["q"]:
            pc.label(ctx, 540, 320, ["RAM", "RAAJA", "BANE"], t - b["r"], red=("RAAJA",), size=120, seed=89)
        else:
            pc.label(ctx, 540, 320, ["MERI", "RANI", "KA", "KYA?"], t - b["q"], red=("KYA?",), size=108, bg="#FFF2D0", seed=90)
        pc.pulse(ctx, (tq - b["q"]) / 0.7)
        pc.tear_in(ctx, t, col="#FFC94A")
        pc.grain(ctx)


class Vardaan(Cued):
    """Manthara at the ear of the queen on the floor; DO: the two promises light up over them, a crown and a forest."""

    def beats(self, d):
        c = self.cue("VARDAAN", d * 0.3)
        return {"a": c + 0.05, "b": c + max(0.45, (d - c) * 0.32)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["a"], "ghanti"), (b["b"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        q = [_ease((tq - b[k]) / 0.45) for k in ("a", "b")]
        ctx.save()
        pc.cam(ctx, 540, 1150, lerp(1.02, 1.14, clamp(tq / d)), k=0.1)
        kop_bhavan(ctx, tq, max(q))
        s, ms = 1.16, 1.02
        mood = "sad" if q[0] < 1 else ("shock" if q[1] < 1 else "firm")
        piece(ctx, lambda: manthara(ctx, 330, ms, tq, mood="firm", joints=WHISPER, kinds=("relaxed", "open"), feet=1690, look=(0.8, 0.1)), 330, tq, s=ms, wide=1.1, feet=1690, seed=1)
        piece(ctx, lambda: kaikeyi(ctx, 690, s, tq, mood=mood, joints=LAP, sit=True, feet=1660, look=(0, -0.5) if q[0] > 0 else (0, 0.6)), 690, tq, s=s, feet=1700, seed=2)
        for k, (cx, cy) in enumerate(((235, 700), (850, 720))):
            if q[k] <= 0:
                continue
            yy = lerp(cy + 260, cy, q[k]) + 7 * math.sin(tq * 2.4 + k * 2)
            r = 118 * q[k]
            glow(ctx, cx, yy, 300, GOLD_A if k == 0 else hexc("#8AF0A0"), 0.75 * q[k])
            pc.disc(ctx, cx, yy, r, "#FFE79A" if k == 0 else "#BDF2C0")
            ctx.save()
            ctx.translate(cx, yy)
            ctx.scale(q[k], q[k])
            if k == 0:
                crown(ctx, 0, 50, 0.95, cushion=False, stone="#D8323E")
            else:
                for tx, ts in ((-54, 0.15), (56, 0.15), (0, 0.20)):
                    pedh(ctx, tx, 84, ts, hexc("#1E6A44"))
            circle(ctx, 98, -96, 40, hexc("#B8141E"))
            text(ctx, str(k + 1), 98, -76, 58, (1, 1, 1), font=CAPTION_FONT, bold=False)
            ctx.restore()
        ctx.restore()
        pc.label(ctx, 540, 320, ["DO", "PURAANE", "VARDAAN"] if tq >= b["a"] else ["MAINE", "YAAD", "DILAYA"], t - (b["a"] if tq >= b["a"] else 0.02), red=("VARDAAN", "YAAD"), size=98, seed=91)
        pc.tear_in(ctx, t, col="#6A0C18")
        pc.grain(ctx)


class Van(Cued):
    """Ram, Sita and Lakshman walk into the light, smaller each step; RAAJA: the old king's lamp burns out."""

    def beats(self, d):
        return {"c": self.cue("CHAUDAH", d * 0.14), "r": self.cue("RAAJA", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["c"], "thud"), (b["r"], "boom"), (b["r"] + max(0.7, (d - b["r"]) * 0.5), "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["r"]:
            u = clamp(tq / b["r"])
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.10, u), k=0.1)
            jungle(ctx, tq, u)
            feet, s = lerp(1690, 1290, u), lerp(0.92, 0.36, u)
            for k, dx in enumerate((0, 1, -1)):
                bob = 9 * s * abs(math.sin(tq * 5 + k))
                x, f, z = 540 + dx * 270 * s, feet - (26 * s if dx else 0) - bob, s * (1.0 if dx == 0 else 0.94)

                def fig(k=k, x=x, f=f, z=z):
                    if k == 1:
                        p.maa(ctx, x, f, z, 0.3, pose="stand", who="sita", mood="calm", joints=REST)
                    else:
                        shriram(ctx, x, f, z, 0.3, bow=True, flip=k == 2)
                m.silhouette(ctx, fig, hexc("#0C2420"), rim=hexc("#FFF2A0"))
            jungle_front(ctx, tq)
            ctx.restore()
            pc.bits(ctx, tq, n=18, seed=92, cols=("#A8D86A", "#E8D06A", "#5AA84A"), fall=80, drift=60)
            pc.label(ctx, 540, 320, ["RAM", "VAN", "GAYE"], t - 0.02, red=("VAN",), size=130, seed=93)
            pc.label(ctx, 540, 480, ["CHAUDAH", "SAAL"], t - b["c"], red=("CHAUDAH",), size=108, bg="#FFF2D0", seed=94)
        else:
            u = tq - b["r"]
            out = max(0.7, (d - b["r"]) * 0.5)
            lit = 1.0 - _ease((u - out) / 0.5)
            pc.cam(ctx, 540, 1150, lerp(1.06, 1.16, clamp(u / 2.4)), k=0.1)
            mahal_raat(ctx, tq, lit)
            line(ctx, [(840, 1290), (840, 1700)], GOLD_D, 22)
            line(ctx, [(836, 1290), (836, 1700)], GOLD_L, 5)
            p.diya(ctx, 840, 1276, 1.5, tq, lit=lit, halo=0.7)
            s = 1.22
            piece(ctx, lambda: dasharath(ctx, 400, s, tq, mood="cry" if u < out else "shut", down=True, joints=((-130, -560), (-60, -470), (130, -590), (50, -590)), feet=1600), 400, tq, s=s, feet=1640, seed=5)
            if lit < 1:
                dim(ctx, 0.62 * (1 - lit), (0.03, 0.03, 0.10))
                for k in range(5):                           # last smoke
                    q = clamp((u - out) * 0.6 - 0.1 * k)
                    circle(ctx, 840 + 20 * math.sin(q * 6 + k), 1230 - 330 * q, 8 + 26 * q, (0.85, 0.88, 1), 0.35 * (1 - q) * (1 - lit) if q > 0 else 0)
            ctx.restore()
            pc.label(ctx, 540, 320, ["RAAJA", "DASHARATH"], u, red=("DASHARATH",), size=118, seed=95)
            pc.label(ctx, 540, 480, ["CHALE", "GAYE"], u - out, size=108, bg="#E4E8F4", seed=96)
            pc.tear_in(ctx, u, col="#0A2A26")
        pc.tear_in(ctx, t, col="#1A2044")
        pc.grain(ctx)


class BharatScene(Cued):
    """The crown comes down to Bharat; USNE: his palms turn it away and Ram's padukas shine on the empty throne."""

    def beats(self, d):
        return {"u": self.cue("USNE", d * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["u"], "thud"), (b["u"] + 0.65, "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        no = _ease((tq - b["u"]) / 0.4)
        pad = _ease((tq - b["u"] - 0.6) / 0.5)
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        rajsabha(ctx, tq, pad)
        for x, fn, seed in ((130, lambda: kaikeyi(ctx, 130, 0.66, tq, mood="hope" if no < 1 else "cry", joints=NAMASTE, feet=1500, look=(0.6, 0)), 2),
                            (965, lambda: manthara(ctx, 965, 0.66, tq, mood="hope" if no < 1 else "shock", flip=True, feet=1500, look=(0.6, 0)), 1)):
            piece(ctx, fn, x, tq, s=0.66, feet=1500, seed=seed)
        tx, ty, ts = 540, 1410, 0.86
        pc.cutout(ctx, lambda: surya_asan(ctx, tx, ty, ts), edge=6)
        if pad > 0:
            yy = lerp(1000, ty - 350 * ts, pad)
            glow(ctx, tx, yy - 10, 300, (1, 0.96, 0.75), 0.95 * pad)
            pc.cutout(ctx, lambda: paduka(ctx, tx, yy, 1.35 * pad), edge=5)
        J = tuple((lerp(a[0], c[0], no), lerp(a[1], c[1], no)) for a, c in zip(((-126, -570), (-90, -470), (126, -570), (90, -470)), ((-150, -600), (-176, -730), (150, -600), (176, -730))))
        if pad > 0.6:
            J = NAMASTE
        s, bx = 0.90, 540
        piece(ctx, lambda: bharat(ctx, bx, s, tq, mood="sad" if no < 1 else ("firm" if pad < 0.6 else "bhav"), joints=J, kinds=("relaxed", "relaxed") if no < 0.5 or pad > 0.6 else ("open", "open"),
                                  down=True, feet=1860), bx, tq, s=s, wide=1.1, feet=2070, seed=4)
        cq = _ease((tq - 0.2) / max(0.6, b["u"] - 0.4))
        top = 1860 + 226 * s - 800 * s - 110
        cx, cy = lerp(540, 1330, no), lerp(480, top, cq) - 260 * no
        if no < 1:
            glow(ctx, cx, cy - 30, 180, GOLD_A, 0.8)
            pc.cutout(ctx, lambda: crown(ctx, cx, cy, 0.9, rot=0.9 * no, cushion=False, stone="#D8323E"), edge=5)
        ctx.restore()
        if tq < b["u"]:
            pc.label(ctx, 540, 320, ["BHARAT", "KE", "LIYE"], t - 0.02, red=("BHARAT",), size=126, seed=97)
        else:
            pc.label(ctx, 540, 320, ["RAAJ", "LIYA", "HI", "NAHI"], t - b["u"], red=("NAHI",), size=114, bg="#FFF2D0", seed=98)
        pc.tear_in(ctx, t, col="#1E0A16")
        pc.grain(ctx)


class Sawaal(Cued):
    """Her two palms: a flame, and YA: a bowl of poison. She looks at one, at the other, at you."""

    def beats(self, d):
        return {"y": self.cue("YA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["y"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ya = _ease((tq - b["y"]) / 0.4)
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        do_rang(ctx, tq, ya)
        tula(ctx, tq, ya, look=(-0.7, 0) if tq < b["y"] else ((0.7, 0) if tq < b["y"] + 0.6 else (0, 0)))
        ctx.restore()
        pc.label(ctx, 275, 330, ["PREM?"], t - 0.05, size=150, seed=99)
        pc.label(ctx, 805, 400, ["ZEHAR?"], t - b["y"], red=("ZEHAR?",), size=150, bg="#E4FFD8", seed=100)
        pc.tear_in(ctx, t, col="#D8A088")
        pc.grain(ctx)


def tula(ctx, tq, ya, look=(0, 0), s=1.36, feet=1900, x=540):
    """Manthara as a pair of scales: diya on her right palm, poison on her left (she stands almost straight here)."""
    def pt(j):
        return x + s * j[0], feet + s * SQUASH * j[1]
    sway = 10 * math.sin(tq * 1.6)
    J = (SCALES[0], (SCALES[1][0], SCALES[1][1] + sway), SCALES[2], (SCALES[3][0], SCALES[3][1] - sway))
    piece(ctx, lambda: manthara(ctx, x, s, tq, mood="hollow", joints=J, kinds=("open", "open"), feet=feet, lean=0.0, look=look), x, tq, s=s, wide=1.1, feet=feet, seed=1)
    lx, ly = pt(J[1])
    p.diya(ctx, lx - 26, ly - 44, 1.45, tq, halo=0.8)
    rx, ry = pt(J[3])
    if ya > 0:
        zehar(ctx, rx + 26, ry - 50, 1.15 * ya, tq)


SCENES = [Hook, Dasi, Khabar, Darr, Vardaan, Van, BharatScene, Sawaal]
SCENE_CLASSES = {"hook": Hook, "dasi": Dasi, "khabar": Khabar, "darr": Darr, "vardaan": Vardaan, "van": Van, "bharat": BharatScene, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Manthara: Prem Ya Zehar? Villain Ki Side 3 #shorts",
        "Manthara Ne Kaikeyi Ko Kyun Bhadkaya? Villain Ki Side 3 #shorts",
        "Manthara Ki Kahani, Usi Ki Zubaani | Ramayan #shorts",
    ],
    "thumb_text": "PREM YA ZEHAR",
    "queries": ["manthara ki kahani", "manthara ne kaikeyi ko kyun bhadkaya", "manthara aur kaikeyi"],
    "description": (
        "Manthara ne Kaikeyi ko kyun bhadkaya? Manthara ki kahani, usi ki zubaani.\n"
        "Villain Ki Side, Episode 3: Manthara aur Kaikeyi, Ramayan ke do vardaan.\n\n"
        "Ram ke raajtilak ki khabar par Rani Kaikeyi ne khush hokar Manthara ko gehna diya tha. Par Manthara ko apni rani ke liye darr dikha, aur usne "
        "do puraane vardaan yaad dila diye. Ram chaudah saal ke liye van gaye, Raaja Dasharath ke praan chale gaye, aur Bharat ne raaj liya hi nahi.\n\n"
        "Srot: Valmiki Ramayan, Ayodhya Kand, sarg 7 se 9 (khabar, gehna, do vardaan) aur sarg 82 (Bharat ka inkaar). "
        "Manthara ki zubaani wala andaaz aur uske mann ki baat kalpanik hai.\n\n"
        "Wah prem tha, ya zehar? Comment mein likhiye."
    ),
    "tags": ["manthara", "manthara ki kahani", "manthara aur kaikeyi", "kaikeyi ke do vardaan", "ram vanvas", "bharat ram paduka", "villain ki side",
             "ramayan villain", "मंथरा की कहानी", "कैकेयी के वरदान", "रामायण", "divya rahasya"],
    "hashtags": ["#Shorts", "#Ramayan", "#Manthara"],
    "pinned_comment": "Manthara: prem ya zehar? Ek shabd mein likhiye. Aur Kaikeyi ki jagah aap hote, to uski baat maante? 👇",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.12, k=0.0)
    do_rang(ctx, 0.5, 1.0)
    tula(ctx, 0.5, 1.0, s=1.62, feet=2210)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.88)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 620)
    ctx.fill()
    for txt, y, size, c, sw in (("PREM YA", 200, 220, (1, 1, 1), 18), ("ZEHAR?", 420, 270, hexc("#A8F07A"), 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["VILLAIN", "KI", "SIDE", "3"], 1.0, red=("VILLAIN",), size=92, seed=101)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
