"""Hanuman Ji Ne Poore Shareer Par Sindoor Kyun Lagaya? (~24 s, 6 scenes / 12 shots, loop).

Rebuilt on the new shaded art standard (AGENTS.md #25):
  - Figures strictly from core/murti.py + core/parivar.py + core.hastinapur.purush (NO clones, NO m.krishna for Shri Ram).
  - Authentic Vanar mukh for Hanuman ji (rounded protruding snout, full cheeks, large ears, golden kundals, curved tail, ornate gada).
  - Dedicated Shri Ram head (Raghuvanshi tilak, golden mukut WITHOUT peacock feather, Kodanda bow, deep kesariya vastra).
  - Dedicated Mata Sita head (crimson-gold odhani, jhumkas, maang tikka, red bindi, glowing vermilion sindoor in maang).
  - 3 distinct full-bleed painted Ayodhya worlds (cached + stamp): antahpur_altar, ayodhya_garden, ram_darbar.
  - 2 shots per scene (wide s=0.58-0.72 + close-up s=2.1-2.4 at cy + 800*s), slow camera zoom on every shot.
  - Real acting: gradual sindoor spread from normal tan -> vermilion orange, and real hug in Ram Darbar.
  - Frame 0 = payoff_picture(), last 0.35 s cross-fades back to payoff_picture() for seamless loop.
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
from core.devta import gem, smooth  # noqa: F401
from core.hastinapur import NAMASTE, purush
from core.kurukshetra import cached, cloud, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft, stroke, tube

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_15_sapna import rays

TOPIC = "HANUMAN JI NE POORE SHAREER PAR SINDOOR KYUN LAGAYA MATA SITA SHRI RAM"
OUTPUTS = {"edge": "hanuman_sindoor_short.mp4", "files": "hanuman_sindoor_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"
MUSIC_BPM = 82
MUSIC_SEED = 2199
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Traditional Ramayana-associated bhakti katha (widely narrated in Ramcharitmanas discourse & Hindu folklore): "
    "Hanuman ji asks Mata Sita why she applies sindoor to her maang; she replies it is for the long life and well-being "
    "of Prabhu Shri Ram; out of deep devotion Hanuman ji smears his entire body with sindoor.",
    "Valmiki Ramayana does not contain this exact episode; it is preserved as a celebrated devotional folk/puranic tradition.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("kyun", "Payoff glimpse: radiant sindoori Hanuman ji with golden gada in sunlit Ram Darbar; close-up of glowing Vanar mukh",
       [("हनुमान जी ने", "HANUMAN JI NE"), ("पूरे शरीर पर,", "POORE SHAREER PAR,"), ("सिंदूर क्यों मल लिया था।", "SINDOOR KYUN MAL LIYA THA.")], "build"),
    _s("sita", "Antahpur morning altar: Mata Sita raises hand applying sindoor beside brass diya; close-up of glowing sindoor maang",
       [("एक सुबह उन्होंने", "EK SUBAH UNHONE"), ("माता सीता को,", "MATA SITA KO,"), ("मांग में सिंदूर", "MAANG MEIN SINDOOR"), ("लगाते देखा।", "LAGAATE DEKHA.")], "low"),
    _s("pucha", "Ayodhya garden: Hanuman ji folds hands asking humbly, Mata Sita smiles gently; close-up of Mata Sita pointing upward",
       [("पूछा तो सीता जी बोलीं,", "PUCHA TO SITA JI BOLIN,"), ("इससे श्री राम की", "ISSE SHRI RAM KI"), ("आयु बढ़ती है।", "AAYU BADHTI HAI.")], "tell"),
    _s("lep", "Ayodhya garden: Hanuman ji begins normal tan beside sindoor bowl, then vermilion spreads over his body; close-up glowing smile",
       [("यह सुनते ही हनुमान जी ने,", "YAH SUNTE HI HANUMAN JI NE,"), ("पूरा बदन", "POORA BADAN"), ("सिंदूर में रंग लिया।", "SINDOOR MEIN RANG LIYA.")], "build"),
    _s("ram", "Ram Darbar: Shri Ram (Raghuvanshi tilak, Kodanda bow, kesariya vastra) hugs sindoori Hanuman ji; close-up of Shri Ram smiling",
       [("दरबार में उन्हें देखकर,", "DARBAAR MEIN UNHE DEKHKAR,"), ("प्रभु राम मुस्कराए", "PRABHU RAM MUSKARAAYE"), ("और गले लगा लिया।", "AUR GALE LAGA LIYA.")], "awe"),
    _s("cta", "Ram Darbar: radiant sindoori Hanuman ji with halo & temple petals; close-up serene smile; loop cross-fade to Frame 0",
       [("तभी से हर भक्त को,", "TABHI SE HAR BHAKT KO,"), ("सिंदूर वाला रूप", "SINDOOR WAALA ROOP"), ("प्यारा लगता है।", "PYAARA LAGTA HAI.")], "awe"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "HANUMAN": SAFF, "SINDOOR": hexc("#FF5E1A"), "KYUN": GOLD_A, "MATA": hexc("#FFB0C8"), "SITA": hexc("#FFB0C8"),
    "SHRI": GOLD_A, "RAM": hexc("#FFB44A"), "AAYU": GOLD_A, "BADHTI": hexc("#8CE08A"), "POORA": SAFF,
    "PRABHU": hexc("#FFB44A"), "MUSKARAAYE": GOLD_A, "GALE": GOLD_A, "BHAKT": GOLD_A, "PYAARA": hexc("#FFB0C8"),
})

FY = FEET + 10
SINDOOR = hexc("#FF4E10")
SINDOOR_L = hexc("#FF8A38")
SINDOOR_D = hexc("#A62604")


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
    ry0 = -200 if y0 <= 0 else y0
    ry1 = H + 200 if y1 >= H else y1
    c.rectangle(-200, ry0, W + 400, ry1 - ry0)
    c.fill()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        ctx.rectangle(0, 0, W, H)
        rgba(ctx, c, a * (1 - (t - at) / dur))
        ctx.fill()


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def sparks(ctx, t, n, c, y0=1320, y1=180, seed=0, a=1.0):
    for i in range(n):
        q = (t * (0.22 + 0.18 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        circle(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q),
               2.5 + 4.5 * rnd(i, seed + 3), c, a * math.sin(math.pi * q))


# =============================================================================
# Cast: own faces, hair and clothes in the parivar / murti kit (no clones)
# =============================================================================
HAN_BASE_SKIN = (hexc("#F2BC88"), hexc("#CC8852"), hexc("#7A4020"))
HAN_SIND_SKIN = (hexc("#FF9642"), hexc("#EE4E10"), hexc("#8E1E04"))
HAN_ROBE = (hexc("#FFC266"), hexc("#E86A14"), hexc("#8A2E04"))
HAN_SIND_ROBE = (hexc("#FFA248"), hexc("#D83E0A"), hexc("#6E1804"))

RAM_SKIN = (hexc("#9AD0FA"), hexc("#5498D8"), hexc("#1E4E86"))
RAM_ROBE = (hexc("#FFC862"), hexc("#E87E1A"), hexc("#863606"))

SITA_SKIN = (hexc("#FBE0C6"), hexc("#EAB892"), hexc("#A86E4E"))
SITA_SARI = (hexc("#F24A42"), hexc("#C81E24"), hexc("#680A12"))
SITA_BLOUSE = (hexc("#3CA872"), hexc("#186A42"), hexc("#08341E"))


def _han_skin(amt):
    return tuple(mix(HAN_BASE_SKIN[i], HAN_SIND_SKIN[i], amt) for i in range(3))


def _han_robe(amt):
    return tuple(mix(HAN_ROBE[i], HAN_SIND_ROBE[i], amt) for i in range(3))


def head_hanuman(ctx, t):
    """Authentic Vanar mukh: protruding rounded muzzle, puffed rosy cheeks, large rounded vanar ears, golden kundals, tilak, mukut."""
    skin = p.CAST["hanuman"][0]
    light, base, dark = skin
    hair_hi, hair_lo = hexc("#4A281E"), hexc("#1A0C0A")
    # Long dark wavy locks behind ears
    for d in (-1, 1):
        form(ctx, [(d * 30, -44), (d * 56, -26), (d * 62, 10), (d * 68, 48), (d * 56, 82), (d * 40, 72), (d * 42, 30), (d * 36, 0)],
             hair_hi, hair_lo, (-60, -40), (60, 76), w=1.0)
        # Large prominent rounded Vanar ears + royal golden kundal
        form(ctx, [(d * 42, -16), (d * 66, -26), (d * 74, -2), (d * 66, 22), (d * 44, 18)],
             base, dark, (d * 42, -26), (d * 74, 22), k=0.22, w=1.4)
        soft(ctx, d * 57, -2, 8, 12, mix(light, hexc("#FFB4A0"), 0.35), 0.55)
        circle(ctx, d * 54, 22, 4.4, GOLD_L)
        ctx.new_sub_path()
        ctx.arc(d * 54, 37, 9.5, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
        gem(ctx, d * 54, 46, 3.6, SINDOOR_L)
    # Full puffed Vanar cheeks (broader lower face)
    for d in (-1, 1):
        soft(ctx, d * 28, 16, 23, 19, mix(base, light, 0.4), 0.92)
        soft(ctx, d * 30, 14, 15, 11, mix(light, hexc("#FFCEB0"), 0.35), 0.55)
    # Protruding rounded Vanar muzzle / snout (distinctive silhouette!)
    muzzle = [(-32, 8), (-20, 0), (0, -3), (20, 0), (32, 8), (34, 30), (24, 49), (0, 56), (-24, 49), (-34, 30)]
    form(ctx, muzzle, mix(light, hexc("#FFE2C4"), 0.28), mix(base, dark, 0.16), (-28, -2), (30, 54), k=0.22, w=1.4,
         blobs=[(-10, 10, 16, 10, mix(light, (1, 1, 0.9), 0.3), 0.52), (0, 46, 22, 9, dark, 0.35)])
    # Broad flat Vanar nose bridge & nostrils
    soft(ctx, 0, 8, 13, 9, dark, 0.34)
    for d in (-1, 1):
        ctx.new_path()
        ctx.arc(d * 7.5, 14, 3.4, 0, math.tau)
        rgba(ctx, mix(dark, hexc("#3A0E06"), 0.72), 0.9)
        ctx.fill()
    # Wide joyful serene devotional smile along the muzzle
    ctx.move_to(-18, 29)
    ctx.curve_to(-9, 39, 9, 39, 18, 29)
    stroke(ctx, mix(dark, hexc("#5A1208"), 0.8), 3.2, 0.92)
    soft(ctx, 0, 39, 11, 3.5, light, 0.45)
    # Short soft chin side-tufts
    for d in (-1, 1):
        form(ctx, [(d * 38, 18), (d * 48, 30), (d * 36, 48), (d * 24, 44)], mix(light, hexc("#FFE4C8"), 0.25), base, (d * 24, 18), (d * 48, 48), k=0.2, w=0.8)
    # Sacred Vaishnava Urdhva-Pundra tilak on forehead
    ctx.move_to(-5.5, -45)
    ctx.line_to(-5.5, -24)
    ctx.curve_to(-5.5, -17, 5.5, -17, 5.5, -24)
    ctx.line_to(5.5, -45)
    stroke(ctx, hexc("#FFF6DE"), 2.8)
    line(ctx, [(0, -43), (0, -23)], SINDOOR_L, 2.8)
    # Hair fringe + royal golden mukut (NO peacock feather)
    m.fringe(ctx, hair_hi, hair_lo)
    mukut(ctx, h=120, stone="#FF5E1A")


def head_shriram(ctx, t):
    """Noble Shri Ram head: Raghuvanshi tilak, golden mukut WITHOUT mor-pankh, flowing locks, kundals."""
    hi, lo = hexc("#2A2234"), hexc("#0D0A14")
    for d in (-1, 1):
        form(ctx, [(d * 32, -44), (d * 54, -28), (d * 58, 8), (d * 66, 46), (d * 56, 82), (d * 42, 74), (d * 42, 30), (d * 36, 0)],
             hi, lo, (-60, -40), (60, 76), w=1.0)
        for k in range(3):
            ctx.move_to(d * (48 + 3 * k), -14 + 8 * k)
            ctx.curve_to(d * (56 + 2 * k), 14 + 8 * k, d * (50 + 3 * k), 36 + 6 * k, d * (54 + 2 * k), 62 + 4 * k)
            stroke(ctx, hexc("#685A82"), 1.3, 0.52)
        circle(ctx, d * 49, 22, 4.2, GOLD_L)
        ctx.new_sub_path()
        ctx.arc(d * 49, 34, 8.5, 0, math.tau)
        stroke(ctx, GOLD_L, 4.2)
        gem(ctx, d * 49, 43, 3.2, hexc("#D8323E"))
    # Raghuvanshi Urdhva-Pundra tilak (white U + bright saffron-red center)
    ctx.move_to(-6.0, -45)
    ctx.line_to(-6.0, -23)
    ctx.curve_to(-6.0, -16, 6.0, -16, 6.0, -23)
    ctx.line_to(6.0, -45)
    stroke(ctx, hexc("#FFFDF4"), 3.2)
    line(ctx, [(0, -43), (0, -22)], hexc("#E8421A"), 3.0)
    # Hair fringe + royal Ayodhya golden mukut (strictly NO mor-pankh!)
    m.fringe(ctx, hi, lo)
    mukut(ctx, h=126, stone="#D8323E")


def head_sita(ctx, t):
    """Graceful Mata Sita head: crimson-gold odhani over parted hair, glowing sindoor maang, bindi, jhumkas, maang tikka."""
    hair_hi, hair_lo = hexc("#4A2628"), hexc("#1A0D10")
    # Hair under crimson-gold odhani (same pattern as krishna_dwarka_doobi._veil)
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 47, -42), (d * 50, -4), (d * 44, 10), (d * 41, -16), (d * 30, -36), (d * 12, -46), (0, -50)],
             hair_hi, hair_lo, (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(4):
            ctx.move_to(d * 2, -58 + 1.6 * k)
            ctx.curve_to(d * (16 + k), -58 + 3 * k, d * (34 + k * 1.5), -46 + 3 * k, d * (43 + k), -12 + 5 * k)
            stroke(ctx, mix(hair_hi, (1, 1, 1), 0.25), 1.2, 0.5)
        # Golden jhumkas with pearl drops
        circle(ctx, d * 47, 20, 4.0, GOLD_L)
        form(ctx, [(d * 47, 22), (d * 57, 38), (d * 47, 42), (d * 37, 38)], GOLD_L, GOLD_D, (d * 39, 22), (d * 55, 42), k=0.14, w=1.1)
        for px in (-8, 0, 8):
            circle(ctx, d * 47 + px, 45, 2.2, hexc("#FFF6E4"))
    # Glowing vermilion sindoor in maang (focal point of the story)
    soft(ctx, 0, -52, 16, 18, SINDOOR_L, 0.78)
    line(ctx, [(0, -62), (0, -43)], SINDOOR, 5.4)
    line(ctx, [(0, -60), (0, -45)], hexc("#FF9E52"), 2.2)
    # Red bindi + golden maang tikka
    circle(ctx, 0, -23, 4.4, hexc("#C81822"))
    line(ctx, [(0, -64), (0, -34)], GOLD_L, 1.8)
    circle(ctx, 0, -32, 4.2, GOLD_L)
    gem(ctx, 0, -32, 2.4, hexc("#D82228"))
    # Crimson-gold odhani drape
    edge = [(-56, 80), (-54, 44), (-52, 0), (-48, -36), (-26, -64), (0, -70), (26, -64), (48, -36), (52, 0), (54, 44), (56, 80)]
    outer = [(78, 84), (72, 34), (68, -24), (48, -72), (0, -90), (-48, -72), (-68, -24), (-72, 34), (-78, 84)]
    form(ctx, edge + outer, SITA_SARI[0], SITA_SARI[2], (-60, -80), (70, 70), k=0.15, w=1.4,
         blobs=[(-40, -62, 26, 20, mix(SITA_SARI[0], (1, 1, 1), 0.35), 0.55), (62, 40, 16, 60, SITA_SARI[2], 0.8)])
    for w, c in ((8, mix(GOLD_D, (0, 0, 0), 0.35)), (6, GOLD_L), (1.8, hexc("#FFF6DC"))):
        smooth(ctx, edge, closed=False, k=0.16)
        stroke(ctx, c, w)


p.CAST.update({
    "hanuman": (HAN_BASE_SKIN, p.SARI, p.BLOUSE),
    "shriram": (RAM_SKIN, p.SARI, p.BLOUSE),
    "sita": (SITA_SKIN, SITA_SARI, SITA_BLOUSE),
})
p.WOMEN.add("sita")
p.HEADS.update({
    "hanuman": head_hanuman,
    "shriram": head_shriram,
    "sita": head_sita,
})


# =============================================================================
# Props & character wrappers
# =============================================================================
def sindoor_bowl(ctx, x, y, s=1.0, glow_a=0.6):
    """Brass bowl brimming with glowing vermilion-orange sindoor."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow_a > 0:
        soft(ctx, 0, -24, 92, 68, SINDOOR_L, 0.55 * glow_a)
    form(ctx, [(-54, -12), (-32, -48), (0, -62), (32, -48), (54, -12)], SINDOOR_L, SINDOOR_D, (-20, -62), (35, -10), k=0.14, w=1.5)
    form(ctx, [(-64, -14), (64, -14), (50, 36), (0, 50), (-50, 36)], GOLD_L, GOLD_D, (-50, -14), (50, 46), k=0.12, w=2.2)
    line(ctx, [(-64, -14), (64, -14)], GOLD_L, 4.2)
    ctx.restore()


def draw_gada(ctx, x, y, s=1.0):
    """Ornate fluted golden gada with lotus collar rings & glowing sindoor jewel."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    g = cairo.LinearGradient(-10, 0, 10, 0)
    for at, c in ((0, GOLD_D), (0.35, GOLD_L), (0.65, GOLD), (1, GOLD_D)):
        g.add_color_stop_rgb(at, *c[:3])
    ctx.rectangle(-9, -300, 18, 340)
    ctx.set_source(g)
    ctx.fill_preserve()
    stroke(ctx, hexc("#4A2606"), 1.6)
    for ry in (-300, -268, -40, 32):
        m.band(ctx, 0, ry, 0, 7, 26, jewel=(ry == -300))
    soft(ctx, 0, -356, 62, 68, GOLD_L, 0.32)
    form(ctx, [(0, -426), (34, -408), (50, -366), (42, -322), (18, -302), (-18, -302), (-42, -322), (-50, -366), (-34, -408)],
         GOLD_L, GOLD_D, (-38, -412), (46, -304),
         blobs=[(-18, -384, 16, 26, (1, 1, 0.92), 0.72), (24, -338, 16, 26, hexc("#6E3808"), 0.42)], k=0.18, w=2.2, edge=hexc("#4A2606"))
    for rx in (-26, -12, 0, 12, 26):
        ctx.move_to(rx * 0.55, -418)
        ctx.curve_to(rx * 1.35, -386, rx * 1.35, -342, rx * 0.5, -306)
        stroke(ctx, GOLD_D, 1.8, 0.65)
    form(ctx, [(-10, -422), (0, -456), (10, -422)], GOLD_L, GOLD_D, (-8, -456), (8, -422), k=0.06, w=1.4)
    gem(ctx, 0, -356, 12, SINDOOR_L)
    ctx.restore()


def hanuman(ctx, x, y, s, t, amt=1.0, mood="joy", joints=None, kinds=("relaxed", "relaxed"), gada=False, flip=False, bowl=False):
    """Hanuman ji via purush() with smooth sindoor colour lerp, curved tail, and optional fluted gada/bowl."""
    skin = _han_skin(amt)
    p.CAST["hanuman"] = (skin, p.SARI, p.BLOUSE)
    robe = _han_robe(amt)
    # Curved vanar tail painted gracefully behind body
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    sway = 14 * math.sin(t * 2.2)
    tail_pts = [(14, -420), (118, -445), (188 + sway, -550), (176 + sway, -700), (218 + sway * 1.2, -805)]
    m.tube(ctx, tail_pts, [16, 14, 12, 10, 8.5], skin, layers=10, edge=1.4)
    soft(ctx, 218 + sway * 1.2, -808, 16, 16, mix(GOLD_L, SINDOOR_L, amt), 0.42)
    ctx.restore()

    def _front(c):
        if gada:
            draw_gada(c, 134, -560, 0.92)
        if bowl:
            sindoor_bowl(c, 0, -560, 1.05, glow_a=0.85)

    purush(ctx, x, y, s, t, "hanuman", mood=mood, robe=robe, border=GOLD_L, joints=joints, kinds=kinds,
           front=_front if (gada or bowl) else None, flip=flip)


def shriram(ctx, x, y, s, t, mood="smile", joints=None, kinds=("relaxed", "relaxed"), bow=True, flip=False):
    """Shri Ram via purush() with Raghuvanshi tilak, Kodanda dhanush & deep kesariya vastra (NO m.krishna clone!)."""
    def _front(c):
        if bow:
            c.new_path()
            c.move_to(-106, -900)
            c.curve_to(-192, -640, -192, -400, -106, -160)
            c.set_source_rgb(*GOLD_D[:3])
            c.set_line_width(14)
            c.stroke()
            c.set_source_rgb(*GOLD_L[:3])
            c.set_line_width(8)
            c.stroke()
            line(c, [(-106, -900), (-106, -160)], hexc("#FFF6DC"), 2.4, 0.72)

    purush(ctx, x, y, s, t, "shriram", mood=mood, robe=RAM_ROBE, border=GOLD_L, joints=joints, kinds=kinds,
           front=_front if bow else None, flip=flip)


def sita(ctx, x, y, s, t, mood="hope", joints=None, kinds=("relaxed", "relaxed"), flip=False):
    p.maa(ctx, x, y, s, t, pose="stand", who="sita", mood=mood, joints=joints, kinds=kinds, flip=flip)


# =============================================================================
# 3 distinct full-bleed painted Ayodhya worlds (cached + stamp, y=0..H)
# =============================================================================
def antahpur_altar(ctx, t):
    """World 1: Mata Sita's morning palace chamber with arch window, lotus pond view, sandstone pillars & brass diya."""
    def draw(c):
        # 4-stop dawn sky visible through the arch
        vgrad(c, [(0, "#1C1438"), (0.28, "#6E2E54"), (0.50, "#E0724A"), (0.64, "#FFD68A"), (1, "#2A120A")], 0, 1180)
        glow(c, 540, 620, 420, hexc("#FFE8A6"), 0.55)
        circle(c, 540, 660, 74, hexc("#FFF2C8"))
        cloud(c, 260, 380, 1.0, hexc("#FFB896"), hexc("#4A203E"), 1)
        cloud(c, 810, 340, 1.1, hexc("#FFB896"), hexc("#4A203E"), 2)
        # Distant domes & palace silhouette
        for x, w, h in ((260, 120, 160), (540, 160, 210), (820, 110, 150)):
            form(c, [(x - w / 2, 1020), (x - w / 2, 1020 - h * 0.5), (x, 1020 - h), (x + w / 2, 1020 - h * 0.5), (x + w / 2, 1020)],
                 hexc("#7E3842"), hexc("#2E1420"), (x, 1020 - h), (x, 1020), k=0.14, w=0)
        # Interior sandstone walls flanking arch
        form(c, [(-100, -100), (220, -100), (220, 1180), (-100, 1180)], hexc("#8E4C36"), hexc("#361610"), (-80, 200), (220, 1100), k=0.04, w=2)
        form(c, [(860, -100), (1180, -100), (1180, 1180), (860, 1180)], hexc("#8E4C36"), hexc("#361610"), (860, 200), (1160, 1100), k=0.04, w=2)
        # Carved top royal arch
        c.new_path()
        c.move_to(-100, 360)
        c.curve_to(220, 180, 360, 300, 540, 140)
        c.curve_to(720, 300, 860, 180, 1180, 360)
        c.line_to(1180, -100)
        c.line_to(-100, -100)
        c.close_path()
        c.set_source_rgb(*hexc("#4A1E18")[:3])
        c.fill()
        # Ground: polished marble floor down to H with red velvet prayer runner
        vgrad(c, [(0, "#9A6242"), (0.35, "#6E3A26"), (0.75, "#3E1B12"), (1, "#1C0A06")], 1050, H)
        for ky in range(1120, H, 120):
            line(c, [(-120, ky), (W + 120, ky)], hexc("#C89668"), 2.0, 0.16)
        form(c, [(160, 1080), (920, 1080), (1040, H + 40), (40, H + 40)], hexc("#B62228"), hexc("#4A0810"), (540, 1080), (540, H), k=0.05, w=0)
        line(c, [(190, 1080), (75, H + 40)], GOLD_L, 6.0, 0.72)
        line(c, [(890, 1080), (1005, H + 40)], GOLD_L, 6.0, 0.72)
        # Hanging marigold garlands
        for gx in (260, 820):
            for k in range(7):
                circle(c, gx, 280 + k * 28, 13, hexc("#FF9624") if k % 2 else hexc("#FFD23A"))
    stamp(ctx, cached("hs_antahpur", draw))
    # Live glowing brass diya on the altar floor
    p.diya(ctx, 290, 1185, 1.15, t, lit=1.0, halo=0.85, seed=3)
    p.diya(ctx, 790, 1185, 1.15, t, lit=1.0, halo=0.85, seed=7)
    sparks(ctx, t, 14, hexc("#FFE08A"), y0=1200, y1=320, seed=4, a=0.65)


def ayodhya_garden(ctx, t):
    """World 2: Sunlit dawn Ashoka Vatika / palace courtyard garden with 3 depth layers & lush green ground."""
    def draw(c):
        # 4-stop bright morning sky
        vgrad(c, [(0, "#1E467A"), (0.30, "#4E82B8"), (0.55, "#F2A668"), (0.72, "#FFE498"), (1, "#1F3618")], 0, 1120)
        glow(c, 780, 520, 460, hexc("#FFF0B0"), 0.62)
        circle(c, 780, 540, 84, hexc("#FFFCE0"))
        cloud(c, 220, 310, 1.15, hexc("#FFE8D0"), hexc("#7A5C76"), 3)
        cloud(c, 640, 260, 0.9, hexc("#FFE8D0"), hexc("#7A5C76"), 6)
        # Depth layer 1: distant misty hills & Ayodhya palace spires
        form(c, [(-200, 1080), (140, 840), (420, 910), (720, 800), (1020, 900), (1280, 820), (1280, 1120), (-200, 1120)],
             hexc("#686A88"), hexc("#30344A"), (540, 800), (540, 1100), k=0.14, w=0)
        # Depth layer 2: lush mid trees framing both sides
        for tx, ty, r in ((110, 860, 150), (240, 920, 115), (970, 850, 160), (850, 930, 110)):
            form(c, [(tx - 24, 1120), (tx - 16, ty + 30), (tx + 16, ty + 30), (tx + 26, 1120)], hexc("#6A4024"), hexc("#2A160C"), (tx - 20, ty), (tx + 20, 1120), k=0.06, w=0)
            for k in range(10):
                an, rr = rnd(k, int(tx)) * math.tau, 25 + r * 0.55 * rnd(k, int(tx) + 1)
                soft(c, tx + rr * math.cos(an), ty + rr * math.sin(an) * 0.65, r * 0.52, r * 0.38, hexc("#245E2A"), 0.88)
                soft(c, tx + rr * math.cos(an) - 18, ty + rr * math.sin(an) * 0.65 - 16, r * 0.30, r * 0.22, hexc("#6AB248"), 0.58)
        # Depth layer 3: foreground lush garden grass & stone path to H
        vgrad(c, [(0, "#468432"), (0.32, "#2E5E20"), (0.72, "#1A3812"), (1, "#0C1E08")], 1050, H)
        form(c, [(290, 1050), (790, 1050), (960, H + 40), (120, H + 40)], hexc("#DFC092"), hexc("#7A5A3A"), (540, 1050), (540, H), k=0.05, w=0)
        for k in range(32):
            fx, fy = rnd(k, 81) * W, 1080 + 700 * rnd(k, 82)
            if fx < 260 or fx > 820:
                circle(c, fx, fy, 7 + 5 * rnd(k, 83), hexc("#FFA426") if k % 2 else hexc("#FF685A"), 0.85)
    stamp(ctx, cached("hs_garden", draw))
    dv.petals(ctx, t, n=18, seed=21, a=0.72)


def ram_darbar(ctx, t):
    """World 3: Grand Ayodhya Royal Sabha with crimson-gold domed ceiling, golden sinhasan throne, towering pillars & warm lamps."""
    def draw(c):
        # 4-stop warm royal dusk-gold vault
        vgrad(c, [(0, "#1C0816"), (0.28, "#4E1420"), (0.55, "#9A3420"), (0.80, "#E48A34"), (1, "#2A0C08")], 0, 1180)
        glow(c, 540, 680, 520, hexc("#FFD880"), 0.50)
        # Coffered domed arch in background
        for px in (90, 290, 790, 990):
            pw = 58 if px in (90, 990) else 38
            form(c, [(px - pw, 160), (px + pw, 160), (px + pw * 1.1, 1180), (px - pw * 1.1, 1180)],
                 hexc("#C47A38"), hexc("#4A1E0C"), (px - pw, 160), (px + pw, 1180), k=0.04, w=2)
            m.band(c, px, 260, 0, 14, pw * 2.2, jewel=False)
            m.band(c, px, 1140, 0, 16, pw * 2.3, jewel=False)
        # Carved golden royal sinhasan (throne) centered behind Shri Ram
        form(c, [(380, 780), (540, 620), (700, 780), (710, 1120), (370, 1120)], GOLD_L, GOLD_D, (380, 620), (700, 1120), k=0.14, w=2.2)
        form(c, [(410, 810), (540, 680), (670, 810), (676, 1110), (404, 1110)], hexc("#C81E24"), hexc("#540810"), (410, 680), (670, 1110), k=0.12, w=1.4)
        # Polished royal marble floor down to H
        vgrad(c, [(0, "#B87A42"), (0.35, "#7E4420"), (0.75, "#421D0E"), (1, "#1C0A04")], 1050, H)
        for kx in range(-120, W + 160, 180):
            line(c, [(540 + (kx - 540) * 0.45, 1050), (kx, H + 40)], GOLD_L, 2.0, 0.14)
        form(c, [(260, 1080), (820, 1080), (960, H + 40), (120, H + 40)], hexc("#C82026"), hexc("#4C0810"), (540, 1080), (540, H), k=0.05, w=0)
        line(c, [(290, 1080), (155, H + 40)], GOLD_L, 7.0, 0.78)
        line(c, [(790, 1080), (925, H + 40)], GOLD_L, 7.0, 0.78)
    stamp(ctx, cached("hs_darbar", draw))
    p.diya(ctx, 210, 1170, 1.1, t, lit=1.0, halo=0.8, seed=1)
    p.diya(ctx, 870, 1170, 1.1, t, lit=1.0, halo=0.8, seed=5)
    sparks(ctx, t, 18, GOLD_L, y0=1250, y1=220, seed=9, a=0.72)


# =============================================================================
# Payoff picture (Frame 0 + loop cross-fade)
# =============================================================================
def payoff_picture(ctx, t, z=1.0):
    ctx.save()
    camera(ctx, z, 540, 820, 540, 820)
    ram_darbar(ctx, t)
    rays(ctx, 540, 620, t, 0.56)
    glow(ctx, 540, 740, 480, SINDOOR_L, 0.42)
    _contact_shadow(ctx, 540, FEET + 8, rx=160, a=0.52)
    hanuman(ctx, 540, FY, 0.74, t, amt=1.0, mood="joy", gada=True)
    dv.petals(ctx, t, n=22, seed=11, a=0.85)
    ctx.restore()


# =============================================================================
# 6 Scenes / 12 Shots (wide s=0.58-0.74 + close-up s=2.1-2.4 at cy + 800*s)
# =============================================================================
class Kyun(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("SINDOOR", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.08, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            payoff_picture(ctx, t, lerp(1.0, 1.07, u))
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.45, 540, 780, 540, 780)
            ram_darbar(ctx, t)
            ctx.restore()
            rays(ctx, 540, 680, t, 0.48)
            s = lerp(2.15, 2.30, u)
            hanuman(ctx, 540, 740 + 800 * s, s, t, amt=1.0, mood="joy", gada=False)
            sparks(ctx, t, 18, SINDOOR_L, seed=2)
        hook_text(ctx, t, "POORE SHAREER PAR", "SINDOOR KYUN?", y=250)
        _film_grain(ctx, t)


class Sita(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("MAANG", d * 0.50) - 0.1)}

    def events(self, d):
        return [(0.12, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 860, 540, 860)
            antahpur_altar(ctx, t)
            # Mata Sita raises right hand applying sindoor to her maang
            apply_j = ((-106, -530), (-92, -456), (120, -685), (42, -826))
            _contact_shadow(ctx, 640, FEET + 8, rx=130, a=0.48)
            sita(ctx, 640, FY, 0.72, t, mood="hope", joints=apply_j, kinds=("relaxed", "open"))
            sindoor_bowl(ctx, 430, 1175, 0.90, glow_a=0.85)
            # Hanuman ji watching respectfully from the left doorway (normal golden-tan)
            _contact_shadow(ctx, 250, FEET + 8, rx=115, a=0.45)
            hanuman(ctx, 250, FY, 0.62, t, amt=0.0, mood="hope", joints=NAMASTE, kinds=(None, None))
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.5, 540, 740, 540, 740)
            antahpur_altar(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.40)
            s = lerp(2.15, 2.32, u)
            apply_j = ((-106, -530), (-92, -456), (120, -690), (38, -828))
            sita(ctx, 540, 760 + 800 * s, s, t, mood="smile", joints=apply_j, kinds=("relaxed", "open"))
            sparks(ctx, t, 14, SINDOOR_L, seed=5)
        _film_grain(ctx, t)


class Pucha(Cued):
    def beats(self, d):
        return {"c": max(1.0, self.cue("RAM", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.10, "whoosh"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 880, 540, 880)
            ayodhya_garden(ctx, t)
            _contact_shadow(ctx, 320, FEET + 8, rx=125, a=0.46)
            hanuman(ctx, 320, FY, 0.68, t, amt=0.0, mood="hope", joints=NAMASTE, kinds=(None, None))
            _contact_shadow(ctx, 730, FEET + 8, rx=125, a=0.46)
            # Mata Sita points gently skyward toward Shri Ram's golden presence
            point_j = ((-108, -536), (-90, -460), (138, -740), (108, -885))
            sita(ctx, 730, FY, 0.68, t, mood="smile", joints=point_j, kinds=("relaxed", "open"), flip=True)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.4, 540, 740, 540, 740)
            ayodhya_garden(ctx, t)
            ctx.restore()
            rays(ctx, 540, 580, t, 0.50)
            glow(ctx, 540, 560, 360, GOLD_L, 0.35)
            s = lerp(2.15, 2.30, u)
            sita(ctx, 540, 760 + 800 * s, s, t, mood="joy", kinds=("relaxed", "open"))
        _film_grain(ctx, t)


class Lep(Cued):
    def beats(self, d):
        return {"b": max(1.0, self.cue("RANG", d * 0.48) - 0.1)}

    def events(self, d):
        b = self.beats(d)["b"]
        return [(0.10, "whoosh"), (b, "shimmer"), (b + 0.16, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        # Real acting: starts normal golden-tan (0.0), then sindoor spreads smoothly to 1.0!
        amt = clamp(t / max(0.6, b + 0.25))
        if t < b:
            u = ease_in_out(clamp(t / b))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 860, 540, 860)
            ayodhya_garden(ctx, t)
            rays(ctx, 540, 680, t, 0.28 + 0.36 * amt)
            glow(ctx, 540, 800, 360 + 220 * amt, SINDOOR_L, 0.25 + 0.42 * amt)
            _contact_shadow(ctx, 540, FEET + 8, rx=150, a=0.50)
            lift_j = ((-122, -620), (-74, -568), (122, -620), (74, -568))
            hanuman(ctx, 540, FY, 0.72, t, amt=amt, mood="joy", joints=lift_j, kinds=("open", "open"), bowl=True)
            ctx.restore()
            sparks(ctx, t, 20, SINDOOR_L, seed=6, a=0.75)
        else:
            u = ease_in_out(clamp((t - b) / max(0.5, d - b)))
            ctx.save()
            camera(ctx, 1.45, 540, 760, 540, 760)
            ayodhya_garden(ctx, t)
            ctx.restore()
            rays(ctx, 540, 660, t, 0.56)
            glow(ctx, 540, 740, 440, SINDOOR_L, 0.45)
            s = lerp(2.15, 2.34, u)
            hanuman(ctx, 540, 740 + 800 * s, s, t, amt=1.0, mood="joy", gada=False)
            sparkle_burst(ctx, 540, 720, clamp((t - b) / 0.8), n=22, r=380)
            flash(ctx, t, b, SINDOOR_L, 0.42, 0.30)
        _film_grain(ctx, t)


class Ram(Cued):
    def beats(self, d):
        return {"b": max(1.0, self.cue("GALE", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.12, "ghanti"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        if t < b:
            u = ease_in_out(clamp(t / b))
            # Real acting: they move TOGETHER and wrap their arms in a warm hug!
            hug = ease_in_out(clamp((t - b * 0.35) / (b * 0.65)))
            rx = lerp(320, 465, hug)
            hx = lerp(740, 605, hug)
            ram_j = ((-106, -530), (-90, -456), (144, -630), (190, -565)) if hug > 0.3 else None
            han_j = ((-144, -630), (-190, -565), (108, -530), (92, -456)) if hug > 0.3 else NAMASTE
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 860, 540, 860)
            ram_darbar(ctx, t)
            rays(ctx, 540, 560, t, 0.50 + 0.2 * hug)
            _contact_shadow(ctx, rx, FEET + 8, rx=135, a=0.48)
            shriram(ctx, rx, FY, 0.72, t, mood="joy", joints=ram_j, kinds=("relaxed", "open"))
            _contact_shadow(ctx, hx, FEET + 8, rx=135, a=0.48)
            hanuman(ctx, hx, FY, 0.70, t, amt=1.0, mood="joy", joints=han_j,
                    kinds=("open", "relaxed") if hug > 0.3 else (None, None), flip=True)
            dv.petals(ctx, t, n=22, seed=19, a=0.84)
            ctx.restore()
        else:
            u = ease_in_out(clamp((t - b) / max(0.5, d - b)))
            ctx.save()
            camera(ctx, 1.5, 540, 740, 540, 740)
            ram_darbar(ctx, t)
            ctx.restore()
            rays(ctx, 540, 600, t, 0.56)
            glow(ctx, 540, 720, 420, GOLD_L, 0.40)
            s = lerp(2.15, 2.32, u)
            shriram(ctx, 540, 760 + 800 * s, s, t, mood="joy", bow=False)
            dv.petals(ctx, t, n=20, seed=29, a=0.86)
        _film_grain(ctx, t)


class Cta(Cued):
    def beats(self, d):
        return {"c": max(0.9, self.cue("PYAARA", d * 0.50) - 0.1)}

    def events(self, d):
        return [(0.10, "shimmer"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            payoff_picture(ctx, t, lerp(1.08, 1.0, u))
        else:
            u = ease_in_out(clamp((t - c) / max(0.5, d - c)))
            ctx.save()
            camera(ctx, 1.4, 540, 740, 540, 740)
            ram_darbar(ctx, t)
            ctx.restore()
            rays(ctx, 540, 620, t, 0.55)
            glow(ctx, 540, 720, 460, SINDOOR_L, 0.44)
            s = lerp(2.12, 2.28, u)
            hanuman(ctx, 540, 740 + 800 * s, s, t, amt=1.0, mood="joy", gada=False)
            dv.petals(ctx, t, n=22, seed=31, a=0.85)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            payoff_picture(ctx, 0.0, 1.0)
            hook_text(ctx, 0.0, "POORE SHAREER PAR", "SINDOOR KYUN?", y=250)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Kyun, Sita, Pucha, Lep, Ram, Cta]
SCENE_CLASSES = {"kyun": Kyun, "sita": Sita, "pucha": Pucha, "lep": Lep, "ram": Ram, "cta": Cta}

UPLOAD = {
    "titles": [
        "Hanuman Ji Ne Poore Shareer Par Sindoor Kyun Lagaya? #shorts",
        "Mata Sita Ko Dekhkar Hanuman Ji Ne Kya Kiya? #shorts",
        "Bajrangbali Ko Sindoor Kyun Chadhaya Jaata Hai? #shorts",
    ],
    "thumb_text": "SINDOOR KYUN?",
    "queries": ["hanuman ji sindoor kyu lagate hai", "hanuman sindoor katha", "mata sita hanuman sindoor"],
    "description": (
        "Hanuman ji ne poore shareer par sindoor kyun lagaya?\n\n"
        "Ek subah Hanuman ji ne Mata Sita ko apni maang mein sindoor lagaate dekha aur poocha, Mata ye kyun? "
        "Sita ji muskarakar boliin, isse Prabhu Shri Ram ki aayu badhti hai. Yah sunte hi Hanuman ji ne apne poore "
        "shareer par sindoor mal liya! Darbaar mein unhe dekhkar Shri Ram muskaraaye aur gale laga liya.\n\n"
        "Comment mein likho: JAI SHRI RAM | JAI BAJRANGBALI\n\n"
        "Srot: Paramparagat bhakti katha (Ramcharitmanas pravachan evam lok parampara)."
    ),
    "tags": [
        "hanuman ji sindoor kyu lagate hai", "hanuman sindoor katha", "mata sita hanuman", "shri ram hanuman",
        "bajrangbali", "jai shri ram", "sanatan katha", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#HanumanJi", "#JaiShriRam"],
    "pinned_comment": "Hanuman ji ki sabse badi bhakti kisme dikhti hai: SINDOOR ki maasoomiyat mein, ya SEENA cheerne wale prem mein? Ek chuno aur likho JAI SHRI RAM!",
}


def thumbnail(ctx):
    """Zoomed-in, high-contrast, debatable thumbnail: glowing sindoori Vanar close-up + brass sindoor bowl + strong question."""
    # Rich warm Ram Darbar backdrop slightly zoomed & softened
    ctx.save()
    camera(ctx, 1.48, 540, 740, 540, 740)
    ram_darbar(ctx, 0.5)
    ctx.restore()
    rays(ctx, 540, 820, 0.5, 0.68)
    glow(ctx, 540, 920, 560, SINDOOR_L, 0.50)

    # Fluted golden gada framing right shoulder
    draw_gada(ctx, 845, 1140, 1.28)

    # Dramatic zoomed-in close-up of radiant sindoori Hanuman ji's Vanar mukh
    s = 1.92
    hanuman(ctx, 520, 1020 + 800 * s, s, 0.5, amt=1.0, mood="joy", gada=False)

    # Foreground brimming glowing brass sindoor bowl (visual contrast)
    sindoor_bowl(ctx, 210, 1610, 1.55, glow_a=1.0)
    sparks(ctx, 0.5, 22, SINDOOR_L, y0=1700, y1=260, seed=13, a=0.9)
    dv.petals(ctx, 0.5, n=18, seed=17, a=0.88)

    # Subtle top dark gradient for razor-sharp hook readability
    g = cairo.LinearGradient(0, 0, 0, 540)
    g.add_color_stop_rgba(0, 0.08, 0.02, 0.01, 0.85)
    g.add_color_stop_rgba(0.65, 0.08, 0.02, 0.01, 0.48)
    g.add_color_stop_rgba(1, 0.08, 0.02, 0.01, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 540)
    ctx.fill()

    hook_text(ctx, 0.0, "SITA NE CHUTKI LAGAYA", "HANUMAN NE POORA KYUN?", y=190)
    _film_grain(ctx, 0.4, step=10, alpha=0.03)
