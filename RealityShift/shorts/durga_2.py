"""Reality Shift Short - "DURGA-2: 100 kW Laser vs Crore-Rupee Missiles" (~21.5s, 5 scenes).

Usage:
  python make.py durga_2 --kiki-export
  python make.py durga_2 --check
  python make.py durga_2 --preview
  python make.py durga_2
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
from shorts.brahmos_lego import bg, tag
from shorts.chabahar import Cued
from shorts.reality_shift import flag

TOPIC = "DRDO DURGA-2 100 KW LASER WEAPON"
OUTPUTS = {"edge": "durga_2_short.mp4", "files": "durga_2_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "shutter", "palette": "amber", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 108
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["amber"]
UI = PAL["ui"]
HI = PAL["hi"]
RED = PAL["alert"]
INK = PAL["ink"]
SAFFRON = hexc("#FF9933")
GREEN = hexc("#3DDC84")
SONAR = hexc("#3FD1FF")
STEEL = hexc("#AEB8C2")
GOLD = hexc("#FFD700")
MONO = lego.MONO

SOURCES = [
    "DRDO Centre for High Energy Systems and Sciences (CHESS): DURGA-2 (Directionally Unrestricted Ray-Gun Array) "
    "100-kilowatt directed-energy laser weapon programme for anti-drone and missile defence.",
    "Publicly reported directed-energy cost asymmetry: high-energy laser shots cost pennies/rupees in electrical power "
    "versus multi-crore surface-to-air interceptor missiles.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "1 MISSILE = CRORES?",
        "visual": "Enemy missile launch with ticking crore cost counter",
        "vo": [("hook", [
            ("दुश्मन जब करोड़ों की मिसाइल दागता है,", "DUSHMAN JAB CRORES KI MISSILE DAAGTA HAI,"),
            ("तो बड़ा भारी खर्चा होता है।", "TO BADA BHARI KHARCHA HOTA HAI."),
        ])],
    },
    {
        "key": "durga",
        "accent": SONAR,
        "text": "DURGA-2: NO BULLET NEEDED",
        "visual": "DRDO DURGA-2 turret fires invisible heat-shimmer beam; incoming drone swarm burns mid-air",
        "vo": [("tell", [
            ("पर भारत का दुर्गा टू,", "PAR BHARAT KA DURGA-2,"),
            ("बिना गोली चलाए ड्रोन जलाता है।", "BINA GOLI CHALAAYE DRONE JALATA HAI."),
        ])],
    },
    {
        "key": "power",
        "accent": GOLD,
        "text": "100 KW LASER SURGE",
        "visual": "100 kW power surge meter climbing while enemy radar icons glitch and turn to scrap",
        "vo": [("tell", [
            ("सौ किलोवाट की अदृश्य किरण निकली,", "100 KW KI ADRISHYA KIRAN NIKLI,"),
            ("और हवा में काम तमाम हो गया।", "AUR HAWA MEIN KAAM TAMAAM HO GAYA."),
        ])],
    },
    {
        "key": "cost",
        "accent": GREEN,
        "text": "1 SHOT = RS 100",
        "visual": "Cost shock split: Rs 100 laser shot vs multi-crore missile, drone turns to ash",
        "vo": [("punch", [
            ("मतलब सौ रुपये के शॉट में,", "MATLAB 100 RUPAYE KE SHOT MEIN,"),
            ("करोड़ों का ड्रोन राख हो गया।", "CRORES KA DRONE RAAKH HO GAYA."),
        ])],
    },
    {
        "key": "debate",
        "accent": SAFFRON,
        "text": "LASER VS MISSILE?",
        "visual": "Split-screen showdown: 100 kW Laser Turret vs Heavy Missile",
        "vo": [("punch", [
            ("तो आप ही बताओ,", "TO AAP HI BATAO,"),
            ("लेजर बेहतर या पुरानी मिसाइल।", "LASER BEHTAR YA PURANI MISSILE?"),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "DUSHMAN": RED, "MISSILE": RED, "CRORES": GOLD, "KHARCHA": RED,
    "BHARAT": SAFFRON, "DURGA-2": SONAR, "DRONE": RED, "JALATA": SAFFRON,
    "100": GOLD, "KW": GOLD, "KIRAN": SONAR, "TAMAAM": GOLD,
    "SHOT": GREEN, "RUPAYE": GREEN, "RAAKH": RED,
    "LASER": SONAR, "BEHTAR": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ DRAWINGS
def missile_icon(ctx, x, y, s=1.0, ang=-0.65, col=STEEL, flame=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if flame > 0.05:
        glow(ctx, -95, 0, 52 * flame, SAFFRON, 0.85 * flame)
        ctx.move_to(-82, -11)
        ctx.line_to(-82 - 75 * flame, 0)
        ctx.line_to(-82, 11)
        ctx.close_path()
        rgba(ctx, GOLD, 0.9)
        ctx.fill()
    rrect(ctx, -82, -16, 130, 32, 6)
    rgba(ctx, col)
    ctx.fill()
    ctx.move_to(48, -16)
    ctx.line_to(92, 0)
    ctx.line_to(48, 16)
    ctx.close_path()
    rgba(ctx, RED)
    ctx.fill()
    for fy in (-16, 16):
        ctx.move_to(-55, fy)
        ctx.line_to(-82, fy + (18 if fy > 0 else -18))
        ctx.line_to(-82, fy)
        ctx.close_path()
        rgba(ctx, RED)
        ctx.fill()
    ctx.restore()


def laser_turret(ctx, x, y, s=1.0, aim=-0.55, beam=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Armored base
    rrect(ctx, -110, 10, 220, 48, 10)
    rgba(ctx, hexc("#2A3441"))
    ctx.fill()
    rrect(ctx, -85, -24, 170, 42, 14)
    rgba(ctx, STEEL)
    ctx.fill()
    # Emitter dome
    ctx.arc(0, -28, 44, math.pi, 0)
    rgba(ctx, hexc("#3B4859"))
    ctx.fill()
    # Rotating optical barrel
    ctx.save()
    ctx.translate(0, -34)
    ctx.rotate(aim)
    rrect(ctx, -12, -14, 108, 28, 6)
    rgba(ctx, SAFFRON)
    ctx.fill()
    circle(ctx, 96, 0, 14, SONAR)
    if beam > 0.05:
        glow(ctx, 96, 0, 55 * beam, SONAR, 0.9 * beam)
        line(ctx, [(96, 0), (860, 0)], SONAR, 16 * beam)
        line(ctx, [(96, 0), (860, 0)], (1.0, 1.0, 1.0), 5 * beam)
    ctx.restore()
    ctx.restore()


def drone_icon(ctx, x, y, s=1.0, col=RED, burn=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if burn > 0.1:
        glow(ctx, 0, 0, 65 * burn, SAFFRON, 0.9 * burn)
    line(ctx, [(-46, -12), (46, -12)], col, 6)
    rrect(ctx, -26, -8, 52, 20, 6)
    rgba(ctx, col)
    ctx.fill()
    for rx in (-42, 42):
        line(ctx, [(rx - 18, -18), (rx + 18, -18)], STEEL, 4)
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"c": self.cue("KHARCHA", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        u = clamp(t / max(0.8, d * 0.75))
        mx = lerp(200, 820, u)
        my = lerp(740, 440, u)
        missile_icon(ctx, mx, my, s=1.35, ang=-0.45, col=STEEL, flame=1.0)
        # Cost counter
        cost_val = int(lerp(1, 15, ease_out_cubic(u)))
        glow(ctx, 540, 940, 220, RED, 0.22 + 0.1 * math.sin(t * 6))
        text(ctx, f"RS {cost_val} CRORE+", 540, 920, 88, GOLD, font=CAPTION_FONT, bold=False,
             stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "1 MISSILE COST", 540, 1025, RED, clamp(t / 0.35), size=40)


class Durga(Cued):
    def beats(self, d):
        return {"hit": self.cue("JALATA", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["hit"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bg(ctx)
        beam_u = clamp((t - 0.35) / 0.35)
        laser_turret(ctx, 210, 1080, s=1.05, aim=-0.58, beam=beam_u)
        # Drone swarm
        drones = [(720, 620), (830, 520), (660, 740)]
        for i, (dx, dy) in enumerate(drones):
            burn = clamp((t - (b["hit"] - 0.35 + i * 0.12)) / 0.3)
            shake = math.sin(t * 45 + i) * 6 * burn
            col = GOLD if burn > 0.4 else RED
            drone_icon(ctx, dx + shake, dy + burn * 40, s=1.15, col=col, burn=burn)
        tag(ctx, "DURGA-2: LASER BEAM", 540, 410, SONAR, clamp(t / 0.35), size=44)


class Power(Cued):
    def beats(self, d):
        return {"surge": self.cue("100", d * 0.55)}

    def events(self, d):
        return [(0.08, "tick"), (self.beats(d)["surge"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        u = ease_out_cubic(clamp(t / max(0.7, d * 0.75)))
        kw = int(lerp(10, 100, u))
        # Power meter arc
        cx, cy = 540, 820
        ctx.arc(cx, cy, 240, math.pi * 0.85, math.pi * 2.15)
        rgba(ctx, STEEL, 0.25)
        ctx.set_line_width(26)
        ctx.stroke()

        ctx.arc(cx, cy, 240, math.pi * 0.85, math.pi * (0.85 + 1.3 * u))
        rgba(ctx, SONAR if u < 0.85 else GOLD, 0.95)
        ctx.set_line_width(26)
        ctx.stroke()

        glow(ctx, cx, cy, 190, SONAR, 0.25 + 0.12 * math.sin(t * 7))
        text(ctx, f"{kw} kW", cx, cy + 10, 118, GOLD, font=CAPTION_FONT, bold=False,
             stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "DIRECTED ENERGY", cx, cy + 130, SONAR, 1.0, size=38)


class Cost(Cued):
    def beats(self, d):
        return {"ash": self.cue("RAAKH", d * 0.65)}

    def events(self, d):
        return [(0.06, "pop"), (self.beats(d)["ash"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        # Left card: Missile cost
        rrect(ctx, 70, 560, 420, 430, 18)
        rgba(ctx, hexc("#24171A"), 0.92)
        ctx.fill()
        missile_icon(ctx, 280, 700, s=0.85, ang=-0.25, col=STEEL, flame=0.4)
        text(ctx, "RS 10 CR+", 280, 850, 58, RED, font=CAPTION_FONT, bold=False)
        text(ctx, "1 MISSILE", 280, 925, 34, STEEL, font=MONO, bold=True)

        # Right card: Durga-2 shot cost
        rrect(ctx, 590, 560, 420, 430, 18)
        rgba(ctx, hexc("#102924"), 0.92)
        ctx.fill()
        glow(ctx, 800, 700, 95, SONAR, 0.45)
        text(ctx, "RS 100", 800, 725, 74, GREEN, font=CAPTION_FONT, bold=False)
        text(ctx, "1 LASER SHOT", 800, 845, 34, SONAR, font=MONO, bold=True)
        text(ctx, "TARGET: ASH", 800, 925, 34, GOLD, font=MONO, bold=True)

        text(ctx, "VS", 540, 775, 68, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)


class Debate(Cued):
    def beats(self, d):
        return {"end": self.cue("LASER", d * 0.55)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["end"], "pop")]

    def draw(self, ctx, t, d):
        bg(ctx)
        flag(ctx, 430, 360, 220, 140, "india", t * 2)
        line(ctx, [(540, 560), (540, 1080)], UI, 4)

        laser_turret(ctx, 270, 860, s=0.85, aim=-0.4, beam=0.8)
        text(ctx, "LASER", 270, 640, 62, SONAR, font=CAPTION_FONT, bold=False)

        missile_icon(ctx, 810, 820, s=1.05, ang=-0.6, col=STEEL, flame=0.8)
        text(ctx, "MISSILE", 810, 640, 62, RED, font=CAPTION_FONT, bold=False)

        tag(ctx, "COMMENT: LASER OR MISSILE?", 540, 1080, GOLD, 1.0, size=38)


SCENES = [Hook, Durga, Power, Cost, Debate]
SCENE_CLASSES = {"hook": Hook, "durga": Durga, "power": Power, "cost": Cost, "debate": Debate}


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
        "100 Rupees Mein Drone Rakh! DRDO DURGA-2 Laser Weapon #shorts",
        "Crores Ki Missile Fail? Bharat Ka 100 kW DURGA-2 Laser #shorts",
        "Bina Goli Chalaye Drone Jalane Wala Bharat Ka DURGA-2 #shorts",
    ],
    "title": "100 Rupees Mein Drone Rakh! DRDO DURGA-2 Laser Weapon #shorts",
    "thumb_text": "100 RS = DRONE RAKH!",
    "queries": ["durga 2 drdo laser weapon", "india directed energy weapon", "durga 2 vs missile shorts"],
    "description": (
        "Ek missile ki keemat crores hoti hai, par DRDO ka DURGA-2 100 kW directed-energy laser "
        "bina goli chalaye hawa mein hi enemy drones ko rakh kar deta hai — ek shot ka kharch sirf "
        "kuch rupaye!\n\n"
        "Aapke hisaab se future warfare mein LASER weapons missiles ki jagah le lenge? "
        "LASER ya MISSILE — comment mein likho!\n\n"
        "#Shorts #DRDO #DURGA2 #IndianDefence #RealityShift"
    ),
    "tags": [
        "durga 2", "drdo durga 2", "durga 2 laser weapon", "indian laser weapon",
        "directed energy weapon india", "drdo chess", "reality shift", "indian defence shorts",
    ],
    "hashtags": ["#Shorts", "#DRDO", "#DURGA2"],
    "pinned_comment": "Future warfare mein kaun raj karega — 100 kW LASER ya PURANI MISSILE? Apna verdict comment karo! 👇",
}


def thumbnail(ctx):
    bg(ctx)
    laser_turret(ctx, 270, 1080, s=1.05, aim=-0.55, beam=1.0)
    drone_icon(ctx, 820, 740, s=1.35, col=GOLD, burn=1.0)
    text(ctx, "100 RS SHOT", 540, 260, 108, GREEN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "DRONE RAKH!", 540, 420, 136, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "DRDO DURGA-2: 100 KW LASER", 540, 580, SONAR, 1.0, size=40)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.durga_2")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
