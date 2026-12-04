"""Reality Shift Short - "S-400 Se Aage Bharat Kyun? Project Kusha" (~26s).

Usage:
  python make.py kusha_vs_s400 --kiki-export
  python make.py kusha_vs_s400 --check
  python make.py kusha_vs_s400 --preview
  python make.py kusha_vs_s400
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
from shorts.reality_shift import flag, stamp

TOPIC = "S-400 VS PROJECT KUSHA DESI AIR DEFENCE"
OUTPUTS = {"edge": "kusha_vs_s400_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 114
MUSIC_STYLE = "pulse"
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
MONO = lego.MONO

SOURCES = [
    "S-400 Triumf contract (2018): five squadrons for India; delivery timeline extended across multiple years "
    "(MoD / PIB; The Week; Tribune India).",
    "DRDO Project Kusha (Extended Range Surface-to-Air Missile / XRSAM): three interceptor tiers — M1 (~150 km), "
    "M2 (~250 km), and M3 (~350 km) to counter stealth fighters, AWACS, cruise and ballistic missiles "
    "(MoD / DRDO briefings; Business Today; The Diplomat).",
]

SPEC = [
    {"key": "hook", "accent": RED, "text": "S-400 SE AAGE KYUN?",
     "visual": "S-400 launcher firing missile on left vs glowing '?' & Project Kusha silhouette on right",
     "vo": [("hook", [("एस चार सौ दुनिया का सबसे खतरनाक", "S-400 DUNIYA KA SABSE KHATARNAK"),
                      ("एयर डिफेंस है,", "AIR DEFENCE HAI,"),
                      ("फिर भी भारत इससे आगे क्यों देख रहा है।", "PHIR BHI BHARAT ISSE AAGE KYUN DEKH RAHA HAI?")])]},

    {"key": "limit", "accent": RED, "text": "DELIVERY DELAY + FOREIGN DEPENDENCY",
     "visual": "Cargo plane & supply crate stalled along Russia-India chain with red warning badges",
     "vo": [("tell", [("क्योंकि एस चार सौ विदेशी है,", "KYUNKI S-400 VIDESHI HAI—"),
                      ("इसकी डिलीवरी में सालों की देरी होती है,", "ISKI DELIVERY MEIN SAALON KI DERI HOTI HAI,"),
                      ("और जंग में हर मिसाइल के लिए", "AUR JUNG MEIN HAR MISSILE KE LIYE"),
                      ("रूस पर निर्भर रहना पड़ेगा।", "RUSSIA PAR NIRBHAR REHNA PADEGA.")])]},

    {"key": "kusha", "accent": SONAR, "text": "PROJECT KUSHA: 3-LAYER SHIELD",
     "visual": "DRDO radar sweep with 3 concentric rings (150, 250, 350 KM) intercepting stealth jet & missile",
     "vo": [("tell", [("इसी का जवाब है डी आर डी ओ का देसी प्रोजेक्ट कुशा,", "ISI KA JAWAB HAI DRDO KA DESI PROJECT KUSHA—"),
                      ("जो एक सौ पचास, दो सौ पचास और तीन सौ पचास किलोमीटर की", "JO 150, 250 AUR 350 KM KI"),
                      ("तीन लेयर्स में स्टेल्थ जेट्स", "TEEN LAYERS MEIN STEALTH JETS"),
                      ("और बैलिस्टिक मिसाइलों को ढेर करेगा।", "AUR BALLISTIC MISSILES KO DHER KAREGA.")])]},

    {"key": "masterstroke", "accent": SAFFRON, "text": "100% MADE IN INDIA | KAUN BEST?",
     "visual": "Indian tricolour crest, indigenous launcher & clean S-400 vs PROJECT KUSHA comparison",
     "vo": [("punch", [("सबसे बड़ी बात, इसको भारत खुद बनाएगा,", "SABSE BADI BAAT—ISKO BHARAT KHUD BANAYEGA,"),
                       ("यानी जीरो फॉरेन डिपेंडेंसी और कम खर्च।", "YAANI ZERO FOREIGN DEPENDENCY AUR KAM KHARCH."),
                       ("आपके हिसाब से एस चार सौ और प्रोजेक्ट कुशा में", "AAPKE HISAAB SE S-400 AUR PROJECT KUSHA MEIN"),
                       ("कौन ज्यादा गेम चेंजर है, कमेंट में बताओ।", "KAUN ZYADA GAME-CHANGER HAI? COMMENT MEIN BATAO!")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "S-400": RED, "DUNIYA": HI, "KHATARNAK": RED, "BHARAT": SAFFRON, "AAGE": GOLD, "KYUN": GOLD,
    "VIDESHI": RED, "DELIVERY": RED, "DERI": RED, "RUSSIA": RED, "NIRBHAR": RED,
    "DRDO": SONAR, "DESI": GREEN, "PROJECT": SONAR, "KUSHA": SAFFRON, "150,": GREEN, "250": SONAR,
    "350": SAFFRON, "STEALTH": RED, "DHER": GOLD, "ZERO": GREEN, "MADE": GREEN, "INDIA": SAFFRON,
    "GAME-CHANGER": GOLD, "COMMENT": HI,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ DRAWINGS
def launcher(ctx, x, y, s=1.0, elev=0.9, col=STEEL, fire=0.0):
    """Mobile SAM TEL launcher with raised missile tubes."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Truck chassis
    rrect(ctx, -120, -28, 240, 44, 8)
    rgba(ctx, col, 0.9)
    ctx.fill()
    rrect(ctx, -120, -64, 62, 38, 6)
    rgba(ctx, hexc("#5B6675"))
    ctx.fill()
    for wx in (-90, -35, 25, 85):
        circle(ctx, wx, 22, 18, hexc("#1A1E24"))
        circle(ctx, wx, 22, 8, col)
    # Erector tubes
    ctx.save()
    ctx.translate(40, -26)
    ctx.rotate(-elev)
    for dy in (-14, 4):
        rrect(ctx, -10, dy - 10, 150, 18, 4)
        rgba(ctx, hexc("#3B4552"))
        ctx.fill()
    if fire > 0.05:
        glow(ctx, 145, -2, 65 * fire, SAFFRON, 0.8 * fire)
        line(ctx, [(140, -2), (140 + 180 * fire, -2)], GOLD, 8)
    ctx.restore()
    ctx.restore()


def jet_icon(ctx, x, y, s=1.0, col=RED, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ctx.move_to(36, 0)
    ctx.line_to(-18, -22)
    ctx.line_to(-8, 0)
    ctx.line_to(-18, 22)
    ctx.close_path()
    rgba(ctx, col)
    ctx.fill()
    ctx.restore()


# ============================================================ SCENES
class Hook(Cued):
    def beats(self, d):
        return {"q": self.cue("AAGE", d * 0.6)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["q"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        # Split divider
        line(ctx, [(540, 260), (540, 1480)], UI, 4)
        # Left: S-400 firing
        launcher(ctx, 270, 980, s=1.05, elev=0.95, col=STEEL, fire=clamp(t * 1.4))
        text(ctx, "S-400", 270, 560, 74, INK, font=CAPTION_FONT, bold=False)
        tag(ctx, "FOREIGN", 270, 650, RED, 1.0, size=34)
        # Right: Question mark & Kusha silhouette
        glow(ctx, 810, 820, 220, SONAR, 0.25 + 0.12 * math.sin(t * 5))
        text(ctx, "?", 810, 820, 240, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
        text(ctx, "NEXT?", 810, 560, 74, SONAR, font=CAPTION_FONT, bold=False)
        tag(ctx, "DESI SHIELD", 810, 650, GREEN, 1.0, size=34)


class Limit(Cued):
    def beats(self, d):
        return {"w": self.cue("DERI", d * 0.45)}

    def events(self, d):
        return [(0.05, "tick"), (self.beats(d)["w"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bg(ctx)
        # Supply chain line Russia -> India stalled
        line(ctx, [(160, 760), (920, 760)], STEEL, 6)
        text(ctx, "RUSSIA", 180, 680, 44, RED, font=CAPTION_FONT, bold=False)
        text(ctx, "INDIA", 900, 680, 44, SAFFRON, font=CAPTION_FONT, bold=False)
        # Cargo box stalled midway
        cx = lerp(240, 500, clamp(t / 1.4))
        rrect(ctx, cx - 55, 710, 110, 70, 8)
        rgba(ctx, UI)
        ctx.fill()
        text(ctx, "S-400", cx, 755, 30, hexc("#111111"), font=CAPTION_FONT, bold=False)
        # Red warning stamp
        if t > b["w"]:
            tag(ctx, "DELIVERY DELAY", 540, 960, RED, clamp((t - b["w"]) / 0.3), size=48)
        tag(ctx, "FOREIGN DEPENDENCY", 540, 1120, RED, clamp(t / 0.6), size=40)


class Kusha(Cued):
    def beats(self, d):
        return {"r": self.cue("150", d * 0.35), "hit": self.cue("DHER", d * 0.78)}

    def events(self, d):
        return [(0.1, "shimmer"), (self.beats(d)["r"], "pop"), (self.beats(d)["hit"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bg(ctx)
        cx, cy = 540, 1020
        # 3 concentric shield layers: 150, 250, 350 KM
        layers = [(180, GREEN, "150 KM"), (310, SONAR, "250 KM"), (440, SAFFRON, "350 KM")]
        for i, (rad, col, lbl) in enumerate(layers):
            u = ease_out_back(clamp((t - 0.15 * i) / 0.6))
            ctx.arc(cx, cy, rad * u, math.pi, 0)
            rgba(ctx, col, 0.75)
            ctx.set_line_width(7)
            ctx.stroke()
            if u > 0.7:
                text(ctx, lbl, cx, cy - rad * u - 18, 34, col, font=MONO, bold=True)
        # DRDO radar base
        launcher(ctx, cx, cy + 30, s=0.9, elev=1.1, col=SAFFRON, fire=clamp((t - 0.5) / 0.8))
        # Incoming enemy stealth jet intercepted at middle ring
        ju = clamp(t / max(0.5, b["hit"]))
        jx, jy = lerp(140, 540, ju), lerp(440, cy - 310, ju)
        if ju < 0.98:
            jet_icon(ctx, jx, jy, s=1.3, col=RED, ang=0.45)
        else:
            glow(ctx, 540, cy - 310, 140, GOLD, 0.9)
            text(ctx, "INTERCEPTED!", 540, 520, 56, GREEN, font=CAPTION_FONT, bold=False)
        tag(ctx, "DRDO PROJECT KUSHA", 540, 1130, SONAR, 1.0, size=42)


class Masterstroke(Cued):
    def beats(self, d):
        return {"vs": self.cue("GAME-CHANGER", d * 0.65)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["vs"], "boom")]

    def draw(self, ctx, t, d):
        bg(ctx)
        flag(ctx, 430, 390, 220, 140, "india", t * 2)
        text(ctx, "100% MADE IN INDIA", 540, 610, 52, GREEN, font=CAPTION_FONT, bold=False)
        # Clean VS comparison cards
        rrect(ctx, 70, 710, 420, 380, 18)
        rgba(ctx, hexc("#1A202C"), 0.92)
        ctx.fill()
        text(ctx, "S-400", 280, 785, 54, STEEL, font=CAPTION_FONT, bold=False)
        text(ctx, "FOREIGN", 280, 880, 36, RED, font=MONO, bold=True)
        text(ctx, "HIGH COST", 280, 955, 36, RED, font=MONO, bold=True)

        rrect(ctx, 590, 710, 420, 380, 18)
        rgba(ctx, hexc("#132A24"), 0.92)
        ctx.fill()
        text(ctx, "KUSHA", 800, 785, 54, SAFFRON, font=CAPTION_FONT, bold=False)
        text(ctx, "DESI TECH", 800, 880, 36, GREEN, font=MONO, bold=True)
        text(ctx, "3-LAYER", 800, 955, 36, SONAR, font=MONO, bold=True)

        text(ctx, "VS", 540, 900, 72, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
        tag(ctx, "KAUN BEST HAI?", 540, 1140, GOLD, 1.0, size=44)


SCENES = [Hook, Limit, Kusha, Masterstroke]
SCENE_CLASSES = {"hook": Hook, "limit": Limit, "kusha": Kusha, "masterstroke": Masterstroke}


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
        "S-400 Se Aage Bharat Kyun? DRDO Project Kusha 3-Layer Shield #shorts",
        "S-400 vs Project Kusha: Bharat Ka Desi Air Defence Game-Changer #shorts",
        "Why India Is Building Project Kusha Beyond S-400 | 150-350 KM Shield #shorts",
    ],
    "title": "S-400 Se Aage Bharat Kyun? DRDO Project Kusha 3-Layer Shield #shorts",
    "thumb_text": "S-400 SE AAGE!",
    "queries": ["project kusha vs s400", "drdo project kusha", "indian air defence shorts"],
    "description": (
        "S-400 duniya ka sabse khatarnak air defence hai, phir bhi Bharat isse aage kyun dekh raha hai? "
        "Kyunki S-400 videshi hai — delivery mein saalon ki deri aur jung mein har missile ke liye Russia "
        "par dependency. Isi ka desi jawab hai DRDO ka Project Kusha, jo 150, 250 aur 350 km ki 3 layers "
        "mein stealth jets aur ballistic missiles ko dher karega.\n\n"
        "Aapke hisaab se S-400 aur Project Kusha mein kaun zyada game-changer hai? Comment mein batao!\n\n"
        "#Shorts #ProjectKusha #S400 #DRDO #RealityShift"
    ),
    "tags": [
        "project kusha", "s400 vs project kusha", "drdo project kusha", "indian air defence",
        "desi s400", "make in india defence", "reality shift", "indian defence shorts",
    ],
    "hashtags": ["#Shorts", "#ProjectKusha", "#DRDO"],
}


def thumbnail(ctx):
    bg(ctx)
    launcher(ctx, 270, 1020, s=1.05, elev=0.95, col=STEEL, fire=0.8)
    launcher(ctx, 810, 1020, s=1.05, elev=1.1, col=SAFFRON, fire=0.8)
    text(ctx, "S-400 SE", 540, 250, 110, INK, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "AAGE KYUN?", 540, 420, 150, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "PROJECT KUSHA: 350 KM SHIELD", 540, 590, SONAR, 1.0, size=42)
    text(ctx, "VS", 540, 960, 110, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.kusha_vs_s400")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
