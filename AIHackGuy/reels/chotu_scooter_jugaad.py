"""AI Hack Guy (Mohalla Jugaad Series) - "Chotu Ne Uncle Ka Scooter 5 Minute Mein Kaise Dhunda?" (~24 s, 6 lines, 2 shots each).

Built strictly on the dr_cast.py shaded look (matching launch_00.py):
  - Figures: person(..., "hacker" | "chotu" | "uncle", ...)
  - Worlds: room(ctx, t), desk(ctx, ...), mohalla_street(ctx, t), halwai_shop(ctx, ...)
  - 2 shots per scene (wide + close-up at 820 + 800*s) with cam() + drift()
  - Every spoken item visibly drawn: scooter, running Uncle, phone timeline, Halwai shop, spiral jalebi plate.

Usage:  python reels/chotu_scooter_jugaad.py [--preview]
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
from dr_cast import FEET, balcony, desk, person, room, _contact_shadow  # noqa: E402
from core.engine import glow, hexc  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "पड़ोसी|PADOSI अंकल|UNCLE का|KA स्कूटर|SCOOTER चोरी|CHORI हुआ,|HUA, तो|TO छोटू|CHOTU ने|NE पांच|PAANCH मिनट|MINUTE में|MEIN ढूंढ|DHOONDH निकाला।|NIKAALA.",
    "सुबह|SUBAH अंकल|UNCLE भागे|BHAAGE आए,|AAYE, और|AUR बोले|BOLE मेरी|MERI गाड़ी|GAADI चोर|CHOR उठा|UTHA ले|LE गया।|GAYA.",
    "छोटू|CHOTU बोला|BOLA भैया|BHAIYA जुगाड़|JUGAAD लगाओ,|LAGAAO, तो|TO मैंने|MAINE फोन|PHONE की|KI टाइमलाइन|TIMELINE और|AUR फोटो|PHOTO चेक|CHECK की।|KI.",
    "फोटो|PHOTO में|MEIN पीछे|PEECHHE हलवाई|HALWAI की|KI दुकान|DUKAAN और|AUR गरम|GARAM जलेबी|JALEBI दिख|DIKH रही|RAHI थी।|THI.",
    "हम|HUM दुकान|DUKAAN पहुंचे|PAHUNCHE तो,|TO, स्कूटर|SCOOTER वहीं|WAHIN बाहर|BAAHAR खड़ा|KHADA मिला।|MILA.",
    "अंकल|UNCLE जलेबी|JALEBI खाकर|KHAAKAR पैदल|PAIDAL ही|HI घर|GHAR वापस|WAAPAS आ|AA गए|GAYE थे।|THE.",
)]

R = Reel("chotu_scooter_jugaad", LINES, {
    "PADOSI", "UNCLE", "SCOOTER", "CHORI", "CHOTU", "PAANCH", "MINUTE", "DHOONDH",
    "BHAAGE", "GAADI", "CHOR", "JUGAAD", "PHONE", "TIMELINE", "PHOTO", "HALWAI",
    "JALEBI", "KHADA", "PAIDAL", "WAAPAS",
})
cue = R.cue
T_SCOOT0 = cue(0, "SCOOTER")
T_CHOR1 = cue(1, "CHOR")
T_PHONE2 = cue(2, "PHONE")
T_JALEBI3 = cue(3, "JALEBI")
T_KHADA4 = cue(4, "KHADA")
T_PAIDAL5 = cue(5, "PAIDAL")
S = R.start + [R.dur]


def lt(t, k):
    return t - S[k]


def cam(ctx, cx, cy, z):
    ctx.translate(540, 960)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def drift(t, k, a=0.04):
    return 1.0 + a * ease(clamp(lt(t, k) / max(0.5, S[k + 1] - S[k])))


# ---------------------------------------------------------------- Props & Halwai Background
def jalebi_plate(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 14, 90, 26, (0, 0, 0), 0.35)
    sh.orb(ctx, 0, 0, 82, 28, (0.86, 0.90, 0.94), edge=2)
    for jx, jy in ((-26, -6), (22, -4), (-2, 4)):
        ctx.new_path()
        for k in range(28):
            a = k * 0.45
            r = 2.0 + k * 0.85
            px, py = jx + r * math.cos(a), jy + 0.55 * r * math.sin(a)
            ctx.line_to(px, py) if k else ctx.move_to(px, py)
        ctx.set_source_rgb(0.98, 0.52, 0.08)
        ctx.set_line_width(7)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.set_source_rgb(1.0, 0.80, 0.24)
        ctx.set_line_width(2.5)
        ctx.stroke_preserve()
        ctx.new_path()
    ctx.restore()


def halwai_shop(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.box(ctx, -230, -280, 460, 420, 14, (0.96, 0.86, 0.68), edge=3)
    sh.box(ctx, -190, -260, 380, 68, 12, (0.84, 0.20, 0.16), edge=2.5)
    text(ctx, "HALWAI KI DUKAAN", 0, -226, 32, GOLD, INK, 4)
    for i in range(6):
        col = (0.96, 0.52, 0.12) if i % 2 == 0 else (0.98, 0.94, 0.86)
        sh.box(ctx, -240 + i * 80, -184, 80, 52, 8, col, edge=1.5)
    sh.box(ctx, -200, -10, 400, 140, 10, (0.58, 0.34, 0.18), edge=2.5)
    jalebi_plate(ctx, 0, -18, 1.1)
    ctx.restore()


def scooter_prop(ctx, x, y, s=1.0, col=(0.16, 0.62, 0.88)):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 62, 130, 22, (0, 0, 0), 0.35)
    for wx in (-75, 78):
        sh.orb(ctx, wx, 42, 30, 30, (0.14, 0.15, 0.18), edge=2)
        sh.orb(ctx, wx, 42, 13, 13, (0.76, 0.80, 0.86), edge=1)
    sh.box(ctx, -95, -24, 140, 56, 20, col, edge=2.5)
    sh.box(ctx, -84, -42, 86, 22, 10, (0.20, 0.14, 0.12), edge=1.5)
    sh.box(ctx, 42, -94, 24, 118, 10, col, edge=2.5)
    sh.box(ctx, 22, -104, 48, 14, 6, (0.18, 0.20, 0.24), edge=1.5)
    sh.orb(ctx, 74, -84, 14, 14, GOLD, edge=1.5)
    ctx.restore()


def phone_timeline(ctx, x, y, s=1.0, show_clue=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 12, 160, 260, CYAN, 0.30)
    sh.box(ctx, -135, -240, 270, 480, 28, (0.10, 0.12, 0.18), edge=4)
    sh.box(ctx, -118, -210, 236, 420, 18, (0.12, 0.18, 0.32), edge=1.5)
    if not show_clue:
        sh.line(ctx, [(-70, 120), (-20, 20), (40, -40), (60, -110)], 8, CYAN, 0.9)
        sh.orb(ctx, 60, -115, 20, 20, (0.96, 0.28, 0.32), edge=2)
        text(ctx, "LAST STOP", 0, -172, 26, GOLD, INK, 3)
        text(ctx, "HALWAI SHOP", 0, 175, 24, WHITE, INK, 3)
    else:
        halwai_shop(ctx, 0, 35, 0.46)
        text(ctx, "LAST PHOTO!", 0, -172, 28, GOLD, INK, 3)
    ctx.restore()


def mohalla_road(ctx, t):
    """Shaded sunset mohalla road extending balcony city down to the street."""
    balcony(ctx, t)
    sh.box(ctx, -40, 1220, W + 80, 740, 0, (0.14, 0.14, 0.19), edge=0)
    for rx in range(40, W, 180):
        sh.box(ctx, rx, 1460, 96, 16, 4, (0.85, 0.78, 0.50), edge=0)


# ---------------------------------------------------------------- 6 scenes (2 shots each)
def s1_hook(ctx, t):
    if t < T_SCOOT0 + 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 0, 0.06))
        mohalla_road(ctx, t)
        _contact_shadow(ctx, 320, 1340, rx=100, a=0.5)
        person(ctx, 320, 1340, 0.76, t, "chotu", "joy", "cheer", "point", ("open", "open"),
               look=(0.5, -0.1), talk=R.loud(t) > 0.2)
        scooter_prop(ctx, 730, 1240, 1.15)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 0, 0.05))
        mohalla_road(ctx, t)
        s = 2.05
        person(ctx, 540, 820 + 800 * s, s, t, "chotu", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    hook(ctx, t, "SCOOTER CHORI?!", "5 MINUTE MEIN MILA!", 2.6)
    label(ctx)


def s2_panic(ctx, t):
    q = clamp(lt(t, 1) / 1.1)
    if t < T_CHOR1 - 0.15:
        ctx.save()
        cam(ctx, 540, 1000, drift(t, 1, 0.05))
        room(ctx, t)
        desk(ctx, 940, 1130, t, 0.7)
        ux = -100 + 520 * ease(q)
        _contact_shadow(ctx, ux, FEET + 180, rx=115, a=0.5)
        person(ctx, ux, FEET + 180, 0.84, t, "uncle", "shock", "cheer", "cheer", ("open", "open"),
               walk=1.0 - q, look=(0.6, 0.0), talk=R.loud(t) > 0.2)
        _contact_shadow(ctx, 780, FEET + 180, rx=115, a=0.5)
        person(ctx, 780, FEET + 180, 0.86, t, "hacker", "shock", "stand", "stand", ("relaxed", "relaxed"),
               look=(-0.7, 0.0))
        ctx.restore()
    else:
        ctx.save()
        room(ctx, t)
        s = 2.15
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    label(ctx)


def s3_jugaad(ctx, t):
    if t < T_PHONE2 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 2, 0.05))
        room(ctx, t)
        desk(ctx, 920, 1130, t, 0.75)
        _contact_shadow(ctx, 320, FEET + 180, rx=95, a=0.5)
        _contact_shadow(ctx, 640, FEET + 180, rx=115, a=0.5)
        person(ctx, 320, FEET + 180, 0.72, t, "chotu", "hope", "point", "stand", ("open", "relaxed"),
               look=(0.6, 0.0), talk=R.loud(t) > 0.2)
        person(ctx, 640, FEET + 180, 0.88, t, "hacker", "smile", "think", "stand", ("relaxed", "relaxed"),
               look=(-0.5, 0.0))
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 2, 0.06))
        room(ctx, t)
        person(ctx, 320, FEET + 180, 0.86, t, "hacker", "smile", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        phone_timeline(ctx, 740, 820, 1.15, show_clue=False)
        ctx.restore()
    label(ctx)


def s4_clue(ctx, t):
    if t < T_JALEBI3 - 0.15:
        ctx.save()
        cam(ctx, 540, 920, drift(t, 3, 0.06))
        room(ctx, t)
        person(ctx, 300, FEET + 180, 0.84, t, "hacker", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        phone_timeline(ctx, 740, 820, 1.18, show_clue=True)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 900, drift(t, 3, 0.08))
        mohalla_road(ctx, t)
        halwai_shop(ctx, 540, 980, 1.55)
        jalebi_plate(ctx, 540, 955, 1.55)
        ctx.restore()
        glow(ctx, 540, 955, 240, hexc("#FFD24A"), 0.28)
    label(ctx)


def s5_found(ctx, t):
    if t < T_KHADA4 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 4, 0.05))
        mohalla_road(ctx, t)
        halwai_shop(ctx, 640, 980, 1.12)
        scooter_prop(ctx, 720, 1260, 1.15)
        _contact_shadow(ctx, 270, 1340, rx=95, a=0.5)
        person(ctx, 270, 1340, 0.76, t, "chotu", "joy", "cheer", "cheer", ("fist", "fist"),
               look=(0.6, 0.0), bob=16 * abs(math.sin(t * 8)))
        ctx.restore()
        confetti(ctx, t, S[4] + 0.1, 540, 540, 8, 60)
    else:
        ctx.save()
        mohalla_road(ctx, t)
        halwai_shop(ctx, 640, 980, 1.15)
        s = 2.0
        person(ctx, 420, 820 + 800 * s, s, t, "chotu", "joy", "point", "cheer", ("open", "fist"),
               look=(0.3, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
        confetti(ctx, t, T_KHADA4 - 0.1, 540, 540, 8, 60)
    label(ctx)


def s6_laugh(ctx, t):
    q = clamp(lt(t, 5) / 1.2)
    if t < T_PAIDAL5 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 5, 0.05))
        mohalla_road(ctx, t)
        ux = 280 + 80 * q
        _contact_shadow(ctx, ux, 1340, rx=110, a=0.5)
        person(ctx, ux, 1340, 0.84, t, "uncle", "shock", "stand", "hips", ("open", "relaxed"),
               walk=1.0 - q, look=(0.6, 0.0))
        jalebi_plate(ctx, ux - 95, 1020, 0.85)
        _contact_shadow(ctx, 640, 1340, rx=110, a=0.5)
        person(ctx, 640, 1340, 0.86, t, "hacker", "joy", "wave", "stand", ("open", "relaxed"),
               look=(-0.5, 0.0))
        _contact_shadow(ctx, 880, 1340, rx=90, a=0.5)
        person(ctx, 880, 1340, 0.72, t, "chotu", "joy", "cheer", "cheer", ("fist", "fist"),
               look=(-0.6, 0.0), bob=10 * abs(math.sin(t * 7)))
        ctx.restore()
    else:
        ctx.save()
        mohalla_road(ctx, t)
        s = 2.1
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "shock", "shrug", "shrug", ("open", "open"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        jalebi_plate(ctx, 320, 1180, 1.1)
        ctx.restore()
    label(ctx)


R.scenes = [s1_hook, s2_panic, s3_jugaad, s4_clue, s5_found, s6_laugh]
R.sfx = [
    ("pop", 0.05), ("thud", T_CHOR1), ("whoosh", T_PHONE2),
    ("ding", T_JALEBI3), ("cash", T_KHADA4), ("pop", T_PAIDAL5),
]

if __name__ == "__main__":
    R.main([0.6, T_SCOOT0 + 0.5, S[1] + 0.5, T_CHOR1 + 0.4, S[2] + 0.5, T_PHONE2 + 0.5,
            S[3] + 0.5, T_JALEBI3 + 0.5, S[4] + 0.5, T_KHADA4 + 0.5, S[5] + 0.5, T_PAIDAL5 + 0.5],
           None, 91)
