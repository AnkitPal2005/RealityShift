"""AI Hack Guy - "Chotu Ne Uncle Ka WiFi Password Kaise Nikala?" (~26 s, 8 scenes). Pure entertainment, Kaalpanik kahani.

Zero selling, zero bio link: pure relatable comedy + clever twist!
Neighbour Uncle changes his WiFi password to stop Chotu from gaming. Chotu panics and runs to AI Hack Guy.
Instead of any real hacking, AI Hack Guy simply spots Uncle's obvious password clue (his dog Tommy's name + 123!).
Chotu connects, celebrates, and Uncle wonders why his internet suddenly crawled. Fictional comedy story.

Usage:  python reels/chotu_wifi_hack.py [--preview]
"""
import math
import os
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, guy, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "पड़ोसी|PADOSI अंकल|UNCLE ने|NE वाईफाई|WIFI पासवर्ड|PASSWORD बदला,|BADLA, तो|TO छोटू|CHOTU ने|NE पांच|PAANCH मिनट|MINUTE में|MEIN नया|NAYA निकाल|NIKAAL लिया।|LIYA.",
    "शाम|SHAAM को|KO गेम|GAME खेलते|KHELTE समय,|SAMAY, छोटू|CHOTU के|KE फोन|PHONE पर|PAR नो|NO इंटरनेट|INTERNET आ|AA गया।|GAYA.",
    "अंकल|UNCLE बालकनी|BALCONY से|SE हंसकर|HANSKAR बोले,|BOLE, अब|AB चुपचाप|CHUPCHAAP जाकर|JAAKAR पढ़ाई|PADHAI करो।|KARO.",
    "छोटू|CHOTU भागा|BHAAGA भागा|BHAAGA आया,|AAYA, और|AUR बोला|BOLA भैया|BHAIYA कुछ|KUCHH तो|TO जुगाड़|JUGAAD करो।|KARO.",
    "मैंने|MAINE लैपटॉप|LAPTOP खोला,|KHOLA, और|AUR थोड़ा|THODA सा|SA दिमाग|DIMAAG लगाया।|LAGAAYA.",
    "कोई|KOI हैक|HACK नहीं|NAHI बस|BAS अंकल|UNCLE के|KE कुत्ते|KUTTE का|KA नाम|NAAM और|AUR एक|EK दो|DO तीन|TEEN डाला।|DAALA.",
    "डालते|DAALTE ही|HI वाईफाई|WIFI जुड़|JUD गया,|GAYA, और|AUR छोटू|CHOTU खुशी|KHUSHI से|SE नाच|NAACH उठा।|UTHA.",
    "अब|AB अंकल|UNCLE सोच|SOCH रहे|RAHE हैं,|HAIN, कि|KI आज|AAJ नेट|NET इतना|ITNA धीमा|DHEEMA क्यों|KYUN चल|CHAL रहा|RAHA है।|HAI.",
)]

R = Reel("chotu_wifi_hack", LINES, {
    "PADOSI", "UNCLE", "WIFI", "PASSWORD", "CHOTU", "PAANCH", "MINUTE", "GAME", "NO", "INTERNET",
    "PADHAI", "JUGAAD", "LAPTOP", "DIMAAG", "HACK", "KUTTE", "NAAM", "JUD", "NAACH", "NET", "DHEEMA",
})
cue = R.cue
T_WIFI0 = cue(0, "WIFI")
T_NOINT = cue(1, "NO")
T_PADHAI = cue(2, "PADHAI")
T_JUGAAD = cue(3, "JUGAAD")
T_DIMAAG = cue(4, "DIMAAG")
T_KUTTE = cue(5, "KUTTE")
T_JUD = cue(6, "JUD")
T_DHEEMA = cue(7, "DHEEMA")


def chotu(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "chotu", left, right, mood, R.loud(t) * 0.4, look, 0.0, legs=legs, who="chotu")


def uncle(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "kurta", left, right, mood, R.loud(t) * 0.4, look, 0.0, legs=legs, who="uncle")


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "green", left, right, mood, R.loud(t) * 0.5, look, 0.0, legs=legs)


def street_bg(ctx, night=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    if night:
        for at, c in ((0, (0.05, 0.07, 0.18)), (0.55, (0.12, 0.14, 0.30)), (1, (0.04, 0.05, 0.10))):
            g.add_color_stop_rgb(at, *c)
    else:
        for at, c in ((0, (0.16, 0.24, 0.48)), (0.55, (0.34, 0.42, 0.66)), (1, (0.14, 0.16, 0.28))):
            g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    # Apartment balcony silhouette
    sh.box(ctx, 560, 420, 460, 620, 18, (0.20, 0.22, 0.32), edge=3)
    sh.box(ctx, 540, 690, 500, 40, 8, (0.42, 0.44, 0.52), edge=2)
    sh.box(ctx, -20, 1180, W + 40, 760, 0, (0.14, 0.15, 0.20), edge=0)


def wifi_icon(ctx, x, y, s=1.0, ok=True, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    col = (0.18, 0.88, 0.48) if ok else (0.92, 0.24, 0.30)
    sh.soft(ctx, 0, 0, 130, 130, col, 0.30)
    for k, r in enumerate((40, 74, 108)):
        ctx.new_path()
        ctx.arc(0, 40, r, -math.pi * 0.78, -math.pi * 0.22)
        ctx.set_source_rgba(*col, 0.95 if ok else (0.35 if k > 0 else 0.95))
        ctx.set_line_width(14)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    sh.orb(ctx, 0, 40, 16, 16, col, edge=1.5)
    if not ok:
        sh.line(ctx, [(-56, -56), (56, 56)], 14, (0.96, 0.24, 0.30), 0.95)
    ctx.restore()


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.08, 0.14, 0.36), (0.16, 0.28, 0.62), t)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp(t / 2.2)), 540, 960)
    chotu(ctx, 540, 1080, 0.84, t, "up", "up", "happy", (0, -0.3))
    ctx.restore()
    hook(ctx, t, "WIFI PASSWORD HACK!", "5 MINUTE MEIN CRACK?", T_WIFI0 + 1.4)
    wifi_icon(ctx, 540, 620, 1.15, ok=True, t=t)
    label(ctx)


def s02_noint(ctx, t):
    street_bg(ctx, night=True)
    chotu(ctx, 360, 960, 0.72, t, "down", "down", "scared", (0.5, 0.2))
    wifi_icon(ctx, 740, 640, 1.15, ok=False, t=t)
    q = pop(t, T_NOINT - 0.1)
    if q:
        bubble(ctx, 150, 320, 780, 110, (0.82, 0.18, 0.24), q, "NO INTERNET!", 58, WHITE)
    label(ctx)


def s03_uncle(ctx, t):
    street_bg(ctx, night=False)
    uncle(ctx, 760, 560, 0.56, t, "down", "point", "happy", (-0.8, 0.4), legs=False)
    chotu(ctx, 280, 980, 0.66, t, "down", "down", "sus", (0.8, -0.6))
    q = pop(t, T_PADHAI - 0.2)
    if q:
        bubble(ctx, 140, 290, 760, 112, (0.98, 0.96, 0.90), q, "PADHAI KARO BETA!", 56, INK)
    label(ctx)


def s04_jugaad(ctx, t):
    burst(ctx, (0.10, 0.12, 0.28), (0.18, 0.22, 0.48), t)
    chotu(ctx, 310, 980, 0.66, t, "up", "point", "scared", (0.8, -0.2))
    hero(ctx, 760, 960, 0.74, t, "down", "down", "happy", (-0.7, 0.0))
    q = pop(t, T_JUGAAD - 0.2)
    if q:
        bubble(ctx, 140, 320, 780, 112, (0.12, 0.14, 0.24), q, "BHAIYA JUGAAD KARO!", 56, GOLD)
    label(ctx)


def s05_brain(ctx, t):
    burst(ctx, (0.04, 0.08, 0.18), (0.08, 0.16, 0.34), t)
    if t >= T_DIMAAG - 0.1:
        hg.WIRE[0] = True
    hero(ctx, 540, 1060, 0.88, t, "up", "up", "happy", (0, -0.2))
    hg.WIRE[0] = False
    q = pop(t, 0.15)
    if q:
        bubble(ctx, 180, 320, 720, 110, (0.06, 0.10, 0.22), q, "SCANNING CLUES...", 56, CYAN)
    label(ctx)


def s06_twist(ctx, t):
    burst(ctx, (0.14, 0.18, 0.40), (0.24, 0.30, 0.64), t)
    hero(ctx, 540, 1040, 0.82, t, "show", "point", "happy", (0, -0.2))
    q = pop(t, T_KUTTE - 0.1)
    if q:
        bubble(ctx, 160, 320, 760, 124, (0.98, 0.82, 0.14), q, "PASSWORD:  TOMMY123", 58, INK)
    label(ctx)


def s07_dance(ctx, t):
    burst(ctx, (0.06, 0.36, 0.22), (0.12, 0.56, 0.36), t)
    dy = 34 * abs(math.sin(t * 10))
    chotu(ctx, 540, 1040 - dy, 0.84, t, "up", "up", "happy", (0, -0.2))
    wifi_icon(ctx, 540, 560, 1.05, ok=True, t=t)
    q = pop(t, T_JUD - 0.1)
    if q:
        bubble(ctx, 210, 300, 660, 112, (0.14, 0.78, 0.42), q, "WIFI CONNECTED!", 58, WHITE)
    confetti(ctx, t, T_JUD - 0.1, 540, 540, 8, 60)
    label(ctx)


def s08_uncle_confused(ctx, t):
    street_bg(ctx, night=True)
    uncle(ctx, 320, 960, 0.68, t, "up", "down", "sus", (0.7, 0.1))
    chotu(ctx, 760, 980, 0.68, t, "down", "wave", "happy", (-0.8, 0.0))
    q = pop(t, T_DHEEMA - 0.2)
    if q:
        bubble(ctx, 120, 300, 840, 116, (0.10, 0.10, 0.20), q, "NET SLOW KYUN CHAL RAHA HAI?!", 48, GOLD)
    label(ctx)


R.scenes = [s01_hook, s02_noint, s03_uncle, s04_jugaad, s05_brain, s06_twist, s07_dance, s08_uncle_confused]
R.sfx = [
    ("pop", 0.05), ("thud", T_NOINT), ("pop", T_PADHAI), ("whoosh", T_JUGAAD),
    ("pop", T_DIMAAG), ("ding", T_KUTTE), ("cash", T_JUD), ("pop", T_DHEEMA),
]

if __name__ == "__main__":
    R.main([0.6, T_NOINT + 0.4, T_PADHAI + 0.4, T_JUGAAD + 0.4, T_DIMAAG + 0.4, T_KUTTE + 0.4, T_JUD + 0.4, T_DHEEMA + 0.4],
           None, 73)
