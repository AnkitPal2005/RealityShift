"""Kumbhakarna: Chhah Mahine Ki Neend, Jo Usne Khud Maangi (~57 s, 9 scenes). PAPER CUT-OUT, sigma story.

Same standard as angad_pair.py / eklavya_drona.py: paper cut-out pieces, big murti-standard characters with their own
heads (Ravan, Shri Ram and Lakshman are the channel's existing rigs from angad_pair / hanuman_sindoor), camera on
every shot, no bottom subtitles, FULL_BLEED. Facts: Valmiki Ramayan Uttara Kand 10 (the boon) and Yuddha Kand 60-67
(the six-month rule, the waking, the battle); Ramcharitmanas Lanka Kand (Kumbhakarna's counsel, his tej entering Ram).

  1. hook    - Frame 1: the giant asleep on his stone bed in the Lanka palace, snores blowing the attendants' hair;
               close on the sleeping face: KHUD MAANGI
  2. tap     - Gokarna: the three brothers in tapasya while the sun crosses the sky; Kumbhakarna between four fires
               under the summer sun; then winter, snow falling, standing in the river to his waist
  3. bhay    - Brahmalok: Brahma descends on his lotus; Indra rushes in trembling and pleads; the giant's open mouth
  4. jihwa   - Saraswati appears with her veena; she turns into light and flies into his mouth; his close-up asks for
               sleep; Brahma's palm: TATHASTU, rays burst
  5. neend   - His shocked face (too late); Ravan kneels and pleads before Brahma; six moons and one sun on paper
  6. jago    - War: Ravan orders him woken; drummers, a conch and an elephant on his chest; he rises, eyes open
  7. salah   - The sharpest back-and-forth in Ravan's sabha: Kumbhakarna's rebuke, his close-up "RAM KO BHAJO",
               Ravan's angry close-up "UPDESH MAT DO"
  8. yuddh   - His sad close-up (he knows); he marches with his mace, vanars flee; Shri Ram's arrow; he falls and his
               light flows into Shri Ram
  9. dharm   - Dawn: Shri Ram, Lakshman and Vibhishan (who chose dharma); takeaway + the one question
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

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.hanuman_sindoor import RAM_ROBE
from kathas.angad_pair import lakshman, lanka_sabha, ravan, yoddha, _moustache, _tripundra
from kathas.eklavya_drona import _paper, arrow_at, bow_local, jl

# ============================================================ settings
TOPIC = "KUMBHAKARNA 6 MAHINE NEEND KA RAAZ RAMAYAN"
OUTPUTS = {"edge": "kumbhakarna_neend_short.mp4", "files": "kumbhakarna_neend_short.mp4"}
MUSIC_STYLE = "pulse"
MUSIC_BPM = 128
MUSIC_SEED = 4601
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Valmiki Ramayan, Uttara Kand, Sarga 10: Ravan, Kumbhakarna and Vibhishan perform tapasya (Kumbhakarna amid fires "
    "in summer and in water in winter); the devas fear his boon; Brahma calls on Saraswati, who enters his speech, and "
    "he asks to sleep for many years.",
    "Valmiki Ramayan, Yuddha Kand, Sarga 60-61: on Ravan's plea Brahma fixes that he will sleep six months and wake "
    "for one day; he is woken early with drums, conches and elephants walked over him. Sarga 63: he reproaches Ravan, "
    "who answers that this is no time for advice. Sarga 67: Shri Ram slays him with his arrows.",
    "Ramcharitmanas, Lanka Kand (Doha 62-71): Kumbhakarna tells Ravan 'jagadamba hari aani ab sath chahat kalyan' and "
    "'bhajahu Ram hoihi kalyana'; at his death 'taasu tej prabhu badan samaana'.",
    "Note: the popular 'Indrasan ki jagah Nidrasan' wordplay is not in Valmiki's text and is not used here.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "The giant asleep on his stone bed, snores blowing the attendants; close on his face",
     "vo": [("punch", [("लंका का सबसे बड़ा योद्धा...", "LANKA KA SABSE BADA YODDHA..."),
                       ("छह महीने सोता था, बस एक दिन जागता था।", "CHHAH MAHINE SOTA THA, BAS EK DIN JAAGTA THA."),
                       ("और यह नींद, उसने खुद मांगी थी!", "AUR YEH NEEND, USNE KHUD MAANGI THI!")], 0.10)]},
    {"key": "tap", "text": "", "visual": "Gokarna: three brothers in tapasya; between four fires; then standing in the winter river",
     "vo": [("tell", [("रावण, कुंभकर्ण और विभीषण ने, हजारों वर्ष तप किया।", "RAVAN, KUMBHAKARNA AUR VIBHISHAN NE, HAZAARON VARSH TAP KIYA."),
                      ("कुंभकर्ण गर्मी में अग्नि के बीच खड़ा रहा,", "KUMBHAKARNA GARMI MEIN AGNI KE BEECH KHADA RAHA,"),
                      ("सर्दी में जल के भीतर।", "SARDI MEIN JAL KE BHEETAR.")], 0.08)]},
    {"key": "bhay", "text": "", "visual": "Brahma descends on his lotus; Indra trembles and pleads",
     "vo": [("build", [("ब्रह्मा वर देने आए, तो देवता कांपे—", "BRAHMA VAR DENE AAYE, TO DEVTA KAANPE—"),
                       ("प्रभु, इसे वर मिला, तो यह तीनों लोक खा जाएगा!", "PRABHU, ISE VAR MILA, TO YAH TEENON LOK KHA JAAYEGA!")], 0.08)]},
    {"key": "jihwa", "text": "", "visual": "Saraswati becomes light and enters his mouth; he asks for sleep; Brahma: tathastu",
     "vo": [("low", [("ब्रह्मा ने सरस्वती को याद किया।", "BRAHMA NE SARASWATI KO YAAD KIYA."),
                     ("वे कुंभकर्ण की जीभ पर जा बैठीं।", "VE KUMBHAKARNA KI JEEBH PAR JA BAITHEEN.")], 0.08),
            ("punch", [("मुंह से निकला— मुझे बरसों की नींद दीजिए!", "MUNH SE NIKLA— MUJHE BARSON KI NEEND DIJIYE!"),
                       ("तथास्तु!", "TATHASTU!")], 0.10)]},
    {"key": "neend", "text": "", "visual": "His shocked face; Ravan pleads before Brahma; six moons and one sun",
     "vo": [("low", [("होश आया, पर देर हो चुकी थी।", "HOSH AAYA, PAR DER HO CHUKI THI."),
                     ("रावण की विनती पर तय हुआ—", "RAVAN KI VINATI PAR TAY HUA—"),
                     ("छह महीने नींद, फिर एक दिन जागना।", "CHHAH MAHINE NEEND, PHIR EK DIN JAAGNA.")], 0.08)]},
    {"key": "jago", "text": "", "visual": "Ravan orders him woken; drums, conch, an elephant on his chest; he rises",
     "vo": [("fast", [("युद्ध में रावण हारने लगा, तो उसे जगाया।", "YUDDH MEIN RAVAN HAARNE LAGA, TO USE JAGAAYA."),
                      ("नगाड़े बजे, शंख फूंके, उस पर हाथी चलाए गए...", "NAGAADE BAJE, SHANKH PHOONKE, US PAR HAATHI CHALAAYE GAYE..."),
                      ("तब आंख खुली।", "TAB AANKH KHULI.")], 0.08)]},
    {"key": "salah", "text": "", "visual": "Sabha: Kumbhakarna rebukes Ravan; RAM KO BHAJO; Ravan: UPDESH MAT DO",
     "vo": [("punch", [("कुंभकर्ण गरजा— जगदंबा को हर लाए, और कल्याण चाहते हो?", "KUMBHAKARNA GARJA— JAGDAMBA KO HAR LAAYE, AUR KALYAAN CHAHTE HO?"),
                       ("अब भी राम को भजो!", "AB BHI RAM KO BHAJO!"),
                       ("रावण भड़का— उपदेश मत दो, युद्ध करो!", "RAVAN BHADKA— UPDESH MAT DO, YUDDH KARO!")], 0.10)]},
    {"key": "yuddh", "text": "", "visual": "He knows; marches for his brother; Shri Ram's arrow; his light flows into Shri Ram",
     "vo": [("low", [("कुंभकर्ण जानता था, भाई गलत है।", "KUMBHAKARNA JAANTA THA, BHAI GALAT HAI."),
                     ("फिर भी भाई के लिए लड़ा।", "PHIR BHI BHAI KE LIYE LADA.")], 0.08),
            ("punch", [("श्री राम के बाण से, उसका तेज प्रभु में समा गया।", "SHRI RAM KE BAAN SE, USKA TEJ PRABHU MEIN SAMA GAYA.")], 0.08)]},
    {"key": "dharm", "text": "", "visual": "Dawn: Shri Ram, Lakshman and Vibhishan; the takeaway and the question",
     "vo": [("warm", [("भाई का साथ बड़ा है, पर धर्म उससे बड़ा।", "BHAI KA SAATH BADA HAI, PAR DHARM USSE BADA.")], 0.08),
            ("ask", [("आप होते, तो किसे चुनते— भाई या धर्म?", "AAP HOTE, TO KISE CHUNTE— BHAI YA DHARM?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"KUMBHAKARNA": hexc("#FF8A80"), "RAVAN": hexc("#FF8A80"), "BRAHMA": GOLD_A, "SARASWATI": hexc("#82C4FF"),
                 "TATHASTU!": GOLD_A, "NEEND": hexc("#82C4FF"), "RAM": GOLD_A, "DHARM": GOLD_A, "JAGDAMBA": GOLD_A})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


SLEEP_T = 0.98 / 0.31                 # a face clock at which parivar.face draws the eyes shut


# ============================================================ cast
KU_SKIN = (hexc("#A8705A"), hexc("#74402C"), hexc("#341A10"))
KU_ROBE = (hexc("#8A3A4A"), hexc("#561626"), hexc("#22060C"))
VI_SKIN = (hexc("#DEA87C"), hexc("#AC7048"), hexc("#563216"))
VI_ROBE = (hexc("#FFE08A"), hexc("#D8A030"), hexc("#6A4A08"))
BR_SKIN = (hexc("#F4C49A"), hexc("#D08A5C"), hexc("#7A4424"))
BR_ROBE = (hexc("#F28A5A"), hexc("#B83A1E"), hexc("#4E1206"))
IN_SKIN = (hexc("#F6D2AA"), hexc("#D29A6A"), hexc("#7C4C28"))
IN_ROBE = (hexc("#9AD0F4"), hexc("#3A82C8"), hexc("#12345E"))
SA_SKIN = (hexc("#FAD8B8"), hexc("#E0A880"), hexc("#8A5636"))
SA_SARI = (hexc("#FFFFFF"), hexc("#E8E4F0"), hexc("#9A94B0"))
SA_BLOUSE = (hexc("#F6D06A"), hexc("#C89020"), hexc("#5A3A06"))


def head_kumbhakarna(ctx, t):
    """Kumbhakarna: wild black curls, a thick curly beard, upturned moustache, two short tusks, dark-iron crown."""
    hi, lo = hexc("#2A1A1A"), hexc("#080404")
    for k in range(9):                                       # curls round the head
        an = math.pi * (0.95 + 1.1 * k / 8)
        circle(ctx, 58 * math.cos(an), -10 + 62 * math.sin(an), 20, lo)
        circle(ctx, 58 * math.cos(an) - 3, -13 + 62 * math.sin(an), 15, hi)
    form(ctx, [(-44, 4), (-46, 40), (-34, 80), (-14, 104), (0, 110), (14, 104), (34, 80), (46, 40), (44, 4), (30, 30), (14, 44),
               (0, 46), (-14, 44), (-30, 30)], hi, lo, (-40, 10), (40, 100), k=0.14, w=1.1)
    for k in range(-3, 4):
        circle(ctx, k * 11, 70 + abs(k) * 4, 7, mix(hi, (0.3, 0.2, 0.2), 0.4), 0.8)
    form(ctx, [(-12, 30), (0, 28), (12, 30), (8, 36), (-8, 36)], hexc("#8A3A2E"), hexc("#4A1A12"), (0, 28), (0, 36), w=0.6)
    for d in (-1, 1):                                        # tusks
        form(ctx, [(d * 10, 34), (d * 16, 34), (d * 15, 16), (d * 12, 12)], hexc("#FFFBEA"), hexc("#C8C0A0"), (0, 12), (0, 34), w=0.8)
    _moustache(ctx, big=1.35)
    form(ctx, [(-50, -20), (-52, -46), (-30, -64), (0, -70), (30, -64), (52, -46), (50, -20), (34, -36), (0, -40), (-34, -36)], hi, lo,
         (-40, -64), (40, -20), w=0.8)
    for k in range(3):
        line(ctx, [(-20, -44 + 6 * k), (20, -44 + 6 * k)], hexc("#E8E0D0"), 2.6, 0.9)
    m.band(ctx, 0, -54, math.pi / 2, 54, 18)
    for k in (-2, -1, 0, 1, 2):                               # dark-iron spikes on the crown
        x = k * 20
        form(ctx, [(x - 10, -60), (x, -60 - (64 - abs(k) * 14)), (x + 10, -60)], hexc("#6A6A7A"), hexc("#1A1A24"), (x, -120), (x, -60), w=1.2)
        gem(ctx, x, -66, 4, hexc("#C81E2A"))


def head_vibhishan(ctx, t):
    """Vibhishan: neat dark beard, Vaishnav tilak, a calm mukut with a green stone."""
    m.dark_beard(ctx)
    m.fringe(ctx, hexc("#2E2226"), hexc("#0E0A0C"))
    for d in (-1, 1):
        line(ctx, [(d * 8, -18), (d * 11, -46)], hexc("#FFF6E8"), 3.2)
    line(ctx, [(0, -22), (0, -44)], hexc("#D81E24"), 3)
    for d in (-1, 1):
        circle(ctx, d * 50, 26, 5, GOLD_L)
    mukut(ctx, h=104, stone="#2E9E5A")


def head_brahma(ctx, t):
    """Brahma: long white beard open round the mouth, white locks, a golden lotus-crown."""
    w1, w2 = hexc("#FFFFFF"), hexc("#A8B0C2")
    for d in (-1, 1):
        form(ctx, [(d * 40, -34), (d * 56, -20), (d * 60, 20), (d * 54, 70), (d * 42, 60), (d * 42, 10)], w1, w2, (-60, -30), (60, 70), w=1.0)
    form(ctx, [(-40, 12), (-38, 50), (-22, 96), (0, 130), (22, 96), (38, 50), (40, 12), (26, 34), (12, 32), (0, 33), (-12, 32), (-26, 34)],
         w1, w2, (-40, 20), (40, 130), k=0.14, w=1.1)
    form(ctx, [(-11, 22), (-4, 20), (0, 21), (4, 20), (11, 22), (7, 27), (0, 28), (-7, 27)], hexc("#C46A56"), hexc("#883C2E"), (-11, 20), (11, 28), w=0.7)
    for d in (-1, 1):
        form(ctx, [(0, 15), (d * 12, 11), (d * 28, 19), (d * 32, 30), (d * 22, 24), (d * 10, 19), (0, 18)], w1, w2, (0, 10), (0, 30), w=0.7)
    line(ctx, [(0, -40), (0, -18)], hexc("#E87A2A"), 5)
    m.fringe(ctx, w1, w2)
    mukut(ctx, h=130, stone="#E8A0C0")
    for d in (-1, 1):                                        # lotus petals on the crown band
        form(ctx, [(d * 20, -50), (d * 40, -80), (d * 46, -56)], hexc("#F8C0D8"), hexc("#C8508A"), (0, -80), (0, -50), w=0.8)


def head_indra(ctx, t):
    """Indra: dark curls, the tallest jewelled crown with an emerald, big gold kundal."""
    for d in (-1, 1):
        form(ctx, [(d * 34, -30), (d * 54, -10), (d * 56, 30), (d * 44, 40), (d * 40, 0)], hexc("#2A1A16"), hexc("#0C0604"), (-56, -30), (56, 40), w=1.0)
        ctx.new_sub_path()
        ctx.arc(d * 52, 38, 11, 0, math.tau)
        stroke(ctx, GOLD_L, 5)
    m.fringe(ctx, hexc("#2A1A16"), hexc("#0C0604"))
    mukut(ctx, h=150, stone="#1E9E5A")


def head_saraswati(ctx, t):
    """Saraswati: parted black hair, white jasmine, a small pearl crown."""
    hi, lo = hexc("#2E2230"), hexc("#0E0A10")
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -44), (d * 52, -4), (d * 46, 18), (d * 42, -12), (d * 32, -35), (d * 12, -47), (0, -51)],
             hi, lo, (-40, -60), (44, 0), k=0.15, w=0.9)
        circle(ctx, d * 48, 22, 4, hexc("#FFFFFF"))
    circle(ctx, 0, -22, 4.6, hexc("#E02834"))
    for k in range(9):
        an = math.pi * (0.16 + 0.085 * k)
        circle(ctx, 50 * math.cos(an), -10 - 62 * math.sin(an), 4.4, hexc("#FFFEF4"))
    form(ctx, [(-26, -58), (-14, -86), (0, -96), (14, -86), (26, -58)], hexc("#FFFFFF"), hexc("#B8B4C8"), (0, -96), (0, -58), w=1.0)
    gem(ctx, 0, -76, 6, hexc("#7AB8F0"))


p.CAST.update({
    "kumbha": (KU_SKIN, p.SARI, p.BLOUSE),
    "vibhishan": (VI_SKIN, p.SARI, p.BLOUSE),
    "brahma": (BR_SKIN, p.SARI, p.BLOUSE),
    "brahma_side": (BR_SKIN, p.SARI, p.BLOUSE),
    "indra_kn": (IN_SKIN, p.SARI, p.BLOUSE),
    "saraswati": (SA_SKIN, SA_SARI, SA_BLOUSE),
})
p.WOMEN.add("saraswati")
p.HEADS.update({"kumbha": head_kumbhakarna, "vibhishan": head_vibhishan, "brahma": head_brahma, "brahma_side": head_brahma,
                "indra_kn": head_indra, "saraswati": head_saraswati})

# ============================================================ poses
STAND = ((-126, -570), (-110, -464), (126, -570), (110, -464))
BLESS = ((-126, -570), (-110, -464), (132, -620), (150, -748))
POINT = ((-126, -570), (-110, -464), (190, -690), (310, -720))
PLEAD = ((-126, -585), (-60, -690), (126, -585), (60, -690))
CRY = ((-190, -690), (-118, -850), (190, -690), (118, -850))
UP = ((-130, -780), (-120, -950), (130, -780), (120, -950))           # both arms raised to the sky
DRUM = ((-150, -640), (-200, -560), (150, -640), (200, -560))
DRAW = ((-150, -690), (40, -712), (200, -700), (300, -708))
MACE = ((-126, -570), (-110, -464), (150, -640), (170, -780))         # mace raised on the right shoulder
VEENA = ((-110, -580), (-40, -640), (110, -560), (60, -500))
FOLD = ((-90, -600), (40, -610), (90, -600), (-40, -610))


def kumbha(ctx, x, s, t, mood="firm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, feet=FG, down=False,
           face_t=None, shiver=0.0):
    purush(ctx, x, feet, s, t if face_t is None else face_t, "kumbha", mood=mood, robe=KU_ROBE, border=GOLD_L, joints=joints,
           kinds=kinds, flip=flip, front=front, down=down, shiver=shiver)


def vibhishan(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "vibhishan", mood=mood, robe=VI_ROBE, border=hexc("#B8281E"), joints=joints, kinds=kinds, flip=flip)


def brahma(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG):
    """Chaturmukh: two side faces behind the main one, kamandal in the left hand, the Veda in the right."""
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(-s if flip else s, s)
    for side in (-1, 1):
        ctx.save()
        ctx.translate(side * 82, -790)
        ctx.rotate(side * 0.12)
        ctx.scale(0.78, 0.78)
        p.face(ctx, t + side, "brahma_side", mood)
        ctx.restore()
    ctx.restore()
    J = joints or STAND

    def props(c):
        wx, wy = J[1]
        form(c, [(wx - 26, wy + 4), (wx + 26, wy + 4), (wx + 30, wy + 54), (wx, wy + 70), (wx - 30, wy + 54)], GOLD_L, GOLD_D,
             (wx - 26, wy), (wx + 26, wy + 70), w=1.4)                         # kamandal
        if J is STAND:
            bx, by = J[3]
            form(c, [(bx - 34, by - 4), (bx + 34, by - 4), (bx + 34, by + 30), (bx - 34, by + 30)], hexc("#F2DCA8"), hexc("#A8864A"),
                 (bx, by), (bx, by + 30), k=0.2, w=1.2)                          # the Veda
    purush(ctx, x, feet, s, t, "brahma", mood=mood, robe=BR_ROBE, border=GOLD_L, joints=J, kinds=kinds, flip=flip, front=props)


def indra(ctx, x, s, t, mood="shock", joints=None, kinds=("open", "open"), flip=False, feet=FG, shiver=0.0, down=False):
    purush(ctx, x, feet, s, t, "indra_kn", mood=mood, robe=IN_ROBE, border=GOLD_L, joints=joints or PLEAD, kinds=kinds, flip=flip,
           shiver=shiver, down=down)


def veena(c):
    """Saraswati's veena across her body (her rig coords)."""
    c.save()
    c.translate(0, -560)
    c.rotate(-0.55)
    form(c, [(-14, -260), (14, -260), (12, 220), (-12, 220)], hexc("#C88A4A"), hexc("#5A3214"), (-14, 0), (14, 0), k=0.05, w=1.2)
    for y, r in ((-230, 46), (180, 70)):
        form(c, [(-r, y), (0, y - r), (r, y), (0, y + r)], hexc("#E8A85A"), hexc("#7A4214"), (-r, y - r), (r, y + r), k=0.3, w=1.4)
    for k in range(4):
        line(c, [(-6 + 4 * k, -250), (-6 + 4 * k, 200)], hexc("#FFF6DC"), 1.2, 0.8)
    c.restore()


def saraswati(ctx, x, s, t, mood="calm", flip=False, feet=FG):
    p.maa(ctx, x, feet, s, t, pose="stand", mood=mood, flip=flip, who="saraswati", joints=VEENA, front=veena)


def shriram_bow(ctx, x, s, t, mood="firm", pull=1.0, flip=False, arrow=True):
    purush(ctx, x, FG, s, t, "shriram", mood=mood, robe=RAM_ROBE, border=GOLD_L, joints=DRAW, kinds=("fist", "fist"), flip=flip,
           front=lambda c: bow_local(c, 300, -708, nock=lerp(270, 40, pull), arrow=arrow, h=230))


def guard(ctx, i, x, s, t, feet=FG, **kw):
    ctx.save()
    ctx.translate(0, feet - FG)
    yoddha(ctx, i, x, s, t, **kw)
    ctx.restore()


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w = 300 * s * wide
    hgt = 1150 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - hgt, 2 * w, hgt + 60))


def lying(ctx, px, py, s, t, ang=-math.pi / 2, breathe=0.0, mood="calm", asleep=True, joints=FOLD):
    """Kumbhakarna on his back, feet at (px, py), head to the left; ang -pi/2 = flat, toward 0 = sitting up."""
    ctx.save()
    ctx.translate(px, py)
    ctx.rotate(ang)
    ctx.scale(1, 1 + 0.025 * breathe)
    ctx.translate(-px, -py)
    kumbha(ctx, px, s, t, mood=mood, joints=joints, kinds=("fist", "fist") if joints is FOLD else ("open", "open"),
           face_t=SLEEP_T if asleep else None, feet=py)
    ctx.restore()


def head_of_lying(px, py, s, ang=-math.pi / 2):
    return px + 800 * s * math.sin(ang), py - 800 * s * math.cos(ang)


# ============================================================ props
def flame(ctx, x, y, h, tq, seed=0):
    fl = 1 + 0.18 * math.sin(tq * 14 + seed)
    glow(ctx, x, y - h * 0.5, h * 1.6, hexc("#FF9A3A"), 0.45)
    for k, (w, c) in enumerate(((0.5, "#E8401A"), (0.36, "#FFA21E"), (0.2, "#FFE88A"))):
        ctx.move_to(x - h * w, y)
        ctx.curve_to(x - h * w * 1.1, y - h * 0.5, x - h * w * 0.2, y - h * 0.8 * fl, x + 6 * math.sin(tq * 9 + seed), y - h * fl * (1 - 0.15 * k))
        ctx.curve_to(x + h * w * 0.2, y - h * 0.8 * fl, x + h * w * 1.1, y - h * 0.5, x + h * w, y)
        ctx.close_path()
        rgba(ctx, hexc(c))
        ctx.fill()


def fire_pit(ctx, x, y, s, tq, seed=0):
    form(ctx, [(x - 80 * s, y), (x + 80 * s, y), (x + 60 * s, y + 40 * s), (x - 60 * s, y + 40 * s)], hexc("#7A4A2A"), hexc("#2A1408"),
         (x, y), (x, y + 40 * s), k=0.1, w=1.4)
    flame(ctx, x, y + 4, 130 * s, tq, seed)


def stone_bed(ctx, x0, x1, top, tq):
    """Kumbhakarna's giant bed: stone legs, red-gold mattress, a bolster."""
    for x in (x0 + 40, x1 - 40):
        form(ctx, [(x - 40, top + 60), (x + 40, top + 60), (x + 50, top + 300), (x - 50, top + 300)], hexc("#8A7A6A"), hexc("#3A3028"),
             (x, top), (x, top + 300), k=0.05, w=1.6)
    form(ctx, [(x0, top), (x1, top), (x1 + 10, top + 80), (x0 - 10, top + 80)], hexc("#C83A3A"), hexc("#5A0A10"), (x0, top), (x0, top + 80),
         k=0.06, w=2)
    line(ctx, [(x0, top + 14), (x1, top + 14)], GOLD_L, 6)
    for k in range(9):
        circle(ctx, x0 + 40 + k * (x1 - x0 - 80) / 8, top + 52, 6, GOLD)
    form(ctx, [(x0 + 10, top - 70), (x0 + 170, top - 76), (x0 + 180, top + 4), (x0 + 6, top + 6)], hexc("#F2B84B"), hexc("#7A4A08"),
         (x0, top - 70), (x0, top), k=0.3, w=1.4)


def nagada(ctx, x, y, s, hit=0.0):
    form(ctx, [(x - 90 * s, y), (x + 90 * s, y), (x + 60 * s, y + 110 * s), (x - 60 * s, y + 110 * s)], hexc("#9A5A2A"), hexc("#3A1A08"),
         (x, y), (x, y + 110 * s), k=0.2, w=1.6)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.3)
    circle(ctx, 0, 0, 92 * s, hexc("#3A1A08"))
    circle(ctx, 0, 0, 86 * s, hexc("#E8D4A8"))
    ctx.restore()
    if hit > 0:
        for k in range(3):
            ctx.new_sub_path()
            ctx.arc(x, y - 20 * s, (60 + 40 * k) * s * (1 + hit), math.pi * 1.15, math.pi * 1.85)
            stroke(ctx, hexc("#FFF6DC"), 5, 0.8 * hit)


def elephant(ctx, x, y, s, tq, lift=0.0, flip=False):
    """A paper elephant side view facing right; (x, y) = under its feet. lift raises the front leg."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    L, B, D = hexc("#A8A4B0"), hexc("#6E6A7A"), hexc("#2A2834")
    for k, lx in enumerate((-110, -60, 70, 120)):
        up = lift * 60 if k == 3 else 0
        form(ctx, [(lx - 30, -180), (lx + 30, -180), (lx + 30, -up), (lx - 30, -up)], (L if k % 2 else B), D, (lx, -180), (lx, 0), k=0.1, w=1.4)
    form(ctx, [(-170, -200), (-150, -330), (-40, -380), (90, -370), (170, -300), (170, -170), (-170, -150)], L, D, (-150, -380), (150, -150),
         k=0.2, w=1.8, blobs=[(-40, -340, 90, 24, (1, 1, 1), 0.3)])
    form(ctx, [(120, -360), (190, -400), (240, -340), (230, -250), (170, -230)], L, B, (120, -400), (240, -230), k=0.2, w=1.6)
    m.tube(ctx, [(230, -300), (262, -220), (258, -130), (236, -70 - 20 * math.sin(tq * 3))], [26, 20, 15, 11], (L, B, D), layers=8)
    form(ctx, [(150, -350), (110, -300), (120, -220), (170, -250)], B, D, (110, -350), (170, -220), k=0.2, w=1.4)   # ear
    form(ctx, [(224, -268), (280, -250), (290, -236), (226, -250)], hexc("#FFFBEA"), hexc("#C8C0A0"), (224, -268), (290, -236), w=0.8)
    circle(ctx, 200, -330, 6, hexc("#1A1820"))
    form(ctx, [(-60, -380), (80, -380), (70, -330), (-50, -330)], hexc("#C82A3A"), hexc("#5A0A10"), (0, -380), (0, -330), k=0.1, w=1.2)
    ctx.restore()


def mace(c):
    """Kumbhakarna's iron mudgar on his right shoulder (rig coords)."""
    c.save()
    c.translate(170, -780)
    c.rotate(0.5)
    form(c, [(-10, 0), (10, 0), (12, 320), (-12, 320)], hexc("#5A3A20"), hexc("#1E1008"), (-10, 0), (10, 0), k=0.05, w=1.2)
    form(c, [(-46, -10), (-40, -120), (0, -160), (40, -120), (46, -10), (0, 10)], hexc("#8A8A9A"), hexc("#1E1E28"), (-40, -160), (40, 0),
         k=0.18, w=1.6)
    for k in range(4):
        circle(c, -26 + 17 * k, -80, 6, hexc("#C8CCD8"))
    c.restore()


# ============================================================ paper worlds
def shayan_kaksh(ctx, tq, red=0.0):
    """Kumbhakarna's chamber in the Lanka palace: violet walls, a great arch onto the golden city, pillars, lamps."""
    ctx.set_source_rgb(*mix(hexc("#2A1636"), hexc("#3A0A12"), red))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()

    def arch(sh):
        ctx.move_to(280, 1300)
        ctx.line_to(280, 640)
        ctx.arc(540, 640, 260, math.pi, 0)
        ctx.line_to(800, 1300)
        ctx.close_path()
        if sh:
            ctx.set_source_rgba(0.04, 0.02, 0.04, 0.5)
        else:
            ctx.set_source_rgb(*mix(hexc("#0E1440"), hexc("#3A0A20"), red))
        ctx.fill()
    _paper(ctx, arch)
    ctx.save()
    ctx.move_to(280, 1300)
    ctx.line_to(280, 640)
    ctx.arc(540, 640, 260, math.pi, 0)
    ctx.line_to(800, 1300)
    ctx.close_path()
    ctx.clip()
    r = random.Random(5)
    for _ in range(24):
        circle(ctx, r.uniform(280, 800), r.uniform(400, 900), r.uniform(1.5, 3.5), (1, 0.95, 0.8), 0.8)
    pc.disc(ctx, 660, 520, 40, "#F4EED8")
    for i, (x, h) in enumerate(((320, 300), (400, 420), (480, 340), (560, 480), (640, 360), (720, 440), (790, 300))):
        ctx.move_to(x - 36, 1300)
        ctx.line_to(x - 36, 1300 - h * 0.8)
        ctx.line_to(x, 1300 - h)
        ctx.line_to(x + 36, 1300 - h * 0.8)
        ctx.line_to(x + 36, 1300)
        ctx.close_path()
        ctx.set_source_rgb(*mix(hexc("#6A4A14"), hexc("#D8A03A"), 0.3 + 0.1 * (i % 3)))
        ctx.fill()
    ctx.restore()
    for px in (120, 960):                                    # golden pillars
        def pillar(sh, px=px):
            ctx.rectangle(px - 50, 260, 100, 1240)
            if sh:
                ctx.set_source_rgba(0.04, 0.02, 0.04, 0.5)
            else:
                ctx.set_source_rgb(*hexc("#C8922E"))
            ctx.fill()
        _paper(ctx, pillar)
        for y in (320, 820, 1320):
            ctx.rectangle(px - 58, y, 116, 22)
            rgba(ctx, hexc("#FFE08A"))
            ctx.fill()
    for lx in (300, 780):                                    # hanging lamps
        line(ctx, [(lx, -100), (lx, 300)], GOLD_D, 4)
        flame(ctx, lx, 330, 40, tq, lx)
        form(ctx, [(lx - 40, 330), (lx + 40, 330), (lx + 20, 360), (lx - 20, 360)], GOLD_L, GOLD_D, (lx, 330), (lx, 360), w=1.2)
    pc.torn_layer(ctx, 1500, mix(hexc("#5A3A2A"), hexc("#5A0E0A"), red), seed=52, amp=8, jag=4, shadow=0.4)


def tapovan(ctx, tq, winter=0.0):
    """Gokarna tapovan: peaks with snow, sal trees, the river at the front; winter = blue-grey and snow."""
    summer = ("#F4A04A", "#F6C068", "#F8DC98", "#E8B070")
    cold = ("#6A7A9A", "#8A9AB8", "#B8C4D8", "#D8E0EA")
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), winter) for a, b in zip(summer, cold)), seed=61, top=120, span=900)
    sx = lerp(160, 920, (tq * 0.12) % 1)                     # the sun crossing: years passing
    pc.disc(ctx, sx, 420, 80, mix(hexc("#FFE08A"), hexc("#E8ECF4"), winter))
    for i, (x, h, w) in enumerate(((150, 520, 360), (520, 640, 420), (900, 500, 380))):
        def peak(sh, x=x, h=h, w=w):
            ctx.move_to(x - w, 1120)
            ctx.line_to(x, 1120 - h)
            ctx.line_to(x + w, 1120)
            ctx.close_path()
            if sh:
                ctx.set_source_rgba(0.1, 0.05, 0.05, 0.3)
            else:
                ctx.set_source_rgb(*mix(mix(hexc("#8A5A4A"), hexc("#6A5A6A"), i / 2), hexc("#5A6A8A"), winter))
            ctx.fill()
        _paper(ctx, peak, 6, 6)
        ctx.move_to(x - w * 0.25, 1120 - h * 0.75)
        ctx.line_to(x, 1120 - h)
        ctx.line_to(x + w * 0.25, 1120 - h * 0.75)
        ctx.line_to(x + w * 0.1, 1120 - h * 0.7)
        ctx.line_to(x - w * 0.08, 1120 - h * 0.78)
        ctx.close_path()
        rgba(ctx, hexc("#FFFFFF"), 0.4 + 0.6 * winter)
        ctx.fill()
    pc.torn_layer(ctx, 1120, mix(hexc("#6A8A3A"), hexc("#7A8A8A"), winter), seed=62, amp=16, jag=4, shadow=0.25)
    r = random.Random(63)
    for k in range(7):                                       # sal trees
        x = r.choice((r.uniform(-20, 250), r.uniform(830, 1100)))
        hh = r.uniform(300, 420)
        line(ctx, [(x, 1180), (x, 1180 - hh)], hexc("#4A2A14"), 14)
        for j in range(3):
            pc.disc(ctx, x + r.uniform(-30, 30), 1180 - hh + 40 * j, 70 - 10 * j, mix(hexc("#3E6A2A"), hexc("#E8EEF4"), winter * 0.7), lift=5)
    pc.torn_layer(ctx, 1260, mix(hexc("#B88A50"), hexc("#C8CCD4"), winter), seed=64, amp=12, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1560, mix(hexc("#8A6A3A"), hexc("#9AA0AA"), winter), seed=65, amp=10, jag=5, shadow=0.35)


def river_front(ctx, y, tq, a=1.0):
    """The cold river drawn in front of a figure, up to y."""
    ctx.move_to(-100, y)
    for x in range(-100, W + 120, 40):
        ctx.line_to(x, y + 10 * math.sin(x * 0.02 + tq * 3))
    ctx.line_to(W + 100, H + 400)
    ctx.line_to(-100, H + 400)
    ctx.close_path()
    rgba(ctx, hexc("#4A7AA8"), a)
    ctx.fill()
    for k in range(9):
        x = (k * 140 + tq * 50) % (W + 100) - 50
        line(ctx, [(x, y + 30 + 20 * (k % 3)), (x + 60, y + 26 + 20 * (k % 3))], hexc("#E8F4FF"), 3, 0.8 * a)


def brahmalok(ctx, tq):
    """Brahmalok: pastel paper clouds, slow golden rays, a lotus pond."""
    pc.paper_sky(ctx, ("#F6D8E8", "#F2C8DA", "#F8E4C0", "#FFF0D0"), seed=71, top=100, span=1000)
    pc.rays(ctx, 540, 700, 24, 1600, "#F8D890", "#FFF0C8", rot=tq * 0.08, a=0.5)
    r = random.Random(72)
    for k in range(5):
        cx, cy = r.uniform(0, W), r.uniform(300, 1000)
        for j in range(4):
            pc.disc(ctx, cx + (j - 1.5) * 70 + 20 * math.sin(tq * 0.5 + k), cy + (j % 2) * 20, 60 + 10 * (j % 2), "#FFFFFF", a=0.9, lift=5)
    pc.torn_layer(ctx, 1380, "#9ACCD8", seed=73, amp=10, wave=0.01, jag=3, shadow=0.2)
    for k, x in enumerate((90, 330, 760, 1000)):
        for j in range(5):
            an = math.pi * (0.15 + 0.175 * j)
            form(ctx, [(x, 1440), (x + 44 * math.cos(an) - 14, 1440 - 50 * math.sin(an)), (x + 60 * math.cos(an), 1440 - 70 * math.sin(an)),
                       (x + 44 * math.cos(an) + 14, 1440 - 50 * math.sin(an))], hexc("#F8B8D0"), hexc("#C8508A"), (x, 1380), (x, 1440), w=0.8)
    pc.torn_layer(ctx, 1560, "#6AA8B8", seed=74, amp=8, wave=0.01, jag=3, shadow=0.3)


def lotus_seat(ctx, x, y, s=1.0):
    for k in range(9):
        an = math.pi * (k / 8)
        px = x - 160 * s * math.cos(an)
        form(ctx, [(x, y + 20 * s), (px - 30 * s, y - 40 * s * math.sin(an)), (px, y - 90 * s * math.sin(an) - 10 * s), (px + 30 * s, y - 40 * s * math.sin(an))],
             hexc("#FFD0E0"), hexc("#C8407A"), (px, y - 90 * s), (px, y), w=1.2)
    form(ctx, [(x - 170 * s, y), (x + 170 * s, y), (x + 120 * s, y + 40 * s), (x - 120 * s, y + 40 * s)], hexc("#7AC07A"), hexc("#2A6A3A"),
         (x, y), (x, y + 40 * s), k=0.2, w=1.2)


def ranbhoomi(ctx, tq, dawn=0.0):
    """The battlefield before Lanka: red dusk sky (or dawn), golden walls far off, broken spears and banners."""
    dusk = ("#2A0A10", "#6A1A18", "#B8401E", "#E8883A")
    gold = ("#3A3A6A", "#8A6A8A", "#F0B070", "#FFE0A0")
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), dawn) for a, b in zip(dusk, gold)), seed=81, top=120, span=900)
    if dawn > 0:
        pc.rays(ctx, 540, 900, 22, 1600, "#E8B04A", "#F3CD72", rot=tq * 0.1, a=0.3 * dawn)
    pc.disc(ctx, 540, 900, 110, mix(hexc("#FF8A3A"), hexc("#FFE08A"), dawn))
    for i, x in enumerate(range(-20, W + 80, 90)):            # Lanka's walls on the horizon
        h = 120 + 60 * ((i * 7) % 3)
        ctx.rectangle(x, 1060 - h, 70, h)
        ctx.set_source_rgb(*mix(hexc("#4A2A10"), hexc("#B8862C"), 0.4 + 0.4 * dawn))
        ctx.fill()
    pc.torn_layer(ctx, 1060, mix(hexc("#5A2A18"), hexc("#A88A5A"), dawn), seed=82, amp=14, jag=4, shadow=0.3)
    r = random.Random(83)
    for k in range(7):                                       # spears and torn banners stuck in the ground
        x = r.uniform(0, W)
        a = r.uniform(-0.3, 0.3)
        line(ctx, [(x, 1240), (x + 260 * math.sin(a), 1240 - 260 * math.cos(a))], hexc("#3A2410"), 6)
        if k % 2:
            tx, ty = x + 260 * math.sin(a), 1240 - 260 * math.cos(a)
            form(ctx, [(tx, ty), (tx + 70, ty + 20), (tx + 50, ty + 50), (tx, ty + 60)], hexc("#C82A2A"), hexc("#5A0A0A"), (tx, ty), (tx, ty + 60), w=1)
    pc.torn_layer(ctx, 1240, mix(hexc("#6A3A20"), hexc("#B8905A"), dawn), seed=84, amp=12, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1560, mix(hexc("#3A1A10"), hexc("#8A6A3A"), dawn), seed=85, amp=10, jag=5, shadow=0.35)


def vanar(ctx, x, y, s, tq, k=0, flee=True):
    """A small fleeing vanar silhouette (back layer)."""
    ctx.save()
    ctx.translate(x, y - abs(math.sin(tq * 10 + k)) * 20 * s)
    ctx.scale(-s if flee else s, s)
    col = hexc("#2A1408")
    circle(ctx, 0, -150, 30, col)
    circle(ctx, -28, -156, 10, col)
    circle(ctx, 28, -156, 10, col)
    form(ctx, [(-30, -120), (30, -120), (36, -40), (-36, -40)], col, col, (0, -120), (0, -40), w=0)
    for d in (-1, 1):
        line(ctx, [(d * 14, -44), (d * 34 + 10 * math.sin(tq * 12 + k), 0)], col, 14)
        line(ctx, [(d * 26, -110), (d * 60, -150 + 20 * math.sin(tq * 12 + k))], col, 12)
    m.tube(ctx, [(30, -60), (80, -80), (90, -140)], [7, 6, 5], (col, col, col), layers=4, edge=0)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: the giant asleep on his stone bed, chest rising, snores blowing two attendants back; on CHHAH the
    camera travels along him to the head; on KHUD, close on the sleeping face."""

    def beats(self, d):
        return {"c": self.cue("CHHAH", d * 0.33), "k": self.cue("KHUD", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["c"], "whoosh"), (b["k"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        PX, PY, S = 1020, 1330, 0.9
        hx, hy = head_of_lying(PX, PY, S)
        br = math.sin(tq * 2.4)
        if tq < b["k"]:
            trav = _ease((tq - b["c"]) / 1.2)
            ctx.save()
            pc.cam(ctx, lerp(540, hx + 200, trav), lerp(1180, hy + 60, trav), lerp(1.0, 1.2, trav), k=trav)
            shayan_kaksh(ctx, tq)
            stone_bed(ctx, 60, 1040, PY + 120, tq)
            pc.piece(ctx, lambda: lying(ctx, PX, PY, S, tq, breathe=br), PX, PY, tq, seed=1, bbox=(0, PY - 260, W, 420))
            for k, x in enumerate((180, 380)):               # attendants blown back by each snore
                blow = max(0.0, math.sin(tq * 2.4 + 0.6)) * 30
                piece(ctx, lambda x=x, k=k: guard(ctx, k, x - blow, 0.55, tq, feet=PY + 40, mood="shock", joints=PLEAD, kinds=("open", "open"),
                                                   flip=True), x - blow, tq, s=0.55, feet=PY + 40, seed=10 + k)
            for j in range(3):                               # snore puffs
                q = (tq * 0.6 + j / 3) % 1
                soft(ctx, hx - 60 - 260 * q, hy - 40 - 80 * q, 30 + 50 * q, 24 + 40 * q, (1, 1, 1), 0.5 * (1 - q))
            ctx.restore()
            pc.label(ctx, 540, 330, ["SABSE", "BADA", "YODDHA"], t - 0.1, red=("YODDHA",), size=88, seed=1)
            pc.label(ctx, 540, 470, ["6", "MAHINE", "NEEND"], t - b["c"], red=("6",), size=76, bg="#FFF2D0", seed=2)
        else:
            u = tq - b["k"]
            ctx.save()
            pc.cam(ctx, hx - 60, hy + 20, lerp(1.85, 2.0, clamp(u / 2.0)), k=1.0)
            shayan_kaksh(ctx, tq)
            stone_bed(ctx, 60, 1040, PY + 120, tq)
            pc.piece(ctx, lambda: lying(ctx, PX, PY, S, tq, breathe=br), PX, PY, tq, seed=1, bbox=(0, PY - 260, W, 420))
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(0.4, 0.6, 1.0), a=0.45)
            pc.label(ctx, 540, 330, ["KHUD", "MAANGI!"], u, red=("MAANGI!",), size=104, seed=3)
            pc.tear_in(ctx, u, col="#2A1636")
        pc.grain(ctx)


class Tap(Cued):
    """Gokarna: the three brothers in tapasya as the sun crosses the sky; GARMI: Kumbhakarna between four fires;
    SARDI: winter, snow, standing in the river up to his waist, shivering."""

    def beats(self, d):
        return {"g": self.cue("GARMI", d * 0.33), "s": self.cue("SARDI", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["g"], "whoosh"), (b["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["g"]:
            ctx.save()
            pc.cam(ctx, 540, 1150, lerp(1.0, 1.08, clamp(tq / max(b["g"], 0.5))), k=0.0)
            tapovan(ctx, tq * 4)
            piece(ctx, lambda: ravan(ctx, 235, 0.62, tq, mood="firm", joints=NAMASTE, kinds=(None, None), feet=FG - 120), 235, tq, s=0.66,
                  wide=2.4, feet=FG - 120, seed=2)
            piece(ctx, lambda: vibhishan(ctx, 900, 0.78, tq, mood="calm", joints=UP, kinds=("open", "open"), flip=True, feet=FG - 120),
                  900, tq, s=0.78, feet=FG - 120, tall=1.1, seed=4)
            piece(ctx, lambda: kumbha(ctx, 560, 1.05, tq, mood="firm", joints=NAMASTE, kinds=(None, None), face_t=SLEEP_T), 560, tq, s=1.05,
                  seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["HAZAARON", "VARSH", "TAP"], t - 0.15, red=("TAP",), size=88, seed=4)
        elif tq < b["s"]:
            u = tq - b["g"]
            ctx.save()
            pc.cam(ctx, 540, FG - 520, lerp(1.2, 1.35, clamp(u / 1.5)), k=1.0)
            tapovan(ctx, tq)
            glow(ctx, 540, 1100, 600, hexc("#FF7A2A"), 0.35)
            for k, (x, y) in enumerate(((260, 1300), (820, 1300))):
                fire_pit(ctx, x, y, 1.2, tq, k)
            piece(ctx, lambda: kumbha(ctx, 540, 1.1, tq, mood="firm", joints=NAMASTE, kinds=(None, None), face_t=SLEEP_T), 540, tq, s=1.1, seed=1)
            for k, x in enumerate((340, 740)):
                fire_pit(ctx, x, 1660, 1.4, tq, k + 2)
            pc.bits(ctx, tq, n=22, seed=5, cols=("#FFA21E", "#FFE08A", "#E8401A"), fall=-140, drift=30, size=(3, 7), y0=900, y1=1700)
            ctx.restore()
            pc.label(ctx, 540, 330, ["AGNI", "KE", "BEECH"], u, red=("AGNI",), size=96, seed=5)
            pc.tear_in(ctx, u, col="#6A2A10")
        else:
            u = tq - b["s"]
            ctx.save()
            pc.cam(ctx, 540, FG - 560, lerp(1.25, 1.4, clamp(u / 1.5)), k=1.0)
            tapovan(ctx, tq, winter=1.0)
            piece(ctx, lambda: kumbha(ctx, 540, 1.1, tq, mood="firm", joints=NAMASTE, kinds=(None, None), face_t=SLEEP_T, shiver=0.6),
                  540, tq, s=1.1, seed=1)
            river_front(ctx, FG - 470, tq)
            pc.bits(ctx, tq, n=40, seed=6, cols=("#FFFFFF", "#E8F0FF"), fall=120, drift=40, size=(4, 8), a=0.9)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JAL", "KE", "BHEETAR"], u, red=("JAL",), size=96, seed=6)
            pc.tear_in(ctx, u, col="#6A7A9A")
        pc.tear_in(ctx, t, col="#6A2A10")
        pc.grain(ctx)


class Bhay(Cued):
    """Brahma descends on his lotus to the kneeling Kumbhakarna; Indra rushes in trembling. PRABHU: Indra's pleading
    close-up; then the giant's open mouth (what the devas fear)."""

    def beats(self, d):
        return {"p": self.cue("PRABHU", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (0.6, "shimmer"), (b["p"], "thud"), (b["p"] + 0.4 * (d - b["p"]), "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["p"]:
            down = _ease(tq / 1.2)
            BF = lerp(FG - 900, FG - 260, down)
            ctx.save()
            pc.cam(ctx, 560, 1150, 1.02, k=0.0)
            brahmalok(ctx, tq)
            glow(ctx, 640, BF - 500, 420, GOLD_A, 0.5)
            lotus_seat(ctx, 640, BF, 1.0)
            piece(ctx, lambda: brahma(ctx, 640, 0.85, tq, mood="calm", feet=BF), 640, tq, s=0.85, wide=1.4, feet=BF, seed=3)
            piece(ctx, lambda: kumbha(ctx, 230, 1.0, tq, mood="hope", down=True, joints=NAMASTE, kinds=(None, None)), 230, tq, s=1.0, seed=1)
            piece(ctx, lambda: indra(ctx, 960, 0.8, tq, mood="shock", shiver=1.0, flip=True), 960, tq, s=0.8, enter=0.5, side=1, seed=5)
            ctx.restore()
            pc.label(ctx, 540, 330, ["DEVTA", "KAANPE"], t - 0.4, red=("KAANPE",), size=96, seed=7)
        else:
            u = tq - b["p"]
            mouth = u >= 0.4 * (d - b["p"])
            ctx.save()
            if not mouth:
                pc.cam(ctx, 700, head_y(1.0) + 40, lerp(1.6, 1.8, clamp(u / 1.2)), k=1.0)
                brahmalok(ctx, tq)
                piece(ctx, lambda: indra(ctx, 700, 1.0, tq, mood="shock", shiver=0.8, flip=True), 700, tq, s=1.0, seed=5)
            else:
                v = u - 0.4 * (d - b["p"])
                sx, sy = pc.shake(tq, b["p"] + 0.4 * (d - b["p"]), amp=16)
                ctx.translate(sx, sy)
                pc.cam(ctx, 500, head_y(1.2) - 40, lerp(1.45, 1.6, clamp(v / 1.0)), k=1.0)
                brahmalok(ctx, tq)
                ctx.rectangle(-200, -200, W + 400, H + 400)
                rgba(ctx, hexc("#3A0A10"), 0.35)
                ctx.fill()
                piece(ctx, lambda: kumbha(ctx, 500, 1.2, tq, mood="joy", joints=UP, kinds=("fist", "fist")), 500, tq, s=1.2, wide=1.2, seed=1)
            ctx.restore()
            if mouth:
                pc.pulse(ctx, (u - 0.4 * (d - b["p"])) / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["TEENON", "LOK", "KHA", "JAAYEGA!"], u, red=("JAAYEGA!",), size=80, seed=8)
            pc.tear_in(ctx, u, col="#F6D8E8")
        pc.tear_in(ctx, t, col="#F6D8E8")
        pc.grain(ctx)


class Jihwa(Cued):
    """Saraswati appears beside Brahma; VE: she turns into a ball of light that flies into the kneeling giant's mouth;
    MUNH: his close-up asking, the mouth glowing; TATHASTU: Brahma's raised palm, rays burst."""

    def beats(self, d):
        return {"v": self.cue("VE KUMBH", d * 0.25), "m": self.cue("MUNH SE", d * 0.50), "t": self.cue("TATHASTU", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["v"], "whoosh"), (b["m"], "thud"), (b["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        KX, KS = 300, 1.05
        mx, my = KX, FG + 226 * KS - 800 * KS + 36 * KS
        if tq < b["m"]:
            fly = _ease((tq - b["v"]) / 0.9)
            ctx.save()
            pc.cam(ctx, 580, 1150, lerp(1.0, 1.06, clamp(tq / 3)), k=0.0)
            brahmalok(ctx, tq)
            lotus_seat(ctx, 880, FG - 260, 0.75)
            piece(ctx, lambda: brahma(ctx, 880, 0.72, tq, mood="calm", flip=True, feet=FG - 260), 880, tq, s=0.72, wide=1.4, feet=FG - 260, seed=3)
            piece(ctx, lambda: kumbha(ctx, KX, KS, tq, mood="calm" if fly < 0.9 else "shock", down=True, joints=NAMASTE, kinds=(None, None)),
                  KX, tq, s=KS, seed=1)
            SX = 620
            if fly < 0.15:
                glow(ctx, SX, head_y(0.95) + 100, 360, hexc("#BFE0FF"), 0.6)
                piece(ctx, lambda: saraswati(ctx, SX, 0.95, tq, mood="smile"), SX, tq, s=0.95, wide=1.3, enter=0.2, side=1, seed=6,
                      a=1 - fly / 0.15)
            if fly > 0:
                ox, oy = lerp(SX, mx, fly), lerp(head_y(0.95) + 100, my, fly) - 160 * math.sin(fly * math.pi)
                glow(ctx, ox, oy, 120 * (1 - 0.6 * fly) + 40, hexc("#BFE0FF"), 0.9)
                circle(ctx, ox, oy, 26 * (1 - 0.6 * fly) + 8, hexc("#FFFFFF"))
                pc.bits(ctx, tq, n=16, seed=7, cols=("#FFFFFF", "#BFE0FF"), fall=-60, drift=20, size=(3, 6), y0=oy - 100, y1=oy + 100,
                        a=0.8 * (1 - fly))
            ctx.restore()
            if tq < b["v"]:
                pc.label(ctx, 540, 330, ["MAA", "SARASWATI"], t - 0.15, red=("SARASWATI",), size=92, seed=9)
            else:
                pc.label(ctx, 540, 330, ["JEEBH", "PAR"], tq - b["v"], red=("JEEBH",), size=100, seed=10)
        elif tq < b["t"]:
            u = tq - b["m"]
            ctx.save()
            pc.cam(ctx, KX + 30, head_y(KS, FG + 226 * KS) + 40, lerp(1.75, 1.95, clamp(u / 1.5)), k=1.0)
            brahmalok(ctx, tq)
            piece(ctx, lambda: kumbha(ctx, KX, KS, tq, mood="joy", down=True, joints=NAMASTE, kinds=(None, None)), KX, tq, s=KS, seed=1)
            glow(ctx, mx, my + 10, 36, hexc("#BFE0FF"), 0.45)
            ctx.restore()
            pc.label(ctx, 540, 330, ["NEEND", "KA", "VAR!"], u, red=("NEEND",), size=100, seed=11)
            pc.tear_in(ctx, u, col="#F6D8E8")
        else:
            u = tq - b["t"]
            raise_ = _ease(u / 0.4)
            sx, sy = pc.shake(tq, b["t"] + 0.3, amp=16)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 560, head_y(1.05) + 120, lerp(1.4, 1.55, clamp(u / 1.5)), k=1.0)
            brahmalok(ctx, tq)
            pc.rays(ctx, 560, head_y(1.05), 20, 1400, "#FFD86A", "#FFF2C8", rot=tq * 0.3, a=0.5 * raise_)
            piece(ctx, lambda: brahma(ctx, 560, 1.05, tq, mood="calm", joints=jl(STAND, BLESS, raise_), kinds=("relaxed", "open")),
                  560, tq, s=1.05, wide=1.4, seed=3)
            ctx.restore()
            pc.pulse(ctx, (tq - b["t"] - 0.3) / 0.6, col=(1.0, 0.85, 0.4), a=0.5)
            pc.label(ctx, 540, 330, ["TATHASTU!"], u, red=("TATHASTU!",), size=110, seed=12)
            pc.tear_in(ctx, u, col="#FFF0C8")
        pc.tear_in(ctx, t, col="#F6D8E8")
        pc.grain(ctx)


class Neend(Cued):
    """His shocked close-up, hands to his head; RAVAN KI: Ravan kneels and pleads before Brahma; CHHAH: six moons and
    one sun torn out of paper, one by one, over the sleeping giant."""

    def beats(self, d):
        return {"r": self.cue("RAVAN KI", d * 0.33), "c": self.cue("CHHAH", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "thud"), (b["r"], "whoosh")] + [(b["c"] + 0.15 * k, "thud") for k in range(6)] + [(b["c"] + 1.0, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["r"]:
            hold = _ease(tq / 0.5)
            ctx.save()
            pc.cam(ctx, 540, head_y(1.2) + 40, lerp(1.6, 1.8, clamp(tq / 1.5)), k=1.0)
            brahmalok(ctx, tq)
            piece(ctx, lambda: kumbha(ctx, 540, 1.2, tq, mood="shock", joints=jl(STAND, CRY, hold), kinds=("open", "open")), 540, tq, s=1.2,
                  wide=1.2, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["DER", "HO", "GAYI"], t - 0.2, red=("DER",), size=100, seed=13)
        elif tq < b["c"]:
            u = tq - b["r"]
            kneel = _ease(u / 0.5)
            ctx.save()
            pc.cam(ctx, 560, 1150, lerp(1.08, 1.18, clamp(u / 1.5)), k=0.3)
            brahmalok(ctx, tq)
            lotus_seat(ctx, 820, FG - 200, 0.85)
            piece(ctx, lambda: brahma(ctx, 820, 0.88, tq, mood="calm", flip=True, joints=BLESS, kinds=("relaxed", "open"), feet=FG - 200), 820, tq,
                  s=0.88, wide=1.4, feet=FG - 200, seed=3)
            piece(ctx, lambda: ravan(ctx, 330, 0.92, tq, mood="sad", joints=NAMASTE, kinds=(None, None), down=kneel > 0.5), 330, tq, s=0.92,
                  wide=2.4, enter=0.0, side=-1, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RAVAN", "KI", "VINATI"], u, red=("VINATI",), size=92, seed=14)
            pc.tear_in(ctx, u, col="#F6D8E8")
        else:
            u = tq - b["c"]
            ctx.save()
            pc.cam(ctx, 540, 1100, 1.0, k=0.0)
            shayan_kaksh(ctx, tq)
            stone_bed(ctx, 60, 1040, 1450, tq)
            pc.piece(ctx, lambda: lying(ctx, 1020, 1330, 0.9, tq, breathe=math.sin(tq * 2.4)), 1020, 1330, tq, seed=1, bbox=(0, 1070, W, 420))
            for k in range(7):                               # six moons, then one sun
                q = clamp((u - 0.15 * k) / 0.2)
                if q <= 0:
                    continue
                x = 140 + 133 * k
                y = 760 - (1 - _ease(q)) * 120
                if k < 6:
                    pc.disc(ctx, x, y, 50, "#E8ECF4")
                    circle(ctx, x + 22, y - 10, 46, mix(hexc("#2A1636"), hexc("#E8ECF4"), 0.05))
                else:
                    glow(ctx, x, y, 160, GOLD_A, 0.6)
                    pc.disc(ctx, x, y, 58, "#FFD23A")
            ctx.restore()
            pc.label(ctx, 540, 330, ["6", "MAHINE", "NEEND"], u, red=("NEEND",), size=92, seed=15)
            pc.label(ctx, 540, 470, ["1", "DIN", "JAAGNA"], u - 1.0, red=("1",), size=72, bg="#FFF2D0", seed=16)
            pc.tear_in(ctx, u, col="#2A1636")
        pc.tear_in(ctx, t, col="#2A1636")
        pc.grain(ctx)


class Jago(Cued):
    """Ravan storms in and points at the sleeper; NAGAADE: drummers pound, a conch, an elephant steps on his chest, the
    whole room shakes; AANKH: he rises, eyes open, close on his face."""

    def beats(self, d):
        return {"n": self.cue("NAGAADE", d * 0.33), "a": self.cue("AANKH", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["n"], "thud"), (b["n"] + 0.4, "thud"), (b["n"] + 0.8, "shankh"), (b["n"] + 1.2, "boom"),
                (b["a"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        PX, PY, S = 1020, 1330, 0.9
        if tq < b["n"]:
            pt = _ease(tq / 0.5)
            ctx.save()
            pc.cam(ctx, 540, 1150, 1.02, k=0.0)
            shayan_kaksh(ctx, tq, red=0.3)
            stone_bed(ctx, 60, 1040, PY + 120, tq)
            pc.piece(ctx, lambda: lying(ctx, PX, PY, S, tq, breathe=math.sin(tq * 2.4)), PX, PY, tq, seed=1, bbox=(0, PY - 260, W, 420))
            piece(ctx, lambda: ravan(ctx, 820, 0.78, tq, mood="anger", joints=jl(STAND, POINT, pt), kinds=("relaxed", "relaxed"), flip=True,
                                     feet=1820), 820, tq, s=0.78, wide=2.4, feet=1820, enter=0.0, side=1, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JAGAO", "USE!"], t - 0.15, red=("USE!",), size=100, seed=17)
        elif tq < b["a"]:
            u = tq - b["n"]
            beat = (u * 2.5) % 1
            sx, sy = pc.shake(tq, b["n"] + math.floor(u * 2.5) / 2.5, amp=18)
            step_ = _ease(u / 1.2)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1250, 1.1, k=0.2)
            shayan_kaksh(ctx, tq, red=0.5)
            stone_bed(ctx, 60, 1040, PY + 120, tq)
            pc.piece(ctx, lambda: lying(ctx, PX, PY, S, tq, breathe=math.sin(tq * 2.4)), PX, PY, tq, seed=1, bbox=(0, PY - 260, W, 420))
            pc.piece(ctx, lambda: elephant(ctx, lerp(1100, 700, step_), PY - 30, 0.75, tq, lift=0.5 + 0.5 * math.sin(tq * 6), flip=True),
                     700, PY - 110, tq, seed=8, bbox=(300, PY - 500, 900, 420))
            for k, x in enumerate((110, 520)):
                hit = 1 - beat if k == 0 else 1 - (beat + 0.5) % 1
                nagada(ctx, x, FG + 80, 0.7, hit=hit)
                piece(ctx, lambda k=k, x=x, hit=hit: guard(ctx, k, x, 0.62, tq, mood="anger", joints=DRUM if hit > 0.5 else UP,
                                                            kinds=("fist", "fist"), feet=FG + 60), x, tq, s=0.62, feet=FG + 60, tall=1.1, seed=20 + k)
            ctx.restore()
            pc.label(ctx, 540, 330, ["NAGAADE,", "HAATHI..."], u, red=("HAATHI...",), size=92, seed=18)
        else:
            u = tq - b["a"]
            rise = _ease(u / 0.8)
            ang = lerp(-math.pi / 2, -0.35, rise)
            hx, hy = head_of_lying(PX, PY, S, ang)
            sx, sy = pc.shake(tq, b["a"], amp=20)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, hx + 20, hy + 40, lerp(1.6, 1.85, rise), k=1.0)
            shayan_kaksh(ctx, tq, red=0.5)
            stone_bed(ctx, 60, 1040, PY + 120, tq)
            pc.piece(ctx, lambda: lying(ctx, PX, PY, S, tq, ang=ang, mood="anger", asleep=False, joints=UP if rise > 0.5 else FOLD),
                     PX, PY, tq, seed=1, bbox=(-200, PY - 1100, W + 400, 1400))
            ctx.restore()
            pc.pulse(ctx, u / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["AANKH", "KHULI!"], u, red=("KHULI!",), size=100, seed=19)
            pc.tear_in(ctx, u, col="#3A0A12")
        pc.tear_in(ctx, t, col="#3A0A12")
        pc.grain(ctx)


class Salah(Cued):
    """Ravan's sabha. Two-shot: Kumbhakarna (towering) points at Ravan on his throne; AB BHI: his close-up, palm up,
    counsel; BHADKA: Ravan's angry close-up pointing back, the hall goes red."""

    def beats(self, d):
        return {"b": self.cue("AB BHI", d * 0.33), "r": self.cue("BHADKA", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["b"], "shimmer"), (b["r"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["b"]:
            pt = _ease(tq / 0.5)
            ctx.save()
            pc.cam(ctx, 560, 1100, lerp(1.0, 1.08, clamp(tq / max(b["b"], 0.5))), k=0.0)
            lanka_sabha(ctx, tq)
            piece(ctx, lambda: ravan(ctx, 800, 0.88, tq, mood="anger", joints=STAND, kinds=("fist", "fist"), flip=True), 800, tq, s=0.88,
                  wide=2.4, seed=2)
            piece(ctx, lambda: kumbha(ctx, 300, 1.25, tq, mood="anger", joints=jl(STAND, POINT, pt), kinds=("fist", "relaxed")), 300, tq,
                  s=1.25, wide=1.4, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JAGDAMBA", "HAR", "LAAYE?"], t - 0.2, red=("JAGDAMBA",), size=84, seed=20)
        elif tq < b["r"]:
            u = tq - b["b"]
            ctx.save()
            pc.cam(ctx, 320, head_y(1.25) + 40, lerp(1.55, 1.75, clamp(u / 1.5)), k=1.0)
            lanka_sabha(ctx, tq)
            piece(ctx, lambda: kumbha(ctx, 300, 1.25, tq, mood="firm", joints=jl(POINT, BLESS, u / 0.4), kinds=("fist", "open")), 300, tq,
                  s=1.25, wide=1.4, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RAM", "KO", "BHAJO!"], u, red=("RAM",), size=100, seed=21)
            pc.tear_in(ctx, u, col="#1A0C06")
        else:
            u = tq - b["r"]
            pt = _ease(u / 0.4)
            sx, sy = pc.shake(tq, b["r"] + 0.2, amp=18)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 780, head_y(0.95) + 120, lerp(1.22, 1.32, clamp(u / 1.5)), k=1.0)
            lanka_sabha(ctx, tq, red=0.6)
            piece(ctx, lambda: ravan(ctx, 780, 0.95, tq, mood="anger", joints=jl(STAND, POINT, pt), kinds=("fist", "relaxed"), flip=True),
                  780, tq, s=0.95, wide=2.4, seed=2)
            ctx.restore()
            pc.pulse(ctx, (tq - b["r"] - 0.2) / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["UPDESH", "MAT", "DO!"], u, red=("UPDESH",), size=100, seed=22)
            pc.label(ctx, 540, 470, ["YUDDH", "KARO!"], u - 0.5, red=("YUDDH",), size=72, bg="#FFF2D0", seed=23)
            pc.tear_in(ctx, u, col="#3A0606")
        pc.tear_in(ctx, t, col="#1A0C06")
        pc.grain(ctx)


class Yuddh(Cued):
    """His sad close-up on the battlefield (he knows); PHIR BHI: he marches with his mace, vanars flee; SHRI RAM: Shri
    Ram draws, the arrow flies, Kumbhakarna falls and his light flows into Shri Ram."""

    def beats(self, d):
        return {"f": self.cue("PHIR BHI", d * 0.33), "r": self.cue("SHRI RAM", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "thud"), (b["f"], "boom"), (b["f"] + 0.6, "boom"), (b["r"], "whoosh"), (b["r"] + 0.8, "boom"),
                (b["r"] + 1.4, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["f"]:
            ctx.save()
            pc.cam(ctx, 540, head_y(1.2) + 40, lerp(1.6, 1.8, clamp(tq / 1.5)), k=1.0)
            ranbhoomi(ctx, tq)
            piece(ctx, lambda: kumbha(ctx, 540, 1.2, tq, mood="sad", joints=MACE, kinds=("relaxed", "fist"), front=mace), 540, tq, s=1.2,
                  wide=1.4, tall=1.2, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BHAI", "GALAT", "HAI"], t - 0.2, red=("GALAT",), size=96, seed=24)
        elif tq < b["r"]:
            u = tq - b["f"]
            walk = clamp(u / max(b["r"] - b["f"], 0.8))
            KX = lerp(260, 460, walk)
            stomp = abs(math.sin(tq * 4))
            sx, sy = pc.shake(tq, b["f"] + math.floor(u * 1.3) / 1.3, amp=14)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1150, 1.0, k=0.0)
            ranbhoomi(ctx, tq)
            for k in range(6):
                vanar(ctx, (700 + k * 90 + u * 260 * (1 + 0.2 * k)) % 1300, 1300 + 20 * (k % 2), 0.9, tq, k)
            piece(ctx, lambda: kumbha(ctx, KX, 1.3, tq, mood="anger", joints=MACE, kinds=("relaxed", "fist"), front=mace, feet=FG - 20 * stomp),
                  KX, tq, s=1.3, wide=1.4, tall=1.2, feet=FG - 20 * stomp, seed=1)
            pc.bits(ctx, tq, n=20, seed=9, cols=("#C8905A", "#8A6A4A"), fall=-60, drift=40, size=(4, 9), y0=FG - 200, y1=FG + 40, a=0.7)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BHAI", "KE", "LIYE"], u, red=("BHAI",), size=96, seed=25)
            pc.tear_in(ctx, u, col="#2A0A10")
        else:
            u = tq - b["r"]
            fly = clamp((u - 0.3) / 0.5)
            fall = _ease((u - 0.8) / 0.6)
            orb = _ease((u - 1.2) / 0.9)
            KX, KS = 340, 1.1
            RX = 860
            sx, sy = pc.shake(tq, b["r"] + 0.8, amp=20)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 560, 1150, 1.02, k=0.0)
            ranbhoomi(ctx, tq)
            glow(ctx, RX, head_y(0.95) + 330, 260, GOLD_A, 0.25 + 0.4 * orb)

            def kfall():
                ctx.save()
                ctx.translate(KX, FG)
                ctx.rotate(-0.22 * fall)
                ctx.translate(-KX, -FG)
                kumbha(ctx, KX, KS, tq, mood="calm" if fall > 0.5 else "anger", joints=MACE if fall < 0.3 else NAMASTE,
                       kinds=("relaxed", "fist") if fall < 0.3 else (None, None), front=mace if fall < 0.3 else None,
                       face_t=SLEEP_T if fall > 0.6 else None, down=fall > 0.3)
                ctx.restore()
            pc.piece(ctx, kfall, KX, FG, tq, seed=1, bbox=(-400, 200, 1100, 1500))
            piece(ctx, lambda: shriram_bow(ctx, RX, 0.95, tq, mood="calm", pull=1.0 if fly <= 0 else 0.0, flip=True, arrow=fly <= 0), RX, tq,
                  s=0.95, wide=1.6, seed=3)
            if 0 < fly < 1:
                ax = lerp(RX - 410 * 0.95, KX + 80, fly)
                ay = lerp(FG - 708 * 0.95, FG - 650 * KS, fly)
                arrow_at(ctx, ax + 140, ay, ax, ay, w=6, glint=True)
            if orb > 0:
                ox = lerp(KX - 200, RX, orb)
                oy = lerp(FG - 640, head_y(0.95) + 340, orb) - 200 * math.sin(orb * math.pi)
                glow(ctx, ox, oy, 130, GOLD_A, 0.85 * (1 - 0.6 * orb))
                circle(ctx, ox, oy, 26 * (1 - 0.6 * orb) + 4, hexc("#FFF6D0"), 1 - 0.7 * orb)
            ctx.restore()
            pc.pulse(ctx, (tq - b["r"] - 0.8) / 0.6, col=(1.0, 0.8, 0.3), a=0.45)
            pc.label(ctx, 540, 330, ["TEJ", "PRABHU", "MEIN"], u - 1.2, red=("PRABHU",), size=92, seed=26)
            if u < 1.2:
                pc.label(ctx, 540, 330, ["SHRI", "RAM", "KA", "BAAN"], u, red=("BAAN",), size=84, seed=27)
            pc.tear_in(ctx, u, col="#2A0A10")
        pc.tear_in(ctx, t, col="#2A0A10")
        pc.grain(ctx)


class Dharm(Cued):
    """Dawn on the battlefield: Shri Ram blesses, Lakshman at his side, Vibhishan (who chose dharma over his brother)
    folds his hands; AAP: push in on Vibhishan and Shri Ram for the question."""

    def beats(self, d):
        return {"q": self.cue("AAP HOTE", d * 0.50)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["q"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["q"]) / 0.8)
        ctx.save()
        pc.cam(ctx, lerp(540, 700, push), lerp(1150, head_y(1.0) + 150, push), lerp(1.0, 1.4, push), k=push)
        ranbhoomi(ctx, tq, dawn=1.0)
        glow(ctx, 540, head_y(1.0) + 40, 380, GOLD_A, 0.35)
        piece(ctx, lambda: lakshman(ctx, 170, 0.86, tq), 170, tq, s=0.86, wide=1.3, seed=5)
        piece(ctx, lambda: purush(ctx, 500, FG, 1.0, tq, "shriram", mood="smile", robe=RAM_ROBE, border=GOLD_L, joints=BLESS,
                                  kinds=("relaxed", "open")), 500, tq, s=1.0, wide=1.3, seed=3)
        piece(ctx, lambda: vibhishan(ctx, 840, 0.95, tq, mood="bhav" if push < 0.5 else "calm", joints=NAMASTE, kinds=(None, None), flip=True),
              840, tq, s=0.95, enter=0.0, side=1, seed=4)
        pc.bits(ctx, tq, n=26, seed=11, cols=("#FFD86A", "#FFA21E", "#FFF2D0"), fall=90, drift=40, a=0.9)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["DHARM", "SABSE", "BADA"], t - 0.2, red=("DHARM",), size=92, seed=28)
        else:
            pc.label(ctx, 540, 330, ["BHAI", "YA", "DHARM?"], tq - b["q"], red=("DHARM?",), size=100, seed=29)
            pc.label(ctx, 540, 470, ["NEECHE", "LIKHIYE"], tq - b["q"] - 0.6, size=66, bg="#FFF2D0", seed=30)
        pc.tear_in(ctx, t, col="#3A3A6A")
        pc.grain(ctx)


SCENES = [Hook, Tap, Bhay, Jihwa, Neend, Jago, Salah, Yuddh, Dharm]
SCENE_CLASSES = {"hook": Hook, "tap": Tap, "bhay": Bhay, "jihwa": Jihwa, "neend": Neend, "jago": Jago, "salah": Salah,
                 "yuddh": Yuddh, "dharm": Dharm}

UPLOAD = {
    "titles": [
        "Kumbhakarna 6 Mahine Kyun Sota Tha? Asli Vardan #shorts",
        "Saraswati Ne Kumbhakarna Ki Jeebh Kyun Roki? #shorts",
        "Kumbhakarna Jaanta Tha Ravan Galat Hai, Phir Bhi Lada #shorts",
    ],
    "thumb_text": "KHUD MAANGI NEEND",
    "queries": ["kumbhakarna 6 mahine kyun sota tha", "kumbhakarna vardan", "kumbhakarna sota tha"],
    "description": (
        "Kumbhakarna 6 mahine kyun sota tha? Kumbhakarna vardan ki asli katha, Valmiki Ramayan se.\n"
        "Ravan, Kumbhakarna aur Vibhishan ne hazaaron varsh tap kiya. Devta dare ki vardan milte hi Kumbhakarna teenon "
        "lok kha jaayega. Brahma ji ne Saraswati ko yaad kiya, aur Kumbhakarna ke munh se nikla: mujhe barson sone ka "
        "var dijiye. Ravan ki vinati par tay hua ki woh chhah mahine soyega aur ek din jaagega. Yuddh mein use jagaya "
        "gaya; usne Ravan se kaha ki ab bhi Ram ko bhajo, par phir bhi bhai ke liye lada.\n\n"
        "Sources: Valmiki Ramayan Uttara Kand Sarga 10; Yuddha Kand Sarga 60-67; Ramcharitmanas Lanka Kand. "
        "'Indrasan ki jagah Nidrasan' wala shabd-khel Valmiki ke mool paath mein nahi hai.\n\n"
        "Aap hote, to kise chunte: bhai ya dharm? Comment mein likhiye."
    ),
    "tags": ["kumbhakarna", "kumbhakarna vardan", "kumbhakarna neend", "valmiki ramayan", "ramayan shorts",
             "ravan kumbhakarna", "divya rahasya", "lanka kand"],
    "hashtags": ["#Shorts", "#Ramayan", "#DivyaRahasya"],
    "pinned_comment": "Kumbhakarna jaanta tha Ravan galat hai, phir bhi uske liye lada. Aap hote, to kise chunte: bhai ya dharm? 🙏",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 520, 720, 2.0, k=1.0)
    brahmalok(ctx, tq)
    piece(ctx, lambda: kumbha(ctx, 380, 1.2, tq, mood="calm", joints=NAMASTE, kinds=(None, None), face_t=SLEEP_T), 380, 0.0, s=1.2,
          wide=1.2, seed=1)
    piece(ctx, lambda: saraswati(ctx, 660, 0.95, tq, mood="smile"), 660, 0.0, s=0.95, wide=1.3, seed=6)
    ctx.restore()
    for j, (zx, zy, zs) in enumerate(((560, 640, 60), (620, 560, 80), (700, 470, 100))):   # snore Zs
        text(ctx, "Z", zx, zy, zs, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=8)
    pc.torn_layer(ctx, 1560, "#2A1636", seed=91, amp=12, jag=4, shadow=0.4)
    for k in range(7):                                       # six moons, one sun
        x, y = 115 + 142 * k, 1740
        if k < 6:
            pc.disc(ctx, x, y, 56, "#E8ECF4")
            circle(ctx, x + 24, y - 12, 50, hexc("#2A1636"))
        else:
            glow(ctx, x, y, 150, GOLD_A, 0.7)
            pc.disc(ctx, x, y, 62, "#FFD23A")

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
    big("KHUD MAANGI", 200, 140, (1.0, 1.0, 1.0), 16)
    big("NEEND", 360, 180, GOLD_A, 22)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
