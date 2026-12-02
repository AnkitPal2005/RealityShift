"""Reality Shift Short: Carl Gustaf 84mm — 50 Saal Purana Hathiyar Aaj Bhi Bharosemand Kyun? (~32s, 5 scenes).

Verified facts:
- Carl Gustaf 84mm Recoilless Rifle (adopted by Indian Army in the 1970s, built under license by Ordnance
  Factories Board / MIL and upgraded to Mk3/Mk4) remains a frontline anti-armour and bunker-busting weapon.
- Known for extreme all-weather reliability from -30C Siachen/Ladakh to +50C Thar Desert where complex
  electronic/gas systems can foul or jam.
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

TOPIC = "CARL GUSTAF 84MM 50 SAAL PURANA INDIAN ARMY ZERO FAIL WEAPON"
OUTPUTS = {"edge": "carl_gustaf_84mm_short.mp4", "files": "carl_gustaf_84mm_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "shutter", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 96
MUSIC_STYLE = "march"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 42.0

PAL = lego.PALETTES["amber"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
CYAN = hexc("#5FD3FF")
OLIVE = hexc("#5A6840")
OLIVE_D = hexc("#394426")
STEEL = hexc("#94A3B8")
SKIN = hexc("#C68B59")
WHITE = (1.0, 1.0, 1.0)
GROUND_Y = 1140

SOURCES = [
    "Indian Army / Ordnance Factory Board (OFB): 84mm Carl Gustaf Recoilless Rifle in Indian service since the "
    "1970s (Mk2, Mk3, and Saab Mk4 procurement for extreme high-altitude and desert warfare).",
    "Ministry of Defence / Military Today: Effective bunker-busting and anti-armour capability across -30C "
    "Himalayan winters and Thar desert sandstorms.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "Split-screen: 50-year-old Carl Gustaf 84mm (left) vs modern laser-equipped rifle (right)",
        "vo": [("hook", [("आज के मॉडर्न जमाने में भी", "AAJ KE MODERN ZAMAANE MEIN BHI"),
                         ("इंडियन आर्मी पचास साल पुरानी", "INDIAN ARMY 50 SAAL PURANI"),
                         ("इस गन को छोड़ नहीं पाई है", "IS GUN KO CHHOD NAHI PAAYI HAI"),
                         ("पर क्यों।", "PAR KYUN.")])],
    },
    {
        "key": "problem",
        "accent": CYAN,
        "text": "",
        "visual": "Indian Army jawan shoulders the heavy 84mm launcher against high-tech laser targeting grid",
        "vo": [("build", [("जब दुनिया के पास लेजर गाइडेड", "JAB DUNIYA KE PAAS LASER GUIDED"),
                          ("और अल्ट्रा मॉडर्न राइफल्स हैं", "AUR ULTRA MODERN RIFLES HAIN"),
                          ("तो हमारे जवान आज भी", "TO HAMARE JAWAN AAJ BHI"),
                          ("इस भारी भरकम हथियार पर भरोसा क्यों करते हैं।", "IS BHARI HATHIYAR PAR BHAROSA KYUN KARTE HAIN.")])],
    },
    {
        "key": "twist",
        "accent": GOLD,
        "text": "",
        "visual": "Left: -30C Siachen snowstorm; Right: Rajasthan desert sandstorm; 84mm fires cleanly without jamming",
        "vo": [("tell", [("असली वजह है इसकी जीरो फेल रिलायबिलिटी।", "ASLI WAJAH HAI ISKI ZERO FAIL RELIABILITY."),
                         ("माइनस तीस डिग्री की ठंड हो", "MINUS 30 DEGREE KI THAND HO"),
                         ("या राजस्थान की रेत", "YA RAJASTHAN KI RET"),
                         ("जहां नए हथियार जाम हो जाते हैं", "JAHAN NAYE HATHIYAR JAM HO JAATE HAIN"),
                         ("वहां यह बिना रुके चलती है।", "WAHAN YEH BINA RUKE CHALTI HAI.")])],
    },
    {
        "key": "punch",
        "accent": SAFFRON,
        "text": "",
        "visual": "84mm shell streaks across battlefield and pierces concrete enemy bunker in a massive shockwave",
        "vo": [("punch", [("और इसकी एक गोली", "AUR ISKI EK GOLI"),
                          ("दुश्मन के बंकर को", "DUSHMAN KE BUNKER KO"),
                          ("भेदने की ताकत रखती है।", "BHEDNE KI TAAKAT RAKHTI HAI.")])],
    },
    {
        "key": "loop",
        "accent": INDIA_GREEN,
        "text": "",
        "visual": "Heroic jawan stands tall in dawn tricolour light with 84mm launcher; REPLACE OR KEEP debate",
        "vo": [("punch", [("पर क्या अब इसे रिप्लेस करने का", "PAR KYA AB ISE REPLACE KARNE KA"),
                          ("वक्त आ गया है।", "WAQT AA GAYA HAI."),
                          ("अपनी राय कमेंट्स में जरूर बताएं।", "APNI RAI COMMENTS MEIN ZAROOR BATAAYEIN.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]

HOT = {
    "MODERN": CYAN, "50": GOLD, "SAAL": GOLD, "GUN": RED, "KYUN.": RED,
    "LASER": CYAN, "JAWAN": SAFFRON, "BHAROSA": GOLD, "ZERO": INDIA_GREEN,
    "FAIL": INDIA_GREEN, "RELIABILITY.": GOLD, "30": CYAN, "RAJASTHAN": SAFFRON,
    "JAM": RED, "BUNKER": RED, "BHEDNE": SAFFRON, "REPLACE": RED, "COMMENTS": GOLD,
}


# ============================================================ drawings
def ink(ctx, col, w=3.0):
    rgba(ctx, col)
    ctx.fill_preserve()
    rgba(ctx, (0.06, 0.07, 0.1), 0.9)
    ctx.set_line_width(w)
    ctx.stroke()


def ell(ctx, x, y, rx, ry):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def smooth(ctx, pts, k=0.12):
    n = len(pts)
    if n < 3:
        return
    ctx.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k)
        c2 = (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        ctx.curve_to(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    ctx.close_path()


def limb(ctx, pts, col, w):
    rgba(ctx, (0.06, 0.07, 0.1), 0.9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(w + 6)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke()
    rgba(ctx, col)
    ctx.set_line_width(w)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke()


def draw_84mm(ctx, x, y, s=1.0, ang=0.0):
    """Detailed Carl Gustaf 84mm Recoilless Rifle silhouette."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    # Main barrel tube
    rrect(ctx, -210, -18, 410, 36, 6)
    ink(ctx, OLIVE_D, 3)
    # Venturi rear cone
    smooth(ctx, [(-210, -18), (-255, -34), (-255, 34), (-210, 18)], k=0.05)
    ink(ctx, STEEL, 3)
    # Grip + shoulder pad + optic
    rrect(ctx, -35, 16, 28, 48, 4)
    ink(ctx, hexc("#1E242B"), 2.5)
    rrect(ctx, 55, 16, 22, 42, 4)
    ink(ctx, hexc("#1E242B"), 2.5)
    rrect(ctx, -40, -48, 70, 26, 5)
    ink(ctx, hexc("#2B333E"), 2.5)
    circle(ctx, 30, -35, 9, CYAN, 0.85)
    # Olive band
    ctx.rectangle(95, -18, 22, 36)
    rgba(ctx, GOLD, 0.85)
    ctx.fill()
    ctx.restore()


def draw_modern_rifle(ctx, x, y, s=1.0, ang=0.0, jammed=False):
    """Sleek modern tactical rifle with laser sight."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -180, -14, 290, 26, 4)
    ink(ctx, hexc("#2A313D"), 3)
    rrect(ctx, 110, -6, 95, 12, 3)
    ink(ctx, STEEL, 2.5)
    # Magazine + stock + scope
    rrect(ctx, -20, 12, 24, 52, 4)
    ink(ctx, hexc("#1B2028"), 2.5)
    rrect(ctx, -180, -14, 65, 38, 4)
    ink(ctx, hexc("#1E242E"), 2.5)
    rrect(ctx, -50, -38, 85, 20, 4)
    ink(ctx, hexc("#1B2028"), 2.5)
    if jammed:
        line(ctx, [(-40, -45), (40, 45)], RED, 8)
        line(ctx, [(-40, 45), (40, -45)], RED, 8)
    else:
        line(ctx, [(205, 0), (360, 0)], RED, 3, 0.75)
    ctx.restore()


def jawan_soldier(ctx, x, y, s, t, shoulder_84=True, flip=False):
    """Human-proportioned Indian Army jawan with helmet, boots, and combat uniform."""
    ctx.save()
    ctx.translate(x, y)
    if flip:
        ctx.scale(-s, s)
    else:
        ctx.scale(s, s)

    # Legs & combat boots
    for side in (-1, 1):
        limb(ctx, [(side * 38, -330), (side * 44, -180), (side * 46, -24)], OLIVE_D, 46)
        rrect(ctx, side * 46 - 26, -26, 62, 24, 6)
        ink(ctx, hexc("#1A1A1A"), 3)

    # Torso & tactical vest
    smooth(ctx, [(-96, -540), (-48, -565), (48, -565), (96, -540), (86, -335), (-86, -335)], k=0.12)
    ink(ctx, OLIVE, 3.5)
    rrect(ctx, -74, -525, 148, 130, 10)
    ink(ctx, OLIVE_D, 3)

    # Arms
    if shoulder_84:
        limb(ctx, [(-96, -525), (-135, -565), (-65, -595)], OLIVE, 30)
        limb(ctx, [(96, -525), (140, -565), (75, -595)], OLIVE, 30)
        draw_84mm(ctx, 10, -595, s=1.15, ang=-0.04)
    else:
        limb(ctx, [(-96, -525), (-130, -445), (-95, -365)], OLIVE, 30)
        limb(ctx, [(96, -525), (130, -445), (95, -365)], OLIVE, 30)

    # Head & combat helmet
    rrect(ctx, -20, -618, 40, 46, 10)
    ink(ctx, SKIN, 2.5)
    ell(ctx, 0, -675, 64, 68)
    ink(ctx, SKIN, 3.5)
    smooth(ctx, [(-76, -692), (-68, -756), (0, -772), (68, -756), (76, -692)], k=0.14)
    ink(ctx, OLIVE_D, 3.5)
    for side in (-1, 1):
        circle(ctx, side * 24, -676, 7, hexc("#1A1412"))
    line(ctx, [(-16, -636), (16, -636)], hexc("#5A3426"), 3.5)
    ctx.restore()


def dark_tactical_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0A101B"), (0.55, "#162235"), (1.0, "#0D131D")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    # Subtle radar grid lines
    rgba(ctx, CYAN, 0.08)
    ctx.set_line_width(2)
    for gx in range(0, W + 120, 120):
        ctx.move_to(gx, 0)
        ctx.line_to(gx, H)
    for gy in range(0, H + 120, 120):
        ctx.move_to(0, gy)
        ctx.line_to(W, gy)
    ctx.stroke()


# ============================================================ Scenes
class Hook(Cued):
    def beats(self, d):
        return {"kyun": d * 0.72}

    def events(self, d):
        return [(0.1, "whoosh", 0.5), (d * 0.7, "thud", 0.55)]

    def draw(self, ctx, t, d):
        dark_tactical_bg(ctx, t)
        # Split divider
        line(ctx, [(540, 260), (540, 1180)], GOLD, 4, 0.65)
        # Top: 50-year-old 84mm
        glow(ctx, 540, 520, 260, GOLD, 0.25)
        draw_84mm(ctx, 540, 520, s=1.45, ang=-0.06)
        text(ctx, "50 SAAL PURANA", 540, 390, 52, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=10)
        # Bottom: Modern rifle
        draw_modern_rifle(ctx, 540, 920, s=1.35, ang=0.04)
        text(ctx, "ULTRA MODERN", 540, 790, 52, CYAN, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=10)


class Problem(Cued):
    def beats(self, d):
        return {"bharosa": d * 0.65}

    def events(self, d):
        return [(0.15, "beep", 0.4)]

    def draw(self, ctx, t, d):
        dark_tactical_bg(ctx, t)
        # Targeting reticle
        rgba(ctx, CYAN, 0.35)
        ctx.set_line_width(3)
        ctx.arc(540, 560, 260 + 15 * math.sin(t * 3), 0, 2 * math.pi)
        ctx.stroke()
        jawan_soldier(ctx, 540, GROUND_Y, 0.76, t, shoulder_84=True)


class Twist(Cued):
    def beats(self, d):
        return {"jam": d * 0.55}

    def events(self, d):
        return [(0.2, "whoosh", 0.45), (d * 0.6, "zap", 0.45)]

    def draw(self, ctx, t, d):
        # Left: -30C snow; Right: +50C desert
        g1 = cairo.LinearGradient(0, 0, 0, H)
        g1.add_color_stop_rgb(0, *hexc("#0D243D"))
        g1.add_color_stop_rgb(1, *hexc("#3B6B94"))
        ctx.set_source(g1)
        ctx.rectangle(0, 0, 540, H)
        ctx.fill()

        g2 = cairo.LinearGradient(0, 0, 0, H)
        g2.add_color_stop_rgb(0, *hexc("#4A2511"))
        g2.add_color_stop_rgb(1, *hexc("#C4843D"))
        ctx.set_source(g2)
        ctx.rectangle(540, 0, 540, H)
        ctx.fill()

        # Snowflakes left, sand streaks right
        for i in range(20):
            sx = (i * 53 + int(t * 60)) % 520
            sy = 260 + ((i * 97 + int(t * 190)) % 900)
            circle(ctx, sx, sy, 5, WHITE, 0.75)
            dx = 540 + ((i * 61 + int(t * 280)) % 520)
            dy = 260 + ((i * 89) % 900)
            line(ctx, [(dx, dy), (dx + 32, dy + 6)], GOLD, 3, 0.55)

        text(ctx, "-30°C", 270, 340, 74, CYAN, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=12)
        text(ctx, "+50°C", 810, 340, 74, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=12)
        draw_84mm(ctx, 540, 620, s=1.45)
        draw_modern_rifle(ctx, 540, 930, s=1.2, jammed=True)
        text(ctx, "ZERO FAIL!", 540, 510, 56, INDIA_GREEN, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=12)


class Punch(Cued):
    def beats(self, d):
        return {"hit": d * 0.55}

    def events(self, d):
        return [(0.15, "whoosh", 0.6), (d * 0.55, "boom", 0.75)]

    def draw(self, ctx, t, d):
        dark_tactical_bg(ctx, t)
        u = clamp(t / max(d * 0.55, 0.25))
        # Enemy bunker on right
        rrect(ctx, 730, 680, 260, 230, 18)
        ink(ctx, STEEL, 4)
        rrect(ctx, 780, 750, 140, 38, 6)
        ink(ctx, hexc("#141820"), 3)

        jawan_soldier(ctx, 270, GROUND_Y, 0.72, t, shoulder_84=True)
        # Flying 84mm shell
        if u < 1.0:
            sx = lerp(420, 760, u)
            sy = lerp(705, 760, u)
            glow(ctx, sx, sy, 55, SAFFRON, 0.75)
            circle(ctx, sx, sy, 14, GOLD)
        else:
            # Impact burst
            bu = clamp((t - d * 0.55) / 0.4)
            glow(ctx, 810, 770, 280 * (0.4 + bu), SAFFRON, 0.85 * (1 - 0.3 * bu))
            glow(ctx, 810, 770, 160 * (0.4 + bu), RED, 0.75 * (1 - 0.3 * bu))
            for k in range(8):
                ang = k * math.pi / 4
                dx = 810 + math.cos(ang) * 180 * bu
                dy = 770 + math.sin(ang) * 180 * bu
                rrect(ctx, dx - 12, dy - 12, 24, 24, 3)
                ink(ctx, STEEL, 2)


class Loop(Cued):
    def beats(self, d):
        return {"ask": d * 0.5}

    def events(self, d):
        return [(0.15, "ghanti", 0.45)]

    def draw(self, ctx, t, d):
        dark_tactical_bg(ctx, t)
        # Tricolour dawn bands
        glow(ctx, 540, 420, 360, SAFFRON, 0.25)
        jawan_soldier(ctx, 540, GROUND_Y, 0.78, t, shoulder_84=True)
        text(ctx, "REPLACE OR KEEP?", 540, 330, 74, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=14)
        if t > d - 0.45 and d > 0.6:
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENE_CLASSES = {"hook": Hook, "problem": Problem, "twist": Twist, "punch": Punch, "loop": Loop}

UPLOAD = {
    "titles": [
        "50 Saal Purani Ye Gun Aaj Bhi Indian Army Kyun Use Karti Hai? #shorts",
        "Minus 30 Degree Mein Bhi Zero Fail! Carl Gustaf 84mm Ki Taqat #shorts #indianarmy",
        "Modern Rifles Ke Baad Bhi Ye 50 Saal Purana Hathiyar Kyun Bharosemand Hai? #shorts",
    ],
    "thumb_text": "ZERO FAIL 84MM!",
    "queries": [
        "carl gustaf 84mm indian army",
        "indian army old reliable weapons",
        "reality shift indian army shorts",
    ],
    "description": (
        "Aaj ke ultra-modern zamane mein bhi Indian Army 50 saal purane Carl Gustaf 84mm Recoilless Rifle par "
        "bharosa kyun karti hai? Minus 30 degree ki thand ho ya Rajasthan ki ret, iski Zero-Fail reliability aur "
        "bunker-busting taqat ise aaj bhi border par khas banati hai.\n\n"
        "Sources:\n"
        "- Indian Army / OFB 84mm Carl Gustaf service record\n"
        "- MoD high-altitude & desert trials\n\n"
        "#Shorts #IndianArmy #CarlGustaf #RealityShift #DefenceFacts"
    ),
    "tags": [
        "indian army weapons", "carl gustaf 84mm", "indian army shorts", "defence facts hindi",
        "reality shift", "zero fail weapon", "bunker buster india",
    ],
    "hashtags": ["#Shorts", "#IndianArmy", "#RealityShift"],
    "pinned_comment": (
        "Sach batana — 50 saal purane is Zero-Fail hathiyar ko Indian Army mein rehna chahiye, ya ab ise poori "
        "tarah replace karne ka waqt aa gaya hai? KEEP ya REPLACE, comments mein batao!"
    ),
}


def thumbnail(ctx):
    dark_tactical_bg(ctx, 0.5)
    jawan_soldier(ctx, 320, GROUND_Y, 0.78, 0.5, shoulder_84=True)
    draw_84mm(ctx, 710, 810, s=1.25, ang=-0.12)
    text(ctx, "50 SAAL PURANA", 540, 200, 88, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "ZERO FAIL HATHIYAR!", 540, 310, 68, RED, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, CYAN, a=0.85)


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
    story = importlib.import_module("shorts.carl_gustaf_84mm")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    total = sum(s["dur"] for s in engine.SCENES)
    write_alignment(final)
    upload_kit.build(story, final, total)


if __name__ == "__main__":
    main()
