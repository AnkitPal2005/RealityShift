"""Jab Ek Chhote Bachche Ki Zidd Par Kanha Ko Aana Pada (~23 s, 6 scenes / 12 shots, loop).

Slot: Tue 22 Dec 2026, 12:00 PM (Divya Rahasya Story/Mystery).
Built on the new shaded art standard (AGENTS.md #25 & #26, new_art_standard.md):
  - Figures strictly from core/murti.py + core/parivar.py + core.hastinapur.purush (NO clones).
  - Custom cast with own faces & clothes: madhav_boy, madhav_maa, gwala_kanha, plus m.krishna at reveal.
  - 3 distinct full-bleed painted worlds (cached + stamp, ground y~1050..H):
      hut_dusk, lane_night, darshan_meadow.
  - 2 shots per scene (wide s=0.62-0.78 + close-up s=2.0-2.4 at cy + 800*s), slow camera zoom on every shot.
  - Bhagwan in every scene: home altar murti+diya -> mor-pankh -> disguised gwala -> Shri Krishna darshan.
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
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_15_sapna import rays
from kathas.geeta_niyam_16_parchi import mor_pankh

TOPIC = "CHHOTE BACHCHE KI ZIDD PAR KANHA KHUD AAYE MAKHAN BHAKTI"
OUTPUTS = {"edge": "kanha_bachche_zidd_short.mp4", "files": "kanha_bachche_zidd_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"
MUSIC_BPM = 76
MUSIC_SEED = 2212
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Traditional Vaishnava bhakti lore (child-like faith in Bal-Gopal / Shri Krishna responding to a sincere devotee's call).",
    "Bhagavad Gita 9.22 (ananyash chintayanto mam: Shri Krishna personally cares for those who rely on Him with pure heart).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("zidd", "Payoff glimpse: smiling Shri Krishna offering makhan to little Madhav in golden light; cut to Madhav crying in hut",
       [("मासूम बच्चे की जिद्द पर,", "MAASOOM BACHCHE KI JIDD PAR,"), ("कान्हा को खुद", "KANHA KO KHUD"), ("आना पड़ा।", "AANA PADA.")], "build"),
    _s("bhookh", "Inside hut: Maa hands a dry roti to Madhav and points to Kanha's altar murti; close-up of Maa's gentle eyes",
       [("माँ ने कहा,", "MAA NE KAHA,"), ("भूख लगे तो,", "BHOOKH LAGE TO,"), ("कान्हा को बुला लेना।", "KANHA KO BULA LENA.")], "low"),
    _s("pukaar", "Dark village lane at night: Madhav clutches empty leaf-plate and calls Kanha; close-up of tearful face",
       [("अंधेरी गली में माधव ने,", "ANDHERI GALI MEIN MADHAV NE,"), ("रोते हुए कान्हा को", "ROTE HUE KANHA KO"), ("पुकारा।", "PUKAARA.")], "awe"),
    _s("gwala", "Night lane glows gold: dusky-blue gwala boy with small mor-pankh steps out holding makhan pot; close-up warm smile",
       [("तभी मोरपंख लगाए,", "TABHI MORPANKH LAGAAYE,"), ("एक ग्वाला माखन लेकर", "EK GWALA MAKHAN LEKAR"), ("आ गया।", "AA GAYA.")], "awe"),
    _s("darshan", "Golden light bursts as gwala transforms into Shri Krishna with flute & crown; close-up of Madhav's wonder",
       [("माधव ने देखा तो,", "MADHAV NE DEKHA TO,"), ("सामने साक्षात श्री कृष्ण", "SAAMNE SAAKSHAAT SHRI KRISHNA"), ("खड़े थे।", "KHADE THE.")], "punch"),
    _s("muskaan", "Shri Krishna smiles and blesses Madhav's forehead; cross-fade loop back to Frame 0",
       [("सच्चे मन की पुकार पर,", "SACHCHE MAN KI PUKAAR PAR,"), ("कान्हा दौड़े चले", "KANHA DAUDE CHALE"), ("आते हैं।", "AATE HAIN.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KANHA": hexc("#82C4FF"), "KRISHNA": hexc("#82C4FF"), "MADHAV": GOLD_A, "JIDD": SAFF,
    "BHOOKH": hexc("#FF8A80"), "PUKAARA": hexc("#9AD0FF"), "MORPANKH": hexc("#69F0AE"),
    "GWALA": GOLD_A, "MAKHAN": hexc("#FFE082"), "SAAKSHAAT": hexc("#69F0AE"),
    "DAUDE": hexc("#69F0AE"),
})

FY = FEET + 10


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


def _sparks(ctx, t, n, col, y0=1260, y1=220, seed=11, a=0.75):
    for i in range(n):
        q = (t * (0.18 + 0.18 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        x = rnd(i, seed + 2) * W + 22 * math.sin(t * 2 + i)
        circle(ctx, x, lerp(y0, y1, q), 2.2 + 3.5 * rnd(i, seed + 3), col, a * math.sin(math.pi * q))


# =============================================================================
# Cast: Madhav (little boy), Maa (village mother), Gwala (Kanha in disguise)
# =============================================================================
MADHAV_SKIN = (hexc("#F0BE92"), hexc("#C68256"), hexc("#6E3E22"))
MADHAV_ROBE = (hexc("#FFF0C8"), hexc("#D8B874"), hexc("#745824"))
MAA_SKIN = (hexc("#EAB488"), hexc("#BF7A4E"), hexc("#683A20"))
MAA_SARI = (hexc("#F2B868"), hexc("#C47228"), hexc("#6A320A"))
MAA_BLOUSE = (hexc("#D85848"), hexc("#8E2820"), hexc("#46100C"))
GWALA_SKIN = (hexc("#8DA0CE"), hexc("#4C6092"), hexc("#1A2448"))
GWALA_ROBE = (hexc("#FFE678"), hexc("#E4A822"), hexc("#764C06"))


def head_madhav(ctx, t):
    """Little village boy: soft curly dark hair, small red tilak."""
    hi, lo = hexc("#36261E"), hexc("#0C0806")
    form(ctx, [(-46, -4), (-52, -38), (-38, -70), (-8, -84), (28, -78), (48, -50), (46, -6),
               (38, -28), (18, -42), (0, -36), (-20, -44), (-38, -28)], hi, lo,
         (-40, -84), (40, -20), k=0.16, w=1.0)
    for k in range(5):
        circle(ctx, -28 + 14 * k, -66 + (k % 2) * 5, 11, hi)
    line(ctx, [(0, -38), (0, -24)], hexc("#E84828"), 3.2)


def head_madhav_maa(ctx, t):
    """Loving village mother: dark hair parted in middle, red bindi, warm cotton pallu."""
    hi, lo = hexc("#2E2220"), hexc("#0A0606")
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 24, -62), (d * 46, -42), (d * 48, -4), (d * 42, 10),
                   (d * 38, -16), (d * 28, -36), (d * 12, -46), (0, -50)],
             hi, lo, (-40, -60), (44, 0), k=0.15, w=0.9)
    edge = [(-54, 78), (-52, 42), (-50, 0), (-46, -34), (-24, -62), (0, -68), (24, -62), (46, -34), (50, 0), (52, 42), (54, 78)]
    outer = [(74, 82), (70, 34), (66, -22), (46, -70), (0, -86), (-46, -70), (-66, -22), (-70, 34), (-74, 82)]
    form(ctx, edge + outer, MAA_SARI[0], MAA_SARI[2], (-58, -76), (68, 68), k=0.15, w=1.3)
    circle(ctx, 0, -30, 4.2, hexc("#C82218"))  # bindi
    line(ctx, [(0, -66), (0, -48)], hexc("#D83018"), 2.2)  # sindoor


def head_gwala(ctx, t):
    """Kanha in gwala disguise: curly dark hair, yellow pagdi, small mor-pankh."""
    hi, lo = hexc("#2A2030"), hexc("#08060C")
    for d in (-1, 1):
        for k in range(4):
            circle(ctx, d * (44 + 4 * (k % 2)), -40 + 22 * k, 13, lo)
            circle(ctx, d * (43 + 4 * (k % 2)), -42 + 22 * k, 10, hi)
    form(ctx, [(-54, -30), (-56, -60), (-36, -90), (0, -100), (36, -90), (56, -60), (54, -30), (0, -44)],
         hexc("#FFE680"), hexc("#9A6A0A"), (-50, -98), (52, -30), k=0.16, w=1.3)
    mor_pankh(ctx, 28, -106, 0.34, 0.55)
    line(ctx, [(0, -40), (0, -24)], hexc("#F4E2B8"), 3.6)


p.CAST.update({
    "madhav_boy": (MADHAV_SKIN, MADHAV_ROBE, MADHAV_ROBE),
    "madhav_maa": (MAA_SKIN, MAA_SARI, MAA_BLOUSE),
    "gwala_kanha": (GWALA_SKIN, GWALA_ROBE, GWALA_ROBE),
})
p.HEADS.update({
    "madhav_boy": head_madhav,
    "madhav_maa": head_madhav_maa,
    "gwala_kanha": head_gwala,
})
p.WOMEN.add("madhav_maa")


# =============================================================================
# Props: Home Altar with Kanha Murti, Earthen Makhan Pot, Leaf-Plate, Roti
# =============================================================================
def _home_altar(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # wooden shelf
    form(ctx, [(-110, 0), (110, 0), (104, 24), (-104, 24)], hexc("#7A4A24"), hexc("#3A1E0C"), (-110, 0), (110, 24), w=1.2)
    # framed Kanha silhouette/murti + diya
    form(ctx, [(-64, -148), (64, -148), (64, 0), (-64, 0)], hexc("#2A1844"), hexc("#120A22"), (-64, -148), (64, 0), w=1.4)
    form(ctx, [(-58, -142), (58, -142), (58, -6), (-58, -6)], hexc("#46286E"), hexc("#1C0E34"), (-58, -142), (58, -6), w=0.8)
    circle(ctx, 0, -82, 40, GOLD_L, 0.22)
    # tiny golden murti
    circle(ctx, 0, -104, 15, GOLD_L, 0.92)
    form(ctx, [(-16, -86), (16, -86), (22, -14), (-22, -14)], GOLD_L, GOLD_D, (-22, -86), (22, -14), w=0.9)
    mor_pankh(ctx, 4, -122, 0.22, 0.2)
    # diya flame
    fl = 0.85 + 0.15 * math.sin(t * 9.0)
    form(ctx, [(-20, -2), (20, -2), (12, 10), (-12, 10)], hexc("#C86428"), hexc("#6E2E0C"), (-20, -2), (20, 10), w=0.9)
    glow(ctx, 0, -16, 44 * fl, GOLD_L, 0.35)
    form(ctx, [(0, -28 * fl), (8, -10), (0, -2), (-8, -10)], hexc("#FFF6B0"), hexc("#FF8820"), (-8, -28), (8, -2), w=0.6)
    ctx.restore()


def _makhan_matki(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-38, -14), (-48, 16), (-32, 46), (32, 46), (48, 16), (38, -14)],
         hexc("#D87844"), hexc("#6E2E12"), (-48, -14), (48, 46), k=0.18, w=1.4)
    form(ctx, [(-32, -26), (32, -26), (38, -12), (-38, -12)],
         hexc("#E88C54"), hexc("#863E1A"), (-38, -26), (38, -12), w=1.2)
    # white makhan overflowing
    form(ctx, [(-26, -24), (-14, -40), (4, -42), (22, -32), (28, -20), (10, -14), (-10, -16)],
         hexc("#FFFFFF"), hexc("#E8DFC8"), (-26, -42), (28, -14), k=0.18, w=0.9)
    ctx.restore()


# =============================================================================
# 3 Full-Bleed Painted Worlds (cached + stamped, ground y~1050..H)
# =============================================================================
def _hut_dusk(ctx):
    vgrad(ctx, [(0.0, "#1E1624"), (0.45, "#3E2622"), (0.75, "#5A3826"), (1.0, "#24160E")])
    # mud wall + wooden beam + window showing dusk sky
    form(ctx, [(-100, 120), (W + 100, 120), (W + 100, 1100), (-100, 1100)],
         hexc("#4E3224"), hexc("#26160E"), (-100, 120), (W + 100, 1100), w=0.8)
    # open window with warm dusk sky
    form(ctx, [(740, 260), (980, 260), (980, 560), (740, 560)], hexc("#FF9E58"), hexc("#4A2438"), (740, 260), (980, 560), w=2.0)
    form(ctx, [(732, 252), (988, 252), (988, 272), (732, 272)], hexc("#5A3218"), hexc("#2A1408"), (732, 252), (988, 272), w=1.0)
    # mud floor y=1050..H
    form(ctx, [(-120, 1050), (W + 120, 1050), (W + 120, H + 120), (-120, H + 120)],
         hexc("#6A462E"), hexc("#1E1008"), (-120, 1050), (W + 120, H + 120), w=1.0)
    # woven mat
    form(ctx, [(160, 1140), (920, 1140), (980, 1340), (100, 1340)],
         hexc("#B8884A"), hexc("#5A3E18"), (100, 1140), (980, 1340), w=1.4)


def _lane_night(ctx):
    vgrad(ctx, [(0.0, "#060918"), (0.35, "#101A36"), (0.68, "#1E2E54"), (1.0, "#0C1222")])
    # crescent moon
    circle(ctx, 820, 240, 110, hexc("#B8D4FF"), 0.14)
    circle(ctx, 820, 240, 44, hexc("#EEF4FF"), 0.92)
    # 3 depth layers of village silhouettes & trees
    form(ctx, [(-100, 920), (180, 790), (420, 860), (740, 760), (1180, 880), (1180, 1120), (-100, 1120)],
         hexc("#121A32"), hexc("#0A0E1C"), (-100, 760), (1180, 1120), w=0.8)
    # huts on left & right
    form(ctx, [(-80, 680), (160, 560), (340, 680), (340, 1060), (-80, 1060)],
         hexc("#1E2438"), hexc("#0C101E"), (-80, 560), (340, 1060), w=1.2)
    form(ctx, [(780, 700), (980, 580), (1180, 700), (1180, 1060), (780, 1060)],
         hexc("#1C2236"), hexc("#0A0E1A"), (780, 580), (1180, 1060), w=1.2)
    # dirt lane y=1040..H
    form(ctx, [(-120, 1040), (W + 120, 1040), (W + 120, H + 120), (-120, H + 120)],
         hexc("#2C3246"), hexc("#0A0E18"), (-120, 1040), (W + 120, H + 120), w=1.0)


def _darshan_meadow(ctx):
    vgrad(ctx, [(0.0, "#121036"), (0.32, "#2E2468"), (0.62, "#7C5488"), (0.85, "#E0A464"), (1.0, "#24341E")])
    circle(ctx, 540, 480, 320, GOLD_L, 0.24)
    # distant hills & kadamb trees
    form(ctx, [(-100, 900), (260, 810), (540, 860), (840, 790), (1180, 900), (1180, 1100), (-100, 1100)],
         hexc("#24362C"), hexc("#121E18"), (-100, 790), (1180, 1100), w=0.8)
    for tx, ty, tr in ((160, 780, 150), (920, 770, 160)):
        circle(ctx, tx, ty, tr, hexc("#1C3424"), 0.92)
        form(ctx, [(tx - 24, ty + 60), (tx + 24, ty + 60), (tx + 32, 1070), (tx - 32, 1070)],
             hexc("#3A2414"), hexc("#1A0E06"), (tx - 32, ty + 60), (tx + 32, 1070), w=0.8)
    # lush Vrindavan meadow ground y=1040..H
    form(ctx, [(-120, 1040), (W + 120, 1040), (W + 120, H + 120), (-120, H + 120)],
         hexc("#3A6234"), hexc("#102010"), (-120, 1040), (W + 120, H + 120), w=1.0)


def hut_bg(ctx):
    stamp(ctx, cached("zidd_hut_dusk", _hut_dusk))


def lane_bg(ctx):
    stamp(ctx, cached("zidd_lane_night", _lane_night))


def meadow_bg(ctx):
    stamp(ctx, cached("zidd_darshan_meadow", _darshan_meadow))


# =============================================================================
# Payoff Picture (Frame 0 & Loop target)
# =============================================================================
ARMS_CRY = ((-96, -590), (-54, -710), (96, -590), (54, -710))
ARMS_OPEN = ((-125, -590), (-170, -520), (125, -590), (170, -520))
ARMS_OFFER_R = ((-95, -560), (-82, -455), (105, -600), (155, -540))
ARMS_OFFER_L = ((-105, -600), (-155, -540), (95, -560), (82, -455))


def payoff_picture(ctx, t=0.0):
    meadow_bg(ctx)
    rays(ctx, 540, 480, t, 0.50)
    _contact_shadow(ctx, 410, FEET + 8, rx=90)
    _contact_shadow(ctx, 680, FEET + 8, rx=110)
    purush(ctx, 400, FY, 0.52, t, "madhav_boy", mood="joy",
           joints=ARMS_OFFER_R, kinds=("open", "relaxed"), look=(0.5, -0.2))
    m.krishna(ctx, 680, FY, 0.72, t, pose="bless",
              joints=ARMS_OFFER_L, kinds=("open", "open"),
              look=-0.6, halo=0.9)
    _makhan_matki(ctx, 525, FY - 280, 0.75)
    _sparks(ctx, t, 18, GOLD_L)
    _film_grain(ctx, t)


# =============================================================================
# 6 Scenes (2 shots each: wide + close-up)
# =============================================================================
class Zidd(Cued):
    def beats(self, d):
        return {"c": self.cue("KANHA", d * 0.42)}

    def events(self, d):
        return [(0.1, "shimmer")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 720)
            payoff_picture(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.02, 1.08, u), 540, 680)
            hut_bg(ctx)
            _home_altar(ctx, 250, 560, 0.95, t)
            _contact_shadow(ctx, 560, FEET + 8, rx=95)
            purush(ctx, 560, FY, 0.56, t, "madhav_boy", mood="cry",
                   joints=ARMS_CRY, kinds=("fist", "fist"), look=(-0.5, -0.3))
            _film_grain(ctx, t)
            ctx.restore()
        hook_text(ctx, t, "BACHCHE KI ZIDD PAR", "KANHA KHUD AAYE?", y=250)


class Bhookh(Cued):
    def beats(self, d):
        return {"c": self.cue("BULA", d * 0.52)}

    def events(self, d):
        return [(self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 700)
            hut_bg(ctx)
            _home_altar(ctx, 240, 560, 0.95, t)
            _contact_shadow(ctx, 450, FEET + 8, rx=85)
            _contact_shadow(ctx, 720, FEET + 8, rx=100)
            purush(ctx, 450, FY, 0.54, t, "madhav_boy", mood="sad",
                   joints=ARMS_OFFER_R, kinds=("relaxed", "open"), look=(0.6, -0.1))
            p.maa(ctx, 720, FY, 0.68, t, pose="stand", who="madhav_maa", mood="hope",
                  joints=ARMS_OFFER_L, kinds=("open", "relaxed"), flip=True)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 560)
            hut_bg(ctx)
            p.maa(ctx, 540, 560 + 800 * 2.15, 2.15, t, pose="stand", who="madhav_maa", mood="hope",
                  joints=ARMS_OFFER_L, kinds=("open", "relaxed"), flip=True)
            _film_grain(ctx, t)
            ctx.restore()
        if t < 0.7:
            hook_text(ctx, t + 2.3, "BACHCHE KI ZIDD PAR", "KANHA KHUD AAYE?", y=250)


class Pukaar(Cued):
    def beats(self, d):
        return {"c": self.cue("ROTE", d * 0.50)}

    def events(self, d):
        return [(0.2, "whoosh")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 740)
            lane_bg(ctx)
            # distant glowing mor-pankh hint in mist
            glow(ctx, 780, 620, 110, GOLD_L, 0.22 + 0.08 * math.sin(t * 4))
            _contact_shadow(ctx, 440, FEET + 8, rx=90)
            purush(ctx, 440, FY, 0.58, t, "madhav_boy", mood="cry",
                   joints=ARMS_OPEN, kinds=("open", "open"), look=(0.4, -0.4))
            _sparks(ctx, t, 10, hexc("#9AD0FF"), a=0.45)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 560)
            lane_bg(ctx)
            purush(ctx, 540, 560 + 800 * 2.25, 2.25, t, "madhav_boy", mood="cry",
                   joints=ARMS_CRY, kinds=("open", "open"), look=(0.0, -0.3))
            _film_grain(ctx, t)
            ctx.restore()


class Gwala(Cued):
    def beats(self, d):
        return {"c": self.cue("MAKHAN", d * 0.52)}

    def events(self, d):
        return [(0.15, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 720)
            lane_bg(ctx)
            glow(ctx, 680, 740, 280, GOLD_L, 0.35)
            _contact_shadow(ctx, 360, FEET + 8, rx=85)
            _contact_shadow(ctx, 690, FEET + 8, rx=105)
            purush(ctx, 360, FY, 0.55, t, "madhav_boy", mood="shock",
                   joints=ARMS_OPEN, kinds=("open", "open"), look=(0.7, -0.1))
            gx = lerp(820, 680, ease_out_back(u))
            purush(ctx, gx, FY, 0.64, t, "gwala_kanha", mood="smile",
                   joints=ARMS_OFFER_L, kinds=("open", "relaxed"), flip=True, look=(-0.6, 0.1))
            _makhan_matki(ctx, gx - 110, FY - 290, 0.72)
            _sparks(ctx, t, 14, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 560)
            lane_bg(ctx)
            glow(ctx, 540, 560, 340, GOLD_L, 0.38)
            purush(ctx, 540, 560 + 800 * 2.1, 2.1, t, "gwala_kanha", mood="smile",
                   joints=ARMS_OFFER_L, kinds=("open", "relaxed"), flip=True)
            _sparks(ctx, t, 14, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()


class Darshan(Cued):
    def beats(self, d):
        return {"c": self.cue("KRISHNA", d * 0.52)}

    def events(self, d):
        return [(0.1, "shimmer"), (0.15, "boom")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 700)
            meadow_bg(ctx)
            rays(ctx, 680, 520, t, 0.58)
            _contact_shadow(ctx, 370, FEET + 8, rx=85)
            _contact_shadow(ctx, 680, FEET + 8, rx=115)
            purush(ctx, 370, FY, 0.54, t, "madhav_boy", mood="bhav",
                   joints=NAMASTE, kinds=(None, None), look=(0.6, -0.2))
            m.krishna(ctx, 680, FY, 0.75, t, pose="flute",
                      look=-0.5, halo=1.0)
            sparkle_burst(ctx, 680, 580, clamp(t * 1.4, 0, 1))
            flash(ctx, t, 0.0, GOLD_L, 0.55, 0.45)
            _sparks(ctx, t, 20, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 560)
            meadow_bg(ctx)
            purush(ctx, 540, 560 + 800 * 2.25, 2.25, t, "madhav_boy", mood="joy",
                   joints=NAMASTE, kinds=(None, None), look=(0.3, -0.2))
            _sparks(ctx, t, 14, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()


class Muskaan(Cued):
    def beats(self, d):
        return {"c": self.cue("DAUDE", d * 0.48)}

    def events(self, d):
        return [(0.2, "ghanti")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 560)
            meadow_bg(ctx)
            rays(ctx, 540, 480, t, 0.52)
            m.krishna(ctx, 540, 560 + 800 * 2.05, 2.05, t, pose="bless",
                      look=0.0, halo=0.95)
            _sparks(ctx, t, 18, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 720)
            payoff_picture(ctx, t)
            ctx.restore()
        # seamless cross-fade to Frame 0 in last 0.35 s
        if t > d - 0.35:
            a = clamp((t - (d - 0.35)) / 0.35, 0.0, 1.0)
            ctx.push_group()
            payoff_picture(ctx, 0.0)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)


SCENE_CLASSES = {
    "zidd": Zidd,
    "bhookh": Bhookh,
    "pukaar": Pukaar,
    "gwala": Gwala,
    "darshan": Darshan,
    "muskaan": Muskaan,
}

UPLOAD = {
    "titles": [
        "Bhookhe Bachche Ki Zidd Par Kanha Khud Makhan Lekar Aaye #shorts",
        "Masoom Bachche Ki Pukaar Par Shri Krishna Kyun Daud Aaye? #shorts",
        "Chhote Madhav Ki Zidd... Aur Gwala Bankar Aaye Kanha #shorts",
    ],
    "thumb_text": "ZIDD PE KANHA AAYE?",
    "queries": ["krishna bhakt story", "bal gopal miracle", "kanha bhakti katha"],
    "description": (
        "Ek masoom bachche ki sachchi pukaar par jab Shri Krishna khud gwala bankar makhan lekar aaye.\n"
        "Bhagavad Gita 9.22: Jo sachche man se Bhagwan par bharosa karta hai, Kanha uska saath kabhi nahi chhodte.\n\n"
        "Aapko bhi Shri Krishna par bharosa hai? Comment mein JAI SHRI KRISHNA zaroor likhein!\n\n"
        "Srot: Shrimad Bhagavad Gita 9.22 evam paramparik Vaishnav bhakti katha."
    ),
    "tags": [
        "shri krishna", "kanha bhakti story", "bal gopal miracle", "divya rahasya",
        "krishna bhakt story", "sanatan katha", "jai shri krishna", "bhagavad gita",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#DivyaRahasya"],
    "pinned_comment": "Aapne kabhi musibat mein Kanha ko dil se pukara hai? Comment mein JAI SHRI KRISHNA likho, hum sab milke prarthana karenge!",
}


def thumbnail(ctx):
    """Bright payoff frame + top hook_text."""
    payoff_picture(ctx, 0.4)
    hook_text(ctx, 0.0, "BACHCHE KI ZIDD PAR", "KANHA KHUD AAYE?", y=196)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)

if __name__ == "__main__":
    run(sys.argv[1:])
