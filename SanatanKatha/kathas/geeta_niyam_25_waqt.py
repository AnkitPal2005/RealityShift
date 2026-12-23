"""28 Din, 28 Geeta Niyam - Day 25: Bura Waqt Hamesha Kyun Nahi Rehta (~57 s, 9 scenes). PAPER CUT-OUT, sigma story.

Slot: Sat 26 Dec 2026 (Divya Rahasya Geeta Niyam). Day 24 ended with the tease of this rule; the episode tells it
through the Nalopakhyana (Mahabharata, Vana Parva): Raja Nal lost Nishadha at dice, lost his form, served as a
charioteer - and the very dice that ruined him gave everything back. Gita 2.14 ("agamapayino 'nityah") sits at
its centre. Rebuilt 23 Dec 2026 in the Geeta 22 / Angad look (the earlier Suman template version is replaced).

  1. hook    - Close on Raja Nal throwing the dice; his crown flies off on KAPDE; cut to the same dice glowing in his hand
  2. juaa    - Nishadha dice hall: the dark Kali shadow rises behind Nal; gold and crown slide over to brother Pushkar
  3. van     - Night forest: Nal and Damayanti in one cloth; then she sleeps under a tree and he walks away
  4. naag    - Forest fire: Nal lifts the naga Karkotaka out of the flames; the bite; his form turns dark and crooked
  5. shlok   - Golden page: AAGAMAAPAAYINO 'NITYAAH, Shri Krishna in rays; the season wheel turns sun -> snow
  6. sarathi - Ayodhya stables: Bahuk bows to Raja Rituparna, then brushes the horse, calm
  7. rath    - Sudev brings Damayanti's message; the chariot flies; under the bahera tree the king gives the dice secret
  8. kali    - Kali bursts out of Bahuk into the tree, Nal's form returns; back in the hall he wins it all back
  9. mausam  - Golden palace: Nal and Damayanti, Krishna blessing; takeaway, the question, the next-episode tease; loop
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
from core.engine import circle, ease_in_out, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, smooth, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 25 BURA WAQT HAMESHA KYUN NAHI REHTA RAJA NAL KI KATHA"
OUTPUTS = {"edge": "geeta_niyam_25_waqt_short.mp4", "files": "geeta_niyam_25_waqt_short.mp4"}
MUSIC_STYLE = "puranik"
MUSIC_BPM = 66
MUSIC_SEED = 2526
MUSIC_VOLUME = 0.13          # the user adds their own music on the phone: keep the bed modest
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 2.14: 'matra-sparshas tu kaunteya shitoshna-sukha-duhkha-dah, agamapayino 'nityas tams titikshasva "
    "bharata' - contacts of the senses that give cold and heat, pleasure and pain, come and go and do not last; "
    "endure them, O Bharata.",
    "Mahabharata, Vana Parva, Nalopakhyana (told by the sage Brihadashva to Yudhishthira in exile): Kali enters Nala; "
    "Nala loses Nishadha to his brother Pushkara at dice and goes to the forest with Damayanti in one garment; he "
    "leaves her asleep; he saves the naga Karkotaka from a forest fire and is bitten, which changes his form; as the "
    "charioteer Bahuka he serves King Rituparna of Ayodhya; Damayanti's message of a second svayamvara brings them to "
    "Vidarbha in one day; Rituparna teaches him the science of dice (akshahridaya) for the science of horses; Kali "
    "leaves Nala's body; Nala wins his kingdom back from Pushkara at dice.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Close on Raja Nal throwing dice; his crown flies off; the same dice glow in his hand",
     "vo": [("punch", [("एक राजा पासों में अपना राज्य हार गया,", "EK RAAJA PAASON MEIN APNA RAAJYA HAAR GAYA,"),
                       ("तन के कपड़े तक।", "TAN KE KAPDE TAK."),
                       ("पर वही पासे,", "PAR WAHI PAASE,"),
                       ("एक दिन सब कुछ लौटाने वाले थे।", "EK DIN SAB KUCH LAUTAANE WAALE THE.")], 0.10)]},
    {"key": "juaa", "text": "", "visual": "Nishadha dice hall: the Kali shadow rises behind Nal; gold and crown slide to Pushkar",
     "vo": [("tell", [("राजा नल के भीतर,", "RAAJA NAL KE BHEETAR,"),
                      ("कलियुग घुस चुका था।", "KALIYUG GHUS CHUKA THA."),
                      ("भाई पुष्कर से पासे खेले,", "BHAAI PUSHKAR SE PAASE KHELE,"),
                      ("हर दांव हारते गए।", "HAR DAANV HAARTE GAYE.")], 0.08)]},
    {"key": "van", "text": "", "visual": "Night forest: Nal and Damayanti in one cloth; she sleeps under a tree, he walks away",
     "vo": [("low", [("एक ही वस्त्र में,", "EK HI VASTRA MEIN,"),
                     ("दमयंती के साथ जंगल पहुंचे।", "DAMAYANTI KE SAATH JANGAL PAHUNCHE."),
                     ("कलियुग के वश में,", "KALIYUG KE VASH MEIN,"),
                     ("रात को सोती पत्नी को छोड़ चले।", "RAAT KO SOTI PATNI KO CHHOD CHALE.")], 0.08)]},
    {"key": "naag", "text": "", "visual": "Forest fire: Nal lifts the naga out of the flames; the bite; his form turns crooked",
     "vo": [("build", [("जलते जंगल में,", "JALTE JANGAL MEIN,"),
                       ("एक नाग को बचाया।", "EK NAAG KO BACHAAYA."),
                       ("नाग ने उन्हीं को डस लिया—", "NAAG NE UNHIN KO DAS LIYA—"),
                       ("और नल का रूप, कुरूप हो गया।", "AUR NAL KA ROOP, KUROOP HO GAYA.")], 0.08)]},
    {"key": "shlok", "text": "", "visual": "Golden Gita page with the verse; Krishna in rays; the season wheel turns sun to snow",
     "vo": [("awe", [("गीता में श्री कृष्ण कहते हैं—", "GEETA MEIN SHRI KRISHNA KEHTE HAIN—"),
                     ("आगमापायिनोऽनित्याः।", "AAGAMAAPAAYINO 'NITYAAH."),
                     ("सुख-दुख सर्दी-गर्मी जैसे हैं,", "SUKH-DUKH SARDI-GARMI JAISE HAIN,"),
                     ("आते हैं, जाते हैं— इन्हें सह लो।", "AATE HAIN, JAATE HAIN— INHEN SEH LO.")], 0.08)]},
    {"key": "sarathi", "text": "", "visual": "Ayodhya stables: Bahuk bows to Raja Rituparna, then brushes the horse",
     "vo": [("tell", [("बाहुक बनकर नल,", "BAAHUK BANKAR NAL,"),
                      ("अयोध्या के राजा ऋतुपर्ण के सारथी बने।", "AYODHYA KE RAAJA RITUPARN KE SAARATHI BANE."),
                      ("चुपचाप घोड़े संभाले,", "CHUPCHAAP GHODE SAMBHAALE,"),
                      ("बिना एक शिकायत।", "BINA EK SHIKAAYAT.")], 0.08)]},
    {"key": "rath", "text": "", "visual": "Sudev brings the message; the chariot flies; under the bahera tree the king teaches the dice",
     "vo": [("fast", [("दमयंती ने संदेश भेजा— कल फिर स्वयंवर है।", "DAMAYANTI NE SANDESH BHEJA— KAL PHIR SWAYAMVAR HAI."),
                      ("बाहुक ने एक दिन में, रथ विदर्भ उड़ा दिया।", "BAAHUK NE EK DIN MEIN, RATH VIDARBH UDA DIYA."),
                      ("बदले में राजा ने,", "BADLE MEIN RAAJA NE,"),
                      ("पासों का रहस्य सिखाया।", "PAASON KA RAHASYA SIKHAAYA.")], 0.08)]},
    {"key": "kali", "text": "", "visual": "Kali bursts out of Bahuk into the tree; Nal's form returns; he wins the kingdom back",
     "vo": [("punch", [("उसी पल कलियुग,", "USI PAL KALIYUG,"),
                       ("शरीर से निकल भागा।", "SHAREER SE NIKAL BHAAGA."),
                       ("नल लौटे, वही पासे फेंके—", "NAL LAUTE, WAHI PAASE PHENKE—"),
                       ("और पूरा राज्य वापस जीत लिया।", "AUR POORA RAAJYA WAAPAS JEET LIYA.")], 0.10)]},
    {"key": "mausam", "text": "", "visual": "Golden palace: Nal and Damayanti, Krishna blessing; question; next-episode tease; loop",
     "vo": [("warm", [("बुरा वक्त मौसम है, टिकता नहीं—", "BURA WAQT MAUSAM HAI, TIKTA NAHI—"),
                      ("तुम टिके रहो।", "TUM TIKE RAHO.")], 0.08),
            ("ask", [("आपका कौन सा बुरा वक्त गुज़र गया?", "AAPKA KAUN SA BURA WAQT GUZAR GAYA?"),
                     ("नीचे बताइए।", "NEECHE BATAAIYE."),
                     ("कल का गीता नियम— मेहनत का फल कब मिलता है।", "KAL KA GEETA NIYAM— MEHNAT KA PHAL KAB MILTA HAI.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"PAASE": GOLD_A, "RAAJYA": GOLD_A, "KALIYUG": hexc("#FF8A80"), "NAAG": hexc("#FF8A80"),
                 "MAUSAM": hexc("#82C4FF"), "WAQT": GOLD_A, "BAAHUK": hexc("#9AD0FF"), "JEET": hexc("#69F0AE")})

# ============================================================ framing (Geeta 22 / Angad standard)
FG = 1660          # feet of foreground figures


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast: own heads + colours
NAL_SKIN = (hexc("#EEBC8E"), hexc("#C4834F"), hexc("#6A3C1C"))
NAL_VAN_ROBE = (hexc("#E8DCC0"), hexc("#B8A47C"), hexc("#5E4E30"))       # the one torn cloth of the forest
BAHUK_SKIN = (hexc("#B08058"), hexc("#74482A"), hexc("#30180A"))
BAHUK_ROBE = (hexc("#A8865A"), hexc("#6A4E2C"), hexc("#2E2010"))
DAMA_SKIN = (hexc("#F6CEA8"), hexc("#D69A6C"), hexc("#80482A"))
DAMA_SARI = (hexc("#F0506A"), hexc("#B8142E"), hexc("#4A0410"))
DAMA_BLOUSE = (hexc("#FFD466"), hexc("#D09424"), hexc("#6A4008"))
PUSH_SKIN = (hexc("#F2C49A"), hexc("#CC8C5E"), hexc("#764224"))
PUSH_ROBE = (hexc("#B888E0"), hexc("#6A2E9A"), hexc("#2A0C46"))
KALI_SKIN = (hexc("#7A6A86"), hexc("#463A54"), hexc("#160E20"))
KALI_ROBE = (hexc("#4A4250"), hexc("#221C28"), hexc("#08060A"))
RITU_SKIN = (hexc("#E8B488"), hexc("#B87A4C"), hexc("#62381C"))
RITU_ROBE = (hexc("#FFC266"), hexc("#E07A14"), hexc("#7A3404"))
SUDEV_SKIN = (hexc("#DCA272"), hexc("#A8693C"), hexc("#542C12"))
SUDEV_ROBE = (hexc("#FFF6E0"), hexc("#E4D2A8"), hexc("#8A7448"))
INK = hexc("#120A0A")


def _moustache(ctx, col=INK, big=1.0, curl=False):
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14 * big, 22), (d * 30 * big, 28), (d * 38 * big, 22), (d * 34 * big, 34), (d * 16 * big, 33), (0, 31)],
             mix(col, (0.35, 0.25, 0.2), 0.3), col, (0, 20), (0, 36), k=0.12, w=0.8)
        if curl:
            ctx.new_sub_path()
            ctx.arc(d * (40 * big), 16, 7, 0, math.tau)
            stroke(ctx, col, 3.2)


def _long_hair(ctx, hi=hexc("#2A1C1C"), lo=hexc("#0C0606"), messy=False):
    for d in (-1, 1):
        form(ctx, [(d * 32, -44), (d * 56, -26), (d * 62, 10), (d * 70, 50), (d * 62, 92), (d * 44, 82), (d * 42, 30), (d * 36, 0)],
             hi, lo, (-60, -40), (60, 80), w=1.0)
        if messy:
            for k in range(4):
                ctx.move_to(d * (50 + 4 * k), -20 + 10 * k)
                ctx.curve_to(d * (74 + 3 * k), 10 + 8 * k, d * (60 + 5 * k), 60 + 6 * k, d * (80 + 2 * k), 104 + 4 * k)
                stroke(ctx, lo, 3.0, 0.8)


def head_nal(ctx, t):
    """Raja Nal: long black hair, thin moustache, emerald-stone mukut, round gold kundal, red urdhva tilak."""
    _long_hair(ctx)
    _moustache(ctx, big=0.85)
    for d in (-1, 1):
        ctx.new_sub_path()
        ctx.arc(d * 50, 36, 9, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
    line(ctx, [(0, -48), (0, -24)], hexc("#D81E24"), 4)
    m.fringe(ctx, hexc("#2A1C1C"), hexc("#0C0606"))
    mukut(ctx, h=124, stone="#2E9E5A")


def head_nal_van(ctx, t):
    """Nal in the forest: same face, loose dishevelled hair, a dull cloth band instead of the crown, stubble."""
    _long_hair(ctx, messy=True)
    _moustache(ctx, big=0.85)
    soft(ctx, 0, 44, 30, 12, (0.30, 0.24, 0.24), 0.35)
    m.fringe(ctx, hexc("#2A1C1C"), hexc("#0C0606"))
    form(ctx, [(-52, -40), (-50, -56), (0, -66), (50, -56), (52, -40), (0, -50)], hexc("#B8A47C"), hexc("#5E4E30"), (-50, -66), (50, -40), w=1.0)


def head_bahuk(ctx, t):
    """Bahuk: the crooked charioteer - rag turban pulled low, scraggly grey-brown beard, heavy brows."""
    form(ctx, [(-40, 20), (-30, 54), (-12, 74), (0, 80), (12, 74), (30, 54), (40, 20), (26, 38), (0, 44), (-26, 38)],
         hexc("#5A4A3E"), hexc("#1E1610"), (-40, 20), (40, 80), k=0.18, w=1.0)
    for k in range(-4, 5):
        ctx.move_to(k * 7, 46)
        ctx.curve_to(k * 7.5, 58, k * 6, 68, k * 4, 78)
        stroke(ctx, hexc("#2A2018"), 1.2, 0.6)
    for d in (-1, 1):
        line(ctx, [(d * 6, -20), (d * 22, -26), (d * 36, -20)], hexc("#1A100A"), 6)
    form(ctx, [(-58, -16), (-60, -58), (-34, -88), (0, -94), (34, -88), (60, -58), (58, -16), (28, -30), (0, -34), (-28, -30)],
         hexc("#8A7A62"), hexc("#3A2E20"), (-50, -90), (50, -16), k=0.18, w=1.4)
    for k in range(3):
        ctx.move_to(-56, -30 - 18 * k)
        ctx.curve_to(-20, -50 - 14 * k, 24, -54 - 12 * k, 56, -26 - 18 * k)
        stroke(ctx, hexc("#4A3E2E"), 2.4, 0.6)
    form(ctx, [(40, -60), (66, -40), (72, -6), (56, -20)], hexc("#8A7A62"), hexc("#3A2E20"), (40, -60), (72, -6), w=0.8)


def head_pushkar(ctx, t):
    """Pushkar: curled moustache, a little goatee, purple-and-gold pagdi with a white kalgi feather."""
    _moustache(ctx, big=1.05, curl=True)
    form(ctx, [(-8, 48), (8, 48), (4, 66), (-4, 66)], hexc("#2A1C1C"), INK, (0, 48), (0, 66), w=0.6)
    for d in (-1, 1):
        circle(ctx, d * 50, 26, 5, GOLD_L)
    form(ctx, [(-56, -24), (-60, -62), (-38, -96), (0, -106), (38, -96), (60, -62), (56, -24), (28, -38), (0, -42), (-28, -38)],
         PUSH_ROBE[0], PUSH_ROBE[2], (-50, -100), (50, -24), k=0.15, w=1.4)
    for k in range(4):
        ctx.move_to(-56, -34 - 16 * k)
        ctx.curve_to(-20, -52 - 14 * k, 22, -56 - 12 * k, 56, -36 - 16 * k)
        stroke(ctx, GOLD, 2.4, 0.8)
    gem(ctx, 0, -76, 8, hexc("#D8323E"))
    form(ctx, [(0, -84), (8, -120), (22, -158), (12, -164), (-2, -128)], (1, 1, 0.98), hexc("#B8B0A8"), (0, -164), (20, -84), w=0.8)


def head_kali(ctx, t):
    """Kali (the spirit of the age): wild dark-violet hair like smoke, ember-red eyes."""
    for k in range(9):
        an = math.pi * (1.05 + 0.11 * k)
        r0, r1 = 52, 96 + 18 * math.sin(t * 6 + k * 1.7)
        a0, a1 = an - 0.12, an + 0.12
        ctx.move_to(r0 * math.cos(a0), -20 + r0 * math.sin(a0))
        ctx.line_to(r1 * math.cos(an), -20 + r1 * math.sin(an))
        ctx.line_to(r0 * math.cos(a1), -20 + r0 * math.sin(a1))
        ctx.close_path()
        rgba(ctx, hexc("#2A1A36") if k % 2 else hexc("#4A2A5A"))
        ctx.fill()
    m.fringe(ctx, hexc("#3A2448"), hexc("#0A0610"))
    for d in (-1, 1):
        soft(ctx, d * 19, -2, 16, 10, hexc("#FF2A1A"), 0.75)
        circle(ctx, d * 19, -2, 4.2, hexc("#FFE08A"))
        line(ctx, [(d * 4, -24), (d * 34, -12)], INK, 5)


def head_ritu(ctx, t):
    """Raja Rituparna of Ayodhya: grey hair and full grey beard, tall mukut with a ruby, kundal."""
    _long_hair(ctx, hexc("#9A9AA0"), hexc("#4A4A50"))
    form(ctx, [(-44, 4), (-42, 34), (-28, 64), (0, 82), (28, 64), (42, 34), (44, 4), (34, 26), (16, 32), (0, 30), (-16, 32), (-34, 26)],
         hexc("#D8D8DC"), hexc("#7A7A84"), (-40, 10), (40, 80), k=0.15, w=1.1, blobs=[(0, 42, 14, 7, hexc("#5A3A34"), 0.35)])
    _moustache(ctx, hexc("#C8C8CE"), big=1.1)
    for d in (-1, 1):
        ctx.new_sub_path()
        ctx.arc(d * 50, 34, 10, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
    for dx in (-7, 7):
        line(ctx, [(dx, -46), (dx * 0.6, -22)], hexc("#FFF0C8"), 3)
    line(ctx, [(0, -44), (0, -22)], hexc("#D8401E"), 3)
    m.fringe(ctx, hexc("#9A9AA0"), hexc("#4A4A50"))
    mukut(ctx, h=146, stone="#D8323E")


def head_sudev(ctx, t):
    """Sudev the brahmin messenger: shaven head with shikha, short black beard, sandal tripundra."""
    light, base, dark = SUDEV_SKIN
    form(ctx, [(-48, -8), (-52, -40), (-36, -72), (0, -86), (36, -72), (52, -40), (48, -8), (40, -26), (24, -44), (0, -50), (-24, -44), (-40, -26)],
         mix(base, light, 0.65), mix(base, dark, 0.2), (-40, -80), (44, -20), k=0.15, w=1.0, blobs=[(-18, -66, 22, 12, light, 0.6)])
    ctx.move_to(0, -84)
    ctx.curve_to(-18, -110, -40, -104, -48, -84)
    stroke(ctx, INK, 4.5)
    form(ctx, [(-40, 16), (-34, 50), (-14, 68), (0, 72), (14, 68), (34, 50), (40, 16), (26, 36), (0, 42), (-26, 36)],
         hexc("#2A1C1C"), INK, (-40, 16), (40, 72), k=0.18, w=1.0)
    for k in range(3):
        line(ctx, [(-24, -44 + 7 * k), (24, -44 + 7 * k)], hexc("#FFF0D0"), 3.0)
    circle(ctx, 0, -37, 4, hexc("#D81E24"))


def _pallu(ctx, sari, jewel=True):
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, sari[0], sari[2], (-60, -80), (70, 70), k=0.15, w=1.4,
         blobs=[(-40, -62, 26, 20, hexc("#FF9AA2"), 0.6), (62, 40, 16, 60, sari[2], 0.8)])
    for w, c in ((8, GOLD_D), (6, GOLD), (1.8, GOLD_L)) if jewel else ((6, hexc("#7A3A30")), (3, hexc("#C8A070"))):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


def _woman_hair(ctx, hi=hexc("#3A2A30"), lo=p.HAIR):
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hi, lo, (-40, -60), (44, 0), k=0.15, w=0.9)


def head_dama(ctx, t):
    """Rani Damayanti: maang-tikka on a pearl string, big gold nath ring, jhumkas, red-gold pallu."""
    _woman_hair(ctx)
    line(ctx, [(0, -60), (0, -48)], hexc("#D81E2A"), 4.4)
    circle(ctx, 0, -24, 4.4, hexc("#E02834"))
    for d in (-1, 1):
        form(ctx, [(d * 47, 16), (d * 56, 26), (d * 47, 46), (d * 38, 26)], GOLD_L, GOLD_D, (38, 14), (56, 46), k=0.2, w=1)
        gem(ctx, d * 47, 28, 3.4, hexc("#2E9E5A"))
        for k in range(5):
            circle(ctx, d * (8 + 8 * k), -60 + 3 * k, 2.4, (1, 1, 0.96))
    form(ctx, [(0, -54), (-9, -44), (0, -32), (9, -44)], GOLD_L, GOLD_D, (0, -54), (0, -32), w=0.8)
    gem(ctx, 0, -43, 3.2, hexc("#D8323E"))
    ctx.new_sub_path()
    ctx.arc(-11, 24, 7, 0, math.tau)
    stroke(ctx, GOLD_L, 2.2)
    _pallu(ctx, DAMA_SARI)


def head_dama_van(ctx, t):
    """Damayanti in the forest: no jewels, loose strands, a frayed dull pallu."""
    _woman_hair(ctx)
    for d in (-1, 1):
        ctx.move_to(d * 40, -20)
        ctx.curve_to(d * 56, 10, d * 46, 40, d * 54, 70)
        stroke(ctx, p.HAIR, 3, 0.9)
    line(ctx, [(0, -60), (0, -50)], hexc("#B81E2A"), 3.4)
    _pallu(ctx, tuple(mix(c, hexc("#6A5A50"), 0.35) for c in DAMA_SARI), jewel=False)


p.CAST.update({
    "nal": (NAL_SKIN, p.SARI, p.BLOUSE),
    "nal_van": (NAL_SKIN, p.SARI, p.BLOUSE),
    "bahuk": (BAHUK_SKIN, p.SARI, p.BLOUSE),
    "pushkar": (PUSH_SKIN, p.SARI, p.BLOUSE),
    "kali": (KALI_SKIN, p.SARI, p.BLOUSE),
    "ritu": (RITU_SKIN, p.SARI, p.BLOUSE),
    "sudev": (SUDEV_SKIN, p.SARI, p.BLOUSE),
    "dama": (DAMA_SKIN, DAMA_SARI, DAMA_BLOUSE),
    "dama_van": (DAMA_SKIN, DAMA_SARI, DAMA_BLOUSE),
})
p.WOMEN.update({"dama", "dama_van"})
p.HEADS.update({"nal": head_nal, "nal_van": head_nal_van, "bahuk": head_bahuk, "pushkar": head_pushkar, "kali": head_kali,
                "ritu": head_ritu, "sudev": head_sudev, "dama": head_dama, "dama_van": head_dama_van})
hp.KINGS.add("nal")                                      # Raja Nal wears the royal kavach + cape
p.MOODS.setdefault("sleep", (0.04, 0, 0, 0, 0.0, -1.0))  # closed eyes for the sleeping Damayanti

THROW = ((-126, -570), (-110, -464), (160, -650), (262, -600))      # right arm flung forward, tossing
HOLD = ((-126, -570), (-110, -464), (150, -620), (124, -744))       # right hand raised by the face, holding the dice
LAUGH = ((-150, -640), (-120, -760), (150, -640), (120, -760))      # both fists up
REACH = ((-126, -570), (-110, -464), (168, -560), (270, -470))      # arm reaching down and forward
HIPS = ((-176, -580), (-84, -470), (176, -580), (84, -470))         # fists on the hips
GIVE = ((-126, -570), (-110, -464), (166, -600), (262, -640))       # palm forward, giving
REINS = ((-90, -560), (60, -560), (120, -560), (210, -590))         # both arms forward on the reins
SHOCK = ((-150, -600), (-150, -740), (150, -600), (150, -740))      # both hands up, palms out
CRY = ((-120, -600), (-46, -760), (120, -600), (46, -760))          # hands to the face


def nal(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, down=False, van=False, shiver=0.0, feet=FG, **kw):
    if van:
        purush(ctx, x, feet, s, t, "nal_van", mood=mood, robe=NAL_VAN_ROBE, border=hexc("#7A6A4A"), joints=joints, kinds=kinds,
               flip=flip, front=front, down=down, shiver=shiver, **kw)
    else:
        purush(ctx, x, feet, s, t, "nal", mood=mood, joints=joints, kinds=kinds, flip=flip, front=front, down=down, shiver=shiver, **kw)


def bahuk(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, shiver=0.0, feet=FG, a=1.0):
    purush(ctx, x, feet, s, t, "bahuk", mood=mood, robe=BAHUK_ROBE, border=hexc("#3A2A18"), joints=joints, kinds=kinds, flip=flip,
           front=front, shiver=shiver, a=a)


def pushkar(ctx, x, s, t, mood="smile", joints=None, kinds=("relaxed", "relaxed"), flip=False, down=False):
    purush(ctx, x, FG, s, t, "pushkar", mood=mood, robe=PUSH_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, down=down)


def kali(ctx, x, s, t, rise=1.0, a=0.88, flip=False, feet=FG):
    """The dark shadow-figure, rising out of smoke."""
    if rise <= 0:
        return
    ctx.save()
    ctx.translate(0, (1 - rise) * 500 * s)
    for k in range(10):
        q = (t * 0.6 + k / 10) % 1
        soft(ctx, x + 90 * math.sin(k * 2.1 + t) * s, feet - 200 * s - 600 * q * s, (70 + 60 * q) * s, (60 + 50 * q) * s,
             hexc("#1A1022"), 0.45 * a * (1 - q))
    purush(ctx, x, feet, s, t, "kali", mood="anger", robe=KALI_ROBE, border=hexc("#8A1A1A"),
           joints=((-150, -640), (-210, -760), (150, -640), (210, -760)), kinds=("open", "open"), flip=flip, a=a * rise)
    ctx.restore()


def dama(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, van=False, front=None, pose="stand", **kw):
    p.maa(ctx, x, FG, s, t, pose=pose, mood=mood, flip=flip, who="dama_van" if van else "dama", joints=joints, kinds=kinds,
          front=front, **kw)


def ritu(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None, feet=FG):
    purush(ctx, x, feet, s, t, "ritu", mood=mood, robe=RITU_ROBE, border=hexc("#B8142E"), joints=joints, kinds=kinds, flip=flip,
           front=front)


def sudev(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None):
    purush(ctx, x, FG, s, t, "sudev", mood=mood, robe=SUDEV_ROBE, border=hexc("#E0762A"), joints=joints, kinds=kinds, flip=flip,
           front=front)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    """A cut-out figure: clip box sized from the rig (feet at y=0, crown ~-1010), so masks stay cheap."""
    w = 300 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 30))


def _paper(ctx, draw, dx=8, dy=10):
    """Draw a path-building fn as paper: dark lift shadow, then the fill."""
    ctx.save()
    ctx.translate(dx, dy)
    draw(True)
    ctx.restore()
    draw(False)


def _fill(shadow, col, a=0.42):
    return (0.05, 0.02, 0.02, a) if shadow else (*hexc(col), 1.0)


# ============================================================ props
def paasa(ctx, x, y, s=1.0, ang=0.0, glow_a=0.0, face=0):
    """Ivory stick-die of the old game (long four-sided die) with pips."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 0, 0, 110, GOLD_A, 0.6 * glow_a)
    form(ctx, [(-62, -22), (62, -22), (66, 0), (62, 22), (-62, 22), (-66, 0)], hexc("#FFF6DC"), hexc("#B8A070"), (-60, -22), (60, 22),
         k=0.08, w=1.4, blobs=[(-30, -10, 30, 8, (1, 1, 1), 0.6)])
    n = (face % 4) + 1
    for k in range(n):
        xx = -40 + 80 * (k + 0.5) / n
        circle(ctx, xx, 0, 6.4, hexc("#7A0A10"))
        circle(ctx, xx - 1, -1, 4.0, hexc("#D81E24"))
    ctx.restore()


def chausar(ctx, x, y, s=1.0):
    """The cross-shaped cloth board of the dice game, laid flat on the floor (seen at an angle)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.42)
    arms = [(-300, -60, 240, 120), (60, -60, 240, 120), (-60, -300, 120, 240), (-60, 60, 120, 240)]
    for sh in (True, False):
        for (ax, ay, aw, ah) in arms + [(-60, -60, 120, 120)]:
            ctx.rectangle(ax + (10 if sh else 0), ay + (24 if sh else 0), aw, ah)
            ctx.set_source_rgba(*_fill(sh, "#B8142E"))
            ctx.fill()
    for (ax, ay, aw, ah) in arms:
        cols, rows = (6, 3) if aw > ah else (3, 6)
        for i in range(cols + 1):
            line(ctx, [(ax + aw * i / cols, ay), (ax + aw * i / cols, ay + ah)], hexc("#FFD466"), 3)
        for j in range(rows + 1):
            line(ctx, [(ax, ay + ah * j / rows), (ax + aw, ay + ah * j / rows)], hexc("#FFD466"), 3)
    for k, (gx, gy, c) in enumerate(((-220, -20, "#FFD466"), (-140, 20, "#FFD466"), (200, -20, "#2E9E5A"), (120, 20, "#2E9E5A"),
                                    (-20, -220, "#FFF6E8"), (20, 200, "#2E7EDC"))):
        circle(ctx, gx + 4, gy + 10, 20, (0.05, 0.02, 0.02), 0.4)
        circle(ctx, gx, gy, 20, hexc(c))
    ctx.restore()


def coins(ctx, x, y, s=1.0, n=20, seed=3):
    """A heap of gold coins."""
    r = random.Random(seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(n):
        lvl = int(math.sqrt(k))
        cx = r.uniform(-70, 70) * (1 - lvl / 6)
        cy = -lvl * 16 + r.uniform(-4, 4)
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(1, 0.45)
        circle(ctx, 3, 8, 26, (0.05, 0.02, 0.02), 0.35)
        circle(ctx, 0, 0, 26, GOLD_D)
        circle(ctx, 0, -3, 23, GOLD_L)
        circle(ctx, 0, -3, 14, GOLD)
        ctx.restore()
    ctx.restore()


def crown(ctx, x, y, s=1.0, rot=0.0, cushion=True, stone="#2E9E5A"):
    """Raja Nal's crown on its velvet cushion (base at (x, y))."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    if cushion:
        form(ctx, [(-90, 10), (-80, -20), (0, -30), (80, -20), (90, 10), (0, 24)], hexc("#C83A5A"), hexc("#5A0A22"), (-80, -30), (80, 20), k=0.2, w=1.2)
        for d in (-1, 1):
            circle(ctx, d * 86, 0, 8, GOLD_L)
    ctx.translate(0, 30)
    mukut(ctx, h=124, stone=stone)
    ctx.restore()


def naag(ctx, x, y, s, t, strike=0.0, flip=False, burn=0.0):
    """Karkotaka: a big coiled cobra, hood spread. strike 0..1 throws the head forward (to +x)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    skin = (hexc("#5AAE6A"), hexc("#2A6E3A"), hexc("#0C2E16"))
    if burn > 0:
        skin = tuple(mix(c, hexc("#3A1A10"), 0.4 * burn) for c in skin)
    for k in range(3):                                                    # the coils on the ground
        ctx.save()
        ctx.translate(0, -26 - 30 * k)
        ctx.scale(1, 0.42)
        rr = 130 - 26 * k
        pts = [(rr * math.cos(a), rr * math.sin(a)) for a in [i * math.tau / 10 for i in range(11)]]
        m.tube(ctx, pts, [34 - 4 * k] * 11, skin, layers=10, edge=1.4)
        ctx.restore()
    sway = 14 * math.sin(t * 3)
    hx, hy = lerp(30, 190, strike) + sway, lerp(-330, -210, strike)
    m.tube(ctx, [(40, -110), (70, -170), (lerp(60, 140, strike), -240), (hx - 10, hy + 40), (hx, hy)], [30, 28, 26, 24, 22], skin, layers=10, edge=1.4)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(lerp(0, 0.9, strike))
    form(ctx, [(0, -40), (-56, -10), (-62, 40), (-26, 70), (0, 60), (26, 70), (62, 40), (56, -10)], skin[0], skin[2], (-50, -40), (50, 70),
         k=0.2, w=1.6, blobs=[(0, 20, 30, 30, hexc("#E8F0A8"), 0.5)])
    for d in (-1, 1):                                                     # spectacle mark on the hood
        ctx.new_sub_path()
        ctx.arc(d * 18, 26, 11, 0, math.tau)
        stroke(ctx, hexc("#F4F0C8"), 3.4)
    form(ctx, [(-22, -36), (22, -36), (18, -70), (0, -82), (-18, -70)], skin[0], skin[2], (-20, -80), (20, -36), w=1.2)
    for d in (-1, 1):
        circle(ctx, d * 10, -60, 5.2, hexc("#FFD43A"))
        circle(ctx, d * 10, -60, 2.2, INK)
    fl = 10 * math.sin(t * 22)
    line(ctx, [(0, -82), (2, -100 - fl), (-6, -112 - fl)], hexc("#E02834"), 2.6)
    line(ctx, [(2, -100 - fl), (8, -112 - fl)], hexc("#E02834"), 2.6)
    ctx.restore()
    ctx.restore()


def flames(ctx, tq, x0, x1, base, h, n=9, seed=4, a=1.0):
    """A row of paper fire tongues dancing in stop-motion steps."""
    r = random.Random(seed)
    for i in range(n):
        x = lerp(x0, x1, (i + 0.5) / n) + r.uniform(-20, 20)
        hh = h * (0.7 + 0.3 * math.sin(tq * 9 + i * 1.9)) * r.uniform(0.75, 1.2)
        ww = (x1 - x0) / n * 0.75
        for k, c in ((1.0, "#C8281A"), (0.75, "#FF7A1A"), (0.48, "#FFC83A"), (0.22, "#FFF4C0")):
            lean = 18 * math.sin(tq * 7 + i)
            ctx.move_to(x - ww * k, base)
            ctx.curve_to(x - ww * k, base - hh * k * 0.5, x + lean - ww * 0.2 * k, base - hh * k * 0.8, x + lean, base - hh * k)
            ctx.curve_to(x + lean + ww * 0.3 * k, base - hh * k * 0.7, x + ww * k, base - hh * k * 0.4, x + ww * k, base)
            ctx.close_path()
            rgba(ctx, hexc(c), 0.95 * a)
            ctx.fill()


def horse(ctx, x, y, s, t, gallop=0.0, flip=False, col=("#FFF6E8", "#D8C8A8", "#7A6A50"), head_bob=0.0):
    """Paper horse in side view facing +x; y = hooves. gallop 0..1 swings the legs in stop-motion."""
    L, B, D = (hexc(c) for c in col)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ph = t * 14

    def leg(px, k, back):
        sw = gallop * 0.55 * math.sin(ph + k)
        ctx.save()
        ctx.translate(px, -250)
        ctx.rotate(sw)
        form(ctx, [(-22, 0), (22, 0), (16, -0 + 130), (12, 240), (22, 250), (-14, 250), (-12, 130)], L if not back else B, D,
             (-20, 0), (20, 250), k=0.1, w=1.2)
        rgba(ctx, hexc("#2A1E14"))
        ctx.rectangle(-15, 236, 37, 16)
        ctx.fill()
        ctx.restore()

    leg(-150, 1.6, True)
    leg(130, 0.0, True)
    bob = 8 * math.sin(ph) * gallop
    ctx.translate(0, bob)
    tail = 30 * math.sin(t * 6)
    form(ctx, [(-190, -330), (-260, -300 + tail), (-290, -200 + tail), (-250, -230 + tail), (-210, -290)], hexc("#3A2A1E"), INK, (-290, -330), (-190, -200), w=1.0)
    form(ctx, [(-200, -340), (-120, -380), (60, -386), (150, -360), (200, -300), (180, -230), (60, -214), (-120, -216), (-196, -250)],
         L, D, (-200, -380), (200, -214), k=0.14, w=1.6, blobs=[(-60, -340, 90, 26, (1, 1, 1), 0.4), (60, -230, 90, 20, D, 0.4)])
    hb = 10 * math.sin(t * 4) + head_bob
    form(ctx, [(120, -370), (190, -460 + hb), (250, -520 + hb), (330, -470 + hb), (322, -440 + hb), (250, -440 + hb), (200, -330)],
         L, D, (120, -520), (330, -330), k=0.14, w=1.6)
    form(ctx, [(122, -372), (170, -450 + hb), (236, -526 + hb), (210, -500 + hb), (150, -420)], hexc("#3A2A1E"), INK, (120, -520), (236, -372), w=1.0)
    form(ctx, [(246, -520 + hb), (238, -560 + hb), (262, -528 + hb)], L, D, (238, -560), (262, -520), w=1.0)
    circle(ctx, 280, -488 + hb, 5, INK)
    line(ctx, [(300, -456 + hb), (250, -470 + hb), (200, -420)], hexc("#B8142E"), 4)
    form(ctx, [(-40, -388), (60, -390), (70, -356), (-30, -352)], hexc("#B8142E"), hexc("#4A0410"), (-40, -390), (70, -352), w=1.0)
    ctx.translate(0, -bob)
    leg(-120, 3.2, False)
    leg(160, 4.6, False)
    ctx.restore()


def rath(ctx, x, y, s, t, spin=0.0, flag=1.0):
    """A small war-chariot facing +x: spoked wheel, gold box, saffron flag. y = ground."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-170, -320), (120, -320), (150, -180), (-180, -180)], hexc("#F6C65A"), hexc("#7A4A0A"), (-170, -320), (150, -180), k=0.06, w=1.6,
         blobs=[(-60, -290, 90, 16, (1, 1, 0.9), 0.5)])
    for k in range(5):
        circle(ctx, -130 + 60 * k, -250, 9, hexc("#D8323E"))
    line(ctx, [(120, -220), (420, -250)], hexc("#7A4A0A"), 12)                # the pole to the horses
    line(ctx, [(-150, -320), (-150, -720)], hexc("#5A3410"), 8)
    fl = 14 * math.sin(t * 8) * flag
    ctx.move_to(-150, -720)
    ctx.curve_to(-90, -730 + fl, -40, -700 - fl, 0, -712 + fl)
    ctx.line_to(-30, -660)
    ctx.curve_to(-70, -665 - fl, -110, -650 + fl, -150, -656)
    ctx.close_path()
    rgba(ctx, hexc("#FF8A1E"))
    ctx.fill()
    circle(ctx, 0, -120, 124, (0.05, 0.02, 0.02), 0.35)
    ctx.new_sub_path()
    ctx.arc(-10, -122, 118, 0, math.tau)
    stroke(ctx, hexc("#5A3410"), 18)
    for k in range(8):
        an = spin + k * math.pi / 8
        line(ctx, [(-10 - 112 * math.cos(an), -122 - 112 * math.sin(an)), (-10 + 112 * math.cos(an), -122 + 112 * math.sin(an))], hexc("#8A5A20"), 6)
    circle(ctx, -10, -122, 22, GOLD)
    ctx.restore()


def bahera_tree(ctx, x, y, s, t, shake=0.0):
    """The bahera (vibhitaka) tree - where Kali fled; dense leaves and round fruit."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def trunk(sh):
        ctx.move_to(-60, 0)
        ctx.curve_to(-50, -200, -80, -420, -150, -560)
        ctx.line_to(-110, -580)
        ctx.curve_to(-40, -480, -10, -420, 0, -360)
        ctx.curve_to(20, -460, 80, -540, 150, -600)
        ctx.line_to(170, -570)
        ctx.curve_to(90, -480, 50, -300, 60, 0)
        ctx.close_path()
        rgba(ctx, *(((0.05, 0.02, 0.02), 0.4) if sh else (hexc("#6A4428"), 1.0)))
        ctx.fill()
    _paper(ctx, trunk)
    r = random.Random(9)
    for k in range(46):
        a = r.uniform(0, math.tau)
        rr = r.uniform(40, 300)
        lx, ly = rr * math.cos(a) * 1.25, -650 + rr * math.sin(a) * 0.55
        lx += shake * 14 * math.sin(t * 30 + k)
        c = mix(hexc("#2E7A3A"), hexc("#7AB850"), r.random())
        circle(ctx, lx + 6, ly + 8, r.uniform(48, 80), (0.05, 0.02, 0.02), 0.25)
        circle(ctx, lx, ly, r.uniform(48, 80), c)
    for k in range(16):
        fx, fy = r.uniform(-280, 280), -650 + r.uniform(-80, 140)
        circle(ctx, fx, fy, 12, hexc("#C8A050"))
        circle(ctx, fx - 3, fy - 3, 5, hexc("#F0D890"))
    ctx.restore()


def gita_page(ctx, x, y, s, t, gold=0.0, verse=True):
    """Open Gita on a rehal with the verse of 2.14 written across it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        form(ctx, [(d * -230, 150), (d * -200, 170), (d * 230, -20), (d * 200, -40)], hexc("#A0642E"), hexc("#4A2610"),
             (-200, -40), (200, 170), k=0.05, w=1.2)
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
        r = random.Random(7 + d)
        for row in range(7):
            yy = -176 + 24 * row
            xx, xb = d * 56, d * 290
            while (xx - xb) * d < 0:
                wl = r.uniform(20, 46) * d
                ctx.move_to(xx, yy)
                ctx.curve_to(xx + wl * 0.3, yy - 3, xx + wl * 0.6, yy + 3, xx + wl, yy)
                stroke(ctx, hexc("#5A3A20"), 2.4, 0.7)
                xx += wl + 10 * d
    if verse:
        text(ctx, "AAGAMAAPAAYINO 'NITYAAH", 0, -262, 46, GOLD_L if gold > 0.3 else hexc("#5A3A20"), font=CAPTION_FONT, bold=False,
             stroke=(0.2, 0.1, 0.02), stroke_w=5)
        text(ctx, "GEETA 2.14", 0, -322, 32, hexc("#FFF2D0"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=4)
    ctx.restore()


def mausam_chakra(ctx, x, y, r, ang, a=1.0):
    """The season wheel: summer sun on one half, winter snow on the other; ang turns it."""
    ctx.save()
    ctx.translate(x, y)
    circle(ctx, 10, 14, r + 8, (0.05, 0.02, 0.02), 0.35 * a)
    circle(ctx, 0, 0, r + 8, pc.PAPER, a)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.arc(0, 0, r, math.pi, math.tau)
    ctx.close_path()
    rgba(ctx, hexc("#F6A93A"), a)
    ctx.fill()
    ctx.move_to(0, 0)
    ctx.arc(0, 0, r, 0, math.pi)
    ctx.close_path()
    rgba(ctx, hexc("#8CC4F0"), a)
    ctx.fill()
    sy = -r * 0.5                                                         # the sun
    for k in range(12):
        an = k * math.tau / 12
        line(ctx, [(r * 0.16 * math.cos(an), sy + r * 0.16 * math.sin(an)), (r * 0.30 * math.cos(an), sy + r * 0.30 * math.sin(an))],
             hexc("#FFF0A0"), 6, a)
    circle(ctx, 0, sy, r * 0.14, hexc("#FFE060"), a)
    for fx, fy, fr in ((0, r * 0.5, r * 0.18), (-r * 0.45, r * 0.3, r * 0.09), (r * 0.45, r * 0.3, r * 0.09)):   # snowflakes
        for k in range(6):
            an = k * math.pi / 3
            line(ctx, [(fx, fy), (fx + fr * math.cos(an), fy + fr * math.sin(an))], (1, 1, 1), 5, a)
    line(ctx, [(-r, 0), (r, 0)], hexc("#5A3A20"), 6, a)
    ctx.restore()


def smoke_burst(ctx, x, y, u, s=1.0, col="#1A1022"):
    """Dark puffs flying outward (Kali leaving / the bite)."""
    if u <= 0 or u >= 1:
        return
    for k in range(12):
        an = k * math.tau / 12 + 0.3
        rr = 260 * s * _ease(u)
        soft(ctx, x + rr * math.cos(an), y + rr * math.sin(an) * 0.8, (60 + 80 * u) * s, (50 + 60 * u) * s, hexc(col), 0.6 * (1 - u))


def scroll(ctx, x, y, s=1.0):
    """Rolled message (sandesh) with a red seal."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-70, -18), (70, -18), (70, 18), (-70, 18)], hexc("#FFF2D0"), hexc("#B89A60"), (-70, -18), (70, 18), k=0.05, w=1.2)
    for d in (-1, 1):
        form(ctx, [(d * 70, -24), (d * 82, -24), (d * 82, 24), (d * 70, 24)], hexc("#C8A050"), hexc("#6A4A10"), (70, -24), (82, 24), k=0.1, w=1.0)
    circle(ctx, 0, 0, 12, hexc("#B8142E"))
    ctx.restore()


# ============================================================ paper worlds
def sabha(ctx, tq, dim=0.0):
    """Nishadha dice hall: carved pillars, scalloped arches, hanging lamps, red curtains, a carpet."""
    wall = mix(hexc("#7A2A2A"), hexc("#200A10"), dim)
    ctx.set_source_rgb(*wall)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for i, x in enumerate((-60, 280, 800, 1140)):                         # back arches
        ctx.move_to(x - 120, 1300)
        ctx.line_to(x - 120, 760)
        for k in range(7):
            an = math.pi + k * math.pi / 6
            ctx.line_to(x + 120 * math.cos(an), 760 + 140 * math.sin(an) - (12 if k % 2 else 0))
        ctx.line_to(x + 120, 1300)
        ctx.close_path()
        rgba(ctx, mix(hexc("#3A0E18"), hexc("#100408"), dim))
        ctx.fill()
    for x in (110, 540, 970):                                             # pillars
        def pillar(sh, x=x):
            ctx.rectangle(x - 44, 600, 88, 760)
            ctx.rectangle(x - 66, 580, 132, 40)
            ctx.rectangle(x - 66, 1340, 132, 40)
            rgba(ctx, *(((0.05, 0.02, 0.02), 0.45) if sh else (mix(hexc("#E8C88A"), hexc("#5A4428"), dim), 1.0)))
            ctx.fill()
        _paper(ctx, pillar)
        for k in range(5):
            line(ctx, [(x - 30 + 15 * k, 640), (x - 30 + 15 * k, 1320)], mix(hexc("#B89458"), hexc("#3A2A18"), dim), 3, 0.6)
    for d in (-1, 1):                                                     # red curtains
        cx = 540 + d * 560
        ctx.move_to(cx - 200, 560)
        for k in range(8):
            ctx.line_to(cx - 200 + 400 * k / 7, 600 + 18 * math.sin(k * 1.6 + tq))
        ctx.line_to(cx + 200, 1500)
        ctx.line_to(cx - 200, 1500)
        ctx.close_path()
        rgba(ctx, mix(hexc("#C8243A"), hexc("#3A0610"), dim))
        ctx.fill()
    for x in (300, 780):                                                  # hanging lamps
        line(ctx, [(x, 560), (x, 690)], hexc("#3A2A1A"), 3)
        form(ctx, [(x - 40, 690), (x + 40, 690), (x + 20, 730), (x - 20, 730)], GOLD_L, GOLD_D, (x - 40, 690), (x + 40, 730), w=1.0)
        glow(ctx, x, 690, 160, hexc("#FFB347"), 0.35 * (1 - 0.5 * dim) * (0.85 + 0.15 * math.sin(tq * 9 + x)))
        circle(ctx, x, 676, 9, hexc("#FFE27A"))
    pc.torn_layer(ctx, 1380, mix(hexc("#8A3A24"), hexc("#2A100A"), dim), seed=91, amp=8, jag=3, shadow=0.4)
    for k in range(12):                                                   # carpet border motifs
        circle(ctx, 40 + 92 * k, 1430, 12, mix(hexc("#FFD466"), hexc("#5A4418"), dim), 0.8)
    pc.torn_layer(ctx, 1640, mix(hexc("#6A2A1A"), hexc("#200A06"), dim), seed=92, amp=10, jag=4, shadow=0.4)


def van(ctx, tq, fire=0.0):
    """Night forest: moon, stars, tree trunks with canopy blobs, vines, ferns. fire 0..1 turns it into a forest fire."""
    sky = tuple(mix(hexc(a), hexc(b), fire) for a, b in zip(("#050A1E", "#0C1634", "#18284A", "#22344E"),
                                                           ("#2A0806", "#6A1A0A", "#B8401A", "#E87A2A")))
    pc.paper_sky(ctx, sky, seed=41, top=120, span=1000)
    if fire < 0.5:
        r = random.Random(5)
        for _ in range(34):
            x, y = r.uniform(0, W), r.uniform(120, 760)
            circle(ctx, x, y, r.uniform(2, 4.5), (1, 0.96, 0.85), (1 - fire * 2) * (0.5 + 0.5 * math.sin(tq * 3 + x)))
        glow(ctx, 820, 640, 240, (1, 0.95, 0.8), 0.25 * (1 - fire))
        pc.disc(ctx, 820, 640, 66, "#F4EED8", a=1 - fire)
    else:
        glow(ctx, 540, 1400, 900, hexc("#FF7A1A"), 0.45 * fire)
    for layer, (y0, col, n) in enumerate(((1120, "#0E2420", 7), (1220, "#08180E", 6))):
        r = random.Random(17 + layer)
        col = mix(hexc(col), hexc("#2A0A04"), fire * 0.6)
        for i in range(n):
            x = -60 + i * (1200 / n) + r.uniform(-30, 30)
            tw = r.uniform(40, 70)

            def tree(sh, x=x, tw=tw, col=col, r2=r.random()):
                ctx.rectangle(x - tw / 2, y0 - 700, tw, 1100)
                rgba(ctx, *(((0.02, 0.01, 0.01), 0.45) if sh else (col, 1.0)))
                ctx.fill()
                for k in range(4):
                    circle(ctx, x + (k - 1.5) * 80, y0 - 640 - 60 * math.sin(k + r2 * 5), 110 + 20 * k % 40,
                           (0.02, 0.01, 0.01) if sh else mix(col, hexc("#1E4A2E"), 0.3), 0.45 if sh else 1.0)
            _paper(ctx, tree)
        if layer == 0:
            for i in range(9):                                            # hanging vines
                x = 60 + i * 120
                ctx.move_to(x, 380)
                ctx.curve_to(x + 20 * math.sin(tq + i), 520, x - 20, 640, x + 10 * math.sin(tq * 1.3 + i), 760 + 40 * (i % 3))
                stroke(ctx, mix(hexc("#2E5A3A"), hexc("#3A1A0A"), fire), 5, 0.8)
    pc.torn_layer(ctx, 1460, mix(hexc("#1E3A22"), hexc("#3A1808"), fire), seed=44, amp=14, jag=5, shadow=0.4)
    pc.torn_layer(ctx, 1700, mix(hexc("#142A18"), hexc("#2A1006"), fire), seed=45, amp=12, jag=5, shadow=0.4)
    for i in range(7):                                                    # ferns in front
        x = 60 + i * 160
        for k in range(5):
            an = -math.pi / 2 + (k - 2) * 0.4
            ctx.move_to(x, 1760)
            ctx.curve_to(x + 60 * math.cos(an), 1760 + 80 * math.sin(an), x + 120 * math.cos(an), 1760 + 110 * math.sin(an),
                         x + 150 * math.cos(an), 1760 + 130 * math.sin(an))
            stroke(ctx, mix(hexc("#2E6A3A"), hexc("#5A2A0A"), fire), 7, 0.9)


def ayodhya(ctx, tq):
    """Ayodhya at morning: Sarayu, city wall with gate and kalash towers; the royal stable in front."""
    pc.paper_sky(ctx, (hexc("#9ACCF0"), hexc("#C8E2F4"), hexc("#FCE6B8"), hexc("#F8D498")), seed=51, top=120, span=900)
    pc.disc(ctx, 220, 520, 70, "#FFE08A")
    for k, x in enumerate((420, 560, 700, 860, 980)):                    # towers with kalash
        h = 260 + 80 * (k % 2)

        def tower(sh, x=x, h=h):
            ctx.rectangle(x - 46, 1000 - h, 92, h)
            ctx.move_to(x - 56, 1000 - h)
            ctx.curve_to(x - 50, 1000 - h - 80, x + 50, 1000 - h - 80, x + 56, 1000 - h)
            ctx.close_path()
            rgba(ctx, *(((0.05, 0.02, 0.02), 0.4) if sh else (hexc("#F0D8B0"), 1.0)))
            ctx.fill()
        _paper(ctx, tower)
        form(ctx, [(x - 12, 1000 - h - 70), (x + 12, 1000 - h - 70), (x + 6, 1000 - h - 100), (x - 6, 1000 - h - 100)], GOLD_L, GOLD_D,
             (x - 12, 1000 - h - 100), (x + 12, 1000 - h - 70), w=1.0)
        fl = 8 * math.sin(tq * 5 + k)
        line(ctx, [(x, 1000 - h - 100), (x, 1000 - h - 160)], hexc("#5A3410"), 3)
        ctx.move_to(x, 1000 - h - 160)
        ctx.line_to(x + 44, 1000 - h - 150 + fl)
        ctx.line_to(x, 1000 - h - 136)
        ctx.close_path()
        rgba(ctx, hexc("#FF8A1E"))
        ctx.fill()

    def wall(sh):
        ctx.rectangle(-100, 900, W + 200, 160)
        for k in range(14):
            ctx.rectangle(-100 + 90 * k, 870, 50, 34)
        rgba(ctx, *(((0.05, 0.02, 0.02), 0.4) if sh else (hexc("#E0B880"), 1.0)))
        ctx.fill()
    _paper(ctx, wall)
    pc.torn_layer(ctx, 1080, hexc("#5A9AC8"), seed=52, amp=8, jag=3, shadow=0.25)       # Sarayu
    for k in range(6):
        line(ctx, [(80 + 170 * k + 30 * math.sin(tq * 2 + k), 1110), (150 + 170 * k + 30 * math.sin(tq * 2 + k), 1110)], (1, 1, 1), 3, 0.6)
    pc.torn_layer(ctx, 1180, hexc("#C8A062"), seed=53, amp=10, jag=4, shadow=0.35)
    for x in (40, 1040):                                                  # stable posts and a thatch roof edge
        def post(sh, x=x):
            ctx.rectangle(x - 26, 560, 52, 1200)
            rgba(ctx, *(((0.05, 0.02, 0.02), 0.45) if sh else (hexc("#7A4A24"), 1.0)))
            ctx.fill()
        _paper(ctx, post)
    for k in range(3):                                                    # hay bales
        x = 120 + 90 * k
        form(ctx, [(x - 70, 1700), (x - 76, 1600), (x - 50, 1560), (x + 50, 1560), (x + 76, 1600), (x + 70, 1700)], hexc("#F2D47A"), hexc("#A07A20"),
             (x - 70, 1560), (x + 70, 1700), k=0.15, w=1.2)
        for j in range(5):
            line(ctx, [(x - 60, 1580 + 22 * j), (x + 60, 1584 + 22 * j)], hexc("#C89A3A"), 2, 0.6)
    form(ctx, [(760, 1740), (760, 1660), (1000, 1660), (1000, 1740)], hexc("#8A5A30"), hexc("#3A2410"), (760, 1660), (1000, 1740), k=0.05, w=1.2)
    pc.torn_layer(ctx, 1660 + 70, hexc("#A87A48"), seed=54, amp=8, jag=4, shadow=0.35)


def raah(ctx, tq, speed=1.0):
    """The open road to Vidarbha, sliding past: far hills, trees, the rutted road."""
    pc.paper_sky(ctx, (hexc("#F6C886"), hexc("#F8D89A"), hexc("#FCE6B8"), hexc("#F2C890")), seed=61, top=120, span=880)
    pc.disc(ctx, 840, 520, 64, "#FFF0B0")
    off = tq * speed
    for k, (y, c, par) in enumerate(((1000, "#C89A72", 60), (1100, "#A87A58", 160))):
        ctx.save()
        ctx.translate(-(off * par) % 400, 0)
        for j in range(-1, 5):
            x = j * 400
            ctx.move_to(x - 40, y + 20)
            ctx.curve_to(x + 80, y - 180 - 40 * k, x + 260, y - 160, x + 440, y + 20)
            ctx.close_path()
            rgba(ctx, hexc(c))
            ctx.fill()
        ctx.restore()
    pc.torn_layer(ctx, 1100, hexc("#8AA860"), seed=62, amp=10, jag=4, shadow=0.3)
    ctx.save()
    ctx.translate(-(off * 700) % 600, 0)
    for j in range(-1, 4):                                                # trees whipping past
        x = j * 600 + 200
        line(ctx, [(x, 1180), (x, 900)], hexc("#5A3A20"), 18)
        circle(ctx, x, 880, 90, hexc("#3E7A3A"))
        circle(ctx, x - 50, 920, 60, hexc("#4E8A44"))
    ctx.restore()
    pc.torn_layer(ctx, 1240, hexc("#D8B07A"), seed=63, amp=8, jag=4, shadow=0.35)
    ctx.save()
    ctx.translate(-(off * 1400) % 300, 0)
    for j in range(-1, 6):
        line(ctx, [(j * 300, 1420), (j * 300 + 150, 1420)], hexc("#A07A48"), 8, 0.8)
        line(ctx, [(j * 300 + 80, 1560), (j * 300 + 220, 1560)], hexc("#A07A48"), 8, 0.8)
    ctx.restore()
    pc.torn_layer(ctx, 1720, hexc("#B88A58"), seed=64, amp=10, jag=4, shadow=0.35)


def mahal(ctx, tq, gold=1.0):
    """Golden palace courtyard: three scalloped arches, chhatri domes, a mango-leaf toran, marigold strings, diyas."""
    pc.paper_sky(ctx, (hexc("#F6B04A"), hexc("#F8C868"), hexc("#FCE0A0"), hexc("#FFF0C8")), seed=71, top=120, span=800)
    pc.rays(ctx, 540, 760, 22, 1500, "#F3CD72", "#F8DA8A", rot=tq * 0.1, a=0.35 * gold)

    def facade(sh):
        ctx.rectangle(-60, 700, W + 120, 760)
        for x in (180, 540, 900):
            ctx.move_to(x - 90, 680)
            ctx.curve_to(x - 90, 560, x + 90, 560, x + 90, 680)
            ctx.close_path()
        rgba(ctx, *(((0.05, 0.02, 0.02), 0.4) if sh else (hexc("#F8E2B8"), 1.0)))
        ctx.fill()
    _paper(ctx, facade)
    for x in (180, 540, 900):
        form(ctx, [(x - 20, 570), (x + 20, 570), (x + 8, 530), (x - 8, 530)], GOLD_L, GOLD_D, (x - 20, 530), (x + 20, 570), w=1.0)
        ctx.move_to(x - 120, 1460)
        ctx.line_to(x - 120, 980)
        for k in range(7):
            an = math.pi + k * math.pi / 6
            ctx.line_to(x + 120 * math.cos(an), 980 + 160 * math.sin(an) - (14 if k % 2 else 0))
        ctx.line_to(x + 120, 1460)
        ctx.close_path()
        rgba(ctx, hexc("#C8743A"))
        ctx.fill()
        glow(ctx, x, 1200, 160, hexc("#FFE6A0"), 0.3)
    for k in range(24):                                                   # mango-leaf toran
        x = 10 + 46 * k
        y = 760 + 30 * math.sin(k * 0.55)
        form(ctx, [(x, y), (x - 14, y + 30), (x, y + 60), (x + 14, y + 30)], hexc("#5AAE4A"), hexc("#1E5A1E"), (x - 14, y), (x + 14, y + 60), w=0.8)
    for x in (40, 360, 720, 1040):                                        # marigold strings
        for k in range(10):
            circle(ctx, x + 6 * math.sin(tq * 2 + k), 800 + 34 * k, 13, hexc("#FF9A1A") if k % 2 else hexc("#FFD43A"))
    pc.torn_layer(ctx, 1460, hexc("#E8C090"), seed=72, amp=8, jag=3, shadow=0.35)
    for k in range(9):                                                    # rangoli dots
        circle(ctx, 60 + 120 * k, 1520, 16, hexc("#E8324A") if k % 2 else hexc("#FFF6E8"), 0.9)
    pc.torn_layer(ctx, 1720, hexc("#C89A62"), seed=73, amp=10, jag=4, shadow=0.35)


def golden(ctx, tq, a=1.0):
    pc.paper_sky(ctx, (hexc("#3A1A08"), hexc("#8A4A14"), hexc("#E09A3A"), hexc("#FFE08A")), seed=81, top=100, span=1100)
    pc.rays(ctx, 540, 700, 22, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.35 * a)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: close on Raja Nal, arm flung out - the dice tumble down in front of him. On KAPDE his crown flies off and
    the royal cape is gone (shake, red pulse). On WAHI, gold: the same two dice glow in his raised hand."""

    def beats(self, d):
        return {"k": self.cue("KAPDE", d * 0.30), "w": self.cue("WAHI", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (0.3, "thud"), (b["k"], "whoosh"), (b["k"] + 0.1, "thud"), (b["w"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["w"]:
            lost = tq >= b["k"]
            sx, sy = pc.shake(tq, b["k"], amp=16)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 560, head_y(1.0) - 40, lerp(1.55, 1.75, clamp(tq / max(b["w"], 0.1))), k=1.0)
            sabha(ctx, tq, dim=0.35)
            piece(ctx, lambda: nal(ctx, 560, 1.0, tq, mood="shock" if lost else "anger", joints=THROW, van=lost), 560, tq, s=1.0, seed=1)
            ctx.restore()
            if lost:                                                      # the crown flying off, spinning
                u = _ease((tq - b["k"]) / 0.7)
                pc.piece(ctx, lambda: crown(ctx, lerp(560, 140, u), lerp(560, 620, u) - 160 * math.sin(u * math.pi), 1.3, rot=-3.5 * u,
                                            cushion=False), 0, 0, tq, seed=5)
            for k in range(2):                                            # the dice tumbling down in front
                q = clamp((tq - 0.15 - 0.12 * k) / 0.9)
                if q > 0:
                    pc.piece(ctx, lambda k=k, q=q: paasa(ctx, 760 + 130 * k - 300 * q, 1180 + 520 * _ease(q), 2.4, ang=q * 7 + k, face=int(tq * 12) + k),
                             0, 0, tq, seed=6 + k)
            pc.pulse(ctx, (tq - b["k"]) / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["RAAJYA", "HAARA"], t - 0.05, red=("HAARA",), size=100, seed=1)
            pc.label(ctx, 540, 470, ["KAPDE", "TAK!"], t - b["k"], red=("TAK!",), size=74, bg="#FFF2D0", seed=2)
        else:
            u = tq - b["w"]
            ctx.save()
            pc.cam(ctx, 600, head_y(1.0) - 30, lerp(1.9, 1.7, clamp(u / 1.5)), k=1.0)
            golden(ctx, tq, a=0.8)
            glow(ctx, 680, head_y(1.0) + 60, 260, GOLD_A, 0.45)
            piece(ctx, lambda: nal(ctx, 560, 1.0, tq, mood="firm", joints=HOLD, van=True, kinds=("relaxed", "fist"),
                                   front=lambda c: (paasa(c, 150, -775, 0.5, ang=0.3, glow_a=1.0, face=2),
                                                    paasa(c, 108, -790, 0.5, ang=-0.5, glow_a=1.0, face=3))), 560, tq, s=1.0, seed=1)
            pc.bits(ctx, tq, n=20, seed=9, cols=("#FFD86A", "#FFF2D0"), fall=-50, drift=30, size=(4, 9), a=0.8)
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
            pc.label(ctx, 540, 330, ["WAHI", "PAASE..."], u, red=("PAASE...",), size=100, seed=3)
            pc.label(ctx, 540, 470, ["SAB", "LAUTAAYENGE"], t - self.cue("LAUTAANE", b["w"] + 0.8), size=70, bg="#FFF2D0", seed=4)
        pc.grain(ctx)


class Juaa(Cued):
    """Wide on the Nishadha dice hall: Pushkar (left) and Raja Nal (right) kneel at the board. On KALIYUG the dark shadow
    rises behind Nal and smoke curls into him; on BHAAI the dice fly and the gold and the crown slide over to Pushkar."""

    def beats(self, d):
        return {"k": self.cue("KALIYUG", d * 0.25), "b": self.cue("BHAAI", d * 0.50), "h": self.cue("HAARTE", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "boom"), (b["b"], "thud"), (b["b"] + 0.6, "thud"), (b["h"], "thud"), (b["h"] + 0.4, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        rise = _ease((tq - b["k"]) / 0.9)
        slide = _ease((tq - b["b"] - 0.4) / max(d - b["b"] - 0.8, 0.8))
        game = tq >= b["b"]
        push = rise * (1 - _ease((tq - b["b"]) / 0.5))
        sx, sy = pc.shake(tq, b["h"] + 0.4, amp=12)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, 760, push), lerp(1100, head_y(0.95) + 200, push), lerp(1.0, 1.5, push), k=push)
        sabha(ctx, tq, dim=0.25 + 0.3 * rise)
        kali(ctx, 860, 0.98, tq, rise=rise, a=0.8, feet=FG + 40)
        if rise > 0.3:                                                    # smoke curling into Nal's head
            for k in range(6):
                q = (tq * 0.8 + k / 6) % 1
                soft(ctx, lerp(860, 840, q) + 30 * math.sin(q * 9), lerp(head_y(0.98, FG + 40) + 60, head_y(0.9) + 226 * 0.9, q),
                     30, 24, hexc("#1A1022"), 0.5 * (1 - q) * rise)
        piece(ctx, lambda: pushkar(ctx, 230, 0.9, tq, mood="joy" if slide > 0.3 else "smile", down=True,
                                   joints=LAUGH if slide > 0.5 else THROW if game else None,
                                   kinds=("fist", "fist") if slide > 0.5 else ("relaxed", "relaxed")), 230, tq, s=0.9, seed=2)
        piece(ctx, lambda: nal(ctx, 850, 0.9, tq, mood="shock" if slide > 0.5 else "anger" if rise > 0.5 else "calm", down=True,
                               joints=THROW if game and slide < 0.5 else CRY if slide >= 0.5 else None, flip=True), 850, tq, s=0.9, seed=1)
        chausar(ctx, 540, 1640, 0.85)
        coins(ctx, lerp(720, 360, slide), 1640 - 20, 0.9)
        crown(ctx, lerp(700, 330, slide), 1600, 0.8)
        if game:
            for k in range(2):
                q = ((tq - b["b"]) * 1.4 + k * 0.4) % 1
                paasa(ctx, lerp(680, 440, q), 1560 - 160 * math.sin(q * math.pi), 1.0, ang=q * 9 + k, face=int(tq * 12) + k)
        ctx.restore()
        pc.pulse(ctx, (tq - b["k"]) / 0.7, col=(0.3, 0.05, 0.4), a=0.5)
        if tq < b["b"]:
            pc.label(ctx, 540, 330, ["RAJA", "NAL"], t - 0.1, red=("NAL",), size=100, seed=5)
            pc.label(ctx, 540, 470, ["KALIYUG", "ANDAR"], t - b["k"], red=("KALIYUG",), size=74, bg="#FFF2D0", seed=6)
        else:
            pc.label(ctx, 540, 330, ["BHAAI", "PUSHKAR"], t - b["b"], red=("PUSHKAR",), size=96, seed=7)
            pc.label(ctx, 540, 470, ["HAR", "DAANV", "HAARE"], t - b["h"], red=("HAARE",), size=74, bg="#FFF2D0", seed=8)
        pc.tear_in(ctx, t, col="#200A10")
        pc.grain(ctx)


class Van(Cued):
    """Night forest. Nal and Damayanti walk in, one cloth between them (pallu over his shoulder). On KALIYUG: she sleeps
    under the tree; he stands over her, a cut strip of her sari in his hand, then backs away into the dark."""

    def beats(self, d):
        return {"k": self.cue("KALIYUG", d * 0.50), "r": self.cue("RAAT", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "thud"), (b["r"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["k"]:
            u = clamp(tq / max(b["k"], 0.5))
            walk = lerp(-60, 120, u)
            ctx.save()
            pc.cam(ctx, 540 + walk, 1160, lerp(1.0, 1.12, u), k=0.6)
            van(ctx, tq)
            bob = abs(math.sin(tq * 6)) * 8
            ctx.translate(0, -bob)
            piece(ctx, lambda: dama(ctx, 380 + walk, 0.9, tq, mood="sad", van=True,
                                    joints=((-118, -566), (-40, -520), (118, -566), (160, -600)), kinds=("relaxed", "relaxed")),
                  380 + walk, tq, s=0.9, seed=2, enter=0.0, side=-1)
            piece(ctx, lambda: nal(ctx, 660 + walk, 0.95, tq, mood="sad", van=True,
                                   joints=((-150, -600), (-190, -560), (126, -570), (110, -464)), flip=True), 660 + walk, tq, s=0.95, seed=1,
                  enter=0.1, side=-1)
            ctx.restore()
            pc.bits(ctx, tq, n=12, seed=4, cols=("#C8E0FF", "#FFF2D0"), fall=30, drift=40, size=(2, 5), a=0.6)
            pc.label(ctx, 540, 330, ["EK", "HI", "VASTRA"], t - 0.1, red=("VASTRA",), size=96, seed=9)
            pc.label(ctx, 540, 470, ["JANGAL", "MEIN"], t - self.cue("DAMAYANTI", 1.0), size=72, bg="#FFF2D0", seed=10)
        else:
            u = tq - b["k"]
            leave = _ease((tq - b["r"] - 0.4) / 1.6)
            ctx.save()
            pc.cam(ctx, lerp(520, 560, leave), 1180, lerp(1.2, 1.1, leave), k=1.0)
            van(ctx, tq)
            glow(ctx, 380, 1560, 300, (0.7, 0.8, 1.0), 0.18)

            def sleeper():                                                # Damayanti asleep on the ground, head on her arm
                ctx.save()
                ctx.translate(150, 1600)
                ctx.rotate(math.pi / 2 - 0.06)
                p.maa(ctx, 0, 0, 0.78, tq, pose="stand", mood="sleep", who="dama_van",
                      joints=((-118, -566), (-40, -520), (118, -566), (40, -520)))
                ctx.restore()
            pc.piece(ctx, sleeper, 0, 0, tq, seed=3, sway=0.0, bbox=(60, 1400, 880, 300))
            nx = lerp(740, 840, leave)
            piece(ctx, lambda: nal(ctx, nx, 0.95, tq, mood="cry", van=True, flip=False,
                                   joints=((-126, -570), (-110, -464), (150, -600), (176, -500)),
                                   front=lambda c: form(c, [(150, -520), (210, -540), (230, -420), (170, -400)], DAMA_SARI[0], DAMA_SARI[2],
                                                        (150, -540), (230, -400), w=1.0), tear=clamp(u / 1.5)), nx, tq, s=0.95, seed=1,
                  a=1 - 0.55 * leave)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SOTI", "PATNI..."], u, red=("PATNI...",), size=96, seed=11)
            pc.label(ctx, 540, 470, ["CHHOD", "CHALE"], t - b["r"], red=("CHHOD",), size=78, bg="#FFF2D0", seed=12)
            pc.tear_in(ctx, u, col="#050A1E")
        pc.tear_in(ctx, t, col="#050A1E")
        pc.grain(ctx)


class Naag(Cued):
    """Forest fire. The naga coils in a ring of flames; Nal kneels and reaches in. On DAS the hood strikes his arm
    (white flash, shake); on KUROOP a smoke burst - and the crooked dark Bahuk stands where Nal knelt (close-up)."""

    def beats(self, d):
        return {"n": self.cue("NAAG KO", d * 0.25), "d": self.cue("DAS", d * 0.50), "r": self.cue("KUROOP", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["n"], "shimmer"), (b["d"], "boom"), (b["r"], "whoosh"), (b["r"] + 0.2, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        strike = _ease((tq - b["d"]) / 0.25) * (1 - _ease((tq - b["d"] - 0.5) / 0.4))
        lift = _ease((tq - b["n"]) / 0.8)
        changed = tq >= b["r"]
        push = _ease((tq - b["r"]) / 0.7)
        sx, sy = pc.shake(tq, b["d"], amp=18)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, 640, push), lerp(1160, head_y(0.92) - 30, push), lerp(1.0, 1.6, push), k=push)
        van(ctx, tq, fire=1.0)
        flames(ctx, tq, -40, 1120, 1520, 260, n=11, seed=4)
        nx = 680
        if not changed:
            naag(ctx, lerp(300, 380, lift), lerp(1640, 1560, lift), 0.8, tq, strike=strike, burn=1 - lift)
            piece(ctx, lambda: nal(ctx, nx, 0.95, tq, mood="shock" if tq >= b["d"] else "firm", van=True, down=True, flip=True,
                                   joints=REACH, shiver=0.6 if tq >= b["d"] else 0.0), nx, tq, s=0.95, seed=1)
        else:
            naag(ctx, 250, 1660, 0.7, tq, strike=0.0)
            piece(ctx, lambda: bahuk(ctx, nx, 0.92, tq, mood="shock", joints=SHOCK, kinds=("open", "open"), flip=True), nx, tq, s=0.92, seed=13)
        ctx.restore()
        flames(ctx, tq, -80, 1160, 1960, 220, n=9, seed=7, a=0.95)
        if tq >= b["d"] and tq < b["d"] + 0.25:
            ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - (tq - b["d"]) / 0.25))
            ctx.paint()
        smoke_burst(ctx, 640, 1100, (tq - b["r"]) / 0.9, s=1.4, col="#2A1A10")
        pc.bits(ctx, tq, n=26, seed=12, cols=("#FFB347", "#FF6A1A", "#FFE27A"), fall=-160, drift=40, size=(3, 8), a=0.9)
        pc.pulse(ctx, (tq - b["d"]) / 0.6, a=0.55)
        if tq < b["d"]:
            pc.label(ctx, 540, 330, ["JALTA", "JANGAL"], t - 0.1, red=("JALTA",), size=96, seed=13)
            pc.label(ctx, 540, 470, ["NAAG", "BACHAAYA"], t - b["n"], size=74, bg="#FFF2D0", seed=14)
        else:
            pc.label(ctx, 540, 330, ["NAAG", "NE", "DASA!"], t - b["d"], red=("DASA!",), size=96, seed=15)
            pc.label(ctx, 540, 470, ["ROOP", "KUROOP"], t - b["r"], red=("KUROOP",), size=78, bg="#FFF2D0", seed=16)
        pc.tear_in(ctx, t, col="#2A0806")
        pc.grain(ctx)


class Shlok(Cued):
    """Gold: the verse glows on the page, Shri Krishna rises in rays behind it. On SUKH the camera drops to the season
    wheel, which turns from the summer sun to winter snow while petals change to snowflakes."""

    def beats(self, d):
        return {"a": self.cue("AAGAMAAPAAYINO", d * 0.25), "s": self.cue("SUKH", d * 0.50), "j": self.cue("AATE", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["a"], "shimmer"), (b["s"], "whoosh"), (b["j"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["a"]) / 0.6)
        rise = _ease(tq / 1.0)
        down = _ease((tq - b["s"]) / 0.8)
        turn = _ease((tq - b["j"]) / 1.2)
        ctx.save()
        pc.cam(ctx, 540, 860, lerp(1.08, 1.0, down), k=1.0)
        golden(ctx, tq, a=0.5 + 0.5 * g)
        KF = FG - 70
        glow(ctx, 540, head_y(0.95, KF) + 60, 420, GOLD_A, 0.45 * rise)
        piece(ctx, lambda: m.krishna(ctx, 540, KF, 0.95, tq, pose="bless", look=0.0, halo=rise), 540, tq, s=0.95, wide=1.5, seed=3,
              a=rise, feet=KF)
        gita_page(ctx, 540, lerp(1460, 1330, down), lerp(1.2, 0.9, down), tq, gold=g, verse=g > 0.05)
        if down > 0:
            pc.piece(ctx, lambda: mausam_chakra(ctx, 540, lerp(2100, 1640, down), 200, math.pi * turn + 0.2 * math.sin(tq * 2)), 0, 0, tq, seed=7)
        ctx.restore()
        snow = turn > 0.5
        pc.bits(ctx, tq, n=26, seed=9, cols=("#FFFFFF", "#DDEEFF") if snow else ("#FFD86A", "#FF9A3A", "#FFF2D0"),
                fall=120 if snow else -60, drift=30, size=(4, 9), a=0.9)
        pc.label(ctx, 540, 330, ["GEETA", "2.14"], t - 0.15, red=("2.14",), size=100, seed=17)
        if tq < b["s"]:
            pc.label(ctx, 540, 470, ["SUKH", "DUKH", "MAUSAM"], t - b["a"] - 0.4, red=("MAUSAM",), size=70, bg="#FFF2D0", seed=18)
        else:
            pc.label(ctx, 540, 470, ["AATE", "JAATE", "HAIN"], t - b["s"], red=("JAATE",), size=74, bg="#FFF2D0", seed=19)
        pc.tear_in(ctx, t, col="#3A1A08")
        pc.grain(ctx)


class Sarathi(Cued):
    """Ayodhya: Raja Rituparna stands by the gate, Bahuk bows. On CHUPCHAAP close on Bahuk brushing the white horse,
    calm face, the brush going back and forth, the horse nodding."""

    def beats(self, d):
        return {"a": self.cue("AYODHYA", d * 0.25), "c": self.cue("CHUPCHAAP", d * 0.55), "s": self.cue("SHIKAAYAT", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["a"], "whoosh"), (b["c"], "thud"), (b["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["c"]:
            u = clamp(tq / max(b["c"], 0.5))
            ctx.save()
            pc.cam(ctx, 540, 1120, lerp(1.0, 1.1, u), k=0.0)
            ayodhya(ctx, tq)
            piece(ctx, lambda: ritu(ctx, 330, 0.98, tq, mood="calm", joints=GIVE if tq > b["a"] + 0.5 else HIPS,
                                    kinds=("relaxed", "open") if tq > b["a"] + 0.5 else ("fist", "fist")), 330, tq, s=0.98, seed=4,
                  enter=b["a"] - 0.1, side=-1)
            piece(ctx, lambda: bahuk(ctx, 760, 0.86, tq, mood="calm", joints=NAMASTE, kinds=(None, None), flip=True), 760, tq, s=0.86, seed=13,
                  enter=0.0, side=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BAAHUK", "BANE", "NAL"], t - 0.1, red=("BAAHUK",), size=92, seed=20)
            pc.label(ctx, 540, 470, ["AYODHYA", "KE", "SAARATHI"], t - b["a"], size=64, bg="#FFF2D0", seed=21)
        else:
            u = tq - b["c"]
            brush = math.sin(tq * 7)
            ctx.save()
            pc.cam(ctx, lerp(560, 620, clamp(u / 3)), head_y(0.9) + 160, lerp(1.15, 1.3, clamp(u / 3)), k=1.0)
            ayodhya(ctx, tq)
            horse(ctx, 230, FG, 1.0, tq, gallop=0.0, head_bob=12 * math.sin(tq * 3))
            piece(ctx, lambda: bahuk(ctx, 800, 0.9, tq, mood="calm" if tq < b["s"] else "smile", flip=True,
                                     joints=((-126, -570), (-110, -464), (176, -600 + 20 * brush), (300, -560 + 40 * brush)),
                                     kinds=("relaxed", "fist"),
                                     front=lambda c: form(c, [(290, -590 + 40 * brush), (340, -590 + 40 * brush), (346, -540 + 40 * brush),
                                                              (284, -540 + 40 * brush)], hexc("#C89A5A"), hexc("#5A3A10"),
                                                          (284, -590), (346, -540), w=1.0)), 800, tq, s=0.9, seed=13)
            ctx.restore()
            pc.bits(ctx, tq, n=10, seed=21, cols=("#F2D47A", "#FFF2D0"), fall=20, drift=30, size=(3, 6), a=0.6)
            pc.label(ctx, 540, 330, ["CHUPCHAAP", "SEVA"], u, red=("SEVA",), size=90, seed=22)
            pc.label(ctx, 540, 470, ["BINA", "SHIKAAYAT"], t - b["s"], red=("SHIKAAYAT",), size=72, bg="#FFF2D0", seed=23)
            pc.tear_in(ctx, u, col="#5A3A20")
        pc.tear_in(ctx, t, col="#5A3A20")
        pc.grain(ctx)


class Rath(Cued):
    """Three beats. Damayanti hands Sudev the sealed message (close two-shot). On BAAHUK the chariot flies along the road,
    Bahuk on the reins, Rituparna holding on, horses at full gallop. On BADLE they stand under the bahera tree and
    the king's open palm passes two glowing dice to Bahuk."""

    def beats(self, d):
        return {"b": self.cue("BAAHUK", d * 0.30), "x": self.cue("BADLE", d * 0.60), "p": self.cue("PAASON", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["b"], "whoosh"), (b["b"] + 0.3, "thud"), (b["x"], "thud"), (b["p"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["b"]:
            u = clamp(tq / max(b["b"], 0.5))
            give = _ease((tq - 0.3) / 0.8)
            ctx.save()
            pc.cam(ctx, 540, head_y(0.95) + 30, lerp(1.3, 1.45, u), k=1.0)
            mahal(ctx, tq, gold=0.4)
            piece(ctx, lambda: dama(ctx, 330, 0.95, tq, mood="firm", joints=((-118, -566), (-18, -536), (130, -580), (lerp(190, 250, give), -600)),
                                    front=lambda c: scroll(c, lerp(200, 270, give), -620, 0.9)), 330, tq, s=0.95, seed=2)
            piece(ctx, lambda: sudev(ctx, 760, 0.95, tq, mood="hope", flip=True, joints=((-126, -570), (-110, -464), (150, -590), (230, -620)),
                                     kinds=("relaxed", "open")), 760, tq, s=0.95, seed=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["KAL", "SWAYAMVAR!"], t - 0.1, red=("SWAYAMVAR!",), size=96, seed=24)
            pc.label(ctx, 540, 470, ["DAMAYANTI", "KA", "SANDESH"], t - 0.6, size=62, bg="#FFF2D0", seed=25)
        elif tq < b["x"]:
            u = tq - b["b"]
            sx, sy = pc.shake(tq, b["b"] + 0.3, amp=8)
            ctx.save()
            ctx.translate(sx + 4 * math.sin(tq * 30), sy)
            pc.cam(ctx, 520, 1240, 1.0, k=0.0)
            raah(ctx, tq, speed=2.0)
            BY = 1640
            rath(ctx, 300, BY, 0.9, tq, spin=tq * 14)
            piece(ctx, lambda: ritu(ctx, 190, 0.7, tq, mood="shock", joints=SHOCK, kinds=("open", "open"), feet=BY - 270), 190, tq, s=0.7,
                  seed=4, feet=BY - 270)
            piece(ctx, lambda: bahuk(ctx, 360, 0.72, tq, mood="firm", joints=REINS, kinds=("fist", "fist"), feet=BY - 270), 360, tq, s=0.72,
                  seed=13, feet=BY - 270)
            line(ctx, [(490, BY - 680), (760, BY - 470)], hexc("#3A2A1A"), 3)
            horse(ctx, 700, BY, 0.8, tq, gallop=1.0)
            horse(ctx, 820, BY + 30, 0.8, tq + 0.3, gallop=1.0, col=("#E8C890", "#B88A50", "#5A3A10"))
            ctx.restore()
            for k in range(8):                                            # speed lines
                yy = 700 + 110 * k
                xx = (tq * 2600 + k * 337) % 1400 - 200
                line(ctx, [(xx, yy), (xx + 220, yy)], (1, 1, 1), 5, 0.55)
            pc.bits(ctx, tq, n=18, seed=31, cols=("#D8B07A", "#F2D49A"), fall=10, drift=200, size=(4, 10), y0=1400, y1=1900, a=0.8)
            pc.label(ctx, 540, 330, ["EK", "DIN", "MEIN!"], u, red=("MEIN!",), size=100, seed=26)
            pc.label(ctx, 540, 470, ["RATH", "UDA", "DIYA"], u - 0.3, red=("UDA",), size=74, bg="#FFF2D0", seed=27)
            pc.tear_in(ctx, u, col="#5A3A20")
        else:
            u = tq - b["x"]
            give = _ease((tq - b["p"]) / 0.9)
            ctx.save()
            pc.cam(ctx, 560, head_y(0.92) + 60, lerp(1.2, 1.5, clamp(u / 2.5)), k=1.0)
            raah(ctx, 0.0, speed=0.0)
            bahera_tree(ctx, 560, 1300, 1.2, tq)
            piece(ctx, lambda: ritu(ctx, 330, 0.95, tq, mood="smile", joints=GIVE, kinds=("relaxed", "open")), 330, tq, s=0.95, seed=4)
            piece(ctx, lambda: bahuk(ctx, 790, 0.88, tq, mood="hope" if give < 0.8 else "shock", flip=True,
                                     joints=((-126, -570), (-110, -464), (160, -590), (240, -620)), kinds=("relaxed", "open")), 790, tq,
                  s=0.88, seed=13)
            for k in range(2):
                paasa(ctx, lerp(330 + 0.95 * 262, 790 - 0.88 * 240, give) + 40 * k, lerp(FG - 640 * 0.95, FG - 620 * 0.88, give) - 60 - 120 * math.sin(give * math.pi) - 34 * k,
                      0.7, ang=give * 6 + k, glow_a=1.0, face=k + 1)
            ctx.restore()
            pc.pulse(ctx, (tq - b["p"]) / 0.6, col=(1.0, 0.8, 0.3), a=0.35)
            pc.label(ctx, 540, 330, ["PAASON", "KA", "RAHASYA"], t - b["p"], red=("RAHASYA",), size=84, seed=28)
            pc.tear_in(ctx, u, col="#3A2A10")
        pc.tear_in(ctx, t, col="#3A2A10")
        pc.grain(ctx)


class Kali(Cued):
    """The twist. Under the bahera tree Bahuk shakes; on SHAREER the dark Kali bursts out of him and flees into the tree
    (leaves thrash), and in a gold flash Nal's own face returns. On NAL LAUTE: the dice hall again, bright - Nal throws,
    Pushkar recoils, and the gold and the crown slide back; on JEET the crown is on Nal's head."""

    def beats(self, d):
        return {"s": self.cue("SHAREER", d * 0.25), "n": self.cue("LAUTE", d * 0.50), "j": self.cue("JEET", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "thud"), (b["s"], "boom"), (b["s"] + 0.5, "shimmer"), (b["n"], "whoosh"), (b["n"] + 0.5, "thud"), (b["j"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["n"]:
            out = clamp((tq - b["s"]) / 1.6)
            back = tq >= b["s"] + 1.0
            sx, sy = pc.shake(tq, b["s"], amp=18)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 620, head_y(0.9) + 120, lerp(1.45, 1.25, out), k=1.0)
            raah(ctx, 0.0, speed=0.0)
            bahera_tree(ctx, 380, 1300, 1.2, tq, shake=out)
            if back:
                glow(ctx, 680, head_y(0.95) + 60, 320, GOLD_A, 0.5 * (1 - _ease((tq - b["s"] - 1.0) / 1.0)))
                piece(ctx, lambda: nal(ctx, 680, 0.95, tq, mood="bhav", van=True, joints=SHOCK, kinds=("open", "open"), flip=True), 680, tq, s=0.95, seed=1)
            else:
                piece(ctx, lambda: bahuk(ctx, 680, 0.88, tq, mood="cry", shiver=1.0, joints=CRY, flip=True), 680, tq, s=0.88, seed=13)
            if 0 < out < 1:
                kx, ky = lerp(680, 380, out), lerp(head_y(0.9) + 200, 720, out)
                ctx.save()
                ctx.translate(kx - 680, ky - (head_y(0.9) + 200))
                kali(ctx, 680, 0.8, tq, rise=1.0, a=0.9 * (1 - out * 0.5))
                ctx.restore()
            ctx.restore()
            smoke_burst(ctx, 640, 1000, out, s=1.2)
            pc.pulse(ctx, (tq - b["s"] - 1.0) / 0.6, col=(1.0, 0.8, 0.3), a=0.45)
            pc.label(ctx, 540, 330, ["KALIYUG", "BHAAGA!"], t - b["s"], red=("BHAAGA!",), size=96, seed=29)
        else:
            u = tq - b["n"]
            slide = _ease((tq - b["n"] - 0.5) / 1.2)
            won = tq >= b["j"]
            ctx.save()
            pc.cam(ctx, lerp(540, 760, _ease((tq - b["j"]) / 0.6)), lerp(1150, head_y(0.95) + 226 * 0.95 - 20, _ease((tq - b["j"]) / 0.6)),
                   lerp(1.0, 1.55, _ease((tq - b["j"]) / 0.6)), k=_ease((tq - b["j"]) / 0.6))
            sabha(ctx, tq, dim=0.0)
            glow(ctx, 760, head_y(0.95) + 226, 300, GOLD_A, 0.35 * slide)
            chausar(ctx, 540, 1560, 0.9)
            coins(ctx, lerp(330, 720, slide), 1530, 0.9)
            if not won:
                crown(ctx, lerp(320, 700, slide), 1430, 0.8)
            piece(ctx, lambda: pushkar(ctx, 250, 0.95, tq, mood="shock", down=True, joints=SHOCK, kinds=("open", "open")), 250, tq, s=0.95, seed=2)
            piece(ctx, lambda: nal(ctx, 820, 0.95, tq, mood="smile" if won else "firm", down=True, van=not won, flip=True,
                                   joints=THROW if not won else HIPS, kinds=("relaxed", "relaxed") if not won else ("fist", "fist")), 820, tq, s=0.95, seed=1)
            for k in range(2):
                q = clamp((tq - b["n"] - 0.1 * k) / 0.6)
                if 0 < q < 1:
                    paasa(ctx, lerp(820 - 0.95 * 262, 560, q), 1350 + 200 * q - 150 * math.sin(q * math.pi), 0.9, ang=q * 9 + k, face=3, glow_a=0.6)
            if q >= 1:
                for k in range(2):
                    paasa(ctx, 520 + 80 * k, 1560, 0.8, ang=0.2 * k, face=3, glow_a=0.5)
            pc.bits(ctx, tq, n=20, seed=41, cols=("#FFD86A", "#FFF2D0"), fall=90, drift=40, a=slide)
            ctx.restore()
            pc.pulse(ctx, (tq - b["j"]) / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
            pc.label(ctx, 540, 330, ["WAHI", "PAASE"], u, red=("PAASE",), size=100, seed=30)
            pc.label(ctx, 540, 470, ["RAAJYA", "WAAPAS!"], t - b["j"], red=("WAAPAS!",), size=78, bg="#FFF2D0", seed=31)
            pc.tear_in(ctx, u, col="#200A10")
        pc.tear_in(ctx, t, col="#200A10")
        pc.grain(ctx)


class Mausam(Cued):
    """Golden courtyard: Raja Nal and Rani Damayanti together, Shri Krishna blessing behind; the season wheel turns.
    The takeaway, the question, the next-episode tease, then a fade into frame 0 so the Short loops."""

    def beats(self, d):
        return {"t": self.cue("TUM", d * 0.20), "q": self.cue("AAPKA", d * 0.40), "k": self.cue("KAL", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["q"], "ghanti"), (b["k"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease((tq - b["t"]) / 0.6)
        q = _ease((tq - b["q"]) / 0.7)
        ctx.save()
        pc.cam(ctx, 545, lerp(1080, head_y(0.92) + 60, q), lerp(1.0, 1.12, q), k=q)
        mahal(ctx, tq)
        mausam_chakra(ctx, 940, 640, 80, tq * 0.9, a=1 - q)
        glow(ctx, 540, head_y(1.0) + 40, 380, GOLD_A, 0.3 + 0.2 * u)
        piece(ctx, lambda: m.krishna(ctx, 540, FG - 20, 0.95, tq, pose="bless", halo=0.7 + 0.3 * u), 540, tq, s=0.95, wide=1.5, seed=3,
              feet=FG - 20)
        piece(ctx, lambda: dama(ctx, 300, 0.9, tq, mood="smile", joints=NAMASTE, kinds=(None, None),
                                front=lambda c: m.joined_hands(c, 0, -616, DAMA_SKIN, 1.12)), 300, tq, s=0.9, seed=2)
        piece(ctx, lambda: nal(ctx, 790, 0.95, tq, mood="smile", joints=NAMASTE, kinds=(None, None), flip=True), 790, tq, s=0.95, seed=1)
        pc.bits(ctx, tq, n=30, seed=11, cols=("#FFD86A", "#F3CD72", "#FF9A3A", "#FFF2D0"), fall=140, drift=40, a=0.9)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["WAQT", "BHI", "MAUSAM"], t - 0.1, red=("MAUSAM",), size=92, seed=32)
            pc.label(ctx, 540, 470, ["TUM", "TIKE", "RAHO"], t - b["t"], red=("TIKE",), size=78, bg="#FFF2D0", seed=33)
        elif tq < b["k"]:
            pc.label(ctx, 540, 330, ["AAPKA", "BURA", "WAQT?"], t - b["q"], red=("WAQT?",), size=92, seed=34)
        else:
            pc.label(ctx, 540, 330, ["KAL:", "MEHNAT", "KA", "PHAL"], t - b["k"], red=("PHAL",), size=80, seed=35)
            pc.label(ctx, 540, 470, ["GEETA", "NIYAM", "26"], t - b["k"] - 0.2, red=("26",), size=66, bg="#FFF2D0", seed=36)
        pc.tear_in(ctx, t, col="#8A4A14")
        pc.grain(ctx)
        if t > d - 0.10:                                                  # hard cut to frame 0: the Short loops
            Hook().draw(ctx, 0.0, d)


SCENES = [Hook, Juaa, Van, Naag, Shlok, Sarathi, Rath, Kali, Mausam]
SCENE_CLASSES = {"hook": Hook, "juaa": Juaa, "van": Van, "naag": Naag, "shlok": Shlok, "sarathi": Sarathi, "rath": Rath,
                 "kali": Kali, "mausam": Mausam}

UPLOAD = {
    "titles": [
        "Bura Waqt Kyun Nahi Rehta? Raja Nal Ki Katha #shorts",
        "Raja Nal Ne Sab Haara, Phir Wahi Paase... #shorts",
        "Nal Damayanti: Bura Waqt Bhi Mausam Hai #shorts",
    ],
    "thumb_text": "WAHI PAASE!",
    "queries": ["bura waqt geeta", "raja nal ki katha", "geeta 2.14"],
    "description": (
        "Bura waqt kyun nahi rehta? Raja Nal ki katha aur Geeta 2.14 — Geeta Niyam 25 (28 Din, 28 Geeta Niyam).\n\n"
        "Nishadh ke Raja Nal ke bheetar Kaliyug ghus gaya. Bhaai Pushkar se paase khele aur raajya, yahaan tak ki tan ke "
        "kapde bhi haar gaye. Damayanti ke saath jangal gaye, jalte jangal mein Karkotak naag ko bachaaya, naag ne dasa aur "
        "roop kuroop ho gaya. Baahuk banke Ayodhya ke Raja Rituparn ke saarathi bane, chupchaap seva ki. Raste mein raja ne "
        "paason ka rahasya sikhaaya, Kaliyug sharir se bhaaga — aur Nal ne wahi paase phenk kar poora raajya waapas jeet "
        "liya. Geeta 2.14: sukh-dukh sardi-garmi jaise aate-jaate hain, inhe seh lo.\n\n"
        "Kal ka Geeta Niyam: Mehnat ka phal kab milta hai.\n\n"
        "Srot: Shrimad Bhagavad Gita 2.14; Mahabharat, Van Parv, Nalopakhyan (Rishi Brihadashva ne Yudhishthir ko vanvaas "
        "mein sunaayi).\n\n"
        "Aapka kaun sa bura waqt aakhir guzar gaya? Comment mein likhiye."
    ),
    "tags": ["geeta niyam 25", "bura waqt", "raja nal damayanti", "nal damayanti katha", "bhagavad gita 2.14",
             "mahabharat katha", "divya rahasya", "geeta updesh"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#JaiShriKrishna"],
    "pinned_comment": "Raja Nal ne paason mein sab haara, aur wahi paase sab lauta gaye. Aapka kaun sa bura waqt aakhir guzar gaya? 🙏",
}


def thumbnail(ctx):
    s = 1.0
    ctx.save()
    pc.cam(ctx, 600, head_y(s), 2.9, k=1.0, ay=930)
    golden(ctx, 0.5)
    kali(ctx, 455, 1.0, 0.5, rise=1.0, a=0.85, feet=FG - 70)
    glow(ctx, 640, head_y(s) + 60, 300, GOLD_A, 0.5)
    piece(ctx, lambda: nal(ctx, 560, s, 0.5, mood="firm", joints=HOLD, van=True, kinds=("relaxed", "fist"),
                           front=lambda c: (paasa(c, 150, -775, 0.5, ang=0.3, glow_a=1.0, face=2),
                                            paasa(c, 108, -790, 0.5, ang=-0.5, glow_a=1.0, face=3))), 560, 0.0, s=s, seed=1)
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
    big("WAHI", 190, 150, (1.0, 1.0, 1.0), 16)
    big("PAASE!", 350, 160, hexc("#FFD43A"), 20)
    text(ctx, "GEETA NIYAM - DAY 25", 540, 1760, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
