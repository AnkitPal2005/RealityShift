"""Reality Shift Short - "K-4 Submarine Missile: Paani ke neeche se cold launch" (~22 s, 5 scenes / 10 shots).

Fresh angle focused specifically on K-4 SLBM cold-launch ejection: gas pushes the missile out of the submerged
Arihant-class submarine with its rocket engine OFF, breaching the surface into the air before igniting for a
3,500 km flight. Full-frame painted art: deep-sea cutaway, surface breach, rocket ignition arc, naval command room,
and sunrise patrol loop.

Facts (see SOURCES):
  - K-4 is an Indian nuclear-capable Submarine-Launched Ballistic Missile (SLBM) developed by DRDO.
  - Designed range: ~3,500 km; arms Arihant-class ballistic missile submarines (SSBNs).
  - Underwater cold-launch: ejected vertically from a submarine launch tube using a gas generator;
    solid-fuel rocket booster ignites only after breaching the ocean surface to protect the submarine.
  - Successful underwater tests conducted off Visakhapatnam coast (e.g., Jan 2020, Nov 2024 INS Arighaat test).

Usage:
  python make.py k4_submarine_missile --check | --preview | --kiki-export
  python make.py k4_submarine_missile
"""

import importlib
import json
import math
import sys

import cairo

from core import delivery
from core import engine
from core import figures as fg
from core import lego
from core.engine import *  # noqa: F401,F403
from core.figures import camera, contact, flag, flash, form, mix, person, soft, stroke, vgrad
from shorts.chabahar import Cued

TOPIC = "K4 SUBMARINE MISSILE SLBM DRDO INS ARIHANT 3500 KM COLD LAUNCH"
OUTPUTS = {"edge": "k4_submarine_missile_short.mp4", "files": "k4_submarine_missile_short.mp4"}
LEGO = {"header": "intel", "caption": "chip", "transition": "scan", "palette": "amber", "ending": "prompt"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 94
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.16
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 27.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
CYAN = hexc("#5FE8FF")

SOURCES = [
    "K-4 (missile) Wikipedia: DRDO SLBM, 3,500 km range, cold-launch underwater ejection, arms Arihant-class SSBNs - "
    "https://en.wikipedia.org/wiki/K-4_(missile)",
    "The Hindu / Press reports (Jan 2020): K-4 3,500 km submarine-launched ballistic missile successfully tested off "
    "Visakhapatnam coast - https://www.thehindu.com/news/national/india-successfully-test-fires-k-4-missile/article30602085.ece",
    "Times of India (Nov 2024): India tests K-4 ballistic missile from INS Arighaat in Bay of Bengal - "
    "https://timesofindia.indiatimes.com/india/india-tests-3500-km-range-k-4-missile-from-ins-arighaat-submarine/articleshow/115780085.cms",
]

SPEC = [
    {"key": "nikli", "accent": CYAN, "text": "",
     "visual": "Frame 0: K-4 breaching the ocean into dusk sky; cut deep underwater to Arihant silhouette releasing it with engine OFF",
     "vo": [("hook", [("गहरे समंदर से", "GAHRE SAMANDAR SE"), ("के फोर मिसाइल निकली,", "K-4 MISSILE NIKLI,"),
                      ("तो उसका इंजन", "TO USKA ENGINE"), ("बंद था।", "BAND THA.")])]},
    {"key": "gas", "accent": SKY, "text": "",
     "visual": "Close-up of the vertical launch tube; high-pressure gas bubbles blast K-4 straight up through churning water",
     "vo": [("tell", [("गैस के जोर से", "GAS KE JOR SE"), ("वो पानी फाड़कर,", "VO PAANI FAADKAR,"),
                      ("पहले हवा में", "PEHLE HAWA MEIN"), ("उछली।", "UCHHLI.")])]},
    {"key": "jala", "accent": SAFFRON, "text": "",
     "visual": "Above the waves: nose breaks clear, solid rocket booster ignites with a bright orange plume; high arc toward horizon",
     "vo": [("build", [("ऊपर आते ही रॉकेट जला,", "UPAR AATE HI ROCKET JALA,"),
                       ("और वो साढ़े तीन हजार किलोमीटर", "AUR VO 3,500 KILOMETER"),
                       ("तक दौड़ी।", "TAK DAUDI.")])]},
    {"key": "arihant", "accent": GOLD, "text": "",
     "visual": "Deep blue sea cutaway showing Arihant submarine silently gliding below radar rings; naval officer watches sonar screen",
     "vo": [("punch", [("इससे अरिहंत पनडुब्बी को,", "ISSE ARIHANT PANDUBBI KO,"),
                       ("दुश्मन की नजरों से दूर रहने की", "DUSHMAN KI NAZRON SE DOOR REHNE KI"),
                       ("ताकत मिली।", "TAKAT MILI.")])]},
    {"key": "bharat", "accent": GREEN, "text": "",
     "visual": "Sunrise over the ocean, tricolour flying, K-4 trail rising high above calm waves; loop back to frame 0",
     "vo": [("punch", [("बिना दिखे समंदर से वार,", "BINA DIKHE SAMANDAR SE WAAR,"),
                       ("यही है भारत की", "YAHI HAI BHARAT KI"),
                       ("असली ताकत।", "ASLI TAKAT.")])]},
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "K-4": CYAN, "MISSILE": SKY, "ENGINE": RED, "BAND": RED, "GAS": SKY, "PAANI": CYAN, "HAWA": GOLD,
    "ROCKET": SAFFRON, "3,500": GOLD, "KILOMETER": GOLD, "ARIHANT": SAFFRON, "PANDUBBI": CYAN,
    "DUSHMAN": RED, "TAKAT": GREEN, "BHARAT": GREEN, "WAAR": SAFFRON, "ASLI": GOLD,
}

fg.WHO.update({
    "officer": {"skin": fg.TAN, "cloth": (hexc("#F2F4F8"), hexc("#C8D0DC"), hexc("#5E6A7C")), "hat": "cap",
                "hatc": (hexc("#FFFFFF"), hexc("#CFD6E0"), hexc("#606C7E")),
                "hair": "#1C181A", "tache": "#1C181A", "age": 0.4, "iris": "#2A1B12", "medals": 2},
})


# ============================================================ ocean & assets

def smooth(ctx, pts, k=1 / 6):
    fg.smooth(ctx, pts, k=k)


def line(ctx, pts, col, w, a=1.0):
    if len(pts) < 2:
        return
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(col[0], col[1], col[2], a)
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def glow(ctx, x, y, r, col, a=1.0):
    soft(ctx, x, y, r, r, col, a)


def ocean_split(ctx, t, sea_y=960, mood="dusk"):
    """Full-bleed split view: dusk/dawn sky above sea_y, deep ocean gradient below."""
    if mood == "dawn":
        vgrad(ctx, [(0, "#142848"), (0.5, "#D86840"), (1, "#FFD27A")], 0, sea_y)
        soft(ctx, 540, sea_y - 30, 320, 180, hexc("#FFE8A8"), 0.55)
    elif mood == "deep":
        vgrad(ctx, [(0, "#06101E"), (1, "#0D243C")], 0, 260)
        sea_y = 260
    else:
        vgrad(ctx, [(0, "#081228"), (0.55, "#1A355C"), (1, "#3A5878")], 0, sea_y)
        soft(ctx, 540, sea_y - 60, 360, 140, hexc("#FFA060"), 0.25)

    # Underwater gradient
    vgrad(ctx, [(0, "#104E6B"), (0.35, "#092B44"), (0.75, "#051626"), (1, "#020A12")], sea_y, H)

    # God-rays underwater
    for k in range(5):
        rx = 160 + k * 210 + 30 * math.sin(t * 0.7 + k)
        ctx.new_path()
        ctx.move_to(rx - 30, sea_y)
        ctx.line_to(rx + 45, sea_y)
        ctx.line_to(rx + 180, H)
        ctx.line_to(rx - 140, H)
        ctx.close_path()
        ctx.set_source_rgba(0.45, 0.85, 1.0, 0.045)
        ctx.fill()

    # Animated surface wave line
    pts = []
    for i in range(44):
        x = -20 + i * 26
        y = sea_y + 11 * math.sin(t * 2.2 + i * 0.35) + 5 * math.cos(t * 1.4 - i * 0.2)
        pts.append((x, y))
    ctx.new_path()
    ctx.move_to(-20, sea_y + 40)
    for px, py in pts:
        ctx.line_to(px, py)
    ctx.line_to(W + 20, sea_y + 40)
    ctx.close_path()
    ctx.set_source_rgba(0.32, 0.78, 0.92, 0.35)
    ctx.fill()
    line(ctx, pts, hexc("#B6F0FF"), 4.5, 0.85)


def bubbles(ctx, cx, cy, t, spread=90, count=24, h=420):
    for k in range(count):
        p = ((k / count) + t * 0.75) % 1.0
        bx = cx + math.sin(k * 2.3 + t * 4.0) * spread * (0.25 + 0.75 * p)
        by = cy - p * h
        br = 4 + (k % 5) * 4.5 * (1.0 - 0.3 * p)
        ctx.new_path()
        ctx.arc(bx, by, br, 0, math.tau)
        ctx.set_source_rgba(0.82, 0.96, 1.0, 0.55 * (1.0 - p))
        ctx.fill()


def submarine(ctx, x, y, s=1.0, hatch_open=0.0):
    """Side silhouette of an Arihant-class SSBN underwater."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Soft underwater shadow below hull
    soft(ctx, 0, 95, 360, 42, hexc("#01050A"), 0.55)
    # Main hull
    hull = [(-380, 12), (-310, -28), (-160, -44), (210, -44), (310, -26), (360, 0),
            (310, 32), (180, 48), (-200, 48), (-330, 30)]
    form(ctx, hull, hexc("#2A3B4C"), hexc("#0D1520"), (0, -44), (0, 50), k=0.14, w=2.0,
         blobs=[(-40, -18, 220, 14, (0.55, 0.80, 0.96), 0.14)])
    # Tail fin
    form(ctx, [(-350, -10), (-395, -88), (-355, -88), (-310, -24)], hexc("#1E2C3A"), hexc("#090F18"), (0, -88), (0, 0), k=0.08, w=1.5)
    # Sail (conning tower)
    form(ctx, [(-40, -44), (-22, -135), (68, -135), (84, -44)], hexc("#263748"), hexc("#0B131C"), (0, -135), (0, -44), k=0.08, w=1.8)
    # Launch hatch glow on spine
    if hatch_open > 0:
        soft(ctx, 145, -48, 38, 26, hexc("#7AE8FF"), 0.55 * hatch_open)
        ctx.new_path()
        ctx.rectangle(125, -52, 40, 14)
        ctx.set_source_rgba(0.65, 0.95, 1.0, 0.85 * hatch_open)
        ctx.fill()
    # Subtle side panel line
    line(ctx, [(-240, 8), (260, 8)], hexc("#5A8AA8"), 2.0, 0.35)
    ctx.restore()


def k4_missile(ctx, x, y, s=1.0, ang=0.0, burn=0.0, t=0.0):
    """K-4 SLBM: blunt rounded nosecone, white-olive body with India bands."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burn > 0:
        for k in range(10):
            q = ((k / 10) + t * 2.0) % 1.0
            soft(ctx, 12 * math.sin(t * 14 + k), 190 + 260 * q, 26 * (0.7 + 1.3 * q), 55 * (0.8 + 1.2 * q),
                 hexc("#FF9A3C"), 0.48 * burn * (1.0 - q))
        soft(ctx, 0, 220, 42, 95, hexc("#FF6418"), 0.88 * burn)
        soft(ctx, 0, 195, 24, 58, hexc("#FFD86E"), 0.96 * burn)
        soft(ctx, 0, 180, 12, 26, hexc("#FFFBE8"), 1.0 * burn)
    # Body
    form(ctx, [(-26, -110), (26, -110), (28, 170), (-28, 170)], hexc("#ECEFF4"), hexc("#687484"), (-26, 0), (28, 0), k=0.06, w=2.0)
    # Rounded nosecone (characteristic of SLBM)
    form(ctx, [(-26, -110), (-22, -148), (-10, -174), (0, -182), (10, -174), (22, -148), (26, -110)],
         hexc("#D86A38"), hexc("#5E2212"), (-20, -150), (24, -110), k=0.12, w=1.8)
    # Tricolour stripes
    for sy, col in ((20, hexc("#FF9933")), (32, (1, 1, 1)), (44, hexc("#138808"))):
        ctx.rectangle(-26, sy, 52, 10)
        ctx.set_source_rgb(*col)
        ctx.fill()
    # Dark nozzle base
    form(ctx, [(-28, 170), (28, 170), (22, 186), (-22, 186)], hexc("#4A525E"), hexc("#161A20"), (0, 170), (0, 186), k=0.05, w=1.4)
    ctx.restore()


def splash_crown(ctx, x, y, p, a=1.0):
    """White water breach crown at the surface."""
    for side in (-1, 1):
        for k in range(5):
            ang = side * (0.25 + k * 0.14)
            ln = (90 + 180 * p) * (0.65 + 0.35 * (k % 2))
            tx = x + math.sin(ang) * ln
            ty = y - math.cos(ang) * ln * 0.85
            soft(ctx, tx, ty, 24 + 18 * p, 34 + 24 * p, hexc("#EAF8FF"), 0.52 * a * (1.0 - 0.55 * p))
    soft(ctx, x, y, 130 + 110 * p, 42, hexc("#DDF6FF"), 0.62 * a * (1.0 - 0.4 * p))


# ============================================================ scenes

class Nikli(Cued):
    def beats(self, d):
        return {"cut": max(1.1, self.cue("BAND", d * 0.55) - 0.35)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["cut"], "thud")]

    def draw(self, ctx, t, d):
        cut = self.beats(d)["cut"]
        if t < cut:
            u = clamp(t / cut)
            ctx.save()
            camera(ctx, lerp(1.06, 1.0, ease_in_out(u)), 540, 880)
            ocean_split(ctx, t, sea_y=980, mood="dusk")
            submarine(ctx, 410, 1380, s=1.02, hatch_open=1.0)
            bubbles(ctx, 560, 1330, t, spread=65, count=26, h=380)
            my = lerp(1040, 740, ease_in_out(u))
            k4_missile(ctx, 560, my, s=0.92, ang=0.0, burn=0.0, t=t)
            splash_crown(ctx, 560, 980, clamp(u * 1.15), a=0.9)
            ctx.restore()
        else:
            u = clamp((t - cut) / max(0.5, d - cut))
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 540, 1300)
            ocean_split(ctx, t, sea_y=280, mood="deep")
            submarine(ctx, 400, 1360, s=1.22, hatch_open=1.0)
            bubbles(ctx, 575, 1300, t, spread=72, count=30, h=520)
            k4_missile(ctx, 575, lerp(1180, 820, ease_in_out(u)), s=1.05, ang=0.0, burn=0.0, t=t)
            ctx.restore()


class Gas(Cued):
    def beats(self, d):
        return {"b": max(1.0, self.cue("HAWA", d * 0.5) - 0.15)}

    def events(self, d):
        return [(0.08, "whoosh"), (self.beats(d)["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)["b"]
        u = clamp(t / max(0.6, d))
        ctx.save()
        camera(ctx, lerp(1.16, 1.0, ease_in_out(u)), 540, lerp(1280, 900, ease_in_out(u)))
        ocean_split(ctx, t, sea_y=920, mood="dusk")
        submarine(ctx, 400, 1440, s=1.05, hatch_open=1.0)
        bubbles(ctx, 555, 1390, t, spread=110, count=38, h=580)
        my = lerp(1320, 560, ease_in_out(u))
        k4_missile(ctx, 555, my, s=0.96, ang=0.0, burn=0.0, t=t)
        if t >= b * 0.65:
            splash_crown(ctx, 555, 920, clamp((t - b * 0.65) / 0.8), a=1.0)
        # Subtle pressure glow at tail
        soft(ctx, 555, my + 185, 68, 95, hexc("#B8F2FF"), 0.52)
        ctx.restore()


class Jala(Cued):
    def beats(self, d):
        return {"ign": max(0.8, self.cue("JALA", d * 0.35) - 0.1)}

    def events(self, d):
        ign = self.beats(d)["ign"]
        return [(ign, "boom"), (ign + 0.15, "whoosh")]

    def draw(self, ctx, t, d):
        ign = self.beats(d)["ign"]
        u = clamp(t / max(0.5, d))
        burn = clamp((t - ign) / 0.25) if t >= ign else 0.0
        ctx.save()
        camera(ctx, lerp(1.04, 1.12, ease_in_out(u)), 540, 760)
        ocean_split(ctx, t, sea_y=1180, mood="dusk")
        p = ease_in_out(u)
        mx = lerp(420, 720, p)
        my = lerp(900, 420, p)
        ang = lerp(0.05, 0.52, p)
        if burn > 0:
            trail = [(lerp(420, mx, v), lerp(900, my, v) + 60 * math.sin(v * math.pi))
                     for v in [j / 20 for j in range(21)]]
            line(ctx, trail, hexc("#FFB868"), 22, 0.35 * burn)
            line(ctx, trail, hexc("#FFF6D8"), 7, 0.85 * burn)
        k4_missile(ctx, mx, my, s=0.92, ang=ang, burn=burn, t=t)
        splash_crown(ctx, 420, 1180, clamp(u * 1.4), a=0.75 * (1.0 - 0.4 * u))
        ctx.restore()
        flash(ctx, t, ign, (1, 0.9, 0.65), 0.55, 0.24)


class Arihant(Cued):
    def beats(self, d):
        return {"cut": max(1.0, self.cue("NAZRON", d * 0.5) - 0.15)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["cut"], "thud")]

    def draw(self, ctx, t, d):
        cut = self.beats(d)["cut"]
        if t < cut:
            u = clamp(t / cut)
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(u)), 540, 1100)
            ocean_split(ctx, t, sea_y=360, mood="deep")
            # Sonar sweep rings above submarine
            for k in range(3):
                r = 120 + ((t * 140 + k * 140) % 420)
                ctx.new_path()
                ctx.arc(540, 1120, r, 0, math.tau)
                ctx.set_source_rgba(0.35, 0.92, 1.0, 0.28 * (1.0 - r / 540))
                ctx.set_line_width(4)
                ctx.stroke()
            sx = lerp(470, 560, ease_in_out(u))
            submarine(ctx, sx, 1120, s=1.18, hatch_open=0.0)
            ctx.restore()
        else:
            u = clamp((t - cut) / max(0.5, d - cut))
            ctx.save()
            camera(ctx, lerp(1.02, 1.1, ease_in_out(u)), 540, 1080)
            vgrad(ctx, [(0, "#06101C"), (0.6, "#0C2034"), (1, "#040A12")], 0, H)
            # Naval sonar display screen
            ctx.new_path()
            ctx.arc(540, 720, 290, 0, math.tau)
            ctx.set_source_rgba(0.04, 0.16, 0.22, 0.92)
            ctx.fill_preserve()
            ctx.set_source_rgba(0.35, 0.92, 0.72, 0.75)
            ctx.set_line_width(6)
            ctx.stroke()
            for r in (95, 190):
                ctx.new_path()
                ctx.arc(540, 720, r, 0, math.tau)
                ctx.set_source_rgba(0.35, 0.92, 0.72, 0.28)
                ctx.set_line_width(2)
                ctx.stroke()
            sa = t * 2.1
            line(ctx, [(540, 720), (540 + 280 * math.cos(sa), 720 + 280 * math.sin(sa))], hexc("#5FFFA0"), 5, 0.85)
            soft(ctx, 640, 610, 16, 16, hexc("#FF6A5A"), 0.85)
            # Officer watching
            contact(ctx, 420, 1680, 150, 0.45)
            person(ctx, 420, 1680, 1.18, t, "officer", "guard", "firm", lit="#7CE8FF", lit_a=0.28)
            ctx.restore()


class Bharat(Cued):
    def beats(self, d):
        return {"b": max(0.8, self.cue("BHARAT", d * 0.42) - 0.15)}

    def events(self, d):
        return [(0.1, "shimmer"), (self.beats(d)["b"], "boom")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(0.5, d))
        ctx.save()
        camera(ctx, lerp(1.08, 1.0, ease_in_out(u)), 540, 860)
        ocean_split(ctx, t, sea_y=1020, mood="dawn")
        submarine(ctx, 390, 1340, s=0.92, hatch_open=0.4)
        # Rising missile arc into sunrise
        pts = [(lerp(420, 820, v), 1020 - 680 * math.sin(v * math.pi * 0.62)) for v in [j / 22 for j in range(23)]]
        line(ctx, pts, hexc("#FFB868"), 18, 0.45)
        line(ctx, pts, hexc("#FFF8DE"), 6, 0.95)
        k4_missile(ctx, pts[-1][0], pts[-1][1], s=0.58, ang=0.82, burn=0.9, t=t)
        flag(ctx, 110, 1300, t, "india", 1.55, 520)
        ctx.restore()
        if t > d - 0.25:
            ctx.push_group()
            Nikli().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.25)) / 0.25))


SCENE_CLASSES = {"nikli": Nikli, "gas": Gas, "jala": Jala, "arihant": Arihant, "bharat": Bharat}


def write_alignment(final):
    out = [{"key": spec["key"], "start": round(s["start"], 3), "dur": round(s["dur"], 3),
            "words": [{"t": round(s["start"] + st, 3), "w": w} for st, w in s["captions"]]}
           for spec, s in zip(SPEC, engine.SCENES)]
    path = final.with_suffix(".json")
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alignment: {path}")


UPLOAD = {
    "titles": [
        "K-4 Missile Paani Ke Neeche Engine Band Kyun Rakhti Hai? #shorts",
        "INS Arihant Ki Sabse Khatarnak Taakat: K-4 Cold Launch #shorts",
        "3,500 KM Ki Submarine Missile Kaise Nikalti Hai? K-4 #shorts",
    ],
    "title": "K-4 Missile Paani Ke Neeche Engine Band Kyun Rakhti Hai? #shorts",
    "thumb_text": "PAANI SE 3,500 KM!",
    "queries": ["k4 submarine missile", "ins arihant k4", "cold launch missile india"],
    "description": (
        "DRDO ki K-4 Submarine-Launched Ballistic Missile (SLBM) lagbhag 3,500 km range ke saath INS Arihant-class "
        "pandubbiyon ko samandar ke neeche se chhupkar war karne ki taakat deti hai.\n\n"
        "Cold launch technique mein K-4 ko pehle gas ke zor se paani ke upar uchhala jaata hai — us waqt rocket engine "
        "band rehta hai taaki pandubbi surakshit rahe. Satah se bahar aate hi asli rocket engine jal uthta hai.\n\n"
        "Comment mein batao: Bharat ki sabse badi nuclear deterrence taakat kya hai — AGNI-5 (zameen) ya K-4 (samandar)?\n\n"
        "Sources: Wikipedia (K-4 missile), The Hindu, Times of India.\n\n"
        "#Shorts #K4Missile #INSArihant #DRDO #RealityShift"
    ),
    "tags": ["k4 missile", "k4 submarine missile", "ins arihant", "slbm india", "drdo", "cold launch",
             "indian navy", "defence tech india", "reality shift"],
    "hashtags": ["#Shorts", "#K4Missile", "#INSArihant"],
    "pinned_comment": "Asli game-changer kaunsa hai: ZAMEEN se Agni-5, ya SAMANDAR mein chhupi K-4? Ek chuno! Jai Hind",
}


def thumbnail(ctx):
    ocean_split(ctx, 0.5, sea_y=960, mood="dusk")
    submarine(ctx, 430, 1460, s=1.18, hatch_open=1.0)
    bubbles(ctx, 595, 1390, 0.4, spread=85, count=30, h=420)
    k4_missile(ctx, 595, 760, s=1.15, ang=0.05, burn=1.0, t=0.4)
    splash_crown(ctx, 595, 960, 0.65, a=1.0)
    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0.02, 0.03, 0.10, 1)
    g.add_color_stop_rgba(0.7, 0.02, 0.03, 0.10, 0.8)
    g.add_color_stop_rgba(1, 0.02, 0.03, 0.10, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    text(ctx, "PAANI KE NEECHE SE", 540, 210, 108, (1, 1, 1), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=20)
    text(ctx, "K-4  3,500 KM!", 540, 385, 142, hexc("#FFD21E"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=24)
    text(ctx, "REALITY SHIFT", 540, 1870, 42, (1, 1, 1), a=0.9, stroke=(0, 0, 0), stroke_w=6)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.k4_submarine_missile")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
