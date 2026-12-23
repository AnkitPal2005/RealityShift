"""Eklavya Ka Angootha: Thukraya Hua Shishya Aur Guru Dakshina (~57 s, 8 scenes). PAPER CUT-OUT, sigma story.

Same standard as angad_pair.py / geeta_niyam_22_bharosa.py (memory: bhishma-short-style): paper cut-out pieces
(core/papercut.py), big murti-standard characters with their own heads (no clones), camera on every shot, no
bottom subtitles, FULL_BLEED. Facts from Mahabharat Adi Parva (Sambhava Parva) adhyay 131 (Gita Press numbering).

  1. hook     - Frame 1: Eklavya draws his bow at a barking dog; seven arrows fill its mouth; close on his face
  2. inkaar   - Drona's gurukul in Hastinapur (huts, banyan with the wooden bird, straw targets): Eklavya walks in,
                bows; two-shot, Drona's palm says no, Eklavya's head drops
  3. murti    - Forest: he walks in alone, kneels and shapes Drona in clay (idol rises in stages), then shoots at the
                target tree while day turns to night and back (arrows pile up)
  4. kutta    - Stream and bamboo: the hunting party (Yudhishthir, Bhima, Arjun, a servant) with the dog; the dog runs
                ahead and barks; Eklavya shoots, arrows fly one by one into its mouth
  5. sawaal   - The Pandavas stare at the dog ("KAUN HO TUM?"), close on proud Eklavya; then Drona's hut at night:
                Arjun's angry close-up, Drona's shocked reaction
  6. dakshina - Back-and-forth in the forest: Eklavya prostrate before Drona and Arjun; Drona's close-up asks; Eklavya
                "JO MAANGEN"; push into his raised right hand, ring of gold round the thumb
  7. tyag     - Eklavya smiles, knife in hand; flash cut; he lays the thumb on a leaf at Drona's feet; tilt down
  8. lagan    - Dawn forest: bandaged hand, the arrow wobbles off-centre; wide on him bowing to the garlanded idol;
                takeaway + the one question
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
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.hanuman_sindoor import draw_gada

# ============================================================ settings
TOPIC = "EKLAVYA DRONACHARYA GURU DAKSHINA MAHABHARAT"
OUTPUTS = {"edge": "eklavya_drona_short.mp4", "files": "eklavya_drona_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 116
MUSIC_SEED = 4501
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Mahabharat, Adi Parva (Sambhava Parva), Adhyay 131 (Gita Press; Ganguli Section 134; critical ed. 1.123): "
    "Eklavya, son of the Nishada king Hiranyadhanu, comes to Drona; Drona does not take him as a pupil because he "
    "is a Nishada; Eklavya touches his feet, goes to the forest, makes a clay image of Drona, treats it as his guru "
    "and practises.",
    "Mahabharat, Adi Parva, Adhyay 131 (same section): the princes go hunting with a servant and a dog; the dog "
    "barks at Eklavya, who fills its mouth with seven arrows at once; asked, he names Drona as his guru; Arjun "
    "reminds Drona of his promise that no pupil would surpass him; Drona asks for the right thumb as dakshina; "
    "Eklavya gives it at once, cheerfully, and afterwards shoots with his fingers but is no longer as quick.",
    "Note: the popular telling that Eklavya shot the dog 'by sound alone' is not in the Mahabharat text and is "
    "not used here.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Eklavya draws at a barking dog; seven arrows fill its mouth; close on him",
     "vo": [("punch", [("एक कुत्ता भौंका...", "EK KUTTA BHAUNKA..."),
                       ("पलक झपकते, मुंह में सात बाण भर गए।", "PALAK JHAPAKTE, MUNH MEIN SAAT BAAN BHAR GAYE."),
                       ("चलाने वाला, गुरु का ठुकराया लड़का था।", "CHALAANE WAALA, GURU KA THUKRAAYA LADKA THA.")], 0.10)]},
    {"key": "inkaar", "text": "", "visual": "Drona's gurukul: Eklavya bows; Drona's palm says no; Eklavya's head drops",
     "vo": [("tell", [("निषादराज हिरण्यधनु का बेटा एकलव्य,", "NISHAADRAAJ HIRANYADHANU KA BETA EKLAVYA,"),
                      ("द्रोण से धनुर्विद्या सीखने आया।", "DRON SE DHANURVIDYA SEEKHNE AAYA."),
                      ("पर द्रोण ने उसे निषाद जानकर,", "PAR DRON NE USE NISHAAD JAANKAR,"),
                      ("शिष्य बनाने से मना कर दिया।", "SHISHYA BANAANE SE MANA KAR DIYA.")], 0.08)]},
    {"key": "murti", "text": "", "visual": "Forest: Eklavya shapes Drona in clay, then shoots at a tree through day and night",
     "vo": [("build", [("एकलव्य वन लौट आया।", "EKLAVYA VAN LAUT AAYA."),
                       ("मिट्टी से द्रोण की मूर्ति बनाई,", "MITTI SE DRON KI MURTI BANAAYI,"),
                       ("उसे ही गुरु माना, और दिन-रात अभ्यास किया।", "USE HI GURU MAANA, AUR DIN-RAAT ABHYAAS KIYA.")], 0.08)]},
    {"key": "kutta", "text": "", "visual": "Hunting party with the dog by the stream; the dog barks; arrows fly into its mouth",
     "vo": [("tell", [("एक दिन राजकुमार शिकार पर निकले।", "EK DIN RAJKUMAR SHIKAAR PAR NIKLE."),
                      ("उनका कुत्ता एकलव्य पर भौंका।", "UNKA KUTTA EKLAVYA PAR BHAUNKA."),
                      ("एकलव्य ने एक साथ सात बाण छोड़े...", "EKLAVYA NE EK SAATH SAAT BAAN CHHODE..."),
                      ("मुंह बाणों से भर गया।", "MUNH BAANON SE BHAR GAYA.")], 0.08)]},
    {"key": "sawaal", "text": "", "visual": "Pandavas stunned; Eklavya names Drona; Arjun confronts Drona at night",
     "vo": [("build", [("पांडव दंग रह गए— कौन हो तुम?", "PAANDAV DANG REH GAYE— KAUN HO TUM?"),
                       ("उत्तर मिला— द्रोण का शिष्य।", "UTTAR MILA— DRON KA SHISHYA."),
                       ("अर्जुन गुरु से बोले—", "ARJUN GURU SE BOLE—"),
                       ("आपने कहा था, आपका कोई शिष्य मुझसे आगे नहीं होगा!", "AAPNE KAHA THA, AAPKA KOI SHISHYA MUJHSE AAGE NAHI HOGA!")], 0.08)]},
    {"key": "dakshina", "text": "", "visual": "Eklavya prostrate; Drona asks dakshina; JO MAANGEN; push into the right thumb",
     "vo": [("low", [("द्रोण वन पहुंचे। एकलव्य चरणों में गिर पड़ा।", "DRON VAN PAHUNCHE. EKLAVYA CHARANON MEIN GIR PADA."),
                     ("द्रोण बोले— शिष्य हो, तो गुरुदक्षिणा दो।", "DRON BOLE— SHISHYA HO, TO GURUDAKSHINA DO.")], 0.08),
            ("punch", [("आज्ञा दीजिए गुरुदेव, जो मांगें।", "AAGYA DIJIYE GURUDEV, JO MAANGEN."),
                       ("दाहिने हाथ का अंगूठा।", "DAAHINE HAATH KA ANGOOTHA.")], 0.10)]},
    {"key": "tyag", "text": "", "visual": "Eklavya smiles; flash cut; the thumb laid on a leaf at Drona's feet",
     "vo": [("whisper", [("एकलव्य मुस्कुराया।", "EKLAVYA MUSKURAAYA.")], 0.10),
            ("punch", [("बिना रुके, अंगूठा काटकर गुरु के चरणों में रख दिया।", "BINA RUKE, ANGOOTHA KAATKAR GURU KE CHARANON MEIN RAKH DIYA.")], 0.10)]},
    {"key": "lagan", "text": "", "visual": "Dawn: bandaged hand, the arrow wobbles; Eklavya bows to the clay guru; the question",
     "vo": [("warm", [("उसके बाणों में वह फुर्ती न रही,", "USKE BAANON MEIN WAH PHURTI NA RAHI,"),
                      ("पर नाम अमर हो गया।", "PAR NAAM AMAR HO GAYA."),
                      ("हुनर गुरु देता है, लगन अपनी होती है।", "HUNAR GURU DETA HAI, LAGAN APNI HOTI HAI.")], 0.08),
            ("ask", [("आपकी नज़र में, द्रोण सही थे या गलत?", "AAPKI NAZAR MEIN, DRON SAHI THE YA GALAT?"),
                     ("नीचे लिखिए।", "NEECHE LIKHIYE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"EKLAVYA": hexc("#69F0AE"), "DRON": GOLD_A, "DRONACHARYA": GOLD_A, "ARJUN": hexc("#82C4FF"),
                 "SAAT": GOLD_A, "BAAN": GOLD_A, "MURTI": GOLD_A, "GURUDAKSHINA": hexc("#FF8A80"),
                 "ANGOOTHA": hexc("#FF8A80"), "LAGAN": hexc("#69F0AE")})

# ============================================================ framing
FG = 1660          # feet of foreground figures


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


def jl(a, b, u):
    """Blend two joint sets (elbow, wrist, elbow, wrist): gestures change over time, not in one jump."""
    u = clamp(u)
    return tuple((lerp(pa[0], pb[0], u), lerp(pa[1], pb[1], u)) for pa, pb in zip(a, b))


# ============================================================ cast: own heads + colours
EK_SKIN = (hexc("#B47A50"), hexc("#7E4A28"), hexc("#3A1E0C"))
EK_ROBE = (hexc("#6A5040"), hexc("#3A2618"), hexc("#160C06"))          # black-brown deer hide
DR_SKIN = (hexc("#F2C8A0"), hexc("#CC9064"), hexc("#764628"))
DR_ROBE = (hexc("#FFB45A"), hexc("#D0661E"), hexc("#5E2606"))          # saffron of the acharya
AR_SKIN = (hexc("#E6B488"), hexc("#B47A4E"), hexc("#5C3418"))
AR_ROBE = (hexc("#9CCBF4"), hexc("#3A7AC8"), hexc("#12305C"))
BH_SKIN = (hexc("#DCA070"), hexc("#A86A3C"), hexc("#542C10"))
BH_ROBE = (hexc("#F07A5A"), hexc("#B02C1C"), hexc("#4A0A06"))
YU_SKIN = (hexc("#EEC49C"), hexc("#C48C60"), hexc("#6C4224"))
YU_ROBE = (hexc("#FFE48A"), hexc("#D8A42A"), hexc("#6A4A08"))
SE_SKIN = (hexc("#C89068"), hexc("#94603A"), hexc("#462A14"))
SE_ROBE = (hexc("#D8E4B0"), hexc("#8AA05A"), hexc("#3A4A1C"))
CLAY = (hexc("#D8955E"), hexc("#A2602E"), hexc("#4E2A10"))


def head_eklavya(ctx, t):
    """Nishad boy: matted locks to the shoulders, a vine band with a hawk feather, wooden bead ear-rings, ochre dots."""
    hi, lo = hexc("#2C2018"), hexc("#0A0604")
    for d in (-1, 1):
        for k in range(3):
            sw = 3 * math.sin(t * 2 + k + d)
            m.tube(ctx, [(d * (34 + 6 * k), -40), (d * (52 + 5 * k), 0), (d * (56 + 4 * k) + sw, 44), (d * (50 + 6 * k) + sw, 86)],
                   [9, 9, 8, 6], (hi, mix(hi, lo, 0.5), lo), layers=6, edge=0.8)
    form(ctx, [(-48, -14), (-54, -46), (-34, -78), (0, -92), (34, -78), (54, -46), (48, -14), (40, -32), (30, -24), (18, -42),
               (4, -30), (-8, -44), (-22, -30), (-34, -42), (-42, -26)], hi, lo, (-40, -88), (40, -20), k=0.14, w=1.0)
    for k in range(9):                                       # twisted strands across the crown
        x0 = -40 + 10 * k
        ctx.move_to(x0, -78 + abs(k - 4) * 3)
        ctx.curve_to(x0 + 4, -62, x0 - 3, -46, x0 + 2, -32)
        stroke(ctx, hexc("#5A4434"), 1.6, 0.6)
    ctx.move_to(-52, -50)                                    # the vine band
    ctx.curve_to(-24, -66, 24, -66, 52, -50)
    stroke(ctx, hexc("#2E5A1E"), 7)
    for k in range(7):
        x = -42 + 14 * k
        form(ctx, [(x, -60), (x + 7, -70), (x + 12, -60), (x + 6, -54)], hexc("#7AC04A"), hexc("#2E6A1E"), (x, -70), (x + 12, -54), w=0.6)
    form(ctx, [(-40, -58), (-58, -110), (-66, -160), (-52, -126), (-34, -66)], hexc("#C86A34"), hexc("#3A1A08"),
         (-60, -150), (-36, -60), k=0.15, w=1.0)                # hawk feather
    for k in range(6):
        y = -70 - 14 * k
        line(ctx, [(-40 - k * 3.6, y), (-52 - k * 3.6, y - 8)], hexc("#F2D2A0"), 1.4, 0.7)
    for d in (-1, 1):
        for k in range(3):
            circle(ctx, d * 50, 24 + 9 * k, 4.6 - k * 0.6, hexc("#6A3A18"))
            circle(ctx, d * 50 - 1, 23 + 9 * k, 1.6, hexc("#C88A50"))
    for k in (-1, 0, 1):
        circle(ctx, k * 9, -34, 2.8, hexc("#E07A2A"))


def head_drona(ctx, t):
    """Acharya Drona: white hair in a top-knot with rudraksha, tripundra, long white beard open round the mouth."""
    w1, w2 = hexc("#F6F6F8"), hexc("#9AA0AE")
    for d in (-1, 1):
        form(ctx, [(d * 38, -30), (d * 54, -10), (d * 58, 30), (d * 50, 74), (d * 40, 60), (d * 40, 16)], w1, w2, (-58, -30), (58, 70), w=1.0)
    form(ctx, [(-40, 12), (-38, 50), (-24, 92), (-8, 128), (0, 140), (8, 128), (24, 92), (38, 50), (40, 12), (26, 34), (12, 32), (0, 33),
               (-12, 32), (-26, 34)], w1, w2, (-40, 20), (40, 130), k=0.14, w=1.1)
    for k in range(-4, 5):
        ctx.move_to(k * 7, 52)
        ctx.curve_to(k * 7.5, 76, k * 5, 100, k * 2.4, 126)
        stroke(ctx, hexc("#8890A0"), 1.2, 0.5)
    form(ctx, [(-11, 22), (-4, 20), (0, 21), (4, 20), (11, 22), (7, 27), (0, 28), (-7, 27)], hexc("#C46A56"), hexc("#883C2E"),
         (-11, 20), (11, 28), w=0.7)
    for d in (-1, 1):
        form(ctx, [(0, 15), (d * 12, 11), (d * 28, 19), (d * 32, 30), (d * 22, 24), (d * 10, 19), (0, 18)], w1, w2, (0, 10), (0, 30), w=0.7)
        form(ctx, [(d * 5, -15), (d * 20, -25), (d * 37, -17), (d * 21, -19)], w1, w2, (0, -25), (0, -14), w=0.7)
    form(ctx, [(-48, -10), (-50, -40), (-32, -70), (0, -82), (32, -70), (50, -40), (48, -10), (40, -30), (22, -48), (0, -52),
               (-22, -48), (-40, -30)], w1, w2, (-40, -80), (44, -20), k=0.15, w=1.1)
    form(ctx, [(-22, -76), (-30, -112), (-14, -138), (0, -142), (14, -138), (30, -112), (22, -76)], w1, w2, (-28, -140), (28, -76), w=1.1)
    for rx in (-16, -8, 0, 8, 16):
        circle(ctx, rx, -80, 4.4, hexc("#7A3412"))
        circle(ctx, rx - 1, -81, 1.6, hexc("#D8844A"), 0.7)
    for k in range(3):
        line(ctx, [(-22, -44 + 6 * k), (22, -44 + 6 * k)], hexc("#FFF6E8"), 2.6)
    circle(ctx, 0, -37, 4.0, hexc("#D81E24"))


def head_arjun(ctx, t):
    """Arjun: black curls to the shoulder, makara kundal, tall mukut with a blue stone."""
    hi, lo = hexc("#2A1E1E"), hexc("#0A0606")
    for d in (-1, 1):
        form(ctx, [(d * 34, -40), (d * 54, -20), (d * 58, 20), (d * 52, 60), (d * 40, 50), (d * 42, 10)], hi, lo, (-58, -40), (58, 60), w=1.0)
        ctx.new_sub_path()
        ctx.arc(d * 50, 34, 9, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
        gem(ctx, d * 50, 46, 4, hexc("#2E7EDC"))
    m.fringe(ctx, hi, lo)
    line(ctx, [(0, -34), (0, -18)], hexc("#D81E24"), 4)
    mukut(ctx, h=112, stone="#2E7EDC")


def head_bhima(ctx, t):
    """Bhima: heavy upturned moustache, stubble jaw, broad short mukut with a red stone, big gold rings."""
    hi, lo = hexc("#2A1C16"), hexc("#0A0604")
    soft(ctx, 0, 44, 36, 16, (0.2, 0.12, 0.08), 0.35)
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 21), (d * 32, 28), (d * 44, 18), (d * 42, 34), (d * 18, 35), (0, 31)], mix(hi, (0.3, 0.2, 0.2), 0.3), lo,
             (0, 18), (0, 36), k=0.12, w=0.8)
        form(ctx, [(d * 36, -30), (d * 54, -14), (d * 56, 18), (d * 46, 30), (d * 40, 0)], hi, lo, (-56, -30), (56, 30), w=1.0)
        circle(ctx, d * 51, 30, 5, GOLD_L)
        ctx.new_sub_path()
        ctx.arc(d * 51, 44, 12, 0, math.tau)
        stroke(ctx, GOLD_L, 5)
    m.fringe(ctx, hi, lo)
    mukut(ctx, h=84, stone="#D81E24")


def head_yudhishthir(ctx, t):
    """Yudhishthir: neat dark beard, vertical tilak, the tallest mukut with a pearl."""
    m.dark_beard(ctx)
    m.fringe(ctx, hexc("#2E2226"), hexc("#0E0A0C"))
    line(ctx, [(0, -40), (0, -16)], hexc("#FFF2D8"), 5)
    line(ctx, [(0, -36), (0, -20)], hexc("#D81E24"), 2.4)
    mukut(ctx, h=136, stone="#F4F0E6")


def head_sevak(ctx, t):
    """The servant who led the hunting dog: leaf-green pagdi, thin moustache."""
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 12, 23), (d * 26, 29), (d * 22, 33), (d * 10, 31), (0, 30)], hexc("#2A1C16"), hexc("#0A0604"),
             (0, 22), (0, 34), w=0.6)
    form(ctx, [(-56, -18), (-58, -58), (-36, -92), (0, -102), (36, -92), (58, -58), (56, -18), (30, -32), (0, -36), (-30, -32)],
         hexc("#9CC860"), hexc("#3A6A1E"), (-50, -90), (50, -20), k=0.15, w=1.4)
    for k in range(4):
        ctx.move_to(-54, -28 - 16 * k)
        ctx.curve_to(-20, -48 - 14 * k, 20, -52 - 12 * k, 54, -32 - 16 * k)
        stroke(ctx, hexc("#2E5214"), 2.2, 0.6)
    form(ctx, [(34, -80), (60, -110), (52, -70)], hexc("#9CC860"), hexc("#3A6A1E"), (34, -110), (60, -70), w=1.0)


p.CAST.update({
    "eklavya": (EK_SKIN, p.SARI, p.BLOUSE),
    "drona": (DR_SKIN, p.SARI, p.BLOUSE),
    "arjun_ek": (AR_SKIN, p.SARI, p.BLOUSE),
    "bhima_ek": (BH_SKIN, p.SARI, p.BLOUSE),
    "yudhi_ek": (YU_SKIN, p.SARI, p.BLOUSE),
    "sevak_ek": (SE_SKIN, p.SARI, p.BLOUSE),
})
p.HEADS.update({"eklavya": head_eklavya, "drona": head_drona, "arjun_ek": head_arjun, "bhima_ek": head_bhima,
                "yudhi_ek": head_yudhishthir, "sevak_ek": head_sevak})

# ============================================================ poses (rig coords: shoulders at (+-86, -686), head -800)
DRAW = ((-150, -690), (40, -712), (200, -700), (300, -708))        # full draw, facing right: bow arm out right
HOLD = ((-126, -570), (-110, -464), (132, -560), (150, -452))      # bow held low at the right side
NO = ((-126, -570), (-110, -464), (176, -690), (250, -800))        # right palm raised: "no"
ASK = ((-126, -570), (-110, -464), (180, -600), (270, -620))       # right palm held out, asking
POINT = ((-126, -570), (-110, -464), (190, -690), (310, -720))     # arm flung out pointing
SHOCK = ((-150, -600), (-150, -730), (150, -600), (150, -730))     # both hands up
BOW_LOW = ((-90, -560), (40, -520), (90, -560), (-40, -520))       # kneeling, hands joined low
OFFER = ((-110, -560), (-20, -470), (130, -560), (230, -470))      # kneeling, both hands forward and low
KNIFE = ((-126, -570), (-110, -464), (150, -640), (120, -780))     # right hand raised with the knife
LEASH = ((-126, -570), (-110, -464), (150, -560), (240, -500))     # holding the dog's rope forward
HIPS = ((-176, -580), (-84, -470), (176, -580), (84, -470))
FOLD = ((-90, -600), (40, -610), (90, -600), (-40, -610))          # arms folded across the chest
REACH = ((-60, -900), (-10, -1030), (60, -900), (10, -1030))       # both arms stretched past the head, palms joined
OFFER_LOW = ((-110, -560), (-20, -470), (150, -430), (260, -270))  # kneeling, right hand down at the ground
SHAPE_A = ((-110, -560), (-20, -470), (150, -520), (270, -470))    # kneeling, hands pressing the clay
SHAPE_B = ((-110, -560), (-10, -500), (160, -560), (290, -560))


def bow_local(c, gx, gy, nock=None, arrow=False, h=190, wob=0.0):
    """Bow gripped at (gx, gy) in rig coords, bulging forward (+x). nock = x the string is drawn back to."""
    tx = gx - 34
    nx = tx if nock is None else min(nock, tx)
    c.move_to(tx, gy - h)
    c.curve_to(gx + 26, gy - h * 0.5, gx + 26, gy + h * 0.5, tx, gy + h)
    stroke(c, hexc("#2A1406"), 15)
    c.move_to(tx, gy - h)
    c.curve_to(gx + 26, gy - h * 0.5, gx + 26, gy + h * 0.5, tx, gy + h)
    stroke(c, hexc("#8A4E20"), 9)
    for ty in (gy - h, gy + h):
        circle(c, tx, ty, 6, GOLD_L)
    line(c, [(tx, gy - h), (nx, gy), (tx, gy + h)], hexc("#FFF6DC"), 2.4, 0.95)
    if arrow:
        arrow_at(c, nx, gy + wob, gx + 110, gy - wob)


def arrow_at(c, x0, y0, x1, y1, w=4.0, glint=False):
    """Arrow from nock (x0, y0) to tip (x1, y1)."""
    a = math.atan2(y1 - y0, x1 - x0)
    ca, sa = math.cos(a), math.sin(a)
    line(c, [(x0, y0), (x1 - 18 * ca, y1 - 18 * sa)], hexc("#3A2410"), w + 2.2)
    line(c, [(x0, y0), (x1 - 18 * ca, y1 - 18 * sa)], hexc("#E8C88A"), w)
    c.move_to(x1, y1)
    c.line_to(x1 - 22 * ca - 8 * sa, y1 - 22 * sa + 8 * ca)
    c.line_to(x1 - 22 * ca + 8 * sa, y1 - 22 * sa - 8 * ca)
    c.close_path()
    rgba(c, hexc("#C8CED8"))
    c.fill()
    for d in (-1, 1):
        c.move_to(x0 + 4 * ca, y0 + 4 * sa)
        c.line_to(x0 + 26 * ca - d * 10 * sa, y0 + 26 * sa + d * 10 * ca)
        c.line_to(x0 + 30 * ca, y0 + 30 * sa)
        c.close_path()
        rgba(c, hexc("#D84A2A"))
        c.fill()
    if glint:
        soft(c, x1, y1, 26, 26, GOLD_A, 0.6)


def quiver(c):
    """Bamboo quiver across the back (rig coords, drawn before the body)."""
    c.save()
    c.translate(-40, -700)
    c.rotate(-0.35)
    form(c, [(-26, -40), (26, -40), (22, 250), (-22, 250)], hexc("#C89050"), hexc("#5A3412"), (-26, 0), (26, 0), k=0.05, w=1.4)
    for y in (0, 110, 220):
        line(c, [(-24, y), (24, y)], hexc("#3A1E08"), 4)
    for k in range(4):
        x = -16 + 11 * k
        line(c, [(x, -40), (x - 4, -86)], hexc("#E8C88A"), 4)
        form(c, [(x - 4, -86), (x - 12, -120), (x - 4, -110), (x + 4, -120)], hexc("#E85A3A"), hexc("#7A1A0A"), (x, -120), (x, -86), w=0.6)
    c.restore()


def _rig(ctx, x, feet, s, flip, fn):
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(-s if flip else s, s)
    fn(ctx)
    ctx.restore()


def eklavya(ctx, x, s, t, mood="firm", joints=None, kinds=("relaxed", "relaxed"), flip=False, down=False, front=None,
            feet=FG, back=True, bandage=False):
    if back:
        _rig(ctx, x, feet + (226 * s if down else 0), s, flip, quiver)

    def fr(c):
        if front:
            front(c)
        if bandage:                                          # cloth wound round the right hand
            J = joints or HOLD
            wx, wy = J[1]
            for k in range(3):
                line(c, [(wx - 14, wy - 8 - 8 * k), (wx + 14, wy - 14 - 8 * k)], hexc("#F4ECD8"), 7)
    purush(ctx, x, feet, s, t, "eklavya", mood=mood, robe=EK_ROBE, border=hexc("#C8884A"), joints=joints, kinds=kinds,
           flip=flip, down=down, front=fr)


def drona(ctx, x, s, t, mood="firm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, feet=FG, down=False):
    purush(ctx, x, feet, s, t, "drona", mood=mood, robe=DR_ROBE, border=hexc("#7A1A10"), joints=joints, kinds=kinds,
           flip=flip, front=front, down=down)


def arjun(ctx, x, s, t, mood="firm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, feet=FG, bow=True):
    if bow:
        _rig(ctx, x, feet, s, flip, quiver)
    purush(ctx, x, feet, s, t, "arjun_ek", mood=mood, robe=AR_ROBE, border=GOLD_L, joints=joints, kinds=kinds,
           flip=flip, front=front)


def bhima(ctx, x, s, t, mood="firm", joints=None, kinds=("relaxed", "fist"), flip=False):
    purush(ctx, x, FG, s, t, "bhima_ek", mood=mood, robe=BH_ROBE, border=GOLD_L, joints=joints or HOLD, kinds=kinds,
           flip=flip, front=lambda c: draw_gada(c, 150, -400, 0.95))


def yudhishthir(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False):
    purush(ctx, x, FG, s, t, "yudhi_ek", mood=mood, robe=YU_ROBE, border=hexc("#B8281E"), joints=joints, kinds=kinds, flip=flip)


def sevak(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "fist"), flip=False):
    purush(ctx, x, FG, s, t, "sevak_ek", mood=mood, robe=SE_ROBE, border=hexc("#5A3A1A"), joints=joints, kinds=kinds, flip=flip)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    """A cut-out figure: clip box sized from the rig (feet at y=0, crown ~-1010), so masks stay cheap."""
    w = 300 * s * wide
    hgt = 1100 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - hgt, 2 * w, hgt + 60))


# ============================================================ props
def _paper(ctx, draw, dx=8, dy=10):
    """Path-building fn drawn as paper: dark lift shadow first, then the piece."""
    ctx.save()
    ctx.translate(dx, dy)
    draw(True)
    ctx.restore()
    draw(False)


def dog(ctx, x, y, s, t, bark=0.0, arrows=0, flip=False, run=0.0):
    """The hunting dog (a lean hound), side view facing right; (x, y) = ground under its body. bark 0..1 opens the
    jaw; arrows = how many shafts fill its mouth (fletchings sticking out forward); run swings the legs."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    L, B, D = hexc("#E8B070"), hexc("#B0703A"), hexc("#4A2A10")
    ph = t * 14
    wag = 0.5 * math.sin(t * 11)
    m.tube(ctx, [(-96, -236), (-140, -272), (-150 + 20 * wag, -330), (-128 + 30 * wag, -368)], [12, 10, 8, 5], (L, B, D), layers=8)
    for k, (lx, ph0, back) in enumerate(((-78, 0, 1), (70, math.pi, 1), (-52, math.pi, 0), (96, 0, 0))):
        sw = 34 * math.sin(ph + ph0) * run
        col = (mix(L, D, 0.35), mix(B, D, 0.4), D) if back else (L, B, D)
        m.tube(ctx, [(lx, -200), (lx + sw * 0.4 - 6, -110), (lx + sw, -14)], [20, 12, 10], col, layers=8)
        form(ctx, [(lx + sw - 12, -16), (lx + sw + 22, -16), (lx + sw + 24, 0), (lx + sw - 12, 0)], B, D, (lx, -16), (lx, 0), w=0.8)
    form(ctx, [(-110, -230), (-80, -262), (20, -262), (110, -270), (150, -240), (140, -170), (90, -150), (-10, -178), (-100, -186)],
         L, D, (-100, -270), (100, -150), k=0.18, w=1.6,
         blobs=[(-30, -250, 70, 14, (1, 0.95, 0.85), 0.35), (118, -180, 30, 30, hexc("#FFF2DC"), 0.85)])
    form(ctx, [(96, -250), (130, -320), (160, -350), (196, -330), (176, -260), (140, -220)], L, B, (100, -350), (170, -220), w=1.2)
    for w_, c_ in ((13, hexc("#5A0A0A")), (8, hexc("#D8282A"))):     # red collar: a hunting dog, not a stray
        line(ctx, [(140, -330), (170, -300), (192, -296)], c_, w_)
    circle(ctx, 170, -292, 6, GOLD_L)
    hx, hy = 186, -360
    op = 0.62 * bark
    ctx.save()                                               # lower jaw, swings open on a bark
    ctx.translate(hx + 6, hy + 14)
    ctx.rotate(op)
    form(ctx, [(-10, 0), (64, 2), (70, 12), (0, 22), (-16, 14)], B, D, (0, 0), (0, 22), k=0.12, w=1.0)
    if op > 0.2:
        form(ctx, [(10, 2), (58, 4), (54, 10), (12, 10)], hexc("#D84A4A"), hexc("#8A1A1A"), (0, 2), (0, 10), w=0)
    ctx.restore()
    ctx.save()
    ctx.translate(hx, hy)
    form(ctx, [(-40, -6), (-34, -38), (0, -52), (34, -40), (80, -24), (92, -6), (70, 10), (10, 16), (-30, 16)], L, B, (-30, -46), (80, 16),
         k=0.16, w=1.4, blobs=[(-6, -34, 26, 12, (1, 0.95, 0.85), 0.4)])
    circle(ctx, 90, -12, 8, hexc("#1A0E08"))
    circle(ctx, 20, -24, 6.5, hexc("#1A0E08"))
    circle(ctx, 18.5, -25.5, 2.2, (1, 1, 1))
    line(ctx, [(8, -36), (30, -34)], D, 3)                    # brow
    form(ctx, [(-22, -40), (-34, -74), (-6, -58), (6, -44)], B, D, (-34, -74), (6, -40), k=0.12, w=1.0)   # half-pricked ear
    if bark > 0.3:
        for k in range(3):                                   # bark lines
            r = 46 + 28 * k
            ctx.new_sub_path()
            ctx.arc(96, 14, r, -0.6, 0.6)
            stroke(ctx, hexc("#FFF6DC"), 6, 0.85 * bark)
    ctx.restore()
    if arrows:
        mx, my = hx + 60, hy + 12
        for k in range(arrows):
            a = -0.5 + 1.0 * (k / 6.0)
            ln = 210
            ex, ey = mx + ln * math.cos(a), my + ln * math.sin(a)
            arrow_at(ctx, ex, ey, mx - 10 * math.cos(a), my - 10 * math.sin(a), w=5.0)
    ctx.restore()


DOG_HEAD = (190, -360)                                        # where the head sits in dog() coordinates


def clay_murti(ctx, x, y, s=1.0, u=1.0, garland=0.0, shine=0.0):
    """Drona shaped in clay, seated on a mud platform. u 0..1 builds it in four stages (base, legs, body, head)."""
    if u <= 0:
        return
    L, B, D = CLAY
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if shine > 0:
        soft(ctx, 0, -280, 260, 260, GOLD_A, 0.45 * shine)
    st = [clamp(u * 4 - k) for k in range(4)]

    def grow(k, draw, base_y):
        if st[k] <= 0:
            return
        ctx.save()
        ctx.translate(0, base_y)
        ctx.scale(1, st[k])
        ctx.translate(0, -base_y)
        draw()
        ctx.restore()

    def base():
        form(ctx, [(-150, 0), (150, 0), (130, -70), (-130, -70)], mix(B, D, 0.2), D, (-150, -70), (150, 0), k=0.05, w=2)
        line(ctx, [(-130, -70), (130, -70)], mix(L, (1, 1, 1), 0.2), 4, 0.7)

    def legs():
        form(ctx, [(-120, -70), (-110, -130), (0, -150), (110, -130), (120, -70)], L, D, (-120, -150), (120, -70), k=0.18, w=1.6,
             blobs=[(-50, -120, 50, 16, (1, 0.9, 0.7), 0.4)])

    def body():
        form(ctx, [(-70, -130), (-80, -250), (-60, -300), (60, -300), (80, -250), (70, -130)], L, D, (-70, -300), (70, -130),
             k=0.12, w=1.6, blobs=[(-30, -260, 26, 40, (1, 0.9, 0.7), 0.35)])
        for d in (-1, 1):                                    # arms resting on the knees, palms up
            m.tube(ctx, [(d * 70, -290), (d * 96, -220), (d * 80, -150)], [20, 17, 14], CLAY, layers=8)
        form(ctx, [(-40, -296), (40, -296), (30, -170), (-30, -170)], mix(L, (1, 0.9, 0.7), 0.2), B, (0, -296), (0, -170), k=0.1, w=0.8)

    def head():
        form(ctx, [(-26, -300), (26, -300), (22, -334), (-22, -334)], B, D, (0, -334), (0, -300), w=1.0)
        form(ctx, [(-50, -370), (-54, -414), (-34, -452), (0, -462), (34, -452), (54, -414), (50, -370), (40, -340), (0, -328),
                   (-40, -340)], L, B, (-40, -462), (40, -328), k=0.15, w=1.4, blobs=[(-18, -430, 22, 16, (1, 0.9, 0.75), 0.5)])
        for d in (-1, 1):                                    # clay locks at the sides
            form(ctx, [(d * 46, -420), (d * 62, -390), (d * 60, -340), (d * 48, -350)], mix(L, (1, 1, 0.9), 0.15), B,
                 (d * 46, -420), (d * 62, -340), w=1.0)
            ctx.move_to(d * 26, -404)                         # closed eyes, brows
            ctx.curve_to(d * 20, -398, d * 12, -398, d * 6, -404)
            stroke(ctx, D, 3)
            ctx.move_to(d * 30, -418)
            ctx.curve_to(d * 22, -424, d * 12, -424, d * 4, -418)
            stroke(ctx, D, 3.4)
        line(ctx, [(0, -402), (-4, -384), (2, -380)], D, 2.6)  # nose
        form(ctx, [(-40, -374), (-36, -330), (-18, -292), (0, -280), (18, -292), (36, -330), (40, -374), (20, -364), (8, -368),
                   (0, -366), (-8, -368), (-20, -364)], mix(L, (1, 1, 0.9), 0.3), B, (0, -374), (0, -280), k=0.14, w=1.2)   # beard
        for k in range(-3, 4):
            line(ctx, [(k * 9, -356), (k * 7, -300)], B, 1.6, 0.6)
        line(ctx, [(-8, -364), (8, -364)], hexc("#6A2E12"), 3)   # mouth line inside the beard
        form(ctx, [(-22, -448), (-26, -486), (0, -504), (26, -486), (22, -448)], B, D, (0, -504), (0, -448), w=1.0)   # top-knot
        for k in range(3):
            line(ctx, [(-18, -440 + 6 * k), (18, -440 + 6 * k)], hexc("#FFF2DC"), 2.2, 0.85)
        circle(ctx, 0, -433, 3.4, hexc("#C8282A"))

    grow(0, base, 0)
    grow(1, legs, -70)
    grow(2, body, -130)
    grow(3, head, -300)
    if garland > 0 and st[3] >= 1:                           # marigold mala, bead by bead
        n = int(20 * garland)
        for k in range(n):
            an = math.pi * (0.08 + 0.84 * k / 19)
            gx, gy = -60 * math.cos(an), -300 + 110 * math.sin(an) ** 0.9
            circle(ctx, gx + 1.5, gy + 2, 10, hexc("#7A3A06"), 0.6)
            circle(ctx, gx, gy, 9.5, hexc("#FFA21E") if k % 2 else hexc("#FFD23A"))
    ctx.restore()


def target_tree(ctx, x, y, s, t, hits=0, wild=False):
    """A sal trunk with a straw target lashed to it; `hits` arrows stuck in it (wild = scattered off centre)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-56, 0), (-44, -500), (-60, -900), (60, -900), (44, -500), (56, 0)], hexc("#8A5A34"), hexc("#2E1A0A"), (-60, 0), (60, 0),
         k=0.06, w=2, blobs=[(-24, -400, 14, 300, (1, 0.9, 0.7), 0.25)])
    for k in range(8):
        ctx.move_to(-30 + 9 * k, -40)
        ctx.curve_to(-34 + 9 * k, -300, -26 + 9 * k, -600, -32 + 9 * k, -880)
        stroke(ctx, hexc("#3A2210"), 1.6, 0.4)
    cx, cy = 0, -520
    for r, c in ((110, "#E8C878"), (88, "#C8282A"), (66, "#FFF2DC"), (44, "#C8282A"), (20, "#FFD23A")):
        circle(ctx, cx + 4, cy + 6, r, (0.1, 0.05, 0.02), 0.25)
        circle(ctx, cx, cy, r, hexc(c))
    for k in range(10):
        an = k * math.tau / 10
        line(ctx, [(cx + 92 * math.cos(an), cy + 92 * math.sin(an)), (cx + 110 * math.cos(an), cy + 110 * math.sin(an))],
             hexc("#9A7A3A"), 2, 0.6)
    r = random.Random(5)
    for k in range(hits):
        sp = 80 if wild else 14
        hx, hy = cx + r.uniform(-sp, sp), cy + r.uniform(-sp, sp) * 0.8
        if wild and k == hits - 1:
            hx, hy = cx + 78, cy - 62
        arrow_at(ctx, hx - 160, hy + r.uniform(-14, 14), hx, hy, w=3.4)
    ctx.restore()


def knife(ctx, x, y, ang, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-6, 0), (6, 0), (7, 46), (-7, 46)], hexc("#6A3A18"), hexc("#2A1406"), (0, 0), (0, 46), w=1.0)
    form(ctx, [(-8, 0), (8, 0), (4, -70), (0, -86), (-6, -60)], hexc("#E8EEF4"), hexc("#7A8494"), (-8, -80), (8, 0), k=0.1, w=1.0,
         blobs=[(-2, -40, 3, 30, (1, 1, 1), 0.7)])
    ctx.restore()


def leaf_offering(ctx, x, y, s=1.0, thumb=True, shine=0.0):
    """A broad leaf on the ground with the thumb laid on it (no wound shown): the dakshina."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if shine > 0:
        soft(ctx, 0, -10, 170, 90, GOLD_A, 0.6 * shine)
    form(ctx, [(-120, 0), (-60, -40), (40, -44), (120, -10), (60, 26), (-50, 30)], hexc("#8ACB5A"), hexc("#2E6A1E"), (-100, -40), (100, 30),
         k=0.2, w=1.6)
    line(ctx, [(-116, 0), (116, -10)], hexc("#D8F0B0"), 2.4, 0.8)
    for k in range(-3, 4):
        line(ctx, [(k * 28, -3), (k * 28 + 22, -26)], hexc("#D8F0B0"), 1.4, 0.6)
        line(ctx, [(k * 28, -3), (k * 28 + 20, 18)], hexc("#D8F0B0"), 1.4, 0.6)
    if thumb:
        m.tube(ctx, [(-34, -14), (-6, -20), (22, -22)], [12, 12, 11], EK_SKIN, layers=8)
        form(ctx, [(10, -30), (26, -30), (30, -22), (26, -14), (10, -14)], hexc("#F4D8C0"), hexc("#C89878"), (10, -30), (30, -14), w=0.8)
    ctx.restore()


def big_hand(ctx, x, y, s, ang=0.0, ring=0.0, tq=0.0):
    """Eklavya's right hand in extreme close-up, palm open; ring 0..1 draws the gold ring round the thumb."""
    m.hand(ctx, x, y, ang, EK_SKIN, "open", s, 1)
    if ring > 0:
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(ang)
        ctx.scale(s, s)
        for r_, a_ in ((15 * ring, 0.95), (21 * ring, 0.5)):
            ctx.new_sub_path()
            ctx.arc(19, -22, r_, 0, math.tau)
            stroke(ctx, GOLD_A, 3.2 / max(s, 0.1) * 3, a_)
        ctx.restore()


# ============================================================ paper worlds
def gurukul(ctx, tq):
    """Drona's gurukul outside Hastinapur: morning sky, far palace domes, thatched huts, banyan with the wooden bird,
    straw targets on stands, a bow rack."""
    pc.paper_sky(ctx, ("#8EC0E4", "#B8D8E8", "#F2DEB0", "#F6C888"), seed=11, top=110, span=880)
    glow(ctx, 860, 430, 260, hexc("#FFE6A0"), 0.5)
    pc.disc(ctx, 860, 430, 70, "#FFE89A")
    for i, (x, h, w) in enumerate(((120, 150, 90), (250, 220, 70), (380, 170, 110), (520, 260, 80), (650, 190, 120), (800, 230, 70))):
        def dome(sh, x=x, h=h, w=w):                         # Hastinapur on the horizon
            ctx.move_to(x - w / 2, 1000)
            ctx.line_to(x - w / 2, 1000 - h * 0.6)
            ctx.curve_to(x - w / 2, 1000 - h, x, 1000 - h * 1.1, x, 1000 - h * 1.25)
            ctx.curve_to(x, 1000 - h * 1.1, x + w / 2, 1000 - h, x + w / 2, 1000 - h * 0.6)
            ctx.line_to(x + w / 2, 1000)
            ctx.close_path()
            if sh:
                ctx.set_source_rgba(0.1, 0.05, 0.1, 0.25)
            else:
                ctx.set_source_rgb(*mix(hexc("#B8A0B8"), hexc("#8A7090"), (i % 3) / 3))
            ctx.fill()
        _paper(ctx, dome, 5, 6)
    pc.torn_layer(ctx, 1000, "#9AB870", seed=12, amp=18, jag=4, shadow=0.25)
    for hx in (90, 300):                                     # thatched huts
        def hut(sh, hx=hx):
            ctx.rectangle(hx - 90, 1000, 180, 190)
            if sh:
                ctx.set_source_rgba(0.08, 0.04, 0.02, 0.4)
            else:
                ctx.set_source_rgb(*hexc("#D8A86A"))
            ctx.fill()
            ctx.move_to(hx - 130, 1010)
            ctx.line_to(hx, 880)
            ctx.line_to(hx + 130, 1010)
            ctx.close_path()
            if sh:
                ctx.set_source_rgba(0.08, 0.04, 0.02, 0.4)
            else:
                ctx.set_source_rgb(*hexc("#B88A3A"))
            ctx.fill()
        _paper(ctx, hut)
        for k in range(9):
            line(ctx, [(hx - 10 + k * 3, 890), (hx - 120 + k * 28, 1004)], hexc("#7A5418"), 2, 0.6)
        ctx.rectangle(hx - 26, 1080, 52, 110)
        ctx.set_source_rgb(*hexc("#3A2210"))
        ctx.fill()
    tx = 930                                                 # banyan with the wooden bird on its branch
    m.tube(ctx, [(tx, 1260), (tx - 10, 1000), (tx + 20, 760), (tx - 30, 560)], [60, 50, 40, 26],
           (hexc("#9A6A44"), hexc("#5A3A20"), hexc("#241408")), layers=10)
    m.tube(ctx, [(tx + 10, 820), (tx - 120, 760), (tx - 260, 740)], [20, 14, 10], (hexc("#9A6A44"), hexc("#5A3A20"), hexc("#241408")), layers=8)
    for k in range(5):
        line(ctx, [(tx - 60 - 40 * k, 770 - 3 * k), (tx - 64 - 40 * k, 1000 + 30 * (k % 2))], hexc("#6A4A2A"), 3, 0.8)
    r = random.Random(13)
    for k in range(26):
        cx, cy = tx + r.uniform(-240, 160), r.uniform(400, 720)
        pc.disc(ctx, cx, cy, r.uniform(60, 100), mix(hexc("#3E7A34"), hexc("#1E4A1E"), r.random()), lift=6)
    bx, by = tx - 230, 726                                   # the bird target
    form(ctx, [(bx - 30, by), (bx - 10, by - 22), (bx + 20, by - 20), (bx + 40, by - 34), (bx + 34, by - 10), (bx + 10, by + 8)],
         hexc("#E8C070"), hexc("#7A4A14"), (bx - 30, by - 30), (bx + 40, by + 8), w=1.4)
    circle(ctx, bx + 30, by - 26, 3, hexc("#1A0A04"))
    pc.torn_layer(ctx, 1220, "#D8B47A", seed=14, amp=12, jag=4, shadow=0.3)
    for sx_ in (640, 760):                                   # straw targets on stands
        line(ctx, [(sx_ - 40, 1300), (sx_, 1140)], hexc("#5A3A1A"), 8)
        line(ctx, [(sx_ + 40, 1300), (sx_, 1140)], hexc("#5A3A1A"), 8)
        for rr, c in ((62, "#E8C878"), (46, "#C8282A"), (30, "#FFF2DC"), (14, "#C8282A")):
            circle(ctx, sx_, 1150, rr, hexc(c))
    pc.torn_layer(ctx, 1500, "#B88A50", seed=15, amp=10, jag=5, shadow=0.35)


def van(ctx, tq, night=0.0, dawn=0.0):
    """Eklavya's forest: layered sal trunks, canopy, hanging vines; night = stars + moon, dawn = gold."""
    day = ("#1E3A24", "#2E5A30", "#4E8040", "#8AB868")
    nite = ("#060A1E", "#0E1636", "#1A2648", "#24345A")
    gold = ("#3A2A20", "#8A5A30", "#E0A050", "#FFD88A")
    sky = tuple(mix(mix(hexc(a), hexc(b), night), hexc(c), dawn) for a, b, c in zip(day, nite, gold))
    pc.paper_sky(ctx, sky, seed=21, top=120, span=900)
    if night > 0.05:
        r = random.Random(4)
        for _ in range(40):
            circle(ctx, r.uniform(0, W), r.uniform(120, 700), r.uniform(2, 4), (1, 0.97, 0.85), night * (0.5 + 0.5 * math.sin(tq * 3 + _)))
        pc.disc(ctx, 820, 360, 56, mix(hexc("#2E5A30"), hexc("#F4EED8"), night), a=night)
    if dawn > 0.05:
        pc.rays(ctx, 540, 760, 22, 1500, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.30 * dawn)
        pc.disc(ctx, 540, 760, 80, "#FFE08A", a=dawn)
    dk = lambda c, k: mix(mix(hexc(c), hexc("#0A1022"), night * 0.7), hexc("#7A4A20"), dawn * 0.4 * k)
    r = random.Random(22)
    for row, (n, w0, col) in enumerate(((9, 50, "#2E5232"), (6, 80, "#1E3A20"))):
        for k in range(n):
            x = r.uniform(-40, W + 40)
            w = w0 + r.uniform(-10, 20)

            def trunk(sh, x=x, w=w, col=col):
                ctx.move_to(x - w / 2, 1400)
                ctx.line_to(x - w * 0.4, 100)
                ctx.line_to(x + w * 0.4, 100)
                ctx.line_to(x + w / 2, 1400)
                ctx.close_path()
                if sh:
                    ctx.set_source_rgba(0.02, 0.04, 0.02, 0.35)
                else:
                    ctx.set_source_rgb(*dk(col, 1))
                ctx.fill()
            _paper(ctx, trunk, 6, 4)
    for k in range(14):                                      # canopy
        pc.disc(ctx, r.uniform(-60, W + 60), r.uniform(60, 330), r.uniform(90, 150), dk("#24502A", 1), lift=6)
    for k in range(7):                                       # hanging vines
        x = 60 + k * 160 + r.uniform(-30, 30)
        ln = r.uniform(240, 520)
        sw = 8 * math.sin(tq * 1.4 + k)
        ctx.move_to(x, 180)
        ctx.curve_to(x + 20, 180 + ln * 0.4, x - 20 + sw, 180 + ln * 0.7, x + sw, 180 + ln)
        stroke(ctx, dk("#3A6A2A", 1), 4)
        for j in range(5):
            yy = 220 + ln * j / 5
            form(ctx, [(x + sw * j / 5, yy), (x + 16 + sw * j / 5, yy - 10), (x + 26 + sw * j / 5, yy + 4), (x + 10 + sw * j / 5, yy + 10)],
                 dk("#6AB04A", 1), dk("#2E5A1E", 1), (x, yy - 10), (x + 26, yy + 10), w=0.6)
    pc.torn_layer(ctx, 1260, dk("#3E6A30", 1), seed=24, amp=18, jag=5, shadow=0.3)
    for k in range(8):                                       # ferns at the foot of the trees
        x = 30 + k * 150
        for j in range(5):
            an = -math.pi / 2 + (j - 2) * 0.45
            ctx.move_to(x, 1330)
            ctx.curve_to(x + 40 * math.cos(an), 1330 + 40 * math.sin(an), x + 70 * math.cos(an), 1300 + 70 * math.sin(an),
                         x + 90 * math.cos(an), 1320 + 90 * math.sin(an))
            stroke(ctx, dk("#5A9A3A", 1), 6)
    pc.torn_layer(ctx, 1520, dk("#2E5224", 1), seed=25, amp=12, jag=5, shadow=0.35)


def van_path(ctx, tq):
    """The hunting path: afternoon sky, blue hills, bamboo clumps, a winding stream with rocks and reeds."""
    pc.paper_sky(ctx, ("#78B8E0", "#A8D4E8", "#E8E4B8", "#F4CC80"), seed=31, top=120, span=880)
    pc.disc(ctx, 220, 420, 60, "#FFF2B0")
    pc.torn_layer(ctx, 900, "#7A9AB8", seed=32, amp=60, wave=0.004, jag=4, shadow=0.2)
    pc.torn_layer(ctx, 1000, "#6E9A6A", seed=33, amp=40, wave=0.005, jag=4, shadow=0.25)
    for bx, n in ((70, 5), (1010, 5), (560, 3)):            # bamboo clumps
        for k in range(n):
            x = bx + (k - n / 2) * 26
            top = 520 + 60 * ((k * 37) % 5)
            for j in range(9):
                y0 = 1180 - j * (1180 - top) / 9
                y1 = y0 - (1180 - top) / 9 + 6
                ctx.rectangle(x - 8, y1, 16, y0 - y1 - 4)
                ctx.set_source_rgb(*mix(hexc("#A8C048"), hexc("#5A7A20"), (k % 3) / 3))
                ctx.fill()
            sw = 10 * math.sin(tq * 1.6 + k)
            for j in range(4):
                yy = top + 40 + j * 70
                for d in (-1, 1):
                    form(ctx, [(x, yy), (x + d * 40 + sw, yy - 14), (x + d * 80 + sw, yy + 4), (x + d * 30, yy + 8)],
                         hexc("#8AC048"), hexc("#3A6A1A"), (x, yy - 14), (x + d * 80, yy + 8), w=0.6)
    pc.torn_layer(ctx, 1150, "#5A8A48", seed=34, amp=10, jag=4, shadow=0.25)
    ctx.move_to(-100, 1230)                                  # the stream
    for x in range(-100, W + 120, 40):
        ctx.line_to(x, 1210 + 18 * math.sin(x * 0.008))
    for x in range(W + 100, -120, -40):
        ctx.line_to(x, 1290 + 20 * math.sin(x * 0.01 + 1))
    ctx.close_path()
    ctx.set_source_rgb(*hexc("#4A8AC8"))
    ctx.fill()
    for k in range(10):
        x = ((k * 130 + tq * 70) % (W + 200)) - 100
        line(ctx, [(x, 1240 + 10 * (k % 3)), (x + 50, 1236 + 10 * (k % 3))], hexc("#E8F6FF"), 3, 0.8)
    for x, rr in ((160, 40), (400, 28), (760, 46), (960, 30)):
        pc.disc(ctx, x, 1300, rr, "#9A9A8A", lift=5)
    pc.torn_layer(ctx, 1320, "#D8B47A", seed=35, amp=12, jag=4, shadow=0.3)
    for k in range(18):                                      # reeds
        x = 20 + k * 62
        ctx.move_to(x, 1360)
        ctx.curve_to(x + 4, 1320, x + 10 + 6 * math.sin(tq * 2 + k), 1300, x + 14, 1270)
        stroke(ctx, hexc("#7A9A3A"), 4, 0.9)
    pc.torn_layer(ctx, 1560, "#B08850", seed=36, amp=10, jag=5, shadow=0.35)


def kutiya_night(ctx, tq):
    """Drona's hut at night: mud wall, window with the moon, bow and quiver on pegs, a lamp on a stand."""
    ctx.set_source_rgb(*hexc("#5A341C"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(41)
    for _ in range(36):
        circle(ctx, r.uniform(-100, W + 100), r.uniform(0, 1400), r.uniform(20, 70), hexc("#3A2010"), 0.25)
    glow(ctx, 900, 1080, 520, hexc("#FFB04A"), 0.45 + 0.05 * math.sin(tq * 9))

    def window(sh):
        ctx.rectangle(640, 380, 300, 340)
        if sh:
            ctx.set_source_rgba(0.04, 0.02, 0.01, 0.5)
        else:
            ctx.set_source_rgb(*hexc("#141E46"))
        ctx.fill()
    _paper(ctx, window)
    pc.disc(ctx, 800, 500, 44, "#F4EED8")
    for k in range(5):
        line(ctx, [(640 + 60 * (k + 1) - 30, 380), (640 + 60 * (k + 1) - 30, 720)], hexc("#3A1E0A"), 8)
    ctx.save()                                               # bow + quiver on the wall
    ctx.translate(170, 700)
    bow_local(ctx, 0, 0, h=230)
    ctx.restore()
    for x in (110, 380):
        circle(ctx, x, 470, 9, hexc("#2A1408"))
    for k in range(3):                                       # scrolls on a shelf
        line(ctx, [(330, 900), (520, 900)], hexc("#3A1E0A"), 10)
        ctx.save()
        ctx.translate(360 + 60 * k, 870)
        form(ctx, [(-24, -20), (24, -20), (24, 20), (-24, 20)], hexc("#F2DCA8"), hexc("#A8864A"), (0, -20), (0, 20), k=0.3, w=1.0)
        ctx.restore()
    pc.torn_layer(ctx, 1300, "#3A2010", seed=42, amp=8, jag=4, shadow=0.4)
    line(ctx, [(900, 1300), (900, 1130)], hexc("#2A1408"), 10)    # the lamp stand
    p.diya(ctx, 900, 1120, 0.9, tq, halo=0.9)
    pc.torn_layer(ctx, 1580, "#2A1408", seed=43, amp=10, jag=5, shadow=0.4)


# ============================================================ scenes
def dog_mouth(x, y, s, flip=False):
    """World position of the dog's mouth for dog(ctx, x, y, s, flip=...)."""
    return x + (-1 if flip else 1) * (DOG_HEAD[0] + 60) * s, y + (DOG_HEAD[1] + 12) * s


class Hook(Cued):
    """Frame 0: Eklavya at full draw on the left, the dog barking on the right. On PALAK the seven arrows fly one after
    another and the camera rides them into the dog's mouth; on CHALAANE, close on Eklavya's calm face."""

    def beats(self, d):
        return {"s": self.cue("PALAK", d * 0.30), "c": self.cue("CHALAANE", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["s"], "whoosh"), (b["s"] + 0.6, "thud"), (b["c"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        EX, ES = 300, 1.0
        DX, DS = 900, 1.0
        mx, my = dog_mouth(DX, FG - 20, DS, flip=True)
        if tq < b["c"]:
            fly = clamp((tq - b["s"]) / 0.8)
            n = int(7 * fly + 0.001)
            ride = _ease((tq - b["s"] - 0.2) / 0.8)
            sx, sy = pc.shake(tq, b["s"] + 0.8, amp=22, decay=5)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, lerp(560, mx + 60, ride), lerp(1180, my + 40, ride), lerp(1.05, 2.0, ride), k=lerp(0.3, 1.0, ride))
            van_path(ctx, tq)
            nock = lerp(270, 40, (fly * 7) % 1) if 0 < fly < 1 else 40
            piece(ctx, lambda: eklavya(ctx, EX, ES, tq, mood="firm", joints=DRAW, kinds=("fist", "fist"),
                                       front=lambda c: bow_local(c, 300, -708, nock=nock, arrow=n < 7)),
                  EX, tq, s=ES, wide=1.5, seed=1)
            piece(ctx, lambda: dog(ctx, DX, FG - 20, DS, tq, bark=0.0 if n >= 7 else 0.6 + 0.4 * math.sin(tq * 20), arrows=n, flip=True),
                  DX, tq, s=DS * 0.5, wide=2.4, feet=FG - 20, tall=1.0, seed=2)
            if 0 < fly < 1:                                  # the arrow in flight
                q = (fly * 7) % 1
                ax = lerp(EX + 420 * ES, mx, q)
                ay = lerp(FG - 708 * ES, my, q)
                arrow_at(ctx, ax - 130, ay - 12 * (1 - q), ax, ay, w=5, glint=True)
            pc.bits(ctx, tq, n=18, seed=6, cols=("#FFF2D0", "#D8B47A"), fall=-40, drift=40, size=(4, 9), y0=FG - 500, y1=FG,
                    a=0.6 * ride)
            ctx.restore()
            pc.label(ctx, 540, 330, ["EK", "BHAUNK..."], t - 0.1, red=("BHAUNK...",), size=96, seed=1)
            pc.label(ctx, 540, 470, ["7", "BAAN"], t - b["s"] - 0.8, red=("7",), size=84, bg="#FFF2D0", seed=2)
            pc.pulse(ctx, (tq - b["s"] - 0.8) / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
        else:
            u = tq - b["c"]
            ctx.save()
            pc.cam(ctx, EX + 40, head_y(ES) + 40, lerp(1.6, 1.8, clamp(u / 2.0)), k=1.0)
            van_path(ctx, tq)
            piece(ctx, lambda: eklavya(ctx, EX, ES, tq, mood="firm", joints=HOLD, kinds=("relaxed", "fist"),
                                       front=lambda c: bow_local(c, 150, -452)), EX, tq, s=ES, wide=1.3, seed=1)
            ctx.restore()
            pc.pulse(ctx, u / 0.6, a=0.45)
            pc.label(ctx, 540, 330, ["THUKRAYA", "HUA"], u, red=("THUKRAYA",), size=96, seed=3)
            pc.label(ctx, 540, 470, ["LADKA"], u - 0.25, size=80, bg="#FFF2D0", seed=4)
            pc.tear_in(ctx, u, col="#2A1A10")
        pc.grain(ctx)


class Inkaar(Cued):
    """Gurukul: Arjun drills at the straw target and Duryodhan watches in the back; Drona stands in front with his bow;
    Eklavya walks in from the left and folds his hands. On PAR: two-shot, Drona's palm comes up; on MANA, push in on
    Eklavya as his head and hands drop."""

    def beats(self, d):
        return {"a": self.cue("DRON SE", d * 0.25), "p": self.cue("PAR", d * 0.50), "m": self.cue("MANA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["a"], "whoosh"), (b["p"], "thud"), (b["m"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["p"]:
            pan = clamp(tq / max(b["p"], 0.5))
            walk = _ease(tq / max(b["a"] + 0.4, 0.5))
            EX = lerp(-80, 210, walk)
            BF = FG - 330                                    # the back row stands on the training ground
            ctx.save()
            pc.cam(ctx, lerp(500, 580, pan), 1100, lerp(1.04, 1.1, pan), k=0.0)
            gurukul(ctx, tq)
            piece(ctx, lambda: purush(ctx, 400, BF, 0.52, tq, "duryodhan", mood="smile", joints=FOLD, kinds=("fist", "fist")),
                  400, tq, s=0.52, feet=BF, seed=7)
            piece(ctx, lambda: arjun(ctx, 530, 0.55, tq, mood="firm", joints=DRAW, kinds=("fist", "fist"), feet=BF,
                                     front=lambda c: bow_local(c, 300, -708, nock=lerp(260, 50, (tq * 0.8) % 1), arrow=True)),
                  530, tq, s=0.55, feet=BF, wide=1.5, seed=8)
            piece(ctx, lambda: drona(ctx, 880, 1.02, tq, mood="calm", joints=HOLD, kinds=("relaxed", "fist"), flip=True,
                                     front=lambda c: bow_local(c, 150, -452)), 880, tq, s=1.02, wide=1.2, seed=3)
            ctx.save()
            ctx.translate(0, -abs(math.sin(tq * 6)) * 10 * (1 - walk))
            piece(ctx, lambda: eklavya(ctx, EX, 0.98, tq, mood="hope", joints=jl(HOLD, NAMASTE, (tq - b["a"]) / 0.4),
                                       kinds=("relaxed", "relaxed") if tq < b["a"] + 0.2 else (None, None)), EX, tq, s=0.98, seed=1)
            ctx.restore()
            ctx.restore()
            pc.label(ctx, 540, 330, ["NISHAAD", "PUTRA"], t - 0.15, red=("NISHAAD",), size=96, seed=5)
            pc.label(ctx, 540, 470, ["SEEKHNE", "AAYA"], t - b["a"], size=70, bg="#FFF2D0", seed=6)
        else:
            u = tq - b["p"]
            no = _ease(u / 0.4)
            drop = _ease((tq - b["m"]) / 0.5)
            ctx.save()
            pc.cam(ctx, lerp(560, 360, drop), lerp(head_y(1.15) + 150, head_y(1.1) + 30, drop), lerp(1.12, 1.6, drop), k=1.0)
            gurukul(ctx, tq)
            piece(ctx, lambda: drona(ctx, 760, 1.2, tq, mood="firm", joints=jl(HOLD, NO, no), kinds=("relaxed", "open"), flip=True),
                  760, tq, s=1.2, wide=1.2, seed=3)
            piece(ctx, lambda: eklavya(ctx, 330, 1.1, tq, mood="sad" if drop > 0.3 else "hope",
                                       joints=jl(NAMASTE, HOLD, drop), kinds=(None, None) if drop < 0.5 else ("relaxed", "relaxed")),
                  330, tq, s=1.1, seed=1)
            ctx.restore()
            pc.pulse(ctx, (tq - b["m"]) / 0.6, a=0.45)
            pc.label(ctx, 540, 330, ["GURU", "KA", "INKAAR"], u, red=("INKAAR",), size=92, seed=7)
            pc.tear_in(ctx, u)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Murti(Cued):
    """He walks alone into the forest; kneels and the clay Drona rises in four stages under his hands; then he shoots at
    the target tree while the sky runs day -> night -> day and the arrows pile up."""

    def beats(self, d):
        return {"m": self.cue("MITTI", d * 0.33), "g": self.cue("USE", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["m"], "shimmer")] + [(b["g"] + 0.3 + k * 0.45, "thud") for k in range(4)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["m"]:
            walk = clamp(tq / max(b["m"], 0.5))
            EX = lerp(120, 520, walk)
            ctx.save()
            pc.cam(ctx, EX, 1150, 1.1, k=0.5)
            van(ctx, tq)
            ctx.save()
            ctx.translate(0, -abs(math.sin(tq * 6)) * 10)
            piece(ctx, lambda: eklavya(ctx, EX, 1.0, tq, mood="sad", joints=HOLD, kinds=("relaxed", "fist"),
                                       front=lambda c: bow_local(c, 150, -452)), EX, tq, s=1.0, wide=1.2, seed=1)
            ctx.restore()
            pc.bits(ctx, tq, n=14, seed=3, cols=("#8AC048", "#5A9A3A", "#C8E080"), fall=70, drift=40, size=(6, 12), a=0.8)
            ctx.restore()
            pc.label(ctx, 540, 330, ["VAN", "LAUT", "AAYA"], t - 0.15, red=("VAN",), size=92, seed=8)
        elif tq < b["g"]:
            u = tq - b["m"]
            build = clamp(u / max(b["g"] - b["m"] - 0.2, 0.5))
            ctx.save()
            pc.cam(ctx, 600, FG - 360, lerp(1.25, 1.5, build), k=1.0)
            van(ctx, tq)
            clay_murti(ctx, 740, FG - 20, 1.05, u=build)
            shape = SHAPE_A if int(tq * 4) % 2 else SHAPE_B
            piece(ctx, lambda: eklavya(ctx, 420, 1.0, tq, mood="firm", down=True, joints=shape, kinds=("open", "open")),
                  420, tq, s=1.0, wide=1.3, seed=1)
            pc.bits(ctx, tq, n=16, seed=4, cols=("#C8783A", "#8A4A1E", "#E8A868"), fall=-50, drift=20, size=(3, 7),
                    y0=FG - 400, y1=FG - 60, a=0.8 * (1 - build * 0.5))
            ctx.restore()
            pc.label(ctx, 540, 330, ["MITTI", "KE", "GURU"], u, red=("GURU",), size=92, seed=9)
            pc.tear_in(ctx, u, col="#1E3A24")
        else:
            u = tq - b["g"]
            night = 0.5 - 0.5 * math.cos(clamp(u / max(d - b["g"], 0.8)) * math.tau)
            hits = min(9, int(u / 0.45) + 1)
            pull = (u / 0.45) % 1
            ctx.save()
            pc.cam(ctx, 560, 1130, 1.04, k=0.0)
            van(ctx, tq, night=night)
            target_tree(ctx, 950, FG - 100, 1.0, tq, hits=hits)
            clay_murti(ctx, 150, FG - 30, 0.82, u=1.0, shine=0.5 * night)
            piece(ctx, lambda: eklavya(ctx, 480, 0.98, tq, mood="firm", joints=DRAW, kinds=("fist", "fist"),
                                       front=lambda c: bow_local(c, 300, -708, nock=lerp(270, 40, min(1, pull * 2)), arrow=pull < 0.6)),
                  480, tq, s=0.98, wide=1.5, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["DIN-RAAT"], u, red=("DIN-RAAT",), size=100, seed=10)
            pc.label(ctx, 540, 470, ["ABHYAAS"], u - 0.3, size=78, bg="#FFF2D0", seed=11)
            pc.tear_in(ctx, u, col="#1E3A24")
        pc.tear_in(ctx, t, col="#1E3A24")
        pc.grain(ctx)


class Kutta(Cued):
    """The hunting party walks the stream path (Yudhishthir, Bhima with his gada, Arjun, the servant with the dog on a
    rope). On UNKA the dog breaks away and barks at Eklavya; on EKLAVYA NE he draws and the arrows land one by one."""

    def beats(self, d):
        return {"r": self.cue("UNKA", d * 0.25), "e": self.cue("EKLAVYA NE", d * 0.50), "b": self.cue("BHAR", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["r"], "thud"), (b["e"], "whoosh")] + [(b["e"] + 0.2 + 0.12 * k, "thud") for k in range(3)] + \
               [(b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["r"]:
            walk = clamp(tq / max(b["r"], 0.5))
            ox = lerp(-220, 0, walk)
            ctx.save()
            pc.cam(ctx, 540, 1150, 1.0, k=0.0)
            van_path(ctx, tq)
            party = ((lambda x, s: yudhishthir(ctx, x, s, tq, mood="calm"), 150, 0.82, 11),
                     (lambda x, s: bhima(ctx, x, s, tq, mood="smile"), 350, 0.9, 12),
                     (lambda x, s: arjun(ctx, x, s, tq, mood="calm", joints=HOLD, kinds=("relaxed", "fist"),
                                         front=lambda c: bow_local(c, 150, -452)), 550, 0.84, 13),
                     (lambda x, s: sevak(ctx, x, s, tq, mood="smile", joints=LEASH), 730, 0.78, 14))
            for k, (fn, x, s, sd) in enumerate(party):
                ctx.save()
                ctx.translate(0, -abs(math.sin(tq * 6 + k)) * 10)
                piece(ctx, lambda fn=fn, x=x, s=s: fn(x + ox, s), x + ox, tq, s=s, wide=1.3, seed=sd)
                ctx.restore()
            DXp, DSp = 880 + ox, 0.6
            line(ctx, [(730 + ox + 240 * 0.78, FG - 500 * 0.78), (DXp + 120 * DSp, FG - 20 - 250 * DSp)], hexc("#8A6A3A"), 4)
            piece(ctx, lambda: dog(ctx, DXp, FG - 20, DSp, tq, run=1.0), DXp, tq, s=0.3, wide=2.4, feet=FG - 20, tall=1.0, seed=15)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SHIKAAR", "PAR"], t - 0.15, red=("SHIKAAR",), size=96, seed=12)
        elif tq < b["e"]:
            u = tq - b["r"]
            run = _ease(u / 0.8)
            DX = lerp(160, 420, run)
            ctx.save()
            pc.cam(ctx, lerp(520, 620, run), 1250, lerp(1.08, 1.22, run), k=0.6)
            van_path(ctx, tq)
            piece(ctx, lambda: eklavya(ctx, 900, 1.0, tq, mood="firm", joints=HOLD, kinds=("relaxed", "fist"), flip=True,
                                       front=lambda c: bow_local(c, 150, -452)), 900, tq, s=1.0, wide=1.2, seed=1)
            piece(ctx, lambda: dog(ctx, DX, FG - 20, 1.1, tq, bark=0.0 if run < 0.9 else 0.6 + 0.4 * math.sin(tq * 22), run=1 - run),
                  DX, tq, s=0.5, wide=2.2, feet=FG - 20, tall=1.0, seed=15)
            ctx.restore()
            pc.label(ctx, 540, 330, ["KUTTA", "BHAUNKA"], u, red=("BHAUNKA",), size=96, seed=13)
            pc.tear_in(ctx, u)
        else:
            u = tq - b["e"]
            fly = clamp(u / 0.9)
            n = int(7 * fly + 0.001)
            DX, DS = 330, 1.15
            mx, my = dog_mouth(DX, FG - 20, DS)
            push = _ease((tq - b["b"]) / 0.6)
            sx, sy = pc.shake(tq, b["e"] + 0.9, amp=18)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, lerp(560, mx + 80, push), lerp(1240, my + 60, push), lerp(1.12, 1.7, push), k=lerp(0.5, 1.0, push))
            van_path(ctx, tq)
            piece(ctx, lambda: dog(ctx, DX, FG - 20, DS, tq, bark=0.6 if n < 7 else 0.15, arrows=n), DX, tq, s=0.6, wide=2.2,
                  feet=FG - 20, tall=1.0, seed=15)
            nock = lerp(270, 40, (fly * 7) % 1) if 0 < fly < 1 else 40
            piece(ctx, lambda: eklavya(ctx, 900, 1.0, tq, mood="firm", joints=DRAW, kinds=("fist", "fist"), flip=True,
                                       front=lambda c: bow_local(c, 300, -708, nock=nock, arrow=n < 7)),
                  900, tq, s=1.0, wide=1.5, seed=1)
            if 0 < fly < 1:
                q = (fly * 7) % 1
                ax = lerp(900 - 410, mx, q)
                ay = lerp(FG - 708, my, q)
                arrow_at(ctx, ax + 130, ay - 10 * (1 - q), ax, ay, w=5, glint=True)
            pc.bits(ctx, tq, n=14, seed=8, cols=("#FFF2D0", "#D8B47A"), fall=-60, drift=30, size=(3, 7), y0=FG - 400, y1=FG, a=0.6)
            ctx.restore()
            pc.pulse(ctx, (tq - b["b"]) / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
            pc.label(ctx, 540, 330, ["EK", "SAATH"], u, red=("SAATH",), size=96, seed=14)
            pc.label(ctx, 540, 470, ["SAAT", "BAAN!"], t - b["b"], red=("SAAT",), size=76, bg="#FFF2D0", seed=15)
            pc.tear_in(ctx, u)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Sawaal(Cued):
    """The Pandavas stare at the arrow-filled dog (Arjun points at the stranger: who are you?); close on proud Eklavya
    beside his clay guru; then Drona's hut at night: Arjun's angry close-up, cut to Drona's shocked face."""

    def beats(self, d):
        return {"u": self.cue("UTTAR", d * 0.25), "a": self.cue("ARJUN GURU", d * 0.50), "q": self.cue("AAPNE", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "thud"), (b["u"], "shimmer"), (b["a"], "whoosh"), (b["q"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["u"]:
            pt = _ease(tq / 0.6)
            ctx.save()
            pc.cam(ctx, 540, 1150, lerp(1.0, 1.05, clamp(tq / max(b["u"], 0.5))), k=0.0)
            van(ctx, tq)
            BF = FG - 170                                    # Yudhishthir and Bhima a step behind
            piece(ctx, lambda: purush(ctx, 180, BF, 0.74, tq, "yudhi_ek", mood="shock", robe=YU_ROBE, border=hexc("#B8281E"), joints=SHOCK,
                         kinds=("open", "open")), 180, tq, s=0.74, feet=BF, seed=11)
            piece(ctx, lambda: purush(ctx, 380, BF, 0.8, tq, "bhima_ek", mood="shock", robe=BH_ROBE, border=GOLD_L, joints=HOLD,
                                      kinds=("relaxed", "fist"), front=lambda c: draw_gada(c, 150, -400, 0.95)), 380, tq, s=0.8,
                  feet=BF, wide=1.2, seed=12)
            piece(ctx, lambda: arjun(ctx, 470, 0.96, tq, mood="anger", joints=jl(HOLD, POINT, pt), kinds=("relaxed", "relaxed")),
                  470, tq, s=0.96, wide=1.4, seed=13)
            piece(ctx, lambda: dog(ctx, 700, FG + 60, 0.95, tq, arrows=7, flip=True), 700, tq, s=0.5, wide=2.2, feet=FG + 60, tall=1.0, seed=15)
            piece(ctx, lambda: eklavya(ctx, 930, 0.92, tq, mood="calm", joints=HOLD, kinds=("relaxed", "fist"), flip=True,
                                       front=lambda c: bow_local(c, 150, -452)), 930, tq, s=0.92, wide=1.2, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["KAUN", "HO", "TUM?"], t - 0.2, red=("TUM?",), size=96, seed=16)
        elif tq < b["a"]:
            u = tq - b["u"]
            ctx.save()
            pc.cam(ctx, 560, head_y(1.0) + 120, lerp(1.35, 1.5, clamp(u / 1.5)), k=1.0)
            van(ctx, tq)
            clay_murti(ctx, 760, FG - 20, 1.0, u=1.0, garland=1.0, shine=0.6)
            piece(ctx, lambda: eklavya(ctx, 430, 1.0, tq, mood="smile", joints=jl(HOLD, NAMASTE, u / 0.5),
                                       kinds=(None, None) if u > 0.3 else ("relaxed", "relaxed")), 430, tq, s=1.0, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["DRONA", "KA", "SHISHYA"], u, red=("DRONA",), size=88, seed=17)
            pc.tear_in(ctx, u, col="#1E3A24")
        else:
            u = tq - b["a"]
            ques = tq >= b["q"]
            r_at = b["q"] + max(0.6 * (d - b["q"]), 0.8)
            if tq < r_at:
                push = _ease((tq - b["q"]) / 0.4)
                ctx.save()
                sx, sy = pc.shake(tq, b["q"], amp=12)
                ctx.translate(sx, sy)
                pc.cam(ctx, lerp(560, 400, push), lerp(head_y(1.1) + 120, head_y(1.1) + 30, push), lerp(1.15, 1.7, push), k=1.0)
                kutiya_night(ctx, tq)
                piece(ctx, lambda: drona(ctx, 780, 1.1, tq, mood="calm", flip=True, joints=FOLD, kinds=("fist", "fist")), 780, tq, s=1.1, seed=3)
                piece(ctx, lambda: arjun(ctx, 380, 1.1, tq, mood="anger" if ques else "firm", joints=POINT if ques else HIPS,
                                         kinds=("relaxed", "relaxed") if ques else ("fist", "fist")), 380, tq, s=1.1, wide=1.4,
                      enter=b["a"], side=-1, seed=13)
                ctx.restore()
                if ques:
                    pc.label(ctx, 540, 330, ["MUJHSE", "AAGE?"], t - b["q"], red=("AAGE?",), size=100, seed=18)
                else:
                    pc.label(ctx, 540, 330, ["ARJUN", "KA", "SAWAAL"], u, red=("SAWAAL",), size=88, seed=19)
            else:
                v = tq - r_at
                ctx.save()
                pc.cam(ctx, 760, head_y(1.1) + 30, lerp(1.7, 1.85, clamp(v / 1.0)), k=1.0)
                kutiya_night(ctx, tq)
                piece(ctx, lambda: drona(ctx, 760, 1.1, tq, mood="shock", flip=True, joints=SHOCK, kinds=("open", "open")), 760, tq, s=1.1,
                      wide=1.2, seed=3)
                ctx.restore()
                pc.pulse(ctx, v / 0.6, a=0.4)
                pc.label(ctx, 540, 330, ["AAPKA", "VACHAN?"], v, red=("VACHAN?",), size=96, seed=20)
                pc.tear_in(ctx, v, col="#2A1408")
            pc.tear_in(ctx, u, col="#2A1408")
        pc.tear_in(ctx, t)
        pc.grain(ctx)


def dandvat(ctx, x, s, t, u, mood="bhav"):
    """Eklavya going down from standing into full prostration (u 0..1), hands joined past his head, head to the right."""
    ctx.save()
    lie = _ease(u)
    ctx.translate(x, FG - 120 * s * lie)
    ctx.rotate(lie * math.pi / 2)
    ctx.translate(-x, -FG)
    eklavya(ctx, x, s, t, mood=mood, back=lie < 0.5, joints=jl(NAMASTE, REACH, lie), kinds=(None, None))
    ctx.restore()


class Dakshina(Cued):
    """The back-and-forth: wide, Drona and Arjun arrive by the clay idol and Eklavya goes down in full prostration at
    Drona's feet; Drona's close-up asks; Eklavya's close-up answers; DAAHINE: his raised right hand fills the frame,
    a gold ring closes round the thumb."""

    def beats(self, d):
        return {"o": self.cue("BOLE", d * 0.25), "j": self.cue("AAGYA", d * 0.50), "x": self.cue("DAAHINE", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["o"] * 0.5, "thud"), (b["o"], "ghanti"), (b["j"], "shimmer"), (b["x"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["o"]:
            fall = (tq - b["o"] * 0.3) / 0.5
            ctx.save()
            pc.cam(ctx, 560, 1200, lerp(1.0, 1.08, clamp(tq / max(b["o"], 0.5))), k=0.2)
            van(ctx, tq)
            clay_murti(ctx, 150, FG - 30, 0.8, u=1.0, garland=1.0)
            piece(ctx, lambda: arjun(ctx, 930, 0.86, tq, mood="firm", joints=FOLD, kinds=("fist", "fist"), flip=True), 930, tq, s=0.86,
                  enter=0.0, side=1, seed=13)
            piece(ctx, lambda: drona(ctx, 800, 1.02, tq, mood="calm", flip=True), 800, tq, s=1.02, enter=0.1, side=1, seed=3)
            pc.piece(ctx, lambda: dandvat(ctx, 260, 0.74, tq, fall), 260, FG, tq, seed=1, bbox=(40, 560, 900, 1140))
            ctx.restore()
            pc.label(ctx, 540, 330, ["CHARANON", "MEIN"], t - b["o"] * 0.35, red=("CHARANON",), size=92, seed=21)
        elif tq < b["j"]:
            u = tq - b["o"]
            ask = _ease(u / 0.5)
            ctx.save()
            pc.cam(ctx, 700, head_y(1.1) + 40, lerp(1.6, 1.8, clamp(u / 1.5)), k=1.0)
            van(ctx, tq)
            piece(ctx, lambda: drona(ctx, 700, 1.1, tq, mood="firm", flip=True, joints=jl(HOLD, ASK, ask), kinds=("relaxed", "open")),
                  700, tq, s=1.1, wide=1.3, seed=3)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GURU", "DAKSHINA"], u, red=("DAKSHINA",), size=96, seed=22)
            pc.tear_in(ctx, u, col="#1E3A24")
        elif tq < b["x"]:
            u = tq - b["j"]
            ctx.save()
            pc.cam(ctx, 400, head_y(1.0, FG + 226) + 30, lerp(1.6, 1.8, clamp(u / 1.5)), k=1.0)
            van(ctx, tq)
            clay_murti(ctx, 130, FG - 30, 0.85, u=1.0, garland=1.0)
            piece(ctx, lambda: eklavya(ctx, 400, 1.0, tq, mood="hope", down=True, joints=NAMASTE, kinds=(None, None)), 400, tq, s=1.0, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JO", "MAANGEN"], u, red=("MAANGEN",), size=100, seed=23)
            pc.tear_in(ctx, u, col="#1E3A24")
        else:
            u = tq - b["x"]
            raise_ = _ease(u / 0.4)
            ring = _ease((u - 0.3) / 0.4)
            sx, sy = pc.shake(tq, b["x"] + 0.3, amp=16)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.12, clamp(u / 1.5)), k=0.0)
            van(ctx, tq)
            ctx.rectangle(-100, -100, W + 200, H + 200)
            rgba(ctx, hexc("#06100A"), 0.45)
            ctx.fill()
            hy = lerp(1560, 1120, raise_)
            glow(ctx, 600, hy - 200, 380, GOLD_A, 0.3 * ring)

            def arm_up():
                m.tube(ctx, [(380, H + 200), (440, hy + 300), (470, hy + 40)], [110, 96, 80], EK_SKIN, layers=12)
                m.band(ctx, 468, hy + 70, 0.1, 88, 30)
                big_hand(ctx, 480, hy + 20, 8.0, ang=0.12, ring=ring)
            pc.piece(ctx, arm_up, 480, hy, tq, seed=4, bbox=(150, hy - 480, 800, H - hy + 520))
            ctx.restore()
            pc.pulse(ctx, (tq - b["x"] - 0.3) / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["DAAHINA"], u, size=84, bg="#FFF2D0", seed=24)
            pc.label(ctx, 540, 470, ["ANGOOTHA"], u - 0.25, red=("ANGOOTHA",), size=104, seed=25)
            pc.tear_in(ctx, u, col="#06100A")
        pc.tear_in(ctx, t, col="#1E3A24")
        pc.grain(ctx)


class Tyag(Cued):
    """Close on Eklavya's smile as the knife rises in his right hand; on BINA a white paper flash (the cut is never
    shown); then a wide: he kneels and lays the thumb on a leaf at Drona's feet, Arjun behind; push to the leaf."""

    def beats(self, d):
        return {"b": self.cue("BINA", d * 0.40)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["b"], "whoosh"), (b["b"] + 0.4, "boom"), (b["b"] + 1.2, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["b"] + 0.4:
            up = _ease(tq / max(b["b"], 0.5))
            J = jl(HOLD, KNIFE, up)
            ctx.save()
            pc.cam(ctx, 500, head_y(1.0) + 80, lerp(1.55, 1.8, up), k=1.0)
            van(ctx, tq, dawn=0.2)
            piece(ctx, lambda: eklavya(ctx, 470, 1.0, tq, mood="smile", joints=J, kinds=("relaxed", "fist"),
                                       front=lambda c: knife(c, J[3][0] + 4, J[3][1] - 18, 0.15, 1.3)),
                  470, tq, s=1.0, wide=1.3, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["MUSKURAAYA"], t - 0.1, red=("MUSKURAAYA",), size=96, seed=26)
            if tq >= b["b"]:                                # flash cut: a white paper sheet
                f = clamp((tq - b["b"]) / 0.4)
                ctx.rectangle(0, 0, W, H)
                rgba(ctx, pc.PAPER, 0.25 + 0.75 * f)
                ctx.fill()
        else:
            u = tq - b["b"] - 0.4
            place = _ease(u / 0.8)
            push = _ease((u - 0.9) / 0.9)
            LX = 640
            ctx.save()
            pc.cam(ctx, lerp(560, 600, push), lerp(1180, 1210, push), lerp(1.02, 1.15, push), k=lerp(0.2, 1.0, push))
            van(ctx, tq, dawn=0.2)
            piece(ctx, lambda: arjun(ctx, 950, 0.84, tq, mood="shock", joints=SHOCK, kinds=("open", "open"), flip=True), 950, tq, s=0.84,
                  wide=1.2, seed=13)
            piece(ctx, lambda: drona(ctx, 800, 1.02, tq, mood="sad", flip=True), 800, tq, s=1.02, seed=3)
            leaf_offering(ctx, LX, FG + 10, 1.5, thumb=place > 0.6, shine=place)
            piece(ctx, lambda: eklavya(ctx, 360, 1.0, tq, mood="calm", down=True, bandage=True,
                                       joints=jl(OFFER_LOW, NAMASTE, (u - 1.0) / 0.4) if u > 1.0 else jl(BOW_LOW, OFFER_LOW, place),
                                       kinds=(None, None) if u > 1.2 else ("relaxed", "relaxed")),
                  360, tq, s=1.0, wide=1.3, seed=1)
            pc.bits(ctx, tq, n=20, seed=9, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-50, drift=30, size=(4, 8),
                    y0=FG - 300, y1=FG + 40, a=place)
            ctx.restore()
            pc.label(ctx, 540, 1730, ["ANGOOTHA", "ARPAN"], u, red=("ARPAN",), size=96, seed=27)
            pc.tear_in(ctx, u, col="#F4EED8")
        pc.tear_in(ctx, t, col="#1E3A24")
        pc.grain(ctx)


class Lagan(Cued):
    """Dawn forest: the bandaged right hand draws, the arrow wobbles and lands off-centre; then wide on Eklavya bowing
    to the garlanded clay guru in the rays; push in on the question."""

    def beats(self, d):
        return {"a": self.cue("AMAR", d * 0.25), "h": self.cue("HUNAR", d * 0.45), "q": self.cue("AAPKI", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.9, "thud"), (b["a"], "shankh"), (b["h"], "shimmer"), (b["q"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["a"]:
            pull = _ease(tq / 0.6)
            wob = 14 * math.sin(tq * 18) * (1 - clamp((tq - 0.8) / 0.2))
            hit = tq > 0.9
            ctx.save()
            pc.cam(ctx, lerp(560, 640, clamp(tq / 1.5)), 1050, 1.15, k=0.3)
            van(ctx, tq, dawn=0.7)
            target_tree(ctx, 930, FG - 100, 1.0, tq, hits=4 if hit else 3, wild=True)
            piece(ctx, lambda: eklavya(ctx, 430, 1.0, tq, mood="firm", joints=DRAW, kinds=("relaxed", "fist"), bandage=True,
                                       front=lambda c: bow_local(c, 300, -708, nock=lerp(270, 120, pull), arrow=not hit, wob=wob)),
                  430, tq, s=1.0, wide=1.5, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["PHURTI", "GAYI"], t - 0.2, red=("GAYI",), size=96, seed=28)
        else:
            u = tq - b["a"]
            push = _ease((tq - b["q"]) / 0.8)
            bow_ = _ease(u / 0.6)
            ctx.save()
            pc.cam(ctx, lerp(560, 520, push), lerp(1150, 1300, push), lerp(1.0, 1.3, push), k=push * 0.6)
            van(ctx, tq, dawn=1.0)
            clay_murti(ctx, 760, FG - 20, 1.15, u=1.0, garland=1.0, shine=0.6 + 0.3 * math.sin(tq * 2))
            piece(ctx, lambda: eklavya(ctx, 400, 1.0, tq, mood="bhav" if push < 0.5 else "smile", down=bow_ > 0.5,
                                       joints=NAMASTE, kinds=(None, None)), 400, tq, s=1.0, seed=1)
            pc.bits(ctx, tq, n=26, seed=11, cols=("#FFD86A", "#FFA21E", "#FFF2D0"), fall=90, drift=40, a=0.9)
            ctx.restore()
            if tq < b["h"]:
                pc.label(ctx, 540, 330, ["NAAM", "AMAR"], u, red=("AMAR",), size=100, seed=29)
            elif tq < b["q"]:
                pc.label(ctx, 540, 330, ["LAGAN", "APNI"], tq - b["h"], red=("LAGAN",), size=100, seed=30)
            else:
                pc.label(ctx, 540, 330, ["DRONA", "SAHI", "THE?"], tq - b["q"], red=("SAHI",), size=92, seed=31)
                pc.label(ctx, 540, 470, ["NEECHE", "LIKHIYE"], tq - b["q"] - 0.6, size=66, bg="#FFF2D0", seed=32)
            pc.tear_in(ctx, u, col="#3A2A20")
        pc.tear_in(ctx, t, col="#3A2A20")
        pc.grain(ctx)


SCENES = [Hook, Inkaar, Murti, Kutta, Sawaal, Dakshina, Tyag, Lagan]
SCENE_CLASSES = {"hook": Hook, "inkaar": Inkaar, "murti": Murti, "kutta": Kutta, "sawaal": Sawaal,
                 "dakshina": Dakshina, "tyag": Tyag, "lagan": Lagan}

UPLOAD = {
    "titles": [
        "Eklavya Ka Angootha: Drona Ne Kyun Maanga? #shorts",
        "Eklavya Ne 7 Baan Se Kutte Ka Munh Kaise Bhara? #shorts",
        "Guru Ne Thukraya, Phir Angootha Maanga: Eklavya #shorts",
    ],
    "thumb_text": "THUKRAYA HUA SHISHYA",
    "queries": ["eklavya ka angootha", "eklavya drona", "angootha kyun maanga"],
    "description": (
        "Eklavya ka angootha Drona ne kyun maanga? Eklavya Drona ki poori katha, Mahabharat se.\n"
        "Nishadraj Hiranyadhanu ka beta Eklavya Dronacharya se dhanurvidya seekhne aaya, par Drona ne use shishya "
        "nahi banaya. Eklavya ne van mein mitti se Drona ki murti banayi aur usi ko guru maan kar abhyas kiya. "
        "Ek din rajkumaron ka kutta bhaunka, aur Eklavya ne ek saath saat baan uske munh mein bhar diye. Arjun ne "
        "Drona ko unka vachan yaad dilaya, aur Drona ne guru dakshina mein dahine haath ka angootha maang liya. "
        "Eklavya ne muskura kar de diya.\n\n"
        "Sources: Mahabharat Adi Parva (Sambhava Parva), Adhyay 131 (Gita Press; Ganguli Section 134). "
        "'Sirf awaaz sun kar baan chalana' wali baat Mahabharat ke mool paath mein nahi hai.\n\n"
        "Aapki nazar mein Drona sahi the ya galat? Comment mein likhiye."
    ),
    "tags": ["eklavya", "eklavya ka angootha", "eklavya drona", "guru dakshina", "mahabharat shorts",
             "dronacharya", "divya rahasya", "adi parva"],
    "hashtags": ["#Shorts", "#Mahabharat", "#DivyaRahasya"],
    "pinned_comment": "Eklavya ne bina ek pal soche angootha de diya. Aapki nazar mein Drona sahi the ya galat? 🙏",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 560, head_y(1.0) + 120, 2.1, k=1.0)          # faces fill the middle third
    van(ctx, tq, dawn=0.4)
    piece(ctx, lambda: drona(ctx, 760, 1.0, tq, mood="firm", flip=True, joints=ASK, kinds=("relaxed", "open")), 760, 0.0, s=1.0,
          wide=1.3, seed=3)
    piece(ctx, lambda: eklavya(ctx, 380, 1.0, tq, mood="firm", joints=KNIFE, kinds=("relaxed", "fist"),
                               front=lambda c: knife(c, 124, -798, 0.15, 1.3)), 380, 0.0, s=1.0, wide=1.3, seed=1)
    ctx.restore()
    glow(ctx, 540, 1640, 320, GOLD_A, 0.45)                   # bottom third: the dog with the seven arrows
    pc.piece(ctx, lambda: dog(ctx, 600, 1960, 1.55, tq, arrows=7, flip=True), 600, 1960, 0.0, seed=5, bbox=(0, 1200, W, 760))

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 520)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.75)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 520)
    ctx.fill()
    big("THUKRAYA HUA", 200, 130, (1.0, 1.0, 1.0), 16)
    big("SHISHYA", 350, 170, GOLD_A, 22)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
