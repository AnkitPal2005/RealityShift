"""Reality Shift Short - "Tejas Mk1A vs Saab Gripen E: same GE engine family, Mk2 gets the Gripen's engine" (~22s).

Usage:
  python make.py tejas1a_vs_gripen_e --kiki-export
  python make.py tejas1a_vs_gripen_e --check
  python make.py tejas1a_vs_gripen_e --preview
  python make.py tejas1a_vs_gripen_e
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
from shorts.kusha_sudarshan_chakra import jawan, room_bg, scroller, split_divider
from shorts.su30_vs_j16 import fighter_pilot, rich_sky
from shorts.tejas_mk1a import draw_tejas_fighter

TOPIC = "TEJAS MK1A VS SAAB GRIPEN E GE ENGINE F404 F414"
OUTPUTS = {"edge": "tejas1a_vs_gripen_e_short.mp4", "files": "tejas1a_vs_gripen_e_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "shutter", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 130
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["amber"]
HI = PAL["hi"]
RED = PAL["alert"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GREEN = hexc("#3DDC84")
SKY = hexc("#5FD3FF")
GOLD = hexc("#FFD700")
FIRE = hexc("#FF7A1A")
SWE_BLUE = hexc("#1F5FAD")
SWE_YELLOW = hexc("#FECC02")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "HAL Tejas Mk1A: GE F404-IN20 engine (about 84 kN with afterburner), Israeli EL/M-2052 AESA radar; "
    "83 ordered in 2021.",
    "Saab Gripen E: GE F414G engine (about 98 kN), max take-off weight about 16.5 t vs Tejas Mk1A about 13.5 t.",
    "Tejas Mk2 is designed around the GE F414-INS6; HAL and GE signed an MoU in June 2023 to make F414 engines "
    "in India (deal still being finalised).",
]

SPEC = [
    {
        "key": "engine",
        "accent": GOLD,
        "text": "SAME ENGINE FAMILY",
        "visual": "Gripen E (left) and Tejas (right) climb side by side, a big turbofan spins between them on INJAN",
        "vo": [("hook", [
            ("रील देखने वालो,", "REEL DEKHNE WALO,"),
            ("ग्रिपेन ई और तेजस", "GRIPEN E AUR TEJAS"),
            ("दोनों जी ई इंजन से", "DONO GE INJAN SE"),
            ("उड़ते हैं।", "UDTE HAIN."),
        ])],
    },
    {
        "key": "taakat",
        "accent": SKY,
        "text": "F414 VS F404",
        "visual": "Two engines on test stands: Gripen's F414 roars with the longer flame, then a bigger Gripen "
                  "slides in next to Tejas on BHAARI",
        "vo": [("build", [
            ("ग्रिपेन का इंजन", "GRIPEN KA INJAN"),
            ("ज्यादा ताकतवर है,", "ZYADA TAAKATWAR HAI,"),
            ("तो उसका जेट", "TO USKA JET"),
            ("भारी है।", "BHAARI HAI."),
        ])],
    },
    {
        "key": "gym",
        "accent": RED,
        "text": "BHARAT RUKA NAHI",
        "visual": "Split: guy drops dumbbell and crawls back into his quilt (top) vs HAL engineers building "
                  "Tejas Mk2 with sparks (bottom) on RUKA",
        "vo": [("tell", [
            ("तुम दो दिन में", "TUM DO DIN MEIN"),
            ("जिम छोड़ देते हो,", "GYM CHHOD DETE HO,"),
            ("पर भारत रुका नहीं।", "PAR BHARAT RUKA NAHI."),
        ])],
    },
    {
        "key": "mk2",
        "accent": SAFFRON,
        "text": "TEJAS MK2 + F414",
        "visual": "Tejas Mk2 with canards climbs on a saffron afterburner, tricolour trails open on BANANE, "
                  "Indian pilot salutes",
        "vo": [("punch", [
            ("तेजस मार्क टू में", "TEJAS MARK 2 MEIN"),
            ("वही इंजन लगेगा,", "WAHI INJAN LAGEGA,"),
            ("जिसे भारत में", "JISE BHARAT MEIN"),
            ("बनाने की तैयारी है।", "BANANE KI TAIYARI HAI."),
        ])],
    },
    {
        "key": "jeet",
        "accent": GREEN,
        "text": "GRIPEN YA TEJAS",
        "visual": "Gripen and Tejas face each other nose to nose in the sky, a thinking scroller and an Indian "
                  "pilot below",
        "vo": [("cta", [
            ("अब बताओ,", "AB BATAO,"),
            ("ग्रिपेन जीतेगा या तेजस।", "GRIPEN JEETEGA YA TEJAS."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "REEL": RED, "GRIPEN": SKY, "TEJAS": SAFFRON, "GE": GOLD, "INJAN": GOLD, "TAAKATWAR": RED, "BHAARI": SKY,
    "GYM": RED, "RUKA": GREEN, "MARK": SAFFRON, "WAHI": GOLD, "BANANE": GREEN, "JEETEGA": GOLD,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def gripen(ctx, x, y, s, ang=0.0, burner=0.0, t=0.0):
    """Saab Gripen E, top view, nose along ang: canards up front, delta wing, blue-yellow roundel."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burner > 0:
        fl = 90 + 25 * math.sin(t * 40)
        ctx.move_to(-120, -12)
        ctx.line_to(-120 - fl * burner, 0)
        ctx.line_to(-120, 12)
        ctx.close_path()
        rgba(ctx, FIRE, 0.9)
        ctx.fill()
        glow(ctx, -140, 0, 60, FIRE, 0.6 * burner)
    body = hexc("#8C96A3")
    # delta wing
    ctx.move_to(40, 0)
    ctx.line_to(-90, -120)
    ctx.line_to(-110, -120)
    ctx.line_to(-110, 120)
    ctx.line_to(-90, 120)
    ctx.close_path()
    rgba(ctx, shade(body, 0.9))
    ctx.fill()
    # canards
    for side in (-1, 1):
        ctx.move_to(70, side * 18)
        ctx.line_to(30, side * 62)
        ctx.line_to(20, side * 62)
        ctx.line_to(36, side * 18)
        ctx.close_path()
        rgba(ctx, shade(body, 0.8))
        ctx.fill()
    # fuselage
    ctx.save()
    ctx.scale(1.0, 0.16)
    circle(ctx, 10, 0, 140, body)
    ctx.restore()
    ctx.move_to(150, 0)
    ctx.line_to(120, -14)
    ctx.line_to(120, 14)
    ctx.close_path()
    rgba(ctx, body)
    ctx.fill()
    ctx.save()
    ctx.translate(80, 0)
    ctx.scale(1.0, 0.45)
    circle(ctx, 0, 0, 26, hexc("#2F6FB0"))
    ctx.restore()
    for side in (-1, 1):
        circle(ctx, -60, side * 80, 15, SWE_BLUE)
        circle(ctx, -60, side * 80, 7, SWE_YELLOW)
        rrect(ctx, -40, side * 100 - 4, 60, 8, 3)  # missile on the pylon
        rgba(ctx, WHITE)
        ctx.fill()
    ctx.restore()


def tejas_mk2(ctx, x, y, s, ang=0.0, burner=0.0):
    """Tejas with close-coupled canards (Mk2 look), drawn over the Mk1A body."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    for side in (-1, 1):
        ctx.move_to(70, side * 14)
        ctx.line_to(40, side * 48)
        ctx.line_to(28, side * 48)
        ctx.line_to(40, side * 14)
        ctx.close_path()
        rgba(ctx, hexc("#7E8C9A"))
        ctx.fill()
    ctx.restore()
    draw_tejas_fighter(ctx, x, y, s, ang, afterburner=burner > 0)


def turbofan(ctx, x, y, r, t, spin=1.0, c=GOLD, flame=0.0, length=2.4):
    """Side cutaway of a jet engine: casing, spinning fan face (front), flame out of the back."""
    ctx.save()
    ctx.translate(x, y)
    L = r * length
    if flame > 0:
        fl = r * (1.2 + 1.6 * flame) + 12 * math.sin(t * 40)
        ctx.move_to(L / 2, -r * 0.55)
        ctx.line_to(L / 2 + fl, 0)
        ctx.line_to(L / 2, r * 0.55)
        ctx.close_path()
        rgba(ctx, FIRE, 0.9)
        ctx.fill()
        ctx.move_to(L / 2, -r * 0.3)
        ctx.line_to(L / 2 + fl * 0.6, 0)
        ctx.line_to(L / 2, r * 0.3)
        ctx.close_path()
        rgba(ctx, GOLD, 0.95)
        ctx.fill()
        glow(ctx, L / 2 + fl * 0.4, 0, r * 1.3, FIRE, 0.5)
    rrect(ctx, -L / 2, -r, L, 2 * r, r * 0.5)
    g = cairo.LinearGradient(0, -r, 0, r)
    g.add_color_stop_rgb(0, *hexc("#C9D2DB"))
    g.add_color_stop_rgb(0.5, *hexc("#7D8894"))
    g.add_color_stop_rgb(1, *hexc("#3E4650"))
    ctx.set_source(g)
    ctx.fill()
    for k in range(5):  # ribs
        xx = -L / 2 + L * (k + 1) / 6
        line(ctx, [(xx, -r * 0.95), (xx, r * 0.95)], hexc("#2E353D"), 3, 0.6)
    # fan face at the front (left end)
    ctx.save()
    ctx.translate(-L / 2, 0)
    ctx.scale(0.35, 1.0)
    circle(ctx, 0, 0, r * 0.95, hexc("#1A1F25"))
    for k in range(12):
        a = k * math.tau / 12 + t * 8 * spin
        line(ctx, [(0, 0), (r * 0.9 * math.cos(a), r * 0.9 * math.sin(a))], c, 6, 0.9)
    circle(ctx, 0, 0, r * 0.22, hexc("#C9D2DB"))
    ctx.restore()
    ctx.restore()


def hangar(ctx, x0, y0, x1, y1, t):
    ctx.save()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.clip()
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc("#2A2F38"))
    g.add_color_stop_rgb(1, *hexc("#14171C"))
    ctx.set_source(g)
    ctx.paint()
    for k in range(7):
        lx = x0 + 80 + k * 150
        glow(ctx, lx, y0 + 40, 100, hexc("#FFF2C0"), 0.3)
        rrect(ctx, lx - 35, y0 + 30, 70, 10, 4)
        rgba(ctx, hexc("#FFF2C0"))
        ctx.fill()
    rrect(ctx, x0, y1 - 90, x1 - x0, 90, 0)
    rgba(ctx, hexc("#3A3F47"))
    ctx.fill()
    ctx.restore()


class Engine(Cued):
    def beats(self, d):
        return {"e": self.cue("INJAN", d * 0.55)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["e"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rich_sky(ctx, t, "sunset")
        climb = 60 * t / d
        gripen(ctx, 260, 760 - climb, 1.05, -math.pi / 2, burner=1.0, t=t)
        draw_tejas_fighter(ctx, 820, 780 - climb, 1.2, -math.pi / 2, afterburner=True)
        u = ease_out_back(clamp((t - b["e"]) / 0.6))
        if u > 0:
            glow(ctx, 520, 1000, 260 * u, GOLD, 0.35)
            turbofan(ctx, 470, 1000, 90 * u, t, flame=0.4)


class Taakat(Cued):
    def beats(self, d):
        return {"t": self.cue("TAAKATWAR", d * 0.3), "b": self.cue("BHAARI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["t"], "boom"), (b["b"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(0.03, 0.03, 0.05)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        hangar(ctx, -80, -80, W + 80, 1200, t)
        roar = clamp((t - b["t"]) / 0.4)
        swap = ease_in_out(clamp((t - b["b"]) / 0.7))
        if swap < 1:
            ctx.save()
            ctx.translate(0, 500 * swap)
            turbofan(ctx, 330, 520, 120, t, flame=0.3 + 0.7 * roar, c=SKY)       # F414 - bigger, longer flame
            turbofan(ctx, 330, 860, 100, t, flame=0.3 + 0.2 * roar, c=SAFFRON)   # F404
            ctx.restore()
        if swap > 0:
            ctx.save()
            ctx.translate(0, -400 * (1 - swap))
            gripen(ctx, 540, 520, 1.6 * swap + 0.01, 0.0)
            draw_tejas_fighter(ctx, 540, 880, 1.55 * swap + 0.01, 0.0)
            ctx.restore()
        jawan(ctx, 920, 1150, 0.72, t, "point", kit="hal", flip=True)


class Gym(Cued):
    def beats(self, d):
        return {"chhod": self.cue("CHHOD", d * 0.35), "ruka": self.cue("RUKA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["chhod"], "thud"), (b["ruka"], "zap")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(0.03, 0.03, 0.05)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        # top: the gym corner, he gives up
        room_bg(ctx, -80, 150, W + 80, 640)
        ctx.save()
        ctx.rectangle(-80, 150, W + 160, 490)
        ctx.clip()
        drop = clamp((t - b["chhod"]) / 0.5)
        dx, dy = 820, lerp(380, 600, drop ** 2)
        line(ctx, [(dx - 70, dy), (dx + 70, dy)], hexc("#9AA5B1"), 12)
        for sx in (-70, 70):
            rrect(ctx, dx + sx - 16, dy - 40, 32, 80, 8)
            rgba(ctx, hexc("#2A2F38"))
            ctx.fill()
        scroller(ctx, 400, 690, 0.85, t, "sleep" if drop >= 1 else "shock")
        ctx.restore()
        # bottom: HAL line, never stops
        hangar(ctx, -80, 640, W + 80, 1200, t)
        tejas_mk2(ctx, 540, 930, 1.5, 0.0)
        for i in range(8):  # welding sparks
            u = (t * 3 + i / 8) % 1
            a = i * 0.8
            circle(ctx, 360 + 90 * u * math.cos(a), 930 - 70 * u * math.sin(a) + 60 * u * u, 5, GOLD, 1 - u)
        jawan(ctx, 300, 1180, 0.62, t, "work", kit="hal")
        jawan(ctx, 790, 1180, 0.62, t, "point" if t > b["ruka"] else "work", kit="hal", flip=True)
        split_divider(ctx, 640, RED)


class Mk2(Cued):
    def beats(self, d):
        return {"wahi": self.cue("WAHI", d * 0.3), "ban": self.cue("BANANE", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(b["wahi"], "boom"), (b["ban"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rich_sky(ctx, t, "dusk")
        trail = ease_out_cubic(clamp((t - b["ban"]) / 0.8))
        y_jet = 780 - 80 * t / d
        if trail > 0:
            for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
                line(ctx, [(560 + (k - 1) * 26, y_jet + 120), (560 + (k - 1) * 70, y_jet + 120 + 480 * trail)],
                     c, 22, 0.85)
        tejas_mk2(ctx, 560, y_jet, 1.7, -math.pi / 2, burner=1.0)
        u = ease_out_back(clamp((t - b["wahi"]) / 0.6))
        if u > 0:
            turbofan(ctx, 830, 470, 55 * u, t, flame=0.5, c=SAFFRON)
        fighter_pilot(ctx, 220, 1150, 1.25, "india", "salute", t)


class Jeet(Cued):
    def beats(self, d):
        return {"j": self.cue("JEETEGA", d * 0.55)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["j"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rich_sky(ctx, t, "crimson")
        close = ease_in_out(clamp(t / max(0.6, b["j"])))
        gripen(ctx, lerp(120, 320, close), 560, 1.05, 0.0, burner=1.0, t=t)
        draw_tejas_fighter(ctx, lerp(960, 760, close), 560, 1.2, math.pi, afterburner=True)
        if t > b["j"]:
            glow(ctx, 540, 560, 140, GOLD, 0.4 + 0.2 * math.sin(t * 8))
        scroller(ctx, 300, 1180, 0.9, t, "think")
        fighter_pilot(ctx, 820, 1150, 1.15, "india", "salute", t)


SCENES = [Engine, Taakat, Gym, Mk2, Jeet]
SCENE_CLASSES = {"engine": Engine, "taakat": Taakat, "gym": Gym, "mk2": Mk2, "jeet": Jeet}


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
        "Tejas vs Gripen E: Dono Ka Engine Ek Hi Company Ka? #shorts",
        "Gripen E Ka Engine Ab Tejas Mk2 Mein... Kaun Jeetega? #shorts",
        "Tejas Mk1A vs Saab Gripen E: Asli Farak Engine Mein Hai #shorts",
    ],
    "title": "Tejas vs Gripen E: Dono Ka Engine Ek Hi Company Ka? #shorts",
    "thumb_text": "GRIPEN VS TEJAS: ENGINE KA TWIST",
    "queries": ["tejas vs gripen e", "tejas mk1a vs gripen", "tejas mk2 f414 engine"],
    "description": (
        "Tejas Mk1A aur Saab Gripen E - dono American GE engine se udte hain. Tejas Mk1A mein F404, Gripen E mein "
        "zyada taakatwar F414, isliye Gripen bada aur bhaari jet hai. Lekin twist: Tejas Mk2 mein wahi F414 engine "
        "lagega, aur HAL-GE ise Bharat mein banane ki taiyari mein hain (2023 MoU).\n\n"
        "Aapka vote: dogfight mein kaun jeetega - Gripen E ya Tejas? Comment mein likho.\n\n"
        "#Shorts #Tejas #GripenE #IndianAirForce #RealityShift"
    ),
    "tags": [
        "tejas vs gripen", "tejas mk1a", "saab gripen e", "tejas mk2 engine", "f414 engine india",
        "hal tejas", "reality shift", "indian defence shorts",
    ],
    "hashtags": ["#Shorts", "#Tejas", "#GripenE"],
    "pinned_comment": "Sirf ek jawab: same engine family, par jung mein kaun bhaari - GRIPEN E (bada, taakatwar) "
                      "ya TEJAS (halka, desi)? 👇",
}


def thumbnail(ctx):
    rich_sky(ctx, 0.5, "sunset")
    gripen(ctx, 300, 900, 1.35, 0.0, burner=1.0, t=0.3)
    draw_tejas_fighter(ctx, 790, 900, 1.5, math.pi, afterburner=True)
    turbofan(ctx, 540, 1250, 90, 0.4, flame=0.6)
    text(ctx, "GRIPEN", 270, 260, 130, SKY, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "VS", 540, 270, 80, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "TEJAS", 810, 260, 130, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "ENGINE KA TWIST", 540, 420, 80, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.tejas1a_vs_gripen_e")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
