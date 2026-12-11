"""Reality Shift Short - "Quicksand Survival Simulation: 90% Make This Mistake!" (~27s, 5 scenes).

Usage:
  python make.py quicksand_survival --kiki-export
  python make.py quicksand_survival --check
  python make.py quicksand_survival --preview
  python make.py quicksand_survival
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

TOPIC = "QUICKSAND DALDAL SURVIVAL SIMULATION"
OUTPUTS = {"edge": "quicksand_survival_short.mp4", "files": "quicksand_survival_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "shutter", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 128
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 32.0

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
    "Physics of quicksand (non-Newtonian shear-thinning suspension): agitation/struggling reduces viscosity and pulls objects deeper.",
    "Survival physics: lying flat on the back distributes body weight across a larger surface area, increasing buoyancy.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "DALDAL SURVIVAL: 10 SEC!",
        "visual": "Red alert over jungle quicksand with character trapped waist-deep",
        "vo": [("hook", [
            ("अगर आप दलदल में फंस जाएं,", "AGAR AAP DALDAL MEIN PHANS JAAYEIN,"),
            ("तो जान बचाने के लिए क्या करेंगे।", "TO JAAN BACHANE KE LIYE KYA KARENGE."),
        ])],
    },
    {
        "key": "options",
        "accent": GOLD,
        "text": "CHOOSE A, B OR C!",
        "visual": "3 colorful vector option cards pop in: A (Struggle), B (Lie Back), C (Drop Bag)",
        "vo": [("build", [
            ("ऑप्शन ए हाथ पैर मारना,", "OPTION A: HAATH PAIR MAARNA,"),
            ("ऑप्शन बी पीछे लेट जाना,", "OPTION B: PEECHHE LET JAANA,"),
            ("या ऑप्शन सी बैग फेंकना।", "YA OPTION C: BAG PHENKNA."),
        ])],
    },
    {
        "key": "sim_a",
        "accent": RED,
        "text": "OPTION A: SINKING FASTER!",
        "visual": "PyCairo simulation: struggling character sinks rapidly with downward force arrows and red X",
        "vo": [("tell", [
            ("ऑप्शन ए चुनने पर,", "OPTION A CHUNNE PAR,"),
            ("दलदल और ढीला होकर आपको तेजी से खींचता है।", "DALDAL AUR DHEELA HOKAR TEZI SE KHEENCHTA HAI."),
        ])],
    },
    {
        "key": "sim_b",
        "accent": GREEN,
        "text": "OPTION B: FLOAT & SURVIVE!",
        "visual": "PyCairo simulation: character lies back flat, weight spreads evenly, floats safely with green check",
        "vo": [("punch", [
            ("पर पीछे लेटते ही,", "PAR PEECHHE LETTE HI,"),
            ("वजन फैल जाता है और आप तैरने लगते हैं।", "WAZAN PHAIL JAATA HAI AUR AAP TAIRNE LAGTE HAIN."),
        ])],
    },
    {
        "key": "loop",
        "accent": SAFFRON,
        "text": "90% MAKE THIS MISTAKE!",
        "visual": "Split comparison A vs B + seamless loop back to Hook",
        "vo": [("punch", [
            ("ऑप्शन बी सही जवाब है,", "OPTION B SAHI JAWAAB HAI,"),
            ("वरना नब्बे प्रतिशत लोग यही गलती करते हैं,", "WARNA 90% LOG YAHI GALTI KARTE HAIN,"),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "DALDAL": RED, "PHANS": RED, "BACHANE": GREEN,
    "OPTION": GOLD, "HAATH": RED, "PEECHHE": GREEN, "BAG": SONAR,
    "DHEELA": RED, "TEZI": RED, "KHEENCHTA": RED,
    "WAZAN": SONAR, "TAIRNE": GREEN,
    "SAHI": GREEN, "90%": RED, "GALTI": RED,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ JUNGLE QUICKSAND & CHARACTER HELPERS
def jungle_bg(ctx, t, alert=False):
    """Vibrant jungle sky + lush foliage + bubbling quicksand pit."""
    g = cairo.LinearGradient(0, 0, 0, H)
    if alert:
        stops = ((0.0, "#1E0E18"), (0.38, "#591C27"), (0.72, "#24472D"), (1.0, "#142216"))
    else:
        stops = ((0.0, "#0F2A3F"), (0.40, "#2A6F7D"), (0.72, "#274E2E"), (1.0, "#142216"))
    for at, c in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Jungle hills & palm/tree silhouettes
    for tx, ty, r in ((110, 740, 140), (960, 720, 155), (220, 800, 110), (850, 790, 115)):
        circle(ctx, tx, ty, r, hexc("#1B3B22"), 0.90)

    # Solid jungle bank left & right
    rrect(ctx, -20, 820, 1120, 320, 0)
    rgba(ctx, hexc("#2E4A24"))
    ctx.fill()

    # Quicksand mud pit in center
    g_mud = cairo.LinearGradient(0, 845, 0, 1080)
    g_mud.add_color_stop_rgb(0, *hexc("#9C7A4C"))
    g_mud.add_color_stop_rgb(1, *hexc("#5C4324"))
    ctx.set_source(g_mud)
    ctx.save()
    ctx.translate(540, 960)
    ctx.scale(420, 115)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    ctx.fill_preserve()
    rgba(ctx, hexc("#3D2B14"))
    ctx.set_line_width(6)
    ctx.stroke()

    # Animated ripples & bubbles in mud
    for i in range(6):
        bx = 270 + i * 105 + math.sin(t * 2 + i) * 14
        by = 935 + (i % 3) * 26
        r = 6 + 6 * abs(math.sin(t * 3.5 + i * 1.1))
        circle(ctx, bx, by, r, hexc("#C49F6C"), 0.55)

    # Dark caption band footer below y=1100
    g2 = cairo.LinearGradient(0, 1080, 0, 1260)
    g2.add_color_stop_rgba(0, 0.03, 0.05, 0.04, 0.0)
    g2.add_color_stop_rgba(0.5, 0.03, 0.05, 0.04, 0.90)
    g2.add_color_stop_rgba(1, 0.03, 0.05, 0.04, 0.98)
    ctx.set_source(g2)
    ctx.rectangle(0, 1080, W, H - 1080)
    ctx.fill()


def adventurer(ctx, x, y, s=1.0, mode="panic", t=0.0, sink=0.0):
    """Expressive adventurer character: upright panic, sinking, or floating flat on back."""
    ctx.save()
    ctx.translate(x, y + sink)
    ctx.scale(s, s)
    shirt = hexc("#E07A5F")
    pants = hexc("#3D405B")
    skin = hexc("#D69E72")
    hair = hexc("#2B2118")

    if mode == "float":
        # Lying flat on back across the quicksand surface!
        ctx.rotate(-0.08 + math.sin(t * 2.5) * 0.04)
        # Legs stretched out right
        line(ctx, [(30, -10), (115, -14)], pants, 22)
        line(ctx, [(30, 10), (115, 16)], pants, 22)
        # Torso horizontal
        rrect(ctx, -45, -24, 82, 48, 16)
        rgba(ctx, shirt)
        ctx.fill()
        # Arms spread wide for buoyancy
        line(ctx, [(-15, -22), (-45, -62)], shirt, 18)
        line(ctx, [(-15, 22), (-45, 62)], shirt, 18)
        # Head resting calm
        circle(ctx, -74, 0, 28, skin)
        circle(ctx, -84, -8, 18, hair)
        # Smile
        ctx.arc(-68, 4, 8, 0.2, math.pi - 0.2)
        rgba(ctx, (0.2, 0.1, 0.1))
        ctx.set_line_width(3)
        ctx.stroke()
    else:
        # Upright in mud (legs hidden under mud line if sink >= 0)
        flail = math.sin(t * 16) * 26 if mode == "panic" else 0.0
        # Torso
        rrect(ctx, -34, -105, 68, 86, 16)
        rgba(ctx, shirt)
        ctx.fill_preserve()
        rgba(ctx, (0.1, 0.08, 0.06))
        ctx.set_line_width(4)
        ctx.stroke()
        # Backpack straps
        line(ctx, [(-18, -102), (-18, -22)], hexc("#5C4033"), 8)
        line(ctx, [(18, -102), (18, -22)], hexc("#5C4033"), 8)
        # Flailing arms
        line(ctx, [(-32, -92), (-62, -125 + flail)], shirt, 18)
        circle(ctx, -62, -125 + flail, 10, skin)
        line(ctx, [(32, -92), (62, -125 - flail)], shirt, 18)
        circle(ctx, 62, -125 - flail, 10, skin)
        # Head
        circle(ctx, 0, -138, 30, skin)
        rrect(ctx, -28, -168, 56, 22, 10)
        rgba(ctx, hair)
        ctx.fill()
        # Wide panicked eyes + open mouth
        circle(ctx, -10, -142, 5, (1, 1, 1))
        circle(ctx, 10, -142, 5, (1, 1, 1))
        circle(ctx, -10, -142, 2.5, (0, 0, 0))
        circle(ctx, 10, -142, 2.5, (0, 0, 0))
        circle(ctx, 0, -124, 7, hexc("#7F1D1D"))
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"p": self.cue("PHANS", d * 0.5)}

    def events(self, d):
        return [(0.05, "alarm"), (self.beats(d)["p"], "boom")]

    def draw(self, ctx, t, d):
        jungle_bg(ctx, t, alert=True)
        pulse = 0.5 + 0.5 * math.sin(t * 10)
        rrect(ctx, 150, 340, 780, 92, 20)
        rgba(ctx, RED, 0.78 + 0.2 * pulse)
        ctx.fill()
        text(ctx, "ALERT: QUICKSAND TRAP!", 540, 404, 48, (1, 1, 1), font=CAPTION_FONT, bold=False)

        adventurer(ctx, 540, 945, 1.35, "panic", t, sink=10 + 18 * clamp(t / max(0.5, d)))
        # Mud lip in front of waist
        rrect(ctx, 350, 945, 380, 75, 24)
        rgba(ctx, hexc("#8C6A3E"), 0.94)
        ctx.fill()
        tag(ctx, "10 SECONDS TO SURVIVE", 540, 520, GOLD, 1.0, size=38)


class Options(Cued):
    def beats(self, d):
        return {"a": 0.1, "b": self.cue("PEECHHE", d * 0.38), "c": self.cue("BAG", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(b["a"], "pop"), (b["b"], "pop"), (b["c"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        jungle_bg(ctx, t, alert=False)
        cards = [
            (540, 450, "A", "HAATH-PAIR MAARNA", RED, b["a"]),
            (540, 680, "B", "PEECHHE LET JAANA", GREEN, b["b"]),
            (540, 910, "C", "BAG PHENKNA", SONAR, b["c"]),
        ]
        for cx, cy, badge, label, col, bt in cards:
            u = ease_out_back(clamp((t - bt) / 0.35))
            if u <= 0.02:
                continue
            ctx.save()
            ctx.translate(cx, cy)
            ctx.scale(u, u)
            rrect(ctx, -410, -82, 820, 164, 24)
            rgba(ctx, hexc("#142230"), 0.94)
            ctx.fill_preserve()
            rgba(ctx, col, 0.9)
            ctx.set_line_width(5)
            ctx.stroke()

            rrect(ctx, -380, -52, 104, 104, 20)
            rgba(ctx, col)
            ctx.fill()
            text(ctx, badge, -328, 22, 64, INK, font=CAPTION_FONT, bold=False)
            text(ctx, label, 30, 16, 46, (1, 1, 1), font=CAPTION_FONT, bold=False)
            ctx.restore()


class SimA(Cued):
    def beats(self, d):
        return {"k": self.cue("KHEENCHTA", d * 0.65)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["k"], "thud")]

    def draw(self, ctx, t, d):
        jungle_bg(ctx, t, alert=True)
        u = clamp(t / max(0.5, d))
        adventurer(ctx, 540, 910, 1.32, "panic", t, sink=80 * u)
        # Mud cover rising over body
        rrect(ctx, 340, 930, 400, 100, 26)
        rgba(ctx, hexc("#8C6A3E"), 0.96)
        ctx.fill()

        # Downward red suction arrows
        for ax in (360, 720):
            ay = 640 + ((t * 140) % 160)
            line(ctx, [(ax, ay), (ax, ay + 85)], RED, 10)
            line(ctx, [(ax - 22, ay + 62), (ax, ay + 90), (ax + 22, ay + 62)], RED, 10)

        text(ctx, "X", 840, 520, 140, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "OPTION A: VISCOSITY DROPS!", 540, 410, RED, 1.0, size=38)


class SimB(Cued):
    def beats(self, d):
        return {"t": self.cue("TAIRNE", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["t"], "pop")]

    def draw(self, ctx, t, d):
        jungle_bg(ctx, t, alert=False)
        u = ease_out_back(clamp(t / 0.8))
        adventurer(ctx, 540, 920 - 25 * u, 1.32, "float", t, sink=0.0)

        # Upward green buoyancy arrows
        for ax in (390, 540, 690):
            ay = 1040 - ((t * 90) % 70)
            line(ctx, [(ax, ay), (ax, ay - 55)], GREEN, 8)
            line(ctx, [(ax - 16, ay - 38), (ax, ay - 60), (ax + 16, ay - 38)], GREEN, 8)

        rrect(ctx, 760, 430, 140, 140, 28)
        rgba(ctx, GREEN)
        ctx.fill()
        line(ctx, [(795, 505), (822, 535), (868, 470)], INK, 14)
        tag(ctx, "OPTION B: WEIGHT SPREADS!", 470, 410, GREEN, 1.0, size=38)


class Loop(Cued):
    def beats(self, d):
        return {"g": self.cue("GALTI", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["g"], "pop")]

    def draw(self, ctx, t, d):
        jungle_bg(ctx, t, alert=False)
        line(ctx, [(540, 420), (540, 1060)], UI, 4)

        # Left: Option A sinking (Red X)
        adventurer(ctx, 270, 940, 0.95, "panic", t, sink=45)
        rrect(ctx, 140, 935, 260, 70, 20)
        rgba(ctx, hexc("#8C6A3E"), 0.95)
        ctx.fill()
        text(ctx, "OPTION A: X", 270, 540, 54, RED, font=CAPTION_FONT, bold=False)

        # Right: Option B floating (Green Check)
        adventurer(ctx, 810, 900, 0.95, "float", t, sink=0.0)
        text(ctx, "OPTION B: SAFE", 810, 540, 54, GREEN, font=CAPTION_FONT, bold=False)
        tag(ctx, "COMMENT: WHICH DID YOU PICK?", 540, 1075, GOLD, 1.0, size=36)


SCENES = [Hook, Options, SimA, SimB, Loop]
SCENE_CLASSES = {"hook": Hook, "options": Options, "sim_a": SimA, "sim_b": SimB, "loop": Loop}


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
        "Daldal (Quicksand) Mein Phans Jaayein To Kya Karein? 90% Ye Galti Karte Hain! #shorts",
        "Quicksand Survival Simulation: Option A, B Ya C — Kaunsa Bachayega? #shorts",
        "Daldal Mein Haath-Pair Maarne Se Kya Hota Hai? Science Simulation #shorts",
    ],
    "title": "Daldal (Quicksand) Mein Phans Jaayein To Kya Karein? 90% Ye Galti Karte Hain! #shorts",
    "thumb_text": "DALDAL SE KAISE BACHEIN?",
    "queries": ["quicksand survival hindi", "daldal mein phans jaye to kya kare", "quicksand physics simulation"],
    "description": (
        "Agar aap kabhi daldal (quicksand) mein phans jaayein to haath-pair maarne (Option A) se daldal aur "
        "dheela hokar aapko tezi se neeche kheenchta hai! Par peechhe let jaane (Option B) se body weight "
        "phail jaata hai aur aap upar tairne lagte hain.\n\n"
        "Aapne pehle kaunsa option chuna tha — A, B ya C? Comment mein likho!\n\n"
        "#Shorts #Quicksand #SurvivalScience #PhysicsFacts #RealityShift"
    ),
    "tags": [
        "quicksand survival", "daldal mein phans jaye to kya kare", "quicksand physics",
        "survival facts hindi", "science simulation shorts", "reality shift",
    ],
    "hashtags": ["#Shorts", "#Quicksand", "#RealityShift"],
    "pinned_comment": "Sach batana — video dekhne se pehle aapne A, B ya C mein se kaunsa option chuna tha? 👇",
}


def thumbnail(ctx):
    jungle_bg(ctx, 0.5, alert=True)
    adventurer(ctx, 300, 950, 1.15, "panic", 0.5, sink=45)
    rrect(ctx, 160, 945, 280, 75, 20)
    rgba(ctx, hexc("#8C6A3E"), 0.96)
    ctx.fill()
    adventurer(ctx, 790, 900, 1.15, "float", 0.5, sink=0.0)
    text(ctx, "DALDAL TRAP!", 540, 240, 114, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "A, B YA C?", 540, 400, 124, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "90% MAKE THIS MISTAKE", 540, 560, SAFFRON, 1.0, size=40)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.quicksand_survival")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
