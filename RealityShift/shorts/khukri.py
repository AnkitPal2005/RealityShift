"""Reality Shift Short: INS Khukri 1971 - Captain Mahendra Nath Mulla goes down with his ship.

Facts (see SOURCES): on the night of 9 December 1971 the frigate INS Khukri was on patrol in the Arabian Sea off
Diu when the Pakistani submarine PNS Hangor hit her with torpedoes; she sank within minutes. Captain Mahendra Nath
Mulla ordered the crew to abandon ship, gave away his own life jacket, stayed on the bridge and went down with the
ship. 18 officers and 176 sailors were lost. He was awarded the Maha Vir Chakra posthumously.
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

TOPIC = "INS KHUKRI 1971 CAPTAIN MAHENDRA NATH MULLA WENT DOWN WITH SHIP"
OUTPUTS = {"edge": "khukri_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "intel", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 80            # >= 6 away from Nathu La (90)
MUSIC_STYLE = "ambient"   # nathu_la tension; a sombre naval story
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 35.0

PAL = lego.PALETTES["intel"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
WHITE = (1.0, 1.0, 1.0)
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
FIRE = hexc("#FF6A1A")
NAVY = hexc("#1A2A4A")
HULL = hexc("#5E6B7A")
SKIN = hexc("#C8946A")
JACKET = hexc("#FF7A1A")
SEA_Y = 820

SOURCES = [
    "Wikipedia - INS Khukri (F149): https://en.wikipedia.org/wiki/INS_Khukri_(F149)",
    "Wikipedia - Mahendra Nath Mulla: https://en.wikipedia.org/wiki/Mahendra_Nath_Mulla",
    "Indian Navy - INS Khukri memorial, Diu (18 officers and 176 sailors).",
]

# Script v1 (27 Nov): KikiVoice rules (AGENTS.md #18) - every line an event, no nukta, no 1-2 word lines;
# the captain going down with his ship is the last story beat (payoff in the last 2 s). Line 1 spans two scenes.
SPEC = [
    {"key": "hook", "accent": hexc("#5FD3FF"), "text": "",
     "visual": "Night sea, moon; INS Khukri on patrol with her wake; a dark shape waits under the water",
     "vo": [("hook", [("उन्नीस सौ इकहत्तर की रात", "UNNIS SAU IKHATTAR KI RAAT"),
                      ("आई एन एस खुकरी", "INS KHUKRI"),
                      ("गश्त कर रही थी", "GASHT KAR RAHI THI")])]},
    {"key": "torpedo", "accent": RED, "text": "",
     "visual": "Underwater: the submarine fires, the torpedo runs up to the hull and explodes on LAGE",
     "vo": [("build", [("कि तभी पानी के नीचे से", "KI TABHI PAANI KE NEECHE SE"),
                       ("टॉरपीडो आकर लगे।", "TORPEDO AAKAR LAGE.")])]},
    {"key": "doob", "accent": FIRE, "text": "",
     "visual": "Fire and smoke, the ship tilts and starts to go down",
     "vo": [("build", [("कुछ ही मिनटों में", "KUCHH HI MINUTON MEIN"),
                       ("जहाज डूबने लगा।", "JAHAAZ DOOBNE LAGA.")])]},
    {"key": "hukm", "accent": GOLD, "text": "",
     "visual": "On the tilted bridge the captain points to the sea; sailors jump into the water",
     "vo": [("tell", [("कप्तान ने हर नाविक को", "CAPTAIN NE HAR NAAVIK KO"),
                      ("जहाज छोड़ने का हुक्म दिया।", "JAHAAZ CHHODNE KA HUKM DIYA.")])]},
    {"key": "jacket", "accent": JACKET, "text": "",
     "visual": "Close-up: the captain takes off his orange life jacket and puts it on a young sailor",
     "vo": [("tell", [("अपनी लाइफ जैकेट भी", "APNI LIFE JACKET BHI"),
                      ("एक नाविक को दे दी।", "EK NAAVIK KO DE DI.")])]},
    {"key": "bridge", "accent": GOLD, "text": "",
     "visual": "Alone on the bridge he salutes while the water rises; lifeboats move away",
     "vo": [("tell", [("पर खुद वो", "PAR KHUD WO"),
                      ("ब्रिज से नहीं हटे।", "BRIDGE SE NAHIN HATE.")])]},
    {"key": "end", "accent": GOLD, "text": "",
     "visual": "The ship slips under; calm moonlit sea, his white cap floats in a soft golden light",
     "vo": [("punch", [("और कप्तान महेंद्र नाथ मुल्ला", "AUR CAPTAIN MAHENDRA NATH MULLA"),
                       ("अपने जहाज के साथ ही", "APNE JAHAAZ KE SAATH HI"),
                       ("समंदर में चले गए।", "SAMANDAR MEIN CHALE GAYE.")])]},
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {
    "KHUKRI": GOLD, "INS": GOLD, "TORPEDO": RED, "LAGE.": RED, "DOOBNE": FIRE, "HUKM": GOLD,
    "JACKET": JACKET, "NAAVIK": WHITE, "NAHIN": GOLD, "HATE.": GOLD, "MULLA": SAFFRON, "MAHENDRA": SAFFRON,
    "SAMANDAR": GOLD, "GAYE.": GOLD,
}


# ============================================================ places and props

def sea_sky(ctx, t, flash=0.0, sky_only=False):
    g = cairo.LinearGradient(0, 0, 0, SEA_Y)
    g.add_color_stop_rgb(0, *hexc("#050A18"))
    g.add_color_stop_rgb(0.6, *hexc("#122244"))
    g.add_color_stop_rgb(1, *hexc("#24385E"))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, SEA_Y + 200)
    ctx.fill()
    for k in range(34):
        circle(ctx, (k * 151 + 40) % W, 60 + (k * 97) % 600, 2, WHITE, 0.3 + 0.35 * math.sin(t * 2 + k))
    glow(ctx, 830, 300, 170, hexc("#F4EFD8"), 0.3)
    circle(ctx, 830, 300, 52, hexc("#F4EFD8"))
    if flash > 0:
        glow(ctx, 540, SEA_Y - 120, 600, FIRE, 0.5 * flash)
    if not sky_only:
        under(ctx, t)
    else:                                                     # plain dark sea so nothing is left unpainted
        ctx.rectangle(-200, SEA_Y, W + 400, H + 200)
        rgba(ctx, hexc("#10243E"))
        ctx.fill()


def under(ctx, t):
    g = cairo.LinearGradient(0, SEA_Y, 0, H)
    g.add_color_stop_rgb(0, *hexc("#16304E"))
    g.add_color_stop_rgb(0.4, *hexc("#0A1A30"))
    g.add_color_stop_rgb(1, *hexc("#040A14"))
    ctx.set_source(g)
    ctx.rectangle(-200, SEA_Y, W + 400, H)
    ctx.fill()
    for k in range(5):                                       # moon path on the water
        y = SEA_Y + 20 + 26 * k
        line(ctx, [(830 - 90 + 12 * k + 8 * math.sin(t * 2 + k), y), (830 + 90 - 12 * k, y)],
             hexc("#F4EFD8"), 4, 0.35 - 0.05 * k)


def ship(ctx, x, y, s, t, tilt=0.0, sink=0.0, fire=0.0, lights=1.0):
    """Side view of the frigate: grey hull, superstructure with bridge, gun, mast, the Indian naval ensign.
    tilt in radians (bow up when positive), sink = pixels pushed down."""
    ctx.save()
    ctx.translate(x, y + sink)
    ctx.rotate(-tilt)
    ctx.scale(s, s)
    ctx.move_to(-360, -40)                                   # hull
    ctx.line_to(330, -40)
    ctx.line_to(380, -70)
    ctx.line_to(330, 40)
    ctx.line_to(-330, 40)
    ctx.close_path()
    rgba(ctx, HULL)
    ctx.fill()
    line(ctx, [(-330, 30), (330, 30)], hexc("#3A4450"), 6)
    text(ctx, "F149", 250, -2, 34, WHITE, font=CAPTION_FONT, bold=False, a=0.85)
    rrect(ctx, -160, -120, 260, 82, 6)                       # superstructure
    rgba(ctx, hexc("#7A8696"))
    ctx.fill()
    rrect(ctx, -20, -175, 110, 58, 6)                        # bridge
    rgba(ctx, hexc("#8A96A6"))
    ctx.fill()
    for k in range(4):                                       # bridge windows
        rrect(ctx, -8 + 26 * k, -160, 18, 14, 3)
        rgba(ctx, hexc("#FFE6A0"), 0.9 * lights)
        ctx.fill()
    line(ctx, [(-60, -120), (-60, -300)], hexc("#4A5462"), 8)   # mast
    line(ctx, [(-100, -250), (-20, -250)], hexc("#4A5462"), 5)
    rrect(ctx, 200, -78, 60, 38, 6)                          # gun
    rgba(ctx, hexc("#6A7686"))
    ctx.fill()
    line(ctx, [(240, -64), (320, -84)], hexc("#4A5462"), 9)
    # Indian naval ensign at the stern: white with red cross, tricolour in the canton
    line(ctx, [(-330, -40), (-330, -150)], hexc("#3A3A3A"), 5)
    wave = 4 * math.sin(t * 5)
    rrect(ctx, -400, -150 + wave, 70, 46, 2)
    rgba(ctx, WHITE)
    ctx.fill()
    line(ctx, [(-365, -150 + wave), (-365, -104 + wave)], RED, 6)
    line(ctx, [(-400, -127 + wave), (-330, -127 + wave)], RED, 6)
    for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
        rrect(ctx, -398, -148 + wave + 7 * k, 30, 7, 0)
        rgba(ctx, c)
        ctx.fill()
    if fire > 0:
        for k in range(5):
            fx = 60 + 50 * k * 0.6
            glow(ctx, fx, -60, 120 * fire, FIRE, 0.6 * fire)
            circle(ctx, fx, -70 - 20 * math.sin(t * 8 + k), 26 * fire, FIRE, 0.8)
        for k in range(6):                                   # smoke
            u = (t * 0.5 + k / 6) % 1
            circle(ctx, 80 - 60 * u, -140 - 260 * u, 40 + 50 * u, hexc("#2A2A30"), 0.55 * fire * (1 - u))
    ctx.restore()


def submarine(ctx, x, y, s, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -200, -36, 400, 72, 36)
    rgba(ctx, hexc("#0E161E"), a)
    ctx.fill()
    rrect(ctx, -40, -84, 80, 52, 10)
    rgba(ctx, hexc("#0E161E"), a)
    ctx.fill()
    ctx.restore()


def torpedo(ctx, x, y, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    rrect(ctx, -46, -8, 92, 16, 8)
    rgba(ctx, hexc("#9AA6B6"))
    ctx.fill()
    for k in range(5):                                       # bubble trail behind
        circle(ctx, -60 - 26 * k, 4 * math.sin(k * 2.0), 6 - k, WHITE, 0.5 - 0.08 * k)
    ctx.restore()


def officer(ctx, x, y, s, t, pose="stand", jacket=1.0, flip=False):
    """Captain in naval whites: peaked white cap, gold shoulder boards. pose: stand | point | give | salute.
    jacket 0..1 = how much of the orange life jacket he still wears."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    for side in (-1, 1):
        rrect(ctx, side * 14 - 12, -170, 24, 170, 8)
        rgba(ctx, WHITE)
        ctx.fill()
    rrect(ctx, -46, -330, 92, 170, 14)
    rgba(ctx, hexc("#F4F4F0"))
    ctx.fill()
    for side in (-1, 1):
        rrect(ctx, side * 34 - 14, -330, 28, 10, 2)
        rgba(ctx, GOLD)
        ctx.fill()
    if jacket > 0:
        rrect(ctx, -50, -320, 100, 120, 16)
        rgba(ctx, JACKET, jacket)
        ctx.fill()
    a_l = (-60, -250, -64, -180)
    if pose == "point":
        a_r = (110, -300, 170, -320)
    elif pose == "give":
        a_r = (90, -250, 140, -250)
    elif pose == "salute":
        a_r = (70, -360, 20, -392)
    else:
        a_r = (60, -250, 64, -180)
    for (ex, ey, hx, hy), sx in ((a_l, -44), (a_r, 44)):
        line(ctx, [(sx, -318), (ex, ey), (hx, hy)], WHITE, 22)
        circle(ctx, hx, hy, 12, SKIN)
    circle(ctx, 0, -372, 40, SKIN)
    circle(ctx, -14, -376, 4, hexc("#1A1A1A"))
    circle(ctx, 14, -376, 4, hexc("#1A1A1A"))
    line(ctx, [(-12, -352), (12, -352)], hexc("#6A3A2A"), 3)
    line(ctx, [(-20, -360), (20, -360)], hexc("#2A2020"), 5)     # moustache
    rrect(ctx, -48, -430, 96, 34, 10)                            # white peaked cap
    rgba(ctx, WHITE)
    ctx.fill()
    rrect(ctx, -50, -402, 100, 10, 3)
    rgba(ctx, hexc("#1A1A1A"))
    ctx.fill()
    circle(ctx, 0, -414, 8, GOLD)
    ctx.restore()


def sailor(ctx, x, y, s, t, jacket=0.0, jump=0.0, swim=False):
    """Young sailor: whites with a blue collar and a round cap; jump 0..1 = arc off the deck."""
    ctx.save()
    ctx.translate(x, y - 160 * math.sin(math.pi * clamp(jump)) + 0 * jump)
    ctx.scale(s, s)
    if swim:
        circle(ctx, 0, -20, 30, SKIN)
        rrect(ctx, -40, 0, 80, 30, 12)
        rgba(ctx, JACKET if jacket else WHITE)
        ctx.fill()
        ctx.restore()
        return
    for side in (-1, 1):
        rrect(ctx, side * 12 - 10, -140, 20, 140, 6)
        rgba(ctx, WHITE)
        ctx.fill()
    rrect(ctx, -38, -270, 76, 135, 12)
    rgba(ctx, WHITE)
    ctx.fill()
    ctx.move_to(-38, -270)
    ctx.line_to(38, -270)
    ctx.line_to(0, -225)
    ctx.close_path()
    rgba(ctx, hexc("#2A4A8A"))
    ctx.fill()
    if jacket > 0:
        rrect(ctx, -42, -262, 84, 100, 14)
        rgba(ctx, JACKET, jacket)
        ctx.fill()
    for side in (-1, 1):
        line(ctx, [(side * 36, -258), (side * 50, -200), (side * 46, -150)], WHITE, 18)
    circle(ctx, 0, -304, 32, SKIN)
    circle(ctx, -11, -308, 3.5, hexc("#1A1A1A"))
    circle(ctx, 11, -308, 3.5, hexc("#1A1A1A"))
    rrect(ctx, -30, -344, 60, 16, 8)
    rgba(ctx, WHITE)
    ctx.fill()
    ctx.restore()


def bridge_bg(ctx, t, tilt=0.0, water=0.0, flash=0.0):
    """Inside view of the bridge: night windows, tilted deck, water rising from the bottom."""
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(-tilt)
    ctx.translate(-540, -960)
    sea_sky(ctx, t, flash=flash, sky_only=True)
    ctx.rectangle(-300, 0, W + 600, 260)
    rgba(ctx, hexc("#3A4250"))
    ctx.fill()
    ctx.rectangle(-300, 900, W + 600, 1200)
    rgba(ctx, hexc("#3A4250"))
    ctx.fill()
    for k in range(4):
        rrect(ctx, 40 + 260 * k, 300, 220, 420, 10)
        rgba(ctx, hexc("#4A5462"))
        ctx.set_line_width(18)
        ctx.stroke()
    rrect(ctx, 440, 760, 200, 140, 10)                         # binnacle / console
    rgba(ctx, hexc("#2A3038"))
    ctx.fill()
    circle(ctx, 540, 800, 26, hexc("#FFD27A"), 0.6)
    ctx.rectangle(-300, 1090, W + 600, 30)                     # deck line
    rgba(ctx, hexc("#2A2E36"))
    ctx.fill()
    ctx.restore()
    water_layer(ctx, t, water)


def water_layer(ctx, t, water):
    """Rising sea water, drawn OVER the people so it climbs up their legs."""
    if water > 0:
        wy = lerp(1200, 820, water)
        ctx.rectangle(-100, wy, W + 200, H)
        rgba(ctx, hexc("#1A3A5E"), 0.85)
        ctx.fill()
        line(ctx, [(-100, wy + 6 * math.sin(t * 3)), (W + 100, wy - 6 * math.sin(t * 3))], hexc("#8AB0D8"), 4, 0.7)


# ============================================================ scenes

class Hook(Cued):
    def events(self, d):
        return [(0.15, "beep")]

    def draw(self, ctx, t, d):
        sea_sky(ctx, t)
        submarine(ctx, 760, 1080, 0.8, a=0.55 + 0.25 * math.sin(t * 2))
        ship(ctx, lerp(480, 540, clamp(t / max(d, 0.1))), SEA_Y - 10, 1.05, t)
        for k in range(4):                                    # wake
            line(ctx, [(120 - 40 * k, SEA_Y + 10 + 10 * k), (300 - 20 * k, SEA_Y + 10 + 10 * k)], WHITE, 3,
                 0.5 - 0.1 * k)


class Torpedo(Cued):
    def beats(self, d):
        return {"lage": self.cue("LAGE", d * 0.75)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["lage"], "boom")]

    def draw(self, ctx, t, d):
        hit = self.beats(d)["lage"]
        since = t - hit
        flash = math.exp(-since * 3) if since >= 0 else 0.0
        shk = 14 * flash * math.sin(t * 60)
        ctx.save()
        ctx.translate(shk, 0)
        sea_sky(ctx, t, flash=flash)
        submarine(ctx, 860, 1180, 0.8)
        sx, sy, tx, ty = 700, 1160, 520, SEA_Y + 30
        u = clamp(t / max(hit, 0.3))
        if since < 0:
            torpedo(ctx, lerp(sx, tx, u), lerp(sy, ty, u), math.atan2(ty - sy, tx - sx))
        ship(ctx, 540, SEA_Y - 10, 1.05, t, fire=clamp(since / 0.4) if since > 0 else 0.0)
        if since >= 0:
            glow(ctx, tx, ty - 40, 260, FIRE, 0.9 * flash)
            for k in range(8):                                # water column
                ang = -math.pi / 2 + (k - 3.5) * 0.18
                rr = 300 * clamp(since / 0.5)
                line(ctx, [(tx, ty), (tx + rr * math.cos(ang), ty + rr * math.sin(ang))], WHITE, 10,
                     0.7 * (1 - clamp(since / 1.2)))
        ctx.restore()


class Doob(Cued):
    def events(self, d):
        return [(0.1, "thud"), (d * 0.6, "soft_thud")]

    def draw(self, ctx, t, d):
        u = ease_out_cubic(clamp(t / max(d, 0.1)))
        sea_sky(ctx, t, flash=0.25)
        ship(ctx, 540, SEA_Y - 10, 1.05, t, tilt=0.12 * u, sink=60 * u, fire=1.0, lights=0.6)
        ctx.rectangle(-200, SEA_Y + 4, W + 400, H)               # water covers the sinking hull
        g = cairo.LinearGradient(0, SEA_Y, 0, H)
        g.add_color_stop_rgb(0, *hexc("#16304E"))
        g.add_color_stop_rgb(1, *hexc("#040A14"))
        ctx.set_source(g)
        ctx.fill()
        line(ctx, [(-200, SEA_Y + 20), (W + 200, SEA_Y + 20)], hexc("#6A8AB0"), 4, 0.6)


class Hukm(Cued):
    def beats(self, d):
        return {"hukm": self.cue("HUKM", d * 0.6)}

    def events(self, d):
        return [(self.beats(d)["hukm"], "soft_thud")]

    def draw(self, ctx, t, d):
        hk = self.beats(d)["hukm"]
        bridge_bg(ctx, t, tilt=0.08, water=0.0, flash=0.2)
        officer(ctx, 330, 1100, 1.25, t, pose="point" if t > hk - 0.2 else "stand")
        for i, x in enumerate((640, 790, 930)):
            j = clamp((t - hk - 0.2 * i) / 0.8)
            sailor(ctx, x + 120 * j, 1100 + 200 * j * j, 1.0, t, jacket=1.0, jump=j)
        water_layer(ctx, t, 0.1)


class Jacket(Cued):
    def beats(self, d):
        return {"de": self.cue("DE DI", d * 0.7)}

    def events(self, d):
        return [(self.beats(d)["de"], "pick")]

    def draw(self, ctx, t, d):
        g = ease_out_cubic(clamp((t - self.beats(d)["de"] + 0.6) / 0.8))
        bridge_bg(ctx, t, tilt=0.1, water=0.0)
        z = 1.25
        ctx.save()
        ctx.translate(540, 1000)
        ctx.scale(z, z)
        ctx.translate(-540, -1000)
        officer(ctx, 400, 1100, 1.25, t, pose="give", jacket=1.0 - g)
        sailor(ctx, 700, 1100, 1.1, t, jacket=g)
        if 0 < g < 1:
            rrect(ctx, lerp(380, 640, g) - 50, lerp(-280, -250, g) * 1.2 + 1100, 100, 110, 16)
            rgba(ctx, JACKET)
            ctx.fill()
        ctx.restore()
        water_layer(ctx, t, 0.2)


class Bridge(Cued):
    def events(self, d):
        return [(0.2, "tick")]

    def draw(self, ctx, t, d):
        u = clamp(t / max(d, 0.1))
        bridge_bg(ctx, t, tilt=0.12, water=0.0)
        glow(ctx, 540, 760, 260, GOLD, 0.2)
        officer(ctx, 540, 1100, 1.3, t, pose="salute", jacket=0.0)
        water_layer(ctx, t, 0.3 + 0.35 * u)


class End(Cued):
    def beats(self, d):
        return {"gaye": self.cue("SAMANDAR", d * 0.7)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["gaye"], "shimmer")]

    def draw(self, ctx, t, d):
        gy = self.beats(d)["gaye"]
        u = clamp(t / max(gy + 0.4, 0.5)) ** 1.8               # slow at first, under the water on SAMANDAR
        calm = clamp((t - gy) / 0.8)
        sea_sky(ctx, t, sky_only=True)
        ship(ctx, 540, SEA_Y - 10, 1.05, t, tilt=0.12 + 0.3 * u, sink=60 + 300 * u, lights=0.3 * (1 - u))
        ctx.rectangle(-200, SEA_Y + 4, W + 400, H)
        g = cairo.LinearGradient(0, SEA_Y, 0, H)
        g.add_color_stop_rgb(0, *hexc("#16304E"))
        g.add_color_stop_rgb(1, *hexc("#040A14"))
        ctx.set_source(g)
        ctx.fill()
        line(ctx, [(-200, SEA_Y + 20), (W + 200, SEA_Y + 20)], hexc("#6A8AB0"), 4, 0.6)
        for k in range(5):
            y = SEA_Y + 40 + 26 * k
            line(ctx, [(830 - 90 + 12 * k, y), (830 + 90 - 12 * k, y)], hexc("#F4EFD8"), 4, 0.35 - 0.05 * k)
        if calm > 0:                                          # his white cap floats in a soft light
            cx, cy = 540, SEA_Y + 24 + 5 * math.sin(t * 2)
            glow(ctx, cx, cy, 180, GOLD, 0.45 * calm)
            rrect(ctx, cx - 44, cy - 22, 88, 26, 10)
            rgba(ctx, WHITE, calm)
            ctx.fill()
            rrect(ctx, cx - 46, cy, 92, 8, 3)
            rgba(ctx, hexc("#1A1A1A"), calm)
            ctx.fill()
            circle(ctx, cx, cy - 10, 6, GOLD, calm)


SCENE_CLASSES = {"hook": Hook, "torpedo": Torpedo, "doob": Doob, "hukm": Hukm, "jacket": Jacket,
                 "bridge": Bridge, "end": End}

UPLOAD = {
    "titles": [
        "Jahaz Doob Raha Tha... Captain Ne Apni Life Jacket Bhi De Di #shorts",
        "INS Khukri 1971: Captain Mulla Jahaz Ke Saath Kyun Doobe? #shorts",
        "1971 Ki Raat Torpedo Laga... Phir Captain Ne Jo Kiya #shorts",
    ],
    "thumb_text": "INS KHUKRI 1971",
    "queries": ["ins khukri", "captain mulla", "1971 war navy"],
    "description": """INS Khukri 1971 - 1971 war navy ki sabse badi kurbani. 9 December 1971 ki raat Diu ke paas Arabian Sea mein gasht kar rahi INS Khukri
ko Pakistani submarine Hangor ke torpedo lage aur jahaz kuch hi minuton mein doob gaya. Captain Mahendra Nath Mulla
ne crew ko jahaz chhodne ka hukm diya, apni life jacket ek naavik ko de di, aur khud bridge par rehkar jahaz ke saath
samandar mein chale gaye. 18 officers aur 176 sailors shaheed hue. Captain Mulla ko Maha Vir Chakra (maranoparant)
mila.

Debate: Captain ka jahaz ke saath jaana - sabse badi veerta, ya desh ne ek anubhavi commander kho diya?

Sources:
- Wikipedia: INS Khukri (F149)
- Wikipedia: Mahendra Nath Mulla
""",
    "tags": ["ins khukri", "captain mahendra nath mulla", "1971 war navy", "indian navy", "1971 war",
             "maha vir chakra", "reality shift", "defence shorts", "military history"],
    "hashtags": ["#Shorts", "#IndianNavy", "#INSKhukri"],
    "pinned_comment": "Captain Mulla ka jahaz ke saath jaana - sabse badi VEERTA ya desh ne ek anubhavi commander "
                      "KHO diya? Aap kya sochte ho, comments mein likhein. 194 veeron ko naman 🇮🇳🫡",
}


def thumbnail(ctx):
    bridge_bg(ctx, 0.5, tilt=0.12, water=0.0, flash=0.4)
    glow(ctx, 540, 760, 300, GOLD, 0.3)
    officer(ctx, 540, 1100, 1.3, 0.5, pose="salute", jacket=0.0)
    water_layer(ctx, 0.5, 0.55)
    text(ctx, "INS KHUKRI 1971", 540, 210, 112, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "CAPTAIN NAHI UTRE", 540, 340, 100, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=18)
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
    story = importlib.import_module("shorts.khukri")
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
