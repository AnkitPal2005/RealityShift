"""Villain Ki Side, Episode 2: Main Duryodhan Hoon (~35 s, 8 scenes). PAPER CUT-OUT, the villain tells it himself.

Slot: Thu 31 Dec 2026. Script given in chat 29 Dec 2026.

  1. hook    - A shaft of light on the empty throne; Duryodhan steps into it, mace on his shoulder; BETA: his hand on the lion arm
  2. raaj    - Palace terrace: the crown hangs over blind Dhritarashtra; ISLIYE: it glides across to Pandu
  3. bachpan - A small boy before a throne far too big; the shadow behind it already wears a crown
  4. karna   - The arena: every finger points at Karna; MAINE: Duryodhan lowers a crown on his head
  5. shanti  - Krishna in the hall; PAANDAVON: a map where five small villages light up; PAANCH: calm dawn over them
  6. sui     - His face behind a raised needle; JITNI: the giant needle point over one crumb of land
  7. bhai    - The ash-grey field: his brothers' cut-outs blow away rank by rank
  8. sawaal  - He sits on the throne, alone: on the wall one shadow is a king, the other a monster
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
from core import hastinapur as hp
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, line, rgba
from core.hastinapur import purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_24_himmat import DHRITA_SKIN, gada
from kathas.geeta_niyam_25_waqt import crown
from kathas.krishna_karna_sona import karna as karna_rig

# ============================================================ settings
TOPIC = "VILLAIN KI SIDE 2 MAIN DURYODHAN HOON HAK YA AHANKAR"
OUTPUTS = {"edge": "villain_02_duryodhan_short.mp4", "files": "villain_02_duryodhan_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 78
MUSIC_SEED = 3102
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
    "Mahabharata, Udyoga Parva (Bhagavad-yana Parva): Krishna's peace mission, five villages asked for the Pandavas, and Duryodhana's reply that "
    "not even as much land as the point of a needle covers will be given (K. M. Ganguli translation, gutenberg.org ebook 15475, text read 29 Dec 2026).",
    "Mahabharata, Adi Parva: Dhritarashtra, the elder, is passed over for his blindness and Pandu becomes king; Duryodhana crowns Karna king of "
    "Anga (read via the Wikipedia articles 'Dhritarashtra' and 'Duryodhana', 29 Dec 2026).",
    "Note: the first-person voice and the childhood scene are imagined.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Empty throne in a shaft of light; Duryodhan steps in with his mace, hand on the lion arm",
     "vo": [("open", [("मैं दुर्योधन हूं।", "MAIN DURYODHAN HOON."), ("अपने पिता का सबसे बड़ा बेटा।", "APNE PITA KA SABSE BADA BETA.")], 0.12)]},
    {"key": "raaj", "text": "", "visual": "The crown over blind Dhritarashtra glides across to Pandu",
     "vo": [("tell", [("मेरे पिता बड़े भाई थे,", "MERE PITA BADE BHAI THE,"), ("पर नेत्रहीन थे।", "PAR NETRAHEEN THE."),
                      ("इसलिए राज,", "ISLIYE RAAJ,"), ("उनके छोटे भाई को मिला।", "UNKE CHHOTE BHAI KO MILA.")], 0.12)]},
    {"key": "bachpan", "text": "", "visual": "A small boy before a huge throne with a crowned shadow",
     "vo": [("low", [("बचपन से मुझे लगा,", "BACHPAN SE MUJHE LAGA,"), ("मेरा हक छीना गया है।", "MERA HAK CHHEENA GAYA HAI.")], 0.12)]},
    {"key": "karna", "text": "", "visual": "Arena: fingers point at Karna; Duryodhan lowers a crown on his head",
     "vo": [("build", [("जब भरी सभा ने कर्ण का अपमान किया,", "JAB BHARI SABHA NE KARNA KA APMAAN KIYA,"),
                       ("मैंने उसे राजा बनाया।", "MAINE USE RAAJA BANAYA.")], 0.14)]},
    {"key": "shanti", "text": "", "visual": "Krishna in the hall; five small villages light up on a map; calm dawn",
     "vo": [("tell", [("फिर कृष्ण आए।", "PHIR KRISHNA AAYE."), ("बोले, पांडवों को बस पांच गांव दे दो।", "BOLE, PAANDAVON KO BAS PAANCH GAON DE DO.")], 0.14),
            ("low", [("पांच गांव।", "PAANCH GAON."), ("और युद्ध टल जाता।", "AUR YUDDH TAL JAATA.")], 0.14)]},
    {"key": "sui", "text": "", "visual": "Duryodhan behind a raised needle; the giant needle point over a crumb of land",
     "vo": [("punch", [("मैंने कहा,", "MAINE KAHA,"), ("सुई की नोक जितनी ज़मीन भी नहीं।", "SUI KI NOK JITNI ZAMEEN BHI NAHI.")], 0.16)]},
    {"key": "bhai", "text": "", "visual": "Grey field: his brothers' cut-outs blow away rank by rank, he is left alone",
     "vo": [("low", [("उसी ज़िद में,", "USI ZIDD MEIN,"), ("मेरे सारे भाई चले गए।", "MERE SAARE BHAI CHALE GAYE.")], 0.14)]},
    {"key": "sawaal", "text": "", "visual": "He sits on the throne alone; two shadows on the wall, a king and a monster",
     "vo": [("ask", [("बताओ, वह मेरा हक था,", "BATAAO, WAH MERA HAK THA,"), ("या मेरा अहंकार?", "YA MERA AHANKAR?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"DURYODHAN": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF"), "HAK": GOLD_A, "SUI": GOLD_A})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast
PANDU_SKIN = (hexc("#FBE2C4"), hexc("#E0B48C"), hexc("#94663F"))
PANDU_ROBE = (hexc("#FFFFFF"), hexc("#D8DCEC"), hexc("#7A80A0"))


def head_pandu(ctx, t):
    """Pandu: pale, clean jaw, brown moustache, a plain gold band (the crown comes to him)."""
    hi, lo = hexc("#7A5A44"), hexc("#2A1A12")
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 54, -28), (d * 58, 6), (d * 64, 44), (d * 54, 66), (d * 44, 56), (d * 44, 14)], hi, lo, (-60, -40), (60, 66), w=1)
        form(ctx, [(0, 24), (d * 12, 22), (d * 28, 27), (d * 34, 21), (d * 28, 32), (d * 11, 31), (0, 29)], hi, lo, (0, 20), (0, 34), k=0.14, w=0.7)
        circle(ctx, d * 49, 23, 5, GOLD_L)
    form(ctx, [(-48, -8), (-55, -36), (-44, -70), (0, -88), (44, -70), (55, -36), (48, -8), (36, -36), (0, -50), (-36, -36)], hi, lo, (-44, -88), (44, -10), k=0.16, w=1)
    form(ctx, [(-53, -44), (0, -60), (53, -44), (52, -30), (0, -46), (-52, -30)], GOLD_L, GOLD_D, (0, -60), (0, -30), k=0.1, w=1.1)
    gem(ctx, 0, -51, 6, hexc("#2E7EDC"))


def head_dhrita_bare(ctx, t):
    """Dhritarashtra as a young prince, not crowned: black beard, gold band, lids closed for good."""
    light, base, dark = DHRITA_SKIN
    hi, lo = hexc("#3A2A26"), hexc("#0C0808")
    for d in (-1, 1):
        form(ctx, [(d * 6, -12), (d * 33, -12), (d * 33, 9), (d * 6, 9)], mix(base, light, 0.6), mix(base, dark, 0.15), (0, -12), (0, 9), k=0.3, w=0)
        ctx.move_to(d * 8, 1)
        ctx.curve_to(d * 14, 6, d * 26, 6, d * 31, 0)
        stroke(ctx, hexc("#2A1410"), 2.6)
        form(ctx, [(d * 36, -44), (d * 55, -28), (d * 59, 6), (d * 66, 48), (d * 55, 72), (d * 44, 60), (d * 44, 14)], hi, lo, (-60, -40), (60, 72), w=1)
        form(ctx, [(0, 24), (d * 14, 21), (d * 30, 24), (d * 40, 14), (d * 36, 28), (d * 12, 31), (0, 29)], hi, lo, (0, 18), (0, 34), k=0.14, w=0.7)
        circle(ctx, d * 49, 24, 5, GOLD_L)
    form(ctx, [(-44, 0), (-42, 32), (-26, 56), (0, 64), (26, 56), (42, 32), (44, 0), (34, 26), (18, 43), (0, 47), (-18, 43), (-34, 26)], hi, lo, (-40, 10), (40, 64), k=0.15, w=0.9)
    form(ctx, [(-48, -8), (-55, -36), (-44, -70), (0, -88), (44, -70), (55, -36), (48, -8), (36, -36), (0, -50), (-36, -36)], hi, lo, (-44, -88), (44, -10), k=0.16, w=1)
    form(ctx, [(-53, -44), (0, -60), (53, -44), (52, -30), (0, -46), (-52, -30)], GOLD_L, GOLD_D, (0, -60), (0, -30), k=0.1, w=1.1)
    gem(ctx, 0, -51, 6, hexc("#C8283A"))


p.CAST["dhrita_v2"] = (DHRITA_SKIN, p.SARI, p.BLOUSE)
p.HEADS["dhrita_v2"] = head_dhrita_bare
p.CAST["pandu_v2"] = (PANDU_SKIN, p.SARI, p.BLOUSE)
p.HEADS["pandu_v2"] = head_pandu
p.MOODS.setdefault("hollow", (0.42, 0.0, 6.0, 0.0, 0.0, 2.4))
p.MOODS.setdefault("proud", (0.44, 1.0, -1.0, 4.0, 0.0, 0.2))

REST = ((-126, -570), (-110, -464), (126, -570), (110, -464))
MACE = ((-130, -570), (-112, -460), (156, -590), (120, -700))             # mace head behind the right shoulder
LIONARM = ((-150, -580), (-206, -470), (156, -590), (120, -700))          # left hand on the throne arm
CROWNING = ((-126, -570), (-110, -464), (190, -700), (262, -806))         # right arm out and high, giving the crown
NEEDLE = ((-130, -570), (-112, -460), (134, -590), (66, -704))            # needle held up before his face
KNEES = ((-138, -540), (-70, -420), (138, -540), (70, -420))
ARMS_ON = ((-150, -590), (-186, -486), (150, -590), (186, -486))          # on the arms of the throne


def duryodhan(ctx, x, s, t, mood="proud", joints=REST, kinds=("relaxed", "relaxed"), flip=False, down=False, feet=FG, front=None, mace=False, **kw):
    if mace:                                                  # shaft over the shoulder, the head behind him
        ctx.save()
        ctx.translate(x, feet)
        ctx.scale(-s if flip else s, s)
        gada(ctx, 170, -800, 1.25, 0.42)
        ctx.restore()
    purush(ctx, x, feet, s, t, "duryodhan", mood=mood, joints=joints, kinds=kinds, flip=flip, down=down, front=front, **kw)


def dhrita(ctx, x, s, t, mood="calm", feet=FG):
    purush(ctx, x, feet, s, t, "dhrita_v2", mood=mood, robe=(hexc("#FFE09A"), hexc("#DE9A34"), hexc("#74430C")), border=hexc("#B8142E"), joints=REST)


def pandu(ctx, x, s, t, mood="calm", feet=FG):
    purush(ctx, x, feet, s, t, "pandu_v2", mood=mood, robe=PANDU_ROBE, border=hexc("#2E6AB8"), joints=REST)


def karna(ctx, x, s, t, mood="sad", feet=FG, joints=REST, **kw):
    karna_rig(ctx, x, feet, s, t, mood=mood, joints=joints, down=False, arrows=False, **kw)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 340 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 60))


def dim(ctx, a, col=(0.02, 0.02, 0.05)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


def balak(ctx, x, y, s, tq):
    """The boy Duryodhan from behind: hair knot, bare back with a red shawl, gold dhoti; one hand reaches up."""
    skin = hp.D_SKIN
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        m.tube(ctx, [(d * 26, -120), (d * 27, -10)], [15, 11], skin, layers=8)
        form(ctx, [(d * 14, -14), (d * 42, -14), (d * 44, 4), (d * 12, 4)], skin[1], skin[2], (0, -14), (0, 4), k=0.2, w=1)
    m.tube(ctx, [(-46, -286), (-76, -230), (-66, -170)], [16, 13, 9], skin, layers=8)
    lift = 5 * math.sin(tq * 3)
    m.tube(ctx, [(46, -286), (92, -322), (112, -392 + lift)], [16, 13, 9], skin, layers=8)
    m.hand(ctx, 112, -392 + lift, 0.1, skin, "open", 0.62, 1)
    form(ctx, [(-44, -300), (44, -300), (50, -230), (40, -170), (-40, -170), (-50, -230)], skin[0], skin[2], (-40, -300), (50, -170), k=0.14, w=1.4)
    form(ctx, [(-44, -186), (44, -186), (62, -80), (48, -46), (0, -56), (-48, -46), (-62, -80)], hexc("#FFD98A"), hexc("#A8661A"), (-50, -180), (60, -50), k=0.14, w=1.4,
         inside=lambda: [line(ctx, [(k * 13, -180), (k * 17, -54)], hexc("#A8661A"), 3, 0.5) for k in range(-3, 4)])
    line(ctx, [(-44, -184), (44, -184)], hexc("#B8142E"), 12)
    form(ctx, [(-50, -304), (-14, -314), (40, -200), (52, -120), (22, -124), (-30, -240)], hexc("#E8485E"), hexc("#7A0E24"), (-50, -300), (50, -120), k=0.14, w=1.3)
    m.tube(ctx, [(0, -326), (0, -296)], [14, 17], skin, layers=8)
    form(ctx, [(-58, -372), (-54, -430), (-24, -462), (24, -462), (54, -430), (58, -372), (44, -326), (0, -312), (-44, -326)], hexc("#4A3630"), hexc("#120C0A"),
         (-50, -460), (54, -320), k=0.17, w=1.4)
    circle(ctx, 0, -474, 24, hexc("#1E1512"))
    circle(ctx, -5, -480, 16, hexc("#4A3630"))
    line(ctx, [(-54, -420), (54, -420)], GOLD_L, 8)
    ctx.restore()


# ============================================================ props
def gaddi(ctx, x, y, s, lit=1.0):
    """The Kuru throne: a tall sun-backed seat with lion arms, footed at (x, y)."""
    a, b, c = (mix(hexc("#3A2A1A"), k, 0.35 + 0.65 * lit) for k in (hexc("#FFE59A"), hexc("#E0A838"), hexc("#7A4A0C")))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(15):                                       # sun rays round the head of the seat
        an = math.pi + math.pi * k / 14
        r = 268 if k % 2 else 306
        form(ctx, [(170 * math.cos(an - 0.09), -760 + 170 * math.sin(an - 0.09)), (r * math.cos(an), -760 + r * math.sin(an)),
                   (170 * math.cos(an + 0.09), -760 + 170 * math.sin(an + 0.09))], a, c, (0, -1060), (0, -760), k=0.02, w=1)
    back = [(-190, -240), (-196, -640), (-184, -790), (-110, -910), (0, -950), (110, -910), (184, -790), (196, -640), (190, -240)]
    form(ctx, back, a, c, (-190, -900), (190, -240), k=0.12, w=2.4)
    form(ctx, [(px * 0.78, -240 + (py + 240) * 0.90) for px, py in back], mix(hexc("#2A0A12"), hexc("#D8283E"), lit), mix(hexc("#12040A"), hexc("#5A0818"), lit),
         (-140, -860), (140, -240), k=0.12, w=1.6)
    for r in range(6):
        for q in range(5):
            circle(ctx, -104 + 52 * q + (26 if r % 2 else 0), -330 - 84 * r, 5, a, 0.75)
    form(ctx, [(-250, -270), (250, -270), (262, -200), (250, -20), (-250, -20), (-262, -200)], b, c, (0, -270), (0, -20), k=0.05, w=2)
    form(ctx, [(-200, -320), (200, -320), (214, -262), (-214, -262)], mix(hexc("#2A0A12"), hexc("#F04A5E"), lit), hexc("#5A0818"), (0, -320), (0, -262), k=0.1, w=1.6)
    for k in range(7):
        gem(ctx, -192 + 64 * k, -140, 13, mix(hexc("#201018"), hexc(("#C8283A", "#2E9E5A", "#2E7EDC")[k % 3]), lit))
    for d in (-1, 1):                                         # lion arms
        form(ctx, [(d * 188, -480), (d * 262, -480), (d * 268, -250), (d * 184, -250)], b, c, (d * 188, 0), (d * 268, 0), k=0.06, w=1.8)
        for k in range(11):
            an = k * math.tau / 11
            circle(ctx, d * 226 + 44 * math.cos(an), -506 + 44 * math.sin(an), 17, c)
        circle(ctx, d * 226, -506, 42, b)
        circle(ctx, d * 226 - 5, -512, 32, a)
        for e in (-1, 1):
            circle(ctx, d * 226 + 14 * e, -514, 4.5, hexc("#2A1206"))
            line(ctx, [(d * 226 + 5 * e, -519), (d * 226 + 25 * e, -530)], hexc("#5A2A0A"), 6)
        form(ctx, [(d * 226 - 17, -488), (d * 226 + 17, -488), (d * 226 + 9, -472), (d * 226 - 9, -472)], hexc("#7A1A12"), hexc("#2A0606"), (0, -488), (0, -472), w=0.8)
        for e in (-1, 1):
            form(ctx, [(d * 226 + 13 * e, -488), (d * 226 + 6 * e, -488), (d * 226 + 9 * e, -478)], (1, 1, 1), (0.9, 0.9, 0.85), (0, -488), (0, -478), k=0.02, w=0.4)
        form(ctx, [(d * 226 - 9, -500), (d * 226 + 9, -500), (d * 226, -490)], hexc("#5A2A0A"), hexc("#2A1206"), (0, -500), (0, -490), w=0.6)
    for k in range(3):
        form(ctx, [(-300 - 50 * k, -20 + 34 * k), (300 + 50 * k, -20 + 34 * k), (310 + 50 * k, 18 + 34 * k), (-310 - 50 * k, 18 + 34 * k)],
             mix(hexc("#241C38"), hexc("#A89AC8"), lit * (1 - 0.2 * k)), mix(hexc("#120E20"), hexc("#4A3E6A"), lit), (0, -20 + 34 * k), (0, 18 + 34 * k), k=0.01, w=1.4)
    ctx.restore()


def needle(ctx, x, y, L, ang=0.0, shine=0.0):
    """A steel sewing needle; its point is at (x, y), ang = 0 points straight down."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    w = L * 0.026
    form(ctx, [(0, 0), (w * 0.7, -L * 0.16), (w, -L * 0.5), (w, -L * 0.95), (0, -L), (-w, -L * 0.95), (-w, -L * 0.5), (-w * 0.7, -L * 0.16)],
         hexc("#FFFFFF"), hexc("#5E6A80"), (-w, 0), (w, 0), k=0.06, w=max(1.0, L / 420))
    ctx.save()
    ctx.translate(0, -L * 0.92)
    ctx.scale(1, 4.2)
    circle(ctx, 0, 0, w * 0.42, hexc("#1A1420"))
    ctx.restore()
    if shine > 0:
        glow(ctx, 0, 0, L * 0.16, (1, 0.95, 0.8), shine)
    ctx.restore()


def hut(ctx, x, y, s, lit):
    """A thatched village hut, its door glowing when lit."""
    form(ctx, [(x - 44 * s, y - 60 * s), (x + 44 * s, y - 60 * s), (x + 40 * s, y), (x - 40 * s, y)], mix(hexc("#5A4A4A"), hexc("#F0C890"), lit), mix(hexc("#2A2024"), hexc("#A8683A"), lit),
         (x, y - 60 * s), (x, y), k=0.03, w=1.2)
    form(ctx, [(x - 66 * s, y - 52 * s), (x, y - 118 * s), (x + 66 * s, y - 52 * s)], mix(hexc("#4A3E34"), hexc("#E8B85A"), lit), mix(hexc("#1E1814"), hexc("#8A5A1E"), lit),
         (x, y - 118 * s), (x, y - 52 * s), k=0.06, w=1.2)
    ctx.rectangle(x - 13 * s, y - 38 * s, 26 * s, 38 * s)
    rgba(ctx, mix(hexc("#1A1214"), hexc("#FFE27A"), lit))
    ctx.fill()


# ============================================================ paper worlds
def singh_kaksh(ctx, tq, lit=1.0, seat=True, gx=540, gy=1500, gs=1.12, ruin=0.0):
    """The throne room in indigo: tall slits of night, one shaft of gold light from above onto the seat."""
    ctx.set_source_rgb(*hexc("#141030"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for i in range(8):
        x = -90 + 180 * i
        form(ctx, [(x - 62, 1400), (x - 62, 420), (x, 300), (x + 62, 420), (x + 62, 1400)], hexc("#2A2458"), hexc("#17123A"), (x, 300), (x, 1400), k=0.06, w=0)
        line(ctx, [(x + 90, 200), (x + 90, 1420)], hexc("#3E3676"), 26)
        line(ctx, [(x + 84, 200), (x + 84, 1420)], hexc("#5A50A0"), 5)
    pc.torn_layer(ctx, 1390, "#2A2150", seed=341, amp=6, jag=4, shadow=0.4)
    if lit > 0:                                               # the shaft
        ctx.move_to(gx - 130, -200)
        ctx.line_to(gx + 130, -200)
        ctx.line_to(gx + 470, 1700)
        ctx.line_to(gx - 470, 1700)
        ctx.close_path()
        g = cairo.LinearGradient(0, 0, 0, 1700)
        g.add_color_stop_rgba(0, 1, 0.86, 0.46, 0.50 * lit)
        g.add_color_stop_rgba(1, 1, 0.80, 0.36, 0.10 * lit)
        ctx.set_source(g)
        ctx.fill()
        glow(ctx, gx, gy - 560 * gs, 620, GOLD_A, 0.45 * lit)
    if seat:
        pc.cutout(ctx, lambda: gaddi(ctx, gx, gy, gs, 0.25 + 0.75 * lit), edge=6)
    if ruin > 0:                                              # cracks in the floor
        r = random.Random(345)
        for k in range(7):
            x, pts = 120 + 140 * k, []
            for j in range(6):
                pts.append((x + r.uniform(-34, 34) * j * 0.5, 1560 + 70 * j * ruin))
            line(ctx, pts, hexc("#07050F"), 8)


def chhajja(ctx, tq):
    """A palace terrace in the morning: turquoise sky, rose-pink domes, a marble rail."""
    pc.paper_sky(ctx, ("#2A8AA8", "#5AB8C0", "#BCE4D0", "#FFF0C4"), seed=351, top=120, span=880)
    pc.rays(ctx, 540, 720, 24, 1500, "#FFF4C8", "#D8F0E0", rot=tq * 0.06, a=0.28)
    for x, w, h in ((90, 210, 420), (330, 170, 330), (760, 180, 350), (1000, 230, 460)):
        def dome(x=x, w=w, h=h):
            form(ctx, [(x - w / 2, 1240), (x - w / 2, 1240 - h * 0.6), (x + w / 2, 1240 - h * 0.6), (x + w / 2, 1240)], hexc("#F8A8A0"), hexc("#B8545E"), (x - w / 2, 0), (x + w / 2, 0), k=0.01, w=1.4)
            form(ctx, [(x - w * 0.52, 1240 - h * 0.6), (x - w * 0.5, 1240 - h * 0.85), (x, 1240 - h * 1.12), (x + w * 0.5, 1240 - h * 0.85), (x + w * 0.52, 1240 - h * 0.6)],
                 hexc("#FFE0B0"), hexc("#C8783E"), (x - w / 2, 0), (x + w / 2, 0), k=0.17, w=1.4)
            line(ctx, [(x, 1240 - h * 1.1), (x, 1240 - h * 1.1 - 56)], GOLD_D, 7)
            circle(ctx, x, 1240 - h * 1.1 - 58, 9, GOLD_L)
        pc.cutout(ctx, dome, edge=4)
    pc.torn_layer(ctx, 1230, "#4AA078", seed=352, amp=18, jag=4)

    def rail():
        for k in range(12):
            x = -20 + 100 * k
            form(ctx, [(x - 18, 1300), (x + 18, 1300), (x + 30, 1360), (x + 14, 1430), (x + 24, 1490), (x - 24, 1490), (x - 14, 1430), (x - 30, 1360)], hexc("#FFFFFF"), hexc("#B8B4D0"),
                 (x - 30, 0), (x + 30, 0), k=0.12, w=1.2)
        for y in (1280, 1486):
            form(ctx, [(-100, y), (W + 100, y), (W + 100, y + 34), (-100, y + 34)], hexc("#FFFFFF"), hexc("#C0BCD8"), (0, y), (0, y + 34), k=0.01, w=1.4)
    pc.cutout(ctx, rail, edge=4)
    pc.torn_layer(ctx, 1530, "#E8D8C8", seed=353, amp=5, jag=3, shadow=0.35)


def rangbhoomi(ctx, tq, warm=0.0):
    """The arena at noon: tiers full of people, striped awnings, pale sand."""
    pc.paper_sky(ctx, ("#3A78B8", "#7AB0D8", "#F0D8A8", "#FFE8B8"), seed=361, top=110, span=760)
    for k in range(9):
        x = -20 + 136 * k
        form(ctx, [(x - 72, 560), (x + 72, 560), (x + 66, 660), (x, 690), (x - 66, 660)], hexc("#F0483E") if k % 2 else hexc("#FFF2D8"), hexc("#8A1418") if k % 2 else hexc("#C8B088"),
             (x, 560), (x, 690), k=0.08, w=1.2)
        line(ctx, [(x + 68, 560), (x + 68, 1200)], hexc("#7A4A22"), 9)
    r = random.Random(362)
    for row in range(5):                                      # the crowd
        y = 800 + 92 * row
        pc.torn_layer(ctx, y + 24, mix(hexc("#A8683E"), hexc("#D89A5A"), row / 5), seed=363 + row, amp=3, jag=2, shadow=0.25)
        for k in range(17):
            x = -10 + 68 * k + (34 if row % 2 else 0)
            hop = 5 * abs(math.sin(tq * 4 + k * 1.7 + row))
            c = hexc(r.choice(("#C8283A", "#2E7E5A", "#2E5EA8", "#D8902A", "#7A3E8A", "#E8E0D0")))
            form(ctx, [(x - 25, y + 34 - hop), (x - 17, y - 4 - hop), (x + 17, y - 4 - hop), (x + 25, y + 34 - hop)], c, mix(c, (0, 0, 0), 0.5), (x, y), (x, y + 34), k=0.1, w=0)
            circle(ctx, x, y - 20 - hop, 16, hexc("#B87A50"))
            ctx.arc(x, y - 24 - hop, 17, math.pi, 0)
            rgba(ctx, mix(c, (1, 1, 1), 0.25) if k % 3 else hexc("#1A1012"))
            ctx.fill()
    pc.torn_layer(ctx, 1250, mix(hexc("#F0D8A0"), hexc("#FFE8A8"), warm), seed=369, amp=8, jag=4, shadow=0.4)
    pc.torn_layer(ctx, 1600, "#DDB878", seed=370, amp=10, jag=5, shadow=0.25)


def ungliyan(ctx, tq, u):
    """Accusing arms from the edges of the frame, all pointing at the middle."""
    skins = (p.CAST["duryodhan"][0], m.WARM, PANDU_SKIN)
    for k, (x0, y0, x1, y1) in enumerate(((-40, 700, 220, 830), (-40, 1050, 200, 1040), (-40, 1420, 225, 1270), (1120, 740, 870, 850), (1120, 1090, 885, 1050), (1120, 1450, 860, 1280))):
        q = _ease((u - 0.08 * k) / 0.35)
        if q <= 0:
            continue
        jx = 7 * math.sin(tq * 9 + k)
        ex, ey = lerp(x0, x1, q) + jx, lerp(y0, y1, q)
        an = math.atan2(ey - y0, ex - x0)
        sk = skins[k % 3]

        def arm(ex=ex, ey=ey, x0=x0, y0=y0, an=an, sk=sk, k=k):
            m.tube(ctx, [(x0, y0), (lerp(x0, ex, 0.5), lerp(y0, ey, 0.5)), (ex, ey)], [44, 37, 25], sk, layers=10)
            line(ctx, [(x0, y0), (lerp(x0, ex, 0.45), lerp(y0, ey, 0.45))], hexc(("#7A3E8A", "#2E7E5A", "#C8283A")[k % 3]), 96)
            c, s = math.cos(an), math.sin(an)
            m.hand(ctx, ex, ey, an + math.pi / 2, sk, "fist", 2.2, 1 if k > 2 else -1)
            m.tube(ctx, [(ex + 50 * c, ey + 50 * s), (ex + 96 * c, ey + 96 * s), (ex + 128 * c, ey + 128 * s)], [12, 10, 7.5], sk, layers=8)
        pc.cutout(ctx, arm, edge=5)


def dharma_sabha(ctx, tq):
    """The great hall by day: ivory arches, green hangings, light from behind."""
    ctx.set_source_rgb(*hexc("#E8E0C8"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    pc.rays(ctx, 540, 800, 26, 1700, "#FFF6D8", "#DCEAD8", rot=tq * 0.07, a=0.7)
    for cx in (60, 540, 1020):
        def arch(cx=cx):
            ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            ctx.rectangle(cx - 240, 260, 480, 1130)
            ctx.new_sub_path()
            ctx.move_to(cx - 170, 1390)
            ctx.line_to(cx - 170, 760)
            for k in range(5):
                ax = cx - 170 + 68 * k
                rise = (150, 236, 268, 236, 150)[k]
                ctx.curve_to(ax, 760 - rise, ax + 68, 760 - rise, ax + 68, 760 - (110, 176, 176, 110, 0)[k])
            ctx.line_to(cx + 170, 1390)
            ctx.close_path()
            rgba(ctx, hexc("#CDBE98"))
            ctx.fill()
            ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
        pc.cutout(ctx, arch, edge=3)
    for d in (-1, 1):
        x = 540 + d * 240
        form(ctx, [(x - 56, 260), (x + 56, 260), (x + 40, 900 + 8 * math.sin(tq * 1.5 + d)), (x, 980), (x - 40, 900 - 8 * math.sin(tq * 1.5 + d))], hexc("#3EA87A"), hexc("#0E4A34"),
             (x - 56, 0), (x + 56, 0), k=0.05, w=1.6)
        circle(ctx, x, 620, 34, GOLD_D)
        circle(ctx, x, 620, 27, GOLD_L)
    pc.torn_layer(ctx, 1390, "#B8A47A", seed=371, amp=5, jag=3, shadow=0.35)
    pc.torn_layer(ctx, 1600, "#94805A", seed=372, amp=6, jag=4, shadow=0.3)


GAON = ((-250, -120, 1.0), (30, -210, 0.9), (240, -60, 1.0), (-120, 100, 1.1), (170, 130, 1.15))


def naksha(ctx, x, y, s, lit):
    """A parchment map; lit = how many of the five villages glow."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-430, -330), (-150, -342), (180, -326), (432, -338), (420, 0), (436, 300), (120, 316), (-200, 302), (-436, 318), (-422, -20)], hexc("#FFF0C4"), hexc("#D8AE68"),
         (-400, -330), (430, 310), k=0.05, w=2.4)
    for pts in (((-420, 40), (-240, -20), (-40, 10), (120, -40), (300, 40), (424, 10)), ((-60, -330), (-90, -220), (-30, -100), (0, 10))):
        m.smooth(ctx, list(pts), closed=False, k=0.17) if hasattr(m, "smooth") else line(ctx, list(pts), hexc("#5A9AB8"), 14)
        stroke(ctx, hexc("#5A9AB8"), 16)
    for k in range(9):
        mx, my = -380 + 52 * k, -262 + 12 * (k % 2)
        form(ctx, [(mx - 26, my + 26), (mx, my - 24), (mx + 26, my + 26)], hexc("#C8A878"), hexc("#7A5A34"), (mx, my - 24), (mx, my + 26), k=0.03, w=1)
    for k, (gx, gy, gs) in enumerate(GAON):
        q = clamp(lit - k)
        if q > 0:
            glow(ctx, gx, gy - 40, 130, hexc("#FFB02E"), 0.8 * q)
        hut(ctx, gx, gy, gs * (1 + 0.25 * math.sin(math.pi * q)), q)
        text(ctx, str(k + 1), gx + 58 * gs, gy - 96 * gs, 58, hexc("#B8141E"), font=CAPTION_FONT, bold=False) if q > 0.5 else None
    ctx.restore()


def bhor(ctx, tq):
    """A quiet valley at dawn with five villages, smoke rising from the roofs."""
    pc.paper_sky(ctx, ("#5A7AB8", "#A8B8D8", "#FFD8A8", "#FFEFC0"), seed=381, top=110, span=820)
    glow(ctx, 540, 820, 420, GOLD_A, 0.8)
    pc.disc(ctx, 540, 830, 110, "#FFF0B0")
    pc.torn_layer(ctx, 900, "#8AA0B8", seed=382, amp=50, wave=0.005, jag=4)
    pc.torn_layer(ctx, 1010, "#6AA878", seed=383, amp=34, jag=4)
    pc.torn_layer(ctx, 1200, "#4A9060", seed=384, amp=22, jag=4)
    for k in range(9):                                       # field strips
        x = -60 + 140 * k
        form(ctx, [(x, 1420), (x + 110, 1420), (x + 60, 1640), (x - 80, 1640)], hexc("#A8C850") if k % 2 else hexc("#E8C84A"), hexc("#5A8A30") if k % 2 else hexc("#A8822A"), (x, 1420), (x, 1640), k=0.01, w=1)
    for k, (x, y, s) in enumerate(((170, 1130, 1.3), (470, 1100, 1.2), (850, 1140, 1.35), (300, 1370, 1.8), (770, 1390, 1.9))):
        for j in range(4):
            q = (tq * 0.25 + j / 4 + k * 0.17) % 1
            circle(ctx, x + 16 * math.sin(q * 6 + k), y - 118 * s - 150 * q, 10 + 22 * q, (1, 1, 1), 0.45 * (1 - q))
        pc.cutout(ctx, lambda x=x, y=y, s=s: hut(ctx, x, y, s, 1.0), edge=4)
    pc.torn_layer(ctx, 1640, "#2E6A44", seed=385, amp=12, jag=5, shadow=0.3)


def rakh_maidan(ctx, tq):
    """The field after the war: ash sky, a white sun, wheels and broken poles."""
    pc.paper_sky(ctx, ("#4A4A54", "#7A7678", "#B0A498", "#D8C8B0"), seed=391, top=110, span=880)
    pc.disc(ctx, 800, 640, 84, "#F4EEE0", a=0.85)
    pc.torn_layer(ctx, 1010, "#6A6260", seed=392, amp=20, jag=4)
    r = random.Random(393)
    for k in range(8):
        x, an, ln = 40 + 140 * k, r.uniform(-0.5, 0.5), r.uniform(140, 260)
        line(ctx, [(x, 1060), (x + ln * math.sin(an), 1060 - ln * math.cos(an))], hexc("#2E2A2C"), 8)
    ctx.save()
    ctx.translate(120, 1140)
    ctx.rotate(0.3)
    for rr, w in ((120, 18), (30, 14)):
        ctx.new_sub_path()
        ctx.arc(0, 0, rr, 0, math.tau)
        stroke(ctx, hexc("#3A302C"), w)
    for k in range(8):
        an = k * math.tau / 8
        line(ctx, [(0, 0), (112 * math.cos(an), 112 * math.sin(an))], hexc("#3A302C"), 9)
    ctx.restore()
    pc.torn_layer(ctx, 1150, "#544C4A", seed=394, amp=10, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1560, "#3A3434", seed=395, amp=10, jag=5, shadow=0.3)


def bhai_log(ctx, tq, gone):
    """Ranks of his brothers behind him; from the outside in, each one tears off and flies away as gone goes 0..1."""
    spots = []
    for row in range(4):
        n = 11 - row
        for k in range(n):
            spots.append((540 + (k - (n - 1) / 2) * (96 + 8 * row), 1120 + 84 * row, 0.30 + 0.045 * row, row))
    N = len(spots)
    order = sorted(range(N), key=lambda i: (-abs(spots[i][0] - 540) + 30 * ((i * 7) % 5)))
    rank = {i: k for k, i in enumerate(order)}
    for i, (x, y, s, row) in enumerate(spots):
        q = clamp(gone * (N + 7) - rank[i])
        fly = clamp((gone * (N + 7) - rank[i]) / 7)
        if fly >= 1:
            continue
        d = 1 if x > 540 else -1
        ctx.save()
        ctx.translate(x + d * 420 * fly * fly, y - 520 * fly * fly)
        ctx.rotate(d * 2.2 * fly)
        ctx.scale(s * (1 - 0.5 * fly), s * (1 - 0.5 * fly))
        body = mix(hexc("#7E2A3C"), hexc("#A8A098"), 0.8 * q)
        dark = mix(body, (0.05, 0.02, 0.04), 0.6)
        for sh in (1, 0):
            ctx.save()
            ctx.translate(10 * sh, 12 * sh)
            pts = [(-112, 0), (-92, -200), (-72, -400), (-104, -390), (-148, -430), (-164, -560), (-132, -686), (-36, -726), (36, -726), (132, -686), (164, -560), (148, -430), (104, -390), (72, -400), (92, -200), (112, 0)]
            if sh:
                rgba(ctx, (0.05, 0.03, 0.04), 0.35 * (1 - fly))
                ctx.move_to(*pts[0])
                [ctx.line_to(*q2) for q2 in pts[1:]]
                ctx.fill()
            else:
                form(ctx, pts, body, dark, (-100, -700), (100, 0), k=0.1, w=3, edge=pc.PAPER)
                form(ctx, [(-74, -404), (74, -404), (94, -200), (112, -4), (-112, -4), (-94, -200)], mix(GOLD_L, (0.75, 0.73, 0.7), q), mix(GOLD_D, (0.4, 0.38, 0.38), q), (-100, 0), (110, 0), k=0.06, w=2)
                for e in (-1, 1):
                    line(ctx, [(e * 96, -640), (e * 104, -420)], dark, 7)
                circle(ctx, 0, -790, 74, mix(hexc("#C88A5C"), hexc("#B0A8A0"), 0.8 * q))
                form(ctx, [(-78, -810), (-84, -900), (-44, -870), (0, -960), (44, -870), (84, -900), (78, -810)], mix(GOLD_L, (0.8, 0.8, 0.8), q), mix(GOLD_D, (0.4, 0.4, 0.4), q),
                     (0, -960), (0, -810), k=0.03, w=2)
            ctx.restore()
        ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: the empty throne in its shaft of light, he already half in it; BETA: close, hand on the lion, mace on the shoulder."""

    def beats(self, d):
        return {"b": self.cue("BETA", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (0.42, "thud"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["b"]:
            u = _ease(tq / 0.5)
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.1, clamp(tq / b["b"])), k=0.1)
            singh_kaksh(ctx, tq, gx=410, gy=1490, gs=1.18)
            x, s = lerp(900, 800, u), 1.16
            piece(ctx, lambda: duryodhan(ctx, x, s, tq, joints=MACE, kinds=("fist", "fist"), mace=True, look=(-0.2, 0), feet=1740), x, tq, s=s, wide=1.25, feet=1740, seed=6)
            ctx.restore()
            pc.label(ctx, 540, 320, ["MAIN", "DURYODHAN", "HOON"], t + 0.3, red=("DURYODHAN",), size=98, seed=41)
        else:
            u = tq - b["b"]
            s = 1.0
            ctx.translate(*pc.shake(tq, b["b"], amp=10))
            pc.cam(ctx, 520, head_y(s) + 130, lerp(1.7, 1.95, clamp(u / 2.4)), k=1.0, ay=1080)
            singh_kaksh(ctx, tq, gx=330, gy=1640, gs=1.05)
            piece(ctx, lambda: duryodhan(ctx, 600, s, tq, joints=LIONARM, kinds=("open", "fist"), mace=True), 600, tq, s=s, wide=1.25, seed=6)
            ctx.restore()
            pc.label(ctx, 540, 320, ["SABSE", "BADA", "BETA"], u + 0.05, red=("BADA",), size=116, seed=42)
            pc.tear_in(ctx, u, col="#2A2150")
        pc.grain(ctx)


class Raaj(Cued):
    """The crown floats over the elder's closed eyes; ISLIYE: it crosses to the younger brother."""

    def beats(self, d):
        return {"n": self.cue("NETRAHEEN", d * 0.3), "i": self.cue("ISLIYE", d * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["n"], "thud"), (b["i"] + 0.1, "whoosh"), (b["i"] + 1.1, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        q = _ease((tq - b["i"] - 0.1) / 1.0)
        near = _ease((tq - b["n"]) / 0.4) * (1 - _ease((tq - b["i"]) / 0.4))
        ctx.save()
        pc.cam(ctx, lerp(540, 320, near), lerp(1060, 900, near), lerp(1.04, 1.7, near), k=0.75 * near, ay=1080)
        chhajja(ctx, tq)
        s = 1.08
        piece(ctx, lambda: dhrita(ctx, 300, s, tq, mood="calm" if q < 0.5 else "hollow", feet=FG + 40), 300, tq, s=s, feet=FG + 40, seed=4)
        piece(ctx, lambda: pandu(ctx, 780, s, tq, mood="calm" if q < 1 else "smile", feet=FG + 40), 780, tq, s=s, feet=FG + 40, seed=5)
        dimmer = 0.35 * q
        if dimmer > 0:
            g = cairo.LinearGradient(80, 0, 620, 0)
            g.add_color_stop_rgba(0, 0.05, 0.08, 0.2, dimmer)
            g.add_color_stop_rgba(1, 0.05, 0.08, 0.2, 0)
            ctx.set_source(g)
            ctx.rectangle(-400, -400, 1100, 2800)
            ctx.fill()
        cx = lerp(300, 780, q)
        cy = lerp(690, 762, q) - 110 * math.sin(math.pi * q) + 8 * math.sin(tq * 3) * (1 - q)
        glow(ctx, cx, cy - 30, 190, GOLD_A, 0.8)
        pc.cutout(ctx, lambda: crown(ctx, cx, cy, 1.0, rot=0.18 * math.sin(math.pi * q), cushion=False, stone="#D8323E"), edge=5)
        ctx.restore()
        if tq < b["n"]:
            pc.label(ctx, 540, 320, ["PITA", "BADE", "BHAI"], t - 0.02, red=("BADE",), size=120, seed=43)
        elif tq < b["i"]:
            pc.label(ctx, 540, 320, ["PAR", "NETRAHEEN"], t - b["n"], red=("NETRAHEEN",), size=130, seed=44)
        else:
            pc.label(ctx, 540, 320, ["RAAJ", "CHHOTE", "BHAI", "KO"], t - b["i"], red=("CHHOTE",), size=98, seed=45)
        pc.tear_in(ctx, t, col="#141030")
        pc.grain(ctx)


class Bachpan(Cued):
    """The boy reaches for a seat he cannot climb; HAK: the shadow of a crowned man rises behind it."""

    def beats(self, d):
        return {"h": self.cue("HAK", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["h"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        up = _ease((tq - b["h"]) / 0.9)
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        singh_kaksh(ctx, tq, lit=0.65, seat=False, gx=400)
        if up > 0:                                            # the grown shadow on the back wall
            ctx.save()
            ctx.rectangle(-300, -300, W + 600, 1700)
            ctx.clip()
            y = lerp(2300, 1640, up)
            glow(ctx, 850, 800, 420, hexc("#E0384E"), 0.55 * up)
            m.silhouette(ctx, lambda: purush(ctx, 850, y, 1.24, 0.4, "duryodhan", joints=((-176, -600), (-84, -480), (176, -600), (84, -480))), hexc("#080412"), rim=hexc("#FF6A5A"))
            ctx.restore()
        pc.cutout(ctx, lambda: gaddi(ctx, 400, 1500, 0.92, 0.9), edge=6)
        pc.cutout(ctx, lambda: balak(ctx, 440, 1790, 1.02, tq), edge=6)
        ctx.restore()
        if tq < b["h"]:
            pc.label(ctx, 540, 320, ["BACHPAN", "SE"], t - 0.02, red=("BACHPAN",), size=126, seed=46)
        else:
            pc.label(ctx, 540, 320, ["MERA", "HAK", "CHHEENA"], t - b["h"], red=("HAK",), size=112, bg="#FFF2D0", seed=47)
        pc.tear_in(ctx, t, col="#E8D8C8")
        pc.grain(ctx)


class KarnaScene(Cued):
    """Every arm points at Karna; MAINE: the arms are gone, Duryodhan sets the crown on him."""

    def beats(self, d):
        return {"m": self.cue("MAINE", d * 0.56)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh")] + [(0.12 + 0.12 * k, "pop") for k in range(5)] + [(b["m"], "shankh"), (b["m"] + 0.75, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["m"]:
            pc.cam(ctx, 540, 1060, lerp(1.0, 1.12, clamp(tq / b["m"])), k=0.1)
            rangbhoomi(ctx, tq)
            dim(ctx, 0.30, (0.12, 0.02, 0.04))
            glow(ctx, 540, 1000, 380, (1, 0.95, 0.85), 0.4)
            piece(ctx, lambda: karna(ctx, 540, 1.02, tq), 540, tq, s=1.02, wide=1.1, seed=7)
            ungliyan(ctx, tq, tq)
            ctx.restore()
            pc.label(ctx, 540, 320, ["KARNA", "KA", "APMAAN"], t - 0.02, red=("APMAAN",), size=112, seed=48)
        else:
            u = tq - b["m"]
            q = _ease((u - 0.15) / 0.65)
            pc.cam(ctx, 540, 1010, lerp(1.12, 1.24, clamp(u / 2)), k=0.3, ay=1060)
            rangbhoomi(ctx, tq, warm=1.0)
            pc.rays(ctx, 720, 860, 22, 1300, "#FFE28A", "#FFF6D8", rot=tq * 0.2, a=0.35 * q)
            J = tuple((lerp(a[0], c[0], _ease(u / 0.3)), lerp(a[1], c[1], _ease(u / 0.3))) for a, c in zip(REST, CROWNING))
            feet_k, s = FG + 70, 0.98
            glow(ctx, 740, head_y(s, feet_k) - 52 * s, 240, GOLD_A, 0.8 * q)
            piece(ctx, lambda: karna(ctx, 740, s, tq, mood="hope" if q < 1 else "bhav", feet=feet_k), 740, tq, s=s, wide=1.1, feet=feet_k, seed=7)
            piece(ctx, lambda: duryodhan(ctx, 330, 1.08, tq, mood="smile", joints=J, kinds=("relaxed", "open"), look=(0.8, 0), feet=FG + 30), 330, tq, s=1.08, wide=1.25, feet=FG + 30, seed=6)
            top = head_y(s, feet_k) - 52 * s
            pc.cutout(ctx, lambda: crown(ctx, lerp(620, 740, q), lerp(top - 170, top, q), 0.98, rot=-0.2 * (1 - q), cushion=False, stone="#D8323E"), edge=5)
            ctx.restore()
            pc.label(ctx, 540, 320, ["MAINE", "RAAJA", "BANAYA"], u, red=("RAAJA",), size=112, seed=49)
            pc.tear_in(ctx, u, col="#7A1020")
        pc.tear_in(ctx, t, col="#241C48")
        pc.grain(ctx)


class Shanti(Cued):
    """Krishna's open palm; BOLE: the map, village by village; PAANCH GAON.: dawn over five roofs."""

    def beats(self, d):
        b = self.cue("BOLE", d * 0.2)
        return {"b": b, "p": self.cue("PAANCH GAON.", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        gap = max(0.2, (b["p"] - b["b"] - 0.7) / 5)
        return [(0.02, "shankh")] + [(b["b"] + 0.4 + gap * k, "ghanti" if k == 4 else "pop") for k in range(5)] + [(b["p"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["p"]:
            u = tq - b["b"]
            up = _ease(u / 0.45)
            gap = max(0.2, (b["p"] - b["b"] - 0.7) / 5)
            lit = 5 * clamp((u - 0.4) / (5 * gap)) + (0.0 if u < 0.4 else 0.6)
            pc.cam(ctx, 540, 1000, lerp(1.06, 1.14, clamp(tq / b["p"])), k=0.1)
            dharma_sabha(ctx, tq)
            J = ((-126, -570), (-110, -464), (150, -590), (214, -640))
            piece(ctx, lambda: m.krishna(ctx, 540, FG + lerp(40, -40, up), 1.12, tq, joints=J if up < 1 else ((-150, -600), (-214, -560), (150, -600), (214, -560)),
                                         kinds=("relaxed", "open") if up < 1 else ("open", "open"), halo=1.0), 540, tq, s=1.12, wide=1.2, feet=FG + 40, seed=3)
            if up > 0:
                pc.cutout(ctx, lambda: naksha(ctx, 540, lerp(2300, 1420, up), 1.0, lit), edge=7)
            ctx.restore()
            if u < 0:
                pc.label(ctx, 540, 320, ["PHIR", "KRISHNA", "AAYE"], t - 0.02, red=("KRISHNA",), size=112, seed=50)
            else:
                pc.label(ctx, 540, 320, ["BAS", "PAANCH", "GAON"], u, red=("PAANCH",), size=124, seed=51)
        else:
            u = tq - b["p"]
            pc.cam(ctx, 540, 1100, lerp(1.12, 1.0, _ease(u / 2.0)), k=0.1)
            bhor(ctx, tq)
            ctx.restore()
            pc.bits(ctx, tq, n=14, seed=52, cols=("#FFFFFF", "#FFF2D0"), fall=-40, drift=60, size=(6, 11), y1=1100)
            pc.label(ctx, 540, 320, ["YUDDH", "TAL", "JAATA"], u - 0.35, red=("TAL",), size=122, seed=53)
            pc.tear_in(ctx, u, col="#CDBE98")
        pc.tear_in(ctx, t, col="#DDB878")
        pc.grain(ctx)


class Sui(Cued):
    """He lifts one needle before his face; NOK: its point, huge, over a single crumb of earth that splits."""

    def beats(self, d):
        c = self.cue("SUI", d * 0.26)
        return {"s": c, "z": c + max(0.7, (d - c) * 0.36)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "shimmer"), (b["z"], "boom"), (b["z"] + 0.75, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["z"]:
            s = 1.0
            up = _ease((tq - 0.05) / 0.4)
            pc.cam(ctx, 540, head_y(s) + 70, lerp(2.2, 2.6, clamp(tq / b["z"])), k=1.0, ay=1080)
            ctx.set_source_rgb(*hexc("#5A0C1C"))
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
            pc.rays(ctx, 540, 860, 24, 1100, "#8A1428", "#3E0612", rot=tq * 0.15, a=0.9)
            J = tuple((lerp(a[0], c[0], up), lerp(a[1], c[1], up)) for a, c in zip(REST, NEEDLE))

            def front(c):
                needle(c, J[3][0] - 6, J[3][1] + 30, 215, ang=0.10, shine=0.5 if tq > b["s"] else 0.0)
                m.hand(c, J[3][0], J[3][1], -0.5, hp.D_SKIN, "fist", 1.0, 1)
            piece(ctx, lambda: duryodhan(ctx, 540, s, tq, mood="anger", joints=J, kinds=("fist", "fist"), front=front), 540, tq, s=s, seed=6)
            ctx.restore()
            pc.label(ctx, 540, 320, ["SUI", "KI", "NOK"], t - b["s"], red=("SUI",), size=140, seed=54)
        else:
            u = tq - b["z"]
            hit = _ease((u - 0.55) / 0.2)
            ctx.translate(*pc.shake(tq, b["z"] + 0.75, amp=14))
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.14, clamp(u / 2)), k=0.2)
            ctx.set_source_rgb(*hexc("#3E0612"))
            ctx.rectangle(-900, -900, W + 1800, H + 1800)
            ctx.fill()
            pc.rays(ctx, 540, 1330, 26, 1600, "#7A1020", "#2A040C", rot=tq * 0.1, a=0.9)
            glow(ctx, 540, 1330, 420, hexc("#FFB04A"), 0.5)
            for side in (-1, 1):                              # one clod of land with a hut, splitting under the point
                def clod(side=side):
                    ctx.save()
                    ctx.translate(540 + side * 46 * hit, 1400)
                    ctx.rotate(side * 0.10 * hit)
                    form(ctx, [(0, -54), (side * 120, -60), (side * 206, -34), (side * 190, 50), (side * 110, 140), (0, 190)], hexc("#A8683A"), hexc("#3A1C0C"), (0, -60), (0, 190), k=0.12, w=2)
                    form(ctx, [(0, -72), (side * 120, -80), (side * 212, -48), (side * 200, -14), (side * 90, -30), (0, -26)], hexc("#8AC84A"), hexc("#2E6A24"), (0, -80), (0, -14), k=0.14, w=1.6)
                    if side > 0:
                        hut(ctx, 118, -62, 0.95, 1 - hit)
                    else:
                        for k in range(3):
                            circle(ctx, -100 - 22 * k + 18, -118 + 12 * (k % 2), 27, hexc("#3E8A3A"))
                        line(ctx, [(-104, -100), (-104, -62)], hexc("#5A3A20"), 9)
                    ctx.restore()
                pc.cutout(ctx, clod, edge=6)
            pc.cutout(ctx, lambda: needle(ctx, 540, lerp(1050, 1345, hit), 1150, ang=0.0), edge=5)
            glow(ctx, 540, lerp(1050, 1345, hit), 120, (1, 0.96, 0.8), 0.9)
            ctx.restore()
            pc.label(ctx, 300, 330, ["ITNI", "BHI"], u - 0.05, size=112, seed=55)
            pc.label(ctx, 800, 420, ["NAHI!"], u - 0.6, red=("NAHI!",), size=170, bg="#FFF2D0", seed=56)
            pc.tear_in(ctx, u, col="#7A1020")
        pc.tear_in(ctx, t, col="#4A9060")
        pc.grain(ctx)


class BhaiGaye(Cued):
    """His brothers stand behind him; MERE: they tear loose and blow away; at the end he is on his knees alone."""

    def beats(self, d):
        return {"m": self.cue("MERE", d * 0.36)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom")] + [(b["m"] + 0.3 * k, "whoosh") for k in range(5)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = clamp((tq - b["m"]) / max(1.0, d - b["m"] - 0.5))
        ctx.save()
        pc.cam(ctx, 540, 1150, lerp(1.0, 1.12, clamp(tq / d)), k=0.2)
        rakh_maidan(ctx, tq)
        bhai_log(ctx, tq, g)
        knees = g > 0.72
        s = 1.10
        piece(ctx, lambda: duryodhan(ctx, 540, s, tq, mood="firm" if g < 0.4 else "hollow", joints=REST if not knees else KNEES, down=knees, feet=1780 if not knees else 1700,
                                     look=(0, 0) if not knees else (0, 0.7)), 540, tq, s=s, wide=1.1, feet=1780, seed=6)
        if knees:
            pc.cutout(ctx, lambda: gada(ctx, 830, 1700, 1.0, 1.35), edge=4)
        ctx.restore()
        pc.bits(ctx, tq, n=int(30 * g), seed=57, cols=("#7E2A3C", "#D8C8B0", "#A8A098"), fall=-160, drift=90, size=(8, 18))
        pc.label(ctx, 540, 320, ["USI", "ZIDD", "MEIN"], t - 0.02, red=("ZIDD",), size=122, seed=58)
        pc.label(ctx, 540, 480, ["SAARE", "BHAI", "GAYE"], t - b["m"], red=("SAARE",), size=104, bg="#FFF2D0", seed=59)
        pc.tear_in(ctx, t, col="#2A040C")
        pc.grain(ctx)


class Sawaal(Cued):
    """He has the throne at last, in an empty cracked hall; two shadows on the wall behind him."""

    def beats(self, d):
        return {"y": self.cue("YA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["y"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ya = _ease((tq - b["y"]) / 0.45)
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.08, clamp(tq / d)), k=0.1, ay=1100)
        singh_kaksh(ctx, tq, lit=0.55, seat=False, ruin=1.0)
        for sx, col, a in ((-1, (0.95, 0.70, 0.20), 1.0), (1, (0.62, 0.03, 0.09), ya)):
            if a <= 0:
                continue
            g = cairo.RadialGradient(540 + sx * 330, 900, 60, 540 + sx * 330, 900, 520)
            g.add_color_stop_rgba(0, *col, 0.75 * a)
            g.add_color_stop_rgba(1, *col, 0.0)
            ctx.set_source(g)
            ctx.rectangle(540 if sx > 0 else -400, 100, 940, 1290)
            ctx.fill()

        def shadow(x, evil):
            purush(ctx, x, 1660, 1.22, 0.3, "duryodhan", joints=((-150, -600), (-110, -480), (150, -600), (110, -480)))
            if evil:                                          # horns and claws
                for q in (-1, 1):
                    ctx.move_to(x + q * 50, 664)
                    ctx.curve_to(x + q * 160, 650, x + q * 176, 560, x + q * 124, 470)
                    ctx.curve_to(x + q * 126, 550, x + q * 92, 590, x + q * 26, 606)
                    ctx.close_path()
                    ctx.set_source_rgb(0, 0, 0)
                    ctx.fill()
        ctx.save()
        ctx.rectangle(-300, -300, W + 600, 1690)
        ctx.clip()
        m.silhouette(ctx, lambda: shadow(200, False), hexc("#1A0E1E"), rim=hexc("#FFD86A"))
        if ya > 0:
            ctx.push_group()
            m.silhouette(ctx, lambda: shadow(880, True), hexc("#12020A"), rim=hexc("#FF4A3A"))
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(ya)
        ctx.restore()
        pc.cutout(ctx, lambda: gaddi(ctx, 540, 1690, 0.86, 0.8), edge=6)
        piece(ctx, lambda: duryodhan(ctx, 540, 0.90, tq, mood="hollow", joints=ARMS_ON, kinds=("relaxed", "relaxed"), down=True, feet=1500), 540, tq, s=0.90, wide=1.1, feet=1720, seed=6)
        ctx.restore()
        pc.label(ctx, 270, 330, ["HAK?"], t - 0.05, size=150, seed=60)
        pc.label(ctx, 770, 400, ["AHANKAR?"], t - b["y"], red=("AHANKAR?",), size=122, bg="#FFF2D0", seed=61)
        pc.tear_in(ctx, t, col="#3A3434")
        pc.grain(ctx)


SCENES = [Hook, Raaj, Bachpan, KarnaScene, Shanti, Sui, BhaiGaye, Sawaal]
SCENE_CLASSES = {"hook": Hook, "raaj": Raaj, "bachpan": Bachpan, "karna": KarnaScene, "shanti": Shanti, "sui": Sui, "bhai": BhaiGaye, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Duryodhan Ne 5 Gaon Kyun Nahi Diye? Villain Ki Side 2 #shorts",
        "Duryodhan: Hak Ya Ahankar? Villain Ki Side 2 #shorts",
        "Duryodhan Aur Krishna: 5 Gaon Se Yuddh Tal Jaata #shorts",
    ],
    "thumb_text": "HAK YA AHANKAR",
    "queries": ["duryodhan ne 5 gaon", "duryodhan aur krishna", "duryodhan ki kahani"],
    "description": (
        "Duryodhan ne 5 gaon kyun nahi diye? Duryodhan ki kahani, uski apni zubaani.\n"
        "Villain Ki Side, Episode 2: Duryodhan aur Krishna ka shanti prastaav.\n\n"
        "Pita Dhritarashtra bade bhai the par netraheen, isliye raaj Pandu ko mila. Duryodhan ko laga uska hak chheena gaya. Usne Karna ko "
        "raaja banaya, par jab Krishna ne Pandavon ke liye sirf paanch gaon maange, usne sui ki nok jitni zameen dene se bhi mana kar diya.\n\n"
        "Srot: Mahabharat, Udyog Parva (Krishna ka shanti prastaav, paanch gaon, sui ki nok) aur Adi Parva (Pandu ka raaj, Karna ka abhishek). "
        "Duryodhan ki zubaani wala andaaz aur bachpan ka drishya kalpanik hai.\n\n"
        "Wah hak tha, ya ahankar? Comment mein likhiye."
    ),
    "tags": ["duryodhan", "duryodhan ki kahani", "duryodhan aur krishna", "paanch gaon mahabharat", "sui ki nok", "duryodhan karna dosti", "villain ki side",
             "mahabharat villain", "दुर्योधन की कहानी", "पांच गांव", "महाभारत", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahabharat", "#Duryodhan"],
    "pinned_comment": "Duryodhan: hak ya ahankar? Ek shabd mein likhiye. Aapke hisaab se uski sabse badi galti kya thi? 👇",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 70, 2.3, k=1.0, ay=1130)
    ctx.set_source_rgb(*hexc("#5A0C1C"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    pc.rays(ctx, 540, 860, 24, 1100, "#C82A34", "#4E0814", a=0.9)

    def front(c):
        needle(c, 60, -674, 215, ang=0.10, shine=0.6)
        m.hand(c, 66, -704, -0.5, hp.D_SKIN, "fist", 1.0, 1)
    piece(ctx, lambda: duryodhan(ctx, 540, s, tq, mood="anger", joints=NEEDLE, kinds=("fist", "fist"), front=front), 540, 0.0, s=s, seed=6)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.88)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 620)
    ctx.fill()
    for txt, y, size, c, sw in (("HAK YA", 200, 220, (1, 1, 1), 18), ("AHANKAR?", 410, 240, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["VILLAIN", "KI", "SIDE", "2"], 1.0, red=("VILLAIN",), size=92, seed=62)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
