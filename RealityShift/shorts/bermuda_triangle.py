"""Reality Shift Short - "Bermuda Triangle Ka Asli Sach" (~21s, 5 scenes).

Usage:
  python make.py bermuda_triangle --kiki-export     # exports text for KikiVoice
  python make.py bermuda_triangle --check           # policy check
  python make.py bermuda_triangle --preview         # preview sheet & thumbnail
  python make.py bermuda_triangle                   # final render from KikiVoice files
"""

import importlib
import json
import math
import random
import sys

import cairo

from core import engine
from core import delivery
from core import lego
from core.engine import *  # noqa: F401,F403
from shorts.chabahar import Cued

TOPIC = "BERMUDA TRIANGLE KA ASLI SACH"
OUTPUTS = {"edge": "bermuda_triangle_short.mp4", "files": "bermuda_triangle_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "amber", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.25
TAIL_PAD = 0.22
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+8%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150

PAL = lego.PALETTES["amber"]
UI = PAL["ui"]
HI = PAL["hi"]
RED = PAL["alert"]
INK = PAL["ink"]
CYAN = hexc("#26E8FF")
ORANGE = hexc("#FF8C2E")
GOLD = hexc("#FFD700")

SOURCES = [
    "NOAA (National Oceanic and Atmospheric Administration): The Bermuda Triangle has no higher incidence of disappearances than any other heavily traveled ocean region.",
    "Rogue waves up to 100 ft (30 m) observed in Atlantic storm convergence zones (University of Southampton / Channel 4 documentary models).",
    "Subsea methane hydrate destabilization and magnetic variation (true north vs magnetic north compass confusion).",
]

SPEC = [
    {
        "key": "hook",
        "accent": CYAN,
        "text": "",
        "visual": "Deep Atlantic ocean at night, glowing Bermuda Triangle radar sweep, ship tilting in center",
        "vo": [("hook", [("क्या आप भी बरमूडा ट्रायंगल को,", "KYA AAP BHI BERMUDA TRIANGLE KO,"),
                         ("एक रहस्य मानते हैं।", "EK RAHASYA MAANTE HAIN.")])],
    },
    {
        "key": "waves",
        "accent": ORANGE,
        "text": "",
        "visual": "Violent 100-ft rogue waves tossing ship under red danger atmospheric tint",
        "vo": [("tell", [("वहाँ कोई जादू नहीं,", "WAHAN KOI JAADU NAHI,"),
                         ("बल्कि सौ फीट ऊंची लहरें जहाज पलट देती हैं।", "BALKI 100 FEET OONCHI LEHREN JAHAZ PALAT DETI HAIN.")])],
    },
    {
        "key": "gas",
        "accent": CYAN,
        "text": "",
        "visual": "Rising subsea methane bubbles and spinning navigation compass needle",
        "vo": [("tell", [("नीचे से मीथेन गैस निकलती है,", "NEECHE SE METHANE GAS NIKALTI HAI,"),
                         ("तो कम्पास भी घूम जाता है।", "TOH COMPASS BHI GHOOM JAATA HAI.")])],
    },
    {
        "key": "reality",
        "accent": GOLD,
        "text": "",
        "visual": "Radar triangle stabilizes over Atlantic; ship sails steady; comparison pulse",
        "vo": [("tell", [("वैज्ञानिक बताते हैं कि,", "VAIGYANIK BATATE HAIN KI,"),
                         ("बाकी समुद्र में भी इतने ही हादसे होते हैं।", "BAAKI SAMUNDAR MEIN BHI ITNE HI HAADSE HOTE HAIN.")])],
    },
    {
        "key": "ask",
        "accent": RED,
        "text": "",
        "visual": "Split radar & compass lock; loop transition back into hook framing",
        "vo": [("ask", [("आपका क्या मानना है,", "AAPKA KYA MAANNA HAI,"),
                        ("यह सिर्फ अफवाह है या कोई अनजाना रहस्य।", "YEH SIRF AFWAAH HAI YA KOI ANJAANA RAHASYA.")])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "BERMUDA": CYAN, "TRIANGLE": CYAN, "RAHASYA": CYAN,
    "JAADU": RED, "100": ORANGE, "FEET": ORANGE, "LEHREN": ORANGE, "JAHAZ": RED,
    "METHANE": CYAN, "GAS": CYAN, "COMPASS": GOLD, "VAIGYANIK": GOLD,
    "HAADSE": RED, "AFWAAH": ORANGE, "ANJAANA": GOLD,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ Visual Helpers
def _film_grain(ctx, t, alpha=0.025, step=12):
    rng = random.Random(9000 + int(t * 30))
    ctx.save()
    for y in range(0, H, step * 2):
        for x in range(0, W, step * 2):
            r = rng.random()
            if r < 0.32:
                rgba(ctx, (1.0, 0.98, 0.94), alpha)
                ctx.rectangle(x, y, 2, 2)
                ctx.fill()
            elif r > 0.72:
                rgba(ctx, (0.02, 0.04, 0.07), alpha * 1.2)
                ctx.rectangle(x, y, 2, 2)
                ctx.fill()
    ctx.restore()


def draw_ocean_bg(ctx, t, wave_boost=1.0, tint_danger=0.0):
    sky_g = cairo.LinearGradient(0, 0, 0, H)
    sky_g.add_color_stop_rgb(0.0, 0.02, 0.05, 0.11)
    sky_g.add_color_stop_rgb(0.42, 0.04, 0.14, 0.24)
    sky_g.add_color_stop_rgb(0.55, 0.03, 0.19, 0.28)
    sky_g.add_color_stop_rgb(1.0, 0.01, 0.05, 0.10)
    ctx.set_source(sky_g)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()

    if tint_danger > 0.01:
        rgba(ctx, (0.65, 0.12, 0.08), 0.18 * tint_danger)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()

    glow(ctx, W * 0.5, H * 0.46, 540, (0.12, 0.58, 0.75), 0.22)

    layers = [
        (H * 0.50, 16 * wave_boost, 0.008, 1.4, (0.04, 0.24, 0.35), 0.75),
        (H * 0.62, 26 * wave_boost, 0.011, -2.1, (0.02, 0.16, 0.26), 0.88),
        (H * 0.76, 36 * wave_boost, 0.013, 2.8, (0.01, 0.10, 0.18), 0.96),
    ]
    for base_y, amp, freq, spd, col, a in layers:
        ctx.move_to(0, H)
        ctx.line_to(0, base_y)
        for x in range(0, W + 36, 36):
            wy = (
                base_y
                + math.sin(x * freq + t * spd) * amp
                + math.cos(x * freq * 1.9 - t * spd * 0.7) * (amp * 0.35)
            )
            ctx.line_to(x, wy)
        ctx.line_to(W, H)
        ctx.close_path()
        rgba(ctx, col, a)
        ctx.fill()

    if wave_boost > 1.2:
        for i in range(18):
            bx = ((i * 197 + int(t * 90)) % (W - 120)) + 60
            by = H * 0.92 - ((t * 140 + i * 73) % (H * 0.42))
            br = 5 + (i % 5) * 3.5
            glow(ctx, bx, by, br * 2.2, (0.45, 0.92, 0.88), 0.25)
            rgba(ctx, (0.65, 0.98, 0.95), 0.65)
            ctx.arc(bx, by, br, 0, math.tau)
            ctx.stroke()


def draw_triangle_radar(ctx, t, pulse_strength=1.0):
    cx, cy = W * 0.5, H * 0.44
    r_outer = 330
    pts = []
    for k in range(3):
        ang = -math.pi / 2 + k * (math.tau / 3) + 0.08 * math.sin(t * 1.2)
        pts.append((cx + math.cos(ang) * r_outer, cy + math.sin(ang) * r_outer))

    for w_g, a_g in ((24, 0.10), (10, 0.22), (3.5, 0.90)):
        ctx.move_to(*pts[0])
        ctx.line_to(*pts[1])
        ctx.line_to(*pts[2])
        ctx.close_path()
        rgba(ctx, (0.15, 0.92, 0.98), a_g * pulse_strength)
        ctx.set_line_width(w_g)
        ctx.stroke()

    sweep_ang = (t * 2.4) % math.tau
    ctx.save()
    ctx.move_to(*pts[0])
    ctx.line_to(*pts[1])
    ctx.line_to(*pts[2])
    ctx.close_path()
    ctx.clip()

    rg = cairo.RadialGradient(cx, cy, 10, cx, cy, r_outer * 1.1)
    rg.add_color_stop_rgba(0.0, 0.15, 0.95, 1.0, 0.35)
    rg.add_color_stop_rgba(1.0, 0.15, 0.95, 1.0, 0.0)
    ctx.set_source(rg)
    ctx.move_to(cx, cy)
    ctx.arc(cx, cy, r_outer * 1.15, sweep_ang - 0.35, sweep_ang)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def draw_ship(ctx, x, y, tilt=0.0, scale=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(scale, scale)
    rgba(ctx, (0.85, 0.88, 0.92), 0.92)
    ctx.rectangle(-18, -42, 36, 20)
    ctx.fill()
    ctx.set_line_width(4)
    ctx.move_to(0, -42)
    ctx.line_to(0, -88)
    ctx.stroke()

    hg = cairo.LinearGradient(-85, -22, 85, 18)
    hg.add_color_stop_rgb(0.0, 0.78, 0.22, 0.18)
    hg.add_color_stop_rgb(1.0, 0.35, 0.08, 0.07)
    ctx.set_source(hg)
    ctx.move_to(-92, -22)
    ctx.line_to(92, -22)
    ctx.line_to(64, 16)
    ctx.line_to(-68, 16)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


def draw_compass(ctx, x, y, r, t):
    ctx.save()
    ctx.translate(x, y)
    glow(ctx, 0, 0, r * 1.4, (0.98, 0.72, 0.18), 0.32)
    rgba(ctx, (0.06, 0.10, 0.16), 0.92)
    ctx.arc(0, 0, r, 0, math.tau)
    ctx.fill_preserve()
    rgba(ctx, (0.98, 0.76, 0.24), 0.95)
    ctx.set_line_width(5)
    ctx.stroke()

    needle_ang = math.sin(t * 7.5) * 1.35 + t * 1.8
    ctx.rotate(needle_ang)
    rgba(ctx, (0.95, 0.22, 0.18), 0.95)
    ctx.move_to(0, -r * 0.78)
    ctx.line_to(-12, 0)
    ctx.line_to(12, 0)
    ctx.close_path()
    ctx.fill()
    rgba(ctx, (0.82, 0.86, 0.92), 0.9)
    ctx.move_to(0, r * 0.78)
    ctx.line_to(-12, 0)
    ctx.line_to(12, 0)
    ctx.close_path()
    ctx.fill()
    ctx.restore()


# ============================================================ Scene Classes
class Hook(Cued):
    def beats(self, d):
        return {"s": self.cue("RAHASYA", d * 0.65)}

    def events(self, d):
        return [(0.05, "pick"), (self.beats(d)["s"], "pop")]

    def draw(self, ctx, t, d):
        draw_ocean_bg(ctx, t, wave_boost=1.1, tint_danger=0.2)
        draw_triangle_radar(ctx, t, pulse_strength=1.15)
        dip = clamp(t / max(0.5, d))
        draw_ship(ctx, W * 0.5, H * 0.56 + dip * 75, tilt=0.14 * dip, scale=1.25)
        _film_grain(ctx, t)


class Waves(Cued):
    def beats(self, d):
        return {"w": self.cue("100", d * 0.45), "p": self.cue("PALAT", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(b["w"], "whoosh"), (b["p"], "boom")]

    def draw(self, ctx, t, d):
        draw_ocean_bg(ctx, t, wave_boost=2.1, tint_danger=0.55)
        draw_triangle_radar(ctx, t, pulse_strength=0.75)
        draw_ship(ctx, W * 0.46, H * 0.54 + math.sin(t * 5) * 18, tilt=-0.22 * math.sin(t * 4), scale=1.18)
        _film_grain(ctx, t)


class Gas(Cued):
    def beats(self, d):
        return {"g": self.cue("GAS", d * 0.40), "c": self.cue("COMPASS", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"], "pop"), (b["c"], "pick")]

    def draw(self, ctx, t, d):
        draw_ocean_bg(ctx, t, wave_boost=1.65, tint_danger=0.35)
        draw_triangle_radar(ctx, t, pulse_strength=0.90)
        draw_compass(ctx, W * 0.5, H * 0.56, 155, t)
        _film_grain(ctx, t)


class Reality(Cued):
    def beats(self, d):
        return {"h": self.cue("HAADSE", d * 0.75)}

    def events(self, d):
        return [(0.05, "pick"), (self.beats(d)["h"], "thud")]

    def draw(self, ctx, t, d):
        draw_ocean_bg(ctx, t, wave_boost=1.15, tint_danger=0.18)
        draw_triangle_radar(ctx, t, pulse_strength=1.0)
        draw_ship(ctx, W * 0.34, H * 0.58, tilt=0.04 * math.sin(t * 2), scale=1.10)
        draw_compass(ctx, W * 0.68, H * 0.55, 115, t * 0.4)
        _film_grain(ctx, t)


class Ask(Cued):
    def beats(self, d):
        return {"r": self.cue("RAHASYA", d * 0.70)}

    def events(self, d):
        return [(self.beats(d)["r"], "pop")]

    def draw(self, ctx, t, d):
        u = clamp((t - (d - 0.5)) / 0.5) if t > d - 0.5 else 0.0
        draw_ocean_bg(ctx, t, wave_boost=lerp(1.3, 1.1, u), tint_danger=lerp(0.30, 0.20, u))
        draw_triangle_radar(ctx, t, pulse_strength=lerp(0.95, 1.15, u))
        draw_ship(ctx, W * 0.5, lerp(H * 0.58, H * 0.56, u), tilt=lerp(0.05, 0.0, u), scale=1.25)
        _film_grain(ctx, t)


SCENE_CLASSES = {"hook": Hook, "waves": Waves, "gas": Gas, "reality": Reality, "ask": Ask}
STORY = importlib.import_module(__name__)


def write_alignment(final):
    out = [
        {
            "scene": spec["key"],
            "start": round(s["start"], 3),
            "end": round(s["start"] + s["dur"], 3),
            "voiceover": NARRATION[spec["key"]],
            "on_screen_text": spec["text"],
            "visual": spec["visual"],
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]],
        }
        for spec, s in zip(SPEC, engine.SCENES)
    ]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


# ============================================================ UPLOAD KIT
UPLOAD = {
    "titles": [
        "Bermuda Triangle Ka Asli Sach | 90% Log Galat Sochte Hain #shorts",
        "Bermuda Triangle Mein Jahaz Kyun Doobte Hain? Science Ka Sach #shorts",
        "Bermuda Triangle: Afwaah Ya Asli Rahasya? | Reality Shift #shorts",
    ],
    "title": "Bermuda Triangle Ka Asli Sach | 90% Log Galat Sochte Hain #shorts",
    "thumb_text": "ASLI SACH?",
    "queries": ["bermuda triangle mystery hindi", "bermuda triangle ka sach", "reality shift shorts"],
    "description": (
        "Bermuda Triangle ko lekar sadiyon se aliens aur jaadu ki kahaniyan sunai gayi hain, "
        "lekin NOAA aur samundri vigyan ka asli sach kuch aur hai.\n\n"
        "100-ft rogue waves, subsea methane gas bubbles aur magnetic compass confusion milkar "
        "yahan haadse karte hain — jabki kul haadson ki dar baaki vyast samundri raston se alag nahi hai.\n\n"
        "Aapke hisaab se yeh sirf afwaah hai ya koi rahasya? Comment mein likhein!\n\n"
        "#Shorts #BermudaTriangle #ScienceHindi #RealityShift"
    ),
    "tags": [
        "bermuda triangle", "bermuda triangle mystery", "bermuda triangle ka sach",
        "science hindi", "rogue waves", "methane gas ocean", "reality shift",
    ],
    "hashtags": ["#Shorts", "#BermudaTriangle", "#RealityShift"],
    "pinned_comment": (
        "Bermuda Triangle par aapka kya verdict hai — 100-ft Rogue Waves & Science ya abhi bhi koi Anjaana Rahasya? 👇"
    ),
}


def thumbnail(ctx):
    draw_ocean_bg(ctx, 0.5, wave_boost=1.8, tint_danger=0.45)
    draw_triangle_radar(ctx, 0.5, pulse_strength=1.2)
    draw_ship(ctx, W * 0.5, H * 0.58, tilt=0.16, scale=1.35)
    draw_compass(ctx, W * 0.78, H * 0.68, 110, 0.5)

    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.92)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.rectangle(0, 0, W, 700)
    ctx.set_source(g)
    ctx.fill()

    text(ctx, "BERMUDA", 540, 250, 145, CYAN, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "TRIANGLE", 540, 410, 130, INK, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "ASLI SACH?", 540, 560, 100, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, INK, a=0.75)
    _film_grain(ctx, 0.5, alpha=0.025, step=10)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.bermuda_triangle")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
