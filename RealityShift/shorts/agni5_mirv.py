"""Reality Shift Short - "Ek missile ke andar kai warhead chhupe the" (~22 s, 5 scenes / 10 shots).

Same shape as Meghdoot 1984 / Bana Top: a small surprising fact in line 1, one fact a line, the split warheads as the
payoff (15-20 s), loop back into the first frame. Full-frame painted art (core/figures.py for the people, painted sea,
launch island, space and control room here). Fresh angle against agni.py (range list) and agni_prime.py (rail/MaRV):
only Mission Divyastra and the MIRV split.

Facts (see SOURCES): Mission Divyastra, 11 March 2024, first flight test of Agni-5 with MIRV (Multiple Independently
Targetable Re-entry Vehicle) technology, from Dr APJ Abdul Kalam Island, Odisha; telemetry and radar stations tracked
multiple re-entry vehicles and the mission met its designed parameters; DRDO; programme led by DRDO scientist Sheena Rani
(ASL Hyderabad); Agni-5 range 5,000+ km. The number of warheads is not public, so the script says "kai".
No foreign country, city or real foreign person is shown; the targets are plain rings on the sea.

Usage:
  python make.py agni5_mirv --check | --preview | --kiki-export
  python make.py agni5_mirv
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
from core.figures import camera, contact, flag, flash, form, mix, person, soft, stroke, tube, vgrad
from shorts.chabahar import Cued

TOPIC = "AGNI 5 MIRV MISSION DIVYASTRA 11 MARCH 2024 SHEENA RANI"
OUTPUTS = {"edge": "agni5_mirv_short.mp4", "files": "agni5_mirv_short.mp4"}
LEGO = {"header": "radar", "caption": "typewriter", "transition": "shutter", "palette": "intel", "ending": "poll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "tension"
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
CYAN = hexc("#5FE8FF")

SOURCES = [
    "PIB / DRDO release 11 Mar 2024: Mission Divyastra, first flight test of indigenous Agni-5 with MIRV technology from "
    "Dr APJ Abdul Kalam Island, Odisha; telemetry and radar stations tracked multiple re-entry vehicles; mission met designed "
    "parameters - https://www.globalsecurity.org/wmd/library/news/india/2024/india-240311-india-pib01.htm",
    "PM India: PM hails Mission Divyastra, first flight test of Agni-5 with MIRV - "
    "https://www.pmindia.gov.in/en/news_updates/pm-hails-mission-divyastra-the-first-flight-test-of-indigenously-developed-agni-5-missile-with-multiple-independently-targetable-re-entry-vehicle-mirv/",
    "Business Standard: Meet Sheena Rani, the DRDO scientist behind India's Mission Divyastra (programme director, ASL Hyderabad) - "
    "https://www.business-standard.com/india-news/meet-sheena-rani-the-drdo-scientist-behind-india-s-mission-divyastra-124031300732_1.html",
    "The Week: Sheena Rani, DRDO scientist who spearheaded India's Agni-5 missile programme - "
    "https://www.theweek.in/news/india/2024/03/13/sheena-rani-kerala-scientist-who-spearheaded-india-s-agni-5-missile-programme.html",
    "Business Standard: India conducts first test of MIRV-equipped Agni-V (range over 5,000 km) - "
    "https://www.business-standard.com/external-affairs-defence-security/news/india-conducts-first-test-of-mirv-equipped-agni-5-missile-pm-hails-drodo-124031100776_1.html",
    "Agni-V (Wikipedia): range 5,000+ km, canister launched, MIRV test 11 Mar 2024 - https://en.wikipedia.org/wiki/Agni-V",
]

SPEC = [
    {"key": "udi", "accent": CYAN, "text": "", "visual": "Agni-5 climbs over the sea at dusk; the camera x-rays the nose: several warheads packed inside",
     "vo": [("hook", [("मिशन दिव्यास्त्र में", "MISSION DIVYASTRA MEIN"), ("एक मिसाइल उड़ी,", "EK MISSILE UDI,"),
                      ("तो अंदर कई वॉरहेड", "TO ANDAR KAI WARHEAD"), ("छुपे थे।", "CHHUPE THE.")])]},
    {"key": "rani", "accent": SAFFRON, "text": "", "visual": "DRDO scientist Sheena Rani in the control room; the canister on Kalam Island fires the missile",
     "vo": [("tell", [("शीना रानी की टीम ने", "SHEENA RANI KI TEAM NE"), ("अग्नि पांच छोड़ी,", "AGNI 5 CHHODI,"),
                      ("तो वो अंतरिक्ष तक", "TO VO ANTARIKSH TAK"), ("चढ़ गई।", "CHADH GAYI.")])]},
    {"key": "nok", "accent": GOLD, "text": "", "visual": "In space the nose shell opens; the bus lets the warheads go one by one",
     "vo": [("build", [("ऊपर जाकर नोक खुली,", "UPAR JAAKAR NOK KHULI,"), ("तो वॉरहेड एक एक करके", "TO WARHEAD EK EK KARKE"), ("अलग हुए।", "ALAG HUE.")])]},
    {"key": "nishane", "accent": RED, "text": "", "visual": "Each warhead turns down, glowing, toward its own ring on the sea; separate splashes",
     "vo": [("punch", [("हर वॉरहेड नीचे मुड़ा,", "HAR WARHEAD NEECHE MUDA,"), ("तो अपने अलग निशाने की तरफ", "TO APNE ALAG NISHANE KI TARAF"),
                       ("चल पड़ा।", "CHAL PADA.")])]},
    {"key": "bharat", "accent": GREEN, "text": "", "visual": "Control room cheers at the split tracks; sunrise, tricolour and one trail fanning into many; loop",
     "vo": [("punch", [("एक मिसाइल से कई निशाने,", "EK MISSILE SE KAI NISHANE,"), ("यही है भारत का", "YAHI HAI BHARAT KA"), ("मिशन दिव्यास्त्र।", "MISSION DIVYASTRA.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "MISSION": CYAN, "DIVYASTRA": SAFFRON, "MISSILE": SKY, "ANDAR": GOLD, "KAI": GOLD, "WARHEAD": RED, "SHEENA": SAFFRON, "RANI": SAFFRON,
    "AGNI": SAFFRON, "5": SAFFRON, "ANTARIKSH": CYAN, "NOK": GOLD, "ALAG": GOLD, "NISHANE": RED, "BHARAT": GREEN,
}

fg.WHO.update({
    "rani": {"skin": (hexc("#E2A87C"), hexc("#B47650"), hexc("#5E3420")), "cloth": (hexc("#E8707A"), hexc("#A8283E"), hexc("#4A0E1C")), "hat": "bun",
             "hair": "#1C1418", "age": 0.2, "iris": "#2A1A10", "woman": True, "medals": 0},
    "vaigyanik": {"skin": fg.TAN, "cloth": fg.COAT, "hat": "hair", "hair": "#2A2226", "tache": "#2A2226", "age": 0.5, "iris": "#3A2414",
                  "glasses": True, "medals": 0},
})

BODY = (hexc("#FFFFFF"), hexc("#CDD3DB"), hexc("#5E6672"))
RV_SKIN = (hexc("#8A929E"), hexc("#3E444E"), hexc("#14161C"))


# ============================================================ the missile

def plume(ctx, t, ln, r, a=1.0):
    """Rocket flame along local +y from the nozzle (local units)."""
    for k in range(10):
        q = ((k / 10) + t * 1.6) % 1
        soft(ctx, 14 * math.sin(t * 9 + k), 40 + ln * q, r * (.7 + 1.4 * q), r * (1.0 + 1.6 * q), hexc("#FFB060"), .35 * a * (1 - q))
    soft(ctx, 0, 70, r * 1.15, r * 2.4, hexc("#FF6A1A"), .9 * a)
    soft(ctx, 0, 50, r * .7, r * 1.6, hexc("#FFD070"), .95 * a)
    soft(ctx, 0, 30, r * .4, r * .8, hexc("#FFFBE8"), a)


def rv(ctx, x, y, s, ang=0.0, plasma=0.0, t=0.0, edge=None):
    """A re-entry vehicle (warhead cone); its tip points along local -y, rotated by ang."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if plasma > 0:
        for k in range(8):                                      # glowing wake behind the base
            q = k / 8
            soft(ctx, 6 * math.sin(t * 20 + k), 40 + 170 * q, 30 * (1 - .5 * q), 70 * (1 - .3 * q), hexc("#FF8A3A"), .45 * plasma * (1 - q))
        soft(ctx, 0, -34, 40, 46, hexc("#FFE6A0"), .8 * plasma)
    form(ctx, [(0, -64), (8, -50), (22, 8), (24, 22), (-24, 22), (-22, 8), (-8, -50)], RV_SKIN[0], RV_SKIN[2], (-20, -40), (24, 20), k=.08, w=1.6,
         blobs=[(-10, -12, 6, 30, (1, 1, 1), .35)])
    form(ctx, [(-24, 22), (24, 22), (20, 32), (-20, 32)], hexc("#5A606A"), hexc("#1A1C22"), (0, 22), (0, 32), k=.05, w=1.2)
    if edge:
        smooth(ctx, [(0, -64), (8, -50), (22, 8), (24, 22), (-24, 22), (-22, 8), (-8, -50)], k=.08)
        stroke(ctx, edge, 3, .9)
    if plasma > 0:
        soft(ctx, 0, -56, 16, 16, hexc("#FFF6D8"), .9 * plasma)
    ctx.restore()


def smooth(ctx, pts, k=1 / 6):
    fg.smooth(ctx, pts, k=k)


NOSE = [(-44, -700), (-43, -752), (-34, -808), (-18, -858), (0, -884), (18, -858), (34, -808), (43, -752), (44, -700)]


def agni(ctx, x, y, s, ang=0.0, t=0.0, burn=1.0, xray=0.0, stages=2, nose=True):
    """Agni-5 from the side: tail at (x, y), nose along local -y, ~880 long at s=1. stages=1 draws only the top stage."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    y0 = 0 if stages == 2 else -470
    ctx.translate(0, -y0)
    if burn > 0:
        ctx.save()
        ctx.translate(0, y0)
        plume(ctx, t, 520, 40, burn)
        ctx.restore()
    form(ctx, [(-34, y0 + 4), (34, y0 + 4), (44, y0 - 30), (-44, y0 - 30)], hexc("#4A4E56"), hexc("#16181C"), (0, y0), (0, y0 - 30), k=.04, w=1.4)
    tube(ctx, [(0, y0 - 24), (0, -700)], [44, 44], BODY, 10)
    for yb in (-240, -470):                                     # stage joints
        if yb > y0 - 30:
            continue
        ctx.rectangle(-45, yb - 7, 90, 14)
        rgba(ctx, hexc("#2A2E36"))
        ctx.fill()
    for k in range(4):                                          # roll pattern on the lower stage
        if y0 == 0:
            ctx.rectangle(-44 if k % 2 else 0, -60 - 46 * k, 44, 46)
            rgba(ctx, hexc("#1E2228"), .75)
            ctx.fill()
    aw.tricolour(ctx, -22, -560, 30, 20)
    if xray > 0:
        for k, (dx, dy, a) in enumerate(((-18, -760, -.12), (18, -760, .12), (0, -812, 0.0))):
            rv(ctx, dx, dy, .62, a, edge=CYAN)
        glow(ctx, 0, -780, 120, CYAN, .45 * xray)
    if nose:
        if xray > 0:
            ctx.push_group()
        form(ctx, NOSE, BODY[0], BODY[2], (-40, -860), (44, -700), k=.1, w=1.6, blobs=[(-16, -790, 10, 60, (1, 1, 1), .6)])
        ctx.rectangle(-45, -706, 90, 10)
        rgba(ctx, hexc("#2A2E36"))
        ctx.fill()
        if xray > 0:
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(1 - .82 * xray)
            smooth(ctx, NOSE)
            stroke(ctx, CYAN, 4, .9 * xray)
            q = (t * .8) % 1                                    # scan line over the nose
            yy = lerp(-880, -700, q)
            line(ctx, [(-50, yy), (50, yy)], CYAN, 3, .8 * xray)
    ctx.restore()


def shell_half(ctx, x, y, s, ang, side):
    """One half of the opened nose shell (side -1 left, 1 right), pivot at its base."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    pts = [p for p in NOSE if p[0] * side >= 0]
    pts = ([(0, -700)] + pts) if side > 0 else (pts + [(0, -700)])
    ctx.translate(0, 700)
    form(ctx, pts, BODY[0], BODY[2], (-40, -860), (44, -700), k=.08, w=1.6)
    ctx.restore()


def bus(ctx, x, y, s, ang, t, left):
    """Top stage with the warhead bus: left = how many RVs still sit on it (of 4)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    tube(ctx, [(0, 0), (0, -200)], [44, 44], BODY, 10)
    form(ctx, [(-50, -200), (50, -200), (46, -250), (-46, -250)], hexc("#C8B068"), hexc("#5A4A20"), (-50, -250), (50, -200), k=.04, w=1.4)
    for k in range(4):
        if k >= 4 - left:
            dx = (-36, 36, -14, 14)[k]
            rv(ctx, dx, -290 - (20 if k > 1 else 0), .7, .25 * (-1 if dx < 0 else 1))
    for k in range(3):                                         # small thruster puffs
        if math.sin(t * 6 + k * 2) > .5:
            soft(ctx, (-56, 56, 0)[k], -226, 20, 12, (1, 1, 1), .6)
    ctx.restore()


# ============================================================ places

def _coast(c, mood):
    sky = {"dusk": ((0, "#16123A"), (.25, "#3A2A6A"), (.45, "#A8487A"), (.56, "#FF8A4A"), (.62, "#FFC880")),
           "dawn": ((0, "#1A3A78"), (.3, "#4A7ABA"), (.5, "#F2A870"), (.6, "#FFE0A0"))}[mood]
    vgrad(c, sky, 0, 1210)
    sx, sy = (760, 1120) if mood == "dusk" else (360, 1110)
    glow(c, sx, sy, 520, hexc("#FFD28A"), .8)
    circle(c, sx, sy, 62, hexc("#FFF2D0"))
    for k, (x, y, s) in enumerate(((140, 520, .9), (620, 400, 1.1), (980, 700, .8), (300, 840, .7))):
        fg.cloud(c, x, y, s, hexc("#FFC4A0") if mood == "dusk" else hexc("#FFFFFF"), hexc("#6A4A7A") if mood == "dusk" else hexc("#9AB0CC"), k)
    g = cairo.LinearGradient(0, 1160, 0, H)
    for at, col in ((0, "#7A5A8A" if mood == "dusk" else "#6A9AC8"), (.15, "#2A3E6A"), (1, "#081428")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.rectangle(fg.SPAN[0], 1160, fg.SPAN[1] - fg.SPAN[0], H + 200 - 1160)
    c.set_source(g)
    c.fill()
    for k in range(60):                                        # sun path glints on the water
        y = 1180 + 700 * rnd(k, 3) ** 1.6
        w = 20 + 90 * rnd(k, 4) * (1 - (y - 1160) / 900)
        soft(c, sx + (rnd(k, 5) - .5) * (80 + (y - 1160) * .6), y, w, 3 + 3 * rnd(k, 6), hexc("#FFD8A0"), .5)
    for k in range(40):
        y = 1200 + 720 * rnd(k, 7)
        soft(c, -100 + 1300 * rnd(k, 8), y, 60 + 80 * rnd(k, 9), 4, hexc("#8AA8D0"), .25)


def coast(ctx, mood="dusk"):
    fg.stamp(ctx, fg.cached(("agni5_coast", mood), lambda c: _coast(c, mood)))


def _island(c):
    """Kalam Island: a low sandy strip with casuarina trees and a gantry tower (the canister truck stands on it)."""
    form(c, [(-220, 1210), (60, 1150), (420, 1140), (800, 1150), (1300, 1196), (1300, 1260), (-220, 1260)], hexc("#E8C890"), hexc("#7A5A38"),
         (0, 1140), (0, 1250), k=.1, w=0)
    for k in range(16):
        x = -120 + 90 * k + 30 * rnd(k, 2)
        h = 70 + 60 * rnd(k, 3)
        if 380 < x < 720:
            continue
        line(c, [(x, 1160), (x + 4, 1160 - h)], hexc("#2A2A22"), 4)
        soft(c, x + 4, 1160 - h, 26, 46, hexc("#1E3A26"), .95)
    for j in range(6):                                         # gantry tower
        y = 1150 - 50 * j
        line(c, [(840, y), (840, y - 50)], hexc("#3A3E48"), 5)
        line(c, [(890, y), (890, y - 50)], hexc("#3A3E48"), 5)
        line(c, [(840, y), (890, y - 50)], hexc("#3A3E48"), 2.4)
    line(c, [(830, 850), (900, 850)], hexc("#3A3E48"), 6)
    circle(c, 865, 840, 6, hexc("#FF4A3A"))


def island(ctx):
    fg.stamp(ctx, fg.cached("agni5_island", _island))


def _space(c, dark=1.0):
    vgrad(c, ((0, "#02030A"), (.6, "#060C22"), (1, "#0E2050")))
    for k in range(220):
        circle(c, -200 + 1480 * rnd(k, 2), -100 + 2100 * rnd(k, 3), .8 + 2.0 * rnd(k, 4) ** 3, (1, 1, 1), .4 + .6 * rnd(k, 5))
    cx, cy, r = 540, 3300, 1900                                # the Earth below, its limb glowing
    glow(c, cx, cy, r + 160, hexc("#5AB0FF"), .55)
    g = cairo.RadialGradient(cx - 300, cy - r, 100, cx, cy, r)
    g.add_color_stop_rgb(0, *hexc("#3A8ADA"))
    g.add_color_stop_rgb(.5, *hexc("#1A4A9A"))
    g.add_color_stop_rgb(1, *hexc("#081A44"))
    c.arc(cx, cy, r, 0, math.tau)
    c.set_source(g)
    c.fill()
    c.save()
    c.arc(cx, cy, r, 0, math.tau)
    c.clip()
    for k in range(30):                                        # cloud bands
        an = -math.pi / 2 + (rnd(k, 6) - .5) * 1.1
        rr = r - 40 - 300 * rnd(k, 7)
        soft(c, cx + rr * math.cos(an), cy + rr * math.sin(an), 120 + 120 * rnd(k, 8), 18 + 20 * rnd(k, 9), (1, 1, 1), .5, an + math.pi / 2)
    c.restore()
    c.new_sub_path()
    c.arc(cx, cy, r + 4, math.pi * 1.1, math.pi * 1.9)
    stroke(c, hexc("#9AE0FF"), 10, .7)


def space(ctx):
    fg.stamp(ctx, fg.cached("agni5_space", _space))


def _high(c):
    """Looking down from very high: dark sky on top, a curved horizon, the sea far below."""
    vgrad(c, ((0, "#040818"), (.22, "#10245A"), (.34, "#4A8ACC"), (.38, "#BFE4FF")), 0, 760)
    for k in range(80):
        circle(c, -200 + 1480 * rnd(k, 12), 420 * rnd(k, 13) ** 1.5, .8 + 1.6 * rnd(k, 14) ** 3, (1, 1, 1), .5 * rnd(k, 15))
    g = cairo.LinearGradient(0, 700, 0, H)
    for at, col in ((0, "#8AB8DA"), (.12, "#2A6AA0"), (.5, "#164A7E"), (1, "#0A2A50")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.move_to(fg.SPAN[0], 760)
    c.curve_to(200, 690, 880, 690, fg.SPAN[1], 760)
    c.line_to(fg.SPAN[1], H + 200)
    c.line_to(fg.SPAN[0], H + 200)
    c.close_path()
    c.set_source(g)
    c.fill()
    for k in range(26):                                        # clouds far below
        y = 760 + 1100 * rnd(k, 16) ** 1.3
        z = (y - 700) / 1200
        soft(c, -100 + 1300 * rnd(k, 17), y, 90 + 220 * z, 14 + 40 * z, (1, 1, 1), .55)
    glow(c, 540, 700, 700, hexc("#DFF4FF"), .35)


def high(ctx):
    fg.stamp(ctx, fg.cached("agni5_high", _high))


RINGS = [(190, 930, .55), (470, 820, .45), (760, 900, .5), (900, 1060, .62)]


def ring(ctx, x, y, s, t, hit=0.0):
    for k in range(3):
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, .32)
        ctx.arc(0, 0, s * (60 + 40 * k + 8 * math.sin(t * 3 + k)), 0, math.tau)
        ctx.restore()
        stroke(ctx, RED if hit <= 0 else GOLD, 5 - k, .8 - .2 * k)
    if hit > 0:
        q = clamp(hit)
        p = 1 - (1 - q) ** 3
        for k in range(7):                                     # water column with spray
            soft(ctx, x + 40 * s * (rnd(k, 3) - .5), y - 280 * s * p * (k + 1) / 7, (70 + 30 * k / 7) * s, 90 * s, (1, 1, 1), .8 * (1 - q * .5))
        soft(ctx, x, y - 40 * s, 260 * s * p, 70 * s * p, (1, 1, 1), .7 * (1 - q * .4))
        soft(ctx, x, y - 60 * s, 160 * s, 160 * s, hexc("#FFE0A0"), .9 * max(0.0, 1 - q * 2.5))


def _room(c):
    """DRDO mission control: a dark hall, a curved wall of screens, consoles down to the bottom edge."""
    vgrad(c, ((0, "#060A16"), (.5, "#0C1428"), (1, "#04060C")))
    form(c, [(-200, 160), (1280, 160), (1280, 860), (-200, 860)], hexc("#0E2440"), hexc("#06101E"), (0, 160), (0, 860), k=.02, w=0)
    for j in range(3):
        for i in range(4):
            x, y = -120 + 340 * i, 190 + 220 * j
            rrect(c, x, y, 320, 200, 8)
            rgba(c, hexc("#0A3050"))
            c.fill_preserve()
            stroke(c, hexc("#2A6A9A"), 3, .9)
            for k in range(6):
                line(c, [(x + 20, y + 30 + 26 * k), (x + 20 + 200 * rnd(i * 9 + j, k), y + 30 + 26 * k)], hexc("#3A9ACA"), 4, .5)
    glow(c, 540, 480, 700, hexc("#2A8ACA"), .3)
    form(c, [(-200, 1320), (1280, 1320), (1280, H + 200), (-200, H + 200)], hexc("#2A3448"), hexc("#0A0E16"), (0, 1320), (0, 1900), k=.02, w=0)
    for i in range(5):
        x = -80 + 260 * i
        form(c, [(x, 1340), (x + 220, 1340), (x + 240, 1440), (x - 20, 1440)], hexc("#1A2A44"), hexc("#060A14"), (x, 1340), (x, 1440), k=.03, w=2,
             edge=hexc("#3A6A9A"))
        for k in range(5):
            circle(c, x + 30 + 40 * k, 1400, 5, hexc(("#5FE08A", "#FFD166", "#5FE8FF", "#FF6A5A", "#5FE08A")[k]), .9)


def room(ctx):
    fg.stamp(ctx, fg.cached("agni5_room", _room))


def big_screen(ctx, t, u, hits=0.0):
    """The track on the main screen: one line climbing, then splitting into four (no map, no names)."""
    x0, y0, x1 = 120, 760, 960
    pts = [(lerp(x0, 560, q), y0 - 420 * math.sin(math.pi * q * .5)) for q in [j / 30 for j in range(31)]]
    n = int(30 * clamp(u * 2))
    if n > 1:
        line(ctx, pts[:n + 1], CYAN, 6, .95)
    if u > .5:
        p = clamp((u - .5) * 2)
        for k, (tx, ty) in enumerate(((700, 720), (800, 660), (880, 760), (960, 700))):
            seg = [(lerp(560, tx, v), 340 + (ty - 340) * v ** 1.6) for v in [p * j / 20 for j in range(21)]]
            line(ctx, seg, GOLD if hits > 0 else RED, 5, .95)
            if hits > 0:
                circle(ctx, tx, ty, 14 + 6 * math.sin(t * 6 + k), GOLD, .9)
    glow(ctx, 560, 340, 60, CYAN, .5 + .3 * math.sin(t * 5))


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


def canister_truck(ctx, x, y, s, t, open_=1.0):
    """The road-mobile launcher: a long cab and trailer, the canister raised upright at its rear."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    green = (hexc("#9AA868"), hexc("#5E6A3A"), hexc("#262C16"))
    form(ctx, [(-520, -40), (-520, -170), (-430, -200), (-360, -200), (-360, -40)], green[0], green[2], (-520, -200), (-360, -40), k=.05, w=2)
    rrect(ctx, -500, -180, 60, 50, 6)
    rgba(ctx, hexc("#9ACCE8"))
    ctx.fill()
    form(ctx, [(-360, -40), (-360, -110), (300, -110), (300, -40)], green[1], green[2], (0, -110), (0, -40), k=.02, w=2)
    for k in range(7):
        x0 = -470 + 110 * k if k < 2 else -280 + 90 * k
        circle(ctx, x0, -30, 34, hexc("#14161A"))
        circle(ctx, x0, -30, 15, hexc("#8A929A"))
    tube(ctx, [(240, -110), (240, -1080)], [70, 70], green, 10)
    form(ctx, [(170, -1080), (310, -1080), (300, -1110), (180, -1110)], green[0], green[2], (170, -1110), (310, -1080), k=.03, w=1.6)
    line(ctx, [(110, -110), (200, -700)], hexc("#3A3E36"), 14)
    ctx.restore()


# ============================================================ scenes

class Udi(Cued):
    def beats(self, d):
        return {"a": max(1.3, self.cue("ANDAR", d * .45) - .1)}

    def events(self, d):
        return [(0.04, "whoosh"), (self.beats(d)["a"], "zap"), (self.beats(d)["a"] + .15, "shimmer")]

    def draw(self, ctx, t, d):
        a = self.beats(d)["a"]
        if t < a:                                              # wide: the climb over the sea at dusk
            u = clamp(t / a)
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 800)
            coast(ctx, "dusk")
            island(ctx)
            mx, my = 600 + 40 * u, 820 - 120 * u
            aw.smoke(ctx, t, mx - 40, my + 130, -480, 560, n=18, r=46, col="#E8DCD0", a=.75, fire=False)
            line(ctx, [(mx - 40, my + 120), (300, 1150)], hexc("#FFF2E0"), 10, .5)
            agni(ctx, mx, my, .62, .12, t)
            ctx.restore()
        else:                                                  # close-up x-ray of the nose
            u = clamp((t - a) / max(.6, d - a))
            ctx.save()
            vgrad(ctx, ((0, "#0A0E2A"), (.5, "#2A2A6A"), (1, "#8A4A7A")))
            for k in range(40):
                circle(ctx, 1080 * rnd(k, 31), 1300 * rnd(k, 32), 1.6, (1, 1, 1), .5 * rnd(k, 33))
            for k in range(8):                                 # speed streaks
                y = (k * 260 + t * 1600) % 2200 - 200
                line(ctx, [(120 + 120 * k, y), (130 + 120 * k, y + 220)], (1, 1, 1), 2, .25)
            camera(ctx, lerp(1.0, 1.1, ease_in_out(u)), 540, 640)
            agni(ctx, 540, 2150 + 20 * math.sin(t * 2), 1.9, 0.0, t, burn=0, xray=clamp((t - a) / .35))
            ctx.restore()
            flash(ctx, t, a, CYAN, .5, .25)


class Rani(Cued):
    def beats(self, d):
        return {"g": max(1.4, self.cue("AGNI", d * .4) - .1)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["g"], "boom"), (self.beats(d)["g"] + .3, "whoosh")]

    def draw(self, ctx, t, d):
        g = self.beats(d)["g"]
        if t < g:                                              # Sheena Rani watches the countdown
            u = clamp(t / g)
            close_up(ctx, t, "rani", "calm", lerp(2.7, 3.0, ease_in_out(u)), 700, lambda c, q: room(c), tint="#06101E", shade_a=.25,
                     warm="#7AD0FF", lit="#9AE0FF", lit_a=.35, look=(.35, -.35))
            for k in range(3):                                 # screen light flicker on her face
                soft(ctx, 820, 300 + 200 * k, 240, 120, CYAN, .08 + .05 * math.sin(t * 7 + k))
        else:                                                  # the canister on Kalam Island fires
            u = clamp((t - g) / max(.8, d - g))
            ctx.save()
            rise = 1100 * ease_in_out(u) ** 1.3
            camera(ctx, lerp(1.15, 1.0, ease_in_out(u)), 600, lerp(860, 520, ease_in_out(u)))
            coast(ctx, "dusk")
            island(ctx)
            ty = 1050 - rise                                   # tail of the missile, starts inside the canister
            if ty < 512:                                       # trail from the canister mouth
                line(ctx, [(619, ty + 30), (619, 512)], hexc("#FFE6C0"), 30, .35)
                line(ctx, [(619, ty + 30), (619, 512)], (1, 1, 1), 10, .7)
            agni(ctx, 619, ty, .5, 0.0, t, burn=clamp((512 - ty) / 120))
            canister_truck(ctx, 470, 1200, .62, t)
            q = clamp((t - g) / .8)
            for k in range(10):                                # the launch gas puff around the canister mouth
                an = math.tau * k / 10
                soft(ctx, 619 + 140 * q * math.cos(an), 520 + 60 * q * math.sin(an), 70 + 60 * q, 50 + 40 * q, hexc("#F4ECE2"), .7 * (1 - .5 * q))
            aw.smoke(ctx, t, 640, 1180, -360, 30, n=12, r=60, col="#F0E6DA", a=.7, fire=False)
            aw.smoke(ctx, t + .4, 640, 1180, 360, 20, n=12, r=60, col="#E4D8CC", a=.7, fire=False)
            ctx.restore()
            flash(ctx, t, g, (1, .9, .7), .55, .3)


class Nok(Cued):
    def beats(self, d):
        o = max(.9, self.cue("NOK", d * .2) - .1)
        return {"o": o, "w": max(o + 1.0, self.cue("WARHEAD", d * .5) - .1)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["o"], "pop"), (b["w"], "zap"), (b["w"] + .6, "tick"), (b["w"] + 1.2, "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["w"]:                                         # wide in space: the shell opens
            u = clamp(t / b["w"])
            q = clamp((t - b["o"]) / .9)
            ctx.save()
            camera(ctx, lerp(1.0, 1.15, ease_in_out(u)), 540, 800)
            space(ctx)
            x, y, ang = 470 + 60 * u, 1100 - 60 * u, .5
            ctx.translate(x, y)
            ctx.rotate(ang)
            ctx.scale(.9, .9)
            agni(ctx, 0, 0, 1.0, 0.0, t, burn=.8, stages=1, nose=q <= 0)
            if q > 0:                                          # nose base sits at local y = -230
                for dx, dy in ((-18, -60), (18, -60), (0, -112)):
                    rv(ctx, dx, -230 + dy, .62, dx / 150)
                for side in (-1, 1):
                    shell_half(ctx, side * 200 * q, -230 - 60 * q, 1.0, side * 1.4 * q, side)
            ctx.restore()
            flash(ctx, t, b["o"], (1, 1, 1), .4, .2)
        else:                                                  # close: the bus lets them go one by one
            u = clamp((t - b["w"]) / max(.8, d - b["w"]))
            ctx.save()
            camera(ctx, lerp(1.05, 1.0, u), 540, 800)
            space(ctx)
            gone = min(4, int(u * 5))
            bus(ctx, 520, 1040, 1.3, .35, t, 4 - gone)
            for k in range(gone):                              # released ones drift apart
                age = u * 5 - k
                dirx = (-1, 1, -.4, .6)[k]
                age = min(age, 2.2)
                rv(ctx, 620 + dirx * 120 * age, 560 - 40 * age + 60 * k, 1.0, .35 + dirx * .3)
                soft(ctx, 620 + dirx * 120 * age, 620 - 40 * age + 60 * k, 30, 30, (1, 1, 1), .25 * clamp(1 - (age % 1)))
            ctx.restore()


class Nishane(Cued):
    def beats(self, d):
        return {"h": max(1.6, self.cue("TARAF", d * .45) - .1)}

    def events(self, d):
        h = self.beats(d)["h"]
        return [(0.1, "whoosh"), (h + .2, "boom"), (h + .5, "boom"), (h + .8, "boom"), (h + 1.1, "boom")]

    def draw(self, ctx, t, d):
        h = self.beats(d)["h"]
        if t < h:                                              # wide from high: four glowing paths to four rings
            u = clamp(t / h)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 800)
            high(ctx)
            for k, (x, y, s) in enumerate(RINGS):
                ring(ctx, x, y, s, t)
            for k, (x, y, s) in enumerate(RINGS):
                p = clamp(u * 1.15 - .08 * k)
                pts = [(lerp(540 + 40 * (k - 1.5), x, v) + 160 * (k - 1.5) * math.sin(math.pi * v) * .6, lerp(120, y - 30, v ** 1.4)) for v in [p * j / 24 for j in range(25)]]
                line(ctx, pts, hexc("#FFB060"), 14, .35)
                line(ctx, pts, hexc("#FFF0C8"), 4, .9)
                x1, y1 = pts[-1]
                x0, y0 = pts[-2]
                rv(ctx, x1, y1, .6, math.atan2(y1 - y0, x1 - x0) + math.pi / 2, plasma=1, t=t)
            ctx.restore()
        else:                                                  # lower: separate splashes, one after another
            u = clamp((t - h) / max(.8, d - h))
            ctx.save()
            camera(ctx, lerp(1.25, 1.15, ease_in_out(u)), 540, 920)
            high(ctx)
            for k, (x, y, s) in enumerate(RINGS):
                tk = h + .2 + .3 * k
                ring(ctx, x, y, s, t, hit=clamp((t - tk) / .6) if t > tk else 0)
                if t < tk:
                    p = clamp(1 - (tk - t) / .5)
                    rv(ctx, lerp(x - 60, x, p), lerp(y - 380, y - 30, p), .55, -.15 + math.pi, plasma=1, t=t)
                    line(ctx, [(x - 120, y - 700), (lerp(x - 60, x, p), lerp(y - 380, y - 30, p))], hexc("#FFE6B0"), 5, .7)
            ctx.restore()
            for k in range(4):
                flash(ctx, t, h + .2 + .3 * k, (1, .95, .8), .25, .15)


class Bharat(Cued):
    def beats(self, d):
        return {"b": max(1.4, self.cue("BHARAT", d * .45) - .1)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["b"], "shimmer"), (self.beats(d)["b"] + .1, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        if t < b:                                              # the control room cheers at four hits
            u = clamp(t / b)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 900)
            room(ctx)
            big_screen(ctx, t, 1.0, hits=1.0)
            for x, y, s, w, pose, flip in ((280, 1560, .95, "vaigyanik", "cheer", False), (760, 1600, 1.0, "rani", "cheer", True)):
                contact(ctx, x, y, 120 * s, .4)
                person(ctx, x, y, s, t + x, w, pose, "smile", flip=flip, lit="#9AE0FF", lit_a=.3)
            ctx.restore()
        else:                                                  # sunrise: one trail becomes four; loop
            u = clamp((t - b) / max(.6, d - b))
            ctx.save()
            camera(ctx, lerp(1.08, 1.0, ease_in_out(u)), 540, 800)
            coast(ctx, "dawn")
            island(ctx)
            p = clamp(.4 + u * 1.2)
            trunk = [(380 + 160 * v, 1150 - 760 * math.sin(math.pi * v * .5)) for v in [j / 20 for j in range(21)]]
            line(ctx, trunk, hexc("#FFF6E0"), 16, .5)
            line(ctx, trunk, (1, 1, 1), 6, .95)
            for k in range(4):
                tx = 620 + 95 * k
                pts = [(lerp(540, tx, v), 390 + (980 - 390) * v ** 1.5 + 40 * k * v) for v in [p * j / 20 for j in range(21)]]
                line(ctx, pts, hexc("#FFB060"), 12, .4)
                line(ctx, pts, hexc("#FFF2D0"), 4, .95)
                x1, y1 = pts[-1]
                x0, y0 = pts[-2]
                rv(ctx, x1, y1, .42, math.atan2(y1 - y0, x1 - x0) + math.pi / 2, plasma=.8, t=t)
            glow(ctx, 540, 390, 80, hexc("#FFF6D8"), .8)
            flag(ctx, 100, 1300, t, "india", 1.6, 560)
            ctx.restore()
            flash(ctx, t, b, (1, 1, .9), .45, .25)
            if t > d - .25:                                    # loop back into the first frame
                ctx.push_group()
                Udi().draw(ctx, 0.0, d)
                ctx.pop_group_to_source()
                ctx.paint_with_alpha(clamp((t - (d - .25)) / .25))


SCENE_CLASSES = {"udi": Udi, "rani": Rani, "nok": Nok, "nishane": Nishane, "bharat": Bharat}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]} for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "Ek Missile Mein Kai Warhead Kyun? Mission Divyastra #shorts",
        "Agni 5 Ka Raaz: Ek Missile, Kai Nishane #shorts",
        "Sheena Rani Ki Team Ne Kya Kar Dikhaya? Agni 5 MIRV #shorts",
    ],
    "title": "Ek Missile Mein Kai Warhead Kyun? Mission Divyastra #shorts",
    "thumb_text": "EK MISSILE KAI NISHANE",
    "queries": ["agni 5 mirv", "mission divyastra", "sheena rani drdo"],
    "description": (
        "Mission Divyastra: 11 March 2024 ko DRDO ne Dr APJ Abdul Kalam Island (Odisha) se Agni-5 ka pehla MIRV flight test kiya. "
        "MIRV yaani Multiple Independently Targetable Re-entry Vehicle: ek hi missile ke andar kai warhead, aur har warhead apne alag "
        "nishane ki taraf. Telemetry aur radar stations ne kai re-entry vehicles ko track kiya aur mission ne apne saare parameters poore kiye. "
        "Is programme ki agwaai DRDO scientist Sheena Rani ne ki. Agni-5 ki range 5,000 km se zyada hai. Warhead kitne the, ye public nahi hai.\n\n"
        "Bharat ka ye sach: ek missile, kai nishane. Comment mein batao, MIRV mein sabse mushkil kya hai?\n\n"
        "Sources: PIB / DRDO release (11 Mar 2024), PM India, Business Standard, The Week, Wikipedia (Agni-V).\n\n"
        "#Shorts #Agni5 #MissionDivyastra #DRDO #RealityShift"
    ),
    "tags": ["agni 5", "agni 5 mirv", "mission divyastra", "mirv", "sheena rani", "drdo", "agni v", "abdul kalam island", "indian missile",
             "reality shift"],
    "hashtags": ["#Shorts", "#Agni5", "#MissionDivyastra"],
    "pinned_comment": "Asli taakat kya hai: ek missile mein KAI WARHEAD, ya har warhead ka ALAG NISHANA chunne wala dimaag? Ek chuno 👇 Jai Hind 🇮🇳",
}


def thumbnail(ctx):
    coast(ctx, "dusk")
    island(ctx)
    targets = ((150, 1540), (390, 1680), (690, 1680), (930, 1540))
    for tx, ty in targets:
        ring(ctx, tx, ty, .9, .3)
    for tx, ty in targets:
        pts = [(lerp(540, tx, v), 620 - 260 * math.sin(math.pi * v * .7) + (ty - 80 - 620) * v ** 2) for v in [.93 * j / 24 for j in range(25)]]
        line(ctx, pts, hexc("#FFB060"), 18, .45)
        line(ctx, pts, hexc("#FFF2D0"), 6, .95)
        x1, y1 = pts[-1]
        x0, y0 = pts[-2]
        rv(ctx, x1, y1, .8, math.atan2(y1 - y0, x1 - x0) + math.pi / 2, plasma=1, t=.3)
    agni(ctx, 540, 1300, .8, 0.0, .3, burn=.9, xray=1.0)
    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, .02, .03, .10, 1)
    g.add_color_stop_rgba(.7, .02, .03, .10, .8)
    g.add_color_stop_rgba(1, .02, .03, .10, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    text(ctx, "EK MISSILE", 540, 210, 140, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=22)
    text(ctx, "KAI NISHANE!", 540, 390, 150, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=26)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.agni5_mirv")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
