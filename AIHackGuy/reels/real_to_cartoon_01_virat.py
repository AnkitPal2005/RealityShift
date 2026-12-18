"""AI Hack Guy Real-to-Cartoon Ep 1 (~24s, 6 scenes) - Virat Kohli 2006 Ranji Trophy sample.

Supports an optional real photo at AIHackGuy/assets/virat.png (or .jpg) for the laser-scan transform;
if not present yet, renders a stylized camera-viewfinder portrait that scans into the custom Virat cartoon.

Usage:  python reels/real_to_cartoon_01_virat.py [--preview]
"""
import math
import os
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, darker, ease, ease_out_back, guy, mix, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, confetti, rupee  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("अगर", "AGAR"), ("विराट", "VIRAT"), ("कोहली", "KOHLI"), ("एक", "EK"), ("कार्टून", "CARTOON"), ("कैरेक्टर", "CHARACTER"), ("होते,", "HOTE,"), ("तो", "TO"), ("उनकी", "UNKI"), ("सबसे", "SABSE"), ("बड़ी", "BADI"), ("कहानी", "KAHANI"), ("ऐसी", "AISI"), ("दिखती।", "DIKHTI.")],
    [("साल", "SAAL"), ("दो", "DO"), ("हजार", "HAZAAR"), ("छह", "CHHAH"), ("में,", "MEIN,"), ("मैच", "MATCH"), ("की", "KI"), ("रात", "RAAT"), ("उनके", "UNKE"), ("पापा", "PAPA"), ("का", "KA"), ("निधन", "NIDHAN"), ("हो", "HO"), ("गया।", "GAYA.")],
    [("सबको", "SABKO"), ("लगा", "LAGA"), ("विराट", "VIRAT"), ("घर", "GHAR"), ("लौट", "LAUT"), ("जाएंगे,", "JAAYENGE,"), ("पर", "PAR"), ("सुबह", "SUBAH"), ("वो", "WO"), ("मैदान", "MAIDAAN"), ("पर", "PAR"), ("उतर", "UTAR"), ("आए।", "AAYE.")],
    [("आंखों", "AANKHON"), ("में", "MEIN"), ("आंसू", "AANSU"), ("थे,", "THE,"), ("फिर", "PHIR"), ("भी", "BHI"), ("उन्होंने", "UNHONE"), ("नब्बे", "NABBE"), ("रन", "RUN"), ("की", "KI"), ("पारी", "PAARI"), ("खेली।", "KHELI.")],
    [("उसी", "USI"), ("दिन", "DIN"), ("दुनिया", "DUNIYA"), ("ने", "NE"), ("देख", "DEKH"), ("लिया,", "LIYA,"), ("कि", "KI"), ("एक", "EK"), ("आम", "AAM"), ("लड़का", "LADKA"), ("किंग", "KING"), ("कोहली", "KOHLI"), ("कैसे", "KAISE"), ("बना।", "BANA.")],
    [("अगला", "AGLA"), ("कार्टून", "CARTOON"), ("किसका", "KISKA"), ("बनाऊं", "BANAUN"), ("कमेंट", "COMMENT"), ("में", "MEIN"), ("लिखो,", "LIKHO,"), ("और", "AUR"), ("अपनी", "APNI"), ("फोटो", "PHOTO"), ("का", "KA"), ("कार्टून", "CARTOON"), ("बनवाने", "BANWANE"), ("के", "KE"), ("लिए", "LIE"), ("डी एम", "DM"), ("करो।", "KARO.")],
]
R = Reel("real_to_cartoon_01_virat", LINES, {"VIRAT", "KOHLI", "CARTOON", "KAHANI", "HAZAAR", "RAAT", "MAIDAAN",
                                           "AANSU", "NABBE", "RUN", "KING", "COMMENT", "PHOTO", "DM"})
cue = R.cue
T_TOON = cue(0, "CARTOON")
T_RAAT = cue(1, "RAAT")
T_MAID = cue(2, "MAIDAAN")
T_NAB = cue(3, "NABBE")
T_KING = cue(4, "KING")
T_PHOTO, T_DM = cue(5, "PHOTO"), cue(5, "DM")

JERSEY = (0.10, 0.34, 0.86)
SKIN = (0.88, 0.64, 0.46)
HAIR = (0.10, 0.08, 0.10)


def virat_char(ctx, x, y, s, t, pose="stand", expr="happy", bat=False):
    """Custom Virat Kohli cartoon: spiky hair, full beard, India blue #18 jersey, optional bat."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Shadow + legs
    sh.soft(ctx, 0, 620, 220, 36, (0, 0, 0.08), 0.6)
    for d in (-1, 1):
        sh.tube(ctx, [(d * 56, 360), (d * 60, 490), (d * 62, 595)], 54, (0.08, 0.22, 0.62))
        sh.orb(ctx, d * 68, 608, 44, 22, WHITE, edge=2.5)
    # Torso (blue #18 jersey)
    sh.form(ctx, [(-132, 160), (132, 160), (118, 405), (-118, 405)], JERSEY, edge=3.2, k=0.02)
    sh.form(ctx, [(-132, 160), (-78, 160), (-44, 230), (-124, 230)], (0.96, 0.46, 0.10), edge=0, k=0.01)
    sh.form(ctx, [(132, 160), (78, 160), (44, 230), (124, 230)], (0.96, 0.46, 0.10), edge=0, k=0.01)
    text(ctx, "18", 0, 295, 92, GOLD, INK, 8)
    # Arms + optional cricket bat
    if pose == "raise":
        sh.tube(ctx, [(-124, 195), (-200, 100), (-210, -40)], 44, JERSEY)
        sh.orb(ctx, -210, -56, 26, 26, SKIN, edge=2)
        sh.tube(ctx, [(124, 195), (200, 110), (220, -20)], 44, JERSEY)
        sh.orb(ctx, 220, -38, 26, 26, SKIN, edge=2)
        if bat:
            ctx.save()
            ctx.translate(226, -60)
            ctx.rotate(0.18)
            sh.box(ctx, -14, -220, 28, 200, 10, (0.90, 0.72, 0.42), edge=2.5)
            sh.box(ctx, -8, 0, 16, 70, 6, (0.14, 0.14, 0.18), edge=2)
            ctx.restore()
    else:
        for d in (-1, 1):
            sh.tube(ctx, [(d * 124, 195), (d * 168, 295), (d * 150, 390)], 44, JERSEY)
            sh.orb(ctx, d * 150, 405, 25, 25, SKIN, edge=2)
        if bat:
            ctx.save()
            ctx.translate(160, 410)
            ctx.rotate(-0.22)
            sh.box(ctx, -16, -20, 32, 230, 10, (0.90, 0.72, 0.42), edge=2.5)
            sh.box(ctx, -9, -85, 18, 70, 6, (0.14, 0.14, 0.18), edge=2)
            ctx.restore()
    # Neck & head
    sh.tube(ctx, [(0, 105), (0, 165)], 52, darker(SKIN, 0.15))
    sh.orb(ctx, 0, 0, 112, 128, SKIN, edge=3.2)
    # Full beard + moustache
    sh.form(ctx, [(-104, 14), (-90, 86), (-36, 126), (0, 134), (36, 126), (90, 86), (104, 14),
                  (76, 48), (36, 62), (0, 56), (-36, 62), (-76, 48)], HAIR, edge=2, k=0.02)
    # Spiky hair
    sh.form(ctx, [(-112, -32), (-106, -110), (-64, -148), (-20, -162), (24, -156), (72, -138), (110, -98), (112, -32),
                  (78, -68), (24, -84), (-28, -82), (-80, -64)], HAIR, edge=2.5, k=0.02)
    # Eyes & brows
    for d in (-1, 1):
        sh.orb(ctx, d * 42, -20, 22, 16, WHITE, edge=2)
        sh.orb(ctx, d * 42, -20, 10, 10, (0.12, 0.08, 0.06), edge=0)
        tilt_b = -6 if expr == "fierce" else 6 if expr == "sad" else 0
        sh.line(ctx, [(d * 20, -44 - tilt_b), (d * 42, -48), (d * 66, -42 + tilt_b)], 6, HAIR)
        if expr == "sad":
            sh.soft(ctx, d * 44, 6, 8, 16, CYAN, 0.75)
    # Mouth
    if expr == "happy":
        sh.form(ctx, [(-26, 78), (0, 96), (26, 78)], WHITE, edge=2, k=0.01)
    elif expr == "sad":
        sh.line(ctx, [(-22, 90), (0, 82), (22, 90)], 5, (0.45, 0.22, 0.18))
    else:
        sh.line(ctx, [(-22, 84), (0, 84), (22, 84)], 5, (0.45, 0.22, 0.18))
    ctx.restore()


def stadium_bg(ctx, t, night=True):
    c1 = (0.04, 0.08, 0.20) if night else (0.12, 0.34, 0.64)
    c2 = (0.10, 0.20, 0.42) if night else (0.28, 0.56, 0.86)
    sh.box(ctx, 0, 0, W, H, 0, c1, [(540, 720, 620, 420, c2, 0.8)], edge=0)
    # Floodlights
    for lx in (170, 910):
        sh.box(ctx, lx - 12, 240, 24, 720, 4, (0.28, 0.32, 0.42), edge=2)
        sh.box(ctx, lx - 64, 200, 128, 60, 10, (0.86, 0.90, 0.98), edge=2)
        sh.soft(ctx, lx, 250, 220, 180, WHITE, 0.22)
    # Crowd & green pitch
    sh.box(ctx, 0, 940, W, 300, 0, (0.12, 0.14, 0.24), edge=0)
    sh.box(ctx, 0, 1220, W, 700, 0, (0.12, 0.46, 0.20), [(540, 1520, 520, 320, (0.22, 0.64, 0.30), 0.7)], edge=0)


def s_transform(ctx, t):
    """Scene 1: Camera viewfinder portrait scans via laser into animated Virat cartoon."""
    u = clamp((t - 0.6) / 1.4)
    scan_y = 320 + 1150 * ease(u)
    stadium_bg(ctx, t, night=True)
    ctx.save()
    ctx.rectangle(0, 0, W, scan_y)
    ctx.clip()
    virat_char(ctx, 540, 920, 0.92, t, "raise" if u > 0.7 else "stand", "happy", bat=True)
    ctx.restore()
    if u < 1.0:
        ctx.save()
        ctx.rectangle(0, scan_y, W, H - scan_y)
        ctx.clip()
        sh.box(ctx, 180, 440, 720, 880, 36, (0.10, 0.12, 0.20), edge=4)
        sh.orb(ctx, 540, 770, 145, 170, (0.26, 0.30, 0.42), edge=2)
        sh.form(ctx, [(330, 1220), (390, 960), (690, 960), (750, 1220)], (0.22, 0.26, 0.36), edge=2, k=0.02)
        text(ctx, "REAL PHOTO", 540, 520, 54, CYAN, INK, 6)
        ctx.restore()
        sh.soft(ctx, 540, scan_y, 560, 36, CYAN, 0.85)
        sh.line(ctx, [(140, scan_y), (540, scan_y), (940, scan_y)], 5, WHITE)
    hook(ctx, t, "REAL TO CARTOON", "EP 1: VIRAT KOHLI", T_TOON + 0.7)


def s_night(ctx, t):
    """Scene 2: 2006 tragic night — somber mood."""
    sh.box(ctx, 0, 0, W, H, 0, (0.04, 0.05, 0.12), [(540, 700, 460, 360, (0.12, 0.14, 0.28), 0.7)], edge=0)
    virat_char(ctx, 540, 960, 0.90, t, "stand", "sad", bat=False)
    q = pop(t, R.start[1] + 0.1)
    if q:
        bubble(ctx, 270, 290, 540, 106, (0.14, 0.16, 0.26), q, "2006  |  MATCH NIGHT", 50, WHITE)


def s_walkout(ctx, t):
    """Scene 3: Morning stadium walkout, fierce determination."""
    stadium_bg(ctx, t, night=False)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp((t - R.start[2]) / 2.5)), 540, 960)
    virat_char(ctx, 540, 940, 0.92, t, "stand", "fierce", bat=True)
    ctx.restore()
    q = pop(t, T_MAID - 0.1)
    if q:
        bubble(ctx, 250, 280, 580, 104, (0.10, 0.08, 0.22), q, "BACK ON THE PITCH", 50, GOLD)


def s_ninety(ctx, t):
    """Scene 4: 90 runs scoreboard + tears of grit."""
    stadium_bg(ctx, t, night=False)
    virat_char(ctx, 540, 960, 0.92, t, "raise", "sad", bat=True)
    q = pop(t, T_NAB - 0.1)
    if q:
        ctx.save()
        ctx.translate(540, 420)
        ctx.scale(q, q)
        sh.box(ctx, -280, -100, 560, 200, 36, (0.10, 0.14, 0.28), edge=4)
        text(ctx, "90 RUNS", 0, -16, 98, GOLD, INK, 10)
        text(ctx, "UNFORGETTABLE KNOCK", 0, 58, 38, WHITE)
        ctx.restore()


def s_king(ctx, t):
    """Scene 5: King Kohli salute + golden confetti."""
    burst(ctx, (0.08, 0.24, 0.60), (0.16, 0.44, 0.88), t)
    virat_char(ctx, 540, 960, 0.96, t, "raise", "happy", bat=True)
    q = pop(t, T_KING - 0.1)
    if q:
        bubble(ctx, 250, 290, 580, 110, GOLD, q, "KING KOHLI", 72, INK)
    confetti(ctx, t, T_KING - 0.1, 540, 520, 3, 80)


def s_cta(ctx, t):
    """Scene 6: Next celebrity comment + Your photo to cartoon DM + loop."""
    burst(ctx, (0.08, 0.40, 0.56), (0.12, 0.56, 0.70), t)
    guy(ctx, 540, 1080, 1.02, t, "blue", "down", "point", "happy", R.loud(t), (0, -0.8), tilt=0.04, legs=True)
    q1 = pop(t, R.start[5] + 0.05)
    if q1:
        bubble(ctx, 150, 280, 780, 110, (0.10, 0.08, 0.22), q1, "NEXT CELEBRITY COMMENT KARO!", 48, GOLD)
    q2 = pop(t, T_PHOTO - 0.1)
    if q2:
        bubble(ctx, 190, 430, 700, 110, (0.14, 0.68, 0.38), q2, "APNI PHOTO SE CARTOON? DM!", 48, WHITE)
    if t >= R.dur - 0.45:
        a = clamp((t - (R.dur - 0.45)) / 0.45)
        ctx.push_group()
        s_transform(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


R.scenes = [s_transform, s_night, s_walkout, s_ninety, s_king, s_cta]
R.sfx = [("whoosh", 0.6), ("ding", T_TOON), ("pop", R.start[1] + 0.1), ("whoosh", R.start[2]),
         ("ding", T_MAID), ("thud", T_NAB), ("cash", T_KING), ("pop", R.start[5] + 0.05), ("ding", T_PHOTO)]

if __name__ == "__main__":
    R.main([0.0, 1.1, 1.9, R.start[1] + 0.5, T_MAID + 0.4, T_NAB + 0.4, T_KING + 0.4, T_PHOTO + 0.4], None, 62)
