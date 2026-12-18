"""Reality Shift Short - "Pakistan ki chauki aaj ek Bharatiya ke naam se jaani jaati hai" (~23 s, 6 scenes / 12 shots).

Same shape as Meghdoot 1984 (101% APV, 70% stayed): a small surprising fact in line 1, one fact a line, the tricolour as
the payoff, loop. Sequel audience: Siachen. Full-frame painted art (core/figures.py, core/himalaya.py).

Facts (see SOURCES): Pakistan's Quaid Post, the highest point of the Siachen area at about 6,500 m (about 21,000 ft);
Operation Rajiv from 23 June 1987; Naib Subedar Bana Singh (8 JAK LI) led a small team up the ice, threw grenades into the
bunker and took the post on 26 June 1987; the post was renamed Bana Top / Bana Post; Param Vir Chakra.
No real Pakistani person is named or drawn.

Usage:
  python make.py bana_top_1987 --check | --preview | --kiki-export
  python make.py bana_top_1987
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
from core.figures import camera, contact, flag, flash, form, mix, person, soft, sparks, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "BANA TOP QUAID POST SIACHEN 26 JUNE 1987 BANA SINGH"
OUTPUTS = {"edge": "bana_top_1987_short.mp4", "files": "bana_top_1987_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "shutter", "palette": "glacier", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 96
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
    "Bana Singh (Wikipedia): 8 JAK LI, led the team that took Quaid Post on 26 June 1987, Param Vir Chakra - https://en.wikipedia.org/wiki/Bana_Singh",
    "Operation Rajiv (Wikipedia): launched 23 June 1987, Quaid Post renamed Bana Post / Bana Top, about 6,500 m - https://en.wikipedia.org/wiki/Operation_Rajiv",
    "ThePrint: Quaid Post to Bana Top, how the Indian Army took back a critical post in Siachen - "
    "https://theprint.in/defence/quaid-post-to-bana-top-how-the-indian-army-took-back-a-critical-post-in-siachen-35-years-ago/975690",
    "The Tribune: Naib Subedar Bana Singh, the hero of Siachen - https://www.tribuneindia.com/news/anniversary/naib-subedar-bana-singh-the-hero-of-siachen",
]

SPEC = [
    {"key": "naam", "accent": RED, "text": "", "visual": "An enemy ice fortress on the highest peak; the same peak in sunlight with the tricolour and a BANA TOP board",
     "vo": [("hook", [("सियाचिन में पाकिस्तान की चौकी,", "SIACHEN MEIN PAKISTAN KI CHAUKI,"), ("आज एक भारतीय के नाम से", "AAJ EK BHARATIYA KE NAAM SE"),
                      ("जानी जाती है।", "JAANI JAATI HAI.")])]},
    {"key": "kila", "accent": SKY, "text": "", "visual": "The camera climbs a sheer ice wall to the bunker; an enemy sentry behind ice blocks",
     "vo": [("tell", [("वो चौकी इक्कीस हजार फुट ऊपर,", "VO CHAUKI 21 HAZAAR FOOT UPAR,"), ("किले जैसी बनी थी।", "KILE JAISI BANI THI.")])]},
    {"key": "toli", "accent": GOLD, "text": "", "visual": "Naib Subedar Bana Singh close-up; his roped team climbs the ice in a blizzard",
     "vo": [("low", [("सूबेदार बाना सिंह,", "SUBEDAR BANA SINGH,"), ("मुट्ठी भर जवानों के साथ", "MUTTHI BHAR JAWANON KE SAATH"),
                     ("ऊपर चढ़ गए।", "UPAR CHADH GAYE.")])]},
    {"key": "grenade", "accent": SAFFRON, "text": "", "visual": "At the top Bana Singh throws a grenade; the bunker bursts in snow and smoke",
     "vo": [("build", [("ऊपर पहुंचकर उन्होंने,", "UPAR PAHUNCHKAR UNHONE,"), ("दुश्मन के बंकर में", "DUSHMAN KE BUNKER MEIN"), ("ग्रेनेड फेंक दिया।", "GRENADE PHENK DIYA.")])]},
    {"key": "tiranga", "accent": GREEN, "text": "", "visual": "26 June: the tricolour goes up on the peak, the team salutes",
     "vo": [("punch", [("छब्बीस जून को,", "26 JUNE KO,"), ("उस चोटी पर", "US CHOTI PAR"), ("तिरंगा लहरा गया।", "TIRANGA LEHRA GAYA.")])]},
    {"key": "top", "accent": GOLD, "text": "", "visual": "Bana Singh's proud face; the BANA TOP board under the flag; loop",
     "vo": [("punch", [("और उस चौकी का", "AUR US CHAUKI KA"), ("नया नाम पड़ा,", "NAYA NAAM PADA,"), ("बाना टॉप।", "BANA TOP.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SIACHEN": SKY, "PAKISTAN": RED, "CHAUKI": GOLD, "BHARATIYA": SAFFRON, "NAAM": GOLD, "HAZAAR": GOLD, "KILE": RED, "BANA": SAFFRON, "SINGH": SAFFRON,
    "MUTTHI": GOLD, "BUNKER": RED, "GRENADE": RED, "JUNE": GOLD, "TIRANGA": GREEN, "TOP": SAFFRON,
}

fg.WHO.update({
    "bana": {"skin": fg.TAN, "cloth": fg.PARKA, "hat": "turban", "hatc": (hexc("#8E9A60"), hexc("#5D6B3A"), hexc("#2A331A")), "tache": "#17131C",
             "beard": "#1E181C", "hair": "#17131C", "age": 0.35, "iris": "#3A2414", "glove": fg.GLOVE, "medals": 0},
})


# ============================================================ places and props

def close_up(ctx, t, who, mood, s, cy, bg, x=540, tint="#0A0C14", shade_a=.42, warm="#FFC880", **kw):
    ctx.save()
    camera(ctx, 1.5, 540, 700)
    bg(ctx, t)
    ctx.restore()
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc(tint), shade_a)
    ctx.fill()
    glow(ctx, x - 180, cy - 80, 640, hexc(warm), .34)
    person(ctx, x, cy + 800 * s, s, t, who, full=False, mood=mood, **kw)


TOP_Y = 380            # the summit plateau of the post


def _peak(c, dark):
    """The ice fortress: a sheer white wall up to a narrow top with an ice-block sangar."""
    ice = (hexc("#FFFFFF"), hexc("#C8D8EA"), hexc("#5E7898")) if not dark else (hexc("#C8D2E0"), hexc("#7A8AA2"), hexc("#26324A"))

    def streaks():
        for k in range(9):                                                    # a few short cracks, not a curtain
            x = 300 + 60 * k + 30 * rnd(k, 3)
            y = TOP_Y + 160 + 700 * rnd(k, 4)
            line(c, [(x, y), (x + 30 * (rnd(k, 5) - .5), y + 90 + 120 * rnd(k, 6)), (x + 20 * (rnd(k, 9) - .5), y + 220)], ice[2], 2.4, .22)
        for k in range(7):                                                    # dark rock outcrops
            x, y = 280 + 520 * rnd(k, 11), TOP_Y + 260 + 760 * rnd(k, 12)
            fg.smooth(c, [(x - 40, y), (x - 10, y - 50), (x + 30, y - 30), (x + 50, y + 10), (x, y + 24)], k=.2)
            rgba(c, ice[2], .55)
            c.fill()
        for k in range(18):
            soft(c, 300 + 480 * rnd(k, 7), TOP_Y + 120 + 800 * rnd(k, 8), 30, 120, ice[0], .5)
    form(c, [(-140, 1420), (250, 900), (400, 560), (440, TOP_Y + 20), (470, TOP_Y), (640, TOP_Y), (680, TOP_Y + 30), (730, 600), (880, 960), (1220, 1420)],
         ice[0], ice[2], (300, TOP_Y), (800, 1400), k=.06, w=3, inside=streaks)
    for k in range(9):                                                        # ice-block sangar walls
        for j in range(2):
            x = 460 + 22 * k + (11 if j else 0)
            fg.smooth(c, [(x, TOP_Y - 24 * j), (x + 20, TOP_Y - 24 * j), (x + 20, TOP_Y - 24 * j - 22), (x, TOP_Y - 24 * j - 22)], k=.02)
            rgba(c, ice[1] if (k + j) % 2 else ice[0])
            c.fill_preserve()
            stroke(c, ice[2], 1.4, .7)
    form(c, [(520, TOP_Y - 48), (600, TOP_Y - 48), (612, TOP_Y - 70), (508, TOP_Y - 70)], hexc("#8A8470"), hexc("#3A3628"), (520, 0), (600, 0), k=.05, w=1.4)


def chauki(ctx, t, mood="storm", dark=False):
    hm.glacier(ctx, t, mood, 1240, key="bana")
    fg.stamp(ctx, fg.cached(("bana_peak", dark), lambda c: _peak(c, dark)))


def board(ctx, x, y, s, t):
    """The board on the post: BANA TOP."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):
        line(ctx, [(d * 90, 0), (d * 90, -170)], hexc("#3A2412"), 12)
    form(ctx, [(-130, -290), (130, -290), (130, -160), (-130, -160)], hexc("#FFE08A"), hexc("#C8901E"), (0, -290), (0, -160), k=.02, w=4, edge=hexc("#3A2412"))
    text(ctx, "BANA TOP", 0, -225, 62, hexc("#3A1208"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def grenade(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-16, -22), (16, -22), (20, 6), (12, 24), (-12, 24), (-20, 6)], hexc("#7E8A4E"), hexc("#2A3018"), (-16, -22), (16, 24), k=.2, w=1.6)
    for k in range(3):
        line(ctx, [(-18, -10 + 12 * k), (18, -10 + 12 * k)], hexc("#2A3018"), 2, .6)
    rrect(ctx, -6, -34, 12, 12, 2)
    rgba(ctx, hexc("#8A8A8A"))
    ctx.fill()
    ctx.restore()


def climb_team(ctx, t, u, storm=True):
    """Roped climbers on the ice wall, the rope taut between them."""
    pts = [(700, 1120), (560, 1320), (400, 1520), (220, 1740)]
    sizes = (.50, .66, .86, 1.10)
    who = ("bana", "snow", "snow2", "snow")
    xy = [(x + 40 * u, y - 60 * u) for x, y in pts]
    line(ctx, [(x, y - 560 * s) for (x, y), s in zip(xy, sizes)], hexc("#C8302A"), 5, .9)
    for k in range(3, -1, -1):
        x, y = xy[k]
        s = sizes[k]
        contact(ctx, x, y, 110 * s, .35)
        tube(ctx, [(x + 150 * s, y - 640 * s), (x + 162 * s, y)], [7 * s, 5 * s], (hexc("#C8CED6"), hexc("#6A7280"), hexc("#2A2E36")), 5, 1)
        person(ctx, x, y, s, t + k * .37, who[k], "stand", "strain", walk=True, look=(.5, -.4))


# ============================================================ scenes

class Naam(Cued):
    def beats(self, d):
        return {"a": max(1.2, self.cue("AAJ", d * .42) - .05)}

    def events(self, d):
        return [(0.04, "boom"), (self.beats(d)["a"], "shimmer")]

    def draw(self, ctx, t, d):
        a = self.beats(d)["a"]
        if t < a:
            u = clamp(t / a)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 560, 520)
            chauki(ctx, t, "storm", dark=True)
            for k, x in enumerate((500, 560, 620)):
                fg.silhouette(ctx, lambda x=x, k=k: person(ctx, x, TOP_Y - 40, .10, t + k, "snow_pak", "guard", "firm"), hexc("#10141E"))
            ctx.restore()
            hm.snowfall(ctx, t, 160, 620)
            shade_top(ctx, .35)
        else:
            u = clamp((t - a) / max(.6, d - a))
            ctx.save()
            camera(ctx, lerp(1.6, 1.75, ease_in_out(u)), 560, 420, 540, 760)
            chauki(ctx, t, "day")
            rays(ctx, 560, 300, t, .5)
            flag(ctx, 520, TOP_Y - 40, t, "india", .55, 300)
            board(ctx, 600, TOP_Y - 10, .32, t)
            for k, x in enumerate((470, 650)):
                person(ctx, x, TOP_Y - 30, .09, t + k, "snow", "salute", "calm")
            ctx.restore()
            hm.snowfall(ctx, t, 50)
            flash(ctx, t, a, (1, 1, .9), .6, .3)


def rays(ctx, x, y, t, a):
    for k in range(18):
        an = -math.pi + k * math.pi / 17 + .02 * math.sin(t)
        ctx.move_to(x, y)
        ctx.line_to(x + 1600 * math.cos(an - .03), y + 1600 * math.sin(an - .03))
        ctx.line_to(x + 1600 * math.cos(an + .03), y + 1600 * math.sin(an + .03))
        ctx.close_path()
        rgba(ctx, (1, .95, .78), .16 * a)
        ctx.fill()


def shade_top(ctx, a):
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, .02, .03, .08, a)
    g.add_color_stop_rgba(1, .02, .03, .08, 0)
    ctx.set_source(g)
    ctx.rectangle(-200, 0, W + 400, 700)
    ctx.fill()


class Kila(Cued):
    def beats(self, d):
        return {"k": max(1.4, self.cue("KILE", d * .55) - .05)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["k"], "thud")]

    def draw(self, ctx, t, d):
        k = self.beats(d)["k"]
        if t < k:                                              # tilt up the ice wall
            u = ease_in_out(clamp(t / k))
            ctx.save()
            camera(ctx, 1.9, 560, lerp(1250, 560, u), 540, 960)
            chauki(ctx, t, "storm", dark=True)
            ctx.restore()
            hm.snowfall(ctx, t, 200, 700)
        else:
            u = clamp((t - k) / max(.6, d - k))
            close_up(ctx, t, "snow_pak", "firm", lerp(2.9, 3.2, ease_in_out(u)), 640, lambda c, q: chauki(c, q, "storm", True), tint="#0A1020", shade_a=.45,
                     warm="#C8D8F0", pose="guard", look=(-.4, .3))
            for j in range(6):                                 # ice blocks in front of him
                x = -40 + 200 * j
                fg.smooth(ctx, [(x, 1500), (x + 196, 1500), (x + 196, 1300 + 20 * rnd(j, 2)), (x, 1310 + 20 * rnd(j, 3))], k=.03)
                rgba(ctx, mix(hexc("#DCE6F2"), hexc("#7A8AA2"), .3 * (j % 2)))
                ctx.fill_preserve()
                stroke(ctx, hexc("#3A4A62"), 2.4)
            ctx.rectangle(-200, 1500, W + 400, H)
            rgba(ctx, hexc("#C8D4E4"))
            ctx.fill()
            hm.snowfall(ctx, t, 130, 600, seed=4)


class Toli(Cued):
    def beats(self, d):
        return {"m": max(1.4, self.cue("MUTTHI", d * .45) - .05)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["m"], "whoosh")]

    def draw(self, ctx, t, d):
        m = self.beats(d)["m"]
        if t < m:
            u = clamp(t / m)
            close_up(ctx, t, "bana", "firm", lerp(3.1, 3.5, ease_in_out(u)), 700, lambda c, q: chauki(c, q, "storm", True), tint="#0A1020", shade_a=.35,
                     warm="#E8EEF8", look=(.3, -.4))
            hm.snowfall(ctx, t, 140, 600, seed=1)
        else:
            u = clamp((t - m) / max(.8, d - m))
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            hm.glacier(ctx, t, "storm", 1000, key="toli")
            form(ctx, [(-200, 900), (900, 600), (1300, 700), (1300, 2100), (-200, 2100)], hexc("#F4F8FC"), hexc("#8EA2BC"), (0, 600), (0, 2000), k=.05, w=2)
            climb_team(ctx, t, ease_in_out(u))
            ctx.restore()
            hm.snowfall(ctx, t, 220, 800, seed=2)


class Grenade(Cued):
    def beats(self, d):
        g = max(1.4, self.cue("GRENADE", d * .66) - .05)
        return {"g": g, "b": g + .45}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["g"], "whoosh"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["g"]:
            u = clamp(t / b["g"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 900)
            hm.glacier(ctx, t, "storm", 1150, key="top")
            for j in range(7):                                 # the enemy sangar ahead
                x = 560 + 70 * j
                fg.smooth(ctx, [(x, 1060), (x + 68, 1060), (x + 68, 990), (x, 994)], k=.03)
                rgba(ctx, hexc("#C8D4E4") if j % 2 else hexc("#E4ECF6"))
                ctx.fill_preserve()
                stroke(ctx, hexc("#3A4A62"), 2)
            form(ctx, [(-200, 1700), (-200, 1300), (300, 1240), (700, 1320), (1300, 1260), (1300, 2100), (-200, 2100)], hexc("#FFFFFF"), hexc("#9AAEC6"), (0, 1240), (0, 2000), k=.08)
            p = fg.WHO["bana"]
            raise_ = ease_in_out(clamp(u * 1.6))
            contact(ctx, 330, 1720, 150)

            def arm():
                fg.sleeve(ctx, p, (-88, -676), (-150, -560), (-80, -470), "fist", -1)
                fg.sleeve(ctx, p, (88, -676), (lerp(160, 70, raise_), lerp(-600, -820, raise_)), (lerp(150, -10, raise_), lerp(-500, -930, raise_)), "fist", 1, 1.1)
                grenade(ctx, lerp(150, -10, raise_), lerp(-540, -970, raise_), 1.2, .3)
            person(ctx, 330, 1720, 1.15, t, "bana", "none", "strain", arms=arm, look=(.8, -.2))
            ctx.restore()
            hm.snowfall(ctx, t, 160, 700, seed=5)
        else:
            q = clamp((t - b["g"]) / .45)
            ctx.save()
            sh = 14 * math.exp(-(t - b["b"]) * 5) * math.sin(t * 55) if t > b["b"] else 0
            ctx.translate(sh, sh * .6)
            camera(ctx, 1.5, 620, 1000)
            hm.glacier(ctx, t, "storm", 1150, key="top")
            for j in range(7):
                x = 560 + 70 * j - 40
                fg.smooth(ctx, [(x, 1060), (x + 68, 1060), (x + 68, 990), (x, 994)], k=.03)
                rgba(ctx, hexc("#C8D4E4") if j % 2 else hexc("#E4ECF6"))
                ctx.fill_preserve()
                stroke(ctx, hexc("#3A4A62"), 2)
            if q < 1:
                gx, gy = lerp(300, 720, q), lerp(700, 1010, q) - 260 * math.sin(math.pi * q)
                grenade(ctx, gx, gy, 1.0, t * 12)
            if t > b["b"]:
                aw.blast(ctx, 720, 1030, clamp((t - b["b"]) / .9), 1.6)
                aw.smoke(ctx, t, 720, 980, 60, -520, n=14, r=60, col="#2A2A30", a=.7, fire=False)
            ctx.restore()
            hm.snowfall(ctx, t, 140, 700, seed=6)
            flash(ctx, t, b["b"], (1, .9, .7), .7, .3)


class Tiranga(Cued):
    def beats(self, d):
        return {"f": max(1.1, self.cue("TIRANGA", d * .55) - .1)}

    def events(self, d):
        return [(0.1, "thud"), (self.beats(d)["f"], "boom"), (self.beats(d)["f"] + .12, "shimmer")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        if t < f:                                              # the pole goes into the snow
            u = clamp(t / f)
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            hm.glacier(ctx, t, "dawn", 1150, key="top")
            form(ctx, [(-200, 1500), (300, 1380), (800, 1420), (1300, 1360), (1300, 2100), (-200, 2100)], hexc("#FFFFFF"), hexc("#9AAEC6"), (0, 1360), (0, 2000), k=.08)
            up = ease_out_back(clamp(u * 1.3))
            flag(ctx, 560, 1460 - 40 * (1 - up), t, "india", 1.8 * max(.05, up), 380)
            contact(ctx, 420, 1640, 140)
            person(ctx, 420, 1640, 1.1, t, "bana", "point", "strain", look=(.6, -.6))
            ctx.restore()
            hm.snowfall(ctx, t, 80)
        else:
            u = clamp((t - f) / max(.9, d - f))
            ctx.save()
            camera(ctx, lerp(1.14, 1.0, ease_in_out(u)), 560, 600)
            hm.glacier(ctx, t, "dawn", 1150, key="top")
            rays(ctx, 300, 640, t, 1.0)
            glow(ctx, 640, 420, 520, hexc("#FFF2C8"), .7)
            form(ctx, [(-200, 1500), (300, 1380), (800, 1420), (1300, 1360), (1300, 2100), (-200, 2100)], hexc("#FFFFFF"), hexc("#9AAEC6"), (0, 1360), (0, 2000), k=.08)
            flag(ctx, 470, 1440, t, "india", 3.0, 385)
            for x, y, s, w in ((200, 1560, .9, "snow2"), (880, 1560, .9, "snow"), (600, 1700, 1.1, "bana")):
                contact(ctx, x, y, 140 * s, .4)
                person(ctx, x, y, s, t + x, w, "salute", "smile" if w == "bana" else "firm", lit="#FFE0A8", lit_a=.3)
            ctx.restore()
            hm.snowfall(ctx, t, 50)
            flash(ctx, t, f, (1, 1, .9), .6, .28)


class Top(Cued):
    def beats(self, d):
        return {"n": max(1.2, self.cue("BANA", d * .6) - .1)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["n"], "boom"), (self.beats(d)["n"] + .1, "shimmer")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["n"]
        if t < n:
            u = clamp(t / n)
            close_up(ctx, t, "bana", "smile" if u > .3 else "firm", lerp(3.4, 3.8, ease_in_out(u)), 720, lambda c, q: hm.glacier(c, q, "dawn", 1150, key="top"),
                     tint="#1A1420", shade_a=.2, warm="#FFE0A8", lit="#FFE0A8", lit_a=.3, look=(.1, -.2))
        else:
            u = clamp((t - n) / max(.6, d - n))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 900)
            hm.glacier(ctx, t, "day", 1150, key="top")
            rays(ctx, 540, 420, t, .8)
            form(ctx, [(-200, 1500), (300, 1380), (800, 1420), (1300, 1360), (1300, 2100), (-200, 2100)], hexc("#FFFFFF"), hexc("#9AAEC6"), (0, 1360), (0, 2000), k=.08)
            flag(ctx, 300, 1450, t, "india", 2.2, 460)
            q = ease_out_back(clamp((t - n) / .4))
            board(ctx, 640, 1380, 1.8 * max(.05, q), t)
            ctx.restore()
            hm.snowfall(ctx, t, 40)
            flash(ctx, t, n, (1, 1, .9), .6, .28)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Naam().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"naam": Naam, "kila": Kila, "toli": Toli, "grenade": Grenade, "tiranga": Tiranga, "top": Top}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Pakistan Ki Chauki Ka Naam Aaj Bana Top Kyun Hai? #shorts",
        "Siachen Ki Sabse Oonchi Chauki: Quaid Post Se Bana Top #shorts",
        "21000 Feet Par Ek Grenade... Aur Chauki Ka Naam Badal Gaya #shorts",
    ],
    "title": "Pakistan Ki Chauki Ka Naam Aaj Bana Top Kyun Hai? #shorts",
    "thumb_text": "BANA TOP",
    "queries": ["bana singh", "bana top siachen", "quaid post"],
    "description": (
        "Bana Singh aur Bana Top: Siachen ki sabse oonchi chauki, Quaid Post, lagbhag 21,000 feet par barf ke kile jaisi thi. "
        "23 June 1987 ko Operation Rajiv shuru hua. Naib Subedar Bana Singh (8 JAK LI) apni chhoti si toli ke saath barf ki deewar "
        "chadhe, bunker mein grenade phenka, aur 26 June 1987 ko chauki par tiranga lehra gaya. Aaj us chauki ka naam hai Bana Top, "
        "aur Bana Singh ko Param Vir Chakra mila.\n\n"
        "Siachen mein sabse mushkil kya hai: dushman, ya minus 40 ki thand? Comment mein likho.\n\n"
        "Sources: Bana Singh aur Operation Rajiv (Wikipedia), ThePrint, The Tribune.\n\n"
        "#Shorts #BanaSingh #Siachen #IndianArmy #RealityShift"
    ),
    "tags": ["bana singh", "bana top", "quaid post", "operation rajiv", "siachen 1987", "param vir chakra", "siachen glacier", "indian army",
             "jak li", "reality shift"],
    "hashtags": ["#Shorts", "#BanaSingh", "#Siachen"],
    "pinned_comment": "21,000 feet par sabse bada dushman kaun: SAAMNE WALA bunker, ya minus 40 ki THAND? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    hm.glacier(ctx, 1.0, "day", 1150, key="top")
    rays(ctx, 540, 600, 1.0, .8)
    form(ctx, [(-200, 1500), (300, 1380), (800, 1420), (1300, 1360), (1300, 2100), (-200, 2100)], hexc("#FFFFFF"), hexc("#9AAEC6"), (0, 1360), (0, 2000), k=.08)
    flag(ctx, 160, 1380, .4, "india", 2.2, 420)
    board(ctx, 880, 1640, 1.0, 0.4)
    person(ctx, 500, 1880 + 520, 2.0, 0.4, "bana", "salute", "firm", lit="#FFE0A8", lit_a=.3)
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .03, .05, .14, 1)
    g.add_color_stop_rgba(.7, .03, .05, .14, .8)
    g.add_color_stop_rgba(1, .03, .05, .14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    text(ctx, "DUSHMAN KI CHAUKI", 540, 220, 120, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "HUMARA NAAM!", 540, 400, 150, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=26)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.bana_top_1987")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
