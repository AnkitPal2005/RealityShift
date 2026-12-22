"""28 Din, 28 Geeta Niyam - Day 21: Lalach Se Kaise Bachein (~24 s, 6 scenes / 12 shots, loop).

Slot: Tue 22 Dec 2026, 5:30 PM (Divya Rahasya Geeta Niyam).
Day 20 ended with "kal ka geeta niyam, laalach se kaise bachein" - this episode answers it.
Built on the new shaded art standard (AGENTS.md #22, #24, #25, #26):
  - Figures strictly from core/murti.py + core/parivar.py + core.hastinapur.purush (NO clones).
  - Own heads: head_ankit_n21 (modern youth, neat hair, stubble) + head_sharma (senior office manager, glasses).
  - 3 distinct full-bleed painted worlds (cached + stamp, ground y~1050..H):
      office_desk_dusk, ankit_room_night, office_morning.
  - 2 shots per scene (wide s=0.62-0.72 + close-up s=2.1-2.3 at cy + 800*s), slow camera zoom on every shot.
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
from core.kurukshetra import cached, stamp
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain
from kathas.geeta_niyam_15_sapna import rays
from kathas.geeta_niyam_16_parchi import mor_pankh

TOPIC = "28 DIN 28 GEETA NIYAM DAY 21 LAALACH SE KAISE BACHEIN ANKIT KRISHNA"
OUTPUTS = {"edge": "geeta_niyam_21_lalach_short.mp4", "files": "geeta_niyam_21_lalach_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"
MUSIC_BPM = 68
MUSIC_SEED = 2122
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Bhagavad Gita 16.21 (Kama, Krodha, Lobha — lust, anger, and greed are the three gates to self-destruction).",
    "Bhagavad Gita 3.8 (niyatam kuru karma tvam — perform honest, prescribed duty; honest effort brings peace).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit and Sharma ji are fictional everyday characters).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("roka", "Payoff glimpse: Ankit calmly returning cash envelope to Sharma ji in sunlit office, golden Krishna smiling behind; cut to tempted Ankit",
       [("लालच में फंसने से पहले,", "LAALACH MEIN PHANSNE SE PEHLE,"), ("कृष्ण ने अंकित को", "KRISHNA NE ANKIT KO"), ("कैसे रोका।", "KAISE ROKA.")], "build"),
    _s("daam", "Evening office desk: extra cash envelope glows red-gold, Ankit's hand reaches toward it; close-up of Ankit's conflicted eyes",
       [("दफ्तर में गलत पैसे का,", "DAFTAR MEIN GALAT PAISE KA,"), ("मौका देख अंकित का", "MAUKA DEKH ANKIT KA"), ("मन डोल गया।", "MAN DOL GAYA.")], "low"),
    _s("pankh", "Night room: mor-pankh floats down from home altar onto Ankit's desk beside the Gita; close-up of Ankit's awakening eyes",
       [("घर आकर देखा तो,", "GHAR AAKAR DEKHA TO,"), ("गीता से मोरपंख गिरकर", "GEETA SE MORPANKH GIRKAR"), ("चमक उठा।", "CHAMAK UTHA.")], "awe"),
    _s("wapas", "Morning office: Ankit hands the envelope back to Sharma ji with firm smile, golden Krishna behind; close-up of Sharma ji's respect",
       [("अंकित ने सुबह वह पैसा,", "ANKIT NE SUBAH WAH PAISA,"), ("बिना सोचे वापस", "BINA SOCHE WAAPAS"), ("लौटा दिया।", "LAUTA DIYA.")], "punch"),
    _s("shanti", "Morning office window: warm sunlight washes over Ankit, peaceful smile; close-up calm joy",
       [("मेहनत की रोटी खाकर,", "MEHNAT KI ROTI KHAAKAR,"), ("उसके मन को सच्ची", "USKE MAN KO SACHCHI"), ("शांति मिली।", "SHAANTI MILI.")], "awe"),
    _s("kal", "Golden Shri Krishna blesses with bansuri & soft aura; close-up calm smile; cross-fade loop to Frame 0",
       [("कल का गीता नियम,", "KAL KA GEETA NIYAM,"), ("भगवान पर भरोसा रखने का फल।", "BHAGWAN PAR BHAROSA RAKHNE KA PHAL.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "LAALACH": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"),
    "PAISE": GOLD_A, "MORPANKH": hexc("#69F0AE"), "WAAPAS": hexc("#69F0AE"),
    "SHAANTI": hexc("#69F0AE"), "BHAROSA": GOLD_A, "PHAL": hexc("#69F0AE"),
})

FY = FEET + 10


def camera(ctx, z, fx=540, fy=700, sx=540, sy=700):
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


def _sparks(ctx, t, n, col, y0=1260, y1=220, seed=21, a=0.72):
    for i in range(n):
        q = (t * (0.18 + 0.18 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        x = rnd(i, seed + 2) * W + 22 * math.sin(t * 2 + i)
        circle(ctx, x, lerp(y0, y1, q), 2.2 + 3.5 * rnd(i, seed + 3), col, a * math.sin(math.pi * q))


# =============================================================================
# Cast: Ankit (modern youth), Sharma ji (senior manager)
# =============================================================================
ANKIT_SKIN = (hexc("#F0BE96"), hexc("#C8865A"), hexc("#703E22"))
ANKIT_ROBE = (hexc("#82B2E8"), hexc("#36649E"), hexc("#162E4E"))
SHARMA_SKIN = (hexc("#E8B488"), hexc("#BC784E"), hexc("#66381C"))
SHARMA_ROBE = (hexc("#B8C2CE"), hexc("#5E6A78"), hexc("#262E38"))


def head_ankit_n21(ctx, t):
    """Ankit: neat modern hair, subtle sandal tilak."""
    hi, lo = hexc("#2E2420"), hexc("#0A0808")
    form(ctx, [(-46, -4), (-52, -40), (-38, -74), (-6, -86), (30, -80), (50, -50), (46, -6),
               (38, -30), (18, -42), (0, -38), (-20, -44), (-38, -30)], hi, lo,
         (-40, -86), (40, -20), k=0.16, w=1.0)
    line(ctx, [(0, -40), (0, -24)], hexc("#F4E2B8"), 3.2)


def head_sharma(ctx, t):
    """Senior office manager: grey-streaked parted hair, thin spectacles."""
    hi, lo = hexc("#989EA8"), hexc("#363A42")
    form(ctx, [(-47, -6), (-51, -38), (-38, -70), (-8, -82), (28, -78), (49, -48), (47, -6),
               (38, -28), (18, -40), (0, -36), (-18, -42), (-38, -28)], hi, lo,
         (-40, -82), (40, -20), k=0.15, w=1.0)
    # rectangular glasses
    for gx in (-18, 18):
        ctx.rectangle(gx - 12, -16, 24, 14)
        stroke(ctx, hexc("#282C34"), 2.4, 0.9)
    line(ctx, [(-6, -10), (6, -10)], hexc("#282C34"), 2.0)


p.CAST.update({"sharma_n21": (SHARMA_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({
    "sharma_n21": head_sharma,
})


def ankit_hero(ctx, x, y, s, t, mood="calm", joints=None, flip=False, pose="stand"):
    aj = None
    if joints is not None and len(joints) == 4:
        aj = (joints[2], joints[3])
    p.ankit(ctx, x, y, s, t, pose=pose, mood=mood, joints=aj, flip=flip)


def sharma_hero(ctx, x, y, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False):
    """Modern senior office manager: charcoal-navy blazer, crisp white collar + tie, dark trousers, dress shoes."""
    skin = SHARMA_SKIN
    suit_hi, suit_mid, suit_lo = hexc("#4A5668"), hexc("#2A3444"), hexc("#121822")
    pant_hi, pant_lo = hexc("#2E3440"), hexc("#0E1218")
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    # Dark formal trousers + leather dress shoes
    for sx in (-34, 34):
        form(ctx, [(sx - 24, -448), (sx + 24, -448), (sx + 21, -46), (sx - 21, -46)],
             pant_hi, pant_lo, (sx - 22, -448), (sx + 22, -46), k=0.06, w=1.4)
        form(ctx, [(sx - 22, -50), (sx + 24, -50), (sx + 30, -8), (sx + 26, 4), (sx - 24, 4), (sx - 26, -10)],
             hexc("#382820"), hexc("#0E0A08"), (sx - 24, -50), (sx + 28, 4), k=0.14, w=1.4)
    # Belt
    form(ctx, [(-58, -462), (58, -462), (60, -440), (-60, -440)], hexc("#2C2018"), hexc("#0C0806"), (0, -462), (0, -440), k=0.05, w=1.2)
    form(ctx, [(-12, -460), (12, -460), (12, -442), (-12, -442)], GOLD_L, GOLD_D, (-12, -460), (12, -442), w=0.8)
    # Formal blazer torso + white shirt V + burgundy tie
    form(ctx, [(-84, -692), (84, -692), (74, -456), (-74, -456)], suit_hi, suit_lo,
         (-76, -692), (78, -456), k=0.09, w=1.6,
         blobs=[(-26, -630, 40, 88, mix(suit_hi, (1, 1, 1), 0.16), 0.32)])
    form(ctx, [(-24, -692), (24, -692), (0, -565)], hexc("#FFFFFF"), hexc("#D8E0EA"), (-24, -692), (24, -565), w=1.0)
    form(ctx, [(-7, -680), (7, -680), (9, -585), (0, -572), (-9, -585)], hexc("#B83238"), hexc("#5E1216"), (-9, -680), (9, -572), w=0.8)
    # Arms: blazer sleeves + shaded hands
    if joints is not None and len(joints) == 4:
        el_l, wr_l, el_r, wr_r = joints
    else:
        el_l, wr_l = (-108, -552), (-100, -432)
        el_r, wr_r = (108, -552), (100, -432)
    k_l, k_r = kinds[0] if kinds else "relaxed", kinds[1] if kinds else "relaxed"
    for (sh, el, wr, side, kd) in (((-78, -668), el_l, wr_l, -1, k_l), ((78, -668), el_r, wr_r, 1, k_r)):
        m.tube(ctx, [sh, el, wr], [23, 18, 13], (suit_hi, suit_mid, suit_lo), layers=10, edge=1.4)
        ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
        if kd:
            m.hand(ctx, wr[0], wr[1], ang, skin, kd, 0.96, side)
    # Neck & head
    form(ctx, [(-21, -746), (21, -746), (23, -688), (-23, -688)], skin[0], skin[2], (-18, -740), (20, -692), k=0.08, w=1.0)
    ctx.save()
    ctx.translate(0, -800)
    p.face(ctx, t, "sharma_n21", mood=mood)
    ctx.restore()
    ctx.restore()


# =============================================================================
# Props: Cash Envelope, Home Altar + Gita
# =============================================================================
def _envelope(ctx, x, y, s=1.0, glow_col=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow_col:
        glow(ctx, 0, 0, 75, glow_col, 0.35)
    form(ctx, [(-46, -24), (46, -24), (46, 24), (-46, 24)], hexc("#F6E4B4"), hexc("#B89858"), (-46, -24), (46, 24), w=1.4)
    line(ctx, [(-46, -24), (0, 6), (46, -24)], hexc("#987838"), 1.6)
    ctx.restore()


def _room_altar(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-96, 0), (96, 0), (90, 20), (-90, 20)], hexc("#6E4220"), hexc("#301808"), (-96, 0), (96, 20), w=1.0)
    form(ctx, [(-54, -126), (54, -126), (54, 0), (-54, 0)], hexc("#261640"), hexc("#100820"), (-54, -126), (54, 0), w=1.2)
    circle(ctx, 0, -68, 34, GOLD_L, 0.25)
    circle(ctx, 0, -88, 13, GOLD_L, 0.92)
    form(ctx, [(-14, -72), (14, -72), (18, -12), (-18, -12)], GOLD_L, GOLD_D, (-18, -72), (18, -12), w=0.8)
    mor_pankh(ctx, 3, -104, 0.20, 0.2)
    fl = 0.85 + 0.15 * math.sin(t * 9.0)
    glow(ctx, 0, -14, 38 * fl, GOLD_L, 0.35)
    form(ctx, [(0, -24 * fl), (7, -8), (0, -2), (-7, -8)], hexc("#FFF6B0"), hexc("#FF8820"), (-7, -24), (7, -2), w=0.6)
    ctx.restore()


# =============================================================================
# 3 Full-Bleed Painted Worlds
# =============================================================================
def _office_dusk(ctx):
    vgrad(ctx, [(0.0, "#141A2C"), (0.45, "#26324E"), (0.78, "#3C4662"), (1.0, "#181E2E")])
    # window overlooking dusk city
    form(ctx, [(120, 220), (960, 220), (960, 740), (120, 740)], hexc("#4A5C84"), hexc("#1C2438"), (120, 220), (960, 740), w=2.0)
    for bx, bw, bh in ((160, 120, 240), (310, 140, 310), (490, 110, 220), (650, 150, 290), (830, 100, 200)):
        form(ctx, [(bx, 740 - bh), (bx + bw, 740 - bh), (bx + bw, 740), (bx, 740)],
             hexc("#1E2842"), hexc("#0E1424"), (bx, 740 - bh), (bx + bw, 740), w=0.6)
    # floor y=1040..H
    form(ctx, [(-120, 1040), (W + 120, 1040), (W + 120, H + 120), (-120, H + 120)],
         hexc("#3A4052"), hexc("#121620"), (-120, 1040), (W + 120, H + 120), w=1.0)
    # office desk
    form(ctx, [(260, 920), (820, 920), (850, 1090), (230, 1090)],
         hexc("#7A5234"), hexc("#3A2212"), (230, 920), (850, 1090), w=1.4)


def _ankit_room(ctx):
    vgrad(ctx, [(0.0, "#0E1022"), (0.45, "#1E223C"), (0.80, "#2E2C46"), (1.0, "#10101C")])
    # window moonlight
    form(ctx, [(680, 260), (940, 260), (940, 620), (680, 620)], hexc("#2E4474"), hexc("#121A32"), (680, 260), (940, 620), w=2.0)
    circle(ctx, 840, 360, 36, hexc("#E8F2FF"), 0.85)
    # floor y=1040..H
    form(ctx, [(-120, 1040), (W + 120, 1040), (W + 120, H + 120), (-120, H + 120)],
         hexc("#42362C"), hexc("#14100C"), (-120, 1040), (W + 120, H + 120), w=1.0)
    # study table
    form(ctx, [(160, 920), (660, 920), (680, 1080), (140, 1080)],
         hexc("#684228"), hexc("#2E1A0E"), (140, 920), (680, 1080), w=1.2)
    # Gita book on table
    form(ctx, [(340, 895), (490, 895), (505, 920), (325, 920)],
         hexc("#E85838"), hexc("#882214"), (325, 895), (505, 920), w=1.0)


def _office_morning(ctx):
    vgrad(ctx, [(0.0, "#2E467A"), (0.35, "#6E8EC4"), (0.70, "#F0C88C"), (1.0, "#2A2E3A")])
    form(ctx, [(120, 220), (960, 220), (960, 740), (120, 740)], hexc("#FFE4A8"), hexc("#7EA2D6"), (120, 220), (960, 740), w=2.0)
    form(ctx, [(-120, 1040), (W + 120, 1040), (W + 120, H + 120), (-120, H + 120)],
         hexc("#4E5668"), hexc("#181C26"), (-120, 1040), (W + 120, H + 120), w=1.0)


def office_dusk_bg(ctx):
    stamp(ctx, cached("n21_office_dusk", _office_dusk))


def ankit_room_bg(ctx):
    stamp(ctx, cached("n21_ankit_room", _ankit_room))


def office_morn_bg(ctx):
    stamp(ctx, cached("n21_office_morn", _office_morning))


# =============================================================================
# Payoff Picture (Frame 0 & Loop target)
# =============================================================================
ARMS_REACH_R = ((-98, -560), (-78, -450), (110, -610), (165, -560))
ARMS_REACH_L = ((-110, -610), (-165, -560), (98, -560), (78, -450))
ARMS_SHOCK = ((-120, -590), (-145, -500), (120, -590), (145, -500))
ARMS_RELAX = ((-96, -560), (-82, -450), (96, -560), (82, -450))


def payoff_picture(ctx, t=0.0):
    office_morn_bg(ctx)
    rays(ctx, 540, 420, t, 0.48)
    m.krishna(ctx, 540, FY - 20, 0.68, t, pose="bless", look=0.0, a=0.72, halo=0.85)
    _contact_shadow(ctx, 350, FEET + 8, rx=95)
    _contact_shadow(ctx, 730, FEET + 8, rx=95)
    ankit_hero(ctx, 350, FY, 0.66, t, mood="smile", pose="stand")
    sharma_hero(ctx, 730, FY, 0.66, t, mood="hope", joints=ARMS_REACH_L, kinds=("open", "relaxed"), flip=True)
    _envelope(ctx, 540, FY - 300, 0.85, GOLD_L)
    _sparks(ctx, t, 14, GOLD_L)
    _film_grain(ctx, t)


# =============================================================================
# 6 Scenes (2 shots each)
# =============================================================================
class Roka(Cued):
    def beats(self, d):
        return {"c": self.cue("KRISHNA", d * 0.45)}

    def events(self, d):
        return [(0.1, "shimmer")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 700)
            payoff_picture(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.02, 1.08, u), 540, 680)
            office_dusk_bg(ctx)
            _contact_shadow(ctx, 540, FEET + 8, rx=100)
            ankit_hero(ctx, 540, FY, 0.68, t, mood="shock", pose="stand")
            _envelope(ctx, 540, 895, 1.0, hexc("#FF5252"))
            _film_grain(ctx, t)
            ctx.restore()
        hook_text(ctx, t, "GALAT PAISE KA MAUKA", "LAALACH SE KAISE BACHEIN?", y=250)


class Daam(Cued):
    def beats(self, d):
        return {"c": self.cue("DOL", d * 0.52)}

    def events(self, d):
        return [(self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 700)
            office_dusk_bg(ctx)
            _contact_shadow(ctx, 420, FEET + 8, rx=95)
            ankit_hero(ctx, 420, FY, 0.68, t, mood="sad", pose="stand")
            _envelope(ctx, 640, 895, 1.05, hexc("#FF6A5A"))
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 560)
            office_dusk_bg(ctx)
            ankit_hero(ctx, 540, 560 + 800 * 2.2, 2.2, t, mood="sad", pose="stand")
            _film_grain(ctx, t)
            ctx.restore()
        if t < 0.7:
            hook_text(ctx, t + 2.3, "GALAT PAISE KA MAUKA", "LAALACH SE KAISE BACHEIN?", y=250)


class Pankh(Cued):
    def beats(self, d):
        return {"c": self.cue("CHAMAK", d * 0.55)}

    def events(self, d):
        return [(0.2, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 700)
            ankit_room_bg(ctx)
            _room_altar(ctx, 250, 540, 0.95, t)
            _contact_shadow(ctx, 680, FEET + 8, rx=95)
            ankit_hero(ctx, 680, FY, 0.66, t, mood="hope", pose="stand", flip=True)
            my = lerp(490, 860, ease_in_out(u))
            mor_pankh(ctx, 415 + 22 * math.sin(u * 6), my, 0.55, 0.3 * math.sin(u * 4))
            glow(ctx, 415, my, 90, GOLD_L, 0.42 * u)
            _sparks(ctx, t, 14, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 560)
            ankit_room_bg(ctx)
            ankit_hero(ctx, 540, 560 + 800 * 2.2, 2.2, t, mood="bhav", pose="pray")
            _sparks(ctx, t, 12, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()


class Wapas(Cued):
    def beats(self, d):
        return {"c": self.cue("LAUTA", d * 0.52)}

    def events(self, d):
        return [(0.1, "shimmer"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 700)
            payoff_picture(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 560)
            office_morn_bg(ctx)
            sharma_hero(ctx, 540, 560 + 800 * 2.15, 2.15, t, mood="smile",
                        joints=ARMS_REACH_L, kinds=("open", "relaxed"), flip=True)
            _sparks(ctx, t, 12, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()


class Shanti(Cued):
    def beats(self, d):
        return {"c": self.cue("SHAANTI", d * 0.50)}

    def events(self, d):
        return [(0.15, "ghanti")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 700)
            office_morn_bg(ctx)
            rays(ctx, 540, 420, t, 0.48)
            _contact_shadow(ctx, 540, FEET + 8, rx=95)
            ankit_hero(ctx, 540, FY, 0.70, t, mood="joy", pose="pray")
            _sparks(ctx, t, 14, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 560)
            office_morn_bg(ctx)
            ankit_hero(ctx, 540, 560 + 800 * 2.2, 2.2, t, mood="joy", pose="pray")
            _sparks(ctx, t, 14, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()


class Kal(Cued):
    def beats(self, d):
        return {"c": self.cue("BHAROSA", d * 0.45)}

    def events(self, d):
        return [(0.15, "shimmer")]

    def draw(self, ctx, t, d):
        t_cut = self.beats(d)["c"]
        if t < t_cut:
            u = clamp(t / max(0.01, t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 560)
            office_morn_bg(ctx)
            rays(ctx, 540, 480, t, 0.50)
            m.krishna(ctx, 540, 560 + 800 * 2.05, 2.05, t, pose="bless",
                      look=0.0, halo=0.95)
            _sparks(ctx, t, 16, GOLD_L)
            _film_grain(ctx, t)
            ctx.restore()
        else:
            u = clamp((t - t_cut) / max(0.01, d - t_cut), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 700)
            payoff_picture(ctx, t)
            ctx.restore()
        if t > d - 0.35:
            a = clamp((t - (d - 0.35)) / 0.35, 0.0, 1.0)
            ctx.push_group()
            payoff_picture(ctx, 0.0)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)


SCENE_CLASSES = {
    "roka": Roka,
    "daam": Daam,
    "pankh": Pankh,
    "wapas": Wapas,
    "shanti": Shanti,
    "kal": Kal,
}

UPLOAD = {
    "titles": [
        "Laalach Mein Phansne Se Pehle Krishna Ne Ankit Ko Kaise Roka? | Geeta Niyam 21 #shorts",
        "Laalach Se Kaise Bachein? Shri Krishna Ka Jawab | Geeta Niyam 21 #shorts",
        "Galat Paise Ka Mauka Aaya... Phir Ankit Ne Kya Kiya? | Geeta Niyam 21 #shorts",
    ],
    "thumb_text": "LAALACH SE KAISE BACHEIN?",
    "queries": ["geeta niyam lalach se kaise bache", "krishna greed geeta", "ankit geeta series"],
    "description": (
        "28 Din, 28 Geeta Niyam — Day 21: Laalach se kaise bachein.\n\n"
        "Daftar mein galat paise ka mauka dekh Ankit ka man dol gaya. Par ghar aakar jab Geeta se mor-pankh gira, "
        "to subah usne woh paisa bina soche waapas lauta diya. Kal ka Geeta Niyam: Bhagwan par bharosa rakhne ka phal!\n\n"
        "Srot: Shrimad Bhagavad Gita 16.21 (kama, krodha, lobha), 3.8. Ankit aur Sharma ji kalpanik kirdar hain."
    ),
    "tags": [
        "geeta niyam 21", "lalach se kaise bache", "bhagavad gita", "ankit geeta series",
        "shri krishna", "divya rahasya", "sanatan dharma", "motivational shorts",
    ],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#JaiShriKrishna"],
    "pinned_comment": "Agar kisi ke saamne galat tarike se paise kamane ka mauka aaye to kya karna chahiye — ek baar le lena chahiye ya turant mana kar dena chahiye? Apni raay likho!",
}


def thumbnail(ctx):
    """Exact series thumbnail style matching Day 20: bright payoff frame + top hook_text + GOLD_A day tag."""
    payoff_picture(ctx, 0.4)
    hook_text(ctx, 0.0, "GALAT PAISE KA MAUKA", "LAALACH SE KAISE BACHEIN?", y=196)
    text(ctx, "GEETA NIYAM - DAY 21", 540, 1690, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)

if __name__ == "__main__":
    run(sys.argv[1:])
