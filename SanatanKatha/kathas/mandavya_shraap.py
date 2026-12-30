"""Dharmaraj Ko Shraap: Rishi Mandavya aur Vidur (~38 s, 10 scenes). PAPER CUT-OUT, bright court and forest palette.

Slot: Sun 3 Jan 2027. Script approved in chat 29 Dec 2026. The punishment is shown only as a red shadow on a wall.

  1. hook    - The court of justice: Dharmaraj under the great scales; the scales tip against his own seat
  2. tap     - Morning ashram: the rishi in silence; two thieves hide a sack behind his hut
  3. saza    - The king points; the red shadow of a trident falls over the seated rishi
  4. bach    - His own light breaks the shadow; he climbs a stair of cloud
  5. sawal   - Rishi and Dharmaraj face to face: what was my crime?
  6. bachpan - A sunny meadow: a little boy, a straw, a beetle
  7. tol     - The scales: a straw in one pan, a trident in the other
  8. jao     - Water from the kamandal; Dharmaraj's crown leaves him
  9. vidur   - A star falls to earth: Vidur stands in Hastinapur, the old light behind him
 10. balak   - The boy and the scales look at us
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
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, stroke

from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "RISHI MANDAVYA NE DHARMARAJ KO SHRAAP DIYA VIDUR KA JANM"
OUTPUTS = {"edge": "mandavya_shraap_short.mp4", "files": "mandavya_shraap_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 78
MUSIC_SEED = 301
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42
LENGTH_TEST_WORDS = 115


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Mahabharata, Adi Parva: thieves leave stolen goods in Sage Mandavya's hermitage and he is punished in their place; he asks "
    "Dharma why, and hears it is for hurting insects as a boy (read via the Wikipedia article 'Mandavya', 29 Dec 2026).",
    "Mahabharata, Adi Parva: Mandavya curses Dharma to be born a human, and Dharma is born as Vidura (same article, 29 Dec 2026).",
    "Note: Dharma, the lord of justice, is often identified with Yama. Versions differ on the age below which a child carries no sin, so the "
    "video names no age.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Dharmaraj under the great golden scales; the scales tip toward his own seat",
     "vo": [("open", [("जो सबका न्याय करते हैं,", "JO SABKA NYAAY KARTE HAIN,"), ("एक दिन, उनका भी न्याय हुआ।", "EK DIN, UNKA BHI NYAAY HUA.")], 0.14)]},
    {"key": "tap", "text": "", "visual": "Rishi Mandavya in silent tapasya; two thieves hide a sack behind his hut and run",
     "vo": [("tell", [("ऋषि मांडव्य तप में बैठे थे।", "RISHI MANDAVYA TAP MEIN BAITHE THE."), ("चोर, चोरी का माल", "CHOR, CHORI KA MAAL"),
                      ("उनके आश्रम में छिपाकर भाग गए।", "UNKE AASHRAM MEIN CHHIPAAKAR BHAAG GAYE.")], 0.10)]},
    {"key": "saza", "text": "", "visual": "The king points; the red shadow of a trident falls over the calm rishi",
     "vo": [("low", [("राजा ने ऋषि को ही,", "RAAJA NE RISHI KO HI,"), ("शूली की सज़ा दे दी।", "SHOOLI KI SAZA DE DI.")], 0.14)]},
    {"key": "bach", "text": "", "visual": "His own light breaks the shadow; he climbs a stair of cloud to Dharmaraj",
     "vo": [("awe", [("तप के बल से, ऋषि बच गए।", "TAP KE BAL SE, RISHI BACH GAYE."), ("और सीधे, धर्मराज के पास पहुंचे।", "AUR SEEDHE, DHARMARAJ KE PAAS PAHUNCHE.")], 0.12)]},
    {"key": "sawal", "text": "", "visual": "Rishi and Dharmaraj face to face",
     "vo": [("low", [("पूछा, मेरा अपराध क्या था?", "POOCHHA, MERA APRADH KYA THA?")], 0.14)]},
    {"key": "bachpan", "text": "", "visual": "A sunny meadow: a little boy with a straw and a beetle",
     "vo": [("tell", [("जवाब मिला,", "JAWAAB MILA,"), ("बचपन में तुमने, छोटे कीड़ों को सताया था।", "BACHPAN MEIN TUMNE, CHHOTE KEEDON KO SATAAYA THA.")], 0.12)]},
    {"key": "tol", "text": "", "visual": "The scales: a straw in one pan, a trident in the other",
     "vo": [("build", [("ऋषि बोले, एक बच्चे की भूल पर,", "RISHI BOLE, EK BACHCHE KI BHOOL PAR,"), ("इतनी बड़ी सज़ा?", "ITNI BADI SAZA?")], 0.12)]},
    {"key": "jao", "text": "", "visual": "Water from the rishi's hand; Dharmaraj's crown lifts away",
     "vo": [("punch", [("जाओ, तुम भी", "JAAO, TUM BHI"), ("मनुष्य बनकर जन्म लो।", "MANUSHYA BANKAR JANM LO.")], 0.14)]},
    {"key": "vidur", "text": "", "visual": "A star falls to earth; Vidur stands in Hastinapur with the old light behind him",
     "vo": [("awe", [("और धर्मराज,", "AUR DHARMARAJ,"), ("विदुर बनकर धरती पर आए।", "VIDUR BANKAR DHARTI PAR AAYE.")], 0.14)]},
    {"key": "balak", "text": "", "visual": "The boy beside the scales looks at us",
     "vo": [("ask", [("क्या बचपन की गलती की भी,", "KYA BACHPAN KI GALTI KI BHI,"), ("सज़ा होनी चाहिए?", "SAZA HONI CHAAHIYE?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"DHARMARAJ": GOLD_A, "MANDAVYA": hexc("#FFB06A"), "VIDUR": hexc("#82C4FF"), "SAZA": hexc("#FF8A80")})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast (keys suffixed _mv)
MV_SKIN = (hexc("#E8B486"), hexc("#B87C50"), hexc("#5E3A20"))
MV_ROBE = (hexc("#FFC46A"), hexc("#EE7E1E"), hexc("#8A3A06"))
DR_SKIN = (hexc("#8AA8D8"), hexc("#4A6AAA"), hexc("#1C2E5E"))
DR_ROBE = (hexc("#FF9A7A"), hexc("#C8283A"), hexc("#560818"))
RJ_SKIN = (hexc("#EDBC90"), hexc("#C08658"), hexc("#683E20"))
RJ_ROBE = (hexc("#C89AF0"), hexc("#7A3AB8"), hexc("#30104E"))
CH_SKIN = (hexc("#C89068"), hexc("#8E5C3A"), hexc("#442614"))
CH_ROBES = ((hexc("#7A8AA8"), hexc("#3E4C6A"), hexc("#161E30")), (hexc("#A89070"), hexc("#6A543A"), hexc("#2C2012")))
BK_SKIN = (hexc("#F8CFA6"), hexc("#D49A6C"), hexc("#7E4C2C"))
BK_ROBE = (hexc("#FFF0A8"), hexc("#F0B02E"), hexc("#8A5A0A"))
STATE = {"crown": True}

p.MOODS.setdefault("hollow", (0.42, 0.0, 6.0, 0.0, 0.0, 2.4))
p.MOODS.setdefault("dhyaan", (0.02, 0, 0.5, 0, 0.0, -1.6))


def head_mandavya(ctx, t):
    """Rishi Mandavya: tawny-grey jata wound in a high coil, a full split beard, a sandal half-moon and rudraksha."""
    hi, lo = hexc("#D8C4A8"), hexc("#6E5A46")
    for d in (-1, 1):
        form(ctx, [(d * 40, -36), (d * 55, -14), (d * 60, 40), (d * 66, 92), (d * 52, 84), (d * 44, 30), (d * 43, 0)], hi, lo, (-60, -36), (64, 90), k=0.16, w=1)
        form(ctx, [(d * 1, 46), (d * 20, 40), (d * 40, 6), (d * 45, 44), (d * 34, 92), (d * 14, 134), (d * 5, 100)], hi, lo, (-40, 10), (40, 130), k=0.15, w=1)
        for k in range(3):
            ctx.move_to(d * (12 + 8 * k), 52 - 4 * k)
            ctx.curve_to(d * (16 + 8 * k), 72, d * (16 + 5 * k), 90, d * (12 + 2 * k), 114 - 6 * k)
            stroke(ctx, hexc("#5E4C3A"), 1.6, 0.55)
        form(ctx, [(0, 23), (d * 14, 20), (d * 32, 28), (d * 38, 46), (d * 20, 34), (0, 30)], hi, lo, (0, 18), (0, 46), k=0.14, w=0.8)
    m.fringe(ctx, hi, lo)
    for k, (w, y) in enumerate(((46, -74), (38, -100), (28, -124), (16, -144))):
        form(ctx, [(-w, y + 10), (-w - 4, y - 6), (0, y - 20), (w + 4, y - 6), (w, y + 10), (0, y + 16)], hi, lo, (-w, y - 18), (w, y + 14), k=0.2, w=1.2)
    for k in range(9):
        circle(ctx, -44 + 11 * k, -66 - 0.35 * (16 - (k - 4) ** 2), 6, hexc("#6A2E14"))
        circle(ctx, -45 + 11 * k, -68 - 0.35 * (16 - (k - 4) ** 2), 2.4, hexc("#D88A4A"))
    ctx.new_sub_path()
    ctx.arc(0, -46, 17, 0.35, math.pi - 0.35)
    stroke(ctx, hexc("#FFF2D8"), 5)
    circle(ctx, 0, -36, 4, hexc("#D8301E"))


def head_dharma(ctx, t):
    """Dharmaraj: blue-skinned, a grand upturned moustache, buffalo-horn crown of gold with a red stone."""
    hi, lo = hexc("#2E2A44"), hexc("#0A0816")
    for d in (-1, 1):
        form(ctx, [(d * 36, -40), (d * 56, -20), (d * 62, 24), (d * 66, 66), (d * 50, 72), (d * 44, 20)], hi, lo, (-60, -40), (60, 70), w=1)
        form(ctx, [(0, 25), (d * 14, 21), (d * 32, 26), (d * 50, 8), (d * 58, -8), (d * 54, 20), (d * 34, 36), (d * 12, 33), (0, 30)], hi, lo, (0, -4), (0, 36), k=0.15, w=0.9)
        circle(ctx, d * 51, 30, 8, GOLD_L)
        gem(ctx, d * 51, 46, 6, hexc("#F0B02E"))
    m.fringe(ctx, hi, lo)
    if STATE["crown"]:
        for d in (-1, 1):
            form(ctx, [(d * 30, -72), (d * 76, -78), (d * 108, -118), (d * 104, -176), (d * 90, -134), (d * 66, -108), (d * 28, -104)], hexc("#FFF0C0"), hexc("#A8701A"),
                 (0, -176), (0, -72), k=0.18, w=1.6)
        mukut(ctx, h=118, stone="#E8202E")
    line(ctx, [(0, -42), (0, -18)], hexc("#FF5A3A"), 6)
    line(ctx, [(-22, -36), (22, -36)], hexc("#FFF2D8"), 3)


def head_raja(ctx, t):
    """The hasty king: clipped black beard, a feathered crown with a violet stone."""
    m.dark_beard(ctx)
    m.fringe(ctx, hexc("#3A2A2A"), hexc("#100A0A"))
    for d in (-1, 1):
        circle(ctx, d * 50, 26, 6, GOLD_L)
    form(ctx, [(0, -120), (20, -176), (8, -214), (-16, -180), (-10, -124)], hexc("#FFFFFF"), hexc("#B8A0D8"), (0, -210), (0, -120), k=0.2, w=1)
    mukut(ctx, h=112, stone="#8A3AE0")
    line(ctx, [(0, -40), (0, -22)], hexc("#D8301E"), 5)


def _head_chor(ctx, i):
    """A thief: a cloth wound over nose and mouth, a knotted head-scarf."""
    a, b, c = CH_ROBES[i]
    form(ctx, [(-47, 6), (0, 0), (47, 6), (44, 40), (20, 62), (0, 68), (-20, 62), (-44, 40)], a, c, (-40, 6), (40, 60), k=0.12, w=1.4)
    form(ctx, [(-54, -16), (-58, -56), (-30, -86), (6, -90), (42, -80), (58, -48), (54, -16), (0, -36)], b, c, (-50, -86), (50, -20), k=0.17, w=1.4)
    form(ctx, [(48, -40), (84, -56), (96, -36), (70, -30), (92, -8), (66, -10), (48, -24)], a, c, (48, -56), (92, -10), k=0.1, w=1.2)


def head_balak(ctx, t):
    """The boy Mandavya: round tousled hair with a tuft, a kohl dot, one bead at the throat."""
    hi, lo = hexc("#5A3A2A"), hexc("#1A0E0A")
    form(ctx, [(-49, 0), (-56, -40), (-38, -78), (0, -90), (38, -78), (56, -40), (49, 0), (42, -30), (26, -20), (12, -36), (-6, -20), (-20, -38), (-40, -22)], hi, lo, (-46, -86), (46, -14),
         k=0.18, w=1.2)
    form(ctx, [(-8, -84), (-14, -118), (6, -132), (8, -110), (24, -114), (12, -84)], hi, lo, (0, -130), (0, -84), k=0.2, w=1)
    circle(ctx, 33, 16, 3.6, hexc("#140C0C"))


p.CAST.update({"mandavya_mv": (MV_SKIN, p.SARI, p.BLOUSE), "dharma_mv": (DR_SKIN, p.SARI, p.BLOUSE), "raja_mv": (RJ_SKIN, p.SARI, p.BLOUSE),
               "chor0_mv": (CH_SKIN, p.SARI, p.BLOUSE), "chor1_mv": (CH_SKIN, p.SARI, p.BLOUSE), "balak_mv": (BK_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"mandavya_mv": head_mandavya, "dharma_mv": head_dharma, "raja_mv": head_raja, "chor0_mv": lambda c, t: _head_chor(c, 0),
                "chor1_mv": lambda c, t: _head_chor(c, 1), "balak_mv": head_balak})

REST = ((-126, -570), (-110, -464), (126, -570), (110, -464))
DHYAAN = ((-140, -560), (-46, -424), (140, -560), (46, -424))           # hands in the lap
KNEES = ((-150, -570), (-150, -424), (150, -570), (150, -424))
POINT = ((-126, -570), (-104, -470), (178, -680), (300, -700))
ASK = ((-126, -570), (-104, -470), (160, -610), (244, -650))
ANJALI = ((-126, -570), (-104, -470), (170, -640), (258, -716))         # water in the raised palm
SACK = ((-150, -640), (-60, -700), (150, -640), (60, -700))
STRAW = ((-120, -560), (-100, -470), (140, -540), (210, -440))
SHOCKED = ((-160, -620), (-180, -740), (160, -620), (180, -740))


def rishi(ctx, x, s, t, mood="calm", joints=REST, kinds=("relaxed", "relaxed"), flip=False, down=False, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "mandavya_mv", mood=mood, robe=MV_ROBE, border=hexc("#C8301E"), joints=joints, kinds=kinds, flip=flip, down=down, **kw)


def dharma(ctx, x, s, t, mood="calm", joints=REST, kinds=("relaxed", "relaxed"), flip=False, down=False, feet=FG, crowned=True, **kw):
    STATE["crown"] = crowned
    purush(ctx, x, feet, s, t, "dharma_mv", mood=mood, robe=DR_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, down=down, **kw)


def raja(ctx, x, s, t, mood="anger", joints=POINT, kinds=("fist", "relaxed"), flip=False, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "raja_mv", mood=mood, robe=RJ_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, **kw)


def potli(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    form(c, [(-100, 30), (-92, -40), (-40, -84), (40, -84), (92, -40), (100, 30), (60, 80), (-60, 80)], hexc("#C89A5A"), hexc("#5E3A16"), (-90, -80), (90, 80), k=0.18, w=2.4)
    form(c, [(-30, -80), (-52, -130), (0, -112), (52, -130), (30, -80)], hexc("#E0B878"), hexc("#7A5226"), (0, -130), (0, -80), k=0.12, w=2)
    line(c, [(-34, -82), (34, -82)], hexc("#B8201E"), 11)
    for dx, dy in ((-60, -66), (-10, -96), (54, -72)):
        circle(c, dx, dy, 15, GOLD_D)
        circle(c, dx - 1, dy - 2, 12, GOLD_L)
    c.restore()


def chor(ctx, i, x, s, t, flip=False, feet=FG, sack=True):
    purush(ctx, x, feet, s, t, f"chor{i}_mv", mood="shock", robe=CH_ROBES[i], border=hexc("#2A1E1A"), joints=SACK if sack else REST, kinds=("fist", "fist"), flip=flip,
           front=(lambda c: potli(c, 0, -620, 0.95)) if sack else None, look=(0.8 * (-1 if flip else 1), 0))


def balak(ctx, x, s, t, mood="smile", joints=STRAW, kinds=("relaxed", "relaxed"), flip=False, feet=FG, straw=True, **kw):
    """The rig at child size with a larger head: the body shrinks under it."""
    def front(c):
        if straw:
            hx, hy = joints[3]
            line(c, [(hx - 10, hy - 30), (hx + 130, hy + 190)], hexc("#8A6A1E"), 9)
            line(c, [(hx - 10, hy - 30), (hx + 130, hy + 190)], hexc("#FFE27A"), 5)
        c.save()                                                  # the big round child's head over the small one
        c.translate(0, -890)
        c.scale(1.70, 1.70 * 1.14 / 0.76)
        p.face(c, t, "balak_mv", mood, **kw)
        c.restore()
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(1.14, 0.76)
    purush(ctx, 0, 0, s, t, "balak_mv", mood=mood, robe=BK_ROBE, border=hexc("#D8401E"), joints=joints, kinds=kinds, flip=flip, front=front)
    ctx.restore()


def vidur(ctx, x, s, t, mood="calm", feet=FG, **kw):
    purush(ctx, x, feet, s, t, "vidur", mood=mood, joints=NAMASTE, kinds=(None, None), **kw)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w, h = 340 * s * wide, 1120 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - h, 2 * w, h + 60))


def dim(ctx, a, col=(0.10, 0.03, 0.08)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ props
def trishul(ctx, x, y, s, light, dark, w=2.0):
    """A trident standing on (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-11, 0), (-11, -520), (11, -520), (11, 0)], light, dark, (-11, 0), (11, 0), k=0.02, w=w)
    form(ctx, [(-15, -500), (-18, -640), (0, -740), (18, -640), (15, -500)], light, dark, (-18, 0), (18, 0), k=0.1, w=w)
    for d in (-1, 1):
        form(ctx, [(d * 6, -500), (d * 74, -520), (d * 96, -600), (d * 82, -700), (d * 128, -610), (d * 108, -500), (d * 40, -462), (d * 6, -470)], light, dark, (0, -700), (0, -470), k=0.16, w=w)
    ctx.restore()


def taraazu(ctx, x, y, s, tilt, left=None, right=None):
    """The scales of justice hung at (x, y); tilt > 0 = the right pan goes down. left/right(ctx) draw in pan space."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(0, -160), (0, 0)], GOLD_D, 16)
    line(ctx, [(-3, -160), (-3, 0)], GOLD_L, 5)
    c, si = math.cos(tilt), math.sin(tilt)
    ends = [(-330 * c, -330 * si), (330 * c, 330 * si)]
    for (ex, ey), fn in zip(ends, (left, right)):
        for dx in (-105, 0, 105):
            line(ctx, [(ex, ey), (ex + dx, ey + 300)], GOLD_D, 5)
        if fn:
            ctx.save()
            ctx.translate(ex, ey + 306)
            fn(ctx)
            ctx.restore()
        form(ctx, [(ex - 128, ey + 296), (ex + 128, ey + 296), (ex + 92, ey + 352), (ex, ey + 372), (ex - 92, ey + 352)], GOLD_L, GOLD_D, (ex - 120, ey + 296), (ex + 120, ey + 370), k=0.14, w=2.4)
    ctx.save()
    ctx.rotate(tilt)
    form(ctx, [(-344, -10), (-180, -22), (0, -34), (180, -22), (344, -10), (344, 10), (0, 20), (-344, 10)], GOLD_L, GOLD_D, (0, -34), (0, 20), k=0.08, w=2.4)
    for d in (-1, 1):
        circle(ctx, d * 334, 0, 17, GOLD_L)
    ctx.restore()
    circle(ctx, 0, 0, 34, GOLD_D)
    circle(ctx, 0, -2, 28, GOLD_L)
    gem(ctx, 0, 0, 14, hexc("#E8202E"))
    ctx.restore()


def bhring(ctx, x, y, s, tq, seed=0, col="#E8302E"):
    """A round paper beetle that waddles."""
    ctx.save()
    ctx.translate(x + 7 * math.sin(tq * 5 + seed), y)
    ctx.rotate(0.12 * math.sin(tq * 7 + seed))
    ctx.scale(s, s)
    for k in (-1, 0, 1):
        for d in (-1, 1):
            line(ctx, [(k * 22, 10), (k * 28, 10 + d * 34 + 4 * math.sin(tq * 14 + k))], hexc("#1E1216"), 6)
    circle(ctx, 46, 2, 20, hexc("#1E1216"))
    for d in (-1, 1):
        line(ctx, [(56, -10), (76, -10 + d * 16)], hexc("#1E1216"), 4)
        circle(ctx, 52, 2 + d * 8, 5, (1, 1, 1))
    form(ctx, [(-46, 4), (-32, -30), (4, -38), (36, -20), (40, 6), (30, 28), (0, 38), (-34, 28)], mix(hexc(col), (1, 1, 1), 0.3), hexc(col), (-30, -36), (30, 36), k=0.18, w=2)
    line(ctx, [(-44, 4), (38, 4)], hexc("#1E1216"), 4)
    for dx, dy in ((-20, -14), (12, -18), (-16, 20), (14, 20)):
        circle(ctx, dx, dy, 6, hexc("#1E1216"))
    ctx.restore()


def cloud(ctx, x, y, s, tq, col="#FFFFFF", seed=0):
    r = random.Random(seed)
    for j in range(5):
        pc.disc(ctx, x + (j - 2) * 72 * s, y + 5 * math.sin(tq * 1.2 + j) - (30 if 0 < j < 4 else 0) * s, (58 + r.uniform(0, 22)) * s, col, lift=6)


# ============================================================ paper worlds
def nyay_sabha(ctx, tq, warm=1.0):
    """The court of Dharmaraj: sapphire hall, marigold rays, a stepped golden throne, great pillars."""
    pc.paper_sky(ctx, ("#1E3A8A", "#2E6AC0", "#5AB0D8", "#FFE0A0"), seed=501, top=140, span=1050)
    pc.rays(ctx, 540, 900, 24, 1600, "#FFE08A", "#FFFFFF", rot=tq * 0.06, a=0.24 * warm)
    for x in (60, 1020):
        def pil(x=x):
            form(ctx, [(x - 62, 520), (x + 62, 520), (x + 50, 1500), (x - 50, 1500)], hexc("#FFF6E0"), hexc("#D89A5A"), (x - 60, 0), (x + 60, 0), k=0.02, w=2)
            for y in (500, 1440):
                form(ctx, [(x - 92, y), (x + 92, y), (x + 76, y + 60), (x - 76, y + 60)], GOLD_L, GOLD_D, (x, y), (x, y + 60), k=0.06, w=2)
            for k in range(8):
                form(ctx, [(x, 620 + 100 * k), (x + 26, 650 + 100 * k), (x, 680 + 100 * k), (x - 26, 650 + 100 * k)], hexc("#FF8A7A"), hexc("#B8202E"), (x, 620 + 100 * k), (x, 680 + 100 * k), k=0.1, w=1)
        pc.cutout(ctx, pil, edge=5)
    pc.torn_layer(ctx, 1420, "#F0A84A", seed=502, amp=6, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1590, "#C8702E", seed=503, amp=6, jag=4, shadow=0.35)
    for k in range(9):
        x = 60 + 120 * k
        form(ctx, [(x, 1476), (x + 38, 1512), (x, 1548), (x - 38, 1512)], hexc("#FFF2C8"), hexc("#E0702E"), (x, 1476), (x, 1548), k=0.08, w=1)


def sinhasan(ctx, x, y, s):
    form(ctx, [(x - 230 * s, y), (x - 240 * s, y - 560 * s), (x - 150 * s, y - 760 * s), (x, y - 860 * s), (x + 150 * s, y - 760 * s), (x + 240 * s, y - 560 * s), (x + 230 * s, y)],
         hexc("#FFE69A"), hexc("#C07A16"), (x - 220 * s, 0), (x + 220 * s, 0), k=0.1, w=2.4)
    form(ctx, [(x - 176 * s, y), (x - 184 * s, y - 540 * s), (x - 110 * s, y - 690 * s), (x, y - 760 * s), (x + 110 * s, y - 690 * s), (x + 184 * s, y - 540 * s), (x + 176 * s, y)],
         hexc("#E8405A"), hexc("#7A0A26"), (x, y - 760 * s), (x, y), k=0.1, w=2)
    for k in range(7):
        an = math.pi * (0.14 + 0.12 * k)
        gem(ctx, x - 208 * s * math.cos(an) * 1.0, y - 560 * s - 226 * s * math.sin(an), 13 * s, hexc("#2E9AE0") if k % 2 else hexc("#FFFFFF"))
    form(ctx, [(x - 280 * s, y - 60 * s), (x + 280 * s, y - 60 * s), (x + 300 * s, y + 40 * s), (x - 300 * s, y + 40 * s)], GOLD_L, GOLD_D, (x, y - 60 * s), (x, y + 40 * s), k=0.04, w=2)


def ashram(ctx, tq, hut=True):
    """Morning ashram: peach sky, flowering kachnar trees, a thatched hut, a deer-green clearing."""
    pc.paper_sky(ctx, ("#5AB8D8", "#A8E0D0", "#FFF0B0", "#FFCB9A"), seed=511, top=110, span=900)
    glow(ctx, 260, 620, 420, hexc("#FFF6C0"), 0.8)
    pc.disc(ctx, 260, 620, 86, "#FFE680")
    pc.torn_layer(ctx, 1000, "#7AC090", seed=512, amp=50, wave=0.007, jag=4, shadow=0.2)
    r = random.Random(513)
    for x, b, h in ((90, 1260, 560), (560, 1180, 420), (1010, 1280, 640)):
        m.tube(ctx, [(x, b + 50), (x + 18, b - h * 0.5), (x - 4, b - h)], [34, 26, 18], (hexc("#A87A54"), hexc("#6E462A"), hexc("#30190C")), layers=8)
        for k in range(12):
            pc.disc(ctx, x + r.uniform(-170, 170), b - h + r.uniform(-140, 110) + 4 * math.sin(tq * 2 + k), r.uniform(46, 80), ("#5AB04A", "#3E9050", "#FF9AC8", "#8AD06A")[k % 4], lift=6)
    if hut:
        def kutir():
            form(ctx, [(660, 1400), (670, 1090), (1000, 1090), (1010, 1400)], hexc("#F0C48A"), hexc("#A86A3A"), (660, 0), (1010, 0), k=0.03, w=2)
            form(ctx, [(780, 1400), (780, 1200), (830, 1150), (880, 1200), (880, 1400)], hexc("#5A3018"), hexc("#241006"), (780, 0), (880, 0), k=0.08, w=2)
            form(ctx, [(600, 1130), (740, 900), (830, 850), (930, 900), (1070, 1130), (840, 1100)], hexc("#F6D06A"), hexc("#A86A1E"), (830, 850), (830, 1130), k=0.06, w=2)
            for k in range(9):
                line(ctx, [(830 + (k - 4) * 16, 880 + abs(k - 4) * 12), (830 + (k - 4) * 52, 1104)], hexc("#8A5A16"), 4, 0.6)
        pc.cutout(ctx, kutir, edge=5)
    pc.torn_layer(ctx, 1370, "#6AB85A", seed=514, amp=14, jag=6, shadow=0.35)
    for k in range(16):
        x, y = r.uniform(0, W), r.uniform(1400, 1540)
        circle(ctx, x, y, 11, hexc(("#FFFFFF", "#FFD24A", "#FF8AB0")[k % 3]))
    pc.torn_layer(ctx, 1580, "#418E48", seed=515, amp=12, jag=6, shadow=0.35)


def raj_deewar(ctx, tq, red=0.0):
    """The king's yard: a tall saffron wall for shadows, blue tiles, a violet awning."""
    ctx.set_source_rgb(*mix(hexc("#FFC46A"), hexc("#E8603A"), red))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(521)
    for j in range(13):
        for k in range(6):
            x, y = -60 + 220 * k + (110 if j % 2 else 0), 300 + 92 * j
            ctx.rectangle(x + 4, y + 4, 212, 84)
            rgba(ctx, mix(mix(hexc("#FFD48A"), hexc("#F0A04A"), r.random()), hexc("#C83A2E"), red * 0.65))
            ctx.fill()
    for k in range(9):
        x = -20 + 130 * k
        form(ctx, [(x, 200), (x + 130, 200), (x + 122, 470), (x + 65, 540), (x + 8, 470)], hexc("#B07AE8") if k % 2 else hexc("#FFF2D8"), hexc("#5A2A9A") if k % 2 else hexc("#D8B88A"),
             (x, 200), (x, 540), k=0.06, w=1.6)
    pc.torn_layer(ctx, 1470, "#3E8AC0", seed=522, amp=5, jag=3, shadow=0.4)
    for k in range(10):
        x = 50 + 110 * k
        form(ctx, [(x, 1500), (x + 34, 1534), (x, 1568), (x - 34, 1534)], hexc("#FFFFFF"), hexc("#A8D8F0"), (x, 1500), (x, 1568), k=0.05, w=1)
    pc.torn_layer(ctx, 1610, "#2A6AA0", seed=523, amp=5, jag=3, shadow=0.4)


def megh_seedhi(ctx, tq):
    """A stair of clouds into a gold and blue sky."""
    pc.paper_sky(ctx, ("#2E6AC0", "#6AB8E8", "#FFE8B0", "#FFC08A"), seed=531, top=130, span=950)
    pc.rays(ctx, 860, 560, 26, 1700, "#FFF6D0", "#FFE08A", rot=tq * 0.08, a=0.36)
    glow(ctx, 860, 560, 420, hexc("#FFFBE0"), 0.9)

    def dwar():
        form(ctx, [(740, 720), (740, 470), (800, 380), (860, 340), (920, 380), (980, 470), (980, 720)], GOLD_L, GOLD_D, (740, 0), (980, 0), k=0.08, w=2)
        form(ctx, [(780, 720), (780, 490), (820, 420), (860, 396), (900, 420), (940, 490), (940, 720)], hexc("#FFFDF0"), hexc("#FFE6A0"), (780, 0), (940, 0), k=0.08, w=1.6)
    pc.cutout(ctx, dwar, edge=5)
    for k in range(8):
        cloud(ctx, 800 - 92 * k, 790 + 128 * k, 0.72 + 0.10 * k, tq, "#FFFFFF" if k % 2 else "#FFEBD8", seed=k)


def maidan(ctx, tq):
    """A child's summer meadow: huge flowers, a kite-blue sky, a round smiling hill."""
    pc.paper_sky(ctx, ("#3AA8E8", "#7AD0F0", "#C8F0E8", "#FFF6C8"), seed=541, top=110, span=900)
    pc.disc(ctx, 880, 560, 96, "#FFD83A")
    pc.rays(ctx, 880, 560, 18, 900, "#FFF0A0", "#FFFFFF", rot=tq * 0.2, a=0.22)
    cloud(ctx, 220, 660, 0.9, tq, seed=2)
    pc.torn_layer(ctx, 1060, "#9AE06A", seed=542, amp=60, wave=0.006, jag=4, shadow=0.2)
    pc.torn_layer(ctx, 1260, "#6AC850", seed=543, amp=24, jag=6, shadow=0.28)
    for k, (x, y, c) in enumerate(((90, 1350, "#FF6A8A"), (1000, 1330, "#FFB02E"), (930, 1480, "#C87AF0"), (60, 1560, "#FFFFFF"))):
        sw = 10 * math.sin(tq * 2 + k)
        line(ctx, [(x, y + 260), (x + sw, y)], hexc("#2E8A3A"), 13)
        for j in range(8):
            an = j * math.tau / 8
            form(ctx, [(x + sw, y), (x + sw + 40 * math.cos(an - 0.35), y + 40 * math.sin(an - 0.35)), (x + sw + 78 * math.cos(an), y + 78 * math.sin(an)),
                       (x + sw + 40 * math.cos(an + 0.35), y + 40 * math.sin(an + 0.35))], mix(hexc(c), (1, 1, 1), 0.35), hexc(c), (x, y - 70), (x, y + 70), k=0.2, w=1.4)
        circle(ctx, x + sw, y, 25, hexc("#F0A01E"))
    pc.torn_layer(ctx, 1500, "#43A848", seed=544, amp=16, jag=8, shadow=0.35)
    r = random.Random(545)
    for k in range(60):
        x, y = r.uniform(-20, W + 20), r.uniform(1510, 1900)
        line(ctx, [(x, y), (x + 8 * math.sin(tq * 2 + k), y - r.uniform(30, 64))], hexc("#2A8038" if k % 2 else "#8AE05A"), 6)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: he sits beneath level scales; UNKA: the scales swing down on his own side, close on his face."""

    def beats(self, d):
        return {"u": self.cue("EK DIN", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "ghanti"), (b["u"], "boom"), (b["u"] + 0.5, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["u"]
        ctx.save()
        tilt = 0.03 * math.sin(tq * 2) if u < 0 else 0.30 * _ease(u / 0.5) + 0.03 * math.sin(u * 6) * math.exp(-u)
        z = _ease(u / 0.8)
        pc.cam(ctx, 540, lerp(1010, 1040, z), lerp(1.0, 1.12, z) + 0.02 * tq / d, k=0.1)
        nyay_sabha(ctx, tq)
        pc.cutout(ctx, lambda: sinhasan(ctx, 540, 1560, 1.08), edge=5)
        piece(ctx, lambda: dharma(ctx, 540, 1.12, tq, mood="firm" if u < 0 else "shock", joints=KNEES, kinds=("fist", "fist"), down=True, feet=1480), 540, tq, s=1.12, seed=1, feet=1740)
        pc.cutout(ctx, lambda: taraazu(ctx, 540, 590, 1.0, tilt), edge=4)
        ctx.restore()
        pc.label(ctx, 540, 320, ["SABKA", "NYAAY"], t + 0.3, red=("NYAAY",), size=132, seed=1)
        pc.label(ctx, 540, 1490, ["UNKA", "BHI!"], u, red=("UNKA",), size=140, bg="#FFF2D0", seed=2)
        pc.pulse(ctx, u / 0.6, col=(1.0, 0.7, 0.2), a=0.4)
        pc.grain(ctx)


class Tap(Cued):
    """The silent rishi; CHOR: two thieves pass behind him, drop the sack by the hut and run off."""

    def beats(self, d):
        return {"c": self.cue("CHOR", d * 0.36), "u": self.cue("UNKE", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["c"], "whoosh"), (b["u"], "thud"), (b["u"] + 0.6, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        ashram(ctx, tq)
        c, u = b["c"], b["u"]
        if tq >= c - 0.1:
            for i in (0, 1):
                go = clamp((tq - c + 0.1 - 0.14 * i) / max(0.5, u - c + 0.1))
                away = _ease((tq - u - 0.45 - 0.12 * i) / 0.8)
                x = lerp(-180, (850, 640)[i], _ease(go)) + 760 * away
                hop = 22 * abs(math.sin(tq * 11 + i)) if (go < 1 or away > 0) else 0
                sack = i == 0 and tq < u
                if x < W + 260:
                    piece(ctx, lambda i=i, x=x, hop=hop, sack=sack: chor(ctx, i, x, 0.62, tq, feet=1500 - hop, sack=sack), x, tq, s=0.62, feet=1500, seed=5 + i, wide=1.1)
        if tq >= u:
            pc.cutout(ctx, lambda: potli(ctx, 850, 1466 - 50 * abs(math.cos(min(1, (tq - u) / 0.3) * math.pi / 2)), 1.0), edge=5)
        glow(ctx, 330, 1240, 380, GOLD_A, 0.5 + 0.1 * math.sin(tq * 2))
        piece(ctx, lambda: rishi(ctx, 330, 1.08, tq, mood="dhyaan", joints=DHYAAN, down=True, feet=1500), 330, tq, s=1.08, seed=2, feet=1760)
        ctx.restore()
        pc.label(ctx, 540, 320, ["RISHI", "MANDAVYA"], t - 0.02, red=("MANDAVYA",), size=120, seed=3)
        pc.label(ctx, 540, 470, ["CHORI", "KA", "MAAL!"], t - b["u"], red=("CHORI",), size=100, bg="#FFF2D0", seed=4)
        pc.tear_in(ctx, t, col="#2E6AC0")
        pc.grain(ctx)


class Saza(Cued):
    """The king's finger; SHOOLI: the red shadow of a trident grows on the wall over the calm rishi."""

    def beats(self, d):
        return {"s": self.cue("SHOOLI", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "boom"), (b["s"] + 0.7, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["s"]
        g = _ease(u / 0.8)
        ctx.save()
        ctx.translate(*pc.shake(tq, b["s"], amp=10))
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        raj_deewar(ctx, tq, red=0.75 * g)
        if u > 0:
            ctx.push_group()                                        # one flat shadow, never an object that touches him
            trishul(ctx, 720, 1470, lerp(0.3, 1.32, g), (0.42, 0.02, 0.06), (0.42, 0.02, 0.06), w=0)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.8 * g)
        glow(ctx, 720, 1200, 330, hexc("#FFE9A0"), 0.55)
        piece(ctx, lambda: rishi(ctx, 720, 1.0, tq, mood="dhyaan", joints=DHYAAN, down=True, feet=1530), 720, tq, s=1.0, seed=2, feet=1760)
        piece(ctx, lambda: raja(ctx, 250, 1.10, tq, feet=1720, look=(0.8, 0)), 250, tq, s=1.10, seed=3, feet=1720, wide=1.15)
        ctx.restore()
        pc.label(ctx, 540, 320, ["RISHI", "HI", "DOSHI?"], t - 0.02, red=("DOSHI?",), size=116, seed=5)
        pc.label(ctx, 540, 470, ["SHOOLI", "KI", "SAZA"], u, red=("SAZA",), size=108, bg="#FFF2D0", seed=6)
        pc.tear_in(ctx, t, col="#418E48")
        pc.grain(ctx)


class Bach(Cued):
    """TAP: light from his heart bursts the shadow into scraps; SEEDHE: he climbs the cloud stair."""

    def beats(self, d):
        return {"s": self.cue("SEEDHE", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.45, "shankh"), (b["s"], "whoosh")] + [(b["s"] + 0.3 + 0.3 * k, "soft_thud") for k in range(4)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["s"]:
            u = clamp((tq - 0.3) / 0.7)
            pc.cam(ctx, 540, 1080, lerp(1.12, 1.24, clamp(tq / b["s"])), k=0.2)
            raj_deewar(ctx, tq, red=0.75 * (1 - u))
            pc.rays(ctx, 540, 1080, 24, 1500 * u, "#FFF6C0", "#FFE08A", rot=tq * 0.5, a=0.6 * u)
            if u < 1:
                ctx.push_group()
                trishul(ctx, 540, 1470, 1.32, (0.42, 0.02, 0.06), (0.42, 0.02, 0.06), w=0)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(0.8 * (1 - u))
            if u > 0:
                r = random.Random(7)
                for k in range(30):
                    an, q = r.uniform(0, math.tau), _ease((tq - 0.3) / 1.1)
                    rr = r.uniform(160, 720) * q
                    ctx.save()
                    ctx.translate(540 + rr * math.cos(an), 960 + rr * math.sin(an))
                    ctx.rotate(an + 5 * q)
                    ctx.rectangle(-20, -9, 40, 18)
                    rgba(ctx, hexc("#A81E2E"), 1 - q)
                    ctx.fill()
                    ctx.restore()
            glow(ctx, 540, 1080, 260 + 340 * u, hexc("#FFF2B0"), 0.6 + 0.4 * u)
            piece(ctx, lambda: rishi(ctx, 540, 1.12, tq, mood="dhyaan" if u < 0.5 else "calm", joints=DHYAAN, down=True, feet=1500), 540, tq, s=1.12, seed=2, feet=1760)
            ctx.restore()
            pc.label(ctx, 540, 320, ["TAP", "KA", "BAL"], t - 0.02, red=("TAP",), size=136, seed=7)
        else:
            u = clamp((tq - b["s"]) / max(1.0, d - b["s"]))
            k = u * 4.4
            i, f = int(k), k % 1
            stp = i + _ease(f * 1.4)
            x, y, s = lerp(250, 250 + 92 * 4.4, stp / 4.4), 1600 - 118 * stp, lerp(0.92, 0.62, stp / 4.4)
            hop = 46 * math.sin(math.pi * clamp(f * 1.4))
            pc.cam(ctx, 540, 960, lerp(1.0, 1.10, u), k=0.0)
            megh_seedhi(ctx, tq)
            glow(ctx, x, y - 420 * s, 300, hexc("#FFF2B0"), 0.6)
            piece(ctx, lambda: rishi(ctx, x, s, tq, mood="firm", look=(0.7, -0.5), feet=y - hop), x, tq, s=s, seed=2, feet=y)
            ctx.restore()
            pc.label(ctx, 540, 320, ["DHARMARAJ", "KE", "PAAS"], t - b["s"], red=("DHARMARAJ",), size=100, seed=8)
            pc.tear_in(ctx, t - b["s"], col="#FFC46A")
        pc.tear_in(ctx, t, col="#A81E2E")
        pc.grain(ctx)


class Sawal(Cued):
    """Face to face: the rishi's hand asks, the lord of justice listens."""

    def events(self, d):
        return [(0.02, "whoosh"), (0.4, "thud"), (d * 0.55, "boom")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        s = 1.04
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 190, lerp(1.10, 1.20, _ease(tq / d)), k=1.0, ay=1090)
        nyay_sabha(ctx, tq)
        piece(ctx, lambda: dharma(ctx, 775, s, tq, mood="calm", look=(-0.8, 0)), 775, tq, s=s, seed=1)
        piece(ctx, lambda: rishi(ctx, 300, s, tq, mood="firm", joints=ASK, kinds=("relaxed", "open"), look=(0.8, 0), talk=0.3 < tq < d - 0.4), 300, tq, s=s, seed=2, wide=1.1)
        ctx.restore()
        pc.label(ctx, 540, 320, ["MERA", "APRADH", "KYA?"], t - 0.1, red=("APRADH",), size=116, seed=9)
        pc.tear_in(ctx, t, col="#6AB8E8")
        pc.grain(ctx)


class Bachpan(Cued):
    """Long ago: the boy pokes at the grass with a straw; CHHOTE: close on the beetles that scatter."""

    def beats(self, d):
        return {"b": self.cue("BACHPAN", d * 0.25), "c": self.cue("BACHPAN", d * 0.25) + 1.15}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["b"], "ghanti"), (b["c"], "tick"), (b["c"] + 0.3, "tick"), (b["c"] + 0.6, "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        z = _ease((tq - b["c"]) / 0.7)
        poke = 14 * abs(math.sin(tq * 6)) if tq > b["b"] else 0
        run = max(0.0, tq - b["c"])
        ctx.save()
        pc.cam(ctx, lerp(540, 600, z), lerp(1120, 1330, z), lerp(1.0, 1.30, z), k=0.35, ay=1120)
        maidan(ctx, tq)
        J = (STRAW[0], STRAW[1], STRAW[2], (STRAW[3][0], STRAW[3][1] + poke))
        piece(ctx, lambda: balak(ctx, 400, 0.78, tq, joints=J, look=(0.6, 0.8), feet=1690), 400, tq, s=0.78, seed=3, feet=1690, wide=1.35, tall=1.05)
        for k, (x, y, c) in enumerate(((690, 1560, "#E8302E"), (800, 1640, "#2E7AE0"), (900, 1540, "#E8302E"))):
            bhring(ctx, x + (70 + 40 * k) * run, y - 20 * run * (k - 1), 1.05, tq, seed=k, col=c)
        ctx.restore()
        pc.label(ctx, 540, 320, ["BACHPAN", "MEIN..."], t - 0.05, red=("BACHPAN",), size=124, seed=10)
        pc.label(ctx, 540, 470, ["KEEDON", "KO", "SATAAYA"], t - b["c"], red=("SATAAYA",), size=104, bg="#FFF2D0", seed=11)
        pc.tear_in(ctx, t, col="#FFE0A0")
        pc.grain(ctx)


class Tol(Cued):
    """The rishi's anger; ITNI: a straw in one pan, the whole trident in the other."""

    def beats(self, d):
        return {"i": self.cue("ITNI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["i"], "boom"), (b["i"] + 0.35, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        ctx.save()
        if tq < b["i"]:
            pc.cam(ctx, 540, head_y(s) + 90, lerp(1.9, 2.2, clamp(tq / b["i"])), k=1.0, ay=1080)
            nyay_sabha(ctx, tq)
            glow(ctx, 540, head_y(s), 360, hexc("#FF9A3A"), 0.7)
            piece(ctx, lambda: rishi(ctx, 540, s, tq, mood="anger", joints=ASK, kinds=("fist", "open"), talk=tq > 0.3), 540, tq, s=s, seed=2, wide=1.1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["BACHCHE", "KI", "BHOOL"], t - 0.05, red=("BACHCHE",), size=108, seed=12)
        else:
            u = tq - b["i"]
            ctx.translate(*pc.shake(tq, b["i"] + 0.35, amp=14))
            pc.cam(ctx, 540, 1050, lerp(1.0, 1.08, clamp(u / 1.4)), k=0.0)
            nyay_sabha(ctx, tq)
            pc.rays(ctx, 540, 900, 24, 1600, "#FF9A7A", "#FFE0A0", rot=tq * 0.3, a=0.4)

            def straw(c):
                line(c, [(-70, -8), (74, -40)], hexc("#8A6A1E"), 11)
                line(c, [(-70, -8), (74, -40)], hexc("#FFE27A"), 6)
            pc.cutout(ctx, lambda: taraazu(ctx, 540, 800, 1.0, 0.36 * _ease(u / 0.4) + 0.03 * math.sin(u * 7) * math.exp(-u), left=straw,
                                           right=lambda c: trishul(c, 0, 0, 0.44, hexc("#FF8A7A"), hexc("#8A0A1E"))), edge=5)
            ctx.restore()
            pc.label(ctx, 540, 320, ["ITNI", "BADI", "SAZA?"], u, red=("SAZA?",), size=124, seed=13)
            pc.label(ctx, 235, 1360, ["TINKA"], u - 0.45, size=84, bg="#FFF2D0", seed=14)
            pc.label(ctx, 800, 1480, ["SHOOLI"], u - 0.65, red=("SHOOLI",), size=84, bg="#FFF2D0", seed=15)
            pc.tear_in(ctx, u, col="#C8702E")
        pc.tear_in(ctx, t, col="#43A848")
        pc.grain(ctx)


class Jao(Cued):
    """Water leaves the rishi's palm in an arc of light; MANUSHYA: the horned crown rises off Dharmaraj's head."""

    def beats(self, d):
        return {"m": self.cue("MANUSHYA", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["m"] - 0.15, "arrow"), (b["m"] + 0.15, "boom"), (b["m"] + 0.5, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["m"]
        s = 1.04
        ctx.save()
        ctx.translate(*pc.shake(tq, b["m"] + 0.15, amp=12))
        pc.cam(ctx, 540, head_y(s) + 230, lerp(1.06, 1.16, clamp(tq / d)), k=1.0, ay=1160)
        nyay_sabha(ctx, tq, warm=1.6)
        off = u > 0.15
        dy = 130 * _ease((u - 0.15) / 1.1) if off else 0
        dx, hy = 800, head_y(s)
        piece(ctx, lambda: dharma(ctx, dx, s, tq, mood="shock" if off else "calm", joints=SHOCKED if off else REST, kinds=("open", "open") if off else ("relaxed", "relaxed"),
                                  look=(-0.8, 0), crowned=not off), dx, tq, s=s, seed=1)
        if off:
            glow(ctx, dx, hy - 100 - dy, 220, GOLD_A, 0.9)

            def taaj():
                ctx.save()
                ctx.translate(dx, hy - dy)
                ctx.rotate(0.22 * _ease(u / 1.2))
                ctx.scale(s, s)
                for q in (-1, 1):
                    form(ctx, [(q * 30, -72), (q * 76, -78), (q * 108, -118), (q * 104, -176), (q * 90, -134), (q * 66, -108), (q * 28, -104)], hexc("#FFF0C0"), hexc("#A8701A"),
                         (0, -176), (0, -72), k=0.18, w=1.6)
                mukut(ctx, h=118, stone="#E8202E")
                ctx.restore()
            pc.cutout(ctx, taaj, edge=5)
        piece(ctx, lambda: rishi(ctx, 290, s, tq, mood="anger", joints=ANJALI, kinds=("fist", "open"), look=(0.8, 0)), 290, tq, s=s, seed=2, wide=1.1)
        q = clamp((u + 0.25) / 0.45)
        if q > 0:
            x0, y0 = 290 + 262 * s, FG - 760 * s
            for k in range(26):
                v = clamp(q * 1.25 - k * 0.012)
                if v <= 0 or u > 0.35:
                    continue
                w = v * (1 - 0.60 * (k / 26))
                circle(ctx, lerp(x0, dx, w), lerp(y0, hy + 60, w) - 190 * math.sin(math.pi * w), 17 - 0.45 * k, hexc("#8AE0FF") if k % 2 else hexc("#FFFFFF"), clamp(1 - (u - 0.15) / 0.2))
        ctx.restore()
        pc.label(ctx, 540, 320, ["JAAO!"], t - 0.02, red=("JAAO!",), size=160, seed=16)
        pc.label(ctx, 540, 1500, ["MANUSHYA", "BANO"], u, red=("MANUSHYA",), size=108, bg="#FFF2D0", seed=17)
        pc.pulse(ctx, u / 0.7, col=(0.4, 0.8, 1.0), a=0.5)
        pc.tear_in(ctx, t, col="#1E3A8A")
        pc.grain(ctx)


class Vidur(Cued):
    """A star crosses the court of Hastinapur; VIDUR: he stands there, the horned crown a faint light behind him."""

    def beats(self, d):
        return {"v": self.cue("VIDUR", d * 0.38)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["v"], "shankh"), (b["v"] + 0.1, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["v"]
        s = 1.1
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.08, _ease(tq / d)), k=0.2)
        hp.mahal(ctx, tq)
        if u < 0:
            q = clamp(tq / b["v"])
            sx, sy = lerp(980, 540, q), lerp(380, 1240, q * q)
            for k in range(12):
                v = max(0, q - 0.022 * k)
                circle(ctx, lerp(980, 540, v), lerp(380, 1240, v * v), 34 - 2.6 * k, hexc("#FFE9A0"), 0.8 - 0.06 * k)
            glow(ctx, sx, sy, 240, hexc("#FFF6D0"), 1.0)
            pc.disc(ctx, sx, sy, 32, "#FFFFFF")
        else:
            g = _ease(u / 0.6)
            pc.rays(ctx, 540, 900, 24, 1900, "#FFB04A", "#FFE08A", rot=tq * 0.2, a=0.3 * g)
            dim(ctx, 0.45 * g, (0.10, 0.04, 0.26))
            glow(ctx, 540, 900, 560, hexc("#FFB03A"), 0.5)
            ctx.push_group()                                        # who he was, as light
            m.silhouette(ctx, lambda: dharma(ctx, 540, 1.42, tq, feet=1880), hexc("#FFD24A"))
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.85 * g)
            piece(ctx, lambda: vidur(ctx, 540, s, tq, mood="calm", feet=1720), 540, tq, s=s, seed=4, feet=1720)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=11, cols=("#FFE08A", "#FFFFFF"), fall=-70, drift=40, size=(5, 11))
        if u < 0:
            pc.label(ctx, 540, 320, ["DHARMARAJ"], t - 0.02, red=("DHARMARAJ",), size=132, seed=18)
        pc.label(ctx, 540, 320, ["BANE", "VIDUR"], u, red=("VIDUR",), size=150, seed=19)
        pc.pulse(ctx, u / 0.6, col=(1.0, 0.85, 0.4), a=0.6)
        pc.tear_in(ctx, t, col="#2E6AC0")
        pc.grain(ctx)


class Balak(Cued):
    """The boy, no straw now, beside little scales, looking up at us; SAZA: the question."""

    def beats(self, d):
        return {"s": self.cue("SAZA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.10, _ease(tq / d)), k=0.6, ay=1090)
        maidan(ctx, tq)
        pc.cutout(ctx, lambda: taraazu(ctx, 540, 660, 1.0, 0.12 * math.sin(tq * 1.7)), edge=4)
        piece(ctx, lambda: balak(ctx, 540, 0.92, tq, mood="sad", joints=((-120, -560), (-46, -470), (120, -560), (46, -470)), straw=False, feet=1740), 540, tq, s=0.92, seed=3, feet=1740,
              wide=1.1, tall=1.05)
        bhring(ctx, 800, 1590, 1.0, tq, seed=1)
        ctx.restore()
        pc.label(ctx, 540, 320, ["BACHPAN", "KI", "GALTI"], t - 0.02, red=("GALTI",), size=112, seed=20)
        pc.label(ctx, 540, 1470, ["SAZA", "HONI", "CHAAHIYE?"], t - b["s"], red=("SAZA",), size=104, bg="#FFF2D0", seed=21)
        pc.tear_in(ctx, t, col="#FFE08A")
        pc.grain(ctx)


SCENES = [Hook, Tap, Saza, Bach, Sawal, Bachpan, Tol, Jao, Vidur, Balak]
SCENE_CLASSES = {"hook": Hook, "tap": Tap, "saza": Saza, "bach": Bach, "sawal": Sawal, "bachpan": Bachpan, "tol": Tol, "jao": Jao, "vidur": Vidur, "balak": Balak}

UPLOAD = {
    "titles": [
        "Dharmaraj Ko Shraap Kisne Diya? Vidur Ke Janm Ki Katha #shorts",
        "Rishi Mandavya Ne Dharmaraj Ko Kyun Diya Shraap? #shorts",
        "Vidur Pichhle Janm Mein Kaun The? Rishi Mandavya Ki Katha #shorts",
    ],
    "thumb_text": "KISNE DI SAZA?",
    "queries": ["vidur kiske avatar the", "rishi mandavya ka shraap", "dharmaraj ko shraap"],
    "description": (
        "Dharmaraj ko shraap kisne diya? Rishi Mandavya ka shraap aur Vidur ke janm ki katha, Mahabharat se.\n"
        "Vidur kiske avatar the: Dharmaraj ke, jo sabka nyaay karte hain.\n\n"
        "Chor chori ka maal Rishi Mandavya ke aashram mein chhipa gaye aur raaja ne rishi ko hi saza de di. Rishi ne Dharmaraj se apna apradh poochha. "
        "Jawaab mila: bachpan mein chhote keedon ko sataaya tha. Ek bachche ki bhool par itni badi saza dekhkar rishi ne unhe manushya janm ka shraap diya, "
        "aur Dharmaraj Vidur bankar aaye.\n\n"
        "Srot: Mahabharat, Adi Parva (Mandavya upakhyan). Dharmaraj ko kai jagah Yamraj bhi kaha jaata hai.\n\n"
        "Kya bachpan ki galti ki bhi saza honi chaahiye? Comment mein likhiye."
    ),
    "tags": ["vidur kiske avatar the", "rishi mandavya", "mandavya ka shraap", "dharmaraj ko shraap", "yamraj ko shraap", "vidur ka janm", "mahabharat katha",
             "mahabharat ke rahasya", "विदुर", "ऋषि मांडव्य", "धर्मराज", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahabharat", "#Vidur"],
    "pinned_comment": "Bachpan ki galti ki saza honi chaahiye? HAAN ya NAHI, aur kyun? 👇",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 90, 2.0, k=1.0, ay=1210)
    nyay_sabha(ctx, tq)
    glow(ctx, 540, head_y(s), 380, GOLD_A, 0.7)
    piece(ctx, lambda: dharma(ctx, 540, s, tq, mood="shock", joints=SHOCKED, kinds=("open", "open")), 540, 0.0, s=s, seed=1)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0.03, 0.04, 0.2, 0.9)
    g.add_color_stop_rgba(1, 0.03, 0.04, 0.2, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for txt, y, size, c, sw in (("KISNE DI", 200, 220, (1, 1, 1), 18), ("SAZA?", 420, 260, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["DHARMARAJ", "KO!"], 1.0, red=("DHARMARAJ",), size=100, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
