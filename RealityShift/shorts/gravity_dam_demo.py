"""Reality Shift Demo - "How a Gravity Dam Works" (2D Articulated Engineer + Cross-Section Physics, ~22s).

Usage:
  python make.py gravity_dam_demo --preview
  python shorts/gravity_dam_demo.py --engine edge
  python make.py gravity_dam_demo --kiki-export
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
from shorts.chabahar import Cued

TOPIC = "HOW A GRAVITY DAM WORKS ENGINEERING EXPLAINER"
OUTPUTS = {"edge": "gravity_dam_demo_short.mp4", "files": "gravity_dam_demo_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "glacier", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.50
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 118
MUSIC_STYLE = "ambient"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 28.0

WHITE = (1, 1, 1)
INK = hexc("#1A1D24")
SKY_TOP = hexc("#4A90D9")
SKY_BOT = hexc("#AED9F4")
GRASS_LIGHT = hexc("#6BBF59")
GRASS_DARK = hexc("#4B943D")
SOIL = hexc("#8D7B68")
ROCK = hexc("#5B5754")
WATER = hexc("#3FA9F5")
WATER_DEEP = hexc("#1D70B8")
ORANGE = hexc("#FF6B1A")
YELLOW = hexc("#FFD21F")
RED = hexc("#EF3B3B")
CONCRETE = hexc("#CFCBC4")
CONCRETE_DARK = hexc("#A8A39B")
STEEL = hexc("#AEB8C2")

SOURCES = [
    "Civil Engineering: Gravity dams rely on massive triangular concrete cross-section weight to resist horizontal hydrostatic water pressure.",
    "Mass concrete curing generates exothermic heat of hydration inside thick dam cores.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "Engineer stands by thin brick wall holding river; wall cracks and engineer braces in panic",
        "vo": [("hook", [
            ("एक पतली दीवार,", "EK PATLI DEEWAR,"),
            ("नदी के दबाव से टूट जाती है।", "NADI KE DABAAV SE TOOT JAATI HAI."),
        ])],
    },
    {
        "key": "collapse",
        "accent": WATER,
        "text": "",
        "visual": "Brick wall shatters, water jets burst, engineer tumbles in white foam wave",
        "vo": [("build", [
            ("और तेज बहाव,", "AUR TEZ BAHAAV,"),
            ("सब कुछ बहा ले जाता है।", "SAB KUCH BAHA LE JAATA HAI."),
        ])],
    },
    {
        "key": "build",
        "accent": ORANGE,
        "text": "",
        "visual": "Concrete mixer truck pumps concrete into wooden formwork as engineer holds hose",
        "vo": [("tell", [
            ("इसलिए नीचे से चौड़ा,", "ISLIYE NEECHE SE CHAUDA,"),
            ("त्रिकोण बांध बनाया जाता है।", "TRIKON BAANDH BANAYA JAATA HAI."),
        ])],
    },
    {
        "key": "gravity",
        "accent": YELLOW,
        "text": "",
        "visual": "Camera pans up over massive Gravity Dam; engineer on top; red gravity arrow slams down",
        "vo": [("punch", [
            ("इसका भारी वजन ही,", "ISKA BHAARI WAZAN HI,"),
            ("इसे ग्रेविटी डैम बनाता है।", "ISE GRAVITY DAM BANATA HAI."),
        ])],
    },
    {
        "key": "heat",
        "accent": RED,
        "text": "",
        "visual": "Engineer points at thermometer while dam core glows warm red from curing heat",
        "vo": [("punch", [
            ("और कंक्रीट जमते समय,", "AUR CONCRETE JAMTE SAMAY,"),
            ("अंदर भारी गर्मी बनती है।", "ANDAR BHAARI GARMI BANTI HAI."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "PATLI": RED, "DEEWAR": YELLOW, "DABAAV": RED, "TOOT": RED,
    "BAHAAV": WATER, "BAHA": WATER,
    "CHAUDA": ORANGE, "TRIKON": YELLOW, "BAANDH": YELLOW,
    "WAZAN": YELLOW, "GRAVITY": RED, "DAM": YELLOW,
    "CONCRETE": CONCRETE, "GARMI": RED,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ FULL-SCREEN CROSS-SECTION WORLD
def _pine_tree(ctx, x, y, s=1.0, col=GRASS_DARK):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -6, -24, 12, 28, 3)
    rgba(ctx, hexc("#5C4033"))
    ctx.fill()
    for dy, w, h in ((-18, 34, 42), (-42, 28, 38), (-64, 22, 32)):
        ctx.move_to(0, dy - h)
        ctx.line_to(w, dy)
        ctx.line_to(-w, dy)
        ctx.close_path()
        rgba(ctx, col)
        ctx.fill_preserve()
        rgba(ctx, INK, 0.45)
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.restore()


def draw_world(ctx, t, ground_y=1240, cam_y=0.0, zoom=1.0):
    """Bright full-screen 2D cross-section: sky, hills, pine forest, soil, bedrock cracks."""
    ctx.save()
    ctx.translate(W / 2, H / 2)
    ctx.scale(zoom, zoom)
    ctx.translate(-W / 2, -H / 2 + cam_y)

    # Sky
    g_sky = cairo.LinearGradient(0, -400, 0, ground_y)
    g_sky.add_color_stop_rgb(0.0, *SKY_TOP)
    g_sky.add_color_stop_rgb(1.0, *SKY_BOT)
    ctx.set_source(g_sky)
    ctx.rectangle(-200, -600, W + 400, ground_y + 600)
    ctx.fill()

    # Clouds
    for cx, cy, cr in ((210, 260, 56), (780, 190, 68), (520, 340, 48)):
        dx = ((cx + t * 14) % (W + 260)) - 130
        for ox, oy, r in ((0, 0, cr), (-cr * 0.65, 10, cr * 0.72), (cr * 0.65, 8, cr * 0.75)):
            circle(ctx, dx + ox, cy + oy, r, WHITE, 0.85)

    # Layered green hills
    ctx.move_to(-200, ground_y)
    ctx.curve_to(150, ground_y - 440, 550, ground_y - 360, 1280, ground_y - 480)
    ctx.line_to(1280, ground_y)
    ctx.close_path()
    rgba(ctx, GRASS_DARK)
    ctx.fill()

    ctx.move_to(-200, ground_y)
    ctx.curve_to(240, ground_y - 310, 740, ground_y - 250, 1280, ground_y - 320)
    ctx.line_to(1280, ground_y)
    ctx.close_path()
    rgba(ctx, GRASS_LIGHT)
    ctx.fill()

    # Pine forest
    for tx, ty, ts in ((90, ground_y - 230, 0.9), (210, ground_y - 260, 1.05), (360, ground_y - 210, 0.85),
                       (680, ground_y - 220, 0.95), (840, ground_y - 265, 1.1), (980, ground_y - 215, 0.9)):
        _pine_tree(ctx, tx, ty, ts, GRASS_DARK)

    # Soil & Bedrock cross-section
    ctx.rectangle(-200, ground_y, W + 400, 160)
    rgba(ctx, SOIL)
    ctx.fill()
    # Pebbles on ground line
    line(ctx, [(-200, ground_y), (W + 200, ground_y)], INK, 5)
    for px in range(40, W, 65):
        circle(ctx, px, ground_y + 12, 7, hexc("#B5A48B"))

    # Dark bedrock with jagged cracks
    ctx.rectangle(-200, ground_y + 140, W + 400, 900)
    rgba(ctx, ROCK)
    ctx.fill()
    line(ctx, [(-200, ground_y + 140), (W + 200, ground_y + 140)], INK, 4)
    for crack in (
        [(80, ground_y + 180), (260, ground_y + 240), (420, ground_y + 210), (540, ground_y + 340)],
        [(540, ground_y + 340), (760, ground_y + 280), (960, ground_y + 350)],
        [(310, ground_y + 235), (220, ground_y + 420), (350, ground_y + 520)],
        [(760, ground_y + 280), (820, ground_y + 460)],
    ):
        line(ctx, crack, hexc("#2B2927"), 7)
    ctx.restore()


# ============================================================ ARTICULATED ENGINEER RIG
def engineer_rig(ctx, x, y, s=1.0, t=0.0, pose="hip", face="happy", rot=0.0, flip=False):
    """Articulated 2D cartoon engineer: yellow hard hat, orange hi-vis jacket, expressive faces & poses."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(-s if flip else s, s)
    breathe = 1.0 + 0.015 * math.sin(t * 3.2)
    ctx.scale(1.0, breathe)

    skin = hexc("#E0A87E")
    pants = hexc("#2F486E")
    boots = hexc("#5C3A21")

    def inked(col, lw=4):
        rgba(ctx, col)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(lw)
        ctx.stroke()

    # Legs + Boots
    if pose == "brace":
        limb_pts = [((-16, -68), (-36, -34), (-32, -6)), ((16, -68), (8, -34), (16, -6))]
    else:
        limb_pts = [((-16, -68), (-18, -34), (-18, -6)), ((16, -68), (18, -34), (18, -6))]
    for p0, p1, p2 in limb_pts:
        line(ctx, [p0, p1, p2], INK, 22)
        line(ctx, [p0, p1, p2], pants, 15)
        rrect(ctx, p2[0] - 14, p2[1] - 4, 28, 14, 6)
        inked(boots, 3)

    # Torso (Orange High-Vis Jacket)
    lean = -0.18 if pose == "brace" else 0.0
    ctx.save()
    ctx.translate(0, -68)
    ctx.rotate(lean)
    rrect(ctx, -32, -74, 64, 76, 14)
    inked(ORANGE, 4)
    # Reflective hi-vis stripes
    ctx.rectangle(-30, -32, 60, 10)
    rgba(ctx, hexc("#E8F1F5"))
    ctx.fill()
    for sx in (-16, 8):
        ctx.rectangle(sx, -72, 8, 72)
        rgba(ctx, hexc("#E8F1F5"))
        ctx.fill()

    # Arms by pose
    if pose == "brace":
        arms = [((-28, -58), (-58, -56), (-74, -62)), ((28, -58), (-42, -44), (-70, -48))]
    elif pose == "hose":
        vib = math.sin(t * 22) * 3
        arms = [((-28, -58), (-10, -30 + vib), (24, -26 + vib)), ((28, -58), (44, -34 + vib), (30, -24 + vib))]
    elif pose == "point":
        arms = [((-28, -58), (-42, -32), (-24, -10)), ((28, -58), (58, -82), (82, -104))]
    elif pose == "tumble":
        arms = [((-28, -58), (-56, -88), (-72, -108)), ((28, -58), (56, -88), (72, -108))]
    else:  # "hip"
        arms = [((-28, -58), (-48, -32), (-30, -10)), ((28, -58), (48, -32), (30, -10))]

    for a0, a1, a2 in arms:
        line(ctx, [a0, a1, a2], INK, 18)
        line(ctx, [a0, a1, a2], ORANGE, 12)
        circle(ctx, a2[0], a2[1], 9, skin)
        ctx.arc(a2[0], a2[1], 9, 0, math.tau)
        rgba(ctx, INK)
        ctx.set_line_width(3)
        ctx.stroke()

    # Head
    circle(ctx, 0, -106, 32, skin)
    ctx.arc(0, -106, 32, 0, math.tau)
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()

    # Eyes
    eye_r = 9 if face in ("panic", "shock") else 7
    for ex in (-11, 11):
        circle(ctx, ex, -110, eye_r, WHITE)
        ctx.arc(ex, -110, eye_r, 0, math.tau)
        rgba(ctx, INK)
        ctx.set_line_width(2.5)
        ctx.stroke()
        circle(ctx, ex + (-2 if pose == "brace" else 0), -110, 3.2, INK)

    # Mouth by face
    if face == "panic":
        rrect(ctx, -14, -96, 28, 12, 4)
        inked(WHITE, 3)
        line(ctx, [(-12, -90), (12, -90)], INK, 2)
    elif face == "shock":
        circle(ctx, 0, -90, 8, hexc("#7F1D1D"))
    else:
        ctx.arc(0, -96, 12, 0.2, math.pi - 0.2)
        rgba(ctx, INK)
        ctx.set_line_width(3)
        ctx.stroke()

    # Yellow Hard Hat
    ctx.arc(0, -120, 34, math.pi, 0)
    ctx.close_path()
    inked(YELLOW, 4)
    rrect(ctx, -40, -124, 80, 10, 5)
    inked(YELLOW, 3.5)

    ctx.restore()
    ctx.restore()


def mixer_truck(ctx, x, y, s=1.0, t=0.0):
    """Cartoon concrete mixer truck with spinning striped drum."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Cab
    rrect(ctx, -95, -58, 52, 46, 8)
    rgba(ctx, ORANGE)
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    rrect(ctx, -90, -52, 24, 20, 4)
    rgba(ctx, SKY_BOT)
    ctx.fill()
    # Chassis
    rrect(ctx, -98, -16, 185, 16, 5)
    rgba(ctx, hexc("#374151"))
    ctx.fill()
    # Mixer drum
    ctx.save()
    ctx.translate(15, -46)
    ctx.rotate(-0.18)
    rrect(ctx, -56, -34, 112, 62, 26)
    rgba(ctx, WHITE)
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    # Rotating stripe
    off = ((t * 45) % 44) - 22
    ctx.rectangle(off - 10, -32, 18, 58)
    rgba(ctx, RED)
    ctx.fill()
    ctx.restore()
    # Wheels
    for wx in (-70, 22, 62):
        circle(ctx, wx, 0, 18, hexc("#1F2937"))
        circle(ctx, wx, 0, 8, STEEL)
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"t": self.cue("TOOT", d * 0.6)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        gy = 1240
        draw_world(ctx, t, gy, cam_y=120, zoom=1.18)
        # River water on left
        ctx.rectangle(0, 620, 360, gy - 620)
        rgba(ctx, WATER, 0.88)
        ctx.fill()
        # Thin Brick Wall
        rrect(ctx, 355, 580, 68, gy - 580, 4)
        rgba(ctx, hexc("#B87356"))
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(4)
        ctx.stroke()
        for wy in range(620, gy, 42):
            line(ctx, [(355, wy), (423, wy)], INK, 2.5)

        bracing = t >= b["t"] * 0.45
        if bracing:
            # Cracks & spraying leaks
            line(ctx, [(390, 740), (370, 820), (405, 890), (380, 980)], INK, 5)
            for ly in (770, 880):
                ctx.move_to(423, ly)
                ctx.curve_to(520, ly + 15, 580, ly + 120, 620, gy)
                rgba(ctx, WATER, 0.9)
                ctx.set_line_width(8)
                ctx.stroke()
            engineer_rig(ctx, 510, gy, 1.45, t, pose="brace", face="panic")
        else:
            engineer_rig(ctx, 590, gy, 1.45, t, pose="hip", face="happy")


class Collapse(Cued):
    def beats(self, d):
        return {"b": self.cue("BAHA", d * 0.55)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["b"], "whoosh")]

    def draw(self, ctx, t, d):
        gy = 1240
        draw_world(ctx, t, gy, cam_y=100, zoom=1.12)
        u = clamp(t / max(0.5, d))
        # Bursting water wave + foam bubbles
        wave_x = lerp(340, 960, u)
        ctx.rectangle(0, 860, wave_x, gy - 860)
        rgba(ctx, WATER, 0.85)
        ctx.fill()
        for i in range(9):
            fx = wave_x - i * 48
            fy = gy - 40 - abs(math.sin(i * 0.9 + t * 8)) * 220
            circle(ctx, fx, fy, 46 + (i % 3) * 14, WHITE, 0.92)
            ctx.arc(fx, fy, 46 + (i % 3) * 14, 0, math.tau)
            rgba(ctx, INK, 0.55)
            ctx.set_line_width(3)
            ctx.stroke()
        engineer_rig(ctx, lerp(480, 760, u), gy - 260 * math.sin(u * math.pi), 1.35, t,
                     pose="tumble", face="shock", rot=t * 7.5)


class Build(Cued):
    def beats(self, d):
        return {"t": self.cue("TRIKON", d * 0.6)}

    def events(self, d):
        return [(0.05, "pop"), (self.beats(d)["t"], "shimmer")]

    def draw(self, ctx, t, d):
        gy = 1240
        draw_world(ctx, t, gy, cam_y=80, zoom=1.08)
        u = clamp(t / max(0.5, d))
        # River on left
        ctx.rectangle(0, 780, 290, gy - 780)
        rgba(ctx, WATER, 0.88)
        ctx.fill()

        # Triangular dam growing inside wooden formwork
        fill_h = lerp(90, 480, u)
        top_y = gy - fill_h
        ctx.move_to(290, gy)
        ctx.line_to(290, top_y)
        ctx.line_to(290 + fill_h * 0.65, top_y)
        ctx.line_to(620, gy)
        ctx.close_path()
        rgba(ctx, CONCRETE)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(4)
        ctx.stroke()

        # Wooden formwork beams
        line(ctx, [(285, gy), (285, 680)], hexc("#8D5B2C"), 10)
        line(ctx, [(635, gy), (390, 680)], hexc("#8D5B2C"), 10)

        # Concrete mixer truck + black hose
        mixer_truck(ctx, 880, gy - 16, 1.15, t)
        ctx.move_to(790, gy - 40)
        ctx.curve_to(680, gy - 80, 460, top_y - 120, 340, top_y)
        rgba(ctx, INK)
        ctx.set_line_width(14)
        ctx.stroke()
        engineer_rig(ctx, 240, top_y + 20, 1.18, t, pose="hose", face="happy")


class Gravity(Cued):
    def beats(self, d):
        return {"g": self.cue("GRAVITY", d * 0.55)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["g"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        gy = 1240
        cam_u = ease_in_out(clamp(t / 1.4))
        draw_world(ctx, t, gy, cam_y=lerp(120, 20, cam_u), zoom=lerp(1.15, 0.96, cam_u))

        ctx.rectangle(0, 740, 290, gy - 740)
        rgba(ctx, WATER, 0.90)
        ctx.fill()

        # Full massive Gravity Dam
        ctx.move_to(290, gy)
        ctx.line_to(290, 670)
        ctx.line_to(350, 670)
        ctx.line_to(660, gy)
        ctx.close_path()
        rgba(ctx, CONCRETE)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(5)
        ctx.stroke()

        engineer_rig(ctx, 320, 670, 1.18, t, pose="hip", face="happy")

        # Red Gravity Force Arrow + GRAVITY DAM Callout
        if t >= b["g"] * 0.5:
            au = ease_out_back(clamp((t - b["g"] * 0.5) / 0.45))
            ay = lerp(700, 860, au)
            line(ctx, [(475, ay - 130), (475, ay)], RED, 16)
            ctx.move_to(445, ay - 20)
            ctx.line_to(505, ay - 20)
            ctx.line_to(475, ay + 25)
            ctx.close_path()
            rgba(ctx, RED)
            ctx.fill()

            rrect(ctx, 510, 520, 320, 76, 16)
            rgba(ctx, WHITE)
            ctx.fill_preserve()
            rgba(ctx, INK)
            ctx.set_line_width(4)
            ctx.stroke()
            text(ctx, "GRAVITY DAM", 670, 570, 38, INK, font=CAPTION_FONT, bold=False)
            ctx.move_to(640, 596)
            ctx.curve_to(620, 720, 540, 820, 480, 900)
            rgba(ctx, INK)
            ctx.set_line_width(4)
            ctx.stroke()


class Heat(Cued):
    def beats(self, d):
        return {"g": self.cue("GARMI", d * 0.55)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["g"], "pop")]

    def draw(self, ctx, t, d):
        gy = 1240
        draw_world(ctx, t, gy, cam_y=20, zoom=0.96)
        ctx.rectangle(0, 740, 290, gy - 740)
        rgba(ctx, WATER, 0.90)
        ctx.fill()

        # Dam with glowing thermal curing core
        ctx.move_to(290, gy)
        ctx.line_to(290, 670)
        ctx.line_to(350, 670)
        ctx.line_to(660, gy)
        ctx.close_path()
        rgba(ctx, CONCRETE)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(5)
        ctx.stroke()

        pulse = 0.65 + 0.35 * math.sin(t * 5)
        glow(ctx, 435, 1020, 190, RED, 0.65 * pulse)
        glow(ctx, 435, 1020, 110, ORANGE, 0.75 * pulse)

        engineer_rig(ctx, 320, 670, 1.18, t, pose="point", face="happy")

        # Animated Thermometer
        rrect(ctx, 780, 470, 44, 180, 22)
        rgba(ctx, WHITE)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(5)
        ctx.stroke()
        circle(ctx, 802, 655, 34, WHITE)
        ctx.arc(802, 655, 34, 0, math.tau)
        rgba(ctx, INK)
        ctx.set_line_width(5)
        ctx.stroke()
        merc_h = lerp(30, 145, clamp(t / max(0.5, d * 0.7)))
        ctx.rectangle(792, 645 - merc_h, 20, merc_h)
        rgba(ctx, RED)
        ctx.fill()
        circle(ctx, 802, 655, 22, RED)


SCENES = [Hook, Collapse, Build, Gravity, Heat]
SCENE_CLASSES = {"hook": Hook, "collapse": Collapse, "build": Build, "gravity": Gravity, "heat": Heat}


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
        "Gravity Dam Itne Bade Paani Ko Kaise Rokta Hai? 2D Physics Simulation #shorts",
        "Patli Deewar Toot Gayi Par Gravity Dam Kyun Nahi Toot-ta? #shorts",
    ],
    "title": "Gravity Dam Itne Bade Paani Ko Kaise Rokta Hai? 2D Physics Simulation #shorts",
    "thumb_text": "HOW GRAVITY DAM WORKS",
    "queries": ["how gravity dam works hindi", "dam physics simulation", "engineering shorts"],
    "description": (
        "Ek patli deewar nadi ke pressure se toot jaati hai — par neeche se chauda triangular Gravity Dam "
        "apne bhaari wazan se poore samundar jaise paani ko rok leta hai!\n\n"
        "#Shorts #GravityDam #Engineering #Physics #RealityShift"
    ),
    "tags": ["gravity dam", "how dam works", "engineering simulation", "physics hindi", "reality shift"],
    "hashtags": ["#Shorts", "#GravityDam", "#Engineering"],
    "pinned_comment": "Kya aapko pata tha ki concrete jamte waqt dam ke andar saalon tak garmi rehti hai? 👇",
}


def thumbnail(ctx):
    draw_world(ctx, 0.5, 1240, cam_y=40, zoom=1.0)
    ctx.rectangle(0, 740, 290, 500)
    rgba(ctx, WATER, 0.90)
    ctx.fill()
    ctx.move_to(290, 1240)
    ctx.line_to(290, 670)
    ctx.line_to(350, 670)
    ctx.line_to(660, 1240)
    ctx.close_path()
    rgba(ctx, CONCRETE)
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(5)
    ctx.stroke()
    engineer_rig(ctx, 320, 670, 1.25, 0.5, pose="point", face="happy")
    text(ctx, "GRAVITY DAM", 540, 220, 114, YELLOW, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "KAISE TIKTA HAI?", 540, 360, 102, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.gravity_dam_demo")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
