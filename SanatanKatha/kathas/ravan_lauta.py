"""Agar Ravan Sita Mata Ko Wapas Kar Deta? (~28 s, 7 scenes). PAPER CUT-OUT, "ek alag nazariya". Script: the user's, 28 Dec 2026.

  1. hook    - Ravan's grave face over dusk Lanka; Sita Mata in a paper sun; Ashok Vatika; his eyes: TO KYA HOTA?
  2. ehsaas  - Night chamber: Ravan alone at the window; the crown comes down
  3. keemat  - Battlefield vision: Kumbhakarna, then Meghnad, fade into paper scraps as he reaches for them
  4. lanka   - The red dusk clears to a golden, peaceful Lanka, its people cheering
  5. bhai    - Courtyard: Vibhishan is leaving, turns back to his brother's hand; the two side by side
  6. yaad    - Proud Ravan in the dark / Ravan the scholar with veena and manuscripts, people bowing
  7. sawaal  - Torn-paper split: calm Ravan at dawn / Ravan with a sword on the battlefield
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
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut

from kathas.angad_pair import MEGHNAD_ROBE, RAVAN_SKIN, _long_hair, _moustache, _tripundra, lanka_sabha
from kathas.eklavya_drona import _paper, jl
from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.hanuman_sindoor import SITA_BLOUSE, SITA_SARI, SITA_SKIN, head_sita
from kathas.kumbhakarna_neend import KU_ROBE, VEENA, VI_ROBE, ranbhoomi, veena
from kathas.ravan_kuber_1 import cross, swarna_lanka, throne, tower

# ============================================================ settings
TOPIC = "AGAR RAVAN SITA MATA KO WAPAS KAR DETA TO KYA HOTA"
OUTPUTS = {"edge": "ravan_lauta_short.mp4", "files": "ravan_lauta_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 72
MUSIC_SEED = 4822
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 33      # ~30 s per Short (user, 28 Dec 2026)
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Valmiki Ramayan, Yuddha Kand, Sarga 9: Vibhishan repeatedly urges Ravan to give Sita back before the war "
    "(valmikiramayan.net, read 28 Dec 2026).",
    "Valmiki Ramayan, Yuddha Kand, Sarga 16: Vibhishan, insulted by Ravan, leaves him (valmikiramayan.net, read 28 Dec 2026).",
    "Note: this is a 'what if'. Ravan agreeing and everything after it is imagined; the opening label says EK ALAG NAZARIYA. "
    "Hanuman had already burned Lanka (Sundara Kand) before the war, so the script says 'ujadti', not 'jalti'.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Ravan's grave face; Sita Mata in a paper sun; Ashok Vatika; his eyes",
     "vo": [("open", [("अगर रावण ने युद्ध से पहले ही,", "AGAR RAVAN NE YUDDH SE PEHLE HI,"),
                      ("अपनी ज़िद छोड़कर", "APNI ZIDD CHHODKAR"),
                      ("सीता माता को वापस कर दिया होता...", "SITA MATA KO WAPAS KAR DIYA HOTA..."),
                      ("तो क्या होता?", "TO KYA HOTA?")], 0.10)]},
    {"key": "ehsaas", "text": "", "visual": "Ravan alone at a night window over Lanka; he lowers his crown",
     "vo": [("low", [("सोचिए, अगर आखिरी पल में", "SOCHIYE, AGAR AAKHIRI PAL MEIN"),
                     ("रावण को एहसास हो जाता,", "RAVAN KO EHSAAS HO JAATA,")], 0.04)]},
    {"key": "keemat", "text": "", "visual": "Battlefield vision: Kumbhakarna and Meghnad fade as Ravan reaches for them",
     "vo": [("low", [("कि उसका घमंड भाई कुंभकर्ण", "KI USKA GHAMAND BHAI KUMBHAKARNA"),
                     ("और बेटे मेघनाद", "AUR BETE MEGHNAD"),
                     ("की जान ले लेगा।", "KI JAAN LE LEGA.")], 0.10)]},
    {"key": "lanka", "text": "", "visual": "Red dusk clears to golden, peaceful Lanka with cheering people",
     "vo": [("awe", [("तो सोने की लंका कभी न उजड़ती,", "TO SONE KI LANKA KABHI NA UJADTI,")], 0.04)]},
    {"key": "bhai", "text": "", "visual": "Vibhishan turns back from the gate to Ravan's outstretched hand",
     "vo": [("warm", [("विभीषण अपने भाई को", "VIBHISHAN APNE BHAI KO"),
                      ("छोड़कर न जाते,", "CHHODKAR NA JAATE,")], 0.04)]},
    {"key": "yaad", "text": "", "visual": "Proud Ravan in the dark, then Ravan the scholar with a veena and manuscripts",
     "vo": [("build", [("और दुनिया रावण को अहंकार से नहीं,", "AUR DUNIYA RAVAN KO AHANKAR SE NAHI,"),
                       ("उसकी बुद्धिमानी से याद करती।", "USKI BUDDHIMANI SE YAAD KARTI.")], 0.10)]},
    {"key": "sawaal", "text": "", "visual": "Split: calm Ravan at dawn / Ravan with a sword in battle",
     "vo": [("ask", [("आपको क्या लगता है,", "AAPKO KYA LAGTA HAI,"),
                     ("क्या रावण अपनी किस्मत बदल सकता था,", "KYA RAVAN APNI KISMAT BADAL SAKTA THA,"),
                     ("या यह सब पहले से लिखा था?", "YA YEH SAB PEHLE SE LIKHA THA?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"RAVAN": hexc("#FF8A80"), "LANKA": GOLD_A, "SITA": GOLD_A, "KISMAT": GOLD_A})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast (every key suffixed: CAST/HEADS/KINGS are global)
def head_ravan_bare(ctx, t):
    """Ravan with the crown off: same hair, tripundra and moustache, a combed-back crown of black hair and a top knot."""
    hi, lo = hexc("#2E2020"), hexc("#0C0606")
    _long_hair(ctx, hi, lo)
    form(ctx, [(-16, -84), (-20, -108), (0, -124), (20, -108), (16, -84)], hi, lo, (0, -124), (0, -84), k=0.2, w=1.1)
    line(ctx, [(-15, -88), (15, -88)], GOLD, 7)
    _tripundra(ctx)
    _moustache(ctx, big=1.15)
    for d in (-1, 1):
        circle(ctx, d * 50, 26, 5, GOLD_L)
    form(ctx, [(-48, -20), (-52, -54), (-30, -84), (0, -92), (30, -84), (52, -54), (48, -20), (30, -46), (0, -52), (-30, -46)],
         hi, lo, (-40, -92), (40, -20), k=0.16, w=1.0)


for _n, _src in (("kumbha_rl", "kumbha"), ("vibhishan_rl", "vibhishan"), ("meghnad_rl", "meghnad"), ("ravan_rl", "ravan"),
                 ("ravan_side_rl", "ravan_side")):
    p.CAST[_n], p.HEADS[_n] = p.CAST[_src], p.HEADS[_src]
p.CAST["ravan_bare_rl"] = (RAVAN_SKIN, p.SARI, p.BLOUSE)
p.HEADS["ravan_bare_rl"] = head_ravan_bare
p.CAST["sita_rl"] = (SITA_SKIN, SITA_SARI, SITA_BLOUSE)
p.HEADS["sita_rl"] = head_sita
p.WOMEN.add("sita_rl")
hp.KINGS.update({"ravan_rl", "ravan_bare_rl"})

SIDES = ((1, -1), (2, -1), (3, -1), (4, -1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1))

STAND = ((-126, -570), (-110, -464), (126, -570), (110, -464))
CROWN_ON = ((-150, -720), (-62, -850), (150, -720), (62, -850))       # both hands at the crown
CROWN_LOW = ((-140, -590), (-52, -540), (140, -590), (52, -540))      # crown held before the chest
HUG = ((-126, -570), (-110, -464), (170, -640), (236, -668))          # right arm out to a shoulder
REACH = ((-126, -570), (-110, -464), (190, -660), (300, -690))
PROUD = ((-176, -580), (-84, -470), (176, -580), (84, -470))
CHEER = ((-130, -780), (-120, -950), (130, -780), (120, -950))
CHEER2 = ((-150, -700), (-170, -860), (150, -700), (170, -860))
CZ_ROBES = ((hexc("#7AD0B0"), hexc("#2A8A6A"), hexc("#0C3A2C")), (hexc("#F8A0B0"), hexc("#C84A68"), hexc("#541426")),
            (hexc("#8AB8F0"), hexc("#3468B0"), hexc("#122A52")), (hexc("#FFD07A"), hexc("#D8842A"), hexc("#5E300A")))
SWORD = ((-140, -580), (-90, -470), (150, -640), (150, -790))


def ravan(ctx, x, s, t, mood="firm", joints=None, kinds=("relaxed", "relaxed"), flip=False, down=False, feet=FG, bows=None,
          bare=False, front=None, calm=()):
    """Das sir. bows = {(k, side): 0..1} tips single heads forward; bare = the main head without its crown."""
    bows = bows or {}
    ctx.save()
    ctx.translate(x, feet + (226 * s if down else 0))
    ctx.scale(-s if flip else s, s)
    for k, side in sorted(SIDES, key=lambda q: -q[0]):
        b = bows.get((k, side), 0.0)
        ctx.save()
        ctx.translate(side * (78 + 74 * (k - 1)), -800 + 26 * k + 70 * b)
        ctx.rotate(side * (0.05 * k + 0.55 * b) + 0.015 * math.sin(t * 1.4 + k))
        sc = 0.80 - 0.035 * k
        ctx.scale(sc, sc * (1 - 0.10 * b))
        p.face(ctx, t + k * 0.37, "ravan_side_rl", "sad" if b > 0.4 else mood)
        ctx.restore()
    ctx.restore()
    if front is None and kinds == (None, None):
        front = lambda c: m.joined_hands(c, 0, joints[1][1] - 10, RAVAN_SKIN, 1.1)  # noqa: E731
    purush(ctx, x, feet, s, t, "ravan_bare_rl" if bare else "ravan_rl", mood=mood, joints=joints, kinds=kinds, flip=flip, down=down,
           front=front)


def person(who, robe, border):
    def draw(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False, feet=FG, down=False):
        purush(ctx, x, feet, s, t, who, mood=mood, robe=robe, border=border, joints=joints, kinds=kinds, flip=flip, down=down)
    return draw


kumbha = person("kumbha_rl", KU_ROBE, GOLD_L)
meghnad = person("meghnad_rl", MEGHNAD_ROBE, GOLD_L)
vibhishan = person("vibhishan_rl", VI_ROBE, hexc("#B8281E"))


def head_nagrik(ctx, t, i=0):
    """A citizen of Lanka: a wound turban in his own colour and a moustache."""
    _moustache(ctx, big=0.8)
    hi, _, lo = CZ_ROBES[(i + 1) % 4]
    form(ctx, [(-56, -24), (-62, -64), (-34, -98), (4, -106), (42, -92), (62, -58), (56, -24), (30, -42), (0, -46), (-30, -42)],
         hi, lo, (-50, -100), (50, -20), k=0.18, w=1.4)
    for k in range(3):
        line(ctx, [(-50, -44 - 14 * k), (0, -58 - 14 * k), (50, -40 - 16 * k)], lo, 3, 0.6)
    circle(ctx, 0, -74, 8, GOLD_L)


for _i in range(4):
    p.CAST[f"nagrik{_i}_rl"] = (p.CAST[f"yoddha{_i % 3}"][0], p.SARI, p.BLOUSE)
    p.HEADS[f"nagrik{_i}_rl"] = lambda c, t, i=_i: head_nagrik(c, t, i)


def citizen(ctx, i, x, s, t, mood="joy", joints=None, kinds=("open", "open"), flip=False, feet=FG, down=False):
    purush(ctx, x, feet, s, t, f"nagrik{i}_rl", mood=mood, robe=CZ_ROBES[i], border=GOLD_L, joints=joints, kinds=kinds, flip=flip, down=down)


def scholar(c, t):
    """Veena across the body with both hands on it."""
    veena(c)
    for (hx, hy), d in ((VEENA[1], -1), (VEENA[3], 1)):
        m.hand(c, hx, hy + 5 * math.sin(t * 7 + d), 0.4 * d, RAVAN_SKIN, "relaxed", 1.0, d)


def sita(ctx, x, s, t, mood="calm", flip=False, feet=FG):
    p.maa(ctx, x, feet, s, t, pose="stand", who="sita_rl", mood=mood, flip=flip, joints=NAMASTE, kinds=(None, None),
          front=lambda c: m.joined_hands(c, 0, -616, SITA_SKIN, 1.0))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w, hgt = 320 * s * wide, 1080 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - hgt, 2 * w, hgt + 60))


def crown_at(c, y, sc=1.0):
    """Ravan's crown, band centred on (0, y) in rig units."""
    c.save()
    c.translate(0, y)
    c.scale(sc, sc)
    c.translate(0, 46)
    mukut(c, h=150, stone="#D81E24")
    c.restore()


def sword(c):
    wx, wy = SWORD[3]
    c.save()
    c.translate(wx, wy)
    c.rotate(0.14)
    form(c, [(-13, -30), (-17, -250), (4, -330), (17, -250), (13, -30)], hexc("#FFFFFF"), hexc("#7A8698"), (-16, 0), (16, 0), k=0.05, w=1.4)
    form(c, [(-46, -34), (46, -34), (40, -16), (-40, -16)], GOLD_L, GOLD_D, (0, -34), (0, -16), k=0.1, w=1.2)
    form(c, [(-9, -16), (9, -16), (9, 46), (-9, 46)], hexc("#8A2A1A"), hexc("#3A0E08"), (-9, 0), (9, 0), k=0.05, w=1)
    c.restore()


# ============================================================ paper worlds
def sagar_tat(ctx, tq):
    """Dawn on the southern shore: teal waves, the setu of stones running out toward Lanka, palms, banners."""
    pc.paper_sky(ctx, ("#2E5A8A", "#6FA0BC", "#F0C49A", "#FFE0A8"), seed=201, top=140, span=860)
    pc.rays(ctx, 540, 960, 24, 1500, "#FFD27A", "#FFF2CC", rot=tq * 0.06, a=0.28)
    glow(ctx, 540, 960, 520, GOLD_A, 0.5)
    pc.disc(ctx, 540, 960, 120, "#FFE08A")
    for k in range(3):
        cx = (k * 430 + tq * 18) % (W + 400) - 200
        for j in range(3):
            pc.disc(ctx, cx + 62 * j, 560 + 80 * (k % 2) - 16 * (j % 2), 42, "#FFF4E4", a=0.9, lift=4)
    for k, c in enumerate(("#3E9AAC", "#2A7E98", "#1C6484")):
        pc.torn_layer(ctx, 1040 + 95 * k + 7 * math.sin(tq * 2 + k), c, seed=202 + k, amp=11, wave=0.02, jag=3, shadow=0.22)
    r = random.Random(205)
    for k in range(16):                                      # the setu, stones shrinking toward the horizon
        u = k / 15
        x, y, w = lerp(1000, 620, u), lerp(1390, 1050, u ** 0.8), lerp(120, 22, u)

        def stone(sh, x=x, y=y, w=w):
            ctx.save()
            ctx.translate(x, y)
            ctx.scale(1, 0.42)
            ctx.arc(0, 0, w, 0, math.tau)
            ctx.restore()
            ctx.set_source_rgba(0.02, 0.08, 0.12, 0.4) if sh else ctx.set_source_rgb(*mix(hexc("#C8B08A"), hexc("#8A7660"), r.random()))
            ctx.fill()
        _paper(ctx, stone, 3, 6)
    pc.torn_layer(ctx, 1400, "#E8C88A", seed=207, amp=20, jag=5, shadow=0.3)
    for x, lean, h in ((60, 0.16, 640), (1030, -0.14, 580)):
        top = (x + h * lean, 1430 - h)
        m.tube(ctx, [(x, 1440), (x + h * lean * 0.4, 1430 - h * 0.5), top], [24, 18, 13], (hexc("#A87848"), hexc("#74482A"), hexc("#34200E")), layers=8)
        for j in range(7):
            an = math.pi * (0.98 + 0.175 * j) + 0.05 * math.sin(tq * 2 + j)
            ex, ey = top[0] + 210 * math.cos(an), top[1] + 120 * math.sin(an) + 70
            form(ctx, [top, ((top[0] + ex) / 2, (top[1] + ey) / 2 - 56), (ex, ey), ((top[0] + ex) / 2, (top[1] + ey) / 2 - 16)],
                 hexc("#6EB04A"), hexc("#20541E"), top, (ex, ey), k=0.16, w=1.2)
    pc.torn_layer(ctx, 1590, "#C89A5A", seed=208, amp=10, jag=5, shadow=0.35)


def ashok_vatika(ctx, tq):
    """Ashok Vatika: deep green grove, trees heavy with orange-red blossom, a path of light opening on the right."""
    pc.paper_sky(ctx, ("#1E5A4A", "#3E8A62", "#A8CC7A", "#FFF0B0"), seed=211, top=100, span=900)
    glow(ctx, 860, 900, 620, hexc("#FFF2B0"), 0.8)
    pc.rays(ctx, 860, 900, 20, 1300, "#FFF6CC", "#FFE48A", rot=tq * 0.08, a=0.26)
    pc.torn_layer(ctx, 1080, "#4E9A5A", seed=212, amp=44, wave=0.006, jag=4, shadow=0.2)
    r = random.Random(213)
    for x, base, h, w in ((330, 1240, 560, 34), (1010, 1250, 600, 38), (70, 1360, 740, 54)):
        m.tube(ctx, [(x, base + 60), (x + 14, base - h * 0.5), (x - 6, base - h)], [w * 1.3, w, w * 0.7],
               (hexc("#8A6040"), hexc("#5A3820"), hexc("#24140A")), layers=8)
        for k in range(11):
            pc.disc(ctx, x + r.uniform(-190, 190), base - h + r.uniform(-150, 110) + 4 * math.sin(tq * 2 + k), r.uniform(56, 92),
                    ("#2E7A3E", "#1E6034", "#4A9A4A")[k % 3], lift=6)
        for k in range(16):
            fx, fy = x + r.uniform(-200, 200), base - h + r.uniform(-160, 150)
            circle(ctx, fx, fy, 17, hexc("#A8280E"))
            circle(ctx, fx - 2, fy - 3, 13, hexc("#FF7A2A") if k % 2 else hexc("#FFA83A"))
    pc.torn_layer(ctx, 1330, "#3A8048", seed=214, amp=16, jag=5, shadow=0.3)

    def path(sh):
        ctx.move_to(780, 1330)
        ctx.curve_to(720, 1440, 420, 1560, 260, 2000)
        ctx.line_to(1100, 2000)
        ctx.curve_to(1000, 1600, 960, 1440, 930, 1330)
        ctx.close_path()
        ctx.set_source_rgba(0.02, 0.1, 0.04, 0.3) if sh else ctx.set_source_rgb(*hexc("#F0DC9A"))
        ctx.fill()
    _paper(ctx, path, 5, 6)


def aangan(ctx, tq):
    """A lamp-lit inner courtyard of Lanka at evening: plum sky, coral walls with niches, marigold garlands, a rangoli floor."""
    pc.paper_sky(ctx, ("#1E1440", "#4A2460", "#8A3A6A", "#E07A5A"), seed=221, top=100, span=760)
    r = random.Random(222)
    for k in range(26):
        circle(ctx, r.uniform(0, W), r.uniform(160, 560), r.uniform(1.6, 3.6), (1, 0.95, 0.8), 0.5 + 0.5 * math.sin(tq * 3 + k))
    pc.disc(ctx, 190, 480, 66, "#FFF0C8")

    def wall(sh):
        ctx.move_to(-700, 1560)
        ctx.line_to(-700, 760)
        for k in range(-5, 14):
            ctx.arc(k * 120 + 60, 760, 60, math.pi, 0)
        ctx.line_to(1780, 1560)
        ctx.close_path()
        ctx.set_source_rgba(0.1, 0.02, 0.05, 0.45) if sh else ctx.set_source_rgb(*hexc("#C85A48"))
        ctx.fill()
    _paper(ctx, wall)
    rgba(ctx, hexc("#FFC86A"))
    ctx.rectangle(-700, 800, 2480, 14)
    ctx.fill()
    for cx in (110, 395, 685, 970):
        def niche(sh, cx=cx):
            ctx.move_to(cx - 92, 1400)
            ctx.line_to(cx - 92, 1010)
            ctx.curve_to(cx - 92, 910, cx - 20, 900, cx, 860)
            ctx.curve_to(cx + 20, 900, cx + 92, 910, cx + 92, 1010)
            ctx.line_to(cx + 92, 1400)
            ctx.close_path()
            ctx.set_source_rgba(0.1, 0.02, 0.05, 0.5) if sh else ctx.set_source_rgb(*hexc("#6A1E3A"))
            ctx.fill()
        _paper(ctx, niche, 5, 6)
        glow(ctx, cx, 1080, 170, hexc("#FFB24A"), 0.6 + 0.1 * math.sin(tq * 9 + cx))
        p.diya(ctx, cx, 1130, 0.8, tq, halo=0.5, seed=cx)
    for k in range(5):                                       # marigold swags
        x0 = -40 + 232 * k
        for j in range(15):
            u = j / 14
            gx, gy = x0 + 232 * u, 830 + 74 * math.sin(math.pi * u) + 3 * math.sin(tq * 2 + k)
            circle(ctx, gx, gy, 12, hexc("#A84A0A"))
            circle(ctx, gx - 1, gy - 2, 9.5, hexc("#FFA21E") if j % 2 else hexc("#FFD24A"))
    pc.torn_layer(ctx, 1420, "#E8B888", seed=223, amp=6, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1590, "#B8745A", seed=224, amp=6, jag=4, shadow=0.35)
    ctx.save()
    ctx.translate(540, 1740)
    ctx.scale(1, 0.32)
    for rr, n, c in ((330, 24, "#FFF2D0"), (240, 16, "#F0566A"), (150, 12, "#FFC83A")):
        for k in range(n):
            an = k * math.tau / n + tq * 0.02
            circle(ctx, rr * math.cos(an), rr * math.sin(an), 26, hexc(c))
    ctx.restore()


def shayan_raat(ctx, tq, dawn=0.0):
    """Ravan's chamber at night: indigo walls, one great cusped window over sleeping Lanka and a huge moon, blowing curtains."""
    ctx.set_source_rgb(*hexc("#1C1640"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()

    def window():
        ctx.move_to(130, 1330)
        ctx.line_to(130, 800)
        for x0, y0, x1, y1 in ((130, 800, 250, 640), (250, 640, 390, 540), (390, 540, 540, 450), (540, 450, 690, 540), (690, 540, 830, 640),
                               (830, 640, 950, 800)):
            ctx.curve_to(x0, y0 - 70 if x0 < 540 else y0, x1 - (50 if x0 < 540 else -20), y1, x1, y1)
        ctx.line_to(950, 1330)
        ctx.close_path()

    def frame(sh):
        window()
        ctx.set_source_rgba(0, 0, 0, 0.5) if sh else ctx.set_source_rgb(*GOLD_D[:3])
        ctx.set_line_width(64)
        ctx.stroke()
    _paper(ctx, frame)
    ctx.save()
    window()
    ctx.clip()
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), dawn) for a, b in zip(("#0A1030", "#182458", "#2C3C7C", "#4A5A9A"),
                                                                       ("#3A2A5A", "#8A4A6A", "#E08A5A", "#FFD08A"))), seed=251, top=460, span=700)
    glow(ctx, 700, 760, 340, (0.9, 0.95, 1), 0.5)
    pc.disc(ctx, 700, 760, 120, "#F6F0DC")
    for x, w, h in ((200, 70, 210), (320, 84, 310), (450, 74, 240), (610, 80, 270), (760, 70, 200), (880, 84, 290)):
        tower(ctx, x, 1340, w, h, tq, seed=x, shade=0.85 - 0.3 * dawn)
    ctx.restore()
    window()
    rgba(ctx, GOLD_L)
    ctx.set_line_width(10)
    ctx.stroke()
    for d in (-1, 1):                                        # curtains breathing in the night wind
        x0 = 540 + d * 560
        sw = 26 * math.sin(tq * 1.8 + d)
        form(ctx, [(x0, 330), (x0 - d * 190, 330), (x0 - d * (150 + sw), 760), (x0 - d * (210 + sw), 1200), (x0 - d * (120 + sw), 1500), (x0, 1500)],
             hexc("#8A2448"), hexc("#34081E"), (x0 - d * 200, 0), (x0, 0), k=0.12, w=2)
    ctx.rectangle(-900, 296, W + 1800, 44)
    rgba(ctx, GOLD_D)
    ctx.fill()
    pc.torn_layer(ctx, 1470, "#3A2A5C", seed=252, amp=6, jag=4, shadow=0.4)
    pc.torn_layer(ctx, 1600, "#241A40", seed=253, amp=6, jag=4, shadow=0.4)
    p.diya(ctx, 130, 1560, 1.0, tq, wind=0.3, halo=0.6, seed=4)


def granth_kaksh(ctx, tq):
    """The scholar's hall: warm sandalwood shelves packed with tied palm-leaf manuscripts, sunbeams, a carpet."""
    ctx.set_source_rgb(*hexc("#E8B870"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    pc.rays(ctx, 540, 860, 26, 1600, "#FFE6A0", "#F4C87A", rot=tq * 0.07, a=0.55)
    r = random.Random(261)
    for sx in (-60, 800):
        def case(sh, sx=sx):
            ctx.rectangle(sx, 520, 340, 960)
            ctx.set_source_rgba(0.2, 0.08, 0.02, 0.4) if sh else ctx.set_source_rgb(*hexc("#7A4420"))
            ctx.fill()
        _paper(ctx, case)
        for row in range(6):
            y = 560 + 152 * row
            rgba(ctx, hexc("#3E1E0C"))
            ctx.rectangle(sx + 20, y, 300, 118)
            ctx.fill()
            for k in range(4):                               # bundles with coloured cloth and a string
                bx, bw = sx + 26 + 73 * k, 66
                hh = r.uniform(60, 104)
                c = hexc(("#E8442E", "#F2A81E", "#2E8A7A", "#F4E2B8", "#8A3A8E")[r.randrange(5)])
                form(ctx, [(bx, y + 118), (bx, y + 118 - hh), (bx + bw, y + 118 - hh), (bx + bw, y + 118)], c, mix(c, (0.1, 0.03, 0), 0.5),
                     (bx, 0), (bx + bw, 0), k=0.05, w=1.2)
                line(ctx, [(bx, y + 118 - hh * 0.5), (bx + bw, y + 118 - hh * 0.5)], hexc("#FFF2D0"), 4)
    pc.torn_layer(ctx, 1470, "#B8743A", seed=262, amp=6, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1580, "#8A2A3A", seed=263, amp=6, jag=4, shadow=0.35)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: Ravan's grave face; ZIDD: Sita Mata in a paper sun; WAPAS: Ashok Vatika; TO KYA: push into his eyes."""

    def beats(self, d):
        return {"z": self.cue("ZIDD", d * 0.35), "w": self.cue("WAPAS", d * 0.50), "q": self.cue("TO KYA", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["z"], "ghanti"), (b["w"], "shimmer"), (b["q"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["z"]:
            ctx.save()
            pc.cam(ctx, 540, head_y(1.15) + 60, lerp(1.62, 1.40, _ease(tq / b["z"])), k=1.0, ay=1040)
            swarna_lanka(ctx, tq, dusk=1.0)
            piece(ctx, lambda: ravan(ctx, 540, 1.15, tq, mood="firm"), 540, tq, s=1.15, wide=1.6, seed=2)
            ctx.restore()
            pc.bits(ctx, tq, n=20, seed=3, cols=("#FFD86A", "#FFA21E", "#E8401A"), fall=-90, size=(4, 9))
            pc.label(ctx, 540, 330, ["AGAR", "RAVAN..."], t + 0.3, red=("RAVAN...",), size=118, seed=1)
            pc.label(ctx, 540, 478, ["EK", "ALAG", "NAZARIYA"], t + 0.3, size=66, bg="#FFF2D0", seed=4)
        elif tq < b["w"]:
            u = tq - b["z"]
            pop = _ease((u + 0.1) / 0.35)
            ctx.save()
            pc.cam(ctx, 540, 960, lerp(1.0, 1.08, clamp(u / 1.2)), k=0.0)
            swarna_lanka(ctx, tq, dusk=0.8)
            glow(ctx, 800, 730, 420 * pop, GOLD_A, 0.6)
            pc.disc(ctx, 800, 730, 234 * pop + 1, "#FFE08A")
            ctx.save()
            ctx.arc(800, 730, 230 * pop + 1, 0, math.tau)
            ctx.clip()
            pc.rays(ctx, 800, 730, 18, 320, "#FFD05A", "#FFF0C0", rot=tq * 0.3)
            sita(ctx, 800, 0.92, tq, mood="calm", feet=1440)
            ctx.restore()
            piece(ctx, lambda: ravan(ctx, 330, 1.06, tq, mood="sad", feet=FG + 170), 330, tq, s=1.06, wide=1.6, feet=FG + 170, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["ZIDD", "CHHOD", "DETA"], u, red=("ZIDD",), size=112, seed=2)
            pc.tear_in(ctx, u, col="#2A1040")
        elif tq < b["q"]:
            u = tq - b["w"]
            ctx.save()
            pc.cam(ctx, 540, 1040, lerp(1.0, 1.12, clamp(u / 2.2)), k=0.1)
            ashok_vatika(ctx, tq)
            sx = lerp(590, 760, _ease(u / 1.9))
            glow(ctx, sx, 1000, 420, hexc("#FFF2B0"), 0.6)
            bow = _ease(u / 0.8)
            piece(ctx, lambda: ravan(ctx, 250, 0.84, tq, mood="calm", joints=NAMASTE, kinds=(None, None), down=True, bows={k: 0.7 * bow for k in SIDES}),
                  250, tq, s=0.84, wide=1.6, seed=2)
            piece(ctx, lambda: sita(ctx, sx, 1.02, tq, mood="calm"), sx, tq, s=1.02, seed=8)
            pc.bits(ctx, tq, n=26, seed=9, cols=("#FF7A2A", "#FFD24A", "#FFF2D0"), fall=140)
            ctx.restore()
            pc.label(ctx, 540, 330, ["MATA", "KO", "LAUTA", "DETA"], u, red=("LAUTA",), size=102, seed=3)
            pc.tear_in(ctx, u, col="#1E5A4A")
        else:
            u = tq - b["q"]
            ctx.save()
            pc.cam(ctx, 540, head_y(1.15) + 20, lerp(2.0, 2.35, _ease(u / 0.9)), k=1.0, ay=1030)
            swarna_lanka(ctx, tq, dusk=1.0)
            piece(ctx, lambda: ravan(ctx, 540, 1.15, 0.4 + u, mood="sad"), 540, tq, s=1.15, wide=1.6, seed=2)
            ctx.restore()
            pc.pulse(ctx, u / 0.7, a=0.5)
            pc.label(ctx, 540, 330, ["TO", "KYA", "HOTA?"], u, red=("HOTA?",), size=128, seed=5)
            pc.tear_in(ctx, u, col="#2A1040")
        pc.grain(ctx)


class Ehsaas(Cued):
    """Ravan small before a moonlit window; EHSAAS: close, he lifts the crown off and lowers it."""

    def beats(self, d):
        return {"e": self.cue("EHSAAS", d * 0.5)}

    def events(self, d):
        return [(0.02, "whoosh"), (self.beats(d)["e"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["e"]:
            pc.cam(ctx, 540, 1000, lerp(1.0, 1.14, clamp(tq / b["e"])), k=0.1)
            shayan_raat(ctx, tq)
            piece(ctx, lambda: ravan(ctx, 500, 0.92, tq, mood="sad", feet=1690), 500, tq, s=0.92, wide=1.6, feet=1690, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["AAKHIRI", "PAL"], t - 0.1, red=("AAKHIRI",), size=116, seed=6)
        else:
            u = tq - b["e"]
            q = clamp(u / max(0.5, d - b["e"]))
            reach, low = _ease((q + 0.12) / 0.25), _ease((q - 0.2) / 0.5)
            jj = jl(jl(STAND, CROWN_ON, reach), CROWN_LOW, low)
            off = q >= 0.18
            pc.cam(ctx, 540, lerp(head_y(1.1) + 60, 1010, low), lerp(1.40, 1.2, low), k=1.0, ay=1030)
            shayan_raat(ctx, tq, dawn=0.6 * low)
            glow(ctx, 540, 900, 700, GOLD_A, 0.3 * low)

            def crown(c):
                if off:
                    crown_at(c, lerp(-850, -575, low))
            piece(ctx, lambda: ravan(ctx, 540, 1.1, tq, mood="sad", joints=jj, kinds=("fist", "fist"), bare=off, front=crown,
                                     bows={k: 0.35 * low for k in SIDES}), 540, tq, s=1.1, wide=1.5, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["EHSAAS", "HO", "JAATA"], u, red=("EHSAAS",), size=112, seed=7)
            pc.tear_in(ctx, u, col="#182458")
        pc.tear_in(ctx, t, col="#2A1040")
        pc.grain(ctx)


class Keemat(Cued):
    """KUMBHAKARNA stands in the battle dusk; MEGHNAD beside him; KI JAAN: both fade to scraps, Ravan's hand stays out."""

    def beats(self, d):
        return {"m": self.cue("MEGHNAD", d * 0.46), "j": self.cue("KI JAAN", d * 0.68)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["m"], "thud"), (b["j"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["m"]:
            pc.cam(ctx, 560, 1000, lerp(1.04, 1.2, clamp(tq / b["m"])), k=0.2)
            ranbhoomi(ctx, tq)
            piece(ctx, lambda: kumbha(ctx, 560, 1.28, tq, mood="firm", feet=FG + 90), 560, tq, s=1.28, enter=-0.2, side=1, feet=FG + 90, seed=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BHAI", "KUMBHAKARNA"], t - 0.1, red=("KUMBHAKARNA",), size=98, seed=8)
        elif tq < b["j"]:
            u = tq - b["m"]
            pc.cam(ctx, 500, 1000, lerp(1.22, 1.32, clamp(u / 1.2)), k=0.3)
            ranbhoomi(ctx, tq)
            piece(ctx, lambda: kumbha(ctx, 830, 1.02, tq, mood="firm", feet=1600), 830, tq, s=1.02, feet=1600, seed=6)
            piece(ctx, lambda: meghnad(ctx, 440, 1.10, tq, mood="firm"), 440, tq, s=1.10, enter=b["m"] - 0.2, side=-1, seed=7)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BETA", "MEGHNAD"], u, red=("MEGHNAD",), size=112, seed=9)
            pc.tear_in(ctx, u, col="#6A1A18")
        else:
            u = tq - b["j"]
            fade = clamp((u - 0.1) / 0.9)
            pc.cam(ctx, 540, 1060, lerp(1.0, 1.1, clamp(u / 1.5)), k=0.0)
            ranbhoomi(ctx, tq)
            for fn, x, s, ft in ((kumbha, 850, 0.98, 1560), (meghnad, 640, 0.88, 1620)):
                piece(ctx, lambda fn=fn, x=x, s=s, ft=ft: fn(ctx, x, s, tq, mood="sad", feet=ft - 60 * fade), x, tq, s=s, feet=ft - 60 * fade, a=1 - 0.92 * fade,
                      seed=6)
            pc.bits(ctx, tq, n=int(46 * fade), seed=12, cols=("#A77BD0", "#8A3A4A", "#F3CD72"), fall=-240, size=(7, 15), y0=600, y1=1650)
            piece(ctx, lambda: ravan(ctx, 270, 1.0, tq, mood="cry", joints=jl(STAND, REACH, u / 0.4), kinds=("relaxed", "open"), bare=True), 270, tq, s=1.0,
                  wide=1.6, seed=2)
            ctx.restore()
            pc.pulse(ctx, u / 0.8, a=0.6)
            pc.label(ctx, 540, 330, ["GHAMAND", "KI", "KEEMAT"], u, red=("GHAMAND",), size=108, seed=10)
            pc.tear_in(ctx, u, col="#2A0A10")
        pc.tear_in(ctx, t, col="#1C1640")
        pc.grain(ctx)


class Lanka(Cued):
    """Red dusk drains out of the sky and Lanka stands whole and golden; its people throw their arms up."""

    def beats(self, d):
        return {"c": 0.22 * d}

    def events(self, d):
        return [(self.beats(d)["c"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        day = _ease((tq - 0.1) / (b["c"] + 0.5))
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.22, 1.0, _ease(tq / d)), k=0.0)
        swarna_lanka(ctx, tq, dusk=1 - day)
        for i, (x, s, ft) in enumerate(((170, 0.66, 1640), (905, 0.68, 1650), (400, 0.74, 1730), (690, 0.72, 1720))):
            up = 0.5 + 0.5 * math.sin(tq * 6 + 1.7 * i)
            piece(ctx, lambda i=i, x=x, s=s, ft=ft, up=up: citizen(ctx, i, x, s, tq + i, joints=jl(CHEER, CHEER2, up), feet=ft), x, tq, s=s, enter=0.12 * i,
                  side=-1 if x < 540 else 1, feet=ft, seed=20 + i)
        pc.bits(ctx, tq, n=36, seed=16, cols=("#FFD86A", "#F48FB1", "#FFF2D0"), fall=150)
        ctx.restore()
        pc.label(ctx, 540, 330, ["LANKA", "NA", "UJADTI"], t - 0.15, red=("LANKA",), size=116, seed=11)
        pc.tear_in(ctx, t, col="#6A1A18")
        pc.grain(ctx)


class Bhai(Cued):
    """Vibhishan is walking out; Ravan's hand stops him and he turns; CHHODKAR NA: the brothers shoulder to shoulder."""

    def beats(self, d):
        return {"n": self.cue("CHHODKAR", d * 0.52)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["n"]:
            q = clamp(tq / b["n"])
            pc.cam(ctx, 560, 1050, lerp(1.02, 1.14, q), k=0.2)
            aangan(ctx, tq)
            vx = lerp(930, 800, _ease((q - 0.45) / 0.5))
            piece(ctx, lambda: vibhishan(ctx, vx, 0.98, tq, mood="sad" if q < 0.5 else "hope", flip=q >= 0.5), vx, tq, s=0.98, seed=5)
            piece(ctx, lambda: ravan(ctx, 330, 1.0, tq, mood="sad", joints=jl(STAND, REACH, q / 0.4), kinds=("relaxed", "open"), bare=True), 330, tq, s=1.0,
                  wide=1.6, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RUKO,", "VIBHISHAN!"], t - 0.1, red=("VIBHISHAN!",), size=106, seed=12)
        else:
            u = tq - b["n"]
            pc.cam(ctx, 560, head_y(1.05) + 150, lerp(1.2, 1.32, clamp(u / 1.4)), k=0.8, ay=1050)
            aangan(ctx, tq)
            pc.rays(ctx, 560, 900, 20, 900, "#FFE08A", "#FFF4D0", rot=tq * 0.12, a=0.18)
            piece(ctx, lambda: ravan(ctx, 420, 1.05, tq, mood="smile", joints=HUG, kinds=("relaxed", "open"), bare=True), 420, tq, s=1.05, wide=1.6, seed=2)
            piece(ctx, lambda: vibhishan(ctx, 735, 1.04, tq, mood="smile", joints=NAMASTE, kinds=(None, None)), 735, tq, s=1.04, seed=5)
            pc.bits(ctx, tq, n=26, seed=11, cols=("#FFA21E", "#FFD24A", "#F0566A"), fall=130)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BHAI", "SAATH", "REHTA"], u, red=("SAATH",), size=112, seed=13)
            pc.tear_in(ctx, u, col="#4A2460")
        pc.tear_in(ctx, t, col="#FFE8B0")
        pc.grain(ctx)


class Yaad(Cued):
    """AHANKAR: the crowned Ravan, dark, struck out in red; BUDDHIMANI: the scholar with veena, people bowing."""

    def beats(self, d):
        k = self.cue("BUDDHIMANI", d * 0.55)
        return {"x": k * 0.62, "b": k}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["x"], "thud"), (b["x"] + 0.1, "thud"), (b["b"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["b"]:
            sx, sy = pc.shake(tq, b["x"], amp=18)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1050, lerp(1.06, 1.18, clamp(tq / b["b"])), k=0.1)
            lanka_sabha(ctx, tq, throne=False, red=1.0)
            throne(ctx, 540, 640, 470, 1560)
            piece(ctx, lambda: ravan(ctx, 540, 1.04, tq, mood="anger", joints=PROUD, kinds=("fist", "fist")), 540, tq, s=1.04, wide=1.5, seed=2)
            ctx.restore()
            if tq >= b["x"]:
                cross(ctx, tq - b["x"] + 0.08, y=1120)
            pc.label(ctx, 540, 330, ["AHANKAR", "SE", "NAHI"], t - 0.1, red=("NAHI",), size=112, seed=14)
        else:
            u = tq - b["b"]
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.1, clamp(u / 2)), k=0.0)
            granth_kaksh(ctx, tq)
            glow(ctx, 540, 900, 620, hexc("#FFF2B0"), 0.6)
            piece(ctx, lambda: ravan(ctx, 540, 1.02, tq, mood="smile", joints=VEENA, kinds=("relaxed", "relaxed"), bare=True, front=lambda c: scholar(c, tq),
                                     feet=1600), 540, tq, s=1.02, wide=1.5, feet=1600, seed=2)
            for i, (x, fl) in enumerate(((150, False), (930, True))):
                piece(ctx, lambda i=i, x=x, fl=fl: citizen(ctx, i, x, 0.80, tq + i, mood="smile", joints=NAMASTE, kinds=(None, None), down=True, flip=fl, feet=1660),
                      x, tq, s=0.80, enter=b["b"] - 0.1 + 0.12 * i, side=-1 if x < 540 else 1, feet=1660, tall=1.2, seed=20 + i)
            pc.bits(ctx, tq, n=24, seed=17, cols=("#FFFFFF", "#FFD24A", "#F48FB1"), fall=120)
            ctx.restore()
            pc.label(ctx, 540, 330, ["BUDDHIMANI", "SE", "YAAD"], u, red=("BUDDHIMANI",), size=102, seed=15)
            pc.tear_in(ctx, u, col="#3A0606")
        pc.tear_in(ctx, t, col="#8A3A6A")
        pc.grain(ctx)


def _half(ctx, tq, right, fn):
    """Clip fn to one side of a jagged paper tear down the middle."""
    r = random.Random(241)
    pts = [(560 - 40 * math.sin(i * 0.5) + r.uniform(-14, 14), -60 + 60 * i) for i in range(35)]
    ctx.save()
    if right:
        for dx, c in ((-16, (0.04, 0.02, 0.02, 0.5)), (-8, (*pc.PAPER, 1))):
            ctx.move_to(W + 60, -60)
            for x, y in pts:
                ctx.line_to(x + dx, y)
            ctx.line_to(W + 60, H + 80)
            ctx.close_path()
            ctx.set_source_rgba(*c)
            ctx.fill()
    ctx.move_to(W + 60 if right else -60, -60)
    for x, y in pts:
        ctx.line_to(x, y)
    ctx.line_to(W + 60 if right else -60, H + 80)
    ctx.close_path()
    ctx.clip()
    fn()
    ctx.restore()


class Sawaal(Cued):
    """Left: Ravan bowed at dawn; YA YEH: the right half rips open on Ravan charging in battle. Two fates, one question."""

    def beats(self, d):
        return {"k": self.cue("KYA RAVAN", d * 0.2), "y": self.cue("YA YEH", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["y"], "boom"), (b["y"] + 0.55, "ghanti")]

    def left(self, ctx, tq, x, s):
        sagar_tat(ctx, tq)
        glow(ctx, x, 1000, 520, GOLD_A, 0.4)
        piece(ctx, lambda: ravan(ctx, x, s, tq, mood="calm", joints=NAMASTE, kinds=(None, None), bare=True,
                                 bows={q: 0.45 + 0.15 * math.sin(tq * 2 + q[0]) for q in SIDES}), x, tq, s=s, wide=1.6, seed=2)
        pc.bits(ctx, tq, n=16, seed=17, fall=110)

    def right(self, ctx, tq, x, s):
        ranbhoomi(ctx, tq)
        ln = 0.5 + 0.5 * math.sin(tq * 5)
        jj = jl(SWORD, ((-140, -580), (-90, -470), (158, -650), (150, -790)), ln)
        piece(ctx, lambda: ravan(ctx, x, s, tq, mood="anger", joints=jj, kinds=("fist", "fist"), front=sword), x, tq, s=s, wide=1.6, tall=1.15, seed=3)
        pc.bits(ctx, tq, n=24, seed=18, cols=("#FFA21E", "#E8401A", "#FFD86A"), fall=-170, size=(4, 9))

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["y"]
        if u < 0:
            ctx.save()
            pc.cam(ctx, 540, 1040, lerp(1.04, 1.16, clamp(tq / b["y"])), k=0.1)
            self.left(ctx, tq, 540, 1.04)
            ctx.restore()
            if tq < b["k"] - 0.1:
                pc.label(ctx, 540, 330, ["AAPKO", "KYA", "LAGTA", "HAI?"], t - 0.05, red=("AAPKO",), size=94, seed=22)
            pc.label(ctx, 540, 330, ["KISMAT", "BADALTI?"], tq - b["k"] + 0.1, red=("BADALTI?",), size=116, seed=19)
        else:
            sx, sy = pc.shake(tq, b["y"], amp=20)
            z = lerp(1.0, 1.06, clamp(u / 1.6))
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1000, z, k=0.0)
            _half(ctx, tq, False, lambda: self.left(ctx, tq, 270, 0.96))
            slide = (1 - _ease(u / 0.35)) * 620
            ctx.translate(slide, 0)
            _half(ctx, tq, True, lambda: self.right(ctx, tq, 800, 0.96))
            ctx.restore()
            pc.pulse(ctx, u / 0.7, a=0.5)
            pc.label(ctx, 285, 330, ["BADAL", "SAKTA?"], u + 0.3, red=("BADAL",), size=78, seed=20)
            pc.label(ctx, 800, 440, ["LIKHA", "THA?"], u - 0.2, red=("LIKHA",), size=88, seed=21, rot=0.03)
        pc.tear_in(ctx, t, col="#E8B870")
        pc.grain(ctx)


SCENES = [Hook, Ehsaas, Keemat, Lanka, Bhai, Yaad, Sawaal]
SCENE_CLASSES = {"hook": Hook, "ehsaas": Ehsaas, "keemat": Keemat, "lanka": Lanka, "bhai": Bhai, "yaad": Yaad, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Agar Ravan Sita Mata Ko Lauta Deta To Kya Hota? #shorts",
        "Kya Ravan Apni Kismat Badal Sakta Tha? #shorts",
        "Yuddh Se Pehle Ravan Maan Jaata To Kya Hota? #shorts",
    ],
    "thumb_text": "AGAR LAUTA DETA?",
    "queries": ["agar ravan sita ko lauta deta", "ravan sita mata", "ravan ki kismat"],
    "description": (
        "Agar Ravan yuddh se pehle Sita Mata ko lauta deta, to kya hota? Ek alag nazariya.\n"
        "Kya Ravan ki kismat badal sakti thi, ya sab pehle se likha tha?\n\n"
        "Sochiye, agar aakhiri pal mein Ravan ko ehsaas ho jaata ki uska ghamand Kumbhakarna aur Meghnad ko chheen lega. "
        "Vibhishan bhai ko chhodkar na jaate, aur duniya Ravan ko uski buddhimani se yaad karti.\n\n"
        "Dhyan dein: yeh ek kalpana hai, granth ki katha nahi. Valmiki Ramayan (Yuddha Kand, Sarga 9 aur 16) mein Vibhishan Ravan ko "
        "Sita Mata ko lautane ki salah dete hain, par Ravan nahi maanta aur Vibhishan use chhodkar chale jaate hain.\n\n"
        "Aapko kya lagta hai? Comment mein likhiye."
    ),
    "tags": ["ravan", "sita mata", "agar ravan sita ko lauta deta", "ravan ki kismat", "vibhishan", "kumbhakarna", "meghnad", "lanka",
             "रावण", "सीता माता", "रामायण", "ramayan", "divya rahasya"],
    "hashtags": ["#Shorts", "#Ramayan", "#DivyaRahasya"],
    "pinned_comment": "Aapko kya lagta hai: Ravan apni kismat badal sakta tha, ya yeh sab pehle se likha tha? 🙏",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.02, k=0.0)
    swarna_lanka(ctx, tq, dusk=0.9)
    glow(ctx, 800, 775, 440, GOLD_A, 0.7)
    pc.disc(ctx, 800, 775, 239, "#FFE08A")
    ctx.save()
    ctx.arc(800, 775, 235, 0, math.tau)
    ctx.clip()
    pc.rays(ctx, 800, 775, 18, 320, "#FFD05A", "#FFF0C0")
    sita(ctx, 800, 0.96, tq, mood="calm", feet=1515)
    ctx.restore()
    piece(ctx, lambda: ravan(ctx, 330, 1.12, tq, mood="sad", feet=FG + 340), 330, 0.0, s=1.12, wide=1.6, feet=FG + 340, seed=2)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    for s, y, size, c, sw in (("AGAR", 200, 180, (1, 1, 1), 18), ("LAUTA DETA?", 400, 210, GOLD_A, 22)):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
