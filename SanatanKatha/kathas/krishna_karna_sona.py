"""Krishna Ne Marte Karna Se Sona Kyun Maanga? (~24 s, 7 scenes / 14 shots, loop). 17 Dec 2026.

  1. sona    - Krishna holds out his palm to the wounded Karna, gold shining between them -> Karna's face
  2. brahman - the arrow brings Karna to his knees -> Krishna turns into an old brahmin in a swirl of light
  3. maang   - the brahmin speaks -> his open palm before Karna
  4. kuch    - Karna's two empty hands -> his smile: one gold tooth
  5. daant   - he lifts a stone -> the gold tooth shines on its way into the brahmin's hands
  6. asli    - the brahmin weeps -> the old body melts into Shri Krishna
  7. daani   - Krishna speaks -> his hand blesses Karna under falling petals; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back, rnd  # noqa: F401
from core.hook_text import hook_text
from core import hastinapur as h
from core import murti as m
from core import parivar as p
import core.devta as dv
from core.kurukshetra import dust, kurukshetra, rock, stuck_arrow, wheel
from core.murti import GOLD_L, form, mix, soft, stroke, tube

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import camera, flash, rays, shade, sparkle_burst, sparks

TOPIC = "KRISHNA NE MARTE KARNA SE SONA KYUN MAANGA DAANVEER KI PARIKSHA"
OUTPUTS = {"edge": "krishna_karna_sona_short.mp4", "files": "krishna_karna_sona_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 66
MUSIC_SEED = 1712
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45

SOURCES = [
    "Folk tradition (lok-katha, retold in many regional Mahabharata kathas): Shri Krishna, as a brahmin, asks the dying Karna "
    "for gold and Karna gives his gold tooth. Not in the critical Sanskrit text; the description says so.",
    "Mahabharata, Karna Parva: Karna falls to Arjuna's arrow on the seventeenth day at Kurukshetra.",
    "Mahabharata, Vana Parva (Kundalaharana Parva): Karna's vow never to refuse a brahmin who asks for alms.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("sona", "Krishna holds out his palm to the wounded Karna, gold shining between them; close-up of Karna",
       [("कृष्ण ने मरते हुए कर्ण से,", "KRISHNA NE MARTE HUE KARNA SE,"), ("सोना क्यों मांगा।", "SONA KYUN MAANGA.")], "build"),
    _s("brahman", "An arrow brings Karna to his knees; Krishna turns into an old brahmin in golden light",
       [("कर्ण तीर खाकर गिरा,", "KARNA TEER KHAKAR GIRA,"), ("तो कृष्ण", "TO KRISHNA"), ("ब्राह्मण बनकर आए।", "BRAHMAN BANKAR AAYE.")]),
    _s("maang", "The old brahmin speaks; his open palm before Karna",
       [("वो बोले दानवीर,", "VO BOLE DAANVEER,"), ("मुझे थोड़ा", "MUJHE THODA"), ("सोना दे दो।", "SONA DE DO.")], "low"),
    _s("kuch", "Karna's two empty hands; then his smile shows one gold tooth",
       [("कर्ण के पास", "KARNA KE PAAS"), ("कुछ नहीं था,", "KUCHH NAHI THA,"), ("बस एक सोने का", "BAS EK SONE KA"), ("दांत था।", "DAANT THA.")], "low"),
    _s("daant", "Karna lifts a stone; the gold tooth shines on its way into the brahmin's hands",
       [("उसने पत्थर उठाया,", "USNE PATTHAR UTHAYA,"), ("और अपना ही दांत", "AUR APNA HI DAANT"), ("तोड़कर दे दिया।", "TODKAR DE DIYA.")], "build"),
    _s("asli", "Tears on the brahmin's face; the old body melts into Shri Krishna",
       [("तब कृष्ण रो पड़े,", "TAB KRISHNA RO PADE,"), ("और असली रूप में", "AUR ASLI ROOP MEIN"), ("आ गए।", "AA GAYE.")], "awe"),
    _s("daani", "Krishna's loving face; his hand blesses Karna under falling petals; cross-fade to scene 1",
       [("वो बोले ये परीक्षा थी,", "VO BOLE YE PARIKSHA THI,"), ("तुझसे बड़ा दानी", "TUJHSE BADA DAANI"), ("कोई नहीं।", "KOI NAHI.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "KARNA": SAFF, "SONA": GOLD_A, "SONE": GOLD_A, "KYUN": SAFF, "TEER": hexc("#FF8A80"), "BRAHMAN": GOLD_A,
    "DAANVEER": hexc("#69F0AE"), "NAHI": hexc("#FF8A80"), "DAANT": GOLD_A, "PATTHAR": hexc("#FF8A80"), "RO": hexc("#82C4FF"), "ASLI": GOLD_A,
    "PARIKSHA": SAFF, "DAANI": hexc("#69F0AE"),
})

# =============================================================================
# Two new people: the wounded Karna (no crown, no armour: he gave it all away) and the old brahmin
# =============================================================================
K_SKIN = (hexc("#EDB688"), hexc("#BE7E4E"), hexc("#643820"))
B_SKIN = (hexc("#D9B79A"), hexc("#A67C62"), hexc("#553A34"))
RED = (hexc("#F0714A"), hexc("#B4281E"), hexc("#46080E"))
BHAGWA = (hexc("#FFC46A"), hexc("#E88224"), hexc("#83370A"))


def _karna_head(ctx, t):
    """Long open hair, thick moustache, red headband with Surya's sun, sun tilak."""
    hi = hexc("#4C3A36")
    for d in (-1, 1):                                                         # long locks on the shoulders
        form(ctx, [(d * 34, -54), (d * 54, -34), (d * 58, 2), (d * 70, 30), (d * 62, 56), (d * 74, 84), (d * 54, 106), (d * 50, 78), (d * 54, 52), (d * 46, 26), (d * 44, -12)],
             hi, m.HAIR, (-60, -50), (60, 100), w=1)
        for k in range(4):
            ctx.move_to(d * (46 + 3 * k), -28 + 8 * k)
            ctx.curve_to(d * (62 + 2 * k), 10 + 6 * k, d * (50 + 4 * k), 46 + 6 * k, d * (54 + 3 * k), 92 + 3 * k)
            stroke(ctx, hexc("#7C6256"), 1.3, 0.55)
        form(ctx, [(0, 26), (d * 10, 24), (d * 24, 29), (d * 31, 22), (d * 27, 33), (d * 13, 34), (0, 31)], hexc("#3A2A26"), m.HAIR, (0, 22), (0, 36), w=0.6)
    form(ctx, [(-17, -84), (-27, -106), (-14, -126), (8, -130), (26, -116), (24, -94), (14, -82)], hi, m.HAIR, (-20, -124), (24, -86), w=1)      # top knot
    for k in range(4):
        ctx.move_to(-18 + 9 * k, -88)
        ctx.curve_to(-24 + 12 * k, -102, -14 + 10 * k, -116, 2 + 4 * k, -126)
        stroke(ctx, hexc("#7C6256"), 1.3, 0.55)
    form(ctx, [(-48, -4), (-55, -24), (-50, -52), (-30, -76), (-4, -86), (26, -80), (48, -56), (56, -26), (48, -4), (44, -26), (30, -42), (2, -56), (-28, -42), (-43, -26)],
         hi, m.HAIR, (-36, -84), (44, -20), k=0.17, w=1)
    for d in (-1, 1):                                                         # strands swept back to the knot
        for k in range(7):
            ctx.move_to(d * 2, -84 + k)
            ctx.curve_to(d * (12 + 4 * k), -82 + 3 * k, d * (26 + 4 * k), -66 + 4 * k, d * (34 + 2.6 * k), -42 + 4 * k)
            stroke(ctx, hexc("#8A6E60") if k % 3 == 0 else hexc("#5E4A44"), 1.3, 0.55)
        ctx.move_to(d * 40, -34)                                              # a loose lock over the temple
        ctx.curve_to(d * 34, -14, d * 48, 2, d * 40, 22)
        stroke(ctx, m.HAIR, 3.2, 0.9)
    rrect(ctx, -17, -92, 34, 8, 4)
    rgba(ctx, RED[1])
    ctx.fill()
    form(ctx, [(-51, -42), (0, -54), (51, -42), (50, -28), (0, -40), (-50, -28)], RED[0], RED[2], (-50, -50), (50, -30), k=0.10, w=1.2)
    for k in range(12):
        an = k * math.tau / 12
        line(ctx, [(7 * math.cos(an), -47 + 7 * math.sin(an)), (12 * math.cos(an), -47 + 12 * math.sin(an))], hexc("#D0A050"), 2)
    circle(ctx, 0, -47, 7, hexc("#B87A38"))
    circle(ctx, 0, -25, 4.6, hexc("#D8321E"))


def _brahman_head(ctx, t):
    """Very old: shaven head with a white shikha, long white beard, sandal tilak, deep lines."""
    w1, w2 = hexc("#FFFFFF"), hexc("#A4A6B4")
    L, B, D = B_SKIN
    form(ctx, [(-47, -12), (-50, -40), (-34, -72), (0, -84), (34, -72), (50, -40), (47, -12), (36, -30), (0, -40), (-36, -30)], mix(L, (1, 1, 1), .12),
         mix(B, D, .25), (-36, -78), (44, -20), k=0.16, w=0, blobs=[(-14, -62, 22, 12, (1, 1, 1), 0.45)])
    m.smooth(ctx, [(-47, -12), (-50, -40), (-34, -72), (0, -84), (34, -72), (50, -40), (47, -12)], closed=False, k=0.16)
    stroke(ctx, D, 1.5)
    form(ctx, [(-6, -82), (-4, -104), (12, -116), (30, -104), (36, -78), (28, -84), (20, -98), (10, -98), (7, -82)], w1, w2, (0, -114), (30, -80), w=1)
    for j in range(3):
        ctx.move_to(-24, -50 + 6 * j)
        ctx.curve_to(-10, -54 + 6 * j, 10, -54 + 6 * j, 24, -50 + 6 * j)
        stroke(ctx, D, 1.1, 0.4)
    form(ctx, [(-46, 2), (-46, 36), (-38, 78), (-18, 124), (2, 148), (20, 122), (38, 78), (46, 36), (46, 2), (34, 24), (18, 46), (0, 48), (-18, 46), (-34, 24)],
         w1, w2, (-40, 10), (44, 110), k=0.15, w=1.2)
    for k in range(-5, 6):
        ctx.move_to(k * 7.4, 50 - abs(k))
        ctx.curve_to(k * 8 + 2 * math.sin(t + k), 78, k * 6, 100, k * 3, 136 - abs(k) * 7)
        stroke(ctx, hexc("#7E8294"), 1.3, 0.5)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 13, 24), (d * 31, 38), (d * 25, 42), (d * 10, 34), (0, 32)], w1, w2, (0, 24), (0, 42), w=0.8)
        form(ctx, [(d * 5, -16), (d * 20, -27), (d * 38, -15), (d * 21, -18)], w1, w2, (0, -27), (0, -13), w=0.8)
    for dx in (-7, 7):
        line(ctx, [(dx, -44), (dx * 0.7, -20)], hexc("#FFF0C8"), 3.4)
    line(ctx, [(0, -42), (0, -20)], hexc("#D8401E"), 3.2)


p.CAST.update({"karna": (K_SKIN, RED, RED), "brahman": (B_SKIN, BHAGWA, BHAGWA)})
p.HEADS.update({"karna": _karna_head, "brahman": _brahman_head})

EMPTY = ((-132, -566), (-74, -604), (132, -566), (74, -604))      # two open palms before the chest
REST = ((-132, -560), (-96, -470), (132, -560), (70, -560))       # one hand on the wound
B_ASK = ((-126, -560), (-96, -470), (134, -590), (196, -650))     # the brahmin's palm held out
B_STAND = ((-126, -560), (-96, -470), (124, -566), (108, -462))


def karna(ctx, x, y, s, t, mood="sad", joints=REST, kinds=("relaxed", "relaxed"), front=None, arrows=True, down=True, **kw):
    def props(c):
        if arrows:
            stuck_arrow(c, 72, -676, 190, 0.75, 6)
            stuck_arrow(c, -58, -560, 170, -0.95, 6)
        if front:
            front(c)
    h.purush(ctx, x, y, s, t, "karna", mood, joints=joints, kinds=kinds, front=props, down=down, robe=RED, border=hexc("#D8A050"), **kw)


def brahman(ctx, x, y, s, t, mood="sad", joints=B_ASK, kinds=("fist", "open"), staff=True, **kw):
    def props(c):
        if staff:
            tube(c, [(-112, -900), (-100, -470), (-92, -20)], [8, 8, 7], (hexc("#C08A50"), hexc("#7A4A22"), hexc("#34190A")), 10)
            for k in range(3):
                tube(c, [(-114, -474 + 11 * k), (-92, -472 + 11 * k)], [6, 5.4], B_SKIN, 7, 1)
        else:
            m.joined_hands(c, 0, -616, B_SKIN, 1.1)
    h.purush(ctx, x, y, s, t, "brahman", mood, joints=joints, kinds=kinds, front=props, robe=BHAGWA, border=hexc("#A81E1E"), **kw)


def tooth(ctx, x, y, s, t, a=1.0):
    """The small gold tooth, shining like a lamp."""
    glow(ctx, x, y, 190 * s, GOLD_L, 0.75 * a)
    for k in range(8):
        an = k * math.tau / 8 + t * 0.5
        r = (70 + 16 * math.sin(t * 6 + k * 2)) * s
        line(ctx, [(x + 30 * s * math.cos(an), y + 30 * s * math.sin(an)), (x + r * math.cos(an), y + r * math.sin(an))], hexc("#FFF6C8"), 4 * s, 0.8 * a)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.12 * math.sin(t * 2))
    ctx.scale(s, s)
    form(ctx, [(-20, -22), (-8, -27), (0, -22), (9, -27), (20, -21), (21, -2), (14, 26), (7, 26), (1, 6), (-5, 26), (-13, 26), (-20, 0)],
         hexc("#FFF2A8"), hexc("#B8700E"), (-18, -24), (20, 24), k=0.15, w=2, blobs=[(-9, -12, 8, 10, (1, 1, 1), 0.9)])
    ctx.restore()


def field(ctx, t, z=1.0, fx=540, fy=900, sy=None, mood="dusk", veil=0.0):
    ctx.save()
    camera(ctx, z, fx, fy, 540, fy if sy is None else sy)
    kurukshetra(ctx, t, mood)
    ctx.restore()
    if veil:
        shade(ctx, "#12060E", veil)


def rath(ctx, x, y, s):
    """The sunk chariot wheel, standing in the mud behind Karna."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.12)
    ctx.scale(0.9 * s, s)
    wheel(ctx, 0, -150, 210, 0.3, 1.0)
    ctx.restore()
    for k in range(7):
        rock(ctx, x - 190 * s + 62 * s * k, y + 24, (40 + 20 * rnd(k, 3)) * s, k + 3, hexc("#7A4630"), hexc("#2A120E"))


# =============================================================================
# Shots
# =============================================================================
def hook_wide(ctx, t):
    """Shri Krishna's open palm, the kneeling Karna, gold between them."""
    field(ctx, t, 1.06)
    glow(ctx, 700, 640, 640, hexc("#FFD27A"), 0.55)
    rays(ctx, 760, 700, t, 0.45)
    rath(ctx, 170, 1330, 1.25)
    soft(ctx, 300, 1500, 250, 34, (0, 0, 0), 0.6)
    soft(ctx, 770, 1480, 200, 30, (0, 0, 0), 0.6)
    m.krishna(ctx, 770, 1500, 1.00, t, joints=((-140, -560), (-196, -540), (124, -570), (106, -466)), kinds=("open", "relaxed"), look=-0.6)
    karna(ctx, 300, 1540, 1.12, t, "hope", joints=((-132, -560), (-96, -470), (138, -590), (168, -668)), kinds=("relaxed", "open"), look=(0.8, -0.5))
    tooth(ctx, 500, 880 + 8 * math.sin(t * 2.4), 1.15, t)
    dust(ctx, t, 1520, hexc("#FFB070"), 0.30)
    sparks(ctx, t, 20, GOLD_L, a=0.8)


class Sona(Cued):
    def beats(self, d):
        return {"c": max(1.5, self.cue("SONA", d * 0.55) - 0.05)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(clamp(t / c))), 540, 800)
            hook_wide(ctx, t)
            ctx.restore()
            hook_text(ctx, t, "MARTE KARNA SE", "SONA KYUN MAANGA?", hold=c - 0.22, fade=0.2, y=196)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            field(ctx, t, 1.8, 420, 900, 1000, veil=0.30)
            glow(ctx, 900, 560, 620, hexc("#FFC25A"), 0.55)
            s = lerp(2.5, 2.75, u)
            karna(ctx, 540, 650 + 574 * s, s, t, "sad", look=(0.9, -0.5), shiver=0.5, lit=0.35)
            sparks(ctx, t, 18, hexc("#FFB04A"))
        _film_grain(ctx, t)


class Brahman(Cued):
    def beats(self, d):
        g = max(0.55, self.cue("KHAKAR", d * 0.22))
        return {"h": g, "c": max(g + 0.6, self.cue("TO", d * 0.42) - 0.05), "b": max(g + 1.0, self.cue("BRAHMAN", d * 0.6))}

    def events(self, d):
        b = self.beats(d)
        return [(max(0, b["h"] - 0.35), "arrow"), (b["h"], "thud"), (b["b"], "shimmer"), (b["b"] + 0.1, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["c"]:
            hit = t >= b["h"]
            k = t - b["h"]
            sh = 16 * math.exp(-k * 5) * math.sin(k * 55) if hit else 0
            ctx.save()
            ctx.translate(sh, sh * 0.5)
            camera(ctx, 1.12, 540, 900)
            kurukshetra(ctx, t, "dusk")
            rath(ctx, 240, 1330, 1.2)
            fall = ease_in_out(clamp((k - 0.12) / 0.35)) if hit else 0
            soft(ctx, 560, 1420, 260, 34, (0, 0, 0), 0.6)
            if fall < 0.5:                                                                    # standing, then struck
                stand = ((-130, -570), (-112, -464), (130, -570), (112, -464))
                karna(ctx, 560, 1420 + 120 * fall, 1.14, t, "shock" if hit else "firm", joints=((-140, -600), (-150, -700), (140, -600), (150, -700)) if hit else stand,
                      arrows=hit, down=False, look=(0.9, -0.2))
            else:
                karna(ctx, 560, lerp(1380, 1430, fall), 1.14, t, "shock", shiver=1.0)
            if not hit:                                                                       # the arrow flies in from the right
                q = clamp(1 - (b["h"] - t) / 0.35)
                x0, y0, x1, y1 = 1300, 330, 642, 650
                x, y = lerp(x0, x1, q), lerp(y0, y1, q)
                an = math.atan2(y1 - y0, x1 - x0)
                ux, uy = math.cos(an), math.sin(an)
                if q > 0:
                    line(ctx, [(x - 460 * ux, y - 460 * uy), (x - 180 * ux, y - 180 * uy)], hexc("#FFE9B0"), 5, 0.5)
                    stuck_arrow(ctx, x, y, 220, math.atan2(-ux, uy), 7)
                    form(ctx, [(x + 34 * ux, y + 34 * uy), (x - 8 * uy, y + 8 * ux), (x + 8 * uy, y - 8 * ux)], hexc("#FFFFFF"), hexc("#7A8498"), (x, y - 8), (x, y + 8), k=0.02)
            else:
                dust(ctx, t, 1400, hexc("#E8A070"), 0.5 * clamp(k * 4))
            ctx.restore()
            flash(ctx, t, b["h"], "#FFE0C0", 0.6, 0.22)
        else:
            u = ease_in_out(clamp((t - b["b"] + 0.1) / 0.55))
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, clamp((t - b["c"]) / (d - b["c"]))), 560, 800)
            field(ctx, t, 1.15)
            glow(ctx, 560, 720, 720, hexc("#FFD27A"), 0.6)
            rays(ctx, 560, 640, t, 0.8 * math.sin(math.pi * clamp(u * 0.8 + 0.1)))
            soft(ctx, 560, 1560, 230, 32, (0, 0, 0), 0.6)
            if u < 1:
                m.krishna(ctx, 560, 1550, 1.26, t, pose="stand", a=1 - u)
            if u > 0:
                brahman(ctx, 560, 1550, 1.20, t, "calm", a=u, joints=B_STAND, kinds=("fist", "relaxed"))
            for k in range(60):                                                               # light climbs round him
                q = (t * 0.9 + k / 60) % 1
                an = q * 9 + k
                soft(ctx, 560 + (190 - 60 * q) * math.cos(an), lerp(1540, 420, q), 10, 10, GOLD_L, math.sin(math.pi * q) * math.sin(math.pi * clamp(u * .9 + .05)))
            ctx.restore()
            flash(ctx, t, b["b"], "#FFF0C0", 0.45, 0.3)
            sparks(ctx, t, 18, GOLD_L)
        _film_grain(ctx, t)


class Maang(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("MUJHE", d * 0.42) - 0.05)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            field(ctx, t, 1.9, 640, 900, 1000, veil=0.22)
            glow(ctx, 540, 600, 600, hexc("#FFC860"), 0.45)
            s = lerp(2.35, 2.55, u)
            brahman(ctx, 560, 640 + 800 * s, s, t, "sad", talk=True, look=(-0.6, 0.6))
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, u), 480, 800)
            field(ctx, t, 1.1)
            rath(ctx, 960, 1330, 1.15)
            soft(ctx, 760, 1480, 250, 32, (0, 0, 0), 0.6)
            karna(ctx, 760, 1480, 1.24, t, "hope", look=(-0.8, -0.6), shiver=0.4)
            soft(ctx, 270, 1520, 210, 30, (0, 0, 0), 0.6)
            glow(ctx, 270, 640, 380, hexc("#FFC860"), 0.35)
            reach = lerp(120, 204, ease_out_back(clamp((t - c) / 0.5)))
            brahman(ctx, 270, 1510, 1.16, t, "sad", talk=True, look=(0.8, 0.5), joints=((-126, -560), (-96, -470), (134, -590), (reach, -640)))
            ctx.restore()
        _film_grain(ctx, t)


class Kuch(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("BAS", d * 0.5) - 0.05), "g": max(1.6, self.cue("SONE", d * 0.65))}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["g"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        c = b["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            field(ctx, t, 1.6, 540, 900, 980, veil=0.25)
            s = lerp(1.95, 2.15, u)
            q = ease_in_out(clamp(t / 0.5))
            J = tuple((lerp(a[0], z[0], q), lerp(a[1], z[1], q)) for a, z in zip(REST, EMPTY))

            def khali(cc):                                                                    # dust runs through his fingers
                for k in range(26):
                    e = (t * 0.8 + k / 26) % 1
                    soft(cc, (-74 if k % 2 else 74) + 26 * (rnd(k, 1) - .5), -630 + 190 * e, 4, 5, hexc("#F0C890"), 0.8 * (1 - e) * q)
            karna(ctx, 540, 640 + 574 * s, s, t, "sad", joints=J, kinds=("open", "open"), front=khali, look=(0, 0.9))
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            g = ease_out_back(clamp((t - b["g"]) / 0.4))
            field(ctx, t, 2.4, 420, 900, 1000, veil=0.35)
            glow(ctx, 540, 900, 700, hexc("#FFB84A"), 0.35 + 0.25 * g)
            s = lerp(5.0, 6.2, u)
            karna(ctx, 540, 860 + 537 * s, s, t, "smile", look=(0.2, -0.2), arrows=False, lit=0.3 * g)
            tx, ty = 540 + 5 * s, 860 + 1.2 * s
            rrect(ctx, tx - 2.6 * s, ty - 1.4 * s, 4.6 * s, 4.2 * s, 1.2 * s)
            rgba(ctx, hexc("#FFD23A"))
            ctx.fill_preserve()
            stroke(ctx, hexc("#7A4A06"), 2)
            if g > 0:
                soft(ctx, tx, ty, 80 * g, 80 * g, GOLD_L, 0.75)
                for k in range(4):                                                            # one clean glint
                    an = k * math.pi / 2 + 0.3 + t * 0.4
                    r = (150 if k % 2 else 90) * g * (1 + 0.12 * math.sin(t * 9))
                    line(ctx, [(tx, ty), (tx + r * math.cos(an), ty + r * math.sin(an))], hexc("#FFFBE0"), 6, 0.9)
        _film_grain(ctx, t)


class Daant(Cued):
    def beats(self, d):
        e = max(1.1, self.cue("APNA", d * 0.42) - 0.05)
        return {"u": max(0.3, self.cue("UTHAYA", d * 0.22)), "c": e, "g": max(e + 0.35, self.cue("TODKAR", d * 0.66))}

    def events(self, d):
        b = self.beats(d)
        return [(b["u"], "soft_thud"), (b["g"], "boom"), (b["g"] + 0.15, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["g"]:
            lift = ease_out_back(clamp((t - b["u"] + 0.25) / 0.5))
            near = t >= b["c"]
            v = clamp((t - b["c"]) / (b["g"] - b["c"]))
            field(ctx, t, 1.9 if near else 1.4, 540, 940, 1000, veil=0.28)
            s = lerp(2.7, 3.1, ease_in_out(v)) if near else lerp(1.55, 1.70, clamp(t / b["c"]))
            J = ((-132, -560), (-96, -470), (150, lerp(-560, -620, lift)), (lerp(150, 92, lift) if not near else lerp(92, 66, v), lerp(-420, -742, lift)))

            def stone(c):
                x, y = J[3][0] - 4, J[3][1] - 24
                form(c, [(x - 34, y + 2), (x - 26, y - 26), (x + 4, y - 36), (x + 34, y - 18), (x + 36, y + 14), (x + 8, y + 26), (x - 24, y + 22)], hexc("#B8A89A"), hexc("#3E3432"),
                     (x - 30, y - 34), (x + 34, y + 24), k=0.06, w=2, blobs=[(x - 12, y - 18, 14, 9, (1, 1, 1), 0.35)])
                for k in range(3):
                    tube(c, [(x + 36, y - 10 + 12 * k), (x + 14, y - 14 + 12 * k)], [6.4, 5.4], K_SKIN, 7, 1)
            karna(ctx, 520, (690 if near else 640) + 574 * s, s, t, "firm", joints=J, kinds=("relaxed", "fist"), front=stone, shiver=0.6, look=(0.2, -0.5), arrows=not near)
            sparks(ctx, t, 16, hexc("#FFB04A"))
        else:
            k = t - b["g"]
            sh = 14 * math.exp(-k * 5) * math.sin(k * 55)
            ctx.save()
            ctx.translate(sh, 0)
            field(ctx, t, 1.9, 540, 900, 1000, veil=0.45)
            rays(ctx, 540, 820, t, 0.9)
            glow(ctx, 540, 820, 800, hexc("#FFC24A"), 0.6)
            for side in (-1, 1):                                                              # the brahmin's two hands below
                tube(ctx, [(540 + side * 560, 1650), (540 + side * 400, 1440), (540 + side * 210, 1270)], [100, 84, 62], B_SKIN, 22, 2)
            p.cup(ctx, 540, 1080, 3.2, B_SKIN, bangle=False)
            q = ease_in_out(clamp((k - 0.25) / 0.5))
            hx = lerp(300, 372, q)                                                            # Karna's hand above, letting go
            m.arm(ctx, (-260, 300), (40, 420), (hx - 60, 560), K_SKIN, r=(100, 82, 52), kind="relaxed", side=1, hs=4.2, armlet=False, bangle=False)
            tooth(ctx, lerp(hx + 90, 540, q), lerp(690, 905, q * q), 2.5, t)
            ctx.restore()
            sparkle_burst(ctx, 540, 820, clamp(k / 0.9), n=28, r=560)
            sparks(ctx, t, 34, GOLD_L)
            flash(ctx, t, b["g"], "#FFF6D0", 0.95, 0.35)
        _film_grain(ctx, t)


class Asli(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("AUR", d * 0.42) - 0.05), "r": max(1.3, self.cue("ROOP", d * 0.62))}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["r"] - 0.1, "boom"), (b["r"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        c = b["c"]
        if t < c:
            field(ctx, t, 1.9, 600, 900, 1000, veil=0.3)
            glow(ctx, 540, 640, 640, hexc("#FFC860"), 0.5)
            s = lerp(3.1, 3.4, ease_in_out(clamp(t / c)))
            brahman(ctx, 540, 660 + 800 * s, s, t, "cry", tear=clamp((t + 0.25) / 1.0), look=(-0.3, 0.6), shiver=0.4, staff=False, joints=h.NAMASTE, kinds=(None, None), lit=0.3)
        else:
            u = ease_in_out(clamp((t - b["r"] + 0.25) / 0.5))
            z = clamp((t - c) / (d - c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(z)), 560, 720)
            field(ctx, t, 1.15, mood="gold")
            rays(ctx, 560, 600, t, 0.5 + 0.5 * u)
            glow(ctx, 560, 640, 820, hexc("#FFE29A"), 0.4 + 0.35 * u)
            soft(ctx, 560, 1650, 240, 32, (0, 0, 0), 0.6)
            if u < 1:
                brahman(ctx, 560, 1640, 1.26, t, "cry", a=1 - u, tear=1.0, joints=B_STAND, kinds=("fist", "relaxed"))
            if u > 0:
                m.krishna(ctx, 560, 1640, 1.30, t, pose="bless", a=u)
            for k in range(70):                                                               # the old body leaves as light
                q = (t * 0.8 + k / 70) % 1
                an = q * 8 + k * 1.7
                soft(ctx, 560 + (120 + 280 * q) * math.cos(an), lerp(1560, 300, q), 11, 11, GOLD_L, math.sin(math.pi * q) * (0.3 + 0.7 * math.sin(math.pi * clamp(u * .9 + .05))))
            ctx.restore()
            sparkle_burst(ctx, 560, 640, clamp((t - b["r"]) / 0.9), n=30, r=600)
            dv.petals(ctx, t, n=20, seed=17, a=0.9)
            flash(ctx, t, b["r"], "#FFF6D0", 0.8, 0.4)
        _film_grain(ctx, t)


class Daani(Cued):
    def beats(self, d):
        return {"c": max(1.1, self.cue("TUJHSE", d * 0.45) - 0.05)}

    def events(self, d):
        return [(self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            field(ctx, t, 1.8, 540, 900, 1000, mood="gold", veil=0.12)
            rays(ctx, 540, 640, t, 0.6)
            s = lerp(2.2, 2.42, ease_in_out(clamp(t / c)))
            m.krishna(ctx, 530, 700 + 800 * s, s, t, joints=((-124, -570), (-106, -466), (136, -596), (134, -700)), kinds=("relaxed", "open"), mouth=0.25 + 0.25 * math.sin(t * 11), look=-0.4)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            ctx.save()
            camera(ctx, lerp(1.0, 1.09, u), 500, 800)
            field(ctx, t, 1.1, mood="gold")
            rays(ctx, 680, 600, t, 0.8)
            glow(ctx, 620, 660, 760, hexc("#FFE29A"), 0.55)
            rath(ctx, 130, 1330, 1.2)
            soft(ctx, 320, 1520, 260, 34, (0, 0, 0), 0.55)
            soft(ctx, 735, 1500, 210, 30, (0, 0, 0), 0.55)
            karna(ctx, 320, 1520, 1.24, t, "smile", joints=h.NAMASTE, kinds=(None, None), tear=clamp((t - c) / 0.9), look=(0.7, -0.6), lit=0.3, arrows=False,
                  front=lambda cc: m.joined_hands(cc, 0, -616, K_SKIN, 1.1))
            reach = ease_in_out(clamp((t - c + 0.1) / 0.5))                                    # his palm comes down over Karna's head
            m.krishna(ctx, 735, 1490, 1.20, t, joints=((-170, -640), (lerp(-150, -262, reach), lerp(-560, -672, reach)), (124, -570), (106, -466)), look=-0.6)
            soft(ctx, 400, 690, 190, 150, GOLD_L, 0.45 * reach)
            ctx.restore()
            flash(ctx, t, c, "#FFF0C0", 0.5, 0.3)
        dv.petals(ctx, t, n=28, seed=18, a=0.9)
        sparks(ctx, t, 22, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "MARTE KARNA SE", "SONA KYUN MAANGA?", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Sona, Brahman, Maang, Kuch, Daant, Asli, Daani]
SCENE_CLASSES = {"sona": Sona, "brahman": Brahman, "maang": Maang, "kuch": Kuch, "daant": Daant, "asli": Asli, "daani": Daani}

UPLOAD = {
    "titles": [
        "Daanveer Karna Ki Aakhri Ghadi... Krishna Sona Lene Kyun Aaye? #shorts",
        "Karna Ke Paas Kuchh Nahi Tha... Phir Krishna Kyun Ro Pade? #shorts",
        "Krishna Ne Karna Ki Aakhri Pariksha Kyun Li? #shorts",
    ],
    "title": "Krishna Ne Karna Ki Aakhri Pariksha Kyun Li? #shorts",
    "thumb_text": "SONA KYUN MAANGA",
    "queries": ["krishna karna", "karna daanveer", "karna ka sone ka daant"],
    "description": (
        "Krishna ne marte hue daanveer Karna se sona kyun maanga? Kurukshetra mein Karna ghayal pada tha, tab Shri Krishna ek boodhe "
        "brahman ka roop lekar aaye. Karna ke paas dene ko kuchh nahi bacha tha, bas ek sone ka daant tha. Aage jo hua, usse "
        "khud Krishna ki aankhein bhar aayin.\n\n"
        "Aapke hisaab se sabse bada daani kaun: Karna ya Raja Harishchandra?\n\n"
        "Srot: ye prasang lok-kathaon mein sunaya jata hai, Mahabharat ke mool Sanskrit paath mein nahi milta. Karna ke daan "
        "ka vrat Van Parva (Kundalaharan Parva) mein aur yuddh Karna Parva mein hai."
    ),
    "tags": ["krishna karna", "karna daanveer", "karna ka sone ka daant", "danveer karna", "karna ki pariksha", "mahabharat katha", "karna parva",
             "shri krishna", "divya rahasya"],
    "hashtags": ["#Shorts", "#Krishna", "#Karna"],
    "pinned_comment": "Sabse bada daani kaun: KARNA ya RAJA HARISHCHANDRA? 🙏 Ek naam likho aur wajah bhi batao!",
}


def thumbnail(ctx):
    hook_wide(ctx, 0.4)
    hook_text(ctx, 0.0, "MARTE KARNA SE", "SONA KYUN MAANGA?", y=196)
    text(ctx, "DIVYA RAHASYA", 540, 1600, 42, GOLD_A, a=0.9)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
