"""Reality Shift Short - "Chhe minute ya do minute: BrahMos vs Zircon" (~21 s, 6 scenes / 12 shots). 16 December.

Story-first: the viewer stands on a warship and the missile is coming. The fight is told in minutes, not in a spec table.

Facts and arithmetic (see SOURCES): BrahMos cruises at about Mach 2.8, up to 290 km in the classic version, and comes in
as low as about 5-10 m over the waves. At cruise height (sound about 0.3 km/s) that is about 0.84 km/s, so 290 km takes
about 345 s, "karib 6 minute". Russia claims Mach 8-9 for Zircon (2.4 km/s: about 2 minutes); analysts put its sustained
speed near Mach 5.5-6, so the line says "Russia ka daava". Ukraine says it has intercepted Zircons (its own claim).
India: DRDO ran an actively cooled full-scale scramjet COMBUSTOR on the ground for over 1,200 s (20 min) on 9 May 2026.

Usage:
  python make.py brahmos_vs_zircon --check | --preview | --kiki-export
  python make.py brahmos_vs_zircon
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
from core.figures import camera, flash, form, mix, person, smooth, soft, sparks, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "BRAHMOS VS ZIRCON 6 MINUTE YA 2 MINUTE WARSHIP"
OUTPUTS = {"edge": "brahmos_vs_zircon_short.mp4", "files": "brahmos_vs_zircon_short.mp4"}
LEGO = {"header": "clean", "caption": "plain", "transition": "fade", "palette": "glacier", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.30
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 112
MUSIC_STYLE = "pulse"
MUSIC_VOLUME = 0.15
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
VIOLET = hexc("#D9A6FF")
FIRE = hexc("#FF7A1E")

SOURCES = [
    "BrahMos Aerospace: about Mach 2.8, up to 290 km, terminal height as low as 5 m - https://brahmos.com/page/brahmos-missile",
    "CSIS Missile Threat, BrahMos: Mach 2.0-2.8 - https://missilethreat.csis.org/missile/brahmos/",
    "3M22 Zircon (Wikipedia): Mach 9 claimed, Mach 5.5-6 sustained per analysts, Ukrainian interception claims - "
    "https://en.wikipedia.org/wiki/3M22_Zircon",
    "RUSI: how much of a threat is Zircon - https://rusi.org/explore-our-research/publications/commentary/"
    "zircon-how-much-threat-does-russias-hypersonic-missile-pose",
    "News On AIR: DRDO long-duration full-scale scramjet combustor test, over 1,200 s - https://www.newsonair.gov.in/"
    "drdo-successfully-conducts-long-duration-scramjet-combustor-test-in-hyderabad/",
]

SPEC = [
    {
        "key": "jahaz", "accent": SAFFRON, "text": "",
        "visual": "BrahMos races low over the sea towards a warship; close-up: the captain in red alarm light",
        "vo": [("hook", [("सोचो तुम जंगी जहाज पर हो,", "SOCHO TUM JUNGI JAHAAZ PAR HO,"), ("और ब्रह्मोस", "AUR BRAHMOS"), ("आ रही है।", "AA RAHI HAI.")])],
    },
    {
        "key": "chhe", "accent": GOLD, "text": "",
        "visual": "Launch far away at dusk in a column of fire; on the bridge the countdown shows six minutes",
        "vo": [("tell", [("वो तीन सौ किलोमीटर", "VO TEEN SAU KILOMETER"), ("दूर है,", "DOOR HAI,"),
                         ("तो तुम्हारे पास", "TO TUMHARE PAAS"), ("छह मिनट हैं।", "CHHAH MINUTE HAIN.")])],
    },
    {
        "key": "lehar", "accent": SKY, "text": "",
        "visual": "The missile skims the wave tops; through the bridge window a spark appears and grows",
        "vo": [("build", [("वो लहरों को", "VO LEHRON KO"), ("छूकर आती है,", "CHHOOKAR AATI HAI,"),
                          ("तो आखिरी पल में", "TO AAKHIRI PAL MEIN"), ("दिखती है।", "DIKHTI HAI.")])],
    },
    {
        "key": "zircon", "accent": VIOLET, "text": "",
        "visual": "Edge of space: Zircon in a sheath of plasma; the countdown jumps to two minutes",
        "vo": [("punch", [("रूस का दावा मानो,", "RUSSIA KA DAAVA MAANO,"), ("तो जिरकॉन में", "TO ZIRCON MEIN"),
                          ("सिर्फ दो मिनट मिलेंगे।", "SIRF DO MINUTE MILENGE.")])],
    },
    {
        "key": "giri", "accent": SKY, "text": "",
        "visual": "Night city: an interceptor climbs and meets the streak in a flash",
        "vo": [("tell", [("पर यूक्रेन कहता है,", "PAR UKRAINE KEHTA HAI,"), ("कि उसने जिरकॉन भी", "KI USNE ZIRCON BHI"),
                         ("गिराई है।", "GIRAAYI HAI.")])],
    },
    {
        "key": "bharat", "accent": GREEN, "text": "",
        "visual": "An Indian test cell: the scramjet combustor burns; close-up: the engineer smiles; loop",
        "vo": [("punch", [("और भारत ऐसा ही इंजन,", "AUR BHARAT AISA HI ENGINE,"), ("बीस मिनट चलाकर", "BEES MINUTE CHALAKAR"),
                          ("दिखा चुका है।", "DIKHA CHUKA HAI.")])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "BRAHMOS": SAFFRON, "JAHAAZ": SKY, "CHHAH": GOLD, "MINUTE": GOLD, "LEHRON": SKY, "AAKHIRI": RED, "PAL": RED, "RUSSIA": RED,
    "ZIRCON": VIOLET, "DO": RED, "SIRF": RED, "UKRAINE": SKY, "GIRAAYI": GREEN, "BHARAT": SAFFRON, "BEES": GREEN, "ENGINE": GREEN,
}


# ============================================================ sea and sky

SEAS = {   # sky stops, sun, cloud light / shade, water far / mid / near, glitter
    "dusk": (((0, "#14183C"), (.16, "#3E2C62"), (.30, "#A8485A"), (.40, "#F08A4A"), (.46, "#FFD084"), (1, "#FFD084")), (760, 830), ("#FFB888", "#6A3A5E"),
             ("#D88A5A", "#3E3A5E", "#0A1226"), "#FFDCA0"),
    "day": (((0, "#1E5A9A"), (.2, "#4E92C8"), (.38, "#B8DCEC"), (.46, "#F4F4E4"), (1, "#F4F4E4")), (300, 420), ("#FFFFFF", "#A8BCD4"),
            ("#8AC0D0", "#1E6A94", "#06263E"), "#FFFFFF"),
}


def sea(ctx, t, mood="dusk", hy=880, speed=0.0):
    """Painted sea to the bottom edge: rows of lit waves, bigger and faster towards the viewer."""
    sky, sun, cl, wa, gl = SEAS[mood]
    far, mid, near = (hexc(c) for c in wa)

    def base(c):
        vgrad(c, sky)
        glow(c, *sun, 560, hexc("#FFE8B0"), .8)
        circle(c, *sun, 84, hexc("#FFF8DC"))
        for k, (x, y, s) in enumerate(((180, 330, 1.2), (880, 240, 1.4), (500, 480, 1.0), (1000, 560, .9), (70, 620, .9))):
            fg.cloud(c, x, y, s, hexc(cl[0]), hexc(cl[1]), k)
    fg.stamp(ctx, fg.cached(("sky", mood), base))
    g = cairo.LinearGradient(0, hy, 0, H)
    for at, c in ((0, far), (.22, mid), (1, near)):
        g.add_color_stop_rgb(at, *c)
    ctx.rectangle(-200, hy, W + 400, H)
    ctx.set_source(g)
    ctx.fill()
    for k in range(36):                                        # sun glitter
        u = (k / 36) ** 1.6
        y = hy + 6 + 560 * u
        w = (20 + 120 * u) * (.5 + .5 * math.sin(t * 4 + k * 2.3))
        line(ctx, [(sun[0] - w + 30 * math.sin(k), y), (sun[0] + w + 30 * math.sin(k), y)], hexc(gl), 2 + 5 * u, .55 * (1 - u))
    n = 13
    for r in range(n):                                         # rolling waves
        u = (r / (n - 1)) ** 1.7
        y, amp, ln = hy + 16 + (H - hy) * u, 3 + 30 * u, 90 + 330 * u
        ph = t * (1.2 + speed * (1 + 4 * u)) + r * 1.9
        col = mix(mix(far, mid, min(1, u * 4)), near, max(0, u * 1.25 - .25))
        pts = [(x, y - amp * (math.sin(x / ln * math.tau + ph) + .4 * math.sin(x / ln * 2.3 * math.tau - ph * .7))) for x in range(-200, W + 221, 20)]
        ctx.move_to(-200, H + 200)
        for p in pts:
            ctx.line_to(*p)
        ctx.line_to(W + 200, H + 200)
        ctx.close_path()
        g = cairo.LinearGradient(0, y - amp * 1.4, 0, y + 50 + 200 * u)
        g.add_color_stop_rgba(0, *mix(col, hexc(gl), .38), 1)
        g.add_color_stop_rgba(.3, *col, 1)
        g.add_color_stop_rgba(1, *mix(col, near, .6), 1)
        ctx.set_source(g)
        ctx.fill()
        line(ctx, pts, mix(col, hexc(gl), .7), 1.2 + 3 * u, .6)
        for k in range(5):                                     # foam on the crests
            x = (rnd(k, r) * (W + 400) - ph * ln * .16) % (W + 400) - 200
            yy = y - amp * (math.sin(x / ln * math.tau + ph) + .4 * math.sin(x / ln * 2.3 * math.tau - ph * .7))
            soft(ctx, x, yy + 3, 22 + 60 * u, 4 + 8 * u, (1, 1, 1), .5)


def missile(ctx, x, y, s, ang, t, kind="brahmos", fire=1.0, plume=1.0):
    """Side view, nose along +x. brahmos: long white-grey body, pointed intake nose, clipped wings. zircon: dark wedge."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if fire > 0:
        fl = 1 + .12 * math.sin(t * 47)
        glow(ctx, -330, 0, 260 * fl, FIRE, .75 * fire)
        for ln, w, c in ((330, 34, "#FF5A12"), (240, 25, "#FFA52A"), (150, 16, "#FFF0B0")):
            ln *= fl * plume
            ctx.move_to(-296, -w)
            ctx.curve_to(-296 - ln * .4, -w * 1.2, -296 - ln * .7, -w * .4, -296 - ln, 4 * math.sin(t * 60))
            ctx.curve_to(-296 - ln * .7, w * .4, -296 - ln * .4, w * 1.2, -296, w)
            ctx.close_path()
            rgba(ctx, hexc(c), .9 * fire)
            ctx.fill()
    if kind == "brahmos":
        l, b, d = hexc("#FFFFFF"), hexc("#B8C0CC"), hexc("#3E4656")
        for dy, sg in ((-1, -1), (1, 1)):                      # tail fins and wings behind/below
            form(ctx, [(-290, 24 * sg), (-200, 26 * sg), (-236, 96 * sg), (-284, 96 * sg)], mix(b, l, .3), d, (-250, 20 * sg), (-250, 100 * sg), k=.02, w=2)
            form(ctx, [(-60, 26 * sg), (90, 28 * sg), (16, 104 * sg), (-40, 104 * sg)], mix(b, l, .3), d, (0, 20 * sg), (0, 110 * sg), k=.02, w=2)
        form(ctx, [(-300, -32), (-100, -36), (170, -35), (236, -28), (236, 28), (170, 35), (-100, 36), (-300, 32)], l, d, (0, -38), (0, 40), k=.05, w=2.2,
             blobs=[(0, -16, 300, 9, (1, 1, 1), .9), (0, 30, 320, 12, (0, 0, 0), .4)])
        form(ctx, [(232, -20), (270, -14), (330, 0), (270, 14), (232, 20)], hexc("#8A94A4"), hexc("#2A303C"), (0, -20), (0, 20), k=.05, w=2)
        form(ctx, [(206, -33), (240, -29), (240, 29), (206, 33)], hexc("#5A6270"), hexc("#14181E"), (0, -33), (0, 33), k=.04, w=2)
        for x0, c in ((120, "#FF8F1F"), (136, "#FFFFFF"), (152, "#128A2E")):
            ctx.rectangle(x0, -34.5, 15, 69)
            rgba(ctx, hexc(c), .85)
            ctx.fill()
        for xx in (-210, -120, 60):
            line(ctx, [(xx, -34), (xx, 34)], d, 2, .5)
        text(ctx, "BRAHMOS", -30, 1, 34, hexc("#2A303C"), bold=True)
    else:
        l, b, d = hexc("#8A8E9C"), hexc("#3E4250"), hexc("#0E1018")
        for sg in (-1, 1):
            form(ctx, [(-280, 20 * sg), (-190, 24 * sg), (-250, 84 * sg), (-290, 84 * sg)], b, d, (0, 20 * sg), (0, 84 * sg), k=.02, w=2)
        form(ctx, [(-300, -30), (60, -34), (210, -20), (340, 4), (300, 14), (150, 34), (-300, 32)], l, d, (0, -34), (0, 36), k=.05, w=2.2,
             blobs=[(40, -18, 260, 8, (1, .9, 1), .7)])
        form(ctx, [(-30, 32), (150, 32), (110, 54), (-60, 54)], b, d, (0, 30), (0, 56), k=.03, w=2)
        line(ctx, [(-160, -32), (-160, 32)], d, 2, .6)
    ctx.restore()


def warship(ctx, x, y, s, t, flip=False, dark=0.0):
    """Grey destroyer, bow to the right; waterline at y."""
    ctx.save()
    ctx.translate(x, y + 5 * math.sin(t * 1.3))
    ctx.rotate(.008 * math.sin(t * 1.1))
    ctx.scale(-s if flip else s, s)
    l, b, d = (mix(hexc(c), hexc("#141A2C"), dark) for c in ("#D8E0EA", "#8A96A8", "#3A4456"))

    def box_(x0, y0, x1, y1, sl=0):
        form(ctx, [(x0 + sl, y0), (x1 - sl, y0), (x1, y1), (x0, y1)], mix(b, l, .55), mix(b, d, .5), (x0, y0), (x1, y1), k=.01, w=2)
    box_(-190, -190, 40, -96, 14)                              # superstructure
    box_(-110, -260, 10, -186, 16)
    box_(-330, -150, -220, -96, 8)
    box_(-70, -330, -20, -256, 10)
    for k in range(9):
        ctx.rectangle(-94 + 11 * k, -240, 8, 13)
        rgba(ctx, hexc("#FFE0A0") if k % 3 else hexc("#1A2230"))
        ctx.fill()
    line(ctx, [(-45, -330), (-45, -440)], d, 8)
    for yy, w in ((-360, 34), (-392, 26), (-420, 16)):
        line(ctx, [(-45 - w, yy), (-45 + w, yy)], d, 5)
    a = t * 2.4
    line(ctx, [(-45 - 36 * math.cos(a), -448), (-45 + 36 * math.cos(a), -448)], l, 14)
    circle(ctx, -280, -174, 26, l)
    circle(ctx, -274, -170, 22, b)
    box_(-170, -230, -126, -186, 4)                            # funnel
    box_(120, -136, 190, -96, 12)                              # gun turret
    line(ctx, [(182, -122), (292, -138)], d, 10)
    line(ctx, [(182, -124), (292, -140)], l, 3)
    form(ctx, [(-400, -98), (330, -98), (470, -122), (400, -40), (372, 26), (-372, 26), (-396, -30)], l, d, (0, -110), (0, 26), k=.03, w=2.4,
         blobs=[(60, -80, 380, 12, (1, 1, 1), .5), (0, 20, 420, 24, (0, 0, 0), .5)])
    for k in range(12):
        circle(ctx, -340 + 56 * k, -58, 5, d)
    line(ctx, [(-390, -8), (386, -8)], mix(hexc("#8A2A22"), hexc("#141A2C"), dark), 8)
    for k in range(9):                                         # bow wave
        soft(ctx, 380 - 94 * k, 26 + 5 * math.sin(t * 5 + k), 76, 13, (1, 1, 1), .75 - .06 * k)
    ctx.restore()


def spray(ctx, x, y, s, t, n=40, a=1.0):
    """Water torn up behind a low missile."""
    for k in range(n):
        q = (t * (1.1 + .5 * rnd(k, 1)) + rnd(k, 2)) % 1
        xx, yy = x - s * (30 + 620 * q), y - s * (90 * rnd(k, 3) + 60) * math.sin(math.pi * min(1, q * 1.3)) + s * 20
        soft(ctx, xx, yy, s * (24 + 80 * q), s * (16 + 42 * q), (1, 1, 1), a * .5 * (1 - q))


def streaks(ctx, t, n, c, a=.5, y0=0, y1=H, sp=2600):
    for k in range(n):
        y = lerp(y0, y1, rnd(k, 3))
        x = W + 400 - (t * sp * (.6 + .6 * rnd(k, 4)) + rnd(k, 5) * 2600) % (W + 900)
        line(ctx, [(x, y), (x + 120 + 240 * rnd(k, 6), y)], c, 2 + 3 * rnd(k, 7), a)


# ============================================================ the bridge

def bridge(ctx, t, alarm=0.0, outside=None):
    """Inside the warship: slanted windows on the sea, consoles with live screens, a red alarm lamp."""
    ctx.save()
    ctx.rectangle(-200, 250, W + 400, 520)
    ctx.clip()
    ctx.translate(0, -300 + 5 * math.sin(t * 1.2))
    sea(ctx, t, "dusk")
    if outside:
        outside()
    ctx.restore()

    def base(c):
        for y0, y1, a, b in ((-200, 262, "#0E141E", "#2E3A4A"), (740, 1010, "#46566A", "#1A222E")):
            g = cairo.LinearGradient(0, y0, 0, y1)
            g.add_color_stop_rgb(0, *hexc(a))
            g.add_color_stop_rgb(1, *hexc(b))
            c.rectangle(-200, y0, W + 400, y1 - y0)
            c.set_source(g)
            c.fill()
        for k in range(7):                                     # ceiling pipes and lamps
            line(c, [(-200, 30 + 30 * k), (W + 200, 24 + 30 * k)], hexc("#18202C" if k % 2 else "#3A4658"), 12)
        for x in (-30, 250, 540, 830, 1110):                   # window posts
            form(c, [(x - 20, 240), (x + 20, 240), (x + 28, 760), (x - 28, 760)], hexc("#5A6A80"), hexc("#18202C"), (x - 24, 0), (x + 28, 0), k=.01, w=3)
        line(c, [(-200, 250), (W + 200, 250)], hexc("#6A7A90"), 12)
        line(c, [(-200, 756), (W + 200, 756)], hexc("#7A8AA0"), 14)
        g = cairo.LinearGradient(0, 1000, 0, H)
        g.add_color_stop_rgb(0, *hexc("#2A3442"))
        g.add_color_stop_rgb(1, *hexc("#06090E"))
        c.rectangle(-200, 1000, W + 400, H)
        c.set_source(g)
        c.fill()
        form(c, [(-60, 1330), (W + 60, 1330), (W + 160, 1560), (-160, 1560)], hexc("#5A6A7E"), hexc("#1E2732"), (0, 1330), (0, 1560), k=.01, w=3)
        form(c, [(-160, 1556), (W + 160, 1556), (W + 100, 2000), (-100, 2000)], hexc("#2E3948"), hexc("#080B10"), (0, 1556), (0, 2000), k=.01, w=3)
        for k in range(34):
            x, y = 30 + 62 * (k % 17), 1500 + 26 * (k // 17)
            circle(c, x, y, 8, hexc(("#3DDC84", "#FFC83D", "#FF5A4A", "#8FD8FF")[(k * 7) % 4]), .9)
    fg.stamp(ctx, fg.cached("bridge", base))
    if alarm:
        k = alarm * (.5 + .5 * math.sin(t * 9))
        circle(ctx, 540, 178, 30, hexc("#FF3A2A"))
        glow(ctx, 540, 178, 700, hexc("#FF2A1A"), .65 * k)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("#FF2010"), .16 * k)
        ctx.fill()


def radar_screen(ctx, x, y, r, t, u, c):
    """Round scope; u 0..1 brings the contact from the rim to the centre."""
    circle(ctx, x, y, r * 1.14, hexc("#0A0E14"))
    circle(ctx, x, y, r * 1.08, hexc("#5A6A7E"))
    g = cairo.RadialGradient(x, y, 4, x, y, r)
    g.add_color_stop_rgb(0, *hexc("#0E4A3A"))
    g.add_color_stop_rgb(1, *hexc("#04140F"))
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()
    for k in (.33, .66, .98):
        ctx.new_sub_path()
        ctx.arc(x, y, r * k, 0, math.tau)
        stroke(ctx, hexc("#3DDC84"), 2.4, .5)
    line(ctx, [(x - r, y), (x + r, y)], hexc("#3DDC84"), 2, .35)
    line(ctx, [(x, y - r), (x, y + r)], hexc("#3DDC84"), 2, .35)
    for k in range(16):
        a = t * 3.4 - k * .06
        ctx.move_to(x, y)
        ctx.arc(x, y, r, a - .06, a)
        ctx.close_path()
        rgba(ctx, hexc("#5FFFA8"), .5 * (1 - k / 16))
        ctx.fill()
    a, q = -2.2, lerp(.92, .12, u)
    bx, by = x + r * q * math.cos(a), y + r * q * math.sin(a)
    line(ctx, [(x + r * .95 * math.cos(a), y + r * .95 * math.sin(a)), (bx, by)], c, 4, .5)
    glow(ctx, bx, by, 44, c, .9)
    circle(ctx, bx, by, 11 + 3 * math.sin(t * 12), c)
    circle(ctx, x, y, 9, hexc("#8FD8FF"))


def timer(ctx, x, y, s, label, c, t):
    """A console clock with big digits."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, 0, 330, c, .45)
    rrect(ctx, -226, -116, 452, 232, 24)
    rgba(ctx, hexc("#6A7A90"))
    ctx.fill()
    rrect(ctx, -210, -100, 420, 200, 16)
    rgba(ctx, hexc("#08090E"))
    ctx.fill()
    text(ctx, label, 0, 4, 176, c, font="Consolas", bold=True)
    ctx.restore()


def captain_close(ctx, t, mood, s, cy=700, alarm=1.0, outside=None, **kw):
    ctx.save()
    camera(ctx, 1.5, 540, 640)
    bridge(ctx, t, 0, outside)
    ctx.restore()
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc("#060A14"), .42)
    ctx.fill()
    k = .5 + .5 * math.sin(t * 9)
    glow(ctx, 260, cy - 120, 700, hexc("#FF3A2A"), (.25 + .4 * k) * alarm)
    person(ctx, 540, cy + 800 * s, s, t, "captain", full=False, mood=mood, lit="#FF5A3A" if alarm else "#A8D8FF", lit_a=.22 + .28 * k * alarm, **kw)


# ============================================================ scenes: two shots each

class Jahaz(Cued):
    def beats(self, d):
        return {"f": max(1.3, self.cue("BRAHMOS", d * .5) - .05)}

    def events(self, d):
        f = self.beats(d)["f"]
        return [(0.0, "whoosh"), (.05, "boom"), (f, "alarm")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        if t < f:
            u = clamp(t / f)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 900)
            sea(ctx, t, "dusk", speed=1.2)
            warship(ctx, 800, 960, .70, t, flip=True)
            x, y = lerp(430, 560, u), 1100 + 12 * math.sin(t * 7)
            soft(ctx, x - 60, y + 120, 420, 34, (0, 0, 0), .45)
            spray(ctx, x - 240, y + 120, 1.25, t, 46)
            missile(ctx, x, y, 1.12, -.035, t)
            streaks(ctx, t, 16, (1, 1, 1), .28, 700, 1500)
            ctx.restore()
        else:
            u = clamp((t - f) / max(.6, d - f))
            captain_close(ctx, t, "fear", lerp(3.9, 4.5, ease_in_out(u)), sweat=1)
            flash(ctx, t, f, hexc("#FF3A2A"), .5, .25)


class Chhe(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("TUMHARE", d * .5) - .05)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(.02, "boom"), (.15, "whoosh"), (c, "beep"), (c + .6, "beep")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / c)
            ctx.save()
            camera(ctx, lerp(1.10, 1.0, u), 540, 1200)
            sh = 7 * math.exp(-t * 2)
            ctx.translate(sh * math.sin(t * 60), sh * math.cos(t * 53))
            sea(ctx, t, "dusk")
            warship(ctx, 500, 1300, 1.12, t, dark=.25)
            y = lerp(900, 330, ease_in_out(u) ** 1.2)
            for k in range(44):                                # smoke column
                q = k / 44
                yy = lerp(y + 360, 1180, q)
                if yy < 1200:
                    r = (34 + 90 * q) * (1 + .12 * math.sin(k * 2 + t * 3))
                    lit = mix(hexc("#FFB060"), hexc("#B8A8B4"), min(1, q * 2.6 + .1))
                    soft(ctx, 700 + 34 * math.sin(k * 1.7 + t) * q, yy, r, r * .9, lit, .6)
            glow(ctx, 700, 1140, 330, FIRE, .6 * (1 - u))
            missile(ctx, 700, y, .86, -math.pi / 2, t, plume=1.4)
            ctx.restore()
            sparks(ctx, t, 34, hexc("#FFC060"), 1300, 500)
        else:
            u = clamp((t - c) / max(.6, d - c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, ease_in_out(u)), 540, 800)
            bridge(ctx, t, .5)
            person(ctx, 790, 2130, 1.62, t, "captain", "point", "strain", flip=True, look=(.6, .3), sweat=.6)
            radar_screen(ctx, 270, 1480, 226, t, u * .35, SAFFRON)
            timer(ctx, 300, 560, 1.0, "6:00" if u < .3 else f"5:{59 - int((u - .3) * 4):02d}", GOLD, t)
            ctx.restore()


class Lehar(Cued):
    def beats(self, d):
        return {"p": max(1.3, self.cue("AAKHIRI", d * .5) - .05)}

    def events(self, d):
        p = self.beats(d)["p"]
        return [(.0, "whoosh"), (.7, "whoosh"), (p, "alarm"), (d - .45, "boom")]

    def draw(self, ctx, t, d):
        p = self.beats(d)["p"]
        if t < p:
            u = clamp(t / p)
            ctx.save()
            camera(ctx, lerp(1.12, 1.0, u), 560, 1000)
            sea(ctx, t, "day", hy=800, speed=3.2)
            x, y = lerp(430, 590, u), 1010 + 16 * math.sin(t * 8)
            soft(ctx, x, y + 150, 460, 34, (0, 0, 0), .5)
            spray(ctx, x - 200, y + 150, 1.6, t * 1.5, 60)
            for k in range(3):                                 # shock cone at the nose
                q = 60 + 90 * k
                line(ctx, [(x + 360 - q, y - q * .95), (x + 372, y), (x + 360 - q, y + q * .95)], (1, 1, 1), 7 - 2 * k, .55 - .14 * k)
            missile(ctx, x, y, 1.18, -.02, t)
            for k in range(26):                                # drops on the lens side
                q = (t * 2.2 + rnd(k, 1)) % 1
                circle(ctx, lerp(W + 60, -60, q), 1150 + 520 * rnd(k, 2) - 160 * math.sin(math.pi * q), 4 + 9 * rnd(k, 3), (1, 1, 1), .75)
            streaks(ctx, t, 26, (1, 1, 1), .4, 500, 1700)
            ctx.restore()
        else:
            u = clamp((t - p) / max(.6, d - p))
            r = 5 + 130 * u ** 4

            def spark():
                glow(ctx, 396, 884 - r * .2, 60 + r * 4, hexc("#FFB040"), .95)
                circle(ctx, 396, 884 - r * .2, r, hexc("#FFF4D0"))
                soft(ctx, 396, 896, 60 + r * 3, 8 + r * .4, (1, 1, 1), .7)
            ctx.save()
            camera(ctx, lerp(1.0, 1.22, ease_in_out(u)), 440, 660)
            bridge(ctx, t, 1, spark)
            person(ctx, 790, 2080, 1.56, t, "captain", "point", "fear", flip=True, sweat=1, look=(.9, -.1))
            radar_screen(ctx, 300, 1440, 210, t, .5 + .5 * u, RED)
            ctx.restore()
            flash(ctx, t, d - .12, (1, .9, .7), .6, .5)


class Zircon(Cued):
    def beats(self, d):
        return {"s": max(1.3, self.cue("SIRF", d * .55) - .05)}

    def events(self, d):
        s = self.beats(d)["s"]
        return [(.0, "boom"), (.1, "whoosh"), (s, "thud"), (s + .25, "beep"), (s + .6, "beep")]

    def draw(self, ctx, t, d):
        s = self.beats(d)["s"]
        if t < s:
            u = clamp(t / s)
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, u), 540, 800)

            def space(c):
                vgrad(c, ((0, "#02030C"), (.35, "#0A1238"), (.52, "#1E4A9A"), (.60, "#8AD0FF"), (.63, "#2E6AA8"), (1, "#081830")))
                for k in range(170):
                    circle(c, rnd(k, 1) * W, rnd(k, 2) * 900, .8 + 2 * rnd(k, 3), (1, 1, 1), .3 + .7 * rnd(k, 4))
                for r_, col in ((2300, "#8AD8FF"), (2290, "#2E78B8"), (2276, "#123E6E")):   # the curve of the earth
                    circle(c, 540, 1180 + 2300, r_, hexc(col))
                soft(c, 540, 1180, 900, 60, hexc("#BFEAFF"), .6)
                for k in range(36):
                    soft(c, rnd(k, 8) * W, 1240 + 660 * rnd(k, 9), 90 + 130 * rnd(k, 10), 16 + 26 * rnd(k, 11), (1, 1, 1), .45)
            fg.stamp(ctx, fg.cached("space", space))
            x, y, a = lerp(470, 610, u), lerp(720, 800, u), .10
            for k in range(14):                                # plasma trail
                q = k / 14
                soft(ctx, x - 300 - 900 * q, y - 34 - 100 * q, 220, 70 * (1 - q * .7), hexc("#FF7AE0") if k % 2 else hexc("#8A6AFF"), .5 * (1 - q), a)
            missile(ctx, x, y, 1.18, a, t, "zircon", plume=1.7)
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(a)
            for k in range(6):                                 # glowing sheath round the nose
                w = 1 + .05 * math.sin(t * 31 + k)
                ctx.move_to(-260 - 60 * k, -(96 + 22 * k) * w)
                ctx.curve_to(160, -(88 + 16 * k) * w, 400 + 8 * k, -34, 424 + 9 * k, 6)
                ctx.curve_to(400 + 8 * k, 44, 160, (96 + 16 * k) * w, -260 - 60 * k, (104 + 22 * k) * w)
                stroke(ctx, hexc(("#FFFFFF", "#FFC0F0", "#FF8AE0", "#C07AFF", "#8A6AFF", "#5A5AFF")[k]), 11 - k, .65 - .09 * k)
            glow(ctx, 400, 6, 170, hexc("#FFD0F4"), .95)
            ctx.restore()
            streaks(ctx, t, 34, hexc("#D8C8FF"), .5, 200, 1500, 4200)
            ctx.restore()
        else:
            u = clamp((t - s) / max(.6, d - s))
            captain_close(ctx, t, "awe", lerp(3.2, 3.5, ease_in_out(u)), 830, sweat=1)
            timer(ctx, 540, 330, lerp(1.25, 1.36, ease_out_back(clamp(u * 3))), "2:00" if u < .35 else f"1:{59 - int((u - .35) * 4):02d}", RED, t)
            flash(ctx, t, s, hexc("#FF3A2A"), .6, .3)


class Giri(Cued):
    def beats(self, d):
        return {"h": max(1.2, self.cue("GIRAAYI", d * .72) - .05)}

    def events(self, d):
        return [(.1, "whoosh"), (self.beats(d)["h"], "boom")]

    def draw(self, ctx, t, d):
        h = self.beats(d)["h"]
        hx, hy = 600, 560

        def night(c):
            vgrad(c, ((0, "#050817"), (.35, "#121C44"), (.55, "#2E3A6A"), (.62, "#5A4A6A"), (1, "#0A0C18")))
            for k in range(120):
                circle(c, rnd(k, 1) * W, rnd(k, 2) * 900, .8 + 1.8 * rnd(k, 3), (1, 1, 1), .25 + .6 * rnd(k, 4))
            for lay, (y, col, win) in enumerate(((1180, "#26305A", .25), (1320, "#161C3A", .55), (1560, "#0A0E20", .9))):
                x, k = -120, 0
                while x < W + 120:
                    w, hh = 90 + 110 * rnd(k, lay), 130 + 260 * rnd(k, lay + 5)
                    rgba(c, hexc(col))
                    c.rectangle(x, y - hh, w + 1, H)
                    c.fill()
                    if k % 4 == 2:                             # a church dome
                        c.new_sub_path()
                        c.arc(x + w / 2, y - hh, w * .34, math.pi, 0)
                        c.fill()
                        line(c, [(x + w / 2, y - hh - w * .3), (x + w / 2, y - hh - w * .72)], hexc(col), 5)
                    for r_ in range(int(hh / 36)):
                        for q in range(int(w / 28)):
                            if rnd(k * 17 + r_, q + lay * 9) > .66:
                                c.rectangle(x + 10 + 28 * q, y - hh + 16 + 34 * r_, 11, 15)
                                rgba(c, hexc("#FFD080"), win * .7)
                                c.fill()
                    x += w
                    k += 1
        u = clamp(t / h)
        w = t - h
        sh = 16 * math.exp(-w * 3) if w > 0 else 0
        ctx.save()
        camera(ctx, lerp(1.0, 1.12, u) if w < 0 else lerp(1.16, 1.05, clamp(w / 1)), hx, 760)
        ctx.translate(sh * math.sin(t * 61), sh * math.cos(t * 57))
        fg.stamp(ctx, fg.cached("kyiv", night))
        for k, an in enumerate((-.35, .22)):                   # searchlights
            a = an + .10 * math.sin(t * .9 + k * 2)
            ctx.move_to(260 + 560 * k, 1300)
            ctx.line_to(260 + 560 * k + 1300 * math.sin(a - .05), 1300 - 1300 * math.cos(a - .05))
            ctx.line_to(260 + 560 * k + 1300 * math.sin(a + .05), 1300 - 1300 * math.cos(a + .05))
            ctx.close_path()
            rgba(ctx, hexc("#C8D8FF"), .12)
            ctx.fill()
        q = ease_in_out(u)
        ix, iy = lerp(160, hx, q), lerp(1330, hy, q ** .8)
        for k in range(40):                                    # interceptor smoke
            v = q * k / 40
            soft(ctx, lerp(160, hx, v) + 5 * math.sin(k), lerp(1330, hy, v ** .8), 24, 24, hexc("#C8CCE0"), .34)
        if w < 0:
            zx, zy = lerp(1060, hx, u ** .9), lerp(215, hy, u ** .9)
            for k in range(20):
                soft(ctx, zx + 34 * k, zy - 25 * k, 46, 22, hexc("#FF8AE0"), .5 * (1 - k / 20), -.64)
            glow(ctx, zx, zy, 120, hexc("#FFC0F4"), .9)
            missile(ctx, zx, zy, .42, math.pi - .64, t, "zircon")
            an = math.atan2(hy - 1330, hx - 160) - .12
            glow(ctx, ix, iy, 90, FIRE, .8)
            ctx.save()
            ctx.translate(ix, iy)
            ctx.rotate(an)
            ctx.scale(.5, .5)
            form(ctx, [(-130, -14), (80, -14), (140, 0), (80, 14), (-130, 14)], (1, 1, 1), hexc("#5A6478"), (0, -14), (0, 14), k=.05, w=2)
            for sg in (-1, 1):
                form(ctx, [(-130, 12 * sg), (-70, 12 * sg), (-120, 48 * sg)], hexc("#D0D8E4"), hexc("#5A6478"), (0, 12 * sg), (0, 48 * sg), k=.02, w=2)
            for ln, ww, c in ((210, 17, "#FF7A1E"), (120, 10, "#FFF0B0")):
                ctx.move_to(-130, -ww)
                ctx.line_to(-130 - ln * (1 + .1 * math.sin(t * 50)), 0)
                ctx.line_to(-130, ww)
                ctx.close_path()
                rgba(ctx, hexc(c))
                ctx.fill()
            ctx.restore()
        else:
            g = ease_out_cubic(clamp(w / .5))
            fade = 1 - .55 * clamp(w / 1.4)
            glow(ctx, hx, hy, 200 + 620 * g, hexc("#FFB050"), .95 * fade)
            for k in range(30):
                an, r = k * 2.4, (60 + 250 * rnd(k, 1)) * g
                soft(ctx, hx + r * math.cos(an), hy + r * math.sin(an) * .9, 60 + 90 * g, 60 + 80 * g, hexc(("#FFF0B0", "#FFA030", "#FF5A1A", "#6A3A3A")[k % 4]), .6 * fade)
            soft(ctx, hx, hy, 150 * g + 30, 150 * g + 30, (1, 1, .92), fade)
            ctx.new_sub_path()
            ctx.arc(hx, hy, 120 + 560 * clamp(w / .8), 0, math.tau)
            stroke(ctx, (1, 1, 1), 10, .6 * (1 - clamp(w / .8)))
            for k in range(26):
                an, r = k * math.tau / 26 + rnd(k, 2), (200 + 480 * rnd(k, 3)) * ease_out_cubic(clamp(w / 1.1))
                x, y = hx + r * math.cos(an), hy + r * math.sin(an) + 240 * w * w
                line(ctx, [(x - 34 * math.cos(an), y - 34 * math.sin(an) - 22 * w), (x, y)], hexc("#FFC860"), 6, fade)
        ctx.restore()
        flash(ctx, t, h, (1, .96, .85), .85, .3)


class Bharat(Cued):
    def beats(self, d):
        return {"f": max(1.2, self.cue("BEES", d * .42) - .05)}

    def events(self, d):
        return [(.15, "boom"), (.2, "whoosh"), (self.beats(d)["f"], "shimmer")]

    def lab(self, ctx, t, burn):
        def base(c):
            vgrad(c, ((0, "#0E1622"), (.3, "#2A3A4E"), (.56, "#3E5066"), (.60, "#2A3646"), (1, "#080C12")))
            for k in range(8):                                 # wall ribs and lamps
                x = -40 + 165 * k
                form(c, [(x, -100), (x + 34, -100), (x + 34, 1130), (x, 1130)], hexc("#5A6E86"), hexc("#1E2A38"), (x, 0), (x + 34, 0), k=.01, w=2)
                rrect(c, x + 58, 150, 84, 22, 8)
                rgba(c, hexc("#E8F6FF"))
                c.fill()
                glow(c, x + 100, 165, 130, hexc("#BFE4FF"), .4)
            for k in range(5):
                line(c, [(-200, 250 + 34 * k), (W + 200, 250 + 34 * k)], hexc(("#B0703A", "#8A98AA", "#C83A32", "#8A98AA", "#3A78B0")[k]), 17)
                line(c, [(-200, 246 + 34 * k), (W + 200, 246 + 34 * k)], (1, 1, 1), 3, .4)
            g = cairo.LinearGradient(0, 1130, 0, H)
            g.add_color_stop_rgb(0, *hexc("#5A6878"))
            g.add_color_stop_rgb(1, *hexc("#0A0E14"))
            c.rectangle(-200, 1130, W + 400, H)
            c.set_source(g)
            c.fill()
            for k in range(-9, 10):
                line(c, [(540 + 80 * k, 1130), (540 + 270 * k, H + 60)], hexc("#141C26"), 3, .6)
            for k in range(7):
                line(c, [(-200, 1130 + 18 * k * k + 10 * k), (W + 200, 1130 + 18 * k * k + 10 * k)], hexc("#141C26"), 3, .6)
            for x in (330, 760):                               # test stand legs
                form(c, [(x - 40, 960), (x + 40, 960), (x + 74, 1290), (x - 74, 1290)], hexc("#E0A83A"), hexc("#6A4610"), (x - 60, 0), (x + 70, 0), k=.01, w=3)
            form(c, [(190, 930), (900, 930), (900, 985), (190, 985)], hexc("#F0BE54"), hexc("#7A5214"), (0, 930), (0, 985), k=.01, w=3)
            for k in range(14):
                circle(c, 216 + 51 * k, 957, 7, hexc("#4A3210"))
        fg.stamp(ctx, fg.cached("lab", base))
        m = (hexc("#EAF0F6"), hexc("#8E9AAA"), hexc("#2E3642"))
        fl = 1 + .06 * math.sin(t * 53)
        if burn > 0:                                           # the jet, to the right
            glow(ctx, 860, 840, 640 * burn, hexc("#5AB4FF"), .7 * burn)
            for ln, w, c in ((700, 92, "#2A6AFF"), (600, 66, "#6AC0FF"), (470, 40, "#E8FAFF")):
                ln *= fl * burn
                ctx.move_to(810, 840 - w)
                ctx.curve_to(810 + ln * .5, 840 - w * 1.1, 810 + ln * .8, 840 - w * .5, 810 + ln, 840)
                ctx.curve_to(810 + ln * .8, 840 + w * .5, 810 + ln * .5, 840 + w * 1.1, 810, 840 + w)
                ctx.close_path()
                rgba(ctx, hexc(c), .8 * burn)
                ctx.fill()
            for k in range(5):                                 # shock diamonds
                x = 890 + 90 * k
                soft(ctx, x, 840, 46, 26, (1, 1, 1), .9 * burn)
        form(ctx, [(150, 770), (330, 744), (560, 776), (700, 776), (826, 738), (826, 942), (700, 904), (560, 904), (330, 936), (150, 910)], m[0], m[2], (0, 740), (0, 950), k=.04, w=3,
             blobs=[(480, 790, 330, 14, (1, 1, 1), .9), (640, 840, 130, 60, hexc("#FF8A3A"), .95 * burn), (640, 840, 60, 34, hexc("#FFF0B0"), .9 * burn)])
        for x in (220, 330, 450, 560, 700, 800):
            line(ctx, [(x, 756), (x, 924)], m[2], 9)
            line(ctx, [(x - 3, 756), (x - 3, 924)], m[0], 3, .7)
        for k in range(5):
            tube(ctx, [(260 + 90 * k, 420), (260 + 90 * k + 14 * math.sin(k), 620), (250 + 96 * k, 762)], [11, 10, 9], (hexc("#F0B070"), hexc("#B06A30"), hexc("#4A2408")), 6)
        big = 250
        ctx.save()                                             # tricolour band on the engine
        for j, c in enumerate(("#FF8F1F", "#FFFFFF", "#128A2E")):
            ctx.rectangle(big + 14 * j, 766, 14, 148)
            rgba(ctx, hexc(c), .9)
            ctx.fill()
        ctx.restore()

    def draw(self, ctx, t, d):
        f = self.beats(d)["f"]
        if t < f:
            u = clamp(t / f)
            ctx.save()
            camera(ctx, lerp(1.0, 1.10, u), 600, 860)
            ctx.translate(3 * math.sin(t * 60), 2 * math.cos(t * 57))
            self.lab(ctx, t, clamp((t - .1) / .25))
            person(ctx, 250, 2130, 1.50, t, "engineer", "stand", "calm", look=(.8, -.5), lit="#8AC8FF", lit_a=.4)
            ctx.restore()
            sparks(ctx, t, 26, hexc("#BFE4FF"), 1200, 500)
        else:
            u = clamp((t - f) / max(.6, d - f))
            ctx.save()
            camera(ctx, 1.5, 620, 800)
            self.lab(ctx, t, 1)
            ctx.restore()
            ctx.rectangle(-200, -200, W + 400, H + 400)
            rgba(ctx, hexc("#081020"), .40)
            ctx.fill()
            glow(ctx, 900, 560, 620, hexc("#6AC0FF"), .5 + .06 * math.sin(t * 40))
            s = lerp(3.9, 4.3, ease_in_out(u))
            fg.flag(ctx, 60, 1250, t, "india", 2.3, 440)
            person(ctx, 560, 690 + 800 * s, s, t, "engineer", full=False, mood="smile", lit="#8AD0FF", lit_a=.30 + .06 * math.sin(t * 37))
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Jahaz().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"jahaz": Jahaz, "chhe": Chhe, "lehar": Lehar, "zircon": Zircon, "giri": Giri, "bharat": Bharat}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "BrahMos vs Zircon: 6 Minute Ya 2 Minute... Kaun Zyada Khatarnak? #shorts",
        "BrahMos vs Zircon: Warship Ke Paas Kitne Minute? #shorts",
        "Agar BrahMos Aa Rahi Ho... Aapke Paas Sirf 6 Minute #shorts",
    ],
    "title": "BrahMos vs Zircon: 6 Minute Ya 2 Minute... Kaun Zyada Khatarnak? #shorts",
    "thumb_text": "6 MIN YA 2 MIN",
    "queries": ["brahmos vs zircon", "zircon hypersonic missile", "brahmos missile speed", "india hypersonic missile"],
    "description": (
        "BrahMos vs Zircon: ek warship par khade ho aur 300 km door se missile aa rahi ho, to kitna samay milega? BrahMos (karib Mach 2.8) mein "
        "karib 6 minute. Russia ke daave (Mach 8) ke hisaab se Zircon mein sirf 2 minute.\n\n"
        "Note: ye seedha hisaab hai (doori / speed). Zircon ki asli speed par vivaad hai, kai analyst use Mach 5.5-6 maante "
        "hain, aur Zircon girane ki baat Ukraine ka apna daava hai. DRDO ne 9 May 2026 ko scramjet engine ke combustor ko "
        "zameen par 1,200 second (20 minute) se zyada chalaya; ye poori missile ka flight test nahi tha.\n\n"
        "Bharat ko pehle kya chahiye: aur zyada BrahMos, ya apni hypersonic missile? Comment mein likho.\n\n"
        "Sources: BrahMos Aerospace, CSIS Missile Threat, RUSI, News On AIR, 3M22 Zircon (Wikipedia).\n\n"
        "#Shorts #BrahMos #Zircon #DRDO #RealityShift"
    ),
    "tags": ["brahmos vs zircon", "brahmos missile", "zircon missile", "hypersonic missile", "drdo scramjet", "indian navy",
             "brahmos speed", "indian defence", "reality shift"],
    "hashtags": ["#Shorts", "#BrahMos", "#Zircon"],
    "pinned_comment": "Aap Navy chief hote to pehle kya lete: aur zyada BRAHMOS (aazmayi hui) ya apni HYPERSONIC missile "
                      "(zyada tez, par abhi test mein)? Ek chuno 👇",
}


def thumbnail(ctx):
    sea(ctx, 1.0, "dusk")
    spray(ctx, 330, 1330, 1.7, 1.0, 60)
    warship(ctx, 800, 1010, .74, 1.0, flip=True)
    soft(ctx, 500, 1340, 520, 40, (0, 0, 0), .5)
    missile(ctx, 520, 1200, 1.45, -.06, 1.0)
    missile(ctx, 560, 760, 1.15, .16, 1.0, "zircon")
    glow(ctx, 960, 830, 230, hexc("#FFB0F0"), .9)
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, .02, .03, .09, 1)
    g.add_color_stop_rgba(.7, .02, .03, .09, .85)
    g.add_color_stop_rgba(1, .02, .03, .09, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    text(ctx, "6 MIN YA 2 MIN?", 540, 220, 150, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "BRAHMOS VS ZIRCON", 540, 410, 116, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "REALITY SHIFT", 540, 1860, 42, (1, 1, 1), a=.85)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.brahmos_vs_zircon")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
