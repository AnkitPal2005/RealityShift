"""28 Din, 28 Geeta Niyam - Day 24: Jab Himmat Toote Tab Geeta Kya Kehti Hai (~57 s, 9 scenes). PAPER CUT-OUT, sigma story.

Slot: Fri 25 Dec 2026 (Divya Rahasya Geeta Niyam). Day 23 ended with "kal ka geeta niyam, jab himmat tootne lage" -
this episode answers it with the moment the Gita itself was spoken: Arjun breaking down on his chariot at
Kurukshetra (Gita 1.21-1.47, 2.3, 2.9, 2.37, 18.73).

Rebuilt 23 Dec 2026 to the Geeta 22 standard: one concrete katha with real people, places and props instead of the
template version (a made-up runner in front of coloured stripes). Five backdrops drawn as paper set pieces, eight
distinct characters with their own heads, camera + motion inside every shot, no subtitles, FULL_BLEED.

  1. hook   - Close on Arjun in his chariot gripping Gandiv; the bow slips and tumbles, he sinks down
  2. shankh - Kurukshetra wide, both armies; Bhima and Krishna raise their conches (rings of sound, shake); push on
              Arjun: "Keshav, rath beech mein"; the chariot rolls, horses gallop, dust
  3. saamne - The Kaurava line under their banners: the camera pans Bhishma -> Drona -> Duryodhan in close-up; reverse
              shot of Arjun's stricken face
  4. toot   - Chariot two-shot: Gandiv slips, Arjun shivers, tears, sinks down; Krishna turns to look
  5. sanjay - Hastinapur sabha: a glowing vision-disc shows the fallen Arjun; pull back to Sanjay and the blind
              Dhritarashtra on his throne; push on the king's face
  6. garaj  - Krishna close, finger raised, rays burst (shake): KLAIBYAM MA SMA GAMAH, GEETA 2.3; two-shot, Arjun
              looks up
  7. raaz   - Golden cosmos: a bow and an army float up and are struck out; a scroll unrolls: GEETA 2.37
  8. uth    - Dawn on the chariot: Arjun rises, Gandiv rises into his hand (shake), Krishna smiles: GEETA 18.73
  9. ant    - Kurukshetra sunrise wide: Arjun with bow raised, Krishna, Bhima with his gada; takeaway, question,
              next-episode tease; loops to 1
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
from core import hastinapur as hp  # noqa: F401  (registers Duryodhan's head and cast)
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, ease_in_out, line, rgba
from core.hastinapur import purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 24 JAB HIMMAT TOOTE TAB GEETA KYA KEHTI HAI"
OUTPUTS = {"edge": "geeta_niyam_24_himmat_short.mp4", "files": "geeta_niyam_24_himmat_short.mp4"}
MUSIC_STYLE = "pulse"
MUSIC_BPM = 88
MUSIC_SEED = 2425
MUSIC_VOLUME = 0.13          # the user adds their own music on the phone: keep the bed modest
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles (user, 22 Dec 2026): torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 2.3: 'klaibyam ma sma gamah partha naitat tvayy upapadyate, kshudram hridaya-daurbalyam tyaktvottishtha "
    "parantapa' - do not yield to unmanliness, O Partha; cast off this petty weakness of heart and arise, O scorcher of foes.",
    "Bhagavad Gita 1.14-1.15 (white horses; Panchajanya, Devadatta, Bhima's Paundra), 1.20 (kapi-dhvaja), 1.21 ('senayor "
    "ubhayor madhye ratham sthapaya me 'chyuta'), 1.26 (he sees grandfathers, teachers, kinsmen), 1.29-1.30 (body "
    "trembles, 'gandivam sramsate hastat'), 1.47 (he sits down in the chariot), 2.9 ('na yotsya iti govindam'), 2.37 "
    "('tasmad uttishtha kaunteya yuddhaya krita-nishchayah' - so arise, resolved to act), 18.73 ('nashto mohah ... karishye vachanam tava').",
    "Mahabharata, Bhishma Parva (Bhagavad Gita Parva, ch. 25-42 in the Critical Edition): Sanjay, given divine sight by "
    "Vyasa, narrates the war and the Gita to the blind king Dhritarashtra in Hastinapur (Gita 1.1).",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Close on Arjun in his chariot gripping Gandiv; the bow slips and tumbles, he sinks down",
     "vo": [("punch", [("दुनिया का सबसे बड़ा धनुर्धर,", "DUNIYA KA SABSE BADA DHANURDHAR,"),
                       ("युद्ध शुरू होने से पहले,", "YUDDH SHURU HONE SE PEHLE,"),
                       ("धनुष गिराकर बैठ गया।", "DHANUSH GIRAAKAR BAITH GAYA.")], 0.10)]},
    {"key": "shankh", "text": "", "visual": "Kurukshetra wide; Bhima and Krishna raise conches; the chariot rolls between the armies",
     "vo": [("fast", [("कुरुक्षेत्र। दोनों सेनाएं आमने-सामने।", "KURUKSHETRA. DONO SENAAYEN AAMNE-SAAMNE."),
                      ("शंख गूंजे। अर्जुन बोले—", "SHANKH GOONJE. ARJUN BOLE—"),
                      ("केशव, रथ बीच में ले चलो।", "KESHAV, RATH BEECH MEIN LE CHALO.")], 0.08)]},
    {"key": "saamne", "text": "", "visual": "Kaurava line: pan Bhishma -> Drona -> Duryodhan; reverse on Arjun's stricken face",
     "vo": [("build", [("सामने खड़े थे पितामह भीष्म,", "SAAMNE KHADE THE PITAMAH BHISHMA,"),
                       ("गुरु द्रोण, और अपने ही भाई-बंधु।", "GURU DRON, AUR APNE HI BHAI-BANDHU."),
                       ("जिनकी गोद में खेले,", "JINKI GOD MEIN KHELE,"),
                       ("उन्हीं पर बाण?", "UNHI PAR BAAN?")], 0.08)]},
    {"key": "toot", "text": "", "visual": "Chariot two-shot: Gandiv slips, Arjun shivers, tears, sits down; Krishna turns",
     "vo": [("low", [("हाथ से गांडीव फिसल गया।", "HAATH SE GANDIV PHISAL GAYA."),
                     ("शरीर कांपने लगा।", "SHAREER KAANPNE LAGA."),
                     ("बोले— गोविंद, मैं नहीं लड़ूंगा।", "BOLE— GOVIND, MAIN NAHI LADUNGA."),
                     ("और रथ में बैठ गए।", "AUR RATH MEIN BAITH GAYE.")], 0.08)]},
    {"key": "sanjay", "text": "", "visual": "Hastinapur: a vision-disc shows fallen Arjun; pull back to Sanjay and blind Dhritarashtra",
     "vo": [("tell", [("दूर हस्तिनापुर में संजय,", "DOOR HASTINAPUR MEIN SANJAY,"),
                      ("नेत्रहीन धृतराष्ट्र को सब सुना रहे थे।", "NETRAHEEN DHRITARASHTRA KO SAB SUNA RAHE THE."),
                      ("सबको लगा, पांडवों का सबसे बड़ा योद्धा टूट गया।", "SABKO LAGA, PAANDAVON KA SABSE BADA YODDHA TOOT GAYA.")], 0.08)]},
    {"key": "garaj", "text": "", "visual": "Krishna close, finger raised, rays burst: KLAIBYAM MA SMA GAMAH, GEETA 2.3; Arjun looks up",
     "vo": [("punch", [("तब कृष्ण ने सांत्वना नहीं दी।", "TAB KRISHNA NE SAANTVANA NAHI DI."),
                       ("वो गरजे— क्लैब्यं मा स्म गमः पार्थ।", "WO GARJE— KLAIBYAM MA SMA GAMAH PARTHA."),
                       ("हृदय की ये छोटी दुर्बलता छोड़ो,", "HRIDAY KI YE CHHOTI DURBALTA CHHODO,"),
                       ("और उठो, परंतप!", "AUR UTHO, PARANTAP!")], 0.10)]},
    {"key": "raaz", "text": "", "visual": "Golden cosmos: a bow and an army float up and are struck out; a scroll unrolls: GEETA 2.37",
     "vo": [("awe", [("कृष्ण ने नया धनुष नहीं दिया,", "KRISHNA NE NAYA DHANUSH NAHI DIYA,"),
                     ("नई सेना नहीं दी।", "NAYI SENA NAHI DI."),
                     ("सिर्फ़ सच दिखाया—", "SIRF SACH DIKHAAYA—"),
                     ("उठो, निश्चय करके कर्तव्य करो।", "UTHO, NISHCHAY KARKE KARTAVYA KARO.")], 0.08)]},
    {"key": "uth", "text": "", "visual": "Dawn on the chariot: Arjun rises, Gandiv rises into his hand, Krishna smiles: GEETA 18.73",
     "vo": [("punch", [("अठारह अध्याय बाद,", "ATHAARAH ADHYAAY BAAD,"),
                       ("अर्जुन उठे और बोले—", "ARJUN UTHE AUR BOLE—"),
                       ("मेरा मोह नष्ट हुआ।", "MERA MOH NASHT HUA."),
                       ("और गांडीव फिर हाथ में था।", "AUR GANDIV PHIR HAATH MEIN THA.")], 0.10)]},
    {"key": "ant", "text": "", "visual": "Kurukshetra sunrise: Arjun with bow raised, Krishna, Bhima; question; next-episode tease; loop",
     "vo": [("warm", [("हिम्मत बाहर से नहीं आती।", "HIMMAT BAAHAR SE NAHI AATI."),
                      ("टूटा मन सच सुन ले, तो वही अर्जुन फिर उठता है।", "TOOTA MAN SACH SUN LE, TO WAHI ARJUN PHIR UTHTA HAI.")], 0.08),
            ("ask", [("आपको किस बात ने टूटने से बचाया?", "AAPKO KIS BAAT NE TOOTNE SE BACHAAYA?"),
                     ("नीचे लिखिए।", "NEECHE LIKHIYE."),
                     ("कल का नियम— बुरा समय क्यों नहीं टिकता।", "KAL KA NIYAM— BURA SAMAY KYON NAHI TIKTA.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"ARJUN": hexc("#82C4FF"), "GANDIV": GOLD_A, "KRISHNA": hexc("#82C4FF"), "HIMMAT": GOLD_A,
                 "UTHO": hexc("#FF8A80"), "KARM": GOLD_A, "MOH": hexc("#FF8A80"), "BHISHMA": hexc("#E0E6F0")})

# ============================================================ framing
FG = 1660          # chariot floor / feet of foreground figures
X0 = 560           # chariot centre in the close shots
KD, AD = 290, 100  # Krishna sits this far in front of the centre, Arjun stands this far behind


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


def _c(c):
    return hexc(c) if isinstance(c, str) else c


def slab(ctx, path, col, lift=(8, 10), shadow=0.42, edge=2.6):
    """A set piece cut from paper: lifted shadow, white cut edge, flat colour."""
    ctx.save()
    ctx.translate(*lift)
    path()
    ctx.set_source_rgba(0.05, 0.02, 0.02, shadow)
    ctx.fill()
    ctx.restore()
    if edge:
        path()
        ctx.set_line_width(edge * 2)
        ctx.set_source_rgba(*pc.PAPER, 0.9)
        ctx.stroke()
    path()
    ctx.set_source_rgb(*_c(col))
    ctx.fill()


def shape(ctx, pts, col, **kw):
    def path():
        ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path()
    slab(ctx, path, col, **kw)


def box(ctx, x, y, w, h, col, **kw):
    shape(ctx, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, **kw)


def disc_s(ctx, x, y, r, col, **kw):
    slab(ctx, lambda: (ctx.new_sub_path(), ctx.arc(x, y, r, 0, math.tau)), col, **kw)


# ============================================================ cast: own heads + colours
DRONA_SKIN = (hexc("#E8B48A"), hexc("#B87A4E"), hexc("#603818"))
DRONA_ROBE = (hexc("#F6B050"), hexc("#C0661A"), hexc("#5A2A06"))
SANJAY_SKIN = (hexc("#EEC09A"), hexc("#C4865A"), hexc("#6C3E20"))
SANJAY_ROBE = (hexc("#E8F0FA"), hexc("#9AB0CC"), hexc("#3A4A62"))
DHRITA_SKIN = (hexc("#F0C8A2"), hexc("#C88E62"), hexc("#704426"))
DHRITA_ROBE = (hexc("#C8A0E8"), hexc("#7A4AAE"), hexc("#2E124E"))
BHIMA_SKIN = (hexc("#D89A68"), hexc("#A4643A"), hexc("#4E2A10"))
BHIMA_ROBE = (hexc("#8AD07A"), hexc("#2E8A3E"), hexc("#0C3A18"))


def _moustache(ctx, col, curl=1.0, w=1.0):
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 21), (d * 30, 24), (d * (38 + 6 * curl), 14 - 6 * curl), (d * (40 + 4 * curl), 24), (d * 30, 32), (d * 12, 31), (0, 29)],
             mix(col, (1, 1, 1), 0.15), col, (0, 18), (0, 34), k=0.14, w=0.7 * w)


def _short_beard(ctx, hi, lo):
    """Beard round the jaw, open at the mouth."""
    form(ctx, [(-44, 0), (-42, 34), (-28, 62), (0, 74), (28, 62), (42, 34), (44, 0), (34, 26), (18, 44), (0, 48), (-18, 44), (-34, 26)],
         hi, lo, (-40, 10), (40, 74), k=0.15, w=1.0)


def head_drona(ctx, t):
    """Guru Drona: grey-white hair in a high knot with a rudraksha band, short grey beard, tripundra of ash."""
    form(ctx, [(-46, -12), (-48, -46), (0, -70), (48, -46), (46, -12), (24, -36), (0, -32), (-24, -36)],
         hexc("#D8D8DC"), hexc("#6A6A72"), (-48, -70), (48, -12), w=0.8)
    form(ctx, [(-22, -62), (-26, -96), (0, -116), (26, -96), (22, -62)], hexc("#E4E4E8"), hexc("#7A7A82"), (-26, -116), (26, -62), k=0.2, w=1.0)
    for k in range(7):
        circle(ctx, -22 + 7.3 * k, -66, 4, hexc("#6A2A14"))
    _short_beard(ctx, hexc("#E8E8EC"), hexc("#7A7E88"))
    _moustache(ctx, hexc("#B8BCC4"), curl=0.4)
    for k in range(3):
        line(ctx, [(-22, -44 + 7 * k), (22, -44 + 7 * k)], hexc("#FFF6E8"), 3.0)
    circle(ctx, 0, -37, 4, hexc("#D81E24"))


def head_sanjay(ctx, t):
    """Sanjay: round white pagdi with a gold band, neat dark moustache, sandal tilak."""
    _moustache(ctx, hexc("#1A100C"), curl=0.2)
    form(ctx, [(-56, -18), (-58, -60), (-36, -94), (0, -102), (36, -94), (58, -60), (56, -18), (30, -34), (0, -38), (-30, -34)],
         hexc("#FFFDF4"), hexc("#B8B2A0"), (-50, -90), (50, -20), k=0.15, w=1.4)
    line(ctx, [(-56, -34), (0, -46), (56, -34)], GOLD, 6)
    gem(ctx, 0, -56, 5, hexc("#2E7EDC"))
    line(ctx, [(0, -40), (0, -20)], hexc("#F2B84B"), 4)


def head_dhrita(ctx, t):
    """Dhritarashtra: tall crown, grey beard, eyes closed (born blind) - lids drawn over the eyes."""
    light, base, dark = DHRITA_SKIN
    for d in (-1, 1):
        form(ctx, [(d * 8, -12), (d * 32, -12), (d * 32, 8), (d * 8, 8)], mix(base, light, 0.6), mix(base, dark, 0.2), (0, -12), (0, 8), k=0.3, w=0)
        ctx.move_to(d * 8, 1)
        ctx.curve_to(d * 14, 6, d * 26, 6, d * 31, 0)
        stroke(ctx, hexc("#2A1410"), 2.4)
    _short_beard(ctx, hexc("#C8C8CC"), hexc("#6A6A72"))
    _moustache(ctx, hexc("#A8A8AE"), curl=0.6)
    m.fringe(ctx, hexc("#B8B8BC"), hexc("#5A5A62"))
    m.mukut(ctx, h=120, stone="#7A4AAE")


def head_bhima(ctx, t):
    """Bhima: thick black curled moustache, side-whiskers, a small gold mukut with a green stone, big ear rings."""
    for d in (-1, 1):
        form(ctx, [(d * 42, -6), (d * 50, 18), (d * 42, 44), (d * 34, 16)], hexc("#2A1A16"), hexc("#0A0604"), (-50, -6), (50, 44), w=0.6)
        ctx.new_sub_path()
        ctx.arc(d * 50, 34, 11, 0, math.tau)
        stroke(ctx, GOLD_L, 5)
    _moustache(ctx, hexc("#0E0806"), curl=2.0, w=1.4)
    m.fringe(ctx, hexc("#2A1A16"), hexc("#0A0604"))
    m.mukut(ctx, h=82, stone="#2E9E5A")


p.CAST.update({
    "drona": (DRONA_SKIN, p.SARI, p.BLOUSE),
    "sanjay": (SANJAY_SKIN, p.SARI, p.BLOUSE),
    "dhrita": (DHRITA_SKIN, p.SARI, p.BLOUSE),
    "bhima": (BHIMA_SKIN, p.SARI, p.BLOUSE),
})
p.HEADS.update({"drona": head_drona, "sanjay": head_sanjay, "dhrita": head_dhrita, "bhima": head_bhima})

# ============================================================ poses (elbow, wrist, elbow, wrist), screen-left arm first
REINS = ((-128, -600), (-196, -640), (120, -600), (40, -630))       # Krishna holds the reins toward the horses
CONCH_UP = ((-126, -570), (-110, -464), (150, -720), (150, -860))   # conch raised high in the right hand
POINT_UP = ((-126, -570), (-110, -464), (150, -690), (190, -820))   # finger raised: the command
BLESS_J = ((-126, -570), (-110, -464), (136, -610), (150, -748))
REACH = ((-126, -570), (-110, -464), (160, -600), (250, -560))      # hand out to the fallen friend
BOW_J = ((-122, -565), (-145, -455), (130, -560), (150, -440))      # bow held at the side
SPEAK = ((-126, -570), (-110, -464), (140, -600), (200, -660))      # Sanjay's open hand, telling
GRIP = ((-120, -566), (-60, -470), (120, -566), (60, -470))         # king's hands on the armrests
GADA_J = ((-126, -570), (-110, -464), (140, -640), (130, -760))     # gada on the shoulder
CHEER = ((-150, -640), (-170, -800), (150, -640), (170, -800))


def krishna(ctx, x, s, t, joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, pose="stand", look=0.0, halo=0.0, feet=FG, a=1.0):
    m.krishna(ctx, x, feet, s, t, pose=pose, joints=joints, kinds=kinds, flip=flip, front=front, look=look, halo=halo, a=a)


def arjun(ctx, x, s, t, mood="calm", down=0.0, pose="stand", shiver=0.0, flip=False, feet=FG, **kw):
    m.arjun(ctx, x, feet, s, t, pose=pose, mood=mood, down=down, shiver=shiver, flip=flip, **kw)


def bhishma(ctx, x, s, t, flip=False):
    m.arjun(ctx, x, FG, s, t, pose="stand", mood="calm", flip=flip, who="bhishma")


def drona(ctx, x, s, t, mood="firm", joints=BOW_J, flip=False):
    purush(ctx, x, FG, s, t, "drona", mood=mood, robe=DRONA_ROBE, border=hexc("#7A1A0A"), joints=joints, kinds=("fist", "relaxed"), flip=flip,
           front=lambda c: bow(c, 156, -470, 0.9))


def duryodhan(ctx, x, s, t, mood="anger", joints=None, flip=False):
    purush(ctx, x, FG, s, t, "duryodhan", mood=mood, joints=joints, kinds=("fist", "fist"), flip=flip)


def sanjay(ctx, x, s, t, mood="sad", joints=SPEAK, flip=False, talk=False):
    purush(ctx, x, FG, s, t, "sanjay", mood=mood, robe=SANJAY_ROBE, border=GOLD_L, joints=joints, kinds=("relaxed", "open"), flip=flip, talk=talk)


def dhrita(ctx, x, s, t, mood="calm", flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "dhrita", mood=mood, robe=DHRITA_ROBE, border=GOLD, joints=GRIP, kinds=("fist", "fist"), flip=flip, down=True)


def bhima(ctx, x, s, t, mood="firm", joints=GADA_J, flip=False, front=None):
    purush(ctx, x, FG, s, t, "bhima", mood=mood, robe=BHIMA_ROBE, border=GOLD, joints=joints, kinds=("relaxed", "fist"), flip=flip,
           front=front if front is not None else (lambda c: gada(c, 130, -760, 0.9, -0.5)))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 300 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1130 * s, 2 * w, 1130 * s + 30))


# ============================================================ props
def bow(ctx, x, y, s=1.0, ang=0.0, glow_a=0.0):
    """Gandiv: a tall recurved bow centred at (x, y), string on the left."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 20, 0, 280, GOLD_A, 0.5 * glow_a)
    line(ctx, [(-10, -250), (-10, 250)], hexc("#FFF6D8"), 2.4)
    for w, c in ((20, hexc("#261408")), (12, hexc("#8A4E1E")), (4, hexc("#D8A050"))):
        ctx.move_to(-10, -250)
        ctx.curve_to(40, -230, 30, -120, 60, -60)
        ctx.curve_to(80, -20, 80, 20, 60, 60)
        ctx.curve_to(30, 120, 40, 230, -10, 250)
        stroke(ctx, c, w)
    form(ctx, [(52, -34), (76, -30), (76, 30), (52, 34)], GOLD_L, GOLD_D, (52, -34), (76, 34), w=1.0)
    for ty in (-250, 250):
        circle(ctx, -10, ty, 9, GOLD_L)
    ctx.restore()


def conch(ctx, x, y, s=1.0, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-60, 0), (-40, -40), (10, -52), (60, -30), (70, 0), (50, 26), (0, 40), (-40, 26)], hexc("#FFFDF4"), hexc("#B8A890"),
         (-50, -50), (60, 40), k=0.2, w=1.6, blobs=[(10, -20, 30, 14, hexc("#FFD8C8"), 0.6)])
    for k in range(3):
        ctx.new_sub_path()
        ctx.arc(40, -4, 10 + 8 * k, -1.8, 1.2)
        stroke(ctx, hexc("#C8A888"), 2.2, 0.8)
    line(ctx, [(-60, 0), (-80, -4)], GOLD_D, 8)
    ctx.restore()


def gada(ctx, x, y, s=1.0, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    line(ctx, [(0, 0), (0, 260)], hexc("#6A3A10"), 16)
    line(ctx, [(0, 0), (0, 260)], GOLD_D, 6)
    form(ctx, [(-56, -10), (-50, -70), (0, -110), (50, -70), (56, -10), (0, 24)], GOLD_L, GOLD_D, (-50, -100), (50, 20), k=0.2, w=1.6,
         blobs=[(-20, -60, 20, 26, (1, 1, 1), 0.5)])
    for k in range(3):
        line(ctx, [(-52, -30 - 24 * k), (52, -30 - 24 * k)], GOLD_D, 3, 0.8)
    ctx.restore()


def sound_rings(ctx, x, y, u, col=(1.0, 0.95, 0.75)):
    if u <= 0 or u >= 1:
        return
    for k in range(3):
        q = clamp(u * 1.4 - k * 0.2)
        if q <= 0 or q >= 1:
            continue
        ctx.new_sub_path()
        ctx.arc(x, y, 60 + 380 * q, -2.6, -0.5)
        stroke(ctx, col, 14 * (1 - q), 0.9 * (1 - q))


def horse(ctx, x, y, s, tq, gallop=0.0, seed=0):
    """A white chariot horse in profile facing left; (x, y) = hooves line under the chest."""
    ph = tq * 9 + seed
    ctx.save()
    ctx.translate(x, y - 8 * gallop * abs(math.sin(ph)))
    ctx.scale(s, s)
    W1, W2 = hexc("#FFFDF6"), hexc("#B8B4AC")
    for k, (lx, sgn) in enumerate(((-110, 1), (-80, -1), (90, -1), (120, 1))):      # legs
        sw = gallop * 0.5 * math.sin(ph + k * 1.4) * sgn
        kx, ky = lx + 70 * math.sin(sw) * 0.3, -150
        fx, fy = lx + 150 * math.sin(sw), 0
        line(ctx, [(lx, -230), (kx, ky), (fx, fy)], W2, 26)
        line(ctx, [(lx, -230), (kx, ky), (fx, fy)], W1, 18)
        circle(ctx, fx, fy, 12, hexc("#4A3A2A"))
    form(ctx, [(-170, -300), (-120, -350), (60, -350), (170, -320), (190, -250), (150, -200), (-120, -200), (-180, -240)],
         W1, W2, (-150, -350), (150, -200), k=0.2, w=1.6, blobs=[(-40, -320, 80, 20, (1, 1, 1), 0.6)])
    form(ctx, [(-150, -320), (-210, -430), (-250, -470), (-300, -450), (-320, -420), (-270, -400), (-230, -330), (-170, -260)],
         W1, W2, (-300, -470), (-150, -260), k=0.2, w=1.6)                          # neck + head
    circle(ctx, -270, -445, 6, hexc("#1A1410"))
    for k in range(6):                                                              # mane
        mx, my = -200 + 12 * k, -440 + 22 * k
        line(ctx, [(mx, my), (mx + 30, my - 20 + 6 * math.sin(ph + k))], hexc("#D8D0C0"), 8)
    ctx.move_to(170, -300)
    ctx.curve_to(240, -290 + 20 * math.sin(ph), 250, -220, 230, -170)
    stroke(ctx, hexc("#D8D0C0"), 14)
    line(ctx, [(-250, -440), (-160, -330), (60, -330)], hexc("#C8283A"), 7)        # harness
    line(ctx, [(-40, -350), (-40, -200)], GOLD, 10)
    ctx.restore()


def hanuman_flag(ctx, x, y, tq, s=1.0):
    """Arjun's kapi-dhvaja: a saffron pennant with a white Hanuman emblem, on the tall chariot pole top (x, y)."""
    wv = 16 * math.sin(tq * 4)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    shape(ctx, [(0, 0), (240, 30 + wv), (200, 90), (250, 150 - wv), (0, 170)], "#F08A1E", lift=(5, 6), edge=2)
    disc_s(ctx, 92, 70, 26, "#FFF6E0", lift=(2, 3), edge=1.2)                       # head
    shape(ctx, [(70, 96), (116, 96), (124, 150), (62, 150)], "#FFF6E0", lift=(2, 3), edge=1.2)
    ctx.move_to(120, 140)
    ctx.curve_to(170, 150, 170, 90, 146, 84)
    stroke(ctx, (1, 0.97, 0.88), 6)
    line(ctx, [(64, 110), (40, 76)], (1, 0.97, 0.88), 8)                            # raised mountain arm
    disc_s(ctx, 36, 64, 16, "#FFF6E0", lift=(2, 3), edge=1.2)
    ctx.restore()


def rath_back(ctx, X, tq, s=1.0):
    """Behind the riders: the tall dhvaja pole with Hanuman's flag and the back panel of the car."""
    line(ctx, [(X + 330 * s, FG - 300 * s), (X + 330 * s, FG - 1250 * s)], hexc("#4A2A10"), 14 * s)
    line(ctx, [(X + 330 * s, FG - 300 * s), (X + 330 * s, FG - 1250 * s)], GOLD_D, 6 * s)
    hanuman_flag(ctx, X + 330 * s, FG - 1250 * s, tq, s)
    shape(ctx, [(X + 240 * s, FG - 520 * s), (X + 360 * s, FG - 560 * s), (X + 380 * s, FG - 200 * s), (X + 240 * s, FG - 200 * s)], "#8A4A1E", lift=(6, 8))


def rath_front(ctx, X, tq, s=1.0, spin=0.0):
    """In front of the riders: the carved gold-trimmed railing, the prow, the yoke pole and the big wheel."""
    line(ctx, [(X - 330 * s, FG - 160 * s), (X - 900 * s, FG - 400 * s)], hexc("#5A3010"), 20 * s)
    shape(ctx, [(X - 420 * s, FG - 420 * s), (X - 300 * s, FG - 400 * s), (X + 380 * s, FG - 400 * s), (X + 380 * s, FG - 80 * s),
                (X - 330 * s, FG - 80 * s), (X - 460 * s, FG - 260 * s)], "#A8602A", lift=(8, 10))
    for k in range(6):
        cx = X - 260 * s + 120 * k * s
        disc_s(ctx, cx, FG - 250 * s, 34 * s, "#D8A040", lift=(3, 4), edge=1.5)
        for j in range(8):
            an = j * math.tau / 8
            circle(ctx, cx + 22 * s * math.cos(an), FG - 250 * s + 22 * s * math.sin(an), 5 * s, hexc("#C8283A"))
    line(ctx, [(X - 420 * s, FG - 412 * s), (X + 380 * s, FG - 412 * s)], GOLD, 12 * s)
    line(ctx, [(X - 330 * s, FG - 90 * s), (X + 380 * s, FG - 90 * s)], GOLD, 10 * s)
    wx, wy, r = X + 170 * s, FG + 10 * s, 220 * s
    disc_s(ctx, wx, wy, r, "#6A3A14", lift=(8, 10))
    disc_s(ctx, wx, wy, r - 26 * s, "#2A1408", lift=(0, 0), edge=0)
    for k in range(12):
        an = spin + k * math.tau / 12
        line(ctx, [(wx, wy), (wx + (r - 26 * s) * math.cos(an), wy + (r - 26 * s) * math.sin(an))], hexc("#C89A50"), 9 * s)
    disc_s(ctx, wx, wy, 40 * s, "#E8B84A", lift=(3, 4), edge=1.5)


def horses(ctx, X, tq, s=1.0, gallop=0.0):
    for i, (dx, dy, sc) in enumerate(((-1000, -30, 0.95), (-880, 20, 1.0))):
        horse(ctx, X + dx * s, FG + dy * s, sc * s, tq, gallop, seed=i * 2.1)


def scroll(ctx, x, y, u, tq):
    """Palm-leaf scroll unrolling sideways (u 0..1) with the verse of Gita 2.37."""
    if u <= 0:
        return
    w = 820 * u
    glow(ctx, x, y, 520, GOLD_A, 0.45 * u)
    box(ctx, x - w / 2, y - 140, w, 280, "#F6E6B8", lift=(10, 12))
    for d in (-1, 1):
        disc_s(ctx, x + d * w / 2, y, 30, "#A8602A", lift=(5, 6), edge=1.5)
        line(ctx, [(x + d * w / 2, y - 160), (x + d * w / 2, y + 160)], hexc("#6A3A10"), 22)
    if u > 0.7:
        a = clamp((u - 0.7) / 0.3)
        text(ctx, "TASMAD UTTISHTHA KAUNTEYA", x, y - 30, 50, hexc("#5A2A08"), font=CAPTION_FONT, bold=False, a=a)
        text(ctx, "GEETA 2.37", x, y + 60, 60, hexc("#C8381E"), font=CAPTION_FONT, bold=False, a=a)


def cross(ctx, x, y, r, u):
    if u <= 0:
        return
    for sgn in (-1, 1):
        q = clamp(u * 2 - (0 if sgn < 0 else 1))
        if q <= 0:
            continue
        x0, y0 = x - r, y - r * sgn
        line(ctx, [(x0, y0), (lerp(x0, x + r, q), lerp(y0, y + r * sgn, q))], hexc("#7A0A10"), 34)
        line(ctx, [(x0, y0), (lerp(x0, x + r, q), lerp(y0, y + r * sgn, q))], hexc("#E8202A"), 22)


# ============================================================ paper worlds
def kuru(ctx, tq, warm=0.0):
    """Kurukshetra at dawn: two armies on the plain - Pandava banners left, Kaurava right - with elephants,
    chariots, spear forests, dust in the air."""
    sky = tuple(mix(hexc(a), hexc(b), warm) for a, b in zip(("#2A1A30", "#5A2A3A", "#A2463E", "#D8743E", "#F2A850"),
                                                           ("#3A4A7A", "#7A8AB8", "#F0B07A", "#FFD08A", "#FFE6A8")))
    pc.paper_sky(ctx, sky, seed=11, top=110, span=880)
    glow(ctx, 540, 900, 340, hexc("#FFD27A"), 0.5)
    pc.disc(ctx, 540, 900, 96, "#FFD27A")
    pc.torn_layer(ctx, 1000, "#5A3040", seed=12, amp=30, jag=4)
    for side, x0, x1, cols in ((-1, -80, 470, ("#2E6AB8", "#F08A1E", "#FFF2D0")), (1, 610, 1160, ("#C8281E", "#2A1A1A", "#E8A020"))):
        r = random.Random(13 + side)
        for i in range(14):                                  # spear forest
            x = r.uniform(x0, x1)
            line(ctx, [(x, 1060), (x + 6 * side, 900 - r.uniform(0, 60))], hexc("#2A1418"), 3)
        for i in range(5):                                   # banners
            x = x0 + (x1 - x0) * (i + 0.5) / 5
            h = 210 + 40 * (i % 2)
            line(ctx, [(x, 1060), (x, 1060 - h)], hexc("#2A1418"), 5)
            wv = 10 * math.sin(tq * 4 + i)
            shape(ctx, [(x, 1060 - h), (x - side * 90, 1060 - h + 20 + wv), (x, 1060 - h + 50)], cols[i % 3], lift=(3, 4), edge=1.5)
        for i in range(2):                                   # elephants with howdahs
            ex = x0 + 120 + 260 * i
            ctx.save()
            ctx.translate(ex, 1070)
            if side > 0:
                ctx.scale(-1, 1)
            shape(ctx, [(-90, 0), (-100, -90), (-60, -130), (60, -130), (100, -90), (110, -40), (130, 20), (110, 30), (90, -20), (80, 0)],
                  "#6A5A64", lift=(4, 5), edge=1.5)
            box(ctx, -60, -190, 110, 60, cols[1], lift=(3, 4), edge=1.5)
            ctx.restore()
    pc.torn_layer(ctx, 1080, "#7A4A34", seed=14, amp=14, jag=4)
    for k in range(4):
        hx = (tq * 50 + k * 330) % (W + 600) - 300
        soft(ctx, hx, 1120 + 50 * k, 320, 60, hexc("#E8B878"), 0.22)
    pc.torn_layer(ctx, 1240, "#A06A3E", seed=15, amp=12, jag=4, shadow=0.35)
    for k in range(6):
        line(ctx, [(k * 220 - 60, 1500), (k * 220 + 120, 1520)], hexc("#7A4A24"), 6, 0.6)
    pc.torn_layer(ctx, 1600, "#7A4A28", seed=16, amp=10, jag=5, shadow=0.35)


def kaurava_line(ctx, tq):
    """The Kaurava front seen from Arjun's chariot: a blood-red dusk sky, Bhishma's tala (palm-tree) banner,
    Duryodhan's naga banner, rows of helmets and spears, elephants behind."""
    pc.paper_sky(ctx, (hexc("#1A0A14"), hexc("#4A1020"), hexc("#8A2A26"), hexc("#C8582E")), seed=21, top=110, span=880)
    r = random.Random(22)
    for i in range(4):
        ex = 60 + 300 * i
        shape(ctx, [(ex - 110, 1000), (ex - 120, 880), (ex - 70, 830), (ex + 80, 830), (ex + 120, 890), (ex + 130, 960), (ex + 150, 1020),
                    (ex + 120, 1030), (ex + 100, 980), (ex + 90, 1000)], "#3A2A34", lift=(4, 5), edge=1.5)
    for (bx, emblem, col) in ((250, "tala", "#F2F2F6"), (560, "kalash", "#F2B84B"), (850, "naga", "#C8281E")):
        line(ctx, [(bx, 1100), (bx, 380)], hexc("#2A1418"), 8)
        wv = 12 * math.sin(tq * 3.5 + bx)
        shape(ctx, [(bx, 390), (bx + 200, 410 + wv), (bx + 170, 470), (bx + 210, 540 - wv), (bx, 560)], col, lift=(5, 6), edge=2)
        cx, cy = bx + 90, 475
        if emblem == "tala":                                 # palm tree
            line(ctx, [(cx, cy + 60), (cx, cy - 20)], hexc("#5A3A20"), 8)
            for k in range(6):
                an = -math.pi / 2 + (k - 2.5) * 0.45
                line(ctx, [(cx, cy - 20), (cx + 50 * math.cos(an), cy - 20 + 40 * math.sin(an) + 20)], hexc("#2E7A3A"), 9)
        elif emblem == "naga":                               # hooded serpent
            ctx.move_to(cx - 10, cy + 60)
            ctx.curve_to(cx + 40, cy + 30, cx - 40, cy + 10, cx, cy - 20)
            stroke(ctx, hexc("#1A1A1A"), 12)
            disc_s(ctx, cx, cy - 34, 22, "#1A1A1A", lift=(2, 2), edge=1)
        else:                                                # Drona's altar-pot emblem
            disc_s(ctx, cx, cy + 20, 34, "#8A4A1E", lift=(2, 3), edge=1.2)
            box(ctx, cx - 14, cy - 30, 28, 24, "#8A4A1E", lift=(2, 3), edge=1.2)
    pc.torn_layer(ctx, 1080, "#3A1A1A", seed=23, amp=12, jag=4)
    for row in range(2):                                     # helmets and spears
        for i in range(16):
            x = i * 72 + (36 if row else 0) - 20
            y = 1150 + 50 * row
            line(ctx, [(x + 20, y), (x + 26, y - 200)], hexc("#C8C0B0"), 3)
            ctx.arc(x, y - 40, 24, math.pi, 0)
            ctx.rectangle(x - 30, y - 40, 60, 90)
            rgba(ctx, hexc(("#2A0A10", "#1A0608")[row]))
            ctx.fill()
            circle(ctx, x, y - 66, 6, GOLD)
    pc.torn_layer(ctx, 1300, "#5A2A1E", seed=24, amp=10, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1600, "#3A1A12", seed=25, amp=10, jag=5, shadow=0.35)


def rath_sky(ctx, tq, dawn=0.0, dark=0.0):
    """Background for the chariot close shots: dawn sky over the plain with far banners."""
    sky = tuple(mix(mix(hexc(a), hexc(b), dawn), hexc("#140A12"), dark) for a, b in
                zip(("#3A1A2A", "#6A2A3A", "#A84A3A", "#E08A4A"), ("#4A6AA8", "#9AB0D8", "#FFC88A", "#FFE6A8")))
    pc.paper_sky(ctx, sky, seed=31, top=110, span=900)
    sun_y = lerp(1000, 760, dawn)
    glow(ctx, 860, sun_y, 300, hexc("#FFD27A"), 0.5 * (1 - dark))
    pc.disc(ctx, 860, sun_y, 84, "#FFD27A", a=1 - 0.6 * dark)
    pc.torn_layer(ctx, 1080, mix(hexc("#5A3040"), hexc("#1A0E14"), dark), seed=32, amp=24, jag=4)
    for i in range(9):
        x = 40 + 130 * i
        line(ctx, [(x, 1110), (x, 960 - 30 * (i % 3))], hexc("#2A1418"), 4)
        shape(ctx, [(x, 960 - 30 * (i % 3)), (x + 60, 975 - 30 * (i % 3) + 6 * math.sin(tq * 4 + i)), (x, 1000 - 30 * (i % 3))],
              ("#C8281E", "#F08A1E", "#2E6AB8")[i % 3], lift=(2, 3), edge=1)
    pc.torn_layer(ctx, 1150, mix(hexc("#8A5A3A"), hexc("#2A1810"), dark), seed=33, amp=14, jag=4)
    pc.torn_layer(ctx, 1500, mix(hexc("#6A4026"), hexc("#20140C"), dark), seed=34, amp=10, jag=5, shadow=0.35)


def sabha(ctx, tq, vision=0.0):
    """Hastinapur: dark maroon hall, carved pillars, hanging lamps, curtains, the gold throne's high back."""
    ctx.set_source_rgb(*hexc("#2A0E14"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for i in range(7):
        x = -60 + 200 * i
        shape(ctx, [(x - 60, 300), (x + 60, 300), (x + 50, 1300), (x - 50, 1300)], "#4A1A20", lift=(0, 0), edge=0)
    for px in (90, 990):
        box(ctx, px - 50, 360, 100, 960, "#C89A5E", lift=(8, 10))
        box(ctx, px - 74, 330, 148, 50, "#E8C88E", lift=(6, 8))
        for k in range(6):
            line(ctx, [(px - 50, 440 + 150 * k), (px + 50, 440 + 150 * k)], hexc("#8A6030"), 5, 0.8)
    for d in (-1, 1):
        cx = 540 + d * 330
        sw = 8 * math.sin(tq * 1.2 + d)
        shape(ctx, [(cx - 90, 200), (cx + 90, 200), (cx + 60 + sw, 1000), (cx - 70 + sw, 1000)], "#6A1426", lift=(6, 8), edge=1.5)
    for lx in (240, 840):
        sw = 6 * math.sin(tq * 1.6 + lx)
        line(ctx, [(lx, 0), (lx + sw, 380)], hexc("#C8A860"), 3)
        glow(ctx, lx + sw, 410, 160, GOLD_A, 0.4)
        disc_s(ctx, lx + sw, 410, 28, "#F3CD72", lift=(3, 4), edge=1.2)
    # the throne back with a chhatra above
    line(ctx, [(380, 560), (380, 300)], GOLD_D, 6)
    _CTX = ctx
    slab(ctx, lambda: (_CTX.move_to(240, 330), _CTX.curve_to(300, 250, 460, 250, 520, 330), _CTX.close_path()), "#F6F2E8", lift=(5, 6))
    slab(ctx, lambda: (_CTX.move_to(220, 1320), _CTX.line_to(220, 700), _CTX.curve_to(220, 520, 540, 520, 540, 700), _CTX.line_to(540, 1320),
                       _CTX.close_path()), "#E8B84A", lift=(8, 10))
    disc_s(ctx, 380, 640, 46, "#C8283A", lift=(3, 4), edge=1.5)
    pc.torn_layer(ctx, 1320, "#5A2A1E", seed=41, amp=6, jag=3, shadow=0.4)
    pc.torn_layer(ctx, 1640, "#3A1610", seed=42, amp=8, jag=4, shadow=0.4)


def throne_front(ctx, x=380):
    """Armrests (lion heads) and the seat front, drawn over the king so he reads as seated."""
    box(ctx, x - 190, 1330, 380, 330, "#D8A040", lift=(8, 10))
    for d in (-1, 1):
        box(ctx, x + d * 170 - 30, 1180, 60, 200, "#E8B84A", lift=(6, 8))
        disc_s(ctx, x + d * 170, 1170, 40, "#F6C65A", lift=(4, 5), edge=1.5)
        circle(ctx, x + d * 170 - 10, 1162, 5, hexc("#3A1A08"))
        circle(ctx, x + d * 170 + 10, 1162, 5, hexc("#3A1A08"))
    for k in range(5):
        gem(ctx, x - 140 + 70 * k, 1440, 10, hexc(("#C8283A", "#2E9E5A", "#2E7EDC")[k % 3]))
    line(ctx, [(x - 190, 1340), (x + 190, 1340)], GOLD_L, 8)


def vision_disc(ctx, x, y, r, tq, a=1.0):
    """Sanjay's divya drishti: a glowing round window onto the battlefield, the fallen Arjun in the chariot."""
    if a <= 0:
        return
    ctx.push_group()
    glow(ctx, x, y, r * 1.6, GOLD_A, 0.6)
    ctx.save()
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, math.tau)
    ctx.clip()
    ctx.translate(x, y)
    sc = r / 520
    ctx.scale(sc, sc)
    ctx.translate(-560, -1250)
    rath_sky(ctx, tq, dark=0.2)
    rath_back(ctx, X0, tq)
    arjun(ctx, X0 + 60, 1.0, tq, mood="fear", down=1.0, tear=0.8)
    rath_front(ctx, X0, tq)
    ctx.restore()
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, math.tau)
    stroke(ctx, GOLD_L, 14)
    ctx.new_sub_path()
    ctx.arc(x, y, r + 12, 0, math.tau)
    stroke(ctx, pc.PAPER, 6)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def cosmos(ctx, tq, a=1.0):
    pc.paper_sky(ctx, (hexc("#0A0A24"), hexc("#1A1A4A"), hexc("#3A2A6A"), hexc("#8A5A6A"), hexc("#E8A050")), seed=51, top=110, span=1200)
    pc.rays(ctx, 540, 820, 24, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.1, a=0.3 * a)
    r = random.Random(5)
    for _ in range(40):
        sx, sy = r.uniform(0, W), r.uniform(100, 1300)
        circle(ctx, sx, sy, r.uniform(2, 5), (1, 0.96, 0.85), 0.5 + 0.5 * math.sin(tq * 3 + sx))
    for k, rr in enumerate((220, 330, 440)):
        ctx.save()
        ctx.translate(540, 820)
        ctx.rotate(tq * (0.3 - 0.2 * k))
        for j in range(12):
            an = j * math.tau / 12
            circle(ctx, rr * math.cos(an), rr * math.sin(an), 7, GOLD_L, 0.8)
        ctx.restore()
        ctx.new_sub_path()
        ctx.arc(540, 820, rr, 0, math.tau)
        stroke(ctx, GOLD_A, 3, 0.35)
    pc.torn_layer(ctx, 1420, "#2A1A3A", seed=52, amp=14, jag=4)


# ============================================================ the chariot set, assembled
def chariot_shot(ctx, tq, arjun_fn, krishna_fn, dawn=0.0, dark=0.0, spin=0.0, gallop=0.0, X=X0, sky=True):
    """Close chariot set: sky, pole + flag, horses at the left, Krishna at the front, Arjun behind, railing, wheel.
    arjun_fn(x) / krishna_fn(x) draw the riders (as pieces) at their x."""
    if sky:
        rath_sky(ctx, tq, dawn=dawn, dark=dark)
    rath_back(ctx, X, tq)
    horses(ctx, X, tq, gallop=gallop)
    krishna_fn(X - KD)
    arjun_fn(X + AD)
    rath_front(ctx, X, tq, spin=spin)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: Arjun close in his chariot, Gandiv tall at his side, Krishna's shoulder at the left edge. On GIRAAKAR
    the bow slips from his hand and tumbles out of frame (shake); on BAITH he sinks down behind the railing."""

    def beats(self, d):
        return {"g": self.cue("GIRAAKAR", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["g"], "whoosh"), (b["g"] + 0.45, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fall = _ease((tq - b["g"]) / 0.7)
        sink = _ease((tq - b["g"] - 0.5) / 0.6)
        sx, sy = pc.shake(tq, b["g"] + 0.45, amp=16)
        AX = X0 + AD
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(AX + 40, X0 - 110, sink), lerp(head_y(1.0) + 140, head_y(1.0) + 300, sink), lerp(1.75, 1.35, sink), k=1.0)

        def a_fn(x):
            def draw():
                arjun(ctx, x, 1.0, tq, mood="calm" if fall < 0.1 else "fear", down=sink, shiver=0.5 * fall * (1 - sink))
                if fall < 1:
                    bow(ctx, x + 150 + 120 * fall, FG - 470 + 520 * fall * fall, 1.0, ang=1.6 * fall)
            piece(ctx, draw, x, tq, s=1.0, wide=1.3, seed=1)

        chariot_shot(ctx, tq, a_fn, lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=REINS, kinds=("fist", "fist"), look=0.3), x,
                                                    tq, s=0.98, seed=3))
        ctx.restore()
        pc.pulse(ctx, (tq - b["g"] - 0.45) / 0.6, a=0.5)
        pc.label(ctx, 540, 330, ["SABSE", "BADA", "DHANURDHAR"], t - 0.05, red=("DHANURDHAR",), size=84, seed=1)
        pc.label(ctx, 540, 470, ["DHANUSH", "GIRA!"], t - b["g"], red=("GIRA!",), size=80, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Shankh(Cued):
    """Kurukshetra wide: the two armies, Bhima raises his conch at the left; on SHANKH Krishna lifts Panchajanya on the
    chariot (rings of sound, shake); on KESHAV push in on Arjun pointing ahead; the chariot rolls, wheel spinning,
    horses galloping, dust."""

    def beats(self, d):
        return {"s": self.cue("SHANKH", d * 0.3), "k": self.cue("KESHAV", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "shankh"), (b["s"] + 0.3, "boom"), (b["k"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        roll = clamp((tq - b["k"]) / max(d - b["k"], 0.5))
        blow = (tq - b["s"]) / 1.2
        sx, sy = pc.shake(tq, b["s"] + 0.3, amp=14)
        S = 0.5
        RX = lerp(760, 980, ease_in_out(roll))
        push = _ease((tq - b["k"]) / 0.8)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(560, RX - 60, push), lerp(1100, FG - 560 * S, push), lerp(1.0, 1.5, push), k=1.0)
        kuru(ctx, tq)
        piece(ctx, lambda: bhima(ctx, 170, 0.8, tq, mood="firm", joints=CONCH_UP, front=lambda c: conch(c, 150, -880, 0.8, -0.6)), 170, tq, s=0.8,
              seed=5)
        sound_rings(ctx, 170 + 120, FG - 880 * 0.8, blow + 0.2, (0.8, 1.0, 0.8))
        ctx.save()
        ctx.translate(RX, FG)
        ctx.scale(S, S)
        ctx.translate(-X0, -FG)
        gal = 1.0 if roll > 0 else 0.2
        chariot_shot(ctx, tq,
                     lambda x: piece(ctx, lambda: arjun(ctx, x, 1.0, tq, mood="calm", pose="shield"), x, tq, s=1.0, wide=1.3, seed=1),
                     lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=CONCH_UP if tq >= b["s"] and tq < b["k"] else REINS,
                                                          kinds=("fist", "fist"), look=0.2,
                                                          front=(lambda c: conch(c, 150, -880, 0.8, -0.6)) if b["s"] <= tq < b["k"] else None),
                                     x, tq, s=0.98, seed=3),
                     spin=-tq * 6 * gal, gallop=gal, sky=False)
        ctx.restore()
        sound_rings(ctx, RX + (150 - KD) * S, FG + (-880 * 0.98) * S, blow)
        pc.bits(ctx, tq, n=20, seed=7, cols=("#E8C89A", "#C8A070", "#FFF2D0"), fall=-10, drift=60, size=(5, 10), y0=1250, y1=1750, a=0.3 + 0.6 * roll)
        ctx.restore()
        pc.pulse(ctx, (tq - b["s"] - 0.3) / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
        pc.label(ctx, 540, 330, ["KURUKSHETRA"], t - 0.05, red=("KURUKSHETRA",), size=100, seed=3)
        if tq < b["k"]:
            pc.label(ctx, 540, 470, ["SHANKH", "GOONJE"], t - b["s"], size=74, bg="#FFF2D0", seed=4)
        else:
            pc.label(ctx, 540, 470, ["RATH", "BEECH", "MEIN"], t - b["k"], red=("BEECH",), size=74, bg="#FFF2D0", seed=5)
        pc.tear_in(ctx, t, col="#2A1A30")
        pc.grain(ctx)


class Saamne(Cued):
    """The Kaurava line: the camera pans in close-up Bhishma -> Drona -> Duryodhan (each lit as it is named); on UNHI
    reverse shot: Arjun in the chariot, face stricken, the bow lowered."""

    def beats(self, d):
        return {"d": self.cue("DRON", d * 0.25), "j": self.cue("JINKI", d * 0.5), "u": self.cue("UNHI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["d"], "thud"), (b["j"], "thud"), (b["u"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["u"]:
            BX, DX, YX = 140, 560, 980
            if tq < b["d"]:
                fx = lerp(BX - 20, BX + 20, clamp(tq / max(b["d"], 0.1)))
            elif tq < b["j"]:
                fx = lerp(BX + 20, DX, _ease((tq - b["d"]) / 0.5))
            else:
                fx = lerp(DX, YX, _ease((tq - b["j"]) / 0.5))
            ctx.save()
            pc.cam(ctx, fx, head_y(1.0) + 100, 2.0, k=1.0)
            kaurava_line(ctx, tq)
            piece(ctx, lambda: bhishma(ctx, BX, 1.0, tq), BX, tq, s=1.0, wide=1.3, seed=1)
            piece(ctx, lambda: drona(ctx, DX, 1.0, tq, mood="firm", joints=BOW_J), DX, tq, s=1.0, seed=2, wide=1.2)
            piece(ctx, lambda: duryodhan(ctx, YX, 1.0, tq, mood="anger", joints=((-126, -570), (-110, -464), (150, -620), (230, -640)), flip=True),
                  YX, tq, s=1.0, seed=4, wide=1.2)
            pc.bits(ctx, tq, n=14, seed=9, cols=("#FF8A50", "#3A1A1A", "#E8C89A"), fall=40, drift=60, size=(4, 8), a=0.6)
            ctx.restore()
            if tq < b["d"]:
                pc.label(ctx, 540, 330, ["PITAMAH", "BHISHMA"], t - 0.05, red=("BHISHMA",), size=90, seed=6)
            elif tq < b["j"]:
                pc.label(ctx, 540, 330, ["GURU", "DRON"], t - b["d"], red=("DRON",), size=100, seed=7)
            else:
                pc.label(ctx, 540, 330, ["APNE", "HI", "BHAI"], t - b["j"], red=("APNE",), size=96, seed=8)
        else:
            u = tq - b["u"]
            AX = X0 + AD
            ctx.save()
            pc.cam(ctx, AX + 30, head_y(1.0) + 80, lerp(1.7, 1.9, clamp(u / 1.2)), k=1.0)
            chariot_shot(ctx, tq,
                         lambda x: piece(ctx, lambda: (arjun(ctx, x, 1.0, tq, mood="fear", shiver=0.3, tear=clamp(u)),
                                                       bow(ctx, x + 150, FG - 440, 1.0, ang=0.2)), x, tq, s=1.0, wide=1.3, seed=1),
                         lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=REINS, kinds=("fist", "fist"), look=0.4), x, tq, s=0.98, seed=3),
                         dark=0.3)
            ctx.restore()
            pc.pulse(ctx, u / 0.7, a=0.5)
            pc.label(ctx, 540, 330, ["UNHI", "PAR", "BAAN?"], u, red=("BAAN?",), size=100, seed=9)
            pc.tear_in(ctx, u, col="#1A0A14")
        pc.tear_in(ctx, t, col="#1A0A14")
        pc.grain(ctx)


class Toot(Cued):
    """Chariot two-shot: on PHISAL Gandiv slides from Arjun's hand and drops; KAANPNE he shivers; GOVIND close on his
    wet eyes; BAITH he sinks behind the railing, Krishna turns and reaches back to him."""

    def beats(self, d):
        return {"p": self.cue("PHISAL", d * 0.1), "k": self.cue("KAANPNE", d * 0.3), "g": self.cue("GOVIND", d * 0.5), "b": self.cue("BAITH", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["p"] + 0.2, "whoosh"), (b["p"] + 0.7, "thud"), (b["g"], "shimmer"), (b["b"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fall = _ease((tq - b["p"] - 0.1) / 0.7)
        shiv = clamp((tq - b["k"]) * 2) * (1 - _ease((tq - b["b"]) / 0.6))
        sink = _ease((tq - b["b"]) / 0.6)
        sx, sy = pc.shake(tq, b["p"] + 0.7, amp=12)
        AX = X0 + AD
        ctx.save()
        ctx.translate(sx, sy)
        if tq < b["g"]:
            pc.cam(ctx, lerp(X0 - 40, X0, clamp(tq / max(b["g"], 0.1))), head_y(1.0) + 220, 1.15, k=1.0)
        elif tq < b["b"]:
            pc.cam(ctx, AX + 40, head_y(1.0) + 40, 1.85, k=1.0)
        else:
            pc.cam(ctx, lerp(AX, X0 - 60, sink), lerp(head_y(1.0) + 60, head_y(1.0) + 340, sink), lerp(1.85, 1.35, sink), k=1.0)

        def a_fn(x):
            def draw():
                arjun(ctx, x, 1.0, tq, mood="calm" if tq < b["k"] else "fear", down=sink, shiver=shiv, tear=clamp((tq - b["g"]) / 0.8))
                if fall < 1:
                    bow(ctx, x + 150 + 60 * fall, FG - 470 + 260 * fall, 1.0, ang=0.4 * fall)
                else:
                    bow(ctx, x + 230, FG - 160, 1.0, ang=1.45)
            piece(ctx, draw, x, tq, s=1.0, wide=1.4, seed=1)

        turned = tq >= b["b"]
        chariot_shot(ctx, tq, a_fn,
                     lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=REACH if turned else REINS, kinds=("open", "fist") if turned else ("fist", "fist"),
                                                          look=0.5 if turned else 0.1), x, tq, s=0.98, seed=3), dark=0.25)
        ctx.restore()
        if tq < b["g"]:
            pc.label(ctx, 540, 330, ["GANDIV", "PHISLA"], t - b["p"], red=("GANDIV",), size=96, seed=10)
        elif tq < b["b"]:
            pc.label(ctx, 540, 330, ["NAHI", "LADUNGA"], t - b["g"], red=("NAHI",), size=100, seed=11)
        else:
            pc.label(ctx, 540, 330, ["RATH", "MEIN", "BAITH", "GAYE"], t - b["b"], red=("BAITH",), size=80, seed=12)
        pc.tear_in(ctx, t, col="#1A0A14")
        pc.grain(ctx)


class Sanjay(Cued):
    """Hastinapur: the glowing vision-disc fills the frame (the fallen Arjun inside); pull back to reveal Sanjay telling
    and the blind king gripping his throne; on SABKO push in on Dhritarashtra's face."""

    def beats(self, d):
        return {"n": self.cue("NETRAHEEN", d * 0.3), "s": self.cue("SABKO", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["n"], "whoosh"), (b["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        out = _ease((tq - 0.3) / max(b["n"], 0.6))
        push = _ease((tq - b["s"]) / 0.8)
        KX, SX = 380, 870
        VX, VY = 580, 720
        ctx.save()
        if push <= 0:
            pc.cam(ctx, lerp(VX, 560, out), lerp(VY, 1000, out), lerp(2.2, 1.0, out), k=1.0)
        else:
            pc.cam(ctx, lerp(560, KX, push), lerp(1000, head_y(0.98, FG) + 226 * 0.98 + 60, push), lerp(1.0, 1.75, push), k=1.0)
        sabha(ctx, tq)
        piece(ctx, lambda: dhrita(ctx, KX, 0.98, tq, mood="hope" if tq > b["s"] else "calm"), KX, tq, s=0.98, seed=2)
        throne_front(ctx, KX)
        piece(ctx, lambda: sanjay(ctx, SX, 0.98, tq, mood="sad", joints=SPEAK, flip=True, talk=tq < b["s"]), SX, tq, s=0.98, seed=4)
        vision_disc(ctx, VX, VY, 190, tq, a=1 - 0.6 * push)
        pc.bits(ctx, tq, n=16, seed=11, cols=("#FFD86A", "#FFF2D0"), fall=-30, drift=40, size=(3, 7), y0=400, y1=1000, a=0.7)
        ctx.restore()
        if tq < b["n"]:
            pc.label(ctx, 540, 300, ["HASTINAPUR"], t - 0.05, red=("HASTINAPUR",), size=90, seed=13)
        elif tq < b["s"]:
            pc.label(ctx, 540, 300, ["SANJAY", "KI", "AANKHEN"], t - b["n"], red=("SANJAY",), size=80, seed=14)
        else:
            pc.label(ctx, 540, 330, ["YODDHA", "TOOT", "GAYA?"], t - b["s"], red=("TOOT",), size=90, seed=15)
        pc.tear_in(ctx, t, col="#2A0E14")
        pc.grain(ctx)


class Garaj(Cued):
    """Krishna in close-up turns on the kneeling Arjun: on GARJE his finger goes up, rays burst, the frame shakes
    (KLAIBYAM MA SMA GAMAH / GEETA 2.3); on UTHO a two-shot: Arjun lifts his face to him."""

    def beats(self, d):
        return {"g": self.cue("GARJE", d * 0.25), "h": self.cue("HRIDAY", d * 0.5), "u": self.cue("UTHO", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["g"], "boom"), (b["g"] + 0.1, "shankh"), (b["u"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        burst = _ease((tq - b["g"]) / 0.5)
        sx, sy = pc.shake(tq, b["g"], amp=20)
        sx2, sy2 = pc.shake(tq, b["u"], amp=12)
        wide = _ease((tq - b["u"]) / 0.7)
        KX = X0 - KD
        ctx.save()
        ctx.translate(sx + sx2, sy + sy2)
        pc.cam(ctx, lerp(KX + 30, X0 - 60, wide), lerp(head_y(0.98) + 60, head_y(1.0) + 300, wide), lerp(1.85, 1.3, wide), k=1.0)
        rath_sky(ctx, tq, dark=0.35 * (1 - burst))
        if burst > 0:
            pc.rays(ctx, KX, head_y(0.98), 20, 1400, "#E8B04A", "#F3CD72", rot=tq * 0.3, a=0.45 * burst)
            glow(ctx, KX, head_y(0.98), 420, GOLD_A, 0.5 * burst)
        chariot_shot(ctx, tq,
                     lambda x: piece(ctx, lambda: arjun(ctx, x, 1.0, tq, mood="awe" if tq > b["u"] else "fear", down=1.0, tear=0.8,
                                                        look=(-0.6, -0.4)), x, tq, s=1.0, wide=1.3, seed=1),
                     lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=POINT_UP if tq >= b["g"] else REINS,
                                                          kinds=("relaxed", "open") if tq >= b["g"] else ("fist", "fist"), look=0.45,
                                                          halo=burst), x, tq, s=0.98, seed=3), sky=False)
        ctx.restore()
        pc.pulse(ctx, (tq - b["g"]) / 0.6, col=(1.0, 0.75, 0.2), a=0.5)
        if tq < b["g"]:
            pc.label(ctx, 540, 330, ["SAANTVANA", "NAHI"], t - 0.05, red=("NAHI",), size=96, seed=16)
        elif tq < b["u"]:
            pc.label(ctx, 540, 330, ["KLAIBYAM", "MA", "SMA", "GAMAH"], t - b["g"], red=("KLAIBYAM",), size=74, seed=17)
            pc.label(ctx, 540, 470, ["GEETA", "2.3"], t - b["g"] - 0.2, red=("2.3",), size=74, bg="#FFF2D0", seed=18)
        else:
            pc.label(ctx, 540, 330, ["UTHO,", "PARANTAP!"], t - b["u"], red=("UTHO,",), size=96, seed=19)
        pc.tear_in(ctx, t, col="#1A0A14")
        pc.grain(ctx)


class Raaz(Cued):
    """Golden cosmos, Krishna teaching and Arjun kneeling in namaste: a bow floats up and is struck out (NAHI), an
    army of spears floats up and is struck out; on SACH a palm-leaf scroll unrolls: TASMAD UTTISHTHA KAUNTEYA, GEETA 2.37."""

    def beats(self, d):
        return {"s": self.cue("SENA", d * 0.25), "c": self.cue("SACH", d * 0.5), "a": self.cue("NISHCHAY", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (0.6, "thud"), (b["s"] + 0.5, "thud"), (b["c"], "shankh"), (b["a"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        roll = _ease((tq - b["c"]) / 0.9)
        ctx.save()
        pc.cam(ctx, 540, lerp(880, 840, roll), lerp(1.0, 1.06, clamp(tq / max(d, 0.5))), k=1.0)
        cosmos(ctx, tq)
        piece(ctx, lambda: krishna(ctx, 680, 0.86, tq, joints=BLESS_J, kinds=("relaxed", "open"), halo=1.0, flip=True), 680, tq, s=0.86, wide=1.5, seed=3)
        piece(ctx, lambda: arjun(ctx, 340, 0.86, tq, mood="bhakti", pose="namaste", down=1.0), 340, tq, s=0.86, wide=1.3, seed=1)
        fade = 1 - roll
        if fade > 0:
            up = _ease(tq / 0.5)
            ctx.push_group()
            bow(ctx, 300, lerp(760, 590, up), 0.5, ang=0.0, glow_a=0.6)
            cross(ctx, 315, 590, 110, (tq - 0.4) / 0.4)
            if tq >= b["s"]:
                up2 = _ease((tq - b["s"]) / 0.5)
                for k in range(7):
                    x = 650 + 50 * k
                    line(ctx, [(x, lerp(820, 680, up2)), (x + 10, lerp(820, 680, up2) - 200)], hexc("#C8C0B0"), 6)
                    disc_s(ctx, x, lerp(820, 680, up2), 22, "#4A2A34", lift=(2, 3), edge=1.2)
                cross(ctx, 800, 590, 120, (tq - b["s"] - 0.4) / 0.4)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(fade)
        scroll(ctx, 540, 590, roll, tq)
        pc.bits(ctx, tq, n=24, seed=13, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-50, drift=30, size=(4, 9), a=0.8)
        ctx.restore()
        if tq < b["c"]:
            pc.label(ctx, 540, 330, ["NA", "DHANUSH,", "NA", "SENA"], t - 0.05, red=("NA",), size=80, seed=20)
        else:
            pc.label(ctx, 540, 330, ["SIRF", "SACH"], t - b["c"], red=("SACH",), size=110, seed=21)
        pc.tear_in(ctx, t, col="#0A0A24")
        pc.grain(ctx)


class Uth(Cued):
    """Dawn on the chariot: on UTHE Arjun rises from his knees (GEETA 18.73); on MOH his face clears; on GANDIV the bow
    rises from the floor into his hand (shake, gold) and Krishna, smiling, takes the reins again."""

    def beats(self, d):
        return {"u": self.cue("UTHE", d * 0.25), "m": self.cue("MOH", d * 0.5), "g": self.cue("GANDIV", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["u"], "whoosh"), (b["g"], "boom"), (b["g"] + 0.1, "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        rise = _ease((tq - b["u"]) / 0.8)
        grab = _ease((tq - b["g"]) / 0.5)
        sx, sy = pc.shake(tq, b["g"] + 0.4, amp=16)
        AX = X0 + AD
        ctx.save()
        ctx.translate(sx, sy)
        if tq < b["g"]:
            pc.cam(ctx, lerp(X0 - 40, AX + 20, rise), lerp(head_y(1.0) + 320, head_y(1.0) + 80, rise), lerp(1.3, 1.7, rise), k=1.0)
        else:
            pc.cam(ctx, lerp(AX + 20, X0 - 40, grab), lerp(head_y(1.0) + 80, head_y(1.0) + 260, grab), lerp(1.7, 1.15, grab), k=1.0)

        def a_fn(x):
            def draw():
                arjun(ctx, x, 1.0, tq, mood="calm" if tq > b["m"] else "awe", down=1 - rise, shine=clamp((tq - b["m"]) / 0.6))
                if grab <= 0:
                    bow(ctx, x + 230, FG - 160, 1.0, ang=1.45)
                else:
                    bow(ctx, x + lerp(230, 150, grab), FG - lerp(160, 470, grab), 1.0, ang=lerp(1.45, 0.0, grab), glow_a=grab)
            piece(ctx, draw, x, tq, s=1.0, wide=1.4, seed=1)

        chariot_shot(ctx, tq, a_fn,
                     lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=REINS, kinds=("fist", "fist"), look=0.4, halo=0.5 * grab), x, tq,
                                     s=0.98, seed=3), dawn=0.3 + 0.7 * rise)
        pc.bits(ctx, tq, n=22, seed=15, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-60, drift=40, size=(4, 9), a=grab)
        ctx.restore()
        pc.pulse(ctx, (tq - b["g"] - 0.4) / 0.6, col=(1.0, 0.8, 0.3), a=0.45)
        if tq < b["m"]:
            pc.label(ctx, 540, 330, ["18", "ADHYAAY", "BAAD"], t - 0.05, red=("18",), size=90, seed=22)
        elif tq < b["g"]:
            pc.label(ctx, 540, 330, ["MOH", "NASHT"], t - b["m"], red=("MOH",), size=104, seed=23)
            pc.label(ctx, 540, 470, ["GEETA", "18.73"], t - b["m"] - 0.2, red=("18.73",), size=74, bg="#FFF2D0", seed=24)
        else:
            pc.label(ctx, 540, 330, ["GANDIV", "UTHA!"], t - b["g"], red=("UTHA!",), size=104, seed=25)
        pc.tear_in(ctx, t, col="#3A1A2A")
        pc.grain(ctx)


class Ant(Cued):
    """Kurukshetra at sunrise: the chariot with Arjun (bow raised) and Krishna, Bhima cheering with his gada; takeaway,
    the question, the tease; the last frames cut back to frame 0 of the hook (loop)."""

    def beats(self, d):
        return {"t": self.cue("TOOTA", d * 0.2), "q": self.cue("AAPKO", d * 0.45), "k": self.cue("KAL", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["q"], "ghanti"), (b["k"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease((tq - b["t"]) / 0.6)
        q = _ease((tq - b["q"]) / 0.8)
        S = 0.62
        RX = 700
        ctx.save()
        pc.cam(ctx, lerp(560, 640, q), lerp(1080, FG - 520 * S, q), lerp(1.0, 1.18, q), k=1.0)
        kuru(ctx, tq, warm=1.0)
        pc.rays(ctx, 540, 900, 20, 1500, "#E8B04A", "#F3CD72", rot=tq * 0.15, a=0.15 + 0.25 * u)
        piece(ctx, lambda: bhima(ctx, 230, 0.84, tq, mood="joy", joints=CHEER, front=lambda c: gada(c, 170, -820, 0.8, 0.3)), 230, tq, s=0.84, seed=5)
        ctx.save()
        ctx.translate(RX, FG)
        ctx.scale(S, S)
        ctx.translate(-X0, -FG)
        chariot_shot(ctx, tq,
                     lambda x: piece(ctx, lambda: (arjun(ctx, x, 1.0, tq, mood="calm", pose="shield", shine=0.6),
                                                   bow(ctx, x - 150, FG - 560, 1.0, ang=0.0, glow_a=0.5 * u)), x, tq, s=1.0, wide=1.5, seed=1),
                     lambda x: piece(ctx, lambda: krishna(ctx, x, 0.98, tq, joints=BLESS_J, kinds=("relaxed", "open"), halo=0.6 + 0.4 * u, look=0.2),
                                     x, tq, s=0.98, seed=3), sky=False)
        ctx.restore()
        pc.bits(ctx, tq, n=28, seed=17, cols=("#FFD86A", "#F3CD72", "#FF9A3A", "#FFF2D0"), fall=110, drift=40, a=0.4 + 0.6 * u)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["SACH", "SUNO,", "UTHO"], t - 0.05, red=("UTHO",), size=96, seed=26)
        elif tq < b["k"]:
            pc.label(ctx, 540, 330, ["KISNE", "BACHAAYA?"], t - b["q"], red=("BACHAAYA?",), size=92, seed=27)
        else:
            pc.label(ctx, 540, 330, ["KAL:", "BURA", "SAMAY"], t - b["k"], red=("SAMAY",), size=92, seed=28)
            pc.label(ctx, 540, 470, ["GEETA", "NIYAM", "25"], t - b["k"] - 0.2, red=("25",), size=66, bg="#FFF2D0", seed=29)
        pc.tear_in(ctx, t, col="#3A4A7A")
        pc.grain(ctx)
        if t > d - 0.15:
            v = clamp((t - (d - 0.15)) / 0.15)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook, Shankh, Saamne, Toot, Sanjay, Garaj, Raaz, Uth, Ant]
SCENE_CLASSES = {"hook": Hook, "shankh": Shankh, "saamne": Saamne, "toot": Toot, "sanjay": Sanjay, "garaj": Garaj, "raaz": Raaz,
                 "uth": Uth, "ant": Ant}

UPLOAD = {
    "titles": [
        "Himmat Toote To Kya Karein? Arjun Aur Geeta 2.3 #shorts",
        "Arjun Ne Dhanush Kyon Gira Diya? Krishna Ka Jawab #shorts",
        "Sabse Bada Dhanurdhar Yuddh Se Pehle Kyon Toota? #shorts",
    ],
    "thumb_text": "DHANUSH GIR GAYA",
    "queries": ["himmat toote to kya karein", "arjun geeta", "geeta 2.3"],
    "description": (
        "Himmat toote to kya karein? Arjun aur Geeta 2.3 ka jawab — 28 Din, 28 Geeta Niyam, Day 24.\n\n"
        "Kurukshetra mein dono senaayen aamne-saamne thin. Arjun ne Krishna se kaha, rath beech mein le chalo. Saamne "
        "Pitamah Bhishma, Guru Dron aur apne hi bhai-bandhu the. Arjun ke haath se Gandiv phisal gaya, shareer kaanpne "
        "laga, aur wo rath mein baith gaye (Geeta 1.29-1.47, 2.9). Tab Krishna garje: klaibyam ma sma gamah Partha - "
        "hriday ki ye chhoti durbalta chhodo aur utho (Geeta 2.3). Athaarah adhyaay baad Arjun bole: mera moh nasht ho "
        "gaya (Geeta 18.73), aur Gandiv phir haath mein tha.\n\n"
        "Kal ka Geeta Niyam: Bura samay hamesha kyon nahi rehta.\n\n"
        "Srot: Shrimad Bhagavad Gita 1.14-1.47, 2.3, 2.9, 2.37, 18.73; Mahabharata, Bhishma Parva (Bhagavad Gita Parva) - "
        "Sanjay ne ye sab Dhritarashtra ko sunaaya.\n\n"
        "Aapko kis baat ne tootne se bachaaya? Comment mein likhiye."
    ),
    "tags": ["geeta niyam 24", "himmat toote to kya karein", "bhagavad gita 2.3", "arjun vishad yog", "krishna arjun samvad",
             "kurukshetra", "divya rahasya", "geeta updesh"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#JaiShriKrishna"],
    "pinned_comment": "Arjun jaisa yoddha bhi toot gaya tha, par sach sunkar phir utha. Aapko kis baat ne tootne se bachaaya? 🙏",
}


def thumbnail(ctx):
    tq = 0.5
    AX = X0 + AD
    ctx.save()
    pc.cam(ctx, X0 - 100, head_y(1.0) + 280, 1.6, k=1.0, ay=1150)
    rath_sky(ctx, tq, dark=0.2)
    pc.rays(ctx, X0 - KD, head_y(0.98), 20, 1400, "#E8B04A", "#F3CD72", rot=0.2, a=0.4)
    glow(ctx, X0 - KD, head_y(0.98), 380, GOLD_A, 0.45)
    rath_back(ctx, X0, tq)
    piece(ctx, lambda: krishna(ctx, X0 - KD, 0.98, tq, joints=POINT_UP, kinds=("relaxed", "open"), look=0.45, halo=0.8), X0 - KD, tq, s=0.98, seed=3)
    piece(ctx, lambda: (arjun(ctx, AX, 1.0, tq, mood="fear", down=0.6, tear=0.9, look=(-0.6, -0.3)),
                        bow(ctx, AX + 200, FG - 300, 1.0, ang=0.9)), AX, tq, s=1.0, wide=1.4, seed=1)
    rath_front(ctx, X0, tq)
    bow(ctx, AX + 150, FG - 420, 0.95, ang=0.6, glow_a=0.3)
    ctx.restore()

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
    big("DHANUSH", 205, 160, (1.0, 1.0, 1.0), 16)
    big("GIR GAYA!", 360, 150, hexc("#FF5A50"), 20)
    text(ctx, "GEETA NIYAM - DAY 24", 540, 1760, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
