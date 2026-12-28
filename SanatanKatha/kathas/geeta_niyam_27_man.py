"""28 Din, 28 Geeta Niyam - Day 27: Man Ko Kaabu Kaise Karein (~30 s, 7 scenes). PAPER CUT-OUT, sigma story.

Slot: Mon 28 Dec 2026. Day 26 ended with "kal ka niyam, man ko kaabu kaise karein" - this episode answers it with the
katha of Shukdev and Raja Janak: a brim-full bowl of milk, seven rounds of a dancing hall, not one drop spilt.
Length: ~30 s (user, 28 Dec 2026).

  1. hook   - Shukdev with the brimming katora, dancers on both sides; EK BOOND: extreme close, a drop swells on the rim
  2. bhej   - Vyas's ashram: Shukdev bows to his father; RAAJA JANAK: Janak on his throne in the Mithila hall
  3. shart  - Janak hands over the katora; SAAT: the hall from above, seven rings on the floor
  4. naach  - Dhol and dancers whirl past Shukdev as he walks; SHUKDEV KI: close on his eyes, the hall goes grey
  5. jeet   - Round 7 of 7, the milk still level; JANAK BOLE: the king steps down with folded hands
  6. shlok  - Gold: Krishna, the palm-leaf with Geeta 6.35; BHATKE: the mind-bird flies off and comes home on its thread
  7. sawaal - Close on Shukdev's smile: the question; KAL: the last niyam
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
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft, stroke

from kathas.angad_pair import _moustache
from kathas.eklavya_drona import _paper, jl
from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.ravan_kuber_1 import ashram, throne

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 27 MAN KO KAABU KAISE KAREIN SHUKDEV AUR RAJA JANAK"
OUTPUTS = {"edge": "geeta_niyam_27_man_short.mp4", "files": "geeta_niyam_27_man_short.mp4"}
MUSIC_STYLE = "puranik"
MUSIC_BPM = 84
MUSIC_SEED = 2728
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 33      # ~30 s (user, 28 Dec 2026)
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Swami Vivekananda, Karma-Yoga ch. VI 'Non-attachment is complete self-abnegation' (Complete Works vol. 1): Vyasa sends "
    "his son Shuka to King Janaka; amid music and dancing he carries 'a cup of milk, full to the brim' seven times round "
    "the hall and not a drop is spilt; Janaka: 'What your father has taught you, and what you have learned yourself, I can "
    "only repeat.' Read 28 Dec 2026 on ramakrishnavivekananda.info. The milk test was not traced to an older text.",
    "Bhagavad Gita 6.35: 'abhyasena tu kaunteya vairagyena cha grihyate' - the restless mind is held by practice and detachment.",
    "Bhagavad Gita 6.26: 'yato yato nishcharati...' - wherever the mind wanders, bring it back from there.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Shukdev with a brimming bowl between dancers; extreme close on a drop at the rim",
     "vo": [("build", [("दूध से लबालब कटोरा,", "DOODH SE LABAALAB KATORA,"),
                       ("चारों ओर नाच-गाना,", "CHAARON OR NAACH-GAANA,")], 0.06),
            ("punch", [("और शर्त— एक बूंद भी न गिरे!", "AUR SHART— EK BOOND BHI NA GIRE!")], 0.10)]},
    {"key": "bhej", "text": "", "visual": "Vyas sends his son from the ashram; Janak on the throne of Mithila",
     "vo": [("tell", [("व्यास जी ने पुत्र शुकदेव को,", "VYAAS JI NE PUTRA SHUKDEV KO,"),
                      ("राजा जनक के पास भेजा।", "RAAJA JANAK KE PAAS BHEJA.")], 0.08)]},
    {"key": "shart", "text": "", "visual": "Janak hands over the bowl; the hall from above with seven rings",
     "vo": [("low", [("जनक ने कटोरा थमाया—", "JANAK NE KATORA THAMAAYA—"),
                     ("सभा के सात चक्कर लगाओ!", "SABHA KE SAAT CHAKKAR LAGAAO!")], 0.08)]},
    {"key": "naach", "text": "", "visual": "Dhol and dancers whirl past; close on his eyes fixed on the bowl",
     "vo": [("fast", [("ढोल बजे, नर्तकियां नाचीं...", "DHOL BAJE, NARTAKIYAAN NAACHIN...")], 0.08),
            ("low", [("पर शुकदेव की आंखें, कटोरे से हटी ही नहीं।", "PAR SHUKDEV KI AANKHEN, KATORE SE HATI HI NAHI.")], 0.08)]},
    {"key": "jeet", "text": "", "visual": "Seven of seven, the milk still level; Janak folds his hands to him",
     "vo": [("punch", [("सात चक्कर पूरे, एक बूंद भी नहीं गिरी!", "SAAT CHAKKAR POORE, EK BOOND BHI NAHI GIRI!")], 0.08),
            ("low", [("जनक बोले— तुम्हें सिखाने को, कुछ बचा ही नहीं।", "JANAK BOLE— TUMHEN SIKHAANE KO, KUCHH BACHA HI NAHI.")], 0.10)]},
    {"key": "shlok", "text": "", "visual": "Krishna in gold with Gita 6.35; the mind-bird flies off and is drawn home",
     "vo": [("awe", [("गीता कहती है— मन अभ्यास और वैराग्य से वश में होता है।", "GEETA KEHTI HAI— MAN ABHYAAS AUR VAIRAAGYA SE VASH MEIN HOTA HAI."),
                     ("भटके, तो वापस लौटा लाओ।", "BHATKE, TO WAPAS LAUTA LAAO.")], 0.08)]},
    {"key": "sawaal", "text": "", "visual": "Close on Shukdev's smile; the question; tomorrow the last niyam",
     "vo": [("ask", [("आपका मन सबसे ज़्यादा कहां भटकता है?", "AAPKA MAN SABSE ZYAADA KAHAN BHATAKTA HAI?"),
                     ("कल— आखिरी नियम।", "KAL— AAKHRI NIYAM.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"BOOND": hexc("#82C4FF"), "MAN": GOLD_A, "KATORA": GOLD_A, "SHUKDEV": hexc("#FFB06A"), "BHATKE": hexc("#FF8A80")})

# ============================================================ framing + cast
FG = 1660
INK = hexc("#120A0A")


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


SK_SKIN = (hexc("#F6CBA0"), hexc("#D0946A"), hexc("#7A4828"))
SK_ROBE = (hexc("#FFB45A"), hexc("#EE7A1E"), hexc("#8A3806"))
VY_SKIN = (hexc("#9A6A4C"), hexc("#6A4028"), hexc("#2E180C"))
VY_ROBE = (hexc("#FFF4DC"), hexc("#DCC79A"), hexc("#7A6236"))
JN_SKIN = (hexc("#EDBE90"), hexc("#C0865A"), hexc("#683E20"))
JN_ROBE = (hexc("#F0607A"), hexc("#B01E48"), hexc("#4E061E"))
DH_SKIN = (hexc("#C08A60"), hexc("#8A5634"), hexc("#402210"))
DH_ROBE = (hexc("#FFE27A"), hexc("#E0A020"), hexc("#7A4C04"))
NT_SKIN = (hexc("#E8B488"), hexc("#BC7E52"), hexc("#683A1E"))
NA_SARI = (hexc("#5AD8D0"), hexc("#0E8E90"), hexc("#043C44"))
NB_SARI = (hexc("#FF8AC0"), hexc("#D0287A"), hexc("#5A0632"))
NA_BL = (hexc("#FFC24A"), hexc("#D8801A"), hexc("#6A3404"))
NB_BL = (hexc("#8AD86A"), hexc("#3E8E2E"), hexc("#143E0E"))


def _bun(ctx, hi, lo, y=-104, r=26):
    form(ctx, [(-r, y + 14), (-r - 2, y - 8), (0, y - r - 6), (r + 2, y - 8), (r, y + 14), (0, y + 24)], hi, lo, (-r, y - r), (r, y + 20), k=0.18, w=1.1)
    for k in range(5):
        circle(ctx, -20 + 10 * k, y + 20 - 2 * math.sin(math.pi * k / 4), 5, hexc("#7A3E1A"))


def head_shuk(ctx, t):
    """Shukdev: a clean-faced young muni, black jata in one high bun, loose side locks, a slim sandal U tilak."""
    hi, lo = hexc("#3E2C26"), INK
    for d in (-1, 1):
        form(ctx, [(d * 40, -40), (d * 54, -20), (d * 58, 30), (d * 50, 74), (d * 44, 40), (d * 45, 0)], hi, lo, (-50, -40), (58, 70), k=0.16, w=1)
    form(ctx, [(-49, -8), (-54, -42), (-34, -76), (0, -88), (34, -76), (54, -42), (49, -8), (40, -32), (20, -48), (0, -54), (-20, -48), (-40, -32)],
         hi, lo, (-40, -80), (44, -10), k=0.15, w=1.1)
    _bun(ctx, hi, lo)
    for d in (-1, 1):
        line(ctx, [(d * 6, -46), (d * 5, -22)], hexc("#F8E6BC"), 3.4)
    circle(ctx, 0, -20, 4, hexc("#D81E24"))


def head_vyas(ctx, t):
    """Ved Vyas: dark skin, silver jata piled high, a long silver beard, three sandal lines."""
    hi, lo = hexc("#E4E0DA"), hexc("#7E7A80")
    form(ctx, [(-42, 8), (-44, 52), (-28, 110), (0, 150), (28, 110), (44, 52), (42, 8), (26, 32), (10, 40), (0, 41), (-10, 40), (-26, 32)],
         hi, lo, (-40, 10), (40, 150), k=0.14, w=1.1)
    for k in range(-3, 4):
        ctx.move_to(k * 9, 52)
        ctx.curve_to(k * 10, 74, k * 7, 100, k * 4, 128)
        stroke(ctx, hexc("#8A8690"), 1.5, 0.6)
    for d in (-1, 1):
        form(ctx, [(0, 16), (d * 14, 13), (d * 32, 24), (d * 36, 42), (d * 20, 29), (0, 25)], hi, lo, (0, 10), (0, 42), w=0.7)
    m.fringe(ctx, hi, lo)
    form(ctx, [(-38, -56), (-50, -86), (-34, -112), (0, -120), (34, -112), (50, -86), (38, -56)], hi, lo, (-40, -120), (40, -56), k=0.2, w=1.2)
    _bun(ctx, hi, lo, y=-132, r=24)
    for k in range(3):
        line(ctx, [(-22, -40 + 7 * k), (22, -40 + 7 * k)], hexc("#FFF2D8"), 3)


def head_janak(ctx, t):
    """Raja Janak: salt-and-pepper beard, a red vertical tilak, pearl ear-rings, a tall crown with a ruby."""
    hi, lo = hexc("#8E868A"), hexc("#3A3238")
    form(ctx, [(-41, 8), (-40, 38), (-28, 64), (0, 84), (28, 64), (40, 38), (41, 8), (28, 28), (12, 40), (0, 42), (-12, 40), (-28, 28)],
         hi, lo, (-40, 10), (40, 84), k=0.14, w=1.1)
    for k in (-2, 0, 2):
        line(ctx, [(k * 9, 52), (k * 7, 74)], hexc("#E8E4E4"), 2.2, 0.8)
    _moustache(ctx, col=hexc("#5A5054"), big=0.9)
    m.fringe(ctx, hi, lo)
    line(ctx, [(0, -40), (0, -18)], hexc("#D81E24"), 6)
    for d in (-1, 1):
        circle(ctx, d * 52, 26, 8, hexc("#FFFBF0"))
        circle(ctx, d * 52, 40, 5, GOLD_L)
    mukut(ctx, h=126, stone="#D81E3A")


def head_dholi(ctx, t):
    """The dhol player: red turban with a tail, thick black moustache."""
    _moustache(ctx, big=1.2)
    form(ctx, [(44, -40), (74, -20), (82, 40), (66, 44), (56, 4)], hexc("#E8483A"), hexc("#7A1010"), (44, -40), (80, 40), k=0.15, w=1.1)
    form(ctx, [(-55, -22), (-62, -60), (-36, -96), (4, -102), (42, -92), (62, -56), (55, -22), (28, -42), (0, -46), (-28, -42)],
         hexc("#F0604A"), hexc("#8A1414"), (-50, -100), (50, -20), k=0.18, w=1.4)
    for k in range(3):
        line(ctx, [(-48, -42 - 14 * k), (0, -58 - 14 * k), (50, -42 - 14 * k)], hexc("#FFD43A"), 3, 0.8)


def _dancer_head(ctx, sari, flower):
    """No pallu over the head: centre-parted black hair, a gajra, maang-tikka and long jhumkas."""
    form(ctx, [(-50, 6), (-58, -30), (-46, -70), (0, -90), (46, -70), (58, -30), (50, 6), (44, -22), (26, -46), (0, -58), (-26, -46), (-44, -22)],
         hexc("#3E2A30"), p.HAIR, (-50, -80), (50, 0), k=0.15, w=1.1)
    circle(ctx, 0, -96, 22, p.HAIR)
    for k in range(9):
        an = math.pi * k / 8
        circle(ctx, -34 * math.cos(an), -86 - 26 * math.sin(an), 8, hexc("#FFFDF4") if k % 2 else hexc(flower))
    line(ctx, [(0, -76), (0, -46)], GOLD, 3)
    gem(ctx, 0, -40, 6, hexc("#D81E3A"))
    circle(ctx, 0, -22, 4, hexc("#D81E24"))
    for d in (-1, 1):
        circle(ctx, d * 50, 20, 6, GOLD_L)
        form(ctx, [(d * 50 - 9, 40), (d * 50, 24), (d * 50 + 9, 40)], GOLD_L, GOLD_D, (0, 24), (0, 40), w=0.8)


for _n, _sk, _h, _s, _b in (("shuk", SK_SKIN, head_shuk, p.SARI, p.BLOUSE), ("vyas27", VY_SKIN, head_vyas, p.SARI, p.BLOUSE),
                            ("janak27", JN_SKIN, head_janak, p.SARI, p.BLOUSE), ("dholi", DH_SKIN, head_dholi, p.SARI, p.BLOUSE),
                            ("nartaki_a", NT_SKIN, lambda c, t: _dancer_head(c, NA_SARI, "#FF9A2A"), NA_SARI, NA_BL),
                            ("nartaki_b", NT_SKIN, lambda c, t: _dancer_head(c, NB_SARI, "#E8304A"), NB_SARI, NB_BL)):
    p.CAST[_n] = (_sk, _s, _b)
    p.HEADS[_n] = _h
p.WOMEN.update({"nartaki_a", "nartaki_b"})

STAND = ((-126, -570), (-110, -464), (126, -570), (110, -464))
BLESS = ((-126, -570), (-110, -464), (132, -620), (150, -748))
CARRY = ((-128, -560), (-88, -578), (128, -560), (88, -578))          # both hands under the katora
GIVE = ((-126, -590), (60, -580), (150, -600), (236, -590))           # holding the katora out to +x
OPEN = ((-126, -570), (-110, -464), (170, -610), (250, -560))
DANCE = (((-170, -760), (-90, -930), (180, -640), (290, -720)), ((-180, -640), (-290, -720), (170, -760), (90, -930)))


def katora(ctx, x, y, s, tq, wob=1.0, shine=0.0):
    """Silver katora, brim-full of milk: the surface swells above the rim and quivers but does not spill."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-78, -20), (-70, 14), (-40, 44), (0, 52), (40, 44), (70, 14), (78, -20)], hexc("#F2F5FA"), hexc("#6A7284"), (-60, -20), (60, 50), k=0.14,
         w=2, blobs=[(-36, 10, 16, 22, (1, 1, 1), 0.9)])
    for k in range(-4, 5):
        circle(ctx, k * 15, 12 - 0.5 * k * k, 3.4, hexc("#8A92A6"))
    form(ctx, [(-28, 46), (28, 46), (36, 62), (-36, 62)], hexc("#E0E5EE"), hexc("#5E6678"), (0, 46), (0, 62), k=0.05, w=1.4)
    tilt = 0.05 * wob * math.sin(tq * 7)
    for rx, ry, c in ((84, 20, hexc("#5E6678")), (80, 17, hexc("#E8ECF4"))):
        ctx.save()
        ctx.translate(0, -20)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        rgba(ctx, c)
        ctx.fill()
    ctx.save()
    ctx.translate(0, -25)
    ctx.rotate(tilt)
    ctx.scale(76, 16)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.set_source_rgb(*hexc("#FFFDF6"))
    ctx.fill()
    for k in range(2):
        q = (tq * 0.7 + 0.5 * k) % 1
        ctx.save()
        ctx.translate(0, -25)
        ctx.rotate(tilt)
        ctx.scale(70 * q + 2, 14 * q + 0.5)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        stroke(ctx, hexc("#C8D2E0"), 2, 0.7 * (1 - q))
    soft(ctx, -26, -29, 22, 5, (1, 1, 1), 0.9)
    ctx.restore()


def shuk(ctx, x, s, t, mood="calm", joints=CARRY, kinds=("relaxed", "relaxed"), flip=False, feet=FG, bowl=True, down=False, look=(0, 0.8), wob=1.0):
    def front(c):
        if bowl:
            katora(c, 0, -606, 1.0, t, wob)
        elif kinds[0] is None:
            m.joined_hands(c, 0, joints[1][1] - 10, SK_SKIN, 1.1)
    purush(ctx, x, feet, s, t, "shuk", mood=mood, robe=SK_ROBE, border=hexc("#FFE08A"), joints=joints, kinds=kinds, flip=flip, front=front, down=down,
           look=look)


def vyas(ctx, x, s, t, mood="calm", joints=BLESS, kinds=("relaxed", "open"), flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "vyas27", mood=mood, robe=VY_ROBE, border=hexc("#C8641E"), joints=joints, kinds=kinds, flip=flip)


def janak(ctx, x, s, t, mood="calm", joints=STAND, kinds=("relaxed", "relaxed"), flip=False, feet=FG, down=False, bowl=False):
    def front(c):
        m.belt(c, half=66)
        for r, w in ((46, 9), (76, 7)):
            m.haar(c, r, w, beads=11)
        if bowl:
            katora(c, 148, -630, 1.0, t, 0.6)
        if kinds[0] is None:
            m.joined_hands(c, 0, joints[1][1] - 10, JN_SKIN, 1.1)
    purush(ctx, x, feet, s, t, "janak27", mood=mood, robe=JN_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, front=front, down=down)


def dholi(ctx, x, s, t, flip=False, feet=FG):
    beat = math.sin(t * 16)

    def front(c):
        line(c, [(-70, -720), (-120, -560)], hexc("#B3202A"), 10)
        line(c, [(70, -720), (120, -560)], hexc("#B3202A"), 10)
        form(c, [(-130, -590), (-60, -620), (60, -620), (130, -590), (130, -450), (60, -420), (-60, -420), (-130, -450)], hexc("#E88A3A"), hexc("#6A2A08"),
             (0, -620), (0, -420), k=0.1, w=2)
        for k in range(6):
            line(c, [(-122 + 44 * k, -596), (-100 + 44 * k, -444)], hexc("#FFF0C8"), 4)
        for d in (-1, 1):
            c.save()
            c.translate(d * 132, -520)
            c.scale(24, 74)
            c.arc(0, 0, 1, 0, math.tau)
            c.restore()
            rgba(c, hexc("#F6E4C0"))
            c.fill_preserve()
            stroke(c, hexc("#7A3A10"), 4)
            hy = -540 + d * 34 * beat
            m.hand(c, d * 172, hy + 30, -d * 1.1, DH_SKIN, "open", 1.25, side=d)
    purush(ctx, x, feet, s, t, "dholi", mood="joy", robe=DH_ROBE, border=hexc("#C8301E"), flip=flip, front=front,
           joints=((-150, -600), (-172, -520 - 34 * beat), (150, -600), (172, -520 + 34 * beat)), kinds=(None, "relaxed"))


def nartaki(ctx, x, s, t, who="a", feet=FG):
    """One dancer: the raised arm changes side on the beat."""
    u = 0.5 + 0.5 * math.sin(t * 5 + (0 if who == "a" else 1.6))
    ctx.save()
    ctx.translate(x, feet)
    ctx.rotate(0.07 * math.sin(t * 5 + (0 if who == "a" else 1.6)))
    p.maa(ctx, 0, 0, s, t * 2.2, pose="stand", mood="smile", who="nartaki_" + who, joints=jl(DANCE[0], DANCE[1], u), kinds=("open", "open"))
    ctx.restore()


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w, hgt = 330 * s * wide, 1060 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - hgt, 2 * w, hgt + 60))


# ============================================================ paper worlds
def _fish(ctx, x, y, s, d, col):
    """A Mithila (Madhubani) fish: double outline, scales, one big eye."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * d, s)
    form(ctx, [(-60, 0), (-30, -30), (20, -30), (56, 0), (20, 30), (-30, 30)], hexc(col), mix(hexc(col), INK, 0.3), (0, -30), (0, 30), k=0.18, w=4)
    form(ctx, [(-54, 0), (-92, -28), (-80, 0), (-92, 28)], hexc(col), mix(hexc(col), INK, 0.3), (0, -28), (0, 28), k=0.08, w=4)
    for k in range(4):
        ctx.new_sub_path()
        ctx.arc(-30 + 16 * k, 0, 18, -1.0, 1.0)
        stroke(ctx, INK, 2.6)
    circle(ctx, 36, -6, 8, (1, 1, 1))
    circle(ctx, 37, -6, 4, INK)
    ctx.restore()


def _lotus(ctx, x, y, r, col):
    for k in range(8):
        an = k * math.tau / 8
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(an)
        form(ctx, [(0, 0), (r * 0.26, -r * 0.6), (0, -r), (-r * 0.26, -r * 0.6)], hexc(col), mix(hexc(col), INK, 0.25), (0, -r), (0, 0), k=0.14, w=2.6)
        ctx.restore()
    circle(ctx, x, y, r * 0.26, hexc("#FFD43A"))


def mithila(ctx, tq, dx=0.0, grey=0.0):
    """Raja Janak's hall: lime-washed walls painted with Mithila fishes and lotuses, clay-red arches, hanging lamps. dx pans it."""
    ctx.set_source_rgb(*hexc("#F6E2B8"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    step_ = 460
    k0 = int(math.floor((dx - 700) / step_))
    for k in range(k0, k0 + 7):
        cx = k * step_ - dx + 310

        def arch(sh, cx=cx):
            ctx.move_to(cx - 140, 1470)
            ctx.line_to(cx - 140, 960)
            ctx.curve_to(cx - 140, 820, cx - 40, 790, cx, 720)
            ctx.curve_to(cx + 40, 790, cx + 140, 820, cx + 140, 960)
            ctx.line_to(cx + 140, 1470)
            ctx.close_path()
            if sh:
                ctx.set_source_rgba(0.15, 0.05, 0, 0.4)
            else:
                g = cairo.LinearGradient(0, 720, 0, 1470)
                g.add_color_stop_rgb(0, *hexc("#3A2A6A"))
                g.add_color_stop_rgb(1, *hexc("#E0784A"))
                ctx.set_source(g)
            ctx.fill_preserve()
            if not sh:
                stroke(ctx, hexc("#A83A1E"), 18)
            else:
                ctx.new_path()
        _paper(ctx, arch)
        px = cx + step_ / 2

        def pillar(sh, px=px):
            ctx.rectangle(px - 40, 660, 80, 860)
            rgba(ctx, (0.15, 0.05, 0), 0.4) if sh else rgba(ctx, hexc("#C8502A"))
            ctx.fill()
        _paper(ctx, pillar)
        for y in range(740, 1460, 120):
            _lotus(ctx, px, y, 30, "#FFE4B0")
        sw = 12 * math.sin(tq * 1.8 + k)
        line(ctx, [(cx, 640), (cx + sw, 770)], hexc("#7A4A16"), 5)
        glow(ctx, cx + sw, 800, 150, hexc("#FFC24A"), 0.55 * (1 - grey))
        form(ctx, [(cx + sw - 34, 780), (cx + sw + 34, 780), (cx + sw + 20, 812), (cx + sw - 20, 812)], GOLD_L, GOLD_D, (0, 780), (0, 812), k=0.1, w=1.4)
        m_flame = 26 + 5 * math.sin(tq * 14 + k)
        form(ctx, [(cx + sw - 10, 780), (cx + sw, 780 - m_flame), (cx + sw + 10, 780)], hexc("#FFF0A0"), hexc("#FF8A1E"), (0, 750), (0, 780), k=0.16, w=0.6)
    rgba(ctx, hexc("#A83A1E"))                                 # the painted frieze under the ceiling
    ctx.rectangle(-900, -900, W + 1800, 1400)
    ctx.fill()
    rgba(ctx, hexc("#FFF0CC"))
    ctx.rectangle(-900, 510, W + 1800, 130)
    ctx.fill()
    for y in (504, 646):
        line(ctx, [(-900, y), (W + 900, y)], INK, 5)
        line(ctx, [(-900, y + (12 if y < 600 else -12)), (W + 900, y + (12 if y < 600 else -12))], INK, 2.5)
    f0 = int(math.floor((dx - 700) / 230))
    for k in range(f0, f0 + 13):
        x = k * 230 - dx + 100
        if k % 2:
            _lotus(ctx, x, 575, 44, "#E8486A")
        else:
            _fish(ctx, x, 575, 0.85, 1 if k % 4 else -1, ("#2E9E8A", "#F0962A")[(k // 2) % 2])
    pc.torn_layer(ctx, 1470, "#C87A4A", seed=271, amp=5, jag=4, shadow=0.4)
    pc.torn_layer(ctx, 1590, "#A8502E", seed=272, amp=5, jag=4, shadow=0.35)
    for k in range(-2, 9):                                     # alpana along the floor
        x = k * 200 - (dx * 1.25) % 200
        _lotus(ctx, x, 1800, 52, "#FFF0D0")
    if grey > 0:
        ctx.set_source_rgba(0.10, 0.09, 0.14, 0.72 * grey)
        ctx.rectangle(-900, -900, W + 1800, H + 1800)
        ctx.fill()


def hall_top(ctx, tq, done):
    """The hall seen from above: a great alpana, the audience round it, a seven-ring path that fills in as he goes."""
    ctx.set_source_rgb(*hexc("#A8502E"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    cx, cy = 540, 1100
    pc.disc(ctx, cx, cy, 520, "#C87A4A")
    pc.disc(ctx, cx, cy, 460, "#F6E2B8")
    for k in range(24):
        an = k * math.tau / 24
        _lotus(ctx, cx + 490 * math.cos(an), cy + 490 * math.sin(an), 26, "#FFF0D0")
    _lotus(ctx, cx, cy, 96, "#E8486A")
    for r in range(7):
        R = 140 + 46 * r
        ctx.new_sub_path()
        ctx.arc(cx, cy, R, 0, math.tau)
        stroke(ctx, hexc("#D8B888"), 9)
        q = clamp(done * 7 - r)
        if q > 0:
            ctx.new_sub_path()
            ctx.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + math.tau * q)
            stroke(ctx, hexc("#E8501E"), 14)
    i = min(6, int(done * 7))
    an, R = -math.pi / 2 + math.tau * (done * 7 - i), 140 + 46 * i
    sx, sy = cx + R * math.cos(an), cy + R * math.sin(an)

    def top():                                                 # Shukdev from above: shoulders, jata, the white bowl ahead
        ctx.save()
        ctx.translate(sx, sy)
        ctx.rotate(an + math.pi)
        ctx.scale(1.3, 1.3)
        form(ctx, [(-52, -14), (0, -26), (52, -14), (52, 16), (0, 26), (-52, 16)], SK_ROBE[0], SK_ROBE[2], (0, -26), (0, 26), k=0.2, w=2)
        circle(ctx, 0, 0, 24, INK)
        circle(ctx, 0, 4, 11, hexc("#4A342C"))
        circle(ctx, 0, -48, 24, hexc("#7A8296"))
        circle(ctx, 0, -48, 20, hexc("#FFFDF6"))
        ctx.restore()
    pc.cutout(ctx, top, edge=6)


def golden(ctx, tq, a=1.0):
    pc.paper_sky(ctx, (hexc("#3A1A08"), hexc("#8A4A14"), hexc("#E09A3A"), hexc("#FFE08A")), seed=274, top=100, span=1100)
    pc.rays(ctx, 540, 760, 22, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.35 * a)


def taalpatra(ctx, x, y, s, g):
    """Two palm-leaf strips on a red thread with the verse of Gita 6.35."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k, txt in enumerate(("ABHYAASENA TU KAUNTEYA", "VAIRAAGYENA CHA GRIHYATE")):
        yy = 124 * k
        form(ctx, [(-440, yy - 50), (440, yy - 54), (452, yy + 48), (-448, yy + 52)], mix(hexc("#F0D8A0"), hexc("#FFF2C0"), g), hexc("#C89A54"),
             (0, yy - 50), (0, yy + 50), k=0.03, w=2)
        text(ctx, txt, 0, yy, 64, hexc("#5A1E0A"), font=CAPTION_FONT, bold=False)
    for d in (-1, 1):
        line(ctx, [(d * 414, -90), (d * 414, 214)], hexc("#C81E24"), 6)
    ctx.restore()


def mind_bird(ctx, x, y, s, tq, flip=False):
    """The wandering mind: a white-and-blue paper bird."""
    f = math.sin(tq * 14)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    form(ctx, [(-10, 0), (-70, -30 - 60 * f), (-110, -20 - 90 * f), (-50, 16)], hexc("#A8D8FF"), hexc("#2A6AB0"), (0, -80), (0, 20), k=0.14, w=1.8)
    form(ctx, [(-90, 24), (-140, 10), (-130, 46), (-60, 34), (10, 34), (60, 6), (84, -8), (58, -30), (24, -22), (-20, 4)], (1, 1, 1), hexc("#8AB4E0"), (0, -30), (0, 40),
         k=0.15, w=1.8)
    form(ctx, [(20, 2), (-30, -44 - 70 * f), (-64, -40 - 110 * f), (-40, 14)], hexc("#D8F0FF"), hexc("#4A8ACE"), (0, -90), (0, 20), k=0.14, w=1.8)
    form(ctx, [(82, -14), (112, -4), (80, 2)], hexc("#FFB43A"), hexc("#C86A10"), (0, -14), (0, 2), w=1)
    circle(ctx, 60, -14, 5, INK)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: Shukdev, the brimming katora, dancers whirling on both sides; SHART: extreme close, a drop swells on the rim."""

    def beats(self, d):
        return {"b": self.cue("EK BOOND", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["b"], "thud"), (b["b"] + 0.7, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["b"]:
            ctx.save()
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.06, clamp(tq / b["b"])), k=0.2)
            mithila(ctx, tq)
            for x, w, sd in ((240, "a", 5), (840, "b", 6)):
                piece(ctx, lambda x=x, w=w: nartaki(ctx, x, 0.66, tq, w, feet=1560), x, tq, s=0.66, wide=1.2, feet=1560, seed=sd)
            glow(ctx, 540, 1080, 340, (1, 0.96, 0.8), 0.45)
            piece(ctx, lambda: shuk(ctx, 540, 1.06, tq, mood="firm", feet=FG + 90), 540, tq, s=1.06, feet=FG + 90, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["LABAALAB", "KATORA"], t + 0.3, red=("LABAALAB",), size=108, seed=1)
        else:
            u = tq - b["b"]
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.12, clamp(u / 1.8)), k=0.0)
            mithila(ctx, tq, grey=0.75)
            for x, w, sd in ((230, "a", 5), (850, "b", 6)):
                piece(ctx, lambda x=x, w=w: nartaki(ctx, x, 0.62, tq, w, feet=1240), x, tq, s=0.62, wide=1.2, feet=1240, seed=sd, a=0.55)
            glow(ctx, 540, 1080, 560, (1, 0.95, 0.8), 0.5)

            def hands():
                for dd in (-1, 1):
                    m.arm(ctx, (540 + dd * 640, 1960), (540 + dd * 520, 1640), (540 + dd * 350, 1330), SK_SKIN, r=(120, 100, 66), kind="relaxed", side=dd,
                          hs=5.2, bangle=False, armlet=False)
                katora(ctx, 540, 1200, 4.4, tq, 1.2)
            pc.cutout(ctx, hands, edge=8)
            q = _ease((u - 0.2) / 0.9)                          # the drop swells over the rim and holds
            if q > 0:
                dy = 1120 + 150 * q
                form(ctx, [(820, 1092), (850, 1122), (852, dy - 40 * q), (836, dy), (862, dy + 36 * q), (888, dy), (872, dy - 40 * q), (878, 1108), (876, 1080)],
                     (1, 1, 1), hexc("#8FB4E0"), (836, 1090), (890, dy + 30), k=0.16, w=4)
                soft(ctx, 854, dy - 4, 7, 12, (1, 1, 1), 1.0)
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(0.2, 0.4, 0.8), a=0.45)
            pc.label(ctx, 540, 330, ["EK", "BOOND"], u, red=("BOOND",), size=128, seed=2)
            pc.label(ctx, 540, 490, ["NA", "GIRE!"], u - 0.35, red=("NA",), size=104, bg="#FFF2D0", seed=3)
            pc.tear_in(ctx, u, col="#A83A1E")
        pc.grain(ctx)


class Bhej(Cued):
    """The ashram: Shukdev bows, Vyas blesses and sends him; RAAJA JANAK: the king on his throne in Mithila."""

    def beats(self, d):
        return {"j": self.cue("RAAJA JANAK", d * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["j"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["j"]:
            up = _ease(tq / 0.7)
            pc.cam(ctx, 540, 1080, lerp(1.12, 1.22, clamp(tq / b["j"])), k=0.2)
            ashram(ctx, tq)
            piece(ctx, lambda: vyas(ctx, 310, 0.98, tq, joints=jl(STAND, BLESS, up)), 310, tq, s=0.98, seed=4)
            piece(ctx, lambda: shuk(ctx, 760, 0.90, tq, joints=NAMASTE, kinds=(None, None), bowl=False, flip=True, look=(0, 0)), 760, tq, s=0.90, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["VYAAS", "PUTRA", "SHUKDEV"], t - 0.1, red=("SHUKDEV",), size=92, seed=4)
        else:
            u = tq - b["j"]
            pc.cam(ctx, 540, 1040, lerp(1.0, 1.14, clamp(u / 1.6)), k=0.2)
            mithila(ctx, tq, dx=230)
            pc.rays(ctx, 540, 960, 20, 700, "#FFE08A", "#FFF4D0", rot=tq * 0.15, a=0.25)
            throne(ctx, 540, 800, 360, 1520)
            piece(ctx, lambda: janak(ctx, 540, 0.98, tq, down=True, feet=1500, joints=OPEN, kinds=("relaxed", "open")), 540, tq, s=0.98, wide=1.2, feet=1500, seed=7)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RAAJA", "JANAK"], u, red=("JANAK",), size=118, seed=5)
            pc.label(ctx, 540, 480, ["ASLI", "PARIKSHA"], u - 0.5, size=72, bg="#FFF2D0", seed=6)
            pc.tear_in(ctx, u, col="#6E9A5A")
        pc.tear_in(ctx, t, col="#A83A1E")
        pc.grain(ctx)


class Shart(Cued):
    """Janak holds the katora out and it passes to Shukdev; SAAT: the hall from above, he starts on the seven rings."""

    def beats(self, d):
        return {"s": self.cue("SAAT", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.5, "ghanti"), (b["s"], "thud"), (b["s"] + 0.3, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["s"]:
            got = tq > b["s"] * 0.55
            pc.cam(ctx, 540, 1040, lerp(1.12, 1.22, clamp(tq / b["s"])), k=0.2)
            mithila(ctx, tq, dx=90)
            piece(ctx, lambda: janak(ctx, 300, 0.98, tq, joints=OPEN if got else GIVE, kinds=("relaxed", "open"), bowl=not got), 300, tq, s=0.98, wide=1.2, seed=7)
            piece(ctx, lambda: shuk(ctx, 780, 0.94, tq, joints=CARRY if got else ((-150, -600), (-190, -580), (126, -590), (60, -560)), bowl=got,
                                    look=(0, 0.8) if got else (-0.8, 0.2)), 780, tq, s=0.94, wide=1.2, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["YE", "LO", "KATORA"], t - 0.1, red=("KATORA",), size=108, seed=7)
        else:
            u = tq - b["s"]
            pc.cam(ctx, 540, 1100, lerp(1.10, 0.93, _ease(u / 1.2)), k=0.0)
            hall_top(ctx, tq, clamp(0.02 + 0.13 * u))
            ctx.restore()
            pc.label(ctx, 540, 330, ["7", "CHAKKAR"], u, red=("7",), size=136, seed=8)
            pc.tear_in(ctx, u, col="#A83A1E")
        pc.tear_in(ctx, t, col="#F6E2B8")
        pc.grain(ctx)


class Naach(Cued):
    """Shukdev walks, the hall slides by with the dhol and dancers; SHUKDEV KI: his eyes on the milk, everything else goes grey."""

    def beats(self, d):
        return {"e": self.cue("SHUKDEV KI", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02 + 0.4 * k, "thud") for k in range(int(b["e"] / 0.4))] + [(b["e"], "whoosh"), (b["e"] + 0.2, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["e"]:
            pc.cam(ctx, 540, 1080, 1.1, k=0.2)
            mithila(ctx, tq, dx=tq * 330)
            for k, (x, w) in enumerate(((110, "a"), (870, "b"))):
                xx = x + 130 - tq * 210
                piece(ctx, lambda xx=xx, w=w: nartaki(ctx, xx, 0.70, tq + k, w, feet=1540), xx, tq, s=0.70, wide=1.2, feet=1540, seed=5 + k)
            piece(ctx, lambda: shuk(ctx, 540, 0.92, tq, mood="firm", feet=FG + 70 + 8 * math.sin(tq * 9)), 540, tq, s=0.92, feet=FG + 70, seed=1)
            dx = lerp(1010, 830, _ease(tq / 0.5))
            piece(ctx, lambda: dholi(ctx, dx, 0.78, tq, feet=FG + 190), dx, tq, s=0.78, wide=1.0, feet=FG + 190, seed=9)
            ctx.restore()
            pc.bits(ctx, tq, n=34, seed=10, cols=("#FF9A2A", "#E8304A", "#FFD43A"), fall=260, drift=60, size=(8, 16))
            pc.label(ctx, 540, 330, ["DHOL", "NAACH", "SHOR!"], t - 0.05, red=("SHOR!",), size=100, seed=9)
        else:
            u = tq - b["e"]
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 90, lerp(1.75, 2.0, clamp(u / 2.2)), k=1.0, ay=1080)
            mithila(ctx, tq, dx=500 + tq * 60, grey=1.0)
            for k, (x, w) in enumerate(((290, "a"), (800, "b"))):
                piece(ctx, lambda x=x, w=w: nartaki(ctx, x, 0.62, tq, w, feet=1420), x, tq, s=0.62, wide=1.2, feet=1420, seed=5 + k, a=0.30)
            glow(ctx, 540, 1000, 300, (1, 0.94, 0.75), 0.55)
            piece(ctx, lambda: shuk(ctx, 540, s, tq, mood="firm", look=(0, 0.8), wob=0.4), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["NAZAR", "SIRF", "KATORE", "PAR"], u, red=("SIRF",), size=88, seed=10)
            pc.tear_in(ctx, u, col="#1A1822")
        pc.tear_in(ctx, t, col="#A8502E")
        pc.grain(ctx)


class Jeet(Cued):
    """Round seven done, the katora held out still full; JANAK BOLE: the king folds his hands to the boy."""

    def beats(self, d):
        return {"j": self.cue("JANAK BOLE", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (0.5, "ghanti"), (b["j"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["j"]:
            n = min(7, 4 + int(tq / 0.22))
            pc.cam(ctx, 540, 1040, lerp(1.06, 1.22, clamp(tq / b["j"])), k=0.3)
            mithila(ctx, tq, dx=330)
            pc.rays(ctx, 540, 1000, 20, 1400, "#FFE08A", "#FFF4D0", rot=tq * 0.2, a=0.35)
            glow(ctx, 540, 1080, 380, (1, 0.96, 0.8), 0.6)
            piece(ctx, lambda: shuk(ctx, 540, 1.04, tq, mood="smile", feet=FG + 60, wob=0.3), 540, tq, s=1.04, feet=FG + 60, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, [str(n), "/", "7", "CHAKKAR"], t + 0.1, red=(str(n),), size=112, seed=11)
            pc.label(ctx, 540, 480, ["0", "BOOND", "GIRI!"], t - 0.8, red=("0",), size=92, bg="#FFF2D0", seed=12)
            pc.bits(ctx, tq, n=26, seed=11, cols=("#FF9A2A", "#FFF2D0", "#FFD43A"), fall=200, drift=50)
        else:
            u = tq - b["j"]
            q = _ease(u / 0.8)
            pc.cam(ctx, 540, 1040, lerp(1.12, 1.24, clamp(u / 2.6)), k=0.2)
            mithila(ctx, tq, dx=90)
            piece(ctx, lambda: janak(ctx, 310, 0.98, tq, mood="bhav", joints=jl(OPEN, NAMASTE, q), kinds=(None, None) if q > 0.9 else ("relaxed", "relaxed")),
                  310, tq, s=0.98, wide=1.2, seed=7)
            piece(ctx, lambda: shuk(ctx, 780, 0.94, tq, mood="calm", wob=0.3, look=(-0.7, 0)), 780, tq, s=0.94, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SIKHAANE", "KO"], u, size=96, seed=13)
            pc.label(ctx, 540, 470, ["KUCHH", "BACHA", "HI", "NAHI!"], u - 0.6, red=("NAHI!",), size=80, bg="#FFF2D0", seed=14)
            pc.tear_in(ctx, u, col="#F6E2B8")
        pc.tear_in(ctx, t, col="#1A1822")
        pc.grain(ctx)


class Shlok(Cued):
    """Krishna in gold above the palm leaves with Gita 6.35; BHATKE: the bird darts off on its thread and is drawn back to Shukdev."""

    def beats(self, d):
        return {"v": self.cue("GEETA", 0.0) + 0.5, "b": self.cue("BHATKE", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["v"], "shimmer"), (b["b"], "whoosh"), (b["b"] + 0.9, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["v"]) / 0.6)
        ctx.save()
        if tq < b["b"]:
            rise = _ease(tq / 0.7)
            pc.cam(ctx, 540, 960, lerp(1.0, 1.08, clamp(tq / b["b"])), k=0.0)
            golden(ctx, tq)
            glow(ctx, 540, 900, 460, GOLD_A, 0.5 * rise)
            piece(ctx, lambda: m.krishna(ctx, 540, FG + 40, 1.06, tq, pose="bless", halo=rise), 540, tq, s=1.06, wide=1.4, seed=3, a=rise, feet=FG + 40)
            pc.cutout(ctx, lambda: taalpatra(ctx, 540, lerp(2000, 1470, _ease((tq - 0.2) / 0.6)), 1.0, g), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GEETA", "6.35"], t - 0.1, red=("6.35",), size=112, seed=15)
            pc.label(ctx, 540, 1300, ["ABHYAAS", "+", "VAIRAAGYA"], t - b["v"] - 0.5, red=("ABHYAAS", "VAIRAAGYA"), size=80, bg="#FFF2D0", seed=16)
        else:
            u = tq - b["b"]
            out = _ease(u / 0.6)
            back = _ease((u - 0.75) / 0.7)
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.1, clamp(u / 1.8)), k=0.1)
            golden(ctx, tq)
            piece(ctx, lambda: shuk(ctx, 400, 1.0, tq, mood="calm" if back < 0.6 else "smile", bowl=False, down=True, joints=BLESS, kinds=("relaxed", "open"),
                                    look=(0.8 * (1 - back), -0.3)), 400, tq, s=1.0, feet=FG, wide=1.1, seed=1)
            hx, hy = 400 + 158, FG + 226 - 800
            k = out * (1 - back)
            bx, by = lerp(hx + 60, 860, k), lerp(hy - 50, 690, k) + 16 * math.sin(tq * 8)
            ctx.move_to(hx, hy)
            ctx.curve_to(hx + 60, hy + 70 * (1 - back) + 20, bx - 90, by + 150 * (1 - back) + 20, bx - 20, by + 24)
            stroke(ctx, hexc("#C81E24"), 7)
            glow(ctx, bx, by, 170, (1, 1, 1), 0.4)
            pc.cutout(ctx, lambda: mind_bird(ctx, bx, by, 1.15, tq, flip=back > 0), edge=6)
            ctx.restore()
            if back <= 0:
                pc.label(ctx, 540, 330, ["MAN", "BHATKA?"], u, red=("BHATKA?",), size=116, seed=17)
            else:
                pc.label(ctx, 540, 330, ["WAPAS", "LAAO!"], u - 0.75, red=("WAPAS",), size=116, seed=18)
            pc.tear_in(ctx, u, col="#8A4A14")
        pc.tear_in(ctx, t, col="#3A1A08")
        pc.grain(ctx)


class Sawaal(Cued):
    """Close on Shukdev and the still bowl: the question; KAL: the last niyam."""

    def beats(self, d):
        return {"k": self.cue("KAL", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.4, "ghanti"), (b["k"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 100, lerp(1.45, 1.6, clamp(tq / d)), k=1.0, ay=1130)
        mithila(ctx, tq, dx=80)
        glow(ctx, 540, head_y(s), 320, GOLD_A, 0.5)
        piece(ctx, lambda: shuk(ctx, 540, s, tq, mood="smile", look=(0, 0), wob=0.3), 540, tq, s=s, seed=1)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=19, cols=("#FFD86A", "#FFF2D0", "#FF9A2A"), fall=110, drift=40, a=0.8)
        if tq < b["k"]:
            pc.label(ctx, 540, 330, ["AAPKA", "MAN"], t - 0.05, red=("MAN",), size=112, seed=19)
            pc.label(ctx, 540, 475, ["KAHAN", "BHATAKTA", "HAI?"], t - 0.5, red=("BHATAKTA",), size=84, bg="#FFF2D0", seed=20)
        else:
            pc.label(ctx, 540, 330, ["KAL:", "AAKHRI", "NIYAM"], t - b["k"], red=("AAKHRI",), size=104, seed=21)
            pc.label(ctx, 540, 475, ["GEETA", "NIYAM", "28"], t - b["k"] - 0.2, red=("28",), size=76, bg="#FFF2D0", seed=22)
        pc.tear_in(ctx, t, col="#8A4A14")
        pc.grain(ctx)


SCENES = [Hook, Bhej, Shart, Naach, Jeet, Shlok, Sawaal]
SCENE_CLASSES = {"hook": Hook, "bhej": Bhej, "shart": Shart, "naach": Naach, "jeet": Jeet, "shlok": Shlok, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Man Ko Kaabu Kaise Karein? Shukdev Ki Pariksha #shorts",
        "Raja Janak Ne Shukdev Ko Katora Kyun Diya? #shorts",
        "Ek Boond Bhi Nahi Giri! Shukdev Aur Janak | Geeta Niyam 27 #shorts",
    ],
    "thumb_text": "EK BOOND GIRI",
    "queries": ["man ko kaabu kaise karein", "shukdev aur raja janak", "geeta 6.35"],
    "description": (
        "Man ko kaabu kaise karein? Shukdev aur Raja Janak ki katha, Geeta 6.35 ke saath.\n"
        "Geeta Niyam 27 (28 Din, 28 Geeta Niyam).\n\n"
        "Vyaas ji ne putra Shukdev ko Raja Janak ke paas bheja. Janak ne doodh se labaalab katora diya aur kaha, sabha ke saat "
        "chakkar lagao, ek boond bhi na gire. Chaaron or naach-gaana tha, par Shukdev ki nazar katore se nahi hati. Geeta 6.35: "
        "man abhyaas aur vairaagya se vash mein hota hai. Geeta 6.26: man jahan bhatke, wahan se use wapas laao.\n\n"
        "Srot: katha Swami Vivekananda ke Karma Yoga vyaakhyaan (adhyaay 6) se; Shrimad Bhagavad Gita 6.35 aur 6.26.\n\n"
        "Aapka man sabse zyaada kahan bhatakta hai? Comment mein likhiye. Kal: aakhri niyam."
    ),
    "tags": ["geeta niyam 27", "man ko kaabu kaise karein", "shukdev", "raja janak", "shukdev aur janak", "bhagavad gita 6.35",
             "man ko shant kaise kare", "मन को काबू कैसे करें", "शुकदेव", "राजा जनक", "divya rahasya", "geeta updesh"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#BhagavadGita"],
    "pinned_comment": "Dhol, naach, shor... phir bhi ek boond nahi giri. Aapka man sabse zyaada kahan bhatakta hai? 🙏",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 100, 2.35, k=1.0, ay=1190)
    mithila(ctx, tq, dx=80, grey=0.35)
    glow(ctx, 540, head_y(s) + 120, 340, GOLD_A, 0.6)
    for x, w, sd in ((410, "a", 5), (670, "b", 6)):
        piece(ctx, lambda x=x, w=w: nartaki(ctx, x, 0.30, 0.5, w, feet=1190), x, 0.0, s=0.30, wide=1.2, feet=1190, seed=sd)
    piece(ctx, lambda: shuk(ctx, 540, s, tq, mood="shock", look=(0, 0.7)), 540, 0.0, s=s, seed=1)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.85)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    for txt, y, size, c, sw in (("EK BOOND", 210, 200, (1, 1, 1), 18), ("GIRI TO?!", 415, 200, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["GEETA", "NIYAM", "27"], 1.0, red=("27",), size=84, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
