"""Shri Krishna Ki Dwarka Samudra Mein Kyun Doob Gayi (~23 s, 6 scenes / 12 shots, loop). New shaded art, 18 Dec 2026.

  1. kyun    - a giant wave curls over golden Dwarka, Krishna's calm golden form in the sky -> close: spires going under
  2. shraap  - blindfolded Gandhari curses on the dusk battlefield, Krishna stands calm -> close-up: his quiet smile
  3. ghamand - Yadava youths parade Samba in a veil before two rishis -> the rishi's raised palm, the iron musal appears
  4. ladai   - the Yadavas fight with reeds that turn to iron on the shore -> dust settles, Krishna stands alone
  5. nikle   - Krishna under the peepal rises as light -> Arjun leads the women and children out, the sea climbs behind
  6. muskaan - Arjun looks back: Krishna smiles above the waves -> close-up of the smile; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back, rnd  # noqa: F401
from core.hook_text import hook_text
from core import murti as m
from core import parivar as p
import core.devta as dv
from core.devta import gem, group, smooth  # noqa: F401
from core.hastinapur import purush
from core.kurukshetra import cached, cloud, dust, kurukshetra, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke, tube

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from longform.mahabharat_3_shrap import _mor_pankh

TOPIC = "SHRI KRISHNA KI DWARKA SAMUDRA MEIN KYUN DOOB GAYI GANDHARI SHRAAP MAUSALA PARVA"
OUTPUTS = {"edge": "krishna_dwarka_doobi_short.mp4", "files": "krishna_dwarka_doobi_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 64
MUSIC_SEED = 2012
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Mahabharata, Stri Parva 25: grieving Gandhari curses Shri Krishna that in the 36th year his own clan will destroy itself; "
    "Krishna smiles and answers that he already knew it - only the Yadavas can destroy the Yadavas.",
    "Mahabharata, Mausala Parva 1 and Bhagavata Purana 11.1: proud Yadava youths dress Samba as a pregnant woman and mock the "
    "rishis (Vishvamitra, Kanva, Narada); the rishis curse that 'she' will bear an iron musal that will end the clan.",
    "Mausala Parva 3 and Bhagavata Purana 11.30: the musal is ground to powder and thrown into the sea; it grows as eraka reeds "
    "at Prabhas, and the Yadavas fight each other with reeds that turn hard as iron until the clan is gone.",
    "Mausala Parva 4 and Bhagavata Purana 11.30: Shri Krishna sits in yoga under a tree; the hunter Jara's arrow marks his departure.",
    "Mausala Parva 7 and Bhagavata Purana 11.31.23: Arjuna leads the women and children out of Dwarka, and the sea floods the city "
    "behind them.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("kyun", "A giant wave curls over golden Dwarka while Krishna's calm golden form shines in the sky; cut to spires going under",
       [("श्री कृष्ण की", "SHRI KRISHNA KI"), ("सोने की द्वारका,", "SONE KI DWARKA,"), ("समुद्र में", "SAMUDRA MEIN"), ("क्यों डूब गई।", "KYUN DOOB GAYI.")], "build"),
    _s("shraap", "Blindfolded Gandhari curses on the dusk battlefield, Krishna stands calm; close-up: his quiet smile",
       [("गांधारी ने रोकर", "GANDHARI NE ROKAR"), ("श्राप दिया,", "SHRAAP DIYA,"), ("कि कृष्ण का वंश", "KI KRISHNA KA VANSH"), ("मिट जाएगा।", "MIT JAAYEGA.")], "low"),
    _s("ghamand", "Laughing Yadava youths parade Samba in a veil before two rishis; the rishi raises his palm and an iron musal appears",
       [("घमंडी यदुवंशियों ने", "GHAMANDI YADUVANSHIYON NE"), ("ऋषियों का", "RISHIYON KA"), ("मजाक उड़ाया,", "MAJAAK UDAAYA,"), ("तो उन्हें भी", "TO UNHEIN BHI"),
        ("श्राप मिला।", "SHRAAP MILA.")], "build"),
    _s("ladai", "On the Prabhas shore the Yadavas swing reeds that turn to iron; the dust settles and Krishna stands alone",
       [("समुद्र किनारे वो", "SAMUDRA KINAARE VO"), ("आपस में लड़ पड़े,", "AAPAS MEIN LAD PADE,"), ("तो पूरा यदुवंश", "TO POORA YADUVANSH"), ("मिट गया।", "MIT GAYA.")], "build"),
    _s("nikle", "Krishna under the peepal rises as light; Arjun leads the women and children out while the sea climbs over Dwarka",
       [("कृष्ण के जाने पर", "KRISHNA KE JAANE PAR"), ("अर्जुन सबको लेकर निकले,", "ARJUN SABKO LEKAR NIKLE,"), ("तो पीछे", "TO PEECHHE"),
        ("समुद्र चढ़ आया।", "SAMUDRA CHADH AAYA.")], "low"),
    _s("muskaan", "Arjun looks back: above the waves where Dwarka was, Krishna smiles; close-up of the smile; loop",
       [("मुड़कर देखा तो", "MUDKAR DEKHA TO"), ("लहरों के ऊपर,", "LEHRON KE OOPAR,"), ("कृष्ण मुस्कुरा रहे थे।", "KRISHNA MUSKURA RAHE THE.")], "awe"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "DWARKA": GOLD_A, "SONE": GOLD_A, "SAMUDRA": hexc("#6FE0F0"), "KYUN": SAFF, "DOOB": hexc("#6FE0F0"),
    "GANDHARI": hexc("#E0E6F0"), "SHRAAP": hexc("#FF8A80"), "VANSH": SAFF, "MIT": hexc("#FF8A80"), "GHAMANDI": hexc("#FF8A80"),
    "RISHIYON": GOLD_A, "MAJAAK": SAFF, "LAD": hexc("#FF8A80"), "YADUVANSH": SAFF, "ARJUN": hexc("#69F0AE"), "CHADH": hexc("#6FE0F0"),
    "LEHRON": hexc("#6FE0F0"), "MUSKURA": GOLD_A,
})

FY = FEET + 10


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def camera(ctx, z, fx=540, fy=700, sx=540, sy=700):
    """World point (fx, fy) lands on screen point (sx, sy) at zoom z."""
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def vgrad(c, stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for at, col in stops:
        g.add_color_stop_rgb(at, *hexc(col)[:3])
    c.set_source(g)
    c.rectangle(-200, -200, W + 400, H + 400)
    c.fill()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


def sparks(ctx, t, n, c, y0=1300, y1=200, seed=0, a=1.0):
    for i in range(n):
        q = (t * (0.22 + 0.2 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        circle(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q), 2.5 + 4 * rnd(i, seed + 3), c, a * math.sin(math.pi * q))


# =============================================================================
# Cast: own faces, hair and clothes in the parivar / murti kit (no clones)
# =============================================================================
G_SKIN = (hexc("#F4CDA8"), hexc("#D29E74"), hexc("#7E5034"))
G_SARI = (hexc("#FBFAF6"), hexc("#D8D6E0"), hexc("#6E6C84"))
G_BLOUSE = (hexc("#E8E6F0"), hexc("#A8A6BC"), hexc("#4A4862"))
RISHI_SKIN = (hexc("#E0A878"), hexc("#B0744A"), hexc("#5A361E"))
RISHI2_SKIN = (hexc("#D49A6C"), hexc("#A06840"), hexc("#4E2E18"))
YAD_SKIN = (hexc("#ECBA90"), hexc("#C2865A"), hexc("#6A3E22"))
YAD2_SKIN = (hexc("#DCA67C"), hexc("#AE7048"), hexc("#5A341C"))
SAMBA_SKIN = (hexc("#F2C49C"), hexc("#CC9064"), hexc("#764628"))
SAMBA_SARI = (hexc("#FF9AC8"), hexc("#D8407E"), hexc("#6A0A34"))
SAMBA_BLOUSE = (hexc("#FFE07A"), hexc("#D8A02A"), hexc("#6A4806"))
STRI_SKIN = (hexc("#F0BE94"), hexc("#C8885E"), hexc("#72442A"))
STRI_SARI = (hexc("#FFD47A"), hexc("#E8961E"), hexc("#7A3E06"))
STRI_BLOUSE = (hexc("#7AA8E8"), hexc("#2E5EB0"), hexc("#0E2A5A"))
STRI2_SKIN = (hexc("#E6B088"), hexc("#B87A50"), hexc("#64381E"))
STRI2_SARI = (hexc("#9AD8A8"), hexc("#2E9A5A"), hexc("#0C4426"))
STRI2_BLOUSE = (hexc("#F28A8A"), hexc("#B8283A"), hexc("#520A16"))
BAL_SKIN = (hexc("#F4C8A0"), hexc("#D09468"), hexc("#7A4A2C"))
SAFFRON = (hexc("#FFC266"), hexc("#E87A24"), hexc("#8A3408"))
OCHRE = (hexc("#F2B87A"), hexc("#C0702E"), hexc("#5E2E0C"))
YAD_ROBE = (hexc("#FFE6A0"), hexc("#E0A43A"), hexc("#7A4A0A"))
YAD2_ROBE = (hexc("#A8D8FF"), hexc("#3A86C8"), hexc("#0E3462"))
YAD3_ROBE = (hexc("#FFB8A0"), hexc("#D0583A"), hexc("#5A160A"))
BAL_ROBE = (hexc("#FFF4D8"), hexc("#E6CFA0"), hexc("#8A7040"))
IRON = (hexc("#8A94A8"), hexc("#3E4658"), hexc("#12161E"))


def _veil(ctx, sari, edge_col, hair_hi, hair_lo, parting=True, bindi=True, sindoor=True):
    """A woman's hair under the pallu that covers her head (same coordinates as parivar.maa_hair)."""
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hair_hi, hair_lo, (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(4):
            ctx.move_to(d * 2, -58 + 1.6 * k)
            ctx.curve_to(d * (16 + k), -58 + 3 * k, d * (34 + k * 1.5), -46 + 3 * k, d * (43 + k), -12 + 5 * k)
            stroke(ctx, mix(hair_hi, (1, 1, 1), 0.25), 1.2, 0.5)
    if sindoor:
        line(ctx, [(0, -60), (0, -47)], hexc("#D81E2A"), 4.4)
    if bindi:
        circle(ctx, 0, -23, 4.4, hexc("#B81828"))
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, sari[0], sari[2], (-60, -80), (70, 70), k=0.15, w=1.4, blobs=[(-40, -62, 26, 20, mix(sari[0], (1, 1, 1), 0.4), 0.6),
                                                                                       (62, 40, 16, 60, sari[2], 0.8)])
    for w, c in ((8, mix(edge_col, (0, 0, 0), 0.4)), (6, edge_col), (1.8, mix(edge_col, (1, 1, 1), 0.5))):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


def head_gandhari(ctx, t):
    """Silver hair under a white pallu and the folded cloth over her eyes."""
    _veil(ctx, G_SARI, hexc("#B8B8D0"), hexc("#B8B4BC"), hexc("#6A666E"), sindoor=False)
    band = [(-58, -22), (-30, -26), (0, -27), (30, -26), (58, -22), (60, 10), (30, 13), (0, 14), (-30, 13), (-60, 10)]
    form(ctx, band, hexc("#5A5E8A"), hexc("#1A1C34"), (0, -27), (0, 14), k=0.12, w=1.4,
         inside=lambda: [(ctx.move_to(-60, -14 + 8 * k), ctx.curve_to(-20, -18 + 8 * k, 20, -18 + 8 * k, 60, -14 + 8 * k),
                          stroke(ctx, hexc("#2A2C4E"), 2, 0.6)) for k in range(3)])
    form(ctx, [(56, -8), (84, 8), (92, 44), (78, 46), (70, 16), (56, 8)], hexc("#4A4E7A"), hexc("#141628"), (56, -8), (92, 46), k=0.18, w=1.2)


def head_rishi(ctx, t):
    """Rishi with a white jata bun, rudraksh band and long white beard."""
    w1, w2 = hexc("#FFFFFF"), hexc("#A8B0C2")
    form(ctx, [(-47, -6), (-52, -36), (-44, -66), (-20, -82), (0, -84), (20, -82), (44, -66), (52, -36), (47, -6), (40, -30), (20, -46), (0, -50), (-20, -46), (-40, -30)],
         w1, w2, (-36, -84), (40, -24), k=0.15, w=1)
    form(ctx, [(-30, -74), (-38, -108), (-26, -140), (0, -152), (26, -140), (38, -108), (30, -74)], w1, w2, (-30, -150), (36, -80), k=0.18, w=1.2,
         inside=lambda: [(ctx.move_to(-26 + 9 * k, -80), ctx.curve_to(-30 + 10 * k, -110, -18 + 6 * k, -132, -4 + 2 * k, -150),
                          stroke(ctx, hexc("#8A92A8"), 1.4, 0.6)) for k in range(7)])
    for k in range(9):
        circle(ctx, -30 + 7.5 * k, -84 + 0.8 * (k - 4) ** 2, 4, hexc("#7A3A1E"))
    m.white_beard(ctx)
    for k in range(3):                                                        # tripundra
        y = -50 + 6 * k
        ctx.move_to(-34, y + 2)
        ctx.curve_to(-16, y - 1, 16, y - 1, 34, y + 2)
        stroke(ctx, hexc("#F4F2EE"), 3.0, 0.9)
    circle(ctx, 0, -40, 3.4, hexc("#D81E2A"))


def head_rishi2(ctx, t):
    """Second rishi: shaven head with a shikha, grey short beard, sandal tilak."""
    hi, lo = mix(RISHI2_SKIN[0], (1, 1, 1), 0.15), RISHI2_SKIN[2]
    form(ctx, [(-47, -6), (-52, -40), (-40, -70), (0, -86), (40, -70), (52, -40), (47, -6), (40, -36), (0, -54), (-40, -36)], hi, lo, (-40, -86), (40, -20), k=0.16, w=1.2,
         blobs=[(-16, -70, 22, 10, (1, 1, 1), 0.35)])
    tube(ctx, [(4, -84), (14, -104), (30, -116), (40, -104)], [5, 4.6, 4, 3], (hexc("#6A6A72"), hexc("#3A3A44"), hexc("#14141A")), 10, 1)
    g1, g2 = hexc("#C8C8D0"), hexc("#6E6E7A")
    for d in (-1, 1):
        form(ctx, [(d * 42, -10), (d * 50, 10), (d * 44, 40), (d * 30, 46), (d * 36, 16)], g1, g2, (-50, -10), (50, 46), w=0.8)
    form(ctx, [(-42, 30), (-30, 60), (-14, 86), (0, 94), (14, 86), (30, 60), (42, 30), (24, 48), (0, 52), (-24, 48)], g1, g2, (-40, 30), (40, 90), k=0.16, w=1.0)
    for d in (-1, 1):
        form(ctx, [(0, 27), (d * 14, 26), (d * 30, 36), (d * 24, 39), (d * 10, 34), (0, 32)], g1, g2, (0, 24), (0, 40), w=0.8)
    for d in (-1, 1):
        line(ctx, [(d * 6, -52), (d * 4, -22)], hexc("#F4E8D0"), 3.4)
    line(ctx, [(0, -48), (0, -26)], hexc("#D8401E"), 3)


def head_yadav(ctx, t):
    """Young Yadava: wavy shoulder hair and a red patka band with a small gold disc (no crown)."""
    hi, lo = hexc("#3A2C26"), hexc("#100A08")
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 54, -30), (d * 60, 4), (d * 64, 34), (d * 54, 52), (d * 44, 40), (d * 44, 10), (d * 38, -10)], hi, lo, (-60, -40), (60, 50), w=1.0)
    form(ctx, [(-47, -6), (-53, -34), (-46, -66), (-22, -86), (10, -90), (38, -78), (52, -50), (49, -8), (44, -24), (30, -40), (0, -44), (-30, -40), (-43, -22)],
         hi, lo, (-36, -84), (40, -24), k=0.15, w=1)
    band = [(-52, -42), (-48, -62), (0, -70), (48, -62), (52, -42), (0, -50)]
    form(ctx, band, hexc("#FF6A5A"), hexc("#8A1418"), (0, -70), (0, -42), k=0.12, w=1.2)
    circle(ctx, 0, -58, 8, GOLD)
    gem(ctx, 0, -58, 4, hexc("#2E9E74"))
    form(ctx, [(-50, -54), (-74, -40), (-80, -10), (-66, -14), (-52, -42)], hexc("#FF6A5A"), hexc("#8A1418"), (-80, -54), (-50, -10), k=0.2, w=1)
    for d in (-1, 1):                                                         # moustache
        ctx.move_to(d * 1, 29)
        ctx.curve_to(d * 8, 26, d * 15, 29, d * 20, 31)
        ctx.curve_to(d * 14, 33, d * 7, 32, d * 1, 32)
        ctx.close_path()
        rgba(ctx, lo, 0.9)
        ctx.fill()
    line(ctx, [(0, -40), (0, -26)], hexc("#E8501E"), 3.6)


def head_yadav2(ctx, t):
    """Second Yadava: blue turban with a pearl string, short beard."""
    hi, lo = hexc("#2E2426"), hexc("#0A0808")
    for d in (-1, 1):
        form(ctx, [(d * 42, -40), (d * 52, -10), (d * 50, 28), (d * 42, 40), (d * 40, 0)], hi, lo, (-50, -40), (50, 40), w=0.8)
    form(ctx, [(-42, 28), (-26, 52), (0, 60), (26, 52), (42, 28), (24, 46), (0, 50), (-24, 46)], hi, lo, (-40, 28), (40, 60), k=0.16, w=0.8)
    tur = [(-54, -30), (-58, -62), (-40, -94), (0, -108), (40, -94), (58, -62), (54, -30), (0, -44)]
    form(ctx, tur, hexc("#7AB4F0"), hexc("#14306A"), (-50, -100), (54, -30), k=0.16, w=1.4,
         inside=lambda: [(ctx.move_to(-56, -40 - 14 * k), ctx.curve_to(-20, -60 - 16 * k, 20, -48 - 14 * k, 56, -70 - 10 * k),
                          stroke(ctx, hexc("#0E2450"), 3, 0.5)) for k in range(4)])
    for k in range(9):
        circle(ctx, -40 + 10 * k, -50 - 0.6 * (k - 4) ** 2, 3.2, hexc("#FFF8EC"))
    line(ctx, [(0, -40), (0, -26)], hexc("#E8501E"), 3.6)


def head_samba(ctx, t):
    """Samba in disguise: a bright veil over his own short hair, the moustache still showing."""
    _veil(ctx, SAMBA_SARI, GOLD, hexc("#3A2C26"), hexc("#100A08"), parting=False, sindoor=False)
    for d in (-1, 1):
        ctx.move_to(d * 1, 29)
        ctx.curve_to(d * 8, 25, d * 16, 28, d * 22, 32)
        ctx.curve_to(d * 15, 33, d * 7, 32, d * 1, 32)
        ctx.close_path()
        rgba(ctx, hexc("#120A08"), 0.9)
        ctx.fill()


def _stri_head(sari, edge, flowers):
    def head(ctx, t):
        _veil(ctx, sari, edge, hexc("#43343A"), p.HAIR)
        for d in (-1, 1):
            form(ctx, [(d * 47, 16), (d * 54, 24), (d * 47, 40), (d * 40, 24)], GOLD_L, GOLD_D, (40, 14), (56, 42), k=0.2, w=1)
        if flowers:
            for k in range(7):
                circle(ctx, -40 + 13 * k, -78 + 0.9 * (k - 3) ** 2, 4.4, hexc("#FFFEF4"))
    return head


def head_bal(ctx, t):
    """A child: short dark hair with a little tuft, no ornaments but a black dot."""
    hi, lo = hexc("#3A2C26"), hexc("#0E0A08")
    form(ctx, [(-47, -6), (-52, -40), (-36, -74), (0, -84), (36, -74), (52, -40), (47, -6), (38, -34), (14, -48), (-10, -40), (-30, -46), (-42, -26)], hi, lo, (-40, -84), (40, -20),
         k=0.16, w=1)
    form(ctx, [(-6, -82), (2, -100), (14, -96), (8, -80)], hi, lo, (-6, -100), (14, -80), k=0.2, w=0.8)
    circle(ctx, -36, 14, 3, hexc("#1A1010"))


p.CAST.update({"gandhari": (G_SKIN, G_SARI, G_BLOUSE), "rishi": (RISHI_SKIN, p.SARI, p.BLOUSE), "rishi2": (RISHI2_SKIN, p.SARI, p.BLOUSE),
               "yadav": (YAD_SKIN, p.SARI, p.BLOUSE), "yadav2": (YAD2_SKIN, p.SARI, p.BLOUSE), "samba": (SAMBA_SKIN, SAMBA_SARI, SAMBA_BLOUSE),
               "stri": (STRI_SKIN, STRI_SARI, STRI_BLOUSE), "stri2": (STRI2_SKIN, STRI2_SARI, STRI2_BLOUSE), "bal": (BAL_SKIN, p.SARI, p.BLOUSE)})
p.WOMEN.update({"gandhari", "samba", "stri", "stri2"})
p.HEADS.update({"gandhari": head_gandhari, "rishi": head_rishi, "rishi2": head_rishi2, "yadav": head_yadav, "yadav2": head_yadav2,
                "samba": head_samba, "stri": _stri_head(STRI_SARI, hexc("#C8281E"), True), "stri2": _stri_head(STRI2_SARI, GOLD, False),
                "bal": head_bal})


def woman(ctx, x, y, s, t, who, mood="sad", joints=None, kinds=("relaxed", "relaxed"), front=None, flip=False, shiver=0.0, a=1.0, **kw):
    p.maa(ctx, x, y, s, t, pose="stand", mood=mood, who=who, joints=joints, kinds=kinds, front=front, flip=flip, shiver=shiver, a=a, **kw)


def walker(ctx, x, y, t, fn, phase=0.0, amp=8.0):
    """A small step bob so walking people never look frozen."""
    fn(x, y - amp * abs(math.sin(t * 5.2 + phase)))


# =============================================================================
# Props
# =============================================================================
def musal(ctx, x, y, s, ang, glow_a=1.0):
    """The iron pestle of the curse: dark banded iron, red-hot edge while it is born."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 0, 0, 260, hexc("#FF6A2A"), 0.6 * glow_a)
    tube(ctx, [(-150, 0), (-60, 0), (60, 0), (150, 0)], [26, 30, 30, 34], IRON, 16, 2)
    for bx in (-120, -40, 40, 120):
        form(ctx, [(bx - 7, -38), (bx + 7, -38), (bx + 7, 38), (bx - 7, 38)], hexc("#B8C0D0"), hexc("#2A303E"), (bx, -38), (bx, 38), k=0.05, w=1)
    line(ctx, [(-140, -22), (140, -26)], hexc("#FF8A4A"), 3, 0.7 * glow_a)
    ctx.restore()


def reed(ctx, x0, y0, x1, y1, iron=0.0, w=7):
    """An eraka reed; iron = 0..1 turns it into a dark iron rod."""
    c1 = mix(hexc("#C8D86A"), hexc("#4A5262"), iron)
    c2 = mix(hexc("#6A8A2A"), hexc("#1A1E28"), iron)
    line(ctx, [(x0, y0), (x1, y1)], c2, w + 3)
    line(ctx, [(x0, y0), (x1, y1)], c1, w)
    for k in range(1, 5):
        q = k / 5
        circle(ctx, lerp(x0, x1, q), lerp(y0, y1, q), w * 0.75, c2)
    if iron > 0.3:
        glow(ctx, x1, y1, 50, hexc("#FF8A3A"), 0.6 * iron)


def reed_clump(c, x, y, h, n, seed, col=hexc("#5A6A22"), tip=hexc("#C8B05A"), sway=0.0):
    for k in range(n):
        lean = (rnd(k, seed) - 0.5) * 0.7 + sway * math.sin(k)
        hh = h * (0.6 + 0.5 * rnd(k, seed + 1))
        x0 = x + (rnd(k, seed + 2) - 0.5) * 90
        x1, y1 = x0 + math.sin(lean) * hh, y - math.cos(lean) * hh
        c.move_to(x0, y)
        c.curve_to(x0, y - hh * 0.4, x1 - lean * 30, y1 + hh * 0.3, x1, y1)
        stroke(c, col, 4 + 3 * rnd(k, seed + 3), 0.95)
        soft(c, x1, y1 + 10, 5, 18, tip, 0.9)


def broken_reeds(ctx, n, y0, y1, seed=0, iron=1.0):
    for k in range(n):
        x = 60 + rnd(k, seed) * (W - 120)
        y = lerp(y0, y1, rnd(k, seed + 1))
        ang = (rnd(k, seed + 2) - 0.5) * 2.6
        ln = 60 + 90 * rnd(k, seed + 3)
        reed(ctx, x - math.cos(ang) * ln / 2, y - math.sin(ang) * ln / 2, x + math.cos(ang) * ln / 2, y + math.sin(ang) * ln / 2, iron * 0.9, 5)


# =============================================================================
# Dwarka: golden city on the sea (static art cached, water drawn every frame)
# =============================================================================
SKIES = {
    "gold": ((0, "#3A2A6A"), (.24, "#B4546A"), (.42, "#FF9A4A"), (.50, "#FFD88A"), (1, "#3A1A10")),
    "day": ((0, "#3A7AC8"), (.28, "#7EB8E8"), (.44, "#FFE2A8"), (.50, "#FFF0C8"), (1, "#5A3A1A")),
    "storm": ((0, "#101A34"), (.22, "#2A3A66"), (.40, "#6A5A8A"), (.48, "#E0A06A"), (1, "#14101A")),
}
SEA_Y = 760


def _shikhara(c, x, base, w, h, light, dark, flag=True, kalash=True):
    """A Dwarka palace tower: arched body, curved spire with bands, amalaka, kalash and flag."""
    bh = h * 0.42
    form(c, [(x - w / 2, base), (x - w / 2, base - bh), (x + w / 2, base - bh), (x + w / 2, base)], light, dark, (x - w / 2, 0), (x + w / 2, 0), k=0.02, w=1.4)
    for row in range(2):
        for k in range(3):
            ax = x - w * 0.3 + w * 0.3 * k
            ay = base - bh * (0.3 + 0.42 * row)
            c.move_to(ax - w * 0.08, ay + bh * 0.14)
            c.line_to(ax - w * 0.08, ay)
            c.curve_to(ax - w * 0.08, ay - bh * 0.12, ax + w * 0.08, ay - bh * 0.12, ax + w * 0.08, ay)
            c.line_to(ax + w * 0.08, ay + bh * 0.14)
            c.close_path()
            rgba(c, mix(dark, (0, 0, 0), 0.45))
            c.fill()
    top = base - bh
    sw = w * 0.46
    pts = [(x - sw, top), (x - sw * 0.92, top - h * 0.30), (x - sw * 0.55, top - h * 0.50), (x, top - h * 0.58), (x + sw * 0.55, top - h * 0.50),
           (x + sw * 0.92, top - h * 0.30), (x + sw, top)]
    form(c, pts, mix(light, (1, 1, 1), 0.25), dark, (x - sw, 0), (x + sw, 0), k=0.14, w=1.4)
    for k in range(1, 6):
        yy = top - h * 0.095 * k
        hw = sw * (1 - 0.15 * k ** 1.3 / 2.2)
        line(c, [(x - hw, yy), (x + hw, yy)], mix(dark, (0, 0, 0), 0.2), 2.4, 0.6)
    apex = top - h * 0.58
    m.ell = None if False else None
    dv.ell(c, x, apex - 6, sw * 0.32, 9)
    rgba(c, light)
    c.fill()
    if kalash:
        dv.ell(c, x, apex - 24, 9, 12)
        rgba(c, GOLD_L)
        c.fill()
    if flag:
        line(c, [(x, apex - 30), (x, apex - 110)], hexc("#5A3A10"), 3)
        c.move_to(x, apex - 110)
        c.line_to(x + 62, apex - 96)
        c.line_to(x, apex - 80)
        c.close_path()
        rgba(c, hexc("#FF6A1A"))
        c.fill()


def _dome(c, x, base, r, light, dark):
    form(c, [(x - r, base), (x - r * 1.05, base - r * 0.7), (x - r * 0.6, base - r * 1.3), (x, base - r * 1.7), (x + r * 0.6, base - r * 1.3),
             (x + r * 1.05, base - r * 0.7), (x + r, base)], mix(light, (1, 1, 1), 0.2), dark, (x - r, 0), (x + r, 0), k=0.16, w=1.2)
    circle(c, x, base - r * 1.78, 5, GOLD_L)


def _city(c, mood):
    light = {"gold": hexc("#FFD06A"), "day": hexc("#FFE08A"), "storm": hexc("#D8B060")}[mood]
    dark = {"gold": hexc("#9A5A18"), "day": hexc("#B07A20"), "storm": hexc("#5A3E1E")}[mood]
    far_l, far_d = mix(light, hexc("#C88AA0"), 0.35), mix(dark, hexc("#4A2A4A"), 0.35)
    for k in range(12):                                                       # far roofs
        x = -40 + 100 * k + 30 * rnd(k, 3)
        _dome(c, x, 900, 34 + 16 * rnd(k, 4), far_l, far_d)
    for k, (x, h, w) in enumerate(((150, 300, 110), (330, 360, 120), (760, 380, 130), (930, 300, 110))):
        _shikhara(c, x, 940, w, h, mix(light, far_l, 0.4), mix(dark, far_d, 0.4))
    _shikhara(c, 540, 960, 200, 560, light, dark)                               # Krishna's own palace
    for x in (430, 650):
        _shikhara(c, x, 960, 120, 380, light, dark, flag=False)
    for k in range(9):
        _dome(c, 40 + 125 * k, 990, 30 + 10 * rnd(k, 7), light, dark)
    wall = [(-120, 1000), (W + 120, 1000), (W + 120, 1060), (-120, 1060)]       # city wall with battlements
    form(c, wall, mix(light, dark, 0.3), dark, (0, 1000), (0, 1060), k=0.01, w=1.2)
    for k in range(-2, 30):
        x = k * 42
        c.rectangle(x, 986, 24, 16)
        rgba(c, mix(light, dark, 0.3))
        c.fill()
    form(c, [(470, 1060), (470, 1010), (540, 972), (610, 1010), (610, 1060)], mix(dark, (0, 0, 0), 0.5), (0.05, 0.03, 0.02), (540, 972), (540, 1060), k=0.1, w=1)


def dwarka_base(ctx, mood="gold"):
    def draw(c):
        vgrad(c, SKIES[mood])
        if mood == "storm":
            glow(c, 760, 620, 380, hexc("#FFB070"), 0.5)
        else:
            sx, sy = (760, 640)
            glow(c, sx, sy, 520, hexc("#FFE6A0"), 0.7)
            circle(c, sx, sy, 80, hexc("#FFF6D8"))
        lit, shade = {"gold": ("#FFD8A0", "#8A4A6A"), "day": ("#FFFFFF", "#9AB4D8"), "storm": ("#8A86B0", "#1E2440")}[mood]
        for k, (x, y, s) in enumerate(((160, 300, 1.2), (880, 220, 1.3), (520, 420, 0.9), (1000, 470, 0.8))):
            cloud(c, x, y, s, hexc(lit), hexc(shade), k)
        g = cairo.LinearGradient(0, SEA_Y, 0, 1100)
        sea = {"gold": ("#E8A070", "#2A5A7A"), "day": ("#9AD8E8", "#1E6A8A"), "storm": ("#4A5A7A", "#0E2232")}[mood]
        g.add_color_stop_rgb(0, *hexc(sea[0]))
        g.add_color_stop_rgb(1, *hexc(sea[1]))
        c.rectangle(-200, SEA_Y, W + 400, 400)
        c.set_source(g)
        c.fill()
        for k in range(60):
            x, y = rnd(k, 11) * W, SEA_Y + 10 + 200 * rnd(k, 12) ** 1.5
            line(c, [(x - 14, y), (x + 14, y)], (1, 0.95, 0.85), 2, 0.35)
        _city(c, mood)
    stamp(ctx, cached(("dwarka", mood), draw))


def sea_front(ctx, t, y0=1060, mood="gold"):
    """Open sea in front of the city wall down to the bottom edge."""
    top, bot = {"gold": ("#3A7A9A", "#0A1A2A"), "storm": ("#2A4A66", "#060E18"), "day": ("#2A8AAA", "#0A2A3A")}[mood]
    g = cairo.LinearGradient(0, y0, 0, H)
    g.add_color_stop_rgb(0, *hexc(top))
    g.add_color_stop_rgb(1, *hexc(bot))
    ctx.rectangle(-200, y0, W + 400, H - y0 + 200)
    ctx.set_source(g)
    ctx.fill()
    for k in range(26):
        y = y0 + 20 + (H - y0) * (k / 26) ** 1.4
        ph = t * (1.2 + 0.3 * rnd(k, 2)) + k
        ctx.move_to(-200, y)
        for x in range(-200, W + 201, 40):
            ctx.line_to(x, y + (6 + k * 0.6) * math.sin(x * 0.012 + ph))
        stroke(ctx, hexc("#B8E8F0"), 1.5 + k * 0.12, 0.25)


def flood(ctx, t, level, bottom=1100, curl=0.0, mood="gold"):
    """The sea climbing over the city: a wavy translucent body with foam and an optional curling crest."""
    def edge(x):
        return level + 18 * math.sin(x * 0.010 + t * 2.2) + 10 * math.sin(x * 0.027 - t * 3.1)
    ctx.move_to(-200, bottom)
    for x in range(-200, W + 201, 20):
        ctx.line_to(x, edge(x))
    ctx.line_to(W + 200, bottom)
    ctx.close_path()
    g = cairo.LinearGradient(0, level - 30, 0, bottom)
    top = hexc("#5AB8C8") if mood != "storm" else hexc("#3A7A96")
    g.add_color_stop_rgba(0, *top, 0.82)
    g.add_color_stop_rgba(1, *hexc("#0A2438"), 0.96)
    ctx.set_source(g)
    ctx.fill()
    ctx.move_to(-200, edge(-200))
    for x in range(-200, W + 201, 20):
        ctx.line_to(x, edge(x))
    stroke(ctx, hexc("#F0FCFF"), 6, 0.85)
    for k in range(30):
        x = (k * 47 + t * 60) % (W + 200) - 100
        soft(ctx, x, edge(x) + 4, 22, 7, (1, 1, 1), 0.6)
    if curl > 0:                                                              # the big wave rearing up from the right
        cx, cy = lerp(1300, 760, curl), level - 260 * curl
        pts = [(W + 200, bottom), (W + 200, cy - 80), (cx + 120, cy - 200), (cx - 60, cy - 220), (cx - 200, cy - 120), (cx - 170, cy - 40),
               (cx - 90, cy - 110), (cx + 10, cy - 60), (cx - 40, level + 30), (cx - 300, level + 40), (-200, bottom)]
        form(ctx, pts, hexc("#7AD0DC"), hexc("#0A2E44"), (cx, cy - 200), (cx, bottom), k=0.16, w=0)
        for k in range(14):
            an = math.pi * (0.9 + 0.08 * k)
            soft(ctx, cx - 60 + 120 * math.cos(an), cy - 130 + 90 * math.sin(an), 26, 14, (1, 1, 1), 0.8)
        for k in range(24):
            q = (t * 0.7 + rnd(k, 3)) % 1
            circle(ctx, cx - 180 + 260 * rnd(k, 4), cy - 200 - 160 * q, 3 + 4 * rnd(k, 5), (0.94, 0.99, 1), 0.8 * (1 - q))


def hill_road(ctx, t, mood="storm"):
    """Foreground: the hill road out of the city, down to the bottom edge."""
    def draw(c):
        lit, mid, dark = {"storm": ("#8A6A4A", "#4A3424", "#140C08"), "gold": ("#C8905A", "#7A4A28", "#1E0E06")}[mood]
        pts = [(-200, 1110), (200, 1080), (540, 1098), (900, 1072), (W + 200, 1100), (W + 200, H + 100), (-200, H + 100)]
        form(c, pts, hexc(lit), hexc(dark), (0, 1080), (0, H), k=0.12, w=0)
        form(c, [(380, 1094), (700, 1090), (980, H + 100), (100, H + 100)], hexc(mid), hexc(dark), (0, 1090), (0, H), k=0.06, w=0)
        for k in range(40):
            x, y = rnd(k, 21) * W, 1130 + rnd(k, 22) ** 0.8 * 760
            soft(c, x, y, 10 + 18 * rnd(k, 23), 5 + 6 * rnd(k, 24), hexc(dark), 0.5)
        reed_clump(c, 40, 1180, 170, 9, 4, col=hexc("#3A4A1A"))
        reed_clump(c, 1050, 1200, 190, 9, 8, col=hexc("#3A4A1A"))
    stamp(ctx, cached(("road", mood), draw))


# =============================================================================
# Prabhas shore (reeds, rocks, red dusk) and the peepal
# =============================================================================
def prabhas(ctx, t, peepal=False):
    def draw(c):
        vgrad(c, ((0, "#2A1238"), (.25, "#7A2A48"), (.42, "#E0603A"), (.50, "#FFB060"), (1, "#1A0A08")))
        glow(c, 300, 760, 520, hexc("#FFC070"), 0.7)
        circle(c, 300, 770, 96, hexc("#FFE6B0"))
        for k, (x, y, s) in enumerate(((180, 320, 1.1), (860, 260, 1.3), (620, 520, 0.8))):
            cloud(c, x, y, s, hexc("#FFB080"), hexc("#5A1E3A"), k + 4)
        g = cairo.LinearGradient(0, 820, 0, 1020)
        g.add_color_stop_rgb(0, *hexc("#E0804A"))
        g.add_color_stop_rgb(1, *hexc("#3A1A2A"))
        c.rectangle(-200, 820, W + 400, 220)
        c.set_source(g)
        c.fill()
        for k in range(40):
            x, y = rnd(k, 31) * W, 830 + 170 * rnd(k, 32) ** 1.4
            line(c, [(x - 16, y), (x + 16, y)], hexc("#FFD8A0"), 2, 0.4)
        pts = [(-200, 1010), (300, 990), (700, 1004), (W + 200, 986), (W + 200, H + 100), (-200, H + 100)]
        form(c, pts, hexc("#C8844A"), hexc("#2A1208"), (0, 990), (0, H), k=0.12, w=0)
        for k in range(50):
            x, y = rnd(k, 41) * W, 1040 + rnd(k, 42) ** 0.8 * 840
            soft(c, x, y, 12 + 22 * rnd(k, 43), 5 + 6 * rnd(k, 44), hexc("#3A1A0A"), 0.45)
        for x, y, r in ((120, 1060, 70), (980, 1040, 90), (860, 1640, 120)):
            form(c, [(x - r, y), (x - r * 0.7, y - r * 0.8), (x, y - r), (x + r * 0.8, y - r * 0.6), (x + r, y)], hexc("#8A5A3A"), hexc("#1E0E08"), (x - r, y - r), (x + r, y), k=0.16, w=1)
        if peepal:
            tx = 760
            form(c, [(tx - 40, 1060), (tx - 30, 760), (tx - 80, 620), (tx - 40, 600), (tx, 700), (tx + 40, 590), (tx + 70, 620), (tx + 30, 760), (tx + 46, 1060)],
                 hexc("#7A5034"), hexc("#20120A"), (tx - 40, 0), (tx + 46, 0), k=0.12, w=1.5)
            for k in range(28):
                an, r = rnd(k, 51) * math.tau, 60 + 230 * rnd(k, 52)
                x, y = tx + r * math.cos(an) * 1.3, 480 + r * math.sin(an) * 0.7
                soft(c, x, y, 90, 64, hexc("#1E3A1E"), 0.85)
                soft(c, x - 20, y - 18, 50, 30, hexc("#5A8A3A"), 0.55)
        for k, (x, h) in enumerate(((30, 260), (190, 200), (900, 240), (1060, 280))):
            reed_clump(c, x, 1100 + 20 * (k % 2), h, 12, k + 2)
    stamp(ctx, cached(("prabhas", peepal), draw))


# =============================================================================
# Krishna's presence
# =============================================================================
def krishna_sky(ctx, x, y, s, t, a=1.0, pose="bless"):
    """Shri Krishna's calm golden form over the sea: halo light, soft translucent body."""
    glow(ctx, x, y - 700 * s, 620 * s, GOLD_L, 0.55 * a)
    glow(ctx, x, y - 420 * s, 900 * s, hexc("#FFE6A0"), 0.35 * a)
    m.krishna(ctx, x, y, s, t, pose=pose, a=a)


def krishna_close(ctx, t, s, cy=760, x=540, a=1.0, pose="bless"):
    """Close-up: his calm face; the body continues below the frame."""
    m.krishna(ctx, x, cy + 800 * s, s, t, pose=pose, a=a)


# =============================================================================
# Scenes
# =============================================================================
def hook_wide(ctx, t, lv=820, curl=0.75):
    """The payoff picture (frame 0 and the loop): the wave over golden Dwarka, Krishna smiling in the sky."""
    dwarka_base(ctx, "gold")
    krishna_sky(ctx, 540, 1060, 0.62, t, a=0.82)
    flood(ctx, t, lv, bottom=H + 100, curl=curl)
    sparks(ctx, t, 20, GOLD_L, y0=900, y1=200)


class Kyun(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("KYUN", d * 0.7) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 800, 540, 800)
            hook_wide(ctx, t, lv=lerp(860, 800, u), curl=lerp(0.6, 0.85, u))
            ctx.restore()
            hook_text(ctx, t, "KRISHNA KI DWARKA", "KYUN DOOB GAYI?", hold=c - 0.25, fade=0.2, y=250)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.9, 2.05, u), 540, 760, 540, 900)
            dwarka_base(ctx, "gold")
            glow(ctx, 540, 380, 420, GOLD_L, 0.5)
            flood(ctx, t, lerp(820, 700, u), bottom=H + 300, curl=0.0)
            ctx.restore()
            for k in range(18):                                               # bubbles from the drowning spires
                q = (t * 0.9 + rnd(k, 6)) % 1
                circle(ctx, 300 + 480 * rnd(k, 7), lerp(1500, 1000, q), 4 + 6 * rnd(k, 8), (0.9, 0.98, 1), 0.7 * (1 - q))
            _mor_pankh(ctx, 700 + 30 * math.sin(t * 1.4), 1140 + 12 * math.sin(t * 2.2), -0.9 + 0.1 * math.sin(t), 2.0)
            flash(ctx, t, c, (0.85, 0.97, 1), 0.6, 0.3)
        _film_grain(ctx, t)


class Shraap(Cued):
    def beats(self, d):
        return {"s": self.cue("SHRAAP", d * 0.3), "k": max(1.6, self.cue("KI KRISHNA", d * 0.55) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(b["s"], "zap"), (b["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["k"]:
            u = ease_in_out(clamp(t / b["k"]))
            q = ease_out_back(clamp((t - b["s"] + 0.25) / 0.5))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 900, 540, 900)
            kurukshetra(ctx, t, "dusk", sun=False)
            _contact_shadow(ctx, 300, FEET + 8, rx=110, a=0.5)
            _contact_shadow(ctx, 790, FEET + 8, rx=110, a=0.5)
            m.krishna(ctx, 790, FY, 0.76, t, pose="bless", look=-0.3)
            el, wr = (lerp(130, 150, q), lerp(-560, -650, q)), (lerp(110, 250, q), lerp(-470, -720, q))
            woman(ctx, 300, FY, 0.76, t, "gandhari", mood="cry", joints=((-118, -566), (-60, -520), el, wr), kinds=("relaxed", "open"), tear=clamp(t / 1.2),
                  shiver=0.6)
            if q > 0.05:                                                      # the curse: red light from her palm to him
                hx, hy = 300 + wr[0] * 0.76, FY + (wr[1] - 40) * 0.76
                for k in range(14):
                    w = (t * 1.6 + k / 14) % 1
                    circle(ctx, lerp(hx, 760, w), lerp(hy, FY - 560, w) - 40 * math.sin(math.pi * w), 4 + 5 * (1 - w), hexc("#FF5A3A"), 0.8 * clamp(q))
                glow(ctx, hx, hy, 140, hexc("#FF4A2A"), 0.7 * clamp(q))
            dust(ctx, t, 1150, hexc("#FFC07A"), 0.25)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["k"]) / max(0.5, d - b["k"])))
            ctx.save()
            camera(ctx, 1.6, 540, 980, 540, 1000)
            kurukshetra(ctx, t, "dusk", sun=False)
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#1A0806"), 0.35)
            ctx.fill()
            glow(ctx, 200, 700, 520, hexc("#FF5A3A"), 0.35)                     # her curse still burning at the edge
            glow(ctx, 600, 560, 640, GOLD_L, 0.40)
            krishna_close(ctx, t, lerp(2.55, 2.8, u), cy=640, x=560)
            sparks(ctx, t, 22, GOLD_L, seed=4)
            flash(ctx, t, b["k"], (1, 0.95, 0.8), 0.5, 0.3)
        _film_grain(ctx, t)


class Ghamand(Cued):
    def beats(self, d):
        return {"c": max(1.8, self.cue("TO UNHEIN", d * 0.6) - 0.05), "m": self.cue("SHRAAP", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.3, "pop"), (b["c"], "zap"), (b["m"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 900, 540, 900)
            dwarka_base(ctx, "day")
            glow(ctx, 540, 520, 160, GOLD_L, 0.8)                             # Krishna on his palace terrace, watching
            krishna_sky(ctx, 540, 610, 0.13, t)
            hill_road(ctx, t, "gold")
            for x in (130, 380, 720, 950):
                _contact_shadow(ctx, x, FEET + 8, rx=90, a=0.45)
            laugh = abs(math.sin(t * 7))
            purush(ctx, 240, FY - 40, 0.56, t, "yadav2", mood="joy", robe=YAD2_ROBE, border=GOLD,
                   joints=((-124, -570), (-60, -470), (126, -600), (60 + 10 * laugh, -520)), kinds=("relaxed", "fist"))
            purush(ctx, 130, FY, 0.68, t, "yadav", mood="joy", robe=YAD_ROBE, border=hexc("#C8281E"),
                   joints=((-124, -570), (-108, -464), (170, -640), (260, -700)), kinds=("relaxed", "relaxed"))

            def belly(c):
                form(c, [(-70, -470), (70, -470), (96, -380), (70, -300), (-70, -300), (-96, -380)], SAMBA_SARI[0], SAMBA_SARI[2], (-80, -470), (80, -300), k=0.2, w=1.6)
            woman(ctx, 390, FY, 0.68, t, "samba", mood="joy", joints=((-118, -566), (-70, -420), (118, -566), (70, -420)), front=belly)
            purush(ctx, 720, FY, 0.68, t, "rishi", mood="shock", robe=SAFFRON, border=hexc("#8A1E0A"))
            purush(ctx, 950, FY, 0.64, t, "rishi2", mood="anger", robe=OCHRE, border=hexc("#5A1E06"), flip=True)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            q = ease_out_back(clamp((t - b["m"] + 0.2) / 0.6))
            ctx.save()
            camera(ctx, 1.7, 540, 900, 540, 900)
            dwarka_base(ctx, "storm")
            ctx.restore()
            glow(ctx, 540, 560, 600, hexc("#FFD08A"), 0.45)
            s = lerp(2.2, 2.35, u)
            purush(ctx, 470, 640 + 800 * s, s, t, "rishi", mood="anger", robe=SAFFRON, border=hexc("#8A1E0A"),
                   joints=((-124, -570), (-108, -464), (190, -720), (230, -900)), kinds=("relaxed", "open"))
            glow(ctx, 470 + 230 * s, 640 + (800 - 940) * s, 220, GOLD_L, 0.7)
            if q > 0:
                musal(ctx, 560, 1160, 1.5 * q, -0.25, glow_a=1 - 0.5 * u)
                sparkle_burst(ctx, 560, 1160, clamp((t - b["m"]) / 0.8), n=20, r=320)
            _mor_pankh(ctx, 900, 330 + 20 * math.sin(t * 1.3), 0.5, 1.8)
            flash(ctx, t, b["c"], hexc("#FFE0A0"), 0.6, 0.3)
        _film_grain(ctx, t)


def fighter(ctx, x, y, s, t, who, robe, swing, flip=False, iron=0.0, lean=0.0):
    """A Yadava swinging a reed overhead (swing 0..1 = raised -> struck)."""
    sh = (86, -686)
    an = lerp(-2.3, -0.4, swing)
    wr = (sh[0] + 210 * math.cos(an), sh[1] + 210 * math.sin(an))
    el = ((sh[0] + wr[0]) / 2 + 30, (sh[1] + wr[1]) / 2 - 40)
    rx0, ry0 = wr
    rx1, ry1 = wr[0] + 420 * math.cos(an - 0.5), wr[1] + 420 * math.sin(an - 0.5)

    def rod(c):
        reed(c, rx0 - 40 * math.cos(an - 0.5), ry0 - 40 * math.sin(an - 0.5), rx1, ry1, iron, 12)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(lean)
    purush(ctx, 0, 0, s, t, who, mood="anger", robe=robe, border=GOLD, flip=flip,
           joints=((-124, -570), (-60, -520), el, wr), kinds=("fist", "fist"), front=rod)
    ctx.restore()


class Ladai(Cued):
    def beats(self, d):
        return {"c": max(1.8, self.cue("TO POORA", d * 0.55) - 0.05)}

    def events(self, d):
        return [(0.4, "thud"), (1.1, "whoosh"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            sh = 6 * math.sin(t * 40) * math.exp(-((t * 1.4) % 1) * 4)
            ctx.save()
            ctx.translate(sh, 0)
            camera(ctx, lerp(1.0, 1.08, u), 540, 960, 540, 960)
            prabhas(ctx, t)
            glow(ctx, 540, 820, 200, GOLD_L, 0.75)                             # Krishna on the rock, calm, watching
            krishna_sky(ctx, 540, 1000, 0.28, t, pose="stand")
            iron = clamp(t / 1.2)
            for x in (220, 430, 650, 870):
                _contact_shadow(ctx, x, FEET + 8, rx=90, a=0.5)
            sw1 = 0.5 + 0.5 * math.sin(t * 6)
            sw2 = 0.5 + 0.5 * math.sin(t * 6 + 2.6)
            fighter(ctx, 230, FY, 0.66, t, "yadav", YAD_ROBE, sw1, iron=iron, lean=0.06)
            fighter(ctx, 440, FY, 0.66, t, "yadav2", YAD2_ROBE, sw2, flip=True, iron=iron, lean=-0.06)
            fighter(ctx, 660, FY, 0.64, t + 1, "yadav2", YAD3_ROBE, sw2, iron=iron, lean=0.05)
            fighter(ctx, 880, FY, 0.64, t + 2, "yadav", YAD2_ROBE, sw1, flip=True, iron=iron, lean=-0.05)
            for k in range(16):                                               # splinters flying
                q = (t * 1.3 + rnd(k, 2)) % 1
                x0 = 330 + 440 * (k % 2)
                reed(ctx, x0 + 260 * (rnd(k, 3) - .5) * q, 760 - 300 * q + 400 * q * q, x0 + 260 * (rnd(k, 3) - .5) * q + 30, 760 - 300 * q + 400 * q * q + 24, iron, 4)
            dust(ctx, t, 1120, hexc("#E0A070"), 0.55, n=9, r=260)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.12, 1.02, u), 540, 960, 540, 960)
            prabhas(ctx, t)
            for k in range(7):                                                # the fallen far away in the settling dust
                x = 80 + 140 * k + 30 * rnd(k, 9)
                soft(ctx, x, 1050 + 10 * rnd(k, 8), 60, 16, hexc("#2A120A"), 0.8)
            dust(ctx, t, 1060, hexc("#E0A070"), 0.6 * (1 - 0.5 * u), n=9, r=300)
            broken_reeds(ctx, 18, 1240, 1820, seed=3)
            _contact_shadow(ctx, 540, FEET + 8, rx=120, a=0.55)
            glow(ctx, 540, 640, 380, GOLD_L, 0.5)
            m.krishna(ctx, 540, FY, 0.80, t, pose="stand")
            dv.petals(ctx, t, n=10, seed=4, a=0.6)
            ctx.restore()
            flash(ctx, t, c, hexc("#FFD8A0"), 0.4, 0.3)
        _film_grain(ctx, t)


class Nikle(Cued):
    def beats(self, d):
        return {"c": max(1.3, self.cue("ARJUN", d * 0.25) - 0.05), "w": self.cue("SAMUDRA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2, "shimmer"), (b["c"], "soft_thud"), (b["w"], "whoosh"), (b["w"] + 0.5, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 640, 900, 640, 900)
            prabhas(ctx, t, peepal=True)
            for k in range(9):                                                # a column of light lifting him
                x = 700 + 40 * math.sin(k * 1.7)
                ctx.move_to(x - 40, -100)
                ctx.line_to(x + 40, -100)
                ctx.line_to(x + 120, 1100)
                ctx.line_to(x - 120, 1100)
                ctx.close_path()
                rgba(ctx, hexc("#FFF0B0"), 0.05 + 0.05 * u)
                ctx.fill()
            glow(ctx, 700, 800, 300 + 200 * u, GOLD_L, 0.6 + 0.3 * u)
            m.krishna(ctx, 700, FY - 120 * u, 0.64, t, pose="bless", sit=True, a=1 - 0.55 * u)
            sparkle_burst(ctx, 700, 760 - 200 * u, u, n=22, r=320)
            dv.petals(ctx, t, n=14, seed=6, a=0.8)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            w = ease_in_out(clamp((t - b["w"] + 0.1) / 0.9))
            ctx.save()
            camera(ctx, lerp(1.02, 1.08, u), 540, 900, 540, 900)
            dwarka_base(ctx, "storm")
            krishna_sky(ctx, 540, 900, 0.40, t, a=0.30 + 0.35 * w)
            flood(ctx, t, lerp(1010, 900, u) - 200 * w, bottom=1110, curl=0.3 + 0.6 * w, mood="storm")
            hill_road(ctx, t, "storm")
            prog = clamp((t - b["c"]) / 3.0)
            ax = lerp(700, 600, prog)
            for x, sx in ((ax, 1.0), (ax - 340, 0.9), (ax - 500, 0.7), (ax + 280, 0.9)):
                _contact_shadow(ctx, x, FEET + 8, rx=80 * sx, a=0.45)
            walker(ctx, ax + 280, FY - 20, t, lambda x, y: woman(ctx, x, y, 0.60, t, "stri2", mood="sad", flip=True), 1.4)
            walker(ctx, ax - 340, FY, t, lambda x, y: woman(ctx, x, y, 0.68, t, "stri", mood="shock",
                                                             joints=((-118, -566), (-190, -470), (118, -566), (40, -560)), kinds=("relaxed", "relaxed")), 0.5)
            walker(ctx, ax - 500, FY, t, lambda x, y: purush(ctx, x, y, 0.40, t, "bal", mood="sad", robe=BAL_ROBE, border=hexc("#C8281E"),
                                                              joints=((-124, -570), (-108, -464), (150, -620), (220, -700))), 0.9, 5)
            walker(ctx, ax, FY, t, lambda x, y: m.arjun(ctx, x, y, 0.76, t, pose="shield", mood="fear" if w > 0.3 else "calm", look=(-0.5, 0)), 0.0, 6)
            ctx.restore()
            sparks(ctx, t, 18, hexc("#C8F0FF"), seed=7, a=0.7)
            flash(ctx, t, b["w"] + 0.4, (0.8, 0.95, 1), 0.45, 0.3)
        _film_grain(ctx, t)


class Muskaan(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("KRISHNA MUSK", d * 0.6) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.3, "whoosh"), (c, "shimmer"), (c + 0.4, "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 900, 540, 900)
            dwarka_base(ctx, "gold")
            krishna_sky(ctx, 600, 1000, 0.66, t, a=lerp(0.4, 0.95, u))
            flood(ctx, t, lerp(760, 700, u), bottom=1110, curl=0.0)
            hill_road(ctx, t, "gold")
            _contact_shadow(ctx, 300, FEET + 60, rx=150, a=0.5)
            m.arjun(ctx, 300, FY + 60, 0.92, t, back=True)
            woman(ctx, 80, FY + 20, 0.66, t, "stri", mood="shock", flip=True)
            ctx.restore()
            sparks(ctx, t, 20, GOLD_L, seed=2)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            dwarka_base(ctx, "gold")
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#2A1406"), 0.25)
            ctx.fill()
            glow(ctx, 540, 620, 720, GOLD_L, 0.6)
            krishna_close(ctx, t, lerp(2.45, 2.65, u), cy=620)
            flood(ctx, t, 1210, bottom=H + 200, curl=0.0)
            sparkle_burst(ctx, 540, 640, clamp((t - c) / 0.9), n=24, r=420)
            dv.petals(ctx, t, n=22, seed=8, a=0.85)
            flash(ctx, t, c, (1, 0.97, 0.85), 0.7, 0.45)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0, lv=860, curl=0.6)
            hook_text(ctx, 0.0, "KRISHNA KI DWARKA", "KYUN DOOB GAYI?", y=250)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Kyun, Shraap, Ghamand, Ladai, Nikle, Muskaan]
SCENE_CLASSES = {"kyun": Kyun, "shraap": Shraap, "ghamand": Ghamand, "ladai": Ladai, "nikle": Nikle, "muskaan": Muskaan}

UPLOAD = {
    "titles": [
        "Shri Krishna Ki Dwarka Samudra Mein Kyun Doob Gayi? #shorts",
        "Krishna Ki Sone Ki Dwarka Kyun Doobi? Gandhari Ka Shraap #shorts",
        "Dwarka Doobi... Phir Arjun Ne Mudkar Krishna Ko Dekha #shorts",
    ],
    "thumb_text": "DWARKA KYUN DOOBI?",
    "queries": ["dwarka kyun doobi", "krishna ki dwarka", "gandhari ka shraap krishna", "dwarka samudra mein"],
    "description": (
        "Shri Krishna ki sone ki Dwarka samudra mein kyun doob gayi? Mahabharat ke yuddh ke baad Gandhari ne rote hue Krishna ko "
        "shraap diya ki unka vansh bhi mit jaayega, aur Krishna ne muskurakar use sweekar kiya. Chhattis saal baad ghamandi "
        "Yaduvanshi yuvakon ne Samba ko stri bana kar rishiyon ka majaak udaaya, to rishiyon ne loha ke musal ka shraap de diya. "
        "Prabhas ke samudra kinare Yaduvanshi aapas mein lad pade aur poora vansh mit gaya. Krishna ke jaane ke baad Arjun "
        "Dwarka ki striyon aur bachchon ko lekar nikle, aur peechhe samudra ne poori nagri ko dhak liya.\n\n"
        "Aaj Gujarat mein Dwarka ke paas samudra ke neeche puraane patthar ke dhaanche mile hain, jin par shodh abhi bhi chal raha hai.\n\n"
        "Srot: Mahabharat Stri Parva (adhyay 25) aur Mausala Parva (adhyay 1-7), Shrimad Bhagavat Puran Skandh 11 "
        "(adhyay 1, 30, 31). Katha ke kuch vivaran alag sanskaranon mein thode alag milte hain."
    ),
    "tags": [
        "dwarka kyun doobi", "krishna ki dwarka", "dwarka samudra mein", "gandhari ka shraap", "mausala parva", "yaduvansh ka ant",
        "samba musal katha", "arjun dwarka", "shri krishna", "mahabharat", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#ShriKrishna", "#Dwarka"],
    "pinned_comment": (
        "Dwarka ke doobne ka asli kaaran kya tha: Gandhari ka SHRAAP, ya Yaduvanshiyon ka GHAMAND? 🙏 Ek chuno aur wajah likho. "
        "Jai Shri Krishna!"
    ),
}


def thumbnail(ctx):
    """The payoff picture: the wave curling over golden Dwarka and Krishna's calm smile above it."""
    t = 0.6
    ctx.save()
    camera(ctx, 1.04, 540, 900, 540, 900)
    dwarka_base(ctx, "gold")
    krishna_sky(ctx, 540, 1100, 0.70, t, a=0.92)
    flood(ctx, t, 830, bottom=H + 200, curl=0.85)
    ctx.restore()
    sparks(ctx, t, 30, GOLD_L, y0=1000, y1=300)
    hook_text(ctx, 0.0, "KRISHNA KI DWARKA", "KYUN DOOBI?", y=170)
    _film_grain(ctx, t, step=10, alpha=0.03)
