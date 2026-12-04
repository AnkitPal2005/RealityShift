"""Reality Shift Short - "China String of Pearls vs India Necklace of Diamonds" (~21.5s, 5 scenes).

Usage:
  python make.py necklace_of_diamonds --kiki-export
  python make.py necklace_of_diamonds --check
  python make.py necklace_of_diamonds --preview
  python make.py necklace_of_diamonds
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

TOPIC = "STRING OF PEARLS VS NECKLACE OF DIAMONDS"
OUTPUTS = {"edge": "necklace_of_diamonds_short.mp4", "files": "necklace_of_diamonds_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "scan", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 128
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
    "String of Pearls geopolitical concept: Chinese-funded commercial/naval port network across the Indian Ocean "
    "including Gwadar (Pakistan) and Hambantota (Sri Lanka).",
    "India's Necklace of Diamonds counter-strategy: naval logistics and base access agreements at Duqm (Oman), "
    "Changi Naval Base (Singapore), and Assumption Island / Seychelles.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "CHINA ENCIRCLES INDIA?",
        "visual": "Indian Ocean map with red threat rings closing around India",
        "vo": [("hook", [
            ("चीन ने बड़े शौक से,", "CHINA NE BADE SHAUK SE,"),
            ("भारत को समंदर में घेरने का प्लान बनाया।", "BHARAT KO SAMANDAR MEIN GHERNE KA PLAN BANAYA."),
        ])],
    },
    {
        "key": "pearls",
        "accent": RED,
        "text": "STRING OF PEARLS",
        "visual": "Red glowing nodes linking Gwadar and Hambantota ports around Indian coastline",
        "vo": [("build", [
            ("स्ट्रिंग ऑफ पर्ल्स बनाकर,", "STRING OF PEARLS BANAKAR,"),
            ("उसने हमारे चारों तरफ पोर्ट खरीदे।", "USNE HAMARE CHARON TARAF PORT KHARIDE."),
        ])],
    },
    {
        "key": "flip",
        "accent": SONAR,
        "text": "INDIA FLIPS THE OCEAN",
        "visual": "Map camera flips; blue naval shockwave radiates outward from India across Indian Ocean",
        "vo": [("tell", [
            ("पर भारत ने मुस्कुराकर,", "PAR BHARAT NE MUSKURAKAR,"),
            ("पूरा समंदर ही पलट दिया।", "POORA SAMANDAR HI PALAT DIYA."),
        ])],
    },
    {
        "key": "diamonds",
        "accent": GOLD,
        "text": "NECKLACE OF DIAMONDS",
        "visual": "Blue diamond nodes lock onto Duqm, Seychelles, and Changi cutting off red supply lines",
        "vo": [("punch", [
            ("नेकलेस ऑफ डायमंड्स से,", "NECKLACE OF DIAMONDS SE,"),
            ("चीन के हर रास्ते पर नजर रख ली।", "CHINA KE HAR RAASTE PAR NAZAR RAKH LI."),
        ])],
    },
    {
        "key": "debate",
        "accent": SAFFRON,
        "text": "CHINA VS INDIA?",
        "visual": "Split-screen naval showdown: China vs India in the Indian Ocean",
        "vo": [("punch", [
            ("अब आप ही बताओ,", "AB AAP HI BATAO,"),
            ("समंदर का असली खिलाड़ी चीन या भारत।", "SAMANDAR KA ASLI KHILADI CHINA YA BHARAT?"),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "CHINA": RED, "BHARAT": SAFFRON, "GHERNE": RED, "PLAN": GOLD,
    "STRING": RED, "PEARLS": RED, "PORT": RED,
    "MUSKURAKAR": GOLD, "SAMANDAR": SONAR, "PALAT": GOLD,
    "NECKLACE": SONAR, "DIAMONDS": GOLD, "NAZAR": GREEN,
    "ASLI": GOLD, "KHILADI": SAFFRON,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ MAP & DRAWINGS
# Simple Indian Ocean projection (lon 50..108 -> x 90..990, lat -8..28 -> y 1120..440)
def proj(lon, lat):
    x = 90 + (lon - 50.0) / 58.0 * 900.0
    y = 1120 - (lat + 8.0) / 36.0 * 680.0
    return (x, y)


INDIA_POLY = [
    (68.5, 23.5), (72.0, 21.0), (73.0, 18.0), (75.0, 14.0), (77.5, 8.2),
    (79.8, 10.5), (80.3, 13.5), (83.0, 17.5), (86.5, 20.5), (89.0, 22.0),
    (88.0, 26.5), (81.0, 28.0), (75.0, 28.0), (70.5, 26.0),
]

GWADAR = proj(62.3, 25.1)
HAMBAN = proj(81.1, 6.1)
CHITTA = proj(91.8, 22.3)

DUQM = proj(57.7, 19.7)
SEYCHELLES = proj(55.4, -4.6)
CHANGI = proj(104.0, 1.3)
INDIA_CTR = proj(78.5, 19.5)


def draw_ocean_map(ctx, t, red_u=0.0, blue_u=0.0):
    # Subtle lat/lon grid
    for gx in range(140, 1000, 140):
        line(ctx, [(gx, 420), (gx, 1140)], SONAR, 1.2, a=0.12)
    for gy in range(460, 1140, 120):
        line(ctx, [(70, gy), (1010, gy)], SONAR, 1.2, a=0.12)

    # India landmass
    pts = [proj(lo, la) for lo, la in INDIA_POLY]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    rgba(ctx, hexc("#1B3644"), 0.92)
    ctx.fill_preserve()
    rgba(ctx, SAFFRON, 0.85)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, "INDIA", INDIA_CTR[0], INDIA_CTR[1], 38, SAFFRON, font=CAPTION_FONT, bold=False)

    # Red String of Pearls
    if red_u > 0.02:
        pearls = [(GWADAR, "GWADAR"), (HAMBAN, "HAMBANTOTA"), (CHITTA, "CHITTAGONG")]
        line(ctx, [GWADAR, HAMBAN, CHITTA], RED, 5, a=0.7 * red_u)
        for p, lbl in pearls:
            glow(ctx, p[0], p[1], 44 * red_u, RED, 0.65 * red_u)
            circle(ctx, p[0], p[1], 13 * red_u, RED)
            text(ctx, lbl, p[0], p[1] - 28, 24, RED, font=MONO, bold=True, a=red_u)

    # Blue Necklace of Diamonds
    if blue_u > 0.02:
        diamonds = [(DUQM, "DUQM"), (SEYCHELLES, "SEYCHELLES"), (CHANGI, "CHANGI")]
        line(ctx, [DUQM, SEYCHELLES, CHANGI], SONAR, 6, a=0.85 * blue_u)
        for p, lbl in diamonds:
            glow(ctx, p[0], p[1], 54 * blue_u, SONAR, 0.75 * blue_u)
            # Diamond shape
            r = 17 * blue_u
            ctx.move_to(p[0], p[1] - r)
            ctx.line_to(p[0] + r, p[1])
            ctx.line_to(p[0], p[1] + r)
            ctx.line_to(p[0] - r, p[1])
            ctx.close_path()
            rgba(ctx, GOLD, blue_u)
            ctx.fill()
            text(ctx, lbl, p[0], p[1] + 34, 24, GOLD, font=MONO, bold=True, a=blue_u)


def warship_icon(ctx, x, y, s=1.0, col=SONAR, flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.move_to(-80, 12)
    ctx.line_to(85, 12)
    ctx.line_to(105, -8)
    ctx.line_to(-68, -8)
    ctx.close_path()
    rgba(ctx, col)
    ctx.fill()
    rrect(ctx, -28, -32, 54, 24, 4)
    rgba(ctx, STEEL)
    ctx.fill()
    rrect(ctx, 30, -18, 28, 10, 2)
    rgba(ctx, col)
    ctx.fill()
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"g": self.cue("PLAN", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["g"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        u = clamp(t / max(0.6, d * 0.7))
        draw_ocean_map(ctx, t, red_u=u, blue_u=0.0)
        # Closing red threat ring around India
        rad = lerp(340, 185, ease_out_cubic(u))
        ctx.arc(INDIA_CTR[0], INDIA_CTR[1] + 40, rad, 0, math.tau)
        rgba(ctx, RED, 0.55)
        ctx.set_line_width(6)
        ctx.stroke()
        tag(ctx, "CHINA ENCIRCLES INDIA?", 540, 390, RED, clamp(t / 0.35), size=40)


class Pearls(Cued):
    def beats(self, d):
        return {"p": self.cue("PEARLS", d * 0.45)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["p"], "thud")]

    def draw(self, ctx, t, d):
        bg(ctx)
        draw_ocean_map(ctx, t, red_u=1.0, blue_u=0.0)
        tag(ctx, "STRING OF PEARLS", 540, 390, RED, 1.0, size=44)


class Flip(Cued):
    def beats(self, d):
        return {"p": self.cue("PALAT", d * 0.6)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["p"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bg(ctx)
        blue_u = clamp((t - b["p"] * 0.4) / 0.5)
        draw_ocean_map(ctx, t, red_u=1.0, blue_u=blue_u)
        # Expanding blue shockwave from India
        wave_r = lerp(40, 480, clamp(t / max(0.7, d * 0.85)))
        ctx.arc(INDIA_CTR[0], INDIA_CTR[1], wave_r, 0, math.tau)
        rgba(ctx, SONAR, max(0.0, 0.85 - wave_r / 560.0))
        ctx.set_line_width(8)
        ctx.stroke()
        tag(ctx, "INDIA FLIPS THE OCEAN", 540, 390, SONAR, 1.0, size=42)


class Diamonds(Cued):
    def beats(self, d):
        return {"k": self.cue("NAZAR", d * 0.65)}

    def events(self, d):
        return [(0.06, "pop"), (self.beats(d)["k"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        u = ease_out_back(clamp(t / 0.6))
        draw_ocean_map(ctx, t, red_u=0.45, blue_u=u)
        tag(ctx, "NECKLACE OF DIAMONDS", 540, 390, GOLD, 1.0, size=42)


class Debate(Cued):
    def beats(self, d):
        return {"v": self.cue("KHILADI", d * 0.55)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["v"], "pop")]

    def draw(self, ctx, t, d):
        bg(ctx)
        flag(ctx, 430, 360, 220, 140, "india", t * 2)
        line(ctx, [(540, 560), (540, 1080)], UI, 4)

        warship_icon(ctx, 270, 860, s=1.35, col=RED, flip=False)
        text(ctx, "CHINA", 270, 640, 62, RED, font=CAPTION_FONT, bold=False)

        warship_icon(ctx, 810, 860, s=1.35, col=SONAR, flip=True)
        text(ctx, "INDIA", 810, 640, 62, SAFFRON, font=CAPTION_FONT, bold=False)

        text(ctx, "VS", 540, 820, 74, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
        tag(ctx, "COMMENT: CHINA OR INDIA?", 540, 1080, GOLD, 1.0, size=38)


SCENES = [Hook, Pearls, Flip, Diamonds, Debate]
SCENE_CLASSES = {"hook": Hook, "pearls": Pearls, "flip": Flip, "diamonds": Diamonds, "debate": Debate}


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
        "China Ka String of Pearls Fail! India Ka Necklace of Diamonds #shorts",
        "Samandar Mein China Ki Gherabandi! Bharat Ne Game Palat Diya #shorts",
        "Necklace of Diamonds: How India Trapped China in the Indian Ocean #shorts",
    ],
    "title": "China Ka String of Pearls Fail! India Ka Necklace of Diamonds #shorts",
    "thumb_text": "CHINA KA KHEL KHATAM!",
    "queries": ["necklace of diamonds india", "string of pearls china", "indian ocean geopolitics shorts"],
    "description": (
        "China ne String of Pearls banakar Gwadar aur Hambantota ports ke zariye Bharat ko gherne ki "
        "koshish ki — par India ne Necklace of Diamonds strategy (Duqm, Seychelles, Changi) se poora "
        "Indian Ocean palat diya!\n\n"
        "Indian Ocean mein aakhir kaun jeetega — CHINA ya INDIA? Comment mein apna verdict likho!\n\n"
        "#Shorts #NecklaceOfDiamonds #IndianNavy #Geopolitics #RealityShift"
    ),
    "tags": [
        "necklace of diamonds", "string of pearls china", "india vs china indian ocean",
        "duqm port india", "changi naval base", "indian navy geopolitics", "reality shift",
    ],
    "hashtags": ["#Shorts", "#IndianNavy", "#Geopolitics"],
    "pinned_comment": "Indian Ocean mein kiski strategy sabse bhari hai — CHINA (String of Pearls) ya INDIA (Necklace of Diamonds)? Comment karo! 👇",
}


def thumbnail(ctx):
    bg(ctx)
    draw_ocean_map(ctx, 0.5, red_u=0.8, blue_u=1.0)
    text(ctx, "STRING OF PEARLS", 540, 240, 82, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "GAME OVER!", 540, 380, 128, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "INDIA'S NECKLACE OF DIAMONDS", 540, 1180, SONAR, 1.0, size=36)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.necklace_of_diamonds")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
