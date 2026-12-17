"""AI Hack Guy reel 02 - "Talent aapka, reel meri": launch ad for the 100-rupee reel service.

Usage:  python reels/reel_dukaan_02.py [--preview]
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
from hackguy import CYAN, GOLD, INK, WHITE, clamp, darker, ease, ease_out_back, guy, mix, rrect, sh, text  # noqa: E402
from code_boy_01 import bubble, phone, zoom  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("आपमें", "AAPMEIN"), ("टैलेंट", "TALENT"), ("की", "KI"), ("कोई", "KOI"), ("कमी", "KAMI"), ("नहीं,", "NAHI,"), ("बस", "BAS"), ("रील", "REEL"), ("बनाने", "BANANE"), ("का", "KA"), ("टाइम", "TIME"), ("नहीं", "NAHI"), ("मिलता।", "MILTA.")],
    [("इसलिए", "ISLIYE"), ("मैंने", "MAINE"), ("नया", "NAYA"), ("काम", "KAAM"), ("शुरू", "SHURU"), ("किया", "KIYA"), ("है,", "HAI,"), ("अब", "AB"), ("आपकी", "AAPKI"), ("रील", "REEL"), ("मैं", "MAIN"), ("बनाऊंगा।", "BANAUNGA.")],
    [("आप", "AAP"), ("बस", "BAS"), ("अपना", "APNA"), ("आइडिया", "IDEA"), ("भेजो,", "BHEJO,"), ("और", "AUR"), ("आराम", "AARAM"), ("से", "SE"), ("चाय", "CHAI"), ("पियो।", "PIYO.")],
    [("कार्टून", "CARTOON"), ("भी", "BHI"), ("नया", "NAYA"), ("होगा", "HOGA"), ("और", "AUR"), ("म्यूजिक", "MUSIC"), ("भी,", "BHI,"), ("तो", "TO"), ("कॉपीराइट", "COPYRIGHT"), ("का", "KA"), ("डर", "DAR"), ("नहीं", "NAHI"), ("रहेगा।", "RAHEGA.")],
    [("उसे", "USE"), ("अपने", "APNE"), ("इंस्टा", "INSTA"), ("या", "YA"), ("यूट्यूब", "YOUTUBE"), ("पर", "PAR"), ("डालो,", "DAALO,"), ("तो", "TO"), ("तारीफ", "TAARIF"), ("आपकी", "AAPKI"), ("होगी।", "HOGI.")],
    [("एक", "EK"), ("रील", "REEL"), ("के", "KE"), ("सिर्फ", "SIRF"), ("सौ", "SAU"), ("रुपये", "RUPAYE"), ("लगेंगे,", "LAGENGE,"), ("तो", "TO"), ("अभी", "ABHI"), ("रील", "REEL"), ("लिखकर", "LIKHKAR"), ("डी एम", "DM"), ("करो।", "KARO.")],
]
R = Reel("reel_dukaan_02", LINES, {"TALENT", "TIME", "NAYA", "SHURU", "IDEA", "CHAI", "CARTOON", "MUSIC", "COPYRIGHT", "INSTA", "YOUTUBE", "TAARIF", "SAU", "RUPAYE", "DM"})
cue = R.cue
T_TIME, T_OPEN = cue(0, "BAS"), cue(1, "NAYA")
T_SEND, T_CHILL, T_CHAI = cue(2, "BHEJO"), cue(2, "AARAM"), cue(2, "CHAI")
T_TOON, T_MUS, T_COPY, T_DAR = cue(3, "CARTOON"), cue(3, "MUSIC"), cue(3, "COPYRIGHT"), cue(3, "DAR")
T_IN, T_YT, T_PR = cue(4, "INSTA"), cue(4, "YOUTUBE"), cue(4, "TAARIF")
T_SAU, T_ABHI, T_TYPE, T_DM = cue(5, "SAU"), cue(5, "ABHI"), cue(5, "REEL", 1), cue(5, "DM")


def pop(t, at, d=0.35):
    return ease_out_back(clamp((t - at) / d)) if t >= at else 0.0


# ---------------------------------------------------------------- places
_BG = {}


def cached(ctx, name, painter):
    if name not in _BG:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        painter(cairo.Context(s))
        _BG[name] = s
    ctx.set_source_surface(_BG[name], 0, 0)
    ctx.paint()


def home(ctx):
    """Her sunny room: window, plants, frames, desk line at 1560."""
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.98, 0.72, 0.58)
    g.add_color_stop_rgb(1, 0.99, 0.88, 0.74)
    ctx.set_source(g)
    ctx.paint()
    for k in range(14):                                        # striped wallpaper
        ctx.rectangle(k * 80, 0, 40, H)
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.fill()
    sh.box(ctx, 600, 470, 400, 520, 18, (1, 0.98, 0.94), edge=4)
    ctx.save()
    ctx.rectangle(624, 494, 352, 472)
    ctx.clip()
    g = cairo.LinearGradient(0, 494, 0, 966)
    g.add_color_stop_rgb(0, 0.42, 0.76, 0.98)
    g.add_color_stop_rgb(1, 0.86, 0.96, 1)
    ctx.set_source(g)
    ctx.paint()
    sh.soft(ctx, 900, 570, 150, 150, (1, 0.95, 0.6), 0.9)
    sh.orb(ctx, 900, 570, 44, 44, (1, 0.86, 0.30), edge=0)
    for x, y in ((700, 600), (860, 700)):
        for dx, r in ((-40, 26), (0, 38), (42, 28)):
            sh.orb(ctx, x + dx, y, r, r * 0.8, (0.97, 0.98, 1), edge=0)
    for x, r, c in ((660, 120, (0.36, 0.72, 0.38)), (820, 150, (0.28, 0.62, 0.36)), (970, 110, (0.42, 0.76, 0.40))):
        sh.orb(ctx, x, 990, r, r * 0.9, c, edge=2)
    ctx.restore()
    sh.box(ctx, 793, 494, 14, 472, 3, (1, 0.98, 0.94), edge=1)
    sh.box(ctx, 624, 720, 352, 14, 3, (1, 0.98, 0.94), edge=1)
    for d, x in ((1, 560), (-1, 1040)):                        # curtains
        for k in range(4):
            xx = x + d * k * 26
            sh.form(ctx, [(xx - 20, 440), (xx + 20, 440), (xx + 24, 760), (xx + 16, 1080), (xx - 18, 1080), (xx - 22, 760)], (0.30, 0.68, 0.72), edge=2, k=0.08)
    sh.tube(ctx, [(530, 440), (800, 436), (1070, 440)], 16, (0.62, 0.40, 0.26))
    for x, y, c in ((90, 520, (0.95, 0.46, 0.46)), (290, 480, (0.36, 0.60, 0.92)), (200, 760, (0.98, 0.76, 0.30))):        # frames
        sh.box(ctx, x, y, 170, 200, 10, (1, 0.98, 0.94), edge=4)
        sh.box(ctx, x + 18, y + 18, 134, 164, 5, c, edge=2)
        sh.orb(ctx, x + 85, y + 84, 30, 30, sh.lighter(c, 0.6), edge=0)
        sh.form(ctx, [(x + 24, y + 176), (x + 66, y + 120), (x + 96, y + 150), (x + 120, y + 112), (x + 148, y + 176)], darker(c, 0.3), edge=0, k=0.06)
    sh.soft(ctx, 110, 1380, 130, 200, (0.4, 0.2, 0.1), 0.35)   # big plant
    for a, l in ((-0.9, 270), (-0.5, 350), (-0.1, 400), (0.35, 350), (0.8, 260)):
        x, y = 110 + l * math.sin(a), 1330 - l * math.cos(a)
        sh.form(ctx, [(110, 1330), ((110 + x) / 2 - 34, (1330 + y) / 2), (x, y), ((110 + x) / 2 + 34, (1330 + y) / 2 + 10)], (0.24, 0.62, 0.36), edge=2.4)
        sh.line(ctx, [(110, 1330), (x, y)], 3, (0.14, 0.40, 0.24), 0.6)
    sh.box(ctx, 40, 1310, 140, 170, 22, (0.96, 0.96, 0.98), edge=3)
    sh.box(ctx, -20, 1560, 1120, 400, 10, (0.80, 0.55, 0.36), edge=4)
    for k in range(7):
        sh.line(ctx, [(0, 1602 + 48 * k), (500, 1608 + 48 * k), (1080, 1600 + 48 * k)], 3, (0.56, 0.34, 0.20), 0.5)


def home_desk(ctx):
    sh.soft(ctx, 540, 1556, 700, 30, (0.2, 0.08, 0.02), 0.5)
    ctx.set_source_surface(_BG["home"], 0, 0)
    ctx.rectangle(-20, 1558, W + 40, 400)
    ctx.fill()


def burst(ctx, a, b, t, cy=640):
    ctx.set_source_rgb(*a)
    ctx.paint()
    for k in range(14):
        q = k * math.tau / 14 + t * 0.10
        ctx.move_to(540, cy)
        ctx.line_to(540 + 2400 * math.cos(q), cy + 2400 * math.sin(q))
        ctx.line_to(540 + 2400 * math.cos(q + 0.22), cy + 2400 * math.sin(q + 0.22))
        ctx.close_path()
        ctx.set_source_rgba(*b, 0.55)
        ctx.fill()
    sh.soft(ctx, 540, cy, 800, 800, WHITE, 0.40)
    for k in range(26):                                        # drifting dots
        x, y = (k * 197) % 1080, (k * 331 - t * (30 + k % 5 * 12)) % 1960 - 20
        ctx.arc(x, y, 4 + k % 4 * 3, 0, math.tau)
        ctx.set_source_rgba(1, 1, 1, 0.45)
        ctx.fill()
    sh.soft(ctx, 540, 1960, 1000, 500, darker(a, 0.6), 0.7)


# ---------------------------------------------------------------- props
def rupee(ctx, s, x, y, size, fill, stroke=INK, sw=18):
    """Text with a rupee sign (Impact has none, so that glyph comes from Segoe UI)."""
    runs = []
    for part in s.replace("₹", "\0₹\0").split("\0"):
        if part:
            font = "Segoe UI" if part == "₹" else "Impact"
            ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if part == "₹" else cairo.FONT_WEIGHT_NORMAL)
            ctx.set_font_size(size)
            runs.append((part, font, ctx.text_extents(part)[4]))
    for pas in (0, 1):
        xx = x - sum(r[2] for r in runs) / 2
        for part, font, w in runs:
            ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if part == "₹" else cairo.FONT_WEIGHT_NORMAL)
            ctx.set_font_size(size)
            ctx.move_to(xx, y + size * 0.39)
            ctx.text_path(part)
            xx += w
            if pas == 0 and stroke:
                ctx.set_source_rgb(*stroke)
                ctx.set_line_width(sw)
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.stroke()
            elif pas == 1:
                ctx.set_source_rgb(*fill)
                ctx.fill()
            else:
                ctx.new_path()


def crown(ctx, x, y, s, t, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    sh.soft(ctx, 0, -40, 190, 150, (1, 0.9, 0.4), 0.6)
    sh.form(ctx, [(-92, 0), (-108, -84), (-56, -44), (0, -122), (56, -44), (108, -84), (92, 0), (0, 16)], (1.0, 0.78, 0.16), [(-40, -50, 40, 30, WHITE, 0.6)], edge=3.5, k=0.02)
    for px, py in ((-108, -88), (0, -128), (108, -88)):
        sh.orb(ctx, px, py, 13, 13, (1, 0.86, 0.35), edge=2.5)
    for px, c in ((-54, (0.9, 0.2, 0.3)), (0, (0.2, 0.6, 1)), (54, (0.2, 0.8, 0.5))):
        sh.orb(ctx, px, -12, 13, 13, c, edge=2)
    ctx.restore()
    for k in range(5):                                         # glints
        a = max(0, math.sin(t * 4 + k * 1.7))
        px, py, r = x + (k - 2) * 62 * s, y - (50 + 37 * (k % 3)) * s, 20 * a * s
        for d in (0, math.pi / 2):
            sh.line(ctx, [(px - r * math.cos(d), py - r * math.sin(d)), (px + r * math.cos(d), py + r * math.sin(d))], 4, WHITE, a)


def clock(ctx, x, y, r, t):
    sh.soft(ctx, x + 10, y + 20, r * 1.2, r * 1.2, (0.2, 0, 0), 0.5)
    for d in (-1, 1):
        sh.orb(ctx, x + d * r * 0.62, y - r * 0.95, r * 0.30, r * 0.24, (0.95, 0.30, 0.28), d * 0.6, edge=3)
        sh.tube(ctx, [(x + d * r * 0.5, y + r * 0.8), (x + d * r * 0.72, y + r * 1.15)], 18, (0.55, 0.16, 0.18))
    sh.orb(ctx, x, y, r, r, (0.95, 0.30, 0.28), edge=4)
    sh.orb(ctx, x, y, r * 0.80, r * 0.80, (1, 0.99, 0.95), edge=3, shine=0.9)
    for k in range(12):
        a = k * math.tau / 12
        sh.line(ctx, [(x + r * 0.66 * math.cos(a), y + r * 0.66 * math.sin(a)), (x + r * 0.74 * math.cos(a), y + r * 0.74 * math.sin(a))], 6, INK)
    for a, l, w in ((t * 9, 0.58, 7), (t * 1.6, 0.40, 11)):
        sh.line(ctx, [(x, y), (x + r * l * math.sin(a), y - r * l * math.cos(a))], w, INK)
    sh.orb(ctx, x, y, 10, 10, (0.95, 0.3, 0.28), edge=2)


def sheets(ctx, x, y, n, t, at):
    """Work piling up on the desk."""
    for k in range(n):
        q = clamp((t - at - k * 0.13) / 0.25)
        if q > 0:
            yy = y - k * 26 - 700 * (1 - q) ** 2
            ctx.save()
            ctx.translate(x + 9 * math.sin(k * 2.3), yy)
            ctx.rotate(0.06 * math.sin(k * 1.9) + (1 - q))
            sh.box(ctx, -105, -17, 210, 30, 5, ((0.96, 0.96, 1), (0.98, 0.80, 0.36), (0.50, 0.74, 0.96))[k % 3], edge=2.5)
            sh.line(ctx, [(-84, -2), (0, -2), (60, -2)], 3, (0.4, 0.4, 0.5), 0.6)
            ctx.restore()


def shades(ctx, x, y, s):
    for d in (-1, 1):
        sh.box(ctx, x + d * 38 * s - 36 * s, y - 22 * s, 72 * s, 52 * s, 20 * s, (0.08, 0.08, 0.13), [(x + d * 38 * s - 12 * s, y - 8 * s, 22 * s, 12 * s, (0.5, 0.8, 1), 0.9)], edge=3)
    sh.line(ctx, [(x - 84 * s, y - 14 * s), (x, y - 18 * s), (x + 84 * s, y - 14 * s)], 9 * s, (0.08, 0.08, 0.13))


def tea(ctx, x, y, s, t):
    sh.form(ctx, [(x - 44 * s, y - 50 * s), (x + 44 * s, y - 50 * s), (x + 34 * s, y + 46 * s), (x - 34 * s, y + 46 * s)], (0.90, 0.46, 0.22), [(x - 22 * s, y, 12 * s, 40 * s, WHITE, 0.7)], edge=3, k=0.03)
    sh.orb(ctx, x, y - 50 * s, 44 * s, 11 * s, (0.72, 0.40, 0.20), edge=3)
    for k in range(3):
        for j in range(5):
            u = (t * 0.5 + j / 5 + k * 0.13) % 1
            sh.soft(ctx, x + (k - 1) * 22 * s + 14 * s * math.sin(u * 7 + k * 2), y - (70 + 150 * u) * s, 20 * s * (0.5 + u), 24 * s * (0.5 + u), WHITE, 0.65 * (1 - u))


def confetti(ctx, t, at, x, y, seed=1, n=80):
    q = t - at
    if not 0 <= q < 2.2:
        return
    rnd = random.Random(seed)
    for k in range(n):
        vx, vy = rnd.uniform(-720, 720), rnd.uniform(-1150, -200)
        c = rnd.choice((GOLD, (1, 0.35, 0.4), (0.25, 0.85, 0.5), (0.3, 0.65, 1), (0.85, 0.4, 1)))
        ctx.save()
        ctx.translate(x + vx * q * (1 - 0.18 * q), y + vy * q + 800 * q * q)
        ctx.rotate(q * 7 + k)
        ctx.scale(1, max(0.15, abs(math.cos(q * 9 + k))))
        ctx.rectangle(-12, -8, 24, 16)
        ctx.set_source_rgba(*c, clamp((2.2 - q) / 0.5))
        ctx.fill()
        ctx.restore()


def heart(ctx, x, y, s, a=1.0):
    ctx.push_group()
    sh.form(ctx, [(x, y + 40 * s), (x - 46 * s, y - 2 * s), (x - 38 * s, y - 36 * s), (x - 12 * s, y - 36 * s), (x, y - 16 * s), (x + 12 * s, y - 36 * s), (x + 38 * s, y - 36 * s), (x + 46 * s, y - 2 * s)], (0.98, 0.24, 0.40), [(x - 22 * s, y - 20 * s, 14 * s, 10 * s, WHITE, 0.9)], edge=3)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


# ---------------------------------------------------------------- scenes
def girl(ctx, x, y, s, t, **k):
    guy(ctx, x, y, s, t, "violet", who="girl", legs=True, **k)


def s_talent(ctx, t):
    """Frame 0: she wears the crown; then the clock and the work pile up."""
    busy = t >= T_TIME
    ctx.save()
    zoom(ctx, 1.05 - 0.05 * ease(clamp(t / 1.0)) + 0.04 * ease(clamp((t - T_TIME) / 1.5)), 540, 900)
    cached(ctx, "home", home)
    sh.soft(ctx, 540, 900, 560, 620, (1, 0.95, 0.7), 0.0 if busy else 0.6)
    girl(ctx, 540, 880, 1.13, t, left="down" if busy else "show", right="down" if busy else "show", mood="sus" if busy else "happy", look=(0.8 * math.sin(t * 3), 0.2) if busy else (0, 0))
    home_desk(ctx)
    drop = 30 * abs(math.sin(min(t, 1.0) * math.pi * 2)) * (1 - clamp(t))
    crown(ctx, 540, 732 - drop + 3 * math.sin(t * 2.6), 1.0, t, 0.12 * clamp((t - T_TIME) / 0.3))
    if busy:
        sheets(ctx, 180, 1580, 9, t, T_TIME)
        sheets(ctx, 890, 1580, 7, t, T_TIME + 0.2)
        q = pop(t, cue(0, "REEL"))
        if q:
            ctx.save()
            ctx.translate(850, 720)
            ctx.scale(q, q)
            ctx.rotate(0.06 * math.sin(t * 30))
            clock(ctx, 0, 0, 120, t)
            ctx.restore()
    else:
        for k in range(8):                                     # praise stars
            a = k * math.tau / 8 + t * 0.5
            x, y, r = 540 + 400 * math.cos(a), 880 + 330 * math.sin(a), 15 + 6 * math.sin(t * 6 + k)
            if y > 1060:
                continue
            sh.form(ctx, [(x + r * (2 if j % 2 == 0 else 0.9) * math.sin(j * math.pi / 5), y - r * (2 if j % 2 == 0 else 0.9) * math.cos(j * math.pi / 5)) for j in range(10)], (1, 0.82, 0.2), edge=2.5, k=0.01)
    ctx.restore()
    if t < T_TIME + 0.5:
        a = clamp((T_TIME + 0.5 - t) / 0.3)
        ctx.push_group()
        sh.soft(ctx, 540, 350, 640, 210, (0.15, 0.02, 0.10), 0.65)
        text(ctx, "TALENT AAPKA", 540, 296, 112, WHITE, INK, 18)
        rupee(ctx, "REEL ₹100 MEIN!", 540, 424, 124, GOLD, INK, 20)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


def wall_shop(ctx):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.16, 0.14, 0.42)
    g.add_color_stop_rgb(1, 0.52, 0.28, 0.60)
    ctx.set_source(g)
    ctx.paint()
    for j in range(24):                                        # brick front
        for k in range(8):
            sh.box(ctx, k * 150 - (75 if j % 2 else 0), j * 70 + 180, 144, 64, 6, mix((0.60, 0.26, 0.34), (0.74, 0.36, 0.40), (k * 5 + j * 3) % 7 / 6), edge=1.5)
    sh.box(ctx, 70, 540, 940, 1060, 10, (0.20, 0.13, 0.30), edge=5)            # inside
    sh.soft(ctx, 540, 820, 560, 480, (1.0, 0.74, 0.40), 0.75)
    for y in (1010,):
        sh.box(ctx, 80, y, 920, 20, 4, (0.46, 0.28, 0.20), edge=2)
    sh.box(ctx, -20, 1640, 1120, 320, 4, (0.36, 0.35, 0.44), edge=3)           # pavement
    for k in range(6):
        sh.line(ctx, [(k * 220, 1640), (k * 260 - 100, 1920)], 4, (0.22, 0.21, 0.30), 0.7)


def s_shop(ctx, t):
    up = ease(clamp((t - T_OPEN + 0.12) / 0.6))
    opened = T_OPEN + 0.42
    ctx.save()
    zoom(ctx, 1.015 + 0.05 * ease(clamp((t - opened) / 1.5)) + (0.01 * math.sin(t * 60) if 0.05 < up < 0.98 else 0), 540, 900)
    cached(ctx, "shop", wall_shop)
    if up > 0:
        phone(ctx, 0, 205, 820, 190, t - T_OPEN, -0.03)
        phone(ctx, 1, 875, 820, 190, t - T_OPEN, 0.03)
        guy(ctx, 540, 900 + 50 * (1 - pop(t, opened - 0.2)), 0.98, t, "orange", "show", "show", "happy", R.loud(t), (0, 0), tilt=0.04 * math.sin(t * 5))
        sh.box(ctx, 60, 1330, 960, 46, 10, (0.98, 0.80, 0.42), edge=4)         # counter
        sh.box(ctx, 84, 1374, 912, 250, 8, (0.86, 0.34, 0.36), edge=4)
        for k in range(6):
            sh.box(ctx, 104 + k * 148, 1396, 130, 206, 8, (0.94, 0.44, 0.42), edge=2)
    if up < 1:                                                 # steel shutter
        ctx.save()
        ctx.rectangle(70, 540, 940, 1070)
        ctx.clip()
        for k in range(20):
            y = 540 + k * 54 - 1080 * up
            sh.box(ctx, 70, y, 940, 53, 8, (0.62, 0.66, 0.76), [(540, y + 12, 500, 10, WHITE, 0.5)], edge=2)
        sh.box(ctx, 460, 1590 - 1080 * up, 160, 26, 8, (0.95, 0.72, 0.2), edge=3)
        ctx.restore()
    for k in range(10):                                        # awning
        x = 40 + k * 100
        sh.form(ctx, [(x, 470), (x + 100, 470), (x + 100, 590), (x + 50, 622), (x, 590)], (0.96, 0.96, 0.98) if k % 2 else (0.95, 0.30, 0.32), edge=3, k=0.05)
    sh.soft(ctx, 540, 636, 520, 30, (0, 0, 0.1), 0.45)
    sh.box(ctx, 60, 250, 960, 210, 30, (0.12, 0.10, 0.28), edge=6)             # sign
    for k in range(34):
        u = k / 34 * 2340
        x, y = (80 + u, 270) if u < 920 else (1000, 270 + u - 920) if u < 1090 else (1000 - (u - 1090), 440) if u < 2010 else (80, 440 - (u - 2010) * 0.5)
        on = (k + int(t * 6)) % 2
        sh.orb(ctx, x, y, 9, 9, (1, 0.88, 0.35) if on else (0.6, 0.35, 0.2), edge=1.5)
        if on:
            sh.soft(ctx, x, y, 26, 26, (1, 0.85, 0.3), 0.5)
    text(ctx, "REEL KI DUKAAN", 540, 356, 124, GOLD, (0.55, 0.12, 0.20), 14)
    ctx.restore()
    confetti(ctx, t, opened, 150, 1330, 5, 45)
    confetti(ctx, t, opened, 930, 1330, 6, 45)


def s_chai(ctx, t):
    ctx.save()
    zoom(ctx, 1.0 + 0.07 * ease(clamp((t - T_CHILL) / 0.5)), 540, 950)
    cached(ctx, "home", home)
    chill = t >= T_CHILL
    sip = t >= T_CHAI - 0.1
    girl(ctx, 540, 900, 1.2, t, left="show" if not chill else "down", right="cup" if chill else "point", mood="happy", look=(-0.4, -0.8) if not chill else (0, 0), tilt=-0.05 if chill else 0.03)
    if chill:
        shades(ctx, 540 - 4, 900 + 8 - 380 * (1 - ease(clamp((t - T_CHILL) / 0.22))), 1.2)
        tea(ctx, 648, 1082 - (14 * math.sin(t * 3) if sip else 0), 1.15, t)
        guy_hand(ctx, 700, 1104 - (14 * math.sin(t * 3) if sip else 0), 1.2)
    crown(ctx, 536, 742 + 3 * math.sin(t * 2.6), 0.95, t, -0.06 if chill else 0.0)
    home_desk(ctx)
    ctx.restore()
    q = pop(t, cue(2, "IDEA") - 0.15)                          # the idea bulb, then off it flies
    if q:
        u = clamp((t - T_SEND) / 0.55)
        x, y = 290 + 900 * u * u, 560 - 420 * u
        if u < 1:
            for k in range(6):
                if u > 0:
                    v = max(0, u - k * 0.05)
                    sh.soft(ctx, 290 + 900 * v * v, 560 - 420 * v, 60 - 8 * k, 60 - 8 * k, (1, 0.95, 0.5), 0.4)
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(0.5 * u)
            ctx.scale(q, q)
            sh.soft(ctx, 0, 0, 230, 230, (1, 0.92, 0.4), 0.85)
            for k in range(8):
                a = k * math.tau / 8 + t
                sh.line(ctx, [(130 * math.cos(a), 130 * math.sin(a) - 10), (165 * math.cos(a), 165 * math.sin(a) - 10)], 9, (1, 0.75, 0.1))
            sh.form(ctx, [(0, -105), (74, -80), (94, -8), (52, 54), (36, 92), (-36, 92), (-52, 54), (-94, -8), (-74, -80)], (1, 0.88, 0.28), [(-34, -46, 30, 34, WHITE, 0.95)], edge=4)
            sh.line(ctx, [(-24, 60), (-18, 0), (0, 22), (18, 0), (24, 60)], 6, (0.80, 0.45, 0.05))
            for j in range(3):
                sh.box(ctx, -34 + j * 4, 90 + 17 * j, 68 - 8 * j, 17, 7, (0.55, 0.58, 0.68), edge=2.5)
            ctx.restore()


def guy_hand(ctx, x, y, s):
    """Fingers around the glass, in front of it."""
    for k in range(4):
        sh.tube(ctx, [(x + 18 * s, y - 30 * s + 19 * k * s), (x - 14 * s, y - 33 * s + 19 * k * s), (x - 44 * s, y - 29 * s + 19 * k * s)], 19 * s, hg.GIRL_SKIN)


def record(ctx, x, y, r, t):
    sh.soft(ctx, x + 12, y + 22, r * 1.2, r * 1.2, (0, 0, 0.1), 0.6)
    sh.orb(ctx, x, y, r, r, (0.12, 0.12, 0.17), edge=4, shine=0.25)
    for k in range(4):
        ctx.new_path()
        ctx.arc(x, y, r * (0.5 + 0.12 * k), 0, math.tau)
        ctx.set_source_rgba(1, 1, 1, 0.16)
        ctx.set_line_width(3)
        ctx.stroke()
    for d in (0, math.pi):
        ctx.move_to(x, y)
        ctx.arc(x, y, r * 0.94, t * 3 + d, t * 3 + d + 0.35)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.16)
        ctx.fill()
    sh.orb(ctx, x, y, r * 0.36, r * 0.36, (1, 0.45, 0.30), edge=3)
    sh.orb(ctx, x, y, r * 0.07, r * 0.07, WHITE, edge=2)
    for k in range(4):
        u = (t * 0.7 + k / 4) % 1
        nx, ny = x + (k - 1.5) * 90 + 20 * math.sin(u * 8), y - r * 0.7 - 190 * u
        a = math.sin(math.pi * u)
        sh.line(ctx, [(nx + 16, ny), (nx + 16, ny - 62)], 8, WHITE, a)
        sh.line(ctx, [(nx + 16, ny - 62), (nx + 34, ny - 48), (nx + 42, ny - 30)], 8, WHITE, a)
        ctx.save()
        ctx.translate(nx, ny)
        ctx.rotate(-0.4)
        ctx.scale(20, 14)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.fill()


def s_fresh(ctx, t):
    burst(ctx, (0.06, 0.50, 0.58), (0.10, 0.66, 0.70), t)
    safe = t >= T_COPY - 0.1
    guy(ctx, 540, 1080, 0.98, t, "orange", "show", "show", "happy" if not safe or t > T_DAR else "wow", R.loud(t), (0, -0.9), tilt=0.03 * math.sin(t * 4), legs=True)
    k = 1 - 0.25 * ease(clamp((t - T_COPY + 0.1) / 0.3))
    if t >= T_TOON:
        q = pop(t, T_TOON)
        phone(ctx, 0, 250, 560 + 1000 * (1 - q), 290 * k, t - T_TOON, -0.06)
    q = pop(t, T_MUS)
    if q:
        record(ctx, 800, 600, 165 * k * q, t)
    if safe:
        q = pop(t, T_COPY - 0.1)
        ctx.save()
        ctx.translate(530, 620)
        ctx.scale(q, q)
        sh.soft(ctx, 0, 10, 300, 320, (0.5, 1, 0.6), 0.8)
        sh.form(ctx, [(0, -190), (80, -150), (160, -140), (156, 10), (110, 120), (0, 190), (-110, 120), (-156, 10), (-160, -140), (-80, -150)], (0.96, 0.98, 1), edge=5, k=0.08)
        sh.form(ctx, [(0, -158), (70, -124), (134, -116), (130, 6), (92, 100), (0, 158), (-92, 100), (-130, 6), (-134, -116), (-70, -124)], (0.14, 0.74, 0.40), [(-50, -70, 60, 50, WHITE, 0.5)], edge=3, k=0.08)
        sh.line(ctx, [(-58, 4), (-16, 48), (64, -52)], 34, WHITE)
        ctx.restore()
        hit = T_DAR                                            # the copyright badge bounces off
        u = (t - T_COPY) / max(0.1, hit - T_COPY)
        if u < 1:
            x, y, rot = 1010 - 300 * max(0, u) ** 2, 300 + 190 * max(0, u) ** 2, 0.0
        else:
            w = t - hit
            x, y, rot = 710 + 520 * w, 490 - 520 * w + 1500 * w * w, 7 * w
        if y < 2000 and t >= T_COPY:
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(rot)
            sh.orb(ctx, 0, 0, 92, 92, (0.92, 0.20, 0.24), edge=5)
            ctx.new_path()
            ctx.arc(0, 0, 70, 0, math.tau)
            ctx.set_source_rgb(1, 1, 1)
            ctx.set_line_width(10)
            ctx.stroke()
            text(ctx, "C", 0, 0, 88, WHITE)
            ctx.restore()
        if 0 <= t - hit < 0.3:
            w = (t - hit) / 0.3
            for j in range(10):
                a = j * math.tau / 10
                sh.line(ctx, [(690 + (40 + 90 * w) * math.cos(a), 520 + (40 + 90 * w) * math.sin(a)), (690 + (80 + 160 * w) * math.cos(a), 520 + (80 + 160 * w) * math.sin(a))], 10, GOLD, 1 - w)


def s_praise(ctx, t):
    burst(ctx, (0.86, 0.24, 0.50), (0.96, 0.40, 0.56), t)
    yay = t >= T_PR
    phone(ctx, 1, 540, 610 + 900 * (1 - pop(t, R.start[4], 0.4)), 330, t - R.start[4], 0.02 * math.sin(t * 3))
    if yay:
        for k in range(12):
            u = ((t - T_PR) * 0.8 + k / 12) % 1
            heart(ctx, 110 + (k * 263) % 860, 1250 - 900 * u, 0.5 + 0.5 * (k % 3) / 2, math.sin(math.pi * u))
    girl(ctx, 540, 1160, 0.92, t, left="wave" if yay else "show", right="wave" if yay else "show", mood="happy" if yay else "wow", look=(0, -0.9 if not yay else 0), swing=1.0 if yay else 0)
    crown(ctx, 540, 1040 + 3 * math.sin(t * 2.6), 0.78, t)
    for x, at, c in ((190, T_IN, (0.50, 0.30, 0.92)), (890, T_YT, (0.95, 0.22, 0.22))):      # generic photo / video app tiles
        q = pop(t, at)
        if q:
            ctx.save()
            ctx.translate(x, 560 + 10 * math.sin(t * 3 + x))
            ctx.scale(q, q)
            sh.soft(ctx, 8, 18, 130, 130, (0.2, 0, 0.1), 0.6)
            sh.box(ctx, -95, -95, 190, 190, 46, c, [(-40, -60, 70, 40, WHITE, 0.4)], edge=5)
            if x < 500:
                sh.box(ctx, -58, -36, 116, 84, 18, WHITE, edge=0)
                sh.box(ctx, -24, -54, 48, 26, 8, WHITE, edge=0)
                sh.orb(ctx, 0, 6, 30, 30, c, edge=0)
                sh.orb(ctx, 0, 6, 17, 17, WHITE, edge=0)
            else:
                sh.form(ctx, [(-34, -50), (56, 0), (-34, 50)], WHITE, edge=0, k=0.03)
            ctx.restore()
    if yay:
        for s, x, y, w, at in (("WAAH!", 60, 780, 280, 0.0), ("KYA REEL HAI!", 560, 800, 430, 0.25), ("AUR BANAO!", 90, 300, 380, 0.5)):
            q = pop(t, T_PR + at)
            if q:
                bubble(ctx, x, y, w, 112, WHITE, q, s, 66, (0.70, 0.10, 0.34))


def coin(ctx, x, y, r, t, squash=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(squash, 1)
    sh.soft(ctx, 0, 0, r * 1.7, r * 1.7, (1, 0.95, 0.5), 0.8)
    sh.orb(ctx, 0, 14, r, r, (0.78, 0.48, 0.06), edge=5)
    sh.orb(ctx, 0, 0, r, r, (1.0, 0.78, 0.18), edge=4)
    ctx.new_path()
    ctx.arc(0, 0, r * 0.86, 0, math.tau)
    ctx.set_source_rgb(0.86, 0.56, 0.08)
    ctx.set_line_width(8)
    ctx.stroke()
    rupee(ctx, "₹100", 0, -8, r * 0.80, WHITE, (0.55, 0.30, 0.02), 18)
    a = (t * 0.8) % 1.6 - 0.3
    ctx.arc(0, 0, r * 0.96, 0, math.tau)
    ctx.clip()
    sh.soft(ctx, -r + 2 * r * a, 0, r * 0.22, r * 1.4, WHITE, 0.55, 0.4)
    ctx.restore()


def s_price(ctx, t):
    burst(ctx, (0.36, 0.16, 0.66), (0.50, 0.24, 0.80), t)
    dm = t >= T_ABHI - 0.1
    guy(ctx, 540, 1080, 1.1, t, "orange", "show" if not dm else "down", "show" if not dm else "point", "wow" if T_SAU <= t < T_SAU + 0.5 else "happy", R.loud(t), (0, -0.8), tilt=0.04, legs=True)
    m = ease(clamp((t - T_ABHI + 0.1) / 0.35))
    if t >= T_SAU - 0.22:                                      # the coin lands on the word
        u = clamp((t - T_SAU + 0.22) / 0.22)
        b = 60 * abs(math.sin((t - T_SAU) * 9)) * math.exp(-(t - T_SAU) * 5) if t > T_SAU else 0
        y = -300 + 880 * u * u - b
        if m < 1:
            coin(ctx, 540 + 900 * m, y, 235, t)
    else:
        text(ctx, "1 REEL YA SHORT", 540, 560, 118, WHITE, INK, 18)
    if T_SAU + 0.1 <= t and m < 1:
        text(ctx, "1 REEL YA SHORT", 540 - 900 * m, 290, 96, WHITE, INK, 16)
    if m > 0:
        ctx.save()
        ctx.translate(-1000 * (1 - ease_out_back(m)), 0)
        sh.soft(ctx, 510, 570, 560, 400, (0, 0, 0.05), 0.6)
        sh.box(ctx, 90, 260, 860, 560, 40, (0.97, 0.97, 1.0), edge=4)
        sh.orb(ctx, 166, 332, 42, 42, (1.0, 0.54, 0.10), edge=2)
        text(ctx, "</>", 166, 332, 36, WHITE)
        text(ctx, "AI HACK GUY", 230, 334, 58, INK, align="l")
        rrect(ctx, 690, 292, 226, 84, 42)
        ctx.set_source_rgb(0.12, 0.70, 0.38)
        ctx.fill()
        rupee(ctx, "₹100", 803, 334, 60, WHITE, None)
        sh.line(ctx, [(106, 396), (510, 396), (934, 396)], 3, (0.80, 0.80, 0.88))
        sent = T_DM + 0.02
        if t >= sent:
            bubble(ctx, 630, 430, 280, 110, (0.48, 0.26, 0.96), pop(t, sent, 0.25), "REEL", 72, WHITE)
        if t >= sent + 0.4:
            bubble(ctx, 130, 565, 560, 110, (0.80, 0.82, 0.90), pop(t, sent + 0.4, 0.25), "IDEA BHEJO BOSS!", 62, INK)
        rrect(ctx, 122, 710, 690, 82, 41)
        ctx.set_source_rgb(0.86, 0.86, 0.93)
        ctx.fill()
        n = int(clamp((t - T_TYPE + 0.05) / 0.35) * 4)
        if n and t < sent:
            text(ctx, "REEL"[:n], 160, 751, 60, INK, align="l")
        elif t < T_TYPE:
            text(ctx, "MESSAGE...", 160, 751, 46, (0.55, 0.55, 0.66), align="l")
        pr = 1 - 0.2 * math.sin(math.pi * clamp((t - sent + 0.12) / 0.24))
        sh.orb(ctx, 874, 751, 44 * pr, 44 * pr, (0.48, 0.26, 0.96), edge=0)
        sh.form(ctx, [(858, 730), (898, 751), (858, 772), (866, 751)], WHITE, edge=0, k=0.01)
        ctx.restore()
    confetti(ctx, t, T_SAU, 540, 700, 9, 60)


R.scenes = [s_talent, s_shop, s_chai, s_fresh, s_praise, s_price]
R.sfx = [("ding", 0.05), ("thud", T_TIME), ("pop", cue(0, "REEL")), ("whoosh", T_OPEN), ("cash", T_OPEN + 0.42), ("pop", cue(2, "IDEA") - 0.15), ("whoosh", T_SEND), ("pop", T_CHILL + 0.2),
         ("pop", T_TOON), ("pop", T_MUS), ("pop", T_COPY - 0.1), ("thud", T_DAR), ("pop", T_IN), ("pop", T_YT), ("ding", T_PR), ("cash", T_SAU), ("ding", T_DM), ("pop", T_DM + 0.42)]

if __name__ == "__main__":
    R.main([0.0, 1.2, T_TIME + 1.5, T_OPEN + 0.15, cue(1, "REEL"), T_SEND, T_CHAI + 0.4, T_MUS + 0.4, T_DAR + 0.1, T_PR + 0.7, T_SAU + 0.35, T_DM + 0.8], None, 61)
