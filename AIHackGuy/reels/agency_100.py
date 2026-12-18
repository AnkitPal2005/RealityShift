"""AI Hack Guy - "Agency Wale 5000, Main 100" (~48 s, 14 scenes). Own-business attitude reel, Kaalpanik kahani on every frame.

A cloth-shop uncle asks an agency for a shop reel: 5,000 rupees and a week. He has no such budget. The hoodie boy in the
corner asks for two photos, the agency guy laughs; one AI prompt later the cartoon shop reel with the offer is ready in
ten minutes, for 100 rupees. Exit line: "kaam mehnga nahi, smart hona chahiye". Then: that boy is AI Hack Guy + the ad.
The agency is invented and unnamed; no real company, no income claims.

Usage:  python reels/agency_100.py [--preview]
"""
import math
import os
import random
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, guy, mono, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, clock, coin, confetti, rupee  # noqa: E402
from client_govind_03 import pop  # noqa: E402
from chotu_ep01 import label  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "एक|EK कपड़े|KAPDE वाले|WAALE ने|NE एजेंसी|AGENCY से,|SE, अपनी|APNI दुकान|DUKAAN की|KI रील|REEL मांगी।|MAANGI.",
    "एजेंसी|AGENCY वाला|WAALA बोला,|BOLA, पांच|PAANCH हजार|HAZAAR लगेंगे|LAGENGE और|AUR एक|EK हफ्ता|HAFTA रुकना|RUKNA पड़ेगा।|PADEGA.",
    "दुकान|DUKAAN वाले|WAALE का|KA मुंह|MUNH उतर|UTAR गया,|GAYA, क्योंकि|KYUNKI इतना|ITNA बजट|BUDGET था|THA ही|HI नहीं।|NAHI.",
    "तभी|TABHI कोने|KONE में|MEIN बैठा|BAITHA हुडी|HOODIE वाला|WAALA लड़का,|LADKA, हंसकर|HANSKAR खड़ा|KHADA हो|HO गया।|GAYA.",
    "बोला|BOLA भैया|BHAIYA अपनी|APNI दुकान|DUKAAN की,|KI, बस|BAS दो|DO फोटो|PHOTO दे|DE दो।|DO.",
    "एजेंसी|AGENCY वाला|WAALA हंसा,|HANSA, और|AUR बोला|BOLA दो|DO फोटो|PHOTO से|SE क्या|KYA बनेगा।|BANEGA.",
    "लड़के|LADKE ने|NE लैपटॉप|LAPTOP खोला,|KHOLA, और|AUR एआई|AI में|MEIN एक|EK प्रॉम्प्ट|PROMPT डाला।|DAALA.",
    "पहले|PEHLE दुकान|DUKAAN कार्टून|CARTOON बनी,|BANI, फिर|PHIR ऑफर|OFFER के|KE साथ|SAATH पूरी|POORI रील|REEL तैयार|TAIYAAR हो|HO गई।|GAYI.",
    "घड़ी|GHADI देखी|DEKHI तो,|TO, सिर्फ|SIRF दस|DAS मिनट|MINUTE हुए|HUE थे।|THE.",
    "दुकान|DUKAAN वाले|WAALE ने|NE पैसे|PAISE पूछे,|POOCHHE, तो|TO लड़का|LADKA बोला|BOLA बस|BAS सौ|SAU रुपये।|RUPAYE.",
    "एजेंसी|AGENCY वाला|WAALA चुप|CHUP रह|REH गया,|GAYA, तो|TO लड़के|LADKE ने|NE हेडफोन|HEADPHONE लगाए।|LAGAAYE.",
    "और|AUR जाते|JAATE जाते|JAATE बोला,|BOLA, काम|KAAM महंगा|MEHNGA नहीं|NAHI स्मार्ट|SMART होना|HONA चाहिए।|CHAHIYE.",
    "वो|WO हुडी|HOODIE वाला|WAALA लड़का|LADKA मैं|MAIN हूं,|HOON, एआई|AI हैक|HACK गाय।|GUY.",
    "अपनी|APNI दुकान|DUKAAN की|KI ऐसी|AISI रील|REEL बस|BAS सौ|SAU रुपये|RUPAYE में,|MEIN, लिंक|LINK बायो|BIO में|MEIN है।|HAI.",
)]
R = Reel("agency_100", LINES, {"AGENCY", "REEL", "PAANCH", "HAZAAR", "HAFTA", "BUDGET", "HOODIE", "LADKA", "DO", "PHOTO", "LAPTOP",
                               "AI", "PROMPT", "CARTOON", "OFFER", "DAS", "MINUTE", "SAU", "RUPAYE", "CHUP", "MEHNGA", "SMART",
                               "HACK", "GUY", "LINK", "BIO"})
cue, S = R.cue, R.start
T_REEL0 = cue(0, "REEL")
T_PAANCH, T_HAFTA = cue(1, "PAANCH"), cue(1, "HAFTA")
T_MUNH, T_BUDGET = cue(2, "MUNH"), cue(2, "BUDGET")
T_HOODIE3, T_HANS3 = cue(3, "HOODIE"), cue(3, "HANSKAR")
T_DO4 = cue(4, "DO")
T_HANSA, T_KYA5 = cue(5, "HANSA"), cue(5, "KYA")
T_LAPTOP, T_PROMPT = cue(6, "LAPTOP"), cue(6, "PROMPT")
T_TOON, T_OFFER, T_TAIYAAR = cue(7, "CARTOON"), cue(7, "OFFER"), cue(7, "TAIYAAR")
T_DAS = cue(8, "DAS")
T_PAISE, T_SAU9 = cue(9, "PAISE"), cue(9, "SAU")
T_CHUP, T_HEAD = cue(10, "CHUP"), cue(10, "HEADPHONE")
T_MEHNGA, T_SMART = cue(11, "MEHNGA"), cue(11, "SMART")
T_HACK = cue(12, "HACK")
T_SAU13, T_LINK = cue(13, "SAU"), cue(13, "LINK")
HOOD, PROMPT = "blue", "cartoon reel of my cloth shop + 50% off"


def uncle(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), tilt=0.0, legs=False):
    guy(ctx, x, y, s, t, "kurta", left, right, mood, 0.0, look, tilt, legs=legs, who="uncle")


def agent(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), tilt=0.0, legs=False, talk=0.0):
    guy(ctx, x, y, s, t, "suit", left, right, mood, talk, look, tilt, legs=legs, who="suit")


def hero(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), tilt=0.0, legs=False, swing=0.0, kick=0.0):
    guy(ctx, x, y, s, t, HOOD, left, right, mood, R.loud(t) * 0.5, look, tilt, legs=legs, swing=swing, kick=kick)


def tint(ctx, c, a):
    ctx.set_source_rgba(*c, a)
    ctx.paint()


# ---------------------------------------------------------------- the cloth shop
_BG = {}
CLOTH = [(0.86, 0.20, 0.30), (0.98, 0.70, 0.16), (0.20, 0.55, 0.85), (0.16, 0.62, 0.42), (0.62, 0.30, 0.78), (0.96, 0.46, 0.62), (0.98, 0.92, 0.80)]


def _shop(ctx, s=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, (0.40, 0.16, 0.18)), (0.6, (0.56, 0.24, 0.22)), (1, (0.30, 0.12, 0.12))):
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    for k in range(9):                                         # wall panels
        sh.box(ctx, k * 124 - 10, 120, 112, 1100, 10, (0.48, 0.20, 0.20), edge=1)
    rnd = random.Random(5)
    for row, y in enumerate((470, 720, 970)):                  # shelves with folded cloth stacks
        sh.box(ctx, 30, y, 1020, 22, 6, (0.36, 0.20, 0.12), edge=2)
        x = 48
        while x < 1010:
            w = rnd.uniform(90, 130)
            for j in range(rnd.randint(3, 5)):
                c = rnd.choice(CLOTH)
                sh.box(ctx, x, y - 30 - 30 * j, w, 28, 8, c, [(x + w * 0.3, y - 20 - 30 * j, w * 0.3, 6, WHITE, 0.25)], edge=1.6)
            x += w + 12
    sh.line(ctx, [(40, 190), (540, 194), (1040, 190)], 8, (0.75, 0.62, 0.40))  # hanging rail with kurtas
    for k in range(8):
        x, c = 90 + k * 128, CLOTH[k % len(CLOTH)]
        sh.line(ctx, [(x, 192), (x, 214)], 4, (0.75, 0.62, 0.40))
        sh.form(ctx, [(x - 46, 220), (x + 46, 220), (x + 52, 330), (x + 40, 340), (x - 40, 340), (x - 52, 330)], c, edge=2, k=0.06)
        sh.form(ctx, [(x - 14, 220), (x + 14, 220), (x, 250)], (0.98, 0.95, 0.88), edge=1, k=0.02)
    sh.box(ctx, -20, 1190, W + 40, 760, 0, (0.40, 0.28, 0.22), edge=0)         # floor
    for k in range(9):
        sh.line(ctx, [(k * 130 - 40, 1190), (k * 160 - 200, 1920)], 3, (0.30, 0.20, 0.16), 0.6)


def shop(ctx):
    if "shop" not in _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        _shop(cairo.Context(s))
        _BG["shop"] = s
    ctx.set_source_surface(_BG["shop"], 0, 0)
    ctx.paint()


def counter(ctx, x0=120, x1=960):
    """Glass-top shop counter, drawn in front of whoever stands behind it."""
    sh.soft(ctx, (x0 + x1) / 2, 1400, (x1 - x0) * 0.6, 50, (0, 0, 0.05), 0.6)
    sh.box(ctx, x0, 1120, x1 - x0, 290, 14, (0.46, 0.28, 0.16), [((x0 + x1) / 2, 1180, 300, 40, (1, 0.8, 0.5), 0.2)], edge=4)
    sh.box(ctx, x0 - 16, 1096, x1 - x0 + 32, 40, 10, (0.70, 0.86, 0.92), [(x0 + 100, 1104, 120, 8, WHITE, 0.7)], edge=2)
    for k in range(3):                                         # folded cloth on the counter
        sh.box(ctx, x0 + 40 + 60 * k, 1060 - 22 * k, 170, 26, 7, CLOTH[k + 2], edge=1.6)


# ---------------------------------------------------------------- props
def card(ctx, x, y, w, h, rot, draw):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    sh.soft(ctx, 10, 16, w * 0.6, h * 0.6, (0, 0, 0.05), 0.6)
    sh.box(ctx, -w / 2, -h / 2, w, h, 18, (0.98, 0.97, 0.94), edge=3)
    draw(ctx)
    ctx.restore()


def bill(ctx, x, y, t, cut=0.0, rot=-0.05):
    def d(c):
        text(c, "AGENCY BILL", 0, -110, 44, (0.45, 0.45, 0.55))
        rupee(c, "₹5,000", 0, -20, 104, (0.86, 0.18, 0.18), INK, 10)
        text(c, "+ 7 DIN", 0, 80, 64, INK)
        if cut > 0:
            sh.line(c, [(-170, -20), (-170 + 340 * cut, -20 - 40 * cut)], 14, INK)
    card(ctx, x, y, 400, 300, rot, d)


def photos(ctx, x, y, q):
    for k, (dx, r) in enumerate(((-70, -0.18), (70, 0.15))):
        def d(c, k=k):
            sh.box(c, -70, -80, 140, 120, 6, (0.55, 0.30, 0.25) if k == 0 else (0.35, 0.40, 0.62), edge=0)
            for j in range(3):
                sh.box(c, -58 + j * 40, -40 - 10 * j, 34, 70 + 10 * j, 4, CLOTH[j + k], edge=0)
        card(ctx, x + dx * q, y, 170 * q + 1, 200 * q + 1, r * q, d)


def laptop(ctx, x, y, w, t, screen):
    h = w * 0.62
    sh.soft(ctx, x, y + h * 0.6, w * 0.7, 60, (0, 0, 0.05), 0.6)
    sh.box(ctx, x - w / 2 - 18, y - h / 2 - 18, w + 36, h + 36, 26, (0.16, 0.17, 0.22), edge=3)
    ctx.save()
    rrect(ctx, x - w / 2, y - h / 2, w, h, 12)
    ctx.clip()
    ctx.translate(x - w / 2, y - h / 2)
    screen(ctx, w, h, t)
    ctx.restore()
    sh.form(ctx, [(x - w / 2 - 70, y + h / 2 + 18), (x + w / 2 + 70, y + h / 2 + 18), (x + w / 2 + 110, y + h / 2 + 70), (x - w / 2 - 110, y + h / 2 + 70)],
            (0.62, 0.64, 0.70), edge=2.5, k=0.02)


def scr_prompt(ctx, w, h, t):
    ctx.set_source_rgb(0.97, 0.97, 1.0)
    ctx.paint()
    sh.box(ctx, 0, 0, w, 70, 0, (0.20, 0.22, 0.32), edge=0)
    text(ctx, "AI", 60, 35, 40, CYAN)
    for k in range(2):                                         # the two photos, uploaded
        sh.box(ctx, 40 + 170 * k, 110, 150, 120, 10, (0.55, 0.30, 0.25) if k == 0 else (0.35, 0.40, 0.62), edge=1)
        for j in range(3):
            sh.box(ctx, 56 + 170 * k + j * 40, 150 - 8 * j, 32, 70 + 8 * j, 4, CLOTH[j + k], edge=0)
    n = int(clamp((t - T_LAPTOP - 0.3) / 1.4) * len(PROMPT))
    sh.box(ctx, 30, h - 130, w - 60, 90, 45, (0.90, 0.90, 0.96), edge=1)
    mono(ctx, PROMPT[:n] + ("|" if (t * 2.4) % 1 < 0.6 and n < len(PROMPT) else ""), 64, h - 72, 32, INK)


def scr_reel(ctx, w, h, t):
    """The finished reel: cartoon shop, the uncle, and the offer sticker."""
    ctx.save()
    ctx.scale(w / W, w / W)
    ctx.translate(0, -360)
    shop(ctx)
    uncle(ctx, 540 + 20 * math.sin(t * 4), 840, 0.62, t, "wave", "show", "happy", (0, 0), 0.06 * math.sin(t * 5))
    counter(ctx)
    ctx.restore()
    if t >= T_OFFER - 0.1:
        q = pop(t, T_OFFER - 0.1)
        ctx.save()
        ctx.translate(w * 0.78, h * 0.26)
        ctx.rotate(0.2)
        ctx.scale(q, q)
        sh.orb(ctx, 0, 0, 92, 92, (0.95, 0.22, 0.22), edge=3)
        text(ctx, "50%", 0, -14, 64, WHITE)
        text(ctx, "OFF", 0, 40, 40, GOLD)
        ctx.restore()
    sh.box(ctx, 30, h - 36, w - 60, 10, 5, (0.3, 0.3, 0.3), edge=0)            # play bar
    sh.box(ctx, 30, h - 36, (w - 60) * ((t * 0.2) % 1), 10, 5, (0.95, 0.25, 0.3), edge=0)


# ---------------------------------------------------------------- scenes
def s01_call(ctx, t):
    shop(ctx)
    ctx.save()
    zoom(ctx, 1.0 + 0.05 * ease(clamp(t / 3)), 540, 900)
    uncle(ctx, 540, 820, 0.66, t, "down", "cup", "happy", (0.3, 0.3))
    sh.box(ctx, 612, 850, 44, 84, 8, (0.10, 0.10, 0.14), edge=2)              # phone in hand
    sh.box(ctx, 617, 856, 34, 72, 5, (0.30, 0.75, 1.0), edge=0)
    counter(ctx)
    ctx.restore()
    _hook(ctx, t)
    label(ctx)


def _hook(ctx, t):
    until = S[1] - 0.15
    if t < until:
        a = clamp((until - t) / 0.3)
        ctx.push_group()
        sh.soft(ctx, 540, 330, 640, 200, (0.10, 0.02, 0.02), 0.7)
        rupee(ctx, "₹5,000 YA ₹100?", 540, 280, 112, GOLD, INK, 18)
        text(ctx, "AGENCY vs AI HACK GUY", 540, 404, 84, WHITE, INK, 14)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


def s02_rate(ctx, t):
    shop(ctx)
    uncle(ctx, 300, 820, 0.62, t, "down", "down", "happy" if t < T_PAANCH else "wow", (0.9, 0))
    counter(ctx, 80, 560)
    agent(ctx, 790, 880, 0.66, t, "down", "show", "happy", (-0.8, 0), legs=True, talk=R.loud(t) * 0.6)
    q = pop(t, T_PAANCH - 0.1)
    if q:
        ctx.save()
        ctx.translate(560, 520)
        ctx.scale(q, q)
        bill(ctx, 0, 0, t)
        ctx.restore()
    label(ctx)


def s03_budget(ctx, t):
    shop(ctx)
    tint(ctx, (0.05, 0.05, 0.15), 0.35)
    uncle(ctx, 540, 800, 0.86, t, "cup", "down", "sus", (0, 0.8), tilt=-0.06)
    q = pop(t, T_BUDGET - 0.1)
    if q:
        bubble(ctx, 250, 330, 580, 116, (0.10, 0.08, 0.22), q, "BUDGET NAHI", 78, (1, 0.4, 0.4))
    label(ctx)


def s04_entry(ctx, t):
    shop(ctx)
    uncle(ctx, 210, 820, 0.56, t, "down", "down", "sus", (0.9, 0))
    counter(ctx, 40, 400)
    agent(ctx, 520, 860, 0.60, t, "down", "down", "happy", (0.9, 0), legs=True)
    up = ease(clamp((t - T_HANS3 + 0.2) / 0.7))
    tint(ctx, (0.02, 0.02, 0.08), 0.35 * (1 - up))
    sh.soft(ctx, 870, 1000, 300 * (0.3 + 0.7 * up), 600, (1, 0.92, 0.6), 0.45 * up)
    hero(ctx, 870, 980 - 120 * up, 0.62, t, "down", "down", "happy", (-0.8, 0), legs=up > 0.5)
    label(ctx)


def s05_two(ctx, t):
    burst(ctx, (0.10, 0.20, 0.50), (0.18, 0.34, 0.74), t)
    hero(ctx, 540, 960, 0.84, t, "down", "show", "happy", (0, 0), tilt=0.03)
    q = pop(t, T_DO4 - 0.1)
    if q:
        photos(ctx, 800, 760, q)
        bubble(ctx, 240, 300, 600, 116, (0.97, 0.97, 1.0), q, "SIRF 2 PHOTO", 78, INK)
    label(ctx)


def s06_laugh(ctx, t):
    burst(ctx, (0.30, 0.30, 0.36), (0.44, 0.44, 0.52), t)
    lol = t >= T_HANSA - 0.1
    agent(ctx, 540 + (5 * math.sin(t * 30) if lol else 0), 960, 0.86, t, "down", "down", "happy", (0, 0), tilt=0.05 * math.sin(t * 16) if lol else 0,
          talk=0.8 * abs(math.sin(t * 13)) if lol else 0)
    q = pop(t, T_KYA5 - 0.1)
    if q:
        bubble(ctx, 120, 300, 840, 116, (0.97, 0.97, 1.0), q, "2 PHOTO SE KYA BANEGA?", 64, INK)
    label(ctx)


def s07_prompt(ctx, t):
    hg.blueprint(ctx, t)
    sh.soft(ctx, 540, 760, 700, 600, (0.2, 0.4, 1.0), 0.25)
    laptop(ctx, 540, 760, 820, t, scr_prompt)
    label(ctx)


def s08_ready(ctx, t):
    hg.blueprint(ctx, t)
    toon = t >= T_TOON - 0.1
    laptop(ctx, 540, 760, 820, t, scr_reel if toon else scr_prompt)
    if toon and t < T_TOON + 0.3:
        tint(ctx, (1, 1, 1), 0.8 * (1 - (t - T_TOON + 0.1) / 0.4))
    q = pop(t, T_TAIYAAR - 0.1)
    if q:
        bubble(ctx, 270, 1210, 540, 110, (0.12, 0.62, 0.36), q, "REEL READY", 74, WHITE)
        confetti(ctx, t, T_TAIYAAR, 540, 700, 3, 60)
    label(ctx)


def s09_clock(ctx, t):
    burst(ctx, (0.54, 0.24, 0.10), (0.86, 0.50, 0.16), t)
    clock(ctx, 540, 760, 230, t * 3)
    q = pop(t, T_DAS - 0.1)
    if q:
        bubble(ctx, 300, 1130, 480, 130, (0.10, 0.08, 0.22), q, "10 MIN", 100, GOLD)
    label(ctx)


def s10_hundred(ctx, t):
    shop(ctx)
    uncle(ctx, 300, 820, 0.62, t, "down", "down", "happy" if t >= T_SAU9 else "sus", (0.9, 0))
    counter(ctx, 80, 560)
    hero(ctx, 800, 880, 0.64, t, "down", "point", "happy", (-0.8, 0), legs=True)
    cut = ease(clamp((t - T_SAU9 + 0.4) / 0.3))
    if t < T_SAU9 + 0.2:
        bill(ctx, 540, 500, t, cut)
    else:
        coin(ctx, 540, 500, 190, t)
        confetti(ctx, t, T_SAU9 + 0.2, 540, 500, 4, 60)
    label(ctx)


def s11_silent(ctx, t):
    shop(ctx)
    agent(ctx, 300, 860, 0.64, t, "down", "down", "wow", (0.9, 0), legs=True)
    on = t >= T_HEAD - 0.2
    hero(ctx, 790, 880, 0.64, t, "up" if on else "down", "up" if on else "down", "happy", (-0.3, 0), legs=True)
    if on:
        for d in (-1, 1):
            sh.soft(ctx, 790 + d * 77, 883, 40, 50, CYAN, 0.8 * clamp((t - T_HEAD + 0.2) / 0.3))
    q = pop(t, T_CHUP - 0.1)
    if q:
        bubble(ctx, 120, 330, 380, 104, (0.10, 0.08, 0.22), q, "...", 80, WHITE)
    label(ctx)


def s12_exit(ctx, t):
    shop(ctx)
    agent(ctx, 260, 860, 0.62, t, "down", "down", "wow", (0.9, 0), legs=True)
    walk = ease(clamp((t - T_SMART) / 1.6))
    hero(ctx, 720 + 500 * walk, 880, 0.66, t, "down", "wave" if walk < 0.2 else "down", "happy", (-0.9, 0), legs=True, swing=0.6,
         kick=0.5 * math.sin(t * 8) if walk > 0 else 0)
    q = pop(t, T_MEHNGA - 0.1)
    if q:
        bubble(ctx, 110, 290, 860, 116, (0.10, 0.08, 0.22), q, "MEHNGA NAHI, SMART", 76, GOLD)
    label(ctx)


def s13_brand(ctx, t):
    burst(ctx, (0.08, 0.14, 0.42), (0.16, 0.30, 0.70), t)
    hero(ctx, 540, 1000, 0.80, t, "down", "point", "happy", (0, -0.3), tilt=0.03)
    b = pop(t, T_HACK - 0.15, 0.45)
    if b:
        ctx.save()
        ctx.translate(540, 360)
        ctx.scale(b, b)
        sh.soft(ctx, 0, 0, 520, 200, CYAN, 0.4)
        sh.box(ctx, -420, -110, 840, 220, 50, (0.06, 0.06, 0.14), edge=4)
        sh.orb(ctx, -300, 0, 70, 70, (0.14, 0.70, 0.40), edge=2)
        text(ctx, "</>", -300, 0, 62, WHITE)
        text(ctx, "AI HACK GUY", 70, 0, 104, GOLD, INK, 10)
        ctx.restore()
        confetti(ctx, t, T_HACK, 540, 400, 8, 60)
    label(ctx)


def s14_ad(ctx, t):
    burst(ctx, (0.06, 0.44, 0.28), (0.14, 0.64, 0.38), t)
    uncle(ctx, 260, 1000, 0.62, t, "down", "wave", "happy", (0.6, -0.2))
    hero(ctx, 790, 1000, 0.66, t, "down", "point", "happy", (-0.4, -0.6), tilt=0.03)
    q = pop(t, T_SAU13 - 0.1, 0.4)
    if q:
        coin(ctx, 540, 600 - 380 * (1 - q), 190, t)
    b = pop(t, T_LINK - 0.1)
    if b:
        bubble(ctx, 260, 300, 560, 112, (0.97, 0.97, 1.0), b, "LINK IN BIO", 70, INK)
    confetti(ctx, t, T_SAU13, 540, 600, 9, 60)
    label(ctx)


R.scenes = [s01_call, s02_rate, s03_budget, s04_entry, s05_two, s06_laugh, s07_prompt, s08_ready, s09_clock, s10_hundred,
            s11_silent, s12_exit, s13_brand, s14_ad]
R.sfx = [("pop", 0.05), ("thud", T_PAANCH), ("thud", T_BUDGET), ("whoosh", T_HANS3), ("pop", T_DO4), ("pop", T_KYA5),
         ("pop", T_PROMPT), ("ding", T_TOON), ("pop", T_OFFER), ("ding", T_DAS), ("cash", T_SAU9), ("pop", T_CHUP),
         ("ding", T_MEHNGA), ("cash", T_HACK), ("cash", T_SAU13), ("pop", T_LINK)]

if __name__ == "__main__":
    R.main([0.5, T_PAANCH + 0.5, T_BUDGET + 0.4, T_HANS3 + 0.8, T_DO4 + 0.4, T_KYA5 + 0.4, T_PROMPT + 0.4, T_OFFER + 0.5,
            T_DAS + 0.4, T_SAU9 + 0.6, T_HEAD + 0.4, T_MEHNGA + 0.6, T_HACK + 0.5, T_LINK + 0.5], None, 69)
