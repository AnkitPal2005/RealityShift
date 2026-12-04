"""Reality Shift Short - "1962 Se Aaj Tak: Bharat Ka Border Infrastructure" (~28s).

Usage:
  python make.py border_1962 --kiki-export
  python make.py border_1962 --check
  python make.py border_1962 --preview
  python make.py border_1962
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

TOPIC = "1962 SE AAJ TAK BHARAT KA BORDER INFRASTRUCTURE"
OUTPUTS = {"edge": "border_1962_short.mp4"}
LEGO = {"header": "intel", "caption": "chip", "transition": "shutter", "palette": "glacier", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 122
MUSIC_STYLE = "march"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150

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
SNOW = hexc("#E8F1FF")
MONO = lego.MONO

SOURCES = [
    "1962 Sino-Indian War logistics & lack of forward border roads in Ladakh/NEFA (Henderson Brooks-Bhagat context; "
    "IDSA / ORF historical analyses).",
    "Border Roads Organisation (BRO): Umling La pass (19,024 ft, world's highest motorable road), Sela Tunnel "
    "(13,000 ft, all-weather connectivity to Tawang), and Nyoma Advanced Landing Ground / Airfield upgrade in Ladakh "
    "(MoD / PIB).",
]

SPEC = [
    {"key": "hook", "accent": GOLD, "text": "1962 SE AAJ TAK: GAME CHANGED!",
     "visual": "Split frame: muted 1962 snow trail vs bright modern border highway with army convoy",
     "vo": [("hook", [("उन्नीस सौ बासठ की जंग में भारत के पास", "1962 KI JUNG MEIN BHARAT KE PAAS"),
                      ("बॉर्डर तक पहुंचने के लिए सड़क तक नहीं थी,", "BORDER TAK SADAK TAK NAHI THI—"),
                      ("पर आज कहानी पलट चुकी है।", "PAR AAJ KAHANI PALAT CHUKI HAI!")])]},

    {"key": "lesson", "accent": RED, "text": "1962 KI KAMI: NO ROADS",
     "visual": "LAC mountain ridge: red arrows advancing fast on one side vs broken road on snow path",
     "vo": [("tell", [("तब चीन बॉर्डर तक अपनी फौज और हथियार", "TAB CHINA BORDER TAK APNI FAUJ"),
                      ("आसानी से ले आया,", "AASAANI SE LE AAYA,"),
                      ("जबकि हमारे जवानों को", "JABKI HAMARE JAWANON KO"),
                      ("बर्फ में पैदल चलना पड़ा।", "BARF MEIN PAIDAL CHALNA PADA.")])]},

    {"key": "transform", "accent": SONAR, "text": "SELA TUNNEL • HIGHEST ROADS • NYOMA",
     "visual": "3-tier border infra showcase: Umling La road, Sela Tunnel with trucks, Nyoma airfield with aircraft",
     "vo": [("tell", [("उस सबक के बाद भारत ने", "US SABAK KE BAAD BHARAT NE"),
                      ("लद्दाख से अरुणाचल तक गेम बदल दिया,", "LADAKH SE ARUNACHAL TAK GAME BADAL DIYA—"),
                      ("दुनिया की सबसे ऊंची सड़कें, सेला टनल", "HIGHEST ROADS, SELA TUNNEL"),
                      ("और न्योमा जैसे एडवांस्ड एयरफील्ड बनाकर।", "AUR NYOMA AIRFIELD BANA KAR!")])]},

    {"key": "impact", "accent": GREEN, "text": "ALL-WEATHER ARMY DEPLOYMENT",
     "visual": "T-90 tanks advancing under fighter jets with Indian tricolour crest",
     "vo": [("punch", [("आज हर मौसम में इंडियन आर्मी के", "AAJ HAR MAUSAM MEIN INDIAN ARMY KE"),
                       ("टैंक्स और फाइटर जेट्स मिनटों में बॉर्डर तक पहुंच सकते हैं।", "TANKS AUR JETS BORDER TAK PAHUCH SAKTE HAIN."),
                       ("भारत की इस तैयारी पर", "BHARAT KI IS TAIYARI PAR"),
                       ("एक जय हिंद कमेंट में जरूर लिखें।", "EK JAI HIND COMMENT MEIN ZAROOR LIKHEIN!")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "1962": RED, "BHARAT": SAFFRON, "SADAK": RED, "NAHI": RED, "AAJ": GOLD, "KAHANI": GOLD,
    "CHINA": RED, "FAUJ": RED, "BARF": SNOW, "PAIDAL": RED, "LADAKH": SONAR, "ARUNACHAL": SONAR,
    "HIGHEST": GOLD, "SELA": SAFFRON, "TUNNEL": SAFFRON, "NYOMA": GREEN, "AIRFIELD": GREEN,
    "INDIAN": SAFFRON, "ARMY": GREEN, "TANKS": STEEL, "JETS": SONAR, "JAI": SAFFRON, "HIND": SAFFRON,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ DRAWINGS
def mountain_range(ctx, y_base, col=hexc("#1E2430"), snow_cap=True):
    ctx.move_to(0, H)
    pts = [(0, y_base + 40), (180, y_base - 110), (380, y_base - 20), (580, y_base - 150),
           (800, y_base - 30), (980, y_base - 120), (W, y_base + 20), (W, H)]
    for x, y in pts:
        ctx.line_to(x, y)
    ctx.close_path()
    rgba(ctx, col)
    ctx.fill()
    if snow_cap:
        for px, py in ((180, y_base - 110), (580, y_base - 150), (980, y_base - 120)):
            ctx.move_to(px, py)
            ctx.line_to(px - 52, py + 45)
            ctx.line_to(px + 52, py + 45)
            ctx.close_path()
            rgba(ctx, SNOW, 0.75)
            ctx.fill()


def tank_icon(ctx, x, y, s=1.0, col=hexc("#4A5D3F")):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -65, -18, 130, 30, 12)
    rgba(ctx, hexc("#222629"))
    ctx.fill()
    rrect(ctx, -52, -36, 104, 22, 6)
    rgba(ctx, col)
    ctx.fill()
    rrect(ctx, -24, -56, 54, 22, 8)
    rgba(ctx, hexc("#5E7450"))
    ctx.fill()
    line(ctx, [(28, -46), (92, -52)], hexc("#6E8260"), 8)
    ctx.restore()


def jet_icon(ctx, x, y, s=1.0, col=SONAR, ang=-0.15):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ctx.move_to(48, 0)
    ctx.line_to(-22, -26)
    ctx.line_to(-10, 0)
    ctx.line_to(-22, 26)
    ctx.close_path()
    rgba(ctx, col)
    ctx.fill()
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"flip": self.cue("AAJ", d * 0.65)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["flip"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        line(ctx, [(540, 260), (540, 1480)], UI, 4)
        # Left: 1962 no roads
        mountain_range(ctx, 880, col=hexc("#232730"), snow_cap=True)
        ctx.rectangle(0, 0, 540, H)
        rgba(ctx, hexc("#000000"), 0.35)
        ctx.fill()
        text(ctx, "1962", 270, 520, 96, STEEL, font=CAPTION_FONT, bold=False)
        tag(ctx, "NO ROADS", 270, 620, RED, 1.0, size=36)
        line(ctx, [(120, 980), (420, 940)], RED, 6)
        text(ctx, "X", 270, 960, 84, RED, font=CAPTION_FONT, bold=False)

        # Right: Today modern convoy
        text(ctx, "TODAY", 810, 520, 96, GOLD, font=CAPTION_FONT, bold=False)
        tag(ctx, "GAME CHANGED", 810, 620, GREEN, 1.0, size=34)
        rrect(ctx, 590, 930, 440, 28, 6)
        rgba(ctx, hexc("#3A404A"))
        ctx.fill()
        tx = lerp(640, 960, (t * 0.45) % 1.0)
        tank_icon(ctx, tx, 920, s=0.75)


class Lesson(Cued):
    def beats(self, d):
        return {"barf": self.cue("BARF", d * 0.72)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["barf"], "thud")]

    def draw(self, ctx, t, d):
        bg(ctx)
        mountain_range(ctx, 840, col=hexc("#222836"), snow_cap=True)
        # LAC border line
        line(ctx, [(540, 360), (540, 1120)], GOLD, 4)
        text(ctx, "LAC", 540, 340, 34, GOLD, font=MONO, bold=True)
        # China side: red fast arrow
        text(ctx, "CHINA", 820, 480, 48, RED, font=CAPTION_FONT, bold=False)
        ax = lerp(960, 620, clamp(t / 1.4))
        line(ctx, [(960, 760), (ax, 760)], RED, 12)
        # India side: broken road
        text(ctx, "INDIA", 260, 480, 48, SAFFRON, font=CAPTION_FONT, bold=False)
        line(ctx, [(100, 760), (240, 760)], STEEL, 8)
        line(ctx, [(310, 760), (450, 760)], STEEL, 8)
        text(ctx, "NO ROAD", 275, 840, 34, RED, font=MONO, bold=True)
        tag(ctx, "1962 KI SABSE BADI KAMI", 540, 1120, RED, 1.0, size=38)


class Transform(Cued):
    def beats(self, d):
        return {"sela": self.cue("SELA", d * 0.5), "nyoma": self.cue("NYOMA", d * 0.78)}

    def events(self, d):
        return [(0.1, "pop"), (self.beats(d)["sela"], "whoosh"), (self.beats(d)["nyoma"], "shimmer")]

    def draw(self, ctx, t, d):
        bg(ctx)
        # 3-card border infra grid
        cards = [
            (460, SAFFRON, "UMLING LA", "WORLD'S HIGHEST ROAD"),
            (690, SONAR, "SELA TUNNEL", "ALL-WEATHER ARUNACHAL"),
            (920, GREEN, "NYOMA AIRFIELD", "LADAKH FORWARD BASE"),
        ]
        for i, (cy, col, title, sub) in enumerate(cards):
            u = ease_out_back(clamp((t - i * 0.45) / 0.5))
            if u > 0.05:
                ctx.save()
                ctx.translate(540, cy)
                ctx.scale(u, u)
                rrect(ctx, -430, -85, 860, 170, 18)
                rgba(ctx, hexc("#161C26"), 0.94)
                ctx.fill()
                rrect(ctx, -430, -85, 860, 170, 18)
                rgba(ctx, col, 0.85)
                ctx.set_line_width(4)
                ctx.stroke()
                text(ctx, title, 0, -18, 52, col, font=CAPTION_FONT, bold=False)
                text(ctx, sub, 0, 42, 30, INK, font=MONO, bold=True)
                ctx.restore()
        tag(ctx, "LADAKH TO ARUNACHAL", 540, 1130, GOLD, 1.0, size=40)


class Impact(Cued):
    def beats(self, d):
        return {"jai": self.cue("JAI", d * 0.78)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["jai"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        mountain_range(ctx, 940, col=hexc("#1E2A38"), snow_cap=True)
        flag(ctx, 430, 360, 220, 140, "india", t * 2.2)
        # Fighter jets flying
        jx = lerp(160, 940, (t * 0.35) % 1.0)
        jet_icon(ctx, jx, 620, s=1.35, col=SONAR, ang=-0.1)
        jet_icon(ctx, jx - 140, 690, s=1.1, col=SAFFRON, ang=-0.1)
        # Tanks advancing on border road
        rrect(ctx, 60, 960, 960, 26, 6)
        rgba(ctx, hexc("#3B424D"))
        ctx.fill()
        tank_icon(ctx, lerp(220, 760, clamp(t / 2.0)), 945, s=1.15)
        tank_icon(ctx, lerp(80, 520, clamp(t / 2.0)), 945, s=1.0)
        tag(ctx, "ALL-WEATHER DEPLOYMENT", 540, 1130, GREEN, 1.0, size=40)


SCENES = [Hook, Lesson, Transform, Impact]
SCENE_CLASSES = {"hook": Hook, "lesson": Lesson, "transform": Transform, "impact": Impact}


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
        "1962 Se Aaj Tak: Bharat Ne China Border Par Game Kaise Palta! #shorts",
        "No Roads To Sela Tunnel & Nyoma Airfield: India's Border Transformation #shorts",
        "1962 War Lesson: Ladakh Se Arunachal Tak Bharat Ki Taiyari #shorts",
    ],
    "title": "1962 Se Aaj Tak: Bharat Ne China Border Par Game Kaise Palta! #shorts",
    "thumb_text": "1962 vs TODAY!",
    "queries": ["india china border infrastructure", "sela tunnel nyoma airfield", "1962 war lesson india"],
    "description": (
        "1962 ki jung mein Bharat ke paas border tak pahunchne ke liye sadak tak nahi thi — hamare jawano ko "
        "barf mein paidal chalna pada. Us sabak ke baad Bharat ne Ladakh se Arunachal tak game palat diya: "
        "Umling La (world's highest motorable road), Sela Tunnel aur Nyoma advanced airfield bana kar!\n\n"
        "Aaj har mausam mein Indian Army ke tanks aur fighter jets minuteon mein border tak pahunch sakte hain. "
        "Bharat ki is taiyari par comment mein 'Jai Hind' zaroor likhein!\n\n"
        "#Shorts #IndianArmy #BorderRoads #SelaTunnel #RealityShift #JaiHind"
    ),
    "tags": [
        "1962 war lesson", "india china border infrastructure", "sela tunnel", "nyoma airfield",
        "umling la road", "indian army ladakh", "border roads organisation", "reality shift", "jai hind",
    ],
    "hashtags": ["#Shorts", "#IndianArmy", "#RealityShift"],
}


def thumbnail(ctx):
    bg(ctx)
    mountain_range(ctx, 1020, col=hexc("#1E2A38"), snow_cap=True)
    jet_icon(ctx, 760, 740, s=1.8, col=SONAR, ang=-0.2)
    tank_icon(ctx, 340, 1020, s=1.6)
    text(ctx, "1962 SE AAJ TAK", 540, 240, 104, INK, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "GAME CHANGED!", 540, 405, 132, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "SELA TUNNEL • NYOMA • UMLING LA", 540, 560, SAFFRON, 1.0, size=36)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.border_1962")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
