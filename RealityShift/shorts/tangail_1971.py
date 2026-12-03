"""Reality Shift Short: Tangail Airdrop 1971 — 700 Indian Paratroopers Behind Enemy Lines (~22.6s, 4 scenes).

Verified facts (1971 Liberation War):
- 11 December 1971: ~700-750 paratroopers of 2nd Battalion, The Parachute Regiment (2 PARA) of the Indian Army
  airdropped near Tangail (Poongli Bridge over the Louhajang River) from IAF C-119, AN-12 and Caribou aircraft.
- Operating behind enemy lines without heavy armour support, 2 PARA captured the Poongli Bridge and blocked the
  retreat of the Pakistani 93rd Brigade towards Dhaka, becoming the first Indian battalion to enter Dhaka on 16 Dec 1971.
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
from shorts.thiruparankundram import draw_face

TOPIC = "TANGAIL AIRDROP 1971 2 PARA 700 INDIAN PARATROOPERS POONGLI BRIDGE"
OUTPUTS = {"edge": "tangail_1971_short.mp4", "files": "tangail_1971_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "khaki", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 106
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 30.0

PAL = lego.PALETTES["khaki"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
CYAN = hexc("#5FD3FF")
OLIVE = hexc("#5A6840")
OLIVE_D = hexc("#3A4528")
STEEL = hexc("#94A3B8")
SKIN = hexc("#C68B59")
WATER = hexc("#1E4E68")
WHITE = (1.0, 1.0, 1.0)
GROUND_Y = 1080

SOURCES = [
    "Indian Army / Ministry of Defence Archives: Tangail Airdrop (11 Dec 1971) — 2 PARA Battalion Group airborne "
    "assault on Poongli Bridge during the 1971 Bangladesh Liberation War.",
    "Bharat Rakshak / History of 2 PARA: ~700 paratroopers dropped behind enemy lines to cut off Pakistani 93rd Brigade "
    "retreat towards Dhaka.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "Night sky over Tangail: IAF transport aircraft flies past moon as paratroopers leap into the dark",
        "vo": [("hook", [("रजाई में बैठकर रील घिसने वालो", "RAJAI MEIN BAITHKAR REEL GHISNE WALO"),
                         ("तुम्हारी पूरी अक्ल भी", "TUMHARI POORI AKL BHI"),
                         ("इन जवानों के एक कदम बराबर नहीं।", "IN JAWANON KE EK KADAM BARABAR NAHI.")])],
    },
    {
        "key": "drop",
        "accent": GOLD,
        "text": "",
        "visual": "Multiple paratroopers descend under open canopies amid anti-aircraft tracer streaks",
        "vo": [("build", [("इकहत्तर में सात सौ भारतीय जवान", "IKHATTAR MEIN SAAT SAU BHARTIYA JAWAN"),
                          ("बिना मदद के", "BINA MADAD KE"),
                          ("दुश्मन के बीच कूद पड़े।", "DUSHMAN KE BEECH KOOD PADE.")])],
    },
    {
        "key": "bridge",
        "accent": SAFFRON,
        "text": "",
        "visual": "Poongli Bridge over Louhajang river at night: Indian paratroopers flank and lock down the bridge",
        "vo": [("tell", [("तुम तो अंधेरे से डरते हो", "TUM TO ANDHERE SE DARTE HO"),
                         ("पर उन्होंने अकेले दम पर", "PAR UNHONE AKELE DAM PAR"),
                         ("पूरा पुल घेर लिया।", "POORA PUL GHER LIYA.")])],
    },
    {
        "key": "verdict",
        "accent": CYAN,
        "text": "",
        "visual": "Heroic paratrooper stands firm on captured bridge at dawn with FIGHT OR RUN debate prompt",
        "vo": [("punch", [("अब शर्म बची है तो बताओ", "AB SHARM BACHI HAI TO BATAO"),
                          ("तुम होते तो लड़ते", "TUM HOTE TO LADTE"),
                          ("या दुम दबाकर भाग जाते।", "YA DUM DABAAKAR BHAAG JAATE.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]

HOT = {
    "REEL": RED, "JAWANON": SAFFRON, "BARABAR": GOLD, "IKHATTAR": GOLD, "SAAT": SAFFRON,
    "BHARTIYA": SAFFRON, "DUSHMAN": RED, "KOOD": GOLD, "ANDHERE": CYAN, "AKELE": GOLD,
    "PUL": SAFFRON, "GHER": RED, "SHARM": RED, "LADTE": SAFFRON, "BHAAG": RED,
}


# ============================================================ environments & props

def night_sky(ctx, t, dawn=0.0):
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    if dawn > 0.5:
        g.add_color_stop_rgba(0.0, *hexc("#0B1626"), 1.0)
        g.add_color_stop_rgba(0.55, *hexc("#223B58"), 1.0)
        g.add_color_stop_rgba(1.0, *hexc("#C46D3B"), 1.0)
    else:
        g.add_color_stop_rgba(0.0, *hexc("#050914"), 1.0)
        g.add_color_stop_rgba(0.6, *hexc("#0D1B2E"), 1.0)
        g.add_color_stop_rgba(1.0, *hexc("#1B2D3E"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, GROUND_Y)
    ctx.fill()

    # Moon
    mx, my = 860, 270
    rgba(ctx, GOLD if dawn > 0.5 else (0.92, 0.95, 1.0), 0.14)
    ctx.arc(mx, my, 95, 0, math.tau)
    ctx.fill()
    rgba(ctx, (0.95, 0.97, 1.0), 0.9)
    ctx.arc(mx, my, 46, 0, math.tau)
    ctx.fill()

    # Stars
    for i in range(28):
        sx = (i * 197 + 43) % W
        sy = 70 + (i * 113) % 520
        tw = 0.35 + 0.55 * abs(math.sin(t * 2.1 + i))
        rgba(ctx, WHITE, tw * (1.0 - 0.5 * dawn))
        ctx.arc(sx, sy, 2.0 + (i % 2), 0, math.tau)
        ctx.fill()


def transport_plane(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Fuselage
    rgba(ctx, hexc("#4A5568"), 1.0)
    ctx.move_to(-130, -14)
    ctx.line_to(90, -18)
    ctx.line_to(130, 0)
    ctx.line_to(90, 18)
    ctx.line_to(-110, 14)
    ctx.close_path()
    ctx.fill()
    # Tail fin
    ctx.move_to(-125, -12)
    ctx.line_to(-150, -56)
    ctx.line_to(-112, -56)
    ctx.line_to(-92, -14)
    ctx.close_path()
    ctx.fill()
    # Wing
    rgba(ctx, hexc("#64748B"), 1.0)
    ctx.move_to(-25, -4)
    ctx.line_to(30, -4)
    ctx.line_to(-15, 58)
    ctx.line_to(-52, 58)
    ctx.close_path()
    ctx.fill()
    # IAF roundel hint
    rgba(ctx, SAFFRON, 0.9)
    ctx.arc(-40, 0, 7, 0, math.tau)
    ctx.fill()
    rgba(ctx, INDIA_GREEN, 0.9)
    ctx.arc(-40, 0, 3, 0, math.tau)
    ctx.fill()
    ctx.restore()


def paratrooper(ctx, x, y, s=1.0, sway=0.0, canopy=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sway)
    ctx.scale(s, s)

    if canopy:
        # Canopy dome
        rgba(ctx, hexc("#CBD5E1"), 0.95)
        ctx.arc(0, -110, 62, math.pi, 0)
        ctx.close_path()
        ctx.fill()
        # Canopy panels
        rgba(ctx, OLIVE, 0.55)
        ctx.arc(0, -110, 62, math.pi + 0.6, -0.6)
        ctx.line_to(0, -110)
        ctx.close_path()
        ctx.fill()
        # Suspension lines
        rgba(ctx, STEEL, 0.75)
        ctx.set_line_width(1.6)
        for lx in (-54, -22, 22, 54):
            ctx.move_to(lx, -110)
            ctx.line_to(0, -32)
            ctx.stroke()

    # Soldier silhouette / gear
    rgba(ctx, OLIVE_D, 1.0)
    rrect(ctx, -11, -34, 22, 34, 5)
    ctx.fill()
    # Helmet
    rgba(ctx, OLIVE, 1.0)
    ctx.arc(0, -44, 11, 0, math.tau)
    ctx.fill()
    # Legs
    rgba(ctx, hexc("#28301C"), 1.0)
    ctx.set_line_width(7)
    ctx.move_to(-5, 0)
    ctx.line_to(-8, 26)
    ctx.move_to(5, 0)
    ctx.line_to(9, 24)
    ctx.stroke()
    # Rifle slung
    rgba(ctx, hexc("#1E293B"), 1.0)
    ctx.set_line_width(4)
    ctx.move_to(-14, -24)
    ctx.line_to(18, -6)
    ctx.stroke()

    ctx.restore()


def jawan_ground(ctx, x, y, s=1.0, t=0.0, flip=False, aim=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)

    # Boots & legs
    rgba(ctx, hexc("#1F2617"), 1.0)
    ctx.set_line_width(14)
    ctx.move_to(-14, -68)
    ctx.line_to(-20, 0)
    ctx.move_to(14, -68)
    ctx.line_to(22, 0)
    ctx.stroke()

    # Torso
    rgba(ctx, OLIVE, 1.0)
    rrect(ctx, -24, -142, 48, 78, 10)
    ctx.fill()
    # Collar & shoulder epaulets
    rgba(ctx, OLIVE_D, 1.0)
    ctx.move_to(-14, -142)
    ctx.line_to(0, -124)
    ctx.line_to(14, -142)
    ctx.close_path()
    ctx.fill()
    rrect(ctx, -26, -142, 14, 7, 3)
    ctx.fill()
    rrect(ctx, 12, -142, 14, 7, 3)
    ctx.fill()
    # Webbing belt
    rgba(ctx, hexc("#2D371F"), 1.0)
    ctx.rectangle(-24, -84, 48, 10)
    ctx.fill()

    # Expressive realistic face with confident smile + moustache
    draw_face(ctx, 0, -166, 22, SKIN, t, mood="calm", stubble=True, moustache=True)

    # Maroon Para Beret + Golden Para Wing badge
    rgba(ctx, hexc("#6B1D2F"), 1.0)
    ctx.arc(-2, -181, 23, math.pi * 0.92, math.tau * 1.03)
    ctx.close_path()
    ctx.fill()
    rgba(ctx, GOLD, 0.95)
    ctx.arc(8, -186, 4.5, 0, math.tau)
    ctx.fill()

    # Rifle
    if aim:
        rgba(ctx, hexc("#1E293B"), 1.0)
        ctx.set_line_width(7)
        ctx.move_to(-10, -124)
        ctx.line_to(62, -132)
        ctx.stroke()
        # Muzzle glint
        if math.sin(t * 14) > 0.65:
            rgba(ctx, GOLD, 0.85)
            ctx.arc(68, -133, 8, 0, math.tau)
            ctx.fill()

    ctx.restore()


def poongli_bridge(ctx, t, secured=False):
    # River water
    g = cairo.LinearGradient(0, 820, 0, GROUND_Y)
    g.add_color_stop_rgba(0.0, *WATER, 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#0B2030"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, 820, W, GROUND_Y - 820)
    ctx.fill()

    # Water ripples
    rgba(ctx, CYAN, 0.16)
    ctx.set_line_width(2.5)
    for i in range(10):
        rx = (i * 130 + t * 25) % (W + 100) - 50
        ry = 855 + (i % 4) * 48
        ctx.move_to(rx, ry)
        ctx.line_to(rx + 65, ry)
        ctx.stroke()

    # Steel truss bridge span
    rgba(ctx, hexc("#334155"), 1.0)
    ctx.rectangle(0, 740, W, 38)
    ctx.fill()
    rgba(ctx, hexc("#475569"), 1.0)
    ctx.set_line_width(7)
    for bx in range(0, W + 1, 180):
        ctx.move_to(bx, 740)
        ctx.line_to(bx + 90, 625)
        ctx.line_to(bx + 180, 740)
        ctx.stroke()
    ctx.move_to(0, 625)
    ctx.line_to(W, 625)
    ctx.stroke()

    # Bridge piers
    rgba(ctx, hexc("#1E293B"), 1.0)
    for px in (250, 790):
        ctx.rectangle(px, 778, 44, GROUND_Y - 778)
        ctx.fill()

    if secured:
        rgba(ctx, SAFFRON, 0.25)
        ctx.rectangle(0, 736, W, 8)
        ctx.fill()


# ============================================================ scenes

class Hook(Cued):
    def events(self, d):
        return [(0.05, "boom", 0.6)]

    def draw(self, ctx, t, d):
        night_sky(ctx, t)
        # Distant hills
        rgba(ctx, hexc("#0D1824"), 1.0)
        ctx.move_to(0, GROUND_Y)
        ctx.line_to(0, 910)
        ctx.line_to(340, 860)
        ctx.line_to(720, 900)
        ctx.line_to(W, 850)
        ctx.line_to(W, GROUND_Y)
        ctx.close_path()
        ctx.fill()

        # Plane flying across
        px = 180 + (t / max(d, 0.1)) * 680
        transport_plane(ctx, px, 350, 1.35)

        # Paratroopers jumping out behind plane
        for i in range(4):
            dt = max(0.0, t - i * 0.28)
            jx = px - 90 - i * 65
            jy = 410 + dt * 115
            paratrooper(ctx, jx, jy, 0.72, sway=0.08 * math.sin(t * 3 + i), canopy=(dt > 0.35))

        # Bold top telemetry stamp
        rrect(ctx, 250, 190, 580, 74, 14)
        rgba(ctx, RED, 0.92)
        ctx.fill()
        text(ctx, "1971: 700 PARA JUMP", 540, 240, 40, WHITE, font=CAPTION_FONT, bold=False)


class Drop(Cued):
    def events(self, d):
        return [(0.15, "thud", 0.5)]

    def draw(self, ctx, t, d):
        night_sky(ctx, t)
        # Anti-aircraft tracer streaks from ground
        rgba(ctx, RED, 0.75)
        ctx.set_line_width(4)
        for i in range(5):
            bx = 160 + i * 200
            prog = (t * 1.4 + i * 0.23) % 1.0
            tx = bx + prog * 180
            ty = GROUND_Y - prog * 750
            ctx.move_to(tx - 35, ty + 145)
            ctx.line_to(tx, ty)
            ctx.stroke()

        # Formation of paratroopers descending
        coords = [(230, 360), (470, 290), (720, 380), (350, 560), (620, 520), (860, 490)]
        for idx, (cx, cy) in enumerate(coords):
            yy = cy + t * 55 + math.sin(t * 2 + idx) * 12
            paratrooper(ctx, cx, yy, 0.85, sway=0.1 * math.sin(t * 2.5 + idx), canopy=True)

        # Ground silhouette
        rgba(ctx, hexc("#0A1219"), 1.0)
        ctx.rectangle(0, 960, W, GROUND_Y - 960)
        ctx.fill()

        rrect(ctx, 270, 190, 540, 72, 14)
        rgba(ctx, hexc("#111927"), 0.88)
        ctx.fill()
        text(ctx, "ZERO BACKUP • BEHIND LINES", 540, 238, 34, GOLD, font=CAPTION_FONT, bold=False)


class Bridge(Cued):
    def events(self, d):
        return [(0.1, "boom", 0.55)]

    def draw(self, ctx, t, d):
        night_sky(ctx, t)
        poongli_bridge(ctx, t, secured=True)

        # Indian paratroopers locking down both ends of the bridge
        jawan_ground(ctx, 210, 742, 0.95, t, flip=False, aim=True)
        jawan_ground(ctx, 430, 742, 0.92, t, flip=False, aim=True)
        jawan_ground(ctx, 860, 742, 0.95, t, flip=True, aim=True)

        # Enemy convoy headlight beam stopped at right edge
        rgba(ctx, GOLD, 0.22)
        ctx.move_to(W, 690)
        ctx.line_to(890, 650)
        ctx.line_to(890, 740)
        ctx.close_path()
        ctx.fill()

        rrect(ctx, 260, 190, 560, 74, 14)
        rgba(ctx, SAFFRON, 0.92)
        ctx.fill()
        text(ctx, "POONGLI BRIDGE CAPTURED", 540, 240, 38, hexc("#0B111A"), font=CAPTION_FONT, bold=False)


class Verdict(Cued):
    def events(self, d):
        return [(0.1, "thud", 0.6)]

    def draw(self, ctx, t, d):
        night_sky(ctx, t, dawn=1.0)
        poongli_bridge(ctx, t, secured=True)

        # Heroic paratrooper in foreground
        jawan_ground(ctx, 540, 742, 1.25, t, flip=False, aim=False)

        # Debate badge
        rrect(ctx, 240, 240, 600, 96, 18)
        rgba(ctx, hexc("#0E1726"), 0.92)
        ctx.fill()
        rgba(ctx, CYAN, 0.9)
        ctx.set_line_width(3)
        ctx.stroke()
        text(ctx, "LADTE YA BHAAG JAATE?", 540, 302, 42, WHITE, font=CAPTION_FONT, bold=False)


SCENE_CLASSES = {"hook": Hook, "drop": Drop, "bridge": Bridge, "verdict": Verdict}

UPLOAD = {
    "titles": [
        "1971 Tangail Airdrop: 700 Jawano Ne Bina Madad Dushman Ko Ghutno Par Laaya #shorts",
        "Reel Ghisne Walo Ye Dekho: 1971 Mein 700 Para Commandos Ka Woh Mission! #shorts",
        "Tangail 1971: Tum Hote To Ladte Ya Bhaag Jaate? #shorts",
    ],
    "thumb_text": "700 VS ARMY",
    "queries": [
        "tangail airdrop 1971 indian army",
        "2 para tangail 1971 poongli bridge",
        "1971 war paratroopers dhaka",
    ],
    "description": (
        "11 December 1971 ko Bangladesh Liberation War ke dauran 2 PARA ke lagbhag 700 Bhartiya paratroopers "
        "dushman ki seema ke peeche Tangail ke Poongli Bridge par utre — aur bina bhaari madad ke poora pul "
        "gherkar Pakistani 93rd Brigade ka rasta rok diya.\n\n"
        "Sources:\n"
        "- Indian Army / MoD Archives (1971 Tangail Airdrop)\n"
        "- History of 2nd Battalion, The Parachute Regiment\n\n"
        "#Shorts #1971War #IndianArmy #TangailAirdrop #RealityShift"
    ),
    "tags": [
        "tangail airdrop 1971", "2 para indian army", "1971 war facts", "poongli bridge 1971",
        "indian paratroopers", "reality shift", "defence shorts",
    ],
    "hashtags": ["#Shorts", "#1971War", "#IndianArmy", "#RealityShift"],
    "pinned_comment": (
        "Sach batana — bina backup ke raat ke andhere mein dushman ke beech koodna pade, to tum ladte ya bhaag "
        "jaate? Apna jawab comments mein likho!"
    ),
}


def thumbnail(ctx):
    rgba(ctx, hexc("#070C14"), 1.0)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    night_sky(ctx, 0.5, dawn=0.4)
    poongli_bridge(ctx, 0.5, secured=True)
    # Dark river/ground extension below GROUND_Y so there is zero transparency
    g = cairo.LinearGradient(0, GROUND_Y, 0, H)
    g.add_color_stop_rgba(0.0, *hexc("#0B2030"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#050911"), 1.0)
    ctx.set_source(g)
    ctx.rectangle(0, GROUND_Y, W, H - GROUND_Y)
    ctx.fill()
    paratrooper(ctx, 250, 470, 1.1, sway=-0.08, canopy=True)
    paratrooper(ctx, 830, 440, 1.0, sway=0.08, canopy=True)
    jawan_ground(ctx, 540, 742, 1.4, 0.5, flip=False, aim=True)
    text(ctx, "700 JAWAN", 540, 210, 120, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "TANGAIL 1971", 540, 330, 86, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "LADTE YA BHAAG JAATE?", 540, 1380, 62, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, PAL["ui"], a=0.85)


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
    story = importlib.import_module("shorts.tangail_1971")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    total = sum(s["dur"] for s in engine.SCENES)
    write_alignment(final)
    upload_kit.build(story, final, total)
    if total > MAX_SECONDS:
        raise SystemExit(f"[length] {total:.1f}s is over the {MAX_SECONDS:.0f}s lock")


if __name__ == "__main__":
    main()
