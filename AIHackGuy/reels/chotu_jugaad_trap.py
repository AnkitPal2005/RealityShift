"""AI Hack Guy (Mohalla Jugaad Series) - "Uncle Jugaad Pakadne Aaye, Khud Phans Gaye!" (~23 s, 6 lines, 2 shots each).

Built strictly on dr_cast.py shaded standard + BG music ("house", beat 92):
  - Uncle's true character (from launch_00): always trying to catch Chotu's jugaad red-handed!
  - Every spoken beat visibly drawn:
    1. Hook: Uncle spying from balcony with router -> close-up Uncle suspicious.
    2. Spy: Chotu saving electricity on phone -> Uncle spying with binoculars.
    3. Trap: Uncle charges in holding a red-dot REC camera to catch "theft".
    4. Reveal: AI Hack Guy shows the free Smart Timer App on phone (100% legal).
    5. Twist: The Smart Timer turns OFF Uncle's own AC (red OFF light + sweat drops).
    6. Payoff: Uncle sweating while Chotu & AI Hack Guy laugh with chai glasses.

Usage:  python reels/chotu_jugaad_trap.py [--preview]
"""
import math
import os
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
from studio import Reel, W, H  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, sh, text  # noqa: E402
from reel_dukaan_02 import confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from chotu_ajnabi_60 import glass  # noqa: E402
from dr_cast import FEET, balcony, desk, person, room, router, _contact_shadow  # noqa: E402
from core.engine import glow, hexc  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "अंकल|UNCLE आज|AAJ छोटू|CHOTU का|KA जुगाड़|JUGAAD पकड़ने|PAKADNE आए,|AAYE, पर|PAR खुद|KHUD के|KE जाल|JAAL में|MEIN फंस|PHANS गए।|GAYE.",
    "छोटू|CHOTU मोबाइल|MOBILE से|SE बिजली|BIJLI बचा|BACHA रहा|RAHA था,|THA, और|AUR अंकल|UNCLE बालकनी|BALCONY से|SE जासूसी|JASOOSI कर|KAR रहे|RAHE थे।|THE.",
    "अंकल|UNCLE को|KO लगा|LAGA पक्का|PAKKA चोरी|CHORI हो|HO रही|RAHI है,|HAI, तो|TO कैमरा|CAMERA लेकर|LEKAR छत|CHHAT पर|PAR आ|AA गए।|GAYE.",
    "तभी|TABHI एआई|AI भैया|BHAIYA ने|NE फोन|PHONE दिखाया,|DIKHAAYA, ये|YE तो|TO फ्री|FREE स्मार्ट|SMART टाइमर|TIMER ऐप|APP था।|THA.",
    "उल्टा|ULTA टाइमर|TIMER ने|NE अंकल|UNCLE के|KE ही|HI घर|GHAR का|KA एसी|AC बंद|BAND कर|KAR दिया।|DIYA.",
    "अब|AB अंकल|UNCLE पसीने|PASEENE में|MEIN खड़े|KHADE हैं,|HAIN, और|AUR छोटू|CHOTU हंसकर|HANSKAR चाय|CHAI पी|PI रहा|RAHA है।|HAI.",
)]

R = Reel("chotu_jugaad_trap", LINES, {
    "UNCLE", "CHOTU", "JUGAAD", "PAKADNE", "PHANS", "MOBILE", "BIJLI", "BALCONY",
    "JASOOSI", "CHORI", "CAMERA", "CHHAT", "AI", "PHONE", "FREE", "SMART", "TIMER",
    "APP", "AC", "BAND", "PASEENE", "CHAI",
})
cue = R.cue
T_PAKAD0 = cue(0, "PAKADNE")
T_JASOOS1 = cue(1, "JASOOSI")
T_CAM2 = cue(2, "CAMERA")
T_TIMER3 = cue(3, "TIMER")
T_AC4 = cue(4, "AC")
T_CHAI5 = cue(5, "CHAI")
S = R.start + [R.dur]


def lt(t, k):
    return t - S[k]


def cam(ctx, cx, cy, z):
    ctx.translate(540, 960)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def drift(t, k, a=0.04):
    return 1.0 + a * ease(clamp(lt(t, k) / max(0.5, S[k + 1] - S[k])))


# ---------------------------------------------------------------- Props
def binoculars(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.box(ctx, -56, -24, 46, 52, 12, (0.16, 0.18, 0.24), edge=2)
    sh.box(ctx, 10, -24, 46, 52, 12, (0.16, 0.18, 0.24), edge=2)
    sh.box(ctx, -12, -10, 24, 18, 4, (0.30, 0.34, 0.42), edge=1)
    sh.orb(ctx, -33, 6, 16, 16, CYAN, edge=1.5)
    sh.orb(ctx, 33, 6, 16, 16, CYAN, edge=1.5)
    ctx.restore()


def rec_camera(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.box(ctx, -70, -44, 120, 88, 14, (0.16, 0.18, 0.24), edge=2.5)
    sh.orb(ctx, -16, 0, 26, 26, (0.10, 0.12, 0.16), edge=2)
    sh.orb(ctx, -16, 0, 14, 14, CYAN, edge=1)
    if int(t * 4) % 2 == 0:
        sh.orb(ctx, 26, -24, 9, 9, (0.96, 0.20, 0.24), edge=1)
    text(ctx, "REC", 26, 12, 20, (0.96, 0.24, 0.28), INK, 2)
    ctx.restore()


def timer_phone(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 12, 160, 260, CYAN, 0.32)
    sh.box(ctx, -135, -240, 270, 480, 28, (0.10, 0.12, 0.18), edge=4)
    sh.box(ctx, -118, -210, 236, 420, 18, (0.08, 0.20, 0.30), edge=1.5)
    sh.orb(ctx, 0, -40, 68, 68, (0.14, 0.80, 0.44), edge=3)
    text(ctx, "SMART", 0, -164, 30, GOLD, INK, 3)
    text(ctx, "TIMER", 0, -40, 32, WHITE, INK, 4)
    text(ctx, "AUTO OFF: ON", 0, 120, 26, CYAN, INK, 3)
    ctx.restore()


def ac_unit(ctx, x, y, s=1.0, on=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 16, 220, 64, (0, 0, 0), 0.35)
    sh.box(ctx, -190, -56, 380, 112, 18, (0.90, 0.92, 0.96), edge=2.5)
    sh.box(ctx, -165, 22, 330, 18, 6, (0.28, 0.32, 0.40), edge=1)
    col = (0.18, 0.88, 0.46) if on else (0.96, 0.22, 0.26)
    sh.orb(ctx, 140, -24, 12, 12, col, edge=1.5)
    text(ctx, "AC: ON" if on else "AC: OFF", 70, -22, 24, col, INK, 3)
    ctx.restore()


def sweat_drops(ctx, t, y0=560):
    for k in range(3):
        u = (t * 1.4 + k / 3) % 1
        sh.soft(ctx, 330 + 410 * k / 2, y0 + 160 * u, 10, 16, (0.7, 0.9, 1.0), 0.85 * (1 - u))


# ---------------------------------------------------------------- 6 scenes (2 shots each)
def s1_hook(ctx, t):
    if t < T_PAKAD0 + 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 0, 0.06))
        balcony(ctx, t)
        router(ctx, 300, 760, t)
        _contact_shadow(ctx, 600, 1300, rx=120, a=0.5)
        person(ctx, 600, 1300, 0.90, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               look=(-0.5, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 920, drift(t, 0, 0.06))
        balcony(ctx, t)
        s = 2.15
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    hook(ctx, t, "UNCLE PAKADNE AAYE?!", "KHUD PHANS GAYE!", 2.6)
    label(ctx)


def s2_spy(ctx, t):
    if t < T_JASOOS1 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 1, 0.05))
        room(ctx, t)
        desk(ctx, 880, 1130, t, 0.75)
        _contact_shadow(ctx, 420, FEET + 180, rx=100, a=0.5)
        person(ctx, 420, FEET + 180, 0.76, t, "chotu", "smile", "type", "stand", ("relaxed", "relaxed"),
               look=(0.5, 0.1), talk=R.loud(t) > 0.2)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 1, 0.05))
        balcony(ctx, t)
        s = 2.1
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "firm", "stand", "stand", ("fist", "fist"),
               look=(0.0, 0.2))
        binoculars(ctx, 540, 740, 1.45)
        ctx.restore()
    label(ctx)


def s3_trap(ctx, t):
    q = clamp(lt(t, 2) / 1.0)
    if t < T_CAM2 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 2, 0.05))
        balcony(ctx, t)
        ux = 180 + 360 * ease(q)
        _contact_shadow(ctx, ux, 1300, rx=115, a=0.5)
        person(ctx, ux, 1300, 0.88, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               walk=1.0 - q, look=(0.5, 0.0), talk=R.loud(t) > 0.2)
        rec_camera(ctx, ux + 150, 940, 1.05, t)
        ctx.restore()
    else:
        ctx.save()
        balcony(ctx, t)
        s = 2.1
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        rec_camera(ctx, 290, 980, 1.25, t)
        ctx.restore()
    label(ctx)


def s4_reveal(ctx, t):
    if t < T_TIMER3 - 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 3, 0.05))
        room(ctx, t)
        _contact_shadow(ctx, 320, FEET + 180, rx=115, a=0.5)
        person(ctx, 320, FEET + 180, 0.86, t, "hacker", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        timer_phone(ctx, 740, 820, 1.15)
        ctx.restore()
    else:
        ctx.save()
        room(ctx, t)
        s = 2.1
        person(ctx, 400, 820 + 800 * s, s, t, "hacker", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.4, 0.0), talk=R.loud(t) > 0.2)
        timer_phone(ctx, 790, 880, 1.05)
        ctx.restore()
    label(ctx)


def s5_twist(ctx, t):
    if t < T_AC4 - 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 4, 0.05))
        room(ctx, t)
        ac_unit(ctx, 540, 480, 1.25, on=False)
        _contact_shadow(ctx, 540, FEET + 180, rx=115, a=0.5)
        person(ctx, 540, FEET + 180, 0.88, t, "uncle", "shock", "cheer", "cheer", ("open", "open"),
               look=(0.0, -0.5), talk=R.loud(t) > 0.2)
        ctx.restore()
    else:
        ctx.save()
        room(ctx, t)
        ac_unit(ctx, 540, 440, 1.2, on=False)
        s = 2.15
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "shock", "shrug", "shrug", ("open", "open"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
        sweat_drops(ctx, t, 560)
    label(ctx)


def s6_laugh(ctx, t):
    if t < T_CHAI5 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 5, 0.05))
        room(ctx, t)
        _contact_shadow(ctx, 250, FEET + 180, rx=110, a=0.5)
        person(ctx, 250, FEET + 180, 0.84, t, "uncle", "shock", "shrug", "shrug", ("open", "open"),
               look=(0.6, 0.0))
        _contact_shadow(ctx, 560, FEET + 180, rx=110, a=0.5)
        person(ctx, 560, FEET + 180, 0.86, t, "hacker", "joy", "wave", "stand", ("open", "relaxed"),
               look=(-0.5, 0.0))
        _contact_shadow(ctx, 840, FEET + 180, rx=95, a=0.5)
        person(ctx, 840, FEET + 180, 0.72, t, "chotu", "joy", "cheer", "stand", ("fist", "open"),
               look=(-0.6, 0.0), bob=12 * abs(math.sin(t * 8)))
        glass(ctx, 900, 1130)
        ctx.restore()
        sweat_drops(ctx, t, 640)
    else:
        ctx.save()
        room(ctx, t)
        s = 2.05
        person(ctx, 540, 820 + 800 * s, s, t, "chotu", "joy", "cheer", "stand", ("fist", "open"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        glass(ctx, 760, 1150)
        ctx.restore()
        confetti(ctx, t, T_CHAI5 - 0.1, 540, 540, 8, 60)
    label(ctx)


R.scenes = [s1_hook, s2_spy, s3_trap, s4_reveal, s5_twist, s6_laugh]
R.sfx = [
    ("whoosh", 0.05), ("thud", T_PAKAD0), ("pop", T_JASOOS1), ("pop", T_CAM2),
    ("ding", T_TIMER3), ("thud", T_AC4), ("cash", T_CHAI5),
]

if __name__ == "__main__":
    R.main([0.6, T_PAKAD0 + 0.5, S[1] + 0.5, T_JASOOS1 + 0.4, S[2] + 0.5, T_CAM2 + 0.5,
            S[3] + 0.5, T_TIMER3 + 0.5, S[4] + 0.5, T_AC4 + 0.5, S[5] + 0.5, T_CHAI5 + 0.5],
           "house", 92)
