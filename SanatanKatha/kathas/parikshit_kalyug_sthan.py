"""Raja Parikshit Ne Kalyug Ko Kahan Rehne Ki Jagah Di? (~25s, 6 scenes, debate + loop).

  1. hook    - Royal court at night: Parikshit's golden crown leaks dark smoke, Kali's grinning shadow above it,
               Shri Krishna's golden form in the sky (He saved Parikshit in the womb)
  2. bail    - Saraswati riverbank: Kali raises his club over a white bull standing on one leg,
               Parikshit rushes in with his sword up
  3. sharan  - Kali falls at Parikshit's feet; the sword lowers; four dark orbs rise behind Kali
  4. sthan   - The four places appear as icons around Kali (dice, liquor pot, dagger, cracked heart),
               then a pile of gold glows and Kali reaches for it
  5. mukut   - Close on Parikshit: dark smoke slides into his golden crown, his eyes flash red (payoff)
  6. loop    - Parikshit thoughtful at left, Kali's shadow at right, Krishna above; cross-fade into the hook
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back  # noqa: F401
import core.devta as dv
from core.devta import ell, gem, group, ink, smooth  # noqa: F401

from longform.mahabharat_3_shrap import FIRE_R, _adult_head, _anat_arm, _anat_leg, _grad_poly, _poly_ink
from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF, dawn_wash
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain, _rim_edge
from kathas.geeta_niyam_11_faisla import golden_krishna


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


TOPIC = "RAJA PARIKSHIT NE KALYUG KO KAHAN REHNE KI JAGAH DI"
OUTPUTS = {"edge": "parikshit_kalyug_sthan_short.mp4", "files": "parikshit_kalyug_sthan_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 98
MUSIC_VOLUME = 0.12
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Shrimad Bhagavatam 1.17 (Parikshit finds Kali beating the bull Dharma standing on one leg; Kali surrenders "
    "and is given dyuta, pana, striyah, suna - gambling, intoxication, illicit union, slaughter - and then gold).",
    "Shrimad Bhagavatam 1.8-1.12 (Shri Krishna protects Parikshit in Uttara's womb from Ashwatthama's Brahmastra).",
    "Kali entering Parikshit's golden crown (leading to the dead snake on Rishi Shamika) is a popular katha/folk "
    "tradition, not a verse of the Bhagavatam - the narration says 'kehte hain'.",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Royal court: Parikshit's golden crown leaks dark smoke, Kali's grinning shadow, Krishna in the sky",
        "vo": [
            ("build", [("कृष्ण के बचाए राजा परीक्षित ने ही,", "KRISHNA KE BACHAYE RAJA PARIKSHIT NE HI,"),
                       ("कलियुग को रहने की जगह दी थी।", "KALYUG KO REHNE KI JAGAH DI THI.")], 0.04),
        ],
    },
    {
        "key": "bail",
        "text": "",
        "visual": "Riverbank: Kali raises his club over a white bull on one leg; Parikshit rushes in with his sword up",
        "vo": [
            ("fast", [("धर्म के बैल को पिटते देखा,", "DHARM KE BAIL KO PITTE DEKHA,"),
                      ("तो राजा ने तलवार उठा ली।", "TO RAJA NE TALWAR UTHA LI.")], 0.04),
        ],
    },
    {
        "key": "sharan",
        "text": "",
        "visual": "Kali falls at Parikshit's feet; the sword lowers; four dark orbs rise",
        "vo": [
            ("low", [("वो पैरों में गिरा,", "WO PAIRON MEIN GIRA,"),
                     ("तो राजा ने चार जगह दे दीं।", "TO RAJA NE CHAAR JAGAH DE DEEN.")], 0.04),
        ],
    },
    {
        "key": "sthan",
        "text": "",
        "visual": "Four icons around Kali (dice, liquor pot, dagger, cracked heart), then a glowing pile of gold",
        "vo": [
            ("tell", [("जुआ, नशा, हिंसा, पराई स्त्री,", "JUA, NASHA, HINSA, PARAYI STRI,"),
                      ("फिर सोना भी मांग लिया।", "PHIR SONA BHI MAANG LIYA.")], 0.04),
        ],
    },
    {
        "key": "mukut",
        "text": "",
        "visual": "Close on Parikshit: dark smoke slides into his golden crown, his eyes flash red",
        "vo": [
            ("punch", [("कहते हैं, उसी सोने के मुकुट से", "KEHTE HAIN, USI SONE KE MUKUT SE"),
                       ("वो राजा की बुद्धि पर चढ़ गया।", "WO RAJA KI BUDDHI PAR CHADH GAYA.")], 0.04),
        ],
    },
    {
        "key": "loop",
        "text": "",
        "visual": "Parikshit thoughtful, Kali's shadow, Krishna above; seamless loop into the hook",
        "vo": [
            ("ask", [("अब बताओ, राजा सही थे या गलत,", "AB BATAO, RAJA SAHI THE YA GALAT,"),
                     ("क्योंकि", "KYONKI")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "PARIKSHIT": GOLD_A, "KALYUG": hexc("#FF5252"), "JAGAH": GOLD_A,
    "DHARM": hexc("#69F0AE"), "BAIL": hexc("#FFFFFF"), "TALWAR": hexc("#CFD8DC"), "PAIRON": GOLD_A,
    "CHAAR": SAFF, "JUA": hexc("#FF8A80"), "NASHA": hexc("#FF8A80"), "HINSA": hexc("#FF5252"),
    "STRI": hexc("#FF8A80"), "SONA": GOLD_A, "MUKUT": GOLD_A, "BUDDHI": hexc("#FF5252"),
    "SAHI": hexc("#69F0AE"), "GALAT": hexc("#FF8A80"),
})

KALI_SKIN = hexc("#8C6A60")   # ashen grey-brown (r > 0.5 keeps the brown shading, never Krishna blue)
KALI_SMOKE = hexc("#2A1830")


# =============================================================================
# Characters
# =============================================================================
def _sword(ctx, x, y, ang, L=230):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    _grad_poly(ctx, [(0, -9), (L - 30, -7), (L, 0), (L - 30, 7), (0, 9)], hexc("#ECEFF1"), hexc("#90A4AE"),
               0, -9, 0, 9, k=0.02)
    line(ctx, [(0, -30), (0, 30)], GOLD, 10)
    line(ctx, [(-46, 0), (0, 0)], hexc("#5D4037"), 12)
    circle(ctx, -50, 0, 9, GOLD)
    ctx.restore()


def _crown(ctx, glow_a=0.0, smoke=0.0, t=0.0):
    """Tall golden Kuru crown in head space; smoke 0..1 = Kali's dark smoke inside it."""
    if glow_a > 0:
        glow(ctx, 0, -910, 120, GOLD_A, 0.5 * glow_a)
    _grad_poly(ctx, [(-48, -858), (-44, -918), (-24, -944), (-12, -984), (0, -1004), (12, -984), (24, -944),
                     (44, -918), (48, -858)], GOLD_HI, GOLD, 0, -1004, 0, -858, k=0.05)
    rrect(ctx, -50, -872, 100, 16, 5)
    ink(ctx, GOLD_HI, 2)
    gem(ctx, 0, -930, 9, hexc("#1E88E5"))
    for side in (-1, 1):
        gem(ctx, side * 26, -900, 5, FIRE_R)
    if smoke > 0:
        for i in range(5):
            k = (t * 0.9 + i * 0.2) % 1.0
            sx = 60 * math.sin(i * 1.7 + t * 2) * (1 - k)
            sy = -900 - 160 * (1 - k)
            glow(ctx, sx, sy, 50 * (1 - k * 0.5), KALI_SMOKE, 0.75 * smoke)
        glow(ctx, 0, -920, 70, hexc("#6A1B9A"), 0.45 * smoke)


def parikshit(ctx, x, y, s, t, pose="stand", flip=False, a=1.0, crown_smoke=0.0, red_eyes=0.0, crown_glow=0.0):
    """7-head Raja Parikshit: white-and-blue royal silk, gold armour, tall Kuru crown, sword.
    Poses: stand (sword at the hip), sword_up (raised to strike), sword_down (lowered, open palm), think."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin = hexc("#D69C70")
        # Royal cape
        _grad_poly(ctx, [(-90, -700), (90, -700), (120, -120), (-120, -120)], hexc("#1A3A8A"), hexc("#0E2050"),
                   0, -700, 0, -120, k=0.1)
        lunge = 14 if pose == "sword_up" else 0
        for sx in (-34, 34):
            _anat_leg(ctx, sx, -430, sx + (lunge if sx > 0 else -lunge) + (4 if sx > 0 else -4), -230,
                      sx + (lunge * 2 if sx > 0 else -lunge * 2) + (6 if sx > 0 else -6), -14, skin)
        _grad_poly(ctx, [(-64, -450), (64, -450), (74, -200), (-74, -200)], hexc("#F5F2EA"), hexc("#CFC8B6"),
                   0, -450, 0, -200, k=0.1)
        line(ctx, [(-66, -446), (66, -446)], GOLD, 10)
        _grad_poly(ctx, [(-90, -700), (-38, -726), (38, -726), (90, -700), (62, -450), (-62, -450)],
                   hexc("#E9C46A"), hexc("#B8860B"), -50, -720, 60, -450, k=0.1)
        ctx.arc(0, -716, 54, 0.25, math.pi - 0.25)
        rgba(ctx, GOLD_HI)
        ctx.set_line_width(7)
        ctx.stroke()
        gem(ctx, 0, -650, 9, hexc("#1E88E5"))
        Ls, Rs = (-90, -688), (90, -688)
        if pose == "sword_up":
            _anat_arm(ctx, *Ls, -130, -600, -100, -520, skin)
            _anat_arm(ctx, *Rs, 140, -790, 110, -900, skin)
            _sword(ctx, 110, -900, -1.05, L=250)
        elif pose == "sword_down":
            _anat_arm(ctx, *Ls, -140, -610, -190, -600, skin)
            _anat_arm(ctx, *Rs, 120, -560, 110, -450, skin)
            _sword(ctx, 110, -450, 1.25, L=230)
        elif pose == "think":
            _anat_arm(ctx, *Ls, -118, -565, -102, -455, skin)
            _anat_arm(ctx, *Rs, 110, -620, 30, -770, skin)
            _sword(ctx, -102, -455, 1.45, L=220)
        else:
            _anat_arm(ctx, *Ls, -118, -565, -102, -455, skin)
            _anat_arm(ctx, *Rs, 118, -565, 104, -455, skin)
            _sword(ctx, 104, -455, 1.40, L=220)
        _adult_head(ctx, t, skin, hexc("#1B1412"), mood="angry" if pose == "sword_up" or red_eyes > 0.5 else "calm",
                    tilak=True)
        if red_eyes > 0:
            for side in (-1, 1):
                glow(ctx, side * 18, -808, 22, hexc("#FF1744"), 0.8 * red_eyes)
                circle(ctx, side * 18, -808, 5, hexc("#FF1744"), red_eyes)
        _crown(ctx, glow_a=crown_glow, smoke=crown_smoke, t=t)
        ctx.restore()

    group(ctx, a, draw)


def kali(ctx, x, y, s, t, pose="beat", flip=False, a=1.0, swing=0.0):
    """Kali Purusha: dark ash skin, wild hair, black-and-maroon robes worn like a king, crude dark crown, club.
    Poses: beat (club raised, swing 0..1 brings it down), kneel (on his knees, hands folded), grab (hand out)."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        skin = KALI_SKIN
        glow(ctx, 0, -500, 260, KALI_SMOKE, 0.55)
        if pose == "kneel":
            ctx.translate(0, 230)
            for sx in (-34, 34):
                _anat_leg(ctx, sx, -430, sx + (60 if sx > 0 else -10), -240, sx - 120, -230, skin)
        else:
            for sx in (-36, 36):
                _anat_leg(ctx, sx, -430, sx + (8 if sx > 0 else -8), -230, sx + (14 if sx > 0 else -14), -14, skin)
        _grad_poly(ctx, [(-70, -450), (70, -450), (84, -180 if pose != "kneel" else -260), (-84, -180 if pose != "kneel" else -260)],
                   hexc("#3A0E14"), hexc("#1A0508"), 0, -450, 0, -180, k=0.1)
        _grad_poly(ctx, [(-96, -700), (-40, -726), (40, -726), (96, -700), (66, -450), (-66, -450)],
                   hexc("#262028"), hexc("#0E0A10"), -50, -720, 60, -450, k=0.1)
        line(ctx, [(-70, -712), (60, -456)], hexc("#7A1020"), 14)
        Ls, Rs = (-96, -688), (96, -688)
        if pose == "beat":
            k = ease_in_out(clamp(swing))
            hx, hy = lerp(130, 200, k), lerp(-900, -560, k)
            _anat_arm(ctx, *Ls, -130, -600, -110, -520, skin)
            _anat_arm(ctx, *Rs, lerp(150, 190, k), lerp(-800, -650, k), hx, hy, skin)
            ctx.save()
            ctx.translate(hx, hy)
            ctx.rotate(lerp(-0.4, 1.1, k))
            line(ctx, [(0, 0), (0, -170)], hexc("#3E2A1E"), 20)
            ell(ctx, 0, -215, 44, 62)
            rgba(ctx, hexc("#2B1C14"))
            ctx.fill()
            for k in range(6):
                ang = k * math.pi / 3
                circle(ctx, 40 * math.cos(ang), -215 + 56 * math.sin(ang), 9, hexc("#4E342E"))
            ctx.restore()
        elif pose == "kneel":
            _anat_arm(ctx, *Ls, -100, -580, -14, -645, skin)
            _anat_arm(ctx, *Rs, 100, -580, 14, -645, skin)
        elif pose == "grab":
            _anat_arm(ctx, *Ls, -120, -565, -104, -455, skin)
            _anat_arm(ctx, *Rs, 160, -650, 240, -600, skin)
        else:
            _anat_arm(ctx, *Ls, -120, -565, -104, -455, skin)
            _anat_arm(ctx, *Rs, 120, -565, 104, -455, skin)
        _adult_head(ctx, t, skin, hexc("#0A080C"), mood="angry")
        # Wild hair spikes + crude dark crown + glowing red eyes
        for k in range(7):
            ang = math.pi + k * math.pi / 6
            line(ctx, [(40 * math.cos(ang), -850 + 30 * math.sin(ang)),
                       (78 * math.cos(ang), -860 + 64 * math.sin(ang))], hexc("#0A080C"), 10)
        _poly_ink(ctx, [(-44, -862), (-40, -912), (-20, -884), (0, -924), (20, -884), (40, -912), (44, -862)],
                  hexc("#3A3238"), w=2)
        for side in (-1, 1):
            glow(ctx, side * 18, -808, 16, hexc("#FF1744"), 0.7)
            circle(ctx, side * 18, -808, 4, hexc("#FF5252"))
        ctx.restore()

    group(ctx, a, draw)


def dharma_bull(ctx, x, y, s, t, hit=0.0, a=1.0):
    """White bull Dharma balancing on ONE leg (Bhagavatam 1.17), trembling; hit 0..1 makes him flinch."""
    def draw():
        ctx.save()
        ctx.translate(x + 8 * hit * math.sin(t * 40), y)
        ctx.scale(s, s)
        glow(ctx, 0, -260, 220, hexc("#FFFFFF"), 0.25)
        # The one standing leg
        _grad_poly(ctx, [(-120, -200), (-92, -200), (-96, 0), (-124, 0)], hexc("#F2F2F2"), hexc("#BDBDBD"),
                   0, -200, 0, 0, k=0.05)
        ell(ctx, -110, 4, 20, 8)
        rgba(ctx, hexc("#4E342E"))
        ctx.fill()
        # Other three legs folded up under the body
        for lx in (-40, 60, 110):
            _grad_poly(ctx, [(lx - 14, -200), (lx + 14, -200), (lx + 40, -150), (lx + 20, -138)],
                       hexc("#E0E0E0"), hexc("#9E9E9E"), 0, -200, 0, -140, k=0.1)
        # Body
        smooth(ctx, [(-170, -330), (-60, -380), (100, -370), (180, -320), (170, -210), (60, -190), (-120, -195),
                     (-180, -240)], k=0.22)
        rgba(ctx, hexc("#FAFAFA"))
        ctx.fill_preserve()
        ink(ctx, hexc("#BDBDBD"), 2)
        # Hump
        ell(ctx, -100, -380, 46, 34)
        rgba(ctx, hexc("#F5F5F5"))
        ctx.fill()
        # Head with horns
        smooth(ctx, [(-170, -340), (-250, -330), (-290, -280), (-270, -250), (-210, -260), (-170, -290)], k=0.2)
        rgba(ctx, hexc("#F5F5F5"))
        ctx.fill_preserve()
        ink(ctx, hexc("#BDBDBD"), 2)
        for side in (-1, 1):
            line(ctx, [(-230, -336), (-230 + side * 26, -390)], hexc("#D7CCC8"), 8)
        circle(ctx, -258, -300, 5, hexc("#212121"))
        # Tear
        ell(ctx, -262, -286, 4, 7)
        rgba(ctx, hexc("#9AD0FF"), 0.9)
        ctx.fill()
        # Tail
        ctx.move_to(178, -300)
        ctx.curve_to(230, -280, 220, -200, 236, -160 + 10 * math.sin(t * 4))
        rgba(ctx, hexc("#BDBDBD"))
        ctx.set_line_width(6)
        ctx.stroke()
        # Red cloth on the back (sacred)
        _grad_poly(ctx, [(-40, -372), (60, -370), (70, -300), (-50, -300)], hexc("#C62828"), hexc("#8E0000"),
                   0, -372, 0, -300, k=0.1)
        ctx.restore()

    group(ctx, a, draw)


# =============================================================================
# Backgrounds / props
# =============================================================================
def _court_bg(ctx, t, dark=0.5):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0E0A1A"), (0.5, "#2A1A2E"), (1.0, "#160E14")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for px in (120, 960):
        _grad_poly(ctx, [(px - 46, 360), (px + 46, 360), (px + 46, FEET), (px - 46, FEET)], hexc("#5A4030"),
                   hexc("#2E2018"), px - 46, 0, px + 46, 0, k=0.0)
        rrect(ctx, px - 60, 340, 120, 30, 6)
        rgba(ctx, GOLD, 0.8)
        ctx.fill()
        glow(ctx, px, 640, 90, hexc("#FF9800"), 0.35 + 0.05 * math.sin(t * 6 + px))
        dv.diya(ctx, px, 660, 0.8, t)
    # Throne back
    _grad_poly(ctx, [(380, 1000), (380, 640), (460, 560), (620, 560), (700, 640), (700, 1000)],
               hexc("#8A1A1A"), hexc("#4A0A0A"), 0, 560, 0, 1000, k=0.12)
    ctx.set_source_rgb(*hexc("#2A1C1E"))
    ctx.rectangle(-80, FEET - 30, W + 160, H)
    ctx.fill()
    dawn_wash(ctx, dark, KALI_SMOKE, 0.35)


def _riverbank_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#1B2340"), (0.45, "#5A4870"), (0.7, "#D9824A"), (1.0, "#2A2018")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    glow(ctx, 760, 820, 300, GOLD_A, 0.3)
    circle(ctx, 760, 830, 60, hexc("#FFD180"), 0.9)
    for i, (col, base, amp) in enumerate((("#3A3050", 880, 70), ("#2C2440", 920, 50))):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, H)
        for x in range(-80, W + 100, 40):
            ctx.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.006 + i * 2.3)))
        ctx.line_to(W + 80, H)
        ctx.close_path()
        ctx.fill()
    ctx.set_source_rgb(*hexc("#2A3A66"))
    ctx.rectangle(-80, 930, W + 160, 90)
    ctx.fill()
    for i in range(8):
        line(ctx, [(60 + i * 130 + 20 * math.sin(t * 2 + i), 960 + (i % 3) * 18),
                   (120 + i * 130 + 20 * math.sin(t * 2 + i), 960 + (i % 3) * 18)], hexc("#FFD180"), 3, a=0.5)
    ctx.set_source_rgb(*hexc("#3A2E20"))
    ctx.rectangle(-80, 1020, W + 160, H)
    ctx.fill()
    # Peepal tree silhouette
    rgba(ctx, hexc("#1E1A14"))
    ctx.rectangle(40, 640, 40, 400)
    ctx.fill()
    for k in range(6):
        ell(ctx, 60 + 60 * math.cos(k), 600 + 40 * math.sin(k * 1.3), 110, 70)
        rgba(ctx, hexc("#1F2A1A"))
        ctx.fill()


def _void_bg(ctx, t):
    g = cairo.RadialGradient(540, 760, 40, 540, 760, 1100)
    g.add_color_stop_rgb(0, *hexc("#3A1430"))
    g.add_color_stop_rgb(1, *hexc("#08050C"))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    ctx.set_source_rgb(*hexc("#140C12"))
    ctx.rectangle(-80, FEET - 30, W + 160, H)
    ctx.fill()


def icon_dice(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(0.3)
    rrect(ctx, -50, -50, 100, 100, 18)
    rgba(ctx, hexc("#FAFAFA"))
    ctx.fill()
    for px, py in ((-25, -25), (25, 25), (0, 0), (25, -25), (-25, 25)):
        circle(ctx, px, py, 9, hexc("#C62828"))
    ctx.restore()


def icon_pot(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ell(ctx, 0, 10, 56, 50)
    rgba(ctx, hexc("#6D4C41"))
    ctx.fill()
    rrect(ctx, -24, -60, 48, 34, 8)
    ctx.fill()
    for i in range(3):
        circle(ctx, -10 + i * 12, -78 - i * 10, 7, hexc("#B39DDB"), 0.7)
    ctx.restore()


def icon_dagger(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-0.6)
    _grad_poly(ctx, [(-8, -70), (8, -70), (0, -120)], hexc("#ECEFF1"), hexc("#90A4AE"), 0, -120, 0, -70, k=0.0)
    ctx.rectangle(-8, -70, 16, 70)
    rgba(ctx, hexc("#CFD8DC"))
    ctx.fill()
    line(ctx, [(-30, 0), (30, 0)], GOLD, 10)
    line(ctx, [(0, 0), (0, 50)], hexc("#5D4037"), 14)
    ctx.restore()


def icon_cracked_heart(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(0, 50)
    ctx.curve_to(-90, -10, -50, -80, 0, -40)
    ctx.curve_to(50, -80, 90, -10, 0, 50)
    rgba(ctx, hexc("#E53935"))
    ctx.fill()
    line(ctx, [(0, -40), (-12, -10), (10, 10), (-6, 40)], hexc("#2A1830"), 6)
    ctx.restore()


def gold_pile(ctx, x, y, s, t, a=1.0):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -40, 160, GOLD_A, 0.5 * a)
    for i in range(14):
        cx = -70 + (i * 37) % 140
        cy = -10 - (i // 4) * 22
        ell(ctx, cx, cy, 26, 10)
        rgba(ctx, GOLD_HI if i % 2 else GOLD, a)
        ctx.fill()
    for k in range(3):
        _grad_poly(ctx, [(-40 + k * 30, -90 - k * 6), (0 + k * 30, -90 - k * 6), (10 + k * 30, -64 - k * 6),
                         (-50 + k * 30, -64 - k * 6)], GOLD_HI, GOLD_DK, 0, -90, 0, -64, k=0.0)
    ctx.restore()


# =============================================================================
# Scenes
# =============================================================================
class Hook(Cued):
    def beats(self, d):
        return {"k": self.cue("KALYUG", d * 0.5)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["k"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _court_bg(ctx, t, dark=0.5)
        golden_krishna(ctx, 860, 0.56, t, a=0.40, flip=True)
        sm = clamp((t - b["k"]) / 0.8)
        # Kali's grinning shadow rising behind the throne
        dv.group(ctx, 0.25 + 0.45 * sm, lambda: kali(ctx, 540, FEET - 120, 0.95, t, pose="stand"))
        _contact_shadow(ctx, 540, FEET, rx=110, a=0.5)
        parikshit(ctx, 540, FEET + 10, 0.80, t, pose="think", crown_smoke=0.4 + 0.6 * sm, crown_glow=1.0,
                  red_eyes=sm * 0.6)
        _film_grain(ctx, t)


class Bail(Cued):
    def beats(self, d):
        return {"b": self.cue("BAIL", 0.2), "t": self.cue("TALWAR", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(b["b"] + 0.35, "thud"), (b["t"], "whoosh"), (b["t"] + 0.3, "zap")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _riverbank_bg(ctx, t)
        swing = (math.sin(t * 5) * 0.5 + 0.5) if t < b["t"] else 0.0
        dharma_bull(ctx, 700, FEET, 0.80, t, hit=swing)
        _contact_shadow(ctx, 900, FEET, rx=95, a=0.45)
        kali(ctx, 900, FEET + 10, 0.74, t, pose="beat" if t < b["t"] + 0.2 else "stand", swing=swing, flip=True)
        run = ease_in_out(clamp((t - b["t"] + 0.6) / 0.8))
        px = lerp(-120, 250, run)
        _contact_shadow(ctx, px, FEET, rx=95, a=0.5 * run)
        parikshit(ctx, px, FEET + 10, 0.78, t, pose="sword_up")
        _film_grain(ctx, t)


class Sharan(Cued):
    def beats(self, d):
        return {"g": self.cue("GIRA", 0.3), "c": self.cue("CHAAR", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"] + 0.2, "soft_thud"), (b["c"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _riverbank_bg(ctx, t)
        dawn_wash(ctx, 1.0, KALI_SMOKE, 0.25)
        fall = ease_in_out(clamp((t - b["g"]) / 0.5))
        _contact_shadow(ctx, 360, FEET, rx=95, a=0.5)
        parikshit(ctx, 360, FEET + 10, 0.78, t, pose="sword_down" if fall > 0.5 else "sword_up")
        _contact_shadow(ctx, 700, FEET, rx=120, a=0.5)
        kali(ctx, 700, FEET + 10, 0.74, t, pose="kneel" if fall > 0.5 else "stand", flip=True)
        u = clamp((t - b["c"]) / 0.8)
        for i in range(4):
            k = clamp(u * 1.6 - i * 0.2)
            ox = 560 + i * 110
            circle(ctx, ox, lerp(900, 520, ease_out_back(k)), 34 * k, KALI_SMOKE, 0.9 * k)
            glow(ctx, ox, lerp(900, 520, ease_out_back(k)), 60 * k, hexc("#8E24AA"), 0.5 * k)
        _film_grain(ctx, t)


class Sthan(Cued):
    def beats(self, d):
        return {"s": self.cue("SONA", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(0.15, "pop"), (0.55, "pop"), (0.95, "pop"), (1.35, "pop"), (b["s"], "kaching")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _void_bg(ctx, t)
        _contact_shadow(ctx, 540, FEET, rx=110, a=0.5)
        grab = clamp((t - b["s"]) / 0.6)
        kali(ctx, 540, FEET + 10, 0.76, t, pose="grab" if grab > 0.2 else "stand")
        icons = (icon_dice, icon_pot, icon_dagger, icon_cracked_heart)
        spots = ((200, 560), (880, 560), (200, 880), (880, 880))
        for i, (fn, (ix, iy)) in enumerate(zip(icons, spots)):
            k = ease_out_back(clamp((t - 0.15 - i * 0.4) / 0.35))
            if k > 0:
                glow(ctx, ix, iy, 110 * k, hexc("#8E24AA"), 0.45)
                fn(ctx, ix, iy, 1.1 * k)
        gold_pile(ctx, 760, FEET - 10, 1.0, t, a=clamp((t - b["s"] + 0.2) / 0.4))
        sparkle_burst(ctx, 760, FEET - 80, grab, n=12, r=160)
        _film_grain(ctx, t)


class Mukut(Cued):
    def beats(self, d):
        return {"m": self.cue("MUKUT", 0.4), "b": self.cue("BUDDHI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(b["m"], "shimmer"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        _court_bg(ctx, t, dark=0.2 + 0.5 * clamp((t - b["b"]) / 0.6))
        golden_krishna(ctx, 880, 0.52, t, a=0.30, flip=True)
        # Camera pushes in on the crown
        z = 1.0 + 0.35 * ease_in_out(clamp(t / max(d, 0.1)))
        ctx.save()
        ctx.translate(540, 620)
        ctx.scale(z, z)
        ctx.translate(-540, -620)
        smoke = clamp((t - b["m"]) / 1.0)
        # Dark smoke trail flying into the crown
        for i in range(8):
            k = clamp(smoke * 1.4 - i * 0.08)
            sx = lerp(980, 540, k)
            sy = lerp(300, 560, k) + 30 * math.sin(i + t * 3)
            glow(ctx, sx, sy, 60, KALI_SMOKE, 0.65 * (1 - k * 0.6) * (1 if k < 1 else 0.2))
        _contact_shadow(ctx, 540, FEET, rx=110, a=0.5)
        parikshit(ctx, 540, FEET + 10, 0.80, t, pose="stand", crown_smoke=smoke, crown_glow=1.0 - 0.5 * smoke,
                  red_eyes=clamp((t - b["b"]) / 0.4))
        ctx.restore()
        flash(ctx, clamp((t - b["b"]) / 0.4), c=(0.6, 0.1, 0.2), dur=0.5)
        _film_grain(ctx, t)


class Loop(Cued):
    def beats(self, d):
        return {"s": self.cue("SAHI", d * 0.4)}

    def events(self, d):
        return [(self.beats(d)["s"], "tick"), (self.beats(d)["s"] + 0.5, "tock")]

    def draw(self, ctx, t, d):
        _court_bg(ctx, t, dark=0.4)
        golden_krishna(ctx, 540, 0.50, t, a=0.35)
        _contact_shadow(ctx, 280, FEET, rx=100, a=0.5)
        parikshit(ctx, 280, FEET + 10, 0.76, t, pose="think", crown_glow=0.8, crown_smoke=0.5)
        dv.group(ctx, 0.75, lambda: kali(ctx, 820, FEET + 10, 0.72, t, pose="stand", flip=True))
        _film_grain(ctx, t)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Bail, Sharan, Sthan, Mukut, Loop]
SCENE_CLASSES = {"hook": Hook, "bail": Bail, "sharan": Sharan, "sthan": Sthan, "mukut": Mukut, "loop": Loop}

UPLOAD = {
    "titles": [
        "Kalyug Ko Rehne Ki Jagah Raja Parikshit Ne Di Thi! Sahi Ya Galat? #shorts",
        "Krishna Ke Bachaye Raja Ne Hi Kalyug Ko Jagah Di... 5 Jagah Kaun Si? #shorts",
        "Kalyug Kahan Rehta Hai? Raja Parikshit Ki Bhool #shorts",
    ],
    "thumb_text": "KALYUG KAHAN RAHTA HAI?",
    "queries": ["kalyug kahan rehta hai", "raja parikshit kalyug", "kalyug ke 5 sthan"],
    "description": (
        "Shrimad Bhagavatam (1.17): Raja Parikshit ne Kalyug ko dharm ke bail (jo ek pair par khada tha) ko "
        "maarte dekha aur talwar utha li. Kalyug pairon mein gir gaya. Raja ne use chaar jagah di - jua, nasha, "
        "paraayi stri aur hinsa - aur phir maangne par sona bhi de diya.\n\n"
        "Kehte hain (lok katha), usi sone ke mukut ke raaste Kalyug Raja Parikshit ki buddhi par chadh gaya, aur "
        "unhone Shamik rishi ke gale mein mara hua saanp daal diya. Yahi Raja Parikshit the jinhe Shri Krishna ne "
        "maa Uttara ke garbh mein Ashwatthama ke Brahmastra se bachaya tha.\n\n"
        "Aapka faisla: Raja ne Kalyug ko jagah dekar sahi kiya ya galat? Comment mein likho.\n\n"
        "#Shorts #Kalyug #Bhagavatam #DivyaRahasya #Krishna"
    ),
    "tags": [
        "kalyug kahan rehta hai", "raja parikshit", "kalyug ke 5 sthan", "shrimad bhagavatam",
        "kalyug ki kahani", "parikshit kalyug", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#Kalyug", "#DivyaRahasya"],
    "pinned_comment": (
        "Faisla tumhara: Raja Parikshit ne sharan mein aaye Kalyug ko jagah dekar sahi kiya (sharanagat ki raksha) "
        "ya galat (use wahin khatam kar dena chahiye tha)? SAHI ya GALAT likho, aur apna tark bhi do! 👇"
    ),
}


def thumbnail(ctx):
    _court_bg(ctx, 0.5, dark=0.4)
    dv.group(ctx, 0.7, lambda: kali(ctx, 760, FEET + 20, 0.86, 0.5, pose="grab", flip=True))
    parikshit(ctx, 330, FEET + 60, 0.86, 0.5, pose="think", crown_smoke=1.0, crown_glow=1.0, red_eyes=0.8)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("KALYUG KO JAGAH", 200, 118, (1, 1, 1), 15)
    big("KISNE DI?", 330, 136, hexc("#FF5252"), 20)
    big("SAHI YA GALAT?", 1440, 104, GOLD_A, 14)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
