"""Reality Shift Short - "Apache ya Prachand: unche pahadon ke liye kaun?" (~22 s, 5 scenes / 10 shots). Sun 20 Dec, 11:30 AM.

Versus angle (prachand.py was the solo Siachen story): the world's most famous attack helicopter is built for firepower
and weight, the desi one for thin air. Fair comparison - both fly for India (IAF Apaches since 2019, Army Apaches 2025);
the Apache is never mocked. Pride payoff: Prachand touching down on a Siachen-height ridge. Full-frame painted art
(core/figures.py, core/himalaya.py), shaded helicopters drawn here, nose along +x.

Facts (see SOURCES):
- AH-64E Apache: mast-mounted Longbow fire-control radar; up to 16 Hellfire missiles; max gross weight 23,000 lb
  (about 10.4 t). India: 22 for the IAF (2015 deal, inducted Sept 2019), 6 for the Army (delivered July-Dec 2025).
- LCH Prachand (HAL): max take-off weight 5,800 kg (about 6 t); inducted into the IAF on 3 Oct 2022 at Jodhpur;
  156 ordered on 28 Mar 2025 (66 IAF + 90 Army). HAL / PIB: the only attack helicopter in the world that can land
  and take off at 5,000 m (16,400 ft) with a considerable load of weapons and fuel.
- Thin air at altitude gives a rotor less lift, so a lighter helicopter keeps more margin (basic aerodynamics).

Usage:
  python make.py apache_vs_prachand --check | --preview | --kiki-export
  python make.py apache_vs_prachand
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

TOPIC = "APACHE AH-64E VS LCH PRACHAND HIGH ALTITUDE 5000 M 16400 FT"
OUTPUTS = {"edge": "apache_vs_prachand_short.mp4", "files": "apache_vs_prachand_short.mp4"}
LEGO = {"header": "intel", "caption": "chip", "transition": "scan", "palette": "glacier", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 114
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
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "US Army fact file, AH-64E Apache: max gross weight 23,000 lb, Longbow fire control radar - https://www.army.mil/article/137579",
    "Boeing, AH-64 Apache: 23,000 lb (10,433 kg), 16 Hellfire missiles standard load - https://www.boeing.com/defense/ah-64-apache",
    "HAL Prachand (Wikipedia): MTOW 5,800 kg, inducted IAF 3 Oct 2022, 156 ordered 28 Mar 2025 (66 IAF + 90 Army) - "
    "https://en.wikipedia.org/wiki/HAL_Prachand",
    "PIB / HAL via Newsbytes and Insights IAS: Prachand is the only attack helicopter that can land and take off at 5,000 m "
    "(16,400 ft) with a considerable weapons and fuel load - https://www.newsbytesapp.com/news/india/features-of-made-in-india-light-combat-helicopter-lch-prachand/story",
    "Tribune / Business Standard: Indian Army received its six AH-64E Apaches in 2025; IAF operates 22 since 2019 - "
    "https://www.business-standard.com/external-affairs-defence-security/news/indian-army-receives-final-batch-of-apache-ah-64e-attack-helicopters-125121700325_1.html",
]

SPEC = [
    {"key": "hook", "accent": GOLD, "text": "", "visual": "Wide valley: the big Apache flies past in front; far up on a snow peak the small Prachand sits by the tricolour. Cut: Prachand settles onto a ridge",
     "vo": [("hook", [("अपाचे सबसे मशहूर है,", "APACHE SABSE MASHHOOR HAI,"), ("पर पहाड़ों में", "PAR PAHADON MEIN"),
                      ("भारत प्रचंड उतारता है।", "BHARAT PRACHAND UTAARTA HAI.")])]},
    {"key": "radar", "accent": SKY, "text": "", "visual": "Close-up of the Apache's Longbow dome sweeping; target tanks light up. Wide: two Hellfires streak into the tanks",
     "vo": [("tell", [("अपाचे का रडार", "APACHE KA RADAR"), ("टैंक ढूंढता है,", "TANK DHOONDHTA HAI,"), ("तो सोलह मिसाइलें", "TO 16 MISSILES"),
                      ("उन्हें उड़ा देती हैं।", "UNHE UDA DETI HAIN.")])]},
    {"key": "vazan", "accent": RED, "text": "", "visual": "Pan along the loaded stub wing (Hellfire rack, rocket pod). Cut: the Apache on a weighbridge, the readout climbs to 10 T",
     "vo": [("build", [("पर इन हथियारों से,", "PAR IN HATHIYARON SE,"), ("उसका वजन", "USKA VAJAN"), ("दस टन तक जाता है।", "10 TON TAK JAATA HAI.")])]},
    {"key": "hawa", "accent": SKY, "text": "", "visual": "Tilt up a mountain wall: air dots thin out with height. Cut: Prachand (6 T) climbs past the ridge line, the Apache (10 T) lower in the valley",
     "vo": [("tell", [("ऊपर हवा पतली हो,", "UPAR HAWA PATLI HO,"), ("तो छह टन का", "TO 6 TON KA"), ("प्रचंड काम आता है।", "PRACHAND KAAM AATA HAI.")])]},
    {"key": "utra", "accent": GREEN, "text": "", "visual": "Prachand descends onto a narrow snow ridge at 16,400 ft, snow blown up by the rotor; touchdown beside the tricolour; loop",
     "vo": [("punch", [("तभी सोलह हजार फीट पर,", "TABHI 16 HAZAAR FEET PAR,"), ("अटैक हेलीकॉप्टरों में", "ATTACK HELICOPTERON MEIN"),
                       ("सिर्फ प्रचंड उतर पाता है।", "SIRF PRACHAND UTAR PAATA HAI.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "APACHE": SKY, "PRACHAND": SAFFRON, "PAHADON": GOLD, "BHARAT": SAFFRON, "MASHHOOR": GOLD, "RADAR": SKY, "TANK": RED, "16": GOLD,
    "MISSILES": RED, "VAJAN": RED, "10": RED, "TON": GOLD, "HAWA": SKY, "PATLI": SKY, "6": GREEN, "HAZAAR": GOLD, "FEET": GOLD,
    "SIRF": GREEN, "UTAR": GREEN,
}

STEEL = (hexc("#C8CED6"), hexc("#6A7280"), hexc("#2A2E36"))
GLASS = (hexc("#D8F0FA"), hexc("#1E3E58"))


# ============================================================ helicopter parts (nose along +x)

def main_rotor(ctx, hx, hy, ln, t, n=4, spin=1.0):
    ctx.save()
    ctx.translate(hx, hy)
    ctx.scale(ln, ln * .085)
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#E8F2FA"), .22)
    ctx.fill_preserve()
    stroke(ctx, (1, 1, 1), 2, .35)
    for k in range(n):
        an = t * 27 * spin + k * math.tau / n
        x, y = ln * math.cos(an), ln * .085 * math.sin(an)
        line(ctx, [(hx, hy), (hx + x, hy + y)], hexc("#1A1E22"), 10, .55 + .35 * abs(math.cos(an)))


def tail_rotor(ctx, x, y, r, t, n=4):
    soft(ctx, x, y, r, r, hexc("#E8F2FA"), .45)
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, math.tau)
    stroke(ctx, (1, 1, 1), 1.6, .4)
    for k in range(n):
        an = t * 41 + k * math.tau / n
        line(ctx, [(x, y), (x + r * math.cos(an), y + r * math.sin(an))], hexc("#202428"), 6, .7)
    circle(ctx, x, y, 7, hexc("#3A3E44"))


def roundel(ctx, x, y, r):
    circle(ctx, x, y, r, hexc("#FF8F1F"))
    circle(ctx, x, y, r * .66, (1, 1, 1))
    circle(ctx, x, y, r * .33, hexc("#128A2E"))


def wheel(ctx, x0, y0, x1, y1, r):
    tube(ctx, [(x0, y0), (x1, y1)], [7, 6], STEEL, 5, 1)
    circle(ctx, x1, y1 + 4, r, hexc("#141618"))
    circle(ctx, x1, y1 + 4, r * .45, hexc("#7A8088"))


def missile(ctx, x, y, s, ang, burn=False, t=0.0, body="#E4E2D6"):
    """A Hellfire-type missile, nose along +x before the rotation."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn:
        fl = 70 + 18 * math.sin(t * 60)
        soft(ctx, -60 - fl * .4, 0, fl * .8, 22, hexc("#FFB040"), .9)
        ctx.move_to(-48, -7)
        ctx.line_to(-48 - fl, 0)
        ctx.line_to(-48, 7)
        ctx.close_path()
        rgba(ctx, hexc("#FFF0B0"), .95)
        ctx.fill()
    tube(ctx, [(-48, 0), (40, 0)], [8, 8], (hexc(body), mix(hexc(body), (0, 0, 0), .35), mix(hexc(body), (0, 0, 0), .7)), 6, 1)
    form(ctx, [(38, -8), (52, -5), (60, 0), (52, 5), (38, 8)], hexc("#3A3E44"), hexc("#101214"), (40, -8), (60, 8), k=.1, w=1)
    for d in (-1, 1):
        form(ctx, [(-46, d * 6), (-30, d * 6), (-40, d * 18), (-50, d * 18)], hexc("#8A8E86"), hexc("#3A3C36"), (-50, 0), (-30, d * 18), k=.05, w=1)
        form(ctx, [(4, d * 6), (16, d * 6), (10, d * 13), (2, d * 13)], hexc("#8A8E86"), hexc("#3A3C36"), (0, 0), (16, d * 13), k=.05, w=1)
    line(ctx, [(-20, -8), (-20, 8)], hexc("#C8A03A"), 3, .8)
    ctx.restore()


def rocket_pod(ctx, x0, x1, y, r):
    tube(ctx, [(x0, y), (x1, y)], [r, r], (hexc("#9AA090"), hexc("#555A4C"), hexc("#1E2018")), 8, 1.2)
    circle(ctx, x1, y, r * .92, hexc("#2A2C26"))
    for k in range(7):
        an = k * math.tau / 7
        circle(ctx, x1 + r * .55 * math.cos(an) * .4, y + r * .55 * math.sin(an), 2.6, hexc("#0A0A08"))


def apache(ctx, x, y, s, t, flip=False, tilt=0.0, spin=1.0, load=True, nmiss=2, radar=0.0):
    """Boeing AH-64E: flat-pane tandem cockpit, chin sensor and gun, side engine pods, Longbow dome over the rotor,
    X tail rotor high on the fin, stabilator at the bottom, tail wheel. About 720 long at s=1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(tilt)
    ol, om, od = hexc("#7E8462"), hexc("#474D36"), hexc("#1C2014")
    form(ctx, [(-30, -54), (-404, -60), (-414, -36), (-30, 28)], ol, od, (0, -60), (0, 28), k=.06, w=2)          # boom
    form(ctx, [(-370, -28), (-470, -32), (-474, -18), (-374, -12)], om, od, (0, -32), (0, -12), k=.05, w=1.6)     # stabilator
    form(ctx, [(-398, -58), (-430, -176), (-462, -182), (-456, -132), (-442, -40), (-416, -28)], ol, od, (-462, -180), (-400, -30), k=.06, w=2)
    tail_rotor(ctx, -448, -156, 54, t * spin)
    wheel(ctx, -432, -32, -438, 26, 13)
    tube(ctx, [(46, -46), (-92, -46)], [27, 23], (ol, om, od), 8, 1.4)                                         # engine pod
    form(ctx, [(-92, -66), (-134, -74), (-140, -28), (-94, -24)], hexc("#4A4C48"), hexc("#141614"), (-92, -70), (-140, -26), k=.08, w=1.6)
    form(ctx, [(-70, -66), (40, -84), (110, -76), (176, -48), (232, -12), (242, 16), (214, 42), (120, 58), (0, 62), (-80, 44), (-94, 0)],
         ol, od, (40, -84), (40, 62), k=.12, w=2.2, blobs=[(20, -54, 90, 14, (1, 1, .9), .25), (120, 40, 120, 20, (0, 0, 0), .25)])
    form(ctx, [(122, -58), (180, -42), (208, -12), (202, -4), (128, -6)], *GLASS, (130, -58), (200, -4), k=.04, w=3, edge=od,
         blobs=[(160, -40, 30, 8, (1, 1, 1), .8)])
    form(ctx, [(40, -80), (106, -74), (124, -60), (120, -22), (46, -24)], *GLASS, (50, -80), (120, -22), k=.04, w=3, edge=od,
         blobs=[(70, -64, 30, 8, (1, 1, 1), .8)])
    line(ctx, [(84, -78), (84, -24)], od, 4)
    line(ctx, [(160, -48), (158, -6)], od, 4)
    for hx, hy in ((86, -44), (168, -26)):                                                                       # crew helmets
        circle(ctx, hx, hy, 13, hexc("#3A4030"))
        circle(ctx, hx + 5, hy - 2, 6, hexc("#1A1E22"))
    circle(ctx, 228, 26, 26, hexc("#2A2E2A"))                                                                   # chin sensor turret
    form(ctx, [(232, 10), (252, 14), (252, 34), (232, 36)], hexc("#5A7088"), hexc("#0A1018"), (232, 10), (252, 36), k=.05, w=1.4)
    roundel(ctx, -200, -22, 15)
    circle(ctx, 124, 64, 15, hexc("#2A2E26"))                                                                   # 30 mm chain gun
    line(ctx, [(124, 66), (206, 90)], hexc("#141614"), 7)
    form(ctx, [(-44, -6), (44, -10), (50, 10), (-46, 12)], om, od, (0, -10), (0, 12), k=.05, w=1.6)             # stub wing
    if load:
        line(ctx, [(-10, 10), (-10, 30)], od, 6)
        rocket_pod(ctx, -40, 30, 34, 15)
        form(ctx, [(-50, 40), (50, 40), (50, 48), (-50, 48)], hexc("#5A5E50"), hexc("#20221C"), (0, 40), (0, 48), k=.05, w=1)
        for k in range(nmiss):
            missile(ctx, 4, 58 + 20 * k - (20 if k else 0) * 0, .9, 0.0)
    wheel(ctx, 108, 56, 122, 118, 20)
    tube(ctx, [(0, -82), (0, -140)], [12, 10], STEEL, 6, 1)                                                     # mast
    circle(ctx, 0, -140, 14, hexc("#3A3E44"))
    main_rotor(ctx, 0, -142, 390, t, 4, spin)
    form(ctx, [(-46, -152), (-40, -172), (0, -186), (40, -172), (46, -152), (0, -146)], hexc("#A8AE90"), hexc("#3E4230"), (-30, -186), (30, -146),
         k=.18, w=2)                                                                                             # Longbow dome
    if radar > 0:
        for k in range(3):
            q = (t * 1.2 + k / 3) % 1
            ctx.new_sub_path()
            ctx.arc(0, -166, 60 + 520 * q, -.35, .55)
            stroke(ctx, SKY, 6, radar * (1 - q) * .8)
    ctx.restore()


def prachand(ctx, x, y, s, t, flip=False, tilt=0.0, spin=1.0, load=True):
    """HAL LCH Prachand: slim splinter-camo body, pointed nose with the sight ball, stepped tandem canopy, engines on
    top, Dhruv-style tail with end-plate stabiliser, fixed wheels. About 700 long at s=1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(tilt)
    cl, cm, cd = hexc("#A6B2AA"), hexc("#647268"), hexc("#222A26")

    def camo():
        for k in range(14):
            px, py = -400 + 60 * k + 30 * rnd(k, 5), -70 + 120 * rnd(k, 6)
            fg.smooth(ctx, [(px, py), (px + 50, py - 18), (px + 70, py + 10), (px + 20, py + 30)], k=.02)
            rgba(ctx, hexc("#4E5C54") if k % 2 else hexc("#7E8A6C"), .55)
            ctx.fill()
    form(ctx, [(-40, -54), (-400, -50), (-404, -26), (-40, 26)], cl, cd, (0, -54), (0, 26), k=.06, w=2, inside=camo)          # boom
    form(ctx, [(-280, -34), (-336, -34), (-336, -22), (-280, -22)], cm, cd, (0, -34), (0, -22), k=.04, w=1.4)
    form(ctx, [(-312, -66), (-330, -66), (-336, 0), (-318, 0)], cm, cd, (-336, -66), (-312, 0), k=.04, w=1.4)                 # end plate
    form(ctx, [(-386, -48), (-414, -150), (-444, -156), (-440, -112), (-426, -24)], cl, cd, (-444, -156), (-390, -24), k=.06, w=2, inside=camo)
    tail_rotor(ctx, -430, -120, 50, t * spin)
    wheel(ctx, -400, -28, -404, 18, 12)
    form(ctx, [(-86, -62), (-48, -100), (40, -100), (66, -72), (30, -60)], cm, cd, (0, -100), (0, -60), k=.12, w=2)          # engines on top
    for k in range(4):
        line(ctx, [(-30 + 18 * k, -96), (-34 + 18 * k, -70)], cd, 3, .6)
    form(ctx, [(-96, -80), (-122, -84), (-126, -60), (-98, -58)], hexc("#4A4C48"), hexc("#141614"), (-96, -84), (-126, -58), k=.08, w=1.4)
    form(ctx, [(-80, -64), (30, -78), (110, -68), (180, -36), (256, 4), (240, 22), (180, 40), (80, 52), (-20, 54), (-84, 30), (-92, -12)],
         cl, cd, (30, -78), (30, 54), k=.12, w=2.2, inside=camo, blobs=[(30, -50, 90, 12, (1, 1, .95), .3)])
    form(ctx, [(130, -52), (196, -24), (216, 2), (140, 0)], *GLASS, (140, -52), (210, 2), k=.10, w=3, edge=cd, blobs=[(166, -30, 26, 7, (1, 1, 1), .8)])
    form(ctx, [(36, -82), (100, -76), (126, -52), (122, -14), (44, -18)], *GLASS, (40, -82), (120, -14), k=.10, w=3, edge=cd,
         blobs=[(64, -66, 28, 8, (1, 1, 1), .8)])
    for hx, hy in ((80, -40), (164, -18)):
        circle(ctx, hx, hy, 13, hexc("#E8E4D8"))
        circle(ctx, hx + 5, hy - 2, 6, hexc("#1A2A3A"))
    circle(ctx, 236, -2, 18, hexc("#2A302C"))                                                                   # sight ball on the nose
    circle(ctx, 242, -4, 9, hexc("#4A6A8A"))
    circle(ctx, 190, 44, 13, hexc("#2A2E2A"))                                                                   # 20 mm turret gun
    line(ctx, [(190, 46), (268, 56)], hexc("#141614"), 6)
    roundel(ctx, -150, -14, 14)
    form(ctx, [(-40, -2), (40, -6), (46, 12), (-42, 14)], cm, cd, (0, -6), (0, 14), k=.05, w=1.6)
    if load:
        line(ctx, [(0, 12), (0, 26)], cd, 5)
        rocket_pod(ctx, -36, 26, 34, 13)
        missile(ctx, 2, 58, .7, 0.0, body="#D8DCD0")
    wheel(ctx, 60, 50, 74, 108, 18)
    tube(ctx, [(0, -98), (0, -126)], [11, 9], STEEL, 6, 1)
    circle(ctx, 0, -126, 13, hexc("#3A3E44"))
    main_rotor(ctx, 0, -128, 360, t + .3, 4, spin)
    ctx.restore()


def tank(ctx, x, y, s, flip=True, lit=0.0):
    """A generic target tank on the range (no markings), gun along -x when flip."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    tl, td = hexc("#8A7A5A"), hexc("#2A2418")
    form(ctx, [(-120, -10), (120, -10), (140, 30), (110, 56), (-110, 56), (-140, 30)], hexc("#3A342A"), hexc("#0E0C08"), (0, -10), (0, 56), k=.08, w=1.6)
    for k in range(6):
        circle(ctx, -95 + 38 * k, 36, 15, hexc("#1A1812"))
    form(ctx, [(-130, -36), (130, -36), (140, -8), (-136, -8)], tl, td, (0, -36), (0, -8), k=.06, w=1.6)
    form(ctx, [(-60, -80), (40, -82), (70, -40), (-70, -38)], tl, td, (0, -82), (0, -38), k=.12, w=1.6)
    tube(ctx, [(60, -62), (210, -64)], [7, 6], (tl, mix(tl, td, .5), td), 5, 1)
    if lit > 0:
        ctx.restore()
        ctx.save()
        ctx.translate(x, y)
        for d in (-1, 1):
            for e in (-1, 1):
                line(ctx, [(d * 150 * s, e * 100 * s), (d * 150 * s, e * 60 * s)], RED, 6, lit)
                line(ctx, [(d * 150 * s, e * 100 * s), (d * 110 * s, e * 100 * s)], RED, 6, lit)
    ctx.restore()


# ============================================================ places

def plain(ctx, t, mood="day", y0=1080):
    """A firing range on the plains: warm sky, distant brown hills, sand down to the bottom edge."""
    def base(c):
        if mood == "day":
            vgrad(c, ((0, "#3A78B8"), (.3, "#8CC0E0"), (.55, "#F0E0C0"), (1, "#E8C898")))
            glow(c, 820, 360, 520, hexc("#FFF4D0"), .7)
        else:
            vgrad(c, ((0, "#26305A"), (.3, "#8A5A7A"), (.5, "#F0A070"), (1, "#E8B080")))
            glow(c, 300, 820, 600, hexc("#FFC080"), .8)
        for k, (x, yy, s) in enumerate(((200, 380, .8), (760, 260, 1.0))):
            fg.cloud(c, x, yy, s, hexc("#FFF6E8"), hexc("#C8A890"), k + 3)
        hm.ridge(c, y0 - 40, 220, hexc("#C8A27A"), hexc("#7A5A44"), 21, 7, hexc("#F0D8B8"), rock="#6A4A34")
        g = cairo.LinearGradient(0, y0, 0, H + 40)
        for at, col in ((0, "#E0B880"), (.4, "#C89660"), (1, "#7A5634")):
            g.add_color_stop_rgb(at, *hexc(col))
        c.rectangle(-300, y0, W + 600, H)
        c.set_source(g)
        c.fill()
        for k in range(60):
            u = rnd(k, 41)
            soft(c, rnd(k, 42) * W, y0 + 30 + (H - y0) * u, 40 + 160 * u, 6 + 14 * u, hexc("#6A4A2A"), .25)
        for k in range(14):
            u = rnd(k, 51)
            xx, yy = rnd(k, 52) * W, y0 + 40 + (H - y0) * u * .9
            for j in range(5):
                line(c, [(xx, yy), (xx + (j - 2) * 8 * (1 + u), yy - 24 * (1 + u))], hexc("#5A6A30"), 3, .7)
    fg.stamp(ctx, fg.cached(("avp_plain", mood, y0), base))
    aw.fog(ctx, t, y0 - 120, y0 + 60, .25, 6, "#F8E8D0")


def snow_ridge(ctx, cx, top, w=420, lit="#FFFFFF", dark="#8EA6C4"):
    """The narrow snow ridge in front: a flat helipad-size top with steep faces."""
    form(ctx, [(cx - w * 2.4, H + 200), (cx - w * 1.1, top + 360), (cx - w * .55, top + 40), (cx - w * .4, top), (cx + w * .4, top), (cx + w * .6, top + 50),
               (cx + w * 1.2, top + 400), (cx + w * 2.4, H + 200)], hexc(lit), hexc(dark), (cx - w, top), (cx + w, top + 900), k=.06, w=2.4)
    for k in range(9):
        x = cx - w * .9 + w * 1.8 * rnd(k, 61)
        yy = top + 120 + 500 * rnd(k, 62)
        fg.smooth(ctx, [(x - 30, yy), (x, yy - 40), (x + 36, yy - 20), (x + 40, yy + 10)], k=.2)
        rgba(ctx, hexc("#4A5A72"), .45)
        ctx.fill()
    ctx.save()
    ctx.translate(cx, top + 12)
    ctx.scale(1, .22)
    ctx.new_sub_path()
    ctx.arc(0, 0, w * .32, 0, math.tau)
    ctx.restore()
    stroke(ctx, hexc("#F2C230"), 6, .9)
    ctx.save()
    ctx.translate(cx, top + 12)
    ctx.scale(1, .22)
    for pts in (((-40, -60), (-40, 60)), ((40, -60), (40, 60)), ((-40, 0), (40, 0))):
        line(ctx, list(pts), hexc("#F2C230"), 14, .9)
    ctx.restore()


def downwash(ctx, t, x, y, q, r=300):
    """Snow kicked up under the rotor; q = how close the wheels are to the snow."""
    for k in range(14):
        u = (t * .9 + k / 14) % 1
        for d in (-1, 1):
            soft(ctx, x + d * (60 + r * u), y - 30 * u - 50 * u * u, 70 + 90 * u, 30 + 40 * u, (1, 1, 1), .55 * q * (1 - u))


def air_dots(ctx, t, y_top, y_bot, n=220, seed=7):
    """Air molecules: thick near the valley floor, thin up high."""
    for k in range(n):
        u = rnd(k, seed) ** 2.4                                          # most dots near the bottom
        yy = lerp(y_bot, y_top, u)
        x = (rnd(k, seed + 1) * (W + 200) + t * (20 + 30 * rnd(k, seed + 2))) % (W + 200) - 100
        circle(ctx, x, yy + 6 * math.sin(t * 2 + k), 5 + 3 * rnd(k, seed + 3), hexc("#E8F6FF"), .55)


def tag(ctx, label, x, y, col, size=54):
    text(ctx, label, x, y, size, col, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=size * .16)


def shade_top(ctx, a):
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, .02, .03, .08, a)
    g.add_color_stop_rgba(1, .02, .03, .08, 0)
    ctx.set_source(g)
    ctx.rectangle(-200, 0, W + 400, 600)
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


# ============================================================ scenes

PEAK_TOP = 640


class Hook(Cued):
    def beats(self, d):
        return {"p": max(1.2, self.cue("PAHADON", d * .45) - .05)}

    def events(self, d):
        return [(0.04, "whoosh"), (self.beats(d)["p"], "thud")]

    def draw(self, ctx, t, d):
        p = self.beats(d)["p"]
        if t < p:                                              # both in one frame: Apache low and big, Prachand high on the peak
            u = clamp(t / p)
            ctx.save()
            camera(ctx, lerp(1.0, 1.05, ease_in_out(u)), 540, 800)
            hm.glacier(ctx, t, "day", 1120, key="avp")
            snow_ridge(ctx, 800, PEAK_TOP, 200)
            flag(ctx, 690, PEAK_TOP + 6, t, "india", .42, 250)
            prachand(ctx, 830, PEAK_TOP - 46, .32, t)
            downwash(ctx, t, 830, PEAK_TOP, .5, 120)
            bob = 10 * math.sin(t * 2.4)
            apache(ctx, lerp(300, 420, u), 1000 + bob, .82, t, tilt=.06)
            tag(ctx, "APACHE", 330, 1180, SKY, 60)
            tag(ctx, "PRACHAND", 820, PEAK_TOP - 150, SAFFRON, 50)
            ctx.restore()
            shade_top(ctx, .3)
        else:                                                  # Prachand settles onto the ridge
            u = clamp((t - p) / max(.8, d - p))
            ctx.save()
            camera(ctx, lerp(1.05, 1.16, ease_in_out(u)), 540, 900)
            hm.glacier(ctx, t, "day", 1150, key="avp2")
            snow_ridge(ctx, 560, 1040, 460)
            flag(ctx, 230, 1050, t, "india", 1.0, 360)
            land = ease_out_cubic(clamp(u * 1.5))
            prachand(ctx, 600, lerp(780, 936, land) + 6 * math.sin(t * 3) * (1 - land), .92, t, tilt=lerp(-.06, 0, land))
            downwash(ctx, t, 600, 1050, .5 + .5 * land, 320)
            ctx.restore()
            hm.snowfall(ctx, t, 40)
            flash(ctx, t, p, (1, 1, .95), .45, .25)


class Radar(Cued):
    def beats(self, d):
        m = max(1.4, self.cue("MISSILES", d * .5) - .1)
        return {"m": m, "hit": m + 1.1}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "shimmer"), (b["m"], "whoosh"), (b["hit"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["m"]:                                         # close on the dome, radar rings sweep toward the tanks
            u = clamp(t / b["m"])
            ctx.save()
            camera(ctx, lerp(1.25, 1.35, ease_in_out(u)), 420, 760, 470, 760)
            plain(ctx, t)
            for k, (x, s) in enumerate(((760, .5), (930, .42), (620, .36))):
                tank(ctx, x, 1130 - 60 * k, s, lit=clamp(u * 2 - .4 - .2 * k))
            apache(ctx, 300, 800, 1.0, t, tilt=.05, radar=1.0)
            ctx.restore()
        else:                                                  # two missiles fly into the tanks
            q = clamp((t - b["m"]) / (b["hit"] - b["m"]))
            ctx.save()
            sh = 12 * math.exp(-(t - b["hit"]) * 5) * math.sin(t * 55) if t > b["hit"] else 0
            ctx.translate(sh, sh * .6)
            camera(ctx, 1.0, 540, 900)
            plain(ctx, t)
            targets = ((760, 1130, .5), (930, 1070, .42))
            for x, y, s in targets:
                if t < b["hit"]:
                    tank(ctx, x, y, s, lit=.8)
            apache(ctx, 260, 760, .72, t, tilt=.08, nmiss=0)
            for k, (tx, ty, s) in enumerate(targets):
                if t < b["hit"]:
                    x0, y0 = 266 + 10 * k, 816 + 16 * k
                    qq = ease_in_out(clamp(q * (1.05 - .08 * k)))
                    mx, my = lerp(x0, tx - 20, qq), lerp(y0, ty - 40, qq) - 60 * math.sin(math.pi * qq)
                    nx, ny = lerp(x0, tx - 20, qq + .02), lerp(y0, ty - 40, qq + .02) - 60 * math.sin(math.pi * min(1, qq + .02))
                    line(ctx, [(x0, y0), (mx, my)], (1, 1, 1), 6, .35)
                    missile(ctx, mx, my, .9, math.atan2(ny - my, nx - mx), burn=True, t=t)
                else:
                    aw.blast(ctx, tx, ty - 20, clamp((t - b["hit"]) / .9), 1.1)
                    aw.smoke(ctx, t, tx, ty - 60, 40, -420, n=10, r=50, col="#2A2A30", a=.6, fire=False)
            ctx.restore()
            flash(ctx, t, b["hit"], (1, .9, .7), .6, .3)


class Vazan(Cued):
    def beats(self, d):
        return {"w": max(1.4, self.cue("TON", d * .5) - .4)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["w"], "thud")]

    def draw(self, ctx, t, d):
        w = self.beats(d)["w"]
        if t < w:                                              # pan along the loaded stub wing
            u = clamp(t / w)
            ctx.save()
            camera(ctx, 2.3, lerp(520, 600, ease_in_out(u)), 840, 540, 820)
            plain(ctx, t, "dusk")
            apache(ctx, 540, 800, 1.0, t * .3, spin=.3, nmiss=2)
            ctx.restore()
            soft(ctx, 540, 820, 500, 300, hexc("#FFC080"), .12)
        else:                                                  # on the weighbridge, the readout climbs to 10 T
            u = clamp((t - w) / max(.8, d - w))
            ctx.save()
            camera(ctx, lerp(1.0, 1.05, ease_in_out(u)), 540, 900)
            plain(ctx, t, "dusk")
            form(ctx, [(60, 1060), (1020, 1060), (1060, 1110), (20, 1110)], hexc("#B8BCC0"), hexc("#4A4E54"), (0, 1060), (0, 1110), k=.02, w=3)
            for k in range(8):
                line(ctx, [(120 + 120 * k, 1064), (110 + 120 * k, 1108)], hexc("#3A3E44"), 3, .6)
            sink = 6 * ease_out_back(clamp(u * 2))
            apache(ctx, 560, 940 + sink, .78, t * .2, spin=.2)
            rrect(ctx, 330, 260, 420, 210, 24)
            rgba(ctx, hexc("#0E1216"), .9)
            ctx.fill_preserve()
            stroke(ctx, RED, 5)
            val = 10.4 * ease_out_cubic(clamp(u * 1.6))
            text(ctx, f"{val:4.1f} T", 540, 368, 130, RED, font="Consolas", bold=True)
            ctx.restore()


class Hawa(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("TON", d * .45) - .3)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:                                              # tilt up the mountain: the air thins out
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, 1.0, 540, lerp(1100, 760, u), 540, 900)
            hm.glacier(ctx, t, "dawn", 1300, key="hawa")
            air_dots(ctx, t, -200, 1900)
            for k, (yy, lab) in enumerate(((1500, "LOW"), (900, ""), (200, "HIGH"))):
                line(ctx, [(70, yy), (130, yy)], (1, 1, 1), 5, .8)
                if lab:
                    text(ctx, lab, 150, yy, 40, (1, 1, 1), font=CAPTION_FONT, bold=False, anchor="l", stroke=(0, 0, 0), stroke_w=6)
            line(ctx, [(100, 1560), (100, 140)], (1, 1, 1), 4, .6)
            ctx.restore()
        else:                                                  # the light one climbs past the ridge, the heavy one lower in the valley
            u = clamp((t - c) / max(.8, d - c))
            ctx.save()
            camera(ctx, 1.0, 540, 900)
            hm.glacier(ctx, t, "dawn", 1150, key="hawa2")
            air_dots(ctx, t, 200, 1500, 120, 9)
            apache(ctx, 300, 1010 + 8 * math.sin(t * 2), .46, t, tilt=.03)
            tag(ctx, "10 T", 300, 1140, RED, 64)
            up = ease_in_out(u)
            prachand(ctx, lerp(560, 640, up), lerp(720, 560, up), .62, t, tilt=-.1)
            tag(ctx, "6 T", lerp(600, 680, up), lerp(470, 310, up), GREEN, 84)
            ctx.restore()


class Utra(Cued):
    def beats(self, d):
        return {"s": max(1.6, self.cue("SIRF", d * .6) - .1)}

    def events(self, d):
        b = self.beats(d)["s"]
        return [(0.1, "whoosh"), (b, "boom"), (b + .12, "shimmer")]

    def draw(self, ctx, t, d):
        s_ = self.beats(d)["s"]
        if t < s_:                                             # coming down onto the ridge
            u = clamp(t / s_)
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 900)
            hm.glacier(ctx, t, "storm", 1200, key="utra")
            snow_ridge(ctx, 560, 1040, 440, "#F4F8FC", "#7A90AE")
            y = lerp(620, 900, ease_in_out(u))
            prachand(ctx, 580, y, .8, t, tilt=-.04)
            downwash(ctx, t, 580, 1050, clamp(u * 1.4), 320)
            rrect(ctx, 650, 250, 360, 96, 18)
            rgba(ctx, hexc("#0E1216"), .85)
            ctx.fill()
            text(ctx, "16,400 FT", 830, 300, 66, GOLD, font="Consolas", bold=True)
            ctx.restore()
            hm.snowfall(ctx, t, 140, 600, seed=3)
        else:                                                  # touchdown beside the tricolour, pull back
            u = clamp((t - s_) / max(.6, d - s_))
            ctx.save()
            camera(ctx, lerp(1.14, 1.0, ease_in_out(u)), 560, 900)
            hm.glacier(ctx, t, "day", 1200, key="utra2")
            rays(ctx, 300, 520, t, 1.0)
            snow_ridge(ctx, 560, 1040, 440)
            flag(ctx, 200, 1050, t, "india", 1.1, 380)
            prachand(ctx, 580, 924, .8, t, spin=lerp(1, .6, u))
            downwash(ctx, t, 580, 1050, 1 - u * .6, 320)
            ctx.restore()
            hm.snowfall(ctx, t, 30)
            flash(ctx, t, s_, (1, 1, .9), .55, .28)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Hook().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"hook": Hook, "radar": Radar, "vazan": Vazan, "hawa": Hawa, "utra": Utra}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Apache Ya Prachand: Pahadon Mein Kaun Jeetega? #shorts",
        "Apache Sabse Mashhoor... Phir Bhi Pahadon Mein Prachand Kyun? #shorts",
        "16,400 Feet Par Sirf Prachand Utarta Hai #shorts",
    ],
    "title": "Apache Ya Prachand: Pahadon Mein Kaun Jeetega? #shorts",
    "thumb_text": "APACHE VS PRACHAND",
    "queries": ["apache vs prachand", "lch prachand", "apache helicopter india"],
    "description": (
        "Apache vs Prachand: AH-64E Apache duniya ka sabse mashhoor attack helicopter hai. Uska Longbow radar door se tank "
        "dhoondhta hai aur ye 16 Hellfire missiles tak le ja sakta hai, par poore load ke saath iska vajan lagbhag 10 ton tak "
        "jaata hai. HAL ka LCH Prachand lagbhag 6 ton ka hai, aur HAL ke mutabik ye duniya ka akela attack helicopter hai jo "
        "5,000 metre (16,400 feet) par weapons ke saath utar aur udd sakta hai. Bharat ke paas dono hain: IAF ke 22 aur Army "
        "ke 6 Apache, aur 2025 mein 156 Prachand ka order.\n\n"
        "Aapki raay: Apache ki firepower, ya Prachand ki unchai? Comment mein likho.\n\n"
        "Sources: US Army AH-64E fact file, Boeing, HAL / PIB, Wikipedia (HAL Prachand), Business Standard.\n\n"
        "#Shorts #Prachand #Apache #IndianAirForce #RealityShift"
    ),
    "tags": ["apache vs prachand", "lch prachand", "prachand helicopter", "apache ah-64e", "apache india", "hal prachand",
             "attack helicopter", "siachen", "indian air force", "indian army aviation", "reality shift"],
    "hashtags": ["#Shorts", "#Prachand", "#Apache"],
    "pinned_comment": "Pahadon ki ladai mein kya zyada kaam aayega: APACHE ki firepower, ya PRACHAND ki unchai? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    hm.glacier(ctx, 1.0, "day", 1150, key="avp2")
    rays(ctx, 760, 700, 1.0, .7)
    snow_ridge(ctx, 760, 1180, 320)
    prachand(ctx, 760, 1072, .62, .4)
    apache(ctx, 300, 900, .62, .4, tilt=.06)
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, .03, .05, .14, 1)
    g.add_color_stop_rgba(.7, .03, .05, .14, .8)
    g.add_color_stop_rgba(1, .03, .05, .14, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    text(ctx, "APACHE YA", 540, 210, 130, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "PRACHAND?", 540, 390, 160, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=26)
    tag(ctx, "10 T", 300, 1180, RED, 90)
    tag(ctx, "6 T", 900, 880, GREEN, 110)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.apache_vs_prachand")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
