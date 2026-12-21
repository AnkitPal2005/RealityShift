"""Ek Bachche Ki Jidd Par Krishna Ko Jungle Mein Aana Pada (~24 s, 6 scenes / 12 shots, loop). New shaded art, 21 Dec 2026.

  1. jidd    - payoff glimpse: Jatil holds the glowing little matki, Krishna's golden form behind -> dark jungle, Krishna steps out
  2. dar     - Jatil walks the dark jungle path alone, owl eyes, he looks back -> close-up of his frightened face
  3. pukar   - in the hut Maa strokes his head by the diya -> in the jungle he calls with cupped hands, a cowherd with a flute walks in
  4. bhoj    - Jatil tugs the cowherd's hand (jidd) -> the cowherd smiles and puts a tiny matki of dahi in his hands
  5. matki   - at the guru's feast the guru pours and pours, every leaf plate fills -> close: the matki is still full
  6. bhaiya  - the guru and Jatil look up: the cowherd stands as golden Shri Krishna -> close-up of his smile; loop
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
from core.kurukshetra import cached, cloud, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke, tube

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_15_sapna import rays
from longform.mahabharat_3_shrap import _mor_pankh

TOPIC = "KRISHNA MADHUSUDAN BHAIYA JATIL BACHCHE KI JIDD DAHI KI MATKI GURU BHOJ"
OUTPUTS = {"edge": "krishna_madhusudan_bhaiya_short.mp4", "files": "krishna_madhusudan_bhaiya_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 76
MUSIC_SEED = 2122
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "The Gospel of Sri Ramakrishna (Sri Ramakrishna's parable of Jatila and 'Madhusudan Dada'): a poor widow's little son is "
    "afraid to walk through the forest to his teacher's school; his mother tells him to call his brother Madhusudan (Krishna); "
    "a cowherd boy comes and walks him through the forest every day.",
    "Same parable: for the teacher's feast every pupil brings a gift; the boy asks Madhusudan Dada, who gives a small pot of curd; "
    "the pot keeps filling and serves all the guests, and the teacher learns who the 'brother' really is.",
    "Folk retellings differ in small details (the feast is a shraddha or a festival, the gift is curd or milk).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("jidd", "Payoff glimpse: Jatil holds the glowing little matki with Krishna's golden form behind; cut to the dark jungle where "
               "Krishna steps out of golden light",
       [("एक बच्चे की जिद पर,", "EK BACHCHE KI JIDD PAR,"), ("कृष्ण को", "KRISHNA KO"), ("जंगल में आना पड़ा।", "JANGAL MEIN AANA PADA.")], "build"),
    _s("dar", "Jatil walks the dark jungle path alone, owl eyes glow, he looks back; close-up of his frightened face",
       [("जटिल जंगल से", "JATIL JANGAL SE"), ("पाठशाला जाता था,", "PAATHSHAALA JAATA THA,"), ("तो उसे बहुत", "TO USE BAHUT"), ("डर लगता था।", "DAR LAGTA THA.")], "low"),
    _s("pukar", "In the hut Maa strokes his head by the diya; in the jungle he calls with cupped hands and a cowherd with a flute walks in",
       [("मां के कहने पर", "MAA KE KEHNE PAR"), ("मधुसूदन भैया", "MADHUSUDAN BHAIYA"), ("को पुकारा,", "KO PUKAARA,"), ("तो एक ग्वाला", "TO EK GWAALA"),
        ("आ गया।", "AA GAYA.")], "build"),
    _s("bhoj", "Jatil tugs the cowherd's hand, pleading; the cowherd smiles and puts a tiny matki of dahi in his hands",
       [("गुरु जी के भोज पर", "GURU JI KE BHOJ PAR"), ("जिद की,", "JIDD KI,"), ("तो भैया ने", "TO BHAIYA NE"), ("थोड़ा सा दही दिया।", "THODA SA DAHI DIYA.")], "tell"),
    _s("matki", "At the guru's feast the guru pours and pours from the tiny matki, every leaf plate fills; close: the matki is still full",
       [("पर वो छोटी मटकी,", "PAR VO CHHOTI MATKI,"), ("सब मेहमानों को", "SAB MEHMAANON KO"), ("खिलाकर भी", "KHILAAKAR BHI"), ("खाली नहीं हुई।", "KHAALI NAHIN HUI.")], "build"),
    _s("bhaiya", "The guru and Jatil look up: the cowherd stands as golden Shri Krishna; close-up of his smile; loop",
       [("क्योंकि वो भैया,", "KYONKI VO BHAIYA,"), ("खुद कृष्ण थे।", "KHUD KRISHNA THE.")], "awe"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "JIDD": SAFF, "BACHCHE": GOLD_A, "JANGAL": hexc("#8CE08A"), "JATIL": GOLD_A, "DAR": hexc("#FF8A80"),
    "MAA": hexc("#FFB0C8"), "MADHUSUDAN": hexc("#82C4FF"), "BHAIYA": hexc("#82C4FF"), "GWAALA": GOLD_A, "GURU": SAFF, "BHOJ": SAFF,
    "DAHI": hexc("#FFFFFF"), "MATKI": GOLD_A, "KHAALI": hexc("#FF8A80"), "KHUD": GOLD_A,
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
# Cast: Jatil, his widowed Maa, the guru (own faces, hair and clothes; no clones)
# =============================================================================
JATIL_SKIN = (hexc("#F2C49A"), hexc("#CC8C5E"), hexc("#764428"))
JATIL_ROBE = (hexc("#FFF6E0"), hexc("#E2CC9A"), hexc("#7E6436"))
JMAA_SKIN = (hexc("#EDB88E"), hexc("#C27E54"), hexc("#6C3E24"))
JMAA_SARI = (hexc("#F4F2EA"), hexc("#CFCBBE"), hexc("#6A6658"))
JMAA_BLOUSE = (hexc("#9AB8D8"), hexc("#4A6E9A"), hexc("#1A2E4A"))
GURU_SKIN = (hexc("#E2A87A"), hexc("#B47248"), hexc("#5C3418"))
GURU_ROBE = (hexc("#FFC872"), hexc("#E08A2E"), hexc("#7A3A08"))


def head_jatil(ctx, t):
    """A small boy: soft dark hair, the brahmachari's shikha tuft tied at the back, a sandal tilak."""
    hi, lo = hexc("#3A2A22"), hexc("#0C0806")
    form(ctx, [(-47, -4), (-53, -38), (-40, -72), (-8, -86), (30, -80), (50, -52), (48, -6), (40, -30), (20, -44), (0, -38), (-20, -46), (-38, -30)], hi, lo,
         (-40, -86), (40, -20), k=0.16, w=1)
    for k in range(5):                                                        # soft fringe strands
        ctx.move_to(-30 + 12 * k, -70)
        ctx.curve_to(-26 + 12 * k, -58, -24 + 12 * k, -50, -20 + 13 * k, -42)
        stroke(ctx, mix(hi, (1, 1, 1), 0.2), 1.4, 0.5)
    tube(ctx, [(10, -84), (24, -104), (40, -112), (52, -100)], [6, 5.4, 4.6, 3.6], (hexc("#4A3A30"), hexc("#241812"), hexc("#0A0604")), 10, 1)
    circle(ctx, 52, -98, 5, hexc("#C8281E"))                                  # red thread on the shikha
    line(ctx, [(0, -40), (0, -22)], hexc("#F4E2B8"), 5)
    circle(ctx, 0, -24, 3, hexc("#D8401E"))


def head_jmaa(ctx, t):
    """A poor widow: hair under a plain white pallu with a thin blue edge, no sindoor, no bindi."""
    hair_hi, hair_lo = hexc("#4A3C3A"), p.HAIR
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hair_hi, hair_lo, (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(3):                                                    # a few grey strands
            ctx.move_to(d * 4, -57 + 2 * k)
            ctx.curve_to(d * (18 + k), -56 + 3 * k, d * (34 + k), -44 + 3 * k, d * (43 + k), -12 + 5 * k)
            stroke(ctx, hexc("#B8B0A8"), 1.1, 0.55)
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, JMAA_SARI[0], JMAA_SARI[2], (-60, -80), (70, 70), k=0.15, w=1.4,
         blobs=[(-40, -62, 26, 20, (1, 1, 1), 0.6), (62, 40, 16, 60, JMAA_SARI[2], 0.7)])
    for w, c in ((7, hexc("#1E3A6A")), (4.5, hexc("#3A6AB0")), (1.4, hexc("#A8C8F0"))):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


def head_guru(ctx, t):
    """The village guru: grey hair tied in a low knot, short white beard, a broad sandal tilak and a rudraksh band."""
    g1, g2 = hexc("#D8D8DC"), hexc("#7A7A84")
    form(ctx, [(-47, -6), (-52, -38), (-42, -68), (-16, -82), (16, -82), (42, -68), (52, -38), (47, -6), (40, -28), (20, -40), (0, -44), (-20, -40), (-40, -28)],
         g1, g2, (-40, -82), (40, -24), k=0.15, w=1)
    form(ctx, [(30, -70), (56, -80), (70, -62), (62, -42), (42, -50)], g1, g2, (30, -80), (70, -42), k=0.2, w=1)
    for k in range(7):
        circle(ctx, -28 + 9 * k, -74 + 0.9 * (k - 3) ** 2, 3.6, hexc("#6A2E14"))
    for d in (-1, 1):
        form(ctx, [(d * 42, -10), (d * 50, 10), (d * 44, 40), (d * 30, 46), (d * 36, 16)], g1, g2, (-50, -10), (50, 46), w=0.8)
    form(ctx, [(-42, 30), (-30, 56), (-14, 74), (0, 80), (14, 74), (30, 56), (42, 30), (24, 46), (0, 50), (-24, 46)], hexc("#FFFFFF"), hexc("#9A9AA6"),
         (-40, 30), (40, 80), k=0.16, w=1.0)
    for d in (-1, 1):
        form(ctx, [(0, 27), (d * 14, 26), (d * 30, 36), (d * 24, 39), (d * 10, 34), (0, 32)], hexc("#FFFFFF"), hexc("#9A9AA6"), (0, 24), (0, 40), w=0.8)
    for d in (-1, 1):
        line(ctx, [(d * 7, -50), (d * 5, -22)], hexc("#F4E8D0"), 3.6)
    line(ctx, [(0, -46), (0, -24)], hexc("#D8401E"), 3.2)


GWALA_SKIN = (hexc("#8C9AC0"), hexc("#4E5E8E"), hexc("#1A2242"))      # dusky, a hint of Shyam blue
GWALA_ROBE = (hexc("#FFE680"), hexc("#E8B02A"), hexc("#7A5206"))


def head_gwala(ctx, t):
    """Madhusudan bhaiya in disguise: curly dark hair, a simple yellow cowherd's pagdi with a small mor-pankh tucked in."""
    hi, lo = hexc("#2A2030"), hexc("#08060C")
    for d in (-1, 1):
        for k in range(4):
            circle(ctx, d * (44 + 4 * (k % 2)), -40 + 22 * k, 13, lo)
            circle(ctx, d * (43 + 4 * (k % 2)), -42 + 22 * k, 10, hi)
    form(ctx, [(-56, -30), (-58, -62), (-38, -92), (0, -102), (38, -92), (58, -62), (56, -30), (0, -44)], hexc("#FFE680"), hexc("#9A6A0A"), (-50, -100), (54, -30),
         k=0.16, w=1.4, inside=lambda: [(ctx.move_to(-58, -40 - 14 * k), ctx.curve_to(-20, -58 - 14 * k, 20, -46 - 12 * k, 58, -64 - 10 * k),
                                         stroke(ctx, hexc("#B8860E"), 3, 0.5)) for k in range(4)])
    form(ctx, [(50, -50), (74, -40), (80, -10), (66, -14), (54, -36)], hexc("#FFE680"), hexc("#9A6A0A"), (50, -50), (80, -10), k=0.2, w=1)
    _mor_pankh(ctx, 30, -110, 0.35, 0.55)
    line(ctx, [(0, -40), (0, -24)], hexc("#F4E2B8"), 4)


def gwala(ctx, x, y, s, t, joints=None, kinds=("relaxed", "relaxed"), front=None, flip=False, a=1.0, mood="smile", look=(0, 0), flute=True):
    """The cowherd 'Madhusudan bhaiya': yellow dhoti, a bansuri at his side (or at his lips)."""
    def bansuri(c):
        if flute:
            tube(c, [(-150, -470), (-110, -300)], [5.5, 5.5], (hexc("#FFE2A0"), hexc("#C98A34"), hexc("#6A3E10")))
        if front:
            front(c)
    glow(ctx, x, y - 420 * s, 260 * s, GOLD_L, 0.18 * a)
    purush(ctx, x, y, s, t, "gwala", mood=mood, robe=GWALA_ROBE, border=hexc("#C8281E"), joints=joints, kinds=kinds, front=bansuri, flip=flip, a=a, look=look)


p.CAST.update({"gwala": (GWALA_SKIN, p.SARI, p.BLOUSE), "jatil": (JATIL_SKIN, p.SARI, p.BLOUSE), "jmaa": (JMAA_SKIN, JMAA_SARI, JMAA_BLOUSE), "guru": (GURU_SKIN, p.SARI, p.BLOUSE)})
p.WOMEN.add("jmaa")
p.HEADS.update({"jatil": head_jatil, "jmaa": head_jmaa, "guru": head_guru, "gwala": head_gwala})

J_DOWN = ((-110, -566), (-96, -466), (110, -566), (96, -466))
J_FEAR = ((-118, -580), (-40, -640), (118, -580), (40, -640))
J_CALL = ((-130, -650), (-44, -770), (130, -650), (44, -770))
J_HOLD = ((-104, -580), (-48, -520), (104, -580), (48, -520))


def jatil(ctx, x, y, s, t, mood="calm", joints=J_DOWN, kinds=("relaxed", "relaxed"), front=None, flip=False, shiver=0.0, a=1.0, look=(0, 0), tear=0.0):
    purush(ctx, x, y, s, t, "jatil", mood=mood, robe=JATIL_ROBE, border=hexc("#C8601E"), joints=joints, kinds=kinds, front=front, flip=flip, shiver=shiver,
           a=a, look=look, tear=tear)


def guru(ctx, x, y, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), front=None, flip=False, a=1.0, look=(0, 0)):
    purush(ctx, x, y, s, t, "guru", mood=mood, robe=GURU_ROBE, border=hexc("#8A1E0A"), joints=joints, kinds=kinds, front=front, flip=flip, a=a, look=look)


def walker(ctx, x, y, t, fn, phase=0.0, amp=8.0):
    """A small step bob so walking people never look frozen."""
    fn(x, y - amp * abs(math.sin(t * 5.2 + phase)))


# =============================================================================
# Props
# =============================================================================
def matki(ctx, x, y, s, t, shine=0.0, spill=0.0):
    """A small clay pot of dahi with a red cloth tied at the neck; shine = Krishna's light inside it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if shine > 0:
        glow(ctx, 0, -40, 220, GOLD_L, 0.75 * shine)
    form(ctx, [(-34, -80), (-46, -60), (-70, -20), (-66, 30), (-40, 58), (0, 66), (40, 58), (66, 30), (70, -20), (46, -60), (34, -80)],
         hexc("#E0844A"), hexc("#5A2410"), (-60, -70), (60, 60), k=0.2, w=1.6, blobs=[(-30, -20, 18, 34, hexc("#FFB07A"), 0.6)])
    for w, c in ((9, hexc("#7A1410")), (6, hexc("#D8281E")), (1.6, hexc("#FF8A6A"))):
        ctx.move_to(-46, -62)
        ctx.curve_to(-20, -54, 20, -54, 46, -62)
        stroke(ctx, c, w)
    for d in (-1, 1):
        form(ctx, [(d * 40, -62), (d * 56, -44), (d * 50, -30), (d * 36, -52)], hexc("#E8382A"), hexc("#7A1410"), (0, -62), (0, -30), k=0.2, w=1)
    ctx.save()
    ctx.scale(1, 0.34)
    circle(ctx, 0, -84 / 0.34, 36, hexc("#7A3418"))
    circle(ctx, 0, -86 / 0.34, 31, hexc("#FFFCF0"))
    ctx.restore()
    soft(ctx, -8, -90, 18, 5, (1, 1, 1), 0.8)
    if spill > 0:                                                             # dahi heaped above the rim, always more
        form(ctx, [(-32, -86), (-24, -100 - 16 * spill), (0, -108 - 26 * spill), (24, -100 - 16 * spill), (32, -86)], hexc("#FFFFFF"), hexc("#E8E0C8"),
             (0, -130), (0, -86), k=0.2, w=0.8)
    ctx.restore()


def pattal(ctx, x, y, s, fill=0.0):
    """A banana-leaf plate on the ground, a mound of dahi when fill > 0."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.42)
    form(ctx, [(-120, 0), (-90, -40), (0, -56), (90, -40), (120, 0), (90, 40), (0, 56), (-90, 40)], hexc("#7ACB5A"), hexc("#1E5A1A"), (-100, -50), (100, 50),
         k=0.18, w=1.2)
    line(ctx, [(-110, 0), (110, 0)], hexc("#C8F0A0"), 3, 0.7)
    ctx.restore()
    if fill > 0:                                                              # a solid mound of dahi
        f = clamp(fill)
        ctx.save()
        ctx.translate(x, y - 6 * s)
        ctx.scale(s * f, s * f)
        form(ctx, [(-50, 6), (-40, -10), (-16, -24), (0, -28), (16, -24), (40, -10), (50, 6), (0, 14)], hexc("#FFFDF4"), hexc("#CFC6A8"), (0, -28), (0, 14),
             k=0.2, w=1.0)
        soft(ctx, -14, -16, 14, 5, (1, 1, 1), 0.9)
        ctx.restore()


def handi(ctx, x, y, s, fill=0.0):
    """The guru's big brass serving bowl."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-120, -60), (-130, 0), (-100, 50), (0, 70), (100, 50), (130, 0), (120, -60)], hexc("#FFD86A"), hexc("#6A4206"), (-110, -60), (110, 60), k=0.2, w=1.6,
         blobs=[(-60, -10, 26, 40, (1, 1, 1), 0.4)])
    ctx.save()
    ctx.scale(1, 0.3)
    circle(ctx, 0, -60 / 0.3, 122, hexc("#8A5A0E"))
    circle(ctx, 0, -60 / 0.3, 112, hexc("#FFFCF0") if fill > 0 else hexc("#3A2406"))
    ctx.restore()
    ctx.restore()


def dahi_stream(ctx, x0, y0, x1, y1, t, w=14):
    """A thick white ribbon of dahi pouring from the matki into the bowl."""
    ctx.move_to(x0, y0)
    ctx.curve_to(x0 + 10, y0 + 40, x1 - 6, y1 - 80, x1, y1)
    stroke(ctx, hexc("#E8E2D0"), w + 4)
    ctx.move_to(x0, y0)
    ctx.curve_to(x0 + 10, y0 + 40, x1 - 6, y1 - 80, x1, y1)
    stroke(ctx, hexc("#FFFFFF"), w)
    for k in range(5):
        q = (t * 2.2 + k / 5) % 1
        circle(ctx, lerp(x0, x1, q) + 4, lerp(y0, y1, q), 3, hexc("#F0F6FF"), 0.8)


def diya(ctx, x, y, s, t):
    p.diya(ctx, x, y, s, t, lit=1.0, halo=0.6)


# =============================================================================
# Backgrounds (painted down to the bottom edge)
# =============================================================================
def _trees(c, y, n, h, col, seed, sway=0.0):
    for k in range(n):
        x = -120 + (W + 240) * k / (n - 1) + 40 * (rnd(k, seed) - 0.5)
        hh = h * (0.75 + 0.5 * rnd(k, seed + 1))
        form(c, [(x - 16, y), (x - 10, y - hh * 0.55), (x + 10, y - hh * 0.55), (x + 16, y)], col, mix(col, (0, 0, 0), 0.4), (x, y - hh), (x, y), k=0.1, w=0)
        for j in range(5):
            soft(c, x + 70 * (rnd(k * 5 + j, seed + 2) - 0.5), y - hh * (0.55 + 0.4 * rnd(k * 5 + j, seed + 3)), 80 + 40 * rnd(j, seed), 60 + 30 * rnd(j, seed + 4), col, 0.95)


def jungle(ctx, t, mood="dusk"):
    """The forest path to the pathshala: moonlit sky through the trees, layered tree lines, a pale path to the bottom edge."""
    def draw(c):
        sky = {"dusk": ((0, "#0E1830"), (.30, "#263E6A"), (.52, "#6A6E98"), (.62, "#C89A8A"), (1, "#0A0E0A")),
               "night": ((0, "#060A18"), (.35, "#14244A"), (.58, "#2E4870"), (1, "#05080A"))}[mood]
        vgrad(c, sky)
        mx, my = (760, 380)
        glow(c, mx, my, 420, hexc("#CFE0FF"), 0.55)
        circle(c, mx, my, 70, hexc("#F4F6FF"))
        circle(c, mx - 20, my - 12, 16, hexc("#DCE2F2"), 0.7)
        for k in range(50):
            circle(c, rnd(k, 61) * W, 40 + 420 * rnd(k, 62), 1.4 + 1.6 * rnd(k, 63), (1, 1, 1), 0.6 * rnd(k, 64))
        _trees(c, 980, 9, 520, hexc("#22344A"), 3)
        _trees(c, 1060, 8, 620, hexc("#142230"), 7)
        g = cairo.LinearGradient(0, 1000, 0, H)
        g.add_color_stop_rgb(0, *hexc("#1E2E22"))
        g.add_color_stop_rgb(1, *hexc("#060A06"))
        c.rectangle(-200, 1000, W + 400, H)
        c.set_source(g)
        c.fill()
        path = [(500, 1010), (580, 1010), (700, 1200), (820, 1500), (900, H + 100), (180, H + 100), (300, 1500), (430, 1200)]
        form(c, path, hexc("#8A8466"), hexc("#2A2618"), (540, 1010), (540, H), k=0.14, w=0)
        for k in range(30):
            x, y = 300 + 460 * rnd(k, 71), 1100 + 800 * rnd(k, 72)
            soft(c, x, y, 10 + 10 * rnd(k, 73), 4 + 3 * rnd(k, 74), hexc("#4A4430"), 0.6)
        for side in (-1, 1):                                                  # big foreground trunks
            x0 = 60 if side < 0 else W - 60
            form(c, [(x0 - 70, H + 100), (x0 - 50, 600), (x0 - 80, 200), (x0 - 40, -100), (x0 + 40, -100), (x0 + 50, 300), (x0 + 70, 700), (x0 + 90, H + 100)],
                 hexc("#2A2018"), hexc("#060403"), (x0 - 70, 0), (x0 + 90, 0), k=0.1, w=0)
        for k in range(14):
            x = (k % 7) * 180 - 40 + 60 * rnd(k, 81)
            y = 1200 + 600 * (k // 7) + 80 * rnd(k, 82)
            soft(c, x, y, 150, 80, hexc("#0E1E10"), 0.9)
            soft(c, x - 30, y - 30, 80, 40, hexc("#2E4A28"), 0.6)
    stamp(ctx, cached(("jungle", mood), draw))
    for k in range(16):                                                       # fireflies
        q = t * 0.3 + rnd(k, 91) * 6
        x = rnd(k, 92) * W + 50 * math.sin(q * 1.3)
        y = 900 + 600 * rnd(k, 93) + 40 * math.cos(q)
        a = 0.5 + 0.5 * math.sin(t * 3 + k)
        soft(ctx, x, y, 14, 14, hexc("#E8FF8A"), 0.5 * a)
        circle(ctx, x, y, 3, hexc("#FBFFD8"), a)
    for k in range(3):                                                        # low mist
        soft(ctx, (k * 500 + t * 25) % (W + 600) - 300, 1080 + 40 * k, 420, 60, hexc("#A8B8D0"), 0.14)


def owl_eyes(ctx, x, y, t, a=1.0):
    blink = 1.0 if (t % 2.4) > 0.12 else 0.1
    for d in (-1, 1):
        soft(ctx, x + d * 18, y, 16, 16, hexc("#FFD24A"), 0.5 * a)
        ctx.save()
        ctx.translate(x + d * 18, y)
        ctx.scale(1, blink)
        circle(ctx, 0, 0, 9, hexc("#FFE680"), a)
        circle(ctx, 0, 0, 4, hexc("#1A1006"), a)
        ctx.restore()


def hut(ctx, t):
    """Maa's mud hut at night: earthen walls, a small Kanha shelf with a diya and a mor-pankh."""
    def draw(c):
        vgrad(c, ((0, "#2A1A12"), (.55, "#5A3A24"), (.70, "#4A2E1C"), (1, "#1A0E08")))
        for k in range(30):
            soft(c, rnd(k, 1) * W, 150 + 1000 * rnd(k, 2), 70, 22, hexc("#7A5232"), 0.3)
        ctx_r = c
        rrect(ctx_r, 660, 420, 300, 40, 6)
        rgba(ctx_r, hexc("#6A4022"))
        ctx_r.fill()
        g = cairo.LinearGradient(0, 1200, 0, H)
        g.add_color_stop_rgb(0, *hexc("#7A5434"))
        g.add_color_stop_rgb(1, *hexc("#24140A"))
        c.rectangle(-200, 1200, W + 400, H)
        c.set_source(g)
        c.fill()
        for k in range(24):
            soft(c, rnd(k, 5) * W, 1260 + 600 * rnd(k, 6), 40, 10, hexc("#3A2412"), 0.5)
    stamp(ctx, cached(("hut",), draw))
    glow(ctx, 810, 420, 260, GOLD_L, 0.45)
    m.krishna(ctx, 790, 420, 0.13, t, pose="flute", halo=0.6)                 # the little Kanha murti on the shelf
    diya(ctx, 900, 418, 0.55, t)
    _mor_pankh(ctx, 720, 330, -0.4, 0.8)


def ashram(ctx, t):
    """The guru's ashram in morning light: banyan with hanging roots, a thatched kutiya, earth down to the bottom edge."""
    def draw(c):
        vgrad(c, ((0, "#6AA8E0"), (.35, "#B8DCF0"), (.55, "#FFE8B8"), (.60, "#E8C890"), (1, "#5A3A1E")))
        glow(c, 820, 420, 420, hexc("#FFF2C0"), 0.7)
        circle(c, 820, 420, 64, hexc("#FFFBE6"))
        for k, (x, y, s) in enumerate(((180, 260, 1.1), (900, 200, 1.2))):
            cloud(c, x, y, s, hexc("#FFFFFF"), hexc("#A8C0D8"), k + 2)
        _trees(c, 1000, 7, 360, hexc("#4A7A44"), 11)
        rx = 800                                                              # kutiya
        form(c, [(rx - 170, 1040), (rx - 170, 880), (rx + 170, 880), (rx + 170, 1040)], hexc("#D8A870"), hexc("#7A4A22"), (rx, 880), (rx, 1040), k=0.05, w=1)
        form(c, [(rx - 220, 890), (rx, 740), (rx + 220, 890)], hexc("#E0C070"), hexc("#7A5A1A"), (rx, 740), (rx, 890), k=0.08, w=1.4)
        for k in range(12):
            line(c, [(rx - 200 + 36 * k, 880), (rx - 10 + 4 * k, 752)], hexc("#9A7A2A"), 2, 0.5)
        rrect(c, rx - 50, 940, 100, 100, 8)
        rgba(c, hexc("#3A2210"))
        c.fill()
        bx = 170                                                              # banyan
        form(c, [(bx - 70, 1060), (bx - 50, 760), (bx - 120, 600), (bx - 60, 580), (bx, 680), (bx + 60, 570), (bx + 120, 600), (bx + 50, 760), (bx + 80, 1060)],
             hexc("#8A6A4A"), hexc("#2A1A0E"), (bx - 70, 0), (bx + 80, 0), k=0.12, w=1.5)
        for k in range(30):
            an, r = rnd(k, 31) * math.tau, 60 + 260 * rnd(k, 32)
            x, y = bx + r * math.cos(an) * 1.4, 470 + r * math.sin(an) * 0.6
            soft(c, x, y, 100, 70, hexc("#2E5A2A"), 0.9)
            soft(c, x - 20, y - 20, 56, 34, hexc("#7AAA4A"), 0.6)
        for k in range(9):
            x = bx - 200 + 60 * k
            line(c, [(x, 560), (x + 6, 760 + 60 * rnd(k, 33))], hexc("#6A4A2A"), 3, 0.8)
        g = cairo.LinearGradient(0, 1030, 0, H)
        g.add_color_stop_rgb(0, *hexc("#D8A86A"))
        g.add_color_stop_rgb(1, *hexc("#5A3418"))
        c.rectangle(-200, 1030, W + 400, H)
        c.set_source(g)
        c.fill()
        for k in range(40):
            soft(c, rnd(k, 41) * W, 1080 + 800 * rnd(k, 42) ** 0.8, 14 + 16 * rnd(k, 43), 5 + 5 * rnd(k, 44), hexc("#8A5A2E"), 0.45)
        tx = 560                                                              # tulsi chaura
        form(c, [(tx - 50, 1040), (tx - 44, 960), (tx + 44, 960), (tx + 50, 1040)], hexc("#F0D8B0"), hexc("#8A6A44"), (tx, 960), (tx, 1040), k=0.05, w=1)
        for k in range(10):
            soft(c, tx + 50 * (rnd(k, 51) - 0.5), 930 - 50 * rnd(k, 52), 16, 12, hexc("#2E7A2A"), 0.95)
    stamp(ctx, cached(("ashram",), draw))
    for k in range(5):                                                        # havan smoke from the kutiya
        q = (t * 0.2 + k / 5) % 1
        soft(ctx, 960 + 40 * math.sin(q * 6 + k), lerp(860, 400, q), 40 + 80 * q, 30 + 50 * q, hexc("#E8E4E0"), 0.25 * (1 - q))


def guests(ctx, t, y, n, s, seed=0):
    """Seated feast guests in a row, as warm cut-outs."""
    for k in range(n):
        x = 80 + (W - 160) * k / max(1, n - 1)

        def one(x=x, k=k):
            purush(ctx, x, y + 6 * rnd(k, seed), s, t + k, "guru" if k % 3 == 0 else "jatil", robe=GURU_ROBE, down=True,
                   joints=((-110, -570), (-40, -520), (110, -570), (40, -520)))
        m.silhouette(ctx, one, hexc("#6A3A1E"), hexc("#FFD08A"))


# =============================================================================
# Shots
# =============================================================================
def payoff_picture(ctx, t, z=1.0):
    """Frame 0 and the loop: Jatil at the feast holds up the glowing little matki; golden Krishna behind him smiles."""
    ctx.save()
    camera(ctx, z, 540, 1000, 540, 1000)
    ashram(ctx, t)
    glow(ctx, 540, 640, 640, GOLD_L, 0.55)
    rays(ctx, 540, 600, t, 0.5)
    m.krishna(ctx, 560, 1400, 1.0, t, pose="bless", a=0.55)
    for k in range(5):
        pattal(ctx, 120 + 210 * k, 1640 + 30 * (k % 2), 1.3, fill=1.0)
    _contact_shadow(ctx, 520, 1600, rx=170, a=0.5)
    jatil(ctx, 500, 1600, 0.94, t, mood="joy", joints=((-120, -600), (60, -760), (170, -640), (200, -800)), kinds=("open", "open"), look=(0.4, -0.3),
          front=lambda c: matki(c, 150, -820, 1.15, t, shine=1.0, spill=0.6 + 0.4 * math.sin(t * 3) ** 2))
    ctx.restore()
    sparks(ctx, t, 24, GOLD_L, y0=1300, y1=300)


class Jidd(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("KRISHNA KO", d * 0.42) - 0.05)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["c"], "whoosh"), (self.beats(d)["c"] + 0.4, "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            payoff_picture(ctx, t, lerp(1.0, 1.06, ease_in_out(clamp(t / c))))
            hook_text(ctx, t, "EK BACHCHE KI ZIDD", "KRISHNA KO AANA PADA", hold=c - 0.25, fade=0.2, y=250)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 1000, 540, 1000)
            jungle(ctx, t, "night")
            glow(ctx, 640, 760, 300 + 300 * u, GOLD_L, 0.5 + 0.35 * u)
            rays(ctx, 640, 640, t, 0.5 * u)
            _contact_shadow(ctx, 650, FEET + 8, rx=110, a=0.4 * u)
            m.krishna(ctx, lerp(760, 650, u), FY, 0.66, t, pose="flute", a=0.3 + 0.7 * u)
            _contact_shadow(ctx, 330, FEET + 8, rx=80, a=0.5)
            jatil(ctx, 330, FY, 0.50, t, mood="shock" if u < 0.4 else "hope", joints=J_FEAR, kinds=("fist", "fist"), look=(0.5, -0.3))
            ctx.restore()
            sparkle_burst(ctx, 650, 700, u, n=18, r=300)
            flash(ctx, t, c, hexc("#FFE6A8"), 0.55, 0.3)
        _film_grain(ctx, t)


class Dar(Cued):
    def beats(self, d):
        return {"c": max(1.6, self.cue("TO USE", d * 0.55) - 0.05)}

    def events(self, d):
        return [(0.3, "soft_thud"), (self.beats(d)["c"], "tick"), (self.beats(d)["c"] + 0.5, "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, u), 540, 1100, 540, 1100)
            jungle(ctx, t, "dusk")
            owl_eyes(ctx, 150, 640, t)
            owl_eyes(ctx, 930, 560, t + 1.1, 0.8)
            _mor_pankh(ctx, 880, 820 + 10 * math.sin(t * 1.5), 0.7, 0.9)     # a mor-pankh caught on a branch: he is not alone
            x = lerp(420, 560, u)
            _contact_shadow(ctx, x, FY + 4, rx=70, a=0.5)
            walker(ctx, x, FY, t, lambda xx, yy: jatil(ctx, xx, yy, 0.52, t, mood="sad", joints=((-110, -566), (-70, -470), (110, -580), (40, -560)),
                                                        kinds=("relaxed", "fist"), shiver=0.4,
                                                        front=lambda cc: p.kitab(cc, 30, -560, 0.9, 0.2)), 0, 6)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 2.0, 540, 1000, 540, 1000)
            jungle(ctx, t, "night")
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#020610"), 0.35)
            ctx.fill()
            owl_eyes(ctx, 880, 420, t, 1.0)
            s = lerp(2.3, 2.5, u)
            jatil(ctx, 520, 640 + 800 * s, s, t, mood="shock", joints=J_FEAR, kinds=("fist", "fist"), shiver=1.0, look=(0.6 - 1.2 * u, -0.2), tear=0.6)
            glow(ctx, 520, 1500, 500, hexc("#3A5A9A"), 0.25)
        _film_grain(ctx, t)


class Pukar(Cued):
    def beats(self, d):
        return {"c": max(1.3, self.cue("MADHUSUDAN", d * 0.25) - 0.05), "g": self.cue("GWAALA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2, "ghanti"), (b["c"], "whoosh"), (b["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 1000, 540, 1000)
            hut(ctx, t)
            glow(ctx, 540, 900, 520, hexc("#FFC26A"), 0.35)
            diya(ctx, 540, 1250, 1.0, t)
            _contact_shadow(ctx, 330, FEET + 8, rx=110, a=0.5)
            stroke_ = 30 * math.sin(t * 2.4)
            p.maa(ctx, 330, FY, 0.74, t, pose="stand", who="jmaa", mood="smile",
                  joints=((-118, -566), (-100, -470), (190, -640), (300 + stroke_, -600)), kinds=("relaxed", "open"))
            _contact_shadow(ctx, 640, FEET + 8, rx=80, a=0.5)
            jatil(ctx, 640, FY, 0.52, t, mood="hope", look=(-0.6, -0.2))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            g = ease_out_back(clamp((t - b["g"] + 0.4) / 0.8))
            ctx.save()
            camera(ctx, lerp(1.04, 1.0, u), 540, 1000, 540, 1000)
            jungle(ctx, t, "dusk")
            glow(ctx, 790, 820, 360, GOLD_L, 0.55 * g)
            if g > 0:
                _contact_shadow(ctx, 790, FEET + 8, rx=110, a=0.45 * clamp(g))
                walker(ctx, lerp(1000, 790, clamp(g)), FY, t, lambda xx, yy: gwala(ctx, xx, yy, 0.64, t, a=clamp(g), look=(-0.5, 0)), 0, 6 * (1 - u))
            _contact_shadow(ctx, 330, FEET + 8, rx=80, a=0.5)
            call = 4 * math.sin(t * 9)
            jatil(ctx, 330, FY, 0.52, t, mood="shock" if g < 0.3 else "joy", joints=J_CALL, kinds=("open", "open"), look=(0.6, -0.1))
            for k in range(3):                                                # his call rings through the trees
                q = (t * 1.2 + k / 3) % 1
                ctx.new_sub_path()
                ctx.arc(330 + 0.52 * 40, FY - 0.52 * 770 + call, 40 + 220 * q, -0.6, 0.6)
                stroke(ctx, hexc("#FFE6A8"), 4, 0.6 * (1 - q))
            ctx.restore()
            sparkle_burst(ctx, 790, 760, clamp((t - b["g"]) / 0.8), n=16, r=260)
        _film_grain(ctx, t)


class Bhoj(Cued):
    def beats(self, d):
        return {"c": max(1.8, self.cue("TO BHAIYA", d * 0.5) - 0.05), "dh": self.cue("DAHI", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.3, "pop"), (b["c"], "whoosh"), (b["dh"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, u), 540, 1000, 540, 1000)
            jungle(ctx, t, "dusk")
            glow(ctx, 660, 760, 340, GOLD_L, 0.35)
            _contact_shadow(ctx, 660, FEET + 8, rx=110, a=0.45)
            gwala(ctx, 660, FY, 0.64, t, look=(-0.5, 0.2))
            tug = 18 * math.sin(t * 8)
            _contact_shadow(ctx, 380, FEET + 8, rx=80, a=0.5)
            jatil(ctx, 380, FY, 0.52, t, mood="sad", joints=((-120, -580), (-60, -640), (170, -640 + tug), (300, -660 + tug)), kinds=("fist", "fist"),
                  look=(0.6, -0.4))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            q = ease_out_back(clamp((t - b["dh"] + 0.6) / 0.8))
            ctx.save()
            camera(ctx, lerp(1.6, 1.75, u), 540, 960, 540, 960)
            jungle(ctx, t, "dusk")
            glow(ctx, 560, 760, 420, GOLD_L, 0.5)
            mx, my = lerp(640, 470, clamp(q)), lerp(820, 860, clamp(q))
            gwala(ctx, 640, FY, 0.64, t, joints=((-130, -600), (lerp(-140, -230, clamp(q)), lerp(-520, -470, clamp(q))), (124, -570), (106, -466)),
                  kinds=("open", "relaxed"), look=(-0.5, 0.2), flute=False)
            jatil(ctx, 420, FY, 0.52, t, mood="hope" if q < 0.6 else "joy", joints=((-100, -600), (60, -720), (100, -600), (130, -720)), kinds=("open", "open"),
                  look=(0.6, -0.4))
            matki(ctx, mx, my, 0.8, t, shine=0.6 * clamp(q), spill=0.3)
            ctx.restore()
            sparkle_burst(ctx, 470, 820, clamp((t - b["dh"]) / 0.8), n=14, r=200)
        _film_grain(ctx, t)


class Matki(Cued):
    def beats(self, d):
        return {"c": max(1.8, self.cue("KHILAAKAR", d * 0.55) - 0.05), "k": self.cue("KHAALI", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2, "pop"), (0.9, "pop"), (b["c"], "whoosh"), (b["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            u = ease_in_out(clamp(t / b["c"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1000, 540, 1000)
            ashram(ctx, t)
            guests(ctx, t, 1080, 7, 0.34)
            for k in range(5):                                                # leaf plates filling one after another
                pattal(ctx, 120 + 210 * k, 1560 + 40 * (k % 2), 1.2, fill=clamp(t * 1.3 - 0.4 * k))
            _contact_shadow(ctx, 560, FEET + 8, rx=120, a=0.5)
            guru(ctx, 560, FY, 0.72, t, mood="shock" if u > 0.5 else "calm", joints=((-110, -566), (-40, -520), (150, -700), (210, -760)),
                 kinds=("relaxed", "fist"), front=lambda c: matki(c, 220, -720, 1.0, t, shine=0.5, spill=0.6))
            handi(ctx, 760, 1260, 0.9, fill=1.0)
            dahi_stream(ctx, 560 + 0.72 * 240, FY - 0.72 * 770, 760, 1210, t)
            _contact_shadow(ctx, 260, FEET + 8, rx=80, a=0.5)
            jatil(ctx, 260, FY, 0.52, t, mood="joy", look=(0.6, 0))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b["c"]) / max(0.5, d - b["c"])))
            k_ = ease_out_back(clamp((t - b["k"] + 0.3) / 0.6))
            ctx.save()
            camera(ctx, 1.8, 540, 900, 540, 900)
            ashram(ctx, t)
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#2A1406"), 0.30)
            ctx.fill()
            rays(ctx, 540, 900, t, 0.45 + 0.3 * clamp(k_))
            s = lerp(2.0, 2.15, u)
            guru(ctx, 300, 680 + 800 * s, s, t, mood="shock", look=(0.5, 0.4))
            matki(ctx, 640, 1300, lerp(2.4, 2.7, u), t, shine=0.8 + 0.2 * clamp(k_), spill=0.5 + 0.5 * clamp(k_))
            sparkle_burst(ctx, 640, 1100, clamp((t - b["k"]) / 0.9), n=20, r=360)
        _film_grain(ctx, t)


class Bhaiya(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("KHUD", d * 0.45) - 0.05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.2, "whoosh"), (c, "shimmer"), (c + 0.4, "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 1000, 540, 1000)
            ashram(ctx, t)
            glow(ctx, 640, 640, 300 + 300 * u, GOLD_L, 0.5 + 0.3 * u)
            rays(ctx, 640, 600, t, 0.3 + 0.4 * u)
            gwala(ctx, 680, FY, 0.64, t, a=1 - u, look=(-0.4, 0))
            m.krishna(ctx, 680, FY, lerp(0.66, 0.78, u), t, pose="bless", a=u)
            _contact_shadow(ctx, 220, FEET + 8, rx=110, a=0.5)
            guru(ctx, 220, FY, 0.72, t, mood="shock", joints=m_namaste(), kinds=(None, None), look=(0.6, -0.3))
            _contact_shadow(ctx, 420, FEET + 8, rx=80, a=0.5)
            jatil(ctx, 420, FY, 0.52, t, mood="joy", look=(0.6, -0.4))
            ctx.restore()
            sparks(ctx, t, 20, GOLD_L, seed=3)
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.8, 540, 900, 540, 900)
            ashram(ctx, t)
            ctx.restore()
            ctx.rectangle(0, 0, W, H)
            rgba(ctx, hexc("#2A1406"), 0.25)
            ctx.fill()
            glow(ctx, 540, 620, 720, GOLD_L, 0.6)
            rays(ctx, 540, 560, t, 0.5)
            m.krishna(ctx, 540, 690 + 800 * lerp(2.45, 2.65, u), lerp(2.45, 2.65, u), t, pose="bless")
            sparkle_burst(ctx, 540, 640, clamp((t - c) / 0.9), n=24, r=420)
            dv.petals(ctx, t, n=22, seed=8, a=0.85)
            flash(ctx, t, c, (1, 0.97, 0.85), 0.7, 0.45)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            payoff_picture(ctx, 0.0)
            hook_text(ctx, 0.0, "EK BACHCHE KI ZIDD", "KRISHNA KO AANA PADA", y=250)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


def m_namaste():
    from core.hastinapur import NAMASTE
    return NAMASTE


SCENES = [Jidd, Dar, Pukar, Bhoj, Matki, Bhaiya]
SCENE_CLASSES = {"jidd": Jidd, "dar": Dar, "pukar": Pukar, "bhoj": Bhoj, "matki": Matki, "bhaiya": Bhaiya}

UPLOAD = {
    "titles": [
        "Ek Bachche Ki Jidd... Phir Krishna Ko Jungle Mein Aana Pada #shorts",
        "Krishna Ne Ek Garib Bachche Ko Dahi Ki Matki Kyun Di? #shorts",
        "Madhusudan Bhaiya Kaun The? Krishna Ki Chamatkari Matki #shorts",
    ],
    "thumb_text": "MATKI KHAALI KYUN NAHI HUI?",
    "queries": ["krishna bachche ki katha", "madhusudan bhaiya katha", "krishna dahi matki chamatkar", "krishna bhakt bachcha kahani"],
    "description": (
        "Krishna bachche ki katha: Madhusudan bhaiya aur dahi ki matki ka chamatkar.\n\n"
        "Ek garib vidhva maa ka chhota beta Jatil roz jungle ke raste paathshaala jaata tha, aur use bahut dar lagta tha. Maa ne kaha, "
        "dar lage to apne Madhusudan bhaiya ko pukaarna. Jatil ne pukaara to ek gwaala aa gaya aur roz use jungle paar karaane laga. "
        "Guru ji ke bhoj par sab bachche bhent laaye, to Jatil ne bhaiya se jidd ki. Bhaiya ne bas ek chhoti si matki dahi di, par wo "
        "matki saare mehmaanon ko khilaakar bhi khaali nahi hui. Kyunki Madhusudan bhaiya khud Shri Krishna the.\n\n"
        "Srot: Sri Ramakrishna dwara sunaayi gayi Jatil aur Madhusudan Dada ki katha (The Gospel of Sri Ramakrishna). "
        "Lok kathaon mein kuch vivaran alag milte hain (bhoj ka avsar, dahi ya doodh)."
    ),
    "tags": [
        "krishna bachche ki katha", "madhusudan bhaiya", "jatil krishna katha", "krishna dahi matki", "krishna chamatkar",
        "ramakrishna katha", "bal bhakt katha", "shri krishna", "krishna bhakti", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#ShriKrishna", "#KrishnaBhakti"],
    "pinned_comment": (
        "Jatil ko Krishna kyun mile: maa ki SIKH maan kar pukaarne se, ya bachche ki sachchi JIDD se? 🙏 Ek chuno aur wajah likho. "
        "Jai Shri Krishna!"
    ),
}


def thumbnail(ctx):
    """The payoff picture: Jatil holds up the glowing matki, golden Krishna smiles behind him."""
    payoff_picture(ctx, 0.6, 1.02)
    hook_text(ctx, 0.0, "BACHCHE KI ZIDD", "KRISHNA AAYE!", y=170)
    _film_grain(ctx, 0.6, step=10, alpha=0.03)
