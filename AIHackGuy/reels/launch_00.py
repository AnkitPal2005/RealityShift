"""AI Hack Guy - "Chotu Ka Roz Ka Jugaad" launch (Episode 0, ~26 s, 6 lines, 2 shots each). New DR shaded look (dr_cast.py).

Introduces the coder, Chotu and Uncle, promises one real AI trick a day, and lets the comments pick episode 1.

Usage:  python reels/launch_00.py [--preview]      voice: output/launch_00/files/narrator.wav + words.json
"""
import math
import os
import sys

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
from studio import Reel, W, H  # noqa: E402
from hackguy import GOLD, INK, WHITE, clamp, ease, sh, text  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
import dr_cast as dc  # noqa: E402
from dr_cast import FEET, balcony, desk, person, room, router, _contact_shadow  # noqa: E402
from core.engine import glow, hexc  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "मोहल्ले|MOHALLE के|KE हर|HAR जुगाड़|JUGAAD के|KE पीछे|PEECHHE एक|EK लड़का|LADKA है,|HAI, और|AUR आज|AAJ वो|WO पहली|PEHLI बार|BAAR सामने|SAAMNE आया|AAYA है।|HAI.",
    "नाम|NAAM है|HAI एआई|AI हैक|HACK गाय,|GUY, जो|JO कोड|CODE और|AUR एआई|AI से|SE हर|HAR उलझन|ULJHAN सुलझा|SULJHA देता|DETA है।|HAI.",
    "ये|YE है|HAI छोटू,|CHOTU, जिसके|JISKE पास|PAAS रोज|ROZ एक|EK नई|NAYI मुसीबत|MUSEEBAT होती|HOTI है।|HAI.",
    "और|AUR ये|YE हैं|HAIN अंकल,|UNCLE, जो|JO हर|HAR जुगाड़|JUGAAD पकड़ने|PAKADNE की|KI कोशिश|KOSHISH में|MEIN रहते|REHTE हैं।|HAIN.",
    "कल|KAL से|SE रोज|ROZ एक|EK मुसीबत|MUSEEBAT आएगी,|AAYEGI, और|AUR साथ|SAATH में|MEIN एक|EK असली|ASLI एआई|AI ट्रिक।|TRICK.",
    "पहली|PEHLI मुसीबत|MUSEEBAT तुम|TUM चुनोगे,|CHUNOGE, तो|TO कमेंट|COMMENT में|MEIN लिखो|LIKHO छोटू|CHOTU की|KI कौन|KAUN सी|SI परेशानी|PARESHANI चाहिए।|CHAHIYE.",
)]

R = Reel("launch_00", LINES, {"JUGAAD", "LADKA", "SAAMNE", "AI", "HACK", "GUY", "CODE", "ULJHAN", "CHOTU", "MUSEEBAT", "UNCLE", "PAKADNE",
                              "ROZ", "ASLI", "TRICK", "TUM", "COMMENT", "PARESHANI"})
cue = R.cue
T_SAAMNE = cue(0, "SAAMNE")
T_CODE = cue(1, "CODE")
T_NAYI = cue(2, "MUSEEBAT")
T_PAKAD = cue(3, "PAKADNE")
T_TRICK = cue(4, "ASLI")
T_COMM = cue(5, "COMMENT")
S = R.start + [R.dur]


def lt(t, k):
    """Seconds into scene k."""
    return t - S[k]


def cam(ctx, cx, cy, z):
    """Zoom z around the point (cx, cy) of the 1080x1920 frame."""
    ctx.translate(540, 960)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def drift(t, k, a=0.04):
    return 1.0 + a * ease(clamp(lt(t, k) / max(0.5, S[k + 1] - S[k])))


def dim(ctx, a):
    if a > 0:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(0.02, 0.01, 0.06, a)
        ctx.fill()


# ---------------------------------------------------------------- scenes
def s1_saamne(ctx, t):
    """Dark room, a figure at the glowing desk; on SAAMNE the LEDs come on and he turns to us."""
    on = clamp((t - T_SAAMNE + 0.2) / 0.4)
    ctx.save()
    cam(ctx, 600, 960 - 120 * on, drift(t, 0, 0.06) + 0.12 * on)
    room(ctx, t)
    desk(ctx, 820, 1130, t, 0.85)
    _contact_shadow(ctx, 470, FEET + 150, rx=130, a=0.5)
    person(ctx, 470, FEET + 150, 0.88, t, "hacker", "smile" if on > 0.5 else "calm", "cheer" if on > 0.5 else "stand", "stand",
           ("fist", "relaxed"), look=(0.0 if on > 0.5 else 0.6, 0), talk=on > 0.5 and R.loud(t) > 0.2)
    ctx.restore()
    dim(ctx, 0.72 * (1 - on))
    if on < 1:
        glow(ctx, 820, 900, 360, hexc("#3ADFFF"), 0.5 * (1 - on))
    hook(ctx, t, "MOHALLE KA JUGAADU", "AA GAYA!", 2.6)


def s2_naam(ctx, t):
    """Close-up with the glowing headphones; on CODE cut to the desk, typing."""
    if t < T_CODE - 0.1:
        ctx.save()
        cam(ctx, 540, 960, drift(t, 1, 0.05))
        room(ctx, t)
        desk(ctx, 880, 1500, t, 1.6)
        s = 2.3
        person(ctx, 520, 820 + 800 * s, s, t, "hacker", "joy", "think", "stand", ("fist", "relaxed"), look=(0.3, 0), talk=R.loud(t) > 0.2)
        ctx.restore()
    else:
        ctx.save()
        cam(ctx, 700, 1000, 1.25 + 0.05 * clamp((t - T_CODE) / 2))
        room(ctx, t)
        desk(ctx, 760, 1130, t, 0.95)
        person(ctx, 520, FEET + 150, 0.88, t, "hacker", "smile", "type", "type", ("relaxed", "relaxed"), look=(0.7, 0.2), flip=False)
        ctx.restore()
        glow(ctx, 760, 800, 420, hexc("#3ADFFF"), 0.18 + 0.08 * math.sin(t * 8))


def s3_chotu(ctx, t):
    """Chotu runs in, panicking; then his face close."""
    q = clamp(lt(t, 2) / 1.2)
    if t < T_NAYI - 0.15:
        ctx.save()
        cam(ctx, 540, 1000, drift(t, 2, 0.05))
        room(ctx, t)
        desk(ctx, 940, 1130, t, 0.7)
        x = -120 + 620 * ease(q)
        _contact_shadow(ctx, x, FEET + 230, rx=90, a=0.5)
        person(ctx, x, FEET + 230, 0.72, t, "chotu", "shock", "cheer", "cheer", ("open", "open"), walk=1.0 - q, look=(0.4, 0))
        ctx.restore()
    else:
        ctx.save()
        room(ctx, t)
        s = 2.2
        person(ctx, 540, 820 + 809 * s, s, t, "chotu", "shock", "shrug", "shrug", ("open", "open"), look=(0, 0), talk=R.loud(t) > 0.2)
        ctx.restore()
        for k in range(3):                                                    # sweat drops
            u = (t * 1.4 + k / 3) % 1
            sh.soft(ctx, 330 + 410 * k / 2, 560 + 160 * u, 10, 16, (0.7, 0.9, 1.0), 0.8 * (1 - u))


def s4_uncle(ctx, t):
    """Uncle on his balcony; on PAKADNE the camera pushes in on his suspicious face."""
    z = 1.0 + 1.1 * ease(clamp((t - T_PAKAD + 0.1) / 0.5))
    ctx.save()
    cam(ctx, 600 - 0 * z, 960 - 330 * (z - 1) / 1.1, z * drift(t, 3, 0.03))
    balcony(ctx, t)
    router(ctx, 300, 760, t)
    _contact_shadow(ctx, 600, 1300, rx=120, a=0.5)
    person(ctx, 600, 1300, 0.90, t, "uncle", "anger" if z > 1.5 else "firm", "point" if z < 1.5 else "hips", "hips", ("open", "relaxed"),
           look=(-0.7 if z > 1.5 else 0.0, 0), talk=R.loud(t) > 0.2)
    ctx.restore()


def s5_roz(ctx, t):
    """All three in the room; on ASLI the screens flash and a sparkle rises from the laptop behind them."""
    f = clamp((t - T_TRICK) / 0.5)
    ctx.save()
    cam(ctx, 560, 980, 1.0 + 0.06 * ease(clamp(lt(t, 4) / 3)))
    room(ctx, t)
    desk(ctx, 960, 1130, t, 0.6)
    if f > 0:
        glow(ctx, 960, 900, 260, hexc("#6AFF9A"), 0.30 * f)
        for k in range(14):
            u = (t * 0.9 + k / 14) % 1
            sh.soft(ctx, 960 + 120 * math.sin(k * 2.1 + u * 3), 920 - 520 * u, 7, 7, (0.6, 1.0, 0.8), 0.9 * (1 - u) * f)
    for x, sc, who, md, l, r, k in ((230, 0.84, "uncle", "firm", "stand", "hips", ("relaxed", "relaxed")),
                                    (520, 0.90, "hacker", "joy", "wave" if f > 0 else "stand", "stand", ("open", "relaxed")),
                                    (800, 0.68, "chotu", "joy" if f > 0 else "hope", "cheer", "cheer", ("fist", "fist"))):
        _contact_shadow(ctx, x, FEET + 180, rx=100, a=0.5)
        person(ctx, x, FEET + 180, sc, t, who, md, l, r, k, bob=18 * abs(math.sin(t * 8)) * f if who == "chotu" else 0)
    ctx.restore()


def s6_tum(ctx, t):
    """He points at the viewer, Chotu nods beside him; a comment bubble pops up near the comment button."""
    ctx.save()
    cam(ctx, 520, 820, 1.35 + 0.05 * ease(clamp(lt(t, 5) / 3)))
    room(ctx, t)
    desk(ctx, 960, 1130, t, 0.7)
    person(ctx, 700, FEET + 230, 0.70, t, "chotu", "smile", "stand", "think", ("relaxed", "open"), look=(-0.6, 0), bob=6 * abs(math.sin(t * 5)))
    person(ctx, 420, FEET + 160, 0.90, t, "hacker", "smile", "point", "stand", ("open", "relaxed"), look=(0, 0), talk=R.loud(t) > 0.2)
    ctx.restore()
    q = pop(t, T_COMM - 0.1)
    if q:
        sh.box(ctx, 540 - 230 * q, 300, 460 * q, 110, 30, (0.98, 0.84, 0.16), edge=0)
        if q > 0.6:
            text(ctx, "COMMENT KARO!", 540, 355, 60, INK)


R.scenes = [s1_saamne, s2_naam, s3_chotu, s4_uncle, s5_roz, s6_tum]
R.sfx = [("whoosh", 0.05), ("ding", T_SAAMNE), ("pop", T_CODE), ("thud", T_NAYI), ("whoosh", T_PAKAD), ("cash", T_TRICK), ("pop", T_COMM)]

if __name__ == "__main__":
    R.main([0.6, T_SAAMNE + 0.5, S[1] + 0.6, T_CODE + 0.6, S[2] + 0.6, T_NAYI + 0.4, S[3] + 0.5, T_PAKAD + 0.6, T_TRICK + 0.6, T_COMM + 0.6], None, 91)
