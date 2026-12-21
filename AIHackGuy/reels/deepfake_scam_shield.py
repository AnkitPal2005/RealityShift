"""AI Hack Guy - "2 Second Mein Tumhari Awaaz Chori! (AI Voice Clone Scam + Family Code Word)" (~28 s, 8 scenes).

High-voltage, dramatic, share-worthy educational Reel ("takadta bhadakta"):
  - Red siren alert + glowing audio waveform hook at frame 0.
  - Shows how scammers clone a voice from a 2-second "Hello" and call parents asking for urgent money.
  - Wireframe AI Hack Guy X-ray freezes the fake audio wave and teaches the 1-second Family Secret Code Word shield.
  - Massive share trigger: "Send this to your parents right now!" Zero selling, pure high-stakes value.

Usage:  python reels/deepfake_scam_shield.py [--preview]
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
from reel_dukaan_02 import burst, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "तुम्हारे|TUMHARE एक|EK हेलो|HELLO बोलते|BOLTE ही,|HI, स्कैमर|SCAMMER तुम्हारी|TUMHARI असली|ASLI आवाज|AWAAZ कॉपी|COPY कर|KAR लेता|LETA है।|HAI.",
    "फिर|PHIR वही|WAHI आवाज|AWAAZ बनकर|BANKAR वो|WO सीधे|SEEDHE तुम्हारे|TUMHARE पापा|PAPA को|KO कॉल|CALL करता|KARTA है।|HAI.",
    "पापा|PAPA असली|ASLI आवाज|AWAAZ सुनकर|SUNKAR घबरा|GHABRA जाते|JAATE हैं,|HAIN, और|AUR पैसे|PAISE भेजने|BHEJNE लगते|LAGTE हैं।|HAIN.",
    "पर|PAR एआई|AI का|KA ये|YE नकली|NAKLI खेल,|KHEL, सिर्फ|SIRF एक|EK सेकंड|SECOND में|MEIN पकड़ा|PAKDA जा|JAA सकता|SAKTA है।|HAI.",
    "आज|AAJ ही|HI घर|GHAR में|MEIN एक|EK सीक्रेट|SECRET कोड|CODE वर्ड|WORD तय|TAY कर|KAR लो।|LO.",
    "कोई|KOI भी|BHI इमरजेंसी|EMERGENCY कॉल|CALL आए,|AAYE, तो|TO पहले|PEHLE वो|WO कोड|CODE वर्ड|WORD पूछो।|POOCHHO.",
    "स्कैमर|SCAMMER की|KI बोलती|BOLTI बंद|BAND हो|HO जाएगी,|JAAEGI, और|AUR फर्जी|FARZI कॉल|CALL वहीं|WAHI कट|KAT जाएगा।|JAAEGA.",
    "ये|YE वीडियो|VIDEO अभी|ABHI पापा|PAPA को|KO भेजो,|BHEJO, वरना|WARNA कल|KAL कोई|KOI और|AUR कॉल|CALL कर|KAR देगा।|DEGA.",
)]

R = Reel("deepfake_scam_shield", LINES, {
    "HELLO", "SCAMMER", "ASLI", "AWAAZ", "COPY", "PAPA", "CALL", "GHABRA", "PAISE",
    "AI", "NAKLI", "SECOND", "PAKDA", "SECRET", "CODE", "WORD", "EMERGENCY", "BAND", "FARZI", "BHEJO",
})
cue = R.cue
T_COPY0 = cue(0, "COPY")
T_PAPA1 = cue(1, "PAPA")
T_PAISE2 = cue(2, "PAISE")
T_NAKLI3 = cue(3, "NAKLI")
T_CODE4 = cue(4, "CODE")
T_EMER5 = cue(5, "EMERGENCY")
T_BAND6 = cue(6, "BAND")
T_BHEJO7 = cue(7, "BHEJO")

RED = (0.94, 0.18, 0.22)
GREEN = (0.16, 0.86, 0.48)


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "red", left, right, mood, R.loud(t) * 0.5, look, 0.0, legs=legs)


def papa(ctx, x, y, s, t, left="down", right="down", mood="scared", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "kurta", left, right, mood, R.loud(t) * 0.4, look, 0.0, legs=legs, who="uncle")


def scammer(ctx, x, y, s, t, left="down", right="down", mood="sus", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "suit", left, right, mood, R.loud(t) * 0.4, look, 0.0, legs=legs, who="suit")


def waveform(ctx, cx, cy, w, amp, col, t):
    pts = []
    for k in range(36):
        u = k / 35
        x = cx - w / 2 + u * w
        env = math.sin(math.pi * u)
        y = cy + amp * env * math.sin(u * 26 + t * 18) * math.cos(u * 9 - t * 11)
        pts.append((x, y))
    sh.soft(ctx, cx, cy, w * 0.55, amp * 1.4, col, 0.30)
    sh.line(ctx, pts, 9.0, col, 0.95)
    sh.line(ctx, pts, 3.0, WHITE, 0.85)


def shield(ctx, cx, cy, s=1.0, col=GOLD, txt="SECRET CODE"):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    sh.soft(ctx, 0, 0, 220, 240, col, 0.38)
    pts = [(-130, -140), (0, -180), (130, -140), (120, 30), (0, 175), (-120, 30)]
    sh.form(ctx, pts, col, edge=5, k=0.08)
    sh.form(ctx, [(x * 0.82, y * 0.82) for x, y in pts], (0.08, 0.12, 0.22), edge=2, k=0.08)
    text(ctx, txt, 0, 0, 36, WHITE, INK, 5)
    ctx.restore()


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.36, 0.05, 0.08), (0.62, 0.10, 0.16), t)
    ctx.save()
    zoom(ctx, 1.0 + 0.07 * ease(clamp(t / 2.2)), 540, 960)
    hero(ctx, 540, 1080, 0.86, t, "up", "point", "scared", (0, -0.3))
    ctx.restore()
    waveform(ctx, 540, 620, 860, 110, RED, t)
    hook(ctx, t, "2 SEC VOICE CLONE!", "AI SCAM ALERT!", T_COPY0 + 1.2)
    label(ctx)


def s02_clone(ctx, t):
    burst(ctx, (0.06, 0.06, 0.14), (0.14, 0.10, 0.26), t)
    scammer(ctx, 320, 980, 0.68, t, "down", "point", "happy", (0.8, -0.2))
    papa(ctx, 760, 980, 0.66, t, "up", "down", "scared", (-0.8, 0.0))
    waveform(ctx, 540, 560, 740, 85, RED, t)
    q = pop(t, T_PAPA1 - 0.2)
    if q:
        bubble(ctx, 160, 310, 760, 110, RED, q, "FAKE VOICE: PAPA PAISE BHEJO!", 46, WHITE)
    label(ctx)


def s03_trap(ctx, t):
    burst(ctx, (0.28, 0.08, 0.10), (0.48, 0.16, 0.18), t)
    papa(ctx, 540, 1040, 0.82, t, "up", "down", "scared", (0, 0.1))
    q = pop(t, T_PAISE2 - 0.2)
    if q:
        bubble(ctx, 210, 340, 660, 130, (0.98, 0.84, 0.16), q, "PAY NOW: RS. 50,000?", 52, INK)
    label(ctx)


def s04_xray(ctx, t):
    burst(ctx, (0.04, 0.08, 0.18), (0.08, 0.16, 0.34), t)
    if t >= T_NAKLI3 - 0.1:
        hg.WIRE[0] = True
    hero(ctx, 540, 1060, 0.88, t, "up", "up", "happy", (0, -0.2))
    hg.WIRE[0] = False
    waveform(ctx, 540, 540, 800, 90, CYAN, t)
    bubble(ctx, 180, 300, 720, 110, (0.06, 0.10, 0.22), 1.0, "1-SECOND DETECTION TRICK", 52, CYAN)
    label(ctx)


def s05_code(ctx, t):
    burst(ctx, (0.08, 0.16, 0.38), (0.16, 0.30, 0.64), t)
    hero(ctx, 320, 980, 0.72, t, "down", "point", "happy", (0.7, -0.2))
    q = pop(t, T_CODE4 - 0.2)
    if q:
        shield(ctx, 730, 660, 1.05 * q, GOLD, "CODE: MANGO")
    bubble(ctx, 160, 310, 760, 110, (0.10, 0.14, 0.26), 1.0, "SET A FAMILY SECRET CODE!", 52, GOLD)
    label(ctx)


def s06_ask(ctx, t):
    burst(ctx, (0.08, 0.22, 0.32), (0.14, 0.38, 0.54), t)
    papa(ctx, 540, 1040, 0.82, t, "show", "point", "happy", (0, -0.2))
    q = pop(t, T_EMER5 - 0.2)
    if q:
        bubble(ctx, 140, 320, 800, 120, CYAN, q, "PEHLE SECRET CODE BATAO!", 52, INK)
    label(ctx)


def s07_blocked(ctx, t):
    burst(ctx, (0.06, 0.34, 0.20), (0.12, 0.54, 0.34), t)
    scammer(ctx, 540, 1040, 0.80, t, "up", "up", "scared", (0, -0.2))
    q = pop(t, T_BAND6 - 0.2)
    if q:
        shield(ctx, 540, 560, 1.05 * q, GREEN, "SCAM BLOCKED!")
    confetti(ctx, t, T_BAND6 - 0.1, 540, 540, 6, 60)
    label(ctx)


def s08_share(ctx, t):
    burst(ctx, (0.36, 0.06, 0.10), (0.58, 0.12, 0.18), t)
    hero(ctx, 320, 980, 0.72, t, "down", "point", "happy", (0.6, -0.2))
    papa(ctx, 760, 980, 0.70, t, "down", "wave", "happy", (-0.6, -0.2))
    q = pop(t, T_BHEJO7 - 0.2)
    if q:
        bubble(ctx, 130, 310, 820, 124, (0.98, 0.84, 0.16), q, "SEND TO PAPA RIGHT NOW!", 56, INK)
    label(ctx)


R.scenes = [s01_hook, s02_clone, s03_trap, s04_xray, s05_code, s06_ask, s07_blocked, s08_share]
R.sfx = [
    ("pop", 0.05), ("thud", T_COPY0), ("whoosh", T_PAPA1), ("thud", T_PAISE2),
    ("ding", T_NAKLI3), ("cash", T_CODE4), ("ding", T_EMER5), ("cash", T_BAND6), ("pop", T_BHEJO7),
]

if __name__ == "__main__":
    R.main([0.6, T_PAPA1 + 0.4, T_PAISE2 + 0.4, T_NAKLI3 + 0.4, T_CODE4 + 0.4, T_EMER5 + 0.4, T_BAND6 + 0.4, T_BHEJO7 + 0.4],
           None, 79)
