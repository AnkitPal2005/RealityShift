"""AI Hack Guy Ad Series Ep 1 (~30s, 6 scenes) - "100 Rupaye Ka Cartoon Ad: Chai Ki Tapri".

Series format: makes a funny, high-energy cartoon ad for a local business (Ep 1 = Chai Tapri),
then pitches the same 100-rupee custom cartoon ad to business owners + asks commenters for Ep 2.

Usage:  python reels/ad_series_01_chai.py [--preview]
"""
import math
import os
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, ease_out_back, guy, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, coin, confetti, rupee  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("अगर", "AGAR"), ("आपके", "AAPKE"), ("मोहल्ले", "MOHALLE"), ("की", "KI"), ("चाय", "CHAI"), ("की", "KI"), ("टपरी", "TAPRI"), ("का,", "KA,"), ("सौ", "SAU"), ("रुपये", "RUPAYE"), ("में", "MEIN"), ("कार्टून", "CARTOON"), ("एड", "AD"), ("बनता", "BANTA"), ("तो", "TO"), ("ऐसा", "AISA"), ("दिखता।", "DIKHTA.")],
    [("सुबह", "SUBAH"), ("की", "KI"), ("पहली", "PEHLI"), ("चुस्की", "CHUSKI"), ("में,", "MEIN,"), ("बॉस", "BOSS"), ("की", "KI"), ("डांट", "DAANT"), ("भी", "BHI"), ("मीठी", "MEETHI"), ("लगती", "LAGTI"), ("है।", "HAI.")],
    [("अदरक", "ADRAK"), ("और", "AUR"), ("इलायची", "ILAAYCHI"), ("की", "KI"), ("खुशबू,", "KHUSHBOO,"), ("दूर", "DOOR"), ("से", "SE"), ("ही", "HI"), ("कदम", "KADAM"), ("खींच", "KHEENCH"), ("लाती", "LAATI"), ("है।", "HAI.")],
    [("इतनी", "ITNI"), ("भीड़", "BHEED"), ("लगती", "LAGTI"), ("है,", "HAI,"), ("कि", "KI"), ("बगल", "BAGAL"), ("वाले", "WALE"), ("कैफे", "CAFE"), ("वाले", "WALE"), ("भी", "BHI"), ("चुपचाप", "CHUPCHAAP"), ("यहीं", "YAHIN"), ("आते", "AATE"), ("हैं।", "HAIN.")],
    [("अब", "AB"), ("आपकी", "AAPKI"), ("दुकान", "DUKAAN"), ("जिम", "GYM"), ("या", "YA"), ("सैलून", "SALON"), ("का", "KA"), ("भी", "BHI"), ("ऐसा", "AISA"), ("ही", "HI"), ("कार्टून", "CARTOON"), ("एड,", "AD,"), ("सिर्फ", "SIRF"), ("सौ", "SAU"), ("रुपये", "RUPAYE"), ("में", "MEIN"), ("बन", "BAN"), ("सकता", "SAKTA"), ("है।", "HAI.")],
    [("अगला", "AGLA"), ("एड", "AD"), ("किस", "KIS"), ("बिज़नेस", "BUSINESS"), ("पर", "PAR"), ("बनाऊं", "BANAUN"), ("कमेंट", "COMMENT"), ("में", "MEIN"), ("लिखो,", "LIKHO,"), ("और", "AUR"), ("अपने", "APNE"), ("एड", "AD"), ("के", "KE"), ("लिए", "LIE"), ("रील", "REEL"), ("डी एम", "DM"), ("करो।", "KARO.")],
]
R = Reel("ad_series_01_chai", LINES, {"CHAI", "TAPRI", "SAU", "CARTOON", "AD", "CHUSKI", "BOSS", "MEETHI",
                                     "ADRAK", "ILAAYCHI", "KHUSHBOO", "BHEED", "CAFE", "DUKAAN", "GYM", "SALON",
                                     "BUSINESS", "COMMENT", "REEL", "DM"})
cue = R.cue
T_SAU1 = cue(0, "SAU")
T_CHUSKI, T_MEETHI = cue(1, "CHUSKI"), cue(1, "MEETHI")
T_ADRAK, T_KHEENCH = cue(2, "ADRAK"), cue(2, "KHEENCH")
T_BHEED, T_CAFE = cue(3, "BHEED"), cue(3, "CAFE")
T_DUK, T_SAU2 = cue(4, "DUKAAN"), cue(4, "SAU")
T_TYPE, T_DM = cue(5, "REEL"), cue(5, "DM")
HOOD = "orange"


def tapri_bg(ctx, t):
    """Warm morning street + glowing chai tapri awning + steaming kettle."""
    sh.box(ctx, 0, 0, W, H, 0, (0.14, 0.08, 0.22), [(540, 620, 600, 420, (0.96, 0.56, 0.20), 0.35)], edge=0)
    sh.orb(ctx, 840, 360, 110, 110, (1.0, 0.86, 0.42), edge=0)
    sh.box(ctx, 0, 1280, W, 640, 0, (0.20, 0.14, 0.12), edge=0)
    # Tapri stall
    sh.box(ctx, 140, 760, 800, 560, 20, (0.36, 0.20, 0.12), edge=4)
    for k in range(6):
        c = (0.96, 0.50, 0.12) if k % 2 == 0 else (0.98, 0.94, 0.84)
        sh.box(ctx, 120 + k * 140, 720, 140, 76, 12, c, edge=2)
    # Neon sign
    sh.box(ctx, 270, 590, 540, 100, 24, (0.10, 0.06, 0.16), edge=3)
    text(ctx, "GARAM CHAI  RS. 10", 540, 640, 48, GOLD, INK, 6)
    # Counter + kettle + steam
    sh.box(ctx, 120, 1080, 840, 240, 18, (0.48, 0.28, 0.16), edge=4)
    sh.orb(ctx, 320, 1020, 68, 56, (0.76, 0.78, 0.84), edge=3)
    sh.tube(ctx, [(376, 1010), (420, 976), (434, 968)], 18, (0.76, 0.78, 0.84))
    for k in range(3):
        u = (t * 0.9 + k * 0.33) % 1.0
        sh.soft(ctx, 434 + 14 * math.sin(u * 6), 950 - 150 * u, 28 + 20 * u, 22 + 16 * u, WHITE, 0.55 * (1 - u))
    for kx in (620, 710, 800):
        sh.form(ctx, [(kx - 28, 1020), (kx + 28, 1020), (kx + 20, 1080), (kx - 20, 1080)], (0.74, 0.42, 0.24), edge=2, k=0.02)


def kulhad(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    sh.form(ctx, [(-42, -48), (42, -48), (30, 48), (-30, 48)], (0.76, 0.42, 0.22), edge=3, k=0.02)
    sh.orb(ctx, 0, -48, 42, 12, (0.58, 0.34, 0.18), edge=2)
    ctx.restore()


def s_intro(ctx, t):
    """Scene 1: Boring board flips into glowing animated Chai Tapri."""
    tapri_bg(ctx, t)
    ctx.save()
    zoom(ctx, 1.0 + 0.05 * ease(clamp(t / 2.5)), 540, 980)
    guy(ctx, 540, 1010, 0.72, t, HOOD, "wave", "show", "happy", R.loud(t), (0, -0.3), tilt=0.03, legs=False, swing=0.7)
    ctx.restore()
    hook(ctx, t, "100 RUPAYE KA AD!", "EP 1: CHAI KI TAPRI", T_SAU1 + 0.6)


def s_sip(ctx, t):
    """Scene 2: Sleepy guy sips chai -> instantly energized & happy."""
    burst(ctx, (0.54, 0.24, 0.06), (0.86, 0.48, 0.12), t)
    happy = t >= T_MEETHI - 0.15
    guy(ctx, 540, 1080, 1.0, t, "blue", "wave" if happy else "cup", "show" if happy else "down",
        "wow" if happy else "sus", R.loud(t), (0, -0.4), tilt=0.04 * math.sin(t * 7) if happy else -0.05, legs=True, swing=0.9 if happy else 0)
    kulhad(ctx, 360 if not happy else 300, 920 if not happy else 840, 1.25)
    if happy:
        confetti(ctx, t, T_MEETHI - 0.15, 540, 560, 2.5, 60)
        q = pop(t, T_MEETHI - 0.15)
        if q:
            bubble(ctx, 250, 320, 580, 106, (0.12, 0.70, 0.38), q, "FULL ENERGY!", 58, WHITE)


def s_aroma(ctx, t):
    """Scene 3: Ginger & cardamom aroma swirls pulling viewer in."""
    tapri_bg(ctx, t)
    for k in range(5):
        u = (t * 0.7 + k * 0.2) % 1.0
        sh.soft(ctx, 420 + 180 * math.sin(u * 5 + k), 960 - 600 * u, 90, 45, (0.98, 0.88, 0.56), 0.5 * (1 - u))
    guy(ctx, 540, 1080, 0.96, t, "green", "show", "point", "wow", R.loud(t), (-0.3, -0.5), tilt=0.04, legs=True)
    for s, x, y, at in (("ADRAK + ILAAYCHI", 290, 340, T_ADRAK), ("KHUSHBOO MAGIC", 740, 480, T_KHEENCH)):
        q = pop(t, at - 0.1)
        if q:
            bubble(ctx, x - 240, y - 48, 480, 96, (0.10, 0.08, 0.22), q, s, 46, GOLD)


def s_cafe(ctx, t):
    """Scene 4: Even the fancy cafe guy sneaks over for ₹10 chai."""
    tapri_bg(ctx, t)
    guy(ctx, 320, 1100, 0.84, t, HOOD, "wave", "show", "happy", R.loud(t), (0.6, -0.3), legs=True, swing=0.6)
    guy(ctx, 760, 1120, 0.84, t, "violet", "cup", "down", "happy", 0.0, (-0.7, -0.2), tilt=-0.04, legs=True)
    kulhad(ctx, 590, 970, 1.1)
    q = pop(t, T_CAFE - 0.1)
    if q:
        bubble(ctx, 470, 350, 520, 104, (0.10, 0.08, 0.22), q, "CAFE SE BHI BEST!", 50, GOLD)


def s_pitch(ctx, t):
    """Scene 5: Offer the same ₹100 cartoon ad for Shop, Gym, Salon."""
    burst(ctx, (0.06, 0.44, 0.28), (0.14, 0.64, 0.38), t)
    guy(ctx, 540, 1140, 0.96, t, HOOD, "wave", "show", "happy", R.loud(t), (0, -0.7), tilt=0.03, legs=True, swing=0.9)
    q = pop(t, T_SAU2 - 0.1, 0.4)
    if q:
        coin(ctx, 540, 540 - 420 * (1 - q), 210, t)
    for k, (nm, at) in enumerate((("DUKAAN", T_DUK), ("GYM", T_DUK + 0.35), ("SALON", T_DUK + 0.7))):
        qb = pop(t, at - 0.05)
        if qb:
            bubble(ctx, 110 + k * 290, 260, 250, 94, (0.10, 0.08, 0.22), qb, nm, 48, CYAN)
    confetti(ctx, t, T_SAU2, 540, 560, 2.5, 70)


def s_dm(ctx, t):
    """Scene 6: Comment prompt for Ep 2 + REEL DM box + loop."""
    burst(ctx, (0.08, 0.40, 0.56), (0.12, 0.56, 0.70), t)
    guy(ctx, 540, 1080, 1.05, t, HOOD, "down", "point", "happy", R.loud(t), (0, -0.8), tilt=0.04, legs=True)
    m = ease_out_back(clamp((t - R.start[5]) / 0.38))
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
    if t >= sent + 0.35:
        bubble(ctx, 130, 565, 620, 110, (0.80, 0.82, 0.90), pop(t, sent + 0.35, 0.25), "EP 2 COMMENT KARO!", 54, INK)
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
    if t >= R.dur - 0.45:
        a = clamp((t - (R.dur - 0.45)) / 0.45)
        ctx.push_group()
        s_intro(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


R.scenes = [s_intro, s_sip, s_aroma, s_cafe, s_pitch, s_dm]
R.sfx = [("pop", 0.05), ("cash", T_SAU1), ("whoosh", R.start[1]), ("ding", T_MEETHI),
         ("pop", T_ADRAK), ("pop", T_KHEENCH), ("ding", T_CAFE),
         ("pop", T_DUK), ("cash", T_SAU2), ("ding", T_DM), ("pop", T_DM + 0.35)]

if __name__ == "__main__":
    R.main([0.0, T_SAU1 + 0.4, R.start[1] + 0.3, T_MEETHI + 0.3, T_ADRAK + 0.4, T_CAFE + 0.3,
            T_DUK + 0.8, T_SAU2 + 0.3, T_DM + 0.7, R.dur - 0.2], None, 66)
