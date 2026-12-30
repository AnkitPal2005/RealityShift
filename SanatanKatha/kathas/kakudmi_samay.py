"""Ek Gaana Suna, Yug Beet Gaye: Raja Kakudmi aur Revati (~35 s, 10 scenes). PAPER CUT-OUT, wonder palette.

Slot: Thu 31 Dec 2026. Script approved in chat 29 Dec 2026.

  1. hook    - A gandharva plays; rings of sound spread over violet clouds: how long is one song?
  2. saal    - Raja Kakudmi's face, suns and moons racing round him: crores of years
  3. safar   - The king and Revati ride a cloud up from their city, past the stars, to Brahmalok
  4. sangeet - Brahma's court, the song goes on; below, the earth spins day, night, day
  5. hansi   - The strings fall still; the king speaks; Brahma laughs
  6. yug     - 27 chaturyug: cities rise and fall like a flip-book under one sky
  7. naam    - The kings he had chosen crumble into scraps of paper
  8. laute   - They come home: roots and vines over what was their gate
  9. vivah   - Dwarka by the sea: Revati and Balaram
 10. sawaal  - The king looks at us: whom would you look for first?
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
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.kumbhakarna_neend import VEENA, brahma, lotus_seat, veena

# ============================================================ settings
TOPIC = "RAJA KAKUDMI REVATI BRAHMALOK EK GAANA 27 CHATURYUG BEET GAYE"
OUTPUTS = {"edge": "kakudmi_samay_short.mp4", "files": "kakudmi_samay_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 84
MUSIC_SEED = 3104
MUSIC_VOLUME = 0.14
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42
LENGTH_TEST_WORDS = 110


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Srimad Bhagavatam 9.3.29-32: Kakudmi takes Revati to Brahma to ask about a husband; Brahma is hearing music by the Gandharvas, "
    "so he waits; Brahma laughs and says twenty-seven chatur-yugas have passed (vedabase.io, read 29 Dec 2026).",
    "Srimad Bhagavatam 9.3.33-36: Brahma names Baladeva, and Kakudmi gives Revati to him (vedabase.io, read 29 Dec 2026).",
    "Note: 27 chatur-yugas x 43,20,000 years = 11.66 crore years, hence 'karodon saal'.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "A gandharva plays the veena on violet clouds, rings of sound spreading",
     "vo": [("open", [("एक गाना सुनने में,", "EK GAANA SUNNE MEIN,"), ("कितना समय लगता है?", "KITNA SAMAY LAGTA HAI?")], 0.12)]},
    {"key": "saal", "text": "", "visual": "Raja Kakudmi's wide eyes, suns and moons racing round him",
     "vo": [("punch", [("राजा ककुद्मी को लगे,", "RAAJA KAKUDMI KO LAGE,"), ("करोड़ों साल।", "KARODON SAAL.")], 0.14)]},
    {"key": "safar", "text": "", "visual": "The king and Revati ride a cloud past the stars to Brahmalok",
     "vo": [("tell", [("वे अपनी बेटी रेवती के लिए,", "WE APNI BETI REVATI KE LIYE,"), ("वर पूछने ब्रह्मलोक गए।", "VAR POOCHHNE BRAHMALOK GAYE.")], 0.10)]},
    {"key": "sangeet", "text": "", "visual": "Brahma's court, the song goes on; below, the earth spins day and night",
     "vo": [("warm", [("वहां संगीत चल रहा था।", "WAHAN SANGEET CHAL RAHA THA."), ("राजा ने सोचा,", "RAAJA NE SOCHA,"),
                      ("यह गीत खत्म हो जाए।", "YEH GEET KHATM HO JAAYE.")], 0.12)]},
    {"key": "hansi", "text": "", "visual": "The strings fall still; the king speaks; Brahma laughs",
     "vo": [("tell", [("गीत थमा।", "GEET THAMA."), ("राजा ने अपनी बात कही।", "RAAJA NE APNI BAAT KAHI."),
                      ("और ब्रह्मा जी हंस पड़े।", "AUR BRAHMA JI HANS PADE.")], 0.12)]},
    {"key": "yug", "text": "", "visual": "Cities rise and fall like a flip-book while the count runs to 27",
     "vo": [("awe", [("बोले, राजन,", "BOLE, RAAJAN,"), ("धरती पर सत्ताईस चतुर्युग बीत चुके हैं।", "DHARTI PAR SATTAAIS CHATURYUG BEET CHUKE HAIN.")], 0.14)]},
    {"key": "naam", "text": "", "visual": "The kings he had chosen crumble into scraps of paper",
     "vo": [("low", [("जिन्हें तुमने चुना था,", "JINHEN TUMNE CHUNA THA,"), ("अब उनका नाम भी नहीं बचा।", "AB UNKA NAAM BHI NAHI BACHA.")], 0.14)]},
    {"key": "laute", "text": "", "visual": "Home again: roots and vines over the gate of their city",
     "vo": [("low", [("पिता और बेटी लौटे।", "PITA AUR BETI LAUTE."), ("सब कुछ बदल चुका था।", "SAB KUCHH BADAL CHUKA THA.")], 0.12)]},
    {"key": "vivah", "text": "", "visual": "Dwarka by the sea: Revati and Balaram with his plough",
     "vo": [("warm", [("फिर रेवती का विवाह,", "PHIR REVATI KA VIVAAH,"), ("कृष्ण के भाई बलराम से हुआ।", "KRISHNA KE BHAI BALRAM SE HUA.")], 0.12)]},
    {"key": "sawaal", "text": "", "visual": "The king alone before a changed world, looking at us",
     "vo": [("ask", [("अगर आप लौटें,", "AGAR AAP LAUTEN,"), ("और सब बदल चुका हो,", "AUR SAB BADAL CHUKA HO,"),
                     ("तो सबसे पहले किसे ढूंढेंगे?", "TO SABSE PEHLE KISE DHOONDHENGE?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"KAKUDMI": GOLD_A, "REVATI": hexc("#FF9AC8"), "BRAHMA": GOLD_A, "SATTAAIS": hexc("#FF8A80"), "BALRAM": hexc("#82C4FF")})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast (keys suffixed _kk: CAST/HEADS are global)
KK_SKIN = (hexc("#F0C296"), hexc("#C48A5E"), hexc("#6C4224"))
KK_ROBE = (hexc("#FFB08A"), hexc("#D8502E"), hexc("#6A1808"))
RV_SKIN = (hexc("#FAD6B2"), hexc("#DCA67A"), hexc("#8A5636"))
RV_SARI = (hexc("#FF9CC6"), hexc("#D8347E"), hexc("#640A36"))
RV_BLOUSE = (hexc("#6AE0D0"), hexc("#12988C"), hexc("#04403E"))
GN_SKIN = (hexc("#FFE0A8"), hexc("#E0A860"), hexc("#8A5A22"))
GN_ROBE = (hexc("#A8E0FF"), hexc("#3E8AD8"), hexc("#143A74"))
BL_SKIN = (hexc("#FFF0E2"), hexc("#EAC8AC"), hexc("#9A7258"))
BL_ROBE = (hexc("#7EA6FF"), hexc("#2A4EC0"), hexc("#0C1A5A"))

p.MOODS.setdefault("hollow", (0.42, 0.0, 6.0, 0.0, 0.0, 2.4))


def head_kakudmi(ctx, t):
    """Raja Kakudmi: silver-streaked brown beard, curled moustache, a sun-crown with coral points."""
    hi, lo = hexc("#8A6A54"), hexc("#3A241A")
    for d in (-1, 1):
        form(ctx, [(d * 38, -36), (d * 54, -16), (d * 58, 26), (d * 48, 56), (d * 43, 14)], hi, lo, (-58, -36), (58, 56), w=1)
    form(ctx, [(-42, 6), (-41, 40), (-28, 70), (0, 92), (28, 70), (41, 40), (42, 6), (30, 29), (14, 43), (0, 46), (-14, 43), (-30, 29)],
         hi, lo, (-40, 8), (38, 90), k=0.15, w=1)
    for k in (-3, -1, 1, 3):
        line(ctx, [(k * 7, 54), (k * 5, 78 - abs(k) * 3)], hexc("#EDE4DC"), 2.2, 0.85)
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 21), (d * 30, 26), (d * 42, 14), (d * 38, 29), (d * 14, 32), (0, 29)], hi, lo, (0, 18), (0, 34), k=0.14, w=0.7)
        circle(ctx, d * 50, 26, 7, GOLD_L)
        gem(ctx, d * 50, 40, 5, hexc("#F06A4A"))
    m.fringe(ctx, hi, lo)
    for k in range(-3, 4):                                    # sun rays behind the crown
        an = -math.pi / 2 + k * 0.30
        form(ctx, [(44 * math.cos(an - 0.09), -58 + 44 * math.sin(an - 0.09)), (128 * math.cos(an), -58 + 122 * math.sin(an)),
                   (44 * math.cos(an + 0.09), -58 + 44 * math.sin(an + 0.09))], hexc("#FFC07A"), hexc("#D8502E"), (0, -180), (0, -60), k=0.04, w=1)
    mukut(ctx, h=104, stone="#F0562E")
    line(ctx, [(0, -40), (0, -20)], hexc("#D8401E"), 5)


def head_revati(ctx, t):
    """Princess Revati: loose dark hair, a gajra, a moon-shaped gold tiara and pearl drops."""
    hi, lo = hexc("#4A2E34"), hexc("#150C10")
    for d in (-1, 1):
        form(ctx, [(d * 30, -56), (d * 56, -36), (d * 64, 10), (d * 72, 70), (d * 58, 118), (d * 46, 80), (d * 46, 10), (d * 42, -20)], hi, lo, (-60, -40), (70, 110), k=0.16, w=1)
    form(ctx, [(-50, 2), (-57, -34), (-42, -72), (0, -90), (42, -72), (57, -34), (50, 2), (43, -24), (24, -46), (0, -56), (-24, -46), (-43, -24)],
         hi, lo, (-50, -80), (50, 0), k=0.15, w=1)
    for k in range(11):
        an = math.pi * (0.04 + 0.092 * k)
        circle(ctx, 57 * math.cos(an), -28 - 60 * math.sin(an), 7.5, hexc("#FFFDF4") if k % 2 else hexc("#FFB0D4"))
    form(ctx, [(-34, -56), (-20, -78), (0, -84), (20, -78), (34, -56), (0, -66)], GOLD_L, GOLD_D, (0, -84), (0, -56), k=0.14, w=1)
    gem(ctx, 0, -72, 6, hexc("#12988C"))
    line(ctx, [(0, -58), (0, -42)], GOLD, 3)
    circle(ctx, 0, -38, 5, hexc("#FFFFFF"))
    circle(ctx, 0, -22, 4.2, hexc("#D81E34"))
    for d in (-1, 1):
        circle(ctx, d * 49, 20, 5, GOLD_L)
        circle(ctx, d * 49, 34, 7, hexc("#FFFFFF"))


def head_gandharv(ctx, t, col="#3E8AD8"):
    """A gandharva: honey skin, long violet curls, a band of blue lotus and a peacock plume."""
    hi, lo = hexc("#7A4A9A"), hexc("#2A1240")
    for d in (-1, 1):
        for k in range(4):
            circle(ctx, d * (50 + 5 * (k % 2)), -28 + 30 * k, 17, lo)
            circle(ctx, d * (49 + 5 * (k % 2)), -31 + 30 * k, 12.5, hi)
    form(ctx, [(-50, -4), (-55, -40), (-38, -76), (0, -88), (38, -76), (55, -40), (50, -4), (40, -30), (18, -46), (-18, -46), (-40, -30)],
         hi, lo, (-50, -80), (50, 0), k=0.15, w=1)
    form(ctx, [(6, -80), (28, -128), (18, -166), (-4, -140), (-4, -100)], hexc("#5AE0B0"), hexc("#0E5A6A"), (0, -166), (0, -80), k=0.2, w=1)
    circle(ctx, 10, -138, 11, hexc("#2A4EC0"))
    circle(ctx, 10, -138, 5, hexc("#FFD24A"))
    for k in range(-3, 4):
        x, y = k * 16, -56 - 9 * math.cos(k * 0.45)
        for j in (-1, 0, 1):
            form(ctx, [(x, y + 8), (x + j * 9 - 5, y - 4), (x + j * 10, y - 16), (x + j * 9 + 5, y - 4)], hexc("#D8F0FF"), hexc(col), (x, y - 16), (x, y + 8), w=0.6)
    line(ctx, [(0, -40), (0, -24)], hexc("#F06A2E"), 4)
    for d in (-1, 1):
        circle(ctx, d * 47, 24, 7, GOLD_L)


def head_balram(ctx, t):
    """Balaram: moon-fair, black locks, a blue-stone crown with a white plume, one single ear-ring."""
    hi, lo = hexc("#3A2E3A"), hexc("#0E0A10")
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 54, -28), (d * 62, 12), (d * 66, 56), (d * 52, 72), (d * 44, 30), (d * 42, -4)], hi, lo, (-60, -40), (60, 60), w=1)
    m.fringe(ctx, hi, lo)
    form(ctx, [(4, -120), (30, -170), (18, -206), (-6, -180), (-8, -130)], hexc("#FFFFFF"), hexc("#A8B8D8"), (0, -206), (0, -120), k=0.2, w=1)
    mukut(ctx, h=122, stone="#2A6EF0")
    line(ctx, [(-6, -42), (-4, -22)], hexc("#FFF0C8"), 3)
    line(ctx, [(6, -42), (4, -22)], hexc("#FFF0C8"), 3)
    ctx.new_sub_path()
    ctx.arc(-51, 36, 12, 0, math.tau)
    stroke(ctx, GOLD_L, 6)


p.CAST.update({"kakudmi_kk": (KK_SKIN, p.SARI, p.BLOUSE), "revati_kk": (RV_SKIN, RV_SARI, RV_BLOUSE), "gandharv_kk": (GN_SKIN, p.SARI, p.BLOUSE),
               "balram_kk": (BL_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"kakudmi_kk": head_kakudmi, "revati_kk": head_revati, "gandharv_kk": head_gandharv, "balram_kk": head_balram})
p.WOMEN.add("revati_kk")

REST = ((-126, -570), (-110, -464), (126, -570), (110, -464))
HOLD_HAND = ((-126, -570), (-110, -464), (156, -590), (214, -500))
HOLD_HAND_L = ((-150, -590), (-208, -506), (118, -566), (30, -540))
SPEAK = ((-126, -570), (-104, -470), (160, -610), (236, -650))
LAUGH = ((-150, -600), (-52, -560), (150, -640), (196, -742))
WONDER = ((-160, -640), (-190, -770), (160, -640), (190, -770))
HAL = ((-126, -570), (-110, -464), (160, -610), (206, -716))


def kakudmi(ctx, x, s, t, mood="calm", joints=REST, kinds=("relaxed", "relaxed"), flip=False, feet=FG, look=(0, 0), **kw):
    purush(ctx, x, feet, s, t, "kakudmi_kk", mood=mood, robe=KK_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, look=look, **kw)


def revati(ctx, x, s, t, mood="calm", joints=NAMASTE, kinds=("relaxed", "relaxed"), flip=False, feet=FG, **kw):
    p.maa(ctx, x, feet, s, t, pose="stand", who="revati_kk", mood=mood, joints=joints, kinds=kinds, flip=flip, **kw)


def gandharv(ctx, x, s, t, play=1.0, mood="smile", flip=False, feet=FG):
    """Veena across the body; his playing hand moves with play."""
    def front(c):
        veena(c)
        for (hx, hy), d in ((VEENA[1], -1), (VEENA[3], 1)):
            m.hand(c, hx + 5 * play * math.sin(t * 9 + d), hy + 9 * play * math.sin(t * 11 + d), 0.4 * d, GN_SKIN, "relaxed", 1.05, d)
    purush(ctx, x, feet, s, t, "gandharv_kk", mood=mood, robe=GN_ROBE, border=GOLD_L, joints=VEENA, flip=flip, front=front)


def hal(c):
    """Balaram's plough, its shaft in his raised right hand."""
    hx, hy = HAL[3]
    line(c, [(hx + 10, hy + 220), (hx - 6, hy - 250)], hexc("#6A3A16"), 24)
    line(c, [(hx + 6, hy + 220), (hx - 10, hy - 250)], hexc("#D8944A"), 8)
    form(c, [(hx - 14, hy - 240), (hx + 30, hy - 300), (hx + 104, hy - 292), (hx + 136, hy - 212), (hx + 84, hy - 246), (hx + 34, hy - 244), (hx + 4, hy - 206)],
         hexc("#F4F8FF"), hexc("#6A7A98"), (hx, hy - 300), (hx + 120, hy - 220), k=0.14, w=2)
    m.hand(c, hx, hy, 0.2, BL_SKIN, "fist", 1.1, 1)


def balram(ctx, x, s, t, mood="smile", flip=False, feet=FG):
    purush(ctx, x, feet, s, t, "balram_kk", mood=mood, robe=BL_ROBE, border=GOLD_L, joints=HAL, kinds=("relaxed", "fist"), flip=flip, front=hal)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w, h = 330 * s * wide, 1110 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - h, 2 * w, h + 60))


def dim(ctx, a, col=(0.04, 0.02, 0.12)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ props
def cloud(ctx, x, y, s, tq, col="#FFFFFF", a=1.0, seed=0):
    r = random.Random(seed)
    for j in range(6):
        dx = (j - 2.5) * 74 * s
        pc.disc(ctx, x + dx, y + 5 * math.sin(tq * 1.2 + j) - (34 if 0 < j < 5 else 0) * s, (62 + r.uniform(0, 26)) * s, col, a=a, lift=6)


def swar(ctx, x, y, tq, col="#FFE9A0", n=5, reach=760, a=0.9, live=1.0):
    """Rings of sound with small notes of light riding on them; live 0 = silence."""
    if live <= 0:
        return
    for k in range(n):
        q = (tq * 0.42 + k / n) % 1
        ctx.new_sub_path()
        ctx.arc(x, y, 60 + reach * q, 0, math.tau)
        rgba(ctx, hexc(col), a * (1 - q) * live)
        ctx.set_line_width(12 * (1 - q) + 3)
        ctx.stroke()
        for j in range(5):
            an = j * math.tau / 5 + k * 0.7 + tq * 0.3
            circle(ctx, x + (60 + reach * q) * math.cos(an), y + (60 + reach * q) * math.sin(an), 13 * (1 - q) + 3, hexc("#FFFFFF"), a * (1 - q) * live)


def dharti(ctx, x, y, r, tq, speed=1.0):
    """The earth as a paper ball: land sliding past, day and night chasing each other."""
    glow(ctx, x, y, r * 1.8, hexc("#8AD8FF"), 0.55)
    pc.disc(ctx, x, y, r + 9, "#FBF5E6")
    ctx.save()
    ctx.arc(x, y, r, 0, math.tau)
    ctx.clip()
    rgba(ctx, hexc("#2E9AD0"))
    ctx.paint()
    rr = random.Random(41)
    for k in range(7):
        px = x + ((k * 0.62 * r + tq * speed * r * 0.9) % (4.2 * r)) - 2.1 * r
        py, w = y + rr.uniform(-0.7, 0.7) * r, rr.uniform(0.3, 0.55) * r
        form(ctx, [(px - w, py), (px - w * 0.4, py - w * 0.6), (px + w * 0.5, py - w * 0.45), (px + w, py + w * 0.1), (px + w * 0.2, py + w * 0.65), (px - w * 0.6, py + w * 0.4)],
             hexc("#8ADA6A"), hexc("#2E8A4A"), (px, py - w), (px, py + w), k=0.18, w=1.4)
    nx = x + ((tq * speed * 1.4 * r) % (4 * r)) - 2 * r          # the night side sweeping round
    g = cairo.LinearGradient(nx - r, 0, nx + r, 0)
    for o, a in ((0, 0), (0.3, 0.72), (0.7, 0.72), (1, 0)):
        g.add_color_stop_rgba(o, 0.04, 0.03, 0.20, a)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()


def suraj_chaand(ctx, cx, cy, R, tq, sp=1.6, n=6):
    """Suns and moons on one wheel."""
    for k in range(n):
        an = k * math.tau / n + tq * sp
        x, y = cx + R * math.cos(an), cy + R * 0.92 * math.sin(an)
        for j in range(1, 4):                                     # paper trail
            b = an - 0.10 * j
            circle(ctx, cx + R * math.cos(b), cy + R * 0.92 * math.sin(b), 48 - 9 * j, hexc("#FFD24A") if k % 2 == 0 else hexc("#C8D8FF"), 0.35 - 0.08 * j)
        if k % 2 == 0:
            for q in range(10):
                aa = q * math.tau / 10 + tq
                line(ctx, [(x + 60 * math.cos(aa), y + 60 * math.sin(aa)), (x + 80 * math.cos(aa), y + 80 * math.sin(aa))], hexc("#FFB02E"), 9)
            pc.disc(ctx, x, y, 54, "#FFD24A")
        else:
            def chaand(x=x, y=y):                                  # a crescent
                ctx.new_sub_path()
                ctx.arc(x, y, 52, 0.75, 0.75 + math.pi * 1.25)
                ctx.arc_negative(x + 25, y - 6, 38, 0.75 + math.pi * 1.12, 0.62)
                ctx.close_path()
                rgba(ctx, hexc("#F4F6FF"))
                ctx.fill()
            pc.cutout(ctx, chaand, edge=4)


# ============================================================ paper worlds
def swarg_megh(ctx, tq):
    """Violet and rose clouds in the high heaven, gold light from below."""
    pc.paper_sky(ctx, ("#3A2A8A", "#7A4AC0", "#E07AB8", "#FFC890"), seed=401, top=130, span=940)
    pc.rays(ctx, 540, 1100, 26, 1700, "#FFE2A0", "#FFB8D8", rot=tq * 0.08, a=0.26)
    r = random.Random(402)
    for k in range(34):
        circle(ctx, r.uniform(0, W), r.uniform(40, 760), r.uniform(2, 4.5), (1, 0.98, 0.9), 0.5 + 0.5 * math.sin(tq * 3 + k))
    cloud(ctx, 160, 900, 1.0, tq, "#F8B8DC", seed=1)
    cloud(ctx, 930, 1010, 1.1, tq, "#FFD6E8", seed=2)
    for k, c in enumerate(("#F6A8D0", "#FFD0E4", "#FFF0F6")):
        pc.torn_layer(ctx, 1330 + 130 * k + 6 * math.sin(tq + k), c, seed=403 + k, amp=34, wave=0.012, jag=4, shadow=0.22)


def taara_path(ctx, tq, up):
    """The climb: their coral city drops away, stars stream down, a lotus of light waits above."""
    pc.paper_sky(ctx, ("#14104A", "#2E2A8A", "#6A4AB8", "#F09AA0"), seed=411, top=160, span=1050)
    r = random.Random(412)
    for k in range(60):
        x, y0, sp = r.uniform(0, W), r.uniform(-60, H), r.uniform(120, 420)
        y = (y0 + tq * sp) % (H + 80) - 40
        line(ctx, [(x, y - sp * 0.10), (x, y)], hexc("#FFF6D8"), r.uniform(2, 5), 0.8)
    glow(ctx, 540, 520, 380, hexc("#FFD6F0"), 0.7)
    for k in range(10):
        an = math.pi * (k / 9)
        px, py = 540 - 250 * math.cos(an), 610 - 170 * math.sin(an)
        form(ctx, [(540, 640), (px - 40, py + 50), (px, py - 20), (px + 40, py + 50)], hexc("#FFF0F8"), hexc("#F07AB8"), (px, py - 20), (540, 640), k=0.18, w=1.4)
    dy = 760 * up
    for x, w, h in ((90, 150, 330), (260, 120, 250), (430, 170, 420), (640, 130, 280), (800, 160, 380), (980, 140, 300)):
        def tw(x=x, w=w, h=h):
            b = 1960 + dy
            form(ctx, [(x - w / 2, b), (x - w / 2, b - h), (x - w * 0.3, b - h - w * 0.55), (x, b - h - w * 0.9), (x + w * 0.3, b - h - w * 0.55), (x + w / 2, b - h), (x + w / 2, b)],
                 hexc("#FFC09A"), hexc("#C8482E"), (x - w / 2, 0), (x + w / 2, 0), k=0.08, w=1.5)
            line(ctx, [(x, b - h - w * 0.9), (x, b - h - w * 0.9 - 50)], GOLD_D, 6)
        if 1960 + dy - h < H + 200:
            pc.cutout(ctx, tw, edge=5)


def satyalok(ctx, tq):
    """Brahma's court: a mint and gold sky, a great lotus arch, a floor of cloud."""
    pc.paper_sky(ctx, ("#2E9AA0", "#7AD0C0", "#FBE6A8", "#FFD0B0"), seed=421, top=120, span=960)
    pc.rays(ctx, 540, 860, 28, 1700, "#FFF6CC", "#FFE08A", rot=tq * 0.07, a=0.38)

    def arch():
        for k in range(13):
            an = math.pi * (k / 12)
            px, py = 540 - 520 * math.cos(an), 1040 - 560 * math.sin(an)
            c, s_ = -math.cos(an), -math.sin(an)
            form(ctx, [(px - 62 * s_, py + 62 * c), (px + 118 * c, py + 118 * s_), (px + 62 * s_, py - 62 * c), (px - 46 * c, py - 46 * s_)],
                 hexc("#FFE8F2") if k % 2 else hexc("#FFF4C8"), hexc("#F07AAE") if k % 2 else hexc("#F0B02E"), (px, py - 60), (px, py + 60), k=0.2, w=1.6)
        for x in (24, 1056):
            form(ctx, [(x - 40, 1060), (x + 40, 1060), (x + 34, 1500), (x - 34, 1500)], hexc("#FFF6DC"), hexc("#D8A85A"), (x - 40, 0), (x + 40, 0), k=0.03, w=2)
    pc.cutout(ctx, arch, edge=5)
    cloud(ctx, 210, 1330, 1.0, tq, "#E8FFFA", seed=5)
    cloud(ctx, 900, 1350, 1.0, tq, "#FFF6E0", seed=6)
    pc.torn_layer(ctx, 1430, "#C8F2E8", seed=422, amp=28, wave=0.013, jag=4, shadow=0.22)
    pc.torn_layer(ctx, 1600, "#F4FFFB", seed=423, amp=28, wave=0.012, jag=4, shadow=0.22)


def sky_of(v):
    cols = (("#2E7AC0", "#7AC0E0", "#FFE6A0", "#FFC07A"), ("#5A2A7A", "#C04A7A", "#FF9A5A", "#FFD27A"), ("#14205A", "#2E4AA0", "#6A8AD8", "#C8C0F0"),
            ("#1E6A6A", "#5AB89A", "#E8F0A0", "#FFD88A"))
    a, b = cols[int(v) % 4], cols[(int(v) + 1) % 4]
    return tuple(mix(hexc(x), hexc(y), v % 1) for x, y in zip(a, b))


def yug_nagar(ctx, tq, n):
    """One place through the ages: n (0..27) picks the city; between two ages it sinks and the next one grows."""
    pc.paper_sky(ctx, sky_of(n / 7), seed=431, top=140, span=920)
    suraj_chaand(ctx, 540, 1130, 600, tq, sp=2.2, n=4)
    pc.torn_layer(ctx, 1090, mix(hexc("#5A9A6A"), hexc("#C89A5A"), 0.5 + 0.5 * math.sin(n * 0.8)), seed=432, amp=40, jag=4)
    i, f = int(n), n % 1
    grow = 1.0 if i >= 27 else math.sin(math.pi * clamp(0.12 + 0.88 * f))
    r = random.Random(500 + i)
    pal = (("#FFE08A", "#C07E16"), ("#FFB0A0", "#B83A3A"), ("#C8F0E0", "#2E8A7A"), ("#E0C8FF", "#6A4AB0"), ("#FFFFFF", "#8A9AC0"))[i % 5]
    kind = i % 4
    for k in range(6):
        x, w = 90 + 180 * k + r.uniform(-20, 20), r.uniform(110, 170)
        h = r.uniform(260, 560) * grow

        def b(x=x, w=w, h=h):
            y0 = 1330
            top = {0: [(x - w * 0.3, y0 - h - w * 0.5), (x, y0 - h - w * 0.85), (x + w * 0.3, y0 - h - w * 0.5)], 1: [(x, y0 - h - w * 1.0)],
                   2: [(x - w * 0.5, y0 - h - w * 0.3), (x - w * 0.18, y0 - h), (x, y0 - h - w * 0.4), (x + w * 0.18, y0 - h), (x + w * 0.5, y0 - h - w * 0.3)],
                   3: [(x - w * 0.36, y0 - h - w * 0.3), (x - w * 0.12, y0 - h - w * 0.36), (x + w * 0.12, y0 - h - w * 0.9), (x + w * 0.36, y0 - h - w * 0.2)]}[kind]
            form(ctx, [(x - w / 2, y0), (x - w / 2, y0 - h)] + top + [(x + w / 2, y0 - h), (x + w / 2, y0)], hexc(pal[0]), hexc(pal[1]), (x - w / 2, 0), (x + w / 2, 0), k=0.05, w=1.5)
            for j in range(int(h // 110)):
                rgba(ctx, hexc(pal[1]), 0.7)
                ctx.rectangle(x - 14, y0 - h + 30 + 100 * j, 28, 44)
                ctx.fill()
        pc.cutout(ctx, b, edge=4)
    pc.torn_layer(ctx, 1300, "#6AA85A", seed=433, amp=12, jag=5, shadow=0.35)
    pc.torn_layer(ctx, 1560, "#3E7A4A", seed=434, amp=10, jag=5, shadow=0.35)


def badla_nagar(ctx, tq):
    """Their city after the ages: one broken coral gate held by a giant fig, birds, flowers, a new blue hill line."""
    pc.paper_sky(ctx, ("#3A8AB0", "#8AD0C8", "#FFF0B8", "#FFD69A"), seed=441, top=120, span=900)
    glow(ctx, 820, 640, 420, hexc("#FFF2B0"), 0.8)
    pc.disc(ctx, 820, 640, 84, "#FFF0B0")
    pc.torn_layer(ctx, 960, "#6AA8B8", seed=442, amp=70, wave=0.005, jag=4, shadow=0.2)
    pc.torn_layer(ctx, 1090, "#4E9A78", seed=443, amp=34, jag=5, shadow=0.25)

    def gate():
        form(ctx, [(250, 1420), (250, 700), (300, 640), (360, 690), (380, 1420)], hexc("#F0A888"), hexc("#8A3A2A"), (250, 0), (380, 0), k=0.03, w=2)
        form(ctx, [(700, 1420), (704, 860), (740, 800), (790, 880), (830, 830), (836, 1420)], hexc("#F0A888"), hexc("#8A3A2A"), (700, 0), (836, 0), k=0.03, w=2)
        form(ctx, [(300, 690), (380, 640), (520, 610), (570, 640), (540, 700), (400, 730), (360, 770)], hexc("#F6B898"), hexc("#9A4634"), (300, 610), (500, 770), k=0.06, w=2)
        for x, y in ((300, 900), (320, 1160), (764, 1000), (770, 1240)):
            line(ctx, [(x - 40, y), (x + 6, y + 40), (x - 10, y + 100)], hexc("#5A1E16"), 6)
    pc.cutout(ctx, gate, edge=5)
    trunk = (hexc("#A87A54"), hexc("#6A4428"), hexc("#2E1A0C"))
    m.tube(ctx, [(330, 1460), (300, 1100), (380, 780), (330, 560)], [62, 48, 40, 26], trunk, layers=10)
    for pts in (((360, 800), (300, 1000), (250, 1300), (180, 1480)), ((370, 760), (430, 1000), (420, 1250), (480, 1480)), ((350, 700), (560, 640), (740, 800), (720, 1100))):
        m.tube(ctx, list(pts), [22, 18, 14, 8], trunk, layers=8)
    r = random.Random(444)
    for k in range(26):
        pc.disc(ctx, 330 + r.uniform(-330, 330), 480 + r.uniform(-170, 130) + 4 * math.sin(tq * 2 + k), r.uniform(54, 92), ("#3E9A4E", "#2A7A42", "#6AB84E")[k % 3], lift=6)
    pc.torn_layer(ctx, 1400, "#5AAA5A", seed=445, amp=16, jag=6, shadow=0.35)
    for k in range(22):
        x, y = r.uniform(0, W), r.uniform(1430, 1560)
        circle(ctx, x, y, 13, hexc(("#FFFFFF", "#FFD24A", "#FF8AB0")[k % 3]))
        circle(ctx, x, y, 5, hexc("#E8902E"))
    pc.torn_layer(ctx, 1590, "#357E48", seed=446, amp=12, jag=6, shadow=0.35)
    for k in range(4):
        bx, by = (tq * 90 + 260 * k) % (W + 200) - 100, 560 + 60 * math.sin(tq + k) + 40 * k
        f = 16 * math.sin(tq * 9 + k)
        line(ctx, [(bx - 30, by - f), (bx, by), (bx + 30, by - f)], hexc("#2A3A5A"), 7)


def dwarka(ctx, tq):
    """Dwarka: ivory and gold palaces on a turquoise sea."""
    pc.paper_sky(ctx, ("#2A7AC8", "#7AC8E8", "#FFF0C0", "#FFD8A0"), seed=451, top=120, span=880)
    pc.rays(ctx, 540, 900, 26, 1500, "#FFF2B8", "#FFE08A", rot=tq * 0.08, a=0.32)
    for x, w, h in ((60, 150, 420), (230, 130, 560), (410, 170, 470), (690, 170, 500), (870, 130, 600), (1030, 160, 430)):
        def d(x=x, w=w, h=h):
            y0 = 1230
            form(ctx, [(x - w / 2, y0), (x - w / 2, y0 - h), (x - w * 0.62, y0 - h - 24), (x - w * 0.38, y0 - h - w * 0.6), (x, y0 - h - w * 0.95), (x + w * 0.38, y0 - h - w * 0.6),
                       (x + w * 0.62, y0 - h - 24), (x + w / 2, y0 - h), (x + w / 2, y0)], hexc("#FFFBEA"), hexc("#D8A44A"), (x - w / 2, 0), (x + w / 2, 0), k=0.08, w=1.6)
            for j in range(4):
                rgba(ctx, hexc("#2A6EA8"))
                ctx.arc(x, y0 - h + 60 + 100 * j, 17, math.pi, 0)
                ctx.rectangle(x - 17, y0 - h + 60 + 100 * j, 34, 34)
                ctx.fill()
            yy = y0 - h - w * 0.95
            line(ctx, [(x, yy), (x, yy - 60)], GOLD_D, 5)
            form(ctx, [(x, yy - 60), (x + 56, yy - 46 + 7 * math.sin(tq * 7 + x)), (x, yy - 26)], hexc("#FFB02E"), hexc("#D8501E"), (x, 0), (x + 56, 0), w=1)
        pc.cutout(ctx, d, edge=4)
    for k, c in enumerate(("#3EC0C8", "#22A0B8", "#1680A4")):
        pc.torn_layer(ctx, 1200 + 80 * k + 8 * math.sin(tq * 2 + k), c, seed=452 + k, amp=12, wave=0.02, jag=3, shadow=0.22)
    pc.torn_layer(ctx, 1450, "#FFE8B0", seed=456, amp=10, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1610, "#F0C07A", seed=457, amp=8, jag=4, shadow=0.35)


def raja_chitra(ctx, x, y, s, k, gone, tq):
    """A chosen king's portrait on a hanging scroll; gone 0..1 breaks it into scraps from the top."""
    pal = (("#8AD0FF", "#1E5AA8"), ("#FFD27A", "#C8701E"), ("#B8F0A0", "#2E8A3E"))[k]

    def art():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        form(ctx, [(-120, -210), (120, -210), (116, 200), (-116, 200)], hexc("#FFF4D8"), hexc("#E0C08A"), (0, -210), (0, 200), k=0.02, w=2)
        for yy in (-214, 204):
            line(ctx, [(-138, yy), (138, yy)], hexc("#A8501E"), 22)
        form(ctx, [(-84, 170), (-74, 70), (-30, 40), (30, 40), (74, 70), (84, 170)], hexc(pal[0]), hexc(pal[1]), (-80, 40), (80, 170), k=0.12, w=1.6)
        form(ctx, [(-40, -50), (-36, 10), (0, 46), (36, 10), (40, -50), (0, -76)], hexc("#F0C296"), hexc("#B87A4E"), (-40, -60), (40, 40), k=0.18, w=1.6)
        for d in (-1, 1):
            line(ctx, [(d * 9, -20), (d * 26, -22)], hexc("#2A1410"), 5)
            form(ctx, [(0, 8), (d * 20, 4), (d * 34, 12), (d * 14, 18)], hexc("#4A2E24"), hexc("#1A0E0A"), (0, 0), (0, 18), w=0.8)
        form(ctx, [(-46, -46), (-52, -96), (-24, -76), (0, -128), (24, -76), (52, -96), (46, -46)], GOLD_L, GOLD_D, (0, -128), (0, -46), k=0.05, w=1.6)
        gem(ctx, 0, -66, 8, hexc(pal[1]))
        ctx.restore()
    y0, y1 = y - 236 * s, y + 226 * s
    cut = lerp(y0, y1 + 10, gone)
    if gone < 1:
        ctx.save()
        if gone > 0:                                              # torn edge that eats downwards
            r = random.Random(k)
            ctx.move_to(x - 260 * s, H + 400)
            for j in range(15):
                ctx.line_to(x - 260 * s + 520 * s * j / 14, cut + r.uniform(-24, 24))
            ctx.line_to(x + 260 * s, H + 400)
            ctx.close_path()
            ctx.clip()
        pc.cutout(ctx, art, edge=5)
        ctx.restore()
    if gone > 0:
        r = random.Random(70 + k)
        for j in range(26):
            u0 = j / 26
            q = clamp((gone - u0) * 1.5)
            if q <= 0 or q >= 1:
                continue
            px = x + r.uniform(-120, 120) * s + 90 * q * math.sin(j + q * 5)
            py = lerp(y0, y1, u0) - 330 * q + 60 * math.sin(j)
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(q * 6 + j)
            ctx.rectangle(-17, -12, 34 * (1 - 0.5 * q), 24 * (1 - 0.5 * q))
            rgba(ctx, hexc(("#FFF4D8", pal[0], "#FFD24A")[j % 3]), 1 - q)
            ctx.fill()
            ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: the gandharva's fingers on the strings, sound rings opening; KITNA: closer, and the question."""

    def beats(self, d):
        return {"k": self.cue("KITNA", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "shimmer"), (0.1, "ghanti"), (b["k"], "tick"), (b["k"] + 0.4, "tock"), (b["k"] + 0.8, "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        near = _ease((tq - b["k"]) / 0.45)
        ctx.save()
        pc.cam(ctx, 540, 1010, lerp(1.30, 1.62, near) + 0.05 * tq / d, k=0.6, ay=1060)
        swarg_megh(ctx, tq)
        swar(ctx, 540, 1080, tq)
        piece(ctx, lambda: gandharv(ctx, 540, 1.08, tq), 540, tq, s=1.08, seed=1, wide=1.1)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=3, cols=("#FFE08A", "#FFC0E0", "#C8E8FF"), fall=-60, drift=50, size=(5, 12))
        pc.label(ctx, 540, 320, ["SIRF", "EK", "GAANA"], t + 0.3, red=("EK",), size=132, seed=1)
        pc.label(ctx, 540, 1460, ["KITNA", "SAMAY?"], t - b["k"], red=("SAMAY?",), size=124, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Saal(Cued):
    """His face; KARODON: suns and moons begin to race round him."""

    def beats(self, d):
        return {"k": self.cue("KARODON", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "boom"), (b["k"] + 0.3, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["k"]
        fast = clamp(u / 0.5)
        s = 1.0
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 60, lerp(1.75, 2.0, _ease(u / 0.6)), k=1.0, ay=1060)
        swarg_megh(ctx, tq)
        dim(ctx, 0.35 * fast)
        glow(ctx, 540, head_y(s), 340, GOLD_A, 0.6)
        ang = tq * 0.7 + 2.6 * max(0.0, u)
        suraj_chaand(ctx, 540, head_y(s) + 10, 235, ang, sp=1.0, n=6)
        piece(ctx, lambda: kakudmi(ctx, 540, s, tq, mood="shock" if u > 0 else "calm", joints=WONDER if u > 0 else REST, kinds=("open", "open") if u > 0 else ("relaxed", "relaxed")),
              540, tq, s=s, seed=2)
        ctx.restore()
        pc.label(ctx, 540, 320, ["RAAJA", "KAKUDMI"], t - 0.02, red=("KAKUDMI",), size=120, seed=3)
        pc.label(ctx, 540, 1470, ["KARODON", "SAAL!"], u, red=("KARODON",), size=140, bg="#FFF2D0", seed=4)
        pc.pulse(ctx, u / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
        pc.tear_in(ctx, t, col="#3A2A8A")
        pc.grain(ctx)


class Safar(Cued):
    """Father and daughter on a cloud, the city falling away, the lotus of Brahmalok opening above."""

    def beats(self, d):
        return {"v": self.cue("VAR", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.4, "shimmer"), (b["v"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        up = _ease(tq / max(1.0, d * 0.8))
        bob = 12 * math.sin(tq * 2.2)
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.0, 1.10, clamp(tq / d)), k=0.0)
        taara_path(ctx, tq, up)
        f = lerp(1700, 1590, up) + bob
        glow(ctx, 540, f - 300, 520, hexc("#FFD6F0"), 0.45)
        piece(ctx, lambda: kakudmi(ctx, 350, 0.98, tq, mood="calm", joints=HOLD_HAND, look=(0.3, -0.7), feet=f), 350, tq, s=0.98, feet=f, seed=2)
        piece(ctx, lambda: revati(ctx, 740, 0.92, tq, mood="smile", joints=HOLD_HAND_L, look=(-0.2, -0.7), feet=f), 740, tq, s=0.92, feet=f, seed=4, wide=1.1)
        cloud(ctx, 540, f + 40, 2.0, tq, "#FFFFFF", seed=8)
        cloud(ctx, 540, f + 130, 1.8, tq, "#FFE0F0", seed=9)
        ctx.restore()
        pc.label(ctx, 540, 320, ["BETI", "REVATI"], t - 0.02, red=("REVATI",), size=124, seed=5)
        pc.label(ctx, 540, 470, ["VAR", "KI", "KHOJ"], t - b["v"], red=("VAR",), size=100, bg="#FFF2D0", seed=6)
        pc.tear_in(ctx, t, col="#7A4AC0")
        pc.grain(ctx)


class Sangeet(Cued):
    """Brahma listens, the players play, the two wait; SOCHA: his thought, and the earth racing below."""

    def beats(self, d):
        return {"s": self.cue("SOCHA", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (0.6, "ghanti"), (b["s"], "whoosh")] + [(b["s"] + 0.25 * k, "tick" if k % 2 else "tock") for k in range(8)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["s"]:
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.08, clamp(tq / b["s"])), k=0.1)
            satyalok(ctx, tq)
            swar(ctx, 540, 1180, tq, reach=620, a=0.6)
            piece(ctx, lambda: (lotus_seat(ctx, 540, 1390, 1.7), brahma(ctx, 540, 0.96, tq, mood="smile", feet=1400)), 540, tq, s=0.96, wide=1.3, feet=1420, seed=3)
            piece(ctx, lambda: gandharv(ctx, 190, 0.84, tq, feet=1690), 190, tq, s=0.84, feet=1690, seed=1, wide=1.1)
            piece(ctx, lambda: gandharv(ctx, 890, 0.84, tq + 1.3, feet=1690, flip=True), 890, tq, s=0.84, feet=1690, seed=5, wide=1.1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["BRAHMALOK", "MEIN", "SANGEET"], t - 0.05, red=("SANGEET",), size=86, seed=7)
        else:
            u = tq - b["s"]
            s = 1.0
            pc.cam(ctx, 540, 1090, lerp(1.10, 1.18, clamp(u / 2.2)), k=0.2)
            satyalok(ctx, tq)
            piece(ctx, lambda: kakudmi(ctx, 410, s, tq, mood="calm", joints=NAMASTE, kinds=(None, None), look=(0.5, -0.3)), 410, tq, s=s, seed=2)
            piece(ctx, lambda: revati(ctx, 205, 0.86, tq, mood="calm", look=(0.6, 0)), 205, tq, s=0.86, seed=4)
            dharti(ctx, 800, 1300, 185, tq, speed=lerp(0.6, 5.0, clamp(u / 1.6)))
            ctx.restore()
            pc.label(ctx, 540, 320, ["BAS", "YEH", "GEET", "KHATM", "HO"], u, red=("GEET",), size=88, seed=8)
            pc.label(ctx, 700, 1480, ["NEECHE", "DHARTI"], u - 0.6, red=("DHARTI",), size=76, bg="#FFF2D0", seed=9)
            pc.tear_in(ctx, u, col="#2E9AA0")
        pc.tear_in(ctx, t, col="#14104A")
        pc.grain(ctx)


class Hansi(Cued):
    """Silence; RAAJA: he asks; HANS: Brahma's face breaks into laughter."""

    def beats(self, d):
        return {"r": self.cue("RAAJA", d * 0.22), "h": self.cue("BRAHMA", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["r"], "whoosh"), (b["h"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["h"]:
            live = 1 - clamp(tq / 0.35)
            pc.cam(ctx, 540, 1080, lerp(1.02, 1.10, clamp(tq / b["h"])), k=0.1)
            satyalok(ctx, tq)
            swar(ctx, 540, 1180, tq, reach=620, a=0.6, live=live)
            piece(ctx, lambda: (lotus_seat(ctx, 760, 1430, 1.7), brahma(ctx, 760, 0.98, tq, mood="calm", feet=1440)), 760, tq, s=0.98, wide=1.3, feet=1460, seed=3)
            piece(ctx, lambda: kakudmi(ctx, 290, 1.0, tq, joints=SPEAK if tq >= b["r"] else NAMASTE, kinds=("relaxed", "open") if tq >= b["r"] else (None, None), look=(0.6, -0.2),
                                       talk=tq >= b["r"], feet=1720), 290, tq, s=1.0, feet=1720, seed=2, wide=1.1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["GEET", "THAMA"], t - 0.02, red=("THAMA",), size=128, seed=10)
        else:
            u = tq - b["h"]
            s = 1.0
            jig = 9 * abs(math.sin(u * 9))
            pc.cam(ctx, 540, head_y(s) + 90, lerp(1.85, 2.15, clamp(u / 1.6)), k=1.0, ay=1060)
            satyalok(ctx, tq)
            glow(ctx, 540, head_y(s), 380, GOLD_A, 0.7)
            piece(ctx, lambda: brahma(ctx, 540, s, tq, mood="joy", joints=LAUGH, kinds=("relaxed", "open"), feet=FG - jig), 540, tq, s=s, wide=1.3, seed=3)
            ctx.restore()
            pc.label(ctx, 540, 320, ["BRAHMA", "JI", "HANSE"], u, red=("HANSE",), size=112, seed=11)
            pc.tear_in(ctx, u, col="#F0B02E")
        pc.tear_in(ctx, t, col="#C8F2E8")
        pc.grain(ctx)


class Yug(Cued):
    """The flip-book of cities; the count runs from SATTAAIS to the end of the line."""

    def beats(self, d):
        return {"n": self.cue("SATTAAIS", d * 0.3)}

    def count(self, tq, d):
        b = self.beats(d)
        t0 = max(0.25, b["n"] * 0.5)
        return 27 * _ease_io((tq - t0) / max(1.0, d - t0 - 0.7))

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh")] + [(b["n"] * 0.5 + 0.22 * k, "tick" if k % 2 else "tock") for k in range(int(max(4, (d - 1.2) / 0.22)))] + [(max(0.5, d - 0.75), "boom")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        n = self.count(tq, d)
        ctx.save()
        ctx.translate(*pc.shake(tq, max(0.5, d - 0.75), amp=12))
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.08, clamp(tq / d)), k=0.0)
        yug_nagar(ctx, tq, n)
        ctx.restore()
        k = str(int(n))
        pc.label(ctx, 540, 330, [k], t + 0.2, red=(k,), size=230, seed=12)
        pc.label(ctx, 540, 1480, ["CHATURYUG", "BEET", "GAYE"], t - self.beats(d)["n"], red=("CHATURYUG",), size=104, bg="#FFF2D0", seed=13)
        pc.tear_in(ctx, t, col="#FFE08A")
        pc.grain(ctx)


def _ease_io(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


class Naam(Cued):
    """Three portraits; AB: they come apart one after another before the king's face."""

    def beats(self, d):
        return {"a": self.cue("AB", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh")] + [(b["a"] + 0.35 * k, "soft_thud") for k in range(3)] + [(b["a"] + 1.2, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1050, lerp(1.0, 1.12, clamp(tq / d)), k=0.0)
        swarg_megh(ctx, tq)
        dim(ctx, 0.28 + 0.25 * clamp((tq - b["a"]) / 1.4), (0.08, 0.03, 0.2))
        for k, x in enumerate((205, 540, 875)):
            raja_chitra(ctx, x, 760 + 14 * math.sin(tq * 1.6 + k), 1.12, k, clamp((tq - b["a"] - 0.35 * k) / 0.95), tq)
        piece(ctx, lambda: kakudmi(ctx, 540, 1.02, tq, mood="shock" if tq > b["a"] else "calm", joints=WONDER if tq > b["a"] else REST, kinds=("open", "open") if tq > b["a"] else ("relaxed", "relaxed"),
                                   look=(0, -1.0), feet=1990), 540, tq, s=1.02, feet=1990, seed=2)
        ctx.restore()
        pc.label(ctx, 540, 320, ["NAAM", "BHI", "NAHI", "BACHA"], t - b["a"] + 0.0, red=("NAHI",), size=92, seed=14)
        pc.label(ctx, 540, 320, ["CHUNE", "HUE", "RAAJA"], (t - 0.05) if t < b["a"] else 0, red=("RAAJA",), size=112, seed=15)
        pc.tear_in(ctx, t, col="#6A4AB8")
        pc.grain(ctx)


class Laute(Cued):
    """Seen small before the fig-bound gate; SAB: Revati's and the king's faces."""

    def beats(self, d):
        return {"s": self.cue("SAB", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"], "boom"), (b["s"] + 0.5, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["s"]:
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.06, clamp(tq / b["s"])), k=0.0)
            badla_nagar(ctx, tq)
            piece(ctx, lambda: kakudmi(ctx, 520, 0.62, tq, joints=HOLD_HAND, look=(0, -0.8), feet=1640), 520, tq, s=0.62, feet=1640, seed=2, enter=0.05)
            piece(ctx, lambda: revati(ctx, 770, 0.58, tq, joints=HOLD_HAND_L, look=(-0.4, -0.6), feet=1640), 770, tq, s=0.58, feet=1640, seed=4, enter=0.05)
            ctx.restore()
            pc.label(ctx, 540, 320, ["WAPAS", "LAUTE"], t - 0.02, red=("LAUTE",), size=128, seed=16)
        else:
            u = tq - b["s"]
            pc.cam(ctx, 540, head_y(1.0) + 120, lerp(1.45, 1.62, clamp(u / 1.8)), k=1.0, ay=1090)
            badla_nagar(ctx, tq)
            piece(ctx, lambda: revati(ctx, 715, 0.94, tq, mood="shock", look=(0.7, -0.3)), 715, tq, s=0.94, seed=4)
            piece(ctx, lambda: kakudmi(ctx, 385, 1.0, tq, mood="hollow", look=(-0.6, -0.4)), 385, tq, s=1.0, seed=2)
            ctx.restore()
            pc.label(ctx, 540, 320, ["SAB", "BADAL", "GAYA"], u, red=("BADAL",), size=124, seed=17)
            pc.tear_in(ctx, u, col="#4E9A78")
        pc.tear_in(ctx, t, col="#6A3A8A")
        pc.grain(ctx)


class Vivah(Cued):
    """Dwarka: she stands garlanded; KRISHNA: Balaram steps in beside her, plough on his shoulder."""

    def beats(self, d):
        return {"b": self.cue("BALRAM", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["b"], "ghanti"), (b["b"] + 0.4, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.02, 1.14, clamp(tq / d)), k=0.2)
        dwarka(ctx, tq)
        glow(ctx, 540, 980, 560, GOLD_A, 0.4)

        def mala(c):
            for k in range(17):
                an = math.pi * k / 16
                x, y = -58 * math.cos(an), -712 + 190 * math.sin(an) ** 0.85
                circle(c, x, y, 13, hexc("#B8480A"))
                circle(c, x - 1, y - 2, 10, hexc("#FFB02E") if k % 2 else hexc("#FFF2D0"))
        piece(ctx, lambda: revati(ctx, 275, 0.98, tq, mood="smile", front=mala, look=(0.5, 0), feet=1700), 275, tq, s=0.98, feet=1700, seed=4)
        piece(ctx, lambda: balram(ctx, 665, 1.08, tq, feet=1700), 665, tq, s=1.08, feet=1700, seed=6, enter=max(0.05, b["b"] - 0.25), side=1, wide=1.25, tall=1.15)
        ctx.restore()
        pc.bits(ctx, tq, n=30, seed=7, cols=("#FF8AB0", "#FFD24A", "#FFFFFF"), size=(8, 16))
        pc.label(ctx, 540, 320, ["REVATI", "KA", "VIVAAH"], t - 0.02, red=("REVATI",), size=112, seed=18)
        pc.label(ctx, 540, 470, ["BALRAM", "JI", "SE"], t - b["b"], red=("BALRAM",), size=104, bg="#FFF2D0", seed=19)
        pc.tear_in(ctx, t, col="#357E48")
        pc.grain(ctx)


class Sawaal(Cued):
    """The king turns to us before the changed gate; KISE: the question."""

    def beats(self, d):
        return {"k": self.cue("KISE", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 90, lerp(1.7, 2.1, _ease(tq / d)), k=1.0, ay=1060)
        badla_nagar(ctx, tq)
        glow(ctx, 540, head_y(s), 360, hexc("#FFF2B0"), 0.6)
        suraj_chaand(ctx, 540, head_y(s) + 10, 300, tq * 0.25, sp=1.0, n=6)
        piece(ctx, lambda: kakudmi(ctx, 540, s, tq, mood="hope", joints=SPEAK, kinds=("relaxed", "open")), 540, tq, s=s, seed=2, wide=1.1)
        ctx.restore()
        pc.bits(ctx, tq, n=18, seed=9, cols=("#FFFFFF", "#FFD24A", "#8AE0A0"), size=(6, 13))
        pc.label(ctx, 540, 320, ["AGAR", "AAP", "LAUTEN?"], t - 0.02, red=("AAP",), size=116, seed=20)
        pc.label(ctx, 540, 1450, ["KISE", "DHOONDHENGE?"], t - b["k"], red=("KISE",), size=112, bg="#FFF2D0", seed=21)
        pc.tear_in(ctx, t, col="#2A7AC8")
        pc.grain(ctx)


SCENES = [Hook, Saal, Safar, Sangeet, Hansi, Yug, Naam, Laute, Vivah, Sawaal]
SCENE_CLASSES = {"hook": Hook, "saal": Saal, "safar": Safar, "sangeet": Sangeet, "hansi": Hansi, "yug": Yug, "naam": Naam, "laute": Laute, "vivah": Vivah, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Raja Kakudmi: Ek Gaana Suna Aur 27 Chaturyug Beet Gaye #shorts",
        "Balram Ki Patni Revati Kis Yug Se Aayi Thi? #shorts",
        "Brahmalok Mein Ek Geet, Dharti Par Karodon Saal: Revati #shorts",
    ],
    "thumb_text": "KARODON SAAL!",
    "queries": ["raja kakudmi aur revati", "balram ki patni revati", "brahmalok ka samay"],
    "description": (
        "Raja Kakudmi aur Revati ki kahani: Brahmalok mein ek gaana suna, aur dharti par 27 chaturyug beet gaye.\n"
        "Balram ki patni Revati aur Brahmalok ka samay, Shrimad Bhagavat se.\n\n"
        "Raja Kakudmi apni beti Revati ke liye var poochhne Brahma ji ke paas gaye. Wahan sangeet chal raha tha, isliye unhone intezaar kiya. "
        "Geet thamne par Brahma ji hanse aur bataya ki dharti par 27 chaturyug beet chuke hain. Phir Revati ka vivaah Balram ji se hua.\n\n"
        "Srot: Shrimad Bhagavat Mahapuran 9.3.29 se 9.3.36. Ek chaturyug 43,20,000 varsh ka maana jaata hai.\n\n"
        "Agar aap lautein aur sab badal chuka ho, to sabse pehle kise dhoondhenge? Comment mein likhiye."
    ),
    "tags": ["raja kakudmi", "revati", "balram ki patni revati", "brahmalok ka samay", "27 chaturyug", "brahma ji ki kahani", "bhagavat puran katha", "samay ka rahasya",
             "रेवती बलराम", "राजा ककुद्मी", "ब्रह्मलोक", "divya rahasya"],
    "hashtags": ["#Shorts", "#Balram", "#BhagavatPuran"],
    "pinned_comment": "Aap lautein aur sab badal chuka ho, to sabse pehle kise dhoondhenge? Ek naam ya rishta likhiye 🙏",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 80, 2.2, k=1.0, ay=1180)
    swarg_megh(ctx, tq)
    glow(ctx, 540, head_y(s), 360, GOLD_A, 0.7)
    suraj_chaand(ctx, 540, head_y(s) + 30, 215, 0.35, sp=1.0, n=6)
    piece(ctx, lambda: kakudmi(ctx, 540, s, tq, mood="shock", joints=WONDER, kinds=("open", "open")), 540, 0.0, s=s, seed=2)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0.05, 0.02, 0.2, 0.9)
    g.add_color_stop_rgba(1, 0.05, 0.02, 0.2, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for txt, y, size, c, sw in (("KARODON", 200, 230, (1, 1, 1), 18), ("SAAL!", 420, 250, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["BRAHMALOK", "KA", "RAAZ"], 1.0, red=("BRAHMALOK",), size=92, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
