"""AI Hack Guy - "ChatGPT / AI Se 10x Better Jawab Kaise Lein?" (~27 s, 8 scenes). Pure educational value, zero selling.

Teaches a genuinely useful 3-step prompting formula (ROLE + CONTEXT + FORMAT) with before/after visual proof,
wireframe code flair, and a single "Save this reel" ask. No courses, no bio link, no sales pitch.

Usage:  python reels/ai_prompt_trick.py [--preview]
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
    "अगर|AGAR तुम्हारे|TUMHARE एआई|AI का|KA जवाब|JAWAAB बोरिंग|BORING आता|AATA है,|HAI, तो|TO सिर्फ|SIRF ये|YE तीन|TEEN काम|KAAM करो।|KARO.",
    "ज्यादातर|ZYAADATAR लोग|LOG बस|BAS छोटा|CHHOTA सा|SA सवाल|SAWAAL लिख|LIKH देते|DETE हैं,|HAIN, और|AUR लंबा|LAMBA भाषण|BHAASHAN मिल|MIL जाता|JAATA है।|HAI.",
    "पहला,|PEHLA, एआई|AI को|KO एक|EK रोल|ROLE दो,|DO, जैसे|JAISE दस|DAS साल|SAAL का|KA टीचर।|TEACHER.",
    "दूसरा,|DOOSRA, साफ|SAAF बताओ|BATAAO किसके|KISKE लिए|LIYE है,|HAI, जैसे|JAISE कल|KAL का|KA एग्जाम।|EXAM.",
    "तीसरा,|TEESRA, फॉर्मेट|FORMAT फिक्स|FIX कर|KAR दो,|DO, सिर्फ|SIRF पांच|PAANCH छोटे|CHHOTE पॉइंट।|POINT.",
    "बस|BAS इतना|ITNA लिखते|LIKHTE ही,|HI, जवाब|JAWAAB दस|DAS गुना|GUNA बेहतर|BEHTAR हो|HO जाता|JAATA है।|HAI.",
    "चाहो|CHAAHO तो|TO अभी|ABHI किसी|KISI भी|BHI टूल|TOOL में|MEIN ट्राई|TRY करके|KARKE देख|DEKH लो।|LO.",
    "इस|IS रील|REEL को|KO सेव|SAVE कर|KAR लो,|LO, ताकि|TAAKI अगली|AGLI बार|BAAR भूल|BHOOL न|NA जाओ।|JAAO.",
)]

R = Reel("ai_prompt_trick", LINES, {
    "AI", "JAWAAB", "BORING", "TEEN", "SAWAAL", "BHAASHAN", "ROLE", "TEACHER",
    "EXAM", "FORMAT", "PAANCH", "POINT", "DAS", "GUNA", "BEHTAR", "TRY", "SAVE",
})
cue = R.cue
T_TEEN0 = cue(0, "TEEN")
T_SAWAAL = cue(1, "SAWAAL")
T_ROLE = cue(2, "ROLE")
T_EXAM = cue(3, "EXAM")
T_FORMAT = cue(4, "FORMAT")
T_BEHTAR = cue(5, "BEHTAR")
T_TRY = cue(6, "TRY")
T_SAVE = cue(7, "SAVE")


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "blue", left, right, mood, R.loud(t) * 0.5, look, 0.0, legs=legs)


def prompt_card(ctx, x, y, w, h, title, body, col, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    sh.soft(ctx, 10, 18, w * 0.55, h * 0.55, (0, 0, 0.06), 0.65)
    sh.box(ctx, -w / 2, -h / 2, w, h, 26, (0.09, 0.12, 0.22), edge=3)
    sh.box(ctx, -w / 2, -h / 2, w, 74, 22, col, edge=0)
    text(ctx, title, 0, -h / 2 + 37, 36, INK, None, 0)
    for i, ln in enumerate(body.split("\n")):
        text(ctx, ln, 0, 12 + i * 54, 38, WHITE, INK, 4)
    ctx.restore()


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.10, 0.14, 0.36), (0.18, 0.28, 0.62), t)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp(t / 2.2)), 540, 960)
    hero(ctx, 540, 1080, 0.88, t, "show", "point", "happy", (0, -0.3))
    ctx.restore()
    hook(ctx, t, "BORING AI REPLIES?", "USE THIS 3-STEP TRICK", T_TEEN0 + 1.2)
    label(ctx)


def s02_mistake(ctx, t):
    burst(ctx, (0.28, 0.08, 0.12), (0.46, 0.14, 0.20), t)
    hero(ctx, 290, 980, 0.66, t, "down", "down", "sus", (0.7, 0.0))
    q = pop(t, T_SAWAAL - 0.2)
    if q:
        prompt_card(ctx, 730, 720, 440, 320, "WEAK PROMPT", "WRITE AN ESSAY...", (0.90, 0.26, 0.32), t)
    label(ctx)


def s03_role(ctx, t):
    burst(ctx, (0.06, 0.16, 0.34), (0.12, 0.30, 0.56), t)
    hero(ctx, 540, 1080, 0.80, t, "down", "point", "happy", (0, -0.3))
    q = pop(t, T_ROLE - 0.2)
    if q:
        prompt_card(ctx, 540, 520, 780, 260, "STEP 1: GIVE A ROLE", "ACT AS A 10-YR TEACHER", CYAN, t)
    label(ctx)


def s04_context(ctx, t):
    burst(ctx, (0.14, 0.12, 0.36), (0.26, 0.22, 0.60), t)
    hero(ctx, 540, 1080, 0.80, t, "show", "down", "happy", (0, -0.3))
    q = pop(t, T_EXAM - 0.2)
    if q:
        prompt_card(ctx, 540, 520, 780, 260, "STEP 2: ADD CONTEXT", "FOR MY EXAM TOMORROW", GOLD, t)
    label(ctx)


def s05_format(ctx, t):
    burst(ctx, (0.06, 0.26, 0.24), (0.12, 0.44, 0.40), t)
    hero(ctx, 540, 1080, 0.80, t, "up", "up", "happy", (0, -0.3))
    q = pop(t, T_FORMAT - 0.2)
    if q:
        prompt_card(ctx, 540, 520, 780, 260, "STEP 3: FIX FORMAT", "IN 5 SHORT BULLETS", (0.24, 0.90, 0.52), t)
    label(ctx)


def s06_result(ctx, t):
    burst(ctx, (0.06, 0.34, 0.20), (0.14, 0.56, 0.34), t)
    hero(ctx, 290, 980, 0.68, t, "down", "point", "happy", (0.7, -0.1))
    q = pop(t, T_BEHTAR - 0.2)
    if q:
        prompt_card(ctx, 720, 700, 480, 380, "10X BETTER!", "1. CLEAR\n2. CRISP\n3. READY", (0.22, 0.90, 0.52), t)
    confetti(ctx, t, T_BEHTAR - 0.1, 540, 540, 6, 60)
    label(ctx)


def s07_try(ctx, t):
    burst(ctx, (0.04, 0.08, 0.18), (0.08, 0.16, 0.34), t)
    if t >= T_TRY - 0.1:
        hg.WIRE[0] = True
    hero(ctx, 540, 1060, 0.86, t, "up", "up", "happy", (0, -0.2))
    hg.WIRE[0] = False
    bubble(ctx, 180, 320, 720, 110, (0.08, 0.12, 0.24), 1.0, "ROLE + CONTEXT + FORMAT", 48, CYAN)
    label(ctx)


def s08_save(ctx, t):
    burst(ctx, (0.08, 0.18, 0.42), (0.16, 0.34, 0.68), t)
    hero(ctx, 540, 1040, 0.82, t, "down", "point", "happy", (0, -0.4))
    q = pop(t, T_SAVE - 0.2)
    if q:
        bubble(ctx, 180, 310, 720, 120, (0.98, 0.84, 0.16), q, "SAVE THIS FORMULA!", 58, INK)
    label(ctx)


R.scenes = [s01_hook, s02_mistake, s03_role, s04_context, s05_format, s06_result, s07_try, s08_save]
R.sfx = [
    ("pop", 0.05), ("thud", T_SAWAAL), ("ding", T_ROLE), ("ding", T_EXAM),
    ("ding", T_FORMAT), ("cash", T_BEHTAR), ("whoosh", T_TRY), ("pop", T_SAVE),
]

if __name__ == "__main__":
    R.main([0.6, T_SAWAAL + 0.4, T_ROLE + 0.4, T_EXAM + 0.4, T_FORMAT + 0.4, T_BEHTAR + 0.4, T_TRY + 0.4, T_SAVE + 0.4],
           None, 75)
