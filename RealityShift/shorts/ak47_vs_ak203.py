"""Reality Shift Short - "Indian Army: AK-47 vs AK-203" (~22s, 5 scenes).

Usage:
  python make.py ak47_vs_ak203 --kiki-export
  python make.py ak47_vs_ak203 --check
  python make.py ak47_vs_ak203 --preview
  python make.py ak47_vs_ak203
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

TOPIC = "INDIAN ARMY AK-47 VS AK-203 RIFLE"
OUTPUTS = {"edge": "ak47_vs_ak203_short.mp4", "files": "ak47_vs_ak203_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "shutter", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 134
MUSIC_STYLE = "tension"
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
    "Indo-Russian Rifles Private Limited (IRRPL) at Korwa, Amethi (Uttar Pradesh): joint venture manufacturing "
    "AK-203 7.62x39mm assault rifles in India for the Indian Armed Forces.",
    "AK-203 features folding/adjustable buttstock, Picatinny rails for optics, lighter polymer ergonomics, and "
    "tighter accuracy over legacy AK-47 variants.",
]

SPEC = [
    {
        "key": "hook",
        "accent": GOLD,
        "text": "AK-47: WORLD FAVOURITE",
        "visual": "Classic wooden-stock AK-47 silhouette glowing under spotlight",
        "vo": [("hook", [
            ("दुनिया की सबसे मशहूर राइफल,", "DUNIYA KI SABSE MASHHOOR RIFLE,"),
            ("ए के सैंतालीस सबको पसंद आती है।", "AK-47 SABKO PASAND AATI HAI."),
        ])],
    },
    {
        "key": "switch",
        "accent": SONAR,
        "text": "ARMY PICKS AK-203",
        "visual": "Indian Army emblem switches rifle selection from AK-47 to sleek tactical AK-203",
        "vo": [("build", [
            ("पर भारतीय सेना ने इसे छोड़कर,", "PAR BHARATIYA SENA NE ISE CHHODKAR,"),
            ("नई ए के दो सौ तीन चुनी।", "NAYI AK-203 CHUNI."),
        ])],
    },
    {
        "key": "issue",
        "accent": RED,
        "text": "HEAVY & HIGH RECOIL",
        "visual": "Legacy AK-47 recoil kick shaking target crosshair off-center",
        "vo": [("tell", [
            ("क्योंकि पुरानी वाली भारी थी,", "KYUNKI PURANI WALI BHARI THI,"),
            ("और निशाना थोड़ा हिल जाता था।", "AUR NISHANA THODA HIL JATA THA."),
        ])],
    },
    {
        "key": "upgrade",
        "accent": GREEN,
        "text": "LIGHTWEIGHT + MADE IN INDIA",
        "visual": "AK-203 with optics rail locking dead-center on target + Made in India badge",
        "vo": [("punch", [
            ("नई वाली हल्की भी है,", "NAYI WALI HALKI BHI HAI,"),
            ("और भारत में ही बनती है।", "AUR BHARAT MEIN HI BANTI HAI."),
        ])],
    },
    {
        "key": "debate",
        "accent": SAFFRON,
        "text": "AK-47 VS AK-203?",
        "visual": "Split-screen showdown: Classic AK-47 vs Modern AK-203",
        "vo": [("punch", [
            ("तो आप ही बताओ,", "TO AAP HI BATAO,"),
            ("पुरानी ए के सैंतालीस या नई दो सौ तीन।", "PURANI AK-47 YA NAYI AK-203?"),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "MASHHOOR": GOLD, "RIFLE": STEEL, "AK-47": RED, "PASAND": GOLD,
    "BHARATIYA": SAFFRON, "SENA": SAFFRON, "AK-203": SONAR, "CHUNI": GREEN,
    "BHARI": RED, "NISHANA": RED, "HIL": RED,
    "HALKI": GREEN, "BHARAT": SAFFRON, "BANTI": GREEN,
    "PURANI": RED, "NAYI": SONAR,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ DRAWINGS
def rifle_icon(ctx, x, y, s=1.0, modern=False, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    stock_col = hexc("#2B3542") if modern else hexc("#8B5A2B")
    body_col = hexc("#4A5666") if modern else STEEL
    # Stock
    ctx.move_to(-140, 20)
    ctx.line_to(-65, 2)
    ctx.line_to(-65, 20)
    ctx.line_to(-140, 44)
    ctx.close_path()
    rgba(ctx, stock_col)
    ctx.fill()
    # Receiver & barrel
    rrect(ctx, -65, -8, 125, 28, 4)
    rgba(ctx, body_col)
    ctx.fill()
    rrect(ctx, 60, -2, 105, 11, 2)
    rgba(ctx, body_col)
    ctx.fill()
    # Curved magazine
    ctx.move_to(-10, 20)
    ctx.line_to(14, 20)
    ctx.line_to(28, 72)
    ctx.line_to(2, 74)
    ctx.close_path()
    rgba(ctx, hexc("#1F262E") if modern else hexc("#5A3E24"))
    ctx.fill()
    # Optics rail on AK-203
    if modern:
        rrect(ctx, -45, -24, 70, 14, 3)
        rgba(ctx, SONAR)
        ctx.fill()
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"p": self.cue("AK-47", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["p"], "pop")]

    def draw(self, ctx, t, d):
        bg(ctx)
        glow(ctx, 540, 740, 240, GOLD, 0.2 + 0.08 * math.sin(t * 5))
        rifle_icon(ctx, 540, 740, s=1.8, modern=False, ang=-0.06)
        text(ctx, "AK-47", 540, 520, 110, GOLD, font=CAPTION_FONT, bold=False,
             stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "WORLD FAVOURITE", 540, 960, STEEL, 1.0, size=40)


class Switch(Cued):
    def beats(self, d):
        return {"c": self.cue("AK-203", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        u = ease_out_back(clamp(t / 0.6))
        rifle_icon(ctx, 540, 740, s=1.85 * u, modern=True, ang=-0.05)
        text(ctx, "AK-203", 540, 520, 118, SONAR, font=CAPTION_FONT, bold=False,
             stroke=(0, 0, 0), stroke_w=16)
        tag(ctx, "ARMY NEW CHOICE", 540, 960, GREEN, u, size=40)


class Issue(Cued):
    def beats(self, d):
        return {"h": self.cue("HIL", d * 0.65)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["h"], "thud")]

    def draw(self, ctx, t, d):
        bg(ctx)
        shake_x = math.sin(t * 28) * 18
        shake_y = math.cos(t * 22) * 14
        # Crosshair off-center
        cx, cy = 540 + shake_x, 740 + shake_y
        ctx.arc(cx, cy, 130, 0, math.tau)
        rgba(ctx, RED, 0.85)
        ctx.set_line_width(7)
        ctx.stroke()
        line(ctx, [(cx - 170, cy), (cx + 170, cy)], RED, 4)
        line(ctx, [(cx, cy - 170), (cx, cy + 170)], RED, 4)
        tag(ctx, "HEAVY + HIGH RECOIL", 540, 980, RED, 1.0, size=40)


class Upgrade(Cued):
    def beats(self, d):
        return {"m": self.cue("BHARAT", d * 0.6)}

    def events(self, d):
        return [(0.06, "pop"), (self.beats(d)["m"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        flag(ctx, 430, 380, 220, 140, "india", t * 2)
        rifle_icon(ctx, 540, 740, s=1.75, modern=True, ang=0.0)
        tag(ctx, "LIGHTWEIGHT + MADE IN INDIA", 540, 980, GREEN, 1.0, size=38)


class Debate(Cued):
    def beats(self, d):
        return {"v": self.cue("AK-203", d * 0.55)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["v"], "pop")]

    def draw(self, ctx, t, d):
        bg(ctx)
        line(ctx, [(540, 520), (540, 1020)], UI, 4)

        rifle_icon(ctx, 270, 780, s=1.0, modern=False, ang=-0.12)
        text(ctx, "AK-47", 270, 610, 68, RED, font=CAPTION_FONT, bold=False)

        rifle_icon(ctx, 810, 780, s=1.0, modern=True, ang=-0.12)
        text(ctx, "AK-203", 810, 610, 68, SONAR, font=CAPTION_FONT, bold=False)

        text(ctx, "VS", 540, 780, 72, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
        tag(ctx, "COMMENT: AK-47 OR AK-203?", 540, 1070, GOLD, 1.0, size=36)


SCENES = [Hook, Switch, Issue, Upgrade, Debate]
SCENE_CLASSES = {"hook": Hook, "switch": Switch, "issue": Issue, "upgrade": Upgrade, "debate": Debate}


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
        "Indian Army Ne AK-47 Chhodkar AK-203 Kyun Chuni? #shorts",
        "AK-47 vs AK-203: Bharat Mein Ban Rahi Nayi Army Rifle #shorts",
        "Purani AK-47 Fail? Dekho AK-203 Mein Kya Khaas Hai #shorts",
    ],
    "title": "Indian Army Ne AK-47 Chhodkar AK-203 Kyun Chuni? #shorts",
    "thumb_text": "AK-47 VS AK-203!",
    "queries": ["ak 47 vs ak 203 indian army", "ak 203 amethi india", "indian army new rifle shorts"],
    "description": (
        "Duniya ki sabse mashhoor rifle AK-47 ko chhodkar Indian Army ne nayi AK-203 kyun chuni? "
        "Kyunki purani rifle bhari thi aur recoil se nishana hil jata tha — jabki AK-203 halki hai, "
        "optics rail ke saath aati hai, aur ab Bharat mein hi ban rahi hai!\n\n"
        "Purani AK-47 ya nayi AK-203 — aapki favourite kaunsi hai? Comment mein likho!\n\n"
        "#Shorts #AK203 #AK47 #IndianArmy #RealityShift"
    ),
    "tags": [
        "ak 203", "ak 47 vs ak 203", "indian army ak 203", "made in india rifle",
        "korwa amethi ak 203", "indian army shorts", "reality shift",
    ],
    "hashtags": ["#Shorts", "#AK203", "#IndianArmy"],
    "pinned_comment": "Purani classic AK-47 ya nayi Made-in-India AK-203 — aapko kaunsi rifle zyada pasand hai? 👇",
}


def thumbnail(ctx):
    bg(ctx)
    rifle_icon(ctx, 270, 860, s=1.05, modern=False, ang=-0.12)
    rifle_icon(ctx, 810, 860, s=1.05, modern=True, ang=-0.12)
    text(ctx, "AK-47 CHHODI?", 540, 250, 102, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "NAYI AK-203!", 540, 410, 128, SONAR, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "LIGHTER + MADE IN INDIA", 540, 560, GREEN, 1.0, size=40)
    text(ctx, "VS", 540, 860, 104, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.ak47_vs_ak203")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
