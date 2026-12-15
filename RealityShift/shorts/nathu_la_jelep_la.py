"""Reality Shift Short - "Do darre, ek faisla: Nathu La bacha, Jelep La gaya" (~22s, 6 scenes). 15 Dec, 4:30 PM.

New angle on Nathu La (nathu_la_1967, 26 Nov, told only the September 1967 artillery order): the story starts in 1965,
when China gave an ultimatum to vacate two passes. Jelep La was vacated; Sagat Singh did not leave Nathu La.

Facts (see SOURCES): Maj Gen Sheru Thapliyal (an artillery observation officer there in 1967) writes that 27 Mountain
Division vacated Jelep La, which stays in Chinese possession, while Sagat Singh refused to vacate Nathu La; that in Sep
1967 the Chinese fired on troops laying the wire; and that Indian observation from Sebu La and Camel's Back let the
artillery destroy most of the bunkers on the north shoulder. No gore: fire is flashes and silhouettes.

Usage:
  python make.py nathu_la_jelep_la --check | --preview | --kiki-export
  python make.py nathu_la_jelep_la
"""

import importlib
import json
import math
import sys

import cairo

from core import delivery
from core import engine
from core import lego
from core.engine import *  # noqa: F401,F403
from shorts.batra import big_flag
from shorts.chabahar import Cued
from shorts.dograi_1965 import ashoka_chakra
from shorts.kusha_sudarshan_chakra import burst, jawan

TOPIC = "NATHU LA JELEP LA 1965 ULTIMATUM SAGAT SINGH REFUSED TO VACATE"
OUTPUTS = {"edge": "nathu_la_jelep_la_short.mp4", "files": "nathu_la_jelep_la_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "scan", "palette": "khaki", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.70
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 96            # >= 6 away from Arjun 106 / Siachen 80
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["khaki"]
SAFFRON = hexc("#FF9933")
GREEN = hexc("#3DDC84")
RED = hexc("#E2483A")
GOLD = hexc("#FFD166")
SKY = hexc("#5FD3FF")
FIRE = hexc("#FF6A1A")
WHITE = (1.0, 1.0, 1.0)
SNOW = hexc("#EEF4FA")

SOURCES = [
    "Maj Gen Sheru Thapliyal, 'When Chinese were given a bloody nose', Indian Defence Review - "
    "https://indiandefencereview.com/when-chinese-were-given-a-bloody-nose/",
    "Nathu La and Cho La clashes (Wikipedia): high ground at Sebu La and Camel's Back, bunkers destroyed - "
    "https://en.wikipedia.org/wiki/Nathu_La_and_Cho_La_clashes",
    "Swarajya: Nathu La and Cho La clashes of 1967 - "
    "https://swarajyamag.com/defence/nathu-la-and-cho-la-clashes-of-1967-how-the-indian-army-dealt-with-chinese-trouble",
]

SPEC = [
    {
        "key": "dhamki",
        "accent": SAFFRON,
        "text": "1965",
        "visual": "Nathu La in daylight, tricolour flying: a Chinese officer points 'leave'; Gen Sagat Singh stands firm",
        "vo": [("hook", [
            ("चीन ने नाथू ला", "CHINA NE NATHU LA"),
            ("खाली करने को कहा,", "KHAALI KARNE KO KAHA,"),
            ("पर सगत सिंह", "PAR SAGAT SINGH"),
            ("नहीं माने।", "NAHI MAANE."),
        ])],
    },
    {
        "key": "jelep",
        "accent": RED,
        "text": "JELEP LA",
        "visual": "The next pass: the Indian post empties, jawans walk away left, Chinese soldiers walk in from the right",
        "vo": [("tell", [
            ("पास का जेलेप ला", "PAAS KA JELEP LA"),
            ("खाली हुआ,", "KHAALI HUA,"),
            ("तो चीन वहां", "TO CHINA WAHAN"),
            ("बैठ गया।", "BAITH GAYA."),
        ])],
    },
    {
        "key": "taar",
        "accent": SKY,
        "text": "1967",
        "visual": "Back at Nathu La in 1967: jawans hammer iron pickets and the wire grows along the pass",
        "vo": [("build", [
            ("दो साल बाद", "DO SAAL BAAD"),
            ("नाथू ला पर", "NATHU LA PAR"),
            ("तार लगी,", "TAAR LAGI,"),
        ])],
    },
    {
        "key": "fire",
        "accent": FIRE,
        "text": "NORTH SHOULDER",
        "visual": "The bunkers on the north shoulder open fire over the wire; jawans drop behind the rocks",
        "vo": [("build", [
            ("तो चीन ने", "TO CHINA NE"),
            ("फायर खोल दिया।", "FIRE KHOL DIYA."),
        ])],
    },
    {
        "key": "oonchai",
        "accent": GOLD,
        "text": "SEBU LA",
        "visual": "From the Indian peak an officer with binoculars looks down on the bunkers; shells arc in, bunkers burst",
        "vo": [("punch", [
            ("ऊंचाई हमारी थी,", "OONCHAI HAMARI THI,"),
            ("तो हमारी तोपों ने", "TO HAMARI TOPON NE"),
            ("बंकर तोड़ दिए।", "BUNKER TOD DIYE."),
        ])],
    },
    {
        "key": "aaj",
        "accent": GREEN,
        "text": "AAJ",
        "visual": "Split frame: tricolour over Nathu La above, the Chinese post on Jelep La below; loop to frame 0",
        "vo": [("punch", [
            ("आज नाथू ला", "AAJ NATHU LA"),
            ("हमारे पास है,", "HAMARE PAAS HAI,"),
            ("और जेलेप ला", "AUR JELEP LA"),
            ("चीन के पास।", "CHINA KE PAAS."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "NATHU": SAFFRON, "JELEP": RED, "KHAALI": RED, "SAGAT": GOLD, "SINGH": GOLD, "NAHI": GREEN, "CHINA": RED,
    "TAAR": SKY, "FIRE": FIRE, "OONCHAI": GOLD, "TOPON": FIRE, "TOD": GREEN, "HAMARE": GREEN,
}


# ============================================================ the passes

def peaks(ctx, pts, base, c, cap, k=0.30):
    """Faceted mountains: each (x, top, half width) has a lit side, a shaded side and a snow cap."""
    for x, top, w in pts:
        h = base - top
        ctx.move_to(x - w, base)
        ctx.line_to(x, top)
        ctx.line_to(x + w, base)
        ctx.close_path()
        rgba(ctx, c)
        ctx.fill()
        ctx.move_to(x, top)
        ctx.line_to(x + w, base)
        ctx.line_to(x + w * 0.10, base)
        ctx.line_to(x - w * 0.06, top + h * 0.5)
        ctx.close_path()
        rgba(ctx, shade(c, 0.78))
        ctx.fill()
        q = k * w
        ctx.move_to(x, top)
        ctx.line_to(x + q, top + h * k)
        ctx.line_to(x + q * 0.5, top + h * k * 0.8)
        ctx.line_to(x + q * 0.1, top + h * k * 1.2)
        ctx.line_to(x - q * 0.4, top + h * k * 0.8)
        ctx.line_to(x - q, top + h * k)
        ctx.close_path()
        rgba(ctx, cap)
        ctx.fill()


MOODS = {   # sky top, sky bottom, far peaks, shoulders, ground
    "day": ("#2E6CA8", "#CFE6F4", "#8FA9C2", "#6C7B86", "#E3EBF2"),
    "dull": ("#4A5563", "#AEB7BF", "#87919C", "#5C646C", "#C3CAD1"),
    "storm": ("#2A2230", "#B0584A", "#5E5566", "#3F3E4A", "#A79FA8"),
}


def pass_bg(ctx, t, mood="day", ground=900):
    """A V-shaped pass: far snow peaks seen through the gap, a rocky shoulder on each side, snow on the saddle."""
    s0, s1, far, sh, gr = (hexc(c) for c in MOODS[mood])
    g = cairo.LinearGradient(0, 0, 0, ground)
    g.add_color_stop_rgb(0, *s0)
    g.add_color_stop_rgb(1, *s1)
    ctx.set_source(g)
    ctx.rectangle(-150, -150, W + 300, H + 300)
    ctx.fill()
    for i in range(4):                                         # drifting cloud bands
        x = (i * 420 + t * 26) % 1700 - 300
        ctx.push_group()
        for k, q in enumerate((30, 48, 56, 40, 26)):
            circle(ctx, x + k * 52, 300 + 70 * (i % 2) - q * 0.5, q, WHITE)
        rrect(ctx, x - 40, 300 + 70 * (i % 2) - 26, 290, 34, 17)
        rgba(ctx, WHITE)
        ctx.fill()
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(0.22)
    peaks(ctx, ((300, 520, 330), (760, 560, 320), (540, 440, 330)), ground, far, WHITE if mood == "day" else SNOW)
    for side in (-1, 1):                                       # the two shoulders frame the gap
        x0 = -150 if side < 0 else W + 150
        ctx.move_to(x0, 560)
        for x, y in ((90, 600), (170, 700), (250, 745), (300, 830), (390, ground + 20)):
            ctx.line_to(x if side < 0 else W - x, y)
        ctx.line_to(x0, ground + 20)
        ctx.close_path()
        rgba(ctx, sh if side < 0 else shade(sh, 0.85))
        ctx.fill()
        for k in range(4):
            x = 40 + k * 70
            x = x if side < 0 else W - x
            line(ctx, [(x, 660 + k * 52), (x - side * -44, 690 + k * 54)], SNOW, 14, 0.75)
    g = cairo.LinearGradient(0, ground, 0, 1260)
    g.add_color_stop_rgb(0, *gr)
    g.add_color_stop_rgb(1, *shade(gr, 0.72))
    ctx.set_source(g)
    ctx.rectangle(-150, ground, W + 300, H)
    ctx.fill()
    for i in range(12):                                        # rocks poking through the snow
        x, y = rnd(i, 3) * 1180 - 50, ground + 30 + rnd(i, 4) * 320
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.4)
        circle(ctx, 0, 0, 16 + 22 * rnd(i, 5), shade(sh, 0.9), 0.55)
        ctx.restore()


def snowfall(ctx, t, n=36, a=0.8, y0=150, y1=1270):
    for k in range(n):
        y = y0 + (rnd(k, 2) * (y1 - y0) + t * (110 + 90 * rnd(k, 3))) % (y1 - y0)
        circle(ctx, (rnd(k, 5) * 1250 + t * 55) % 1250 - 80, y, 3 + 3 * rnd(k, 6), WHITE, a)


def tricolour(ctx, x, y, t, s=1.0, h=330, drop=0.0):
    """Flag on a pole with its foot at (x, y); drop 0..1 lowers it."""
    line(ctx, [(x, y), (x, y - h * s)], hexc("#D8DCE0"), 10 * s)
    fy = y - h * s + 62 * s + drop * (h - 130) * s
    big_flag(ctx, x + 98 * s, fy, 190 * s, 120 * s, t)
    ashoka_chakra(ctx, x + 98 * s, fy + 13 * math.sin(t * 3 - 3), 17 * s)


def china_flag(ctx, x, y, t, s=1.0, h=330):
    line(ctx, [(x, y), (x, y - h * s)], hexc("#D8DCE0"), 10 * s)
    n, w, fh, top = 24, 190 * s, 120 * s, y - h * s + 4 * s
    for i in range(n):
        u = i / n
        ctx.rectangle(x + w * u, top + 16 * s * math.sin(t * 3 - u * 6) * u, w / n + 1, fh)
    rgba(ctx, hexc("#D02A22"))
    ctx.fill()

    def star(cx, cy, r):
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            rr = r if k % 2 == 0 else r * 0.4
            (ctx.move_to if k == 0 else ctx.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
        ctx.close_path()
        rgba(ctx, hexc("#FFDE2E"))
        ctx.fill()
    star(x + 38 * s, top + 36 * s, 21 * s)
    for dx, dy in ((70, 14), (83, 30), (83, 50), (70, 66)):
        star(x + dx * s, top + dy * s, 7.5 * s)


def post(ctx, x, y, s, lit=True):
    """Small stone border post with a tin roof."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -130, -130, 260, 130, 4)
    rgba(ctx, hexc("#7A7468"))
    ctx.fill()
    for r in range(4):
        for c in range(6):
            rrect(ctx, -126 + c * 43 + (12 if r % 2 else 0), -126 + r * 32, 36, 26, 5)
            rgba(ctx, hexc("#8F887A"))
            ctx.fill()
    ctx.move_to(-160, -126)
    ctx.line_to(-110, -190)
    ctx.line_to(110, -190)
    ctx.line_to(160, -126)
    ctx.close_path()
    rgba(ctx, hexc("#4E5A50"))
    ctx.fill()
    rrect(ctx, -28, -84, 56, 84, 4)
    rgba(ctx, hexc("#2A221A"))
    ctx.fill()
    rrect(ctx, 52, -90, 50, 38, 4)
    rgba(ctx, GOLD if lit else hexc("#1E1E1E"), 0.9)
    ctx.fill()
    ctx.restore()


def bunker(ctx, x, y, s, hit=-1.0, t=0.0):
    """Log-and-sandbag bunker; hit = seconds since the shell landed (< 0 = intact)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if hit > 0.12:                                             # collapsed: slumped bags and smoke
        for k in range(9):
            circle(ctx, -100 + k * 25, -14 - 18 * rnd(k, 8), 22, hexc("#3A3630"))
        line(ctx, [(-70, -20), (10, -74)], hexc("#2A2018"), 15)
        line(ctx, [(80, -16), (30, -66)], hexc("#2A2018"), 15)
        for k in range(6):
            v = (t * 0.5 + k / 6) % 1.0
            circle(ctx, 20 * math.sin(k * 2 + t) + 40 * v, -50 - 210 * v, 26 + 44 * v, hexc("#3A3436"), 0.45 * (1 - v))
    else:
        rrect(ctx, -110, -92, 220, 92, 10)
        rgba(ctx, hexc("#4C463E"))
        ctx.fill()
        rrect(ctx, -82, -62, 164, 26, 4)
        rgba(ctx, hexc("#0E0C0A"))
        ctx.fill()
        for r in range(2):
            for k in range(6):
                rrect(ctx, -122 + k * 41 + r * 12, -118 + r * 22 - 0, 40, 24, 11)
                rgba(ctx, hexc("#8A7B5C") if (k + r) % 2 else hexc("#7A6C50"))
                ctx.fill()
    ctx.restore()


def pickets(ctx, x0, x1, y, grow):
    """Iron pickets with three strands; grow 0..1 lays them from left to right."""
    n = 6
    xe = lerp(x0, x1, clamp(grow))
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1))
        if x <= xe + 2:
            line(ctx, [(x, y), (x + 4, y - 190)], hexc("#3E4650"), 12)
    for dy in (60, 115, 170):
        line(ctx, [(x0, y - dy), (xe, y - dy + 4)], hexc("#59636E"), 5)
        for k in range(int((xe - x0) / 44)):
            bx = x0 + 22 + k * 44
            line(ctx, [(bx - 7, y - dy - 9), (bx + 7, y - dy + 11)], hexc("#59636E"), 3)
            line(ctx, [(bx + 7, y - dy - 9), (bx - 7, y - dy + 11)], hexc("#59636E"), 3)


def general(ctx, x, y, s, t, pose="stand"):
    """Maj Gen Sagat Singh: the jawan rig with a red-banded peaked cap, red collar tabs and a medal bar."""
    jawan(ctx, x, y, s, t, pose)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    by = 2 * math.sin(t * 2.4)
    hy = -380 + by
    ctx.move_to(-52, hy - 34)
    ctx.curve_to(-50, hy - 72, 50, hy - 76, 56, hy - 38)
    ctx.line_to(40, hy - 20)
    ctx.line_to(-40, hy - 20)
    ctx.close_path()
    rgba(ctx, hexc("#59663F"))
    ctx.fill()
    rrect(ctx, -41, hy - 30, 82, 13, 3)
    rgba(ctx, hexc("#B3202A"))
    ctx.fill()
    ctx.move_to(-36, hy - 18)
    ctx.curve_to(-20, hy - 6, 24, hy - 6, 40, hy - 18)
    ctx.close_path()
    rgba(ctx, hexc("#17140F"))
    ctx.fill()
    circle(ctx, 0, hy - 40, 8, GOLD)
    for k in (-1, 1):
        rrect(ctx, k * 20 - 7, -336 + by, 14, 24, 3)
        rgba(ctx, hexc("#B3202A"))
        ctx.fill()
    for k, c in enumerate((RED, GOLD, GREEN)):
        ctx.rectangle(10 + k * 10, -312 + by, 9, 9)
        rgba(ctx, c)
        ctx.fill()
    ctx.restore()


# ============================================================ scenes

class Dhamki(Cued):
    def beats(self, d):
        return {"k": self.cue("KHAALI", d * 0.3), "s": self.cue("SAGAT", d * 0.6), "n": self.cue("NAHI", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        pass_bg(ctx, t, "day")
        post(ctx, 300, 935, 0.75)
        tricolour(ctx, 452, 960, t, 1.1, 360)
        firm = ease_out_back(clamp((t - b["n"] + 0.05) / 0.3))
        back = ease_in_out(clamp((t - b["n"] - 0.05) / 0.45))
        if firm > 0:
            glow(ctx, 330, 850, 300, GOLD, 0.35 * clamp(firm))
        for i, x in enumerate((70, 185)):
            jawan(ctx, x, 1085, 0.62, t + i, "stand")
        step = 46 * ease_in_out(clamp((t - b["s"]) / 0.4))     # one step forward as he is named
        general(ctx, 400 + step, 1135, 0.98, t)
        jawan(ctx, 985 + 30 * back, 1085, 0.62, t + 1, "stand", kit="enemy", flip=True)
        jawan(ctx, 830 + 70 * back, 1128, 0.9, t, "point" if t < b["n"] + 0.1 else "stand", kit="enemy", flip=True)
        snowfall(ctx, t, 26)


class Jelep(Cued):
    """The neighbouring pass: our flag goes, the post empties, the others move in."""
    def beats(self, d):
        return {"k": self.cue("KHAALI", d * 0.3), "c": self.cue("CHINA", d * 0.55), "b": self.cue("BAITH", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["b"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        pass_bg(ctx, t, "dull")
        post(ctx, 560, 950, 1.0, lit=t < b["k"] or t > b["b"])
        gone = clamp((t - b["k"] + 0.1) / 0.5)
        if t < b["b"]:
            line(ctx, [(745, 985), (745, 625)], hexc("#D8DCE0"), 10)
            if gone < 1:
                fy = lerp(690, 890, ease_in_out(gone))
                big_flag(ctx, 745 + 98, fy, 190, 120, t, 1 - clamp((gone - 0.7) / 0.3))
                if gone < 0.7:
                    ashoka_chakra(ctx, 745 + 98, fy + 13 * math.sin(t * 3 - 3), 17)
        else:
            china_flag(ctx, 745, 985, t, 1.0, lerp(160, 360, ease_out_cubic(clamp((t - b["b"]) / 0.4))))
        away = max(0.0, t - b["k"] + 0.25)
        for i, x in enumerate((150, 300, 450)):                # jawans march off to the left
            jawan(ctx, x - 330 * away, 1120 - 4 * abs(math.sin(t * 8 + i)), 0.74, t + i, "stand", flip=True)
        come = ease_out_cubic(clamp((t - b["c"] + 0.1) / 1.0))
        for i, x in enumerate((560, 730, 900)):
            jawan(ctx, lerp(x + 720, x, come), 1120 - 4 * abs(math.sin(t * 8 + i)) * (come < 1), 0.74, t + i, "stand",
                  kit="enemy", flip=True)
        snowfall(ctx, t, 30)


class Taar(Cued):
    def beats(self, d):
        return {"w": self.cue("TAAR", d * 0.65)}

    def events(self, d):
        return [(0.35, "tick"), (0.8, "tick"), (self.beats(d)["w"], "tick")]

    def draw(self, ctx, t, d):
        pass_bg(ctx, t, "day")
        bunker(ctx, 850, 800, 0.7)
        bunker(ctx, 1010, 690, 0.5)
        grow = 0.2 + 0.8 * ease_in_out(clamp(t / max(0.5, d * 0.95)))
        tricolour(ctx, 90, 985, t, 0.95, 340)
        pickets(ctx, 130, 960, 1040, grow)
        xe = lerp(130, 960, grow)
        jawan(ctx, max(xe - 60, 430), 1120, 0.8, t, "work")
        jawan(ctx, 250, 1130, 0.8, t + 1, "work")
        jawan(ctx, 60, 1128, 0.78, t + 2, "stand")
        snowfall(ctx, t, 22)


class Fire(Cued):
    def beats(self, d):
        return {"f": self.cue("FIRE", d * 0.4)}

    def events(self, d):
        f = self.beats(d)["f"]
        return [(f, "boom"), (f + 0.35, "thud"), (f + 0.7, "thud")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        w = t - f
        sh = 9 * math.sin(t * 50) * math.exp(-w * 2.5) if w > 0 else 0
        ctx.save()
        ctx.translate(540 + sh, 800)
        z = 1.0 + 0.10 * clamp(t / d)
        ctx.scale(z, z)
        ctx.translate(-540, -800)
        pass_bg(ctx, t, "storm")
        pickets(ctx, 130, 960, 1040, 1.0)
        for i, (bx, by, s) in enumerate(((800, 830, 0.95), (985, 690, 0.65))):
            bunker(ctx, bx, by, s)
            if w > 0:
                k = 0.5 + 0.5 * math.sin(t * 40 + i * 2)
                glow(ctx, bx - 60 * s, by - 50 * s, 110 * s * (0.6 + k), FIRE, 0.9)
                circle(ctx, bx - 70 * s, by - 50 * s, 18 * s * (0.5 + k), hexc("#FFF2C0"))
        if w > 0:
            for k in range(7):
                u = (t * 2.1 + k / 7) % 1.0
                x0, y0 = (740, 785) if k % 2 else (945, 660)
                x1, y1 = 60 + 70 * k, 985 + 22 * (k % 3)
                x, y = lerp(x0, x1, u), lerp(y0, y1, u)
                a = math.atan2(y1 - y0, x1 - x0)
                line(ctx, [(x - 70 * math.cos(a), y - 70 * math.sin(a)), (x, y)], GOLD, 7, 0.95)
        duck = ease_out_cubic(clamp((w - 0.05) / 0.25))
        for i, x in enumerate((170, 360, 560)):                # they drop behind the rocks (no one is shown hit)
            ctx.save()
            ctx.rectangle(-150, 0, W + 300, 1120)
            ctx.clip()
            jawan(ctx, x, 1125 + 135 * duck, 0.76, t + i, "stand" if duck < 0.5 else "binocs")
            ctx.restore()
            ctx.move_to(x - 115, 1150)
            ctx.line_to(x - 84, 1084)
            ctx.line_to(x - 6, 1058)
            ctx.line_to(x + 78, 1078)
            ctx.line_to(x + 115, 1150)
            ctx.close_path()
            rgba(ctx, hexc("#55525E"))
            ctx.fill()
            line(ctx, [(x - 80, 1086), (x - 6, 1061), (x + 74, 1080)], SNOW, 12, 0.85)
        snowfall(ctx, t, 26, 0.6)
        ctx.restore()


class Oonchai(Cued):
    """Our peak high on the left, their bunkers far below on the right: the height is the whole reason."""
    BX = ((640, 1060, 0.62), (820, 1010, 0.56), (970, 1065, 0.6))

    def beats(self, d):
        return {"t": self.cue("TOPON", d * 0.4), "b": self.cue("BUNKER", d * 0.6)}

    def hits(self, d):
        b = self.beats(d)["b"]
        return [b, b + 0.4, b + 0.75]

    def events(self, d):
        return [(self.beats(d)["t"], "whoosh")] + [(h, "boom") for h in self.hits(d)]

    def draw(self, ctx, t, d):
        g = cairo.LinearGradient(0, 0, 0, 1000)
        g.add_color_stop_rgb(0, *hexc("#23456E"))
        g.add_color_stop_rgb(0.6, *hexc("#E39A5C"))
        g.add_color_stop_rgb(1, *hexc("#F7D9A0"))
        ctx.set_source(g)
        ctx.rectangle(-150, -150, W + 300, H + 300)
        ctx.fill()
        peaks(ctx, ((640, 640, 300), (930, 580, 320)), 1000, hexc("#8C8398"), SNOW)
        ctx.rectangle(-150, 985, W + 300, H)
        rgba(ctx, hexc("#CFC9CE"))
        ctx.fill()
        for (bx, by, s), h in zip(self.BX, self.hits(d)):
            bunker(ctx, bx, by, s, t - h, t)
        # the Indian peak
        ctx.move_to(-150, 1400)
        ctx.line_to(-150, 560)
        for x, y in ((60, 545), (330, 552), (400, 620), (420, 730), (500, 860), (520, 1010), (600, 1180), (640, 1400)):
            ctx.line_to(x, y)
        ctx.close_path()
        rgba(ctx, hexc("#4E5560"))
        ctx.fill()
        ctx.move_to(-150, 560)
        for x, y in ((60, 545), (330, 552), (400, 620), (350, 612), (300, 650), (240, 604), (170, 660), (90, 606),
                     (20, 650), (-150, 610)):
            ctx.line_to(x, y)
        ctx.close_path()
        rgba(ctx, WHITE)
        ctx.fill()
        for k in range(5):
            line(ctx, [(40 + k * 84, 740 + k * 70), (110 + k * 76, 800 + k * 74)], SNOW, 16, 0.5)
        tricolour(ctx, 70, 560, t, 0.85, 340)
        jawan(ctx, 300, 566, 0.66, t, "binocs")
        # line of sight, then the shells
        if t < self.beats(d)["b"]:
            a = 0.5 * clamp((t - 0.1) / 0.3)
            ctx.move_to(325, 312)
            ctx.line_to(600, 1030)
            ctx.line_to(1060, 1000)
            ctx.close_path()
            rgba(ctx, GOLD, a * 0.4)
            ctx.fill()
        for (bx, by, s), h in zip(self.BX, self.hits(d)):
            u = (t - (h - 0.55)) / 0.55
            if 0 < u < 1:
                def at(v, bx=bx, by=by):
                    return lerp(-60, bx, v), lerp(420, by - 30, v) - 330 * math.sin(v * math.pi) * (1 - 0.3 * v)
                line(ctx, [at(max(0.0, u - 0.10)), at(max(0.0, u - 0.05)), at(u)], GOLD, 9, 0.8)
                circle(ctx, *at(u), 12, hexc("#FFF2C0"))
            burst(ctx, bx, by - 40, t - h, 120)
        snowfall(ctx, t, 20, 0.6)


class Aaj(Cued):
    def beats(self, d):
        return {"h": self.cue("HAMARE", d * 0.3), "j": self.cue("JELEP", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["h"], "shimmer"), (b["j"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        ctx.rectangle(-150, -150, W + 300, 150 + 640)
        ctx.clip()
        ctx.translate(0, -330)
        pass_bg(ctx, t, "day")
        post(ctx, 250, 945, 0.8)
        glow(ctx, 620, 720, 260, GOLD, 0.35 * clamp((t - b["h"]) / 0.3))
        tricolour(ctx, 520, 960, t, 1.35, 345)
        for i, x in enumerate((420, 760, 920)):
            jawan(ctx, x, 966, 0.56, t + i, "cheer" if t > b["h"] else "salute")
        ctx.restore()
        ctx.save()
        ctx.rectangle(-150, 640, W + 300, H)
        ctx.clip()
        ctx.translate(0, 175)
        pass_bg(ctx, t + 3, "dull")
        post(ctx, 250, 935, 0.8)
        china_flag(ctx, 520, 950, t, 1.15, 300)
        for i, x in enumerate((420, 780, 930)):
            jawan(ctx, x, 955, 0.56, t + i, "stand", kit="enemy", flip=True)
        k = 1 - clamp((t - b["j"] + 0.1) / 0.3)                # the lower half stays dark until it is named
        ctx.rectangle(-150, -200, W + 300, H + 400)
        rgba(ctx, (0.03, 0.04, 0.06), 0.72 * k)
        ctx.fill()
        ctx.restore()
        ctx.rectangle(-150, 633, W + 300, 14)
        rgba(ctx, hexc("#14120E"))
        ctx.fill()
        snowfall(ctx, t, 26)
        if t > d - 0.4:                                        # loop back into the first frame
            ctx.push_group()
            Dhamki().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.4)) / 0.4))


SCENE_CLASSES = {"dhamki": Dhamki, "jelep": Jelep, "taar": Taar, "fire": Fire, "oonchai": Oonchai, "aaj": Aaj}


def write_alignment(final):
    out = [
        {
            "key": spec["key"],
            "start": round(s["start"], 3),
            "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]],
        }
        for spec, s in zip(SPEC, engine.SCENES)
    ]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "China Ne Kaha Nathu La Khaali Karo... Sagat Singh Nahi Maane #shorts",
        "Nathu La Hamara, Jelep La China Ka: Ek Faisle Ka Farak #shorts",
        "Nathu La 1967: Kahani 1965 Mein Shuru Hui Thi #shorts",
    ],
    "title": "China Ne Kaha Nathu La Khaali Karo... Sagat Singh Nahi Maane #shorts",
    "thumb_text": "EK GAYA EK BACHA",
    "queries": ["nathu la 1967", "sagat singh nathu la", "jelep la", "india china 1967 war"],
    "description": (
        "Nathu La 1967 ki kahani 1965 mein shuru hui thi: China ne Sikkim border ke do darre, Nathu La aur Jelep La, "
        "khaali karne ka ultimatum diya. Jelep La khaali kar diya gaya aur wahan China baith gaya, par Sagat Singh ne "
        "Nathu La nahi chhoda. September 1967 mein taar lagane par China ne fire khola, aur Sebu La aur Camel's Back ki "
        "oonchai se dikhne ki wajah se hamari topon ne North Shoulder ke zyadatar bunker tod diye.\n\n"
        "Note: Nathu La ek border darra hai; dakshini hissa Bharat ke paas hai, uttari shoulder China ke paas.\n\n"
        "Jelep La khaali karna sahi tha ya galti? Comment mein likho.\n\n"
        "Sources: Maj Gen Sheru Thapliyal (Indian Defence Review), Swarajya, Nathu La and Cho La clashes (Wikipedia).\n\n"
        "#Shorts #NathuLa #SagatSingh #IndianArmy #RealityShift"
    ),
    "tags": [
        "nathu la 1967", "sagat singh", "jelep la", "nathu la clash", "india china 1967", "sikkim border",
        "indian army history", "cho la", "reality shift",
    ],
    "hashtags": ["#Shorts", "#NathuLa", "#SagatSingh"],
    "pinned_comment": "1965 mein do darre the: Jelep La khaali hua, Nathu La nahi. Jelep La chhodna SAHI tha (jung "
                      "Pakistan se chal rahi thi) ya GALTI? Apna vote likho 👇",
}


def thumbnail(ctx):
    ctx.save()
    ctx.translate(0, 560)
    Aaj().draw(ctx, 4.0, 6.0)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, 0.05, 0.12, 0.22, 1)
    g.add_color_stop_rgba(0.85, 0.05, 0.12, 0.22, 1)
    g.add_color_stop_rgba(1, 0.05, 0.12, 0.22, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 700)
    ctx.fill()
    text(ctx, "EK BACHA", 540, 200, 160, GREEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "EK GAYA", 540, 385, 160, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "NATHU LA  /  JELEP LA", 540, 540, 78, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=11)
    text(ctx, "REALITY SHIFT", 540, 1860, 42, WHITE, a=0.85)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.nathu_la_jelep_la")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
