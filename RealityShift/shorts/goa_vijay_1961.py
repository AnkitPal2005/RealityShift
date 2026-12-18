"""Reality Shift Short - "450 saal ka raj, 36 ghante mein khatam" (~22 s, 5 scenes / 10 shots). Goa Liberation Day, 19 Dec.

Same shape as Meghdoot 1984 / Bana Top 1987: the surprising fact in line 1, one fact a line, the tricolour as the payoff,
loop. Full-frame painted art (core/figures.py): a new tropical Goa coast - sea, palms, a laterite fort with a lighthouse.

Facts (see SOURCES): Operation Vijay, December 1961 - air, sea and land strikes for about 36 hours; Indian Air Force
Canberras bombed the Dabolim runway on 18 Dec (terminal left alone); the Portuguese sloop Afonso de Albuquerque fought
INS Betwa and INS Beas at Mormugao and was run aground on Bambolim beach; the formal surrender came on 19 Dec 1961;
451 years of Portuguese rule ended; 19 Dec = Goa Liberation Day. No real Portuguese person is named or drawn.

Usage:
  python make.py goa_vijay_1961 --check | --preview | --kiki-export
  python make.py goa_vijay_1961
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
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, crowd, flag, flash, form, mix, person, soft, sparks, stroke, vgrad
from shorts.chabahar import Cued
from shorts.surrender_1971 import clock, table

TOPIC = "OPERATION VIJAY 1961 GOA LIBERATION 36 HOURS 451 YEARS PORTUGUESE RULE ENDED"
OUTPUTS = {"edge": "goa_vijay_1961_short.mp4", "files": "goa_vijay_1961_short.mp4"}
LEGO = {"header": "clean", "caption": "chip", "transition": "fade", "palette": "amber", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 88
MUSIC_STYLE = "veer"
MUSIC_SEED = 1961
MUSIC_VOLUME = 0.16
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
    "Annexation of Goa / Operation Vijay (Wikipedia): air, sea and land strikes for over 36 hours; ended 451 years of Portuguese rule; "
    "12 Canberras bombed the Dabolim runway on 18 Dec; Afonso de Albuquerque vs INS Betwa and Beas, run aground at Bambolim; "
    "formal surrender 20:30 on 19 Dec 1961 - https://en.wikipedia.org/wiki/Annexation_of_Goa",
    "Goa Liberation Day (Wikipedia), 19 December - https://en.wikipedia.org/wiki/Goa_Liberation_Day",
    "PIB / Indian Navy: Operation Vijay 1961, role of the Navy in the liberation of Goa, Daman and Diu - https://indiannavy.gov.in",
]

SPEC = [
    {"key": "raj", "accent": GOLD, "text": "", "visual": "Frame 0: the tricolour over a Goa sea fort at dawn; then a night sky racing over the fort, a clock spinning",
     "vo": [("hook", [("गोवा पर साढ़े चार सौ साल का", "GOA PAR SAADHE CHAAR SAU SAAL KA"), ("पुर्तगाली राज,", "PURTGALI RAAJ,"),
                      ("छत्तीस घंटे में", "36 GHANTE MEIN"), ("खत्म हो गया।", "KHATAM HO GAYA.")])]},
    {"key": "sena", "accent": SAFFRON, "text": "", "visual": "Jawans advance on a palm road; Canberra bombers over the Dabolim runway, the runway bursts",
     "vo": [("tell", [("थल सेना आगे बढ़ी,", "THAL SENA AAGE BADHI,"), ("तो वायुसेना ने", "TO VAYUSENA NE"), ("हवाई पट्टी तोड़ दी।", "HAWAI PATTI TOD DI.")])]},
    {"key": "samudra", "accent": SKY, "text": "", "visual": "Their grey warship fires at sea; our frigate with the ensign fires back, the hit ship drifts onto the beach",
     "vo": [("build", [("समुद्र में उनका जहाज भिड़ा,", "SAMUDRA MEIN UNKA JAHAZ BHIDA,"), ("तो नौसेना की मार से", "TO NAUSENA KI MAAR SE"),
                       ("वो किनारे जा लगा।", "VO KINARE JA LAGA.")])]},
    {"key": "tiranga", "accent": GREEN, "text": "", "visual": "A lamp-lit table, the surrender paper signed; the tricolour goes up on the fort, jawans salute, people cheer",
     "vo": [("punch", [("उन्नीस दिसंबर को", "19 DECEMBER KO"), ("उन्होंने हार मानी,", "UNHONE HAAR MAANI,"),
                       ("तो गोवा पर तिरंगा लहरा गया।", "TO GOA PAR TIRANGA LEHRA GAYA.")])]},
    {"key": "diwas", "accent": GOLD, "text": "", "visual": "A jawan's proud smile; the whole beach under the flag at sunrise; loop to frame 0",
     "vo": [("punch", [("आज यही दिन,", "AAJ YAHI DIN,"), ("गोवा मुक्ति दिवस है।", "GOA MUKTI DIWAS HAI.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "GOA": SAFFRON, "SAADHE": GOLD, "SAU": GOLD, "PURTGALI": RED, "RAAJ": RED, "36": GOLD, "GHANTE": GOLD, "KHATAM": RED,
    "THAL": SAFFRON, "VAYUSENA": SKY, "PATTI": RED, "SAMUDRA": SKY, "JAHAZ": RED, "NAUSENA": SKY, "KINARE": GOLD,
    "19": GOLD, "DECEMBER": GOLD, "HAAR": RED, "TIRANGA": GREEN, "MUKTI": GREEN, "DIWAS": GREEN,
}

fg.WHO.update({
    "goa_off": {"skin": fg.FAIR, "cloth": (hexc("#B8A070"), hexc("#7A6438"), hexc("#3A2E18")), "hat": "peaked", "hatc": fg.KHAKI, "band": "#3A2A1A", "tache": "#2A1E18",
                "hair": "#2A1E18", "age": 0.5, "iris": "#4A3A22", "medals": 0},
})


# ============================================================ the Goa coast

HORIZON = 900
FORT_X = 780                 # lighthouse / flag tower of the sea fort
FORT_TOP = 520

MOODS = {   # sky stops, sun/moon (x, y, r, colour), sea (light, dark), sand (light, dark), wall (light, dark), palm, haze hills
    "dawn": (("#24305E", "#7A4A78", "#E8865A", "#FFD49A"), (260, 840, 70, "#FFF2C8"), ("#F0B888", "#2A4A6E"), ("#F4D6A8", "#8A6A48"),
             ("#D88A5A", "#6A3420"), "#1A2A1E", "#7A5A78"),
    "day": (("#2E7EC4", "#6AB4E2", "#B4E0F2", "#EAF4EA"), (300, 300, 60, "#FFFBE8"), ("#5AB8D0", "#0E4A6A"), ("#F8E4B8", "#B8925E"),
            ("#C87A4E", "#6A3420"), "#1E4A2A", "#6A9AAA"),
    "dusk": (("#141230", "#4E2452", "#C85A3A", "#FFA858"), (760, 860, 80, "#FFD890"), ("#C87A5A", "#1E2440"), ("#C89A78", "#4A3428"),
             ("#A8603E", "#3A1A14"), "#120E14", "#4A2A44"),
    "night": (("#03050F", "#08102A", "#13224A", "#1E3260"), (780, 300, 46, "#EEF2FF"), ("#3A5A8A", "#040A1A"), ("#5A5A6A", "#1A1A24"),
              ("#5A4A5A", "#1A1420"), "#05080A", "#1A2238"),
}


def _c(col):
    return hexc(col) if isinstance(col, str) else col


def palm(c, x, y, h, lean, col, seed=0):
    """Coconut palm: a curved ringed trunk and a crown of feather-shaped drooping fronds."""
    top = (x + lean * h, y - h)
    mid = (x + lean * h * .25, y - h * .55)
    tw = 12 + h / 40
    c.move_to(x - tw, y)
    c.curve_to(mid[0] - tw * .8, mid[1], top[0] - tw * .5, top[1] + 30, top[0] - tw * .45, top[1])
    c.line_to(top[0] + tw * .45, top[1])
    c.curve_to(top[0] + tw * .5, top[1] + 30, mid[0] + tw * .8, mid[1], x + tw, y)
    c.close_path()
    g = cairo.LinearGradient(x - tw, 0, x + tw, 0)
    g.add_color_stop_rgb(0, *mix(_c(col), hexc("#8A6A44"), .55))
    g.add_color_stop_rgb(1, *mix(_c(col), hexc("#2A1E14"), .5))
    c.set_source(g)
    c.fill()
    for k in range(18):
        u = k / 18
        px = (1 - u) ** 2 * x + 2 * u * (1 - u) * mid[0] + u * u * top[0]
        py = (1 - u) ** 2 * y + 2 * u * (1 - u) * mid[1] + u * u * top[1]
        line(c, [(px - tw * (1 - .5 * u), py), (px + tw * (1 - .5 * u), py + 4)], mix(_c(col), (0, 0, 0), .4), 2.4, .5)
    sc = h / 900
    for k in range(10):
        an = -math.pi * (.02 + .96 * k / 9) + .12 * (rnd(k, seed) - .5)
        ln = (320 + 90 * rnd(k, seed + 1)) * sc
        droop = (150 + 80 * rnd(k, seed + 2)) * sc
        ex, ey = top[0] + ln * math.cos(an), top[1] + ln * math.sin(an) * .45 + droop
        cx, cy = top[0] + ln * .55 * math.cos(an), top[1] + ln * .55 * math.sin(an) * .45 - 60 * sc
        spine = []
        for j in range(25):
            u = j / 24
            spine.append(((1 - u) ** 2 * top[0] + 2 * u * (1 - u) * cx + u * u * ex, (1 - u) ** 2 * top[1] + 2 * u * (1 - u) * cy + u * u * ey))
        left, right = [], []
        for j, (px, py) in enumerate(spine):
            q = spine[min(j + 1, 24)] if j < 24 else spine[23]
            dx, dy = (q[0] - px, q[1] - py) if j < 24 else (px - q[0], py - q[1])
            n = math.hypot(dx, dy) or 1
            nx, ny = -dy / n, dx / n
            w = 46 * sc * math.sin(math.pi * min(1, (j + 1) / 25)) ** .6 * (1 if j % 2 else .55)
            left.append((px + nx * w + 10 * sc, py + ny * w + 26 * sc * (j / 24)))
            right.append((px - nx * w + 10 * sc, py - ny * w + 26 * sc * (j / 24)))
        c.move_to(*left[0])
        for pt in left[1:] + right[::-1]:
            c.line_to(*pt)
        c.close_path()
        rgba(c, mix(_c(col), (1, 1, 1), .10 * (k % 2)))
        c.fill()
        line(c, spine, mix(_c(col), hexc("#C8C070"), .35), 3 * sc + 1, .7)
    for k in range(3):
        circle(c, top[0] - 16 * sc + 16 * sc * k, top[1] + 20 * sc, 16 * sc, mix(_c(col), hexc("#6A4A1A"), .6))


def fort(c, wall, dark=False):
    """Laterite sea fort on a rock spur (right side) with a round lighthouse tower."""
    light, shade = hexc(wall[0]), hexc(wall[1])
    form(c, [(400, HORIZON + 40), (470, 880), (600, 850), (1300, 830), (1300, HORIZON + 120), (400, HORIZON + 120)], mix(shade, (0, 0, 0), .2),
         mix(shade, (0, 0, 0), .6), (600, 840), (900, 1000), k=.1, w=2)
    form(c, [(480, 880), (500, 760), (1300, 750), (1300, 880)], light, shade, (480, 760), (1300, 880), k=.01, w=2)
    for k in range(21):                                       # crenellations
        x = 504 + 38 * k
        c.rectangle(x, 736, 22, 26)
        rgba(c, light)
        c.fill()
    for k in range(40):                                       # laterite pits
        soft(c, 520 + 760 * rnd(k, 3), 780 + 90 * rnd(k, 4), 8, 5, shade, .5)
    # round bastion
    form(c, [(1000, 900), (1000, 720), (1060, 700), (1120, 720), (1120, 900)], mix(light, (1, 1, 1), .1), shade, (1000, 700), (1120, 900), k=.05, w=2)
    # lighthouse tower
    form(c, [(FORT_X - 46, 760), (FORT_X - 34, FORT_TOP + 60), (FORT_X + 34, FORT_TOP + 60), (FORT_X + 46, 760)],
         hexc("#9AA0B0") if dark else hexc("#FFFFFF"), hexc("#3A3A4A") if dark else hexc("#B8BCC8"), (FORT_X - 46, 0), (FORT_X + 46, 0), k=.01, w=2)
    form(c, [(FORT_X - 44, FORT_TOP + 60), (FORT_X + 44, FORT_TOP + 60), (FORT_X + 30, FORT_TOP + 16), (FORT_X - 30, FORT_TOP + 16)],
         hexc("#8A3A2A"), hexc("#3A1410"), (FORT_X, FORT_TOP), (FORT_X, FORT_TOP + 60), k=.02, w=2)
    for j in range(4):
        c.rectangle(FORT_X - 8, 600 + 40 * j, 16, 24)
        rgba(c, hexc("#2A2A3A"))
        c.fill()


def _coast(c, mood):
    sky, sun, sea, sand, wall, palmc, haze = MOODS[mood]
    vgrad(c, [(i / 3 * HORIZON / H, col) for i, col in enumerate(sky)] + [(1, sky[-1])], 0, H)
    x, y, r, col = sun
    soft(c, x, y, r * 5, r * 5, _c(col), .35)
    soft(c, x, y, r * 2.2, r * 2.2, _c(col), .5)
    circle(c, x, y, r, _c(col))
    if mood == "night":
        for k in range(90):
            circle(c, W * rnd(k, 1) - 100 + 200 * rnd(k, 5), 760 * rnd(k, 2), 1 + 2 * rnd(k, 3), (1, 1, 1), .3 + .6 * rnd(k, 4))
    for k in range(5):                                        # soft clouds
        fg.cloud(c, 120 + 240 * k, 200 + 160 * rnd(k, 7), .7 + .4 * rnd(k, 8), mix(hexc(sky[2]), (1, 1, 1), .4), hexc(sky[1]), seed=k)
    # far headland
    fg.smooth(c, [(-200, HORIZON), (-200, 820), (40, 790), (220, 820), (420, 860), (560, HORIZON)], k=.2)
    rgba(c, hexc(haze), .9)
    c.fill()
    # sea
    g = cairo.LinearGradient(0, HORIZON, 0, 1250)
    g.add_color_stop_rgb(0, *hexc(sea[0]))
    g.add_color_stop_rgb(1, *hexc(sea[1]))
    c.rectangle(-200, HORIZON, W + 400, 360)
    c.set_source(g)
    c.fill()
    for k in range(40):
        yy = HORIZON + 10 + 330 * (k / 40) ** 1.6
        line(c, [(-200 + 1400 * rnd(k, 9), yy), (-200 + 1400 * rnd(k, 9) + 60 + 140 * k / 40, yy)], mix(hexc(sea[0]), (1, 1, 1), .3), 2 + 3 * k / 40, .35)
    soft(c, sun[0], HORIZON + 60, 120, 300, hexc(sun[3]), .25)
    fort(c, wall, mood == "night")
    # beach to the bottom edge
    form(c, [(-200, 1250), (300, 1215), (700, 1235), (1300, 1205), (1300, H + 40), (-200, H + 40)], hexc(sand[0]), hexc(sand[1]), (0, 1210), (0, H), k=.1, w=0)
    for k in range(60):
        soft(c, W * rnd(k, 11) - 100 + 200 * rnd(k, 6), 1300 + 600 * rnd(k, 12), 30, 8, hexc(sand[1]), .25)
    palm(c, 330, 1240, 300, .12, mix(hexc(palmc), hexc(haze), .35), 2)
    palm(c, -80, 1760, 960, .22, palmc, 1)
    palm(c, 1200, 1800, 820, -.14, palmc, 3)


def coast(ctx, t, mood="day"):
    fg.stamp(ctx, fg.cached(("goa_coast", mood), lambda c: _coast(c, mood)))
    sea = MOODS[mood][2]
    for k in range(3):                                        # foam lines rolling in
        q = (t * .22 + k / 3) % 1
        y = lerp(1180, 1240, q)
        line(ctx, [(-200 + 60 * j, y + 8 * math.sin(j * .9 + t * 2)) for j in range(26)], mix(hexc(sea[0]), (1, 1, 1), .8), 6, .6 * math.sin(math.pi * q))
    for k in range(14):                                       # glints
        x = MOODS[mood][1][0] + 260 * (rnd(k, 3) - .5)
        y = HORIZON + 30 + 200 * rnd(k, 4)
        circle(ctx, x, y, 3, (1, 1, .9), .5 * (.5 + .5 * math.sin(t * 4 + k)))


# ============================================================ props

def ship(ctx, x, y, s, t, ind=True, fire=0.0, tilt=0.0):
    """Warship from the side, bow along +x, waterline at y. ind=True adds the Indian naval ensign."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(s, s)
    hull = (hexc("#A8B2BE"), hexc("#3E4856")) if ind else (hexc("#8A8C90"), hexc("#2E3034"))
    soft(ctx, 0, 14, 380, 30, (0, 0, 0), .35)
    form(ctx, [(-300, -50), (330, -66), (262, 26), (-282, 26)], hull[0], hull[1], (0, -66), (0, 26), k=.02, w=2)
    line(ctx, [(-280, 10), (268, 10)], hexc("#7A2A24"), 8, .9)                   # boot topping
    form(ctx, [(-150, -50), (110, -54), (96, -112), (-140, -108)], mix(hull[0], (1, 1, 1), .2), hull[1], (0, -112), (0, -50), k=.02, w=2)
    form(ctx, [(-40, -108), (60, -110), (50, -166), (-32, -164)], mix(hull[0], (1, 1, 1), .3), hull[1], (0, -166), (0, -108), k=.02, w=2)
    for k in range(4):
        circle(ctx, -110 + 50 * k, -80, 7, hexc("#1A2030"))
    form(ctx, [(-120, -108), (-70, -108), (-78, -168), (-114, -168)], hexc("#5A5E66"), hexc("#1A1C20"), (-120, 0), (-70, 0), k=.03, w=2)   # funnel
    line(ctx, [(10, -166), (14, -300)], hexc("#2A2E36"), 6)                      # mast
    line(ctx, [(-24, -250), (50, -250)], hexc("#2A2E36"), 4)
    for gx in (190, -220):                                                     # gun turrets
        form(ctx, [(gx - 34, -56), (gx + 34, -58), (gx + 24, -90), (gx - 24, -90)], mix(hull[0], (1, 1, 1), .15), hull[1], (gx, -90), (gx, -56), k=.1, w=2)
        d = 1 if gx > 0 else -1
        line(ctx, [(gx + 10 * d, -76), (gx + 110 * d, -92)], hexc("#2A2E36"), 9)
    if ind:
        line(ctx, [(-300, -50), (-300, -150)], hexc("#2A2E36"), 4)
        aw.tricolour(ctx, -296, -150, 60, 38)
        flag_w = 60
        ctx.rectangle(-296, -150, flag_w, 38)
        stroke(ctx, hexc("#1A1A1A"), 1.4, .6)
    if fire > 0:
        for gx in (300,):
            f = max(0.0, math.sin(math.pi * clamp(fire)))
            soft(ctx, gx + 40, -96, 90 * f, 60 * f, hexc("#FFE08A"), .95 * f)
            soft(ctx, gx + 20, -96, 150 * f, 90 * f, hexc("#FF8A2A"), .6 * f)
    ctx.restore()


def splash(ctx, x, y, q, s=1.0):
    if not 0 < q < 1:
        return
    h = 260 * s * math.sin(math.pi * q)
    for k in range(7):
        dx = (k - 3) * 16 * s
        soft(ctx, x + dx, y - h * (.6 + .4 * rnd(k, 2)) / 2, 22 * s, h * .5 + 1, hexc("#F4FAFF"), .8 * (1 - q * .5))
    soft(ctx, x, y, 110 * s, 22 * s, (1, 1, 1), .6 * (1 - q))


def canberra(ctx, x, y, s, a=1.0):
    """Canberra bomber seen from below: straight wings, two engines, long nose."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    body, dark = hexc("#5A6470"), hexc("#1E242C")
    form(ctx, [(-300, -10), (300, -14), (300, 18), (-300, 14)], body, dark, (0, -40), (0, 40), k=.2, w=1.5)          # wings
    form(ctx, [(-24, -150), (24, -150), (30, 150), (14, 190), (-14, 190), (-30, 150)], mix(body, (1, 1, 1), .1), dark, (-30, 0), (30, 0), k=.25, w=1.5)
    form(ctx, [(-100, 150), (100, 150), (100, 172), (-100, 172)], body, dark, (0, 150), (0, 172), k=.2, w=1.5)         # tailplane
    for d in (-1, 1):
        form(ctx, [(d * 110 - 22, -60), (d * 110 + 22, -60), (d * 110 + 22, 50), (d * 110 - 22, 50)], mix(body, (1, 1, 1), .2), dark,
             (d * 110 - 22, 0), (d * 110 + 22, 0), k=.3, w=1.5)
        circle(ctx, d * 110, 52, 12, hexc("#FF9A3A"), .6)
        circle(ctx, d * 220, 0, 14, hexc("#FF8F1F"))                               # roundel
        circle(ctx, d * 220, 0, 9, (1, 1, 1))
        circle(ctx, d * 220, 0, 5, hexc("#128A2E"))
    ctx.restore()


def runway_place(ctx, t, hits=()):
    """Dabolim: a runway in perspective, the terminal building left standing at the side."""
    vgrad(ctx, ((0, "#3A86C8"), (.3, "#A8D8EE"), (.47, "#F0F0D8"), (1, "#F0F0D8")))
    fg.smooth(ctx, [(-200, 900), (-200, 820), (200, 800), (500, 840), (800, 810), (1300, 830), (1300, 900)], k=.2)
    rgba(ctx, hexc("#6A8A6A"))
    ctx.fill()
    form(ctx, [(-200, 900), (1300, 900), (1300, H + 40), (-200, H + 40)], hexc("#8A9A58"), hexc("#3E4A26"), (0, 900), (0, H), k=.01, w=0)
    ctx.move_to(500, 900)
    ctx.line_to(600, 900)
    ctx.line_to(1250, H + 40)
    ctx.line_to(-170, H + 40)
    ctx.close_path()
    g = cairo.LinearGradient(0, 900, 0, H)
    g.add_color_stop_rgb(0, *hexc("#8A8C90"))
    g.add_color_stop_rgb(1, *hexc("#3A3C42"))
    ctx.set_source(g)
    ctx.fill()
    for k in range(10):                                       # centre dashes
        u0, u1 = (k / 10) ** 1.8, ((k + .5) / 10) ** 1.8
        line(ctx, [(550 - 10 * u0, lerp(900, H, u0)), (550 - 10 * u1, lerp(900, H, u1))], (1, 1, 1), 2 + 14 * u1, .8)
    # terminal + tower (left intact)
    form(ctx, [(780, 900), (780, 846), (1000, 846), (1000, 900)], hexc("#F4ECDC"), hexc("#A89A80"), (780, 846), (1000, 900), k=.01, w=2)
    form(ctx, [(930, 846), (930, 790), (960, 790), (960, 846)], hexc("#F4ECDC"), hexc("#A89A80"), (930, 790), (960, 846), k=.01, w=2)
    for k in range(5):
        ctx.rectangle(796 + 40 * k, 862, 24, 16)
        rgba(ctx, hexc("#4A6A8A"))
        ctx.fill()
    palm(ctx, 120, 920, 200, .2, "#3A5A2E", 5)
    palm(ctx, 1120, 940, 230, -.2, "#3A5A2E", 6)
    for (hx, hy, at, sc) in hits:
        if t > at:
            q = clamp((t - at) / 1.1)
            aw.blast(ctx, hx, hy, q, sc)
            if q >= 1:
                aw.smoke(ctx, t, hx, hy - 30, 90, -360, n=8, r=24 * sc, col="#3A342C", a=.35, fire=False)
                soft(ctx, hx, hy, 120 * sc, 34 * sc, hexc("#1A1410"), .8)


def close_up(ctx, t, who, mood, s, cy, bg, x=540, tint="#0A0C14", shade_a=.42, warm="#FFC880", **kw):
    ctx.save()
    camera(ctx, 1.5, 540, 760)
    bg(ctx, t)
    ctx.restore()
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc(tint), shade_a)
    ctx.fill()
    glow(ctx, x - 180, cy - 80, 640, hexc(warm), .34)
    person(ctx, x, cy + 800 * s, s, t, who, full=False, mood=mood, **kw)


def rays(ctx, x, y, t, a):
    for k in range(18):
        an = -math.pi + k * math.pi / 17 + .02 * math.sin(t)
        ctx.move_to(x, y)
        ctx.line_to(x + 1600 * math.cos(an - .03), y + 1600 * math.sin(an - .03))
        ctx.line_to(x + 1600 * math.cos(an + .03), y + 1600 * math.sin(an + .03))
        ctx.close_path()
        rgba(ctx, (1, .95, .78), .16 * a)
        ctx.fill()


def fort_flag(ctx, t, lift=1.0, s=1.0):
    flag(ctx, FORT_X, FORT_TOP + 20, t, "india", s, 130 + 120 * lift)


# ============================================================ scenes: two shots each

class Raj(Cued):
    def beats(self, d):
        return {"a": max(1.4, self.cue("PURTGALI", d * .4) - .05)}

    def events(self, d):
        return [(0.04, "boom"), (self.beats(d)["a"], "whoosh")]

    def draw(self, ctx, t, d):
        a = self.beats(d)["a"]
        if t < a:                                              # frame 0 = the payoff: tricolour over the fort at dawn
            u = clamp(t / a)
            ctx.save()
            camera(ctx, lerp(1.25, 1.4, ease_in_out(u)), FORT_X, 620, 600, 800)
            coast(ctx, t, "dawn")
            rays(ctx, 260, 840, t, .7)
            fort_flag(ctx, t, 1.0, 1.0)
            ctx.restore()
            sparks(ctx, t, 14, hexc("#FFE8B0"), a=.6)
        else:                                                  # 36 hours race past: night sky, clock spinning
            u = clamp((t - a) / max(.8, d - a))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 900)
            coast(ctx, t, "night")
            ctx.restore()
            for k in range(8):                                 # star trails = time racing
                r = 300 + 70 * k
                a0 = -math.pi * .9 + .3 * rnd(k, 2)
                ctx.new_sub_path()
                ctx.arc(540, 900, r, a0, a0 + .25 + 1.6 * u)
                stroke(ctx, (1, 1, 1), 2.4, .35)
            clock(ctx, 540, 560, 170, (u * 3) % 1)
            flash(ctx, t, a, (1, .9, .7), .5, .25)


class Sena(Cued):
    def beats(self, d):
        return {"v": max(1.3, self.cue("VAYUSENA", d * .4) - .1)}

    def events(self, d):
        v = self.beats(d)["v"]
        return [(0.1, "soft_thud"), (v, "whoosh"), (v + .9, "boom"), (v + 1.5, "boom")]

    def draw(self, ctx, t, d):
        v = self.beats(d)["v"]
        if t < v:                                              # jawans advance on a palm road
            u = clamp(t / v)
            ctx.save()
            camera(ctx, 1.0, lerp(500, 580, u), 900)
            coast(ctx, t, "day")
            for k, (x, y, s, w) in enumerate(((820, 1420, .62, "jawan"), (600, 1520, .78, "jawan2"), (300, 1700, 1.02, "jawan"))):
                xx = x + 60 * u - 40 * k * u
                contact(ctx, xx, y, 120 * s)
                person(ctx, xx, y, s, t + k * .4, w, "guard", "firm", walk=True, look=(.6, 0))
            ctx.restore()
            aw.fog(ctx, t, 1500, 1900, .25, 6, "#F4E4C0")
        else:                                                  # Canberras over the Dabolim runway
            u = clamp((t - v) / max(.8, d - v))
            ctx.save()
            sh = 10 * math.exp(-(t - v - .9) * 4) * math.sin(t * 50) if t > v + .9 else 0
            ctx.translate(sh, sh * .6)
            runway_place(ctx, t, ((560, 1300, v + .9, 1.0), (520, 1050, v + 1.5, .7), (600, 1700, v + 2.0, 1.3)))
            for k, (x0, y0, s) in enumerate(((-150, 430, .9), (-420, 580, .7), (100, 700, .55))):
                q = (t - v) * 1.0
                x = x0 + 380 * q
                canberra(ctx, x, y0 - 60 * q, s)
                for j in range(3):                             # bombs falling
                    bq = q - .3 - .12 * j
                    if 0 < bq < .8:
                        aw.bomb(ctx, x - 40 * j, y0 + 60 + 900 * bq * bq, .5 * s, math.pi / 2)
            ctx.restore()


class Samudra(Cued):
    def beats(self, d):
        return {"h": max(1.4, self.cue("NAUSENA", d * .45) - .15)}

    def events(self, d):
        h = self.beats(d)["h"]
        return [(0.2, "boom"), (h, "boom"), (h + .5, "thud")]

    def draw(self, ctx, t, d):
        h = self.beats(d)["h"]
        if t < h:                                              # their warship opens fire
            u = clamp(t / h)
            ctx.save()
            camera(ctx, lerp(1.25, 1.4, ease_in_out(u)), 600, 980, 540, 900)
            coast(ctx, t, "day")
            fire = (t * 1.4) % 1
            ship(ctx, 560, 1010, .55, t, ind=False, fire=fire, tilt=.01 * math.sin(t * 1.5))
            splash(ctx, 300, 1040, (t * 1.4 - .4) % 1, .5)
            ctx.restore()
        else:                                                  # our frigate fires back; the hit ship drifts onto the beach
            u = clamp((t - h) / max(.8, d - h))
            ctx.save()
            camera(ctx, 1.0, 540, 960)
            coast(ctx, t, "day")
            ex = lerp(520, 640, ease_in_out(u))
            ship(ctx, ex, lerp(1020, 1060, u), .34, t, ind=False, tilt=lerp(0, .08, u))
            aw.smoke(ctx, t, ex - 10, 985, 160, -420, n=12, r=26, col="#2A2620", a=.75, fire=True)
            splash(ctx, ex + 60, 1030, clamp((t - h - .3) / .8), .6)
            ship(ctx, 450, 1420, 1.0, t, ind=True, fire=clamp((t - h) / .5), tilt=.012 * math.sin(t * 1.3))
            soft(ctx, 330, 1440, 520, 40, mix(hexc("#5AB8D0"), (1, 1, 1), .4), .5)
            ctx.restore()
            flash(ctx, t, h, (1, .9, .7), .45, .22)


class Tiranga(Cued):
    def beats(self, d):
        return {"f": max(1.6, self.cue("TIRANGA", d * .6) - .25), "m": self.cue("MAAN", d * .3)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["f"], "boom"), (b["f"] + .12, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        f = b["f"]
        if t < f:                                              # 19 Dec night: the surrender paper is signed
            u = clamp(t / f)
            ctx.save()
            camera(ctx, lerp(1.3, 1.45, ease_in_out(u)), 560, 1180, 540, 980)
            vgrad(ctx, ((0, "#0E0C16"), (.5, "#2A2030"), (1, "#0A080C")))
            ctx.rectangle(640, 300, 300, 420)                  # night window: palms, moon
            rgba(ctx, hexc("#13224A"))
            ctx.fill()
            circle(ctx, 860, 400, 34, hexc("#EEF2FF"))
            palm(ctx, 700, 760, 330, .25, "#05080A", 9)
            for x0 in (640, 790, 940):
                line(ctx, [(x0, 296), (x0, 724)], hexc("#2A1A12"), 12)
            line(ctx, [(636, 510), (944, 510)], hexc("#2A1A12"), 12)
            glow(ctx, 300, 980, 520, hexc("#FFC878"), .55 + .04 * math.sin(t * 9))
            table(ctx, 1250, 880)
            form(ctx, [(270, 1210), (330, 1210), (320, 1120), (280, 1120)], hexc("#C89A4A"), hexc("#5A3A14"), (270, 0), (330, 0), k=.05, w=2)   # lamp
            soft(ctx, 300, 1090, 40, 50, hexc("#FFE8A0"), .95)
            fg.paper(ctx, 560, 1236, .04, .9, clamp((t - .4) / max(.6, f - .8)))
            p = fg.WHO["goa_off"]
            wx, wy = 600 + 12 * math.sin(t * 13), 1290 + 3 * math.sin(t * 17)
            line(ctx, [(wx - 8, wy - 2), (wx + 22, wy - 56)], hexc("#14161A"), 8)
            fg.sleeve(ctx, p, (880, 1020), (770, 1200), (wx + 20, wy + 10), "fist", -1, 1.1)
            ctx.restore()
        else:                                                  # the tricolour goes up over the fort
            u = clamp((t - f) / max(.9, d - f))
            ctx.save()
            camera(ctx, lerp(1.12, 1.0, ease_in_out(u)), 760, 900)
            coast(ctx, t, "dawn")
            rays(ctx, 260, 840, t, 1.0)
            fort_flag(ctx, t, ease_out_back(clamp((t - f) / .8)), 1.4)
            crowd(ctx, 1290, 22, 110, hexc("#3A2A2A"), t, seed=3, arms=.9, rim=hexc("#FFD8A0"))
            for x, y, s, w in ((230, 1640, .95, "jawan2"), (840, 1640, .95, "jawan")):
                contact(ctx, x, y, 130 * s, .4)
                person(ctx, x, y, s, t + x, w, "salute", "smile" if w == "jawan2" else "firm", lit="#FFE0A8", lit_a=.3)
            ctx.restore()
            flash(ctx, t, f, (1, 1, .9), .6, .28)


class Diwas(Cued):
    def beats(self, d):
        return {"g": max(1.0, self.cue("MUKTI", d * .4) - .2)}

    def events(self, d):
        return [(0.1, "shimmer"), (self.beats(d)["g"], "boom")]

    def draw(self, ctx, t, d):
        g = self.beats(d)["g"]
        if t < g:
            u = clamp(t / g)
            close_up(ctx, t, "jawan2", "smile", lerp(3.2, 3.6, ease_in_out(u)), 720, lambda c, q: coast(c, q, "dawn"), tint="#1A1420", shade_a=.2,
                     warm="#FFE0A8", lit="#FFE0A8", lit_a=.3, look=(.2, -.3))
        else:
            u = clamp((t - g) / max(.6, d - g))
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 700, 900)
            coast(ctx, t, "dawn")
            rays(ctx, 260, 840, t, .9)
            fort_flag(ctx, t, 1.0, 1.4)
            for k in range(2):
                crowd(ctx, 1300 + 60 * k, 20 - 4 * k, 120 + 40 * k, mix(hexc("#4A3232"), hexc("#1A1014"), k), t, seed=8 + k, arms=.9, rim=hexc("#FFD8A0"))
            flag(ctx, 380, 1640, t, "india", 1.6, 360)
            ctx.restore()
            sparks(ctx, t, 18, hexc("#FFE8B0"), a=.7)
            flash(ctx, t, g, (1, 1, .9), .5, .25)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Raj().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"raj": Raj, "sena": Sena, "samudra": Samudra, "tiranga": Tiranga, "diwas": Diwas}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "450 Saal Ka Raj... Sirf 36 Ghante Mein Khatam Kyun? #shorts",
        "Goa Mukti Diwas: 36 Ghante Mein 450 Saal Ka Raj Khatam #shorts",
        "Operation Vijay 1961: Thal, Vayu Aur Nausena Ek Saath #shorts",
    ],
    "title": "450 Saal Ka Raj... Sirf 36 Ghante Mein Khatam Kyun? #shorts",
    "thumb_text": "36 GHANTE",
    "queries": ["goa liberation day", "operation vijay 1961", "goa mukti diwas"],
    "description": (
        "Goa Mukti Diwas (19 December): Goa par lagbhag 450 saal (1510-1961) ka Portuguese raj tha. Operation Vijay mein "
        "thal sena, vayusena aur nausena ne ek saath kaam kiya aur ladai lagbhag 36 ghante chali. 18 December 1961 ko vayusena ke "
        "Canberra bombers ne Dabolim ki hawai patti tod di (terminal building ko chhoda), Mormugao ke paas INS Betwa aur INS Beas "
        "ki maar se Portuguese jahaz Afonso de Albuquerque Bambolim beach par ja laga, aur 19 December 1961 ko surrender ho gaya. "
        "Goa, Daman aur Diu Bharat ka hissa ban gaye. Anjadip dweep par hamare saat nausainik shaheed hue - unhe naman.\n\n"
        "Aapke hisaab se jeet ki asli chaabi kya thi? Comment mein likho.\n\n"
        "Sources: Annexation of Goa aur Goa Liberation Day (Wikipedia), Indian Navy.\n\n"
        "#Shorts #GoaLiberationDay #OperationVijay #IndianArmy #RealityShift"
    ),
    "tags": ["goa liberation day", "goa mukti diwas", "operation vijay 1961", "goa 1961", "19 december", "indian navy", "indian air force",
             "indian army", "ins betwa", "dabolim", "reality shift"],
    "hashtags": ["#Shorts", "#GoaLiberationDay", "#OperationVijay"],
    "pinned_comment": "36 ghante ki jeet ka asli hero kaun: SAMUDRA mein NAUSENA, ya zameen par THAL SENA? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    ctx.save()
    camera(ctx, 1.3, FORT_X, 600, 640, 1000)
    coast(ctx, 1.0, "dawn")
    rays(ctx, 260, 840, 1.0, .9)
    fort_flag(ctx, 1.0, 1.0, 1.2)
    ctx.restore()
    person(ctx, 330, 1880 + 520, 2.0, 0.4, "jawan2", "salute", "smile", lit="#FFE0A8", lit_a=.3)
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .05, .03, .10, 1)
    g.add_color_stop_rgba(.7, .05, .03, .10, .8)
    g.add_color_stop_rgba(1, .05, .03, .10, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    text(ctx, "450 SAAL KA RAAJ", 540, 220, 120, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "36 GHANTE MEIN!", 540, 400, 150, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=26)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.goa_vijay_1961")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
