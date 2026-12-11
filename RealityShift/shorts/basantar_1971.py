"""Reality Shift Short - "Battle of Basantar 1971: 2/Lt Arun Khetarpal PVC" (~21.5s, 5 scenes, colorful + character-rich).

Usage:
  python make.py basantar_1971 --kiki-export
  python make.py basantar_1971 --check
  python make.py basantar_1971 --preview
  python make.py basantar_1971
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
from shorts.t90_vs_vt4 import draw_shell, draw_smoke_puff, draw_tank

TOPIC = "BATTLE OF BASANTAR 1971 ARUN KHETARPAL PVC"
OUTPUTS = {"edge": "basantar_1971_short.mp4", "files": "basantar_1971_short.mp4"}
LEGO = {"header": "radar", "caption": "typewriter", "transition": "scan", "palette": "khaki", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 116
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["khaki"]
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
    "Battle of Basantar (16 December 1971, Shakargarh sector): 17 Poona Horse Centurion tanks crossed the Basantar minefield.",
    "2nd Lieutenant Arun Khetarpal (aged 21) was awarded the Param Vir Chakra posthumously after destroying 4 Pakistani Patton tanks from a burning Centurion.",
]

SPEC = [
    {
        "key": "hook",
        "accent": SAFFRON,
        "text": "21-YR HERO: ARUN KHETARPAL",
        "visual": "Fiery sunset battlefield: Arun Khetarpal in burning Centurion + jawans vs Patton tanks",
        "vo": [("hook", [
            ("इक्कीस साल के अरुण खेत्रपाल ने,", "IKKEES SAAL KE ARUN KHETARPAL NE,"),
            ("जलते टैंक से दुश्मन को रोक दिया।", "JALTE TANK SE DUSHMAN KO ROK DIYA."),
        ])],
    },
    {
        "key": "trap",
        "accent": RED,
        "text": "16 DEC 1971: BASANTAR",
        "visual": "Dawn Basantar river bank: Pakistani officer ordering 3 Patton tanks across minefield",
        "vo": [("build", [
            ("बसंतर के मैदान में,", "BASANTAR KE MAIDAAN MEIN,"),
            ("पाकिस्तानी पैटन टैंकों ने हमला किया।", "PAKISTANI PATTON TANKON NE HAMLA KIYA."),
        ])],
    },
    {
        "key": "fire",
        "accent": RED,
        "text": "TANK ON FIRE - BAIL OUT?",
        "visual": "Orange-red smoke: Arun Khetarpal on radio refusing to bail, gunner loading shell",
        "vo": [("tell", [
            ("अरुण के टैंक में आग लगी,", "ARUN KE TANK MEIN AAG LAGI,"),
            ("तो बाहर निकलने का आदेश मिला।", "TO BAHAR NIKALNE KA AADESH MILA."),
        ])],
    },
    {
        "key": "stand",
        "accent": GOLD,
        "text": "4 PATTON TANKS DESTROYED",
        "visual": "Golden shockwave: Centurion destroys Patton tanks while enemy soldiers flee",
        "vo": [("punch", [
            ("पर वे टैंक से नहीं उतरे,", "PAR WE TANK SE NAHI UTRE,"),
            ("और चार पैटन टैंक तबाह किए।", "AUR CHAAR PATTON TANK TABAAH KIYE."),
        ])],
    },
    {
        "key": "salute",
        "accent": GREEN,
        "text": "PARAM VIR CHAKRA",
        "visual": "Tricolor dawn: Arun Khetarpal and Indian jawans saluting beside PVC medal",
        "vo": [("punch", [
            ("मरणोपरांत उन्हें परमवीर चक्र मिला,", "MARNOPARANT UNHEIN PARAM VIR CHAKRA MILA,"),
            ("कमेंट में जय हिंद लिखें।", "COMMENT MEIN JAI HIND LIKHEIN."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "ARUN": SAFFRON, "KHETARPAL": SAFFRON, "JALTE": RED, "ROK": GREEN,
    "BASANTAR": GOLD, "PATTON": RED, "HAMLA": RED,
    "AAG": RED, "AADESH": RED,
    "CHAAR": GOLD, "TABAAH": SAFFRON,
    "PARAM": GOLD, "CHAKRA": GOLD, "JAI": SAFFRON, "HIND": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ COLORFUL BATTLEFIELD & CHARACTERS
def battle_bg(ctx, t, theme="sunset", river=False):
    """Vibrant battlefield sky + distant hills + ground + Basantar river."""
    palettes = {
        "sunset": ((0.0, "#1E1B3A"), (0.35, "#7F2F3E"), (0.65, "#E07A38"), (1.0, "#241914")),
        "dawn": ((0.0, "#162A45"), (0.40, "#35658A"), (0.68, "#D49B54"), (1.0, "#1F2418")),
        "fire": ((0.0, "#1C0D12"), (0.42, "#7C1E1E"), (0.72, "#E85D2A"), (1.0, "#1E1210")),
        "tricolor": ((0.0, "#12243B"), (0.38, "#295C82"), (0.70, "#E59846"), (1.0, "#18291B")),
    }
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in palettes[theme]:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    glow(ctx, 540, 420, 220, GOLD, 0.25)
    circle(ctx, 540, 420, 62, GOLD, 0.72)

    # Distant olive hills
    for hx, hy, rx, ry, col in ((220, 860, 400, 120, "#2D3822"), (840, 870, 420, 130, "#25301C")):
        ctx.save()
        ctx.translate(hx, hy)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, math.pi, 0)
        ctx.restore()
        rgba(ctx, hexc(col), 0.90)
        ctx.fill()

    # Battlefield ground
    g_ground = cairo.LinearGradient(0, 840, 0, 1140)
    g_ground.add_color_stop_rgb(0, *hexc("#4A402A"))
    g_ground.add_color_stop_rgb(1, *hexc("#262216"))
    ctx.set_source(g_ground)
    ctx.rectangle(0, 840, W, 300)
    ctx.fill()

    if river:
        # Blue Basantar river strip
        g_riv = cairo.LinearGradient(0, 885, 0, 955)
        g_riv.add_color_stop_rgb(0, *hexc("#2B6CB0"))
        g_riv.add_color_stop_rgb(1, *hexc("#1A365D"))
        ctx.set_source(g_riv)
        ctx.rectangle(0, 885, W, 62)
        ctx.fill()

    # Dark caption band footer
    g2 = cairo.LinearGradient(0, 1080, 0, 1260)
    g2.add_color_stop_rgba(0, 0.03, 0.04, 0.02, 0.0)
    g2.add_color_stop_rgba(0.5, 0.03, 0.04, 0.02, 0.90)
    g2.add_color_stop_rgba(1, 0.03, 0.04, 0.02, 0.98)
    ctx.set_source(g2)
    ctx.rectangle(0, 1080, W, H - 1080)
    ctx.fill()


def army_soldier(ctx, x, y, s=1.0, side="india", pose="salute", t=0.0):
    """Expressive army officer / jawan character in uniform with helmet or beret."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    uni = hexc("#4A5D23") if side == "india" else hexc("#5B6258")
    trim = SAFFRON if side == "india" else RED
    skin = hexc("#C68B59")

    # Legs
    if pose == "run":
        sw = math.sin(t * 14) * 20
        line(ctx, [(-14, -40), (-16 + sw, 0)], uni, 18)
        line(ctx, [(14, -40), (16 - sw, 0)], uni, 18)
    else:
        line(ctx, [(-16, -40), (-16, 0)], uni, 18)
        line(ctx, [(16, -40), (16, 0)], uni, 18)

    # Torso
    rrect(ctx, -32, -118, 64, 82, 12)
    rgba(ctx, uni)
    ctx.fill_preserve()
    rgba(ctx, (0.06, 0.08, 0.04))
    ctx.set_line_width(3)
    ctx.stroke()
    # Belt + badge
    rrect(ctx, -32, -55, 64, 10, 3)
    rgba(ctx, hexc("#2B2118"))
    ctx.fill()
    circle(ctx, 16, -95, 7, trim)

    # Arms
    if pose == "salute":
        line(ctx, [(-30, -104), (-44, -64), (-34, -36)], uni, 15)
        line(ctx, [(30, -104), (56, -124), (26, -152)], uni, 15)
        circle(ctx, 26, -152, 8, skin)
    elif pose == "point":
        line(ctx, [(-30, -104), (-44, -66), (-36, -38)], uni, 15)
        line(ctx, [(30, -104), (66, -106), (92, -110)], uni, 15)
        circle(ctx, 92, -110, 8, skin)
    elif pose == "radio":
        line(ctx, [(-30, -104), (-48, -96), (-22, -128)], uni, 15)
        rrect(ctx, -30, -138, 12, 22, 3)
        rgba(ctx, hexc("#111827"))
        ctx.fill()
        line(ctx, [(30, -104), (48, -68), (38, -40)], uni, 15)
    elif pose == "shell":
        line(ctx, [(-30, -104), (-44, -84), (-16, -86)], uni, 15)
        line(ctx, [(30, -104), (44, -84), (16, -86)], uni, 15)
        rrect(ctx, -28, -96, 56, 16, 6)
        rgba(ctx, GOLD)
        ctx.fill()
    else:
        line(ctx, [(-30, -104), (-46, -134)], uni, 15)
        line(ctx, [(30, -104), (46, -134)], uni, 15)

    # Head + Beret/Helmet
    circle(ctx, 0, -144, 24, skin)
    # Eyes
    circle(ctx, -8, -148, 3, (0.1, 0.1, 0.1))
    circle(ctx, 8, -148, 3, (0.1, 0.1, 0.1))
    if side == "india":
        # Olive/Saffron tanker beret
        rrect(ctx, -26, -172, 52, 18, 9)
        rgba(ctx, hexc("#1F2937"))
        ctx.fill()
        circle(ctx, -10, -163, 5, GOLD)
    else:
        rrect(ctx, -26, -172, 52, 20, 10)
        rgba(ctx, hexc("#374151"))
        ctx.fill()
    ctx.restore()


def draw_flag_india(ctx, cx, cy, fw=280, fh=174):
    fx, fy = cx - fw / 2, cy - fh / 2
    sh = fh / 3.0
    for idx, col in enumerate((SAFFRON, (1, 1, 1), hexc("#138808"))):
        ctx.rectangle(fx, fy + idx * sh, fw, sh)
        rgba(ctx, col)
        ctx.fill()
    r = sh * 0.42
    navy = hexc("#000080")
    ctx.arc(cx, cy, r, 0, math.tau)
    rgba(ctx, navy)
    ctx.set_line_width(max(2.5, r * 0.14))
    ctx.stroke()
    circle(ctx, cx, cy, max(2.0, r * 0.18), navy)
    for i in range(24):
        ang = i * math.tau / 24
        line(ctx, [(cx, cy), (cx + math.cos(ang) * r, cy + math.sin(ang) * r)], navy, max(1.2, r * 0.07))


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"r": self.cue("ROK", d * 0.6)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["r"], "thud")]

    def draw(self, ctx, t, d):
        battle_bg(ctx, t, "sunset")
        draw_tank(ctx, 290, 880, 1.05, t, hexc("#5B6E4A"), SAFFRON, flip=False, is_india=True, recoil=0.3)
        draw_smoke_puff(ctx, 240, 770, clamp((t * 0.8) % 1.0), seed=1)
        # Arun Khetarpal pointing forward + Indian jawan beside tank
        army_soldier(ctx, 285, 815, 0.72, "india", "point", t)
        army_soldier(ctx, 115, 960, 0.95, "india", "salute", t)

        draw_tank(ctx, 790, 880, 1.0, t, hexc("#555D50"), RED, flip=True, is_india=False)
        draw_tank(ctx, 900, 830, 0.72, t, hexc("#4A5246"), RED, flip=True, is_india=False)
        draw_flag_india(ctx, 180, 510, 150, 93)
        tag(ctx, "17 POONA HORSE • 1971", 540, 390, GOLD, 1.0, size=40)


class Trap(Cued):
    def beats(self, d):
        return {"h": self.cue("HAMLA", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["h"], "thud")]

    def draw(self, ctx, t, d):
        battle_bg(ctx, t, "dawn", river=True)
        shift = clamp(t / max(0.5, d)) * 65
        draw_tank(ctx, 780 - shift, 875, 1.0, t, hexc("#555D50"), RED, flip=True, is_india=False)
        draw_tank(ctx, 560 - shift * 0.6, 860, 0.76, t, hexc("#4A5246"), RED, flip=True, is_india=False)
        draw_tank(ctx, 940 - shift * 0.4, 850, 0.65, t, hexc("#4A5246"), RED, flip=True, is_india=False)
        army_soldier(ctx, 930, 1000, 0.92, "china", "point", t)
        tag(ctx, "BASANTAR RIVER BRIDGEHEAD", 540, 410, RED, 1.0, size=38)


class Fire(Cued):
    def beats(self, d):
        return {"a": self.cue("AAG", d * 0.45)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["a"], "boom")]

    def draw(self, ctx, t, d):
        battle_bg(ctx, t, "fire")
        draw_tank(ctx, 480, 875, 1.20, t, hexc("#5B6E4A"), SAFFRON, flip=False, is_india=True)
        glow(ctx, 450, 770, 160, SAFFRON, 0.55 + 0.25 * math.sin(t * 10))
        draw_smoke_puff(ctx, 430, 700, clamp((t * 0.9) % 1.0), seed=2)
        # Arun on radio, Gunner holding shell, CO in corner
        army_soldier(ctx, 480, 795, 0.80, "india", "radio", t)
        army_soldier(ctx, 210, 990, 0.96, "india", "shell", t)
        army_soldier(ctx, 870, 990, 0.96, "india", "radio", t)
        tag(ctx, "RADIO: ABANDON TANK!", 540, 410, RED, 1.0, size=40)


class Stand(Cued):
    def beats(self, d):
        return {"t": self.cue("TABAAH", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.08, "arrow"), (b["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp(t / max(0.3, b["t"]))
        battle_bg(ctx, t, "sunset")
        draw_tank(ctx, 270, 875, 1.05, t, hexc("#5B6E4A"), SAFFRON, flip=False, is_india=True, recoil=1.0 - u)
        army_soldier(ctx, 270, 805, 0.72, "india", "point", t)
        draw_tank(ctx, 790, 875, 1.0, t, hexc("#555D50"), RED, flip=True, is_india=False)
        army_soldier(ctx, 920 - t * 25, 990, 0.88, "china", "run", t)
        army_soldier(ctx, 840 - t * 20, 1005, 0.84, "china", "run", t + 0.3)

        sx = lerp(420, 760, u)
        if t < b["t"]:
            draw_shell(ctx, sx, 800, 0.0, col=GOLD)
        else:
            bu = clamp((t - b["t"]) / 0.5)
            glow(ctx, 790, 810, 240 * bu, SAFFRON, 0.80 * (1.0 - bu * 0.35))
            draw_smoke_puff(ctx, 790, 730, bu, seed=4)
        tag(ctx, "4 PATTON TANKS KNOCKED OUT", 540, 410, GOLD, 1.0, size=38)


class Salute(Cued):
    def beats(self, d):
        return {"j": self.cue("JAI", d * 0.6)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["j"], "pop")]

    def draw(self, ctx, t, d):
        battle_bg(ctx, t, "tricolor")
        draw_flag_india(ctx, 540, 500, 320, 198)
        glow(ctx, 540, 810, 180, GOLD, 0.40)
        circle(ctx, 540, 810, 74, GOLD, 0.94)
        circle(ctx, 540, 810, 58, hexc("#8E24AA"), 0.88)
        text(ctx, "PVC", 540, 818, 52, GOLD, font=CAPTION_FONT, bold=False)
        army_soldier(ctx, 250, 990, 1.05, "india", "salute", t)
        army_soldier(ctx, 830, 990, 1.05, "india", "salute", t)
        tag(ctx, "2/LT ARUN KHETARPAL • PVC", 540, 1045, SAFFRON, 1.0, size=38)


SCENES = [Hook, Trap, Fire, Stand, Salute]
SCENE_CLASSES = {"hook": Hook, "trap": Trap, "fire": Fire, "stand": Stand, "salute": Salute}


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
        "1971 Battle of Basantar: 21 Saal Ke Arun Khetarpal Ne Jalte Tank Se 4 Patton Udaye! #shorts",
        "Tank Mein Aag Lagi Par Nahi Utre — Param Vir Chakra Arun Khetarpal #shorts",
        "Battle of Basantar 1971: Kaise Roka Ek Centurion Tank Ne Poora Hamla? #shorts",
    ],
    "title": "1971 Battle of Basantar: 21 Saal Ke Arun Khetarpal Ne Jalte Tank Se 4 Patton Udaye! #shorts",
    "thumb_text": "JALTE TANK SE 4 PATTON!",
    "queries": ["battle of basantar 1971", "arun khetarpal param vir chakra", "1971 war tank battle"],
    "description": (
        "16 December 1971 — Battle of Basantar mein 21 saal ke 2/Lt Arun Khetarpal (17 Poona Horse) ke Centurion "
        "tank mein aag lag gayi, par unhone bahar nikalne se mana kar diya aur 4 Pakistani Patton tanks tabaah kar diye!\n\n"
        "Aise mahan veer ke liye comment mein JAI HIND zaroor likhein!\n\n"
        "#Shorts #ArunKhetarpal #1971War #ParamVirChakra #RealityShift"
    ),
    "tags": [
        "battle of basantar", "arun khetarpal", "param vir chakra", "1971 india pakistan war",
        "17 poona horse", "indian army shorts", "reality shift",
    ],
    "hashtags": ["#Shorts", "#ArunKhetarpal", "#1971War"],
    "pinned_comment": "21 saal ki umar mein desh ke liye ladne wale Param Vir Chakra Arun Khetarpal ji ke liye JAI HIND likhein! 🇮🇳",
}


def thumbnail(ctx):
    battle_bg(ctx, 0.5, "sunset")
    draw_tank(ctx, 300, 960, 1.15, 0.5, hexc("#5B6E4A"), SAFFRON, flip=False, is_india=True)
    army_soldier(ctx, 300, 880, 0.85, "india", "point", 0.5)
    draw_tank(ctx, 790, 960, 1.05, 0.5, hexc("#555D50"), RED, flip=True, is_india=False)
    glow(ctx, 290, 860, 150, SAFFRON, 0.50)
    text(ctx, "BASANTAR 1971", 540, 240, 108, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "4 PATTON TABAAH!", 540, 400, 114, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "2/LT ARUN KHETARPAL PVC", 540, 560, GREEN, 1.0, size=40)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.basantar_1971")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
