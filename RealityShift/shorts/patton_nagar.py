"""Reality Shift Short: Battle of Asal Uttar (September 1965) - the Patton tanks that got stuck in Punjab's fields.

Facts (see SOURCES): in the 1965 war Pakistan's armoured thrust (US-made M47/M48 Patton tanks) towards Khem Karan
was drawn into the fields near Asal Uttar, which Indian troops had flooded beforehand, so the tanks bogged down in the
mud. CQMH Abdul Hamid (4 Grenadiers), hidden in the sugarcane, knocked out Patton tanks one after another with his
jeep-mounted recoilless gun (Param Vir Chakra, posthumous; tallies vary 7-8). The tanks left behind (~97 destroyed or
captured, Indian figure) were gathered near Bhikhiwind - the place is still called "Patton Nagar".
Fact fix (29 Nov build): the draft line said the canal water was let out "रात में" (at night); no source confirms the
timing, so the line now just says the Army had let the canal water into the fields.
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

TOPIC = "1965 ASAL UTTAR PATTON NAGAR ABDUL HAMID FLOODED FIELDS"
OUTPUTS = {"edge": "patton_nagar_short.mp4"}
LEGO = {"header": "radar", "caption": "speech", "transition": "scan", "palette": "khaki", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.25
TAIL_PAD = 0.22
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 74            # >= 6 away from Ghazi (86), Pokhran (96), Khukri (80)
MUSIC_STYLE = "march"     # pokhran tension, khukri ambient
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}   # natural speed, never sped up (AGENTS.md #19)
KIKI_PAUSE_MS = 0
MAX_SECONDS = 26.0               # RS target 20-23 s (AGENTS.md #19)

PAL = lego.PALETTES["khaki"]
SAFFRON = hexc("#FF9933")
WHITE = (1.0, 1.0, 1.0)
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
FIRE = hexc("#FF6A1A")
OLIVE = hexc("#566442")
SKIN = hexc("#B8845E")
MUD = hexc("#5A4130")
WATER = hexc("#7FA6B8")
PATTON = hexc("#8A8456")      # sand-olive paint of the tanks
GROUND_Y = 1080

SOURCES = [
    "Wikipedia - Battle of Asal Uttar: https://en.wikipedia.org/wiki/Battle_of_Asal_Uttar",
    "Wikipedia - Abdul Hamid (soldier): https://en.wikipedia.org/wiki/Abdul_Hamid_(soldier)",
    "Indian Defence Review - 1965 War: Battle of Assal Uttar (tracks flooded to slow the Pattons): "
    "https://indiandefencereview.com/1965-war-battle-of-assal-uttar/",
    "The Tribune - Army marks Asal Uttar day (Patton Nagar, Bhikhiwind): "
    "https://www.tribuneindia.com/news/punjab/army-marks-asal-uttar-day-139971",
]

# Script v1 (29 Nov): 5 lines = 5 scenes, 58 words (RS 20-23 s, AGENTS.md #19). Every line an event with a result
# (#18), first word = the event, the Patton Nagar reveal is the last line and loops into line 1 ("...छूट गए" ->
# "पाकिस्तान के पैटन टैंक..."); frame 0 = that same Patton Nagar picture.
SPEC = [
    {"key": "hook", "accent": GOLD, "text": "",
     "visual": "Patton tanks roll into a wet Punjab field between sugarcane and sink into the mud on PHANS",
     "vo": [("hook", [("पाकिस्तानी पैटन टैंक", "PAKISTANI PATTON TANK"),
                      ("पंजाब में घुसे", "PUNJAB MEIN GHUSE"),
                      ("तो कीचड़ में फंस गए।", "TO KEECHAD MEIN PHANS GAYE.")])]},
    {"key": "nahar", "accent": SAFFRON, "text": "",
     "visual": "Flashback: Indian soldiers turn the wheel of a canal gate, water spreads over the fields",
     "vo": [("tell", [("सेना ने", "SENA NE"),
                      ("नहर का पानी", "NAHAR KA PAANI"),
                      ("खेतों में छोड़ दिया था।", "KHETON MEIN CHHOD DIYA THA.")])]},
    {"key": "hamid", "accent": SAFFRON, "text": "",
     "visual": "Abdul Hamid's jeep hidden in tall sugarcane, recoilless gun aimed at a stuck tank; fires on SADHA",
     "vo": [("build", [("गन्ने में छिपे अब्दुल हमीद ने", "GANNE MEIN CHHIPE ABDUL HAMID NE"),
                       ("जीप वाली तोप से", "JEEP WALI TOP SE"),
                       ("निशाना साधा।", "NISHANA SADHA.")])]},
    {"key": "dhuan", "accent": FIRE, "text": "",
     "visual": "A row of stuck tanks; one after another they flash and turn into black smoke",
     "vo": [("punch", [("एक के बाद एक", "EK KE BAAD EK"),
                       ("पैटन टैंक", "PATTON TANK"),
                       ("धुएं में बदलते गए।", "DHUEN MEIN BADALTE GAYE.")])]},
    {"key": "nagar", "accent": GOLD, "text": "",
     "visual": "Calm morning: camera pulls back over dozens of abandoned tanks in the fields - Patton Nagar",
     "vo": [("punch", [("वो जगह आज भी", "WO JAGAH AAJ BHI"),
                       ("पैटन नगर कहलाती है", "PATTON NAGAR KEHLATI HAI"),
                       ("जहां करीब सौ टैंक", "JAHAN KAREEB SAU TANK"),
                       ("छूट गए।", "CHHOOT GAYE.")])]},
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {
    "PATTON": GOLD, "PUNJAB": SAFFRON, "KEECHAD": RED, "PHANS": RED, "NAHAR": SAFFRON, "PAANI": SAFFRON,
    "ABDUL": GOLD, "HAMID": GOLD, "NISHANA": FIRE, "SADHA.": FIRE, "DHUEN": FIRE, "NAGAR": GOLD, "SAU": GOLD,
}


# ============================================================ places and props

def punjab(ctx, t, night=0.0, water=0.0, smoke=0.0):
    """Punjab fields: dusk (or night) sky, tree line, muddy field; water > 0 = flooded sheen; smoke = haze."""
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    if night > 0.5:
        stops = (("#070B1C", 0.0), ("#16213E", 0.6), ("#2A3350", 1.0))
    else:
        stops = (("#3A3A5A", 0.0), ("#C0705A", 0.55), ("#F0B070", 1.0))
    for c, at in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-150, -150, W + 300, H + 300)
    ctx.fill()
    if night > 0.5:
        for k in range(34):
            circle(ctx, (k * 151 + 30) % W, 220 + (k * 83) % 500, 2, WHITE, 0.3 + 0.3 * math.sin(t * 2 + k))
        glow(ctx, 820, 330, 140, hexc("#DDE6FF"), 0.35)
        circle(ctx, 820, 330, 44, hexc("#EEF2FF"))
    else:
        glow(ctx, 300, 700, 260, hexc("#FFD9A0"), 0.55)
        circle(ctx, 300, 700, 70, hexc("#FFE4B8"))
    # far tree line (kikar / shisham) and a village
    ctx.move_to(-150, 830)
    for j in range(30):
        ctx.line_to(-150 + j * 50, 800 - 28 * abs(math.sin(j * 1.3)) - 10 * math.sin(j * 0.4))
    ctx.line_to(W + 150, 840)
    ctx.line_to(W + 150, 900)
    ctx.line_to(-150, 900)
    ctx.close_path()
    rgba(ctx, hexc("#2C3524") if night < 0.5 else hexc("#0E1420"))
    ctx.fill()
    for hx in (760, 820, 880):
        rrect(ctx, hx, 790, 50, 40, 3)
        rgba(ctx, hexc("#6A5040") if night < 0.5 else hexc("#141A28"))
        ctx.fill()
    # field
    g = cairo.LinearGradient(0, 860, 0, GROUND_Y + 200)
    g.add_color_stop_rgb(0, *shade(MUD, 1.15 if night < 0.5 else 0.5))
    g.add_color_stop_rgb(1, *shade(MUD, 0.75 if night < 0.5 else 0.35))
    ctx.set_source(g)
    ctx.rectangle(-150, 860, W + 300, H)
    ctx.fill()
    for k in range(9):                                         # furrows
        y = 880 + k * k * 4.5
        line(ctx, [(-150, y), (W + 150, y)], shade(MUD, 0.7), 2 + k * 0.4, 0.5)
    if water > 0:
        for k in range(10):                                    # flooded sheen catching the sky
            y = 885 + k * k * 4.2
            wob = 18 * math.sin(t * 1.5 + k)
            line(ctx, [(-150, y), (W + 150, y + 2)], WATER if night < 0.5 else hexc("#5A7AA0"),
                 3 + k * 0.5, 0.35 * water)
            line(ctx, [(200 + wob + k * 40, y - 2), (330 + wob + k * 40, y - 2)], WHITE, 2, 0.25 * water)
    if smoke > 0:
        rgba(ctx, hexc("#2A2A2A"), 0.25 * smoke)
        ctx.rectangle(-150, -150, W + 300, H + 300)
        ctx.fill()


def cane(ctx, x0, x1, base, h, t, n=16, c="#3F7A35", a=1.0):
    """A strip of tall sugarcane between x0 and x1, swaying leaves."""
    for k in range(n):
        x = lerp(x0, x1, (k + 0.5) / n) + 6 * math.sin(k * 7.1)
        hh = h * (0.85 + 0.15 * math.sin(k * 3.3))
        sway = 10 * math.sin(t * 1.6 + k * 0.7)
        line(ctx, [(x, base), (x + sway, base - hh)], shade(hexc(c), 0.75), 9, a)
        for j in range(4):
            y = base - hh * (0.35 + 0.18 * j)
            side = 1 if (j + k) % 2 else -1
            ctx.move_to(x + sway * (y - base) / -hh, y)
            ctx.curve_to(x + side * 40, y - 30, x + side * 80, y - 10, x + side * 105 + sway, y + 25)
            rgba(ctx, hexc(c), a)
            ctx.set_line_width(7)
            ctx.stroke()


def patton(ctx, x, y, s, t, sink=0.0, tilt=0.0, roll=0.0, smoke=0.0, flash=0.0, flip=False):
    """M47/M48-style Patton tank facing right (flip = facing left). sink 0..1 drops it into the mud, roll = track
    motion, smoke 0..1 = burnt-out black smoke column, flash = hit flash. No crew, no flags."""
    ctx.save()
    ctx.translate(x, y + 38 * sink * s)
    ctx.rotate(tilt)
    ctx.scale(-s if flip else s, s)
    # tracks
    rrect(ctx, -170, -58, 340, 58, 29)
    rgba(ctx, hexc("#2A2A24"))
    ctx.fill()
    for k in range(7):
        wx = -128 + k * 43
        circle(ctx, wx, -29, 19, hexc("#4A4A3C"))
        circle(ctx, wx, -29, 7, hexc("#2A2A24"))
    for k in range(17):                                        # tread links moving with roll
        tx = -165 + ((k * 21 + roll * 60) % 340)
        line(ctx, [(tx, -58), (tx, -50)], hexc("#555548"), 4)
    # hull (sloped front on the right)
    ctx.move_to(-175, -58)
    ctx.line_to(140, -58)
    ctx.line_to(190, -88)
    ctx.line_to(150, -110)
    ctx.line_to(-165, -108)
    ctx.close_path()
    rgba(ctx, PATTON if smoke < 0.5 else shade(PATTON, 0.45))
    ctx.fill()
    line(ctx, [(-165, -108), (150, -110)], shade(PATTON, 1.25), 4, 0.6)
    # rounded cast turret
    ctx.save()
    ctx.translate(-10, -140)
    ctx.scale(1.0, 0.5)
    circle(ctx, 0, 0, 92, shade(PATTON, 0.92) if smoke < 0.5 else shade(PATTON, 0.4))
    ctx.restore()
    rrect(ctx, -60, -192, 46, 22, 8)                           # commander's cupola
    rgba(ctx, shade(PATTON, 0.8) if smoke < 0.5 else shade(PATTON, 0.35))
    ctx.fill()
    # 90 mm gun with bore evacuator and blast deflector
    line(ctx, [(70, -146), (300, -150)], shade(PATTON, 0.75), 16)
    rrect(ctx, 175, -160, 46, 22, 8)
    rgba(ctx, shade(PATTON, 0.7))
    ctx.fill()
    rrect(ctx, 296, -160, 26, 22, 4)
    rgba(ctx, shade(PATTON, 0.6))
    ctx.fill()
    if flash > 0:
        glow(ctx, -10, -130, 260 * flash, FIRE, 0.9 * flash)
        circle(ctx, -10, -130, 90 * flash, hexc("#FFE08A"), 0.8 * flash)
    ctx.restore()
    if smoke > 0:                                              # smoke rises straight up in world space
        for k in range(9):
            u = ((t * 0.35 + k / 9) % 1.0)
            r = (40 + 90 * u) * s
            sx = x + s * (-10 + 50 * math.sin(k * 2.1 + u * 3))
            sy = y - s * 150 - u * 520 * s * smoke
            circle(ctx, sx, sy, r, hexc("#1C1C1C"), 0.55 * smoke * (1 - u))
        glow(ctx, x - 10 * s, y - 130 * s, 120 * s, FIRE, 0.35 * smoke * (0.7 + 0.3 * math.sin(t * 9)))


def mud_front(ctx, x, y, s, depth=1.0, t=0.0, spray=0.0):
    """Mud bank drawn over the lower tracks (the tank is IN the field), plus flying mud while the tracks spin."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-230, -40 * depth)
    for k in range(9):
        ctx.line_to(-230 + k * 57.5, -40 * depth - 12 * math.sin(k * 1.9 + 0.5))
    ctx.line_to(230, 30)
    ctx.line_to(-230, 30)
    ctx.close_path()
    rgba(ctx, shade(MUD, 0.85))
    ctx.fill()
    ctx.restore()
    if spray > 0:
        for k in range(10):
            u = (t * 2.2 + k / 10) % 1.0
            px = x - s * (150 + 160 * u) + s * 12 * math.sin(k)
            py = y - s * (20 + 150 * math.sin(u * math.pi) * (0.6 + 0.4 * rnd(k)))
            circle(ctx, px, py, s * (9 + 6 * rnd(k, 1)), MUD, 0.85 * spray * (1 - u))


def soldier(ctx, x, y, s, t, arm=0.0, flip=False, lean=0.0):
    """Indian soldier of 1965 (olive uniform, helmet with net); arm 0..1 lifts both arms to a wheel."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(lean)
    for side in (-1, 1):
        rrect(ctx, side * 14 - 10, -130, 20, 130, 6)
        rgba(ctx, shade(OLIVE, 0.8))
        ctx.fill()
    rrect(ctx, -34, -250, 68, 130, 12)
    rgba(ctx, OLIVE)
    ctx.fill()
    a = math.radians(70 - 95 * clamp(arm))
    for dy in (0, 14):
        line(ctx, [(28, -236 + dy), (28 + 84 * math.cos(a), -236 + dy + 84 * math.sin(a))], shade(OLIVE, 1.1), 15)
    circle(ctx, 0, -282, 28, SKIN)
    circle(ctx, 10, -286, 3.5, hexc("#1A1A1A"))
    ctx.move_to(-34, -286)
    ctx.curve_to(-30, -330, 30, -330, 34, -286)
    ctx.close_path()
    rgba(ctx, shade(OLIVE, 0.7))
    ctx.fill()
    ctx.restore()


def sluice(ctx, x, y, t, open_=0.0):
    """Brick canal gate: wheel on top, gate panel that rises with open_; canal water behind it."""
    rrect(ctx, x - 230, y - 190, 460, 190, 6)                  # canal bank wall
    rgba(ctx, hexc("#6E4E3A"))
    ctx.fill()
    for r in range(6):
        for c in range(9):
            bx = x - 230 + c * 52 + (26 if r % 2 else 0)
            if bx < x + 210:
                rrect(ctx, bx + 2, y - 188 + r * 31, 48, 27, 2)
                rgba(ctx, hexc("#8A5E44"), 0.9)
                ctx.fill()
    rrect(ctx, x - 80, y - 190, 160, 190, 4)                   # opening
    rgba(ctx, hexc("#18222E"))
    ctx.fill()
    if open_ > 0:                                              # water pouring out
        for k in range(7):
            u = (t * 1.8 + k / 7) % 1.0
            line(ctx, [(x - 70 + k * 23, y - 120 + 40 * open_), (x - 75 + k * 23 - 10, y + 10 + 50 * u)],
                 WATER, 12, 0.7 * open_)
    gy = y - 190 - 150 * ease_out_cubic(clamp(open_))
    rrect(ctx, x - 86, gy, 172, 190, 4)                         # gate panel
    rgba(ctx, hexc("#4A4A4A"))
    ctx.fill()
    for k in range(4):
        line(ctx, [(x - 86, gy + 30 + k * 42), (x + 86, gy + 30 + k * 42)], hexc("#2E2E2E"), 4)
    line(ctx, [(x - 8, gy), (x - 8, y - 380)], hexc("#3A3A3A"), 10)
    line(ctx, [(x + 8, gy), (x + 8, y - 380)], hexc("#3A3A3A"), 10)
    rrect(ctx, x - 110, y - 400, 220, 22, 6)                   # frame beam
    rgba(ctx, hexc("#3A3A3A"))
    ctx.fill()
    ang = t * 2.0 * clamp(open_ * 3)
    ctx.arc(x, y - 430, 48, 0, math.tau)                       # hand wheel
    rgba(ctx, hexc("#B03A2E"))
    ctx.set_line_width(9)
    ctx.stroke()
    for k in range(4):
        a = ang + k * math.pi / 2
        line(ctx, [(x, y - 430), (x + 48 * math.cos(a), y - 430 + 48 * math.sin(a))], hexc("#B03A2E"), 6)


def jeep(ctx, x, y, s, t, recoil=0.0, flash=0.0):
    """Indian jeep facing LEFT with a recoilless gun on a pedestal; Abdul Hamid crouched behind the sight."""
    ctx.save()
    ctx.translate(x + 18 * recoil * s, y)
    ctx.scale(s, s)
    for wx in (-120, 110):                                     # wheels
        circle(ctx, wx, -40, 42, hexc("#1E1E1A"))
        circle(ctx, wx, -40, 16, hexc("#5A5A48"))
    rrect(ctx, -190, -130, 380, 80, 14)                        # body
    rgba(ctx, OLIVE)
    ctx.fill()
    rrect(ctx, -200, -112, 40, 40, 8)                          # bonnet front (left)
    rgba(ctx, shade(OLIVE, 0.85))
    ctx.fill()
    line(ctx, [(-110, -130), (-80, -210)], hexc("#2A2E22"), 6)   # folded windscreen frame
    # Abdul Hamid behind the gun (helmet, eye at the sight)
    rrect(ctx, 20, -230, 64, 100, 12)
    rgba(ctx, shade(OLIVE, 1.12))
    ctx.fill()
    circle(ctx, 40, -258, 27, SKIN)
    circle(ctx, 22, -262, 3.5, hexc("#1A1A1A"))
    ctx.move_to(6, -262)
    ctx.curve_to(10, -305, 70, -305, 70, -262)
    ctx.close_path()
    rgba(ctx, shade(OLIVE, 0.7))
    ctx.fill()
    line(ctx, [(30, -220), (-20, -245)], shade(OLIVE, 1.1), 14)   # arm on the gun
    # recoilless rifle: long tube pointing left, breech venturi on the right
    line(ctx, [(60, -150), (60, -230)], hexc("#3A3E30"), 12)       # pedestal
    line(ctx, [(-330, -250), (170, -250)], hexc("#4C5440"), 22)
    rrect(ctx, 160, -266, 46, 32, 6)
    rgba(ctx, hexc("#3A3E30"))
    ctx.fill()
    rrect(ctx, -30, -282, 70, 18, 4)                           # sight / spotting rifle
    rgba(ctx, hexc("#2E3226"))
    ctx.fill()
    if flash > 0:
        glow(ctx, -345, -250, 180 * flash, FIRE, 0.95 * flash)
        circle(ctx, -345, -250, 55 * flash, hexc("#FFE6A0"), 0.9 * flash)
        for k in range(6):                                     # back-blast dust behind the breech
            circle(ctx, 230 + 40 * k, -250 + 10 * math.sin(k), (30 + 12 * k) * flash, hexc("#C8B090"),
                   0.5 * flash)
    ctx.restore()


def shell(ctx, x0, y0, x1, y1, u):
    """A round flying from (x0, y0) to (x1, y1): bright head plus a trail along its true flight angle."""
    if not 0 < u < 1:
        return
    x, y = lerp(x0, x1, u), lerp(y0, y1, u)
    ang = math.atan2(y1 - y0, x1 - x0)
    line(ctx, [(x - 90 * math.cos(ang), y - 90 * math.sin(ang)), (x, y)], GOLD, 6, 0.8)
    circle(ctx, x, y, 9, hexc("#FFF2C0"))


NAGAR_TANKS = [  # (x, y, scale, flip, smoke) - the field of abandoned Pattons, back to front
    (110, 895, 0.24, False, 0.0), (330, 900, 0.22, True, 0.25), (560, 893, 0.23, False, 0.0),
    (790, 900, 0.22, True, 0.0), (1000, 895, 0.23, False, 0.2),
    (60, 960, 0.38, True, 0.0), (360, 968, 0.37, False, 0.0), (680, 960, 0.38, True, 0.3),
    (980, 970, 0.38, False, 0.0),
    (200, 1110, 0.72, False, 0.35), (760, 1130, 0.75, True, 0.0),
]


def nagar_picture(ctx, t, pull=1.0):
    """Patton Nagar: a calm field full of abandoned tanks. pull 0..1 = camera pulls back from the nearest ones."""
    z = lerp(1.45, 1.0, ease_out_cubic(clamp(pull)))
    ctx.save()
    ctx.translate(540, 1000)
    ctx.scale(z, z)
    ctx.translate(-540, -1000)
    punjab(ctx, t, water=0.35)
    for x, y, s, flip, sm in NAGAR_TANKS:
        patton(ctx, x, y, s, t, sink=0.6, tilt=0.03 if flip else -0.03, smoke=sm, flip=flip)
        mud_front(ctx, x, y, s, depth=0.7)
    cane(ctx, -100, 120, 1110, 330, t, n=6, c="#3E6E30")
    cane(ctx, 960, 1180, 1110, 330, t, n=6, c="#3E6E30")
    ctx.restore()


def from_end(ctx, t, d_end=3.0, fade=0.55):
    """Frame 0 = the payoff picture (Patton Nagar); it dissolves into the live hook over the first `fade` seconds."""
    if t >= fade:
        return
    ctx.push_group()
    nagar_picture(ctx, d_end, pull=1.0)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(1 - ease_out_cubic(t / fade))


# ============================================================ scenes

class Hook(Cued):
    """Line 1 - the Pattons roll in from the left, then lurch and sink into the mud on PHANS."""
    def beats(self, d):
        return {"phans": self.cue("PHANS", d * 0.72)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["phans"], "thud")]

    def draw(self, ctx, t, d):
        ph = self.beats(d)["phans"]
        stuck = ease_out_cubic(clamp((t - ph) / 0.6))
        punjab(ctx, t, water=0.6)
        for i, (bx, by, s) in enumerate(((520, 975, 0.55), (170, 1120, 0.95))):
            adv = min(t, ph) * 22                              # they stop when they get stuck
            x = bx + adv
            jitter = 0 if stuck == 0 else 3 * math.sin(t * 40 + i) * (1 - stuck * 0.6)
            patton(ctx, x + jitter, by, s, t, sink=0.15 + 0.65 * stuck, tilt=-0.05 * stuck * (1 + i),
                   roll=t * (1.0 + 2.5 * stuck))
            mud_front(ctx, x, by, s, depth=0.5 + 0.6 * stuck, t=t, spray=stuck)
        cane(ctx, -80, 160, 1120, 420, t, n=7)
        cane(ctx, 900, 1160, 1120, 440, t, n=7)
        from_end(ctx, t)


class Nahar(Cued):
    """Line 2 - flashback at night: soldiers turn the canal gate wheel; water spreads over the field on PAANI."""
    def beats(self, d):
        return {"paani": self.cue("PAANI", d * 0.4)}

    def events(self, d):
        return [(0.1, "tick"), (self.beats(d)["paani"], "whoosh")]

    def draw(self, ctx, t, d):
        pa = self.beats(d)["paani"]
        op = clamp((t - pa + 0.6) / 1.2)
        spread = ease_out_cubic(clamp((t - pa) / max(0.5, d - pa)))
        punjab(ctx, t, night=1.0, water=0.0)
        # water sheet spreading right from the gate across the field
        if spread > 0:
            xe = lerp(380, W + 150, spread)
            ctx.move_to(380, 900)
            for k in range(12):
                ctx.line_to(lerp(380, xe, k / 11), 900 + 8 * math.sin(k * 1.7 + t * 2))
            ctx.line_to(xe, GROUND_Y + 80)
            ctx.line_to(380, GROUND_Y + 80)
            ctx.close_path()
            rgba(ctx, hexc("#4A6A90"), 0.55)
            ctx.fill()
            for k in range(6):
                y = 930 + k * 26
                line(ctx, [(420 + 30 * math.sin(t * 2 + k), y), (min(xe, 420 + 260 + 60 * k), y)],
                     hexc("#A8C8E8"), 3, 0.5)
        sluice(ctx, 300, 1000, t, open_=op)
        soldier(ctx, 150, 1080, 0.85, t, arm=0.9, lean=-0.08 * math.sin(t * 2.0))
        soldier(ctx, 470, 1080, 0.85, t, arm=0.9, flip=True, lean=0.08 * math.sin(t * 2.0))


class Hamid(Cued):
    """Line 3 - Abdul Hamid's jeep hidden in the sugarcane; the gun fires on SADHA at a stuck tank far left."""
    def beats(self, d):
        return {"fire": self.cue("SADHA", d * 0.8) + 0.2}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["fire"], "boom")]

    def draw(self, ctx, t, d):
        f = self.beats(d)["fire"]
        since = t - f
        flash = math.exp(-since * 4) if since >= 0 else 0.0
        rec = math.exp(-since * 6) if since >= 0 else 0.0
        z = 1.0 + 0.10 * clamp(t / max(f, 0.1))                # push in while he aims
        ctx.save()
        ctx.translate(700, 950)
        ctx.scale(z, z)
        ctx.translate(-700, -950)
        punjab(ctx, t, water=0.5)
        patton(ctx, 170, 960, 0.55, t, sink=0.75, tilt=-0.06, flash=clamp(1 - abs(since - 0.25) / 0.25)
               if since > 0 else 0.0)
        mud_front(ctx, 170, 960, 0.55, depth=1.0)
        cane(ctx, 470, 1220, 1020, 640, t, n=13, c="#2F6A2A")    # tall cane behind the jeep
        jeep(ctx, 760, 1130, 1.2, t, recoil=rec, flash=flash)
        cane(ctx, 400, 1220, 1150, 130, t, n=12, c="#3F8A35")    # low cane in front hides only the wheels
        shell(ctx, 760 - 1.2 * 345, 1130 - 1.2 * 250, 200, 880, clamp(since / 0.25) if since > 0 else 0)
        ctx.restore()


class Dhuan(Cued):
    """Line 4 - one after another the stuck Pattons flash and turn into black smoke."""
    TANKS = ((230, 950, 0.45), (820, 965, 0.5), (300, 1110, 0.82), (800, 1135, 0.78))

    def times(self, d):
        return [0.12 * d + i * 0.2 * d for i in range(len(self.TANKS))]

    def events(self, d):
        return [(tt, "boom") for tt in self.times(d)]

    def draw(self, ctx, t, d):
        hits = [t - tt for tt in self.times(d)]
        latest = max([h for h in hits if h >= 0], default=None)
        shake = 10 * math.exp(-latest * 6) if latest is not None else 0.0
        ctx.save()
        ctx.translate(shake * math.sin(t * 70), shake * math.cos(t * 63))
        punjab(ctx, t, water=0.5, smoke=sum(1 for h in hits if h >= 0) / len(hits))
        for (x, y, s), h, i in zip(self.TANKS, hits, range(4)):
            fl = clamp(1 - h / 0.4) if 0 <= h < 0.4 else 0.0
            sm = clamp(h / 0.6) if h >= 0 else 0.0
            patton(ctx, x, y, s, t, sink=0.7, tilt=0.04 if i % 2 else -0.04, smoke=sm, flash=fl, flip=i % 2 == 1)
            mud_front(ctx, x, y, s, depth=0.9)
        cane(ctx, -100, 140, 1130, 380, t, n=6)
        cane(ctx, 940, 1180, 1130, 380, t, n=6)
        ctx.restore()


class Nagar(Cued):
    """Line 5 - the payoff: a calm field of abandoned tanks; the camera pulls back on SAU (the loop lands on hook)."""
    def beats(self, d):
        return {"sau": self.cue("SAU", d * 0.6)}

    def events(self, d):
        return [(0.2, "shimmer"), (self.beats(d)["sau"], "soft_thud")]

    def draw(self, ctx, t, d):
        sau = self.beats(d)["sau"]
        pull = 0.35 * clamp(t / max(sau, 0.1)) + 0.65 * ease_out_cubic(clamp((t - sau) / 0.9))
        nagar_picture(ctx, t, pull=pull)


SCENE_CLASSES = {"hook": Hook, "nahar": Nahar, "hamid": Hamid, "dhuan": Dhuan, "nagar": Nagar}

UPLOAD = {
    "titles": [
        "Pakistan Ke Patton Tank Punjab Ke Kheton Mein Phans Gaye #shorts",
        "Patton Nagar: Jahan Karib 100 Tank Chhoot Gaye #shorts",
        "Abdul Hamid Aur Asal Uttar 1965: Paani Ka Jaal #shorts",
    ],
    "thumb_text": "PATTON NAGAR",
    "queries": ["asal uttar 1965", "patton nagar", "abdul hamid param vir chakra"],
    "description": """1965 ki jung mein Pakistan ke Patton tank Punjab ke Asal Uttar ke kheton mein ghuse - aur keechad mein phans
gaye. Bharatiya Sena ne pehle hi nahar ka paani kheton mein chhod diya tha. Ganne mein chhipe CQMH Abdul Hamid
(4 Grenadiers) ne jeep par lagi recoilless gun se ek ke baad ek Patton tank ude (Param Vir Chakra, maranoparant).
Bhikhiwind ke paas wo jagah aaj bhi "Patton Nagar" kehlaati hai - jahan karib 97 tank (Bharatiya aankda) chhoot gaye.

Debate: Asal Uttar ki jeet ka asli kaaran kya tha - paani ka jaal ya Abdul Hamid ki himmat?

Sources:
- Wikipedia: Battle of Asal Uttar
- Wikipedia: Abdul Hamid (soldier)
- Indian Defence Review: 1965 War - Battle of Assal Uttar
- The Tribune: Army marks Asal Uttar day
""",
    "tags": ["asal uttar 1965", "patton nagar", "abdul hamid", "param vir chakra", "1965 war", "patton tank",
             "khem karan", "indian army", "reality shift", "defence shorts", "military history"],
    "hashtags": ["#Shorts", "#IndianArmy", "#AbdulHamid"],
    "pinned_comment": "Asal Uttar ki jeet: PAANI KA JAAL ya ABDUL HAMID KI HIMMAT? 🤔 Aapke hisaab se asli game "
                      "changer kya tha - comments mein likhein! 🇮🇳🫡",
}


def thumbnail(ctx):
    punjab(ctx, 0.5, water=0.6)
    patton(ctx, 380, 1090, 0.9, 0.5, sink=0.7, tilt=-0.06, smoke=0.45)
    mud_front(ctx, 380, 1090, 0.9, depth=1.0)
    patton(ctx, 820, 930, 0.36, 0.5, sink=0.7, tilt=0.04, smoke=0.6, flip=True)
    mud_front(ctx, 820, 930, 0.36, depth=1.0)
    cane(ctx, 860, 1180, 1140, 420, 0.5, n=6)
    text(ctx, "PATTON NAGAR", 540, 210, 118, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "KEECHAD MEIN PHANSE", 540, 340, 92, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=18)
    text(ctx, "1965 ASAL UTTAR", 540, 1340, 104, SAFFRON, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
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
    story = importlib.import_module("shorts.patton_nagar")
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
