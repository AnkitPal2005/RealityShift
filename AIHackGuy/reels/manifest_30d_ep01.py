"""AI Hack Guy Series - "30 Din Manifestation Challenge - Day 1 (Khatarnak Lalach Bet)" (~30 s, 8 scenes).

High-stakes hook: 30-Day Manifestation + Action Challenge with a bold creator bet:
  "Do this daily 1-minute ritual with me for 30 days. Track your Day 1..30 attendance + wish in comments.
   If you see zero shift by Day 30, 1 lucky consistent follower wins Rs. 10,000 / Mystery Tech Gift!"
Zero loss for the viewer — irresistible lalach + emotion + daily comment retention!

Usage:  python reels/manifest_30d_ep01.py [--preview]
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
from reel_dukaan_02 import burst, coin, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "आज|AAJ से|SE तीस|TEES दिन|DIN मेरे|MERE साथ|SAATH मैनिफेस्ट|MANIFEST करो,|KARO, वरना|WARNA दस|DAS हजार|HAZAAR रुपये|RUPAYE मुझसे|MUJHSE ले|LE जाना।|JAANA.",
    "क्योंकि|KYUNKI लोग|LOG तीन|TEEN दिन|DIN में|MEIN हार|HAAR मान|MAAN लेते|LETE हैं,|HAIN, और|AUR कहते|KEHTE हैं|HAIN कुछ|KUCHH बदलता|BADALTA नहीं।|NAHI.",
    "आज|AAJ से|SE बस|BAS एक|EK मिनट|MINUTE सुबह,|SUBAH, आंखें|AANKHEIN बंद|BAND करके|KARKE तीन|TEEN गहरी|GEHRI सांस|SAANS लो।|LO.",
    "और|AUR अपना|APNA सबसे|SABSE बड़ा|BADA सपना,|SAPNA, पैसा,|PAISA, बाइक|BIKE या|YA जॉब|JOB आंखों|AANKHON के|KE सामने|SAAMNE देखो।|DEKHO.",
    "दिल|DIL से|SE बोलो,|BOLO, मैं|MAIN रोज|ROZ मेहनत|MEHNAT कर|KAR रहा|RAHA हूं,|HOON, और|AUR ये|YE मुझे|MUJHE मिल|MIL रहा|RAHA है।|HAI.",
    "अगर|AGAR तीस|TEES दिन|DIN लगातार|LAGATAAR करके|KARKE भी|BHI फर्क|FARQ न|NA दिखे,|DIKHE, तो|TO शर्त|SHART पक्की|PAKKI है।|HAI.",
    "क्वालीफाई|QUALIFY करने|KARNE के|KE लिए|LIE रोज|ROZ कमेंट|COMMENT में|MEIN अपनी|APNI विश|WISH और|AUR डे|DAY हाजिरी|HAAJIRI लिखो।|LIKHO.",
    "रील|REEL सेव|SAVE करो|KARO और|AUR फॉलो|FOLLOW करो,|KARO, कल|KAL डे|DAY टू|TWO में|MEIN बड़ा|BADA टास्क|TASK आएगा।|AAYEGA.",
)]

R = Reel("manifest_30d_ep01", LINES, {
    "TEES", "DIN", "MANIFEST", "DAS", "HAZAAR", "RUPAYE", "HAAR", "MINUTE", "SAANS",
    "SAPNA", "PAISA", "BIKE", "JOB", "MEHNAT", "SHART", "PAKKI", "QUALIFY", "COMMENT",
    "WISH", "HAAJIRI", "SAVE", "FOLLOW", "DAY", "TASK",
})
cue = R.cue
T_DAS0 = cue(0, "DAS")
T_HAAR1 = cue(1, "HAAR")
T_SAANS2 = cue(2, "SAANS")
T_PAISA3 = cue(3, "PAISA")
T_MEH4 = cue(4, "MEHNAT")
T_SHART5 = cue(5, "SHART")
T_WISH6 = cue(6, "WISH")
T_TASK7 = cue(7, "TASK")


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), legs=True):
    guy(ctx, x, y, s, t, "orange", left, right, mood, R.loud(t) * 0.5, look, 0.0, legs=legs)


def aura_rings(ctx, cx, cy, t, col=GOLD):
    for k in range(4):
        r = 120 + ((t * 95 + k * 90) % 360)
        a = max(0.0, 1.0 - r / 480)
        ctx.new_path()
        ctx.arc(cx, cy, r, 0, math.tau)
        ctx.set_source_rgba(*col, 0.52 * a)
        ctx.set_line_width(7 * a + 2)
        ctx.stroke()


def bet_card(ctx, x, y, txt1, txt2, col=GOLD):
    ctx.save()
    ctx.translate(x, y)
    sh.soft(ctx, 0, 10, 420, 110, col, 0.35)
    sh.box(ctx, -380, -76, 760, 152, 30, (0.08, 0.10, 0.22), edge=4)
    text(ctx, txt1, 0, -24, 42, col, INK, 5)
    text(ctx, txt2, 0, 32, 34, WHITE, INK, 4)
    ctx.restore()


# ---------------------------------------------------------------- 8 scenes

def s01_hook(ctx, t):
    burst(ctx, (0.16, 0.08, 0.34), (0.34, 0.16, 0.62), t)
    aura_rings(ctx, 540, 880, t, GOLD)
    ctx.save()
    zoom(ctx, 1.0 + 0.07 * ease(clamp(t / 2.2)), 540, 960)
    hero(ctx, 540, 1080, 0.86, t, "show", "point", "happy", (0, -0.3))
    ctx.restore()
    coin(ctx, 210, 620, 110, t)
    coin(ctx, 870, 620, 110, t + 0.4)
    hook(ctx, t, "RS. 10,000 KI SHART!", "30 DIN MANIFEST KARO!", T_DAS0 + 1.2)
    label(ctx)


def s02_quit(ctx, t):
    burst(ctx, (0.28, 0.06, 0.12), (0.46, 0.12, 0.20), t)
    hero(ctx, 540, 1060, 0.84, t, "up", "up", "scared", (0, 0.1))
    q = pop(t, T_HAAR1 - 0.2)
    if q:
        bubble(ctx, 150, 320, 780, 118, (0.84, 0.20, 0.26), q, "90% LOG 3 DIN MEIN CHHOD DETE HAIN!", 40, WHITE)
    label(ctx)


def s03_breathe(ctx, t):
    burst(ctx, (0.06, 0.18, 0.36), (0.12, 0.34, 0.60), t)
    aura_rings(ctx, 540, 820, t, CYAN)
    hero(ctx, 540, 1060, 0.84, t, "show", "show", "happy", (0, -0.2))
    q = pop(t, T_SAANS2 - 0.2)
    if q:
        bubble(ctx, 180, 320, 720, 114, (0.08, 0.14, 0.28), q, "1 MINUTE  •  3 DEEP BREATHS", 48, CYAN)
    label(ctx)


def s04_dream(ctx, t):
    burst(ctx, (0.20, 0.12, 0.38), (0.38, 0.22, 0.62), t)
    aura_rings(ctx, 540, 820, t, GOLD)
    hero(ctx, 540, 1060, 0.84, t, "up", "up", "happy", (0, -0.3))
    coin(ctx, 220, 620, 115, t)
    coin(ctx, 860, 620, 115, t + 0.5)
    q = pop(t, T_PAISA3 - 0.2)
    if q:
        bubble(ctx, 150, 310, 780, 120, (0.98, 0.82, 0.16), q, "PAISA  •  BIKE  •  DREAM JOB", 50, INK)
    label(ctx)


def s05_affirm(ctx, t):
    burst(ctx, (0.08, 0.24, 0.36), (0.14, 0.42, 0.58), t)
    aura_rings(ctx, 540, 840, t, GOLD)
    hero(ctx, 540, 1060, 0.84, t, "show", "point", "happy", (0, -0.2))
    q = pop(t, T_MEH4 - 0.2)
    if q:
        bubble(ctx, 140, 310, 800, 124, (0.10, 0.14, 0.26), q, "ROZ MEHNAT + FULL FOCUS!", 52, GOLD)
    label(ctx)


def s06_bet(ctx, t):
    burst(ctx, (0.06, 0.34, 0.20), (0.14, 0.56, 0.34), t)
    hero(ctx, 540, 1040, 0.82, t, "up", "point", "happy", (0, -0.3))
    q = pop(t, T_SHART5 - 0.2)
    if q:
        bet_card(ctx, 540, 440, "ZERO CHANGE = RS. 10,000!", "DAY 30 PAR PROOF CHAHIYE", GOLD)
    confetti(ctx, t, T_SHART5 - 0.1, 540, 540, 7, 60)
    label(ctx)


def s07_qualify(ctx, t):
    burst(ctx, (0.14, 0.16, 0.40), (0.24, 0.28, 0.66), t)
    hero(ctx, 540, 1040, 0.82, t, "down", "point", "happy", (0, -0.4))
    q = pop(t, T_WISH6 - 0.2)
    if q:
        bubble(ctx, 130, 310, 820, 124, (0.98, 0.84, 0.16), q, "COMMENT: WISH + DAY 1/30!", 52, INK)
    label(ctx)


def s08_save(ctx, t):
    burst(ctx, (0.12, 0.14, 0.36), (0.24, 0.26, 0.64), t)
    aura_rings(ctx, 540, 840, t, GOLD)
    hero(ctx, 540, 1040, 0.82, t, "down", "wave", "happy", (0, -0.3))
    q = pop(t, T_TASK7 - 0.2)
    if q:
        bubble(ctx, 140, 310, 800, 120, (0.98, 0.98, 1.0), q, "SAVE & FOLLOW FOR DAY 2!", 52, INK)
    label(ctx)


R.scenes = [s01_hook, s02_quit, s03_breathe, s04_dream, s05_affirm, s06_bet, s07_qualify, s08_save]
R.sfx = [
    ("cash", 0.05), ("ding", T_DAS0), ("thud", T_HAAR1), ("whoosh", T_SAANS2),
    ("cash", T_PAISA3), ("ding", T_MEH4), ("cash", T_SHART5), ("pop", T_WISH6), ("pop", T_TASK7),
]

if __name__ == "__main__":
    R.main([0.6, T_HAAR1 + 0.4, T_SAANS2 + 0.4, T_PAISA3 + 0.4, T_MEH4 + 0.4, T_SHART5 + 0.4, T_WISH6 + 0.4, T_TASK7 + 0.4],
           None, 85)
