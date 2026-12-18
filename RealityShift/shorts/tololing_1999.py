"""Reality Shift Short - "Tololing: Kargil ki pehli badi jeet" (~22 s, 5 scenes / 10 shots).

Same shape as Meghdoot 1984 / Kargil yak: the event in word 1, one fact a line, the night climb as the twist, the tricolour
on the peak at dawn as the payoff, loop. Full-frame painted art (core/figures.py, core/himalaya.py), a new steep brown
Tololing ridge over the Dras valley road, at dusk, night and dawn.

Facts (see SOURCES): Tololing in the Dras sector looks down on the Srinagar-Kargil-Leh road; attacks from 22 May 1999
(18 Grenadiers and others) were held for about three weeks under fire from the top; 2 Rajputana Rifles attacked on the
night of 12 June 1999 and took Tololing on 13 June; Major Vivek Gupta led the leading company, charged the enemy position
though wounded, and was awarded the Maha Vir Chakra (posthumous); commanders called Tololing the first major victory and
the turning point of the war. Our soldiers are drawn as generic Indian soldiers; the intruders are only far dark shapes,
never named. No gore.

Usage:
  python make.py tololing_1999 --check | --preview | --kiki-export
  python make.py tololing_1999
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
from core.figures import camera, contact, flag, flash, form, mix, person, soft, stroke, vgrad
from shorts.chabahar import Cued

TOPIC = "BATTLE OF TOLOLING 1999 DRAS 2 RAJPUTANA RIFLES FIRST BIG VICTORY KARGIL"
OUTPUTS = {"edge": "tololing_1999_short.mp4", "files": "tololing_1999_short.mp4"}
LEGO = {"header": "clean", "caption": "speech", "transition": "fade", "palette": "khaki", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 100
MUSIC_STYLE = "march"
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
    "Bharat Rakshak: Kargil War 1999 - The Battle for Tololing (first major victory) - https://bharat-rakshak.com/ARMY/history/kargil/307-battle-for-tololing.html",
    "Battle of Tololing (Wikipedia): Dras, overlooks the Srinagar-Leh road; 18 Grenadiers, 2 Rajputana Rifles and others - https://en.wikipedia.org/wiki/Battle_of_Tololing",
    "Vivek Gupta (major) (Wikipedia): led Charlie Company of 2 Raj Rif on Tololing Top, 13 June 1999, Maha Vir Chakra (posthumous) - "
    "https://en.wikipedia.org/wiki/Vivek_Gupta_(major)",
    "Organiser (2024): Battle of Tololing a turning point, retaken on the night of 13 June, fighting from 22 May - "
    "https://organiser.org/2024/06/29/244910/bharat/kargil-war-25th-anniversary-battle-of-tololing-was-considered-a-turning-point-as-four-mvcs-were-awarded-posthumously/amp/",
    "Outlook: Brig Khushal Thakur (CO 18 Grenadiers) calls Tololing the first major victory - "
    "https://www.outlookindia.com/national/india-news-pakistan-has-learnt-a-hard-lesson-and-knows-not-easy-to-fight-indian-army-kargil-war-hero-news-385080",
    "ETV Bharat: on 13 June 2 Rajputana Rifles captured the Tololing feature - "
    "https://www.etvbharat.com/english/bharat/bharat-news/the-decisive-battles-that-turned-the-tide-in-favour-of-india-in-kargil-war/na20200725172018828",
]

SPEC = [
    {"key": "choti", "accent": RED, "text": "", "visual": "Frame 0: tricolour on the peak at dawn; cut to dusk, dark shapes behind a stone wall on the top; "
     "then the valley road below with army trucks as shells land beside it",
     "vo": [("hook", [("तोलोलिंग पर", "TOLOLING PAR"), ("दुश्मन बैठा,", "DUSHMAN BAITHA,"), ("तो नीचे का हाईवे", "TO NEECHE KA HIGHWAY"),
                      ("खतरे में आ गया।", "KHATRE MEIN AA GAYA.")])]},
    {"key": "hafte", "accent": SKY, "text": "", "visual": "Jawans climb the steep brown slope by day; tracers come down from the top, they duck behind rocks",
     "vo": [("tell", [("हमारे जवान", "HAMARE JAWAN"), ("हफ्तों तक चढ़े,", "HAFTON TAK CHADHE,"), ("पर ऊपर से", "PAR UPAR SE"),
                      ("गोलियां आती रहीं।", "GOLIYAN AATI RAHIN.")])]},
    {"key": "raat", "accent": GOLD, "text": "", "visual": "Night of 12 June: a jawan's face in moonlight; a long column of dark climbers on the ridge under a flare",
     "vo": [("low", [("फिर बारह जून की रात,", "PHIR 12 JUNE KI RAAT,"), ("राजपूताना राइफल्स", "RAJPUTANA RIFLES"), ("अंधेरे में चढ़ने लगी।", "ANDHERE MEIN CHADHNE LAGI.")])]},
    {"key": "major", "accent": SAFFRON, "text": "", "visual": "Close-up of the leading major, rifle ready, eyes on the top; he charges the stone bunker in the dark",
     "vo": [("build", [("मेजर विवेक गुप्ता", "MAJOR VIVEK GUPTA"), ("गोली लगने पर भी,", "GOLI LAGNE PAR BHI,"), ("बंकर तक", "BUNKER TAK"),
                       ("पहुंच गए।", "PAHUNCH GAYE.")])]},
    {"key": "tiranga", "accent": GREEN, "text": "", "visual": "13 June dawn: jawans on the top; the tricolour goes up, they salute; loop to frame 0",
     "vo": [("punch", [("तेरह जून की सुबह", "13 JUNE KI SUBAH"), ("तिरंगा लहराया,", "TIRANGA LEHRAYA,"), ("तो कारगिल की जंग", "TO KARGIL KI JUNG"),
                       ("पलट गई।", "PALAT GAYI.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "TOLOLING": SAFFRON, "DUSHMAN": RED, "HIGHWAY": SKY, "KHATRE": RED, "JAWAN": GREEN, "HAFTON": GOLD, "GOLIYAN": RED,
    "12": GOLD, "13": GOLD, "JUNE": GOLD, "RAAT": SKY, "RAJPUTANA": SAFFRON, "RIFLES": SAFFRON, "ANDHERE": SKY, "VIVEK": SAFFRON,
    "GUPTA": SAFFRON, "GOLI": RED, "BUNKER": RED, "TIRANGA": GREEN, "KARGIL": GOLD, "PALAT": GREEN,
}

fg.WHO.update({
    "major": {"skin": fg.TAN, "cloth": fg.CAMO, "hat": "helmet", "hatc": (hexc("#8A8A5A"), hexc("#55553A"), hexc("#26261A")), "tache": "#17131C",
              "hair": "#17131C", "age": 0.2, "iris": "#3A2414", "camo": True, "medals": 0},
})


# ============================================================ places and props

SKIES = {
    "dusk": ((0, "#26305E"), (.28, "#6A5A8A"), (.48, "#D88A6A"), (.62, "#F4B880"), (1, "#F8DAB0")),
    "night": ((0, "#03050F"), (.4, "#0C1430"), (.7, "#1A2448"), (1, "#283456")),
    "dawn": ((0, "#2C3C7E"), (.25, "#7A78B4"), (.45, "#F0A090"), (.6, "#FFD0A0"), (1, "#FFF0D2")),
}
TINT = {"dusk": ("#E8B088", "#5A3424", 0.0), "night": ("#56607E", "#141A2C", 0.0), "dawn": ("#F0BE90", "#5E3A2C", 0.0)}
TOP = (610, 372)       # summit of the Tololing feature in the wide shot


def _rock(c, x, y, r, col, k):
    fg.smooth(c, [(x - r, y), (x - r * .5, y - r * .8), (x + r * .4, y - r * .7), (x + r, y - r * .1), (x + r * .2, y + r * .3)], k=.18)
    rgba(c, col)
    c.fill()
    soft(c, x - r * .2, y - r * .5, r * .5, r * .2, (1, 1, 1), .08)


def _sangar(c, x0, y0, n, col_a, col_b, edge, s=1.0):
    """A low wall of piled stones (the post on the top)."""
    for row in range(2):
        for k in range(n):
            x = x0 + (24 * k + (12 if row else 0)) * s
            y = y0 - 20 * row * s
            fg.smooth(c, [(x, y), (x + 22 * s, y), (x + 21 * s, y - 19 * s), (x + 1 * s, y - 20 * s)], k=.25)
            rgba(c, col_a if (k + row) % 2 else col_b)
            c.fill_preserve()
            stroke(c, edge, 1.2, .6)


def _tololing(c, mood):
    lit, dark, _ = TINT[mood]
    vgrad(c, SKIES[mood])
    if mood == "night":
        for k in range(120):
            circle(c, rnd(k, 1) * W, rnd(k, 2) * 900, .8 + 1.8 * rnd(k, 3), (1, 1, 1), .3 + .6 * rnd(k, 4))
        glow(c, 860, 250, 260, hexc("#C8D8FF"), .35)
        circle(c, 860, 250, 46, hexc("#EEF2FF"))
        circle(c, 878, 240, 42, hexc("#1A2448"), .9)              # crescent
    elif mood == "dawn":
        glow(c, 240, 760, 700, hexc("#FFE6B0"), .9)
        circle(c, 240, 760, 70, hexc("#FFF6DC"))
    else:
        glow(c, 900, 700, 600, hexc("#FFC890"), .7)
        circle(c, 900, 720, 60, hexc("#FFE8C0"))
    far_lit, far_dark = mix(hexc("#E8E4EE"), hexc(dark), .35), mix(hexc("#9A8E98"), hexc(dark), .5)
    hm.ridge(c, 880, 420, far_lit, far_dark, 51, 6, mix(hexc(SKIES[mood][-1][1]), hexc(dark), .2), rock="#5A4A44")
    hm.ridge(c, 1000, 300, mix(hexc("#C89A6E"), hexc(dark), .3), mix(hexc("#5A3A26"), hexc(dark), .4), 57, 5, None, rock="#3A2618")

    def inside():
        for k in range(26):                                        # rock bands and outcrops on the face
            u = rnd(k, 61)
            y = lerp(TOP[1] + 80, 1500, u)
            x = lerp(TOP[0] - 40, 40, u * .9) + 520 * rnd(k, 62) * (.3 + u)
            _rock(c, x, y, 26 + 60 * u, mix(hexc(lit), hexc(dark), .55 + .3 * rnd(k, 63)), k)
        for k in range(10):                                        # snow left in the gullies near the top
            soft(c, TOP[0] - 120 + 260 * rnd(k, 64), TOP[1] + 60 + 260 * rnd(k, 65), 40, 12, hexc("#F4F2F0"), .55 if mood != "night" else .25)
    form(c, [(-200, 1560), (20, 1300), (190, 1040), (330, 800), (450, 600), (548, 430), TOP, (690, 392), (790, 500), (930, 660), (1100, 760),
             (1300, 840), (1300, 2100), (-200, 2100)], hexc(lit), hexc(dark), (300, TOP[1]), (900, 1500), k=.05, w=3, inside=inside)
    _sangar(c, TOP[0] - 60, TOP[1] + 8, 6, mix(hexc("#8A7A6A"), hexc(dark), .4), mix(hexc("#6A5A4A"), hexc(dark), .4), hexc("#20160E"), .9)


def tololing(ctx, t, mood="dusk"):
    fg.stamp(ctx, fg.cached(("tololing", mood), lambda c: _tololing(c, mood)))
    if mood != "night":
        for k in range(3):                                         # drifting dust
            x = (k * 380 + t * (30 + 16 * k)) % (W + 600) - 300
            soft(ctx, x, 1150 + 110 * k, 280, 22, hexc("#F0E0C8"), .18)


def top_guards(ctx, t, s=.07, fire=True):
    """Far dark shapes on the top behind the wall; muzzle sparks only (no faces, no names)."""
    for k, dx in enumerate((-40, 0, 44)):
        fg.silhouette(ctx, lambda k=k, dx=dx: person(ctx, TOP[0] + dx, TOP[1] + 4, s, t + k, "guard", "guard", "firm", full=False),
                      hexc("#120C0A"))
        if fire and math.sin(t * 9 + k * 2.1) > .6:
            soft(ctx, TOP[0] + dx - 22, TOP[1] - 20, 16, 10, hexc("#FFD86A"), .95)


def _valley(c):
    """The Dras valley road from above: a winding grey ribbon between brown slopes, the dark peak looming at the top."""
    vgrad(c, SKIES["dusk"])
    form(c, [(-200, 760), (200, 520), (420, 320), (520, 270), (640, 310), (900, 520), (1300, 680), (1300, 2100), (-200, 2100)],
         hexc("#8A6A54"), hexc("#3A2418"), (500, 270), (500, 900), k=.05, w=2)
    _sangar(c, 470, 280, 6, hexc("#5A4A3C"), hexc("#4A3A2E"), hexc("#20160E"), .7)
    g = cairo.LinearGradient(0, 700, 0, H)
    for at, col in ((0, "#B48A64"), (.5, "#8A6444"), (1, "#4A3020")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.move_to(-200, 760)
    c.curve_to(300, 690, 700, 780, 1300, 700)
    c.line_to(1300, H + 200)
    c.line_to(-200, H + 200)
    c.close_path()
    c.set_source(g)
    c.fill()
    road = [(-200, 1380), (200, 1300), (520, 1360), (820, 1460), (1300, 1420)]
    fg.smooth(c, road, closed=False, k=.2)
    stroke(c, hexc("#2E2A28"), 120)
    fg.smooth(c, road, closed=False, k=.2)
    stroke(c, hexc("#5A5654"), 100)
    fg.smooth(c, road, closed=False, k=.2)
    c.set_dash([30, 30])
    stroke(c, hexc("#E8E0C8"), 5, .7)
    c.set_dash([])
    for k in range(30):
        u = rnd(k, 71)
        _rock(c, rnd(k, 72) * W, 820 + 1000 * u, 14 + 40 * u, mix(hexc("#B89A80"), hexc("#4A3424"), rnd(k, 73)), k)


def truck(ctx, x, y, s, flip=False):
    """An olive army truck with a canvas back."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    contact(ctx, 0, 0, 170, .45)
    form(ctx, [(-160, -150), (40, -150), (40, -40), (-160, -40)], hexc("#8E9A60"), hexc("#3A4426"), (-160, -150), (40, -40), k=.08, w=1.6)
    form(ctx, [(40, -110), (110, -110), (150, -70), (150, -40), (40, -40)], hexc("#7A8A50"), hexc("#2E3A1E"), (40, -110), (150, -40), k=.06, w=1.6)
    form(ctx, [(70, -104), (108, -104), (136, -74), (70, -74)], hexc("#B8D8F0"), hexc("#5A7A9A"), (70, -104), (136, -74), k=.04, w=1)
    for wx in (-110, -40, 100):
        circle(ctx, wx, -30, 30, hexc("#141210"))
        circle(ctx, wx, -30, 12, hexc("#6A6A62"))
    ctx.restore()


def climber(ctx, x, y, s, t, who="fauji", mood="strain", sil=None, rim=None, k=0):
    """A jawan leaning into the slope, rifle across, legs mid-step."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(.16)
        person(ctx, 0, 0, s, t * 1.4 + k * .6, who, "guard", mood, walk=True, look=(.5, -.6))
        ctx.restore()
    if sil is not None:
        fg.silhouette(ctx, draw, sil, rim=rim)
    else:
        contact(ctx, x, y, 110 * s, .35)
        draw()


def flare(ctx, t, x, y0, a=1.0):
    """A parachute flare drifting down, lighting the slope."""
    y = y0 + 40 * t
    glow(ctx, x, y, 700, hexc("#FFF0C0"), .22 * a)
    glow(ctx, x, y, 160, hexc("#FFFFFF"), .7 * a)
    circle(ctx, x, y, 9, (1, 1, 1), a)


def shade_top(ctx, a):
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, .02, .03, .08, a)
    g.add_color_stop_rgba(1, .02, .03, .08, 0)
    ctx.set_source(g)
    ctx.rectangle(-200, 0, W + 400, 700)
    ctx.fill()


def rays(ctx, x, y, t, a):
    for k in range(18):
        an = -math.pi + k * math.pi / 17 + .02 * math.sin(t)
        ctx.move_to(x, y)
        ctx.line_to(x + 1600 * math.cos(an - .03), y + 1600 * math.sin(an - .03))
        ctx.line_to(x + 1600 * math.cos(an + .03), y + 1600 * math.sin(an + .03))
        ctx.close_path()
        rgba(ctx, (1, .95, .78), .16 * a)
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


def summit_win(ctx, t, q=1.0, fl=0.0):
    """The payoff picture: dawn on the top, the tricolour up, jawans saluting (camera pushed in on the summit)."""
    ctx.save()
    camera(ctx, 2.2, TOP[0], TOP[1] + 120, 540, 860)
    tololing(ctx, t, "dawn")
    rays(ctx, 240, 760, t, .7)
    flag(ctx, TOP[0] + 10, TOP[1] - 10, t, "india", .62 * max(.05, q), 360)
    for dx, w in ((-90, "fauji2"), (90, "fauji")):
        person(ctx, TOP[0] + dx, TOP[1] + 30, .11, t + dx, w, "salute", "smile", lit="#FFE0A8", lit_a=.3)
    ctx.restore()


# ============================================================ scenes

class Choti(Cued):
    def beats(self, d):
        return {"g": .45, "n": max(1.6, self.cue("NEECHE", d * .5) - .05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.04, "boom"), (b["g"], "thud"), (b["n"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["g"]:                                             # frame 0: the payoff
            summit_win(ctx, t)
            return
        if t < b["n"]:
            u = clamp((t - b["g"]) / (b["n"] - b["g"]))
            ctx.save()
            camera(ctx, lerp(1.25, 1.7, ease_in_out(u)), TOP[0], TOP[1] + 220, 540, 820)
            tololing(ctx, t, "dusk")
            top_guards(ctx, t)
            ctx.restore()
            shade_top(ctx, .3)
            flash(ctx, t, b["g"], (1, 1, 1), .55, .22)
        else:
            u = clamp((t - b["n"]) / max(.6, d - b["n"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(u)), 540, 1000)
            fg.stamp(ctx, fg.cached(("tololing_valley",), _valley))
            for k in range(3):
                q = (u * .5 + k * .33) % 1
                truck(ctx, lerp(-200, 1250, q), lerp(1330, 1440, q) - 60 * math.sin(math.pi * q) * .4, .8, False)
            for k, (bx, by, at) in enumerate(((380, 1240, .1), (780, 1520, .45), (180, 1500, .75))):
                q = (u - at) / .35
                if 0 < q < 1:
                    aw.blast(ctx, bx, by, q, .7)
            aw.tracers(ctx, t, 520, 280, 560, 1300, n=5, spread=300, w=3)
            ctx.restore()
            shade_top(ctx, .25)
            flash(ctx, t, b["n"], (1, .9, .7), .35, .2)


class Hafte(Cued):
    def beats(self, d):
        return {"p": max(1.4, self.cue("PAR UPAR", d * .5) - .05)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["p"], "thud")]

    def draw(self, ctx, t, d):
        p = self.beats(d)["p"]
        if t < p:                                                  # wide: the long climb up the face
            u = clamp(t / p)
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 420, 900)
            tololing(ctx, t, "dusk")
            top_guards(ctx, t, fire=False)
            for k, (x0, y0, s) in enumerate(((430, 700, .14), (360, 820, .17), (270, 960, .2))):
                climber(ctx, x0 + 20 * u, y0 - 26 * u, s, t, ("fauji", "fauji2", "fauji")[k], k=k)
            ctx.restore()
            for k, (x0, y0, s) in enumerate(((600, 1700, .95), (220, 1900, 1.15))):    # near pair, low in the frame
                climber(ctx, x0 + 40 * u, y0 - 50 * u, s, t, ("fauji2", "fauji")[k], k=k + 3)
        else:                                                      # fire from the top, they take cover
            u = clamp((t - p) / max(.6, d - p))
            ctx.save()
            sh = 6 * math.sin(t * 50) * math.exp(-(t - p) * 4)
            ctx.translate(sh, 0)
            camera(ctx, lerp(1.5, 1.6, ease_in_out(u)), 460, 760)
            tololing(ctx, t, "dusk")
            top_guards(ctx, t)
            ctx.restore()
            aw.tracers(ctx, t, 640, 260, 360, 1500, n=9, spread=260, w=5)
            for k, (x, y) in enumerate(((330, 1580), (760, 1640))):
                contact(ctx, x, y, 120)
                person(ctx, x, y, 1.0, t + k, ("fauji", "fauji2")[k], "guard", "fear" if k == 0 else "firm", look=(.4, -.7))
            for j in range(5):                                     # boulders they hide behind
                x = -80 + 260 * j
                _rock(ctx, x + 80, 1700 + 40 * (j % 2), 150, mix(hexc("#8A6A54"), hexc("#3A2418"), .3 + .2 * (j % 2)), j)
            for k in range(4):                                     # dust kicked up by the bullets
                q = (t * 1.8 + k * .27) % 1
                soft(ctx, 120 + 270 * k, 1560 - 80 * q, 40 + 60 * q, 26 + 30 * q, hexc("#D8B890"), .5 * (1 - q))
            flash(ctx, t, p, (1, .85, .6), .3, .2)


class Raat(Cued):
    def beats(self, d):
        return {"r": max(1.3, self.cue("RAJPUTANA", d * .45) - .05)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["r"], "soft_thud")]

    def draw(self, ctx, t, d):
        r = self.beats(d)["r"]
        if t < r:                                                  # a jawan's face in the moonlight
            u = clamp(t / r)
            close_up(ctx, t, "fauji", "firm", lerp(2.9, 3.2, ease_in_out(u)), 700, lambda c, q: tololing(c, q, "night"),
                     tint="#060A1C", shade_a=.35, warm="#9AB4F0", look=(.3, -.5), lit="#B8C8FF", lit_a=.25)
        else:                                                      # the column climbs in the dark under a flare
            u = clamp((t - r) / max(.8, d - r))
            ctx.save()
            camera(ctx, lerp(1.05, 1.2, ease_in_out(u)), 420, 800)
            tololing(ctx, t, "night")
            flare(ctx, t - r, 760, 300, .8)
            for k in range(8):
                v = k / 7
                x, y = lerp(170, 520, v) + 30 * u, lerp(1260, 560, v) - 40 * u
                climber(ctx, x, y, lerp(.2, .1, v), t, "fauji", sil=hexc("#0A0C16"), rim=hexc("#C8D4FF"), k=k)
            ctx.restore()
            aw.tracers(ctx, t, 640, 380, 300, 1200, n=4, spread=200, w=3, col="#FF9A5A")
            for k, (x0, y0, s) in enumerate(((760, 1780, 1.0), (300, 1960, 1.25))):
                climber(ctx, x0 + 40 * u, y0 - 50 * u, s, t, "fauji", sil=hexc("#080A12"), rim=hexc("#AEBEF0"), k=k + 9)


class Major(Cued):
    def beats(self, d):
        return {"s": max(1.5, self.cue("BUNKER", d * .55) - .05)}

    def events(self, d):
        s = self.beats(d)["s"]
        return [(0.1, "soft_thud"), (s, "whoosh"), (s + .9, "boom")]

    def draw(self, ctx, t, d):
        s = self.beats(d)["s"]
        if t < s:                                                  # the leading officer, wounded, eyes on the top
            u = clamp(t / s)
            close_up(ctx, t, "major", "firm", lerp(2.9, 3.25, ease_in_out(u)), 720, lambda c, q: tololing(c, q, "night"),
                     tint="#060A1C", shade_a=.3, warm="#FFB070", pose="guard", look=(.4, -.6), lit="#FFC890", lit_a=.25)
            if math.sin(t * 7) > .7:
                glow(ctx, 900, 300, 300, hexc("#FFB060"), .25)
        else:                                                      # the charge to the stone bunker
            u = clamp((t - s) / max(.8, d - s))
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            ctx.save()
            camera(ctx, 1.6, TOP[0], TOP[1] + 300, 540, 700)
            tololing(ctx, t, "night")
            ctx.restore()
            flare(ctx, t - s, 820, 220, .7)
            form(ctx, [(-200, 1900), (-200, 1300), (300, 1120), (700, 1000), (1300, 940), (1300, 2100)], hexc("#56607E"), hexc("#141A2C"),
                 (0, 940), (0, 1900), k=.06, w=2)
            _sangar(ctx, 640, 1010, 14, hexc("#6A6A7A"), hexc("#4A4A5A"), hexc("#0A0A14"), 1.8)
            if u < .7 and math.sin(t * 11) > .3:
                soft(ctx, 760, 930, 40, 22, hexc("#FFD86A"), .9)
            x, y = lerp(120, 560, ease_in_out(clamp(u * 1.2))), lerp(1700, 1340, ease_in_out(clamp(u * 1.2)))
            contact(ctx, x, y, 120)
            person(ctx, x, y, 1.2, t * 1.6, "major", "guard", "strain", walk=True, look=(.7, -.3), lit="#FFC890", lit_a=.2)
            if t > s + .9:
                aw.smoke(ctx, t, 820, 980, 60, -500, n=12, r=55, col="#2A2A34", a=.6, fire=False)
            ctx.restore()
            flash(ctx, t, s + .9, (1, .85, .6), .5, .25)


class Tiranga(Cued):
    def beats(self, d):
        return {"f": max(1.1, self.cue("TIRANGA", d * .35) - .1)}

    def events(self, d):
        f = self.beats(d)["f"]
        return [(0.1, "thud"), (f, "boom"), (f + .12, "shimmer")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        if t < f:                                                  # first light on the top, jawans on the wall
            u = clamp(t / f)
            ctx.save()
            camera(ctx, lerp(1.2, 1.5, ease_in_out(u)), TOP[0], TOP[1] + 200, 540, 860)
            tololing(ctx, t, "dawn")
            for k, dx in enumerate((-70, 0, 70)):
                person(ctx, TOP[0] + dx, TOP[1] + 30, .1, t + k, ("fauji", "fauji2", "fauji")[k], "cheer" if u > .5 else "guard", "smile")
            ctx.restore()
        else:
            u = clamp((t - f) / max(.9, d - f))
            q = ease_out_back(clamp((t - f) / .5))
            summit_win(ctx, t, q)
            flash(ctx, t, f, (1, 1, .9), .6, .28)
            if t > d - .25:                                        # loop back into the first frame
                ctx.push_group()
                Choti().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"choti": Choti, "hafte": Hafte, "raat": Raat, "major": Major, "tiranga": Tiranga}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Tololing: Kargil Ki Pehli Badi Jeet Ek Raat Mein Kaise Mili? #shorts",
        "Hafton Tak Goliyan... Phir 12 June Ki Raat Tololing Par Tiranga #shorts",
        "Is Choti Ne Kargil Ki Jung Palat Di: Tololing 1999 #shorts",
    ],
    "title": "Tololing: Kargil Ki Pehli Badi Jeet Ek Raat Mein Kaise Mili? #shorts",
    "thumb_text": "TOLOLING KI JEET",
    "queries": ["tololing", "battle of tololing", "kargil war 1999"],
    "description": (
        "Battle of Tololing, Kargil 1999: Dras sector ki Tololing chotti se dushman neeche Srinagar-Kargil-Leh highway par nazar aur goliyan rakhta tha. "
        "22 May se hamare jawan (18 Grenadiers aur saathi units) hafton tak upar chadhte rahe, par har baar upar se firing aati rahi. "
        "Phir 12 June 1999 ki raat 2 Rajputana Rifles ne andhere mein chadhai ki. Major Vivek Gupta sabse aage the, goli lagne par bhi dushman ke "
        "bunker tak pahunche aur shaheed hue - unhe Maha Vir Chakra (maranoparant) mila. 13 June ko Tololing par tiranga lehraya, aur commanders "
        "ne ise Kargil ki pehli badi jeet aur turning point kaha.\n\n"
        "Tololing jeet ka sabse bada hathiyar kya tha: raat ka andhera, ya hafton ki zid? Comment mein likho.\n\n"
        "Sources: Bharat Rakshak, Battle of Tololing (Wikipedia), Organiser, Outlook, ETV Bharat.\n\n"
        "#Shorts #Tololing #Kargil #IndianArmy #RealityShift"
    ),
    "tags": ["tololing", "battle of tololing", "kargil war", "kargil 1999", "major vivek gupta", "rajputana rifles", "18 grenadiers", "dras",
             "operation vijay", "kargil vijay diwas", "indian army", "reality shift"],
    "hashtags": ["#Shorts", "#Tololing", "#Kargil"],
    "pinned_comment": "Tololing ki jeet ka asli hathiyar kya tha: RAAT ka andhera, ya hafton ki ZID jo haar nahi maani? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    ctx.save()
    camera(ctx, 2.0, TOP[0], TOP[1], 470, 1180)
    tololing(ctx, 1.0, "dawn")
    rays(ctx, 240, 760, 1.0, .8)
    flag(ctx, TOP[0] + 10, TOP[1] - 10, 1.0, "india", .62, 360)
    for dx, w in ((-90, "fauji2"), (90, "fauji")):
        person(ctx, TOP[0] + dx, TOP[1] + 30, .11, 1.0 + dx, w, "salute", "smile", lit="#FFE0A8", lit_a=.3)
    ctx.restore()
    person(ctx, 820, 1900 + 360, 1.45, 1.0, "major", "salute", "firm", lit="#FFE0A8", lit_a=.3)
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .03, .05, .14, 1)
    g.add_color_stop_rgba(.7, .03, .05, .14, .8)
    g.add_color_stop_rgba(1, .03, .05, .14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    text(ctx, "TOLOLING", 540, 220, 150, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "PEHLI BADI JEET!", 540, 400, 130, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.tololing_1999")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
