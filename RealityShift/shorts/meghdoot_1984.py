"""Reality Shift Short - "London ki ek dukaan ne Siachen ka raaz khol diya" (~22 s, 5 scenes / 11 shots).

Angle: Operation Meghdoot told as a race that was decided in a shop. Pakistan ordered arctic clothing from a London
supplier that also supplied the Indian Army; India found out and moved first. Earlier Siachen Shorts were about the Sako
rifle and frostbite, none about this. Full-frame painted art (core/figures.py, core/himalaya.py).

Facts (see SOURCES): mid-1983 order with a London supplier that also equipped India; Lt Gen P N Hoon chose 13 April 1984
because it was Vaisakhi and least expected; the first platoon (4 Kumaon, Capt Sanjay Kulkarni) went to Bilafond La by
Cheetah; on 17 April Pakistani advance troops reached the Saltoro ridge and found Indian troops on the passes.
No real Pakistani leader is named or drawn.

Usage:
  python make.py meghdoot_1984 --check | --preview | --kiki-export
  python make.py meghdoot_1984
"""

import importlib
import json
import math
import sys

import cairo

from core import delivery
from core import engine
from core import figures as fg
from core import himalaya as hm
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, flag, flash, form, mix, person, soft, sparks, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "OPERATION MEGHDOOT LONDON SUPPLIER 13 APRIL 1984"
OUTPUTS = {"edge": "meghdoot_1984_short.mp4", "files": "meghdoot_1984_short.mp4"}
LEGO = {"header": "clean", "caption": "plain", "transition": "fade", "palette": "glacier", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 90
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.17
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
    "Operation Meghdoot (Wikipedia): London supplier order in mid-1983, 13 April chosen for Vaisakhi, 17 April arrival - "
    "https://en.wikipedia.org/wiki/Operation_Meghdoot",
    "Siachen conflict (Wikipedia): the retired Pakistani colonel's account of the London outfitter - "
    "https://en.wikipedia.org/wiki/Siachen_conflict",
    "The Tribune: Lt Gen Sanjay Kulkarni recalls the first landing - https://m.tribuneindia.com/news/archive/features/"
    "lt-gen-kulkarni-recalls-first-landing-in-siachen-510863",
    "USI of India: Forty Years of Operation Meghdoot - https://usiofindia.org/pdf/"
    "FortyYearsofOperationMeghdootASagaofUnparalleledValour.pdf",
]

SPEC = [
    {
        "key": "order", "accent": RED, "text": "",
        "visual": "The Siachen peaks with a tricolour on the pass; a Pakistani officer orders snow suits by phone",
        "vo": [("hook", [("पाकिस्तान ने सियाचिन के लिए", "PAKISTAN NE SIACHEN KE LIYE"), ("बर्फ के कपड़े मंगवाए,", "BARF KE KAPDE MANGWAYE,"),
                         ("और वहीं राज खुल गया।", "AUR WAHIN RAAZ KHUL GAYA.")])],
    },
    {
        "key": "dukaan", "accent": GOLD, "text": "",
        "visual": "A London outfitter: white parkas on the rail, two order sheets on the counter; the news reaches Delhi",
        "vo": [("tell", [("लंदन की वही दुकान", "LONDON KI WAHI DUKAAN"), ("भारत को भी", "BHARAT KO BHI"), ("सामान देती थी,", "SAAMAAN DETI THI,"),
                         ("तो खबर दिल्ली पहुंच गई।", "TO KHABAR DILLI PAHUNCH GAYI.")])],
    },
    {
        "key": "din", "accent": SAFFRON, "text": "",
        "visual": "Ops room: General Hoon at the map; he rings 13 April on the wall calendar",
        "vo": [("low", [("जनरल हून ने", "GENERAL HOON NE"), ("बैसाखी का दिन चुना,", "BAISAKHI KA DIN CHUNA,"),
                        ("ताकि किसी को शक ना हो।", "TAAKI KISI KO SHAK NA HO.")])],
    },
    {
        "key": "udaan", "accent": SKY, "text": "",
        "visual": "Dawn: Cheetah helicopters over the glacier; jawans jump into the snow below the hovering machine",
        "vo": [("build", [("सुबह हेलिकॉप्टर उड़े,", "SUBAH HELICOPTER UDE,"), ("तो हमारे जवान", "TO HAMARE JAWAN"),
                          ("बर्फीले दर्रे पर उतर गए।", "BARFEELE DARRE PAR UTAR GAYE.")])],
    },
    {
        "key": "tiranga", "accent": GREEN, "text": "",
        "visual": "Four days later a Pakistani climber looks up in shock; the tricolour stands on the pass; loop",
        "vo": [("punch", [("चार दिन बाद पाकिस्तानी पहुंचे,", "CHAAR DIN BAAD PAKISTANI PAHUNCHE,"), ("तो ऊपर", "TO UPAR"),
                          ("तिरंगा लहरा रहा था।", "TIRANGA LEHRA RAHA THA.")])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "PAKISTAN": RED, "SIACHEN": SKY, "KAPDE": GOLD, "RAAZ": RED, "LONDON": GOLD, "BHARAT": SAFFRON, "KHABAR": SAFFRON, "DILLI": SAFFRON, "HOON": GOLD,
    "BAISAKHI": SAFFRON, "SHAK": RED, "HELICOPTER": SKY, "JAWAN": GREEN, "CHAAR": GOLD, "PAKISTANI": RED, "TIRANGA": GREEN,
}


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


def wall_map(c, x, y, w, h):
    """Relief map of the glacier: brown ridges, the white ice river, two passes marked."""
    form(c, [(x - 16, y - 16), (x + w + 16, y - 16), (x + w + 16, y + h + 16), (x - 16, y + h + 16)], hexc("#8A5C36"), hexc("#3A2212"), (x, y), (x + w, y + h), k=.002, w=3)
    c.save()
    c.rectangle(x, y, w, h)
    c.clip()
    rgba(c, hexc("#D8C69A"))
    c.paint()
    for k in range(26):
        px, py = x + w * rnd(k, 1), y + h * rnd(k, 2)
        soft(c, px, py, 60, 30, hexc("#A8845A"), .55, .7)
        line(c, [(px - 24, py + 12), (px, py - 14), (px + 24, py + 12)], hexc("#7A5A3A"), 4, .7)
    P = [(.30, -.05), (.42, .22), (.40, .42), (.56, .62), (.62, .82), (.80, 1.06)]
    fg.smooth(c, [(x + w * a, y + h * b) for a, b in P], closed=False)
    stroke(c, hexc("#6A9AC0"), w * .15)
    fg.smooth(c, [(x + w * a, y + h * b) for a, b in P], closed=False)
    stroke(c, hexc("#F4FAFF"), w * .12)
    for k in range(3):
        fg.smooth(c, [(x + w * (a + .02 * (k - 1)), y + h * b) for a, b in P], closed=False)
        stroke(c, hexc("#A8C4DC"), 3)
    for a, b in ((.24, .28), (.30, .58)):
        c.move_to(x + w * a - 14, y + h * b + 12)
        c.line_to(x + w * a, y + h * b - 16)
        c.line_to(x + w * a + 14, y + h * b + 12)
        c.close_path()
        rgba(c, hexc("#C8281E"))
        c.fill()
    c.restore()


def office(ctx, t, green=False):
    """Army office. green: Rawalpindi-like office with green curtains; else the Indian ops room with warm wood."""
    top, mid, low = ("#16221C", "#3E5A48", "#101A14") if green else ("#1E1610", "#6A4A30", "#1A100A")

    def base(c):
        vgrad(c, ((0, top), (.35, mid), (.62, mid), (1, low)))
        for k in range(-1, 8):
            x = k * 160 - 20
            form(c, [(x, 790), (x + 146, 790), (x + 146, 1130), (x, 1130)], mix(hexc(mid), (1, .9, .7), .22), mix(hexc(low), hexc(mid), .4), (x, 790), (x + 146, 1130), k=.005, w=3)
        c.rectangle(-200, 770, W + 400, 20)
        rgba(c, mix(hexc(mid), (1, .85, .6), .4))
        c.fill()
        wall_map(c, 90 if green else 110, 260, 400, 440)
        for x in (700,):                                       # window
            vg = cairo.LinearGradient(0, 250, 0, 690)
            vg.add_color_stop_rgb(0, *hexc("#6AA0C8"))
            vg.add_color_stop_rgb(1, *hexc("#FFE2B0"))
            c.rectangle(x, 250, 270, 440)
            c.set_source(vg)
            c.fill()
            soft(c, x + 135, 640, 190, 110, hexc("#FFF4D0"), .8)
            for d in (0, 135, 270):
                line(c, [(x + d, 246), (x + d, 694)], hexc("#3A2212"), 13)
            for d in (250, 470, 690):
                line(c, [(x - 6, d), (x + 276, d)], hexc("#3A2212"), 13)
            cc = ("#2E8A5A", "#0E3A22") if green else ("#B8863A", "#5A3A10")
            for d in (-1, 1):
                q = x + 135 + d * 172
                form(c, [(q - 46, 214), (q + 46, 214), (q + 40, 724), (q - 40, 724)], hexc(cc[0]), hexc(cc[1]), (q - 46, 0), (q + 46, 0), k=.03, w=2,
                     inside=lambda q=q: [line(c, [(q - 34 + 18 * j, 214), (q - 32 + 17 * j, 724)], hexc(cc[1]), 5, .6) for j in range(5)])
        g = cairo.LinearGradient(0, 1130, 0, H)
        g.add_color_stop_rgb(0, *hexc("#7A5438"))
        g.add_color_stop_rgb(1, *hexc("#160C08"))
        c.rectangle(-200, 1130, W + 400, H)
        c.set_source(g)
        c.fill()
    fg.stamp(ctx, fg.cached(("office", green), base))
    for k in range(14):
        q = (t * .05 + rnd(k, 3)) % 1
        circle(ctx, 560 + 420 * rnd(k, 1) + 20 * math.sin(t + k), lerp(1080, 300, q), 2 + 2 * rnd(k, 2), hexc("#FFE8B0"), .5 * math.sin(math.pi * q))


def phone(ctx, x, y, s, ang):
    """Old black handset."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    k = (hexc("#7A7E88"), hexc("#2A2C34"), hexc("#08080C"))
    tube(ctx, [(0, -62), (20, -30), (22, 20), (0, 62)], [12, 10, 10, 12], k, 8, 1.6)
    for d in (-1, 1):
        form(ctx, [(-26, d * 62 - 18), (6, d * 62 - 20), (10, d * 62 + 18), (-26, d * 62 + 16)], k[0], k[2], (-26, d * 62 - 18), (10, d * 62 + 18), k=.16, w=1.6)
    ctx.restore()


def parka(ctx, x, y, s, sw=0.0, cloth=None):
    """White snow suit on a hanger; (x, y) is the hook."""
    cl = cloth or fg.PARKA
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.scale(s, s)
    ctx.new_sub_path()
    ctx.arc(0, 8, 13, -math.pi, math.pi * .5)
    stroke(ctx, hexc("#C8CED6"), 5)
    line(ctx, [(0, 20), (-74, 58)], hexc("#A8703E"), 9)
    line(ctx, [(0, 20), (74, 58)], hexc("#A8703E"), 9)
    soft(ctx, 14, 220, 150, 220, (0, 0, 0), .35)
    for d in (-1, 1):
        tube(ctx, [(d * 82, 74), (d * 116, 180), (d * 112, 290)], [28, 27, 22], cl, 10)
        tube(ctx, [(d * 112, 286), (d * 111, 312)], [23, 24], (hexc("#E2C8A0"), hexc("#A88058"), hexc("#5A3E28")), 7, 1)
    form(ctx, [(-30, 40), (-90, 62), (-96, 120), (-88, 330), (88, 330), (96, 120), (90, 62), (30, 40)], mix(cl[0], cl[1], .2), mix(cl[1], cl[2], .6), (-90, 60), (94, 320), k=.07, w=2,
         blobs=[(-40, 140, 34, 110, cl[0], .8), (74, 220, 30, 120, cl[2], .5)])
    line(ctx, [(0, 70), (0, 326)], hexc("#5A6E8E"), 5)
    for d in (-1, 1):
        form(ctx, [(d * 18, 220), (d * 74, 220), (d * 74, 290), (d * 18, 290)], cl[0], cl[1], (0, 220), (0, 290), k=.04, w=2)
    form(ctx, [(-54, 66), (-58, 20), (-30, -8), (0, -14), (30, -8), (58, 20), (54, 66), (0, 84)], cl[0], cl[2], (-50, -10), (50, 80), k=.16, w=2)
    form(ctx, [(-34, 56), (-36, 24), (0, 4), (36, 24), (34, 56), (0, 70)], hexc("#3A3440"), hexc("#0E0C14"), (0, 4), (0, 70), k=.16, w=1)
    for k in range(34):
        a2 = -math.pi * .15 + k * math.pi * 1.3 / 33 + math.pi * .93
        px, py = 37 * math.cos(a2), 36 + 34 * math.sin(a2)
        line(ctx, [(px, py), (px + 15 * math.cos(a2 + .3), py + 15 * math.sin(a2 + .3))], hexc(("#E2C8A0", "#A88058")[k % 2]), 4.4)
    ctx.restore()


def shop(ctx, t):
    """London outfitter, 1983: rain on the window, clock tower outside, shelves of boots, parkas on a brass rail."""
    def base(c):
        vgrad(c, ((0, "#1A1410"), (.3, "#5A3E2A"), (.62, "#3E2A1C"), (1, "#120A06")))
        # window with the city
        c.rectangle(330, 240, 420, 470)
        g = cairo.LinearGradient(0, 240, 0, 710)
        for at, col in ((0, "#4A5A78"), (.6, "#8A9AB0"), (1, "#C8C4B4")):
            g.add_color_stop_rgb(at, *hexc(col))
        c.set_source(g)
        c.fill()
        c.save()
        c.rectangle(330, 240, 420, 470)
        c.clip()
        for k in range(9):
            x, h = 330 + 52 * k, 90 + 90 * rnd(k, 3)
            c.rectangle(x, 710 - h, 54, h)
            rgba(c, hexc("#5A6478"))
            c.fill()
            c.rectangle(x + 8, 710 - h - 18, 10, 20)
            c.fill()
            for j in range(3):
                c.rectangle(x + 10 + 18 * (j % 2), 710 - h + 18 + 26 * j, 9, 13)
                rgba(c, hexc("#FFD890"), .9)
                c.fill()
        form(c, [(560, 720), (560, 400), (626, 400), (626, 720)], hexc("#8A7E66"), hexc("#3E3A34"), (560, 0), (626, 0), k=.005, w=2)   # clock tower
        form(c, [(552, 402), (634, 402), (634, 330), (552, 330)], hexc("#A89878"), hexc("#4E4638"), (552, 0), (634, 0), k=.005, w=2)
        circle(c, 593, 366, 28, hexc("#2A2620"))
        circle(c, 593, 366, 24, hexc("#FFF4D0"))
        line(c, [(593, 366), (593, 348)], hexc("#1A1410"), 4)
        line(c, [(593, 366), (606, 372)], hexc("#1A1410"), 4)
        form(c, [(552, 330), (634, 330), (606, 280), (593, 244), (580, 280)], hexc("#5A6A70"), hexc("#22282C"), (552, 0), (634, 0), k=.05, w=2)
        c.restore()
        for d in (330, 540, 750):
            line(c, [(d, 234), (d, 716)], hexc("#2E1A10"), 15)
        for d in (240, 420, 710):
            line(c, [(322, d), (758, d)], hexc("#2E1A10"), 15)
        for side in (0, 1):                                    # shelves of boots and boxes
            x0 = -40 if side == 0 else 800
            for r_ in range(3):
                y = 400 + 190 * r_
                c.rectangle(x0, y - 160, 320, 160)
                rgba(c, hexc("#1A100A"))
                c.fill()
                for k in range(4):
                    x = x0 + 24 + 74 * k
                    if (r_ + side) % 2:
                        form(c, [(x, y - 96), (x + 34, y - 96), (x + 34, y - 36), (x + 62, y - 22), (x + 62, y), (x, y)], hexc("#A87A4A"), hexc("#3A2412"), (x, 0), (x + 60, 0), k=.09, w=2)
                        for j in range(3):
                            line(c, [(x + 18, y - 80 + 16 * j), (x + 36, y - 76 + 16 * j)], hexc("#F0E0C0"), 3)
                    else:
                        col = hexc(("#8A3A34", "#3A5A7A", "#C8A868", "#4A6A4A")[k])
                        form(c, [(x, y - 70), (x + 66, y - 70), (x + 66, y), (x, y)], mix(col, (1, 1, 1), .25), mix(col, (0, 0, 0), .5), (x, y - 70), (x + 66, y), k=.005, w=2)
                        c.rectangle(x + 14, y - 50, 38, 20)
                        rgba(c, hexc("#F4ECD8"))
                        c.fill()
                c.rectangle(x0 - 10, y, 340, 18)
                rgba(c, hexc("#8A5C36"))
                c.fill()
        c.rectangle(-200, 1130, W + 400, H)
        rgba(c, hexc("#1E120A"))
        c.fill()
    fg.stamp(ctx, fg.cached("london", base))
    for k in range(40):                                        # rain outside
        q = (t * 1.7 + rnd(k, 1)) % 1
        x, y = 340 + 400 * rnd(k, 2), lerp(246, 690, q)
        line(ctx, [(x, y), (x - 5, y + 22)], hexc("#E8F0FA"), 2.4, .5)
    glow(ctx, 540, 200, 560, hexc("#FFCF80"), .45)


def counter(ctx, y):
    form(ctx, [(-120, y), (W + 120, y), (W + 220, y + 130), (-220, y + 130)], hexc("#C08A50"), hexc("#7A4A24"), (0, y), (0, y + 130), k=.003, w=3)
    form(ctx, [(-220, y + 130), (W + 220, y + 130), (W + 220, H + 100), (-220, H + 100)], hexc("#6A4020"), hexc("#180C06"), (0, y + 130), (0, H), k=.003, w=3)
    for k in range(5):
        x = 20 + 220 * k
        form(ctx, [(x, y + 180), (x + 180, y + 180), (x + 180, y + 560), (x, y + 560)], hexc("#7A4A26"), hexc("#3A2010"), (x, y + 180), (x + 180, y + 560), k=.004, w=3)


def order_sheet(ctx, x, y, s, ang, kind):
    """Order form with a small flag and the country's name."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    soft(ctx, 8, 12, 160, 110, (0, 0, 0), .5)
    form(ctx, [(-130, -90), (130, -90), (132, 92), (-128, 92)], hexc("#FFFBEE"), hexc("#E0D2AC"), (-130, -90), (130, 90), k=.004, w=2)
    if kind == "india":
        for k, c in enumerate(("#FF8F1F", "#FFFFFF", "#128A2E")):
            ctx.rectangle(-112, -74 + 14 * k, 66, 14)
            rgba(ctx, hexc(c))
            ctx.fill()
        circle(ctx, -79, -53, 5, hexc("#12308A"))
    else:
        ctx.rectangle(-112, -74, 66, 42)
        rgba(ctx, hexc("#0E6A3A"))
        ctx.fill()
        ctx.rectangle(-112, -74, 16, 42)
        rgba(ctx, (1, 1, 1))
        ctx.fill()
        circle(ctx, -70, -53, 12, (1, 1, 1))
        circle(ctx, -66, -56, 10.5, hexc("#0E6A3A"))
        fg.star(ctx, -62, -59, 5, (1, 1, 1))
    ctx.rectangle(-112, -74, 66, 42)
    stroke(ctx, hexc("#3A342C"), 1.6)
    text(ctx, "INDIA" if kind == "india" else "PAKISTAN", 40, -52, 34, hexc("#2A2420"), font=CAPTION_FONT, bold=False)
    for k in range(5):
        line(ctx, [(-112, -10 + 19 * k), (60 - 30 * rnd(k, 2), -10 + 19 * k)], hexc("#4A443A"), 5, .7)
        line(ctx, [(84, -10 + 19 * k), (112, -10 + 19 * k)], hexc("#4A443A"), 5, .7)
    ctx.restore()


def calendar(ctx, x, y, s, ring):
    """Wall calendar of April 1984; ring 0..1 draws the red circle round the 13th."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    soft(ctx, 14, 24, 330, 360, (0, 0, 0), .55)
    form(ctx, [(-270, -300), (270, -300), (274, 310), (-266, 312)], hexc("#FFFDF4"), hexc("#E4D8B8"), (-270, -300), (270, 310), k=.003, w=3)
    form(ctx, [(-270, -300), (270, -300), (270, -190), (-270, -190)], hexc("#E0483A"), hexc("#8A1A16"), (0, -300), (0, -190), k=.003, w=2)
    for k in range(9):
        line(ctx, [(-232 + 58 * k, -318), (-232 + 58 * k, -284)], hexc("#3A3A42"), 9)
    text(ctx, "APRIL 1984", 0, -240, 74, (1, 1, 1), font=CAPTION_FONT, bold=False)
    for k, c in enumerate("SMTWTFS"):
        text(ctx, c, -222 + 74 * k, -154, 36, hexc("#B02A22" if k == 0 else "#5A5448"), font=CAPTION_FONT, bold=False)
    for n in range(1, 31):                                     # 1 April 1984 was a Sunday
        c_, r_ = (n - 1) % 7, (n - 1) // 7
        big = n == 13
        text(ctx, str(n), -222 + 74 * c_, -92 + 82 * r_, 58 if big else 46, hexc("#C0281E" if c_ == 0 or big else "#2A2620"), font=CAPTION_FONT, bold=False)
    if ring > 0:
        cx, cy = -222 + 74 * 5, -92 + 82
        pts = [(cx + (48 + 3 * math.sin(j * .5)) * math.cos(-1.9 + j * math.tau * 1.08 / 40), cy + (40 + 2 * math.cos(j)) * math.sin(-1.9 + j * math.tau * 1.08 / 40))
               for j in range(int(40 * ring) + 1)]
        if len(pts) > 1:
            line(ctx, pts, hexc("#D8201A"), 10)
    ctx.restore()


def climber_back(ctx, x, y, s, t, flip=False):
    """A climber seen from behind: plain hood and a rucksack with a rolled mat."""
    cl = fg.PARKA_K

    def back():
        form(ctx, [(-72, -700), (-80, -800), (-62, -874), (0, -902), (62, -874), (80, -800), (72, -700), (0, -676)], cl[0], cl[2], (-70, -890), (80, -700), k=.17, w=2.4,
             blobs=[(-24, -840, 36, 34, (1, 1, .9), .35)])
        line(ctx, [(0, -898), (4, -690)], cl[2], 3, .6)
        form(ctx, [(-78, -680), (78, -680), (88, -600), (82, -440), (-82, -440), (-88, -600)], hexc("#5E7A4A"), hexc("#1E2A16"), (-80, -680), (84, -440), k=.10, w=2.4)
        form(ctx, [(-74, -672), (74, -672), (70, -590), (0, -576), (-70, -590)], hexc("#7A9A5E"), hexc("#34482A"), (-70, -672), (70, -590), k=.10, w=2)
        for d in (-1, 1):
            line(ctx, [(d * 34, -670), (d * 34, -448)], hexc("#2A1E12"), 9)
            rrect(ctx, d * 34 - 9, -570, 18, 20, 3)
            rgba(ctx, fg.GOLD)
            ctx.fill()
        tube(ctx, [(-92, -694), (92, -694)], [21, 21], (hexc("#E0905A"), hexc("#B0562A"), hexc("#4A1E0C")), 9, 2)
    contact(ctx, x, y, 130 * s, .35)
    person(ctx, x, y, s, t, "snow_pak", "stand", flip=flip, front=back)


# ============================================================ scenes

class Order(Cued):
    def beats(self, d):
        return {"k": max(1.0, self.cue("SIACHEN", d * .22) + .35), "r": max(2.2, self.cue("WAHIN", d * .68) - .05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.04, "boom"), (b["k"], "soft_thud"), (b["r"], "thud"), (b["r"] + .45, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["k"]:                                         # the prize, the race and its end in one picture
            u = clamp(t / b["k"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, ease_in_out(u)), 600, 760)
            hm.glacier(ctx, t, "dawn")
            glow(ctx, 640, 640, 420, hexc("#FFF0C0"), .7)
            flag(ctx, 400, 1150, t, "india", 2.1, 350)
            for x, w in ((285, "snow"), (940, "snow2")):
                contact(ctx, x, 1180, 80, .35)
                person(ctx, x, 1180, .56, t + x, w, "guard", "firm")
            for x, y, s, fl in ((190, 1830, 1.02, False), (900, 1880, 1.06, True)):   # climbers below, seen from behind
                climber_back(ctx, x, y, s, t + x, fl)
            ctx.restore()
            hm.snowfall(ctx, t, 90)
        elif t < b["r"]:
            u = clamp((t - b["k"]) / (b["r"] - b["k"]))
            ctx.save()
            s = lerp(3.0, 3.35, ease_in_out(u))
            close_up(ctx, t, "pak_gen", "speak", s, 660, lambda c, q: office(c, q, True), tint="#06120C", shade_a=.35, talk=True, look=(.3, .1), pose="none")
            hx = 540 + 62 * s
            phone(ctx, hx, 660 + 26 * s, s * .78, -.10)
            p = fg.WHO["pak_gen"]
            ctx.save()
            ctx.translate(540, 660 + 800 * s)
            ctx.scale(s, s)
            fg.sleeve(ctx, p, (96, -676), (172, -590), (84, -752), "fist", 1, 1.1)
            fg.sleeve(ctx, p, (-88, -676), (-118, -560), (-108, -446), "relaxed", 1)
            ctx.restore()
            ctx.restore()
        else:
            u = clamp((t - b["r"]) / max(.6, d - b["r"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.14, ease_in_out(u)), 540, 760)
            shop(ctx, t)
            glow(ctx, 540, 720, 520, hexc("#FFE8B0"), .6)
            line(ctx, [(-100, 330), (W + 100, 330)], fg.GOLD_D, 19)
            line(ctx, [(-100, 327), (W + 100, 327)], fg.GOLD_L, 8)
            for x, s in ((150, 1.45), (930, 1.45), (540, 2.1)):
                parka(ctx, x, 330, s, .03 * math.sin(t * 2 + x))
            q = ease_out_back(clamp((t - b["r"] - .25) / .35))
            if q > 0:
                order_sheet(ctx, 540, 880, 1.65 * q, -.07, "pak")
            counter(ctx, 1190)
            ctx.restore()


class Dukaan(Cued):
    def beats(self, d):
        return {"b": self.cue("BHARAT", d * .32), "k": max(2.0, self.cue("KHABAR", d * .64) - .1)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["b"], "thud"), (b["k"], "dingdong"), (b["k"] + .7, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["k"]:
            u = clamp(t / b["k"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.16, ease_in_out(u)), 540, 900)
            shop(ctx, t)
            line(ctx, [(-100, 300), (W + 100, 300)], fg.GOLD_D, 17)
            line(ctx, [(-100, 297), (W + 100, 297)], fg.GOLD_L, 7)
            for x in (110, 970):
                parka(ctx, x, 300, 1.45, .03 * math.sin(t * 2 + x))
            lk = (-.7, .8) if t < b["b"] else (.7, .8)
            person(ctx, 540, 1680, 1.28, t, "tailor", "none", "speak" if t < b["b"] else "awe", look=lk, lit="#FFD890", lit_a=.25)
            line(ctx, [(474, 800), (470, 1080)], hexc("#FFD84A"), 15)      # tape measure round the neck
            line(ctx, [(606, 800), (612, 1060)], hexc("#FFD84A"), 15)
            for k in range(9):
                line(ctx, [(466, 820 + 28 * k), (476, 820 + 28 * k)], hexc("#3A2A10"), 3)
                line(ctx, [(604, 820 + 26 * k), (614, 820 + 26 * k)], hexc("#3A2A10"), 3)
            counter(ctx, 1080)
            p = fg.WHO["tailor"]
            fg.sleeve(ctx, p, (427, 815), (350, 990), (400, 1096), "relaxed", -1, 1.35)
            fg.sleeve(ctx, p, (653, 815), (730, 990), (680, 1096), "relaxed", 1, 1.35)
            order_sheet(ctx, 290, 1110, 1.25, -.06, "pak")
            q = ease_out_cubic(clamp((t - b["b"] + .2) / .35))
            if q > 0:
                order_sheet(ctx, lerp(1300, 800, q), 1110, 1.25, .05, "india")
            ctx.restore()
        else:
            u = clamp((t - b["k"]) / max(.7, d - b["k"]))
            s = lerp(3.0, 3.45, ease_in_out(u))
            close_up(ctx, t, "hoon", "awe" if u < .45 else "firm", s, 670, office, pose="none", look=(.2, .1))
            phone(ctx, 540 - 62 * s, 670 + 26 * s, s * .78, math.pi + .10)
            ctx.save()
            ctx.translate(540, 670 + 800 * s)
            ctx.scale(s, s)
            fg.sleeve(ctx, fg.WHO["hoon"], (-96, -676), (-172, -590), (-84, -752), "fist", -1, 1.1)
            fg.sleeve(ctx, fg.WHO["hoon"], (88, -676), (118, -560), (108, -446), "relaxed", -1)
            ctx.restore()


class Din(Cued):
    def beats(self, d):
        return {"b": max(.9, self.cue("BAISAKHI", d * .3) - .25), "s": max(2.0, self.cue("TAAKI", d * .6) - .05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["b"], "whoosh"), (b["b"] + .35, "thud"), (b["s"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["b"]:
            u = clamp(t / b["b"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 420, 700)
            office(ctx, t)
            contact(ctx, 640, 1690, 150)
            person(ctx, 640, 1690, 1.18, t, "hoon", "point", "firm", flip=True, look=(.6, -.1))
            ctx.restore()
        elif t < b["s"]:
            u = clamp((t - b["b"]) / (b["s"] - b["b"]))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 690, 780)
            office(ctx, t)
            r = ease_in_out(clamp((t - b["b"] - .12) / .55))
            calendar(ctx, 540, 720, 1.42, r)
            a = -1.9 + math.tau * 1.08 * r
            px, py = 540 + 1.42 * (148 + 48 * math.cos(a)), 720 + 1.42 * (-10 + 40 * math.sin(a))
            line(ctx, [(px, py), (px + 60, py + 110)], hexc("#D8201A"), 20)
            line(ctx, [(px, py), (px + 10, py + 18)], hexc("#2A0806"), 12)
            ctx.save()
            ctx.translate(px + 66, py + 170)
            ctx.scale(2.4, 2.4)
            fg.sleeve(ctx, fg.WHO["hoon"], (170, 330), (78, 190), (0, 0), "fist", -1, 1.05)
            ctx.restore()
            ctx.restore()
        else:
            u = clamp((t - b["s"]) / max(.6, d - b["s"]))
            close_up(ctx, t, "hoon", "smile" if u > .35 else "firm", lerp(3.7, 4.2, ease_in_out(u)), 720, office, look=(.5 * math.sin(t * 1.5), .1), lit="#FFD090", lit_a=.25)


class Udaan(Cued):
    def beats(self, d):
        return {"j": max(1.4, self.cue("JAWAN", d * .42) - .1)}

    def events(self, d):
        j = self.beats(d)["j"]
        return [(0.05, "whoosh"), (0.55, "whoosh"), (j, "whoosh"), (j + .55, "soft_thud"), (j + 1.15, "soft_thud")]

    def draw(self, ctx, t, d):
        n = self.beats(d)["j"]
        if t < n:
            u = clamp(t / n)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 760)
            hm.glacier(ctx, t, "dawn")
            hm.cheetah(ctx, lerp(720, 900, u), 420, .42, t + 1, tilt=.05)
            hm.cheetah(ctx, lerp(120, 420, u), 560, .62, t + 2, tilt=.06)
            hm.cheetah(ctx, lerp(380, 700, ease_in_out(u)), 860 + 10 * math.sin(t * 3), 1.42, t, tilt=.07 + .01 * math.sin(t * 4))
            soft(ctx, lerp(380, 700, u), 1330, 420, 60, hexc("#3A4470"), .4)
            ctx.restore()
            hm.snowfall(ctx, t, 70)
        else:
            u = clamp((t - n) / max(.8, d - n))
            ctx.save()
            camera(ctx, lerp(1.06, 1.0, ease_in_out(u)), 540, 800)
            hm.glacier(ctx, t, "dawn")
            hx, hy = 620 + 8 * math.sin(t * 2), 520 + 10 * math.sin(t * 3)
            hm.cheetah(ctx, hx, hy, 1.5, t, tilt=.02 * math.sin(t * 2))
            for k in range(22):                                # snow blown out by the rotor
                q = (t * 1.1 + k / 22) % 1
                dr = 1 if k % 2 else -1
                soft(ctx, 540 + dr * (80 + 640 * q), 1220 - 120 * q * rnd(k, 2), 130 + 130 * q, 50 + 60 * q, (1, 1, 1), .62 * (1 - q))
            for k, (x, w, at_) in enumerate(((250, "snow2", -.6), (830, "snow", .05), (500, "snow", .6))):
                q = clamp((t - n - at_) / .55)
                gy = (1430, 1470, 1620)[k]
                s = (.80, .86, 1.06)[k]
                if q <= 0:
                    continue
                y = lerp(hy + 150 + 940 * s * .5, gy, q * q)
                xx = lerp(hx - 20, x, q)
                contact(ctx, x, gy, 120 * s * q, .4)
                person(ctx, xx, y, s, t + k, w, "cheer" if q < 1 else "guard", "strain" if q < 1 else "firm")
                if 1 <= q and t - n - at_ < 1.0:
                    z = (t - n - at_ - .55) / .45
                    for j in range(10):
                        an = math.pi * (1 + j / 9)
                        soft(ctx, x + 170 * z * math.cos(an), gy + 90 * z * math.sin(an), 34, 26, (1, 1, 1), .9 * (1 - z))
            ctx.restore()
            hm.snowfall(ctx, t, 120, 500, seed=2)


class Tiranga(Cued):
    def beats(self, d):
        return {"p": max(1.2, self.cue("PAHUNCHE", d * .38) - .15), "u": max(1.9, self.cue("UPAR", d * .56) - .02)}

    def events(self, d):
        b = self.beats(d)
        return [(.15, "soft_thud"), (.6, "soft_thud"), (b["p"], "thud"), (b["u"], "boom"), (b["u"] + .12, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["p"]:                                         # the climb
            u = clamp(t / b["p"])
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 900)
            hm.glacier(ctx, t, "storm")
            for k, (x, y, s) in enumerate(((820, 1290, .58), (600, 1430, .80), (300, 1640, 1.10))):
                xx, yy = x + 50 * u, y - 24 * u
                contact(ctx, xx, yy, 130 * s, .35)
                tube(ctx, [(xx + 150 * s, yy - 560 * s), (xx + 168 * s, yy)], [7 * s, 5 * s], (hexc("#D8A868"), hexc("#8A5A2A"), hexc("#3A2410")), 5, 1)
                person(ctx, xx, yy, s, t + k * .4, "snow_pak", "stand", "strain", walk=True, look=(.5, -.2))
            ctx.restore()
            hm.snowfall(ctx, t, 170, 620)
        elif t < b["u"]:
            u = clamp((t - b["p"]) / (b["u"] - b["p"]))
            close_up(ctx, t, "snow_pak", "awe" if u > .3 else "strain", lerp(3.3, 3.9, ease_in_out(u)), 720, lambda c, q: hm.glacier(c, q, "storm"), tint="#101A2A", shade_a=.25,
                     warm="#DCE8F4", look=(0, lerp(.2, -1, ease_in_out(clamp(u * 2)))))
            hm.snowfall(ctx, t, 110, 500, seed=3)
        else:
            u = clamp((t - b["u"]) / max(.9, d - b["u"]))
            ctx.save()
            camera(ctx, lerp(1.16, 1.0, ease_in_out(u)), 560, 560)
            hm.glacier(ctx, t, "dawn", 1120)
            for k in range(16):
                an = -math.pi + k * math.pi / 15 + .02 * math.sin(t)
                ctx.move_to(250, 620)
                ctx.line_to(250 + 1600 * math.cos(an - .03), 620 + 1600 * math.sin(an - .03))
                ctx.line_to(250 + 1600 * math.cos(an + .03), 620 + 1600 * math.sin(an + .03))
                ctx.close_path()
                rgba(ctx, (1, .95, .78), .15)
                ctx.fill()
            glow(ctx, 660, 420, 520, hexc("#FFF2C8"), .7)
            flag(ctx, 460, 1420, t, "india", 3.0, 385)
            for x, y, s, w in ((210, 1500, .92, "snow2"), (880, 1500, .92, "snow"), (560, 1640, 1.10, "snow")):
                contact(ctx, x, y, 140 * s, .4)
                person(ctx, x, y, s, t + x, w, "salute", "smile" if w == "snow2" else "calm", lit="#FFE0A8", lit_a=.3)
            ctx.restore()
            hm.snowfall(ctx, t, 60)
            flash(ctx, t, b["u"], (1, 1, .9), .6, .28)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Order().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"order": Order, "dukaan": Dukaan, "din": Din, "udaan": Udaan, "tiranga": Tiranga}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "1984: London Ki Dukaan Se Khula Siachen Ka Raaz #shorts",
        "Operation Meghdoot: Pakistan Ki Ek Galti Aur Siachen Hamara #shorts",
        "4 Din Pehle... Siachen Par Tiranga Kaise Pahuncha? #shorts",
    ],
    "title": "1984: London Ki Dukaan Se Khula Siachen Ka Raaz #shorts",
    "thumb_text": "4 DIN PEHLE",
    "queries": ["operation meghdoot", "siachen glacier", "siachen 1984"],
    "description": (
        "Operation Meghdoot, 13 April 1984. Siachen glacier ki race ek London ki dukaan se palti: 1983 mein Pakistan ne barf "
        "ke kapde usi supplier se mangwaye jo Indian Army ko bhi saamaan deta tha. Bharat ko khabar mil gayi. Lt Gen P N Hoon "
        "ne Baisakhi ka din chuna, kyunki us din kisi ko hamle ka shak nahi hota. Cheetah helicopter se jawan Bilafond La ke "
        "paas utre, aur 17 April ko jab Pakistani dal Saltoro ridge pahuncha, tab tak darron par Bharat tha.\n\n"
        "Note: London wali khabar ke saath Indian intelligence ki aur bhi reports thi. Ye kahani public sources par aadharit hai.\n\n"
        "Siachen kisne jeeta: khabar laane walon ne, ya barf mein utarne wale jawano ne? Comment mein likho.\n\n"
        "Sources: Operation Meghdoot aur Siachen conflict (Wikipedia), The Tribune, USI of India.\n\n"
        "#Shorts #OperationMeghdoot #Siachen #IndianArmy #RealityShift"
    ),
    "tags": ["operation meghdoot", "siachen glacier", "siachen 1984", "indian army", "bilafond la", "general hoon", "siachen history",
             "cheetah helicopter", "indian army story", "reality shift"],
    "hashtags": ["#Shorts", "#OperationMeghdoot", "#Siachen"],
    "pinned_comment": "Siachen ki asli jeet kiski thi: KHABAR laane walon ki, ya minus temperature mein utarne wale JAWANO ki? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    hm.glacier(ctx, 1.0, "dawn", 1150)
    glow(ctx, 560, 900, 620, hexc("#FFF0C0"), .7)
    flag(ctx, 560, 1300, .4, "india", 2.6, 280)
    person(ctx, 300, 1960 + 560, 2.0, 1.0, "snow2", "guard", "firm", lit="#FFE0A8", lit_a=.3)
    person(ctx, 800, 2060 + 560, 2.0, 1.0, "snow_pak", "behind", "fear", look=(-.5, -.8))
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .03, .05, .14, 1)
    g.add_color_stop_rgba(.7, .03, .05, .14, .8)
    g.add_color_stop_rgba(1, .03, .05, .14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    text(ctx, "4 DIN PEHLE", 540, 220, 215, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=26)
    text(ctx, "SIACHEN KA RAAZ", 540, 420, 130, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.meghdoot_1984")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
