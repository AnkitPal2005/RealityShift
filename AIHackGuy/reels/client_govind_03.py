"""AI Hack Guy reel 03 - "Pehla client mil gaya": the true story of the first order (Govind bhai, Seth + samose Short).

Honest proof reel: the order came in, the Short was made from his story, the first one was free for trust, he liked it.
No invented quotes from the client. Clips come from the real delivered Short (client_shorts/seth_samose_short.mp4).

Usage:  python reels/client_govind_03.py [--preview]
"""
import math
import os
import subprocess
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import GOLD, INK, WHITE, clamp, darker, ease, ease_out_back, guy, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, coin, confetti, heart, record, rupee  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("दो", "DO"), ("दिन", "DIN"), ("पहले", "PEHLE"), ("रील", "REEL"), ("की", "KI"), ("दुकान", "DUKAAN"), ("खोली,", "KHOLI,"), ("और", "AUR"), ("आज", "AAJ"), ("पहला", "PEHLA"), ("ऑर्डर", "ORDER"), ("आ", "AA"), ("गया।", "GAYA.")],
    [("गोविंद", "GOVIND"), ("भाई", "BHAI"), ("ने", "NE"), ("सेठ", "SETH"), ("और", "AUR"), ("समोसे", "SAMOSE"), ("की", "KI"), ("कहानी", "KAHANI"), ("भेजी,", "BHEJI,"), ("तो", "TO"), ("मैंने", "MAINE"), ("काम", "KAAM"), ("शुरू", "SHURU"), ("किया।", "KIYA.")],
    [("मैंने", "MAINE"), ("नए", "NAYE"), ("किरदार", "KIRDAAR"), ("और", "AUR"), ("नया", "NAYA"), ("म्यूजिक", "MUSIC"), ("बनाया,", "BANAYA,"), ("तो", "TO"), ("पूरी", "POORI"), ("कहानी", "KAHANI"), ("कार्टून", "CARTOON"), ("बन", "BAN"), ("गई।", "GAYI.")],
    [("पहला", "PEHLA"), ("शॉर्ट", "SHORT"), ("मैंने", "MAINE"), ("फ्री", "FREE"), ("दिया,", "DIYA,"), ("ताकि", "TAAKI"), ("भरोसा", "BHAROSA"), ("बन", "BAN"), ("जाए।", "JAAYE.")],
    [("गोविंद", "GOVIND"), ("भाई", "BHAI"), ("ने", "NE"), ("वीडियो", "VIDEO"), ("देखा,", "DEKHA,"), ("तो", "TO"), ("उन्हें", "UNHE"), ("बहुत", "BAHUT"), ("पसंद", "PASAND"), ("आया।", "AAYA.")],
    [("आपकी", "AAPKI"), ("कहानी", "KAHANI"), ("भी", "BHI"), ("कार्टून", "CARTOON"), ("बन", "BAN"), ("सकती", "SAKTI"), ("है,", "HAI,"), ("तो", "TO"), ("अभी", "ABHI"), ("रील", "REEL"), ("लिखकर", "LIKHKAR"), ("डी एम", "DM"), ("करो।", "KARO.")],
]
R = Reel("client_govind_03", LINES, {"DUKAAN", "PEHLA", "ORDER", "GOVIND", "SETH", "SAMOSE", "KIRDAAR", "MUSIC", "CARTOON", "FREE", "BHAROSA",
                                     "PASAND", "KAHANI", "REEL", "DM"})
cue = R.cue
T_ORDER = cue(0, "ORDER")
T_GOV, T_SAM, T_SHURU = cue(1, "GOVIND"), cue(1, "SAMOSE"), cue(1, "SHURU")
T_KIR, T_MUS, T_TOON = cue(2, "KIRDAAR"), cue(2, "MUSIC"), cue(2, "CARTOON")
T_FREE, T_BHAR = cue(3, "FREE"), cue(3, "BHAROSA")
T_DEKHA, T_PAS = cue(4, "DEKHA"), cue(4, "PASAND")
T_ABHI, T_TYPE, T_DM = cue(5, "ABHI"), cue(5, "REEL"), cue(5, "DM")
HOOD = "green"

ROOT = os.path.dirname(os.path.dirname(_BASE))
SRC = os.path.join(ROOT, "client_shorts", "seth_samose_short.mp4")
CLIPS = [7.0, 15.0, 17.2, 24.5, 0.2]                           # seth with notes, samose, khilaya, pujari reveal, hook
_CL = {}


def clip(k, t):
    """Frames of the delivered Short, 12 fps, small."""
    d = os.path.join(R.files, f"clip{k}")
    if not os.path.isdir(d):
        os.makedirs(d)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(CLIPS[k]), "-i", SRC, "-t", "4", "-vf", "fps=12,scale=420:-2",
                        os.path.join(d, "%03d.png")], check=True)
    i = min(len(os.listdir(d)), 1 + int(max(0, t) * 12))
    if (k, i) not in _CL:
        _CL[k, i] = cairo.ImageSurface.create_from_png(os.path.join(d, f"{i:03d}.png"))
    return _CL[k, i]


def phone(ctx, k, x, y, w, t, rot, glow=False):
    h = w * 16 / 9
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    sh.soft(ctx, 14, 24, w * 0.75, h * 0.66, (0, 0, 0.06), 0.75)
    if glow:
        sh.soft(ctx, 0, 0, w * 1.1, h * 0.8, (1, 0.9, 0.5), 0.55)
    sh.box(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 42, (0.12, 0.12, 0.18), edge=3)
    rrect(ctx, -w / 2, -h / 2, w, h, 30)
    ctx.clip()
    s = clip(k, t)
    ctx.translate(-w / 2, -h / 2)
    ctx.scale(w / s.get_width(), h / s.get_height())
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint()
    ctx.restore()


def pop(t, at, d=0.35):
    return ease_out_back(clamp((t - at) / d)) if t >= at else 0.0


def hook(ctx, t, s1, s2, until):
    if t < until:
        a = clamp((until - t) / 0.3)
        ctx.push_group()
        sh.soft(ctx, 540, 330, 640, 200, (0.02, 0.10, 0.06), 0.7)
        text(ctx, s1, 540, 280, 118, GOLD, INK, 18)
        text(ctx, s2, 540, 404, 96, WHITE, INK, 16)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


# ---------------------------------------------------------------- scenes
def notif(ctx, x, y, w, q, title, sub, col):
    if q <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(q, q)
    sh.soft(ctx, 10, 20, w * 0.6, 110, (0, 0, 0.1), 0.6)
    sh.box(ctx, -w / 2, -80, w, 160, 36, (0.98, 0.98, 1.0), edge=3)
    sh.orb(ctx, -w / 2 + 82, 0, 48, 48, col, edge=2)
    text(ctx, "</>", -w / 2 + 82, 0, 40, WHITE)
    text(ctx, title, -w / 2 + 150, -26, 54, INK, align="l")
    text(ctx, sub, -w / 2 + 150, 34, 40, (0.35, 0.36, 0.48), align="l")
    ctx.restore()


def s_order(ctx, t):
    """Frame 0: the boy stares at his phone; the order lands and he jumps."""
    got = t >= T_ORDER - 0.1
    burst(ctx, (0.06, 0.46, 0.28) if got else (0.10, 0.16, 0.34), (0.14, 0.64, 0.38) if got else (0.16, 0.24, 0.48), t, 900)
    ctx.save()
    jump = 60 * abs(math.sin((t - T_ORDER) * 7)) * math.exp(-(t - T_ORDER) * 2.5) if got else 0
    zoom(ctx, 1.0 + 0.04 * ease(clamp(t / 2)), 540, 1000)
    guy(ctx, 540, 960 - jump, 1.05, t, HOOD, "wave" if got else "cup", "wave" if got else "down", "wow" if got and t < T_ORDER + 0.6 else "happy" if got else "sus",
        R.loud(t), (0, -0.3) if got else (-0.6, 0.6), tilt=0.04 * math.sin(t * 6) if got else 0, legs=True, swing=1.0 if got else 0)
    ctx.restore()
    confetti(ctx, t, T_ORDER, 540, 900, 3, 90)
    notif(ctx, 540, 640, 860, pop(t, T_ORDER - 0.1), "NEW ORDER!", "1 YOUTUBE SHORT", (0.12, 0.70, 0.38))
    hook(ctx, t, "PEHLA CLIENT", "MIL GAYA!", T_ORDER - 0.15)


def chat(ctx, t, q):
    if q <= 0:
        return
    ctx.save()
    ctx.translate(0, -900 * (1 - q))
    sh.soft(ctx, 540, 560, 560, 380, (0, 0, 0.05), 0.6)
    sh.box(ctx, 90, 250, 900, 600, 40, (0.97, 0.97, 1.0), edge=4)
    sh.orb(ctx, 166, 322, 42, 42, (0.95, 0.55, 0.15), edge=2)
    text(ctx, "G", 166, 322, 50, WHITE)
    text(ctx, "GOVIND BHAI", 230, 324, 58, INK, align="l")
    sh.line(ctx, [(106, 386), (540, 386), (974, 386)], 3, (0.80, 0.80, 0.88))
    if t >= T_SAM - 0.3:
        bubble(ctx, 130, 420, 620, 110, (0.80, 0.82, 0.90), pop(t, T_SAM - 0.3, 0.25), "SETH + SAMOSE", 64, INK)
    if t >= T_SAM + 0.25:
        bubble(ctx, 130, 552, 560, 110, (0.80, 0.82, 0.90), pop(t, T_SAM + 0.25, 0.25), "30 SECOND SHORT", 58, INK)
    if t >= T_SHURU - 0.1:
        bubble(ctx, 560, 690, 380, 110, (0.14, 0.62, 0.36), pop(t, T_SHURU - 0.1, 0.25), "DONE BHAI!", 62, WHITE)
    ctx.restore()


def s_story(ctx, t):
    hg.place(ctx, "room")
    ctx.save()
    zoom(ctx, 1.0 + 0.05 * ease(clamp((t - T_SHURU) / 0.5)), 540, 1100)
    guy(ctx, 540, 1060, 1.0, t, HOOD, "down", "point" if t >= T_SHURU else "show", "happy", R.loud(t), (0, -0.9), tilt=0.03, legs=True)
    hg.desk(ctx)
    ctx.restore()
    chat(ctx, t, ease_out_back(clamp((t - R.start[1] - 0.05) / 0.4)))


def s_make(ctx, t):
    burst(ctx, (0.30, 0.14, 0.60), (0.44, 0.22, 0.78), t)
    q0 = pop(t, R.start[2] + 0.1, 0.4)
    phone(ctx, 0, 300, 700 + 900 * (1 - q0), 300, t - R.start[2], -0.07)        # the seth: a new character
    q1 = pop(t, T_MUS)
    if q1:
        record(ctx, 820, 520, 150 * q1, t)
    q2 = pop(t, T_TOON - 0.1, 0.4)
    if q2:
        phone(ctx, 1, 760, 980 + 900 * (1 - q2), 300, t - T_TOON, 0.07, glow=True)
    guy(ctx, 330, 1500, 0.62, t, HOOD, "show", "point", "happy", R.loud(t), (0.5, -0.8), tilt=0.05, legs=True)
    for s, x, y, at in (("NAYE KIRDAAR", 300, 1110, T_KIR), ("NAYA MUSIC", 820, 270, T_MUS)):
        q = pop(t, at)
        if q:
            bubble(ctx, x - 230, y - 50, 460, 100, WHITE, q, s, 58, (0.36, 0.14, 0.60))


def gift(ctx, x, y, s, open_):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 140, 220, 40, (0, 0, 0.1), 0.6)
    sh.box(ctx, -170, -40, 340, 200, 16, (0.92, 0.24, 0.32), [(-80, 20, 70, 60, WHITE, 0.3)], edge=4)
    sh.box(ctx, -24, -40, 48, 200, 4, GOLD, edge=2)
    ctx.save()
    ctx.translate(-190, -40)
    ctx.rotate(-1.1 * open_)
    ctx.translate(190, 40)
    ctx.translate(0, -130 * open_)
    sh.box(ctx, -190, -100, 380, 66, 14, (0.98, 0.32, 0.40), edge=4)
    sh.box(ctx, -24, -100, 48, 66, 4, GOLD, edge=2)
    for d in (-1, 1):
        sh.orb(ctx, d * 46, -118, 52, 30, GOLD, d * 0.5, edge=3)
    ctx.restore()
    ctx.restore()


def s_free(ctx, t):
    burst(ctx, (0.80, 0.42, 0.10), (0.96, 0.60, 0.18), t)
    op = ease(clamp((t - T_FREE + 0.1) / 0.35))
    if op > 0.3:
        phone(ctx, 2, 540, 640 - 60 * op, 300 * op, t - T_FREE, 0.0, glow=True)
    gift(ctx, 540, 1000, 1.25, op)
    q = pop(t, T_FREE)
    if q and t < T_BHAR:
        ctx.save()
        ctx.translate(540, 1100)
        ctx.rotate(-0.12)
        ctx.scale(q, q)
        text(ctx, "FREE!", 0, 0, 150, WHITE, INK, 22)
        ctx.restore()
    q = pop(t, T_BHAR)
    if q:
        ctx.save()                                             # two hands meeting: trust
        ctx.translate(540, 1080)
        ctx.scale(q, q)
        sh.soft(ctx, 0, 0, 300, 120, (1, 0.95, 0.6), 0.7)
        for d, c in ((-1, hg.SKIN), (1, (0.78, 0.55, 0.40))):
            sh.tube(ctx, [(d * 330, 40), (d * 150, 20), (d * 40, 0)], 70, hg.HOODIE[HOOD] if d < 0 else (0.85, 0.55, 0.20))
            sh.orb(ctx, d * 26, -4, 58, 40, c, edge=3)
        ctx.restore()
        text(ctx, "BHAROSA", 540, 1230, 110 * q, GOLD, INK, 18)


def s_liked(ctx, t):
    burst(ctx, (0.86, 0.24, 0.50), (0.96, 0.40, 0.56), t)
    yay = t >= T_PAS - 0.1
    phone(ctx, 3, 540, 700 + 900 * (1 - pop(t, R.start[4], 0.4)), 380, t - R.start[4], 0.02 * math.sin(t * 3))
    if yay:
        for k in range(14):
            u = ((t - T_PAS) * 0.8 + k / 14) % 1
            heart(ctx, 100 + (k * 263) % 880, 1500 - 1100 * u, 0.5 + 0.5 * (k % 3) / 2, math.sin(math.pi * u))
        q = max(pop(t, T_PAS), 0.01)
        ctx.save()
        ctx.translate(540, 1250)
        ctx.scale(q, q)
        sh.box(ctx, -330, -80, 660, 160, 50, WHITE, edge=4)
        text(ctx, "CLIENT KHUSH!", 0, 0, 92, (0.70, 0.10, 0.34))
        ctx.restore()
    guy(ctx, 900, 1500, 0.55, t, HOOD, "wave" if yay else "down", "show", "happy", R.loud(t), (-0.7, -0.6), swing=1.0 if yay else 0, legs=True)


def s_dm(ctx, t):
    burst(ctx, (0.08, 0.40, 0.56), (0.12, 0.56, 0.70), t)
    guy(ctx, 540, 1080, 1.08, t, HOOD, "down" if t >= T_ABHI else "show", "point" if t >= T_ABHI else "show", "happy", R.loud(t), (0, -0.8), tilt=0.04, legs=True)
    if t < T_ABHI:
        q = pop(t, R.start[5] + 0.05)
        coin(ctx, 540, 560 - 600 * (1 - q), 210, t)
        text(ctx, "30 SEC SHORT", 540, 260, 100, WHITE, INK, 16)
        return
    m = ease_out_back(clamp((t - T_ABHI) / 0.4))
    ctx.save()
    ctx.translate(-1000 * (1 - m), 0)
    sh.soft(ctx, 510, 570, 560, 400, (0, 0, 0.05), 0.6)
    sh.box(ctx, 90, 260, 860, 560, 40, (0.97, 0.97, 1.0), edge=4)
    sh.orb(ctx, 166, 332, 42, 42, (0.14, 0.70, 0.40), edge=2)
    text(ctx, "</>", 166, 332, 36, WHITE)
    text(ctx, "AI HACK GUY", 230, 334, 58, INK, align="l")
    rrect(ctx, 690, 292, 226, 84, 42)
    ctx.set_source_rgb(0.12, 0.70, 0.38)
    ctx.fill()
    rupee(ctx, "₹100", 803, 334, 60, WHITE, None)
    sh.line(ctx, [(106, 396), (510, 396), (934, 396)], 3, (0.80, 0.80, 0.88))
    sent = T_DM + 0.02
    if t >= sent:
        bubble(ctx, 630, 430, 280, 110, (0.14, 0.62, 0.36), pop(t, sent, 0.25), "REEL", 72, WHITE)
    if t >= sent + 0.4:
        bubble(ctx, 130, 565, 600, 110, (0.80, 0.82, 0.90), pop(t, sent + 0.4, 0.25), "KAHANI BHEJO BOSS!", 58, INK)
    rrect(ctx, 122, 710, 690, 82, 41)
    ctx.set_source_rgb(0.86, 0.86, 0.93)
    ctx.fill()
    n = int(clamp((t - T_TYPE + 0.05) / 0.35) * 4)
    if n and t < sent:
        text(ctx, "REEL"[:n], 160, 751, 60, INK, align="l")
    elif t < T_TYPE:
        text(ctx, "MESSAGE...", 160, 751, 46, (0.55, 0.55, 0.66), align="l")
    sh.orb(ctx, 874, 751, 44, 44, (0.14, 0.62, 0.36), edge=0)
    sh.form(ctx, [(858, 730), (898, 751), (858, 772), (866, 751)], WHITE, edge=0, k=0.01)
    ctx.restore()


R.scenes = [s_order, s_story, s_make, s_free, s_liked, s_dm]
R.sfx = [("pop", 0.05), ("cash", T_ORDER), ("whoosh", T_GOV), ("pop", T_SAM - 0.3), ("pop", T_SAM + 0.25), ("ding", T_SHURU), ("pop", T_KIR), ("pop", T_MUS),
         ("ding", T_TOON), ("thud", T_FREE), ("pop", T_BHAR), ("ding", T_PAS), ("cash", R.start[5] + 0.1), ("ding", T_DM), ("pop", T_DM + 0.42)]

if __name__ == "__main__":
    R.main([0.0, T_ORDER + 0.3, T_SAM + 0.5, T_SHURU + 0.3, T_KIR + 0.2, T_TOON + 0.5, T_FREE + 0.3, T_BHAR + 0.4, T_DEKHA, T_PAS + 0.5,
            R.start[5] + 0.5, T_DM + 0.8], None, 62)
