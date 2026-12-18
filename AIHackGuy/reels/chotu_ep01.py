"""AI Hack Guy series "Chotu Ki AI Dukaan" Ep 1 (~28 s, 6 scenes) - Kaalpanik kahani (fictional, labelled on every frame).

Chotu runs a chai thela where nobody stops. AI Bhaiya (the hoodie boy) promises to make it shine in 10 days with free AI
tools; Ep 1 hack = photo -> cartoon with one prompt. Teaser: tomorrow the thela gets a name. Service line at the end.
No income claims anywhere in the series.

Usage:  python reels/chotu_ep01.py [--preview]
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
from hackguy import CYAN, GOLD, INK, WHITE, clamp, ease, ease_out_back, guy, mono, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, zoom  # noqa: E402
from reel_dukaan_02 import burst, coin, confetti  # noqa: E402
from client_govind_03 import hook, pop  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("छोटू", "CHOTU"), ("की", "KI"), ("टपरी", "TAPRI"), ("पर", "PAR"), ("रोज", "ROZ"), ("चाय", "CHAI"), ("बनती", "BANTI"), ("है,", "HAI,"),
     ("पर", "PAR"), ("कोई", "KOI"), ("रुकता", "RUKTA"), ("ही", "HI"), ("नहीं।", "NAHI.")],
    [("तभी", "TABHI"), ("एआई", "AI"), ("भैया", "BHAIYA"), ("आए,", "AAYE,"), ("और", "AUR"), ("बोले", "BOLE"), ("दस", "DAS"), ("दिन", "DIN"),
     ("में", "MEIN"), ("दुकान", "DUKAAN"), ("चमका", "CHAMKA"), ("देंगे।", "DENGE.")],
    [("पहले", "PEHLE"), ("छोटू", "CHOTU"), ("की", "KI"), ("फोटो", "PHOTO"), ("ली,", "LI,"), ("और", "AUR"), ("एआई", "AI"), ("से", "SE"),
     ("उसका", "USKA"), ("कार्टून", "CARTOON"), ("बनाया।", "BANAYA.")],
    [("बस", "BAS"), ("एक", "EK"), ("प्रॉम्प्ट", "PROMPT"), ("डाला,", "DAALA,"), ("तो", "TO"), ("छोटू", "CHOTU"), ("खुद", "KHUD"), ("को", "KO"),
     ("देखकर", "DEKHKAR"), ("हंसने", "HANSNE"), ("लगा।", "LAGA.")],
    [("कल", "KAL"), ("इस", "IS"), ("ठेले", "THELE"), ("को,", "KO,"), ("एक", "EK"), ("नया", "NAYA"), ("नाम", "NAAM"), ("मिलेगा।", "MILEGA.")],
    [("अपनी", "APNI"), ("दुकान", "DUKAAN"), ("की", "KI"), ("ऐसी", "AISI"), ("रील", "REEL"), ("बस", "BAS"), ("सौ", "SAU"), ("रुपये", "RUPAYE"),
     ("में,", "MEIN,"), ("लिंक", "LINK"), ("बायो", "BIO"), ("में", "MEIN"), ("है।", "HAI.")],
]
R = Reel("chotu_ep01", LINES, {"CHOTU", "TAPRI", "CHAI", "RUKTA", "NAHI", "AI", "BHAIYA", "DAS", "DIN", "CHAMKA", "PHOTO", "CARTOON",
                              "PROMPT", "HANSNE", "THELE", "NAAM", "REEL", "SAU", "RUPAYE", "LINK", "BIO"})
cue = R.cue
T_KOI = cue(0, "KOI")
T_AI, T_DAS, T_CHAMKA = cue(1, "AI"), cue(1, "DAS"), cue(1, "CHAMKA")
T_PHOTO, T_CARTOON = cue(2, "PHOTO"), cue(2, "CARTOON")
T_PROMPT, T_HANS = cue(3, "PROMPT"), cue(3, "HANSNE")
T_KAL, T_NAAM = cue(4, "KAL"), cue(4, "NAAM")
T_SAU, T_LINK = cue(5, "SAU"), cue(5, "LINK")
HOOD = "blue"                                                  # AI Bhaiya
PROMPT = "make a 3D cartoon of this photo"


def chotu(ctx, x, y, s, t, left="down", right="down", mood="happy", talk=0.0, look=(0, 0), tilt=0.0, legs=False, swing=0.0):
    guy(ctx, x, y, s, t, "chotu", left, right, mood, talk, look, tilt, legs=legs, swing=swing, who="chotu")


def label(ctx):
    """Fiction label, on every frame of the series."""
    sh.box(ctx, 36, 150, 330, 58, 29, (0.06, 0.05, 0.12), edge=0)
    text(ctx, "KAALPANIK KAHANI", 201, 179, 34, (0.85, 0.86, 0.95))


# ---------------------------------------------------------------- the street and the thela
_BG = {}


def _street(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1300)
    for at, c in ((0, (0.16, 0.10, 0.30)), (0.55, (0.62, 0.30, 0.38)), (1, (0.98, 0.62, 0.34))):
        g.add_color_stop_rgb(at, *c)
    ctx.set_source(g)
    ctx.paint()
    sh.soft(ctx, 780, 930, 380, 260, (1, 0.80, 0.45), 0.55)
    sh.orb(ctx, 780, 960, 110, 110, (1.0, 0.82, 0.46), edge=0, shine=0.2)
    rnd = random.Random(11)
    for row, (col, base) in enumerate((((0.30, 0.16, 0.30), 1000), ((0.20, 0.11, 0.22), 1060))):
        x = -40
        while x < W:
            w, h = rnd.uniform(120, 220), rnd.uniform(220, 520) - row * 80
            sh.box(ctx, x, base - h, w, h + 400, 6, col, edge=1)
            for j in range(int(h // 70)):
                for i in range(int(w // 60)):
                    if rnd.random() < 0.45:
                        ctx.rectangle(x + 20 + 60 * i, base - h + 30 + 70 * j, 26, 34)
                        ctx.set_source_rgba(1, 0.80, 0.42, 0.75 - 0.3 * row)
                        ctx.fill()
            x += w + rnd.uniform(4, 20)
    sh.box(ctx, -20, 1060, W + 40, 120, 0, (0.36, 0.30, 0.34), edge=0)          # footpath
    for k in range(12):
        sh.line(ctx, [(k * 100, 1062), (k * 100 + 20, 1178)], 3, (0.22, 0.18, 0.22), 0.6)
    sh.box(ctx, -20, 1176, W + 40, 760, 0, (0.20, 0.18, 0.22), edge=0)          # road
    for k in range(6):
        sh.box(ctx, k * 220 - 40, 1700, 140, 22, 8, (0.90, 0.86, 0.70), edge=0)
    for x in (110, 970):                                                        # street lamps
        sh.box(ctx, x - 9, 560, 18, 520, 6, (0.14, 0.12, 0.18), edge=1)
        sh.tube(ctx, [(x, 566), (x + (50 if x < 500 else -50), 540)], 14, (0.14, 0.12, 0.18))
        lx = x + (60 if x < 500 else -60)
        sh.soft(ctx, lx, 600, 160, 260, (1, 0.86, 0.5), 0.35)
        sh.orb(ctx, lx, 556, 30, 16, (1, 0.92, 0.6), edge=0)


def street(ctx):
    if "street" not in _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        _street(cairo.Context(s))
        _BG["street"] = s
    ctx.set_source_surface(_BG["street"], 0, 0)
    ctx.paint()


def walker(ctx, x, y, s, t, ph):
    """Faceless passer-by silhouette, walking."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    c = (0.10, 0.07, 0.14)
    q = math.sin(t * 8 + ph)
    for d in (-1, 1):
        sh.tube(ctx, [(d * 18, 150), (d * 18 + 26 * q * d, 260), (d * 16 + 40 * q * d, 360)], 40, c, edge=0)
        sh.tube(ctx, [(d * 52, 0), (d * 60 - 30 * q * d, 90), (d * 56 - 40 * q * d, 170)], 32, c, edge=0)
    sh.box(ctx, -62, -20, 124, 190, 40, c, edge=0)
    sh.orb(ctx, 0, -70, 46, 50, c, edge=0, shine=0)
    ctx.restore()


def thela_back(ctx):
    sh.box(ctx, 150, 700, 18, 470, 4, (0.36, 0.22, 0.12), edge=2)             # poles + roof
    sh.box(ctx, 912, 700, 18, 470, 4, (0.36, 0.22, 0.12), edge=2)
    for k in range(7):
        c = (0.86, 0.30, 0.18) if k % 2 == 0 else (0.98, 0.90, 0.74)
        sh.form(ctx, [(110 + k * 123, 640), (233 + k * 123, 640), (226 + k * 123, 720), (117 + k * 123, 720)], c, edge=2, k=0.02)
    sh.soft(ctx, 540, 700, 440, 40, (0, 0, 0.05), 0.5)


def thela_front(ctx, t, board=None):
    """Counter, kettle with steam, glasses, wheels; board = sign text on the roof (None = no name yet)."""
    sh.soft(ctx, 540, 1430, 520, 60, (0, 0, 0.05), 0.6)
    sh.box(ctx, 120, 1150, 840, 250, 16, (0.52, 0.32, 0.18), [(300, 1200, 300, 60, (1, 0.8, 0.5), 0.25)], edge=4)
    for k in range(5):
        sh.line(ctx, [(140, 1190 + 46 * k), (540, 1194 + 46 * k), (940, 1188 + 46 * k)], 3, (0.34, 0.20, 0.10), 0.6)
    sh.box(ctx, 100, 1130, 880, 36, 10, (0.66, 0.42, 0.22), edge=3)
    for x in (250, 830):                                                        # wheels
        sh.orb(ctx, x, 1420, 74, 74, (0.18, 0.16, 0.20), edge=3, shine=0.2)
        sh.orb(ctx, x, 1420, 30, 30, (0.60, 0.56, 0.60), edge=2)
    sh.box(ctx, 230, 1090, 160, 44, 8, (0.22, 0.22, 0.26), edge=2)              # stove
    sh.soft(ctx, 310, 1094, 60, 16, (1, 0.5, 0.1), 0.8)
    sh.orb(ctx, 310, 1040, 70, 56, (0.76, 0.78, 0.84), edge=3)                  # kettle
    sh.tube(ctx, [(370, 1030), (414, 996), (430, 988)], 18, (0.76, 0.78, 0.84))
    for k in range(3):
        u = (t * 0.9 + k * 0.33) % 1.0
        sh.soft(ctx, 430 + 14 * math.sin(u * 6), 970 - 150 * u, 28 + 20 * u, 22 + 16 * u, WHITE, 0.55 * (1 - u))
    for kx in (650, 740, 830):
        sh.form(ctx, [(kx - 30, 1070), (kx + 30, 1070), (kx + 22, 1132), (kx - 22, 1132)], (0.86, 0.90, 0.94), [(kx, 1110, 20, 18, (0.72, 0.42, 0.20), 0.9)], edge=2, k=0.02)
    if board is not None:
        sh.box(ctx, 250, 540, 580, 96, 20, (0.10, 0.06, 0.16), edge=3)
        text(ctx, board, 540, 588, 60, GOLD, INK, 6)


# ---------------------------------------------------------------- phone with the hack
def screen_chotu(ctx, t, cartoon):
    """Inside the phone: Chotu close-up, grey photo or bright cartoon."""
    if cartoon:
        burst(ctx, (0.96, 0.62, 0.18), (1.0, 0.84, 0.40), t, cy=420)
    else:
        ctx.set_source_rgb(0.55, 0.50, 0.46)
        ctx.paint()
    chotu(ctx, 300, 330, 1.05, t, mood="happy" if cartoon else "sus", look=(0, 0))
    if not cartoon:                                            # a flat, grey photo
        ctx.set_operator(cairo.OPERATOR_HSL_SATURATION)
        ctx.set_source_rgb(0.5, 0.5, 0.5)
        ctx.paint_with_alpha(0.85)
        ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.set_source_rgba(0.45, 0.36, 0.26, 0.25)
        ctx.paint()


def phone(ctx, x, y, w, t, cartoon, flash=0.0, rot=0.0):
    h = w * 16 / 9
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    sh.soft(ctx, 14, 24, w * 0.75, h * 0.66, (0, 0, 0.06), 0.75)
    if cartoon:
        sh.soft(ctx, 0, 0, w * 1.1, h * 0.8, (1, 0.9, 0.5), 0.55)
    sh.box(ctx, -w / 2 - 16, -h / 2 - 16, w + 32, h + 32, 44, (0.12, 0.12, 0.18), edge=3)
    ctx.save()
    rrect(ctx, -w / 2, -h / 2, w, h, 30)
    ctx.clip()
    ctx.translate(-w / 2, -h / 2)
    ctx.scale(w / 600, h / (600 * 16 / 9))
    screen_chotu(ctx, t, cartoon)
    ctx.restore()
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):          # camera corners / sparkles
        cx, cy = sx * (w / 2 - 34), sy * (h / 2 - 34)
        if cartoon:
            sh.soft(ctx, cx, cy, 30, 30, WHITE, 0.8)
        else:
            sh.line(ctx, [(cx, cy - sy * 40), (cx, cy), (cx - sx * 40, cy)], 6, WHITE, 0.9)
    text(ctx, "CARTOON" if cartoon else "PHOTO", 0, h / 2 - 70, 54, GOLD if cartoon else WHITE, INK, 8)
    if flash > 0:
        rrect(ctx, -w / 2, -h / 2, w, h, 30)
        ctx.set_source_rgba(1, 1, 1, flash)
        ctx.fill()
    ctx.restore()


def prompt_box(ctx, t, at, y=1220):
    n = int(clamp((t - at) / 1.1) * len(PROMPT))
    sh.soft(ctx, 540, y + 50, 470, 90, (0, 0, 0.05), 0.6)
    sh.box(ctx, 90, y, 900, 104, 52, (0.97, 0.97, 1.0), edge=3)
    sh.orb(ctx, 150, y + 52, 32, 32, (0.25, 0.55, 1.0), edge=0)
    text(ctx, "AI", 150, y + 52, 34, WHITE)
    mono(ctx, PROMPT[:n] + ("|" if (t * 2.4) % 1 < 0.6 and n < len(PROMPT) else ""), 200, y + 66, 38, INK)
    sh.orb(ctx, 930, y + 52, 36, 36, (0.14, 0.62, 0.36) if n == len(PROMPT) else (0.7, 0.72, 0.8), edge=0)
    sh.form(ctx, [(916, y + 34), (950, y + 52), (916, y + 70), (922, y + 52)], WHITE, edge=0, k=0.01)


# ---------------------------------------------------------------- scenes
def s_empty(ctx, t):
    """Scene 1: steaming thela, people walk past, Chotu waits alone."""
    street(ctx)
    for k, (sp, x0, s) in enumerate(((150, -200, 0.62), (-120, 1250, 0.55), (170, -700, 0.58))):
        walker(ctx, x0 + sp * t * (1 if k != 1 else 1), 900 + 30 * k, s, t, k)
    thela_back(ctx)
    ctx.save()
    zoom(ctx, 1.0 + 0.06 * ease(clamp(t / 3.0)), 540, 900)
    sad = t >= T_KOI - 0.1
    chotu(ctx, 540, 860, 0.62, t, "down", "cup" if not sad else "down", "sus", 0.0, (0.8 if not sad else 0, 0.6 if sad else 0), tilt=-0.05 if sad else 0.02)
    thela_front(ctx, t)
    ctx.restore()
    hook(ctx, t, "KOI RUKTA HI NAHI!", "CHOTU KI AI DUKAAN - EP 1", R.start[1] - 0.2)
    label(ctx)


def s_bhaiya(ctx, t):
    """Scene 2: AI Bhaiya slides in, Chotu looks up, the 10-day promise pops."""
    street(ctx)
    thela_back(ctx)
    q = ease_out_back(clamp((t - T_AI + 0.25) / 0.5))
    chotu(ctx, 360, 860, 0.62, t, "down", "down", "wow" if t >= T_AI else "sus", 0.0, (0.8, -0.2))
    thela_front(ctx, t)
    guy(ctx, 1300 - 500 * q, 900, 0.66, t, HOOD, "down", "point" if t >= T_DAS - 0.1 else "wave", "happy", R.loud(t) * 0.6, (-0.8, 0),
        tilt=0.03, legs=True, swing=0.6 if t < T_DAS else 0)
    b = pop(t, T_DAS - 0.1)
    if b:
        bubble(ctx, 220, 330, 640, 120, (0.12, 0.62, 0.36), b, "10 DIN CHALLENGE", 70, WHITE)
    if t >= T_CHAMKA - 0.1:
        for k in range(8):                                     # sparkle round the thela
            a = k * math.tau / 8 + t
            sh.soft(ctx, 540 + 420 * math.cos(a), 1000 + 300 * math.sin(a), 26, 26, GOLD, 0.8 * clamp((t - T_CHAMKA + 0.1) / 0.3))
    label(ctx)


def s_photo(ctx, t):
    """Scene 3: the hack - photo taken (flash), then the prompt turns it into a cartoon."""
    hg.blueprint(ctx, t)
    sh.soft(ctx, 540, 760, 700, 700, (0.2, 0.4, 1.0), 0.25)
    toon = t >= T_CARTOON
    flash = clamp(1 - (t - T_PHOTO) / 0.35) if t >= T_PHOTO else 0.0
    if toon:
        flash = max(flash, clamp(1 - (t - T_CARTOON) / 0.3))
    phone(ctx, 540, 720, 470 + 30 * ease(clamp((t - R.start[2]) / 2)), t, toon, flash, -0.03)
    prompt_box(ctx, t, T_PHOTO + 0.3)
    if toon:
        confetti(ctx, t, T_CARTOON, 540, 700, 3, 50)
    label(ctx)


def s_laugh(ctx, t):
    """Scene 4: Chotu sees his cartoon on the phone and bursts out laughing."""
    burst(ctx, (0.54, 0.24, 0.10), (0.86, 0.50, 0.16), t)
    laugh = t >= T_HANS - 0.1
    sh_ = 0.06 * math.sin(t * 22) if laugh else 0.0
    chotu(ctx, 330, 900, 0.80, t, "cup" if not laugh else "wave", "down" if not laugh else "show", "wow" if not laugh else "happy",
          0.8 * abs(math.sin(t * 14)) if laugh else 0.0, (0.9, 0.2), tilt=sh_)
    phone(ctx, 780, 760, 300, t, True, 0.0, 0.08)
    if laugh:
        for k, (x, y) in enumerate(((150, 520), (560, 430), (120, 700))):
            qq = pop(t, T_HANS - 0.1 + 0.12 * k)
            if qq:
                bubble(ctx, x - 90, y - 45, 180, 90, (0.98, 0.86, 0.30), qq, "HA HA", 52, INK)
    label(ctx)


def s_teaser(ctx, t):
    """Scene 5: empty name board with '???' - tomorrow the thela gets a name."""
    street(ctx)
    thela_back(ctx)
    chotu(ctx, 540, 860, 0.62, t, "down", "point", "wow", 0.0, (0.2, -0.9))
    thela_front(ctx, t, board="???" if (t * 2) % 1 < 0.75 else "")
    b = pop(t, T_NAAM - 0.1)
    if b:
        bubble(ctx, 190, 330, 700, 120, (0.10, 0.08, 0.22), b, "KAL: NAAM + LOGO", 70, GOLD)
    label(ctx)


def s_cta(ctx, t):
    """Scene 6: service line - the same cartoon reel for your shop, 100 rupees, link in bio. Loops to frame 0."""
    burst(ctx, (0.06, 0.44, 0.28), (0.14, 0.64, 0.38), t)
    chotu(ctx, 260, 1000, 0.62, t, "down", "wave", "happy", 0.0, (0.6, -0.2), swing=0.6)
    guy(ctx, 790, 1000, 0.66, t, HOOD, "down", "point", "happy", R.loud(t) * 0.6, (-0.4, -0.6), tilt=0.03)
    q = pop(t, T_SAU - 0.1, 0.4)
    if q:
        coin(ctx, 540, 600 - 380 * (1 - q), 190, t)
    b = pop(t, T_LINK - 0.1)
    if b:
        bubble(ctx, 260, 300, 560, 112, (0.97, 0.97, 1.0), b, "LINK IN BIO", 70, INK)
    confetti(ctx, t, T_SAU, 540, 600, 4, 60)
    label(ctx)


R.scenes = [s_empty, s_bhaiya, s_photo, s_laugh, s_teaser, s_cta]
R.sfx = [("pop", 0.05), ("thud", T_KOI), ("whoosh", T_AI - 0.25), ("ding", T_DAS), ("pop", T_CHAMKA),
         ("pop", T_PHOTO), ("ding", T_CARTOON), ("pop", T_PROMPT), ("ding", T_HANS),
         ("pop", T_NAAM), ("cash", T_SAU), ("pop", T_LINK)]

if __name__ == "__main__":
    R.main([0.4, T_KOI + 0.5, T_AI + 0.4, T_DAS + 0.4, T_PHOTO + 0.2, T_CARTOON + 0.5,
            T_HANS + 0.3, T_NAAM + 0.4, T_SAU + 0.4, T_LINK + 0.6], None, 67)
