"""AI Hack Guy - "Gym Reel 3000 vs 100" (~27 s, 8 scenes). Kaalpanik kahani.

A gym owner is quoted 3,000 rupees for one promotional reel and gets stuck with a dull phone clip.
The hoodie boy (AI Hack Guy) opens his laptop, codes a custom cartoon workout reel with wireframe-to-colour
transformation + offer tag, hits 10K views, and offers the same custom reel for 100 rupees (pay only if you like it).
Fictional story; no real business or income claims.

Usage:  python reels/gym_reel_100.py [--preview]
"""
import math
import os
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, guy, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, coin, confetti, rupee  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "एक|EK जिम|GYM की|KI रील|REEL के|KE तीन|TEEN हजार|HAZAAR मांगे,|MAANGE, पर|PAR मैंने|MAINE सौ|SAU में|MEIN बना|BANA दी।|DI.",
    "क्योंकि|KYUNKI सादा|SAADA फोन|PHONE वीडियो|VIDEO आज|AAJ कोई|KOI पूरा|POORA देखता|DEKHTA ही|HI नहीं।|NAHI.",
    "मैंने|MAINE लैपटॉप|LAPTOP खोला,|KHOLA, और|AUR कोड|CODE से|SE जिम|GYM का|KA कार्टून|CARTOON बना|BANA दिया।|DIYA.",
    "फिर|PHIR डम्बल|DUMBBELL और|AUR ऑफर|OFFER के|KE साथ,|SAATH, पूरी|POORI रील|REEL दस|DAS मिनट|MINUTE में|MEIN रेडी।|READY.",
    "डालते|DAALTE ही|HI रील|REEL पर|PAR दस|DAS हजार|HAZAAR व्यूज|VIEWS आ|AA गए।|GAYE.",
    "मैं|MAIN हूं|HOON एआई|AI हैक|HACK गाय,|GUY, कस्टम|CUSTOM कार्टून|CARTOON रील|REEL सिर्फ|SIRF सौ|SAU में।|MEIN.",
    "पहले|PEHLE पूरी|POORI रील|REEL देखो,|DEKHO, पसंद|PASAND आए|AAYE तो|TO सौ|SAU देना|DENA वरना|WARNA कुछ|KUCHH नहीं।|NAHI.",
    "अभी|ABHI कमेंट|COMMENT में|MEIN जिम|GYM लिखो,|LIKHO, या|YA लिंक|LINK बायो|BIO में|MEIN है।|HAI.",
)]

R = Reel("gym_reel_100", LINES, {
    "GYM", "REEL", "TEEN", "HAZAAR", "SAU", "SAADA", "PHONE", "LAPTOP", "CODE", "CARTOON",
    "DUMBBELL", "OFFER", "DAS", "MINUTE", "VIEWS", "AI", "HACK", "GUY", "CUSTOM", "PASAND", "COMMENT", "LINK", "BIO",
})
cue = R.cue
T_TEEN, T_SAU0 = cue(0, "TEEN"), cue(0, "SAU")
T_SAADA = cue(1, "SAADA")
T_LAP, T_CARTOON = cue(2, "LAPTOP"), cue(2, "CARTOON")
T_DUMB, T_OFFER = cue(3, "DUMBBELL"), cue(3, "OFFER")
T_VIEWS = cue(4, "VIEWS")
T_HACK, T_SAU5 = cue(5, "HACK"), cue(5, "SAU")
T_PASAND = cue(6, "PASAND")
T_COMM, T_LINK = cue(7, "COMMENT"), cue(7, "LINK")
HOOD = "green"


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), tilt=0.0, legs=False):
    guy(ctx, x, y, s, t, HOOD, left, right, mood, R.loud(t) * 0.5, look, tilt, legs=legs)


def gym_bg(ctx, neon=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    if neon:
        for at, c in ((0, (0.06, 0.08, 0.22)), (0.55, (0.10, 0.16, 0.36)), (1, (0.04, 0.06, 0.14))):
            g.add_color_stop_rgb(at, *c)
    else:
        for at, c in ((0, (0.16, 0.18, 0.24)), (0.55, (0.24, 0.26, 0.34)), (1, (0.12, 0.12, 0.16))):
            g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    # Gym mirror + neon strips
    sh.box(ctx, 80, 310, 920, 740, 22, (0.18, 0.22, 0.32) if neon else (0.28, 0.30, 0.36), edge=4)
    if neon:
        sh.line(ctx, [(110, 340), (970, 340)], 6, CYAN, 0.85)
        sh.line(ctx, [(110, 1020), (970, 1020)], 6, GOLD, 0.75)
    # Rubber gym floor
    sh.box(ctx, -20, 1180, W + 40, 760, 0, (0.10, 0.11, 0.15), edge=0)
    for k in range(8):
        sh.line(ctx, [(k * 150 - 30, 1180), (k * 180 - 180, 1920)], 2.5, (0.22, 0.24, 0.30), 0.45)


def stat_phone(ctx, x, y, w, msg, col, rot=0.06):
    h = w * 1.72
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    sh.soft(ctx, 14, 24, w * 0.72, h * 0.64, (0, 0, 0.06), 0.70)
    sh.box(ctx, -w / 2 - 12, -h / 2 - 12, w + 24, h + 24, 38, (0.10, 0.12, 0.18), edge=3)
    sh.box(ctx, -w / 2, -h / 2, w, h, 26, (0.16, 0.18, 0.26), edge=1.5)
    sh.box(ctx, -w / 2 + 18, -80, w - 36, 160, 22, col, edge=2)
    text(ctx, msg, 0, 0, 44, WHITE, INK, 6)
    ctx.restore()


def dumbbell(ctx, x, y, s=1.0, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    sh.box(ctx, -80, -14, 160, 28, 8, (0.68, 0.74, 0.82), edge=2)
    for dx in (-86, 86):
        sh.box(ctx, dx - 24, -64, 48, 128, 12, (0.18, 0.22, 0.30), edge=3)
        sh.box(ctx, dx - 14, -46, 28, 92, 8, CYAN, edge=1.5)
    ctx.restore()


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.10, 0.14, 0.36), (0.18, 0.28, 0.62), t)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp(t / 2.4)), 540, 960)
    hero(ctx, 540, 1080, 0.90, t, "show", "point", "happy", (0, -0.3), tilt=-0.03, legs=True)
    ctx.restore()
    hook(ctx, t, "RS. 3,000 VS 100", "GYM REEL HACK!", T_SAU0 + 1.2)
    q = pop(t, 0.1)
    if q:
        dumbbell(ctx, 210, 620, 0.9 * q, -0.25 + 0.1 * math.sin(t * 6))
        dumbbell(ctx, 870, 620, 0.9 * q, 0.25 - 0.1 * math.sin(t * 6))
    label(ctx)


def s02_dull(ctx, t):
    gym_bg(ctx, neon=False)
    guy(ctx, 310, 900, 0.64, t, "mustard", "down", "down", "sus", 0.0, (0.7, 0.1), legs=True, who="man")
    stat_phone(ctx, 740, 740, 320, "0 VIEWS", (0.82, 0.20, 0.26), rot=0.05)
    q = pop(t, T_SAADA - 0.1)
    if q:
        bubble(ctx, 130, 320, 820, 110, (0.12, 0.14, 0.20), q, "BORING PHONE VIDEO = SKIP!", 52, WHITE)
    label(ctx)


def s03_wire(ctx, t):
    burst(ctx, (0.04, 0.08, 0.18), (0.08, 0.16, 0.34), t)
    if t >= T_CARTOON - 0.1:
        hg.WIRE[0] = True
    hero(ctx, 540, 1060, 0.88, t, "up", "up", "happy", (0, -0.2), legs=True)
    hg.WIRE[0] = False
    q = pop(t, T_LAP - 0.1)
    if q:
        bubble(ctx, 160, 320, 760, 110, (0.06, 0.10, 0.22), q, "CUSTOM CODE ANIMATION", 56, CYAN)
    label(ctx)


def s04_offer(ctx, t):
    gym_bg(ctx, neon=True)
    hero(ctx, 360, 940, 0.72, t, "down", "point", "happy", (0.6, -0.2), legs=True)
    q = pop(t, T_DUMB - 0.1)
    if q:
        dumbbell(ctx, 770, 680, 1.3 * q, 0.2 * math.sin(t * 7))
    b = pop(t, T_OFFER - 0.1)
    if b:
        bubble(ctx, 180, 300, 720, 120, (0.98, 0.82, 0.14), b, "50% OFF  •  JOIN TODAY!", 60, INK)
    label(ctx)


def s05_views(ctx, t):
    burst(ctx, (0.06, 0.32, 0.22), (0.12, 0.54, 0.36), t)
    guy(ctx, 300, 920, 0.66, t, "mustard", "up", "up", "wow", 0.0, (0.7, -0.2), legs=True, who="man")
    stat_phone(ctx, 740, 720, 340, "10.4K VIEWS", (0.16, 0.78, 0.42), rot=-0.05)
    confetti(ctx, t, T_VIEWS - 0.1, 540, 520, 6, 60)
    label(ctx)


def s06_brand(ctx, t):
    burst(ctx, (0.08, 0.14, 0.42), (0.16, 0.30, 0.70), t)
    hero(ctx, 540, 1020, 0.82, t, "down", "point", "happy", (0, -0.3), tilt=0.03)
    b = pop(t, T_HACK - 0.15, 0.45)
    if b:
        ctx.save()
        ctx.translate(540, 360)
        ctx.scale(b, b)
        sh.soft(ctx, 0, 0, 520, 200, CYAN, 0.4)
        sh.box(ctx, -420, -110, 840, 220, 50, (0.06, 0.06, 0.14), edge=4)
        sh.orb(ctx, -300, 0, 70, 70, (0.14, 0.70, 0.40), edge=2)
        text(ctx, "</>", -300, 0, 62, WHITE)
        text(ctx, "AI HACK GUY", 70, 0, 104, GOLD, INK, 10)
        ctx.restore()
    if t >= T_SAU5 - 0.1:
        coin(ctx, 540, 660, 170, t)
    label(ctx)


def s07_riskfree(ctx, t):
    burst(ctx, (0.10, 0.18, 0.36), (0.18, 0.32, 0.62), t)
    hero(ctx, 540, 1040, 0.80, t, "show", "show", "happy", (0, -0.2), legs=True)
    q = pop(t, T_PASAND - 0.1)
    if q:
        bubble(ctx, 110, 320, 860, 124, (0.12, 0.74, 0.40), q, "PAY ONLY IF YOU LIKE IT!", 60, WHITE)
    label(ctx)


def s08_cta(ctx, t):
    burst(ctx, (0.06, 0.44, 0.28), (0.14, 0.64, 0.38), t)
    hero(ctx, 540, 1020, 0.82, t, "down", "point", "happy", (0, -0.5), legs=True)
    q = pop(t, T_COMM - 0.1)
    if q:
        bubble(ctx, 150, 310, 780, 124, (0.98, 0.98, 1.0), q, "COMMENT 'GYM'  |  BIO LINK", 56, INK)
    confetti(ctx, t, T_LINK, 540, 520, 5, 50)
    label(ctx)


R.scenes = [s01_hook, s02_dull, s03_wire, s04_offer, s05_views, s06_brand, s07_riskfree, s08_cta]
R.sfx = [
    ("pop", 0.05), ("thud", T_TEEN), ("pop", T_SAU0), ("whoosh", T_SAADA),
    ("pop", T_LAP), ("ding", T_CARTOON), ("pop", T_DUMB), ("ding", T_OFFER),
    ("cash", T_VIEWS), ("cash", T_HACK), ("ding", T_PASAND), ("pop", T_COMM),
]

if __name__ == "__main__":
    R.main([0.6, T_SAADA + 0.4, T_CARTOON + 0.4, T_OFFER + 0.4, T_VIEWS + 0.4, T_HACK + 0.4, T_PASAND + 0.4, T_COMM + 0.4],
           None, 71)
