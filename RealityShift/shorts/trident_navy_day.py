"""Reality Shift Short - "4 Dec 1971: Khaibar ne missile ko vimaan samjha" (Operation Trident, new angle, ~22s).

Usage:
  python make.py trident_navy_day --kiki-export
  python make.py trident_navy_day --check
  python make.py trident_navy_day --preview
  python make.py trident_navy_day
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
from shorts.kusha_sudarshan_chakra import (arc_pts, burst, jawan, missile_trail, room_bg, scroller, split_divider)
from shorts.op_trident import destroyer_ship, missile_boat, oil_tanks

TOPIC = "OPERATION TRIDENT 1971 KHAIBAR MISTOOK MISSILE FOR PLANE NAVY DAY"
OUTPUTS = {"edge": "trident_navy_day_short.mp4", "files": "trident_navy_day_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "shutter", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 120
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["glacier"]
HI = PAL["hi"]
RED = PAL["alert"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
GREEN = hexc("#3DDC84")
SKY = hexc("#5FD3FF")
GOLD = hexc("#FFD166")
FIRE = hexc("#FF6A1A")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "Indian Navy history, Operation Trident (night of 4-5 Dec 1971): OSA-class missile boats INS Nipat, Nirghat and "
    "Veer, with INS Kiltan and Katchall, attacked Karachi; PNS Khaibar, PNS Muhafiz and MV Venus Challenger sank, "
    "Keamari oil tanks were set on fire; no Indian loss.",
    "Accounts of the attack (Bharat Rakshak / Indian Navy): Khaibar's crew took the incoming Styx missile for an "
    "aircraft and fired anti-aircraft guns at it.",
    "4 December is celebrated as Navy Day in India in memory of Operation Trident.",
]

SPEC = [
    {
        "key": "kaanp",
        "accent": RED,
        "text": "4 DEC 1971",
        "visual": "Night sea: Indian officer with binoculars on a deck, missile boats speed to a Karachi horizon "
                  "that flashes and shakes on KAANP",
        "vo": [("hook", [
            ("रील घिसने वालो,", "REEL GHISNE WALO,"),
            ("चार दिसंबर की रात", "4 DECEMBER KI RAAT"),
            ("कराची कांप उठा।", "KARACHI KAANP UTHA."),
        ])],
    },
    {
        "key": "vimaan",
        "accent": GOLD,
        "text": "KHAIBAR CONFUSED",
        "visual": "PNS Khaibar crew panics and fires tracers at the empty sky while the missile skims in low",
        "vo": [("build", [
            ("भारत की छोटी", "BHARAT KI CHHOTI"),
            ("मिसाइल नावें पहुंचीं,", "MISSILE NAAVEIN PAHUNCHI,"),
            ("तो खैबर ने मिसाइल को", "TO KHAIBAR NE MISSILE KO"),
            ("विमान समझ लिया।", "VIMAAN SAMAJH LIYA."),
        ])],
    },
    {
        "key": "doob",
        "accent": SKY,
        "text": "KHAIBAR DOOBA",
        "visual": "Split: a scroller asleep in a quilt (top) vs Khaibar hit, tilting and sinking (bottom) on DOOB",
        "vo": [("tell", [
            ("तुम्हारी तरह वो भी", "TUMHARI TARAH WO BHI"),
            ("खतरा नहीं समझा,", "KHATRA NAHI SAMJHA,"),
            ("और डूब गया।", "AUR DOOB GAYA."),
        ])],
    },
    {
        "key": "tanks",
        "accent": SAFFRON,
        "text": "KARACHI ON FIRE",
        "visual": "Karachi Keamari oil tanks burst into flames on JAL, two more ships sink in the harbour",
        "vo": [("punch", [
            ("फिर दो जहाज और डूबे,", "PHIR DO JAHAZ AUR DOOBE,"),
            ("और कराची के तेल टैंक", "AUR KARACHI KE TEL TANK"),
            ("जल उठे।", "JAL UTHE."),
        ])],
    },
    {
        "key": "kharonch",
        "accent": GREEN,
        "text": "ZERO LOSS",
        "visual": "Dawn: three Indian missile boats return untouched, sailors cheer, officer salutes on KHARONCH",
        "vo": [("punch", [
            ("और भारत की", "AUR BHARAT KI"),
            ("एक भी नाव को,", "EK BHI NAAV KO,"),
            ("खरोंच तक नहीं आई।", "KHARONCH TAK NAHI AAYI."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "REEL": RED, "DECEMBER": GOLD, "KARACHI": RED, "KAANP": RED, "MISSILE": SAFFRON, "KHAIBAR": RED,
    "VIMAAN": GOLD, "KHATRA": RED, "DOOB": SKY, "DOOBE": SKY, "JAL": SAFFRON, "NAAV": GREEN, "KHARONCH": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


def sea_night(ctx, t, fire=0.0, dawn=0.0, horizon=820):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    top = (0.02 + 0.10 * dawn, 0.04 + 0.12 * dawn, 0.09 + 0.20 * dawn)
    low = (0.10 + 0.70 * dawn, 0.16 + 0.35 * dawn, 0.28 + 0.05 * dawn)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(1, *low)
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, horizon + 160)
    ctx.fill()
    if dawn < 0.5:
        for i in range(45):
            circle(ctx, rnd(i, 3.1) * W, 160 + rnd(i, 7.7) * 520, 1.5 + rnd(i, 1.9) * 1.5, WHITE,
                   0.3 + 0.4 * abs(math.sin(t * 1.3 + i)))
    else:
        glow(ctx, 260, horizon, 300, GOLD, 0.6 * dawn)
        circle(ctx, 260, horizon - 10, 70, hexc("#FFE6A0"), 0.9 * dawn)
    if fire > 0:
        glow(ctx, 800, horizon, 420, FIRE, 0.6 * fire)
    # Karachi skyline on the right horizon
    ctx.set_source_rgb(0.04 + 0.1 * dawn, 0.05 + 0.08 * dawn, 0.08 + 0.06 * dawn)
    x = 560
    while x < W + 80:
        bw = 30 + 40 * rnd(x, 2.2)
        bh = 30 + 90 * rnd(x, 5.4)
        ctx.rectangle(x, horizon - bh, bw, bh + 4)
        x += bw + 6
    ctx.fill()
    g2 = cairo.LinearGradient(0, horizon, 0, H)
    g2.add_color_stop_rgb(0, 0.05 + 0.2 * dawn, 0.12 + 0.18 * dawn, 0.22 + 0.15 * dawn)
    g2.add_color_stop_rgb(1, 0.01, 0.03, 0.07)
    ctx.set_source(g2)
    ctx.rectangle(-80, horizon, W + 160, H)
    ctx.fill()
    for k in range(10):
        wy = horizon + 30 + k * 60
        line(ctx, [(-80, wy + 8 * math.sin(t * 2.5 + k)), (W + 80, wy - 8 * math.sin(t * 2.5 + k))], SKY, 2.5, 0.15)


def deck(ctx, y=1160):
    """Foreground deck rail of an Indian ship."""
    rrect(ctx, -80, y - 40, W + 160, 300, 0)
    rgba(ctx, hexc("#4A5866"))
    ctx.fill()
    line(ctx, [(-80, y - 150), (W + 80, y - 150)], hexc("#B8C4CF"), 6)
    for x in range(-40, W + 80, 110):
        line(ctx, [(x, y - 150), (x, y - 40)], hexc("#B8C4CF"), 5)


def aa_gun(ctx, x, y, s, t, firing=0.0):
    """Twin anti-aircraft gun pointing up-left, tracers stream into the empty sky while firing > 0."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -40, -30, 80, 40, 10)
    rgba(ctx, hexc("#3A4450"))
    ctx.fill()
    ctx.save()
    ctx.rotate(-2.0)
    for k in (-8, 8):
        rrect(ctx, 0, k - 4, 120, 8, 3)
        rgba(ctx, hexc("#232A32"))
        ctx.fill()
    ctx.restore()
    ctx.restore()
    if firing > 0:
        ang = -2.0
        for i in range(7):
            u = ((t * 2.4 + i / 7) % 1.0)
            d0 = 130 * s + u * 700
            px, py = x + d0 * math.cos(ang), y + d0 * math.sin(ang)
            line(ctx, [(px, py), (px + 50 * math.cos(ang), py + 50 * math.sin(ang))], GOLD, 6, 0.9 * (1 - u))


class Kaanp(Cued):
    def beats(self, d):
        return {"k": self.cue("KAANP", d * 0.72)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["k"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = t - b["k"]
        shake = math.sin(t * 48) * 12 * math.exp(-u * 4.5) if u > 0 else 0.0
        ctx.save()
        ctx.translate(shake, 0)
        sea_night(ctx, t, fire=clamp(u / 0.4) if u > 0 else 0.0)
        for k, (bx, by, s) in enumerate(((200, 880, 0.45), (430, 905, 0.55), (90, 940, 0.62))):
            missile_boat(ctx, bx + 120 * t / d * (1 + k * 0.2), by, s, t + k)
        if u > -1.3:
            pts = arc_pts(480, 880, 820, 790, 120)
            missile_trail(ctx, pts, clamp((u + 1.3) / 1.3), FIRE, 8)
        burst(ctx, 820, 790, u, 180)
        deck(ctx)
        jawan(ctx, 300, 1180, 0.78, t, "binocs", kit="navy")
        jawan(ctx, 780, 1180, 0.74, t, "point" if u > 0 else "stand", kit="navy", flip=True)
        ctx.restore()


class Vimaan(Cued):
    def beats(self, d):
        return {"v": self.cue("VIMAAN", d * 0.7)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["v"], "alarm")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sea_night(ctx, t, horizon=760)
        destroyer_ship(ctx, 720, 1010, 1.7)
        firing = 1.0 if t > b["v"] - 0.3 else 0.0
        aa_gun(ctx, 560, 940, 1.3, t, firing)
        jawan(ctx, 900, 962, 0.55, t, "panic", kit="enemy")
        jawan(ctx, 420, 962, 0.55, t, "point" if firing else "stand", kit="enemy")
        # the missile skims in low from the left, nose to the ship
        pts = [(-60, 960), (140, 965), (300, 970)]
        missile_trail(ctx, pts, clamp(t / d * 1.1), FIRE, 9)


class Doob(Cued):
    def beats(self, d):
        return {"doob": self.cue("DOOB", d * 0.75)}

    def events(self, d):
        return [(0.1, "pop"), (self.beats(d)["doob"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ctx.set_source_rgb(0.02, 0.03, 0.06)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        # top: bedroom, he sleeps through it
        room_bg(ctx, -80, 150, W + 80, 640)
        ctx.save()
        ctx.rectangle(-80, 150, W + 160, 490)
        ctx.clip()
        scroller(ctx, 540, 680, 0.85, t, "sleep")
        ctx.restore()
        # bottom: Khaibar hit and sinking
        ctx.save()
        ctx.rectangle(-80, 640, W + 160, 540)
        ctx.clip()
        sea_night(ctx, t, fire=0.5, horizon=760)
        hit = clamp((t - b["doob"] + 1.0) / 1.8)
        destroyer_ship(ctx, 540, 960, 1.05, hit=hit)
        burst(ctx, 540, 900, t - b["doob"] + 1.0, 120)
        ctx.restore()
        split_divider(ctx, 640, SKY)


class Tanks(Cued):
    def beats(self, d):
        return {"doobe": self.cue("DOOBE", 0.3), "jal": self.cue("JAL", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(b["doobe"], "boom"), (b["jal"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = t - b["jal"]
        sea_night(ctx, t, fire=clamp(0.3 + u), horizon=880)
        fire = clamp((u + 0.2) / 0.6)
        oil_tanks(ctx, 330, 860, 1.25, t, fire=fire)
        burst(ctx, 590, 780, u, 220)
        for k, (sx, sy, s) in enumerate(((230, 1050, 0.7), (760, 1090, 0.8))):
            sink = clamp((t - b["doobe"] - 0.3 * k) / 2.5)
            destroyer_ship(ctx, sx, sy, s, hit=sink)
        for i in range(14):  # smoke columns
            sx = 380 + (i % 4) * 140
            sy = 640 - ((t * 60 + i * 47) % 380)
            circle(ctx, sx + 30 * math.sin(t + i), sy, 40 + i % 3 * 14, (0.12, 0.10, 0.10), 0.35 * fire)


class Kharonch(Cued):
    def beats(self, d):
        return {"k": self.cue("KHARONCH", d * 0.7)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = clamp((t - b["k"]) / 0.6)
        sea_night(ctx, t, dawn=1.0, horizon=820)
        for k, (bx, by, s) in enumerate(((620, 860, 0.5), (820, 890, 0.62), (430, 930, 0.72))):
            missile_boat(ctx, bx - 90 * t / d, by, s, t + k)
            glow(ctx, bx - 90 * t / d, by - 40, 150, GOLD, 0.35 * u)
        deck(ctx)
        cheer = t > b["k"] - 0.4
        jawan(ctx, 200, 1180, 0.74, t, "cheer" if cheer else "stand", kit="navy")
        jawan(ctx, 420, 1180, 0.78, t, "salute", kit="navy")
        jawan(ctx, 660, 1180, 0.74, t, "cheer" if cheer else "point", kit="navy", flip=True)
        jawan(ctx, 880, 1180, 0.72, t, "cheer" if cheer else "stand", kit="navy", flip=True)
        # loop: last 0.45 s cross-fades into the hook's first frame
        if t > d - 0.45:
            ctx.push_group()
            Kaanp().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.45)) / 0.45))


SCENES = [Kaanp, Vimaan, Doob, Tanks, Kharonch]
SCENE_CLASSES = {"kaanp": Kaanp, "vimaan": Vimaan, "doob": Doob, "tanks": Tanks, "kharonch": Kharonch}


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
        "1971: Pakistan Ne Missile Ko Plane Samjha... Karachi Jal Utha #shorts",
        "Operation Trident: 4 December Navy Day Kyun Hai? #shorts",
        "Karachi Kaanp Utha, Bharat Ki Ek Bhi Naav Ko Kharonch Nahi #shorts",
    ],
    "title": "1971: Pakistan Ne Missile Ko Plane Samjha... Karachi Jal Utha #shorts",
    "thumb_text": "MISSILE KO PLANE SAMJHA",
    "queries": ["operation trident 1971", "navy day 4 december", "pns khaibar sinking"],
    "description": (
        "4-5 December 1971 ki raat Operation Trident: Bharat ki chhoti OSA missile boats (Nipat, Nirghat, Veer) "
        "Karachi pahunchi. PNS Khaibar ke crew ne aati hui Styx missile ko hawai jahaz samjha aur anti-aircraft "
        "guns chalayi - aur Khaibar doob gaya. Phir PNS Muhafiz aur Venus Challenger bhi doobe, Karachi ke tel "
        "tank jal uthe. Bharat ki ek bhi naav ko kharonch nahi aayi - isi liye 4 December Navy Day hai.\n\n"
        "Sabse bada hero kaun: missile boat ya unka plan? Comment mein likho.\n\n"
        "#Shorts #OperationTrident #NavyDay #IndianNavy #RealityShift"
    ),
    "tags": [
        "operation trident", "operation trident 1971", "navy day", "indian navy 1971", "pns khaibar",
        "karachi attack 1971", "reality shift", "indian history shorts",
    ],
    "hashtags": ["#Shorts", "#OperationTrident", "#NavyDay"],
    "pinned_comment": "Debate: Operation Trident ki jeet kiski thi - chhoti missile boats ki hit, ya Pakistan ki "
                      "galti (missile ko plane samajhna)? Ek shabd: HIT ya GALTI 👇",
}


def thumbnail(ctx):
    sea_night(ctx, 0.5, fire=1.0, horizon=1000)
    oil_tanks(ctx, 560, 1010, 1.2, 0.5, fire=1.0)
    destroyer_ship(ctx, 330, 1250, 1.1)
    aa_gun(ctx, 270, 1150, 1.1, 0.3, 1.0)
    missile_trail(ctx, [(-60, 1200), (60, 1210), (160, 1215)], 1.0, FIRE, 10)
    text(ctx, "MISSILE KO", 540, 250, 120, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "PLANE SAMJHA", 540, 390, 120, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "KARACHI 1971", 540, 520, 70, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=12)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.trident_navy_day")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
