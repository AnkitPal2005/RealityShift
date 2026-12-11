"""Reality Shift Short - "Su-30MKI vs China J-16 Dragon" (~21s, 5 scenes, colorful + character-rich).

Usage:
  python make.py su30_vs_j16 --kiki-export
  python make.py su30_vs_j16 --check
  python make.py su30_vs_j16 --preview
  python make.py su30_vs_j16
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
from shorts.su30 import flanker_side

TOPIC = "SU-30MKI VS CHINA J-16 DRAGON FIGHTER JET"
OUTPUTS = {"edge": "su30_vs_j16_short.mp4", "files": "su30_vs_j16_short.mp4"}
LEGO = {"header": "intel", "caption": "chip", "transition": "shutter", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 122
MUSIC_STYLE = "march"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["glacier"]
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
    "IAF Su-30MKI: twin AL-31FP thrust-vectoring (TVC) engines with canards, armed with BrahMos-A supersonic cruise missile and Astra BVR.",
    "PLAAF Shenyang J-16: Chinese Flanker derivative with AESA radar and PL-15 BVR missile (~200+ km), without thrust-vectoring nozzles or canards.",
]

SPEC = [
    {
        "key": "hook",
        "accent": GOLD,
        "text": "SU-30MKI VS J-16",
        "visual": "Golden-blue Himalayan sunset: Su-30MKI squadron vs J-16 squadron with pilots",
        "vo": [("hook", [
            ("सुखोई तीस और चीन का जे सोलह,", "SUKHOI-30 AUR CHEEN KA J-16,"),
            ("एक ही परिवार के दो शिकारी हैं।", "EK HI PARIVAAR KE DO SHIKARI HAIN."),
        ])],
    },
    {
        "key": "j16",
        "accent": RED,
        "text": "J-16: AESA + PL-15",
        "visual": "Crimson-violet sky: PLAAF pilot locking AESA radar and firing PL-15 missile",
        "vo": [("build", [
            ("जे सोलह के पास,", "J-16 KE PAAS,"),
            ("लंबी रेंज वाली मिसाइल है।", "LAMBI RANGE WALI MISSILE HAI."),
        ])],
    },
    {
        "key": "su30",
        "accent": SONAR,
        "text": "3D THRUST VECTORING",
        "visual": "Vibrant cobalt-cyan sky: IAF pilot pulling stick as Su-30MKI pitches into Cobra maneuver",
        "vo": [("tell", [
            ("पर सुखोई के मुड़ने वाले इंजन,", "PAR SUKHOI KE MUDNE WALE ENGINE,"),
            ("हवा में पलट सकते हैं।", "HAWA MEIN PALAT SAKTE HAIN."),
        ])],
    },
    {
        "key": "brahmos",
        "accent": SAFFRON,
        "text": "BRAHMOS SUPERSONIC PUNCH",
        "visual": "Fiery orange dusk: Su-30MKI fires BrahMos hitting enemy airbase with fleeing soldiers",
        "vo": [("punch", [
            ("ऊपर से ब्रह्मोस मिसाइल,", "UPAR SE BRAHMOS MISSILE,"),
            ("दुश्मन के बेस तबाह कर दे।", "DUSHMAN KE BASE TABAAH KAR DE."),
        ])],
    },
    {
        "key": "debate",
        "accent": GREEN,
        "text": "SU-30MKI OR J-16?",
        "visual": "Colorful split-screen: IAF Pilot + Su-30MKI vs PLAAF Pilot + J-16",
        "vo": [("punch", [
            ("तो बताओ,", "TO BATAO,"),
            ("असली जंग में कौन जीतेगा।", "ASLI JUNG MEIN KAUN JEETEGA."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SUKHOI-30": SAFFRON, "SUKHOI": SAFFRON, "J-16": RED, "CHEEN": RED,
    "SHIKARI": GOLD, "MISSILE": RED, "RANGE": RED,
    "ENGINE": SONAR, "PALAT": SONAR,
    "BRAHMOS": SAFFRON, "TABAAH": RED,
    "JEETEGA": GREEN, "JUNG": GOLD,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ COLORFUL BACKGROUNDS & CHARACTERS
def rich_sky(ctx, t, theme="sunset"):
    """Vibrant multi-stop sky + snow-capped Himalayas + drifting clouds."""
    palettes = {
        "sunset": ((0.0, "#102542"), (0.38, "#28587B"), (0.72, "#E07A5F"), (1.0, "#2B192E")),
        "crimson": ((0.0, "#1A0B2E"), (0.45, "#5C164E"), (0.78, "#B83B5E"), (1.0, "#1F1024")),
        "cobalt": ((0.0, "#0A2463"), (0.45, "#1E5F9E"), (0.80, "#3E92CC"), (1.0, "#142D4C")),
        "dusk": ((0.0, "#1F132A"), (0.42, "#7A2E3A"), (0.75, "#E86F2C"), (1.0, "#21151B")),
    }
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in palettes[theme]:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Glowing sun/moon disc
    sun_c = GOLD if theme in ("sunset", "dusk") else hexc("#A8E6FF")
    glow(ctx, 540, 420, 220, sun_c, 0.25)
    circle(ctx, 540, 420, 68, sun_c, 0.78)

    # Drifting clouds
    for i, (cx, cy, r) in enumerate(((180, 380, 75), (840, 470, 90), (480, 620, 65))):
        dx = ((cx + t * (18 + i * 7)) % (W + 200)) - 100
        for ox, oy, cr in ((0, 0, r), (-r * 0.6, 12, r * 0.7), (r * 0.6, 10, r * 0.75)):
            circle(ctx, dx + ox, cy + oy, cr, (1, 1, 1), 0.14)

    # Snow-capped Himalayan peaks at bottom of stage (above caption band)
    peaks = [(0, 1140), (140, 960), (290, 1050), (460, 890), (630, 1030), (810, 920), (960, 1020), (1080, 1140)]
    ctx.move_to(*peaks[0])
    for px, py in peaks[1:]:
        ctx.line_to(px, py)
    ctx.close_path()
    rgba(ctx, hexc("#1B2838"), 0.92)
    ctx.fill()
    # Snow caps
    for px, py in ((140, 960), (460, 890), (810, 920)):
        ctx.move_to(px, py)
        ctx.line_to(px - 44, py + 52)
        ctx.line_to(px + 44, py + 52)
        ctx.close_path()
        rgba(ctx, hexc("#DCEEFB"), 0.70)
        ctx.fill()

    # Dark UI footer band below y=1150 so captions & Shorts UI stay ultra-legible
    g2 = cairo.LinearGradient(0, 1100, 0, 1300)
    g2.add_color_stop_rgba(0, 0.03, 0.05, 0.09, 0.0)
    g2.add_color_stop_rgba(0.5, 0.03, 0.05, 0.09, 0.88)
    g2.add_color_stop_rgba(1, 0.03, 0.05, 0.09, 0.98)
    ctx.set_source(g2)
    ctx.rectangle(0, 1100, W, H - 1100)
    ctx.fill()


def fighter_pilot(ctx, x, y, s=1.0, side="india", pose="salute", t=0.0):
    """Expressive fighter pilot character with helmet, visor, oxygen mask, and flight suit."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    suit = hexc("#2E5E4E") if side == "india" else hexc("#3B4252")
    trim = SAFFRON if side == "india" else RED
    helmet = hexc("#E2E8F0") if side == "india" else hexc("#475569")

    # Torso / flight suit
    rrect(ctx, -48, -110, 96, 120, 18)
    rgba(ctx, suit)
    ctx.fill_preserve()
    rgba(ctx, (0.05, 0.07, 0.1))
    ctx.set_line_width(4)
    ctx.stroke()
    # Harness straps
    line(ctx, [(-24, -108), (-18, 0)], trim, 8)
    line(ctx, [(24, -108), (18, 0)], trim, 8)
    # Patch
    circle(ctx, -28, -70, 11, trim)

    # Arms
    if pose == "salute":
        line(ctx, [(-46, -90), (-62, -45), (-48, -12)], suit, 22)
        line(ctx, [(46, -90), (74, -125), (42, -162)], suit, 22)
        circle(ctx, 42, -162, 11, hexc("#D69E72"))
    elif pose == "stick":
        line(ctx, [(-46, -90), (-58, -50), (-15, -35)], suit, 22)
        line(ctx, [(46, -90), (58, -50), (15, -35)], suit, 22)
        line(ctx, [(0, 10), (0, -40)], hexc("#1E293B"), 10)
        circle(ctx, 0, -40, 12, RED)
    else:
        line(ctx, [(-46, -90), (-64, -40), (-56, 0)], suit, 22)
        line(ctx, [(46, -90), (68, -75), (96, -95)], suit, 22)

    # Helmet + Visor + Oxygen Mask
    circle(ctx, 0, -155, 42, helmet)
    if side == "india":
        # Tricolor stripe on helmet
        rrect(ctx, -10, -196, 20, 10, 3)
        rgba(ctx, SAFFRON)
        ctx.fill()
    else:
        # Red star
        circle(ctx, 0, -184, 8, RED)
    # Tinted Visor
    rrect(ctx, -28, -172, 56, 26, 10)
    rgba(ctx, SONAR if side == "india" else hexc("#F59E0B"), 0.88)
    ctx.fill()
    # Oxygen mask + hose
    rrect(ctx, -18, -144, 36, 28, 8)
    rgba(ctx, hexc("#1E293B"))
    ctx.fill()
    ctx.move_to(0, -116)
    ctx.curve_to(12, -95, 22, -75, 10, -50)
    rgba(ctx, hexc("#0F172A"))
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.restore()


def fleeing_soldier(ctx, x, y, s=1.0, t=0.0):
    """Animated panic soldier running away from airbase strike."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    swing = math.sin(t * 15) * 18
    line(ctx, [(-8, -32), (-8 + swing, 0)], hexc("#4A5568"), 10)
    line(ctx, [(8, -32), (8 - swing, 0)], hexc("#4A5568"), 10)
    rrect(ctx, -14, -70, 28, 40, 6)
    rgba(ctx, hexc("#6B7280"))
    ctx.fill()
    # Raised arms in panic
    line(ctx, [(-12, -62), (-28, -92)], hexc("#6B7280"), 8)
    line(ctx, [(12, -62), (28, -92)], hexc("#6B7280"), 8)
    circle(ctx, 0, -84, 14, hexc("#D69E72"))
    rrect(ctx, -15, -99, 30, 12, 5)
    rgba(ctx, hexc("#374151"))
    ctx.fill()
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"s": self.cue("SHIKARI", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["s"], "boom")]

    def draw(self, ctx, t, d):
        rich_sky(ctx, t, "sunset")
        # Wingman jets + lead jets
        flanker_side(ctx, 210, 480, 220, -0.14, t, burner=0.85, c=hexc("#8FA3B8"), roundel=True)
        flanker_side(ctx, 320, 610, 390, -0.14, t, burner=1.0, c=hexc("#788896"), roundel=True)

        ctx.save()
        ctx.translate(870, 740)
        ctx.scale(-1, 1)
        flanker_side(ctx, 0, 0, 220, -0.14, t, burner=0.85, c=hexc("#5A626A"), roundel=False)
        ctx.restore()
        ctx.save()
        ctx.translate(770, 870)
        ctx.scale(-1, 1)
        flanker_side(ctx, 0, 0, 390, -0.14, t, burner=1.0, c=hexc("#4A525C"), roundel=False)
        ctx.restore()

        # Pilot portraits in corners
        fighter_pilot(ctx, 130, 1080, 0.82, "india", "salute", t)
        fighter_pilot(ctx, 950, 1080, 0.82, "china", "stand", t)
        tag(ctx, "IAF SU-30MKI", 280, 410, SAFFRON, 1.0, size=34)
        tag(ctx, "PLAAF J-16", 790, 670, RED, 1.0, size=34)
        text(ctx, "VS", 540, 735, 92, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)


class J16(Cued):
    def beats(self, d):
        return {"m": self.cue("MISSILE", d * 0.55)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["m"], "arrow")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rich_sky(ctx, t, "crimson")
        for r in (150, 270, 390):
            ctx.arc(800, 660, r, math.pi * 0.72, math.pi * 1.28)
            rgba(ctx, RED, 0.40)
            ctx.set_line_width(4)
            ctx.stroke()
        ctx.save()
        ctx.translate(760, 660)
        ctx.scale(-1, 1)
        flanker_side(ctx, 0, 0, 440, 0.0, t, burner=0.85, c=hexc("#5A626A"), missile=True, roundel=False)
        ctx.restore()

        u = clamp((t - b["m"]) / 0.6)
        if u > 0:
            mx = lerp(650, 90, u)
            line(ctx, [(mx + 95, 680), (mx, 680)], RED, 10)
            glow(ctx, mx, 680, 42, GOLD, 0.8)

        fighter_pilot(ctx, 880, 1090, 0.92, "china", "stick", t)
        tag(ctx, "PL-15 BVR: 200+ KM", 540, 410, RED, 1.0, size=42)


class Su30(Cued):
    def beats(self, d):
        return {"p": self.cue("PALAT", d * 0.55)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["p"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["p"]) / 0.5)
        rich_sky(ctx, t, "cobalt")
        ang = -0.15 - 0.68 * ease_out_back(u)
        glow(ctx, 540, 690, 260, SONAR, 0.30 + 0.25 * u)
        flanker_side(ctx, 510, 710, 490, ang, t, burner=1.0, c=hexc("#8FA3B8"), nozzle=0.35 * u, roundel=True)
        fighter_pilot(ctx, 150, 1090, 0.92, "india", "stick", t)
        tag(ctx, "3D THRUST VECTORING", 540, 390, SONAR, 1.0, size=40)
        tag(ctx, "COBRA SUPER-MANEUVER", 540, 960, GOLD, 1.0, size=36)


class Brahmos(Cued):
    def beats(self, d):
        return {"t": self.cue("TABAAH", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.08, "arrow"), (b["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp(t / max(0.3, b["t"]))
        rich_sky(ctx, t, "dusk")
        # Enemy airbase hangar & radar tower on right
        rrect(ctx, 730, 880, 210, 110, 8)
        rgba(ctx, hexc("#374151"))
        ctx.fill()
        line(ctx, [(960, 990), (960, 830)], STEEL, 6)
        circle(ctx, 960, 825, 16, RED)

        flanker_side(ctx, 270, 540, 390, -0.08, t, burner=1.0, c=hexc("#8FA3B8"), roundel=True)
        mx = lerp(310, 840, u)
        my = lerp(580, 890, u)
        line(ctx, [(mx - 95, my - 35), (mx, my)], SAFFRON, 12)
        glow(ctx, mx, my, 48, GOLD, 0.9)

        # Panicked enemy soldiers running
        fleeing_soldier(ctx, 680 - t * 35, 1030, 0.85, t)
        fleeing_soldier(ctx, 750 - t * 25, 1040, 0.78, t + 0.4)

        if t >= b["t"]:
            bu = clamp((t - b["t"]) / 0.5)
            glow(ctx, 840, 890, 250 * bu, SAFFRON, 0.80 * (1.0 - bu * 0.35))
        tag(ctx, "BRAHMOS-A: MACH 2.8", 540, 390, SAFFRON, 1.0, size=42)


class Debate(Cued):
    def beats(self, d):
        return {"j": self.cue("JEETEGA", d * 0.55)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["j"], "pop")]

    def draw(self, ctx, t, d):
        rich_sky(ctx, t, "sunset")
        line(ctx, [(540, 400), (540, 1080)], UI, 4)

        flanker_side(ctx, 270, 620, 340, -0.15, t, burner=0.85, c=hexc("#8FA3B8"), roundel=True)
        fighter_pilot(ctx, 270, 930, 0.90, "india", "salute", t)
        text(ctx, "SU-30MKI", 270, 1010, 56, SAFFRON, font=CAPTION_FONT, bold=False)

        ctx.save()
        ctx.translate(810, 620)
        ctx.scale(-1, 1)
        flanker_side(ctx, 0, 0, 340, -0.15, t, burner=0.85, c=hexc("#5A626A"), roundel=False)
        ctx.restore()
        fighter_pilot(ctx, 810, 930, 0.90, "china", "stand", t)
        text(ctx, "J-16", 810, 1010, 56, RED, font=CAPTION_FONT, bold=False)

        text(ctx, "VS", 540, 680, 76, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
        tag(ctx, "COMMENT: SU-30MKI OR J-16?", 540, 1085, GOLD, 1.0, size=36)


SCENES = [Hook, J16, Su30, Brahmos, Debate]
SCENE_CLASSES = {"hook": Hook, "j16": J16, "su30": Su30, "brahmos": Brahmos, "debate": Debate}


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
        "Su-30MKI vs China J-16 Dragon: Asli Jung Mein Kaun Jeetega? #shorts",
        "Bharat Ka Su-30MKI vs Cheen Ka J-16 — Thrust Vectoring Ya PL-15? #shorts",
        "Su-30MKI Ke BrahMos Aur TVC Ke Aage J-16 Tik Payega? #shorts",
    ],
    "title": "Su-30MKI vs China J-16 Dragon: Asli Jung Mein Kaun Jeetega? #shorts",
    "thumb_text": "SU-30MKI VS J-16",
    "queries": ["su30mki vs j16", "indian air force su30mki", "china j16 dragon fighter jet"],
    "description": (
        "Bharat ka Su-30MKI aur China ka J-16 Dragon dono ek hi Flanker parivaar se hain — par J-16 ke paas "
        "AESA radar + PL-15 missile hai, jabki Su-30MKI ke paas 3D Thrust Vectoring nozzles aur BrahMos-A hai!\n\n"
        "Aapke hisaab se asli dogfight mein kaun jeetega? Comment mein likho!\n\n"
        "#Shorts #Su30MKI #J16 #IndianAirForce #RealityShift"
    ),
    "tags": [
        "su30mki vs j16", "su 30 mki", "china j16 dragon", "indian air force",
        "brahmos su30", "iaf vs plaaf", "reality shift", "defense shorts",
    ],
    "hashtags": ["#Shorts", "#Su30MKI", "#IndianAirForce"],
    "pinned_comment": "Su-30MKI (Thrust Vectoring + BrahMos) vs J-16 (AESA + PL-15) — asli jung mein kaun jeetega? 👇",
}


def thumbnail(ctx):
    rich_sky(ctx, 0.5, "sunset")
    flanker_side(ctx, 290, 860, 440, -0.18, 0.5, burner=1.0, c=hexc("#8FA3B8"), roundel=True)
    ctx.save()
    ctx.translate(790, 860)
    ctx.scale(-1, 1)
    flanker_side(ctx, 0, 0, 440, -0.18, 0.5, burner=1.0, c=hexc("#5A626A"), roundel=False)
    ctx.restore()
    fighter_pilot(ctx, 200, 1260, 1.05, "india", "salute", 0.5)
    fighter_pilot(ctx, 880, 1260, 1.05, "china", "stand", 0.5)
    text(ctx, "SU-30MKI", 540, 240, 118, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "VS J-16", 540, 400, 124, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "BRAHMOS VS PL-15", 540, 560, GOLD, 1.0, size=42)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.su30_vs_j16")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
