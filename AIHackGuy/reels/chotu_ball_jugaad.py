"""AI Hack Guy (Mohalla Jugaad Series) - "Uncle Ne Ball Chheeni, AI Se Free Samosa Poster Banakar Wapas Li!" (~23 s, 6 lines, 2 shots each).

Pure relatable Mohalla comedy + clever AI poster twist (dr_cast.py shaded look + BG music "house" @ 93):
  1. Hook: Chotu hits a six -> ball flies to Uncle's balcony -> "CRICKET BALL CHHEENI? 5 MIN MEIN WAPAS!"
  2. Sixer: Chotu swings cricket bat, red ball arcs onto Uncle's balcony.
  3. Lock: Uncle grabs the ball angrily and locks the door.
  4. AI Poster: Chotu runs to AI Hack Guy -> AI Hack Guy generates a glowing "FREE SAMOSA!" poster on laptop/phone.
  5. Samosa Bait: Uncle sees "FREE SAMOSA!" on his phone, drops the ball, and sprints out!
  6. Payoff: Chotu grabs his ball with confetti while Uncle returns empty-handed!

Usage:  python reels/chotu_ball_jugaad.py [--preview]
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
    "अंकल|UNCLE ने|NE छोटू|CHOTU की|KI क्रिकेट|CRICKET बॉल|BALL छीन|CHHEEN ली,|LI, तो|TO एआई|AI से|SE पांच|PAANCH मिनट|MINUTE में|MEIN वापस|WAAPAS निकाल|NIKAAL ली।|LI.",
    "छोटू|CHOTU ने|NE जोर|ZOR से|SE छक्का|CHHAKKA मारा,|MAARA, और|AUR बॉल|BALL सीधे|SEEDHE अंकल|UNCLE की|KI बालकनी|BALCONY में|MEIN जा|JA गिरी।|GIRI.",
    "अंकल|UNCLE ने|NE गुस्से|GUSSE में|MEIN बॉल|BALL उठाई,|UTHAAI, और|AUR दरवाजे|DARWAAZE पर|PAR ताला|TAALA लगा|LAGA दिया।|DIYA.",
    "छोटू|CHOTU बोला|BOLA भैया|BHAIYA कुछ|KUCHH करो,|KARO, तो|TO मैंने|MAINE एआई|AI से|SE फ्री|FREE समोसा|SAMOSA पोस्टर|POSTER बना|BANA दिया।|DIYA.",
    "पोस्टर|POSTER देखते|DEKHTE ही|HI अंकल,|UNCLE, बॉल|BALL वहीं|WAHIN छोड़कर|CHHODKAR समोसे|SAMOSE लेने|LENE भागे।|BHAAGE.",
    "छोटू|CHOTU ने|NE आराम|AARAAM से|SE बॉल|BALL उठाई,|UTHAAI, और|AUR अंकल|UNCLE खाली|KHAALI हाथ|HAATH वापस|WAAPAS आ|AA रहे|RAHE हैं।|HAIN.",
)]

R = Reel("chotu_ball_jugaad", LINES, {
    "UNCLE", "CHOTU", "CRICKET", "BALL", "CHHEEN", "AI", "PAANCH", "MINUTE",
    "WAAPAS", "CHHAKKA", "BALCONY", "GUSSE", "TAALA", "FREE", "SAMOSA",
    "POSTER", "SAMOSE", "BHAAGE", "KHAALI", "HAATH",
})
cue = R.cue
T_BALL0 = cue(0, "BALL")
T_BALC1 = cue(1, "BALCONY")
T_TAALA2 = cue(2, "TAALA")
T_SAMOSA3 = cue(3, "SAMOSA")
T_BHAAGE4 = cue(4, "BHAAGE")
T_KHAALI5 = cue(5, "KHAALI")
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
def cricket_ball(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.orb(ctx, 0, 0, 26, 26, (0.86, 0.14, 0.18), edge=2)
    sh.line(ctx, [(-16, -12), (0, 0), (16, 12)], 3, WHITE, 0.85)
    ctx.restore()


def cricket_bat(ctx, x, y, ang=-0.4, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    sh.box(ctx, -18, -120, 36, 150, 8, (0.86, 0.68, 0.42), edge=2)
    sh.box(ctx, -7, -185, 14, 68, 5, (0.18, 0.22, 0.30), edge=1.5)
    ctx.restore()


def padlock(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.new_path()
    ctx.arc(0, -28, 28, math.pi, 0)
    ctx.set_source_rgb(0.76, 0.80, 0.86)
    ctx.set_line_width(12)
    ctx.stroke()
    sh.box(ctx, -40, -24, 80, 70, 12, GOLD, edge=2.5)
    sh.orb(ctx, 0, 8, 9, 9, INK, edge=0)
    ctx.restore()


def samosa_poster(ctx, x, y, s=1.0):
    """Glowing AI-generated 'FREE SAMOSA TODAY!' poster."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 10, 180, 240, GOLD, 0.38)
    sh.box(ctx, -150, -210, 300, 420, 22, (0.12, 0.14, 0.24), edge=4)
    sh.box(ctx, -134, -190, 268, 74, 14, (0.94, 0.22, 0.22), edge=0)
    text(ctx, "FREE SAMOSA!", 0, -152, 34, GOLD, INK, 4)
    # golden crispy samosa triangle
    sh.form(ctx, [(0, -45), (78, 85), (-78, 85)], (0.96, 0.66, 0.16), edge=3)
    text(ctx, "COLONY GATE", 0, 146, 30, WHITE, INK, 3)
    ctx.restore()


# ---------------------------------------------------------------- 6 scenes (2 shots each)
def s1_hook(ctx, t):
    if t < T_BALL0 + 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 0, 0.06))
        balcony(ctx, t)
        _contact_shadow(ctx, 320, 1300, rx=95, a=0.5)
        person(ctx, 320, 1300, 0.76, t, "chotu", "joy", "cheer", "point", ("open", "open"),
               look=(0.6, -0.2), talk=R.loud(t) > 0.2)
        cricket_bat(ctx, 210, 1050, -0.5, 1.0)
        _contact_shadow(ctx, 740, 1300, rx=115, a=0.5)
        person(ctx, 740, 1300, 0.88, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               look=(-0.6, 0.0))
        cricket_ball(ctx, 640, 960, 1.2)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 0, 0.05))
        balcony(ctx, t)
        s = 2.05
        person(ctx, 540, 820 + 800 * s, s, t, "chotu", "joy", "point", "cheer", ("open", "fist"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    hook(ctx, t, "BALL CHHEEN LI?!", "5 MINUTE MEIN WAPAS!", 2.6)
    label(ctx)


def s2_sixer(ctx, t):
    u = clamp(lt(t, 1) / 1.2)
    if t < T_BALC1 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 1, 0.05))
        balcony(ctx, t)
        _contact_shadow(ctx, 280, 1320, rx=95, a=0.5)
        person(ctx, 280, 1320, 0.76, t, "chotu", "joy", "cheer", "point", ("fist", "open"),
               look=(0.7, -0.4))
        cricket_bat(ctx, 360, 1020, -1.1 + 0.8 * u, 1.05)
        bx = 400 + 460 * u
        by = 920 - 480 * math.sin(math.pi * u * 0.7)
        cricket_ball(ctx, bx, by, 1.15)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 680, 820, 1.35 + 0.06 * u)
        balcony(ctx, t)
        _contact_shadow(ctx, 660, 1300, rx=115, a=0.5)
        person(ctx, 660, 1300, 0.88, t, "uncle", "shock", "cheer", "stand", ("open", "relaxed"),
               look=(-0.3, -0.4))
        cricket_ball(ctx, 560, 960, 1.3)
        ctx.restore()
    label(ctx)


def s3_lock(ctx, t):
    if t < T_TAALA2 - 0.15:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 2, 0.06))
        balcony(ctx, t)
        _contact_shadow(ctx, 540, 1300, rx=115, a=0.5)
        person(ctx, 540, 1300, 0.88, t, "uncle", "anger", "hips", "point", ("relaxed", "open"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        cricket_ball(ctx, 690, 960, 1.2)
        ctx.restore()
    else:
        ctx.save()
        balcony(ctx, t)
        s = 2.1
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "anger", "hips", "hips", ("fist", "fist"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        padlock(ctx, 790, 920, 1.35)
        ctx.restore()
    label(ctx)


def s4_poster(ctx, t):
    if t < T_SAMOSA3 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 3, 0.05))
        room(ctx, t)
        desk(ctx, 920, 1130, t, 0.75)
        _contact_shadow(ctx, 310, FEET + 180, rx=95, a=0.5)
        _contact_shadow(ctx, 650, FEET + 180, rx=115, a=0.5)
        person(ctx, 310, FEET + 180, 0.72, t, "chotu", "sad", "shrug", "shrug", ("open", "open"),
               look=(0.6, 0.0), talk=R.loud(t) > 0.2)
        person(ctx, 650, FEET + 180, 0.88, t, "hacker", "smile", "type", "stand", ("relaxed", "relaxed"),
               look=(-0.5, 0.0))
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 3, 0.06))
        room(ctx, t)
        person(ctx, 300, FEET + 180, 0.86, t, "hacker", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        samosa_poster(ctx, 740, 820, 1.15)
        ctx.restore()
    label(ctx)


def s5_bait(ctx, t):
    q = clamp(lt(t, 4) / 1.1)
    if t < T_BHAAGE4 - 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 4, 0.05))
        balcony(ctx, t)
        samosa_poster(ctx, 290, 800, 0.92)
        _contact_shadow(ctx, 680, 1300, rx=115, a=0.5)
        person(ctx, 680, 1300, 0.88, t, "uncle", "joy", "cheer", "cheer", ("open", "open"),
               look=(-0.6, -0.1), talk=R.loud(t) > 0.2)
        cricket_ball(ctx, 840, 1180, 1.2)
        ctx.restore()
    else:
        ctx.save()
        balcony(ctx, t)
        ux = 540 + 480 * ease(q)
        _contact_shadow(ctx, ux, 1300, rx=115, a=0.5)
        person(ctx, ux, 1300, 0.88, t, "uncle", "joy", "cheer", "cheer", ("open", "open"),
               walk=1.0, look=(0.8, 0.0))
        cricket_ball(ctx, 360, 1220, 1.3)
        ctx.restore()
    label(ctx)


def s6_payoff(ctx, t):
    q = clamp(lt(t, 5) / 1.2)
    if t < T_KHAALI5 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 5, 0.05))
        balcony(ctx, t)
        _contact_shadow(ctx, 300, 1300, rx=95, a=0.5)
        person(ctx, 300, 1300, 0.76, t, "chotu", "joy", "cheer", "point", ("fist", "open"),
               look=(0.5, 0.0), bob=14 * abs(math.sin(t * 8)))
        cricket_ball(ctx, 220, 980, 1.25)
        _contact_shadow(ctx, 740, 1300, rx=115, a=0.5)
        person(ctx, 740, 1300, 0.88, t, "uncle", "shock", "shrug", "shrug", ("open", "open"),
               walk=1.0 - q, look=(-0.6, 0.0))
        ctx.restore()
        confetti(ctx, t, S[5] + 0.1, 320, 540, 8, 60)
    else:
        ctx.save()
        balcony(ctx, t)
        s = 2.1
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "shock", "shrug", "shrug", ("open", "open"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    label(ctx)


R.scenes = [s1_hook, s2_sixer, s3_lock, s4_poster, s5_bait, s6_payoff]
R.sfx = [
    ("whoosh", 0.05), ("pop", T_BALC1), ("thud", T_TAALA2),
    ("ding", T_SAMOSA3), ("whoosh", T_BHAAGE4), ("cash", T_KHAALI5),
]

if __name__ == "__main__":
    R.main([0.6, T_BALL0 + 0.5, S[1] + 0.5, T_BALC1 + 0.4, S[2] + 0.5, T_TAALA2 + 0.5,
            S[3] + 0.5, T_SAMOSA3 + 0.5, S[4] + 0.5, T_BHAAGE4 + 0.5, S[5] + 0.5, T_KHAALI5 + 0.5],
           "house", 93)
