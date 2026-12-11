"""Reality Shift Short - "Sako TRG-42 Sniper Rifle: Siachen" (~22s, 5 scenes, character-rich).

Usage:
  python make.py sako_trg42_siachen --kiki-export
  python make.py sako_trg42_siachen --check
  python make.py sako_trg42_siachen --preview
  python make.py sako_trg42_siachen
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

TOPIC = "SAKO TRG-42 SNIPER RIFLE SIACHEN"
OUTPUTS = {"edge": "sako_trg42_siachen_short.mp4", "files": "sako_trg42_siachen_short.mp4"}
LEGO = {"header": "radar", "caption": "typewriter", "transition": "scan", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 132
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
ICE = hexc("#D8F0FF")
STEEL = hexc("#AEB8C2")
GOLD = hexc("#FFD700")
MONO = lego.MONO

SOURCES = [
    "Indian Army operates Sako TRG-42 (.338 Lapua Magnum) bolt-action sniper rifles in Siachen Glacier & LoC sectors.",
    "Effective lethal range exceeds 1,500 meters, engineered to operate reliably in extreme sub-zero (-50C) conditions.",
]

SPEC = [
    {
        "key": "hook",
        "accent": GOLD,
        "text": "SIACHEN SNIPER",
        "visual": "Frozen Himalayan ridge: Indian sniper in white snow camo aiming Sako TRG-42",
        "vo": [("hook", [
            ("सियाचिन के बर्फीले पहाड़ों पर,", "SIACHIN KE BARFEELE PAHADON PAR,"),
            ("भारतीय स्नाइपर एक घातक राइफल चलाते हैं।", "BHARATIYA SNIPER EK GHATAK RIFLE CHALATE HAIN."),
        ])],
    },
    {
        "key": "cold",
        "accent": SONAR,
        "text": "-50C EXTREME COLD",
        "visual": "Blizzard snowstorm: frozen jammed rifle icon vs glowing thermometer at -50C",
        "vo": [("build", [
            ("माइनस पचास डिग्री की ठंड में,", "MINUS PACHAS DEGREE KI THAND MEIN,"),
            ("जहां आम बंदूकें जाम हो जाती हैं।", "JAHAN AAM BANDOOKEIN JAAM HO JAATI HAIN."),
        ])],
    },
    {
        "key": "sako",
        "accent": SAFFRON,
        "text": "1,500M PRECISION",
        "visual": "Clear glacial valley: Sako TRG-42 scope crosshairs locking 1,500m target",
        "vo": [("tell", [
            ("वहां फिनलैंड की साको टीआरजी बयालीस,", "WAHAN FINLAND KI SAKO TRG-42,"),
            ("डेढ़ किलोमीटर दूर से सटीक वार करती है।", "DEDH KILOMETER DOOR SE SATEEK WAAR KARTI HAI."),
        ])],
    },
    {
        "key": "impact",
        "accent": RED,
        "text": ".338 LAPUA MAGNUM",
        "visual": "Supersonic .338 round piercing distant snow bunker with shockwave",
        "vo": [("punch", [
            ("इसका भारी तीन सौ अड़तीस लैपुआ मैग्नम,", "ISKA BHARI .338 LAPUA MAGNUM,"),
            ("बंकर और दुश्मन को पल भर में भेद दे।", "BUNKER AUR DUSHMAN KO PAL BHAR MEIN BHED DE."),
        ])],
    },
    {
        "key": "debate",
        "accent": GREEN,
        "text": "SAKO OR BERETTA?",
        "visual": "Split-screen silhouette: Sako TRG-42 vs Beretta Scorpio TGT",
        "vo": [("punch", [
            ("तो बताओ,", "TO BATAO,"),
            ("साको स्नाइपर बेहतर है या बरेटा।", "SAKO SNIPER BEHTAR HAI YA BERETTA."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SIACHEN": SONAR, "SNIPER": GOLD, "GHATAK": RED,
    "PACHAS": SONAR, "JAAM": RED, "SAKO": SAFFRON, "TRG-42": GOLD,
    "KILOMETER": GOLD, "SATEEK": GREEN, ".338": RED, "LAPUA": RED,
    "BHED": RED, "BEHTAR": GREEN, "BERETTA": SAFFRON,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def _siachen_bg(ctx, t, storm=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    pal = ((0.0, "#0A192F"), (0.45, "#1D3E63"), (0.78, "#6FA8DC"), (1.0, "#0D1B2A"))
    for at, c in pal:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()

    # Snow peaks
    for col, y0, step in (("#1B3350", 980, 140), ("#2D5074", 1080, 160), ("#D8EBF8", 1210, 180)):
        ctx.set_source_rgb(*hexc(col))
        ctx.move_to(-80, H)
        ctx.line_to(-80, y0)
        for i, x in enumerate(range(0, W + 200, step)):
            py = y0 - (110 if i % 2 == 0 else -20)
            ctx.line_to(x, py)
        ctx.line_to(W + 160, H)
        ctx.close_path()
        ctx.fill()

    # Drifting snow particles
    count = 36 if storm > 0.5 else 18
    for i in range(count):
        sx = (i * 97 + t * (280 if storm > 0.5 else 95)) % (W + 120) - 60
        sy = (i * 137 + t * 140) % H
        ctx.set_source_rgba(0.92, 0.97, 1.0, 0.55 if storm > 0.5 else 0.35)
        ctx.arc(sx, sy, 3.5 if storm > 0.5 else 2.5, 0, math.tau)
        ctx.fill()


def _sako_rifle(ctx, x, y, s, rot=0.0):
    """Detailed Sako TRG-42 bolt-action sniper rifle silhouette + olive/black chassis."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    # Barrel + muzzle brake
    ctx.set_source_rgb(*hexc("#2A3038"))
    ctx.rectangle(-20, -10, 310, 14)
    ctx.fill()
    ctx.rectangle(285, -15, 36, 24)
    ctx.fill()
    # Olive green composite stock & chassis
    ctx.set_source_rgb(*hexc("#3D5236"))
    ctx.move_to(-220, 20)
    ctx.line_to(-40, -12)
    ctx.line_to(85, -12)
    ctx.line_to(95, 22)
    ctx.line_to(-130, 32)
    ctx.line_to(-220, 52)
    ctx.close_path()
    ctx.fill()
    # Tactical scope
    ctx.set_source_rgb(*hexc("#181C22"))
    ctx.rectangle(-45, -42, 145, 20)
    ctx.fill()
    ctx.rectangle(80, -47, 32, 30)
    ctx.fill()
    ctx.set_source_rgb(*SONAR)
    ctx.arc(110, -32, 7, 0, math.tau)
    ctx.fill()
    # Bipod legs
    ctx.set_source_rgb(*hexc("#20242A"))
    ctx.set_line_width(6)
    ctx.move_to(110, 14)
    ctx.line_to(145, 72)
    ctx.move_to(110, 14)
    ctx.line_to(75, 72)
    ctx.stroke()
    ctx.restore()


def _snow_sniper(ctx, x, y, s, t):
    """Indian Army sniper in white Siachen snow parka & balaclava."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Prone/crouched white snow suit
    ctx.set_source_rgb(*hexc("#E8F1F8"))
    ctx.arc(-40, -120, 36, 0, math.tau)
    ctx.fill()
    # Helmet + goggles
    ctx.set_source_rgb(*hexc("#C4D4E0"))
    ctx.arc(-40, -130, 38, math.pi, 0)
    ctx.fill()
    ctx.set_source_rgb(*hexc("#1C2833"))
    ctx.rectangle(-30, -128, 28, 12)
    ctx.fill()
    # Torso & shoulder
    ctx.set_source_rgb(*hexc("#DDE8F0"))
    ctx.move_to(-140, 20)
    ctx.line_to(-60, -90)
    ctx.line_to(40, -75)
    ctx.line_to(10, 30)
    ctx.close_path()
    ctx.fill()
    # Rifle held forward
    _sako_rifle(ctx, 85, -72, 0.92, rot=-0.04)
    ctx.restore()


class Hook(Cued):
    def beats(self, d):
        return {"s": self.cue("SNIPER", d * 0.55)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["s"], "whoosh")]

    def draw(self, ctx, t, d):
        _siachen_bg(ctx, t, storm=0.2)
        _snow_sniper(ctx, 430, 1250, 1.35, t)
        tag(ctx, "SAKO TRG-42", 540, 420, GOLD, 1.0, size=48)


class Cold(Cued):
    def beats(self, d):
        return {"j": self.cue("JAAM", d * 0.60)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["j"], "tick")]

    def draw(self, ctx, t, d):
        _siachen_bg(ctx, t, storm=1.0)
        # Giant glowing -50C readout
        text(ctx, "-50 C", 540, 760, 175, SONAR, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
        tag(ctx, "EXTREME SIACHEN FREEZE", 540, 920, RED, 1.0, size=42)


class Sako(Cued):
    def beats(self, d):
        return {"w": self.cue("WAAR", d * 0.65)}

    def events(self, d):
        return [(self.beats(d)["w"], "beep")]

    def draw(self, ctx, t, d):
        _siachen_bg(ctx, t, storm=0.1)
        _sako_rifle(ctx, 520, 980, 1.55, rot=-0.05)
        # Sniper scope reticle overlay
        cx, cy = 540, 620
        ctx.set_source_rgba(0.25, 0.85, 1.0, 0.75)
        ctx.set_line_width(4)
        ctx.arc(cx, cy, 160, 0, math.tau)
        ctx.stroke()
        ctx.move_to(cx - 200, cy)
        ctx.line_to(cx + 200, cy)
        ctx.move_to(cx, cy - 200)
        ctx.line_to(cx, cy + 200)
        ctx.stroke()
        tag(ctx, "1,500M+ LETHAL RANGE", 540, 1180, SAFFRON, 1.0, size=42)


class Impact(Cued):
    def beats(self, d):
        return {"b": self.cue("BHED", d * 0.65)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["b"]) / 0.4)
        shake = math.sin(t * 45) * 10 * math.exp(-max(0.0, t - b["b"]) * 5.0) if t >= b["b"] else 0.0
        ctx.save()
        ctx.translate(shake, 0)
        _siachen_bg(ctx, t, storm=0.2)
        # Enemy snow bunker on right
        ctx.set_source_rgb(*hexc("#4A5568"))
        ctx.rectangle(710, 980, 260, 160)
        ctx.fill()
        ctx.set_source_rgb(*hexc("#1A202C"))
        ctx.rectangle(740, 1020, 120, 35)
        ctx.fill()
        # Bullet streak
        bx = lerp(120, 760, clamp(t / max(b["b"], 0.1)))
        ctx.set_source_rgb(*GOLD)
        ctx.set_line_width(10)
        ctx.move_to(bx - 160, 1036)
        ctx.line_to(bx, 1036)
        ctx.stroke()
        if u > 0:
            ctx.set_source_rgba(1.0, 0.45, 0.15, 0.85 * (1.0 - u * 0.5))
            ctx.arc(760, 1036, 40 + u * 160, 0, math.tau)
            ctx.fill()
        tag(ctx, ".338 LAPUA MAGNUM", 540, 480, RED, 1.0, size=44)
        ctx.restore()


class Debate(Cued):
    def beats(self, d):
        return {"j": self.cue("BEHTAR", d * 0.50)}

    def events(self, d):
        return [(self.beats(d)["j"], "tick")]

    def draw(self, ctx, t, d):
        _siachen_bg(ctx, t, storm=0.1)
        _sako_rifle(ctx, 540, 740, 1.35, rot=-0.06)
        tag(ctx, "SAKO TRG-42  VS  BERETTA", 540, 1060, GREEN, 1.0, size=42)


SCENES = [Hook, Cold, Sako, Impact, Debate]
SCENE_CLASSES = {"hook": Hook, "cold": Cold, "sako": Sako, "impact": Impact, "debate": Debate}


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
        "Siachen Mein -50C Par Chalne Wali Sako TRG-42 Sniper Rifle #shorts",
        "Indian Army Ki Sabse Khatarnak Sniper Rifle: Sako TRG-42 #shorts",
        "1.5 KM Door Se Sateek Waar: Sako TRG-42 vs Beretta #shorts",
    ],
    "title": "Siachen Mein -50C Par Chalne Wali Sako TRG-42 Sniper Rifle #shorts",
    "thumb_text": "SIACHEN SNIPER",
    "queries": ["sako trg 42 indian army", "indian army siachen sniper", "338 lapua magnum india"],
    "description": (
        "Siachen Glacier ke -50 degree C mein jahan aam bandookein jaam ho jaati hain, wahan Indian Army ke snipers "
        "Finland ki Sako TRG-42 (.338 Lapua Magnum) use karte hain jiski range 1,500 meter se zyada hai!\n\n"
        "Aapko kaunsi sniper rifle zyada pasand hai — Sako TRG-42 ya Beretta Scorpio? Comment mein likho!\n\n"
        "#Shorts #SakoTRG42 #IndianArmy #Siachen #RealityShift"
    ),
    "tags": [
        "sako trg 42", "indian army sniper", "siachen glacier", "338 lapua magnum",
        "indian army weapons", "reality shift", "defense shorts",
    ],
    "hashtags": ["#Shorts", "#IndianArmy", "#SakoTRG42"],
    "pinned_comment": "Siachen ke -50C mein Sako TRG-42 vs Beretta Scorpio TGT — Indian Army ke liye kaunsi sniper best hai? 👇",
}


def thumbnail(ctx):
    _siachen_bg(ctx, 0.5, storm=0.3)
    _snow_sniper(ctx, 430, 1250, 1.35, 0.5)
    text(ctx, "SIACHEN", 540, 240, 128, SONAR, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "SNIPER", 540, 390, 134, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    tag(ctx, "SAKO TRG-42 (-50C)", 540, 540, RED, 1.0, size=42)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, INK, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.sako_trg42_siachen")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
