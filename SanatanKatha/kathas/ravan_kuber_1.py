"""Ravan Ne Apne Hi Bhai Kuber Se Lanka Kyun Chheeni? Part 1 (~30 s, 7 scenes). PAPER CUT-OUT, sigma story.

Length: ~30 s per Short, long stories in parts (user, 28 Dec 2026). Part 2 = Kailash, Pushpak and Nandi's curse.
Facts: Valmiki Ramayan, Uttara Kand, Sarga 11 (checked against H. P. Shastri's translation).

  1. hook   - Ravan towers over golden Lanka; a red paper cross lands on him; ASLI RAJA: Kuber on the throne
  2. nana   - Night forest fire: Sumali whispers to Ravan; torn parchment: rakshasas once held Lanka
  3. mana   - Ravan's palm goes up; close-up, hands folded for his elder brother
  4. laalach- Golden Lanka burns in his eyes; Prahast throws the demand at Kuber in his sabha
  5. pita   - Kuber between his yaksha guards and gold; at the ashram he kneels to Vishrava; the father's close-up
  6. tyag   - Kuber lays his gada down; his viman rises from Lanka and reaches the snows of Kailash
  7. sawaal - Ravan laughs on the throne of Lanka; close on his eyes: did the greed stop?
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
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft

from kathas.angad_pair import _long_hair, _moustache, _tripundra, lanka_sabha, ravan
from kathas.eklavya_drona import _paper, jl
from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.kumbhakarna_neend import fire_pit, flame

# ============================================================ settings
TOPIC = "RAVAN NE KUBER SE LANKA KYUN CHHEENI PART 1"
OUTPUTS = {"edge": "ravan_kuber_1_short.mp4", "files": "ravan_kuber_1_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 110
MUSIC_SEED = 4711
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 33      # ~30 s per part (user, 28 Dec 2026)
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Valmiki Ramayan, Uttara Kand, Sarga 11: Sumali urges Ravan to take Lanka, once held by the rakshasas; Ravan first "
    "refuses because Kuber is his elder brother; Prahast persuades him and goes to Kuber as envoy; Kuber asks his father "
    "Vishrava, who says the boon has intoxicated Ravan and tells him to retire to Kailash without a fight.",
    "Hari Prasad Shastri, The Ramayana of Valmiki, Uttara Kanda ch. 11, 'Dhanada cedes Lanka to Dashagriva' "
    "(wisdomlib.org doc424772), read 28 Dec 2026.",
    "Note: the text says Kuber left with his family, ministers, vehicles and wealth; it does not name the Pushpak in "
    "this sarga. The flying viman in scene 6 is the drawing's choice (Kuber owns the Pushpak in Uttara Kand).",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Ravan over golden Lanka, a red paper cross lands; Kuber on the throne of Lanka",
     "vo": [("punch", [("सोने की लंका रावण की थी ही नहीं!", "SONE KI LANKA RAVAN KI THI HI NAHI!"),
                       ("असली राजा था, उसका बड़ा भाई कुबेर।", "ASLI RAJA THA, USKA BADA BHAI KUBER.")], 0.10)]},
    {"key": "nana", "text": "", "visual": "Night forest: Sumali whispers to Ravan by the fire; parchment of old Lanka",
     "vo": [("low", [("नाना सुमाली ने रावण को भड़काया—", "NANA SUMALI NE RAVAN KO BHADKAYA—"),
                     ("लंका कभी हम राक्षसों की थी, वापस लो!", "LANKA KABHI HUM RAKSHASON KI THI, WAPAS LO!")], 0.08)]},
    {"key": "mana", "text": "", "visual": "Ravan's palm refuses; close-up, hands folded for his elder brother",
     "vo": [("tell", [("पहले रावण ने मना किया—", "PEHLE RAVAN NE MANA KIYA—"),
                      ("कुबेर मेरे बड़े भाई हैं।", "KUBER MERE BADE BHAI HAIN.")], 0.08)]},
    {"key": "laalach", "text": "", "visual": "Gold burning in Ravan's eyes; Prahast's demand in Kuber's sabha",
     "vo": [("build", [("पर लालच जीत गया।", "PAR LAALACH JEET GAYA."),
                       ("दूत लंका पहुंचा— भाई, लंका छोड़ दो!", "DOOT LANKA PAHUNCHA— BHAI, LANKA CHHOD DO!")], 0.08)]},
    {"key": "pita", "text": "", "visual": "Kuber, his guards and gold; then kneeling before Vishrava; the father's answer",
     "vo": [("tell", [("कुबेर के पास सेना थी, अपार धन था।", "KUBER KE PAAS SENA THI, APAAR DHAN THA."),
                      ("फिर भी उन्होंने पिता से पूछा।", "PHIR BHI UNHONNE PITA SE POOCHHA.")], 0.08),
            ("low", [("पिता बोले— वह वर के घमंड में है, लंका छोड़ दो।", "PITA BOLE— VAH VAR KE GHAMAND MEIN HAI, LANKA CHHOD DO.")], 0.08)]},
    {"key": "tyag", "text": "", "visual": "Kuber lays down his gada; his viman leaves golden Lanka for snowy Kailash",
     "vo": [("low", [("कुबेर ने बिना एक बाण चलाए,", "KUBER NE BINA EK BAAN CHALAAYE,"),
                     ("सोने की लंका छोड़ दी,", "SONE KI LANKA CHHOD DI,"),
                     ("और कैलास चले गए।", "AUR KAILASH CHALE GAYE.")], 0.10)]},
    {"key": "sawaal", "text": "", "visual": "Ravan laughs on Lanka's throne; close on his eyes",
     "vo": [("ask", [("रावण को लंका मिल गई,", "RAVAN KO LANKA MIL GAYI,"),
                     ("पर क्या लालच रुका?", "PAR KYA LAALACH RUKA?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"LANKA": GOLD_A, "RAVAN": hexc("#FF8A80"), "KUBER": GOLD_A, "LAALACH": hexc("#FF8A80"), "KAILASH": hexc("#82C4FF")})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast
KB_SKIN = (hexc("#FFDCA0"), hexc("#E0A650"), hexc("#865014"))
KB_ROBE = (hexc("#6EDCB8"), hexc("#168A6A"), hexc("#04382C"))
SU_SKIN = (hexc("#A89A9A"), hexc("#6E5E66"), hexc("#30262E"))
SU_ROBE = (hexc("#8A6AA8"), hexc("#46286A"), hexc("#1A0A2C"))
PR_SKIN = (hexc("#C08A62"), hexc("#865434"), hexc("#3C2010"))
PR_ROBE = (hexc("#F07A4A"), hexc("#A8301A"), hexc("#480C08"))
VS_SKIN = (hexc("#F0C49A"), hexc("#C48A5C"), hexc("#704022"))
VS_ROBE = (hexc("#FFC070"), hexc("#E8802A"), hexc("#8A3A0A"))
YK_SKIN = (hexc("#E8BC8C"), hexc("#BC8450"), hexc("#64401E"))
YK_ROBE = (hexc("#7AB0E8"), hexc("#2A62A8"), hexc("#0E2650"))


def head_kuber(ctx, t):
    """Kuber, lord of wealth: trimmed dark beard, saffron tilak, huge gold kundal, wide crown with emeralds."""
    m.dark_beard(ctx)
    _moustache(ctx, big=0.8)
    m.fringe(ctx, hexc("#2E2020"), hexc("#0E0808"))
    line(ctx, [(0, -44), (0, -20)], hexc("#E8601A"), 6)
    for d in (-1, 1):
        circle(ctx, d * 52, 30, 14, GOLD_D)
        circle(ctx, d * 52, 30, 11, GOLD_L)
        gem(ctx, d * 52, 30, 5, hexc("#1E9E5A"))
    mukut(ctx, h=136, stone="#1E9E5A")
    for d in (-1, 1):                                        # crown wings: wider than any other crown here
        form(ctx, [(d * 34, -54), (d * 76, -104), (d * 58, -50)], GOLD_L, GOLD_D, (0, -104), (0, -50), w=1.2)
        gem(ctx, d * 56, -68, 6, hexc("#D81E24"))


def head_sumali(ctx, t):
    """Sumali: old rakshasa, long grey hair and beard, tusks, a crown of horns."""
    hi, lo = hexc("#D8D0D4"), hexc("#6A6070")
    _long_hair(ctx, hi, lo)
    form(ctx, [(-42, 8), (-40, 50), (-20, 92), (0, 122), (20, 92), (40, 50), (42, 8), (26, 32), (12, 42), (0, 44), (-12, 42), (-26, 32)],
         hi, lo, (-40, 10), (40, 120), k=0.14, w=1.1)
    _moustache(ctx, col=hexc("#8A8090"), big=1.1)
    for d in (-1, 1):
        form(ctx, [(d * 11, 36), (d * 18, 36), (d * 16, 14), (d * 13, 12)], hexc("#FFFBEA"), hexc("#C8C0A0"), (0, 12), (0, 36), w=0.8)
    m.fringe(ctx, hi, lo)
    _tripundra(ctx)
    m.band(ctx, 0, -54, math.pi / 2, 52, 16)
    for d in (-1, 1):
        form(ctx, [(d * 26, -58), (d * 48, -62), (d * 84, -110), (d * 78, -156), (d * 58, -112), (d * 34, -84)],
             hexc("#E0D4B8"), hexc("#5A4630"), (0, -156), (0, -58), w=1.3)
    gem(ctx, 0, -62, 8, hexc("#8A3AE0"))


def head_prahast(ctx, t):
    """Prahast, Ravan's general: bronze helmet with a red crest, black beard."""
    m.dark_beard(ctx)
    _moustache(ctx, big=1.25)
    form(ctx, [(0, -104), (-16, -150), (-4, -196), (30, -200), (58, -160), (34, -150), (14, -104)], hexc("#F04A3A"), hexc("#7A0E10"),
         (0, -200), (0, -104), w=1.2)
    form(ctx, [(-60, -20), (-60, -62), (-36, -96), (0, -108), (36, -96), (60, -62), (60, -20), (38, -34), (0, -40), (-38, -34)],
         hexc("#E8A860"), hexc("#6A3410"), (-50, -100), (50, -20), k=0.14, w=1.5, blobs=[(-24, -76, 18, 14, (1, 1, 1), 0.4)])
    gem(ctx, 0, -66, 8, hexc("#D81E24"))


def head_vishrava(ctx, t):
    """Vishrava muni: white jata tied high, a long white beard, sandal tripundra, rudraksha."""
    hi, lo = hexc("#FFFFFF"), hexc("#A8A8B4")
    form(ctx, [(-40, 12), (-40, 54), (-24, 104), (0, 146), (24, 104), (40, 54), (40, 12), (26, 34), (10, 40), (0, 41), (-10, 40), (-26, 34)],
         hi, lo, (-40, 20), (40, 146), k=0.14, w=1.1)
    for d in (-1, 1):
        form(ctx, [(0, 16), (d * 14, 12), (d * 32, 22), (d * 36, 40), (d * 22, 28), (0, 24)], hi, lo, (0, 10), (0, 40), w=0.7)
    m.fringe(ctx, hi, lo)
    form(ctx, [(-34, -58), (-40, -92), (-18, -122), (0, -130), (18, -122), (40, -92), (34, -58)], hi, lo, (-30, -130), (30, -58), k=0.2, w=1.2)
    for k in range(7):
        circle(ctx, -33 + 11 * k, -62 - 5 * math.sin(math.pi * k / 6), 6, hexc("#7A3E1A"))
    _tripundra(ctx)


def head_yaksha(ctx, t):
    """Yaksha guard: blue turban with a gold brooch and a feather."""
    _moustache(ctx, big=0.8)
    form(ctx, [(-56, -24), (-62, -64), (-34, -98), (4, -104), (42, -92), (62, -58), (56, -24), (30, -42), (0, -46), (-30, -42)],
         YK_ROBE[0], YK_ROBE[2], (-50, -100), (50, -20), k=0.18, w=1.4)
    for k in range(3):
        line(ctx, [(-50, -44 - 14 * k), (0, -58 - 14 * k), (50, -40 - 16 * k)], YK_ROBE[2], 3, 0.6)
    form(ctx, [(2, -84), (-8, -140), (14, -160), (20, -120)], hexc("#FFF6DC"), hexc("#C8A860"), (0, -160), (0, -84), w=0.9)
    gem(ctx, 2, -76, 10, hexc("#F2B829"))


for _n, _sk, _h in (("kuber", KB_SKIN, head_kuber), ("sumali", SU_SKIN, head_sumali), ("prahast", PR_SKIN, head_prahast),
                    ("vishrava", VS_SKIN, head_vishrava), ("yaksha", YK_SKIN, head_yaksha)):
    p.CAST[_n] = (_sk, p.SARI, p.BLOUSE)
    p.HEADS[_n] = _h

# ============================================================ poses
STAND = ((-126, -570), (-110, -464), (126, -570), (110, -464))
BLESS = ((-126, -570), (-110, -464), (132, -620), (150, -748))
POINT = ((-126, -570), (-110, -464), (190, -690), (310, -720))
STOP = ((-126, -570), (-110, -464), (170, -660), (250, -760))
WHISPER = ((-126, -570), (-110, -464), (140, -650), (112, -776))      # hand beside the mouth
WIDE = ((-170, -610), (-250, -520), (170, -610), (250, -520))         # "all this is mine": open arms
LAUGH = ((-160, -640), (-190, -790), (160, -640), (190, -790))
LOWER = ((-126, -560), (-100, -450), (150, -520), (190, -400))


def gada(c, wx, wy, rot=0.0):
    """Kuber's golden gada, gripped at (wx, wy)."""
    c.save()
    c.translate(wx, wy)
    c.rotate(rot)
    form(c, [(-9, 60), (9, 60), (9, -190), (-9, -190)], GOLD_L, GOLD_D, (-9, 0), (9, 0), k=0.04, w=1.2)
    form(c, [(-44, -190), (-58, -236), (-36, -286), (0, -300), (36, -286), (58, -236), (44, -190)], GOLD_L, hexc("#8A5A0A"),
         (-40, -300), (50, -190), k=0.2, w=1.6)
    for k in (-1, 0, 1):
        line(c, [(k * 24, -194), (k * 28, -240), (k * 16, -290)], hexc("#6A3E06"), 3, 0.7)
    form(c, [(-10, -298), (0, -334), (10, -298)], GOLD_L, GOLD_D, (0, -334), (0, -298), w=1)
    c.restore()


def kuber(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG, down=False, mace=None):
    """Broad and jewelled. mace = (grip x, grip y, rotation) in rig units."""
    def jewels(c):
        m.belt(c, half=66)
        for r, w in ((44, 9), (74, 8)):
            m.haar(c, r, w, beads=11)
        if mace:
            gada(c, *mace)
        if kinds[0] is None:                                 # folded hands go over the necklaces
            m.joined_hands(c, 0, (joints or NAMASTE)[1][1] - 10, KB_SKIN, 1.1)
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(1.12, 1)
    ctx.translate(-x, 0)
    purush(ctx, x, feet, s, t, "kuber", mood=mood, robe=KB_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, down=down,
           front=jewels)
    ctx.restore()


def sumali(ctx, x, s, t, mood="anger", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "sumali", mood=mood, robe=SU_ROBE, border=hexc("#C8A040"), joints=joints, kinds=kinds, flip=flip)


def prahast(ctx, x, s, t, mood="anger", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "prahast", mood=mood, robe=PR_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip)


def vishrava(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG, down=False):
    purush(ctx, x, feet, s, t, "vishrava", mood=mood, robe=VS_ROBE, border=hexc("#A8301A"), joints=joints, kinds=kinds, flip=flip, down=down)


def yaksha(ctx, x, s, t, flip=False, feet=FG):
    def spear(c):
        line(c, [(150, -40), (150, -960)], hexc("#6A3E1A"), 12)
        form(c, [(130, -950), (150, -1040), (170, -950)], hexc("#F0F4FA"), hexc("#7A8698"), (130, -1040), (170, -950), w=1.2)
    purush(ctx, x, feet, s, t, "yaksha", mood="firm", robe=YK_ROBE, border=GOLD_L, flip=flip,
           joints=((-126, -570), (-110, -464), (150, -590), (150, -690)), kinds=("relaxed", "fist"), front=spear)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w, hgt = 320 * s * wide, 1080 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - hgt, 2 * w, hgt + 60))


# ============================================================ props
def viman(ctx, x, y, s, tq, flip=False, rider=True):
    """The flying viman: a golden swan-prowed boat with a pillared dome; Kuber folds his hands inside. (x, y) = keel."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        form(ctx, [(-190, -120), (190, -120), (190, -330), (-190, -330)], hexc("#7A1E3A"), hexc("#34081A"), (0, -330), (0, -120), k=0.03, w=1.4)
        if rider:
            ctx.save()
            ctx.rectangle(-180, -330, 360, 215)
            ctx.clip()
            kuber(ctx, 0, 0.46, tq, joints=NAMASTE, kinds=(None, None), feet=112)
            ctx.restore()
        for px in (-180, -100, 100, 180):
            form(ctx, [(px - 11, -120), (px + 11, -120), (px + 11, -335), (px - 11, -335)], GOLD_L, GOLD_D, (px - 11, 0), (px + 11, 0), k=0.03, w=1.2)
        form(ctx, [(-225, -330), (-190, -400), (-90, -470), (0, -530), (90, -470), (190, -400), (225, -330)], hexc("#FFE48A"), hexc("#B8780E"),
             (-150, -530), (150, -330), k=0.14, w=1.8)
        line(ctx, [(0, -525), (0, -590)], GOLD_D, 6)
        wv = 8 * math.sin(tq * 9)
        form(ctx, [(2, -590), (74, -574 + wv), (2, -548)], hexc("#FF7A2A"), hexc("#A82A0A"), (0, -590), (74, -548), w=1)
        for k in range(8):
            circle(ctx, -196 + 56 * k, -326, 10, hexc("#D81E24") if k % 2 else hexc("#1E9E5A"))
        form(ctx, [(-300, -120), (300, -120), (250, -30), (120, 10), (-120, 10), (-250, -30)], hexc("#FFD86A"), hexc("#9A5E08"),
             (0, -120), (0, 10), k=0.12, w=2)
        line(ctx, [(-280, -100), (280, -100)], hexc("#C82A3A"), 12)
        for d in (-1, 1):                                    # swan prow and stern
            m.tube(ctx, [(d * 262, -80), (d * 340, -130), (d * 330, -220), (d * 366, -270)], [34, 26, 19, 22],
                   (hexc("#FFFFFF"), hexc("#E8E0D0"), hexc("#9A8A70")), layers=8)
            form(ctx, [(d * 378, -286), (d * 424, -266), (d * 378, -254)], hexc("#FFA23A"), hexc("#B85A0A"), (0, -286), (0, -254), w=1)
            circle(ctx, d * 370, -278, 4.5, hexc("#1A1010"))
        ctx.restore()
    pc.cutout(ctx, draw, bbox=(x - 440 * s, y - 610 * s, 880 * s, 650 * s))


def gold_heap(ctx, x, y, s, seed=0):
    """A heap of coins with jewels and a pot of gold."""
    r = random.Random(seed)
    for row in range(6):
        n = 9 - row
        for k in range(n):
            cx, cy = x + (k - (n - 1) / 2) * 36 * s + r.uniform(-5, 5), y - row * 24 * s
            for rr, c in ((23, hexc("#7A4A06")), (20, GOLD), (13, GOLD_L)):
                ctx.save()
                ctx.translate(cx, cy)
                ctx.scale(1, 0.62)
                circle(ctx, 0, 0, rr * s, c)
                ctx.restore()
    for k in range(5):
        gem(ctx, x + r.uniform(-120, 120) * s, y - r.uniform(10, 90) * s, 11 * s, hexc(("#D81E24", "#1E9E5A", "#2E7EDC")[k % 3]))


def tower(ctx, x, base, w, h, tq, seed=0, shade=0.0):
    """One golden paper tower of Lanka: shaft, balcony, lit windows, dome and flag."""
    L, D = mix(hexc("#FFE08A"), hexc("#6A3A2A"), shade), mix(hexc("#C07E16"), hexc("#2E1420"), shade)

    def shaft(sh):
        ctx.rectangle(x - w / 2, base - h, w, h)
        if sh:
            ctx.set_source_rgba(0.1, 0.03, 0.02, 0.35)
        else:
            g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0)
            g.add_color_stop_rgb(0, *L)
            g.add_color_stop_rgb(1, *D)
            ctx.set_source(g)
        ctx.fill()
    _paper(ctx, shaft, 7, 7)
    form(ctx, [(x - w * 0.62, base - h), (x - w * 0.5, base - h - w * 0.5), (x, base - h - w * 0.95), (x + w * 0.5, base - h - w * 0.5),
               (x + w * 0.62, base - h)], L, D, (x - w / 2, 0), (x + w / 2, 0), k=0.16, w=1.4)
    for yy in range(int(base - h + 26), int(base - 40), 74):
        rgba(ctx, D)
        ctx.rectangle(x - w * 0.56, yy - 14, w * 1.12, 9)
        ctx.fill()
        lit = 0.75 + 0.25 * math.sin(tq * 3 + seed + yy)
        for d in ((-0.22, 0.22) if w > 70 else (0,)):
            ctx.arc(x + d * w, yy + 22, 9, math.pi, 0)
            ctx.rectangle(x + d * w - 9, yy + 22, 18, 20)
            ctx.set_source_rgba(0.42, 0.08, 0.05, lit)
            ctx.fill()
    ty = base - h - w * 0.9
    line(ctx, [(x, ty), (x, ty - 54)], D, 4)
    wv = 6 * math.sin(tq * 8 + seed)
    form(ctx, [(x, ty - 54), (x + 44, ty - 42 + wv), (x, ty - 28)], hexc("#E8382A"), hexc("#7A0E10"), (x, 0), (x + 44, 0), w=0.8)


# ============================================================ paper worlds
def swarna_lanka(ctx, tq, dusk=0.0, ground=True):
    """The golden city on its hill above the sea; dusk = red-violet light."""
    day, eve = ("#2E6E9E", "#6AB0C8", "#F4D08A", "#FFE8B0"), ("#2A1040", "#7A2448", "#D85A3A", "#F8A850")
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), dusk) for a, b in zip(day, eve)), seed=101, top=140, span=850)
    pc.rays(ctx, 540, 820, 26, 1500, "#FFE08A", "#FFF4D0", rot=tq * 0.07, a=0.22)
    glow(ctx, 540, 820, 620, GOLD_A, 0.45)
    for k in range(3):
        cx = (k * 420 + tq * 22) % (W + 400) - 200
        for j in range(3):
            pc.disc(ctx, cx + 60 * j, 470 + 90 * (k % 2) - 16 * (j % 2), 46, mix(hexc("#FFFFFF"), hexc("#F0A080"), dusk), a=0.85, lift=4)
    for x, w, h in ((90, 74, 250), (250, 84, 350), (410, 96, 470), (690, 96, 490), (840, 84, 360), (990, 74, 260)):
        tower(ctx, x, 1180, w, h, tq, seed=x, shade=0.35 * dusk + 0.12)
    tower(ctx, 550, 1190, 170, 560, tq, seed=3, shade=0.2 * dusk)
    for x, w, h in ((170, 100, 190), (340, 100, 250), (760, 100, 250), (920, 100, 190)):
        tower(ctx, x, 1200, w, h, tq, seed=x + 1, shade=0.3 * dusk)

    def wall(sh):
        ctx.move_to(-300, 1330)
        ctx.line_to(-300, 1170)
        for k in range(-5, 24):
            ctx.line_to(k * 60, 1170)
            ctx.line_to(k * 60, 1144)
            ctx.line_to(k * 60 + 32, 1144)
            ctx.line_to(k * 60 + 32, 1170)
        ctx.line_to(1420, 1330)
        ctx.close_path()
        if sh:
            ctx.set_source_rgba(0.1, 0.03, 0.02, 0.4)
        else:
            ctx.set_source_rgb(*mix(hexc("#D89A2A"), hexc("#7A3A2A"), dusk * 0.6))
        ctx.fill()
    _paper(ctx, wall)
    pc.torn_layer(ctx, 1290, mix(hexc("#4E7A3A"), hexc("#4A2A3A"), dusk), seed=102, amp=22, jag=5, shadow=0.3)
    for k, c in enumerate(("#2E88A8", "#1E6A90")):
        pc.torn_layer(ctx, 1400 + 60 * k + 6 * math.sin(tq * 2 + k), mix(hexc(c), hexc("#7A2A4A"), dusk * 0.6), seed=103 + k,
                      amp=10, wave=0.02, jag=3, shadow=0.2)
    if ground:
        pc.torn_layer(ctx, 1570, mix(hexc("#D8B070"), hexc("#5A2A30"), dusk), seed=106, amp=10, jag=5, shadow=0.35)


def shleshmatak_van(ctx, tq):
    """The night forest where Ravan's family lived: layered dark trunks, moon, fireflies."""
    pc.paper_sky(ctx, ("#08101E", "#0E2030", "#14343C", "#1E4A48"), seed=111, top=140, span=900)
    glow(ctx, 800, 430, 300, hexc("#CFE8F0"), 0.35)
    pc.disc(ctx, 800, 430, 84, "#EAF0DC")
    r = random.Random(112)
    for lay, (c, base) in enumerate((("#173A3A", 1240), ("#102A2E", 1340), ("#0A1A20", 1440))):
        for k in range(5):
            x = -60 + k * 290 + 90 * lay + r.uniform(-40, 40)
            w = 44 + 20 * lay

            def trunk(sh, x=x, w=w, base=base, c=c):
                ctx.move_to(x - w, base + 80)
                ctx.curve_to(x - w * 0.3, base - 200, x - w * 0.7, 500, x - w * 0.4, -300)
                ctx.line_to(x + w * 0.4, -300)
                ctx.curve_to(x + w * 0.6, 500, x + w * 0.3, base - 200, x + w, base + 80)
                ctx.close_path()
                if sh:
                    ctx.set_source_rgba(0, 0, 0, 0.35)
                else:
                    ctx.set_source_rgb(*hexc(c))
                ctx.fill()
            if lay < 2 or abs(x - 540) > 380:
                _paper(ctx, trunk, 8, 6)
        pc.torn_layer(ctx, base, c, seed=113 + lay, amp=24, jag=8, shadow=0.3)
    pc.torn_layer(ctx, 1580, "#2A1E18", seed=117, amp=10, jag=6, shadow=0.4)
    for k in range(18):
        x, y = r.uniform(0, W) + 30 * math.sin(tq + k), r.uniform(600, 1400) + 20 * math.cos(tq * 1.3 + k)
        glow(ctx, x, y, 26, hexc("#D8FF8A"), 0.35 + 0.35 * math.sin(tq * 4 + k))
        circle(ctx, x, y, 3.5, hexc("#F4FFC0"))


def kuber_sabha(ctx, tq):
    """Kuber's own hall: emerald walls, scalloped arches onto the bright sky, gold heaps, silk canopy."""
    ctx.set_source_rgb(*hexc("#0E5A4C"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for cx in (110, 540, 970):
        def arch(sh, cx=cx):
            ctx.move_to(cx - 150, 1480)
            ctx.line_to(cx - 150, 700)
            for k in range(5):
                a0 = math.pi + k * math.pi / 5
                ctx.arc(cx + 132 * math.cos(a0 + math.pi / 10), 700 + 170 * math.sin(a0 + math.pi / 10), 50, a0 - 0.5, a0 + math.pi / 5 + 0.5)
            ctx.line_to(cx + 150, 1480)
            ctx.close_path()
            if sh:
                ctx.set_source_rgba(0, 0.05, 0.04, 0.5)
            else:
                g = cairo.LinearGradient(0, 520, 0, 1300)
                g.add_color_stop_rgb(0, *hexc("#7AC8DC"))
                g.add_color_stop_rgb(1, *hexc("#FFE8B0"))
                ctx.set_source(g)
            ctx.fill()
        _paper(ctx, arch)
        for k in (-1, 0, 1):
            tower(ctx, cx + 86 * k, 1480, 50, 330 + 120 * (k == 0), tq, seed=cx + k, shade=0.1)
    for px in (325, 755):
        def pillar(sh, px=px):
            ctx.rectangle(px - 44, 300, 88, 1220)
            if sh:
                ctx.set_source_rgba(0, 0.05, 0.04, 0.5)
            else:
                ctx.set_source_rgb(*hexc("#F2E6C8"))
            ctx.fill()
        _paper(ctx, pillar)
        for y in range(420, 1460, 130):
            gem(ctx, px, y, 15, hexc(("#D81E24", "#1E9E5A", "#2E7EDC")[(y // 130) % 3]))
        for y in (320, 1470):
            form(ctx, [(px - 62, y - 22), (px + 62, y - 22), (px + 54, y + 22), (px - 54, y + 22)], GOLD_L, GOLD_D, (0, y - 22), (0, y + 22), k=0.05, w=1.4)
    for k in range(7):                                       # silk swags across the top
        x0, sw = -100 + 183 * k, 6 * math.sin(tq * 2 + k)
        form(ctx, [(x0, 150), (x0 + 183, 150), (x0 + 150, 230 + sw), (x0 + 92, 266 + sw), (x0 + 33, 230 + sw)], hexc("#F0563A") if k % 2 else hexc("#FFC24A"),
             hexc("#8A1A14") if k % 2 else hexc("#B0700E"), (0, 150), (0, 266), w=1.4)
    ctx.rectangle(-900, -900, W + 1800, 1056)
    rgba(ctx, hexc("#0A4438"))
    ctx.fill()
    pc.torn_layer(ctx, 1500, "#C8923A", seed=121, amp=6, jag=4, shadow=0.4)
    pc.torn_layer(ctx, 1600, "#9A4A2A", seed=122, amp=6, jag=4, shadow=0.35)


def throne(ctx, x, top, w, base):
    """A peacock-green and gold sinhasan with a fanned back."""
    for k in range(9):
        an = math.pi * (0.08 + 0.105 * k)
        tx, ty = x - w * 0.86 * math.cos(an), top + w * 0.55 - w * 0.95 * math.sin(an)
        line(ctx, [(x, top + w * 0.6), (tx, ty)], GOLD_D, 34)
        line(ctx, [(x, top + w * 0.6), (tx, ty)], GOLD, 24)
        circle(ctx, tx, ty, 36, GOLD_D)
        circle(ctx, tx, ty, 30, hexc("#1E9E7A"))
        circle(ctx, tx, ty, 15, hexc("#FFE08A"))
    form(ctx, [(x - w * 0.5, base), (x - w * 0.54, top + w * 0.3), (x, top), (x + w * 0.54, top + w * 0.3), (x + w * 0.5, base)],
         hexc("#D83A4A"), hexc("#5A0A1A"), (x, top), (x, base), k=0.12, w=2)
    form(ctx, [(x - w * 0.72, base - 60), (x + w * 0.72, base - 60), (x + w * 0.8, base + 90), (x - w * 0.8, base + 90)], GOLD_L, GOLD_D,
         (x, base - 60), (x, base + 90), k=0.04, w=2)


def ashram(ctx, tq):
    """Vishrava's ashram at first light: soft hills, a thatched hut, a banyan, a yagya fire."""
    pc.paper_sky(ctx, ("#8AB8C8", "#C8DCC8", "#FBE6B8", "#FFD0A0"), seed=131, top=120, span=900)
    glow(ctx, 300, 760, 400, GOLD_A, 0.5)
    pc.disc(ctx, 300, 760, 90, "#FFE48A")
    pc.torn_layer(ctx, 980, "#9AB88A", seed=132, amp=50, wave=0.005, jag=4, shadow=0.2)
    pc.torn_layer(ctx, 1100, "#6E9A5A", seed=133, amp=36, wave=0.007, jag=4, shadow=0.25)

    def hut(sh):
        ctx.rectangle(-40, 1010, 330, 330)
        if sh:
            ctx.set_source_rgba(0.1, 0.05, 0, 0.35)
        else:
            ctx.set_source_rgb(*hexc("#D8A870"))
        ctx.fill()
    _paper(ctx, hut)
    rgba(ctx, hexc("#5A3018"))
    ctx.rectangle(80, 1130, 110, 210)
    ctx.fill()
    form(ctx, [(-120, 1040), (120, 800), (370, 1040)], hexc("#E8C06A"), hexc("#8A5A1E"), (0, 800), (0, 1040), k=0.05, w=1.8)
    for k in range(9):
        line(ctx, [(120, 806), (-100 + 56 * k, 1036)], hexc("#7A4A16"), 3, 0.5)
    m.tube(ctx, [(985, 1360), (965, 1100), (990, 850), (960, 640)], [74, 54, 46, 36], (hexc("#9A6A40"), hexc("#6A4020"), hexc("#2E180A")), layers=8)
    r = random.Random(134)
    for k in range(14):
        pc.disc(ctx, 940 + r.uniform(-240, 190), 610 + r.uniform(-150, 150) + 4 * math.sin(tq * 2 + k), r.uniform(60, 96),
                ("#4E8A3A", "#3A7030", "#6AA04A")[k % 3], lift=6)
    for k in range(6):
        x = 800 + 44 * k
        line(ctx, [(x, 740), (x + 6 * math.sin(tq * 1.6 + k), 960 + 34 * (k % 3))], hexc("#6A4A24"), 5)
    pc.torn_layer(ctx, 1320, "#C8A468", seed=135, amp=14, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1590, "#A87E48", seed=136, amp=10, jag=5, shadow=0.35)


def kailash(ctx, tq):
    """Snow-white Kailash above a sea of cloud."""
    pc.paper_sky(ctx, ("#1E3A7A", "#4A78B8", "#9AC4E4", "#E4F2FA"), seed=141, top=140, span=850)
    pc.rays(ctx, 560, 640, 22, 1500, "#FFFFFF", "#CFE6F8", rot=tq * 0.06, a=0.22)
    for x, h, w, c in ((60, 460, 380, "#8AA6CC"), (1010, 520, 400, "#8AA6CC"), (560, 850, 520, "#F6FAFF")):
        def peak(sh, x=x, h=h, w=w, c=c):
            ctx.move_to(x - w, 1300)
            ctx.line_to(x - w * 0.34, 1300 - h * 0.72)
            ctx.curve_to(x - w * 0.2, 1300 - h, x + w * 0.2, 1300 - h, x + w * 0.34, 1300 - h * 0.72)
            ctx.line_to(x + w, 1300)
            ctx.close_path()
            if sh:
                ctx.set_source_rgba(0.05, 0.1, 0.2, 0.3)
            else:
                ctx.set_source_rgb(*hexc(c))
            ctx.fill()
        _paper(ctx, peak)
    for k in range(6):                                       # dark strata on Kailash's face
        y = 680 + 90 * k
        ww = 120 + 62 * k
        form(ctx, [(560 - ww * 0.2, y), (560 + ww, y + 26), (560 + ww * 0.9, y + 44), (560 - ww * 0.1, y + 18)], hexc("#A8C0DC"), hexc("#6A88B0"),
             (560, y), (560 + ww, y + 40), k=0.05, w=0)
    r = random.Random(142)
    for row, y in enumerate((1250, 1420, 1600)):
        for k in range(9):
            pc.disc(ctx, -40 + 145 * k + (14 + 8 * row) * math.sin(tq * 0.8 + row), y + r.uniform(-24, 24), 100 + 16 * row, "#FFFFFF" if row else "#DCEAF6",
                    lift=5)
        ctx.rectangle(-900, y + 50, W + 1800, 1500)
        ctx.set_source_rgb(*(hexc("#FFFFFF") if row else hexc("#DCEAF6")))
        ctx.fill()


def cross(ctx, u, x=540, y=960, r=330):
    """A red paper cross slapped down over the shot in two strokes."""
    for k, d in enumerate((-1, 1)):
        q = _ease((u - 0.10 * k) / 0.14)
        if q <= 0:
            continue
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(d * 0.78)
        for dx, dy, g, c in ((10, 14, 0, (0.05, 0.02, 0.02, 0.4)), (0, 0, 9, (*pc.PAPER, 1)), (0, 0, 0, (*hexc("#E0201E"), 1))):
            ctx.rectangle(-r - g + dx, -38 - g + dy, (2 * r) * q + 2 * g, 76 + 2 * g)
            ctx.set_source_rgba(*c)
            ctx.fill()
        ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: Ravan over golden Lanka; a red cross lands on NAHI; ASLI: Kuber enthroned."""

    def beats(self, d):
        a = self.cue("ASLI", d * 0.5)
        return {"n": a * 0.62, "a": a}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["n"], "thud"), (b["n"] + 0.1, "thud"), (b["a"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["a"]:
            sx, sy = pc.shake(tq, b["n"], amp=22)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1000, lerp(1.02, 1.14, clamp(tq / b["a"])), k=0.0)
            swarna_lanka(ctx, tq, dusk=0.8)
            piece(ctx, lambda: ravan(ctx, 540, 1.04, tq, mood="anger", joints=WIDE, kinds=("open", "open")), 540, tq, s=1.04, wide=1.5, seed=2)
            pc.bits(ctx, tq, n=22, seed=3, cols=("#FFD86A", "#FFA21E", "#E8401A"), fall=-90, size=(4, 9))
            ctx.restore()
            if tq >= b["n"]:
                cross(ctx, tq - b["n"] + 0.08, y=1120)
                pc.pulse(ctx, (tq - b["n"]) / 0.6, a=0.55)
            pc.label(ctx, 540, 330, ["LANKA", "RAVAN", "KI?"], t + 0.3, red=("RAVAN",), size=100, seed=1)
            pc.label(ctx, 540, 480, ["NAHI!"], tq - b["n"], red=("NAHI!",), size=110, bg="#FFF2D0", seed=2)
        else:
            u = tq - b["a"]
            ctx.save()
            pc.cam(ctx, 540, 1060, lerp(1.12, 1.28, clamp(u / 2.2)), k=0.25)
            kuber_sabha(ctx, tq)
            pc.rays(ctx, 540, 900, 20, 900, "#FFE08A", "#FFF4D0", rot=tq * 0.15, a=0.28)
            throne(ctx, 540, 760, 380, 1500)
            for x, sd in ((170, 1), (910, 2)):
                gold_heap(ctx, x, 1610, 1.0, sd)
            piece(ctx, lambda: kuber(ctx, 540, 1.0, tq, mood="calm", down=True, feet=1500, joints=((-126, -570), (-110, -464), (150, -560), (186, -500)),
                                     kinds=("relaxed", "fist"), mace=(186, -500, 0.12)), 540, tq, s=1.0, wide=1.3, feet=1500, tall=1.1, seed=4)
            ctx.restore()
            pc.label(ctx, 540, 330, ["ASLI", "RAJA:", "KUBER"], u, red=("KUBER",), size=100, seed=3)
            pc.label(ctx, 540, 470, ["RAVAN", "KA", "BADA", "BHAI"], u - 0.7, size=68, bg="#FFF2D0", seed=4)
            pc.tear_in(ctx, u, col="#0E5A4C")
        pc.grain(ctx)


class Nana(Cued):
    """Sumali leans in and whispers by the fire; LANKA: a parchment unrolls, old rakshasas over Lanka, he points."""

    def beats(self, d):
        return {"l": self.cue("LANKA KABHI", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["l"], "thud"), (b["l"] + 0.25, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["l"]:
            lean = _ease(tq / 0.9)
            ctx.save()
            pc.cam(ctx, 560, 1050, lerp(1.05, 1.22, clamp(tq / b["l"])), k=0.2)
            shleshmatak_van(ctx, tq)
            glow(ctx, 540, 1500, 700, hexc("#FF8A2A"), 0.4)
            piece(ctx, lambda: ravan(ctx, 715, 0.86, tq, mood="firm"), 715, tq, s=0.86, wide=1.5, seed=2)
            sx = lerp(130, 235, lean)
            piece(ctx, lambda: sumali(ctx, sx, 1.0, tq, joints=jl(STAND, WHISPER, lean), kinds=("relaxed", "open")), sx, tq, s=1.0, seed=5)
            fire_pit(ctx, 470, 1690, 1.3, tq, 1)
            pc.bits(ctx, tq, n=18, seed=5, cols=("#FFA21E", "#FFE08A"), fall=-140, size=(3, 7), y0=900, y1=1700)
            ctx.restore()
            pc.label(ctx, 540, 330, ["NANA", "SUMALI"], t - 0.1, red=("SUMALI",), size=100, seed=5)
        else:
            u = tq - b["l"]
            op = _ease(u / 0.35)
            ctx.save()
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.08, clamp(u / 2.5)), k=0.0)
            shleshmatak_van(ctx, tq)
            glow(ctx, 560, 900, 620, hexc("#FFB23A"), 0.45)
            hw = 455 * op                                    # the parchment unrolls from its middle

            def sheet():
                form(ctx, [(540 - hw, 520), (540 + hw, 520), (540 + hw, 1230), (540 - hw, 1230)], hexc("#F6E0AE"), hexc("#D0A868"), (540, 520), (540, 1230),
                     k=0.02, w=1.6)
                ctx.save()
                ctx.rectangle(540 - hw + 26, 548, max(1, 2 * hw - 52), 654)
                ctx.clip()
                ctx.translate(70, 60)
                ctx.scale(0.87, 0.87)
                ctx.translate(0, -40)
                swarna_lanka(ctx, tq, dusk=1.0)
                ctx.restore()
                for d in (-1, 1):
                    form(ctx, [(540 + d * hw - 22, 494), (540 + d * hw + 22, 494), (540 + d * hw + 22, 1256), (540 + d * hw - 22, 1256)], hexc("#C88A4A"),
                         hexc("#5A3010"), (540 + d * hw - 22, 0), (540 + d * hw + 22, 0), k=0.05, w=1.4)
            pc.cutout(ctx, sheet, bbox=(40, 480, 1000, 800))
            for k, x in enumerate((330, 480, 630, 780)):     # the rakshasas who once ruled it
                q = _ease((u - 0.35 - 0.12 * k) / 0.25)
                if q > 0:
                    piece(ctx, lambda x=x, k=k: (sumali if k % 2 else prahast)(ctx, x, 0.40, tq + x, joints=LAUGH, kinds=("fist", "fist"),
                                                                       feet=1215 + (1 - q) * 60), x, tq + k, s=0.40, feet=1215, a=q, seed=30 + k)
            piece(ctx, lambda: sumali(ctx, 215, 0.98, tq, joints=jl(WHISPER, POINT, u / 0.4), kinds=("relaxed", "relaxed"), feet=FG + 130), 215, tq, s=0.98,
                  wide=1.2, feet=FG + 130, seed=5)
            piece(ctx, lambda: ravan(ctx, 850, 0.72, tq, mood="shock", flip=True, feet=FG + 130), 850, tq, s=0.72, wide=1.5, feet=FG + 130, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["LANKA", "HAMARI", "THI!"], u, red=("HAMARI",), size=100, seed=6)
            pc.tear_in(ctx, u, col="#0E2030")
        pc.tear_in(ctx, t, col="#0E5A4C")
        pc.grain(ctx)


class Mana(Cued):
    """Ravan's palm goes up and Sumali falls back; KUBER: his close-up, hands folded, Kuber in a paper sun behind."""

    def beats(self, d):
        return {"k": self.cue("KUBER MERE", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "thud"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["k"]:
            up = _ease(tq / 0.35)
            pc.cam(ctx, 560, 1060, lerp(1.1, 1.2, clamp(tq / b["k"])), k=0.2)
            shleshmatak_van(ctx, tq)
            glow(ctx, 540, 1500, 600, hexc("#FF8A2A"), 0.3)
            bx = lerp(270, 190, up)
            piece(ctx, lambda: sumali(ctx, bx, 0.92, tq, mood="shock", joints=jl(POINT, STAND, up), kinds=("open", "open")), bx, tq, s=0.92, wide=1.2, seed=5)
            piece(ctx, lambda: ravan(ctx, 700, 0.98, tq, mood="firm", joints=jl(STAND, STOP, up), kinds=("relaxed", "open"), flip=True), 700, tq, s=0.98,
                  wide=1.5, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RAVAN:", "NAHI!"], t - 0.1, red=("NAHI!",), size=108, seed=7)
        else:
            u = tq - b["k"]
            pc.cam(ctx, 540, 960, lerp(1.0, 1.1, clamp(u / 2)), k=0.0)
            shleshmatak_van(ctx, tq)
            pop = _ease(u / 0.4)
            glow(ctx, 800, 680, 420 * pop, GOLD_A, 0.6)
            pc.disc(ctx, 800, 680, 236 * pop + 1, "#FFE08A")
            ctx.save()
            ctx.arc(800, 680, 232 * pop + 1, 0, math.tau)
            ctx.clip()
            pc.rays(ctx, 800, 680, 18, 300, "#FFD05A", "#FFF0C0", rot=tq * 0.3)
            kuber(ctx, 800, 0.95, tq, mood="smile", joints=BLESS, kinds=("relaxed", "open"), feet=1425)
            ctx.restore()
            piece(ctx, lambda: ravan(ctx, 420, 1.12, tq, mood="calm", joints=NAMASTE, kinds=(None, None), feet=FG + 280), 420, tq, s=1.12, wide=1.5,
                  feet=FG + 280, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["MERE", "BADE", "BHAI", "HAIN"], u, red=("BHAI",), size=92, seed=8)
            pc.tear_in(ctx, u, col="#14343C")
        pc.tear_in(ctx, t, col="#0E2030")
        pc.grain(ctx)


class Laalach(Cued):
    """Extreme close-up: gold light climbs Ravan's face, Lanka glitters in front of him; DOOT: Prahast points at Kuber."""

    def beats(self, d):
        dd = self.cue("DOOT", d * 0.35)
        return {"d": dd, "o": dd + 0.42 * (d - dd)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["d"], "whoosh"), (b["o"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["d"]:
            g = clamp(tq / b["d"])
            ctx.save()
            pc.cam(ctx, 540, head_y(1.2) + 10, lerp(1.8, 2.3, g), k=1.0, ay=980)
            swarna_lanka(ctx, tq, dusk=1.0)
            piece(ctx, lambda: ravan(ctx, 540, 1.2, tq, mood="anger"), 540, tq, s=1.2, wide=1.5, seed=2)
            ctx.restore()
            glow(ctx, 540, 1750, 1100, hexc("#FFB21E"), 0.35 + 0.4 * g)
            ctx.save()                                       # the golden city rising in front of him, like a prize
            ctx.translate(540, 1960 - 170 * _ease(tq / 0.6))
            for k, (x, h) in enumerate(((-420, 170), (-280, 250), (-140, 330), (0, 420), (140, 330), (280, 250), (420, 170))):
                tower(ctx, x, 60, 112, h, tq, seed=k)
            ctx.restore()
            pc.bits(ctx, tq, n=30, seed=9, cols=("#FFE08A", "#FFC23A", "#FFF6D0"), fall=-200, size=(4, 9))
            pc.pulse(ctx, g, a=0.5)
            pc.label(ctx, 540, 330, ["LAALACH", "JEET", "GAYA"], t - 0.05, red=("LAALACH",), size=100, seed=9)
        else:
            u, v = tq - b["d"], tq - b["o"]
            pt = _ease((tq - b["o"]) / 0.3)
            sx, sy = pc.shake(tq, b["o"], amp=14)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 520, 1080, lerp(1.04, 1.16, clamp(u / 2.4)), k=0.2)
            kuber_sabha(ctx, tq)
            throne(ctx, 800, 800, 320, 1520)
            piece(ctx, lambda: kuber(ctx, 800, 0.92, tq, mood="calm" if v < 0 else "firm", down=True, feet=1520, flip=True), 800, tq, s=0.92, wide=1.3, feet=1520,
                  tall=1.1, seed=4)
            piece(ctx, lambda: prahast(ctx, 250, 1.04, tq, joints=jl(STAND, POINT, pt)), 250, tq, s=1.04, wide=1.3, enter=b["d"] - 0.1, side=-1,
                  seed=6)
            ctx.restore()
            if v < 0:
                pc.label(ctx, 540, 330, ["RAVAN", "KA", "DOOT"], u, red=("DOOT",), size=96, seed=10)
            else:
                pc.label(ctx, 540, 330, ["LANKA", "CHHOD", "DO!"], v, red=("CHHOD", "DO!"), size=108, seed=11)
            pc.tear_in(ctx, u, col="#0E5A4C")
        pc.tear_in(ctx, t, col="#3A0A10")
        pc.grain(ctx)


class Pita(Cued):
    """Kuber armed between guards and gold; PHIR BHI: he kneels at the ashram; PITA BOLE: Vishrava's close-up."""

    def beats(self, d):
        q = self.cue("PITA BOLE", d * 0.6)
        return {"p": self.cue("PHIR BHI", d * 0.33), "b": q, "c": q + 0.62 * (d - q)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["p"], "shimmer"), (b["b"], "ghanti"), (b["c"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["p"]:
            ctx.save()
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.12, clamp(tq / b["p"])), k=0.1)
            kuber_sabha(ctx, tq)
            for k, (x, fl) in enumerate(((330, True), (750, False), (130, True), (950, False))):
                ss = 0.74 if k < 2 else 0.86
                ft = 1540 if k < 2 else 1620
                piece(ctx, lambda x=x, fl=fl, ss=ss, ft=ft: yaksha(ctx, x, ss, tq + x, flip=fl, feet=ft), x, tq, s=ss, enter=0.08 * k, side=-1 if x < 540 else 1,
                      feet=ft, seed=20 + k)
            piece(ctx, lambda: kuber(ctx, 540, 1.06, tq, mood="firm", joints=((-126, -570), (-110, -464), (150, -590), (190, -560)), kinds=("relaxed", "fist"),
                                     mace=(190, -560, 0.14)), 540, tq, s=1.06, wide=1.2, seed=4)
            for x, sd in ((210, 5), (870, 6)):
                gold_heap(ctx, x, 1750, 1.25, sd)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SENA", "BHI,", "DHAN", "BHI"], t - 0.1, red=("SENA", "DHAN"), size=96, seed=12)
        elif tq < b["b"]:
            u = tq - b["p"]
            ctx.save()
            pc.cam(ctx, 540, 1150, lerp(1.04, 1.14, clamp(u / 2)), k=0.15)
            ashram(ctx, tq)
            piece(ctx, lambda: vishrava(ctx, 740, 0.98, tq, flip=True, joints=jl(STAND, BLESS, u / 0.6), kinds=("relaxed", "open")), 740, tq, s=0.98, seed=7)
            piece(ctx, lambda: kuber(ctx, 300, 0.98, tq, mood="hope", down=True, joints=NAMASTE, kinds=(None, None)), 300, tq, s=0.98, wide=1.2, seed=4)
            fire_pit(ctx, 530, 1690, 0.9, tq, 3)
            ctx.restore()
            pc.label(ctx, 540, 330, ["PITA", "SE", "POOCHHA"], u, red=("PITA",), size=100, seed=13)
            pc.tear_in(ctx, u, col="#8AB8C8")
        else:
            u, v = tq - b["b"], tq - b["c"]
            ctx.save()
            if v < 0:
                pc.cam(ctx, 560, head_y(1.1) + 70, lerp(1.55, 1.72, clamp(u / 2)), k=1.0)
                ashram(ctx, tq)
                piece(ctx, lambda: vishrava(ctx, 560, 1.1, tq, mood="firm", joints=STOP, kinds=("relaxed", "open"), flip=True), 560, tq, s=1.1, wide=1.2, seed=7)
            else:                                            # the answer lands on Kuber's face
                pc.cam(ctx, 470, head_y(1.1) + 70, lerp(1.6, 1.75, clamp(v / 1.4)), k=1.0)
                ashram(ctx, tq)
                piece(ctx, lambda: kuber(ctx, 470, 1.1, tq, mood="sad", joints=NAMASTE, kinds=(None, None)), 470, tq, s=1.1, wide=1.2, seed=4)
            ctx.restore()
            if v < 0:
                pc.label(ctx, 540, 330, ["VAR", "KA", "GHAMAND"], u, red=("GHAMAND",), size=100, seed=14)
                pc.tear_in(ctx, u, col="#C8DCC8")
            else:
                pc.label(ctx, 540, 330, ["LANKA", "CHHOD", "DO"], v, red=("CHHOD",), size=104, seed=15)
                pc.tear_in(ctx, v, col="#C8DCC8")
        pc.tear_in(ctx, t, col="#0E5A4C")
        pc.grain(ctx)


class Tyag(Cued):
    """Kuber lowers his gada to the ground; SONE KI: the viman rises from Lanka; AUR KAILASH: it reaches the snows."""

    def beats(self, d):
        return {"s": self.cue("SONE KI", d * 0.36), "k": self.cue("AUR KAILASH", d * 0.68)}

    def events(self, d):
        b = self.beats(d)
        return [(0.55, "thud"), (b["s"], "whoosh"), (b["k"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["s"]:
            lay = _ease((tq - 0.15) / 0.55)
            ctx.save()
            pc.cam(ctx, 540, 1120, lerp(1.1, 1.25, clamp(tq / b["s"])), k=0.2)
            swarna_lanka(ctx, tq, dusk=0.25)
            up = ((-126, -570), (-110, -464), (150, -590), (190, -600))
            jj = jl(up, LOWER, lay)
            piece(ctx, lambda: kuber(ctx, 500, 1.06, tq, mood="calm", joints=jj, kinds=("relaxed", "fist" if lay < 0.95 else "open"),
                                     mace=(jj[3][0], jj[3][1], lerp(0.14, 1.35, lay)) if lay < 0.95 else None), 500, tq, s=1.06, wide=1.7, seed=4)
            if lay >= 0.95:                                  # the gada lies on the sand
                pc.cutout(ctx, lambda: gada(ctx, 640, 1700, 1.5), bbox=(560, 1610, 460, 180))
                soft(ctx, 800, 1740, 200, 26, hexc("#FFF2D0"), 0.4 * clamp(1 - (tq - 0.7) * 2))
            ctx.restore()
            pc.label(ctx, 540, 330, ["EK", "BAAN", "BHI", "NAHI"], t - 0.1, red=("NAHI",), size=100, seed=16)
        elif tq < b["k"]:
            u = tq - b["s"]
            q = clamp(u / max(0.6, b["k"] - b["s"]))
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.12, 1.0, _ease(q)), k=0.0)
            swarna_lanka(ctx, tq, dusk=0.5)
            vx, vy = lerp(330, 620, q), lerp(1500, 980, _ease(q))
            glow(ctx, vx, vy - 200, 460, GOLD_A, 0.55)
            viman(ctx, vx, vy + 8 * math.sin(tq * 4), 1.05, tq)
            pc.bits(ctx, tq, n=26, seed=12, cols=("#FFD86A", "#F48FB1", "#FFF2D0"), fall=130)
            ctx.restore()
            pc.label(ctx, 540, 330, ["LANKA", "CHHOD", "DI"], u, red=("CHHOD", "DI"), size=108, seed=17)
            pc.tear_in(ctx, u, col="#2E6E9E")
        else:
            u = tq - b["k"]
            ctx.save()
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.1, clamp(u / 2)), k=0.0)
            kailash(ctx, tq)
            vx = lerp(160, 520, _ease(u / 1.3))
            glow(ctx, vx, 1210, 400, GOLD_A, 0.4)
            viman(ctx, vx, 1420 + 8 * math.sin(tq * 4), 0.95, tq)
            pc.bits(ctx, tq, n=34, seed=13, cols=("#FFFFFF", "#E8F2FF"), fall=110, size=(4, 8))
            ctx.restore()
            pc.label(ctx, 540, 330, ["KAILASH", "CHALE", "GAYE"], u, red=("KAILASH",), size=100, seed=18)
            pc.tear_in(ctx, u, col="#4A78B8")
        pc.tear_in(ctx, t, col="#C8DCC8")
        pc.grain(ctx)


class Sawaal(Cued):
    """Ravan laughs before Lanka's throne in a rain of gold; PAR KYA: the hall reddens, push in on his eyes."""

    def beats(self, d):
        return {"q": self.cue("PAR KYA", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["q"], "thud"), (b["q"] + 0.5, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["q"]) / 0.7)
        ctx.save()
        pc.cam(ctx, 540, lerp(1080, head_y(1.02) + 30, push), lerp(1.04, 1.75, push) + 0.03 * clamp(tq / d), k=push, ay=960)
        lanka_sabha(ctx, tq, throne=False, red=push)
        throne(ctx, 540, 640, 470, 1560)
        for x, sd in ((130, 7), (950, 8)):
            gold_heap(ctx, x, 1690, 1.2, sd)
        piece(ctx, lambda: ravan(ctx, 540, 1.02, tq, mood="joy" if push < 0.4 else "anger", joints=jl(LAUGH, STAND, push),
                                 kinds=("fist", "fist") if push < 0.4 else ("relaxed", "relaxed")), 540, tq, s=1.02, wide=1.5, seed=2)
        ctx.restore()
        pc.bits(ctx, tq, n=30, seed=14, cols=("#FFD86A", "#FFC23A", "#FFF2D0"), fall=220 if push < 0.5 else 60, size=(6, 12))
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["LANKA", "MIL", "GAYI!"], t - 0.1, red=("LANKA",), size=108, seed=19)
        else:
            pc.pulse(ctx, (tq - b["q"]) / 0.7, a=0.6)
            pc.label(ctx, 540, 330, ["LAALACH", "RUKA?"], tq - b["q"], red=("RUKA?",), size=114, seed=20)
            pc.label(ctx, 540, 480, ["HAAN", "YA", "NAHI?"], tq - b["q"] - 0.5, size=74, bg="#FFF2D0", seed=21)
        pc.tear_in(ctx, t, col="#E4F2FA")
        pc.grain(ctx)


SCENES = [Hook, Nana, Mana, Laalach, Pita, Tyag, Sawaal]
SCENE_CLASSES = {"hook": Hook, "nana": Nana, "mana": Mana, "laalach": Laalach, "pita": Pita, "tyag": Tyag, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Sone Ki Lanka Kiski Thi? Ravan Aur Kuber Part 1 #shorts",
        "Ravan Ne Apne Hi Bhai Se Lanka Kyun Chheeni? Part 1 #shorts",
        "Kuber Ne Bina Lade Lanka Kyun Chhod Di? Part 1 #shorts",
    ],
    "thumb_text": "LANKA RAVAN KI NAHI",
    "queries": ["ravan ne lanka kyun chheeni", "kuber aur ravan", "sone ki lanka kiski thi"],
    "description": (
        "Sone ki Lanka kiski thi? Ravan ki nahi, uske bade bhai Kuber ki.\n"
        "Kuber aur Ravan ki asli katha: Ravan ne apne hi bhai se Lanka kyun chheeni, Valmiki Ramayan se.\n\n"
        "Nana Sumali ne Ravan ko bhadkaya ki Lanka kabhi rakshason ki thi. Ravan ne pehle mana kiya, kyunki Kuber uske bade "
        "bhai the. Phir Prahast ki baaton mein aakar usne doot bhej diya. Kuber ke paas sena bhi thi aur dhan bhi, par pita "
        "Vishrava ki salah par unhone bina yuddh Lanka chhod di aur Kailash chale gaye.\n\n"
        "Source: Valmiki Ramayan, Uttara Kand, Sarga 11. Is sarga mein Kuber ke vaahan ka naam nahi hai; video ka udta viman "
        "chitran ke liye hai.\n\n"
        "Kya Ravan ka laalach Lanka par ruka? Comment mein haan ya nahi likhiye. Aage ki katha Part 2 mein."
    ),
    "tags": ["ravan", "kuber", "ravan aur kuber", "ravan kuber story", "sone ki lanka", "lanka kiski thi", "रावण", "कुबेर",
             "सोने की लंका", "रावण और कुबेर", "valmiki ramayan", "uttara kand", "divya rahasya"],
    "hashtags": ["#Shorts", "#Ramayan", "#DivyaRahasya"],
    "pinned_comment": "Kuber ke paas sena bhi thi, dhan bhi, phir bhi bina lade Lanka chhod di. Kya Ravan ka laalach yahan ruka? 🙏",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.02, k=0.0)
    swarna_lanka(ctx, tq, dusk=0.8)
    piece(ctx, lambda: ravan(ctx, 335, 0.86, tq, mood="anger", joints=STAND), 335, 0.0, s=0.86, wide=1.5, seed=2)
    piece(ctx, lambda: kuber(ctx, 785, 1.06, tq, mood="calm", joints=((-126, -570), (-110, -464), (146, -580), (140, -540)), kinds=("relaxed", "fist"),
                             mace=(140, -540, 0.07), feet=FG + 90), 785, 0.0, s=1.06, wide=1.3, feet=FG + 90, seed=4)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    for s, y, size, c, sw in (("LANKA RAVAN KI", 200, 150, (1, 1, 1), 16), ("THI HI NAHI!", 370, 170, GOLD_A, 20)):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 552, ["PART", "1"], 1.0, red=("1",), size=104, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
