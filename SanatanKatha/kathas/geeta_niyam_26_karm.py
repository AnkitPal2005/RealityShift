"""28 Din, 28 Geeta Niyam - Day 26: Mehnat Ka Phal Kab Milta Hai (~56 s, 8 scenes). PAPER CUT-OUT, sigma story.

Slot: Sun 27 Dec 2026 (Divya Rahasya Geeta Niyam). Day 25 ended with "kal ka geeta niyam, mehnat ka phal kab milta
hai" - this episode answers it with the parampara katha of Varadaraja (the grammarian, pupil of Bhattoji Dikshita,
author of the Laghu Siddhanta Kaumudi): the dull boy sent home from the gurukul who saw the rope's grooves in the stone
of a well, went back, and became an acharya. Gita 2.47 ("karmanyevadhikaraste ma phaleshu kadachana") at its centre.
Rebuilt 23 Dec 2026 in the Geeta 22 / Angad look (the earlier Dev template version is replaced).

  1. hook    - Close on the boy Varadaraj at the well, finger in a deep groove; the rope saws through it; his face lights
  2. gurukul - Banyan gurukul: pupils with palm-leaf pothis; the guru asks; Varadaraj fumbles, the others point and laugh
  3. guru    - Close on the guru's sad "ghar laut jao"; Varadaraj walks out of the gate with his bundle, crying, at dusk
  4. kuan    - Village well: the old amma draws water, a young woman carries her matka; he drinks; push to the grooves;
               the amma points: "rassi ke nishaan"
  5. sach    - Extreme close: the soft rope sliding in the groove of hard stone; then his face - tears wiped, resolve
  6. shlok   - Golden page KARMANYEVAADHIKAARASTE, Shri Krishna in rays; the fruit floats out of reach, the hands keep working
  7. abhyas  - Night hut: he writes by the diya, day and night flick past the window, the pothi stack grows; the guru
               looks in, astonished
  8. acharya - The grown Acharya Varadaraj teaches a hall from his Laghu Siddhanta Kaumudi, the old guru blesses him;
               back to the rope in gold; the question; the next-episode tease; hard cut to frame 0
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
from core.engine import circle, line, rgba, rrect
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, smooth, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 26 MEHNAT KA PHAL KAB MILTA HAI VARADRAJ KI KATHA"
OUTPUTS = {"edge": "geeta_niyam_26_karm_short.mp4", "files": "geeta_niyam_26_karm_short.mp4"}
MUSIC_STYLE = "march"
MUSIC_BPM = 98
MUSIC_SEED = 2627
MUSIC_VOLUME = 0.13          # the user adds their own music on the phone: keep the bed modest
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 2.47: 'karmany evadhikaras te ma phaleshu kadachana, ma karma-phala-hetur bhur ma te sango 'stv "
    "akarmani' - your right is to the work alone, never to its fruits; do not let the fruit be your motive, nor cling to "
    "not working.",
    "Varadaraja (17th century Sanskrit grammarian, pupil of Bhattoji Dikshita, author of the Laghu Siddhanta Kaumudi, "
    "still taught in traditional pathshalas). The well-rope story is the popular parampara katha told of him: a slow "
    "pupil sent home from the gurukul, he saw the grooves a soft rope had worn into the stone rim of a well, returned, "
    "and became a great scholar. A tradition, not a documented biography.",
    "The same lesson in Vrind's doha: 'karat karat abhyas ke jadmati hot sujan, rasri aavat jaat te sil par parat "
    "nisaan' (by practice the dull become wise; the rope coming and going marks the stone).",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Close on the boy at the well, finger in a deep groove; the rope saws through; his face lights",
     "vo": [("punch", [("एक नरम रस्सी ने,", "EK NARAM RASSI NE,"),
                       ("कठोर पत्थर काट दिया।", "KATHOR PATTHAR KAAT DIYA."),
                       ("और उसी निशान ने,", "AUR USI NISHAAN NE,"),
                       ("एक हारे हुए बालक की किस्मत बदल दी।", "EK HAARE HUE BAALAK KI KISMAT BADAL DI.")], 0.10)]},
    {"key": "gurukul", "text": "", "visual": "Banyan gurukul with palm-leaf pothis; the boy fumbles, the others point and laugh",
     "vo": [("tell", [("गुरुकुल में बालक वरदराज,", "GURUKUL MEIN BAALAK VARADRAAJ,"),
                      ("सालों पढ़कर भी, एक सूत्र याद न रख पाता।", "SAALON PADHKAR BHI, EK SOOTRA YAAD NA RAKH PAATA."),
                      ("साथी हंसते— ये तो जड़बुद्धि है!", "SAATHI HANSTE— YE TO JADBUDDHI HAI!")], 0.08)]},
    {"key": "guru", "text": "", "visual": "Close on the guru's sad words; the boy walks out of the gate with his bundle at dusk",
     "vo": [("low", [("गुरुजी ने भी हार मान ली—", "GURUJI NE BHI HAAR MAAN LI—"),
                     ("बेटा, विद्या तुम्हारे भाग्य में नहीं, घर लौट जाओ।", "BETA, VIDYA TUMHAARE BHAAGYA MEIN NAHI, GHAR LAUT JAAO."),
                     ("वरदराज रोता हुआ, गुरुकुल छोड़ चला।", "VARADRAAJ ROTA HUA, GURUKUL CHHOD CHALA.")], 0.08)]},
    {"key": "kuan", "text": "", "visual": "Village well: amma draws water; he drinks; push to the grooves in the stone; amma points",
     "vo": [("build", [("रास्ते में प्यास लगी, वो एक कुएं पर रुका।", "RAASTE MEIN PYAAS LAGI, WO EK KUEN PAR RUKA."),
                       ("पत्थर की मुंडेर पर, गहरे गड्ढे थे।", "PATTHAR KI MUNDER PAR, GEHRE GADDHE THE."),
                       ("पानी भरती अम्मा बोली— ये तो रस्सी के निशान हैं।", "PAANI BHARTI AMMA BOLI— YE TO RASSI KE NISHAAN HAIN.")], 0.08)]},
    {"key": "sach", "text": "", "visual": "Extreme close: the rope sliding in the groove; then his face wipes the tears, resolve",
     "vo": [("whisper", [("नरम रस्सी, रोज़ आते-जाते,", "NARAM RASSI, ROZ AATE-JAATE,"),
                         ("पत्थर काट सकती है...", "PATTHAR KAAT SAKTI HAI...")], 0.10),
            ("punch", [("तो रोज़ का अभ्यास, मेरी बुद्धि क्यों नहीं?", "TO ROZ KA ABHYAAS, MERI BUDDHI KYON NAHI?")], 0.10)]},
    {"key": "shlok", "text": "", "visual": "Golden Gita page with the verse, Krishna in rays; the fruit floats away, the hands keep working",
     "vo": [("awe", [("गीता कहती है—", "GEETA KEHTI HAI—"),
                     ("कर्मण्येवाधिकारस्ते, मा फलेषु कदाचन।", "KARMANYEVAADHIKAARASTE, MAA PHALESHU KADAACHANA."),
                     ("तुम्हारा हक़ बस कर्म पर है,", "TUMHAARA HAQ BAS KARM PAR HAI,"),
                     ("फल पर नहीं।", "PHAL PAR NAHI.")], 0.08)]},
    {"key": "abhyas", "text": "", "visual": "Night hut: he writes by the diya; days flick past; the pothi stack grows; the guru looks in",
     "vo": [("fast", [("वरदराज लौटा, और बिना गिने,", "VARADRAAJ LAUTA, AUR BINA GINE,"),
                      ("दिन-रात पढ़ता रहा।", "DIN-RAAT PADHTA RAHA."),
                      ("न फल की जल्दी, न हार का डर।", "NA PHAL KI JALDI, NA HAAR KA DAR.")], 0.08)]},
    {"key": "acharya", "text": "", "visual": "Acharya Varadaraj teaches from his Laghu Siddhanta Kaumudi; the rope in gold; question; tease",
     "vo": [("punch", [("वही बालक आगे चलकर, संस्कृत व्याकरण का आचार्य बना।", "WAHI BAALAK AAGE CHALKAR, SANSKRIT VYAAKARAN KA AACHAARYA BANA."),
                       ("उसकी लघु सिद्धांत कौमुदी, आज भी पढ़ाई जाती है।", "USKI LAGHU SIDDHAANT KAUMUDI, AAJ BHI PADHAAI JAATI HAI.")], 0.10),
            ("warm", [("फल देर से आता है, पर रस्सी को चलते रहना है।", "PHAL DER SE AATA HAI, PAR RASSI KO CHALTE REHNA HAI.")], 0.08),
            ("ask", [("आप रोज़ कौन सा अभ्यास कर रहे हैं?", "AAP ROZ KAUN SA ABHYAAS KAR RAHE HAIN?"),
                     ("नीचे बताइए।", "NEECHE BATAAIYE."),
                     ("कल का नियम— मन को काबू कैसे करें।", "KAL KA NIYAM— MAN KO KAABU KAISE KAREIN.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"RASSI": GOLD_A, "PATTHAR": hexc("#FF8A80"), "VARADRAAJ": hexc("#9AD0FF"), "ABHYAAS": GOLD_A,
                 "KARM": GOLD_A, "PHAL": hexc("#69F0AE"), "NISHAAN": hexc("#FF8A80"), "KAABU": hexc("#82C4FF")})

# ============================================================ framing (Geeta 22 / Angad standard)
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


INK = hexc("#120A0A")
WHITE_HAIR = (hexc("#F4F4F6"), hexc("#9A9EAA"))

# ============================================================ cast: own heads + colours
VARAD_SKIN = (hexc("#E8B486"), hexc("#BE7C4C"), hexc("#64381A"))
VARAD_ROBE = (hexc("#FFE6A8"), hexc("#E8B44A"), hexc("#7A5410"))
GURU_SKIN = (hexc("#E8BE96"), hexc("#B88460"), hexc("#603C22"))
GURU_ROBE = (hexc("#FFB06A"), hexc("#D86A1E"), hexc("#6A2A06"))
SHISH0_SKIN = (hexc("#F0C29A"), hexc("#C98E62"), hexc("#74462C"))
SHISH0_ROBE = (hexc("#FFF6E0"), hexc("#E0CFA8"), hexc("#8A7448"))
SHISH1_SKIN = (hexc("#D69C6C"), hexc("#A0643A"), hexc("#4E2A12"))
SHISH1_ROBE = (hexc("#A8D8C0"), hexc("#3E8A6A"), hexc("#143A28"))
AMMA_SKIN = (hexc("#D8A274"), hexc("#A86C42"), hexc("#543016"))
AMMA_SARI = (hexc("#8ACB6A"), hexc("#3E8A2E"), hexc("#14380E"))
AMMA_BLOUSE = (hexc("#E8604A"), hexc("#A82A1A"), hexc("#4A0E06"))
BAHU_SKIN = (hexc("#F2C49A"), hexc("#CC8C5E"), hexc("#764224"))
BAHU_SARI = (hexc("#7AB8F0"), hexc("#2A6AB8"), hexc("#0E2A58"))
BAHU_BLOUSE = (hexc("#FFD466"), hexc("#D09424"), hexc("#6A4008"))
ACH_ROBE = (hexc("#FFFBF0"), hexc("#E8DCC0"), hexc("#8A7A58"))


def _shikha(ctx, x=0, y=-84, col=INK):
    form(ctx, [(x - 8, y), (x - 12, y - 16), (x, y - 24), (x + 12, y - 16), (x + 8, y)], hexc("#3A3034"), col, (x - 10, y - 20), (x + 10, y), w=0.8)
    ctx.move_to(x + 4, y - 20)
    ctx.curve_to(x + 26, y - 32, x + 44, y - 20, x + 50, y - 2)
    stroke(ctx, col, 4)


def _shaven(ctx, skin):
    light, base, dark = skin
    form(ctx, [(-48, -8), (-52, -40), (-36, -72), (0, -86), (36, -72), (52, -40), (48, -8), (40, -26), (24, -44), (0, -50), (-24, -44), (-40, -26)],
         mix(base, light, 0.65), mix(base, dark, 0.25), (-40, -80), (44, -20), k=0.15, w=1.0, blobs=[(-18, -66, 22, 12, light, 0.6)])
    for k in range(-5, 6):                                   # a little stubble shadow of the shaven scalp
        circle(ctx, k * 8, -60 + 0.5 * k * k, 1.0, dark, 0.35)


def head_varad(ctx, t):
    """The boy Varadaraj: short black hair, a small top tuft, a sandal-and-red dot tilak, no moustache."""
    form(ctx, [(-47, -10), (-52, -40), (-40, -70), (-12, -84), (20, -84), (44, -70), (52, -40), (47, -10), (40, -30), (26, -40), (10, -34),
               (-6, -42), (-22, -34), (-38, -36)], hexc("#2E2224"), INK, (-36, -84), (40, -24), k=0.15, w=1)
    form(ctx, [(-10, -82), (-6, -104), (6, -110), (14, -98), (10, -82)], hexc("#2E2224"), INK, (-8, -108), (12, -82), w=0.8)
    line(ctx, [(0, -40), (0, -24)], hexc("#F6E2B8"), 5)
    circle(ctx, 0, -24, 3.6, hexc("#D81E24"))


def head_acharya(ctx, t):
    """Acharya Varadaraj grown: same tilak, shaven head with shikha, black beard with grey streaks."""
    _shaven(ctx, VARAD_SKIN)
    _shikha(ctx)
    form(ctx, [(-44, 4), (-42, 34), (-28, 64), (0, 84), (28, 64), (42, 34), (44, 4), (34, 26), (16, 32), (0, 30), (-16, 32), (-34, 26)],
         hexc("#3A2E2C"), INK, (-40, 10), (40, 80), k=0.15, w=1.1, blobs=[(0, 42, 14, 7, hexc("#5A3A34"), 0.35)])
    for k in (-2, 1, 3):
        line(ctx, [(k * 9, 48), (k * 8, 74)], hexc("#B8B8BE"), 2.2, 0.8)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 12, 24), (d * 26, 31), (d * 22, 34), (d * 9, 31), (0, 30)], hexc("#3A2E2C"), INK, (0, 24), (0, 36), w=0.6)
    line(ctx, [(0, -46), (0, -22)], hexc("#F6E2B8"), 6)
    circle(ctx, 0, -24, 3.8, hexc("#D81E24"))


def head_guru(ctx, t):
    """The guru: white jata bun with a rudraksha string, long white beard, tripundra with a red dot."""
    w1, w2 = WHITE_HAIR
    form(ctx, [(-46, 0), (-44, 40), (-30, 90), (0, 124), (30, 90), (44, 40), (46, 0), (36, 22), (20, 30), (0, 28), (-20, 30), (-36, 22)], w1, w2,
         (-40, 10), (36, 120), k=0.15, w=1.1, blobs=[(0, 40, 15, 8, hexc("#5A3A34"), 0.35)])
    for k in range(-5, 6):
        ctx.move_to(k * 7, 44 - abs(k) * 2)
        ctx.curve_to(k * 7, 62, k * 6, 86, k * 3, 116 - abs(k) * 4)
        stroke(ctx, hexc("#8A8E9C"), 1.1, 0.6)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 12, 25), (d * 26, 33), (d * 22, 37), (d * 9, 33), (0, 31)], w1, w2, (0, 24), (0, 38), w=0.7)
    form(ctx, [(-48, -8), (-51, -38), (-34, -70), (0, -84), (34, -70), (51, -38), (48, -8), (43, -28), (28, -47), (0, -53), (-28, -47), (-43, -28)],
         w1, w2, (-40, -70), (44, -20), k=0.15, w=1.2)
    form(ctx, [(-30, -80), (-34, -118), (-14, -146), (14, -146), (34, -118), (30, -80)], w1, w2, (-30, -146), (30, -80), k=0.18, w=1.2)
    for k in range(9):
        an = math.pi * k / 8
        circle(ctx, -30 * math.cos(an), -100 - 10 * math.sin(an), 4.2, hexc("#6A2A10"))
    for k in range(3):
        line(ctx, [(-24, -44 + 7 * k), (24, -44 + 7 * k)], hexc("#FFF6E8"), 3.2)
    circle(ctx, 0, -37, 4.2, hexc("#D81E24"))


def head_shish0(ctx, t):
    """Pupil: shaven head and shikha, white tripundra."""
    _shaven(ctx, SHISH0_SKIN)
    _shikha(ctx)
    for k in range(3):
        line(ctx, [(-20, -44 + 6 * k), (20, -44 + 6 * k)], hexc("#FFF6E8"), 2.8)


def head_shish1(ctx, t):
    """Pupil: thick curly hair tied in a top bun with a marigold, yellow sandal tilak."""
    form(ctx, [(-50, -6), (-56, -40), (-42, -74), (0, -88), (42, -74), (56, -40), (50, -6), (40, -30), (0, -40), (-40, -30)], hexc("#3A2A26"), INK,
         (-50, -88), (50, -6), k=0.15, w=1)
    for k in range(7):
        circle(ctx, -42 + 14 * k, -52 - 18 * math.sin(k * 0.5), 9, hexc("#3A2A26"))
    circle(ctx, 0, -104, 24, hexc("#3A2A26"))
    circle(ctx, 20, -110, 10, hexc("#FF9A1A"))
    line(ctx, [(-12, -36), (12, -36)], hexc("#FFD43A"), 6)


def _pallu(ctx, sari, border):
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, sari[0], sari[2], (-60, -80), (70, 70), k=0.15, w=1.4, blobs=[(62, 40, 16, 60, sari[2], 0.8)])
    for w, c in ((7, mix(border, (0, 0, 0), 0.4)), (4, border)):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


def head_amma(ctx, t):
    """Old amma at the well: grey-streaked hair, big red bindi, nose stud, green pallu with an orange border."""
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hexc("#6A6066"), hexc("#2A2226"), (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(3):
            ctx.move_to(d * 4, -58 + 2 * k)
            ctx.curve_to(d * 18, -56 + 3 * k, d * 34, -44 + 3 * k, d * 44, -12 + 5 * k)
            stroke(ctx, hexc("#D8D4D6"), 1.4, 0.75)
        for k in range(2):
            ctx.move_to(d * 32, 4 + 6 * k)
            ctx.curve_to(d * 36, 8 + 6 * k, d * 38, 12 + 6 * k, d * 40, 18 + 6 * k)
            stroke(ctx, AMMA_SKIN[2], 1.0, 0.4)
    circle(ctx, 0, -24, 7, hexc("#C81E24"))
    circle(ctx, -10, 18, 2.4, GOLD_L)
    _pallu(ctx, AMMA_SARI, hexc("#FF8A2A"))


def head_bahu(ctx, t):
    """Young woman at the well: black hair, silver jhumkas, blue pallu with a silver border."""
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hexc("#3E2E36"), p.HAIR, (-40, -60), (44, 0), k=0.15, w=0.9)
        form(ctx, [(d * 47, 16), (d * 55, 26), (d * 47, 44), (d * 39, 26)], hexc("#F0F0F4"), hexc("#8A8A94"), (39, 16), (55, 44), k=0.2, w=1)
    line(ctx, [(0, -60), (0, -48)], hexc("#D81E2A"), 4)
    circle(ctx, 0, -24, 4, hexc("#E02834"))
    _pallu(ctx, BAHU_SARI, hexc("#E8E8F0"))


p.CAST.update({
    "varad": (VARAD_SKIN, p.SARI, p.BLOUSE),
    "acharya": (VARAD_SKIN, p.SARI, p.BLOUSE),
    "guru26": (GURU_SKIN, p.SARI, p.BLOUSE),
    "shish0": (SHISH0_SKIN, p.SARI, p.BLOUSE),
    "shish1": (SHISH1_SKIN, p.SARI, p.BLOUSE),
    "amma26": (AMMA_SKIN, AMMA_SARI, AMMA_BLOUSE),
    "bahu26": (BAHU_SKIN, BAHU_SARI, BAHU_BLOUSE),
})
p.WOMEN.update({"amma26", "bahu26"})
p.HEADS.update({"varad": head_varad, "acharya": head_acharya, "guru26": head_guru, "shish0": head_shish0, "shish1": head_shish1,
                "amma26": head_amma, "bahu26": head_bahu})

POINT = ((-126, -570), (-110, -464), (176, -720), (290, -790))      # arm flung out, pointing
LAUGH = ((-150, -640), (-120, -760), (126, -570), (110, -464))      # one fist up by the head
BLESS = ((-126, -570), (-110, -464), (132, -620), (150, -748))      # right hand raised, palm open
WRITE = ((-126, -570), (-110, -464), (150, -560), (230, -470))      # kneeling, the hand forward on the leaf
TEACH = ((-126, -570), (-110, -464), (170, -640), (250, -700))      # open palm, explaining
WIPE = ((-126, -570), (-110, -464), (100, -620), (40, -790))        # back of the hand to the eyes
HOLD = ((-120, -566), (-40, -540), (120, -566), (40, -540))         # both hands at the chest, holding a pothi
PULL = ((-110, -620), (40, -760), (120, -640), (60, -800))          # both hands up on the rope
HEADPOT = ((-150, -720), (-60, -930), (126, -570), (110, -464))     # one hand steadying a matka on the head
SAD_HAND = ((-126, -570), (-110, -464), (120, -640), (60, -760))    # hand to the forehead


def varad(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, down=False, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "varad", mood=mood, robe=VARAD_ROBE, border=hexc("#C8401E"), joints=joints, kinds=kinds, flip=flip,
           front=front, down=down, **kw)


def acharya(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, down=False, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "acharya", mood=mood, robe=ACH_ROBE, border=GOLD, joints=joints, kinds=kinds, flip=flip,
           front=front, down=down, **kw)


def guru(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, down=False, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "guru26", mood=mood, robe=GURU_ROBE, border=hexc("#7A1A0A"), joints=joints, kinds=kinds, flip=flip,
           front=front, down=down, **kw)


def shishya(ctx, i, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, down=True, feet=FG):
    purush(ctx, x, feet, s, t, f"shish{i}", mood=mood, robe=(SHISH0_ROBE, SHISH1_ROBE)[i], border=(hexc("#E0762A"), hexc("#FFD43A"))[i],
           joints=joints, kinds=kinds, flip=flip, front=front, down=down)


def amma(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None):
    p.maa(ctx, x, FG, s, t, pose="stand", mood=mood, flip=flip, who="amma26", joints=joints, kinds=kinds, front=front)


def bahu(ctx, x, s, t, mood="smile", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None):
    p.maa(ctx, x, FG, s, t, pose="stand", mood=mood, flip=flip, who="bahu26", joints=joints, kinds=kinds, front=front)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 300 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 30))


def _paper(ctx, draw, dx=8, dy=10):
    ctx.save()
    ctx.translate(dx, dy)
    draw(True)
    ctx.restore()
    draw(False)


def _shape(ctx, path, col, a=0.42, dx=8, dy=10):
    """Fill path(ctx) as a paper piece: lifted shadow first, then the colour."""
    for sh in (True, False):
        ctx.save()
        if sh:
            ctx.translate(dx, dy)
        path()
        if sh:
            ctx.set_source_rgba(0.05, 0.02, 0.02, a)
        else:
            rgba(ctx, hexc(col) if isinstance(col, str) else col)
        ctx.fill()
        ctx.restore()


# ============================================================ props
def pothi(ctx, x, y, s=1.0, ang=0.0, open_=0.0):
    """Palm-leaf manuscript: wooden covers, a pile of leaves, a red string; open_ fans a leaf up."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-120, -10), (120, -10), (120, 14), (-120, 14)], hexc("#8A5A2A"), hexc("#3A2410"), (-120, -10), (120, 14), k=0.04, w=1.0)
    for k in range(4):
        form(ctx, [(-114, -14 - 6 * k), (114, -14 - 6 * k), (114, -8 - 6 * k), (-114, -8 - 6 * k)], hexc("#F2DCA0"), hexc("#A08040"),
             (-114, -14), (114, -8), k=0.04, w=0.6)
    if open_ > 0:
        ctx.save()
        ctx.translate(-114, -38)
        ctx.rotate(-0.5 * open_)
        form(ctx, [(0, -4), (228, -4), (228, 4), (0, 4)], hexc("#F8E6B0"), hexc("#A08040"), (0, -4), (228, 4), k=0.04, w=0.6)
        for j in range(5):
            line(ctx, [(20 + 40 * j, 0), (46 + 40 * j, 0)], hexc("#3A2410"), 1.6, 0.8)
        ctx.restore()
    form(ctx, [(-120, -42), (120, -42), (120, -36), (-120, -36)], hexc("#8A5A2A"), hexc("#3A2410"), (-120, -42), (120, -36), k=0.04, w=0.8)
    line(ctx, [(0, -46), (0, 16)], hexc("#D81E24"), 3)
    ctx.restore()


def matka(ctx, x, y, s=1.0, tip=0.0, water=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tip)
    ctx.scale(s, s)
    form(ctx, [(-40, 0), (-92, -50), (-96, -110), (-60, -160), (-34, -170), (-38, -194), (38, -194), (34, -170), (60, -160), (96, -110), (92, -50), (40, 0)],
         hexc("#D8784A"), hexc("#6A2A12"), (-80, -170), (80, 0), k=0.18, w=1.6, blobs=[(-40, -110, 26, 40, hexc("#F4A070"), 0.6)])
    for k in range(3):
        ctx.move_to(-90, -96 + 12 * k)
        ctx.curve_to(-30, -86 + 12 * k, 30, -86 + 12 * k, 90, -96 + 12 * k)
        stroke(ctx, hexc("#FFF0D0"), 2.2, 0.55)
    soft(ctx, 0, -190, 30, 8, hexc("#2A6AB8") if water else hexc("#1A0A04"), 1.0)
    ctx.restore()


def rope_tex(ctx, pts, w=16, phase=0.0, col=("#E8C88A", "#8A6A3A")):
    """A twisted jute rope along pts; phase slides the twist (the rope moving through the groove)."""
    smooth(ctx, pts, closed=False, k=0.18)
    stroke(ctx, hexc(col[1]), w + 4)
    smooth(ctx, pts, closed=False, k=0.18)
    stroke(ctx, hexc(col[0]), w)
    total = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        n = int(seg / (w * 0.9)) + 1
        for k in range(n):
            q = (k + phase % 1) / n
            xx, yy = lerp(x0, x1, q), lerp(y0, y1, q)
            an = math.atan2(y1 - y0, x1 - x0) + math.pi / 2 + 0.6
            line(ctx, [(xx - math.cos(an) * w * 0.45, yy - math.sin(an) * w * 0.45), (xx + math.cos(an) * w * 0.45, yy + math.sin(an) * w * 0.45)],
                 hexc(col[1]), 2.2, 0.8)
        total += seg


def kuan(ctx, x, y, s, t, rope=0.0, grooves=True):
    """Village well, rim seen at an angle; two posts, crossbar, pulley; rope runs down. rope 0..1 = how far the pot hangs."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):                                                     # posts
        _shape(ctx, lambda d=d: ctx.rectangle(d * 200 - 18, -620, 36, 640), "#6A4428")
    _shape(ctx, lambda: ctx.rectangle(-230, -640, 460, 30), "#7A5030")
    ctx.save()
    ctx.translate(0, -600)
    circle(ctx, 0, 0, 46, hexc("#5A3A20"))
    circle(ctx, 0, 0, 38, hexc("#A07040"))
    for k in range(6):
        an = t * 3 * (1 if rope > 0 else 0) + k * math.pi / 3
        line(ctx, [(0, 0), (34 * math.cos(an), 34 * math.sin(an))], hexc("#5A3A20"), 4)
    ctx.restore()
    rope_tex(ctx, [(40, -600), (40, -300 + 200 * (1 - rope))], w=10, phase=t * 3)
    ctx.save()                                                            # the stone drum
    ctx.translate(0, -200)
    ctx.scale(1, 0.32)
    circle(ctx, 14, 30, 250, (0.05, 0.02, 0.02), 0.4)
    circle(ctx, 0, 0, 250, hexc("#B8AE9E"))
    circle(ctx, 0, 0, 200, hexc("#1A2A34"))
    circle(ctx, 0, 20, 170, hexc("#2A4A5A"))
    ctx.restore()
    form(ctx, [(-250, -200), (250, -200), (250, 0), (220, 30), (0, 50), (-220, 30), (-250, 0)], hexc("#C8BEAE"), hexc("#6A6258"),
         (-250, -200), (250, 40), k=0.06, w=1.6)
    for row in range(3):
        for k in range(7):
            xx = -230 + 70 * k + (35 if row % 2 else 0)
            rrect(ctx, xx, -180 + 62 * row, 60, 50, 6)
            stroke(ctx, hexc("#8A8274"), 2, 0.7)
    if grooves:
        for k, gx in enumerate((-60, 40, 120)):
            ctx.move_to(gx - 14, -206)
            ctx.curve_to(gx - 10, -170, gx + 10, -170, gx + 14, -206)
            ctx.close_path()
            rgba(ctx, hexc("#3A3228"))
            ctx.fill()
    ctx.restore()


def rim_close(ctx, t, slide=0.0, glow_a=0.0):
    """Extreme close-up of the well's stone rim: the dark well water behind, three deep U-grooves worn into the top
    edge, the rope lying in the deepest one and sliding (phase) - the stone face is drawn over the rope."""
    pc.paper_sky(ctx, (hexc("#6A8AA8"), hexc("#9AB4C8"), hexc("#D0DCE0"), hexc("#E8E0C8")), seed=91, top=100, span=700)
    pc.torn_layer(ctx, 760, hexc("#2A3A44"), seed=92, amp=6, jag=2, shadow=0.3)            # the far side: dark water
    pc.torn_layer(ctx, 900, hexc("#9A9282"), seed=93, amp=4, jag=2, shadow=0.3)            # the rim's top surface, far edge
    if glow_a > 0:
        glow(ctx, 560, 1200, 380, GOLD_A, 0.55 * glow_a)
    rope_tex(ctx, [(540, 120), (552, 700), (560, 1240), (566, 1600)], w=50, phase=slide)
    top = 1010
    notches = ((250, 60, 130), (560, 80, 250), (850, 60, 110))
    for sh in (True, False):
        ctx.save()
        if sh:
            ctx.translate(0, -14)
        ctx.move_to(-200, 2100)
        ctx.line_to(-200, top)
        for gx, gw, gd in notches:
            ctx.line_to(gx - gw, top)
            ctx.curve_to(gx - gw * 0.9, top + gd, gx + gw * 0.9, top + gd, gx + gw, top)
        ctx.line_to(1280, top)
        ctx.line_to(1280, 2100)
        ctx.close_path()
        if sh:
            ctx.set_source_rgba(*pc.PAPER, 0.9)
        else:
            g = cairo.LinearGradient(0, top, 0, 1900)
            g.add_color_stop_rgb(0, *hexc("#D2C8B8"))
            g.add_color_stop_rgb(1, *hexc("#6A6258"))
            ctx.set_source(g)
        ctx.fill()
        ctx.restore()
    for gx, gw, gd in notches:                                            # polished, worn insides of the grooves
        ctx.move_to(gx - gw * 0.85, top + 6)
        ctx.curve_to(gx - gw * 0.75, top + gd * 0.95, gx + gw * 0.75, top + gd * 0.95, gx + gw * 0.85, top + 6)
        stroke(ctx, hexc("#4A4238"), 6, 0.7)
    r = random.Random(3)
    for _ in range(50):
        circle(ctx, r.uniform(0, W), r.uniform(1300, 1900), r.uniform(4, 14), hexc("#8A8274"), 0.35)
    for k in range(3):
        line(ctx, [(-100, 1420 + 160 * k), (1200, 1400 + 160 * k)], hexc("#5A5248"), 3, 0.5)


def banyan(ctx, x, y, s, t):
    """Big banyan with hanging aerial roots (the gurukul tree)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _shape(ctx, lambda: (ctx.move_to(-90, 0), ctx.curve_to(-70, -300, -120, -500, -60, -700), ctx.line_to(60, -700),
                         ctx.curve_to(110, -500, 70, -300, 90, 0), ctx.close_path()), "#6A4428")
    r = random.Random(4)
    for k in range(40):
        a = r.uniform(math.pi, math.tau)
        rr = r.uniform(100, 520)
        cx, cy = rr * math.cos(a), -760 + rr * math.sin(a) * 0.45
        circle(ctx, cx + 8, cy + 10, r.uniform(60, 110), (0.05, 0.02, 0.02), 0.2)
        circle(ctx, cx, cy, r.uniform(60, 110), mix(hexc("#2E6A32"), hexc("#6AA84A"), r.random()))
    for k in range(9):
        rx = -420 + 105 * k
        ctx.move_to(rx, -700)
        ctx.curve_to(rx + 6 * math.sin(t + k), -500, rx - 6, -300, rx + 4 * math.sin(t * 1.3 + k), -80 - 60 * (k % 3))
        stroke(ctx, hexc("#8A6040"), 4, 0.85)
    ctx.restore()


def kutiya_outline(ctx, x, y, s, col="#C8946A"):
    """A thatched hut in the distance."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _shape(ctx, lambda: ctx.rectangle(-120, -160, 240, 160), col)
    _shape(ctx, lambda: (ctx.move_to(-170, -150), ctx.line_to(0, -300), ctx.line_to(170, -150), ctx.close_path()), "#B8903A")
    for k in range(7):
        line(ctx, [(-150 + 50 * k, -160), (-20 + 20 * k, -280)], hexc("#8A6A20"), 2.5, 0.7)
    _shape(ctx, lambda: ctx.rectangle(-36, -110, 72, 110), "#3A2410")
    ctx.restore()


def potli(ctx, x, y, s=1.0):
    """Cloth bundle tied on a stick, over the shoulder."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(-80, 60), (90, -120)], hexc("#6A4428"), 8)
    form(ctx, [(60, -150), (130, -160), (150, -100), (120, -60), (60, -70), (40, -110)], hexc("#E8604A"), hexc("#7A1A0A"), (40, -160), (150, -60), k=0.2, w=1.2)
    circle(ctx, 92, -150, 10, hexc("#7A1A0A"))
    ctx.restore()


def yagya(ctx, x, y, s, t):
    """Square havan kund with a small fire and smoke."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-90, 0), (-70, -50), (70, -50), (90, 0)], hexc("#B86A3A"), hexc("#4A2410"), (-90, -50), (90, 0), k=0.04, w=1.2)
    p.flame(ctx, 90, t, 0.0, 3)
    for k in range(5):
        q = (t * 0.4 + k / 5) % 1
        soft(ctx, 20 * math.sin(q * 6 + k), -100 - 300 * q, 20 + 30 * q, 20 + 30 * q, hexc("#E8E4DC"), 0.35 * (1 - q))
    ctx.restore()


def phal(ctx, x, y, s=1.0):
    """A ripe golden mango - the fruit."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(0, -60), (40, -40), (52, 10), (30, 56), (-10, 60), (-44, 30), (-46, -20), (-24, -54)], hexc("#FFD43A"), hexc("#C86A0A"),
         (-40, -60), (50, 60), k=0.2, w=1.6, blobs=[(-16, -20, 16, 22, (1, 1, 0.9), 0.6), (30, 30, 20, 20, hexc("#E83A1A"), 0.5)])
    form(ctx, [(0, -60), (30, -90), (60, -80), (24, -66)], hexc("#6AB84A"), hexc("#1E5A1E"), (0, -90), (60, -60), w=1.0)
    ctx.restore()


def gita_page(ctx, x, y, s, t, gold=0.0):
    """Open Gita on a rehal with Gita 2.47 written across it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        form(ctx, [(d * -230, 150), (d * -200, 170), (d * 230, -20), (d * 200, -40)], hexc("#A0642E"), hexc("#4A2610"), (-200, -40), (200, 170), k=0.05, w=1.2)
    if gold > 0:
        glow(ctx, 0, -40, 420, GOLD_A, 0.5 * gold)
    for d in (-1, 1):
        pts = [(0, 10), (d * 40, -6), (d * 300, -26), (d * 312, -232), (d * 40, -212), (0, -196)]
        ctx.save()
        ctx.translate(8, 12)
        smooth(ctx, pts, k=0.12)
        ctx.set_source_rgba(0.05, 0.02, 0.01, 0.45)
        ctx.fill()
        ctx.restore()
        page = mix(hexc("#F6E8C4"), hexc("#FFF4C8"), gold)
        form(ctx, pts, page, mix(page, hexc("#B08A4A"), 0.35), (0, -200), (d * 312, 0), k=0.12, w=1.4)
        r = random.Random(11 + d)
        for row in range(7):
            yy = -176 + 24 * row
            xx, xb = d * 56, d * 290
            while (xx - xb) * d < 0:
                wl = r.uniform(20, 46) * d
                ctx.move_to(xx, yy)
                ctx.curve_to(xx + wl * 0.3, yy - 3, xx + wl * 0.6, yy + 3, xx + wl, yy)
                stroke(ctx, hexc("#5A3A20"), 2.4, 0.7)
                xx += wl + 10 * d
    c = GOLD_L if gold > 0.3 else hexc("#5A3A20")
    text(ctx, "KARMANYEVAADHIKAARASTE", 0, -318, 44, c, font=CAPTION_FONT, bold=False, stroke=(0.2, 0.1, 0.02), stroke_w=5)
    text(ctx, "MAA PHALESHU KADAACHANA", 0, -264, 44, c, font=CAPTION_FONT, bold=False, stroke=(0.2, 0.1, 0.02), stroke_w=5)
    text(ctx, "GEETA 2.47", 0, -370, 32, hexc("#FFF2D0"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=4)
    ctx.restore()


# ============================================================ paper worlds
def gurukul(ctx, tq, dusk=0.0):
    """Gurukul under the banyan: huts, the havan kund, a slate on a stand; dusk turns it orange."""
    sky = tuple(mix(hexc(a), hexc(b), dusk) for a, b in zip(("#A8D4F0", "#C8E4F0", "#F0EAC8", "#E8D8A8"),
                                                           ("#3A2A58", "#8A3A4A", "#E07A3A", "#F2B060")))
    pc.paper_sky(ctx, sky, seed=21, top=120, span=900)
    pc.disc(ctx, 840 if dusk < 0.5 else 300, lerp(520, 980, dusk), 64, "#FFF0B0" if dusk < 0.5 else "#FF9A4A")
    pc.torn_layer(ctx, 1080, mix(hexc("#8AB86A"), hexc("#5A4A3A"), dusk), seed=22, amp=14, jag=4, shadow=0.3)
    kutiya_outline(ctx, 140, 1150, 0.8)
    kutiya_outline(ctx, 960, 1140, 0.7, col="#B88A5E")
    banyan(ctx, 560, 1240, 0.85, tq)
    pc.torn_layer(ctx, 1240, mix(hexc("#C8A062"), hexc("#7A5A3A"), dusk), seed=23, amp=10, jag=4, shadow=0.35)
    for k in range(9):                                                    # the dusty yard with a mat line
        circle(ctx, 60 + 120 * k, 1300, 6, hexc("#FFF6E8"), 0.7)
    pc.torn_layer(ctx, 1700, mix(hexc("#A87A48"), hexc("#5A3A20"), dusk), seed=24, amp=10, jag=5, shadow=0.35)


def gaon_kuan(ctx, tq):
    """Village edge in the afternoon: fields, a peepal, huts; the well sits in front (drawn by the scene)."""
    pc.paper_sky(ctx, (hexc("#F2C886"), hexc("#F6D89E"), hexc("#FCE8BC"), hexc("#F8E0A8")), seed=31, top=120, span=880)
    pc.disc(ctx, 220, 520, 70, "#FFE08A")
    pc.torn_layer(ctx, 1000, hexc("#B8C46A"), seed=32, amp=12, jag=4, shadow=0.25)
    for k in range(12):                                                   # field rows
        line(ctx, [(-40 + 100 * k, 1040), (-120 + 110 * k, 1160)], hexc("#8A9A4A"), 4, 0.6)
    kutiya_outline(ctx, 860, 1110, 0.6)
    kutiya_outline(ctx, 1010, 1130, 0.5, col="#B88A5E")
    ctx.save()                                                            # peepal tree
    _shape(ctx, lambda: ctx.rectangle(130, 700, 50, 480), "#6A4428")
    for k in range(14):
        an = k * math.tau / 14
        circle(ctx, 155 + 150 * math.cos(an), 700 + 90 * math.sin(an), 70, mix(hexc("#3E7A3A"), hexc("#7AB850"), (k % 3) / 3))
    ctx.restore()
    pc.torn_layer(ctx, 1160, hexc("#D8B07A"), seed=33, amp=10, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1720, hexc("#B88A58"), seed=34, amp=10, jag=4, shadow=0.35)


def kutir_raat(ctx, tq, day=0.0):
    """Inside his hut at night: mud wall, a window (day and night flicking past), a shelf of pothis."""
    wall = mix(hexc("#3A2418"), hexc("#C8946A"), day)
    ctx.set_source_rgb(*wall)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(23)
    for _ in range(40):
        circle(ctx, r.uniform(-100, W + 100), r.uniform(0, 1500), r.uniform(20, 70), mix(wall, hexc("#120804"), 0.2), 0.25)
    sky = mix(hexc("#0A1030"), hexc("#8AC4F0"), day)
    _shape(ctx, lambda: ctx.rectangle(640, 560, 300, 300), (0.25, 0.15, 0.08))
    ctx.rectangle(660, 580, 260, 260)
    rgba(ctx, sky)
    ctx.fill()
    if day > 0.5:
        pc.disc(ctx, 790, 700, 46, "#FFE08A")
    else:
        pc.disc(ctx, 790, 700, 40, "#F4EED8")
        for k in range(6):
            circle(ctx, 680 + 40 * k, 610 + 30 * (k % 2), 3, (1, 1, 0.9), 0.8)
    for k in range(4):
        line(ctx, [(660 + 65 * (k + 0.5), 580), (660 + 65 * (k + 0.5), 840)], hexc("#3A2410"), 7)
    _shape(ctx, lambda: ctx.rectangle(60, 760, 360, 24), "#6A4428")      # shelf
    for k in range(4):
        pothi(ctx, 160 + 60 * (k % 2), 750 - 26 * k, 0.6)
    pc.torn_layer(ctx, 1300, mix(hexc("#2A180E"), hexc("#9A6A40"), day), seed=71, amp=8, jag=4, shadow=0.4)
    pc.torn_layer(ctx, 1620, mix(hexc("#20120A"), hexc("#86582E"), day), seed=72, amp=10, jag=5, shadow=0.4)


def pathshala(ctx, tq):
    """A big pathshala hall: pillars, a toran, rows of pupils' heads seen from behind, a vyasa-peeth seat."""
    pc.paper_sky(ctx, (hexc("#F6C868"), hexc("#F8D88A"), hexc("#FCE6B0"), hexc("#FFF0C8")), seed=41, top=120, span=800)
    pc.rays(ctx, 540, 760, 22, 1500, "#F3CD72", "#F8DA8A", rot=tq * 0.1, a=0.3)
    for x in (80, 1000):
        _shape(ctx, lambda x=x: ctx.rectangle(x - 46, 560, 92, 1100), "#E8C88A")
        for k in range(4):
            line(ctx, [(x - 30 + 20 * k, 600), (x - 30 + 20 * k, 1640)], hexc("#B89458"), 3, 0.6)
    for k in range(24):
        x = 10 + 46 * k
        yy = 640 + 26 * math.sin(k * 0.55)
        form(ctx, [(x, yy), (x - 14, yy + 30), (x, yy + 60), (x + 14, yy + 30)], hexc("#5AAE4A"), hexc("#1E5A1E"), (x - 14, yy), (x + 14, yy + 60), w=0.8)
    pc.torn_layer(ctx, 1300, hexc("#E8C090"), seed=42, amp=8, jag=3, shadow=0.35)
    _shape(ctx, lambda: (ctx.rectangle(330, 1180, 420, 130)), "#C8743A")   # the seat platform
    for k in range(5):
        circle(ctx, 360 + 90 * k, 1240, 10, hexc("#FFD43A"))
    pc.torn_layer(ctx, 1560, hexc("#C89A62"), seed=43, amp=10, jag=4, shadow=0.35)


def pupils_from_back(ctx, tq, y=1760, n=7, a=1.0):
    """Foreground row of pupils' heads and shoulders seen from behind (shaven heads, shikhas, white cloth)."""
    for k in range(n):
        x = 40 + k * (1000 / (n - 1))
        bob = 6 * math.sin(tq * 3 + k)
        skin = (SHISH0_SKIN, SHISH1_SKIN, VARAD_SKIN)[k % 3]
        ctx.save()
        ctx.translate(x, y + bob)
        ctx.scale(1.35, 1.35)
        form(ctx, [(-110, 200), (-100, 40), (-60, 0), (60, 0), (100, 40), (110, 200)], hexc("#FFF6E0"), hexc("#B8A47C"), (-100, 0), (100, 200), k=0.12, w=1.2)
        circle(ctx, 6, -60, 62, (0.05, 0.02, 0.02), 0.3)
        circle(ctx, 0, -66, 60, skin[1])
        soft(ctx, -16, -84, 30, 20, skin[0], 0.6)
        line(ctx, [(0, -124), (8, -150), (22, -150)], INK, 4)
        ctx.restore()


def golden(ctx, tq, a=1.0):
    pc.paper_sky(ctx, (hexc("#3A1A08"), hexc("#8A4A14"), hexc("#E09A3A"), hexc("#FFE08A")), seed=81, top=100, span=1100)
    pc.rays(ctx, 540, 700, 22, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.35 * a)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: close on the boy at the well, his finger in the deepest groove; the rope saws up and down in it.
    On NISHAAN gold light spills from the groove; on BADAL his wet face turns to resolve."""

    def beats(self, d):
        return {"k": self.cue("KATHOR", d * 0.25), "n": self.cue("NISHAAN", d * 0.50), "b": self.cue("KISMAT", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["k"], "thud"), (b["n"], "shimmer"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        gl = _ease((tq - b["n"]) / 0.6)
        turn = tq >= b["b"]
        sx, sy = pc.shake(tq, b["k"], amp=12)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 620, head_y(0.95) - 20, lerp(1.45, 1.8, _ease(tq / max(d, 1))), k=1.0)
        gaon_kuan(ctx, tq)
        if turn:
            pc.rays(ctx, 680, head_y(0.95), 22, 1400, "#F3CD72", "#F8DA8A", rot=tq * 0.2, a=0.45 * _ease((tq - b["b"]) / 0.6))
        ctx.restore()
        ctx.save()
        ctx.translate(sx, sy)
        for px in (120, 960):                                             # the well's posts, crossbar and pulley
            _shape(ctx, lambda px=px: ctx.rectangle(px - 30, 560, 60, 1000), "#6A4428")
        _shape(ctx, lambda: ctx.rectangle(60, 560, 960, 44), "#7A5030")
        circle(ctx, 400, 610, 60, hexc("#5A3A20"))
        circle(ctx, 400, 610, 48, hexc("#A07040"))
        for k in range(6):
            an = tq * 4 + k * math.pi / 3
            line(ctx, [(400, 610), (400 + 44 * math.cos(an), 610 + 44 * math.sin(an))], hexc("#5A3A20"), 5)
        if gl > 0:
            glow(ctx, 430, 1500, 320, GOLD_A, 0.5 * gl)
        ctx.restore()
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 620, head_y(0.95) - 20, lerp(1.45, 1.8, _ease(tq / max(d, 1))), k=1.0)
        piece(ctx, lambda: varad(ctx, 680, 0.95, tq, mood="firm" if turn else ("shock" if gl > 0.3 else "sad"), flip=True,
                                 joints=((-126, -570), (-110, -464), (176, -560), (300, -440)), tear=0.0 if turn else 0.8), 680, tq, s=0.95, seed=1)
        ctx.restore()
        # foreground: the stone rim with the grooves and the rope sawing in them (screen space, in front of him)
        ctx.save()
        ctx.translate(sx, sy)
        form(ctx, [(-60, 1500), (1140, 1460), (1140, 2000), (-60, 2000)], hexc("#C8BEAE"), hexc("#5A5248"), (0, 1460), (0, 1900), k=0.03, w=2)
        for gx, gw, gd in ((220, 50, 110), (430, 70, 190), (700, 50, 100)):
            ctx.move_to(gx - gw, 1486)
            ctx.curve_to(gx - gw * 0.8, 1486 + gd, gx + gw * 0.8, 1486 + gd, gx + gw, 1486)
            ctx.close_path()
            rgba(ctx, hexc("#2E2820"))
            ctx.fill()
        slide = math.sin(tq * 5) * 60
        rope_tex(ctx, [(400 + slide * 0.2, 660), (420, 1300), (430, 1620), (450, 1990)], w=34, phase=tq * 2.5)
        if gl > 0:
            glow(ctx, 430, 1580, 220, GOLD_A, 0.6 * gl)
        ctx.restore()
        pc.pulse(ctx, (tq - b["k"]) / 0.6, a=0.4)
        pc.label(ctx, 540, 330, ["RASSI", "NE", "PATTHAR", "KAATA"], t - 0.05, red=("PATTHAR",), size=78, seed=1)
        pc.label(ctx, 540, 470, ["KISMAT", "BADLI"], t - b["b"], red=("BADLI",), size=78, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Gurukul(Cued):
    """Wide on the banyan gurukul: the guru, three pupils kneeling with pothis. Varadaraj's pothi slips, he stares at
    it blank; on SAATHI the other two point and laugh, the camera pushes on his face."""

    def beats(self, d):
        return {"s": self.cue("SAALON", d * 0.33), "h": self.cue("SAATHI", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["s"], "whoosh"), (b["h"], "thud"), (b["h"] + 0.3, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fumble = _ease((tq - b["s"]) / 0.6)
        laugh = tq >= b["h"]
        push = _ease((tq - b["h"]) / 0.7)
        sx, sy = pc.shake(tq, b["h"] + 0.3, amp=10)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, 510, push), lerp(1120, head_y(0.8) + 226 * 0.8 + 80, push), lerp(1.0, 1.15, push), k=push)
        gurukul(ctx, tq)
        yagya(ctx, 900, 1430, 0.8, tq)
        piece(ctx, lambda: guru(ctx, 830, 0.88, tq, mood="calm" if not laugh else "sad", down=True, flip=True,
                                joints=TEACH if not laugh else SAD_HAND, kinds=("relaxed", "open")), 830, tq, s=0.88, seed=4)
        piece(ctx, lambda: shishya(ctx, 0, 170, 0.78, tq, mood="joy" if laugh else "calm", joints=POINT if laugh else HOLD,
                                   kinds=("relaxed", "relaxed"),
                                   front=None if laugh else (lambda c: pothi(c, 0, -540, 0.6))), 170, tq, s=0.78, seed=2)
        piece(ctx, lambda: varad(ctx, 560, 0.8, tq, mood="sad" if laugh else ("shock" if fumble > 0.3 else "calm"), down=True,
                                 joints=HOLD, front=lambda c: pothi(c, 0, -540 + 140 * fumble, 0.6, ang=0.9 * fumble, open_=fumble)),
              560, tq, s=0.8, seed=1)
        piece(ctx, lambda: shishya(ctx, 1, 350, 0.78, tq, mood="joy" if laugh else "calm", joints=LAUGH if laugh else HOLD,
                                   kinds=("fist", "relaxed") if laugh else ("relaxed", "relaxed"),
                                   front=None if laugh else (lambda c: pothi(c, 0, -540, 0.6))), 350, tq, s=0.78, seed=3)
        ctx.restore()
        pc.pulse(ctx, (tq - b["h"]) / 0.6, a=0.4)
        if not laugh:
            pc.label(ctx, 540, 330, ["BAALAK", "VARADRAAJ"], t - 0.1, red=("VARADRAAJ",), size=86, seed=3)
            pc.label(ctx, 540, 470, ["1", "SOOTRA", "BHI", "NAHI"], t - b["s"], red=("NAHI",), size=66, bg="#FFF2D0", seed=4)
        else:
            pc.label(ctx, 540, 330, ["JADBUDDHI!"], t - b["h"], red=("JADBUDDHI!",), size=110, seed=5)
        pc.tear_in(ctx, t, col="#3A4A2A")
        pc.grain(ctx)


class Guru(Cued):
    """Close on the guru (dialogue): his hand to his forehead, then palm out - go home. On VARADRAAJ, dusk: the boy
    walks out of the gurukul gate along the path with his bundle, crying, the camera following."""

    def beats(self, d):
        return {"g": self.cue("BETA", d * 0.33), "v": self.cue("VARADRAAJ", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "thud"), (b["g"], "ghanti"), (b["v"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["v"]:
            say = tq >= b["g"]
            ctx.save()
            pc.cam(ctx, 600, head_y(0.95) - 50, lerp(1.6, 1.8, clamp(tq / max(b["v"], 0.5))), k=1.0)
            gurukul(ctx, tq, dusk=0.3)
            piece(ctx, lambda: guru(ctx, 600, 0.95, tq, mood="sad", joints=TEACH if say else SAD_HAND, kinds=("relaxed", "open"),
                                    talk=say), 600, tq, s=0.95, seed=4)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GURU", "NE", "HAAR", "MAANI"], t - 0.1, red=("HAAR",), size=80, seed=6)
            pc.label(ctx, 540, 470, ["GHAR", "LAUT", "JAAO"], t - b["g"], red=("JAAO",), size=74, bg="#FFF2D0", seed=7)
        else:
            u = tq - b["v"]
            walk = clamp(u / max(d - b["v"], 0.8))
            X = lerp(380, 720, walk)
            ctx.save()
            pc.cam(ctx, X, head_y(0.85) + 260, 1.15, k=0.7)
            gurukul(ctx, tq, dusk=1.0)
            for d_ in (-1, 1):                                            # the gurukul gate posts
                _shape(ctx, lambda d_=d_: ctx.rectangle(260 + d_ * 150 - 20, 900, 40, 760), "#6A4428")
            _shape(ctx, lambda: ctx.rectangle(80, 880, 360, 40), "#7A5030")
            ctx.save()
            ctx.translate(0, -abs(math.sin(tq * 6)) * 8)
            piece(ctx, lambda: varad(ctx, X, 0.85, tq, mood="cry", tear=clamp(u / 1.2), flip=True,
                                     joints=((-126, -570), (-60, -700), (126, -570), (110, -464)),
                                     front=lambda c: potli(c, -60, -700, 1.0)), X, tq, s=0.85, seed=1)
            ctx.restore()
            ctx.restore()
            pc.label(ctx, 540, 330, ["GURUKUL", "CHHODA"], u, red=("CHHODA",), size=96, seed=8)
            pc.tear_in(ctx, u, col="#3A2A58")
        pc.tear_in(ctx, t, col="#3A2A58")
        pc.grain(ctx)


class Kuan(Cued):
    """The village well: the old amma pulls up the rope, the young woman walks off with her matka on her head; the boy
    comes in and drinks from cupped hands. On PATTHAR push to the rim's grooves; on AMMA she points and speaks (close)."""

    def beats(self, d):
        return {"p": self.cue("PATTHAR", d * 0.33), "a": self.cue("AMMA", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.6, "ghanti"), (b["p"], "thud"), (b["a"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["p"]) / 0.8)
        talk = tq >= b["a"]
        rope = 0.5 + 0.5 * math.sin(tq * 2)
        sx, sy = pc.shake(tq, b["p"], amp=10)
        ctx.save()
        ctx.translate(sx, sy)
        if not talk:
            pc.cam(ctx, lerp(540, 610, push), lerp(1120, 1420, push), lerp(1.0, 2.7, push), k=push)
        else:
            pc.cam(ctx, 480, head_y(0.92) + 60, 1.45, k=1.0)
        gaon_kuan(ctx, tq)
        kuan(ctx, 600, 1600, 0.9, tq, rope=rope)
        if push < 0.5 or talk:
            piece(ctx, lambda: amma(ctx, 230 if not talk else 330, 0.92, tq, mood="calm" if not talk else "smile",
                                    joints=PULL if not talk else POINT, kinds=("fist", "fist") if not talk else ("relaxed", "relaxed"),
                                    flip=False), 230 if not talk else 330, tq, s=0.92, seed=5)
        if not talk and push < 0.5:
            bx = lerp(880, 1300, clamp(tq / 1.6))
            piece(ctx, lambda: bahu(ctx, bx, 0.88, tq, joints=HEADPOT, flip=False,
                                    front=lambda c: matka(c, -10, -930, 0.75, water=True)), bx, tq, s=0.88, seed=6)
        if not talk and push < 0.5:
            piece(ctx, lambda: varad(ctx, 930, 0.85, tq, mood="shock" if push > 0.5 else "sad", flip=True,
                                     joints=NAMASTE if tq < b["p"] else ((-126, -570), (-110, -464), (170, -560), (250, -470)),
                                     kinds=(None, None) if tq < b["p"] else ("relaxed", "open")),
                  930, tq, s=0.85, seed=1, enter=1.0, side=1)
        ctx.restore()
        pc.pulse(ctx, (tq - b["p"]) / 0.6, col=(0.2, 0.2, 0.25), a=0.4)
        if talk:
            pc.label(ctx, 540, 330, ["RASSI", "KE", "NISHAAN"], t - b["a"], red=("NISHAAN",), size=92, seed=11)
        elif tq >= b["p"]:
            pc.label(ctx, 540, 330, ["GEHRE", "GADDHE"], t - b["p"], red=("GADDHE",), size=100, seed=10)
        else:
            pc.label(ctx, 540, 330, ["PYAAS", "LAGI"], t - 0.1, red=("PYAAS",), size=100, seed=9)
            pc.label(ctx, 540, 470, ["GAON", "KA", "KUAN"], t - 0.6, size=70, bg="#FFF2D0", seed=12)
        pc.tear_in(ctx, t, col="#5A3A20")
        pc.grain(ctx)


class Sach(Cued):
    """Extreme close: the soft rope sliding down and up in the deepest groove (stop-motion). On TO: his face, close -
    he wipes the tears with the back of his hand and looks up, resolve (sigma beat), gold breaking behind."""

    def beats(self, d):
        return {"k": self.cue("KAAT", d * 0.33), "t": self.cue("TO ROZ", d * 0.60)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "thud"), (b["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["t"]:
            z = _ease((tq - b["k"]) / 0.8)
            ctx.save()
            pc.cam(ctx, 560, 1150, lerp(1.0, 1.25, z), k=1.0)
            rim_close(ctx, tq, slide=tq * 3.0, glow_a=z)
            ctx.restore()
            pc.bits(ctx, tq, n=12, seed=5, cols=("#C8BEAE", "#8A8274"), fall=60, drift=10, size=(3, 6), y0=1200, y1=1900, a=0.8)
            pc.label(ctx, 540, 330, ["NARAM", "RASSI"], t - 0.1, red=("NARAM",), size=100, seed=13)
            pc.label(ctx, 540, 470, ["KATHOR", "PATTHAR"], t - b["k"], red=("PATTHAR",), size=78, bg="#FFF2D0", seed=14)
        else:
            u = tq - b["t"]
            firm = u > 0.8
            sx, sy = pc.shake(tq, b["t"], amp=14)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, head_y(0.95) - 50, lerp(1.95, 1.75, clamp(u / 2)), k=1.0)
            golden(ctx, tq, a=clamp(u / 0.8))
            glow(ctx, 540, head_y(0.95), 300, GOLD_A, 0.4 * clamp(u / 0.8))
            piece(ctx, lambda: varad(ctx, 540, 0.95, tq, mood="firm" if firm else "cry", joints=WIPE if not firm else None,
                                     tear=0.6 if not firm else 0.0), 540, tq, s=0.95, seed=1)
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.8, 0.3), a=0.45)
            pc.label(ctx, 540, 330, ["TO", "MAIN", "KYUN", "NAHI?"], u, red=("NAHI?",), size=86, seed=15)
            pc.tear_in(ctx, u, col="#3A1A08")
        pc.tear_in(ctx, t, col="#2A2820")
        pc.grain(ctx)


class Shlok(Cued):
    """Gold: the verse glows on the page, Shri Krishna rises in rays behind it. On TUMHAARA a pair of hands works the
    rope at the bottom (karm) while the golden mango drifts up and away out of reach (phal)."""

    def beats(self, d):
        return {"v": self.cue("KARMANYEVAADHIKAARASTE", d * 0.25), "k": self.cue("TUMHAARA", d * 0.50), "p": self.cue("PHAL PAR", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["v"], "shimmer"), (b["k"], "whoosh"), (b["p"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["v"]) / 0.6)
        rise = _ease(tq / 1.0)
        work = _ease((tq - b["k"]) / 0.6)
        away = _ease((tq - b["p"]) / 1.4)
        ctx.save()
        pc.cam(ctx, 540, 860, lerp(1.08, 1.0, work), k=1.0)
        golden(ctx, tq, a=0.5 + 0.5 * g)
        KF = FG - 20
        glow(ctx, 540, head_y(0.95, KF) + 60, 420, GOLD_A, 0.45 * rise)
        piece(ctx, lambda: m.krishna(ctx, 540, KF, 0.95, tq, pose="bless", halo=rise), 540, tq, s=0.95, wide=1.5, seed=3, a=rise, feet=KF)
        gita_page(ctx, 540, lerp(1500, 1330, work), lerp(1.15, 0.9, work), tq, gold=g)
        if work > 0:
            ctx.save()                                                    # karm: the hands pulling the rope, over and over
            ctx.translate(0, (1 - work) * 400)
            yy = 1700 + 30 * math.sin(tq * 6)
            rope_tex(ctx, [(180, 2000), (230, 1700), (300, 1500), (360, 1300)], w=20, phase=tq * 3)
            for k, (hx, hy) in enumerate(((236, yy), (300, yy - 170))):
                m.arm(ctx, (hx - 220, hy + 330), (hx - 120, hy + 160), (hx, hy), VARAD_SKIN, r=(46, 40, 28), kind="fist", side=1, hs=2.4,
                      bangle=False, armlet=False)
            ctx.restore()
            fx = lerp(820, 900, away)
            fy = lerp(1720, 1150, away)
            pc.piece(ctx, lambda: phal(ctx, fx, fy, 1.3), 0, 0, tq, seed=8)
        ctx.restore()
        pc.bits(ctx, tq, n=24, seed=9, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-60, drift=30, size=(4, 9), a=g)
        pc.label(ctx, 540, 330, ["GEETA", "2.47"], t - 0.15, red=("2.47",), size=100, seed=16)
        if tq < b["p"]:
            pc.label(ctx, 540, 470, ["HAQ", "KARM", "PAR"], t - b["k"], red=("KARM",), size=74, bg="#FFF2D0", seed=17)
        else:
            pc.label(ctx, 540, 470, ["PHAL", "PAR", "NAHI"], t - b["p"], red=("NAHI",), size=74, bg="#FFF2D0", seed=18)
        pc.tear_in(ctx, t, col="#3A1A08")
        pc.grain(ctx)


class Abhyas(Cued):
    """Night in his hut: he kneels writing on palm leaves by the diya; the window flicks day-night-day, the stack of
    finished pothis beside him grows. On NA PHAL the door opens: the guru looks in, astonished."""

    def beats(self, d):
        return {"r": self.cue("DIN-RAAT", d * 0.33), "n": self.cue("NA PHAL", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["r"], "shimmer"), (b["r"] + 0.6, "shimmer"), (b["n"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        cyc = max(0.0, tq - b["r"])
        day = (0.5 + 0.5 * math.sin(cyc * 6 - math.pi / 2)) if tq >= b["r"] else 0.0
        stack = int(clamp(cyc / 3.0) * 7) + 1
        guru_in = _ease((tq - b["n"]) / 0.6)
        ctx.save()
        pc.cam(ctx, lerp(520, 580, guru_in), head_y(0.85) + 226 * 0.85 + 80, lerp(1.35, 1.12, guru_in), k=1.0)
        kutir_raat(ctx, tq, day=day)
        if guru_in > 0:                                                   # the doorway at the right with the guru
            _shape(ctx, lambda: (ctx.move_to(770, 1640), ctx.line_to(770, 900), ctx.curve_to(770, 800, 990, 800, 990, 900),
                                 ctx.line_to(990, 1640), ctx.close_path()), mix(hexc("#3A2010"), hexc("#FFE6A0"), guru_in))
        glow(ctx, 470, 1500, 260, hexc("#FFB347"), 0.5 * (1 - day))
        p.diya(ctx, 470, 1560, 0.9, tq, lit=1.0, halo=0.5 * (1 - day))
        for k in range(stack):                                            # finished pothis piling up
            pothi(ctx, 160 + 10 * (k % 2), 1620 - 40 * k, 0.75, ang=0.03 * (k % 3 - 1))
        piece(ctx, lambda: varad(ctx, 640, 0.85, tq, mood="firm", down=True, flip=True,
                                 joints=((-126, -570), (-110, -464), (150 + 14 * math.sin(tq * 9), -560), (230 + 20 * math.sin(tq * 9), -470)),
                                 kinds=("relaxed", "fist")), 640, tq, s=0.85, seed=1)
        pothi(ctx, 460 + 0, 1440, 0.75, open_=0.6)
        if guru_in > 0:
            piece(ctx, lambda: guru(ctx, 880, 0.88, tq, mood="shock" if tq < b["n"] + 1.2 else "bhav", flip=True, joints=SAD_HAND,
                                    kinds=("relaxed", "open")), 880, tq, s=0.88, seed=4, enter=b["n"], side=1)
        ctx.restore()
        pc.bits(ctx, tq, n=10, seed=17, cols=("#FFD27A", "#FF9A3A"), fall=-50, drift=20, size=(3, 6), y0=1000, y1=1700, a=0.7 * (1 - day))
        if tq < b["n"]:
            pc.label(ctx, 540, 330, ["DIN-RAAT", "ABHYAAS"], t - 0.1, red=("ABHYAAS",), size=90, seed=19)
            pc.label(ctx, 540, 470, ["BINA", "GINE"], t - b["r"], red=("GINE",), size=78, bg="#FFF2D0", seed=20)
        else:
            pc.label(ctx, 540, 330, ["NA", "JALDI,", "NA", "DAR"], t - b["n"], red=("DAR",), size=84, seed=21)
        pc.tear_in(ctx, t, col="#0A1030")
        pc.grain(ctx)


class Acharya(Cued):
    """The reveal: the pathshala hall, the grown Acharya Varadaraj teaching from his LAGHU SIDDHANT KAUMUDI, the old
    guru blessing him, pupils' heads in front. On PHAL: the rope in gold again (the takeaway). On AAP: close on the
    acharya smiling - the question, the tease; a hard cut to frame 0 so the Short loops."""

    def beats(self, d):
        return {"l": self.cue("LAGHU", d * 0.22), "f": self.cue("PHAL", d * 0.45), "q": self.cue("AAP ROZ", d * 0.62),
                "k": self.cue("KAL", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["l"], "shimmer"), (b["f"], "whoosh"), (b["q"], "ghanti"), (b["k"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["f"]:
            u = clamp(tq / max(b["f"], 0.5))
            book = _ease((tq - b["l"]) / 0.6)
            ctx.save()
            pc.cam(ctx, lerp(540, 520, book), lerp(1120, head_y(0.95) + 200, book), lerp(1.0, 1.18, book), k=book)
            pathshala(ctx, tq)
            piece(ctx, lambda: guru(ctx, 770, 0.86, tq, mood="bhav", flip=True, joints=BLESS, kinds=("relaxed", "open")), 770, tq, s=0.86, seed=4)
            piece(ctx, lambda: acharya(ctx, 470, 0.95, tq, mood="calm", down=True, joints=TEACH, kinds=("relaxed", "open")), 470, tq, s=0.95, seed=1)
            ctx.save()                                                    # his book on its rehal
            ctx.translate(470 - 190, 1520)
            form(ctx, [(-120, 0), (120, 0), (130, -150), (-130, -150)], hexc("#B8142E"), hexc("#4A0410"), (-120, -150), (120, 0), k=0.05, w=1.4)
            rrect(ctx, -110, -140, 220, 130, 8)
            stroke(ctx, GOLD, 4)
            text(ctx, "LAGHU", 0, -108, 30, GOLD_L, font=CAPTION_FONT, bold=False)
            text(ctx, "SIDDHANT", 0, -74, 30, GOLD_L, font=CAPTION_FONT, bold=False)
            text(ctx, "KAUMUDI", 0, -40, 30, GOLD_L, font=CAPTION_FONT, bold=False)
            ctx.restore()
            glow(ctx, 280, 1450, 200, GOLD_A, 0.35 * book)
            pupils_from_back(ctx, tq, y=1800, n=5)
            ctx.restore()
            pc.bits(ctx, tq, n=20, seed=21, cols=("#FFD86A", "#FF9A3A", "#FFF2D0"), fall=120, drift=40, a=0.8)
            pc.label(ctx, 540, 330, ["AACHAARYA", "VARADRAAJ"], t - 0.1, red=("VARADRAAJ",), size=80, seed=22)
            pc.label(ctx, 540, 470, ["AAJ", "BHI", "PADHAAI"], t - b["l"], size=70, bg="#FFF2D0", seed=23)
        elif tq < b["q"]:
            u = tq - b["f"]
            ctx.save()
            pc.cam(ctx, 560, 1150, lerp(1.0, 1.15, clamp(u / 2)), k=1.0)
            rim_close(ctx, tq, slide=tq * 3.0, glow_a=1.0)
            ctx.restore()
            pc.label(ctx, 540, 330, ["PHAL", "DER", "SE"], u, red=("DER",), size=100, seed=24)
            pc.label(ctx, 540, 470, ["RASSI", "CHALTI", "RAHE"], u - 0.4, red=("CHALTI",), size=74, bg="#FFF2D0", seed=25)
            pc.tear_in(ctx, u, col="#2A2820")
        else:
            u = tq - b["q"]
            ctx.save()
            pc.cam(ctx, 540, head_y(0.95) - 40, lerp(1.6, 1.75, clamp(u / 3)), k=1.0)
            pathshala(ctx, tq)
            glow(ctx, 540, head_y(0.95), 280, GOLD_A, 0.4)
            piece(ctx, lambda: acharya(ctx, 540, 0.95, tq, mood="smile", joints=BLESS, kinds=("relaxed", "open")), 540, tq, s=0.95, seed=1)
            ctx.restore()
            pc.bits(ctx, tq, n=20, seed=23, cols=("#FFD86A", "#FFF2D0"), fall=100, drift=40, a=0.8)
            if tq < b["k"]:
                pc.label(ctx, 540, 330, ["AAPKA", "ROZ", "KA", "ABHYAAS?"], u, red=("ABHYAAS?",), size=76, seed=26)
            else:
                pc.label(ctx, 540, 330, ["KAL:", "MAN", "KO", "KAABU"], t - b["k"], red=("KAABU",), size=84, seed=27)
                pc.label(ctx, 540, 470, ["GEETA", "NIYAM", "27"], t - b["k"] - 0.2, red=("27",), size=66, bg="#FFF2D0", seed=28)
            pc.tear_in(ctx, u, col="#8A4A14")
        pc.tear_in(ctx, t, col="#8A4A14")
        pc.grain(ctx)
        if t > d - 0.10:                                                  # hard cut to frame 0: the Short loops
            Hook().draw(ctx, 0.0, d)


SCENES = [Hook, Gurukul, Guru, Kuan, Sach, Shlok, Abhyas, Acharya]
SCENE_CLASSES = {"hook": Hook, "gurukul": Gurukul, "guru": Guru, "kuan": Kuan, "sach": Sach, "shlok": Shlok, "abhyas": Abhyas,
                 "acharya": Acharya}

UPLOAD = {
    "titles": [
        "Mehnat Ka Phal Kab Milta Hai? Varadraj Ki Katha #shorts",
        "Rassi Ne Patthar Kaata, Baalak Aachaarya Bana #shorts",
        "Jadbuddhi Baalak Se Aachaarya | Geeta Niyam 26 #shorts",
    ],
    "thumb_text": "RASSI VS PATTHAR",
    "queries": ["mehnat ka phal kab milta hai", "varadraj ki katha", "geeta 2.47"],
    "description": (
        "Mehnat ka phal kab milta hai? Varadraj ki katha aur Geeta 2.47 — Geeta Niyam 26 (28 Din, 28 Geeta Niyam).\n\n"
        "Gurukul mein baalak Varadraj saalon padhkar bhi ek sootra yaad na rakh paata. Guruji ne bhi kaha, beta ghar laut "
        "jaao. Raste mein ek kuen ki patthar ki munder par gehre gaddhe dekhe — naram rassi ke nishaan. Usne socha, jab "
        "rassi roz aate-jaate patthar kaat sakti hai, to roz ka abhyaas meri buddhi kyon nahi? Wahi baalak Sanskrit "
        "vyaakaran ka aachaarya bana; uski Laghu Siddhaant Kaumudi aaj bhi padhaai jaati hai. Geeta 2.47: karmanye "
        "vaadhikaaraste, maa phaleshu kadaachana — haq bas karm par hai, phal par nahi.\n\n"
        "Kal ka Geeta Niyam: Man ko kaabu kaise karein.\n\n"
        "Srot: Shrimad Bhagavad Gita 2.47. Varadraj (Bhattoji Dikshit ke shishya, Laghu Siddhaant Kaumudi ke rachayita) "
        "ki kuen wali katha parampara se chali aa rahi lok-katha hai. Vrind ka doha: karat karat abhyaas ke jadmati hot "
        "sujaan.\n\n"
        "Aap roz kaun sa abhyaas kar rahe hain? Comment mein likhiye."
    ),
    "tags": ["geeta niyam 26", "mehnat ka phal", "varadraj ki kahani", "karat karat abhyas", "bhagavad gita 2.47",
             "karmanye vadhikaraste", "divya rahasya", "geeta updesh"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#JaiShriKrishna"],
    "pinned_comment": "Naram rassi ne roz chalkar patthar kaat diya. Aap roz kaun sa abhyaas kar rahe hain? 🙏",
}


def thumbnail(ctx):
    s = 0.95
    ctx.save()
    pc.cam(ctx, 560, head_y(s) + 10, 3.1, k=1.0, ay=900)
    golden(ctx, 0.5)
    glow(ctx, 560, head_y(s), 320, GOLD_A, 0.5)
    piece(ctx, lambda: varad(ctx, 560, s, 0.5, mood="bhav", joints=None), 560, 0.0, s=s, seed=1)
    ctx.restore()
    rope_tex(ctx, [(140, 560), (170, 1100), (210, 1500), (260, 1920)], w=60, phase=0.3)    # the rope down the left side
    form(ctx, [(-40, 1560), (1120, 1520), (1120, 1960), (-40, 1960)], hexc("#C8BEAE"), hexc("#5A5248"), (0, 1520), (0, 1900), k=0.03, w=2)
    ctx.move_to(150, 1546)
    ctx.curve_to(170, 1700, 280, 1700, 300, 1540)
    ctx.close_path()
    rgba(ctx, hexc("#2E2820"))
    ctx.fill()
    rope_tex(ctx, [(200, 1300), (225, 1640), (250, 1960)], w=60, phase=0.3)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.75)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("RASSI VS", 200, 150, (1.0, 1.0, 1.0), 16)
    big("PATTHAR!", 360, 160, hexc("#FF5A50"), 20)
    text(ctx, "GEETA NIYAM - DAY 26", 540, 1800, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
