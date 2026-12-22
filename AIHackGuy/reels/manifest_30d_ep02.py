"""AI Hack Guy Series - "30 Din Manifestation Challenge - Day 2 (Morning Phone Detox Task)" (~28 s, 8 scenes).

Continues Day 1 (manifest_30d_ep01.py):
  - Hook: Day 2 task for the Rs. 10,000 / 30-Day Challenge.
  - Mistake: Checking WhatsApp/Reels right after waking up kills morning focus.
  - Action: First 15 minutes phone-free -> write 1 daily goal + 1-min gratitude.
  - Payoff + Comment trigger: "DAY 2/30 DONE + YOUR GOAL" in comments to stay qualified.

Usage:  python reels/manifest_30d_ep02.py [--preview]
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
from reel_dukaan_02 import burst, coin, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from manifest_30d_ep01 import aura_rings, bet_card  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "डे|DAY टू|TWO में|MEIN आपका|AAPKA स्वागत|SWAGAT है,|HAI, और|AUR आज|AAJ का|KA टास्क|TASK सबका|SABKA दिमाग|DIMAAG हिला|HILA देगा।|DEGA.",
    "सुबह|SUBAH उठते|UTHTE ही|HI फोन|PHONE उठाने|UTHAANE से,|SE, पूरा|POORA दिन|DIN दूसरों|DOOSRON की|KI टेंशन|TENSION में|MEIN निकलता|NIKALTA है।|HAI.",
    "आज|AAJ का|KA सिंपल|SIMPLE रूल|RULE है,|HAI, उठने|UTHNE के|KE पंद्रह|PANDRAH मिनट|MINUTE तक|TAK फोन|PHONE को|KO हाथ|HAATH मत|MAT लगाओ।|LAGAAO.",
    "बस|BAS एक|EK कागज|KAAGAZ पर|PAR आज|AAJ का|KA अपना|APNA सबसे|SABSE बड़ा|BADA गोल|GOAL साफ|SAAF लिख|LIKH लो।|LO.",
    "और|AUR तीन|TEEN बार|BAAR बोलो,|BOLO, आज|AAJ मैं|MAIN अपना|APNA काम|KAAM सौ|SAU परसेंट|PERCENT फोकस|FOCUS से|SE करूंगा।|KARUNGA.",
    "दस|DAS हजार|HAZAAR की|KI तीस|TEES दिन|DIN वाली|WAALI शर्त|SHART में|MEIN बने|BANE रहने|REHNE के|KE लिए|LIYE ये|YE जरूरी|ZAROORI है।|HAI.",
    "नीचे|NEECHE कमेंट|COMMENT में|MEIN डे|DAY टू|TWO डन|DONE लिखकर|LIKHKAR अपनी|APNI हाजिरी|HAAJIRI लगाओ।|LAGAAO.",
    "रील|REEL सेव|SAVE करो|KARO और|AUR फॉलो|FOLLOW करो,|KARO, कल|KAL डे|DAY थ्री|THREE का|KA सीक्रेट|SECRET आएगा।|AAYEGA.",
)]

R = Reel("manifest_30d_ep02", LINES, {
    "DAY", "TWO", "TASK", "DIMAAG", "PHONE", "TENSION", "SIMPLE", "RULE",
    "PANDRAH", "MINUTE", "KAAGAZ", "GOAL", "FOCUS", "PERCENT", "DAS", "HAZAAR",
    "SHART", "COMMENT", "DONE", "HAAJIRI", "SAVE", "FOLLOW", "THREE", "SECRET",
})
cue = R.cue
T_TASK0 = cue(0, "TASK")
T_PHONE1 = cue(1, "PHONE")
T_RULE2 = cue(2, "RULE")
T_GOAL3 = cue(3, "GOAL")
T_FOCUS4 = cue(4, "FOCUS")
T_SHART5 = cue(5, "SHART")
T_DONE6 = cue(6, "DONE")
T_SECRET7 = cue(7, "SECRET")


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "orange", left, right, mood, R.loud(t) * 0.5, look, 0.0, legs=legs)


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.12, 0.12, 0.36), (0.24, 0.24, 0.64), t)
    aura_rings(ctx, 540, 880, t, GOLD)
    ctx.save()
    zoom(ctx, 1.0 + 0.07 * ease(clamp(t / 2.2)), 540, 960)
    hero(ctx, 540, 1080, 0.86, t, "show", "point", "happy", (0, -0.3))
    ctx.restore()
    coin(ctx, 210, 620, 105, t)
    coin(ctx, 870, 620, 105, t + 0.4)
    hook(ctx, t, "DAY 2/30 CHALLENGE!", "MORNING FOCUS HACK", T_TASK0 + 1.2)
    label(ctx)


def s02_phone(ctx, t):
    burst(ctx, (0.30, 0.06, 0.12), (0.48, 0.12, 0.20), t)
    hero(ctx, 540, 1060, 0.84, t, "up", "up", "scared", (0, 0.1))
    q = pop(t, T_PHONE1 - 0.2)
    if q:
        bubble(ctx, 140, 320, 800, 118, (0.84, 0.20, 0.26), q, "SUBAH PHONE = ZERO FOCUS!", 46, WHITE)
    label(ctx)


def s03_rule(ctx, t):
    burst(ctx, (0.06, 0.18, 0.36), (0.12, 0.34, 0.60), t)
    aura_rings(ctx, 540, 820, t, CYAN)
    hero(ctx, 540, 1060, 0.84, t, "show", "point", "happy", (0, -0.2))
    q = pop(t, T_RULE2 - 0.2)
    if q:
        bubble(ctx, 160, 320, 760, 118, (0.08, 0.14, 0.28), q, "15 MIN NO PHONE RULE!", 48, CYAN)
    label(ctx)


def s04_goal(ctx, t):
    burst(ctx, (0.18, 0.12, 0.38), (0.34, 0.22, 0.62), t)
    aura_rings(ctx, 540, 820, t, GOLD)
    hero(ctx, 540, 1060, 0.84, t, "down", "point", "happy", (0, -0.3))
    q = pop(t, T_GOAL3 - 0.2)
    if q:
        bubble(ctx, 150, 310, 780, 120, (0.98, 0.82, 0.16), q, "WRITE 1 CLEAR GOAL TODAY", 48, INK)
    label(ctx)


def s05_focus(ctx, t):
    burst(ctx, (0.06, 0.26, 0.24), (0.12, 0.44, 0.40), t)
    aura_rings(ctx, 540, 840, t, GOLD)
    hero(ctx, 540, 1060, 0.84, t, "up", "up", "happy", (0, -0.2))
    q = pop(t, T_FOCUS4 - 0.2)
    if q:
        bubble(ctx, 140, 310, 800, 124, (0.10, 0.14, 0.26), q, "100% FOCUS ON YOUR WORK!", 48, GOLD)
    label(ctx)


def s06_bet(ctx, t):
    burst(ctx, (0.06, 0.34, 0.20), (0.14, 0.56, 0.34), t)
    hero(ctx, 540, 1040, 0.82, t, "up", "point", "happy", (0, -0.3))
    q = pop(t, T_SHART5 - 0.2)
    if q:
        bet_card(ctx, 540, 440, "RS. 10,000 CHALLENGE!", "STAY CONSISTENT FOR 30 DAYS", GOLD)
    confetti(ctx, t, T_SHART5 - 0.1, 540, 540, 7, 60)
    label(ctx)


def s07_done(ctx, t):
    burst(ctx, (0.14, 0.16, 0.40), (0.24, 0.28, 0.66), t)
    hero(ctx, 540, 1040, 0.82, t, "down", "point", "happy", (0, -0.4))
    q = pop(t, T_DONE6 - 0.2)
    if q:
        bubble(ctx, 130, 310, 820, 124, (0.98, 0.84, 0.16), q, "COMMENT: DAY 2/30 DONE!", 52, INK)
    label(ctx)


def s08_save(ctx, t):
    burst(ctx, (0.12, 0.14, 0.36), (0.24, 0.26, 0.64), t)
    aura_rings(ctx, 540, 840, t, GOLD)
    hero(ctx, 540, 1040, 0.82, t, "down", "wave", "happy", (0, -0.3))
    q = pop(t, T_SECRET7 - 0.2)
    if q:
        bubble(ctx, 140, 310, 800, 120, (0.98, 0.98, 1.0), q, "SAVE & FOLLOW FOR DAY 3!", 50, INK)
    label(ctx)


R.scenes = [s01_hook, s02_phone, s03_rule, s04_goal, s05_focus, s06_bet, s07_done, s08_save]
R.sfx = [
    ("cash", 0.05), ("ding", T_TASK0), ("thud", T_PHONE1), ("whoosh", T_RULE2),
    ("ding", T_GOAL3), ("ding", T_FOCUS4), ("cash", T_SHART5), ("pop", T_DONE6), ("pop", T_SECRET7),
]

if __name__ == "__main__":
    R.main([0.6, T_PHONE1 + 0.4, T_RULE2 + 0.4, T_GOAL3 + 0.4, T_FOCUS4 + 0.4, T_SHART5 + 0.4, T_DONE6 + 0.4, T_SECRET7 + 0.4],
           None, 88)
