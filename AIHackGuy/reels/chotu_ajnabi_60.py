"""AI Hack Guy - "Chotu Aur Ajnabi" (~60 s, 15 scenes, suspense + surprise + own ad). Kaalpanik kahani, labelled on every frame.

A stranger in a hoodie drinks chai at Chotu's empty thela, takes his photo and leaves without paying. Chotu is angry all
night. Next morning a crowd stands at the thela: everyone shows his cartoon reel on their phone. The stranger steps out of
the crowd - the chai money was this reel - and he is AI Hack Guy. Ad: the same reel for your shop, 100 rupees, link in bio.
No income or sales numbers anywhere.

Usage:  python reels/chotu_ajnabi_60.py [--preview]
"""
import math
import os
import sys

import cairo

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _BASE)
sys.path.insert(0, os.path.join(_BASE, "reels"))
import hackguy as hg  # noqa: E402
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, ease_out_back, guy, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, coin, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
import chotu_ep01 as ep  # noqa: E402
from chotu_ep01 import chotu, label, prompt_box, street, thela_back, thela_front, walker  # noqa: E402
from studio import Reel, W, H  # noqa: E402


def _w(s):
    return [tuple(p.split("|")) for p in s.split()]


LINES = [_w(s) for s in (
    "छोटू|CHOTU के|KE ठेले|THELE पर|PAR तीन|TEEN दिन|DIN से,|SE, एक|EK भी|BHI ग्राहक|GRAAHAK नहीं|NAHI आया|AAYA था।|THA.",
    "चौथे|CHAUTHE दिन|DIN एक|EK हुडी|HOODIE वाला|WAALA लड़का|LADKA आया,|AAYA, और|AUR चुपचाप|CHUPCHAAP चाय|CHAI पीने|PEENE लगा।|LAGA.",
    "चाय|CHAI खत्म|KHATAM हुई|HUI तो|TO बोला,|BOLA, क्या|KYA मैं|MAIN तुम्हारी|TUMHARI एक|EK फोटो|PHOTO ले|LE लूं।|LOON.",
    "छोटू|CHOTU ने|NE फोटो|PHOTO खिंचवाई,|KHINCHWAAI, तो|TO लड़का|LADKA बिना|BINA पैसे|PAISE दिए|DIYE चला|CHALA गया।|GAYA.",
    "छोटू|CHOTU को|KO बहुत|BAHUT गुस्सा|GUSSA आया,|AAYA, उसे|USE लगा|LAGA आज|AAJ तो|TO धोखा|DHOKHA हो|HO गया।|GAYA.",
    "पूरी|POORI रात|RAAT वो|WO सोचता|SOCHTA रहा,|RAHA, कि|KI वो|WO लड़का|LADKA आखिर|AAKHIR था|THA कौन।|KAUN.",
    "अगली|AGLI सुबह|SUBAH ठेले|THELE पर|PAR पहुंचा,|PAHUNCHA, तो|TO सामने|SAAMNE बड़ी|BADI भीड़|BHEED लगी|LAGI थी।|THI.",
    "सब|SAB लोग|LOG फोन|PHONE देखकर,|DEKHKAR, उसी|USI की|KI तरफ|TARAF इशारा|ISHAARA कर|KAR रहे|RAHE थे।|THE.",
    "छोटू|CHOTU ने|NE झांककर|JHAANKKAR देखा,|DEKHA, तो|TO फोन|PHONE में|MEIN उसका|USKA खुद|KHUD का|KA कार्टून|CARTOON नाच|NAACH रहा|RAHA था।|THA.",
    "नीचे|NEECHE लिखा|LIKHA था|THA छोटू|CHOTU की|KI चाय,|CHAI, मोहल्ले|MOHALLE की|KI सबसे|SABSE कड़क|KADAK चाय।|CHAI.",
    "तभी|TABHI भीड़|BHEED में|MEIN से|SE वही|WAHI हुडी|HOODIE वाला|WAALA लड़का|LADKA निकला,|NIKLA, और|AUR मुस्कुराया।|MUSKURAAYA.",
    "बोला|BOLA कल|KAL की|KI चाय|CHAI का|KA पैसा,|PAISA, ये|YE रील|REEL थी।|THI.",
    "पूछा|POOCHHA ये|YE कैसे|KAISE किया,|KIYA, तो|TO बोला|BOLA बस|BAS एक|EK फोटो|PHOTO और|AUR एक|EK एआई|AI प्रॉम्प्ट।|PROMPT.",
    "वो|WO हुडी|HOODIE वाला|WAALA लड़का|LADKA मैं|MAIN ही|HI हूं,|HOON, एआई|AI हैक|HACK गाय।|GUY.",
    "अपनी|APNI दुकान|DUKAAN की|KI ऐसी|AISI रील|REEL बस|BAS सौ|SAU रुपये|RUPAYE में,|MEIN, लिंक|LINK बायो|BIO में|MEIN है।|HAI.",
)]
R = Reel("chotu_ajnabi_60", LINES, {"TEEN", "GRAAHAK", "HOODIE", "LADKA", "PHOTO", "PAISE", "GUSSA", "DHOKHA", "KAUN", "BHEED", "PHONE",
                                   "ISHAARA", "CARTOON", "NAACH", "KADAK", "NIKLA", "MUSKURAAYA", "PAISA", "REEL", "AI", "PROMPT",
                                   "HACK", "GUY", "SAU", "RUPAYE", "LINK", "BIO"})
cue, S = R.cue, R.start
T_GRAAHAK = cue(0, "GRAAHAK")
T_HOODIE, T_CHAI1 = cue(1, "HOODIE"), cue(1, "CHAI")
T_KYA, T_PHOTO1 = cue(2, "KYA"), cue(2, "PHOTO")
T_KHINCH, T_PAISE, T_CHALA = cue(3, "KHINCHWAAI"), cue(3, "PAISE"), cue(3, "CHALA")
T_GUSSA, T_DHOKHA = cue(4, "GUSSA"), cue(4, "DHOKHA")
T_KAUN = cue(5, "KAUN")
T_BHEED = cue(6, "BHEED")
T_PHONE, T_ISHAARA = cue(7, "PHONE"), cue(7, "ISHAARA")
T_JHAANK, T_TOON = cue(8, "JHAANKKAR"), cue(8, "CARTOON")
T_CHOTU9, T_KADAK = cue(9, "CHOTU"), cue(9, "KADAK")
T_HOOD10, T_NIKLA, T_MUSK = cue(10, "HOODIE"), cue(10, "NIKLA"), cue(10, "MUSKURAAYA")
T_REEL11 = cue(11, "REEL")
T_KAISE, T_PHOTO12, T_AI12 = cue(12, "KAISE"), cue(12, "PHOTO"), cue(12, "AI")
T_MAIN, T_HACK = cue(13, "MAIN"), cue(13, "HACK")
T_SAU, T_LINK = cue(14, "SAU"), cue(14, "LINK")
HOOD = "blue"


# ---------------------------------------------------------------- helpers
def stranger(ctx, x, y, s, t, left="down", right="down", mood="happy", look=(0, 0), reveal=0.0, legs=True, swing=0.0, tilt=0.0, talk=0.0):
    """AI Bhaiya as a dark mystery figure; reveal 0..1 brings his colours back."""
    ctx.push_group()
    guy(ctx, x, y, s, t, HOOD, left, right, mood, talk, look, tilt, legs=legs, swing=swing)
    if reveal < 1:
        ctx.set_operator(cairo.OPERATOR_ATOP)
        ctx.set_source_rgba(0.05, 0.04, 0.10, 0.94 * (1 - reveal))
        ctx.paint()
        ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()
    if reveal < 1:                                             # only the headphones glow
        for d in (-1, 1):
            sh.soft(ctx, x + d * 120 * s, y + 4 * s, 26 * s, 40 * s, CYAN, 0.85 * (1 - reveal))


def glass(ctx, x, y):
    """Chai glass held in a 'cup' hand."""
    sh.form(ctx, [(x - 22, y - 30), (x + 22, y - 30), (x + 16, y + 26), (x - 16, y + 26)], (0.86, 0.90, 0.94), [(x, y + 6, 16, 16, (0.72, 0.42, 0.20), 0.9)], edge=2, k=0.02)


def tint(ctx, c, a):
    ctx.set_source_rgba(*c, a)
    ctx.paint()


def morning(ctx):
    street(ctx)
    tint(ctx, (1.0, 0.86, 0.55), 0.22)


def night(ctx, t):
    street(ctx)
    tint(ctx, (0.02, 0.03, 0.14), 0.62)
    sh.soft(ctx, 820, 330, 160, 160, (0.8, 0.85, 1), 0.5)
    sh.orb(ctx, 820, 330, 70, 70, (0.95, 0.95, 0.88), edge=0, shine=0.2)


def flash(ctx, t, at, d=0.35):
    if at <= t < at + d:
        tint(ctx, (1, 1, 1), 0.9 * (1 - (t - at) / d))


BACK = [(150, "man", "teal", 0.9), (295, "girl", "pink", 0.6), (785, "uncle", "kurta", -0.7), (930, "man2", "mustard", -0.9)]
FRONT = [(105, "man2", "olive", 0.9), (975, "girl", "teal", -0.9)]


def folk(ctx, x, y, s, t, who, col, look, phone=False, k=0, mood="happy"):
    """A townsperson; phone=True raises the arm on Chotu's side. Returns where the phone goes (drawn later, on top)."""
    side = 1 if look > 0 else -1                               # Chotu's side
    arm = "wave" if phone else "down"
    arms = ("down", arm) if side > 0 else (arm, "down")
    guy(ctx, x, y + 3 * math.sin(t * 3 + k), s, t, col, arms[0], arms[1], mood, 0.0, (look, 0), 0.02 * math.sin(t * 2 + k), legs=True, who=who)
    return (x + side * s * 300, y + s * 60, s) if phone else None


def held_phone(ctx, px, py, s=0.5, q=1.0):
    ctx.save()
    ctx.translate(px, py)
    ctx.scale(s / 0.75, s / 0.75)
    ctx.translate(-px, -py + 30)
    sh.soft(ctx, px, py, 70, 90, (1, 0.8, 0.4), 0.5 * q)
    sh.box(ctx, px - 30, py - 50, 60, 100, 10, (0.10, 0.10, 0.14), edge=2)
    sh.box(ctx, px - 25, py - 45, 50, 90, 7, (0.98, 0.66, 0.24), edge=0)
    sh.orb(ctx, px, py - 10, 14, 14, hg.CHOTU_SKIN, edge=0, shine=0)
    sh.box(ctx, px - 14, py + 4, 28, 22, 4, (0.62, 0.20, 0.20), edge=0)
    ctx.restore()


def crowd_back(ctx, t, phones=False, gap=False):
    """Behind the counter, either side of Chotu (draw before thela_front)."""
    spots = []
    for k, (x, who, col, look) in enumerate(BACK):
        if gap and k == 2:
            continue
        spots.append(folk(ctx, x, 880, 0.5, t, who, col, look, phones and t >= T_PHONE - 0.1 + 0.08 * k, k))
    for p in spots:
        if p:
            held_phone(ctx, *p)


def crowd(ctx, t, phones=False, gap=False):
    """Front row at the screen edges (draw after thela_front)."""
    spots = [folk(ctx, x, 1040, 0.6, t, who, col, look, phones and t >= T_PHONE + 0.2 + 0.08 * k, k + 4) for k, (x, who, col, look) in enumerate(FRONT)]
    for p in spots:
        if p:
            held_phone(ctx, *p)


def passer(ctx, x, y, s, t, who, col, k):
    guy(ctx, x, y + 6 * abs(math.sin(t * 8 + k)), s, t, col, "down", "down", "happy", 0.0, (1 if k % 2 == 0 else -1, 0), legs=True,
        kick=0.6 * math.sin(t * 8 + k), who=who)


def dance_screen(ctx, t, cartoon):
    """Phone screen with Chotu's cartoon dancing (replaces the still screen of Ep 1)."""
    burst(ctx, (0.96, 0.62, 0.18), (1.0, 0.84, 0.40), t, cy=420)
    q = math.sin(t * 7)
    chotu(ctx, 300 + 30 * q, 360 - 20 * abs(q), 0.95, t, "wave", "show" if q > 0 else "wave", "happy", 0.0, (0, 0), tilt=0.12 * q, swing=1.0)


def phone_dance(ctx, x, y, w, t, rot=0.0, caption=None):
    old = ep.screen_chotu
    ep.screen_chotu = dance_screen
    try:
        ep.phone(ctx, x, y, w, t, True, 0.0, rot)
    finally:
        ep.screen_chotu = old


def thought(ctx, t, x, y, q):
    if q <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(q, q)
    for dx, dy, r in ((-210, 250, 20), (-170, 190, 32)):
        sh.orb(ctx, dx, dy, r, r, (0.95, 0.95, 1.0), edge=2, shine=0.2)
    for dx, dy, r in ((-90, 0, 120), (60, -40, 140), (170, 40, 110), (20, 80, 130)):
        sh.orb(ctx, dx, dy, r, r * 0.85, (0.95, 0.95, 1.0), edge=0, shine=0.1)
    ctx.restore()
    stranger(ctx, x + 20 * q, y + 10, 0.26 * q, t, legs=False)
    for k, (dx, dy) in enumerate(((-150, -20), (170, -60))):
        text(ctx, "?", x + dx, y + dy + 8 * math.sin(t * 5 + k), 110, (0.98, 0.30, 0.30), INK, 10)


# ---------------------------------------------------------------- scenes (one per line)
def s01_khaali(ctx, t):
    street(ctx)
    for k, (sp, x0, who, col) in enumerate(((150, -200, "man", "teal"), (-130, 1250, "uncle", "kurta"), (170, -760, "girl", "pink"))):
        passer(ctx, x0 + sp * t, 690 + 10 * k, 0.42, t, who, col, k)
    thela_back(ctx)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp(t / 3.5)), 540, 900)
    chotu(ctx, 540, 860, 0.62, t, "down", "cup", "sus", 0.0, (0.3, 0.7), tilt=-0.04)
    thela_front(ctx, t)
    ctx.restore()
    day = 1 + min(2, int(t / max(0.5, (T_GRAAHAK - 0.2) / 3)))  # day card flips 1 -> 2 -> 3
    sh.box(ctx, 800, 470, 200, 150, 22, (0.97, 0.96, 0.92), edge=3)
    sh.box(ctx, 800, 470, 200, 46, 22, (0.86, 0.22, 0.20), edge=0)
    text(ctx, "DIN", 900, 494, 34, WHITE)
    text(ctx, str(day), 900, 570, 80, INK)
    hook(ctx, t, "3 DIN, 0 GRAAHAK", "PHIR AAYA EK AJNABI...", S[1] - 0.15)
    label(ctx)


def s02_ajnabi(ctx, t):
    street(ctx)
    thela_back(ctx)
    chotu(ctx, 380, 860, 0.62, t, "down", "down", "sus" if t < T_HOODIE else "wow", 0.0, (0.9, 0))
    thela_front(ctx, t)
    q = ease(clamp((t - S[1]) / 1.6))
    sip = t >= T_CHAI1 - 0.1
    stranger(ctx, 1250 - 450 * q, 940, 0.62, t, "down", "cup" if sip else "down", "happy", (-0.8, 0), swing=0 if sip else 0.6)
    if sip:
        glass(ctx, 1250 - 450 * q + 100, 1060)
    label(ctx)


def s03_photo_maanga(ctx, t):
    street(ctx)
    thela_back(ctx)
    chotu(ctx, 380, 860, 0.62, t, "down", "down", "sus", 0.0, (0.9, 0))
    thela_front(ctx, t)
    show = t >= T_KYA - 0.1
    stranger(ctx, 800, 940, 0.62, t, "down", "show" if show else "cup", "happy", (-0.8, 0))
    if show:
        sh.soft(ctx, 1030, 1030, 70, 90, (0.3, 0.8, 1), 0.5)
        sh.box(ctx, 1002, 980, 56, 96, 10, (0.10, 0.10, 0.14), edge=2)
        sh.box(ctx, 1007, 986, 46, 84, 7, (0.25, 0.75, 1.0), edge=0)
    else:
        glass(ctx, 900, 1060)
    b = pop(t, T_PHOTO1 - 0.1)
    if b:
        bubble(ctx, 380, 330, 560, 112, (0.97, 0.97, 1.0), b, "EK PHOTO LOON?", 64, INK)
    label(ctx)


def s04_bina_paise(ctx, t):
    street(ctx)
    thela_back(ctx)
    gone = t >= T_CHALA - 0.2
    chotu(ctx, 380, 860, 0.62, t, "down", "point" if t >= T_PAISE else "down", "wow" if t >= T_PAISE else "happy", 0.0, (0.9, 0))
    thela_front(ctx, t)
    walk = ease(clamp((t - T_CHALA + 0.2) / 1.4))
    stranger(ctx, 800 + 560 * walk, 940, 0.62, t, "down", "down", "happy", (0.8, 0), swing=0.7 if gone else 0)
    flash(ctx, t, T_KHINCH)
    b = pop(t, T_PAISE - 0.1)
    if b:
        bubble(ctx, 170, 330, 740, 112, (0.86, 0.20, 0.18), b, "PAISE TO DE JAO!", 66, WHITE)
    label(ctx)


def s05_gussa(ctx, t):
    burst(ctx, (0.50, 0.08, 0.08), (0.80, 0.18, 0.12), t)
    j = 6 * math.sin(t * 40) if t >= T_GUSSA else 0
    chotu(ctx, 540 + j, 900, 0.86, t, "down", "down", "sus", 0.0, (0, 0.3), tilt=0.03 * math.sin(t * 30))
    for k in range(4):                                         # steam from the head
        u = (t * 1.3 + k * 0.25) % 1.0
        for d in (-1, 1):
            sh.soft(ctx, 540 + d * (110 + 40 * u), 700 - 160 * u, 30 + 20 * u, 26 + 14 * u, WHITE, 0.6 * (1 - u))
    b = pop(t, T_DHOKHA - 0.1)
    if b:
        bubble(ctx, 270, 330, 540, 130, (0.10, 0.08, 0.22), b, "DHOKHA!", 92, (1, 0.35, 0.3))
    label(ctx)


def s06_raat(ctx, t):
    night(ctx, t)
    thela_back(ctx)
    chotu(ctx, 540, 860, 0.62, t, "down", "cup", "sus", 0.0, (0.5, -0.8), tilt=0.04)
    thela_front(ctx, t)
    tint(ctx, (0.02, 0.03, 0.14), 0.25)
    thought(ctx, t, 640, 420, pop(t, S[5] + 0.4, 0.5))
    b = pop(t, T_KAUN - 0.1)
    if b:
        bubble(ctx, 300, 640, 480, 110, (0.97, 0.97, 1.0), b, "KAUN THA?", 70, INK)
    label(ctx)


def s07_bheed(ctx, t):
    morning(ctx)
    thela_back(ctx)
    w = ease(clamp((t - S[6]) / 1.4))
    chotu(ctx, 540, 860, 0.62, t, "down", "down", "wow" if t >= T_BHEED - 0.1 else "happy", 0.0, (0, 0.4))
    if t >= T_BHEED - 0.4:
        crowd_back(ctx, t)
    thela_front(ctx, t)
    if t >= T_BHEED - 0.4:
        crowd(ctx, t)
    if t < T_BHEED - 0.4:                                      # Chotu walking in, before the crowd is seen
        tint(ctx, (1, 1, 1), 0.0)
    b = pop(t, T_BHEED - 0.05)
    if b:
        bubble(ctx, 240, 330, 600, 120, (0.98, 0.86, 0.30), b, "ITNI BHEED?!", 78, INK)
    flash(ctx, t, T_BHEED - 0.4, 0.3)
    _ = w
    label(ctx)


def s08_ishaara(ctx, t):
    morning(ctx)
    thela_back(ctx)
    chotu(ctx, 540, 860, 0.62, t, "down", "down", "wow", 0.0, (0, 0.5))
    crowd_back(ctx, t, phones=True)
    thela_front(ctx, t)
    crowd(ctx, t, phones=True)
    if t >= T_ISHAARA - 0.1:                                   # spotlight on Chotu
        u = min(1.0, pop(t, T_ISHAARA - 0.1))
        sh.soft(ctx, 540, 900, 260 * u, 300 * u, (1, 0.92, 0.6), 0.45 * u)
    label(ctx)


def s09_cartoon(ctx, t):
    burst(ctx, (0.54, 0.24, 0.10), (0.86, 0.50, 0.16), t)
    toon = t >= T_TOON - 0.1
    zoom_in = ease(clamp((t - T_JHAANK) / 0.8))
    if toon:
        phone_dance(ctx, 540, 800, 420 + 80 * zoom_in, t, -0.03)
        confetti(ctx, t, T_TOON - 0.1, 540, 700, 5, 50)
    else:
        ep.phone(ctx, 540, 800, 420 + 80 * zoom_in, t, False, 0.0, -0.03)
        tint(ctx, (0, 0, 0), 0.0)
    label(ctx)


def s10_kadak(ctx, t):
    burst(ctx, (0.54, 0.24, 0.10), (0.86, 0.50, 0.16), t)
    phone_dance(ctx, 540, 820, 460, t, 0.03)
    b1 = pop(t, T_CHOTU9 - 0.1)
    if b1:
        bubble(ctx, 210, 260, 660, 120, (0.10, 0.08, 0.22), b1, "CHOTU KI CHAI", 80, GOLD)
    b2 = pop(t, T_KADAK - 0.1)
    if b2:
        bubble(ctx, 120, 1250, 840, 104, (0.86, 0.20, 0.18), b2, "MOHALLE KI SABSE KADAK", 58, WHITE)
    label(ctx)


def s11_reveal(ctx, t):
    morning(ctx)
    thela_back(ctx)
    chotu(ctx, 330, 860, 0.62, t, "down", "down", "wow", 0.0, (0.9, 0.2))
    crowd_back(ctx, t, gap=True)
    thela_front(ctx, t)
    crowd(ctx, t, gap=True)
    up = ease(clamp((t - T_HOOD10) / 1.0))
    rv = ease(clamp((t - T_NIKLA) / 0.6))
    if rv > 0:
        sh.soft(ctx, 720, 1100, 380 * rv, 520 * rv, (1, 0.9, 0.5), 0.6 * rv)
    stranger(ctx, 720, 1200 - 130 * up, 0.68, t, "down", "wave" if t >= T_MUSK - 0.1 else "down", "happy", (-0.8, 0), reveal=rv, legs=True)
    if rv > 0:
        confetti(ctx, t, T_NIKLA, 720, 900, 6, 60)
    b = pop(t, T_NIKLA - 0.05)
    if b:
        bubble(ctx, 200, 330, 680, 120, (0.98, 0.86, 0.30), b, "WAHI AJNABI!", 82, INK)
    label(ctx)


def s12_paisa(ctx, t):
    burst(ctx, (0.08, 0.40, 0.56), (0.12, 0.56, 0.70), t)
    chotu(ctx, 260, 1000, 0.62, t, "down", "down", "wow", 0.0, (0.9, -0.2))
    guy(ctx, 780, 1000, 0.68, t, HOOD, "down", "cup", "happy", R.loud(t) * 0.6, (-0.7, 0), tilt=0.03)
    glass(ctx, 892, 1110)
    b = pop(t, T_REEL11 - 0.1)
    if b:
        bubble(ctx, 120, 300, 840, 120, (0.97, 0.97, 1.0), b, "1 CHAI = 1 REEL", 84, INK)
    label(ctx)


def s13_hack(ctx, t):
    hg.blueprint(ctx, t)
    sh.soft(ctx, 540, 760, 700, 700, (0.2, 0.4, 1.0), 0.25)
    toon = t >= T_AI12
    fl = clamp(1 - (t - T_PHOTO12) / 0.35) if t >= T_PHOTO12 else 0.0
    if toon:
        fl = max(fl, clamp(1 - (t - T_AI12) / 0.3))
    ep.phone(ctx, 540, 720, 480, t, toon, fl, -0.03)
    prompt_box(ctx, t, T_PHOTO12 + 0.1)
    if toon:
        confetti(ctx, t, T_AI12, 540, 700, 7, 50)
    label(ctx)


def s14_main_hoon(ctx, t):
    burst(ctx, (0.08, 0.14, 0.42), (0.16, 0.30, 0.70), t)
    guy(ctx, 540, 1000, 0.80, t, HOOD, "down", "point", "happy", R.loud(t) * 0.6, (0, -0.3), tilt=0.03)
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


def s15_ad(ctx, t):
    burst(ctx, (0.06, 0.44, 0.28), (0.14, 0.64, 0.38), t)
    chotu(ctx, 260, 1000, 0.62, t, "down", "wave", "happy", 0.0, (0.6, -0.2), swing=0.6)
    guy(ctx, 790, 1000, 0.66, t, HOOD, "down", "point", "happy", R.loud(t) * 0.6, (-0.4, -0.6), tilt=0.03)
    q = pop(t, T_SAU - 0.1, 0.4)
    if q:
        coin(ctx, 540, 600 - 380 * (1 - q), 190, t)
    b = pop(t, T_LINK - 0.1)
    if b:
        bubble(ctx, 260, 300, 560, 112, (0.97, 0.97, 1.0), b, "LINK IN BIO", 70, INK)
    confetti(ctx, t, T_SAU, 540, 600, 9, 60)
    label(ctx)


R.scenes = [s01_khaali, s02_ajnabi, s03_photo_maanga, s04_bina_paise, s05_gussa, s06_raat, s07_bheed, s08_ishaara,
            s09_cartoon, s10_kadak, s11_reveal, s12_paisa, s13_hack, s14_main_hoon, s15_ad]
R.sfx = [("pop", 0.05), ("thud", T_GRAAHAK), ("whoosh", T_HOODIE - 0.2), ("pop", T_PHOTO1), ("ding", T_KHINCH), ("thud", T_PAISE),
         ("thud", T_GUSSA), ("pop", T_DHOKHA), ("pop", T_KAUN), ("ding", T_BHEED), ("pop", T_PHONE), ("ding", T_TOON),
         ("pop", T_KADAK), ("ding", T_NIKLA), ("cash", T_REEL11), ("ding", T_AI12), ("cash", T_HACK), ("cash", T_SAU), ("pop", T_LINK)]

if __name__ == "__main__":
    R.main([0.6, T_HOODIE + 1.0, T_PHOTO1 + 0.3, T_PAISE + 0.3, T_DHOKHA + 0.4, T_KAUN + 0.4, T_BHEED + 0.4, T_ISHAARA + 0.4,
            T_TOON + 0.4, T_KADAK + 0.4, T_NIKLA + 0.7, T_REEL11 + 0.3, T_AI12 + 0.5, T_HACK + 0.5, T_LINK + 0.5, R.dur - 0.5], None, 68)
