"""Reality Shift Short - "Kargil 1999 GPS Denied -> Bharat Ka NavIC" (~21.5s, 5 scenes).

Usage:
  python make.py kargil_navic --kiki-export
  python make.py kargil_navic --check
  python make.py kargil_navic --preview
  python make.py kargil_navic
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

TOPIC = "KARGIL 1999 GPS DENIED VS BHARAT NAVIC"
OUTPUTS = {"edge": "kargil_navic_short.mp4", "files": "kargil_navic_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "amber", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 114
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
    "1999 Kargil conflict: US denial of high-precision GPS data pushed India to develop an independent regional "
    "navigation satellite system.",
    "ISRO NavIC (Navigation with Indian Constellation / IRNSS): 7-satellite constellation providing positioning "
    "across India and 1,500 km beyond its borders.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "KARGIL 1999: GPS DENIED",
        "visual": "Kargil mountain peaks with US GPS satellite signal turning red and cutting off",
        "vo": [("hook", [
            ("कारगिल जंग में भारत ने,", "KARGIL JUNG MEIN BHARAT NE,"),
            ("अमेरिका से जी पी एस मांगा तो उसने मना कर दिया।", "AMERICA SE GPS MAANGA TO USNE MANA KAR DIYA."),
        ])],
    },
    {
        "key": "lost",
        "accent": RED,
        "text": "NO MAP? NO PROBLEM?",
        "visual": "Blank radar screen with blinking red NO SIGNAL warning over mountain grid",
        "vo": [("build", [
            ("अमेरिका को लगा भारत,", "AMERICA KO LAGA BHARAT,"),
            ("बिना नक्शे के भटक जाएगा।", "BINA NAKSHE KE BHATAK JAAYEGA."),
        ])],
    },
    {
        "key": "navic",
        "accent": SONAR,
        "text": "ISRO BUILDS NAVIC",
        "visual": "7 ISRO NavIC satellites locking into orbit and beaming golden-blue coverage over India",
        "vo": [("tell", [
            ("पर भारत ने चुपचाप,", "PAR BHARAT NE CHUPCHAAP,"),
            ("अपना देसी नाविक सिस्टम बना डाला।", "APNA DESI NAVIC SYSTEM BANA DAALA."),
        ])],
    },
    {
        "key": "power",
        "accent": GREEN,
        "text": "PHONE TO MISSILE",
        "visual": "NavIC satellite linking simultaneously to smartphone map and precision missile",
        "vo": [("punch", [
            ("अब तो फोन से लेकर मिसाइल तक,", "AB TO PHONE SE LEKAR MISSILE TAK,"),
            ("भारत खुद रास्ता देखता है।", "BHARAT KHUD RAASTA DEKHTA HAI."),
        ])],
    },
    {
        "key": "debate",
        "accent": SAFFRON,
        "text": "NAVIC VS GPS?",
        "visual": "Split-screen comparison: Desi NavIC vs US GPS",
        "vo": [("punch", [
            ("तो आप ही बताओ,", "TO AAP HI BATAO,"),
            ("देसी नाविक बेहतर या अमेरिकी जी पी एस।", "DESI NAVIC BEHTAR YA AMERIKI GPS?"),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "KARGIL": RED, "BHARAT": SAFFRON, "AMERICA": RED, "GPS": RED, "MANA": RED,
    "NAKSHE": RED, "BHATAK": RED,
    "CHUPCHAAP": GOLD, "DESI": GREEN, "NAVIC": SONAR,
    "PHONE": SONAR, "MISSILE": SAFFRON, "KHUD": GREEN,
    "BEHTAR": GREEN, "AMERIKI": RED,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ DRAWINGS
def sat_icon(ctx, x, y, s=1.0, col=SONAR, beam=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Solar panels
    rrect(ctx, -78, -14, 46, 28, 4)
    rgba(ctx, col, 0.85)
    ctx.fill()
    rrect(ctx, 32, -14, 46, 28, 4)
    rgba(ctx, col, 0.85)
    ctx.fill()
    # Body
    rrect(ctx, -22, -20, 44, 40, 8)
    rgba(ctx, STEEL)
    ctx.fill()
    circle(ctx, 0, 22, 9, GOLD)
    if beam > 0.05:
        glow(ctx, 0, 22, 48 * beam, col, 0.7 * beam)
        line(ctx, [(0, 26), (-70, 220)], col, 3, a=0.6 * beam)
        line(ctx, [(0, 26), (70, 220)], col, 3, a=0.6 * beam)
    ctx.restore()


def mountain_peaks(ctx, y_base=1060):
    pts = [(60, y_base), (220, y_base - 170), (380, y_base - 60), (540, y_base - 230),
           (720, y_base - 80), (880, y_base - 190), (1020, y_base)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    rgba(ctx, hexc("#1D2633"), 0.95)
    ctx.fill_preserve()
    rgba(ctx, STEEL, 0.45)
    ctx.set_line_width(4)
    ctx.stroke()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"cut": self.cue("MANA", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["cut"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bg(ctx)
        mountain_peaks(ctx, 1080)
        denied = t > b["cut"] * 0.75
        sat_icon(ctx, 540, 520, s=1.3, col=RED if denied else STEEL, beam=0.0 if denied else 0.8)
        if denied:
            glow(ctx, 540, 720, 170, RED, 0.35)
            text(ctx, "GPS DENIED", 540, 720, 84, RED, font=CAPTION_FONT, bold=False,
                 stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "KARGIL 1999", 540, 380, GOLD, 1.0, size=42)


class Lost(Cued):
    def beats(self, d):
        return {"b": self.cue("BHATAK", d * 0.55)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["b"], "thud")]

    def draw(self, ctx, t, d):
        bg(ctx)
        rrect(ctx, 140, 480, 800, 520, 22)
        rgba(ctx, hexc("#141922"), 0.94)
        ctx.fill_preserve()
        rgba(ctx, RED, 0.75)
        ctx.set_line_width(4)
        ctx.stroke()

        pulse = 0.5 + 0.5 * math.sin(t * 9)
        glow(ctx, 540, 720, 160, RED, 0.25 + 0.2 * pulse)
        text(ctx, "NO SIGNAL", 540, 710, 96, RED, font=CAPTION_FONT, bold=False, a=0.6 + 0.4 * pulse)
        tag(ctx, "MAP OFFLINE", 540, 830, STEEL, 1.0, size=38)


class Navic(Cued):
    def beats(self, d):
        return {"n": self.cue("NAVIC", d * 0.6)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["n"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        u = ease_out_back(clamp(t / 0.7))
        for i, sx in enumerate((260, 540, 820)):
            sy = 500 + (0 if i == 1 else 60)
            sat_icon(ctx, sx, sy, s=0.95 * u, col=SONAR, beam=u)
        glow(ctx, 540, 860, 210, SAFFRON, 0.28 * u)
        text(ctx, "NAVIC", 540, 870, 118, GOLD, font=CAPTION_FONT, bold=False,
             stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "7-SATELLITE DESI GPS", 540, 990, SONAR, u, size=38)


class Power(Cued):
    def beats(self, d):
        return {"r": self.cue("KHUD", d * 0.65)}

    def events(self, d):
        return [(0.06, "pop"), (self.beats(d)["r"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        sat_icon(ctx, 540, 470, s=1.15, col=GREEN, beam=1.0)
        # Left card: Phone
        rrect(ctx, 90, 700, 390, 320, 18)
        rgba(ctx, hexc("#11262D"), 0.92)
        ctx.fill()
        text(ctx, "PHONE", 285, 830, 62, SONAR, font=CAPTION_FONT, bold=False)
        text(ctx, "DAILY MAPS", 285, 920, 34, STEEL, font=MONO, bold=True)

        # Right card: Missile
        rrect(ctx, 600, 700, 390, 320, 18)
        rgba(ctx, hexc("#261D12"), 0.92)
        ctx.fill()
        text(ctx, "MISSILE", 795, 830, 62, SAFFRON, font=CAPTION_FONT, bold=False)
        text(ctx, "PINPOINT", 795, 920, 34, GOLD, font=MONO, bold=True)


class Debate(Cued):
    def beats(self, d):
        return {"v": self.cue("BEHTAR", d * 0.5)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["v"], "pop")]

    def draw(self, ctx, t, d):
        bg(ctx)
        flag(ctx, 430, 360, 220, 140, "india", t * 2)
        line(ctx, [(540, 560), (540, 1040)], UI, 4)

        sat_icon(ctx, 270, 770, s=1.05, col=SONAR, beam=0.7)
        text(ctx, "NAVIC", 270, 940, 64, SONAR, font=CAPTION_FONT, bold=False)

        sat_icon(ctx, 810, 770, s=1.05, col=RED, beam=0.4)
        text(ctx, "US GPS", 810, 940, 64, RED, font=CAPTION_FONT, bold=False)

        text(ctx, "VS", 540, 810, 72, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
        tag(ctx, "COMMENT: NAVIC OR GPS?", 540, 1080, GOLD, 1.0, size=38)


SCENES = [Hook, Lost, Navic, Power, Debate]
SCENE_CLASSES = {"hook": Hook, "lost": Lost, "navic": Navic, "power": Power, "debate": Debate}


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
        "1999 Mein America Ne GPS Band Kiya, Bharat Ne NavIC Bana Diya! #shorts",
        "Kargil War Ka Badla: Kaise Bana Bharat Ka Apna Desi GPS NavIC #shorts",
        "Desi NavIC vs US GPS: Phone Se Missile Tak Bharat Ka Control #shorts",
    ],
    "title": "1999 Mein America Ne GPS Band Kiya, Bharat Ne NavIC Bana Diya! #shorts",
    "thumb_text": "GPS BAND -> NAVIC READY!",
    "queries": ["kargil war gps denied navic", "isro navic vs gps", "indian navigation system shorts"],
    "description": (
        "1999 Kargil jung mein jab Bharat ko GPS ki zaroorat thi, tab America ne mana kar diya. "
        "Par Bharat ne chupchaap apna khud ka 7-satellite NavIC system bana daala — jo aaj phone se lekar "
        "missiles tak ko guide karta hai!\n\n"
        "Desi NAVIC ya American GPS — aapko kaun zyada pasand hai? Comment mein likho!\n\n"
        "#Shorts #NavIC #Kargil1999 #ISRO #RealityShift"
    ),
    "tags": [
        "navic", "kargil gps denied", "isro navic", "indian gps",
        "navic vs gps", "kargil 1999", "reality shift", "indian space shorts",
    ],
    "hashtags": ["#Shorts", "#NavIC", "#ISRO"],
    "pinned_comment": "Kargil 1999 mein GPS band hone ke baad Bharat ne NavIC banaya — DESI NAVIC ya US GPS, aap kise chunoge? 👇",
}


def thumbnail(ctx):
    bg(ctx)
    sat_icon(ctx, 540, 820, s=1.8, col=SONAR, beam=1.0)
    text(ctx, "GPS DENIED!", 540, 250, 108, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "BHARAT KA NAVIC", 540, 410, 118, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "PHONE TO MISSILE CONTROL", 540, 560, SONAR, 1.0, size=40)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.kargil_navic")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
