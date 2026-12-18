"""AI Hack Guy reel 04 (~38s, 8 scenes) - Expose fake 10K course influencers + real proof + ₹100 zero-risk offer.

Usage:  python reels/reel_code_04.py [--preview]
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
from reel_dukaan_02 import burst, coin, confetti, record, rupee  # noqa: E402
from client_govind_03 import hook, phone, pop  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("बड़े", "BADE"), ("क्रिएटर", "CREATOR"), ("दस", "DAS"), ("हजार", "HAZAAR"), ("का", "KA"), ("कोर्स", "COURSE"), ("बेचकर,", "BECHKAR,"), ("बस", "BAS"), ("वही", "WAHI"), ("पुराने", "PURANE"), ("ए आई", "AI"), ("टूल", "TOOL"), ("दिखाते", "DIKHATE"), ("हैं।", "HAIN.")],
    [("कोर्स", "COURSE"), ("लेने", "LENE"), ("के", "KE"), ("बाद", "BAAD"), ("भी", "BHI"), ("आपके", "AAPKE"), ("वीडियो", "VIDEO"), ("में,", "MEIN,"), ("वही", "WAHI"), ("नकली", "NAKLI"), ("ए आई", "AI"), ("वाली", "WALI"), ("शक्ल", "SHAKAL"), ("आती", "AATI"), ("है।", "HAI.")],
    [("पर", "PAR"), ("खुद", "KHUD"), ("वो", "WO"), ("पीछे", "PEECHHE"), ("से,", "SE,"), ("कस्टम", "CUSTOM"), ("कार्टून", "CARTOON"), ("और", "AUR"), ("असली", "ASLI"), ("कोड", "CODE"), ("वाली", "WALI"), ("रील", "REEL"), ("बनवाते", "BANWATE"), ("हैं।", "HAIN.")],
    [("इसीलिए", "ISILIYE"), ("उनकी", "UNKI"), ("रील", "REEL"), ("पर", "PAR"), ("लाखों", "LAAKHON"), ("व्यूज", "VIEWS"), ("आते", "AATE"), ("हैं,", "HAIN,"), ("और", "AUR"), ("लोग", "LOG"), ("रुककर", "RUKKAR"), ("पूरा", "POORA"), ("वीडियो", "VIDEO"), ("देखते", "DEKHTE"), ("हैं।", "HAIN.")],
    [("कल", "KAL"), ("ही", "HI"), ("गोविंद", "GOVIND"), ("भाई", "BHAI"), ("ने", "NE"), ("अपनी", "APNI"), ("कहानी", "KAHANI"), ("भेजी,", "BHEJI,"), ("तो", "TO"), ("मैंने", "MAINE"), ("उनकी", "UNKI"), ("भी", "BHI"), ("कार्टून", "CARTOON"), ("रील", "REEL"), ("बना", "BANA"), ("दी।", "DI.")],
    [("अब", "AB"), ("वही", "WAHI"), ("कस्टम", "CUSTOM"), ("कार्टून", "CARTOON"), ("रील,", "REEL,"), ("आप", "AAP"), ("सिर्फ", "SIRF"), ("सौ", "SAU"), ("रुपये", "RUPAYE"), ("में", "MEIN"), ("अपने", "APNE"), ("पेज", "PAGE"), ("के", "KE"), ("लिए", "LIE"), ("ले", "LE"), ("सकते", "SAKTE"), ("हो।", "HO.")],
    [("पहले", "PEHLE"), ("पूरी", "POORI"), ("रील", "REEL"), ("देखो", "DEKHO"), ("और", "AUR"), ("पसंद", "PASAND"), ("आए", "AAYE"), ("तो", "TO"), ("पैसे", "PAISE"), ("देना,", "DENA,"), ("वरना", "WARNA"), ("एक", "EK"), ("रुपया", "RUPAYA"), ("भी", "BHI"), ("नहीं।", "NAHI.")],
    [("अभी", "ABHI"), ("रील", "REEL"), ("लिखकर", "LIKHKAR"), ("डी एम", "DM"), ("करो,", "KARO,"), ("वरना", "WARNA"), ("वही", "WAHI"), ("कोर्स", "COURSE"), ("वाले", "WALE"), ("फिर", "PHIR"), ("लूट", "LOOT"), ("लेंगे।", "LENGE.")],
]
R = Reel("reel_code_04", LINES, {"CREATOR", "HAZAAR", "COURSE", "AI", "NAKLI", "SHAKAL", "CUSTOM", "CARTOON", "CODE", "LAAKHON", "VIEWS",
                                 "GOVIND", "SAU", "RUPAYE", "PEHLE", "PASAND", "EK", "DM", "LOOT"})
cue = R.cue
T_TOOL = cue(0, "AI")
T_NAKLI, T_SHAKAL = cue(1, "NAKLI"), cue(1, "SHAKAL")
T_CUST, T_CODE = cue(2, "CUSTOM"), cue(2, "CODE")
T_LAKH, T_POORA = cue(3, "LAAKHON"), cue(3, "POORA")
T_GOV, T_BANA = cue(4, "GOVIND"), cue(4, "BANA")
T_SAU = cue(5, "SAU")
T_PAS, T_ZERO = cue(6, "PASAND"), cue(6, "EK")
T_TYPE, T_DM = cue(7, "REEL"), cue(7, "DM")
HOOD = "red"


def s_expose(ctx, t):
    """Scene 1: 10,000 fake course guru exposed with red X."""
    burst(ctx, (0.36, 0.06, 0.12), (0.58, 0.12, 0.20), t)
    ctx.save()
    zoom(ctx, 1.0 + 0.05 * ease(clamp(t / 2.2)), 540, 960)
    guy(ctx, 540, 1100, 0.96, t, "violet", "show", "point", "sus", R.loud(t), (0, -0.4), tilt=-0.03, legs=True)
    ctx.restore()
    q = pop(t, 0.05)
    if q:
        ctx.save()
        ctx.translate(540, 560)
        ctx.rotate(-0.04)
        ctx.scale(q, q)
        sh.box(ctx, -320, -110, 640, 220, 32, (0.98, 0.96, 0.92), edge=4)
        rupee(ctx, "₹10,000", 0, -28, 108, (0.86, 0.12, 0.18), None)
        text(ctx, "FAKE AI COURSE", 0, 58, 52, INK)
        if t >= T_TOOL - 0.1:
            u = ease_out_back(clamp((t - T_TOOL + 0.1) / 0.25))
            sh.line(ctx, [(-290 * u, -95 * u), (0, 0), (290 * u, 95 * u)], 24, (0.92, 0.14, 0.18))
            sh.line(ctx, [(290 * u, -95 * u), (0, 0), (-290 * u, 95 * u)], 24, (0.92, 0.14, 0.18))
        ctx.restore()
    hook(ctx, t, "10,000 KA COURSE?", "MAT LO! EXPOSED", T_TOOL + 0.8)


def s_slop(ctx, t):
    """Scene 2: generic AI slop cards failing (0 VIEWS, GLITCH FACE)."""
    burst(ctx, (0.14, 0.06, 0.18), (0.28, 0.10, 0.30), t)
    guy(ctx, 540, 1140, 0.92, t, HOOD, "cup", "down", "sus", R.loud(t), (-0.4, 0.3), tilt=-0.04, legs=True)
    for k, (label, col, at) in enumerate((("SAME PROMPT", (0.92, 0.22, 0.26), R.start[1] + 0.1),
                                          ("GLITCH FACE", (0.92, 0.44, 0.14), T_NAKLI - 0.1),
                                          ("0 VIEWS", (0.40, 0.40, 0.50), T_SHAKAL - 0.1))):
        q = pop(t, at)
        if q:
            ctx.save()
            ctx.translate(270 + k * 270, 420 + (k % 2) * 180)
            ctx.rotate((-1 if k % 2 else 1) * 0.08)
            ctx.scale(q, q)
            sh.box(ctx, -180, -64, 360, 128, 26, col, edge=3)
            text(ctx, label, 0, 0, 44, WHITE, INK, 6)
            ctx.restore()


def s_secret(ctx, t):
    """Scene 3: Laser scan reveals wireframe -> Python code + shaded cartoon in room."""
    u = clamp((t - R.start[2]) / 1.5)
    scan_y = 260 + 1320 * ease(u)
    hg.place(ctx, "room")
    ctx.save()
    ctx.rectangle(0, 0, W, scan_y)
    ctx.clip()
    guy(ctx, 540, 1040, 1.0, t, HOOD, "down", "point", "happy", R.loud(t), (0, -0.4), tilt=0.03, legs=True)
    ctx.restore()
    if u < 1.0:
        ctx.save()
        ctx.rectangle(0, scan_y, W, H - scan_y)
        ctx.clip()
        sh.box(ctx, 0, 0, W, H, 0, (0.03, 0.06, 0.14), edge=0)
        hg.WIRE[0] = True
        guy(ctx, 540, 1040, 1.0, t, HOOD, "down", "point", "happy", R.loud(t), (0, -0.4), tilt=0.03, legs=True)
        hg.WIRE[0] = False
        ctx.restore()
        sh.soft(ctx, 540, scan_y, 560, 36, CYAN, 0.85)
        sh.line(ctx, [(40, scan_y), (540, scan_y), (1040, scan_y)], 5, WHITE)
    q = pop(t, T_CODE - 0.1, 0.35)
    if q:
        ctx.save()
        ctx.translate(540, 370 - 200 * (1 - q))
        ctx.scale(q, q)
        sh.box(ctx, -370, -105, 740, 210, 28, (0.08, 0.10, 0.18), edge=3)
        text(ctx, "def custom_reel(ctx, t):", -330, -48, 42, CYAN, align="l")
        text(ctx, "    guy(ctx, pose='happy')", -330, 10, 42, GOLD, align="l")
        text(ctx, "    return NO_AI_SLOP", -330, 68, 38, (0.45, 0.95, 0.60), align="l")
        ctx.restore()


def s_viral(ctx, t):
    """Scene 4: 100K+ views + retention + original music."""
    burst(ctx, (0.10, 0.16, 0.42), (0.18, 0.30, 0.66), t)
    q1 = pop(t, R.start[3] + 0.05)
    if q1:
        record(ctx, 820, 520, 140 * q1, t)
    guy(ctx, 410, 1080, 0.96, t, HOOD, "wave" if t >= T_POORA else "show", "point", "wow" if t >= T_LAKH else "happy",
        R.loud(t), (0.4, -0.5), tilt=0.04, legs=True, swing=0.7)
    q2 = pop(t, T_LAKH - 0.1)
    if q2:
        ctx.save()
        ctx.translate(360, 420)
        ctx.scale(q2, q2)
        sh.box(ctx, -260, -82, 520, 164, 34, (0.12, 0.72, 0.40), edge=4)
        text(ctx, "100K+ VIEWS", 0, 0, 72, WHITE, INK, 10)
        ctx.restore()
    q3 = pop(t, T_POORA - 0.1)
    if q3:
        bubble(ctx, 420, 760, 540, 100, (0.10, 0.08, 0.22), q3, "FULL RETENTION!", 52, GOLD)


def s_proof(ctx, t):
    """Scene 5: Real delivered proof — Govind bhai's seth_samose Short."""
    burst(ctx, (0.28, 0.14, 0.56), (0.44, 0.22, 0.76), t)
    q = pop(t, R.start[4] + 0.05, 0.4)
    phone(ctx, 4, 540, 680 + 900 * (1 - q), 360, t - R.start[4], 0.02 * math.sin(t * 3), glow=True)
    guy(ctx, 890, 1480, 0.56, t, HOOD, "wave", "show", "happy", R.loud(t), (-0.7, -0.6), swing=0.8, legs=True)
    q2 = pop(t, T_GOV)
    if q2:
        bubble(ctx, 130, 260, 560, 104, WHITE, q2, "REAL CLIENT SHORT", 50, (0.30, 0.12, 0.56))


def s_lalach(ctx, t):
    """Scene 6: ₹100 coin offer + confetti."""
    burst(ctx, (0.06, 0.44, 0.28), (0.14, 0.64, 0.38), t)
    q = pop(t, T_SAU - 0.1, 0.4)
    guy(ctx, 540, 1140, 0.98, t, HOOD, "wave", "show", "happy", R.loud(t), (0, -0.7), tilt=0.03 * math.sin(t * 6), legs=True, swing=0.9)
    if q:
        coin(ctx, 540, 540 - 440 * (1 - q), 220, t)
    text(ctx, "WOHI QUALITY", 540, 260, 88, WHITE, INK, 14)
    confetti(ctx, t, T_SAU, 540, 560, 3, 80)


def s_zerorisk(ctx, t):
    """Scene 7: Zero-risk guarantee (pay only if you like it, else ₹0)."""
    burst(ctx, (0.28, 0.12, 0.56), (0.44, 0.20, 0.76), t)
    guy(ctx, 540, 1120, 0.96, t, HOOD, "show", "point", "happy", R.loud(t), (0, -0.6), tilt=0.03, legs=True)
    q1 = pop(t, R.start[6] + 0.05)
    if q1:
        bubble(ctx, 170, 310, 740, 110, (0.12, 0.70, 0.38), q1, "PASAND AAYE TO PAISE!", 56, WHITE)
    q2 = pop(t, T_ZERO - 0.05)
    if q2:
        ctx.save()
        ctx.translate(540, 580)
        ctx.scale(q2, q2)
        sh.box(ctx, -280, -90, 560, 180, 38, WHITE, edge=4)
        rupee(ctx, "WARNA ₹0", 0, 0, 86, (0.86, 0.12, 0.18), None)
        ctx.restore()


def s_dm(ctx, t):
    """Scene 8: DM box typing REEL -> KAHANI BHEJO BOSS!, then loop cross-fade."""
    burst(ctx, (0.08, 0.40, 0.56), (0.12, 0.56, 0.70), t)
    guy(ctx, 540, 1080, 1.05, t, HOOD, "down", "point", "happy", R.loud(t), (0, -0.8), tilt=0.04, legs=True)
    m = ease_out_back(clamp((t - R.start[7]) / 0.38))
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
        bubble(ctx, 130, 565, 600, 110, (0.80, 0.82, 0.90), pop(t, sent + 0.35, 0.25), "KAHANI BHEJO BOSS!", 58, INK)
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
        s_expose(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


R.scenes = [s_expose, s_slop, s_secret, s_viral, s_proof, s_lalach, s_zerorisk, s_dm]
R.sfx = [("pop", 0.05), ("thud", T_TOOL), ("pop", T_NAKLI), ("whoosh", R.start[2]), ("ding", T_CODE),
         ("cash", T_LAKH), ("whoosh", R.start[4]), ("ding", T_GOV), ("cash", T_SAU),
         ("pop", R.start[6] + 0.05), ("ding", T_ZERO), ("ding", T_DM), ("pop", T_DM + 0.35)]

if __name__ == "__main__":
    R.main([0.0, T_TOOL + 0.3, T_NAKLI + 0.3, R.start[2] + 0.5, T_CODE + 0.3, T_LAKH + 0.3,
            T_GOV + 0.4, T_SAU + 0.3, R.start[6] + 0.3, T_ZERO + 0.3, T_DM + 0.7, R.dur - 0.2], None, 65)
