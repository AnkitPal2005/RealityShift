"""Reality Shift Short - "Arjun ya T-90: trial jeeta, phir bhi kam kharida" (~22s, 6 scenes). 15 Dec, 11:30 AM.

Angle: one number explains the paradox. The Mk1A weighs about 68 t, the T-90 about 46 t, and the Army has said most
Punjab bridges were built for about 50 t. The 23 Nov long video covers the whole debate; this Short is only the bridge.

Facts (see SOURCES): in the Feb-Mar 2010 Rajasthan trial the Arjun Mk1 reportedly outperformed the T-90 (the results
were never officially published; a 2014 CAG report said some parameters were relaxed for the T-90). Orders: 124 Mk1 +
118 Mk1A. The Arjun has a human loader (crew 4), the T-90 an autoloader (crew 3).

Usage:
  python make.py arjun_vs_t90 --check | --preview | --kiki-export
  python make.py arjun_vs_t90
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
from longform.arjun_tank import dust, flash, mini_tank, tank
from shorts.chabahar import Cued
from shorts.kusha_sudarshan_chakra import jawan

TOPIC = "ARJUN MK1A VS T-90 BHISHMA 68 TON WEIGHT PUNJAB BRIDGES"
OUTPUTS = {"edge": "arjun_vs_t90_short.mp4", "files": "arjun_vs_t90_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "shutter", "palette": "amber", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.45
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 106           # >= 6 away from Siachen 80 / Dograi 92
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["amber"]
GOLD = hexc("#FFC845")
CYAN = hexc("#5CE1E6")
RED = hexc("#FF4D2E")
GREEN = hexc("#3DDC84")
SAFFRON = hexc("#FF9933")
WHITE = (1.0, 1.0, 1.0)
DARK = hexc("#14110D")

SOURCES = [
    "Arjun (tank), Wikipedia: 2010 comparative trial, 124 Mk1 + 118 Mk1A orders, CAG note on relaxed T-90 parameters - "
    "https://en.wikipedia.org/wiki/Arjun_(tank)",
    "Business Insider India: the Army says most Punjab bridges were built for about 50 tons - "
    "https://www.businessinsider.in/arjun-mbt-mk-i-overweight/articleshow/53542486.cms",
    "ThePrint: why the order for 118 Arjuns is the last (weight, few 70-tonne bridges near the border) - "
    "https://theprint.in/brahmastra/why-the-armys-order-for-118-arjuns-is-its-last-despite-being-indias-most-potent-"
    "tank/611917",
    "DNA India: T-90 and T-72 tanks deployed in the Chumar-Demchok area of eastern Ladakh, Sep 2020 - "
    "https://dnaindia.com/india/report-india-deploys-t-72-t-90-tanks-infantry-combat-vehicles-along-lac-in-eastern-"
    "ladakh-2845676",
    "Adda247: Arjun Mk1A about 68.5 t vs T-90 Bhishma about 46.5 t, loader vs autoloader - "
    "https://currentaffairs.adda247.com/arjun-mk1a-vs-t-90-bhishma-best-indian-main-battle-tank/",
]

SPEC = [
    {
        "key": "trial",
        "accent": GOLD,
        "text": "RAJASTHAN TRIAL",
        "visual": "Desert race: the sand-coloured Arjun and the olive T-90 charge side by side; Arjun pulls ahead and fires",
        "vo": [("hook", [
            ("अर्जुन ट्रायल में", "ARJUN TRIAL MEIN"),
            ("टी नब्बे से", "T-90 SE"),
            ("आगे निकला,", "AAGE NIKLA,"),
        ])],
    },
    {
        "key": "kharid",
        "accent": RED,
        "text": "PHIR BHI KAM",
        "visual": "Tank parade ground from above: a short gold block of Arjuns next to a huge cyan block of T-90s",
        "vo": [("hook", [
            ("फिर भी सेना ने", "PHIR BHI SENA NE"),
            ("उसे कम खरीदा।", "USE KAM KHAREEDA."),
        ])],
    },
    {
        "key": "gola",
        "accent": GOLD,
        "text": "JAWAN YA MACHINE",
        "visual": "Two turret cutaways: a jawan pushes the shell into Arjun's gun; a carousel arm does it in the T-90",
        "vo": [("tell", [
            ("अर्जुन में गोला", "ARJUN MEIN GOLA"),
            ("जवान भरता है,", "JAWAN BHARTA HAI,"),
            ("टी नब्बे में", "T-90 MEIN"),
            ("मशीन भरती है।", "MACHINE BHARTI HAI."),
        ])],
    },
    {
        "key": "vazan",
        "accent": RED,
        "text": "68 VS 46",
        "visual": "Both tanks stand on weighbridges one above the other; the dials climb to 68 and 46",
        "vo": [("build", [
            ("नया अर्जुन", "NAYA ARJUN"),
            ("अड़सठ टन का है,", "68 TON KA HAI,"),
            ("और टी नब्बे", "AUR T-90"),
            ("छियालीस का।", "46 KA."),
        ])],
    },
    {
        "key": "pul",
        "accent": RED,
        "text": "PUNJAB KE PUL",
        "visual": "Punjab canal bridge with a 50 T limit board: the T-90 rolls across, Arjun stops as the deck cracks",
        "vo": [("punch", [
            ("पर पंजाब के कई पुल,", "PAR PUNJAB KE KAI PUL,"),
            ("पचास टन ही", "50 TON HI"),
            ("झेल पाते हैं।", "JHEL PAATE HAIN."),
        ])],
    },
    {
        "key": "jagah",
        "accent": GREEN,
        "text": "REGISTAAN / LADAKH",
        "visual": "Split frame: Arjun rolls through the desert above, the T-90 climbs a snowy Ladakh valley below; loop",
        "vo": [("punch", [
            ("इसीलिए अर्जुन", "ISILIYE ARJUN"),
            ("रेगिस्तान में रहा,", "REGISTAAN MEIN RAHA,"),
            ("और टी नब्बे", "AUR T-90"),
            ("लद्दाख पहुंच गया।", "LADAKH PAHUNCH GAYA."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "ARJUN": GOLD, "T-90": CYAN, "AAGE": GREEN, "KAM": RED, "JAWAN": GOLD, "MACHINE": CYAN, "68": RED, "46": GREEN,
    "PUL": SAFFRON, "50": RED, "REGISTAAN": GOLD, "LADAKH": CYAN,
}


# ============================================================ backgrounds

def sky(ctx, stops, y1=1100):
    g = cairo.LinearGradient(0, 0, 0, y1)
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-150, -150, W + 300, H + 300)
    ctx.fill()


def ridge(ctx, base, amp, seed, c, off=0.0, step=40, sharp=False):
    """Rolling dune (or sharp mountain) layer; off scrolls it sideways."""
    ctx.move_to(-150, H)
    for i in range(int((W + 300) / step) + 2):
        x = -150 + i * step
        k = (x + off) / 170 + seed
        v = abs(math.sin(k)) * 0.7 + abs(math.sin(k * 2.3 + seed)) * 0.3 if sharp else 0.5 + 0.5 * math.sin(k)
        ctx.line_to(x, base - amp * v)
    ctx.line_to(W + 150, H)
    ctx.close_path()
    rgba(ctx, hexc(c))
    ctx.fill()


def dunes(ctx, off=0.0, horizon=700, sun=(800, 420)):
    sky(ctx, ((0, "#28304E"), (0.45, "#B5604A"), (0.75, "#F0A860"), (1, "#F8CE8C")), horizon + 60)
    glow(ctx, *sun, 330, hexc("#FFD790"), 0.55)
    circle(ctx, *sun, 74, hexc("#FFEBC0"))
    ridge(ctx, horizon, 90, 1.2, "#A8633E", off * 0.15)
    ridge(ctx, horizon + 70, 70, 3.4, "#C2814A", off * 0.35)
    ridge(ctx, horizon + 150, 40, 5.1, "#D69C5C", off * 0.7)
    g = cairo.LinearGradient(0, horizon + 150, 0, 1250)
    g.add_color_stop_rgb(0, *hexc("#D69C5C"))
    g.add_color_stop_rgb(1, *hexc("#8E5C34"))
    ctx.set_source(g)
    ctx.rectangle(-150, horizon + 148, W + 300, H)
    ctx.fill()
    for i in range(26):                                        # wind ripples run past the tanks
        x = (rnd(i, 7) * 1500 - off) % 1500 - 200
        y = horizon + 190 + rnd(i, 8) * 330
        line(ctx, [(x, y), (x + 60 + 40 * rnd(i, 9), y - 4)], hexc("#7A4C2A"), 3, 0.35)


def snow_valley(ctx, off=0.0, horizon=820):
    sky(ctx, ((0, "#2F5E94"), (0.6, "#8DBBDD"), (1, "#DCEBF5")), horizon)
    ridge(ctx, horizon - 20, 260, 0.6, "#7F95AE", off * 0.1, 30, True)
    ridge(ctx, horizon + 20, 170, 2.1, "#E4EDF5", off * 0.2, 30, True)
    ridge(ctx, horizon + 50, 90, 4.0, "#9A8F82", off * 0.4, 30, True)
    ctx.rectangle(-150, horizon + 45, W + 300, H)
    rgba(ctx, hexc("#A89B88"))
    ctx.fill()
    for i in range(24):
        x = (rnd(i, 3) * 1500 - off) % 1500 - 200
        y = horizon + 70 + rnd(i, 4) * 260
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.35)
        circle(ctx, 0, 0, 34 + 30 * rnd(i, 5), WHITE, 0.7)
        ctx.restore()


# ============================================================ props

def cutaway(ctx, y0, y1, c, name):
    """Dark steel fighting-compartment panel with a rivet line and the tank's name plate."""
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *shade(c, 0.30))
    g.add_color_stop_rgb(1, *shade(c, 0.14))
    ctx.set_source(g)
    ctx.rectangle(-150, y0, W + 300, y1 - y0)
    ctx.fill()
    for i in range(16):
        circle(ctx, -20 + i * 75, y0 + 26, 6, shade(c, 0.55))
    for i in range(5):
        line(ctx, [(60 + i * 240, y0 + 50), (60 + i * 240, y1)], shade(c, 0.22), 6)
    text(ctx, name, 90, y0 + 74, 52, c, font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=8)


def breech(ctx, x, y, c):
    """Gun breech at the right: block with the open chamber facing left, barrel leaving to the right."""
    ctx.rectangle(x + 120, y - 36, 600, 72)
    rgba(ctx, shade(c, 0.6))
    ctx.fill()
    rrect(ctx, x, y - 86, 170, 172, 14)
    rgba(ctx, shade(c, 0.85))
    ctx.fill()
    rrect(ctx, x - 14, y - 42, 70, 84, 10)
    rgba(ctx, hexc("#0B0A08"))
    ctx.fill()


def round_(ctx, x, y, a=0.0, s=1.0):
    """Tank round, brass case + dark pointed head, nose along +x rotated by a."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.scale(s, s)
    rrect(ctx, -90, -24, 120, 48, 6)
    rgba(ctx, hexc("#D8A84A"))
    ctx.fill()
    ctx.rectangle(-90, -24, 12, 48)
    rgba(ctx, hexc("#8A6A2A"))
    ctx.fill()
    ctx.move_to(30, -20)
    ctx.curve_to(80, -18, 104, -6, 112, 0)
    ctx.curve_to(104, 6, 80, 18, 30, 20)
    ctx.close_path()
    rgba(ctx, hexc("#3A4A3A"))
    ctx.fill()
    ctx.restore()


def scale_plate(ctx, x, y, w, val, col, u):
    """Weighbridge under a tank plus a big dial number that counts up to val."""
    rrect(ctx, x - w / 2, y, w, 26, 6)
    rgba(ctx, hexc("#5C6470"))
    ctx.fill()
    for k in (-1, 1):
        ctx.move_to(x + k * w * 0.3 - 26, y + 26)
        ctx.line_to(x + k * w * 0.3 + 26, y + 26)
        ctx.line_to(x + k * w * 0.3, y + 48)
        ctx.close_path()
        rgba(ctx, hexc("#39404A"))
        ctx.fill()
    n = int(round(val * ease_out_cubic(clamp(u))))
    if u > 0:
        pop = 1 + 0.12 * math.exp(-max(0, u - 1) * 6) * (u > 1)
        text(ctx, str(n), 870, y - 190, 190 * pop, col, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
        text(ctx, "TON", 870, y - 70, 60, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=8)


# ============================================================ scenes

class Trial(Cued):
    def beats(self, d):
        return {"go": self.cue("AAGE", d * 0.55)}

    def events(self, d):
        return [(0.02, "whoosh"), (self.beats(d)["go"], "boom")]

    def draw(self, ctx, t, d):
        go = self.beats(d)["go"]
        dunes(ctx, 620 * t)
        lead = ease_in_out(clamp((t - go + 0.35) / 0.7))
        bob = 4 * math.sin(t * 17)
        x9 = 560 - 130 * lead
        dust(ctx, x9 - 130, 872, t, 1.0)
        tank(ctx, x9, 872 + bob * 0.6, 0.72, "t90", t, roll=t * 12)
        xa = 300 + 120 * lead
        dust(ctx, xa - 230, 1128, t + 0.3, 1.3)
        rec = 30 * math.exp(-max(0.0, t - go) * 7) if t > go else 0.0
        m = tank(ctx, xa, 1126 + bob, 0.98, "arjun", t, roll=t * 12, recoil=rec)
        flash(ctx, *m, t - go)


class Kharid(Cued):
    """Top view of two parade blocks. 242 ordered Arjuns against 1,000+ T-90s: one icon = about 20 tanks."""
    def beats(self, d):
        return {"k": self.cue("KAM", d * 0.5)}

    def events(self, d):
        return [(0.05, "pop"), (self.beats(d)["k"], "soft_thud")]

    def draw(self, ctx, t, d):
        k = self.beats(d)["k"]
        sky(ctx, ((0, "#2A2118"), (1, "#5A4630")), 1200)
        for i in range(9):
            line(ctx, [(-100, 240 + i * 115), (W + 100, 240 + i * 115)], hexc("#6E573C"), 3, 0.4)
        dim = 1 - 0.35 * clamp((t - k) / 0.3)
        for i in range(12):
            u = ease_out_back(clamp((t - 0.03 * i) / 0.22))
            if u > 0.02:
                mini_tank(ctx, 170 + (i % 3) * 140, 520 + (i // 3) * 115, 112 * u, "arjun", GOLD, 1.0)
        for i in range(52):
            u = ease_out_back(clamp((t - 0.012 * i) / 0.2))
            if u > 0.02:
                mini_tank(ctx, 620 + (i % 5) * 92, 300 + (i // 5) * 80, 76 * u, "t90", CYAN, dim)
        text(ctx, "ARJUN", 310, 330, 84, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
        text(ctx, "T-90", 805, 215, 84, CYAN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
        if t > k:
            a = clamp((t - k) / 0.25)
            rrect(ctx, 92, 425, 440, 480, 24)
            rgba(ctx, RED, a)
            ctx.set_line_width(9)
            ctx.stroke()


class Gola(Cued):
    def beats(self, d):
        return {"j": self.cue("JAWAN", d * 0.25), "m": self.cue("MACHINE", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(b["j"] + 0.45, "thud"), (b["m"], "beep"), (b["m"] + 0.5, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        cutaway(ctx, -150, 640, GOLD, "")
        text(ctx, "ARJUN", 90, 225, 62, GOLD, font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=8)
        cutaway(ctx, 640, H, CYAN, "T-90")
        # top: the loader walks the round into the breech
        u = ease_in_out(clamp((t - b["j"] + 0.1) / 0.6))
        by = 420
        breech(ctx, 700, by, GOLD)
        px = lerp(230, 400, u)
        ctx.save()
        ctx.rectangle(-150, -150, W + 300, 790)
        ctx.clip()
        rx = lerp(px + 215, 830, ease_in_out(clamp((u - 0.3) / 0.7)))
        ctx.save()
        ctx.rectangle(-150, 0, 150 + 712, 640)
        ctx.clip()
        round_(ctx, rx, by, 0.0, 1.15)
        ctx.restore()
        jawan(ctx, px, 792, 1.05, t, "point")                 # his hand stays behind the round and pushes it
        ctx.restore()
        # bottom: the carousel turns, its arm lifts a round and rams it
        my = 840
        breech(ctx, 700, my, CYAN)
        w = t - b["m"]
        spin = 0.5 * t if w < 0 else 0.5 * b["m"] + 3.0 * ease_out_cubic(clamp(w / 0.4))
        cx, cy = 320, 1010
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(1, 0.36)
        circle(ctx, 0, 0, 265, hexc("#22343A"))
        circle(ctx, 0, 0, 245, hexc("#35525A"))
        ctx.restore()
        for i in range(10):
            a = spin + i * math.tau / 10
            circle(ctx, cx + 200 * math.cos(a), cy + 72 * math.sin(a), 25, hexc("#D8A84A"))
            circle(ctx, cx + 200 * math.cos(a), cy + 72 * math.sin(a), 13, hexc("#3A4A3A"))
        lift = ease_in_out(clamp((w + 0.1) / 0.4))
        ram = ease_in_out(clamp((w - 0.3) / 0.35))
        ax, ay = 400, lerp(985, my, lift)
        line(ctx, [(ax - 40, 1020), (ax - 40, 730)], hexc("#7FA4AC"), 22)
        line(ctx, [(ax - 40, ay), (ax + 20, ay)], hexc("#B8D4DA"), 26)
        ctx.save()
        ctx.rectangle(-150, 640, 150 + 712, H)
        ctx.clip()
        round_(ctx, lerp(ax + 80, 820, ram), ay, 0.0, 1.15)
        ctx.restore()
        circle(ctx, 95, 800, 16, GREEN if w > 0 else RED)
        ctx.rectangle(-150, 634, W + 300, 12)
        rgba(ctx, DARK)
        ctx.fill()


class Vazan(Cued):
    def beats(self, d):
        return {"a": self.cue("68", d * 0.22), "b": self.cue("46", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["a"] + 0.45, "boom"), (b["b"] + 0.4, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sky(ctx, ((0, "#1B2028"), (0.5, "#39424E"), (1, "#222831")), 1200)
        for i in range(7):                                    # hangar ribs and lamps
            line(ctx, [(i * 180, -100), (i * 180, 1300)], hexc("#2A323C"), 14, 0.7)
        for x in (200, 540, 880):
            glow(ctx, x, 190, 190, hexc("#FFE9B0"), 0.28)
        ua, ub = (t - b["a"] + 0.05) / 0.45, (t - b["b"] + 0.05) / 0.4
        sa = 12 * ease_out_back(clamp(ua))
        shake = 7 * math.sin(t * 60) * math.exp(-max(0, ua - 1) * 5) if ua > 1 else 0
        ctx.rectangle(-150, 655, W + 300, 8)
        rgba(ctx, hexc("#12161B"))
        ctx.fill()
        tank(ctx, 340 + shake, 590 + sa, 0.86, "arjun1a", t)
        scale_plate(ctx, 340, 590 + sa, 600, 68, RED, ua)
        tank(ctx, 320, 1060 + 5 * clamp(ub), 0.86, "t90", t)
        scale_plate(ctx, 320, 1060 + 5 * clamp(ub), 520, 46, GREEN, ub)


def canal(ctx, t):
    """Punjab canal seen from the side: green fields, two banks and water under the bridge."""
    sky(ctx, ((0, "#4C86B8"), (0.6, "#A9CFE4"), (1, "#F3E7C4")), 820)
    glow(ctx, 860, 330, 220, WHITE, 0.4)
    circle(ctx, 860, 330, 56, hexc("#FFF6D8"))
    ridge(ctx, 800, 34, 2.0, "#5E7F4A", 0)
    ridge(ctx, 840, 18, 4.0, "#7FA04E", 0)
    for i in range(9):
        x = 30 + i * 128
        rrect(ctx, x, 742, 8, 70, 2)
        rgba(ctx, hexc("#5A4630"))
        ctx.fill()
        circle(ctx, x + 4, 730, 30, hexc("#4C6E38"))
    ctx.rectangle(-150, 835, W + 300, H)
    rgba(ctx, hexc("#9DB25C"))
    ctx.fill()
    g = cairo.LinearGradient(0, 1000, 0, 1260)
    g.add_color_stop_rgb(0, *hexc("#4F9BB8"))
    g.add_color_stop_rgb(1, *hexc("#225A78"))
    ctx.set_source(g)
    ctx.rectangle(-150, 1020, W + 300, H)
    ctx.fill()
    for k in range(12):
        x = (k * 137 + t * 70) % 1300 - 100
        line(ctx, [(x, 1060 + (k % 4) * 44), (x + 90, 1060 + (k % 4) * 44)], WHITE, 4, 0.35)
    for x0, x1, x2 in ((-150, 330, 250), (W + 150, 800, 880)):  # earthen banks
        ctx.move_to(x0, 960)
        ctx.line_to(x1, 960)
        ctx.line_to(x2, 1300)
        ctx.line_to(x0, 1300)
        ctx.close_path()
        rgba(ctx, hexc("#8A6A44"))
        ctx.fill()


class Pul(Cued):
    """T-90 rolls over the 50 T bridge first; then Arjun's nose touches the deck, it cracks, and Arjun backs off."""
    def beats(self, d):
        return {"f": self.cue("50", d * 0.45)}

    def events(self, d):
        f = self.beats(d)["f"]
        return [(0.1, "whoosh"), (f, "boom"), (f + 0.45, "alarm")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        canal(ctx, t)
        w = t - f
        sag = 26 * ease_out_back(clamp(w / 0.3)) if w > 0 else 5 * math.sin(clamp(t / f) * math.pi)
        pts = [(300 + i * 26.5, 958 + sag * math.sin(i / 20 * math.pi)) for i in range(21)]
        for x in (430, 565, 700):                             # piers
            rrect(ctx, x - 16, 975, 32, 300, 4)
            rgba(ctx, hexc("#7C7468"))
            ctx.fill()
        line(ctx, pts, hexc("#B9AE9C"), 34)
        line(ctx, [(x, y - 17) for x, y in pts], hexc("#DDD3C0"), 8)
        for i in range(0, 21, 4):
            line(ctx, [(pts[i][0], pts[i][1] - 14), (pts[i][0], pts[i][1] - 62)], hexc("#C9402E"), 7)
        line(ctx, [(x, y - 60) for x, y in pts], hexc("#F0E8DA"), 7)
        # T-90 crosses quickly and leaves on the right bank
        x9 = lerp(420, 925, ease_in_out(clamp(t / max(0.4, f))))
        y9 = 942 + (sag * 0.6 if x9 < 830 else 0)
        tank(ctx, x9, y9, 0.46, "t90", t, roll=x9 / 12)
        # Arjun arrives, presses the deck and is pushed back
        xa = lerp(-330, 205, ease_out_cubic(clamp(t / max(0.4, f)))) - 25 * ease_in_out(clamp((w - 0.25) / 0.6))
        tank(ctx, xa, 944, 0.62, "arjun1a", t, roll=xa / 14, rot=0.03 * clamp(w / 0.2) * (1 - clamp((w - 0.3) / 0.4)))
        if w > 0:
            for k, (dx, l) in enumerate(((20, 60), (58, 74), (96, 52))):
                x, g_ = 330 + dx, clamp(w / 0.25)
                line(ctx, [(x, 945), (x + 12, 945 + l * 0.35 * g_), (x - 6, 945 + l * 0.7 * g_), (x + 8, 945 + l * g_)],
                     hexc("#1E1812"), 7)
            for k in range(8):
                v = w * 1.3 - rnd(k, 2) * 0.25
                if 0 < v < 1:
                    circle(ctx, 340 + 90 * rnd(k, 4), 980 + 190 * v * v, 8 + 5 * rnd(k, 6), hexc("#B9AE9C"), 1 - v)
        # limit board
        pulse = 1 + 0.10 * math.sin(t * 9) * (w > 0)
        line(ctx, [(540, 900), (540, 560)], hexc("#5A5046"), 14)
        circle(ctx, 540, 520, 124 * pulse, RED)
        circle(ctx, 540, 520, 100 * pulse, WHITE)
        text(ctx, "50 T", 540, 522, 84 * pulse, DARK, font=CAPTION_FONT, bold=False)


class Jagah(Cued):
    def beats(self, d):
        return {"r": self.cue("REGISTAAN", d * 0.25), "l": self.cue("LADAKH", d * 0.7)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["l"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.save()
        ctx.rectangle(-150, -150, W + 300, 150 + 640)
        ctx.clip()
        ctx.translate(0, -330)
        dunes(ctx, 260 * t, 700, (820, 600))
        ctx.restore()
        dust(ctx, 290, 600, t, 1.0)
        tank(ctx, 420, 602 + 3 * math.sin(t * 15), 0.8, "arjun1a", t, roll=t * 8)
        ctx.save()
        ctx.rectangle(-150, 640, W + 300, H)
        ctx.clip()
        ctx.save()
        ctx.translate(0, 190)
        snow_valley(ctx, 260 * t, 790)
        ctx.restore()
        go = ease_out_cubic(clamp((t - b["l"] + 0.9) / 1.0))
        x = lerp(-420, 430, go)
        tank(ctx, x, 1118 + 3 * math.sin(t * 14), 0.8, "t90", t, roll=x / 14)
        for k in range(34):                                   # light snow in Ladakh
            y = 640 + (rnd(k, 2) * 620 + t * (90 + 70 * rnd(k, 3))) % 620
            circle(ctx, (rnd(k, 5) * 1200 + t * 40) % 1200 - 60, y, 3 + 3 * rnd(k, 6), WHITE, 0.8)
        ctx.restore()
        ctx.rectangle(-150, 633, W + 300, 14)
        rgba(ctx, DARK)
        ctx.fill()
        if t > d - 0.4:                                       # loop back into the first frame
            ctx.push_group()
            Trial().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.4)) / 0.4))


SCENE_CLASSES = {"trial": Trial, "kharid": Kharid, "gola": Gola, "vazan": Vazan, "pul": Pul, "jagah": Jagah}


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
        "Arjun vs T-90: Trial Jeeta, Phir Bhi Army Ne Kam Kyun Kharida? #shorts",
        "Arjun Mk1A vs T-90 Bhishma: 68 Ton Ka Sach #shorts",
        "Arjun Tank Punjab Kyun Nahi Ja Sakta? 50 Ton Ka Pul #shorts",
    ],
    "title": "Arjun vs T-90: Trial Jeeta, Phir Bhi Army Ne Kam Kyun Kharida? #shorts",
    "thumb_text": "68 TON VS 50 TON",
    "queries": ["arjun vs t-90", "arjun mk1a vs t-90 bhishma", "arjun tank weight", "arjun tank indian army"],
    "description": (
        "Arjun vs T-90 Bhishma: 2010 ke Rajasthan trial mein reports ke mutabik Arjun Mk1 T-90 se aage nikla, phir bhi "
        "Army ne T-90 kahin zyada liye. Ek badi wajah vazan hai: naya Arjun Mk1A karib 68 ton ka hai, T-90 karib 46 ton "
        "ka, aur Army ke mutabik Punjab ke zyadatar pul karib 50 ton ke hisaab se bane hain.\n\n"
        "Poori tasveer: trial ke nateeje officially publish nahi hue, aur 2014 ki CAG report ne kaha tha ki T-90 ke liye "
        "kuch paimane dheele kiye gaye the. Vazan ke alawa engine aur purzon ki dikkat bhi rahi.\n\n"
        "Jung mein aap kaunsa tank chunoge: Arjun ya T-90? Comment mein likho.\n\n"
        "Sources: Arjun (tank) Wikipedia, ThePrint, Business Insider India, Adda247.\n\n"
        "#Shorts #ArjunTank #T90Bhishma #IndianArmy #RealityShift"
    ),
    "tags": [
        "arjun vs t-90", "arjun mk1a", "t-90 bhishma", "arjun tank", "arjun tank weight", "indian army tanks",
        "drdo tank", "main battle tank india", "reality shift",
    ],
    "hashtags": ["#Shorts", "#ArjunTank", "#T90Bhishma"],
    "pinned_comment": "Faisla aapka: ARJUN (bhaari kavach, desi tank) ya T-90 (halka, har morche tak pahunche)? "
                      "Ek naam likho aur wajah batao 👇",
}


def thumbnail(ctx):
    rgba(ctx, hexc("#4C86B8"))
    ctx.paint()
    ctx.save()
    ctx.translate(0, 290)
    Pul().draw(ctx, 4.0, 5.0)
    ctx.restore()
    text(ctx, "68 T", 190, 990, 120, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "46 T", 910, 1040, 90, GREEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=13)
    text(ctx, "TRIAL JEETA", 540, 230, 150, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "PHIR BHI KAM?", 540, 400, 140, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "ARJUN VS T-90", 540, 545, 80, CYAN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
    text(ctx, "REALITY SHIFT", 540, 1800, 42, WHITE, a=0.8)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.arjun_vs_t90")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
