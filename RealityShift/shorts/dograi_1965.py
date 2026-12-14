"""Reality Shift Short - "Dograi 1965: jo gaon chhodna pada, wahi dobara jeeta" (~22s, 6 scenes). 14 Dec, 4:30 PM.

Calendar slot said "Battle of Asal Uttar"; that story is already out as patton_nagar (27 Nov), so this Short takes
the other little-known 1965 Punjab battle: Dograi, on the Lahore front.

Facts (see SOURCES): 3 Jat under Lt Col Desmond Hayde reached Dograi on 6 Sep 1965 but had to fall back when
support did not arrive; on the night of 21-22 Sep about 550 men of 3 Jat attacked again, the fight went house to
house, and Dograi was taken by morning. Hayde got the Maha Vir Chakra. No gore: fighting is flashes and silhouettes.

Usage:
  python make.py dograi_1965 --kiki-export
  python make.py dograi_1965 --check
  python make.py dograi_1965 --preview
  python make.py dograi_1965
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
from shorts.chabahar import Cued
from shorts.batra import big_flag
from shorts.kusha_sudarshan_chakra import burst, enemy_plane, jawan
from shorts.patton_nagar import punjab, shell, soldier

TOPIC = "BATTLE OF DOGRAI 1965 3 JAT DESMOND HAYDE LAHORE FRONT RECAPTURE"
OUTPUTS = {"edge": "dograi_1965_short.mp4", "files": "dograi_1965_short.mp4"}
LEGO = {"header": "intel", "caption": "speech", "transition": "scan", "palette": "amber", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 92            # >= 6 away from SIG716 102 and 110-130 used lately
MUSIC_STYLE = "march"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["amber"]
RED = hexc("#E2483A")
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GREEN = hexc("#3DDC84")
SKY = hexc("#5FD3FF")
GOLD = hexc("#FFD166")
FIRE = hexc("#FF6A1A")
WHITE = (1.0, 1.0, 1.0)
WALL = hexc("#B89470")

SOURCES = [
    "Battle of Dograi (Wikipedia, with references to official history): 3 Jat reached Dograi on 6 Sep 1965, "
    "withdrew, recaptured it on 21-22 Sep - https://en.wikipedia.org/wiki/Battle_of_Dograi",
    "Lt Col Desmond Hayde, MVC, CO 3 Jat - https://en.wikipedia.org/wiki/Desmond_Hayde",
    "The Better India: the 550 men of 3 Jat and the house-to-house fight for Dograi - "
    "https://thebetterindia.com/163707/army-dograi-pakistan-desmond-hayde-news/amp",
]

SPEC = [
    {
        "key": "pahunche",
        "accent": SAFFRON,
        "text": "6 SEP 1965",
        "visual": "Punjab fields at dusk, Lahore skyline on the far horizon; a line of jawans advances to the village",
        "vo": [("hook", [
            ("लाहौर के बिल्कुल पास,", "LAHORE KE BILKUL PAAS,"),
            ("भारत के जवान", "BHARAT KE JAWAN"),
            ("डोगराई गांव तक पहुंच गए।", "DOGRAI GAON TAK PAHUNCH GAYE."),
        ])],
    },
    {
        "key": "laute",
        "accent": RED,
        "text": "NO SUPPORT",
        "visual": "Enemy jets roar over, shells burst; the road behind is empty; the jawans turn back on LAUTNA",
        "vo": [("build", [
            ("पर पीछे से", "PAR PEECHHE SE"),
            ("मदद नहीं पहुंची,", "MADAD NAHI PAHUNCHI,"),
            ("तो उन्हें लौटना पड़ा।", "TO UNHE LAUTNA PADA."),
        ])],
    },
    {
        "key": "kaam",
        "accent": GOLD,
        "text": "LT COL DESMOND HAYDE",
        "visual": "Lantern-lit tent: Col Hayde points at a map board, an arrow draws to DOGRAI, jawans listen",
        "vo": [("tell", [
            ("दो हफ्ते बाद,", "DO HAFTE BAAD,"),
            ("कर्नल हेड को फिर", "COLONEL HAYDE KO PHIR"),
            ("वही गांव लेने का काम मिला।", "WAHI GAON LENE KA KAAM MILA."),
        ])],
    },
    {
        "key": "raat",
        "accent": SKY,
        "text": "21 SEP, RAAT",
        "visual": "Night field under falling flares: a long file of 550 jawans moves in silhouette towards the village",
        "vo": [("build", [
            ("रात में साढ़े पांच सौ", "RAAT MEIN 550"),
            ("जवान घुसे,", "JAWAN GHUSE,"),
        ])],
    },
    {
        "key": "ghar",
        "accent": FIRE,
        "text": "GHAR GHAR",
        "visual": "Village lane at night: flashes in windows, jawans move wall to wall, the camera pushes in",
        "vo": [("punch", [
            ("तो लड़ाई घर घर", "TO LADAI GHAR GHAR"),
            ("तक पहुंची।", "TAK PAHUNCHI."),
        ])],
    },
    {
        "key": "subah",
        "accent": GREEN,
        "text": "DOGRAI: 22 SEP",
        "visual": "Dawn over the same village: the tricolour rises on a rooftop, jawans cheer; loop to frame 0",
        "vo": [("punch", [
            ("सुबह होते ही,", "SUBAH HOTE HI,"),
            ("डोगराई फिर", "DOGRAI PHIR"),
            ("भारत के हाथ में आ गया।", "BHARAT KE HAATH MEIN AA GAYA."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "LAHORE": RED, "DOGRAI": GOLD, "MADAD": RED, "NAHI": RED, "LAUTNA": RED, "HAFTE": GOLD, "HAYDE": SAFFRON,
    "WAHI": GOLD, "550": SKY, "GHUSE": SKY, "GHAR": FIRE, "SUBAH": GREEN, "BHARAT": GREEN, "HAATH": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def ashoka_chakra(ctx, x, y, r, a=1.0):
    """Navy Ashoka Chakra: rim, hub and 24 spokes."""
    navy = hexc("#000080")
    ctx.arc(x, y, r, 0, math.tau)
    rgba(ctx, navy, a)
    ctx.set_line_width(max(1.5, r * 0.1))
    ctx.stroke()
    for k in range(24):
        ang = k * math.tau / 24
        line(ctx, [(x, y), (x + r * math.cos(ang), y + r * math.sin(ang))], navy, max(1.0, r * 0.05), a)
    circle(ctx, x, y, r * 0.18, navy, a)


# ============================================================ props

def skyline(ctx, x0, y, a=0.55, c="#3A2E3E"):
    """Far city silhouette (domes and minarets) on the horizon - Lahore in the distance."""
    rgba(ctx, hexc(c), a)
    for k in range(9):
        x = x0 + k * 46
        h = 30 + 26 * abs(math.sin(k * 1.9))
        ctx.rectangle(x, y - h, 40, h)
    ctx.fill()
    for dx in (60, 250):
        ctx.arc(x0 + dx, y - 50, 34, math.pi, 0)
        ctx.rectangle(x0 + dx - 34, y - 50, 68, 50)
        ctx.fill()
    for dx in (10, 110, 200, 300):
        ctx.rectangle(x0 + dx, y - 120, 10, 120)
        ctx.fill()
        ctx.arc(x0 + dx + 5, y - 122, 9, 0, math.tau)
        ctx.fill()


def house(ctx, x, y, w, h, night=False, flash=0.0, t=0.0):
    """Flat-roof Punjab village house of mud brick; flash lights the window from inside."""
    rrect(ctx, x, y - h, w, h, 4)
    rgba(ctx, shade(WALL, 0.38 if night else 1.0))
    ctx.fill()
    rrect(ctx, x - 8, y - h - 14, w + 16, 18, 3)
    rgba(ctx, shade(WALL, 0.3 if night else 0.8))
    ctx.fill()
    wx, wy = x + w * 0.3, y - h * 0.65
    rrect(ctx, wx, wy, w * 0.26, h * 0.26, 3)
    rgba(ctx, hexc("#120E0C"))
    ctx.fill()
    if flash > 0:
        glow(ctx, wx + w * 0.13, wy + h * 0.13, 70 * flash, GOLD, 0.9 * flash)
    rrect(ctx, x + w * 0.62, y - h * 0.5, w * 0.22, h * 0.5, 3)
    rgba(ctx, shade(hexc("#5A3A22"), 0.5 if night else 1.0))
    ctx.fill()


def village(ctx, cx, y, s, night=False, t=0.0, flashes=0.0):
    ctx.save()
    ctx.translate(cx, y)
    ctx.scale(s, s)
    for k, (dx, w, h) in enumerate(((-330, 200, 150), (-110, 170, 190), (80, 220, 160), (300, 160, 140))):
        f = 0.0
        if flashes > 0:
            f = flashes * max(0.0, math.sin(t * 9 + k * 2.3))
        house(ctx, dx, 0, w, h, night, f, t)
    ctx.restore()


def flare(ctx, x, y, a=1.0):
    glow(ctx, x, y, 260, hexc("#FFF3C8"), 0.35 * a)
    circle(ctx, x, y, 10, hexc("#FFFBE8"), a)
    line(ctx, [(x, y - 12), (x - 6, y - 90)], WHITE, 3, 0.35 * a)


def map_board(ctx, x, y, t, draw_u=0.0):
    """Field map on an easel: canal line, Lahore, the village dot, and the arrow drawn by draw_u."""
    line(ctx, [(x - 160, y + 230), (x - 120, y + 520)], hexc("#5A3A22"), 12)
    line(ctx, [(x + 160, y + 230), (x + 120, y + 520)], hexc("#5A3A22"), 12)
    rrect(ctx, x - 230, y - 170, 460, 400, 12)
    rgba(ctx, hexc("#E8DCC0"))
    ctx.fill()
    ctx.move_to(x - 230, y + 20)
    ctx.curve_to(x - 80, y - 10, x + 60, y + 60, x + 230, y + 10)
    rgba(ctx, hexc("#4A8AC8"))
    ctx.set_line_width(10)
    ctx.stroke()
    circle(ctx, x + 150, y - 100, 34, hexc("#8A6A5A"), 0.6)
    text(ctx, "LAHORE", x + 150, y - 40, 30, hexc("#3A2A22"), font=CAPTION_FONT, bold=False)
    circle(ctx, x + 40, y - 20, 14, RED)
    text(ctx, "DOGRAI", x + 40, y - 60, 32, RED, font=CAPTION_FONT, bold=False)
    u = ease_out_cubic(clamp(draw_u))
    if u > 0:
        sx, sy = x - 170, y + 170
        ex, ey = lerp(sx, x + 30, u), lerp(sy, y - 5, u)
        line(ctx, [(sx, sy), (ex, ey)], hexc("#1E5A1E"), 12)
        ang = math.atan2(ey - sy, ex - sx)
        ctx.move_to(ex + 26 * math.cos(ang), ey + 26 * math.sin(ang))
        ctx.line_to(ex + 22 * math.cos(ang + 2.4), ey + 22 * math.sin(ang + 2.4))
        ctx.line_to(ex + 22 * math.cos(ang - 2.4), ey + 22 * math.sin(ang - 2.4))
        ctx.close_path()
        rgba(ctx, hexc("#1E5A1E"))
        ctx.fill()


# ============================================================ scenes

class Pahunche(Cued):
    def beats(self, d):
        return {"g": self.cue("DOGRAI", d * 0.7)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["g"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        pan = 80 * t / max(0.5, d)
        ctx.save()
        ctx.translate(-pan, 0)
        punjab(ctx, t)
        skyline(ctx, 700, 800)
        village(ctx, 800, 900, 0.55, t=t)
        ctx.restore()
        for i in range(5):  # line of jawans walking right towards the village
            x = 60 + i * 170 + 70 * t
            soldier(ctx, x, 1150 + 8 * (i % 2), 0.72, t + i, arm=0.15, lean=0.08 + 0.03 * math.sin(t * 5 + i))
        glow(ctx, 860, 780, 220, GOLD, 0.25 * clamp((t - b["g"] + 0.3) / 0.5))


class Laute(Cued):
    def beats(self, d):
        return {"l": self.cue("LAUTNA", d * 0.7)}

    def events(self, d):
        return [(0.1, "whoosh"), (0.7, "boom"), (self.beats(d)["l"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        punjab(ctx, t, smoke=0.6)
        village(ctx, 800, 900, 0.55, t=t)
        line(ctx, [(-80, 1010), (W + 80, 980)], hexc("#7A6448"), 30, 0.8)  # the empty supply road
        px = lerp(1250, -250, clamp(t / 1.6))
        enemy_plane(ctx, px, 360, 0.9)
        burst(ctx, 640, 930, t - 0.7, 140)
        burst(ctx, 300, 980, t - 1.3, 110)
        back = t > b["l"] - 0.2
        for i in range(4):
            x = 700 + i * 120 - (90 * (t - b["l"] + 0.2) if back else 0)
            soldier(ctx, x, 1150 + 8 * (i % 2), 0.72, t + i, arm=0.1, flip=back, lean=0.05)


class Kaam(Cued):
    def beats(self, d):
        return {"w": self.cue("WAHI", d * 0.6)}

    def events(self, d):
        return [(0.1, "pop"), (self.beats(d)["w"], "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *hexc("#1C140E"))
        g.add_color_stop_rgb(1, *hexc("#3A2A1A"))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        ctx.move_to(-80, 420)  # tent roof
        ctx.line_to(540, 160)
        ctx.line_to(W + 80, 420)
        rgba(ctx, hexc("#4A4A30"))
        ctx.set_line_width(26)
        ctx.stroke()
        sway = 6 * math.sin(t * 2)
        line(ctx, [(540, 170), (540 + sway, 300)], hexc("#2A2A20"), 3)
        glow(ctx, 540 + sway, 320, 300, GOLD, 0.45)
        circle(ctx, 540 + sway, 320, 18, hexc("#FFE6A0"))
        map_board(ctx, 640, 640, t, (t - b["w"] + 0.6) / 0.9)
        jawan(ctx, 300, 1180, 0.8, t, "point")
        for i, x in enumerate((140, 470)):
            jawan(ctx, x, 1200, 0.6, t + i, "stand", flip=(x > 300))


class Raat(Cued):
    def beats(self, d):
        return {"n": self.cue("550", d * 0.4)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["n"], "beep")]

    def draw(self, ctx, t, d):
        punjab(ctx, t, night=1.0)
        village(ctx, 760, 900, 0.5, night=True, t=t, flashes=0.4)
        for k in range(3):
            fy = 260 + ((t * 40 + k * 130) % 360)
            flare(ctx, 220 + 300 * k, fy, 0.9)
        for i in range(11):  # long file of jawans in silhouette
            x = -60 + i * 105 + 80 * t
            y = 1130 + 10 * math.sin(i * 1.7)
            s = 0.55 + 0.02 * (i % 3)
            ctx.push_group()
            soldier(ctx, x, y, s, t + i, arm=0.2, lean=0.12)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.95)
        rgba(ctx, hexc("#060A18"), 0.25)
        ctx.rectangle(-80, 1000, W + 160, 300)
        ctx.fill()


class Ghar(Cued):
    def beats(self, d):
        return {"g": self.cue("GHAR", d * 0.4)}

    def events(self, d):
        g = self.beats(d)["g"]
        return [(g, "boom"), (g + 0.5, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = t - b["g"]
        shake = math.sin(t * 46) * 8 * math.exp(-u * 4) if u > 0 else 0.0
        z = 1.0 + 0.1 * clamp(t / max(0.5, d))
        ctx.save()
        ctx.translate(540 + shake, 900)
        ctx.scale(z, z)
        ctx.translate(-540, -900)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *hexc("#070B1C"))
        g.add_color_stop_rgb(1, *hexc("#1A2238"))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for k in range(30):
            circle(ctx, (k * 151 + 30) % W, 200 + (k * 83) % 400, 2, WHITE, 0.3)
        house(ctx, -40, 1080, 380, 470, True, max(0.0, math.sin(t * 8)) * clamp(u + 0.5), t)
        house(ctx, 720, 1080, 400, 520, True, max(0.0, math.sin(t * 7 + 2)) * clamp(u + 0.3), t)
        house(ctx, 370, 960, 300, 300, True, max(0.0, math.sin(t * 9 + 4)) * clamp(u), t)
        ctx.rectangle(-80, 1080, W + 160, 300)
        rgba(ctx, hexc("#2A2018"))
        ctx.fill()
        burst(ctx, 520, 760, u, 120)
        for i, x0 in enumerate((180, 470, 860)):  # jawans moving wall to wall, crouched
            x = x0 + 60 * math.sin(t * 1.5 + i)
            soldier(ctx, x, 1170, 0.7, t + i, arm=0.25, lean=0.22, flip=(i == 2))
        for k in range(4):
            shell(ctx, 120, 720 + 40 * k, 1000, 690 + 30 * k, ((t * 1.3 + k * 0.27) % 1.0))
        ctx.restore()


class Subah(Cued):
    def beats(self, d):
        return {"h": self.cue("HAATH", d * 0.75)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["h"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.LinearGradient(0, 0, 0, 1080)
        g.add_color_stop_rgb(0, *hexc("#2A3A6A"))
        g.add_color_stop_rgb(0.6, *hexc("#F4A86A"))
        g.add_color_stop_rgb(1, *hexc("#F8D8A0"))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        glow(ctx, 220, 820, 220, hexc("#FFE0A0"), 0.7)
        circle(ctx, 220, 820, 70, hexc("#FFE8B0"))
        ctx.rectangle(-80, 900, W + 160, H)
        rgba(ctx, hexc("#8A6A48"))
        ctx.fill()
        village(ctx, 560, 960, 0.9, t=t)
        rise = ease_out_cubic(clamp((t - 0.2) / max(0.6, b["h"] - 0.2)))
        line(ctx, [(640, 812), (640, 380)], hexc("#D8D8D8"), 8)
        fy = lerp(760, 450, rise)
        big_flag(ctx, 740, fy, 200, 130, t)
        ashoka_chakra(ctx, 740, fy + 13 * math.sin(t * 3 - 3), 15)
        for i, x in enumerate((150, 380, 700, 930)):
            jawan(ctx, x, 1200, 0.62, t + i, "cheer" if t > b["h"] - 0.3 else "salute")
        if t > d - 0.45:  # loop back into the hook's first frame
            ctx.push_group()
            Pahunche().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.45)) / 0.45))


SCENES = [Pahunche, Laute, Kaam, Raat, Ghar, Subah]
SCENE_CLASSES = {"pahunche": Pahunche, "laute": Laute, "kaam": Kaam, "raat": Raat, "ghar": Ghar, "subah": Subah}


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
        "Jo Gaon Chhodna Pada, Wahi Dobara Jeeta: Dograi 1965 #shorts",
        "Lahore Ke Paas Dograi: 550 Jawan, Ek Raat #shorts",
        "1965: Col Hayde Ki 3 Jat Ne Dograi Do Baar Kyun Li? #shorts",
    ],
    "title": "Jo Gaon Chhodna Pada, Wahi Dobara Jeeta: Dograi 1965 #shorts",
    "thumb_text": "WAHI GAON DOBARA",
    "queries": ["battle of dograi 1965", "3 jat dograi", "desmond hayde", "1965 war lahore front"],
    "description": (
        "Battle of Dograi 1965: 6 September ko 3 Jat (Lt Col Desmond Hayde) Lahore ke bilkul paas Dograi tak pahunch "
        "gayi, par peeche se madad nahi pahunchi to lautna pada. Do hafte baad, 21-22 September ki raat, lagbhag 550 "
        "jawanon ne phir hamla kiya, ladai ghar ghar tak pahunchi aur subah tak Dograi phir Bharat ke haath mein tha. "
        "Col Hayde ko Maha Vir Chakra mila.\n\n"
        "Pehli baar peeche hatna sahi tha ya galti? Comment mein likho.\n\n"
        "Sources: Battle of Dograi, Desmond Hayde (Wikipedia), The Better India.\n\n"
        "#Shorts #Dograi #1965War #IndianArmy #RealityShift"
    ),
    "tags": [
        "battle of dograi", "dograi 1965", "3 jat", "desmond hayde", "1965 war", "lahore front 1965",
        "indian army history", "reality shift", "indian history shorts",
    ],
    "hashtags": ["#Shorts", "#Dograi", "#1965War"],
    "pinned_comment": "Debate: 6 September ko Dograi chhod kar peeche hatna - SAHI faisla (jawan bache, do hafte baad "
                      "jeete) ya GALTI (wahi gaon dobara lena pada)? Apna vote likho 👇",
}


def thumbnail(ctx):
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgb(0, *hexc("#1E2A55"))
    g.add_color_stop_rgb(1, *hexc("#2A3A6A"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    ctx.save()
    ctx.translate(0, 380)
    Subah().draw(ctx, 3.0, 4.0)
    ctx.restore()
    text(ctx, "WAHI GAON", 540, 250, 130, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "DOBARA JEETA", 540, 400, 120, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=18)
    text(ctx, "DOGRAI 1965", 540, 530, 70, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.dograi_1965")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
