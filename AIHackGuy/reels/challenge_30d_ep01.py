"""AI Hack Guy Series - "30 Din Challenge: Zero Se Papa Ki Nayi Bike" - Day 1 (~28 s, 8 scenes). Kaalpanik kahani.

Serialized daily challenge mixing deep middle-class emotion, live money-goal meter (lalach/curiosity),
honest hustle with coding + AI skills, and an interactive cliffhanger vote for Day 2!

Usage:  python reels/challenge_30d_ep01.py [--preview]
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
from reel_dukaan_02 import burst, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "आज|AAJ से|SE तीस|TEES दिन|DIN का|KA चैलेंज|CHALLENGE शुरू,|SHURU, जीरो|ZERO से|SE पापा|PAPA की|KI नई|NAYI बाइक|BIKE लेनी|LENI है।|HAI.",
    "कल|KAL रात|RAAT बारिश|BAARISH में,|MEIN, पापा|PAPA की|KI दस|DAS साल|SAAL पुरानी|PURAANI स्कूटी|SCOOTY फिर|PHIR बंद|BAND हो|HO गई।|GAYI.",
    "वो|WO भीगते|BHEEGTE हुए|HUE धक्का|DHAKKA लगा|LAGA रहे|RAHE थे,|THE, और|AUR मेरी|MERI आंखें|AANKHEIN भर|BHAR आईं।|AAIN.",
    "तभी|TABHI मैंने|MAINE कसम|KASAM खाई,|KHAAI, तीस|TEES दिन|DIN में|MEIN एक|EK लाख|LAAKH रुपये|RUPAYE जोड़ने|JODNE हैं।|HAIN.",
    "जेब|JEB में|MEIN आज|AAJ जीरो|ZERO रुपये|RUPAYE हैं,|HAIN, पर|PAR मेरे|MERE पास|PAAS कोडिंग|CODING और|AUR एआई|AI का|KA हुनर|HUNAR है।|HAI.",
    "पहला|PEHLA दिन|DIN है|HAI कोई|KOI उधार|UDHAAR नहीं,|NAHI, हर|HAR रुपये|RUPAYE का|KA हिसाब|HISAAB यहीं|YAHIN दिखेगा।|DIKHEGA.",
    "कल|KAL डे|DAY टू|TWO में|MEIN पहला|PEHLA क्लाइंट|CLIENT कैसे|KAISE ढूंढूं,|DHOONDHUN, दुकान|DUKAAN जाऊं|JAAUN या|YA डीएम|DM करूं।|KAROON.",
    "जल्दी|JALDI कमेंट|COMMENT में|MEIN लिखो,|LIKHO, और|AUR इस|IS सफर|SAFAR के|KE लिए|LIE फॉलो|FOLLOW कर|KAR लो।|LO.",
)]

R = Reel("challenge_30d_ep01", LINES, {
    "TEES", "DIN", "CHALLENGE", "ZERO", "PAPA", "NAYI", "BIKE", "BAARISH", "SCOOTY", "BAND",
    "DHAKKA", "KASAM", "LAAKH", "CODING", "AI", "HUNAR", "HISAAB", "DAY", "CLIENT", "DUKAAN", "DM", "FOLLOW",
})
cue = R.cue
T_BIKE0 = cue(0, "BIKE")
T_BAND1 = cue(1, "BAND")
T_AANKH2 = cue(2, "AANKHEIN")
T_LAAKH3 = cue(3, "LAAKH")
T_HUNAR4 = cue(4, "HUNAR")
T_HISAAB5 = cue(5, "HISAAB")
T_CLIENT6 = cue(6, "CLIENT")
T_FOLLOW7 = cue(7, "FOLLOW")


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "blue", left, right, mood, R.loud(t) * 0.5, look, 0.0, legs=legs)


def papa(ctx, x, y, s, t, left="down", right="down", mood="scared", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "kurta", left, right, mood, R.loud(t) * 0.4, look, 0.0, legs=legs, who="uncle")


def rain_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, (0.04, 0.06, 0.14)), (0.55, (0.09, 0.12, 0.22)), (1, (0.04, 0.05, 0.09))):
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    sh.box(ctx, -20, 1180, W + 40, 760, 0, (0.08, 0.09, 0.14), edge=0)
    for k in range(32):
        rx = (k * 97 + t * 180) % (W + 100) - 50
        ry = (k * 173 + t * 1100) % H
        sh.line(ctx, [(rx, ry), (rx - 14, ry + 48)], 2.5, (0.65, 0.80, 1.0), 0.32)


def goal_meter(ctx, x, y, cur=0, target=100000, day=1):
    w, h = 760, 130
    ctx.save()
    ctx.translate(x, y)
    sh.soft(ctx, 0, 8, w * 0.55, h * 0.7, (0, 0, 0), 0.55)
    sh.box(ctx, -w / 2, -h / 2, w, h, 28, (0.08, 0.11, 0.20), edge=4)
    sh.box(ctx, -w / 2 + 24, 14, w - 48, 32, 16, (0.16, 0.20, 0.32), edge=1)
    fill = max(0.04, min(1.0, cur / max(1, target)))
    sh.box(ctx, -w / 2 + 24, 14, (w - 48) * fill, 32, 16, (0.18, 0.88, 0.48), edge=0)
    text(ctx, f"DAY {day:02d}/30   |   RS. {cur:,} / {target:,}", 0, -24, 34, GOLD, INK, 4)
    ctx.restore()


def bike_silhouette(ctx, x, y, s=1.0, broken=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    col = (0.36, 0.40, 0.48) if broken else CYAN
    for wx in (-90, 90):
        sh.orb(ctx, wx, 40, 44, 44, (0.12, 0.14, 0.20), edge=4)
        sh.orb(ctx, wx, 40, 18, 18, col, edge=1.5)
    sh.line(ctx, [(-90, 40), (-30, -24), (55, -24), (90, 40)], 14, col, 0.95)
    sh.line(ctx, [(55, -24), (72, -62)], 12, GOLD if not broken else (0.5, 0.5, 0.5), 0.95)
    if broken:
        sh.soft(ctx, -40, -10, 48, 48, (0.70, 0.72, 0.78), 0.45)
    ctx.restore()


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.10, 0.14, 0.36), (0.18, 0.28, 0.62), t)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp(t / 2.4)), 540, 960)
    hero(ctx, 540, 1080, 0.86, t, "show", "point", "happy", (0, -0.3))
    ctx.restore()
    goal_meter(ctx, 540, 620, cur=0, target=100000, day=1)
    hook(ctx, t, "30 DIN CHALLENGE!", "RS. 0 SE PAPA KI BIKE!", T_BIKE0 + 1.2)
    label(ctx)


def s02_rain(ctx, t):
    rain_bg(ctx, t)
    papa(ctx, 360, 960, 0.66, t, "down", "point", "scared", (0.7, 0.1))
    bike_silhouette(ctx, 730, 1020, 1.15, broken=True)
    q = pop(t, T_BAND1 - 0.2)
    if q:
        bubble(ctx, 160, 320, 760, 110, (0.82, 0.20, 0.24), q, "10-YEAR-OLD SCOOTY STOPPED!", 48, WHITE)
    label(ctx)


def s03_emotion(ctx, t):
    rain_bg(ctx, t)
    hero(ctx, 540, 1060, 0.86, t, "down", "down", "scared", (0, 0.1))
    q = pop(t, T_AANKH2 - 0.2)
    if q:
        bubble(ctx, 180, 320, 720, 112, (0.12, 0.16, 0.28), q, "PAPA DESERVES BETTER!", 52, GOLD)
    label(ctx)


def s04_vow(ctx, t):
    burst(ctx, (0.14, 0.18, 0.42), (0.24, 0.30, 0.68), t)
    hero(ctx, 310, 980, 0.72, t, "up", "point", "happy", (0.6, -0.2))
    q = pop(t, T_LAAKH3 - 0.2)
    if q:
        bike_silhouette(ctx, 740, 820, 1.25 * q, broken=False)
    goal_meter(ctx, 540, 380, cur=0, target=100000, day=1)
    label(ctx)


def s05_skill(ctx, t):
    burst(ctx, (0.04, 0.08, 0.18), (0.08, 0.16, 0.34), t)
    if t >= T_HUNAR4 - 0.1:
        hg.WIRE[0] = True
    hero(ctx, 540, 1060, 0.88, t, "up", "up", "happy", (0, -0.2))
    hg.WIRE[0] = False
    bubble(ctx, 160, 310, 760, 110, (0.06, 0.10, 0.22), 1.0, "CODING + AI = REAL HUSTLE", 50, CYAN)
    label(ctx)


def s06_meter(ctx, t):
    burst(ctx, (0.08, 0.22, 0.34), (0.14, 0.38, 0.56), t)
    hero(ctx, 540, 1040, 0.82, t, "show", "point", "happy", (0, -0.3))
    goal_meter(ctx, 540, 560, cur=0, target=100000, day=1)
    q = pop(t, T_HISAAB5 - 0.2)
    if q:
        bubble(ctx, 160, 310, 760, 110, (0.14, 0.78, 0.44), q, "NO FAKE CLAIMS  •  100% REAL", 46, WHITE)
    label(ctx)


def s07_vote(ctx, t):
    burst(ctx, (0.16, 0.12, 0.38), (0.28, 0.22, 0.62), t)
    hero(ctx, 540, 1060, 0.80, t, "show", "show", "happy", (0, -0.2))
    q = pop(t, T_CLIENT6 - 0.2)
    if q:
        bubble(ctx, 120, 300, 840, 124, (0.98, 0.84, 0.16), q, "DAY 2:  A) DUKAAN   OR   B) DM?", 50, INK)
    label(ctx)


def s08_follow(ctx, t):
    burst(ctx, (0.06, 0.36, 0.22), (0.12, 0.56, 0.36), t)
    hero(ctx, 540, 1040, 0.82, t, "down", "point", "happy", (0, -0.4))
    q = pop(t, T_FOLLOW7 - 0.2)
    if q:
        bubble(ctx, 150, 310, 780, 124, (0.98, 0.98, 1.0), q, "COMMENT A/B  &  FOLLOW DAY 2!", 48, INK)
    confetti(ctx, t, T_FOLLOW7, 540, 540, 5, 50)
    label(ctx)


R.scenes = [s01_hook, s02_rain, s03_emotion, s04_vow, s05_skill, s06_meter, s07_vote, s08_follow]
R.sfx = [
    ("pop", 0.05), ("thud", T_BIKE0), ("thud", T_BAND1), ("whoosh", T_AANKH2),
    ("ding", T_LAAKH3), ("pop", T_HUNAR4), ("ding", T_HISAAB5), ("cash", T_CLIENT6), ("pop", T_FOLLOW7),
]

if __name__ == "__main__":
    R.main([0.6, T_BAND1 + 0.4, T_AANKH2 + 0.4, T_LAAKH3 + 0.4, T_HUNAR4 + 0.4, T_HISAAB5 + 0.4, T_CLIENT6 + 0.4, T_FOLLOW7 + 0.4],
           None, 81)
