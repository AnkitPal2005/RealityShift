"""Reality Shift Short - "Tees minute, ek kaagaz: Dhaka, 16 December 1971" (~22 s, 6 scenes / 12 shots). Vijay Diwas.

Angle: not the battle, but the half hour inside Niazi's headquarters. Jacob had about 3,000 men outside a city holding
26,400, and one typed sheet of paper. Story-first script, full-frame painted art (core/figures.py).

Facts (see SOURCES), all from Lt Gen JFR Jacob's own account: 26,400 troops in Dhaka against about 3,000 Indian troops
some 30 miles out; he gave Niazi 30 minutes; asked three times and got no reply; held the paper high and said "I take
it as accepted"; at the race course Niazi handed his revolver to Aurora with tears on his cheeks. The 93,000 includes
civilians, so the line says "93,000 ne surrender kiya", never "93,000 soldiers".

Usage:
  python make.py surrender_1971 --check | --preview | --kiki-export
  python make.py surrender_1971
"""

import importlib
import json
import math
import sys

import cairo

from core import delivery
from core import engine
from core import figures as fg
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, crowd, flag, flash, form, mix, person, soft, sparks, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "16 DECEMBER 1971 DHAKA SURRENDER JACOB NIAZI 30 MINUTES"
OUTPUTS = {"edge": "surrender_1971_short.mp4", "files": "surrender_1971_short.mp4"}
LEGO = {"header": "clean", "caption": "plain", "transition": "fade", "palette": "amber", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.30
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 76
MUSIC_STYLE = "veer"
MUSIC_VOLUME = 0.20
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 26.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "Lt Gen JFR Jacob's account (The Business Standard): 26,400 vs about 3,000, 30 minutes, asked thrice, 'I take it as "
    "accepted', revolver and tears - https://www.tbsnews.net/bangladesh/victory-day/"
    "how-lt-general-jfr-jacob-secured-pakistans-surrender-1971-172402",
    "Pakistani Instrument of Surrender (Wikipedia): 16 December 1971, Ramna Race Course, 93,000 incl. civilians - "
    "https://en.wikipedia.org/wiki/Pakistani_Instrument_of_Surrender",
    "J. F. R. Jacob (Wikipedia): three thousand Indian soldiers near Dhaka - https://en.wikipedia.org/wiki/J._F._R._Jacob",
]

SPEC = [
    {
        "key": "ginti", "accent": SAFFRON, "text": "",
        "visual": "Dhaka at dusk: a sea of Pakistani helmets; then three Indian jawans standing alone before the city",
        "vo": [("hook", [("ढाका में पाकिस्तान के", "DHAKA MEIN PAKISTAN KE"), ("छब्बीस हजार सैनिक थे,", "CHHABBEES HAZAAR SAINIK THE,"),
                         ("और हमारे", "AUR HAMARE"), ("सिर्फ तीन हजार।", "SIRF TEEN HAZAAR.")])],
    },
    {
        "key": "jacob", "accent": GOLD, "text": "",
        "visual": "General Jacob walks in between two rows of armed guards; close-up: he gives the deadline",
        "vo": [("tell", [("फिर भी जनरल जैकब", "PHIR BHI GENERAL JACOB"), ("अंदर गए,", "ANDAR GAYE,"),
                         ("और नियाजी को", "AUR NIAZI KO"), ("तीस मिनट दिए।", "TEES MINUTE DIYE.")])],
    },
    {
        "key": "chup", "accent": RED, "text": "",
        "visual": "The clock hand runs out; close-up: Niazi sweats and says nothing",
        "vo": [("low", [("फिर तीन बार पूछा,", "PHIR TEEN BAAR POOCHHA,"),
                        ("पर नियाजी चुप रहे।", "PAR NIAZI CHUP RAHE.")])],
    },
    {
        "key": "kaagaz", "accent": GOLD, "text": "",
        "visual": "Jacob lifts the typed sheet high; Niazi lowers his eyes",
        "vo": [("punch", [("कागज उठाकर जैकब बोले,", "KAAGAZ UTHAKAR JACOB BOLE,"), ("मैं इसे", "MAIN ISE"),
                          ("हां मानता हूं।", "HAAN MAANTA HOON.")])],
    },
    {
        "key": "aansoo", "accent": SKY, "text": "",
        "visual": "The table on the race course: Niazi signs and hands over his revolver; close-up: tears",
        "vo": [("low", [("शाम को नियाजी ने", "SHAAM KO NIAZI NE"), ("पिस्तौल सौंपी,", "PISTOL SAUNPI,"),
                        ("तो आंखों में", "TO AANKHON MEIN"), ("आंसू थे।", "AANSOO THE.")])],
    },
    {
        "key": "jeet", "accent": GREEN, "text": "",
        "visual": "Rows of laid-down rifles, then sunrise: both flags, jawans salute, the crowd cheers; loop",
        "vo": [("punch", [("उस दिन तिरानवे हजार ने", "US DIN TIRAANVE HAZAAR NE"), ("सरेंडर किया,", "SURRENDER KIYA,"),
                          ("और एक नया देश जन्मा।", "AUR EK NAYA DESH JANMA.")])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "PAKISTAN": RED, "CHHABBEES": RED, "TEEN": SAFFRON, "SIRF": SAFFRON, "JACOB": GOLD, "TEES": GOLD, "MINUTE": GOLD, "CHUP": RED,
    "NIAZI": RED, "KAAGAZ": GOLD, "HAAN": GREEN, "PISTOL": SKY, "AANSOO": SKY, "TIRAANVE": SAFFRON, "SURRENDER": SAFFRON,
    "NAYA": GREEN, "DESH": GREEN, "HAMARE": SAFFRON,
}


# ============================================================ places

def ground(c, y0, lit, mid, dark, seed=1):
    g = cairo.LinearGradient(0, y0, 0, H + 60)
    for at, col in ((0, lit), (.3, mid), (1, dark)):
        g.add_color_stop_rgb(at, *hexc(col))
    c.set_source(g)
    c.rectangle(-200, y0, W + 400, H)
    c.fill()
    for k in range(70):
        u = rnd(k, seed + 3)
        soft(c, rnd(k, seed + 4) * W, y0 + 20 + (H - y0) * u, 60 + 200 * u, 8 + 24 * u, hexc(lit if k % 2 else dark), .28)
    for k in range(170):                                       # grass, bigger towards the viewer
        u = rnd(k, seed + 11)
        x, y, h = rnd(k, seed + 12) * (W + 120) - 60, y0 + 14 + (H - y0) * u, 8 + 34 * u
        for j in range(5):
            line(c, [(x + 4 * j, y), (x + 4 * j + (j - 2) * h * .2, y - h * (.6 + .4 * rnd(j, k)))], mix(hexc(dark), hexc(lit), .25 + .4 * rnd(k, j)), 1.6 + u, .85)


def dhaka(c, y, col, lit, seed=2):
    """City skyline: domes, minarets, flat roofs and palms, some windows lit."""
    x = -80
    k = 0
    while x < W + 80:
        w, h = 60 + 90 * rnd(k, seed), 70 + 150 * rnd(k, seed + 1)
        rgba(c, col)
        c.rectangle(x, y - h, w + 2, h + 10)
        c.fill()
        if k % 4 == 1:                                         # dome and two minarets
            c.new_sub_path()
            c.arc(x + w / 2, y - h, w * .36, math.pi, 0)
            c.fill()
            line(c, [(x + w / 2, y - h - w * .3), (x + w / 2, y - h - w * .62)], col, 4)
            for d in (.04, .96):
                line(c, [(x + w * d, y - h), (x + w * d, y - h - 80)], col, 9)
                circle(c, x + w * d, y - h - 82, 8, col)
        for r_ in range(int(h / 34)):
            for q in range(int(w / 26)):
                if rnd(k * 31 + r_, q) > .62:
                    c.rectangle(x + 9 + 26 * q, y - h + 14 + 32 * r_, 10, 14)
                    rgba(c, hexc(lit), .8)
                    c.fill()
        if k % 3 == 0:
            px, ph = x + w + 12, h * .8 + 50
            line(c, [(px, y), (px + 8, y - ph)], col, 8)
            for j in range(7):
                an = -math.pi * j / 6
                c.move_to(px + 8, y - ph)
                c.curve_to(px + 8 + 30 * math.cos(an), y - ph - 26 + 20 * math.sin(an), px + 8 + 52 * math.cos(an), y - ph + 16 * math.sin(an),
                           px + 8 + 60 * math.cos(an), y - ph + 24 + 12 * math.sin(an))
                stroke(c, col, 6)
        x += w
        k += 1


def field(ctx, t, mood="dusk"):
    """Open ground outside Dhaka. mood: dusk | gold (evening ceremony) | dawn (victory)."""
    sky = {"dusk": ((0, "#171A3A"), (.2, "#4A2A58"), (.38, "#B04A48"), (.50, "#F09A50"), (.56, "#FFD08A"), (1, "#FFD08A")),
           "gold": ((0, "#3A5A8A"), (.2, "#8A8AA0"), (.38, "#E8A468"), (.52, "#FFE0A0"), (1, "#FFE0A0")),
           "dawn": ((0, "#2E6AB0"), (.22, "#7AB4DC"), (.42, "#FFDCA0"), (.52, "#FFF2CC"), (1, "#FFF2CC"))}[mood]
    far, near, win = {"dusk": ("#6A3048", "#2E1830", "#FFC860"), "gold": ("#B07A58", "#6A4638", "#FFE8A8"), "dawn": ("#A8A4B0", "#5E6A78", "#FFF4D0")}[mood]
    gr = {"dusk": ("#8A5638", "#3E2A24", "#0E0A10"), "gold": ("#B8A050", "#5E6A2E", "#182010"), "dawn": ("#A8B858", "#4E7A34", "#14260E")}[mood]
    cl = {"dusk": ("#FFB07A", "#6A3450"), "gold": ("#FFF0C8", "#B07A60"), "dawn": ("#FFFFFF", "#B8C4DC")}[mood]

    def base(c):
        vgrad(c, sky)
        sx, sy = (800, 860) if mood == "dusk" else (270, 830)
        glow(c, sx, sy, 560, hexc("#FFE6A0"), .8)
        circle(c, sx, sy, 92, hexc("#FFF6D8"))
        for k, (x, y, s) in enumerate(((190, 330, 1.2), (860, 250, 1.35), (520, 470, .9), (960, 560, .9), (90, 610, .8))):
            fg.cloud(c, x, y, s, hexc(cl[0]), hexc(cl[1]), k)
        dhaka(c, 1010, mix(hexc(far), hexc(sky[4][1]), .25), win, 7)
        soft(c, 540, 1000, 800, 60, hexc(cl[0]), .5)
        dhaka(c, 1050, hexc(near), win, 2)
        ground(c, 1040, *gr)
    fg.stamp(ctx, fg.cached(("field", mood), base))


def room(ctx, t, dim=0.0):
    """Niazi's headquarters: wood panels, a wall map, a window with evening light, a ceiling lamp, a tiled floor."""
    def base(c):
        vgrad(c, ((0, "#2A1E18"), (.3, "#6A4C34"), (.6, "#4A3222"), (1, "#1A100A")))
        for k in range(-1, 9):                                 # wood panels
            x = k * 140 - 30
            form(c, [(x, 720), (x + 124, 720), (x + 124, 1066), (x, 1066)], hexc("#8A5C36"), hexc("#3E2414"), (x, 720), (x + 124, 1066), k=.01, w=3)
            form(c, [(x + 18, 742), (x + 106, 742), (x + 106, 1046), (x + 18, 1046)], hexc("#7A4E2C"), hexc("#4A2C18"), (x, 742), (x + 106, 1046), k=.01, w=2)
        c.rectangle(-200, 704, W + 400, 18)
        rgba(c, hexc("#A87444"))
        c.fill()
        # window
        for x0 in (700,):
            soft(c, x0 + 130, 470, 330, 330, hexc("#FFC070"), .55)
            c.rectangle(x0, 250, 270, 400)
            g = cairo.LinearGradient(0, 250, 0, 650)
            for at, col in ((0, "#6A7AA8"), (.5, "#FFB468"), (1, "#FFE0A0")):
                g.add_color_stop_rgb(at, *hexc(col))
            c.set_source(g)
            c.fill()
            for j in range(5):
                c.rectangle(x0 + 20 + 52 * j, 650 - (40 + 60 * rnd(j, 4)), 50, 40 + 60 * rnd(j, 4))
                rgba(c, hexc("#7A4A44"), .8)
                c.fill()
            for d in (0, 90, 180, 270):
                line(c, [(x0 + d, 246), (x0 + d, 654)], hexc("#3E2414"), 12)
            for d in (250, 450, 650):
                line(c, [(x0 - 6, d), (x0 + 276, d)], hexc("#3E2414"), 12)
            for d in (-1, 1):                                  # curtains
                x = x0 + 135 + d * 175
                form(c, [(x - 44, 220), (x + 44, 220), (x + 40, 680), (x - 40, 680)], hexc("#A83A34"), hexc("#4A1414"), (x - 44, 0), (x + 44, 0), k=.03, w=2,
                     inside=lambda x=x: [line(c, [(x - 34 + 18 * j, 220), (x - 32 + 17 * j, 680)], hexc("#3A0E10"), 4, .6) for j in range(5)])
        # wall map of the delta
        rrect(c, 90, 260, 440, 370, 6)
        rgba(c, hexc("#3A2414"))
        c.fill()
        c.rectangle(106, 276, 408, 338)
        rgba(c, hexc("#D8C898"))
        c.fill()
        fg.smooth(c, [(180, 310), (260, 296), (350, 330), (430, 350), (470, 420), (440, 470), (460, 560), (400, 590), (320, 560), (240, 590), (170, 540), (190, 450), (150, 380)], k=.14)
        rgba(c, hexc("#A8B478"))
        c.fill_preserve()
        stroke(c, hexc("#6A5A30"), 3)
        for pts in (((230, 300), (270, 380), (310, 440), (330, 570)), ((420, 350), (370, 410), (310, 440)), ((190, 420), (260, 430), (310, 440))):
            fg.smooth(c, pts, closed=False)
            stroke(c, hexc("#5A8AB0"), 5)
        for x1, y1 in ((150, 330), (500, 330), (500, 560), (160, 590), (240, 290)):
            a = math.atan2(440 - y1, 315 - x1)
            xe, ye = lerp(x1, 315, .62), lerp(y1, 440, .62)
            line(c, [(x1, y1), (xe, ye)], hexc("#C8281E"), 7)
            c.move_to(xe + 20 * math.cos(a), ye + 20 * math.sin(a))
            c.line_to(xe + 12 * math.cos(a + 2), ye + 12 * math.sin(a + 2))
            c.line_to(xe + 12 * math.cos(a - 2), ye + 12 * math.sin(a - 2))
            rgba(c, hexc("#C8281E"))
            c.fill()
        circle(c, 315, 440, 10, hexc("#1A1410"))
        # floor
        g = cairo.LinearGradient(0, 1066, 0, H)
        g.add_color_stop_rgb(0, *hexc("#9A6A44"))
        g.add_color_stop_rgb(1, *hexc("#1E120C"))
        c.rectangle(-200, 1066, W + 400, H)
        c.set_source(g)
        c.fill()
        for k in range(-12, 13):
            line(c, [(540 + k * 70, 1066), (540 + k * 260, H + 80)], hexc("#2A180E"), 4, .6)
        for k in range(9):
            y = 1066 + 12 * k + 12 * k * k
            line(c, [(-200, y), (W + 200, y)], hexc("#2A180E"), 2 + k * .5, .6)
        soft(c, 800, 1190, 420, 90, hexc("#FFC070"), .5)
    fg.stamp(ctx, fg.cached("room71", base))
    sw = 8 * math.sin(t * 1.1)
    line(ctx, [(560, -100), (560 + sw, 190)], hexc("#1A100A"), 6)
    glow(ctx, 560 + sw, 232, 430, hexc("#FFD890"), .5 + .04 * math.sin(t * 9))
    form(ctx, [(530 + sw, 186), (590 + sw, 186), (640 + sw, 236), (480 + sw, 236)], hexc("#4A6A4A"), hexc("#16281A"), (480 + sw, 190), (640 + sw, 236), k=.05, w=2)
    circle(ctx, 560 + sw, 238, 22, hexc("#FFF4D0"))
    for k in range(18):                                        # dust in the light
        q = (t * .05 + rnd(k, 3)) % 1
        circle(ctx, 620 + 380 * rnd(k, 1) + 20 * math.sin(t + k), lerp(1050, 320, q), 2 + 2 * rnd(k, 2), hexc("#FFE8B0"), .5 * math.sin(math.pi * q))
    if dim:
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("#0E0604"), dim)
        ctx.fill()


def clock(ctx, x, y, r, u):
    """Brass wall clock; u 0..1 runs the minute hand through half an hour."""
    soft(ctx, x + 14, y + 20, r * 1.4, r * 1.4, (0, 0, 0), .6)
    for rr, c in ((1.16, "#4A2A0C"), (1.12, "#E8B84A"), (1.04, "#8A5A14"), (1.0, "#FFF8E4")):
        circle(ctx, x, y, r * rr, hexc(c))
    soft(ctx, x - r * .3, y - r * .4, r * .7, r * .5, (1, 1, 1), .7)
    a1 = -math.pi / 2 + math.pi * u
    ctx.move_to(x, y)
    ctx.arc(x, y, r * .78, -math.pi / 2, a1)
    ctx.close_path()
    rgba(ctx, hexc("#D8382E"), .28)
    ctx.fill()
    for k in range(60):
        an = k * math.tau / 60
        r0 = .80 if k % 5 == 0 else .88
        line(ctx, [(x + r * r0 * math.cos(an), y + r * r0 * math.sin(an)), (x + r * .93 * math.cos(an), y + r * .93 * math.sin(an))], hexc("#2A1A10"), r * (.035 if k % 5 == 0 else .012))
    ah = -math.pi / 2 + math.tau * (3 + u / 2) / 12
    line(ctx, [(x - r * .1 * math.cos(ah), y - r * .1 * math.sin(ah)), (x + r * .5 * math.cos(ah), y + r * .5 * math.sin(ah))], hexc("#1A100A"), r * .07)
    line(ctx, [(x - r * .14 * math.cos(a1), y - r * .14 * math.sin(a1)), (x + r * .76 * math.cos(a1), y + r * .76 * math.sin(a1))], hexc("#1A100A"), r * .045)
    circle(ctx, x, y, r * .07, hexc("#C8281E"))


def close_up(ctx, t, who, mood, s, cy=660, bg=None, x=540, tint="#1A0A04", shade_a=.42, **kw):
    """Face shot: blurred place behind, the whole frame filled by the head and shoulders."""
    ctx.save()
    camera(ctx, 1.55, 540, 700)
    bg(ctx, t)
    ctx.restore()
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc(tint), shade_a)
    ctx.fill()
    glow(ctx, x - 180, cy - 80, 640, hexc("#FFC880"), .34)
    person(ctx, x, cy + 800 * s, s, t, who, full=False, mood=mood, **kw)


def table(ctx, y, w=760, cloth="#F2EAD8"):
    """The bare wooden table of the ceremony with a cloth, seen from the front."""
    x0, x1 = 540 - w / 2, 540 + w / 2
    soft(ctx, 540, y + 330, w * .62, 60, (0, 0, 0), .55)
    for x in (x0 + 46, x1 - 46):
        tube(ctx, [(x, y + 40), (x, y + 330)], [19, 14], (hexc("#C08850"), hexc("#7A4A26"), hexc("#2E1A0C")))
    form(ctx, [(x0 - 12, y + 10), (x1 + 12, y + 10), (x1 + 4, y + 170), (x0 - 4, y + 170)], hexc(cloth), mix(hexc(cloth), hexc("#5A4A3A"), .6), (0, y), (0, y + 190), k=.01, w=2,
         inside=lambda: [soft(ctx, x0 + 40 + 78 * k, y + 110, 15, 90, hexc("#7A6A54"), .4) for k in range(10)])
    form(ctx, [(x0 + 30, y - 46), (x1 - 30, y - 46), (x1 + 14, y + 16), (x0 - 14, y + 16)], hexc("#FFFDF4"), hexc(cloth), (0, y - 46), (0, y + 16), k=.01, w=2)


def pistol(ctx, x, y, ang, s=1.0):
    """Service revolver, muzzle along -x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    l, d = hexc("#8A929C"), hexc("#14161A")
    form(ctx, [(20, -4), (44, -6), (62, 50), (40, 60), (26, 30)], hexc("#A86A34"), hexc("#4A2810"), (20, 0), (62, 50), k=.12, w=2)
    form(ctx, [(-96, -22), (-18, -22), (-18, -6), (-96, -8)], l, d, (0, -22), (0, -4), k=.02, w=2)
    form(ctx, [(-24, -26), (34, -24), (46, -6), (24, 10), (-20, 8)], l, d, (0, -26), (0, 12), k=.06, w=2)
    form(ctx, [(-16, -24), (16, -24), (16, 6), (-16, 6)], mix(l, (1, 1, 1), .25), d, (0, -24), (0, 8), k=.08, w=2)
    for k in (-6, 2, 10):
        line(ctx, [(k, -18), (k, 0)], d, 3, .8)
    ctx.new_sub_path()
    ctx.arc(12, 18, 13, 0, math.pi)
    stroke(ctx, d, 4)
    ctx.restore()


# ============================================================ scenes: two shots each

class Ginti(Cued):
    def beats(self, d):
        return {"h": max(1.2, self.cue("HAMARE", d * .55) - .05)}

    def events(self, d):
        return [(0.05, "thud"), (self.beats(d)["h"], "boom")]

    def draw(self, ctx, t, d):
        h = self.beats(d)["h"]
        if t < h:                                              # the sea of helmets
            ctx.save()
            camera(ctx, lerp(1.14, 1.0, ease_in_out(clamp(t / h))), 540, 1000)
            field(ctx, t, "dusk")
            for k in range(7):
                y = 1090 + 50 * k + 13 * k * k
                col = mix(hexc("#7A4844"), hexc("#140C12"), k / 6)
                crowd(ctx, y, 34 - 4 * k, 66 + 30 * k, col, t, seed=k * 3, helmets=True, rim=mix(hexc("#FFB060"), col, .25 + k * .08))
                fg.dust(ctx, t + k, y + 10, hexc("#E8905A"), .12, 6, 240)
            for x, w, s in ((250, "guard", .78), (830, "guard", .78), (540, "niazi", .94)):
                y = 1500 if w == "guard" else 1640
                contact(ctx, x, y, 130)
                person(ctx, x, y, s, t + x, w, "guard" if w == "guard" else "behind", "firm")
            ctx.restore()
            sparks(ctx, t, 20, hexc("#FFC070"))
        else:
            u = clamp((t - h) / max(.6, d - h))
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 540, 800)
            field(ctx, t, "dusk")
            flag(ctx, 800, 1290, t, "india", 1.75, 400)
            for x, y, s, w in ((250, 1480, .86, "jawan2"), (800, 1480, .86, "jawan"), (520, 1600, 1.06, "jawan")):
                contact(ctx, x, y, 140 * s)
                person(ctx, x, y, s, t + x, w, "guard", "firm", lit="#FFB860", lit_a=.3)
            ctx.restore()
            sparks(ctx, t, 24, hexc("#FFC070"), seed=4)
            flash(ctx, t, h, (1, .9, .7), .5, .2)


class Jacob(Cued):
    def beats(self, d):
        return {"b": max(1.0, self.cue("NIAZI", d * .5) - .05)}

    def events(self, d):
        return [(0.15, "soft_thud"), (0.55, "soft_thud"), (0.95, "soft_thud"), (self.beats(d)["b"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        if t < b:
            u = clamp(t / b)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 900)
            room(ctx, t)
            for k, (x, y, s) in enumerate(((230, 1180, .50), (850, 1180, .50), (110, 1400, .80), (970, 1400, .80))):
                contact(ctx, x, y, 90)
                person(ctx, x, y, s, t + k, "guard", "guard", "firm", flip=x > 540, look=(.8, .2))
            y, s = lerp(1260, 1500, ease_in_out(u)), lerp(.66, .96, ease_in_out(u))
            soft(ctx, 540, y - 400 * s, 260, 480 * s, hexc("#FFE0A0"), .35)
            contact(ctx, 540, y, 130 * s)
            person(ctx, 540, y, s, t, "jacob", "stand", "firm", walk=True)
            ctx.restore()
        else:
            u = clamp((t - b) / max(.6, d - b))
            close_up(ctx, t, "jacob", "speak", lerp(3.9, 4.4, ease_in_out(u)), 720, room, talk=u < .8, lit="#FFC870", lit_a=.28)


class Chup(Cued):
    def beats(self, d):
        return {"n": max(1.4, self.cue("NIAZI", d * .62) - .05)}

    def events(self, d):
        n = self.beats(d)["n"]
        return [(k * .4, "tick" if k % 2 == 0 else "tock") for k in range(1, int(n / .4))] + [(n, "thud")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["n"]
        if t < n:                                              # the clock runs out over the silent table
            u = clamp(t / n)
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 540, 560)
            room(ctx, t, .25)
            clock(ctx, 540, 520, 236, .25 + .75 * ease_in_out(clamp(u * 1.5)))
            for x, w, m, fl in ((190, "jacob", "speak", False), (890, "niazi", "strain", False)):
                person(ctx, x, 1660, 1.02, t, w, "behind" if w == "jacob" else "stand", m, look=((.9 if x < 540 else -.5), .1), talk=w == "jacob" and (t * 1.3) % 1 < .5,
                       sweat=1 if w == "niazi" else 0)
            table(ctx, 1500, 620, "#7A4A2A")
            fg.paper(ctx, 540, 1478, .05, .62)
            ctx.restore()
        else:
            u = clamp((t - n) / max(.6, d - n))
            close_up(ctx, t, "niazi", "strain", lerp(4.1, 4.8, ease_in_out(u)), 720, room, shade_a=.6, sweat=1, look=(.5 * math.sin(t * 2.2), .45))


class Kaagaz(Cued):
    def beats(self, d):
        return {"k": self.cue("UTHAKAR", d * .15), "m": max(1.5, self.cue("HAAN", d * .66) - .05)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "whoosh"), (b["m"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["m"]:
            u = clamp(t / b["m"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 560, 560)
            room(ctx, t, .12)
            q = ease_out_back(clamp((t - b["k"] + .35) / .4))
            person(ctx, 900, 1500, .84, t, "niazi", "stand", "strain", look=(-.9, -.4), sweat=1)
            glow(ctx, 600, 470, 330 * max(.1, q), hexc("#FFE8B0"), .6 * clamp(q))
            person(ctx, 420, 1720, 1.28, t, "jacob", "show" if q > .35 else "stand", "firm" if t < b["k"] + .4 else "speak", talk=t > b["k"] + .5, lit="#FFE0A0", lit_a=.3)
            ctx.restore()
        else:
            u = clamp((t - b["m"]) / max(.6, d - b["m"]))
            ctx.save()
            close_up(ctx, t, "niazi", "sad", lerp(3.5, 3.9, ease_in_out(u)), 660, room, shade_a=.5, sweat=.7, look=(0, 1.0))
            fg.paper(ctx, 190, lerp(1500, 1240, ease_out_cubic(clamp(u * 2))), -.10, 2.5)
            ctx.restore()
            flash(ctx, t, b["m"], (1, .95, .8), .5, .22)


def ceremony(ctx, t, sign=0.0, give=0.0):
    """The race course: Aurora and Niazi at the table, officers behind, the crowd all around."""
    field(ctx, t, "gold")
    for k in range(3):
        crowd(ctx, 1090 + 26 * k, 36 - 7 * k, 74 + 22 * k, mix(hexc("#A87850"), hexc("#4A3426"), k / 2), t, seed=20 + k, rim=hexc("#FFE0A0"))
    for x, w, p in ((110, "jawan2", "attention"), (970, "jawan", "attention"), (540, "jacob", "behind")):
        contact(ctx, x, 1350, 100)
        person(ctx, x, 1350, .74, t + x, w, p, "calm")
    hx = lerp(0, 1, ease_in_out(give))
    person(ctx, 310, 1560, .98, t, "aurora", "stand", "calm", look=(.7, .3), skip=1)
    person(ctx, 775, 1560, .98, t, "niazi", "stand", "sad", look=(-.5, .8), epaulettes=give < .05, skip=-1)
    table(ctx, 1330, 880)
    fg.paper(ctx, 560, 1316, .04, .60, sign)
    p = fg.WHO["niazi"]
    if give <= 0:                                              # the signing hand
        wx, wy = 608 + 10 * math.sin(t * 13) * (sign < 1), 1352 + 3 * math.sin(t * 17)
        line(ctx, [(wx - 8, wy - 2), (wx + 22, wy - 56)], hexc("#14161A"), 8)
        line(ctx, [(wx - 12, wy + 6), (wx - 6, wy - 6)], fg.GOLD, 5)
        fg.sleeve(ctx, p, (694, 905), (668, 1120), (632, 1318), "fist", -1, 1.1)
        fg.sleeve(ctx, fg.WHO["aurora"], (394, 905), (428, 1030), (404, 1150), "relaxed", -1, 1.1)
    else:                                                      # the revolver goes across the table
        wx, wy = lerp(700, 560, hx), lerp(1250, 1150, hx)
        fg.sleeve(ctx, p, (694, 905), (722, 1120), (wx + 60, wy + 24), "fist", 1, 1.15)
        pistol(ctx, wx, wy, .10, 1.25)
        a = fg.WHO["aurora"]
        fg.sleeve(ctx, a, (394, 905), (392, 1120), (lerp(404, 462, hx), lerp(1150, 1178, hx)), "open", -1, 1.15)


class Aansoo(Cued):
    def beats(self, d):
        return {"p": self.cue("PISTOL", d * .35) - .1, "a": max(1.5, self.cue("AANKHON", d * .6) - .05)}

    def events(self, d):
        b = self.beats(d)
        return [(b["p"], "soft_thud"), (b["a"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["a"]:
            ctx.save()
            camera(ctx, lerp(1.02, 1.16, ease_in_out(clamp(t / b["a"]))), 560, 1060)
            ceremony(ctx, t, sign=clamp(t / max(.4, b["p"])), give=0 if t < b["p"] else clamp((t - b["p"]) / .7) + .01)
            ctx.restore()
            sparks(ctx, t, 16, hexc("#FFF0C0"), a=.7)
        else:
            u = clamp((t - b["a"]) / max(.7, d - b["a"]))
            close_up(ctx, t, "niazi", "sad", lerp(4.2, 5.0, ease_in_out(u)), 720, lambda c, q: field(c, q, "gold"), tint="#2A1A20", shade_a=.40,
                     tear=clamp(u * 1.5), look=(0, .5), epaulettes=False, lit="#FFD090", lit_a=.25)


def victory(ctx, t, lift=1.0):
    field(ctx, t, "dawn")
    for k in range(18):                                        # sun rays
        an = -math.pi + k * math.pi / 17 + .02 * math.sin(t)
        ctx.move_to(270, 830)
        ctx.line_to(270 + 1500 * math.cos(an - .03), 830 + 1500 * math.sin(an - .03))
        ctx.line_to(270 + 1500 * math.cos(an + .03), 830 + 1500 * math.sin(an + .03))
        ctx.close_path()
        rgba(ctx, (1, .96, .76), .16)
        ctx.fill()
    for k in range(4):
        crowd(ctx, 1080 + 34 * k, 34 - 6 * k, 80 + 26 * k, mix(hexc("#8A8A78"), hexc("#2A3A2A"), k / 3), t, seed=40 + k, arms=.85, rim=hexc("#FFF4C0"))
    flag(ctx, 590, 1340, t, "bangla", 2.0, 260 + 160 * lift)
    flag(ctx, 160, 1340, t + 1, "india", 1.8, 440)
    for x, y, s, w in ((250, 1520, .92, "jawan2"), (830, 1520, .92, "jawan"), (540, 1640, 1.08, "jawan")):
        contact(ctx, x, y, 140 * s)
        person(ctx, x, y, s, t + x, w, "salute", "smile" if w == "jawan2" else "calm", lit="#FFE8A0", lit_a=.3)


class Jeet(Cued):
    def beats(self, d):
        return {"n": max(1.4, self.cue("NAYA", d * .6) - .25)}

    def events(self, d):
        n = self.beats(d)["n"]
        return [(.15, "thud"), (.55, "soft_thud"), (n, "boom"), (n + .1, "shimmer")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["n"]
        if t < n:                                              # weapons on the ground, the lines go on to the horizon
            u = clamp(t / n)
            ctx.save()
            camera(ctx, lerp(1.12, 1.0, ease_in_out(u)), 540, 1100)
            field(ctx, t, "gold")
            for k in range(5):
                crowd(ctx, 1080 + 30 * k + 8 * k * k, 36 - 5 * k, 64 + 26 * k, mix(hexc("#B08A60"), hexc("#3A2A20"), k / 4), t, seed=60 + k, rim=hexc("#FFE0A0"))
            for r_ in range(5):
                y, s = 1370 + 70 * r_ + 14 * r_ * r_, .46 + .18 * r_
                m = 7 - r_
                for j in range(m):
                    q = clamp((t - .05 * (r_ + j * .4)) / .22)
                    if q > 0:
                        x = 540 + (j - (m - 1) / 2) * 250 * s * 1.25
                        soft(ctx, x, y + 16 * s, 190 * s, 22 * s, (0, 0, 0), .5 * q)
                        fg.rifle(ctx, x, y - 130 * (1 - q) ** 2, -.12 + .05 * math.sin(j + r_), s)
            ctx.restore()
            sparks(ctx, t, 16, hexc("#FFF0C0"), a=.6)
        else:
            u = clamp((t - n) / max(.7, d - n))
            ctx.save()
            camera(ctx, lerp(1.10, 1.0, ease_in_out(u)), 540, 900)
            victory(ctx, t, ease_out_cubic(clamp((t - n) / .9)))
            ctx.restore()
            for k in range(46):                                # petals
                q = (t * (.16 + .1 * rnd(k, 4)) + rnd(k, 1)) % 1
                soft(ctx, rnd(k, 2) * W + 40 * math.sin(t * 2 + k), lerp(-40, 1700, q), 11, 7, hexc(("#FF9A3A", "#FFD24A", "#FFFFFF", "#3FBF6A")[k % 4]), .95, t * 2 + k)
            flash(ctx, t, n, (1, 1, .9), .7, .3)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Ginti().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"ginti": Ginti, "jacob": Jacob, "chup": Chup, "kaagaz": Kaagaz, "aansoo": Aansoo, "jeet": Jeet}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "30 Minute, Ek Kaagaz... Aur 93,000 Ka Surrender #shorts",
        "Sirf 3,000 Sainik The... Phir Bhi Niazi Ne Surrender Kyun Kiya? #shorts",
        "16 December 1971: General Jacob Ke Wo 30 Minute #shorts",
    ],
    "title": "Sirf 3,000 Sainik The... Phir Bhi Niazi Ne Surrender Kyun Kiya? #shorts",
    "thumb_text": "30 MINUTE",
    "queries": ["16 december 1971", "vijay diwas", "general jacob niazi", "1971 war surrender"],
    "description": (
        "16 December 1971, Dhaka. General JFR Jacob ke apne bayan ke mutabik Dhaka mein Pakistan ke 26,400 sainik the aur "
        "Bharat ke karib 3,000. Phir bhi woh Niazi ke headquarter gaye, 30 minute diye, teen baar poochha, aur jawab na "
        "milne par kaagaz uthakar kaha: \"I take it as accepted.\" Usi shaam Ramna Race Course mein Niazi ne Lt Gen Aurora ke "
        "saamne surrender par dastakhat kiye aur apni pistol saunp di.\n\n"
        "Note: 93,000 mein sainik ke saath civilian bhi the. Ye kahani General Jacob ke apne bayan par aadharit hai.\n\n"
        "Asli jeet kiski: maidan ke jawano ki, ya Jacob ke dimaag ki? Comment mein likho.\n\n"
        "Sources: The Business Standard (Lt Gen JFR Jacob ka bayan), Instrument of Surrender (Wikipedia).\n\n"
        "#Shorts #VijayDiwas #1971War #IndianArmy #RealityShift"
    ),
    "tags": ["vijay diwas", "16 december 1971", "1971 war", "general jacob", "niazi surrender", "93000 surrender", "indian army",
             "dhaka 1971", "bangladesh liberation war", "reality shift"],
    "hashtags": ["#Shorts", "#VijayDiwas", "#1971War"],
    "pinned_comment": "Vijay Diwas par ek sawaal: 1971 ki jeet mein bada haath kiska tha, maidan ke JAWANO ka ya General Jacob "
                      "ke 30 MINUTE ka? Apna jawab likho 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    close_up(ctx, 1.0, "niazi", "sad", 3.5, 1010, lambda c, q: field(c, q, "gold"), tint="#2A0E10", shade_a=.35, tear=.9, look=(0, .4), x=560)
    fg.paper(ctx, 190, 1560, -.12, 2.4, 1.0)
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgba(0, .07, .02, .03, 1)
    g.add_color_stop_rgba(.65, .07, .02, .03, .85)
    g.add_color_stop_rgba(1, .07, .02, .03, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 620)
    ctx.fill()
    text(ctx, "30 MINUTE", 540, 210, 220, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=26)
    text(ctx, "93,000 KA SURRENDER", 540, 410, 110, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "REALITY SHIFT", 540, 1860, 42, (1, 1, 1), a=.85)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.surrender_1971")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
