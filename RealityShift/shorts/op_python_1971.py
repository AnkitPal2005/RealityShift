"""Reality Shift Short - "Operation Python 1971: 4 din baad Navy phir Karachi pahunchi" (~22s, 5 scenes).

Usage:
  python make.py op_python_1971 --kiki-export
  python make.py op_python_1971 --check
  python make.py op_python_1971 --preview
  python make.py op_python_1971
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
from shorts.kusha_sudarshan_chakra import arc_pts, burst, jawan, missile_trail, room_bg, scroller, split_divider
from shorts.op_trident import missile_boat, oil_tanks
from shorts.trident_navy_day import sea_night

TOPIC = "OPERATION PYTHON 1971 INS VINASH KARACHI KEAMARI SECOND STRIKE"
OUTPUTS = {"edge": "op_python_1971_short.mp4", "files": "op_python_1971_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "khaki", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 114
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["khaki"]
HI = PAL["hi"]
RED = PAL["alert"]
SAFFRON = hexc("#FF9933")
GREEN = hexc("#3DDC84")
SKY = hexc("#5FD3FF")
GOLD = hexc("#FFD166")
FIRE = hexc("#FF6A1A")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Indian Navy history, Operation Python (night of 8-9 Dec 1971): missile boat INS Vinash, escorted by frigates "
    "INS Talwar and INS Trishul, fired four missiles at Karachi.",
    "Result: Keamari oil storage tanks set on fire, Panamanian merchant ship Gulf Star sunk, PNS Dacca and the "
    "British ship Harmattan damaged; no Indian loss.",
    "Contemporary accounts (Bharat Rakshak, Indian Navy): the Karachi fires could be seen from about 60 miles "
    "(~100 km) away.",
]

SPEC = [
    {
        "key": "wapas",
        "accent": RED,
        "text": "8 DEC 1971",
        "visual": "Ship bridge at night: officer with binoculars, helmsman at the wheel, Karachi lights through "
                  "the windows - they are back",
        "vo": [("hook", [
            ("हार कर रुकने वालो,", "HAAR KAR RUKNE WALO,"),
            ("नौसेना चार दिन बाद", "NAUSENA 4 DIN BAAD"),
            ("फिर कराची पहुंची।", "PHIR KARACHI PAHUNCHI."),
        ])],
    },
    {
        "key": "saath",
        "accent": SKY,
        "text": "VINASH + TALWAR + TRISHUL",
        "visual": "Top-down: missile boat Vinash in the middle, frigates Talwar and Trishul flank her, wakes "
                  "fan out on TALWAR / TRISHUL",
        "vo": [("build", [
            ("मिसाइल नाव विनाश", "MISSILE NAAV VINASH"),
            ("आगे बढ़ी,", "AAGE BADHI,"),
            ("तो तलवार और त्रिशूल", "TO TALWAR AUR TRISHUL"),
            ("उसके साथ चले।", "USKE SAATH CHALE."),
        ])],
    },
    {
        "key": "chaar",
        "accent": GOLD,
        "text": "4 MISSILES",
        "visual": "Split: scroller ignores 4 unread messages (top) vs Vinash fires four missiles one by one "
                  "(bottom) on CHAAR",
        "vo": [("tell", [
            ("तुम मैसेज का", "TUM MESSAGE KA"),
            ("जवाब नहीं देते,", "JAWAB NAHI DETE,"),
            ("और विनाश ने", "AUR VINASH NE"),
            ("चार मिसाइलें दागीं।", "CHAAR MISSILEIN DAAGI."),
        ])],
    },
    {
        "key": "kemari",
        "accent": SAFFRON,
        "text": "KEAMARI ON FIRE",
        "visual": "Keamari oil tanks explode on JAL, merchant ship Gulf Star sinks in front on DOOB",
        "vo": [("punch", [
            ("केमारी के तेल टैंक", "KEMARI KE TEL TANK"),
            ("जल उठे,", "JAL UTHE,"),
            ("और एक जहाज", "AUR EK JAHAZ"),
            ("डूब गया।", "DOOB GAYA."),
        ])],
    },
    {
        "key": "door",
        "accent": GREEN,
        "text": "100 KM DOOR SE",
        "visual": "Far out at sea, sailors on a deck watch a giant orange glow on the horizon light their faces",
        "vo": [("punch", [
            ("वो आग इतनी बड़ी थी,", "WO AAG ITNI BADI THI,"),
            ("कि करीब सौ किलोमीटर", "KI KAREEB 100 KILOMETER"),
            ("दूर से दिखी।", "DOOR SE DIKHI."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "HAAR": RED, "NAUSENA": SKY, "KARACHI": RED, "VINASH": SAFFRON, "TALWAR": SKY, "TRISHUL": SKY,
    "MESSAGE": RED, "CHAAR": GOLD, "KEMARI": SAFFRON, "JAL": FIRE, "DOOB": SKY, "AAG": FIRE, "100": GOLD,
    "DIKHI": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def ship_top(ctx, x, y, L, t, c=hexc("#8C9AA8"), ang=-math.pi / 2):
    """Warship seen from above, bow along ang; wake fans out behind."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    for k in range(6):  # V-shaped wake
        u = ((t * 1.2 + k / 6) % 1)
        a = 0.35 * (1 - u * 0.2)
        d = -L * 0.5 - u * L * 1.6
        for side in (-1, 1):
            circle(ctx, d, side * (L * 0.1 + u * L * 0.55 * a), 6 + 8 * u, WHITE, 0.35 * (1 - u))
    ctx.move_to(L * 0.55, 0)
    ctx.curve_to(L * 0.3, -L * 0.16, -L * 0.45, -L * 0.15, -L * 0.5, -L * 0.11)
    ctx.line_to(-L * 0.5, L * 0.11)
    ctx.curve_to(-L * 0.45, L * 0.15, L * 0.3, L * 0.16, L * 0.55, 0)
    ctx.close_path()
    rgba(ctx, c)
    ctx.fill()
    rrect(ctx, -L * 0.15, -L * 0.06, L * 0.3, L * 0.12, 6)
    rgba(ctx, shade(c, 0.7))
    ctx.fill()
    circle(ctx, L * 0.3, 0, L * 0.04, shade(c, 0.6))
    circle(ctx, -L * 0.3, 0, L * 0.035, shade(c, 0.6))
    ctx.restore()


def merchant(ctx, x, y, s, sink=0.0):
    """Cargo ship (Gulf Star): red-black hull, white bridge at the stern, cranes; sink tilts and lowers it."""
    ctx.save()
    ctx.translate(x, y + 120 * sink)
    ctx.rotate(-0.35 * sink)
    ctx.scale(s, s)
    ctx.move_to(-260, -40)
    ctx.line_to(260, -40)
    ctx.line_to(220, 30)
    ctx.line_to(-240, 30)
    ctx.close_path()
    rgba(ctx, hexc("#2B2B30"))
    ctx.fill()
    rrect(ctx, -260, 8, 500, 22, 4)
    rgba(ctx, hexc("#8E2A2A"))
    ctx.fill()
    rrect(ctx, 150, -120, 90, 80, 6)
    rgba(ctx, hexc("#E6E6E6"))
    ctx.fill()
    for cx in (-170, -40, 70):
        line(ctx, [(cx, -40), (cx, -150), (cx + 70, -110)], hexc("#C8A23A"), 7)
    if sink > 0:
        glow(ctx, 0, -40, 160, FIRE, 0.7 * (1 - sink * 0.5))
    ctx.restore()


def bridge(ctx, t, glow_k=0.0):
    """Inside a ship's bridge at night: dark frame, three windows onto the sea and Karachi lights."""
    ctx.set_source_rgb(0.03, 0.04, 0.05)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    ctx.save()
    for k in range(3):
        x0 = -40 + k * 380
        rrect(ctx, x0, 240, 340, 420, 20)
    ctx.clip()
    sea_night(ctx, t, fire=glow_k, horizon=520)
    for i in range(18):  # harbour lights
        circle(ctx, 560 + i * 28, 512 - 6 * rnd(i, 2.2), 4, GOLD, 0.6 + 0.4 * math.sin(t * 3 + i))
    ctx.restore()
    for k in range(3):
        x0 = -40 + k * 380
        rrect(ctx, x0, 240, 340, 420, 20)
        rgba(ctx, hexc("#4A5866"))
        ctx.set_line_width(16)
        ctx.stroke()
    # console
    rrect(ctx, -80, 820, W + 160, 420, 0)
    rgba(ctx, hexc("#2C343C"))
    ctx.fill()
    for i in range(9):
        circle(ctx, 120 + i * 100, 860, 9, (GREEN, RED, GOLD)[i % 3], 0.5 + 0.5 * math.sin(t * 4 + i))


def wheel(ctx, x, y, r, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.3 * math.sin(t * 1.5))
    ctx.arc(0, 0, r, 0, math.tau)
    rgba(ctx, hexc("#8B5A2B"))
    ctx.set_line_width(14)
    ctx.stroke()
    for k in range(8):
        a = k * math.tau / 8
        line(ctx, [(0, 0), ((r + 22) * math.cos(a), (r + 22) * math.sin(a))], hexc("#8B5A2B"), 9)
    circle(ctx, 0, 0, 16, hexc("#C8A23A"))
    ctx.restore()


class Wapas(Cued):
    def beats(self, d):
        return {"k": self.cue("KARACHI", d * 0.75)}

    def events(self, d):
        return [(0.05, "alarm"), (self.beats(d)["k"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bridge(ctx, t, glow_k=0.25)
        jawan(ctx, 330, 1180, 0.9, t, "binocs", kit="navy")
        jawan(ctx, 760, 1190, 0.85, t, "point" if t > b["k"] else "work", kit="navy", flip=True)
        wheel(ctx, 700, 1030, 80, t)


class Saath(Cued):
    def beats(self, d):
        return {"tal": self.cue("TALWAR", d * 0.55)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["tal"], "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgb(0, *hexc("#06182C"))
        g.add_color_stop_rgb(1, *hexc("#020812"))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for i in range(40):  # wave glints
            x = rnd(i, 1.7) * W
            y = (rnd(i, 3.9) * 1100 + t * 120) % 1100 + 150
            line(ctx, [(x - 14, y), (x + 14, y)], SKY, 3, 0.25)
        rise = 140 * t / d
        ship_top(ctx, 540, 820 - rise, 260, t, c=hexc("#B8C4CF"))
        u = ease_out_cubic(clamp((t - b["tal"] + 0.3) / 0.8))
        for side in (-1, 1):
            ship_top(ctx, 540 + side * lerp(90, 310, u), 940 - rise + 60 * (1 - u), 420, t, c=hexc("#7D8B99"))


class Chaar(Cued):
    def beats(self, d):
        return {"c": self.cue("CHAAR", d * 0.62)}

    def events(self, d):
        c = self.beats(d)["c"]
        return [(0.1, "pop")] + [(c + k * 0.28, "whoosh") for k in range(4)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(0.02, 0.03, 0.05)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        room_bg(ctx, -80, 150, W + 80, 640)
        ctx.save()
        ctx.rectangle(-80, 150, W + 160, 490)
        ctx.clip()
        scroller(ctx, 380, 690, 0.85, t, "scroll")
        for k in range(4):  # unread message bubbles stacking up
            u = clamp((t - 0.3 - k * 0.5) / 0.3)
            if u <= 0:
                continue
            bx, by = 760, 250 + k * 85
            rrect(ctx, bx - 120 * u, by, 240 * u, 62, 22)
            rgba(ctx, hexc("#2E7D5B"), 0.9)
            ctx.fill()
            for j in range(3):
                circle(ctx, bx - 40 + j * 40, by + 31, 7 * u, WHITE, 0.8)
        circle(ctx, 900, 240, 26, RED)
        text(ctx, str(min(4, max(0, int((t - 0.3) / 0.5) + 1))), 900, 242, 30, WHITE)
        ctx.restore()
        ctx.save()
        ctx.rectangle(-80, 640, W + 160, 560)
        ctx.clip()
        sea_night(ctx, t, horizon=820)
        missile_boat(ctx, 330, 1000, 1.15, t)
        for k in range(4):
            launch = b["c"] + k * 0.28
            pts = arc_pts(400, 930, 1150, 760 - k * 30, 160 + 30 * k)
            missile_trail(ctx, pts, clamp((t - launch) / 1.2), FIRE, 8)
            glow(ctx, 400, 930, 90, FIRE, 0.7 * math.exp(-max(0.0, t - launch) * 4) if t > launch else 0.0)
        ctx.restore()
        split_divider(ctx, 640, GOLD)


class Kemari(Cued):
    def beats(self, d):
        return {"jal": self.cue("JAL", d * 0.3), "doob": self.cue("DOOB", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["jal"], "boom"), (b["doob"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = t - b["jal"]
        shake = math.sin(t * 46) * 10 * math.exp(-u * 4) if u > 0 else 0.0
        ctx.save()
        ctx.translate(shake, 0)
        sea_night(ctx, t, fire=clamp(0.2 + u), horizon=840)
        oil_tanks(ctx, 250, 830, 1.5, t, fire=clamp((u + 0.1) / 0.5))
        burst(ctx, 540, 720, u, 230)
        sink = clamp((t - b["doob"] + 0.2) / 1.6)
        merchant(ctx, 560, 1060, 0.95, sink)
        for i in range(16):  # black smoke
            sx = 300 + (i % 5) * 120
            sy = 640 - ((t * 70 + i * 41) % 420)
            circle(ctx, sx + 30 * math.sin(t + i), sy, 45 + (i % 3) * 15, (0.1, 0.09, 0.09),
                   0.4 * clamp(u + 0.3))
        ctx.restore()


class Door(Cued):
    def beats(self, d):
        return {"dikhi": self.cue("DIKHI", d * 0.75)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["dikhi"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        k = clamp(0.35 + 0.65 * (t / max(0.5, b["dikhi"])))
        sea_night(ctx, t, fire=k, horizon=700)
        glow(ctx, 600, 700, 600 * k, FIRE, 0.55 * k)
        ctx.move_to(340, 700)  # far fire on the horizon
        for i in range(17):
            ctx.line_to(360 + i * 30, 700 - (50 + 90 * abs(math.sin(t * 5 + i))) * k)
        ctx.line_to(880, 700)
        ctx.close_path()
        rgba(ctx, FIRE, 0.9)
        ctx.fill()
        # foreground deck, sailors in silhouette with fire-lit faces
        rrect(ctx, -80, 1040, W + 160, 300, 0)
        rgba(ctx, hexc("#1B2128"))
        ctx.fill()
        line(ctx, [(-80, 930), (W + 80, 930)], hexc("#3B4652"), 6)
        for x in range(-40, W + 80, 110):
            line(ctx, [(x, 930), (x, 1040)], hexc("#3B4652"), 5)
        for i, (x, pose) in enumerate(((180, "point"), (420, "binocs"), (650, "stand"), (880, "salute"))):
            jawan(ctx, x, 1180, 0.78, t + i, pose if t > b["dikhi"] - 0.6 or pose != "salute" else "stand",
                  kit="navy")
        glow(ctx, 540, 820, 600, FIRE, 0.18 * k)
        if t > d - 0.45:  # loop back into the hook's first frame
            ctx.push_group()
            Wapas().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.45)) / 0.45))


SCENES = [Wapas, Saath, Chaar, Kemari, Door]
SCENE_CLASSES = {"wapas": Wapas, "saath": Saath, "chaar": Chaar, "kemari": Kemari, "door": Door}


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
        "4 Din Baad Phir Karachi! Operation Python 1971 Ki Aag 100 KM Door Se Dikhi #shorts",
        "Operation Python: INS Vinash Ki 4 Missile Aur Karachi #shorts",
        "1971: Indian Navy Ne Karachi Par Doosri Baar Hamla Kyun Kiya? #shorts",
    ],
    "title": "4 Din Baad Phir Karachi! Operation Python 1971 Ki Aag 100 KM Door Se Dikhi #shorts",
    "thumb_text": "4 DIN BAAD PHIR KARACHI",
    "queries": ["operation python 1971", "ins vinash karachi", "indian navy karachi attack 1971"],
    "description": (
        "Operation Trident ke sirf 4 din baad, 8-9 December 1971 ki raat Operation Python: missile boat INS Vinash, "
        "frigates INS Talwar aur INS Trishul ke saath Karachi pahunchi aur 4 missiles daagi. Keamari ke tel tank jal "
        "uthe, merchant ship Gulf Star doob gaya, PNS Dacca ko nuksaan hua. Aag lagbhag 60 mile (~100 km) door se "
        "dikhi.\n\n"
        "Trident ya Python - kaunsa hamla zyada bada tha? Comment mein likho.\n\n"
        "#Shorts #OperationPython #IndianNavy #1971War #RealityShift"
    ),
    "tags": [
        "operation python", "operation python 1971", "ins vinash", "karachi 1971", "indian navy 1971 war",
        "operation trident", "reality shift", "indian history shorts",
    ],
    "hashtags": ["#Shorts", "#OperationPython", "#IndianNavy"],
    "pinned_comment": "Debate: Karachi par kaunsa hamla zyada bada tha - TRIDENT (pehli raat, 3 jahaz) ya PYTHON "
                      "(sirf 1 missile boat, 100 km door tak aag)? 👇",
}


def thumbnail(ctx):
    sea_night(ctx, 0.5, fire=1.0, horizon=1000)
    oil_tanks(ctx, 330, 1000, 1.45, 0.5, fire=1.0)
    burst(ctx, 620, 850, 0.15, 220)
    missile_boat(ctx, 300, 1280, 1.1, 0.3)
    text(ctx, "4 DIN BAAD", 540, 250, 130, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "PHIR KARACHI", 540, 400, 120, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "OPERATION PYTHON 1971", 540, 530, 60, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=10)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.op_python_1971")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
