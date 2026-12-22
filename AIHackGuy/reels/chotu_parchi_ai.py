"""AI Hack Guy (Mohalla Jugaad Series) - "Doctor Ki Parchi Samajh Nahi Aayi? 5 Second AI Hack!" (~24 s, 6 lines, 2 shots each).

Edutainment (Learn + Laugh) on dr_cast.py shaded standard + BG music ("house" @ 94):
  - Real practical AI trick: Snap a photo of any messy prescription / tough English notice ->
    upload to ChatGPT/Gemini -> prompt: "Explain in simple Hindi".
  - Entertaining Mohalla story: Uncle mocks Chotu while squinting at a messy prescription, gets amazed
    when AI translates it in 5 seconds, and asks Chotu to install it on his phone!

Usage:  python reels/chotu_parchi_ai.py [--preview]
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
    "अंकल|UNCLE डॉक्टर|DOCTOR की|KI पर्ची|PARCHI पर|PAR अटक|ATAK गए,|GAYE, तो|TO छोटू|CHOTU ने|NE एआई|AI से|SE पांच|PAANCH सेकंड|SECOND में|MEIN पढ़|PADH दी।|DI.",
    "अंकल|UNCLE को|KO दवाई|DAWAI का|KA नाम|NAAM समझ|SAMAJH नहीं|NAHI आया,|AAYA, और|AUR छोटू|CHOTU पर|PAR गुस्सा|GUSSA करने|KARNE लगे।|LAGE.",
    "छोटू|CHOTU हंसकर|HANSKAR बोला|BOLA चैलेंज|CHALLENGE पक्का,|PAKKA, तो|TO मैंने|MAINE एआई|AI में|MEIN फोटो|PHOTO डाली।|DAALI.",
    "और|AUR बस|BAS एक|EK लाइन|LINE लिखी,|LIKHI, इसे|ISE आसान|AASAAN हिंदी|HINDI में|MEIN समझा|SAMJHA दो।|DO.",
    "पांच|PAANCH सेकंड|SECOND में|MEIN एआई|AI ने|NE हर|HAR गोली|GOLI और|AUR टाइम|TIME साफ|SAAF लिख|LIKH दिया।|DIYA.",
    "अब|AB अंकल|UNCLE खुद|KHUD बोल|BOL रहे|RAHE हैं,|HAIN, ये|YE ऐप|APP मेरे|MERE फोन|PHONE में|MEIN भी|BHI डाल|DAAL दो।|DO.",
)]

R = Reel("chotu_parchi_ai", LINES, {
    "UNCLE", "DOCTOR", "PARCHI", "CHOTU", "AI", "PAANCH", "SECOND", "PADH",
    "DAWAI", "GUSSA", "CHALLENGE", "PHOTO", "LINE", "AASAAN", "HINDI", "SAMJHA",
    "GOLI", "TIME", "SAAF", "APP", "PHONE",
})
cue = R.cue
T_PADH0 = cue(0, "PADH")
T_GUSSA1 = cue(1, "GUSSA")
T_PHOTO2 = cue(2, "PHOTO")
T_HINDI3 = cue(3, "HINDI")
T_SAAF4 = cue(4, "SAAF")
T_APP5 = cue(5, "APP")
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
def parchi_paper(ctx, x, y, s=1.0):
    """Messy doctor prescription sheet with Rx + squiggly lines."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 6, 10, 120, 160, (0, 0, 0), 0.35)
    sh.box(ctx, -105, -145, 210, 290, 12, (0.98, 0.96, 0.90), edge=2.5)
    text(ctx, "Rx", -58, -96, 44, (0.16, 0.36, 0.72), INK, 2)
    for k in range(4):
        yy = -35 + k * 42
        pts = [(-75 + j * 24, yy + (10 if j % 2 else -8)) for j in range(7)]
        sh.line(ctx, pts, 4, (0.24, 0.28, 0.38), 0.85)
    ctx.restore()


def ai_phone(ctx, x, y, mode="upload", s=1.0):
    """Smartphone showing AI App: 'upload' photo, 'prompt', or 'result'."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 12, 165, 265, CYAN, 0.35)
    sh.box(ctx, -140, -245, 280, 490, 28, (0.10, 0.12, 0.18), edge=4)
    sh.box(ctx, -122, -214, 244, 428, 18, (0.08, 0.16, 0.28), edge=1.5)
    if mode == "upload":
        text(ctx, "AI APP", 0, -172, 28, CYAN, INK, 3)
        parchi_paper(ctx, 0, -10, 0.56)
        sh.box(ctx, -95, 130, 190, 48, 14, (0.16, 0.76, 0.44), edge=0)
        text(ctx, "PHOTO UPLOADED", 0, 154, 20, WHITE, INK, 2)
    elif mode == "prompt":
        text(ctx, "PROMPT:", 0, -162, 26, GOLD, INK, 3)
        sh.box(ctx, -104, -105, 208, 180, 16, (0.14, 0.22, 0.38), edge=1.5)
        text(ctx, "EXPLAIN IN", 0, -45, 26, WHITE, INK, 3)
        text(ctx, "SIMPLE HINDI", 0, 5, 28, GOLD, INK, 3)
        text(ctx, "+ TIMINGS", 0, 50, 24, CYAN, INK, 2)
    else:
        text(ctx, "AI RESULT", 0, -172, 28, (0.24, 0.92, 0.54), INK, 3)
        sh.box(ctx, -106, -118, 212, 92, 14, (0.14, 0.26, 0.38), edge=1.5)
        text(ctx, "1. SUBAH-SHAAM", 0, -82, 22, WHITE, INK, 2)
        text(ctx, "KHAANE KE BAAD", 0, -52, 18, GOLD, INK, 2)
        sh.box(ctx, -106, 0, 212, 92, 14, (0.14, 0.26, 0.38), edge=1.5)
        text(ctx, "2. RAAT KO 1 GOLI", 0, 36, 21, WHITE, INK, 2)
        text(ctx, "GARAM PAANI SE", 0, 66, 18, CYAN, INK, 2)
    ctx.restore()


# ---------------------------------------------------------------- 6 scenes (2 shots each)
def s1_hook(ctx, t):
    if t < T_PADH0 + 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 0, 0.06))
        balcony(ctx, t)
        _contact_shadow(ctx, 360, 1300, rx=115, a=0.5)
        person(ctx, 360, 1300, 0.86, t, "uncle", "shock", "point", "stand", ("open", "relaxed"),
               look=(0.6, 0.1), talk=R.loud(t) > 0.2)
        parchi_paper(ctx, 690, 960, 1.05)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 0, 0.05))
        balcony(ctx, t)
        s = 2.05
        person(ctx, 540, 820 + 800 * s, s, t, "chotu", "joy", "point", "cheer", ("open", "fist"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    hook(ctx, t, "DOCTOR KI PARCHI?!", "5 SEC AI HACK!", 2.6)
    label(ctx)


def s2_gussa(ctx, t):
    if t < T_GUSSA1 - 0.15:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 1, 0.05))
        balcony(ctx, t)
        _contact_shadow(ctx, 540, 1300, rx=115, a=0.5)
        person(ctx, 540, 1300, 0.88, t, "uncle", "anger", "point", "hips", ("open", "relaxed"),
               look=(0.0, 0.2), talk=R.loud(t) > 0.2)
        parchi_paper(ctx, 270, 940, 0.95)
        ctx.restore()
    else:
        ctx.save()
        balcony(ctx, t)
        s = 2.15
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "anger", "hips", "hips", ("fist", "fist"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
    label(ctx)


def s3_upload(ctx, t):
    if t < T_PHOTO2 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 2, 0.05))
        room(ctx, t)
        desk(ctx, 920, 1130, t, 0.75)
        _contact_shadow(ctx, 310, FEET + 180, rx=95, a=0.5)
        _contact_shadow(ctx, 640, FEET + 180, rx=115, a=0.5)
        person(ctx, 310, FEET + 180, 0.72, t, "chotu", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.6, 0.0), talk=R.loud(t) > 0.2)
        person(ctx, 640, FEET + 180, 0.88, t, "hacker", "smile", "type", "stand", ("relaxed", "relaxed"),
               look=(-0.5, 0.0))
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 2, 0.06))
        room(ctx, t)
        person(ctx, 300, FEET + 180, 0.86, t, "hacker", "smile", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        ai_phone(ctx, 740, 820, "upload", 1.15)
        ctx.restore()
    label(ctx)


def s4_prompt(ctx, t):
    if t < T_HINDI3 - 0.15:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 3, 0.05))
        room(ctx, t)
        person(ctx, 300, FEET + 180, 0.86, t, "hacker", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        ai_phone(ctx, 740, 820, "prompt", 1.15)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 840, drift(t, 3, 0.06))
        room(ctx, t)
        ai_phone(ctx, 540, 840, "prompt", 1.75)
        ctx.restore()
    label(ctx)


def s5_result(ctx, t):
    if t < T_SAAF4 - 0.15:
        ctx.save()
        cam(ctx, 540, 940, drift(t, 4, 0.05))
        room(ctx, t)
        person(ctx, 300, FEET + 180, 0.86, t, "hacker", "joy", "point", "stand", ("open", "relaxed"),
               look=(0.7, -0.1), talk=R.loud(t) > 0.2)
        ai_phone(ctx, 740, 820, "result", 1.18)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 540, 840, drift(t, 4, 0.06))
        room(ctx, t)
        ai_phone(ctx, 540, 840, "result", 1.75)
        ctx.restore()
        confetti(ctx, t, T_SAAF4 - 0.1, 540, 540, 8, 60)
    label(ctx)


def s6_payoff(ctx, t):
    if t < T_APP5 - 0.15:
        ctx.save()
        cam(ctx, 540, 980, drift(t, 5, 0.05))
        room(ctx, t)
        _contact_shadow(ctx, 270, FEET + 180, rx=115, a=0.5)
        person(ctx, 270, FEET + 180, 0.86, t, "uncle", "joy", "point", "stand", ("open", "open"),
               look=(0.7, 0.0), talk=R.loud(t) > 0.2)
        _contact_shadow(ctx, 610, FEET + 180, rx=110, a=0.5)
        person(ctx, 610, FEET + 180, 0.86, t, "hacker", "joy", "wave", "stand", ("open", "relaxed"),
               look=(-0.5, 0.0))
        _contact_shadow(ctx, 870, FEET + 180, rx=95, a=0.5)
        person(ctx, 870, FEET + 180, 0.72, t, "chotu", "joy", "cheer", "cheer", ("fist", "fist"),
               look=(-0.6, 0.0), bob=12 * abs(math.sin(t * 8)))
        ctx.restore()
    else:
        ctx.save()
        room(ctx, t)
        s = 2.1
        person(ctx, 540, 820 + 800 * s, s, t, "uncle", "joy", "point", "stand", ("open", "open"),
               look=(0.0, 0.0), talk=R.loud(t) > 0.2)
        ctx.restore()
        confetti(ctx, t, T_APP5 - 0.1, 540, 540, 8, 60)
    label(ctx)


R.scenes = [s1_hook, s2_gussa, s3_upload, s4_prompt, s5_result, s6_payoff]
R.sfx = [
    ("whoosh", 0.05), ("thud", T_GUSSA1), ("pop", T_PHOTO2),
    ("ding", T_HINDI3), ("cash", T_SAAF4), ("pop", T_APP5),
]

if __name__ == "__main__":
    R.main([0.6, T_PADH0 + 0.5, S[1] + 0.5, T_GUSSA1 + 0.4, S[2] + 0.5, T_PHOTO2 + 0.5,
            S[3] + 0.5, T_HINDI3 + 0.5, S[4] + 0.5, T_SAAF4 + 0.5, S[5] + 0.5, T_APP5 + 0.5],
           "house", 94)
