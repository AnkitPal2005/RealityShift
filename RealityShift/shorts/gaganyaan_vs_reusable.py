"""Reality Shift Short: ISRO Gaganyaan vs Reusable Rockets — Which Should Come First? (~22.2s, 4 scenes).

Verified facts (ISRO):
- Gaganyaan: India's first human spaceflight programme using human-rated LVM3 (HLVM3) to send Indian astronauts
  (Gaganyatris) to ~400 km Low Earth Orbit and bring them safely back.
- Reusable Launch Vehicle (Pushpak RLV-TD / RLV-LEX): ISRO has completed three autonomous runway landing
  experiments (LEX-01, LEX-02, LEX-03 at Chitradurga) and is developing the Next Generation Launch Vehicle (NGLV
  Soorya) with a recoverable/reusable first stage to cut launch costs sharply.
"""

import importlib
import json
import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core import delivery, engine, lego  # noqa: F401
from core.engine import *  # noqa: F401,F403
from shorts.chabahar import Cued
from shorts.thiruparankundram import draw_face

TOPIC = "ISRO GAGANYAAN VS PUSHPAK REUSABLE ROCKET"
OUTPUTS = {"edge": "gaganyaan_vs_reusable_short.mp4", "files": "gaganyaan_vs_reusable_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "scan", "palette": "intel", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 112
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 30.0

PAL = lego.PALETTES["intel"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
CYAN = hexc("#5FD3FF")
SPACE_DARK = hexc("#060B18")
SPACE_MID = hexc("#0E1A33")
STEEL = hexc("#CBD5E1")
SLATE = hexc("#475569")
FIRE = hexc("#FF7A2A")
SKIN = hexc("#C68B59")
WHITE = (1.0, 1.0, 1.0)
GROUND_Y = 1080

SOURCES = [
    "ISRO Official: Gaganyaan Human Spaceflight Programme (HLVM3 orbital mission)",
    "ISRO Official: Pushpak Reusable Launch Vehicle Landing Experiment (RLV-LEX 01/02/03, Chitradurga) & NGLV",
]

SPEC = [
    {
        "key": "hook",
        "accent": SAFFRON,
        "text": "",
        "visual": "Sriharikota twilight pad: HLVM3 Gaganyaan rocket & Pushpak RLV winged craft side by side",
        "vo": [("hook", [("रील घिसने वालो", "REEL GHISNE WALO"),
                         ("गगनयान के साथ इसरो ने", "GAGANYAAN KE SAATH ISRO NE"),
                         ("रॉकेट वापस उतारने की रेस छेड़ दी।", "ROCKET WAAPAS UTARNE KI RACE CHHED DI.")])],
    },
    {
        "key": "cost",
        "accent": RED,
        "text": "",
        "visual": "Gaganyaan crew capsule in orbit vs expendable rocket booster burning up in atmosphere",
        "vo": [("build", [("इंसान को अंतरिक्ष भेजना शान है", "INSAAN KO ANTARIKSH BHEJNA SHAAN HAI"),
                          ("पर बार बार नया रॉकेट जलाना", "PAR BAAR BAAR NAYA ROCKET JALANA"),
                          ("करोड़ों का नुकसान है।", "KARODON KA NUKSAN HAI.")])],
    },
    {
        "key": "pushpak",
        "accent": CYAN,
        "text": "",
        "visual": "Pushpak RLV winged spaceplane touching down autonomously on a lit Chitradurga runway",
        "vo": [("tell", [("तुम तो टूटी केबल भी नहीं जोड़ते", "TUM TO TOOTI CABLE BHI NAHI JODTE"),
                         ("पर पुष्पक विमान खुद", "PAR PUSHPAK VIMAAN KHUD"),
                         ("रनवे पर लौट आता है।", "RUNWAY PAR LAUT AATA HAI.")])],
    },
    {
        "key": "verdict",
        "accent": GOLD,
        "text": "",
        "visual": "Face-off: Gaganyaan capsule vs Pushpak reusable rocket with GAGANYAAN OR REUSABLE debate card",
        "vo": [("punch", [("अब दिमाग है तो बताओ", "AB DIMAAG HAI TO BATAO"),
                          ("पहले गगनयान उड़े", "PEHLE GAGANYAAN UDE"),
                          ("या सस्ते रीयूजेबल रॉकेट बनें।", "YA SASTE REUSABLE ROCKET BANEIN.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]

HOT = {
    "REEL": RED, "GAGANYAAN": SAFFRON, "ISRO": CYAN, "ROCKET": GOLD, "RACE": RED,
    "INSAAN": SAFFRON, "SHAAN": GOLD, "JALANA": RED, "NUKSAN": RED,
    "CABLE": CYAN, "PUSHPAK": CYAN, "RUNWAY": INDIA_GREEN, "DIMAAG": GOLD,
    "REUSABLE": INDIA_GREEN,
}


# ============================================================ environments & props

def space_sky(ctx, t, earth=True):
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    g.add_color_stop_rgba(0.0, *SPACE_DARK, 1.0)
    g.add_color_stop_rgba(0.65, *SPACE_MID, 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#182A4A"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND_Y)
    ctx.fill()

    # Stars
    for i in range(36):
        sx = (i * 173 + 29) % W
        sy = 75 + (i * 131) % 680
        tw = 0.3 + 0.6 * abs(math.sin(t * 2.0 + i * 0.7))
        rgba(ctx, WHITE, tw)
        ctx.arc(sx, sy, 1.6 + (i % 2), 0, math.tau)
        ctx.fill()

    if earth:
        # Glowing Earth curve at bottom
        ctx.save()
        rgba(ctx, CYAN, 0.22)
        ctx.arc(540, 2100, 1180, math.pi * 1.15, math.pi * 1.85)
        ctx.set_line_width(24)
        ctx.stroke()
        rgba(ctx, hexc("#0D3B66"), 0.85)
        ctx.arc(540, 2100, 1168, math.pi * 1.15, math.pi * 1.85)
        ctx.line_to(W, GROUND_Y)
        ctx.line_to(0, GROUND_Y)
        ctx.close_path()
        ctx.fill()
        ctx.restore()


def lvm3_rocket(ctx, x, y, s=1.0, t=0.0, flame=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    if flame:
        fl = 60 + 22 * math.sin(t * 28)
        rgba(ctx, FIRE, 0.9)
        ctx.move_to(-26, 120)
        ctx.line_to(0, 120 + fl)
        ctx.line_to(26, 120)
        ctx.close_path()
        ctx.fill()
        rgba(ctx, GOLD, 0.95)
        ctx.move_to(-12, 120)
        ctx.line_to(0, 120 + fl * 0.65)
        ctx.line_to(12, 120)
        ctx.close_path()
        ctx.fill()

    # Side strap-on boosters (S200)
    for bx in (-34, 34):
        rgba(ctx, STEEL, 1.0)
        rrect(ctx, bx - 12, -45, 24, 165, 6)
        ctx.fill()
        ctx.move_to(bx - 12, -45)
        ctx.line_to(bx, -75)
        ctx.line_to(bx + 12, -45)
        ctx.close_path()
        ctx.fill()

    # Core stage
    rgba(ctx, WHITE, 1.0)
    rrect(ctx, -22, -135, 44, 255, 8)
    ctx.fill()
    # Crew escape tower & fairing
    rgba(ctx, SAFFRON, 1.0)
    ctx.rectangle(-22, -95, 44, 16)
    ctx.fill()
    rgba(ctx, INDIA_GREEN, 1.0)
    ctx.rectangle(-22, -73, 44, 12)
    ctx.fill()
    rgba(ctx, WHITE, 1.0)
    ctx.move_to(-22, -135)
    ctx.line_to(0, -195)
    ctx.line_to(22, -135)
    ctx.close_path()
    ctx.fill()
    # Escape spire
    rgba(ctx, RED, 1.0)
    ctx.set_line_width(6)
    ctx.move_to(0, -195)
    ctx.line_to(0, -230)
    ctx.stroke()

    ctx.restore()


def pushpak_rlv(ctx, x, y, s=1.0, ang=0.0, gear=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)

    # Delta wings
    rgba(ctx, SLATE, 1.0)
    ctx.move_to(-78, 36)
    ctx.line_to(0, -68)
    ctx.line_to(78, 36)
    ctx.line_to(24, 48)
    ctx.line_to(-24, 48)
    ctx.close_path()
    ctx.fill()

    # Fuselage
    rgba(ctx, WHITE, 1.0)
    ctx.move_to(-18, 46)
    ctx.line_to(-14, -55)
    ctx.line_to(0, -96)
    ctx.line_to(14, -55)
    ctx.line_to(18, 46)
    ctx.close_path()
    ctx.fill()

    # Thermal tiles nose & stripes
    rgba(ctx, hexc("#1E293B"), 1.0)
    ctx.move_to(-9, -68)
    ctx.line_to(0, -96)
    ctx.line_to(9, -68)
    ctx.close_path()
    ctx.fill()

    # Tricolour tail fin
    rgba(ctx, SAFFRON, 1.0)
    ctx.rectangle(-4, 14, 8, 12)
    ctx.fill()
    rgba(ctx, INDIA_GREEN, 1.0)
    ctx.rectangle(-4, 28, 8, 12)
    ctx.fill()

    if gear:
        rgba(ctx, STEEL, 1.0)
        ctx.set_line_width(5)
        ctx.move_to(-28, 46)
        ctx.line_to(-32, 66)
        ctx.move_to(28, 46)
        ctx.line_to(32, 66)
        ctx.stroke()

    ctx.restore()


def crew_capsule(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rgba(ctx, STEEL, 1.0)
    ctx.move_to(-52, 42)
    ctx.line_to(-32, -38)
    ctx.line_to(32, -38)
    ctx.line_to(52, 42)
    ctx.close_path()
    ctx.fill()
    # Heat shield base
    rgba(ctx, hexc("#334155"), 1.0)
    rrect(ctx, -56, 38, 112, 16, 8)
    ctx.fill()
    # Window
    rgba(ctx, CYAN, 0.9)
    ctx.arc(0, -4, 16, 0, math.tau)
    ctx.fill()
    # Tricolour band
    rgba(ctx, SAFFRON, 1.0)
    ctx.rectangle(-36, -28, 72, 7)
    ctx.fill()
    ctx.restore()


def gaganyatri(ctx, x, y, s=1.0, t=0.0, flip=False):
    """Indian Gaganyaan astronaut in orange flight suit with smiling face."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)

    # Boots & legs
    rgba(ctx, hexc("#1E293B"), 1.0)
    ctx.set_line_width(14)
    ctx.move_to(-14, -64)
    ctx.line_to(-16, 0)
    ctx.move_to(14, -64)
    ctx.line_to(16, 0)
    ctx.stroke()

    # Orange flight suit torso
    rgba(ctx, hexc("#E85D22"), 1.0)
    rrect(ctx, -26, -142, 52, 82, 12)
    ctx.fill()
    # White harness straps & ISRO chest patch
    rgba(ctx, WHITE, 0.9)
    ctx.rectangle(-18, -142, 7, 76)
    ctx.fill()
    ctx.rectangle(11, -142, 7, 76)
    ctx.fill()
    rgba(ctx, SAFFRON, 1.0)
    ctx.rectangle(-8, -124, 16, 4)
    ctx.fill()
    rgba(ctx, INDIA_GREEN, 1.0)
    ctx.rectangle(-8, -118, 16, 4)
    ctx.fill()

    # Helmet rim behind head
    rgba(ctx, WHITE, 0.95)
    ctx.arc(0, -168, 30, 0, math.tau)
    ctx.fill()
    draw_face(ctx, 0, -166, 22, SKIN, t, mood="calm", stubble=True, moustache=True)
    # Short dark hair
    rgba(ctx, hexc("#1B1410"), 1.0)
    ctx.arc(0, -176, 21, math.pi, 0)
    ctx.close_path()
    ctx.fill()

    ctx.restore()


def isro_scientist(ctx, x, y, s=1.0, t=0.0, flip=False):
    """ISRO scientist in white lab coat with glasses and proud smile."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)

    # Trousers
    rgba(ctx, hexc("#1E293B"), 1.0)
    ctx.set_line_width(13)
    ctx.move_to(-12, -62)
    ctx.line_to(-12, 0)
    ctx.move_to(12, -62)
    ctx.line_to(12, 0)
    ctx.stroke()

    # White coat
    rgba(ctx, WHITE, 0.96)
    rrect(ctx, -24, -142, 48, 92, 10)
    ctx.fill()
    # Blue shirt V-neck + ID lanyard
    rgba(ctx, hexc("#2563EB"), 1.0)
    ctx.move_to(-10, -142)
    ctx.line_to(0, -112)
    ctx.line_to(10, -142)
    ctx.close_path()
    ctx.fill()
    rgba(ctx, SAFFRON, 1.0)
    rrect(ctx, -6, -108, 12, 16, 2)
    ctx.fill()

    draw_face(ctx, 0, -166, 22, SKIN, t, mood="calm", glasses=True, moustache=True)
    # Neat hair
    rgba(ctx, hexc("#2A211B"), 1.0)
    ctx.arc(0, -176, 21, math.pi, 0)
    ctx.close_path()
    ctx.fill()

    ctx.restore()


# ============================================================ scenes

class Hook(Cued):
    def events(self, d):
        return [(0.05, "boom", 0.6)]

    def draw(self, ctx, t, d):
        space_sky(ctx, t, earth=False)
        # Launchpad ground
        rgba(ctx, hexc("#111827"), 1.0)
        ctx.rectangle(0, 920, W, GROUND_Y - 920)
        ctx.fill()

        # Left: Gaganyaan HLVM3 + Gaganyatri
        lvm3_rocket(ctx, 290, 740 - t * 18, 1.12, t, flame=True)
        gaganyatri(ctx, 160, 920, 1.05, t, flip=False)
        # Right: Pushpak RLV + ISRO Scientist
        pushpak_rlv(ctx, 770, 670 + math.sin(t * 2.5) * 10, 1.4, ang=-0.15)
        isro_scientist(ctx, 900, 920, 1.05, t, flip=True)

        rrect(ctx, 210, 190, 660, 74, 14)
        rgba(ctx, SAFFRON, 0.94)
        ctx.fill()
        text(ctx, "GAGANYAAN vs PUSHPAK", 540, 240, 40, hexc("#0B111A"), font=CAPTION_FONT, bold=False)


class Cost(Cued):
    def events(self, d):
        return [(0.15, "thud", 0.5)]

    def draw(self, ctx, t, d):
        space_sky(ctx, t, earth=True)
        # Orbiting Gaganyaan capsule on top left
        crew_capsule(ctx, 310 + t * 18, 430, 1.3)

        # Falling expended booster burning up on right
        bx = 760
        by = 540 + t * 55
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(0.45)
        rgba(ctx, SLATE, 0.95)
        rrect(ctx, -20, -90, 40, 180, 6)
        ctx.fill()
        rgba(ctx, FIRE, 0.85)
        ctx.arc(0, 0, 52 + 8 * math.sin(t * 20), 0, math.tau)
        ctx.fill()
        ctx.restore()

        rrect(ctx, 220, 190, 640, 74, 14)
        rgba(ctx, RED, 0.92)
        ctx.fill()
        text(ctx, "HAR LAUNCH CRORES BURNED", 540, 240, 36, WHITE, font=CAPTION_FONT, bold=False)


class Pushpak(Cued):
    def events(self, d):
        return [(0.1, "thud", 0.55)]

    def draw(self, ctx, t, d):
        space_sky(ctx, t, earth=False)
        # Lit runway
        rgba(ctx, hexc("#1E293B"), 1.0)
        ctx.move_to(0, GROUND_Y)
        ctx.line_to(350, 740)
        ctx.line_to(730, 740)
        ctx.line_to(W, GROUND_Y)
        ctx.close_path()
        ctx.fill()

        # Runway center dashes & edge lights
        rgba(ctx, GOLD, 0.85)
        for i in range(5):
            yy = 770 + i * 62
            ctx.rectangle(534, yy, 12, 30)
            ctx.fill()
        rgba(ctx, INDIA_GREEN, 0.9)
        for i in range(6):
            yy = 760 + i * 56
            spread = 190 + i * 60
            ctx.arc(540 - spread, yy, 6, 0, math.tau)
            ctx.fill()
            ctx.arc(540 + spread, yy, 6, 0, math.tau)
            ctx.fill()

        # Pushpak gliding down onto runway
        u = min(1.0, t / max(d, 0.1))
        py = 460 + u * 290
        pushpak_rlv(ctx, 540, py, 1.85, ang=-0.06 * (1.0 - u), gear=True)

        rrect(ctx, 250, 190, 580, 74, 14)
        rgba(ctx, INDIA_GREEN, 0.92)
        ctx.fill()
        text(ctx, "PUSHPAK: AUTO LANDING", 540, 240, 38, WHITE, font=CAPTION_FONT, bold=False)


class Verdict(Cued):
    def events(self, d):
        return [(0.1, "boom", 0.6)]

    def draw(self, ctx, t, d):
        space_sky(ctx, t, earth=True)
        # Left: Gaganyaan + Gaganyatri
        crew_capsule(ctx, 290, 560, 1.4)
        gaganyatri(ctx, 290, 890, 1.2, t, flip=False)
        text(ctx, "GAGANYAAN", 290, 960, 36, SAFFRON, font=CAPTION_FONT, bold=False)

        # Right: Pushpak + ISRO Scientist
        pushpak_rlv(ctx, 790, 560, 1.5, ang=0.0, gear=False)
        isro_scientist(ctx, 790, 890, 1.2, t, flip=True)
        text(ctx, "REUSABLE", 790, 960, 36, CYAN, font=CAPTION_FONT, bold=False)

        # Center VS badge
        rgba(ctx, RED, 0.95)
        ctx.arc(540, 620, 48, 0, math.tau)
        ctx.fill()
        text(ctx, "VS", 540, 636, 40, WHITE, font=CAPTION_FONT, bold=False)

        rrect(ctx, 210, 240, 660, 96, 18)
        rgba(ctx, hexc("#0E1726"), 0.92)
        ctx.fill()
        rgba(ctx, GOLD, 0.9)
        ctx.set_line_width(3)
        ctx.stroke()
        text(ctx, "PEHLE KYA ZARURI HAI?", 540, 302, 40, WHITE, font=CAPTION_FONT, bold=False)


SCENE_CLASSES = {"hook": Hook, "cost": Cost, "pushpak": Pushpak, "verdict": Verdict}

UPLOAD = {
    "titles": [
        "Gaganyaan Ya Reusable Rocket: ISRO Ka Sabse Bada Faisla! #shorts",
        "Reel Ghisne Walo Dekho: ISRO Ab Rocket Bhi Wapas Utaar Raha Hai! #shorts",
        "ISRO Gaganyaan vs Pushpak RLV: Pehle Kya Zaruri Hai? #shorts",
    ],
    "thumb_text": "GAGANYAAN VS PUSHPAK",
    "queries": [
        "isro gaganyaan vs reusable rocket",
        "pushpak rlv landing experiment isro",
        "isro next generation launch vehicle ngvl",
    ],
    "description": (
        "ISRO ek saath do bade missions par kaam kar raha hai — Gaganyaan (Bharat ka pehla human spaceflight) aur "
        "Pushpak RLV / NGLV jaise reusable rockets jo har launch ke karodon rupaye bacha sakte hain.\n\n"
        "Sources:\n"
        "- ISRO Official: Gaganyaan Programme & Pushpak RLV-LEX\n\n"
        "#Shorts #ISRO #Gaganyaan #PushpakRLV #RealityShift"
    ),
    "tags": [
        "isro gaganyaan", "pushpak rlv", "reusable rocket india", "isro shorts",
        "gaganyaan mission", "reality shift", "space shorts india",
    ],
    "hashtags": ["#Shorts", "#ISRO", "#Gaganyaan", "#RealityShift"],
    "pinned_comment": (
        "Aapke hisaab se ISRO ko abhi kis par zyada zor dena chahiye — pehle Gaganyaan se insaan ko space bhejna, "
        "ya saste reusable rockets banana? Comments mein apni rai likho!"
    ),
}


def thumbnail(ctx):
    rgba(ctx, SPACE_DARK, 1.0)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    space_sky(ctx, 0.5, earth=True)
    g = cairo.LinearGradient(0, GROUND_Y, 0, H)
    g.add_color_stop_rgba(0.0, *hexc("#0D3B66"), 0.85)
    g.add_color_stop_rgba(1.0, *SPACE_DARK, 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, GROUND_Y, W, H - GROUND_Y)
    ctx.fill()
    crew_capsule(ctx, 270, 620, 1.65)
    gaganyatri(ctx, 270, 1020, 1.35, 0.5, flip=False)
    pushpak_rlv(ctx, 810, 620, 1.75, ang=-0.12)
    isro_scientist(ctx, 810, 1020, 1.35, 0.5, flip=True)
    rgba(ctx, RED, 0.95)
    ctx.arc(540, 650, 56, 0, math.tau)
    ctx.fill()
    text(ctx, "VS", 540, 668, 48, WHITE, font=CAPTION_FONT, bold=False)
    text(ctx, "GAGANYAAN", 540, 210, 110, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "YA REUSABLE ROCKET?", 540, 330, 74, CYAN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "PEHLE KYA ZARURI?", 540, 1380, 64, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, PAL["ui"], a=0.85)


def write_alignment(final: Path) -> None:
    out = [
        {"scene": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
         "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]}
        for spec, s in zip(SPEC, engine.SCENES)
    ]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.gaganyaan_vs_reusable")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    total = sum(s["dur"] for s in engine.SCENES)
    write_alignment(final)
    upload_kit.build(story, final, total)
    if total > MAX_SECONDS:
        raise SystemExit(f"[length] {total:.1f}s is over the {MAX_SECONDS:.0f}s lock")


if __name__ == "__main__":
    main()
