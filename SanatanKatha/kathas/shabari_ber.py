"""Shabari Ke Jhoothe Ber (~22 s, 6 scenes / 12 shots, loop). New shaded art, 16 Dec 2026.

  1. kyun    - Shri Ram lifts a wild ber in the sunlit ashram -> close-up: his gentle smile
  2. kutiya  - Ram & Lakshman arrive at the forest hut -> Shabari hurries out with her basket
  3. chakh   - Close-up: Shabari tastes each ber first -> places only the sweet ones in the basket
  4. lakshman- Shabari offers the basket -> Lakshman steps back in shock
  5. aansu   - Shri Ram eats the ber calmly -> close-up: tears of love stream down his face
  6. prem    - Golden light & petals over Ram, Lakshman, and folded-hands Shabari; loop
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
import core.devta as dv
from core.devta import group, smooth  # noqa: F401
from core.murti import BLUE, GOLD, GOLD_D, GOLD_L, HAIR, WARM, form, mix, soft, stroke, tube

from kathas.daadi_morpankh import FEET
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _contact_shadow, _film_grain

TOPIC = "SHABARI KE JHOOTHE BER SHRI RAM KYUN RO PADE"
OUTPUTS = {"edge": "shabari_ber_short.mp4", "files": "shabari_ber_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"
MUSIC_BPM = 58
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Valmiki Ramayana, Aranya Kanda, Sarga 74 (Shri Ram and Lakshman visit Mata Shabari at Pampasarovar ashram).",
    "Ramcharitmanas, Aranya Kanda (Bhakti dialogue and offering of wild ber fruits; tasting each fruit is devotional lok-katha).",
]

SPEC = [
    {
        "key": "kyun", "text": "",
        "visual": "Shri Ram holds a wild ber in the golden forest ashram; cut to his serene face",
        "vo": [("awe", [("राम जी ने,", "RAM JI NE,"), ("शबरी के जूठे बेर", "SHABARI KE JHOOTHE BER"),
                        ("क्यों खाए।", "KYUN KHAYE.")], 0.04)],
    },
    {
        "key": "kutiya", "text": "",
        "visual": "Shri Ram and Lakshman walk up to the forest hut; Shabari hurries out with her basket",
        "vo": [("build", [("जब वह जंगल की कुटिया में पहुँचे,", "JAB VAH JANGAL KI KUTIYA MEIN PAHUNCHE,"),
                          ("तो शबरी दौड़कर आई।", "TO SHABARI DAUDKAR AAYI.")], 0.04)],
    },
    {
        "key": "chakh", "text": "",
        "visual": "Close-up of Shabari tasting each ber; she places only sweet ber in the woven basket",
        "vo": [("low", [("उसने हर बेर खुद चखकर,", "USNE HAR BER KHUD CHAKHKAR,"),
                        ("मीठा बेर टोकरी में रखा था।", "MEETHA BER TOKRI MEIN RAKHA THA.")], 0.04)],
    },
    {
        "key": "lakshman", "text": "",
        "visual": "Shabari offers the basket with trembling hands; Lakshman steps back in hesitation",
        "vo": [("build", [("लक्ष्मण जी पीछे हटे,", "LAKSHMAN JI PEECHHE HATE,"),
                          ("कि यह बेर तो जूठे हैं।", "KI YAH BER TO JHOOTHE HAIN.")], 0.04)],
    },
    {
        "key": "aansu", "text": "",
        "visual": "Shri Ram smiles and eats the ber; close-up of his eyes brimming with tears of bhakti",
        "vo": [("awe", [("पर राम जी ने मुस्कुराकर खाया,", "PAR RAM JI NE MUSKURAAKAR KHAYA,"),
                        ("तो आँखों से आँसू बह निकले।", "TO AANKHON SE AANSU BAH NIKLE.")], 0.04)],
    },
    {
        "key": "prem", "text": "",
        "visual": "Golden light and petals shower over Shri Ram, Lakshman, and folded-hands Shabari",
        "vo": [("awe", [("प्रेम के आगे,", "PREM KE AAGE,"),
                        ("सब कुछ पवित्र हो जाता है।", "SAB KUCHH PAVITRA HO JAATA HAI.")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "RAM": hexc("#82C4FF"), "SHABARI": GOLD_A, "JHOOTHE": SAFF, "BER": hexc("#FF8A80"),
    "KUTIYA": GOLD_A, "MEETHA": hexc("#69F0AE"), "LAKSHMAN": hexc("#FFD54F"),
    "MUSKURAAKAR": GOLD_A, "AANSU": hexc("#82C4FF"), "PREM": hexc("#FF8A80"), "PAVITRA": GOLD_A,
})

RAM_SKIN = (mix(BLUE[0], hexc("#B6ECFF"), 0.35), mix(BLUE[1], hexc("#4A9AD8"), 0.35), BLUE[2])
SHABARI_SKIN = (hexc("#C89268"), hexc("#9E6842"), hexc("#5A341C"))
SAFFRON = (hexc("#FFC266"), hexc("#E87A24"), hexc("#8A3408"))
SARI_SHABARI = (hexc("#E29A64"), hexc("#B85C32"), hexc("#642812"))


# =============================================================================
# Background: Pampasarovar Forest Ashram (full-bleed)
# =============================================================================
def forest_ashram(ctx, t, warm=0.5, hut_x=860):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, "#1C3226"), (0.28, "#3C623E"), (0.54, "#C89048" if warm > 0.4 else "#6B7C5E"),
                  (0.76, "#5A3E24"), (1.0, "#24160C")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.rectangle(-120, -120, W + 240, H + 240)
    ctx.fill()

    # Sunbeams filtering through the canopy
    soft(ctx, 540, 280, 520, 420, hexc("#FFE4A0"), 0.28 + 0.16 * warm)
    for k in range(5):
        x0 = 140 + k * 210
        ctx.save()
        ctx.move_to(x0, -80)
        ctx.line_to(x0 + 130, -80)
        ctx.line_to(x0 + 300, 1450)
        ctx.line_to(x0 - 80, 1450)
        ctx.close_path()
        rgba(ctx, hexc("#FFE69A"), 0.07 + 0.04 * warm)
        ctx.fill()
        ctx.restore()

    # Distant forest hills
    for pts, c1, c2 in (
        ([(-120, 960), (180, 740), (480, 820), (820, 710), (1200, 920), (1200, 1180), (-120, 1180)], "#284632", "#1A2E20"),
        ([(-120, 1060), (240, 880), (620, 960), (960, 860), (1200, 1020), (1200, 1260), (-120, 1260)], "#3A542E", "#22341A"),
    ):
        form(ctx, pts, hexc(c1), hexc(c2), (0, 720), (0, 1200), k=0.14, w=0)

    # Framing tree trunks + foliage canopy
    for tx, tw in ((-40, 95), (1030, 105)):
        form(ctx, [(tx, -80), (tx + tw, -80), (tx + tw + 26, 1260), (tx - 20, 1260)],
             hexc("#6A442A"), hexc("#2A160B"), (tx, 200), (tx + tw, 900), k=0.04, w=1.5)
    for cx, cy, rx, ry in ((120, 120, 260, 160), (480, 60, 320, 130), (920, 110, 280, 160)):
        soft(ctx, cx, cy, rx, ry, hexc("#1F3B24"), 0.85)
        soft(ctx, cx - 30, cy - 20, rx * 0.65, ry * 0.6, hexc("#4A7438"), 0.45)

    # Thatched ashram kutiya
    if hut_x is not None:
        hx, hy = hut_x, 1020
        form(ctx, [(hx - 150, hy - 140), (hx + 150, hy - 140), (hx + 160, hy + 120), (hx - 160, hy + 120)],
             hexc("#C89B6C"), hexc("#7A5230"), (hx - 150, hy - 120), (hx + 150, hy + 120), k=0.02, w=2)
        form(ctx, [(hx - 54, hy - 60), (hx + 54, hy - 60), (hx + 58, hy + 120), (hx - 58, hy + 120)],
             hexc("#382012"), hexc("#1A0C06"), (hx, hy - 60), (hx, hy + 120), k=0.02, w=1.5)
        form(ctx, [(hx - 210, hy - 120), (hx, hy - 310), (hx + 210, hy - 120), (hx + 170, hy - 105), (hx - 170, hy - 105)],
             hexc("#D89E4A"), hexc("#6E4218"), (hx, hy - 310), (hx, hy - 110), k=0.08, w=2,
             blobs=[(hx - 60, hy - 200, 80, 40, hexc("#FFE096"), 0.35)])

    # Full-bleed earth floor + scattered leaves
    g = cairo.LinearGradient(0, 1120, 0, H + 60)
    g.add_color_stop_rgb(0, *hexc("#583E24")[:3])
    g.add_color_stop_rgb(0.45, *hexc("#3B2614")[:3])
    g.add_color_stop_rgb(1, *hexc("#1E1208")[:3])
    ctx.set_source(g)
    ctx.rectangle(-120, 1120, W + 240, H - 1040)
    ctx.fill()
    soft(ctx, 540, 1150, 760, 70, hexc("#886238"), 0.35)
    for k in range(28):
        lx, ly = -40 + rnd(k, 1) * (W + 80), 1160 + rnd(k, 2) * 720
        soft(ctx, lx, ly, 16 + 10 * rnd(k, 3), 7, hexc("#A8662E") if k % 2 else hexc("#5B7834"), 0.45,
             rot=rnd(k, 4) * 3.14)

    # Floating forest dust motes
    for k in range(24):
        px = (rnd(k, 5) * W + 18 * math.sin(t * 0.7 + k)) % W
        py = (rnd(k, 6) * 1400 - t * 22 * (0.5 + rnd(k, 7))) % 1400
        circle(ctx, px, py, 2.2 + 2.4 * rnd(k, 8), GOLD_L, 0.25 + 0.3 * math.sin(t * 2 + k))


# =============================================================================
# Props: Wild Ber & Woven Basket
# =============================================================================
def ber_fruit(ctx, x, y, s=1.0, bite=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    circle(ctx, 0, 0, 13, hexc("#6E1E16"))
    soft(ctx, -3, -3, 9, 9, hexc("#D84A2E"), 0.9)
    soft(ctx, -5, -5, 4, 4, hexc("#FFE0B2"), 0.75)
    if bite:
        circle(ctx, 8, -4, 6, hexc("#F8E2A8"))
    ctx.restore()


def ber_basket(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(7):
        bx = -34 + (k % 4) * 22 + (8 if k >= 4 else 0)
        by = -10 - (k // 4) * 14
        ber_fruit(ctx, bx, by, 0.85, bite=(k % 2 == 0))
    form(ctx, [(-54, -8), (54, -8), (40, 32), (-40, 32)], hexc("#C8904E"), hexc("#6E441A"),
         (-50, -8), (50, 32), k=0.06, w=2)
    for rx in range(-36, 40, 18):
        line(ctx, [(rx, -6), (rx * 0.75, 30)], hexc("#543010"), 2, 0.65)
    line(ctx, [(-54, -8), (54, -8)], hexc("#E8B66E"), 5)
    ctx.restore()


# =============================================================================
# Characters (Shaded murti.py kit)
# =============================================================================
def _face_base(ctx, t, skin, mood="smile", look=(0, 0), tear=0.0, old=False, tilak=True):
    light, base, dark = skin
    # Neck
    form(ctx, [(-17, 34), (17, 34), (22, 86), (0, 96), (-22, 86)], base, dark, (0, 38), (0, 90),
         blobs=[(0, 48, 24, 14, dark, 0.6)], k=0.08, w=0)
    # Ears
    for d in (-1, 1):
        form(ctx, [(d * 42, -8), (d * 52, -14), (d * 53, 6), (d * 46, 20), (d * 40, 16)], base, dark, (-50, 0), (54, 20), w=1.1)
    # Jaw & face
    form(ctx, [(-44, -30), (-45, 0), (-36, 28), (-20, 48), (0, 56), (20, 48), (36, 28), (45, 0), (44, -30),
               (28, -58), (-28, -58)], mix(base, light, 0.55), mix(base, dark, 0.25), (-40, -40), (44, 46), k=0.16, w=1.5,
         blobs=[(-18, -28, 32, 18, light, 0.45), (-26, 14, 16, 11, light, 0.55), (38, 12, 18, 42, dark, 0.45)])
    if old:
        for d in (-1, 1):
            line(ctx, [(d * 14, 18), (d * 21, 30), (d * 19, 40)], dark, 1.3, 0.35)
        for j in range(2):
            line(ctx, [(-18, -30 + 5 * j), (0, -33 + 5 * j), (18, -30 + 5 * j)], dark, 1.0, 0.25)

    # Eyes
    for d in (-1, 1):
        ex = d * 19
        form(ctx, [(ex - 12, -2), (ex, -9), (ex + 12, -2), (ex, 5)], (0.98, 0.97, 0.94), (0.85, 0.83, 0.80),
             (ex - 12, -8), (ex + 12, 4), k=0.18, w=1.1)
        circle(ctx, ex + look[0] * 3, -2 + look[1] * 2, 5.2, hexc("#3A2010"))
        circle(ctx, ex + look[0] * 3, -2 + look[1] * 2, 2.5, (0.05, 0.04, 0.04))
        circle(ctx, ex - 1.5, -4.5, 1.8, (1, 1, 1), 0.9)
        # Eyebrow
        lift = -3 if mood in ("shock", "humble") else 0
        line(ctx, [(ex - 12, -14 + lift), (ex, -17 + lift), (ex + 12, -13 + lift)], HAIR, 2.6, 0.9)

    # Nose & mouth
    soft(ctx, 4, 10, 5, 16, dark, 0.35)
    line(ctx, [(-5, 22), (0, 24), (5, 22)], dark, 1.5, 0.8)
    if mood == "smile":
        line(ctx, [(-13, 35), (0, 41), (13, 35)], hexc("#7A2A22"), 2.4, 0.9)
    elif mood == "shock":
        circle(ctx, 0, 38, 6.5, hexc("#5A1A16"))
    else:
        line(ctx, [(-11, 38), (0, 35), (11, 38)], hexc("#6A2820"), 2.2, 0.85)

    # Tilak
    if tilak:
        line(ctx, [(0, -44), (0, -21)], hexc("#F8E6A0"), 5.2)
        line(ctx, [(0, -42), (0, -22)], hexc("#D82820"), 2.2)

    # Tears
    if tear > 0.05:
        for d in (-1, 1):
            y1 = 6 + 34 * clamp(tear)
            line(ctx, [(d * 18, 5), (d * 20, y1)], hexc("#D8F2FF"), 3.0, 0.82 * clamp(tear))
            circle(ctx, d * 20, y1, 3.2, (1, 1, 1), 0.85 * clamp(tear))


def shri_ram(ctx, x, y, s, t, pose="stand", look=(0, 0), tear=0.0):
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        # Flowing dark hair behind shoulders + Kodanda bow slung on back
        form(ctx, [(-46, -820), (-64, -740), (-58, -640), (58, -640), (64, -740), (46, -820)],
             hexc("#2A1E24"), HAIR, (-50, -820), (50, -640), k=0.14, w=1.2)
        ctx.save()
        ctx.move_to(-52, -830)
        ctx.curve_to(-110, -700, -104, -520, -48, -420)
        stroke(ctx, GOLD_D, 10)
        ctx.move_to(-52, -830)
        ctx.curve_to(-110, -700, -104, -520, -48, -420)
        stroke(ctx, GOLD, 5)
        line(ctx, [(-52, -830), (-48, -420)], hexc("#FFE8B0"), 2)
        ctx.restore()
        form(ctx, [(34, -772), (66, -784), (50, -632), (24, -638)], GOLD_D, hexc("#4A2808"),
             (34, -772), (64, -640), k=0.06, w=1.5)
        for dx in (40, 51, 60):
            line(ctx, [(dx, -776), (dx + 8, -812)], GOLD_L, 2.8)
        # Legs & saffron dhoti
        tube(ctx, [(-24, -460), (-30, -220), (-32, -26)], [28, 22, 16], RAM_SKIN)
        tube(ctx, [(24, -460), (30, -220), (32, -26)], [28, 22, 16], RAM_SKIN)
        form(ctx, [(-54, -470), (54, -470), (66, -210), (50, -34), (-50, -34), (-66, -210)],
             SAFFRON[0], SAFFRON[2], (-54, -460), (64, -40), k=0.10, w=1.8,
             blobs=[(-24, -280, 24, 160, SAFFRON[0], 0.6), (0, -240, 12, 190, GOLD_L, 0.45)])
        line(ctx, [(-56, -468), (56, -468)], GOLD, 10)
        # Torso + vanavasi angavastra
        form(ctx, [(-30, -726), (-76, -708), (-66, -590), (-54, -466), (54, -466), (66, -590), (76, -708), (30, -726)],
             RAM_SKIN[0], RAM_SKIN[2], (-70, -710), (70, -470), k=0.14, w=1.6,
             blobs=[(-26, -650, 32, 46, RAM_SKIN[0], 0.7)])
        form(ctx, [(-68, -708), (-36, -722), (46, -520), (54, -468), (12, -468), (-56, -630)],
             SAFFRON[0], SAFFRON[2], (-64, -710), (50, -470), k=0.10, w=1.4)
        # Necklaces & vanamala
        for r, c, w in ((34, GOLD, 5), (50, hexc("#FFE082"), 4)):
            ctx.new_sub_path()
            ctx.arc(0, -732, r, 0.4, math.pi - 0.4)
            stroke(ctx, c, w)

        # Arms & pose
        if pose == "eat":
            tube(ctx, [(-74, -692), (-110, -610), (-36, -748)], [22, 18, 13], RAM_SKIN)
            tube(ctx, [(74, -692), (106, -574), (62, -520)], [22, 18, 13], RAM_SKIN)
            m.hand(ctx, -36, -748, 0.75, RAM_SKIN, "relaxed", 0.9, -1)
            m.hand(ctx, 62, -520, -0.5, RAM_SKIN, "relaxed", 0.9, 1)
            ber_fruit(ctx, -18, -760, 0.95)
        elif pose == "bless":
            tube(ctx, [(-74, -692), (-108, -560), (-78, -458)], [22, 18, 13], RAM_SKIN)
            tube(ctx, [(74, -692), (118, -610), (96, -726)], [22, 18, 13], RAM_SKIN)
            m.hand(ctx, -78, -458, 0.2, RAM_SKIN, "relaxed", 0.9, -1)
            m.hand(ctx, 96, -726, -0.1, RAM_SKIN, "bless", 0.95, 1)
        else:
            tube(ctx, [(-74, -692), (-108, -560), (-78, -458)], [22, 18, 13], RAM_SKIN)
            tube(ctx, [(74, -692), (108, -560), (78, -458)], [22, 18, 13], RAM_SKIN)
            m.hand(ctx, -78, -458, 0.15, RAM_SKIN, "relaxed", 0.9, -1)
            m.hand(ctx, 78, -458, -0.15, RAM_SKIN, "relaxed", 0.9, 1)

        # Head + Jata Mukut + kundal
        ctx.save()
        ctx.translate(0, -804)
        _face_base(ctx, t, RAM_SKIN, mood="smile", look=look, tear=tear, tilak=True)
        for d in (-1, 1):
            circle(ctx, d * 48, 22, 6, GOLD)
            circle(ctx, d * 48, 22, 3, GOLD_L)
        form(ctx, [(-46, -30), (-48, -68), (-20, -90), (0, -96), (20, -90), (48, -68), (46, -30),
                   (24, -46), (-24, -46)], hexc("#2E2228"), HAIR, (-40, -90), (40, -40), k=0.14, w=1.2)
        form(ctx, [(-28, -82), (-18, -138), (0, -154), (18, -138), (28, -82)],
             hexc("#4A3422"), hexc("#1A1008"), (-24, -150), (24, -82), k=0.14, w=1.5)
        form(ctx, [(-34, -82), (34, -82), (30, -68), (-30, -68)], GOLD_L, GOLD_D, (-34, -82), (34, -68), k=0.05, w=1.2)
        m.gem(ctx, 0, -75, 4.5, hexc("#E03444"))
        ctx.restore()
        ctx.restore()

    group(ctx, 1.0, draw)


def lakshman(ctx, x, y, s, t, pose="stand", look=(0, 0)):
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        form(ctx, [(-44, -810), (-58, -730), (-52, -640), (52, -640), (58, -730), (44, -810)],
             hexc("#382820"), HAIR, (-48, -810), (48, -640), k=0.14, w=1.2)
        tube(ctx, [(-22, -460), (-26, -220), (-28, -26)], [26, 20, 15], WARM)
        tube(ctx, [(22, -460), (26, -220), (28, -26)], [26, 20, 15], WARM)
        form(ctx, [(-50, -470), (50, -470), (60, -210), (46, -34), (-46, -34), (-60, -210)],
             hexc("#FFF0D4"), hexc("#A87C44"), (-50, -460), (60, -40), k=0.10, w=1.8)
        line(ctx, [(-52, -468), (52, -468)], GOLD, 8)
        form(ctx, [(-28, -720), (-70, -700), (-60, -590), (-50, -466), (50, -466), (60, -590), (70, -700), (28, -720)],
             WARM[0], WARM[2], (-66, -700), (66, -470), k=0.14, w=1.6)
        form(ctx, [(66, -700), (34, -714), (-42, -520), (-50, -468), (-10, -468), (54, -630)],
             hexc("#FFE8B6"), hexc("#A87834"), (60, -700), (-40, -470), k=0.10, w=1.3)
        if pose == "halt":
            tube(ctx, [(-68, -686), (-118, -630), (-148, -690)], [20, 17, 12], WARM)
            tube(ctx, [(68, -686), (98, -560), (74, -460)], [20, 17, 12], WARM)
            m.hand(ctx, -148, -690, 0.2, WARM, "bless", 0.9, -1)
            m.hand(ctx, 74, -460, -0.15, WARM, "relaxed", 0.9, 1)
        else:
            tube(ctx, [(-68, -686), (-98, -560), (-72, -460)], [20, 17, 12], WARM)
            tube(ctx, [(68, -686), (98, -560), (72, -460)], [20, 17, 12], WARM)
            m.hand(ctx, -72, -460, 0.15, WARM, "relaxed", 0.9, -1)
            m.hand(ctx, 72, -460, -0.15, WARM, "relaxed", 0.9, 1)
        ctx.save()
        ctx.translate(0, -798)
        _face_base(ctx, t, WARM, mood="shock" if pose == "halt" else "calm", look=look, tilak=True)
        for d in (-1, 1):
            circle(ctx, d * 46, 20, 5, GOLD)
        form(ctx, [(-44, -32), (-46, -66), (0, -92), (46, -66), (44, -32), (22, -46), (-22, -46)],
             hexc("#382820"), HAIR, (-40, -90), (40, -40), k=0.14, w=1.2)
        form(ctx, [(-24, -80), (-14, -132), (0, -146), (14, -132), (24, -80)],
             hexc("#5A3E24"), hexc("#24160A"), (-20, -144), (20, -80), k=0.14, w=1.4)
        form(ctx, [(-28, -80), (28, -80), (25, -68), (-25, -68)], GOLD_L, GOLD_D, (-28, -80), (28, -68), k=0.05, w=1.1)
        ctx.restore()
        ctx.restore()

    group(ctx, 1.0, draw)


def shabari(ctx, x, y, s, t, pose="offer", mood="humble", tear=0.4, flip=False):
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        # Sari pallu falling behind
        form(ctx, [(42, -714), (82, -680), (104, -460), (96, -240), (54, -240), (50, -480)],
             SARI_SHABARI[1], SARI_SHABARI[2], (42, -700), (104, -260), k=0.12, w=1.4)
        # Sari skirt
        form(ctx, [(-54, -460), (54, -460), (88, -22), (0, -6), (-88, -22)],
             SARI_SHABARI[0], SARI_SHABARI[2], (-80, -450), (80, -20), k=0.10, w=1.8)
        line(ctx, [(-84, -30), (0, -16), (84, -30)], hexc("#E8B86A"), 8)
        # Blouse + draped sari pallu across chest
        form(ctx, [(-28, -714), (-72, -696), (-60, -570), (-54, -456), (54, -456), (60, -570), (72, -696), (28, -714)],
             hexc("#8A3A1E"), hexc("#4A1B0C"), (-64, -690), (64, -460), k=0.12, w=1.6)
        form(ctx, [(32, -716), (76, -696), (62, -550), (54, -454), (-54, -454), (-60, -520), (8, -630)],
             SARI_SHABARI[0], SARI_SHABARI[2], (-40, -640), (70, -460), k=0.12, w=1.6)
        line(ctx, [(32, -714), (8, -630), (-60, -520)], hexc("#E8B86A"), 6)
        # Blouse short sleeves
        for d in (-1, 1):
            form(ctx, [(d * 56, -702), (d * 86, -680), (d * 92, -620), (d * 62, -616)],
                 hexc("#8A3A1E"), hexc("#4A1B0C"), (d * 56, -700), (d * 92, -620), k=0.1, w=1.2)
        # Rudraksha mala
        ctx.new_sub_path()
        ctx.arc(0, -710, 34, 0.4, math.pi - 0.4)
        stroke(ctx, hexc("#5A2C12"), 5)

        if pose == "offer":
            tube(ctx, [(-74, -630), (-98, -560), (-48, -536)], [18, 15, 11], SHABARI_SKIN)
            tube(ctx, [(74, -630), (98, -560), (48, -536)], [18, 15, 11], SHABARI_SKIN)
            m.hand(ctx, -48, -536, 0.5, SHABARI_SKIN, "relaxed", 0.85, -1)
            m.hand(ctx, 48, -536, -0.5, SHABARI_SKIN, "relaxed", 0.85, 1)
            ber_basket(ctx, 0, -544, 0.92)
        elif pose == "namaste":
            tube(ctx, [(-74, -630), (-92, -554), (-22, -592)], [18, 15, 11], SHABARI_SKIN)
            tube(ctx, [(74, -630), (92, -554), (22, -592)], [18, 15, 11], SHABARI_SKIN)
            m.hand(ctx, -12, -596, 0.15, SHABARI_SKIN, "relaxed", 0.85, -1)
            m.hand(ctx, 12, -596, -0.15, SHABARI_SKIN, "relaxed", 0.85, 1)
        elif pose == "taste":
            tube(ctx, [(-74, -630), (-96, -560), (-30, -560)], [18, 15, 11], SHABARI_SKIN)
            tube(ctx, [(74, -630), (104, -600), (36, -736)], [18, 15, 11], SHABARI_SKIN)
            m.hand(ctx, -30, -560, 0.4, SHABARI_SKIN, "relaxed", 0.85, -1)
            m.hand(ctx, 36, -736, -0.6, SHABARI_SKIN, "relaxed", 0.85, 1)
            ber_fruit(ctx, 20, -748, 0.95)
        else:
            tube(ctx, [(-74, -630), (-92, -550), (-66, -456)], [18, 15, 11], SHABARI_SKIN)
            tube(ctx, [(74, -630), (92, -550), (66, -456)], [18, 15, 11], SHABARI_SKIN)
            m.hand(ctx, -66, -456, 0.15, SHABARI_SKIN, "relaxed", 0.85, -1)
            m.hand(ctx, 66, -456, -0.15, SHABARI_SKIN, "relaxed", 0.85, 1)

        ctx.save()
        ctx.translate(0, -784)
        # Sari drape over head (like mata/maa)
        form(ctx, [(0, -90), (-48, -72), (-64, -18), (-60, 68), (60, 68), (64, -18), (48, -72)],
             SARI_SHABARI[1], SARI_SHABARI[2], (-60, -80), (60, 60), k=0.14, w=1.4)
        _face_base(ctx, t, SHABARI_SKIN, mood=mood, tear=tear, old=True, tilak=False)
        for d in (-1, 1):
            circle(ctx, d * 45, 18, 4.5, GOLD)
        # Silver-streaked hair + sari border around face
        form(ctx, [(-42, -34), (-44, -62), (0, -78), (44, -62), (42, -34), (20, -44), (-20, -44)],
             hexc("#8A848C"), hexc("#3A343C"), (-40, -78), (40, -40), k=0.14, w=1.2)
        circle(ctx, 0, -24, 4.2, hexc("#C8242E"))
        smooth(ctx, [(-54, 68), (-50, 0), (-44, -46), (0, -74), (44, -46), (50, 0), (54, 68)], closed=False, k=0.16)
        stroke(ctx, hexc("#E8B86A"), 5)
        ctx.restore()
        ctx.restore()

    group(ctx, 1.0, draw)


# =============================================================================
# Scenes
# =============================================================================
def camera(ctx, z, cx=540, cy=960):
    ctx.translate(cx, cy)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def hook_wide(ctx, t):
    forest_ashram(ctx, t, warm=0.9, hut_x=860)
    glow(ctx, 560, 640, 560, hexc("#FFD27A"), 0.45)
    _contact_shadow(ctx, 540, 1560, 190, 32, 0.45)
    shri_ram(ctx, 540, 1560, 1.15, t, pose="eat", look=(-0.3, 0.2))
    _contact_shadow(ctx, 220, 1580, 140, 26, 0.40)
    shabari(ctx, 220, 1580, 1.02, t, pose="namaste", mood="smile", tear=0.6)


class Kyun(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("KYUN", d * 0.55) - 0.1)}

    def events(self, d):
        return [(0.05, "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, ease_in_out(clamp(t / c))), 540, 820)
            hook_wide(ctx, t)
            ctx.restore()
            hook_text(ctx, t, "JHOOTHE BER", "KYUN KHAYE?", hold=c - 0.15, fade=0.2, y=190)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            forest_ashram(ctx, t, warm=0.95, hut_x=None)
            glow(ctx, 540, 620, 520, hexc("#FFE090"), 0.45)
            s = lerp(2.1, 2.28, u)
            shri_ram(ctx, 540, 620 + 800 * s, s, t, pose="eat", look=(0, 0.1))
        _film_grain(ctx, t)


class Kutiya(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("SHABARI", d * 0.52) - 0.1)}

    def events(self, d):
        return [(self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            forest_ashram(ctx, t, warm=0.6, hut_x=840)
            _contact_shadow(ctx, lerp(160, 290, u), 1560, 150, 26, 0.4)
            shri_ram(ctx, lerp(160, 290, u), 1560, 1.02, t, pose="stand", look=(0.6, 0))
            _contact_shadow(ctx, lerp(340, 470, u), 1580, 130, 24, 0.35)
            lakshman(ctx, lerp(340, 470, u), 1580, 0.98, t, pose="stand", look=(0.6, 0))
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            forest_ashram(ctx, t, warm=0.75, hut_x=820)
            _contact_shadow(ctx, lerp(820, 540, u), 1560, 150, 26, 0.42)
            shabari(ctx, lerp(820, 540, u), 1560, 1.14, t, pose="offer", mood="smile", tear=0.5, flip=True)
        _film_grain(ctx, t)


class Chakh(Cued):
    def beats(self, d):
        return {"c": max(1.3, self.cue("MEETHA", d * 0.52) - 0.1)}

    def events(self, d):
        return [(0.1, "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            forest_ashram(ctx, t, warm=0.65, hut_x=None)
            s = lerp(2.05, 2.20, u)
            shabari(ctx, 540, 620 + 800 * s, s, t, pose="taste", mood="humble", tear=0.3)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            forest_ashram(ctx, t, warm=0.8, hut_x=None)
            glow(ctx, 540, 880, 480, hexc("#FFD27A"), 0.40)
            ber_basket(ctx, 540, 980, lerp(3.4, 3.8, u))
            ber_fruit(ctx, 540, lerp(720, 890, u), 2.4, bite=True)
        _film_grain(ctx, t)


class Lakshman(Cued):
    def beats(self, d):
        return {"c": max(1.6, self.cue("KI", d * 0.56) - 0.05)}

    def events(self, d):
        return [(self.beats(d)["c"], "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            forest_ashram(ctx, t, warm=0.55, hut_x=860)
            _contact_shadow(ctx, 360, 1560, 140, 26, 0.4)
            shabari(ctx, 360, 1560, 1.06, t, pose="offer", mood="humble", tear=0.5)
            _contact_shadow(ctx, 740, 1560, 150, 26, 0.4)
            shri_ram(ctx, 740, 1560, 1.08, t, pose="stand", look=(-0.6, 0.2))
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            forest_ashram(ctx, t, warm=0.35, hut_x=None)
            s = lerp(1.9, 2.05, u)
            lakshman(ctx, 560, 640 + 800 * s, s, t, pose="halt", look=(-0.7, 0.1))
        _film_grain(ctx, t)


class Aansu(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("AANSU", d * 0.52) - 0.15)}

    def events(self, d):
        return [(self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            forest_ashram(ctx, t, warm=0.95, hut_x=840)
            glow(ctx, 520, 740, 520, hexc("#FFE090"), 0.5)
            _contact_shadow(ctx, 540, 1560, 170, 28, 0.42)
            shri_ram(ctx, 540, 1560, 1.18, t, pose="eat", look=(-0.2, 0.1))
        else:
            u = clamp((t - c) / (d - c))
            forest_ashram(ctx, t, warm=1.0, hut_x=None)
            glow(ctx, 540, 600, 580, hexc("#FFE69A"), 0.55)
            s = lerp(2.25, 2.42, ease_in_out(u))
            shri_ram(ctx, 540, 620 + 800 * s, s, t, pose="eat", look=(0, 0.1), tear=clamp(u * 1.4))
            dv.petals(ctx, t, n=22, seed=18, a=0.85)
        _film_grain(ctx, t)


class Prem(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("PAVITRA", d * 0.45))}

    def events(self, d):
        return [(0.1, "ghanti")]

    def draw(self, ctx, t, d):
        u = ease_in_out(clamp(t / d))
        ctx.save()
        camera(ctx, lerp(1.0, 1.07, u), 540, 820)
        forest_ashram(ctx, t, warm=1.0, hut_x=880)
        glow(ctx, 540, 620, 660, hexc("#FFE296"), 0.62)
        _contact_shadow(ctx, 480, 1560, 170, 28, 0.42)
        shri_ram(ctx, 480, 1560, 1.12, t, pose="bless", look=(-0.4, 0.2), tear=0.7)
        _contact_shadow(ctx, 820, 1570, 150, 26, 0.38)
        lakshman(ctx, 820, 1570, 1.05, t, pose="stand", look=(-0.6, 0.1))
        _contact_shadow(ctx, 210, 1585, 135, 24, 0.40)
        shabari(ctx, 210, 1585, 1.02, t, pose="namaste", mood="smile", tear=0.8)
        ctx.restore()
        dv.petals(ctx, t, n=28, seed=21, a=0.9)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            Kyun().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENE_CLASSES = {s["key"]: cls for s, cls in zip(SPEC, [Kyun, Kutiya, Chakh, Lakshman, Aansu, Prem])}

UPLOAD = {
    "title": "Shabari Ke Jhoothe Ber Khaakar Ram Ji Kyun Ro Pade? #shorts",
    "titles": [
        "Shabari Ke Jhoothe Ber Khaakar Ram Ji Kyun Ro Pade? #shorts",
        "Ram Ji Ne Shabari Ke Jhoothe Ber Kyun Khaye? #shorts",
        "Lakshman Ji Peeche Hate... Phir Ram Ji Ne Kya Kiya? #shorts",
    ],
    "thumb_text": "JHOOTHE BER",
    "description": (
        "Shabari ke jhoothe ber khaakar Shri Ram kyun ro pade? Jab Ram aur Lakshman Pampasarovar ke paas "
        "Shabari ki kutiya mein pahunche, to Shabari ne har ber khud chakhkar sirf meetha ber tokri mein rakha tha. "
        "Lakshman ji jhijhke, par Shri Ram ne prem se khaya aur unki aankhon se aansu bah nikle.\n\n"
        "Aapne kabhi aisa nishchhal prem mehsoos kiya hai? Comment mein 'Jai Shri Ram' zaroor likhein.\n\n"
        "Srot: Valmiki Ramayana (Aranya Kanda, Sarga 74) aur Ramcharitmanas.\n\n"
        "#Shorts #ShriRam #Ramayana"
    ),
    "tags": [
        "shabari ke jhoothe ber", "shri ram shabari katha", "ram ji kyun ro pade",
        "ramayana katha", "shabari ram milan", "jai shri ram", "sanatan katha", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#ShriRam", "#Ramayana"],
    "queries": ["shabari ke ber", "ram shabari katha", "shabari jhoothe ber"],
    "pinned_comment": "Prem bada ya niyam? Comment mein likho aur haajiri ke liye 'Jai Shri Ram' zaroor bolein 🙏",
}


def thumbnail(ctx):
    forest_ashram(ctx, 0.5, warm=1.0, hut_x=860)
    glow(ctx, 540, 660, 620, hexc("#FFD27A"), 0.58)
    _contact_shadow(ctx, 640, 1570, 180, 30, 0.45)
    shri_ram(ctx, 640, 1570, 1.24, 0.5, pose="eat", look=(-0.3, 0.1), tear=0.85)
    _contact_shadow(ctx, 270, 1590, 150, 26, 0.42)
    shabari(ctx, 270, 1590, 1.12, 0.5, pose="offer", mood="smile", tear=0.8)
    hook_text(ctx, 0.0, "JHOOTHE BER", "KYUN KHAYE?", y=165)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
