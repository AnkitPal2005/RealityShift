"""Reality Shift Short - "Operation Smiling Buddha 1974" (~22s, 6 scenes, character-rich).

Usage:
  python make.py smiling_buddha_1974 --kiki-export
  python make.py smiling_buddha_1974 --check
  python make.py smiling_buddha_1974 --preview
  python make.py smiling_buddha_1974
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
from shorts.brahmos_lego import tag
from shorts.chabahar import Cued

TOPIC = "OPERATION SMILING BUDDHA 1974 POKHRAN 1"
OUTPUTS = {"edge": "smiling_buddha_1974_short.mp4", "files": "smiling_buddha_1974_short.mp4"}
LEGO = {"header": "intel", "caption": "speech", "transition": "shutter", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 124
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
GOLD = hexc("#FFD700")
MONO = lego.MONO

SOURCES = [
    "Operation Smiling Buddha (18 May 1974): India's first peaceful nuclear explosion at Pokhran Test Range, Rajasthan.",
    "Conducted in total secrecy at 107m depth in the Thar Desert, evading US/CIA reconnaissance satellites.",
]

SPEC = [
    {
        "key": "hook",
        "accent": GOLD,
        "text": "18 MAY 1974",
        "visual": "Thar desert dawn: glowing nuclear emblem rising over sand dunes",
        "vo": [("hook", [
            ("अठारह मई उन्नीस सौ चौहत्तर को,", "18 MAY 1974 KO,"),
            ("भारत ने दुनिया को चौंका दिया।", "BHARAT NE DUNIYA KO CHAUNKA DIYA."),
        ])],
    },
    {
        "key": "cia",
        "accent": RED,
        "text": "SATELLITES BLINDED",
        "visual": "Orbiting spy satellite scanning desert with red laser cone while camp stays hidden",
        "vo": [("build", [
            ("अमेरिकी सैटेलाइट ऊपर थे,", "AMERICAN SATELLITE UPAR THE,"),
            ("पर किसी को भनक न लगी।", "PAR KISI KO BHANAK NA LAGI."),
        ])],
    },
    {
        "key": "tunnel",
        "accent": SONAR,
        "text": "107M UNDERGROUND",
        "visual": "Cross-section of Thar desert: Indian scientists lowering device into 107m shaft",
        "vo": [("tell", [
            ("थार रेगिस्तान में वैज्ञानिकों ने,", "THAR REGISTAAN MEIN VAIGYANIKON NE,"),
            ("सौ मीटर नीचे सुरंग खोदी।", "100 METER NEECHE SURANG KHODI."),
        ])],
    },
    {
        "key": "blast",
        "accent": SAFFRON,
        "text": "POKHRAN TREMOR",
        "visual": "8:05 AM: massive desert shockwave dome & seismic wave across Pokhran",
        "vo": [("punch", [
            ("सुबह आठ बजकर पांच मिनट पर,", "SUBAH 8 BAJKAR 5 MINUTE PAR,"),
            ("पोखरण की धरती कांप उठी।", "POKHRAN KI DHARTI KAAMP UTHI."),
        ])],
    },
    {
        "key": "code",
        "accent": GOLD,
        "text": "THE BUDDHA IS SMILING",
        "visual": "Radio transmitter pulsing golden waves with coded message: THE BUDDHA IS SMILING",
        "vo": [("tell", [
            ("दिल्ली को कोड संदेश गया,", "DILLI KO CODE SANDESH GAYA,"),
            ("बुद्ध मुस्कुरा रहे हैं।", "BUDDHA MUSKURA RAHE HAIN."),
        ])],
    },
    {
        "key": "debate",
        "accent": GREEN,
        "text": "1974 OR 1998?",
        "visual": "Split comparison: Smiling Buddha 1974 vs Operation Shakti 1998",
        "vo": [("punch", [
            ("भारत का सबसे बड़ा सीक्रेट मिशन,", "BHARAT KA SABSE BADA SECRET MISSION,"),
            ("चौहत्तर था या अट्ठानवे।", "1974 THA YA 1998."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "1974": GOLD, "CHAUNKA": SAFFRON, "SATELLITE": RED,
    "BHANAK": RED, "VAIGYANIKON": SONAR, "SURANG": SONAR,
    "POKHRAN": SAFFRON, "KAAMP": RED, "BUDDHA": GOLD,
    "MUSKURA": GOLD, "SECRET": GREEN, "1998": SONAR,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def _thar_bg(ctx, t, night=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    if night > 0.5:
        pal = ((0.0, "#090D1C"), (0.55, "#192642"), (1.0, "#2C1D14"))
    else:
        pal = ((0.0, "#1D1128"), (0.45, "#7A3422"), (0.78, "#E07A2F"), (1.0, "#3D2314"))
    for at, c in pal:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Sun / moon
    ctx.set_source_rgba(1.0, 0.78, 0.35, 0.80 if night < 0.5 else 0.25)
    ctx.arc(540, 480, 95, 0, math.tau)
    ctx.fill()

    # Sand dunes
    for col, y0, amp in (("#8C4A22", 1040, 45), ("#B3652E", 1160, 35), ("#6B3518", 1280, 25)):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, y0)
        for x in range(-80, W + 160, 100):
            ctx.line_to(x, y0 + amp * math.sin(x * 0.007))
        ctx.line_to(W + 160, H)
        ctx.line_to(-80, H)
        ctx.close_path()
        ctx.fill()


def _atom_symbol(ctx, cx, cy, r, t, col=GOLD):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.set_source_rgba(*col, 0.85)
    ctx.set_line_width(5)
    for i in range(3):
        ctx.save()
        ctx.rotate(i * math.pi / 3 + t * 0.8)
        ctx.scale(1.0, 0.36)
        ctx.arc(0, 0, r, 0, math.tau)
        ctx.restore()
        ctx.stroke()
    ctx.set_source_rgb(*col)
    ctx.arc(0, 0, 18, 0, math.tau)
    ctx.fill()
    ctx.restore()


def _scientist(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # White lab coat / desert jacket
    ctx.set_source_rgb(*hexc("#E8ECF2"))
    ctx.rectangle(-28, -110, 56, 95)
    ctx.fill()
    ctx.set_source_rgb(*hexc("#263238"))
    ctx.rectangle(-22, -15, 18, 55)
    ctx.rectangle(4, -15, 18, 55)
    ctx.fill()
    # Head + glasses
    ctx.set_source_rgb(*hexc("#D7A47A"))
    ctx.arc(0, -138, 24, 0, math.tau)
    ctx.fill()
    ctx.set_source_rgb(*hexc("#11151C"))
    ctx.arc(0, -146, 24, math.pi, 0)
    ctx.fill()
    ctx.rectangle(-16, -142, 12, 8)
    ctx.rectangle(4, -142, 12, 8)
    ctx.fill()
    ctx.restore()


class Hook(Cued):
    def beats(self, d):
        return {"c": self.cue("CHAUNKA", d * 0.65)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        _thar_bg(ctx, t, night=0.0)
        _atom_symbol(ctx, 540, 740, 190, t, GOLD)
        tag(ctx, "OPERATION SMILING BUDDHA", 540, 420, GOLD, 1.0, size=40)


class Cia(Cued):
    def beats(self, d):
        return {"b": self.cue("BHANAK", d * 0.65)}

    def events(self, d):
        return [(0.05, "beep"), (self.beats(d)["b"], "whoosh")]

    def draw(self, ctx, t, d):
        _thar_bg(ctx, t, night=1.0)
        sx = 340 + math.sin(t * 2.0) * 160
        # Spy satellite
        ctx.set_source_rgb(*hexc("#B0BEC5"))
        ctx.rectangle(sx - 30, 390, 60, 36)
        ctx.fill()
        ctx.set_source_rgb(*hexc("#1E88E5"))
        ctx.rectangle(sx - 110, 398, 70, 20)
        ctx.rectangle(sx + 40, 398, 70, 20)
        ctx.fill()
        # Red scan cone
        ctx.set_source_rgba(1.0, 0.25, 0.25, 0.22)
        ctx.move_to(sx, 426)
        ctx.line_to(sx - 180, 1180)
        ctx.line_to(sx + 180, 1180)
        ctx.close_path()
        ctx.fill()
        tag(ctx, "US SATELLITES FOOLED", 540, 960, RED, 1.0, size=42)


class Tunnel(Cued):
    def beats(self, d):
        return {"s": self.cue("SURANG", d * 0.65)}

    def events(self, d):
        return [(self.beats(d)["s"], "soft_thud")]

    def draw(self, ctx, t, d):
        _thar_bg(ctx, t, night=0.0)
        # Underground shaft cutaway
        ctx.set_source_rgb(*hexc("#2B1810"))
        ctx.rectangle(460, 1020, 160, 320)
        ctx.fill()
        ctx.set_source_rgb(*GOLD)
        ctx.arc(540, 1280, 32, 0, math.tau)
        ctx.fill()
        _scientist(ctx, 320, 1020, 1.15, t)
        _scientist(ctx, 760, 1020, 1.15, t)
        tag(ctx, "107M DEEP SHAFT", 540, 740, SONAR, 1.0, size=44)


class Blast(Cued):
    def beats(self, d):
        return {"k": self.cue("KAAMP", d * 0.65)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["k"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["k"]) / 0.5)
        shake = math.sin(t * 48) * 12 * math.exp(-max(0.0, t - b["k"]) * 4.5) if t >= b["k"] else 0.0
        ctx.save()
        ctx.translate(shake, 0)
        _thar_bg(ctx, t, night=0.0)
        # Sand dome & shockwave rings
        r = 80 + u * 340
        ctx.set_source_rgba(1.0, 0.72, 0.28, 0.65 * (1.0 - u * 0.45))
        ctx.arc(540, 1080, r, math.pi, 0)
        ctx.close_path()
        ctx.fill()
        tag(ctx, "8:05 AM | 12 KILOTONS", 540, 520, SAFFRON, 1.0, size=44)
        ctx.restore()


class Code(Cued):
    def beats(self, d):
        return {"b": self.cue("BUDDHA", d * 0.50)}

    def events(self, d):
        return [(self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        _thar_bg(ctx, t, night=0.0)
        _atom_symbol(ctx, 540, 720, 175, t, GOLD)
        for k in range(3):
            rr = 220 + ((t * 140 + k * 90) % 240)
            ctx.set_source_rgba(1.0, 0.85, 0.18, max(0.0, 1.0 - rr / 460))
            ctx.set_line_width(4)
            ctx.arc(540, 720, rr, 0, math.tau)
            ctx.stroke()
        tag(ctx, "THE BUDDHA IS SMILING", 540, 1060, GOLD, 1.0, size=42)


class Debate(Cued):
    def beats(self, d):
        return {"m": self.cue("1998", d * 0.65)}

    def events(self, d):
        return [(self.beats(d)["m"], "tick")]

    def draw(self, ctx, t, d):
        _thar_bg(ctx, t, night=0.0)
        text(ctx, "1974", 310, 760, 145, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
        text(ctx, "VS", 540, 760, 90, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
        text(ctx, "1998", 770, 760, 145, SONAR, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
        tag(ctx, "GREATEST SECRET MISSION?", 540, 1020, GREEN, 1.0, size=42)


SCENES = [Hook, Cia, Tunnel, Blast, Code, Debate]
SCENE_CLASSES = {"hook": Hook, "cia": Cia, "tunnel": Tunnel, "blast": Blast, "code": Code, "debate": Debate}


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
        "Operation Smiling Buddha 1974: Jab Bharat Ne CIA Satellites Ko Dhokha Diya #shorts",
        "18 May 1974: Pokhran-1 Ka Sabse Bada Secret Mission #shorts",
        "The Buddha Is Smiling: 1974 Ya 1998 — Kaunsa Mission Bada Tha? #shorts",
    ],
    "title": "Operation Smiling Buddha 1974: Jab Bharat Ne CIA Satellites Ko Dhokha Diya #shorts",
    "thumb_text": "SMILING BUDDHA 1974",
    "queries": ["operation smiling buddha 1974", "pokhran 1 nuclear test india", "india first nuclear test"],
    "description": (
        "18 May 1974 ko Bharat ne Pokhran mein apna pehla nuclear test 'Operation Smiling Buddha' kiya — "
        "aur American spy satellites ko bhanak tak nahi lagi! Subah 8:05 baje Delhi ko coded message gaya: "
        "'The Buddha is smiling.'\n\n"
        "Aapke hisaab se Bharat ka sabse bada secret mission kaunsa tha — 1974 ya 1998? Comment mein likho!\n\n"
        "#Shorts #SmilingBuddha #Pokhran #IndianHistory #RealityShift"
    ),
    "tags": [
        "operation smiling buddha", "pokhran 1974", "india nuclear test", "indira gandhi 1974",
        "pokhran 1998", "reality shift", "indian history shorts",
    ],
    "hashtags": ["#Shorts", "#SmilingBuddha", "#Pokhran"],
    "pinned_comment": "Bharat ka sabse bada secret mission kaunsa tha — 1974 (Smiling Buddha) ya 1998 (Operation Shakti)? 👇",
}


def thumbnail(ctx):
    _thar_bg(ctx, 0.5, night=0.0)
    _atom_symbol(ctx, 540, 880, 220, 0.5, GOLD)
    text(ctx, "SMILING", 540, 240, 128, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "BUDDHA 1974", 540, 390, 120, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "CIA SATELLITES FOOLED", 540, 540, RED, 1.0, size=42)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.smiling_buddha_1974")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
