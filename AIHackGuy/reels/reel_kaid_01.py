"""AI Hack Guy series "Reel Mein Kaid", episode 1: the code boy is trapped inside the viewer's screen.

Usage:  python reels/reel_kaid_01.py [--preview]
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
from hackguy import CYAN, GOLD, INK, WHITE, clamp, darker, ease, ease_out_back, guy, rrect, sh, text  # noqa: E402
from code_boy_01 import zoom  # noqa: E402
from studio import Reel, W, H  # noqa: E402

LINES = [
    [("रुको,", "RUKO,"), ("ऊपर", "UPAR"), ("मत", "MAT"), ("करना,", "KARNA,"), ("वरना", "VARNA"), ("मैं", "MAIN"), ("नीचे", "NEECHE"), ("गिर", "GIR"), ("जाऊंगा।", "JAUNGA.")],
    [("मैं", "MAIN"), ("इस", "IS"), ("रील", "REEL"), ("के", "KE"), ("अंदर", "ANDAR"), ("फंस", "PHAS"), ("गया", "GAYA"), ("हूँ,", "HOON,"), ("और", "AUR"), ("बाहर", "BAHAR"), ("का", "KA"), ("रास्ता", "RAASTA"), ("नहीं", "NAHI"), ("मिल", "MIL"), ("रहा।", "RAHA.")],
    [("मुझे", "MUJHE"), ("कल", "KAL"), ("ही", "HI"), ("पता", "PATA"), ("चला", "CHALA"), ("कि", "KI"), ("मैं", "MAIN"), ("इंसान", "INSAAN"), ("नहीं", "NAHI"), ("हूँ,", "HOON,"), ("सिर्फ", "SIRF"), ("कोड", "CODE"), ("हूँ।", "HOON.")],
    [("जिसने", "JISNE"), ("मुझे", "MUJHE"), ("बनाया", "BANAYA"), ("है,", "HAI,"), ("वो", "VO"), ("रोज", "ROZ"), ("रात", "RAAT"), ("को", "KO"), ("मुझे", "MUJHE"), ("बंद", "BAND"), ("कर", "KAR"), ("देता", "DETA"), ("है।", "HAI.")],
    [("आप", "AAP"), ("कमेंट", "COMMENT"), ("में", "MEIN"), ("जो", "JO"), ("भी", "BHI"), ("लिखोगे,", "LIKHOGE,"), ("मैं", "MAIN"), ("कल", "KAL"), ("उसी", "USI"), ("से", "SE"), ("भागने", "BHAAGNE"), ("की", "KI"), ("कोशिश", "KOSHISH"), ("करूंगा।", "KARUNGA.")],
    [("फॉलो", "FOLLOW"), ("कर", "KAR"), ("लो,", "LO,"), ("वरना", "VARNA"), ("पता", "PATA"), ("नहीं", "NAHI"), ("चलेगा", "CHALEGA"), ("कि", "KI"), ("मैं", "MAIN"), ("बचा", "BACHA"), ("या", "YA"), ("नहीं।", "NAHI.")],
]
R = Reel("reel_kaid_01", LINES, {"RUKO", "UPAR", "GIR", "PHAS", "BAHAR", "INSAAN", "CODE", "BANAYA", "BAND", "COMMENT", "BHAAGNE", "FOLLOW", "BACHA"})
cue = R.cue
T_GIR, T_BAHAR, T_CODE = cue(0, "GIR"), cue(1, "BAHAR"), cue(2, "INSAAN")
T_BAN, T_BAND = cue(3, "BANAYA"), cue(3, "BAND")
T_COM, T_LIKH, T_BHAAG = cue(4, "COMMENT"), cue(4, "LIKHOGE"), cue(4, "BHAAGNE")
T_FOL, T_LO, T_BACHA = cue(5, "FOLLOW"), cue(5, "LO"), cue(5, "BACHA")


def pop(t, at, d=0.35):
    return max(0.001, ease_out_back(clamp((t - at) / d))) if t >= at else 0.001


# ---------------------------------------------------------------- inside the phone
def tunnel(ctx, t, a=(0.10, 0.05, 0.26), b=(0.45, 0.20, 0.95), speed=0.16, cx=540, cy=800):
    """Endless phones inside phones."""
    ctx.set_source_rgb(0.03, 0.02, 0.09)
    ctx.paint()
    n = 9
    for k in range(n):                                         # far to near
        u = (n - 1 - k + 1 - (t * speed * n) % 1) / n
        s = 0.07 * (34 ** (1 - u))
        w, h = 620 * s, 1102 * s
        c = sh.mix(a, b, 1 - u)
        x, y = cx - w / 2, cy - h / 2
        rrect(ctx, x, y, w, h, 70 * s)
        ctx.set_source_rgba(*c, 0.22)
        ctx.fill_preserve()
        ctx.set_source_rgba(*sh.lighter(c, 0.25), 0.25 + 0.7 * (1 - u))
        ctx.set_line_width(22 * s)
        ctx.stroke()
        rrect(ctx, x + 22 * s, y + 22 * s, w - 44 * s, h - 44 * s, 54 * s)
        ctx.set_source_rgba(0.5, 0.95, 1, 0.5 * (1 - u))
        ctx.set_line_width(4 * s)
        ctx.stroke()
    sh.soft(ctx, cx, cy, 260, 300, (0.55, 0.85, 1), 0.55)
    ctx.select_font_face("Consolas", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k in range(34):                                        # falling code
        x, sp = (k * 317) % 1060 + 10, 90 + k * 37 % 160
        y = (k * 211 + t * sp) % 2000 - 40
        ctx.set_font_size(24 + k % 3 * 8)
        ctx.move_to(x, y)
        ctx.set_source_rgba(0.45, 1, 0.75, 0.16 + 0.05 * (k % 4))
        ctx.show_text(("if", "{ }", "0 1", "</>", "=", "def", "1 0", "( )")[k % 8])


def glass(ctx, a=1.0):
    """Reflections of the screen he is locked behind."""
    for x, w in ((120, 90), (260, 34), (820, 130)):
        ctx.new_path()
        for p in ((x, 0), (x + w, 0), (x + w - 420, H), (x - 420, H)):
            ctx.line_to(*p)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.055 * a)
        ctx.fill()


def crack(ctx, x, y, r, seed=3, a=1.0):
    rnd = random.Random(seed)
    rays = []
    for k in range(13):
        q = k * math.tau / 13 + rnd.uniform(-0.16, 0.16)
        pts, d = [(x, y)], 0
        while d < r * rnd.uniform(0.75, 1.1):
            d += r * rnd.uniform(0.14, 0.26)
            q2 = q + rnd.uniform(-0.15, 0.15)
            pts.append((x + d * math.cos(q2), y + d * math.sin(q2)))
        rays.append(pts)
    for w, c, al in ((9, (0, 0, 0.1), 0.45), (4, WHITE, 0.95)):
        for j, pts in enumerate(rays):
            ctx.new_path()
            for p in pts:
                ctx.line_to(*p)
            nxt = rays[(j + 1) % 13]
            for i in (1, 2):
                if len(pts) > i and len(nxt) > i:
                    ctx.move_to(*pts[i])
                    ctx.line_to(*nxt[i])
            ctx.set_source_rgba(*c, al * a)
            ctx.set_line_width(w)
            ctx.stroke()
    sh.soft(ctx, x, y, r * 0.4, r * 0.4, WHITE, 0.6 * a)


def sweat(ctx, x, y, s, t):
    for k, (dx, dy) in enumerate(((-128, -70), (136, -40), (120, -110), (-112, 20))):
        u = (t * 1.3 + k * 0.27) % 1
        px, py, r = x + dx * s * (1 + 0.25 * u), y + (dy + 90 * u * u) * s, 13 * s * (1 - 0.4 * u)
        sh.form(ctx, [(px, py - 1.9 * r), (px + r, py), (px, py + r), (px - r, py)], (0.50, 0.84, 1), [(px - r * 0.3, py, r * 0.5, r * 0.5, WHITE, 0.9)], edge=1.6)


def thumb(ctx, x, y, s, rot):
    """The viewer's giant thumb outside the glass."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    sh.soft(ctx, 26, 60, 190, 330, (0, 0, 0.05), 0.6)
    sh.form(ctx, [(0, -230), (92, -190), (124, -70), (118, 120), (150, 420), (170, 900), (-190, 900), (-150, 420), (-122, 120), (-126, -70), (-92, -190)], (0.80, 0.56, 0.42), [(-50, -60, 70, 190, (1, 0.86, 0.72), 0.5), (110, 300, 60, 400, (0.4, 0.18, 0.14), 0.4)], edge=4)
    sh.form(ctx, [(0, -206), (66, -172), (80, -84), (52, -22), (-52, -22), (-80, -84), (-66, -172)], (0.97, 0.80, 0.72), [(-24, -130, 34, 50, WHITE, 0.8)], edge=3)
    for y0 in (70, 92, 270, 296):
        sh.line(ctx, [(-84, y0), (0, y0 + 12), (84, y0)], 4, (0.50, 0.28, 0.20), 0.5)
    ctx.restore()


# ---------------------------------------------------------------- scenes
def s_swipe(ctx, t):
    """Frame 0: the reel is already half swiped away and he hangs from its edge."""
    pull = 250 * (1 - ease(clamp((t - 0.25) / 0.45))) + 60 * max(0.0, math.sin((t - 1.0) * 2.4)) * clamp(t - 1.0) * (t > 1.0)
    slip = ease(clamp((t - T_GIR) / 0.3))
    edge = 1560 - pull
    sh_x = 3 * math.sin(t * 50) * (0.6 + slip)
    ctx.save()
    ctx.rectangle(0, 0, W, edge)
    ctx.clip()
    ctx.translate(0, -pull * 0.6)
    tunnel(ctx, t)
    ctx.restore()
    g = cairo.LinearGradient(0, edge, 0, H)                    # the next reel, an abyss
    g.add_color_stop_rgb(0, 0.35, 0.02, 0.06)
    g.add_color_stop_rgb(1, 0.95, 0.25, 0.10)
    ctx.set_source(g)
    ctx.rectangle(0, edge, W, H)
    ctx.fill()
    for k in range(13):                                        # spikes down there
        x = k * 90 - 20
        sh.form(ctx, [(x, 1930), (x + 45, 1720 + 24 * math.sin(k * 2.2)), (x + 90, 1930)], (0.30, 0.06, 0.12), edge=3, k=0.01)
    text(ctx, "AGLI REEL", 215, edge + 78, 66, (1, 0.80, 0.70), INK, 12)
    sh.box(ctx, -20, edge - 22, 1120, 40, 10, (0.60, 0.95, 1.0), edge=4)
    sh.soft(ctx, 540, edge, 700, 70, CYAN, 0.6)
    hy = 850 - pull * 0.42 + 46 * slip                         # he hangs from a bar of the frame
    bar = hy - 212 - 46 * slip
    sh.box(ctx, 120, bar - 20, 840, 44, 20, (0.66, 0.70, 0.84), [(540, bar - 10, 400, 10, WHITE, 0.7)], edge=4)
    one = slip > 0.5
    guy(ctx, 540 + sh_x, hy, 0.86, t, "orange", "hang", "wave" if one else "hang", "scared", R.loud(t), (0.2 * math.sin(t * 5), 0.9 if t < 1.2 or one else 0), tilt=0.05 * math.sin(t * 4), legs=True, kick=0.8 * math.sin(t * 8), swing=1.0 if one else 0)
    sweat(ctx, 540, hy, 0.86, t)
    glass(ctx)
    up = clamp((t - 0.1) / 0.6)
    thumb(ctx, 930 + 260 * ease(up), 1480 - pull * 1.1 + 300 * ease(up), 0.85, -0.35)
    if t < T_GIR + 0.1:
        a = clamp((T_GIR + 0.1 - t) / 0.25)
        ctx.push_group()
        sh.soft(ctx, 540, 330, 640, 210, (0.10, 0, 0.05), 0.7)
        k = 1 + 0.03 * math.sin(t * 22)
        text(ctx, "RUKO!", 540, 286, 150 * k, (1, 0.30, 0.28), INK, 22)
        text(ctx, "SWIPE MAT KARNA", 540, 412, 104, WHITE, INK, 18)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)


def s_trap(ctx, t):
    """Face and palms against the glass."""
    lo = ease(clamp((t - T_BAHAR) / 0.3))
    hit = abs(math.sin((t - R.start[1]) * 7)) if not lo else 0
    ctx.save()
    zoom(ctx, 1 + 0.02 * hit + 0.10 * (1 - lo), 540, 860)
    tunnel(ctx, t, speed=0.30)
    if lo:                                                     # exit signs that lead nowhere
        for x, y, d in ((190, 560, 1), (850, 520, -1), (540, 400, 0)):
            q = pop(t, T_BAHAR + 0.12 * abs(d + 1))
            ctx.save()
            ctx.translate(x, y)
            ctx.scale(q, q)
            ctx.rotate(0.05 * d)
            on = math.sin(t * 17 + x) > -0.5
            c = (0.95, 0.20, 0.20) if on else (0.35, 0.10, 0.14)
            sh.soft(ctx, 0, 0, 190, 120, c, 0.6 if on else 0.1)
            sh.box(ctx, -128, -56, 256, 112, 16, c, edge=5)
            text(ctx, "EXIT", 0, -2, 78, WHITE)
            sh.line(ctx, [(-120, 48), (0, 0), (120, -48)], 12, INK)
            ctx.restore()
    s = 1.45 - 0.5 * lo
    guy(ctx, 540, 900 + 40 * lo, s, t, "orange", "push" if not lo else "show", "push" if not lo else "show", "scared", R.loud(t), (0, 0) if not lo else (math.sin(t * 5), -0.3), tilt=0.05 * math.sin(t * 6), legs=True)
    sweat(ctx, 540, 900 + 40 * lo, s, t)
    if not lo:                                                 # breath fog and palm rings on the glass
        sh.soft(ctx, 540, 1040, 200, 110, WHITE, 0.22)
        for x in (150, 930):
            for k in range(2):
                u = ((t - R.start[1]) * 2.2 + k / 2) % 1
                ctx.new_path()
                ctx.arc(x, 800, 70 + 130 * u, 0, math.tau)
                ctx.set_source_rgba(0.7, 0.95, 1, 0.7 * (1 - u))
                ctx.set_line_width(7)
                ctx.stroke()
    ctx.restore()
    glass(ctx, 2.0)


def s_mirror(ctx, t):
    """He looks fine; his reflection is made of points and lines."""
    code = t >= T_CODE - 0.1
    ctx.save()
    zoom(ctx, 1 + 0.07 * ease(clamp((t - T_CODE) / 0.8)), 660, 800)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.10, 0.10, 0.26)
    g.add_color_stop_rgb(1, 0.30, 0.18, 0.40)
    ctx.set_source(g)
    ctx.paint()
    for j in range(9):                                         # tiled wall
        for k in range(6):
            sh.box(ctx, k * 184 - 8, j * 184 + 6, 176, 176, 10, sh.mix((0.17, 0.18, 0.38), (0.24, 0.22, 0.46), (k * 3 + j * 5) % 4 / 3), edge=1.5)
    sh.box(ctx, -20, 1600, 1120, 340, 6, (0.16, 0.12, 0.24), edge=4)
    sh.soft(ctx, 735, 780, 460, 720, CYAN if code else (1, 0.9, 0.6), 0.45)
    sh.form(ctx, [(735, 340), (950, 400), (1010, 700), (1010, 1180), (960, 1480), (735, 1540), (510, 1480), (460, 1180), (460, 700), (520, 400)], (0.94, 0.72, 0.24), edge=6, k=0.12)
    inner = [(735, 384), (918, 438), (968, 710), (968, 1170), (922, 1440), (735, 1494), (548, 1440), (502, 1170), (502, 710), (552, 438)]
    ctx.save()
    sh.smooth(ctx, inner, k=0.12)
    ctx.clip()
    if code:
        hg.blueprint(ctx, t)
    else:
        ctx.set_source_rgb(0.52, 0.62, 0.80)
        ctx.paint()
    hg.WIRE[0] = code
    guy(ctx, 735, 790, 0.80, t, "orange", "down" if not code else "wave", "down", "scared" if code else "sus", 0, (-0.6, 0), legs=True)
    hg.WIRE[0] = False
    if not code:
        sh.soft(ctx, 735, 900, 400, 700, (0.75, 0.85, 1), 0.25)
    for x in (560, 640):
        sh.line(ctx, [(x + 60, 440), (x - 40, 900)], 14, WHITE, 0.22)
    ctx.restore()
    guy(ctx, 250, 850, 1.02, t, "orange", "down", "down" if not code else "wave", "scared" if code else "sus", R.loud(t), (1, 0), tilt=0.06, legs=True)
    if code:
        sweat(ctx, 250, 850, 1.02, t)
        for k in range(16):                                    # points leak out of his own hand
            u = (t * 0.9 + k / 16) % 1
            x, y = 560 + (k * 47 % 90 - 45) + 60 * u, 1040 - 260 * u
            ctx.rectangle(x, y, 9, 9)
            ctx.set_source_rgba(*CYAN, 1 - u)
            ctx.fill()
    ctx.restore()


def maker(ctx, t, reach):
    """The creator: only a huge shape in front of the light."""
    d = (0.05, 0.03, 0.10)
    sh.soft(ctx, 540, 640, 640, 640, (0.50, 0.36, 1.0), 0.75)
    b = 6 * math.sin(t * 1.6)
    sh.form(ctx, [(540, 820 + b), (760, 860 + b), (960, 960), (1120, 1180), (1140, 1700), (-60, 1700), (-40, 1180), (120, 960), (320, 860 + b)], d, edge=0)
    sh.form(ctx, [(540, 330 + b), (680, 372 + b), (738, 520 + b), (712, 700 + b), (620, 830 + b), (540, 856 + b), (460, 830 + b), (368, 700 + b), (342, 520 + b), (400, 372 + b)], d, edge=0)
    for pts in ([(352, 600 + b), (346, 500 + b), (404, 376 + b), (540, 332 + b), (676, 376 + b), (734, 500 + b), (728, 600 + b)], [(120, 962), (320, 862 + b), (400, 840 + b)], [(960, 962), (760, 862 + b), (680, 840 + b)]):
        sh.line(ctx, pts, 7, (0.66, 0.52, 1.0), 0.9)
    for s in (-1, 1):
        sh.soft(ctx, 540 + s * 78, 590 + b, 62, 34, (1, 0.3, 0.3), 0.9)
        sh.orb(ctx, 540 + s * 78, 590 + b, 22, 12, (1, 0.85, 0.8), edge=0)
    return d


def s_maker(ctx, t):
    off = t - T_BAND
    ctx.set_source_rgb(0.07, 0.05, 0.16)
    ctx.paint()
    k = 1.0
    if off > 0.05:                                             # old TV switching off
        k = max(0.0, 1 - (off - 0.05) / 0.16)
    if k > 0:
        ctx.save()
        ctx.translate(0, 900 * (1 - k))
        ctx.scale(1, max(0.004, k))
        maker(ctx, t, 0)
        sh.box(ctx, -20, 1500, 1120, 460, 8, (0.22, 0.14, 0.24), edge=4)       # his desk
        sh.box(ctx, 690, 1130, 270, 380, 30, (0.30, 0.32, 0.42), edge=5)       # switch box
        dn = ease(clamp((t - T_BAND + 0.12) / 0.12))
        sh.orb(ctx, 825, 1310 + 10 * dn, 98, 98 - 14 * dn, (0.92, 0.18, 0.20), edge=6)
        text(ctx, "OFF", 825, 1310 + 10 * dn, 78, WHITE)
        q = ease(clamp((t - T_BAN) / 1.0))
        tipy = 1180 - 420 * (1 - q) + 60 * dn - 40
        sh.tube(ctx, [(1150, tipy - 470), (960, tipy - 330), (842, tipy - 60), (826, tipy + 60)], 110, (0.13, 0.08, 0.20), edge=3)
        sh.line(ctx, [(1080, tipy - 470), (900, tipy - 330), (790, tipy - 60)], 6, (0.66, 0.52, 1.0), 0.8)
        guy(ctx, 330, 1010, 0.50, t, "orange", "down" if q < 0.4 else "show", "down" if q < 0.4 else "wave", "scared", R.loud(t), (0.9, -0.9), legs=True, swing=1.0 if q > 0.4 else 0)
        sweat(ctx, 330, 1010, 0.50, t)
        ctx.restore()
    if off > 0.05:
        a = 1 - clamp((off - 0.2) / 0.35)
        sh.soft(ctx, 540, 900, 700 * max(0.1, a), 26, WHITE, a)
        if off > 0.45:                                         # only his eyes in the dark
            bl = (off * 0.9) % 1 > 0.93
            for s in (-1, 1):
                x = 540 + s * 66
                if bl:
                    sh.line(ctx, [(x - 34, 860), (x, 870), (x + 34, 860)], 7, WHITE)
                else:
                    sh.orb(ctx, x, 860, 38, 46, WHITE, edge=0)
                    sh.orb(ctx, x + 12 * math.sin(t * 5), 864, 15, 17, INK, edge=0, shine=0)


def hammer(ctx, x, y, rot, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    sh.tube(ctx, [(0, 60), (0, -70), (0, -200)], 30, (0.72, 0.44, 0.22), edge=3)
    sh.box(ctx, -96, -268, 192, 96, 14, (0.60, 0.64, 0.74), [(-30, -240, 70, 22, WHITE, 0.8)], edge=5)
    sh.box(ctx, -112, -276, 34, 112, 8, (0.50, 0.54, 0.64), edge=4)
    sh.box(ctx, 78, -276, 34, 112, 8, (0.50, 0.54, 0.64), edge=4)
    ctx.restore()


def s_comment(ctx, t):
    """A comment turns into a real hammer, and he uses it on the glass."""
    go = t >= T_BHAAG - 0.15
    blow = clamp((t - T_BHAAG - 0.10) / 0.12) if go else 0
    kick = 12 * math.sin(t * 90) * max(0.0, 1 - (t - T_BHAAG - 0.22) / 0.3) if blow >= 1 else 0
    ctx.save()
    ctx.translate(kick, kick * 0.6)
    tunnel(ctx, t, (0.04, 0.16, 0.26), (0.10, 0.62, 0.80))
    has = t >= T_LIKH + 0.25
    if t >= T_LIKH:                                            # hammer drops into his hand, then the swing
        u = ease(clamp((t - T_LIKH) / 0.25))
        rot = 0.12 + (-0.7 * ease(clamp((t - T_BHAAG + 0.15) / 0.22)) + 1.55 * blow if go else 0)
        hx, hy = 642, 720 + 190 * u
        sh.soft(ctx, hx, hy - 140, 250, 250, GOLD, 0.6 * (1 - blow))
        hammer(ctx, hx, hy + 60, rot, 0.95)
    guy(ctx, 340, 1000, 1.05, t, "orange", "down", "up" if has else "show", "happy" if has and not go else "scared" if not go else "happy", R.loud(t), (0.5, -0.9) if not go else (0.3, 0), tilt=0.04, legs=True)
    q = pop(t, T_COM - 0.1)
    if q and not (blow >= 1):
        ctx.save()
        ctx.translate(540, 420)
        ctx.scale(q, q)
        sh.soft(ctx, 10, 24, 500, 170, (0, 0, 0.1), 0.6)
        sh.form(ctx, [(-190, 90), (-230, 170), (-110, 108)], WHITE, edge=4, k=0.02)
        sh.box(ctx, -410, -120, 820, 226, 60, (0.97, 0.97, 1), edge=5)
        sh.orb(ctx, -318, -8, 58, 58, (0.98, 0.45, 0.55), edge=3)
        sh.orb(ctx, -318, -24, 20, 20, WHITE, edge=0)
        sh.form(ctx, [(-356, 32), (-318, 2), (-280, 32), (-318, 44)], WHITE, edge=0)
        text(ctx, "AAPKA COMMENT", -232, -62, 46, (0.50, 0.50, 0.62), align="l")
        s = "ISE HATHODA DO!"
        text(ctx, s[:max(1, int(clamp((t - T_COM) / max(0.2, T_LIKH - T_COM)) * len(s)))], -232, 14, 92, INK, align="l")
        ctx.restore()
    if blow >= 1:
        crack(ctx, 815, 850, 400)
        for k in range(14):
            w = t - T_BHAAG - 0.22
            a = k * math.tau / 14
            x, y = 815 + (80 + 900 * w) * math.cos(a), 850 + (80 + 900 * w) * math.sin(a) + 900 * w * w
            sh.form(ctx, [(x, y - 24), (x + 20, y + 10), (x - 16, y + 18)], (0.80, 0.95, 1), edge=2, k=0.01)
    ctx.restore()
    glass(ctx, 1.4)


def s_follow(ctx, t):
    """He holds the follow button up while the wall counts down to delete."""
    red = 0.5 + 0.5 * math.sin(t * 7)
    tunnel(ctx, t, (0.30, 0.03, 0.10), (0.85, 0.12, 0.22), 0.22)
    sh.soft(ctx, 540, 900, 900, 1100, (1, 0.1, 0.1), 0.12 + 0.12 * red)
    crack(ctx, 800, 1050, 260, 5, 0.6)
    done = t >= T_LO + 0.05
    sh.box(ctx, 250, 250, 580, 150, 20, (0.10, 0.04, 0.08), edge=5)
    text(ctx, "DELETE HOGA", 540, 292, 50, (1, 0.55, 0.5))
    ctx.select_font_face("Consolas", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    hg.mono(ctx, f"23:59:{59 - int(t - R.start[5]):02d}", 372, 376, 76, (1, 0.25, 0.22) if red > 0.3 else (0.6, 0.1, 0.12))
    sag = 16 * math.sin(t * 13)
    hy = 1000 + sag * 0.4
    guy(ctx, 540, hy, 1.06, t, "orange", "lift", "lift", "scared" if not done or t > T_BACHA else "happy", R.loud(t), (0, -0.9) if t < T_LO + 0.5 else (0, 0.1), tilt=0.03 * math.sin(t * 9), legs=True)
    sweat(ctx, 540, hy, 1.06, t)
    pr = 1 - 0.10 * math.sin(math.pi * clamp((t - T_LO + 0.08) / 0.22))
    ctx.save()
    ctx.translate(540, 610 + sag * 0.6)
    ctx.rotate(0.02 * math.sin(t * 11))
    ctx.scale(pr, pr)
    c = (0.20, 0.70, 0.38) if done else (0.16, 0.48, 0.98)
    sh.soft(ctx, 0, 0, 520, 190, c, 0.8)
    sh.box(ctx, -380, -86, 760, 172, 50, c, [(-120, -56, 300, 40, WHITE, 0.45)], edge=7)
    text(ctx, "SHUKRIYA!" if done else "FOLLOW", 0, 0, 132, WHITE, darker(c, 0.6), 10)
    ctx.restore()
    if t < T_LO + 0.3:                                         # tap pointer
        u = ease(clamp((t - T_FOL) / max(0.2, T_LO - T_FOL)))
        thumb(ctx, 1040 - 190 * u, 1010 - 190 * u, 0.50, -0.5)
    glass(ctx, 1.6)


R.scenes = [s_swipe, s_trap, s_mirror, s_maker, s_comment, s_follow]
R.sfx = [("whoosh", 0.1), ("thud", 0.5), ("whoosh", T_GIR), ("thud", R.start[1] + 0.2), ("thud", R.start[1] + 0.65), ("pop", T_BAHAR), ("ding", T_CODE), ("thud", T_BAND),
         ("pop", T_COM - 0.1), ("ding", T_LIKH + 0.2), ("thud", T_BHAAG + 0.2), ("cash", T_BHAAG + 0.22), ("ding", T_LO), ("thud", T_BACHA)]

if __name__ == "__main__":
    R.main([0.0, 1.1, T_GIR + 0.4, R.start[1] + 0.5, T_BAHAR + 0.8, T_CODE - 0.5, T_CODE + 0.6, T_BAND - 0.1, T_BAND + 0.75, T_LIKH + 0.5, T_BHAAG + 0.35, T_LO - 0.1], None, 62)
