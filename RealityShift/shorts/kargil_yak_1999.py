"""Reality Shift Short - "Ek khoye hue yak ne Kargil ka raaz khol diya" (~21 s, 5 scenes / 10 shots).

Same shape as Meghdoot 1984 (101% APV, 70% stayed): a small surprising fact in line 1, one fact a line, the tricolour as
the payoff, loop. Full-frame painted art (core/figures.py, core/himalaya.py), new brown Kargil hills, yak and shepherd.

Facts (see SOURCES): in early May 1999 the shepherd Tashi Namgyal of Garkhun (Batalik sector) went up the hills to look
for his lost yak; through his binoculars he saw strangers digging bunkers on the ridge; he told the Army (Punjab Regiment
post); the next day a patrol confirmed the intrusion; Operation Vijay took the peaks back. Tashi Namgyal died in Dec 2024.
The intruders are not named or drawn as any real person.

Usage:
  python make.py kargil_yak_1999 --check | --preview | --kiki-export
  python make.py kargil_yak_1999
"""

import importlib
import json
import math
import sys

import cairo

from core import airwar as aw
from core import delivery
from core import engine
from core import figures as fg
from core import himalaya as hm
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, flag, flash, form, mix, person, soft, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "KARGIL 1999 SHEPHERD TASHI NAMGYAL LOST YAK SPOTTED INTRUDERS"
OUTPUTS = {"edge": "kargil_yak_1999_short.mp4", "files": "kargil_yak_1999_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "amber", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 90
MUSIC_STYLE = "veer"
MUSIC_VOLUME = 0.16
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 27.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "The Tribune: Ladakhi shepherd who alerted Army about Pakistani intrusion in Kargil passes away (Dec 2024) - "
    "https://www.tribuneindia.com/news/india/ladakhi-shepherd-who-alerted-army-about-pakistani-intrusion-in-kargil-passes-away/",
    "Deccan Herald: Who was Tashi Namgyal, shepherd who alerted Indian Army about 1999 intrusions - "
    "https://www.deccanherald.com/india/who-was-tashi-namgyal-shepherd-who-alerted-indian-army-about-1999-pakistan-intrusions-passes-away-3327715",
    "India TV: Tashi Namgyal, the shepherd who alerted the Army in the Kargil war - "
    "https://www.indiatvnews.com/jammu-and-kashmir/jammu-and-kashmir-tashi-namgyal-the-heroic-shepherd-who-alerted-indian-army-about-pakistan-intrusions-in-kargil-war-dies-2024-12-21-967367",
    "Kargil War / Operation Vijay (Wikipedia) - https://en.wikipedia.org/wiki/Kargil_War",
]

SPEC = [
    {"key": "yak", "accent": GOLD, "text": "", "visual": "A lone yak on a brown Kargil ridge; through binoculars, strangers digging on the peak",
     "vo": [("hook", [("एक खोए हुए याक ने,", "EK KHOYE HUE YAK NE,"), ("कारगिल का राज", "KARGIL KA RAAZ"), ("खोल दिया।", "KHOL DIYA.")])]},
    {"key": "tashi", "accent": SKY, "text": "", "visual": "May 1999: shepherd Tashi Namgyal climbs the slope past his village, looking for the yak",
     "vo": [("tell", [("मई उन्नीस सौ निन्यानवे में,", "MAY 1999 MEIN,"), ("चरवाहा ताशी नामग्याल", "CHARWAHA TASHI NAMGYAL"),
                      ("अपना याक ढूंढने", "APNA YAK DHOONDHNE"), ("पहाड़ पर चढ़ा।", "PAHAD PAR CHADHA.")])]},
    {"key": "doorbeen", "accent": RED, "text": "", "visual": "He raises his binoculars; men dig bunkers high on the ridge",
     "vo": [("low", [("दूरबीन से पहाड़ देखा तो,", "DOORBEEN SE PAHAD DEKHA TO,"), ("ऊपर अनजान लोग", "UPAR ANJAAN LOG"), ("बंकर खोद रहे थे।", "BUNKER KHOD RAHE THE.")])]},
    {"key": "sena", "accent": SAFFRON, "text": "", "visual": "Tashi runs down to the Army post and points up; the officer confirms",
     "vo": [("build", [("उसने भागकर सेना को बताया,", "USNE BHAAGKAR SENA KO BATAYA,"), ("तो अगले दिन", "TO AGLE DIN"), ("घुसपैठ पक्की हो गई।", "GHUSPAITH PAKKI HO GAYI.")])]},
    {"key": "vijay", "accent": GREEN, "text": "", "visual": "Operation Vijay: jawans climb, the tricolour goes up on the peak; Tashi and the yak below; loop",
     "vo": [("punch", [("फिर ऑपरेशन विजय में,", "PHIR OPERATION VIJAY MEIN,"), ("हमारे जवानों ने", "HAMARE JAWANON NE"), ("चोटियों पर तिरंगा लहराया।", "CHOTIYON PAR TIRANGA LEHRAYA.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "YAK": GOLD, "KARGIL": RED, "RAAZ": GOLD, "1999": GOLD, "TASHI": SAFFRON, "NAMGYAL": SAFFRON, "DOORBEEN": SKY, "ANJAAN": RED,
    "BUNKER": RED, "SENA": GREEN, "PAKKI": GOLD, "VIJAY": SAFFRON, "JAWANON": GREEN, "TIRANGA": GREEN,
}

MAROON = (hexc("#A8404A"), hexc("#7A2230"), hexc("#3A0E16"))
fg.WHO.update({
    "tashi": {"skin": (hexc("#E8B48A"), hexc("#B87A52"), hexc("#5E3620")), "cloth": MAROON, "hat": "hair", "tache": "#2A2020",
              "hair": "#1E1818", "age": 0.45, "iris": "#2A1A10", "medals": 0},
})


# ============================================================ places and props

def _hills(c, y0):
    """Kargil in May: bare brown ridges with snow only on the tops, a dry slope in front."""
    vgrad(c, ((0, "#1C5AA8"), (.3, "#4C92D0"), (.55, "#A8D4EE"), (1, "#E4F2F8")))
    glow(c, 830, 300, 560, hexc("#FFF6E0"), .8)
    circle(c, 830, 300, 70, hexc("#FFFDF4"))
    for k, (x, y, s) in enumerate(((170, 260, .9), (640, 180, 1.0))):
        fg.cloud(c, x, y, s, hexc("#FFFFFF"), hexc("#B8CCE0"), k)
    hm.ridge(c, y0 - 120, 520, hexc("#F2EDE6"), hexc("#8A7C78"), 21, 6, hexc("#D8E4EE"), rock="#6A5848")
    hm.ridge(c, y0 - 30, 380, hexc("#C89A6E"), hexc("#5A3A26"), 33, 5, hexc("#E8D8C4"), rock="#3A2618")
    g = cairo.LinearGradient(0, y0 - 40, 0, H)
    for at, col in ((0, "#C49468"), (.35, "#9A6C46"), (1, "#5A3C24")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.move_to(-200, y0 + 10)
    c.curve_to(200, y0 - 60, 520, y0 + 40, 760, y0 - 10)
    c.curve_to(940, y0 - 50, 1100, y0 + 10, W + 200, y0 - 30)
    c.line_to(W + 200, H + 200)
    c.line_to(-200, H + 200)
    c.close_path()
    c.set_source(g)
    c.fill()
    for k in range(40):                                                # stones and dry tufts
        u = rnd(k, 41)
        x, y = rnd(k, 42) * W, y0 + 60 + (H - y0) * u ** 1.2
        r = 10 + 34 * u
        soft(c, x, y + r * .4, r * 1.2, r * .3, (0, 0, 0), .25)
        fg.smooth(c, [(x - r, y), (x - r * .4, y - r * .7), (x + r * .5, y - r * .6), (x + r, y), (x, y + r * .3)], k=.2)
        rgba(c, mix(hexc("#B89A80"), hexc("#5A4434"), rnd(k, 43)))
        c.fill()
        if k % 3 == 0:
            for j in range(5):
                line(c, [(x + r * 1.6 + 6 * j, y + 4), (x + r * 1.6 + 6 * j + 8 * (rnd(j, k) - .5), y - 12 - 10 * rnd(j, k + 1))], hexc("#8A8A3A"), 2.4, .8)


def hills(ctx, t, y0=1150):
    fg.stamp(ctx, fg.cached(("kargil_hills", y0), lambda c: _hills(c, y0)))
    for k in range(4):                                                 # drifting dust
        x = (k * 340 + t * (40 + 20 * k)) % (W + 600) - 300
        soft(ctx, x, y0 - 40 + 90 * k, 280, 24, hexc("#F0E0C8"), .22)


def yak(ctx, x, y, s, t, flip=False, graze=0.0):
    """A shaggy dark yak, standing, head to +x (about 560 wide at s=1); graze lowers the head."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    fur = (hexc("#5A4434"), hexc("#2E2018"), hexc("#120A06"))
    sw = 4 * math.sin(t * 2.2)
    contact(ctx, 0, 0, 280, .4)
    for lx in (-190, -130, 120, 180):                                  # legs
        tube(ctx, [(lx, -170), (lx + 4, -60), (lx, -6)], [26, 20, 18], fur, 8, 1)
        fg.smooth(ctx, [(lx - 20, -4), (lx + 20, -4), (lx + 18, 6), (lx - 18, 6)], k=.1)
        rgba(ctx, hexc("#1A1410"))
        ctx.fill()
    form(ctx, [(-260, -170), (-270, -270), (-200, -350), (-40, -360), (100, -400), (190, -370), (240, -300), (250, -180), (120, -130), (-150, -130)],
         fur[0], fur[2], (-100, -400), (60, -130), k=.17, w=2, blobs=[(40, -360, 140, 40, hexc("#7A5E48"), .6)])
    for k in range(46):                                                # hanging skirt of long hair
        u = k / 45
        bx = lerp(-262, 246, u)
        by = -200 + 40 * math.sin(u * math.pi) * -1
        ln = 90 + 40 * rnd(k, 3)
        ctx.move_to(bx, by)
        ctx.curve_to(bx + 6, by + ln * .4, bx - 4 + sw, by + ln * .7, bx + 2 + sw * 1.4, by + ln)
        stroke(ctx, mix(fur[1], fur[0], rnd(k, 4)), 7, .95)
    tl = [(-262, -300), (-300, -240), (-310 + sw * 2, -150)]           # tail
    line(ctx, tl, fur[2], 12)
    soft(ctx, -312 + sw * 2, -130, 18, 40, fur[1], .9)
    hy = lerp(-300, -150, graze)                                       # head
    ctx.save()
    ctx.translate(250, hy)
    ctx.rotate(lerp(-.1, .5, graze))
    form(ctx, [(-40, -50), (40, -60), (110, -30), (130, 20), (100, 50), (20, 50), (-40, 30)], fur[0], fur[2], (0, -60), (100, 50), k=.2, w=1.6)
    horn = (hexc("#F4ECDC"), hexc("#C8B898"), hexc("#5A4E3A"))
    for d in (-1, 1):                                                  # horns: thick at the base, curving out and up
        tube(ctx, [(20, -40), (20 + 34 * d, -66), (34 + 52 * d, -104), (26 + 44 * d, -140)], [13, 10, 6, 2.5], horn, 8, 1.2)
    circle(ctx, 70, -20, 7, hexc("#0A0604"))
    circle(ctx, 68, -22, 2.4, hexc("#FFFFFF"), .8)
    circle(ctx, 118, 26, 6, hexc("#0A0604"), .7)
    for k in range(10):                                                # forelock
        ctx.move_to(0 + 8 * k, -50)
        ctx.curve_to(4 + 8 * k, -20, 10 + 8 * k, 0, 6 + 8 * k, 20)
        stroke(ctx, fur[1], 5, .9)
    ctx.restore()
    ctx.restore()


def binoculars(ctx, x, y, s, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    for d in (-1, 1):
        form(ctx, [(d * 52 - 30, -26), (d * 52 + 30, -26), (d * 52 + 34, 40), (d * 52 - 34, 40)], hexc("#4A4A50"), hexc("#141418"), (0, -26), (0, 40), k=.1, w=1.6)
        circle(ctx, d * 52, 44, 30, hexc("#1A1A20"))
        circle(ctx, d * 52 - 8, 38, 10, hexc("#8AB8E0"), .7)
    rrect(ctx, -22, -6, 44, 22, 6)
    rgba(ctx, hexc("#2A2A30"))
    ctx.fill()
    ctx.restore()


def _cap(c, extra):
    """Ladakhi woollen cap with a dark fur brim over the hair, and a bright sash tied over the robe."""
    form(c, [(-60, -820), (-58, -872), (-32, -904), (0, -912), (32, -904), (58, -872), (60, -820)], hexc("#C24A50"), hexc("#5A1420"),
         (-40, -910), (40, -830), k=.18, w=1.6)
    form(c, [(-64, -818), (-62, -846), (0, -854), (62, -846), (64, -818), (0, -826)], hexc("#4A3A30"), hexc("#140C08"), (0, -854), (0, -818), k=.2, w=1.2)
    circle(c, 0, -914, 9, hexc("#F2CC6A"))
    form(c, [(-78, -478), (78, -478), (80, -436), (-80, -436)], hexc("#FF9A3A"), hexc("#B8401A"), (0, -478), (0, -436), k=.05, w=1.4)
    for d in (0, 1):
        form(c, [(30 + 14 * d, -444), (46 + 16 * d, -444), (50 + 18 * d, -380), (36 + 16 * d, -382)], hexc("#FF9A3A"), hexc("#B8401A"), (0, -444), (0, -380), k=.1, w=1.2)
    if extra:
        extra()


def cap_for(ctx, extra=None):
    return lambda: _cap(ctx, extra)


def diggers(ctx, t, x0, y0, s):
    """Far strangers digging on the crest, as dark cut-outs, plus a growing stone sangar."""
    for k in range(5):
        x = x0 + 150 * k * s
        sw = math.sin(t * 5 + k * 1.3)

        def tool(k=k, sw=sw):
            ang = -.9 + .9 * sw
            hx, hy = 60 + 60 * math.cos(ang), -560 + 80 * math.sin(ang)
            fg.sleeve(ctx, fg.WHO["jawan"], (-88, -676), (-20, -560), (hx - 20, hy), "fist", -1)
            fg.sleeve(ctx, fg.WHO["jawan"], (88, -676), (100, -580), (hx + 20, hy + 10), "fist", 1)
            line(ctx, [(hx - 40, hy - 60), (hx + 140 * math.cos(ang + 1.2), hy + 260 * math.sin(ang + 1.2) + 120)], (0, 0, 0), 14)
        fg.silhouette(ctx, lambda k=k, x=x, tool=tool: person(ctx, x, y0, .2 * s, t + k, "guard", "none", "firm", flip=k % 2 == 1, arms=tool),
                      hexc("#1A120E"), rim=hexc("#E8C49A"))
    for j in range(8):
        sx = x0 - 60 * s + 90 * j * s
        fg.smooth(ctx, [(sx, y0 + 6), (sx + 84 * s, y0 + 6), (sx + 78 * s, y0 - 40 * s), (sx + 6 * s, y0 - 44 * s)], k=.2)
        rgba(ctx, mix(hexc("#6A5442"), hexc("#3A2A1E"), rnd(j, 5)))
        ctx.fill()


def bino_mask(ctx, t):
    """Two round eyepieces over the view."""
    ctx.push_group()
    rgba(ctx, hexc("#05060A"))
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    for cx in (340, 740):
        ctx.new_sub_path()
        ctx.arc(cx, 900, 360, 0, math.tau)
    ctx.fill()
    ctx.pop_group_to_source()
    ctx.paint()
    for cx in (340, 740):                                              # dark rim of each eyepiece
        ctx.new_sub_path()
        ctx.arc(cx, 900, 352, 0, math.tau)
        stroke(ctx, hexc("#05060A"), 18, .7)
    line(ctx, [(540, 820), (540, 980)], (1, 1, 1), 2, .4)
    for k in range(-4, 5):
        line(ctx, [(540 + 30 * k, 900), (540 + 30 * k, 900 - (14 if k % 2 else 26))], (1, 1, 1), 2, .4)


def crest_view(ctx, t):
    """What the binoculars see: the rocky crest close, strangers digging."""
    vgrad(ctx, ((0, "#3A80C8"), (.6, "#A8D4EE"), (1, "#E4F2F8")))
    form(ctx, [(-200, 1100), (100, 880), (380, 760), (600, 720), (800, 780), (1300, 940), (1300, 2100), (-200, 2100)],
         hexc("#C89A6E"), hexc("#4A2E1C"), (0, 720), (0, 1500), k=.1, w=2,
         blobs=[(300, 900, 200, 50, hexc("#F2EDE6"), .6), (800, 880, 160, 40, hexc("#F2EDE6"), .5)])
    diggers(ctx, t, 300, 790, 1.0)


def shade_top(ctx, a):
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, .02, .03, .08, a)
    g.add_color_stop_rgba(1, .02, .03, .08, 0)
    ctx.set_source(g)
    ctx.rectangle(-200, 0, W + 400, 700)
    ctx.fill()


def close_up(ctx, t, who, mood, s, cy, bg, x=540, tint="#0A0C14", shade_a=.3, warm="#FFD8A0", **kw):
    ctx.save()
    camera(ctx, 1.5, 540, 700)
    bg(ctx, t)
    ctx.restore()
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc(tint), shade_a)
    ctx.fill()
    glow(ctx, x - 180, cy - 80, 640, hexc(warm), .34)
    person(ctx, x, cy + 800 * s, s, t, who, full=False, mood=mood, **kw)


def village(ctx, x, y, s):
    """Small flat-roofed Ladakhi houses, white walls, dark window frames."""
    for k in range(4):
        hx, hw, hh = x + 130 * k * s, (90 + 20 * rnd(k, 2)) * s, (70 + 20 * rnd(k, 3)) * s
        ctx.rectangle(hx, y - hh, hw, hh)
        rgba(ctx, hexc("#F2EADC"))
        ctx.fill()
        ctx.rectangle(hx - 4 * s, y - hh - 10 * s, hw + 8 * s, 12 * s)
        rgba(ctx, hexc("#6A4A30"))
        ctx.fill()
        ctx.rectangle(hx + hw * .35, y - hh * .7, hw * .3, hh * .35)
        rgba(ctx, hexc("#2A1A10"))
        ctx.fill()


# ============================================================ scenes

class Yak(Cued):
    def beats(self, d):
        return {"k": max(1.1, self.cue("KARGIL", d * .45) - .05)}

    def events(self, d):
        return [(0.04, "boom"), (self.beats(d)["k"], "whoosh")]

    def draw(self, ctx, t, d):
        k = self.beats(d)["k"]
        if t < k:
            u = clamp(t / k)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 1300)
            hills(ctx, t)
            flag(ctx, 640, 700, t, "india", .35, 260)                     # the payoff, far on the ridge
            yak(ctx, 520, 1560, 1.15, t, graze=.4 + .3 * math.sin(t * 1.5))
            ctx.restore()
            shade_top(ctx, .25)
        else:
            u = clamp((t - k) / max(.6, d - k))
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 900)
            crest_view(ctx, t)
            ctx.restore()
            bino_mask(ctx, t)
            flash(ctx, t, k, (1, 1, 1), .5, .25)


class Tashi(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("TASHI", d * .4) - .05)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["c"], "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / c)
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            hills(ctx, t)
            village(ctx, 80, 1260, .9)
            x, y = lerp(300, 620, u), lerp(1720, 1640, u)
            contact(ctx, x, y, 110)
            person(ctx, x, y, 1.0, t, "tashi", "stand", "calm", walk=True, look=(.6, -.3), front=cap_for(ctx))
            line(ctx, [(x + 130, y - 560), (x + 150, y)], hexc("#6A4A2A"), 9)
            ctx.restore()
        else:
            u = clamp((t - c) / max(.8, d - c))
            look = (lerp(-.35, .35, ease_in_out(u)), -.15)
            close_up(ctx, t, "tashi", "strain", lerp(3.0, 3.3, ease_in_out(u)), 720, lambda cc, q: hills(cc, q),
                     tint="#1A1410", shade_a=.15, look=look, front=cap_for(ctx))


class Doorbeen(Cued):
    def beats(self, d):
        return {"v": max(1.3, self.cue("ANJAAN", d * .5) - .1)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["v"], "thud")]

    def draw(self, ctx, t, d):
        v = self.beats(d)["v"]
        if t < v:
            u = clamp(t / v)
            up = ease_in_out(clamp(u * 1.6))
            p = fg.WHO["tashi"]

            def arms():
                fg.sleeve(ctx, p, (-88, -676), (-150, -600), (lerp(-110, -50, up), lerp(-470, -780, up)), "fist", -1)
                fg.sleeve(ctx, p, (88, -676), (150, -600), (lerp(110, 50, up), lerp(-470, -780, up)), "fist", 1)

            def bino():
                binoculars(ctx, 0, lerp(-430, -808, up), 1.0)
            close_up(ctx, t, "tashi", "firm", lerp(2.8, 3.0, u), 760, lambda cc, q: hills(cc, q), tint="#1A1410", shade_a=.12,
                     pose="none", arms=arms, look=(.2, -.5), front=cap_for(ctx, bino))
        else:
            u = clamp((t - v) / max(.6, d - v))
            ctx.save()
            camera(ctx, lerp(1.15, 1.35, ease_in_out(u)), 560, 800)
            crest_view(ctx, t)
            ctx.restore()
            bino_mask(ctx, t)
            glow(ctx, 560, 760, 300, RED, .18 + .1 * math.sin(t * 6))


class Sena(Cued):
    def beats(self, d):
        return {"p": max(1.4, self.cue("AGLE", d * .5) - .05)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["p"], "thud")]

    def draw(self, ctx, t, d):
        p = self.beats(d)["p"]
        if t < p:
            u = clamp(t / p)
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            hills(ctx, t)
            x, y = lerp(900, 300, u), lerp(1500, 1760, u)
            contact(ctx, x, y, 110)
            person(ctx, x, y, 1.05, t * 1.6, "tashi", "stand", "fear", flip=True, walk=True, look=(-.6, 0), front=cap_for(ctx))
            ctx.restore()
            fg.dust(ctx, t, 1760, hexc("#D8B890"), .3, 5, 200)
        else:
            u = clamp((t - p) / max(.8, d - p))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 1100)
            hills(ctx, t)
            for j in range(9):                                          # the post's sandbag wall
                sx = 560 + 70 * j
                fg.smooth(ctx, [(sx, 1440), (sx + 68, 1440), (sx + 64, 1390), (sx + 4, 1386)], k=.3)
                rgba(ctx, mix(hexc("#C8B088"), hexc("#7A6444"), (j % 2) * .4))
                ctx.fill_preserve()
                stroke(ctx, hexc("#4A3A24"), 2)
            flag(ctx, 1000, 1400, t, "india", .7, 360)
            for x, y, s, w, pose, fl in ((300, 1700, 1.0, "tashi", "point", False), (720, 1680, 1.0, "colonel", "stand", True), (900, 1620, .85, "fauji", "guard", True)):
                contact(ctx, x, y, 110 * s)
                person(ctx, x, y, s, t + x, w, pose, "firm" if w != "tashi" else "speak", flip=fl, look=(.5, -.5) if w == "tashi" else (-.4, -.2),
                       front=cap_for(ctx) if w == "tashi" else None)
            ctx.restore()
            flash(ctx, t, p, (1, .95, .8), .3, .2)


class Vijay(Cued):
    def beats(self, d):
        return {"f": max(1.3, self.cue("TIRANGA", d * .6) - .1)}

    def events(self, d):
        return [(0.1, "boom"), (self.beats(d)["f"], "boom"), (self.beats(d)["f"] + .12, "shimmer")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        if t < f:
            u = clamp(t / f)
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            hills(ctx, t)
            for k, (x0, y0, s) in enumerate(((180, 1820, 1.0), (520, 1620, .8), (820, 1460, .62))):
                x, y = x0 + 90 * u, y0 - 70 * u
                contact(ctx, x, y, 110 * s)
                person(ctx, x, y, s, t + k * .4, ("fauji", "fauji2", "fauji")[k], "guard", "strain", walk=True, look=(.6, -.5))
            ctx.restore()
            aw.smoke(ctx, t, 700, 900, 40, -300, n=8, r=50, col="#8A7A6A", a=.4, fire=False)
        else:
            u = clamp((t - f) / max(.9, d - f))
            ctx.save()
            camera(ctx, lerp(1.12, 1.0, ease_in_out(u)), 540, 900)
            hills(ctx, t)
            glow(ctx, 600, 700, 520, hexc("#FFF2C8"), .6)
            q = ease_out_back(clamp((t - f) / .5))
            flag(ctx, 560, 1300, t, "india", 2.2 * max(.05, q), 380)
            for x, y, s, w in ((390, 1440, .8, "fauji2"), (880, 1440, .8, "fauji")):
                contact(ctx, x, y, 110 * s)
                person(ctx, x, y, s, t + x, w, "salute", "smile", lit="#FFE0A8", lit_a=.3)
            contact(ctx, 170, 1840, 120)
            person(ctx, 170, 1840, .9, t, "tashi", "stand", "smile", look=(.4, -.6), front=cap_for(ctx))
            yak(ctx, 780, 1860, .7, t, flip=True, graze=.2)
            ctx.restore()
            flash(ctx, t, f, (1, 1, .9), .6, .28)
            if t > d - .25:                                             # loop back into the first frame
                ctx.push_group()
                Yak().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"yak": Yak, "tashi": Tashi, "doorbeen": Doorbeen, "sena": Sena, "vijay": Vijay}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Ek Khoye Hue Yak Ne Kargil Ka Raaz Khol Diya #shorts",
        "Kargil 1999: Ek Charwaha Aur Uski Doorbeen #shorts",
        "Yak Dhoondhne Gaya Tha... Dushman Ke Bunker Dikh Gaye #shorts",
    ],
    "title": "Ek Khoye Hue Yak Ne Kargil Ka Raaz Khol Diya #shorts",
    "thumb_text": "YAK NE BATAYA",
    "queries": ["tashi namgyal", "kargil shepherd yak", "kargil war 1999"],
    "description": (
        "Tashi Namgyal aur Kargil 1999: May 1999 mein Garkhun gaon ke charwahe Tashi Namgyal apna khoya hua yak dhoondhne pahad par chadhe. "
        "Doorbeen se dekha to ridge par anjaan log bunker khod rahe the. Unhone bhaag kar Army ko bataya, agle din patrol ne ghuspaith pakki kar di, "
        "aur phir Operation Vijay mein hamare jawanon ne chotiyon par wapas tiranga lehraya. Tashi Namgyal ka December 2024 mein dehant hua.\n\n"
        "Kargil jeet ka asli pehla hero kaun: doorbeen wala charwaha, ya chotiyan chadhne wale jawan? Comment mein likho.\n\n"
        "Sources: The Tribune, Deccan Herald, India TV, Kargil War (Wikipedia).\n\n"
        "#Shorts #Kargil #TashiNamgyal #IndianArmy #RealityShift"
    ),
    "tags": ["tashi namgyal", "kargil war", "kargil 1999", "kargil shepherd", "operation vijay", "yak kargil", "batalik", "indian army",
             "kargil vijay diwas", "reality shift"],
    "hashtags": ["#Shorts", "#Kargil", "#TashiNamgyal"],
    "pinned_comment": "Kargil ka pehla hero kaun: DOORBEEN wala charwaha Tashi, ya chotiyan chadhne wale JAWAN? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    hills(ctx, 1.0)
    glow(ctx, 600, 700, 520, hexc("#FFF2C8"), .5)
    flag(ctx, 720, 1240, .4, "india", 1.6, 420)
    yak(ctx, 720, 1760, 1.0, 0.4, flip=True, graze=.1)
    p = fg.WHO["tashi"]

    def arms():
        fg.sleeve(ctx, p, (-88, -676), (-150, -600), (-50, -780), "fist", -1)
        fg.sleeve(ctx, p, (88, -676), (150, -600), (50, -780), "fist", 1)
    person(ctx, 330, 1880 + 300, 1.75, 0.4, "tashi", "none", "firm", arms=arms, front=cap_for(ctx, lambda: binoculars(ctx, 0, -808, 1.0)))
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .03, .05, .14, 1)
    g.add_color_stop_rgba(.7, .03, .05, .14, .8)
    g.add_color_stop_rgba(1, .03, .05, .14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    text(ctx, "EK KHOYA YAK", 540, 220, 130, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "KARGIL KA RAAZ!", 540, 400, 140, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.kargil_yak_1999")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
