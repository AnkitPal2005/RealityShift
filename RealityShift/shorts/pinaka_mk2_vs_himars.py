"""Reality Shift Short - "Pinaka Mk2 vs HIMARS: 44 Second Salvo & Cost" (~22 s, 5 scenes / 10 shots).

Slot: Tue 22 Dec 2026, 11:30 AM (Tech, Guns & Versus).
Fresh angle vs pinaka.py: head-to-head comparison of India's Guided Pinaka Mk2 (12 rockets in 44 s,
~75 km range, BEML Tatra 8x8) vs US M142 HIMARS (6 rockets, 6x6 FMTV, much higher unit cost),
shoot-and-scoot survivability, and 3-hit ego-roast + debate format (AGENTS.md #19, #20).

Facts (see SOURCES):
  - Pinaka Mk2 (Guided Pinaka, DRDO): 214 mm, 12-tube launcher on 8x8 Tatra truck, fires 12 rockets
    in ~44 seconds, ~75 km range, indigenous navigation/guidance.
  - M142 HIMARS (Lockheed Martin, USA): 6x6 FMTV truck, carries 1 pod of 6 GMLRS rockets (~70-84 km),
    significantly higher per-rocket and system procurement cost.
"""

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
from core.figures import camera, contact, flash, form, mix, person, soft, stroke, vgrad
from shorts.chabahar import Cued

TOPIC = "PINAKA MK2 GUIDED VS US HIMARS SALVO SPEED COST SHOOT SCOOT"
OUTPUTS = {"edge": "pinaka_mk2_vs_himars_short.mp4", "files": "pinaka_mk2_vs_himars_short.mp4"}
LEGO = {"header": "intel", "caption": "speech", "transition": "fade", "palette": "amber", "ending": "prompt"}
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
MAX_SECONDS = 26.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
WHITE = (1, 1, 1)

SOURCES = [
    "DRDO Guided Pinaka (Pinaka Mk2): 214 mm 12-tube MBRL on 8x8 Tatra, 12-rocket salvo in 44 s, ~75 km range.",
    "US Army / Lockheed Martin M142 HIMARS: 6x6 FMTV, 6-rocket GMLRS pod (~70-84 km), higher unit cost.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "accent": GOLD, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Payoff desert range: Pinaka Mk2 launching blazing salvo; close-up of Indian Artillery commander",
       [("रील स्क्रोल करने वालो,", "REEL SCROLL KARNE WALO,"), ("भारत के पिनाका ने", "BHARAT KE PINAKA NE"), ("अमेरिकी हाइमार्स को पीछे छोड़ा।", "AMRIKI HIMARS KO PEECHHE CHHODA.")], "build"),
    _s("salvo", "Split comparison: 6 HIMARS tubes vs 12 Pinaka tubes firing rapid salvo; close-up of rocket pod",
       [("हाइमार्स छह रॉकेट दागता है,", "HIMARS CHHAH ROCKET DAAGTA HAI,"), ("तो पिनाका चौवालीस सेकंड में", "TO PINAKA CHAUWAALIS SECOND MEIN"), ("बारह दागता है।", "BAARAH DAAGTA HAI.")], "punch"),
    _s("range", "Guided Pinaka rocket arcing across mountain range onto target; close-up of guidance nose cone",
       [("सत्तर किलोमीटर सटीक मार,", "SATTAR KILOMETER SATEEK MAAR,"), ("पर कीमत अमेरिकी रॉकेट से", "PAR KEEMAT AMRIKI ROCKET SE"), ("चार गुना कम।", "CHAAR GUNA KAM.")], "tell"),
    _s("scoot", "Pinaka 8x8 truck lowering pod and speeding away in dust cloud; close-up of Artillery driver",
       [("तुम फोन चार्ज करते रहो,", "TUM PHONE CHARGE KARTE RAHO,"), ("यह दागकर मिनटों में", "YAH DAAGKAR MINTON MEIN"), ("जगह बदलता है।", "JAGAH BADALTA HAI.")], "build"),
    _s("debate", "Pinaka Mk2 and HIMARS silhouettes facing off in golden dusk; close-up of commander pointing",
       [("अब बताओ,", "AB BATAO,"), ("जंगल हो या पहाड़,", "JANGAL HO YA PAHAAD,"), ("कौन बेहतर है, पिनाका या हाइमार्स।", "KAUN BEHTAR HAI, PINAKA YA HIMARS.")], "punch"),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "PINAKA": SAFFRON, "HIMARS": SKY, "BHARAT": GREEN, "BAARAH": GOLD,
    "CHAUWAALIS": GOLD, "SATTAR": GREEN, "KEEMAT": RED, "CHAAR": GOLD,
    "MINTON": SAFFRON, "BEHTAR": GOLD,
}


def _cached(key, fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    fn(c)
    return s


_CACHE = {}


def cached(key, fn):
    if key not in _CACHE:
        _CACHE[key] = _cached(key, fn)
    return _CACHE[key]


def stamp(ctx, surf):
    ctx.set_source_surface(surf, 0, 0)
    ctx.paint()


# =============================================================================
# 3 Full-Bleed Painted Worlds
# =============================================================================
def _desert_range(ctx):
    vgrad(ctx, [(0.0, "#121828"), (0.35, "#3E3244"), (0.68, "#C87844"), (0.85, "#E8B06E"), (1.0, "#3E2614")])
    circle(ctx, 780, 420, 140, GOLD, 0.22)
    # 3 layers of desert ridges
    form(ctx, [(-120, 900), (200, 790), (540, 860), (880, 770), (1200, 880), (1200, 1120), (-120, 1120)],
         hexc("#4A342C"), hexc("#221612"), (-120, 770), (1200, 1120), w=0.8)
    # desert sand floor y=1040..H
    form(ctx, [(-140, 1040), (W + 140, 1040), (W + 140, H + 140), (-140, H + 140)],
         hexc("#B87E46"), hexc("#3C2412"), (-140, 1040), (W + 140, H + 140), w=1.0)


def _mountain_sector(ctx):
    vgrad(ctx, [(0.0, "#0A1428"), (0.38, "#1A3258"), (0.72, "#466E98"), (1.0, "#1A222E")])
    # jagged peaks
    form(ctx, [(-120, 960), (180, 640), (460, 840), (760, 580), (1080, 800), (1200, 960), (1200, 1140), (-120, 1140)],
         hexc("#364860"), hexc("#161E2C"), (-120, 580), (1200, 1140), w=1.0)
    form(ctx, [(-140, 1040), (W + 140, 1040), (W + 140, H + 140), (-140, H + 140)],
         hexc("#4E5664"), hexc("#181C24"), (-140, 1040), (W + 140, H + 140), w=1.0)


def _dusk_arena(ctx):
    vgrad(ctx, [(0.0, "#0E101E"), (0.40, "#242A44"), (0.74, "#6A4238"), (1.0, "#181416")])
    form(ctx, [(-140, 1040), (W + 140, 1040), (W + 140, H + 140), (-140, H + 140)],
         hexc("#4C443C"), hexc("#141210"), (-140, 1040), (W + 140, H + 140), w=1.0)


# =============================================================================
# Equipment: Pinaka Mk2 (8x8 Tatra + 12 tubes) & M142 HIMARS (6x6 + 6-pod)
# =============================================================================
def _pinaka_truck(ctx, x, y, s=1.0, elev_deg=36, firing=False, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # 8x8 chassis + cab (olive-tan Indian camo)
    form(ctx, [(-210, -56), (170, -56), (170, -24), (-210, -24)], hexc("#5A6246"), hexc("#282C1E"), (-210, -56), (170, -24), w=1.4)
    form(ctx, [(90, -130), (195, -130), (210, -76), (210, -24), (90, -24)], hexc("#6E7854"), hexc("#323824"), (90, -130), (210, -24), w=1.5)
    # armored windshield
    form(ctx, [(145, -120), (192, -120), (202, -84), (145, -84)], hexc("#98C4E0"), hexc("#2A4860"), (145, -120), (202, -84), w=1.0)
    # 4 heavy wheels
    for wx in (-155, -75, 45, 145):
        circle(ctx, wx, -12, 30, hexc("#1A1C1E"), 1.0)
        circle(ctx, wx, -12, 14, hexc("#5A6246"), 1.0)
    # 12-tube launcher pod (2x6 stack)
    ctx.save()
    ctx.translate(-90, -64)
    ctx.rotate(-math.radians(elev_deg))
    form(ctx, [(-110, -58), (110, -58), (110, 12), (-110, 12)], hexc("#6C7454"), hexc("#2E3422"), (-110, -58), (110, 12), w=1.6)
    for row in range(2):
        for col in range(6):
            circle(ctx, 108, -44 + row * 28, 6, hexc("#16181A"), 0.9)
    if firing:
        fg.flash(ctx, 118, -30, 80, GOLD, 0.85)
        fg.flash(ctx, -128, -28, 65, SAFFRON, 0.65)
    ctx.restore()
    ctx.restore()


def _himars_truck(ctx, x, y, s=1.0, elev_deg=36, firing=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # 6x6 FMTV desert tan
    form(ctx, [(-175, -52), (150, -52), (150, -22), (-175, -22)], hexc("#C8B48A"), hexc("#6E5E42"), (-175, -52), (150, -22), w=1.4)
    form(ctx, [(65, -126), (165, -126), (178, -76), (178, -22), (65, -22)], hexc("#D6C49C"), hexc("#7A6A4A"), (65, -126), (178, -22), w=1.5)
    form(ctx, [(118, -116), (162, -116), (170, -82), (118, -82)], hexc("#8AB4CE"), hexc("#2A4458"), (118, -116), (170, -82), w=1.0)
    for wx in (-120, -35, 118):
        circle(ctx, wx, -12, 28, hexc("#1A1C1E"), 1.0)
        circle(ctx, wx, -12, 13, hexc("#B8A47A"), 1.0)
    # 6-tube pod
    ctx.save()
    ctx.translate(-70, -60)
    ctx.rotate(-math.radians(elev_deg))
    form(ctx, [(-86, -46), (86, -46), (86, 10), (-86, 10)], hexc("#C4B088"), hexc("#66583E"), (-86, -46), (86, 10), w=1.6)
    if firing:
        fg.flash(ctx, 92, -20, 65, SKY, 0.75)
    ctx.restore()
    ctx.restore()


def _rocket(ctx, x, y, ang, s=1.0, col="#FFA53A"):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    # exhaust flame
    form(ctx, [(-90, 0), (-32, -12), (-32, 12)], hexc("#FFF6C0"), hexc(col), (-90, -12), (-32, 12), w=0.5)
    # body + nose cone
    form(ctx, [(-32, -8), (36, -8), (58, 0), (36, 8), (-32, 8)], hexc("#E8ECEF"), hexc("#6E7884"), (-32, -8), (58, 8), w=1.0)
    ctx.restore()


fg.WHO.update({
    "artillery_cdr": {"skin": fg.TAN, "cloth": fg.CAMO, "hat": "beret", "hatc": (hexc("#8A2424"), hexc("#4A1010"), hexc("#200606")),
                      "tache": "#1C1614", "hair": "#1C1614", "age": 0.45, "rank": True, "iris": "#3A2414", "medals": 2, "camo": True},
    "artillery_driver": {"skin": fg.DEEP, "cloth": fg.OLIVE, "hat": "helmet", "hatc": fg.OLIVE,
                         "tache": "#17131C", "hair": "#17131C", "age": 0.15, "iris": "#3A2414"},
})


def _hook_banner(ctx, t, top, bot):
    if t >= 3.0:
        return
    a = 1.0 if t < 2.5 else clamp((3.0 - t) / 0.5, 0.0, 1.0)
    ctx.save()
    text(ctx, top, 540, 235, 58, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=10, a=a)
    text(ctx, bot, 540, 305, 64, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10, a=a)
    ctx.restore()


# =============================================================================
# 5 Scenes (2 shots each)
# =============================================================================
class Hook(Cued):
    accent = RED
    def beats(self, d):
        return {"c": self.cue("PINAKA", d * 0.48)}

    def events(self, d):
        return [(0.15, "boom"), (self.beats(d)["c"], "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 760)
            stamp(ctx, cached("rs_p_desert", _desert_range))
            contact(ctx, 480, 1180, 220)
            _pinaka_truck(ctx, 480, 1180, 1.35, elev_deg=38, firing=True, t=t)
            # blazing rockets arcing toward upper-right
            for k in range(3):
                ru = (u * 1.4 + k * 0.22) % 1.0
                rx = lerp(490, 960, ru)
                ry = lerp(940, 380, ru)
                _rocket(ctx, rx, ry, math.atan2(380 - 940, 960 - 490), 0.9)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 740)
            stamp(ctx, cached("rs_p_desert", _desert_range))
            person(ctx, 540, 1480, 1.20, t, "artillery_cdr", pose="point", mood="firm", look=(-0.3, -0.1))
            ctx.restore()
        _hook_banner(ctx, t, "PINAKA MK2 VS HIMARS", "44 SECOND SALVO TEST")


class Salvo(Cued):
    accent = SAFFRON
    def beats(self, d):
        return {"c": self.cue("CHAUWAALIS", d * 0.50)}

    def events(self, d):
        return [(0.15, "boom"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 740)
            stamp(ctx, cached("rs_p_desert", _desert_range))
            contact(ctx, 290, 1140, 150)
            contact(ctx, 790, 1140, 170)
            _himars_truck(ctx, 290, 1140, 0.95, elev_deg=35, firing=(u > 0.25))
            _pinaka_truck(ctx, 790, 1140, 1.05, elev_deg=38, firing=True, t=t)
            for k in range(4):
                ru = (u * 1.5 + k * 0.2) % 1.0
                _rocket(ctx, lerp(800, 1040, ru), lerp(940, 420, ru), -0.85, 0.75)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.08, 1.18, u), 720, 920)
            stamp(ctx, cached("rs_p_desert", _desert_range))
            _pinaka_truck(ctx, 640, 1160, 1.55, elev_deg=40, firing=True, t=t)
            ctx.restore()


class RangeCost(Cued):
    accent = GREEN
    def beats(self, d):
        return {"c": self.cue("KEEMAT", d * 0.52)}

    def events(self, d):
        return [(0.15, "whoosh"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 680)
            stamp(ctx, cached("rs_p_mtn", _mountain_sector))
            rx = lerp(120, 900, u)
            ry = lerp(820, 560, u) - 180 * math.sin(math.pi * u)
            _rocket(ctx, rx, ry, math.atan2(-260 - 180 * math.pi * math.cos(math.pi * u), 780), 1.35)
            if u > 0.85:
                fg.flash(ctx, 900, 560, 140, GOLD, 0.8)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 640)
            stamp(ctx, cached("rs_p_mtn", _mountain_sector))
            _rocket(ctx, 540, 640, -0.35, 2.4)
            ctx.restore()


class Scoot(Cued):
    accent = GOLD
    def beats(self, d):
        return {"c": self.cue("MINTON", d * 0.52)}

    def events(self, d):
        return [(0.2, "whoosh"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 820)
            stamp(ctx, cached("rs_p_desert", _desert_range))
            tx = lerp(340, 760, u)
            contact(ctx, tx, 1180, 210)
            _pinaka_truck(ctx, tx, 1180, 1.25, elev_deg=lerp(36, 4, u), firing=False, t=t)
            fg.dust(ctx, t, y=1180, c=hexc("#C8A878"), a=0.35)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 540, 740)
            stamp(ctx, cached("rs_p_desert", _desert_range))
            person(ctx, 540, 1480, 1.20, t, "artillery_driver", pose="guard", mood="firm", look=(0.4, 0.0))
            ctx.restore()


class Debate(Cued):
    accent = SKY
    def beats(self, d):
        return {"c": self.cue("BEHTAR", d * 0.48)}

    def events(self, d):
        return [(0.2, "boom")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / max(0.01, c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, u), 540, 760)
            stamp(ctx, cached("rs_p_dusk", _dusk_arena))
            contact(ctx, 290, 1160, 160)
            contact(ctx, 790, 1160, 175)
            _himars_truck(ctx, 290, 1160, 0.96, elev_deg=32, firing=False)
            _pinaka_truck(ctx, 790, 1160, 1.06, elev_deg=36, firing=True, t=t)
            ctx.restore()
        else:
            u = clamp((t - c) / max(0.01, d - c), 0.0, 1.0)
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, u), 540, 740)
            stamp(ctx, cached("rs_p_dusk", _dusk_arena))
            person(ctx, 540, 1480, 1.20, t, "artillery_cdr", pose="salute", mood="firm", look=(0.0, 0.0))
            ctx.restore()


SCENES = [Hook(), Salvo(), RangeCost(), Scoot(), Debate()]
SCENE_CLASSES = {"hook": Hook, "salvo": Salvo, "range": RangeCost, "scoot": Scoot, "debate": Debate}

UPLOAD = {
    "titles": [
        "Pinaka Mk2 vs US HIMARS: 44 Second Mein 12 Rocket! | Bharat Ka Desi Rocket #shorts",
        "HIMARS Se Aage Nikla Bharat Ka Pinaka Mk2? Asli Sach #shorts",
        "Pinaka Mk2 vs HIMARS: Kam Keemat Mein Dugni Taakat! #shorts",
    ],
    "thumb_text": "12 ROCKETS IN 44 SEC",
    "queries": ["pinaka mk2 vs himars", "drdo pinaka rocket", "indian army artillery"],
    "description": (
        "DRDO ke Guided Pinaka Mk2 aur American M142 HIMARS ki asli takkar: Pinaka sirf 44 second mein 12 rocket "
        "daagta hai (HIMARS ke 6 rocket ke muqable), aur keemat bhi kai guna kam hai.\n\n"
        "Aapke hisaab se pahadi aur registan war mein kaun behtar hai: Pinaka Mk2 ya HIMARS? Comment mein likhein!\n\n"
        "#pinaka #himars #indianarmy #drdo #defence #realityshift #shorts"
    ),
    "tags": [
        "pinaka mk2 vs himars", "pinaka rocket launcher", "drdo pinaka", "himars vs pinaka",
        "indian army artillery", "reality shift", "defence shorts", "shorts",
    ],
    "hashtags": ["#Shorts", "#PinakaMk2", "#HIMARS"],
    "pinned_comment": "Pahad ho ya registan — aapki pasand kaun hai: BHARAT KA PINAKA MK2 (12 rocket / 44 s) ya US HIMARS? Ek chuno aur wajah likho!",
}


def thumbnail(ctx):
    stamp(ctx, cached("rs_p_dusk", _dusk_arena))
    _himars_truck(ctx, 290, 1160, 0.98, elev_deg=35, firing=True)
    _pinaka_truck(ctx, 790, 1160, 1.08, elev_deg=38, firing=True, t=0.4)
    text(ctx, "PINAKA MK2 vs HIMARS", 540, 260, 66, GOLD, bold=True, stroke=(0, 0, 0), stroke_w=10)
    text(ctx, "12 ROCKETS IN 44 SEC!", 540, 345, 52, WHITE, bold=True, stroke=(0, 0, 0), stroke_w=10)


if __name__ == "__main__":
    run(sys.argv[1:])
