"""Reality Shift Short - "Siachen mein dastane utaro to kya hota hai" (~21s, 6 scenes). TEST: cause-and-effect
"what happens if" format with 2D cutaway / x-ray shots (user asked 14 Dec for a test in this style).

Facts (see SOURCES): at a wind chill near -50 C exposed skin can freeze in 10 minutes or less (NWS/NOAA chart: the
5- and 10-minute bands); in the cold the body narrows the blood vessels of hands and feet to keep the core warm;
at Siachen far more Indian soldiers have died from weather and terrain than from enemy fire (official figures:
869 deaths 1984-2015, under 3% in combat per Al Jazeera). No gore: the hand only turns pale and stiff.

Usage:
  python make.py siachen_dastane --kiki-export
  python make.py siachen_dastane --check
  python make.py siachen_dastane --preview
  python make.py siachen_dastane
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
from shorts.insas import snowy
from shorts.kusha_sudarshan_chakra import jawan

TOPIC = "SIACHEN FROSTBITE WHAT HAPPENS WITHOUT GLOVES MINUS 50 BODY CUTAWAY"
OUTPUTS = {"edge": "siachen_dastane_short.mp4", "files": "siachen_dastane_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "scan", "palette": "glacier", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.65
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 80            # >= 6 away from Dograi 92 / SIG716 102
MUSIC_STYLE = "ambient"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 26.0

PAL = lego.PALETTES["glacier"]
RED = hexc("#E2483A")
SKY = hexc("#5FD3FF")
ICE = hexc("#DCEAF5")
GOLD = hexc("#FFD166")
GREEN = hexc("#3DDC84")
NAVY = hexc("#0B1A33")
PURPLE = hexc("#7A4A9A")
SKIN_WARM = hexc("#C68B59")
SKIN_COLD = hexc("#B4D6F4")
GLOVE = hexc("#3E4A2C")
WHITE = (1.0, 1.0, 1.0)

SOURCES = [
    "NWS/NOAA wind chill chart: frostbite bands of 30, 10 and 5 minutes; e.g. -40 F air + 5 mph wind = -58 F "
    "(-50 C) wind chill, frostbite in 10 minutes or less - https://www.weather.gov/ama/WindChill , "
    "https://noaa.gov/jetstream/global/wind-chill",
    "Business Standard / Lok Sabha data: 869 Indian soldiers died at Siachen Apr 1984 - Dec 2015, most from "
    "climate and terrain - https://www.business-standard.com/article/specials/"
    "since-1984-2-indian-soldiers-have-died-every-month-in-siachen-116021200304_1.html",
    "Al Jazeera (2026): fewer than 3% of those lost on Siachen died in actual fighting - "
    "https://www.aljazeera.com/amp/news/longform/2026/6/12/"
    "mountain-of-war-the-india-pakistan-conflicts-deadliest-battle-zone",
]

SPEC = [
    {
        "key": "utaro",
        "accent": SKY,
        "text": "SIACHEN: MINUS 50",
        "visual": "Blizzard on the glacier, close-up of a gloved hand; thermometer drops to -50; glove flies off "
                  "on UTARO",
        "vo": [("hook", [
            ("सियाचिन में", "SIACHEN MEIN"),
            ("दस्ताने उतारो,", "DASTANE UTARO,"),
        ])],
    },
    {
        "key": "sunn",
        "accent": SKY,
        "text": "1 MINUTE",
        "visual": "Bare hand close-up, stopwatch runs to 1:00, tingle lines flicker then die out, skin turns bluish",
        "vo": [("build", [
            ("तो एक मिनट में", "TO EK MINUTE MEIN"),
            ("उंगलियां सुन्न हो जाती हैं।", "UNGLIYAN SUNN HO JAATI HAIN."),
        ])],
    },
    {
        "key": "khoon",
        "accent": RED,
        "text": "X-RAY: DIL PEHLE",
        "visual": "X-ray cutaway of chest and arm: heart pumps, red flow runs to the fingers, then the finger "
                  "vessels narrow and the flow slows on KAM while a warm ring holds round the heart",
        "vo": [("tell", [
            ("शरीर दिल को", "SHARIR DIL KO"),
            ("बचाने के लिए,", "BACHANE KE LIYE,"),
            ("उंगलियों की गर्मी", "UNGLIYON KI GARMI"),
            ("कम कर देता है।", "KAM KAR DETA HAI."),
        ])],
    },
    {
        "key": "barf",
        "accent": ICE,
        "text": "5 MINUTE",
        "visual": "Magnifier into the fingertip: round skin cells, white ice crystals grow between them on BARF",
        "vo": [("build", [
            ("पांच मिनट होते ही,", "5 MINUTE HOTE HI,"),
            ("खाल के अंदर", "KHAAL KE ANDAR"),
            ("बर्फ जमने लगती है।", "BARF JAMNE LAGTI HAI."),
        ])],
    },
    {
        "key": "pathar",
        "accent": ICE,
        "text": "10 MINUTE",
        "visual": "The hand goes pale white and stiff with frost sparkle, stopwatch at 10:00, a hard tock on SAKHT",
        "vo": [("punch", [
            ("दस मिनट के अंदर,", "10 MINUTE KE ANDAR,"),
            ("उंगलियां पत्थर जैसी", "UNGLIYAN PATTHAR JAISI"),
            ("सख्त होने लगती हैं।", "SAKHT HONE LAGTI HAIN."),
        ])],
    },
    {
        "key": "mausam",
        "accent": GREEN,
        "text": "SIACHEN KA SACH",
        "visual": "Roped jawans cross the glacier in a storm; a balance scale tips: small bullet vs heavy snowflake; "
                  "loop to frame 0",
        "vo": [("punch", [
            ("इसीलिए सियाचिन में,", "ISILIYE SIACHEN MEIN,"),
            ("जवान गोली से कम", "JAWAN GOLI SE KAM"),
            ("और मौसम से ज्यादा", "AUR MAUSAM SE ZYADA"),
            ("शहीद हुए हैं।", "SHAHEED HUE HAIN."),
        ])],
    },
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "SIACHEN": SKY, "UTARO": SKY, "EK": GOLD, "SUNN": SKY, "DIL": RED, "GARMI": RED, "KAM": RED, "5": GOLD,
    "BARF": SKY, "10": GOLD, "PATTHAR": SKY, "SAKHT": SKY, "GOLI": GOLD, "MAUSAM": SKY, "SHAHEED": GREEN,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".—")] = HOT[_k]


# ============================================================ helpers

def mix(c1, c2, k):
    k = clamp(k)
    return tuple(a + (b - a) * k for a, b in zip(c1, c2))


FINGERS = [(-80, 165, -0.10), (-27, 200, -0.03), (27, 192, 0.03), (80, 150, 0.11)]   # (base x, length, tilt)


def _tips():
    pts = []
    for fx, L, tilt in FINGERS:
        pts.append(((fx, -110), (fx + L * math.sin(tilt), -110 - L * math.cos(tilt))))
    pts.append(((-95, 10), (-190, -100)))                                             # thumb
    return pts


def _hand_shape(ctx, col, a=1.0, grow=0.0):
    """Palm, forearm, four fingers and thumb as round capsules in local space (hand points up)."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rrect(ctx, -110 - grow, -125 - grow, 220 + 2 * grow, 250 + 2 * grow, 70)
    rgba(ctx, col, a)
    ctx.fill()
    rrect(ctx, -82 - grow, 60, 164 + 2 * grow, 520, 50)
    ctx.fill()
    for (bx, by), (tx, ty) in _tips():
        w = 58 if bx == -95 else 50
        line(ctx, [(bx, by), (tx, ty)], col, w + 2 * grow, a)
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)


def hand(ctx, x, y, s, t, frost=0.0, xray=0.0, flow=1.0, glove=0.0, ice=0.0, tremble=0.0, ang=0.0):
    """Big close-up hand (fingers up, forearm down). frost 0..1 = warm skin -> pale icy; xray 0..1 = cutaway with
    bones and the artery; flow 0..1 = blood reaching the fingers; glove 0 = gloved, 1 = glove pulled off and gone;
    ice = crystals on the finger tips; tremble = shiver."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang + 0.03 * tremble * math.sin(t * 40))
    ctx.scale(s, s)
    skin = mix(SKIN_WARM, SKIN_COLD, frost)
    _hand_shape(ctx, shade(skin, 0.7), 1.0, grow=5)
    _hand_shape(ctx, skin)
    for (bx, by), (tx, ty) in _tips()[:4]:                                 # knuckle creases
        for f in (0.38, 0.68):
            cx, cy = lerp(bx, tx, f), lerp(by, ty, f)
            line(ctx, [(cx - 14, cy), (cx + 14, cy)], shade(skin, 0.75), 3, 0.7)
    if frost > 0:                                                          # frost sparkle
        for i in range(26):
            px = -150 + 300 * rnd(i, 1.1)
            py = -320 + 380 * rnd(i, 2.3)
            circle(ctx, px, py, 3 + 3 * rnd(i, 5.5), WHITE, frost * (0.4 + 0.5 * math.sin(t * 5 + i) ** 2))
    if xray > 0:
        _hand_shape(ctx, NAVY, 0.88 * xray)
        bone = mix(WHITE, SKY, 0.3)
        for (bx, by), (tx, ty) in _tips():                                 # finger bones in 3 segments
            for k in range(3):
                u0, u1 = k / 3 + 0.03, (k + 1) / 3 - 0.03
                line(ctx, [(lerp(bx, tx, u0), lerp(by, ty, u0)), (lerp(bx, tx, u1), lerp(by, ty, u1))],
                     bone, 14, 0.75 * xray)
            line(ctx, [(bx * 0.4, 80), (bx * 0.95, by + 15)], bone, 12, 0.6 * xray)  # palm bones
        for dx in (-36, 36):                                               # forearm bones
            line(ctx, [(dx, 120), (dx * 1.1, 560)], bone, 20, 0.6 * xray)
        blood = mix(RED, PURPLE, 1 - flow)
        line(ctx, [(0, 600), (0, 40)], RED, 12, xray)                      # main artery
        for (bx, by), (tx, ty) in _tips():
            line(ctx, [(0, 40), (bx, by), (tx * 0.96, ty * 0.96)], blood, 3 + 7 * flow, xray)
        for k in range(10):                                                # blood cells moving up the arm
            u = (t * 0.9 + k / 10) % 1
            circle(ctx, 0, lerp(600, 40, u), 7, hexc("#FF8A80"), xray)
        for j, ((bx, by), (tx, ty)) in enumerate(_tips()):                 # ... and slowing in the fingers
            for k in range(3):
                u = (t * 0.9 * flow + k / 3 + j * 0.13) % 1
                circle(ctx, lerp(bx, tx, u), lerp(by, ty, u), 5, hexc("#FF8A80"), xray * (0.25 + 0.75 * flow))
    if ice > 0:
        for (bx, by), (tx, ty) in _tips():
            crystal(ctx, tx, ty, 26 * ice, t)
    if glove < 1:                                                          # the glove, pulled up and away
        g = ease_out_cubic(clamp(glove))
        ctx.save()
        ctx.translate(260 * g, -520 * g)
        ctx.rotate(0.9 * g)
        _hand_shape(ctx, shade(GLOVE, 0.7), 1.0 - g * 0.3, grow=12)
        _hand_shape(ctx, GLOVE, 1.0 - g * 0.3, grow=7)
        line(ctx, [(-90, 70), (90, 70)], shade(GLOVE, 1.3), 14, 1.0 - g * 0.3)
        ctx.restore()
    ctx.restore()


def crystal(ctx, x, y, r, t, a=1.0):
    """Six-arm ice crystal."""
    if r <= 1:
        return
    for k in range(6):
        ang = k * math.pi / 3 + 0.2 * math.sin(t * 0.5)
        ex, ey = x + r * math.cos(ang), y + r * math.sin(ang)
        line(ctx, [(x, y), (ex, ey)], WHITE, max(2.0, r * 0.12), a)
        for f in (0.5,):
            mx, my = x + r * f * math.cos(ang), y + r * f * math.sin(ang)
            for side in (-1, 1):
                b = ang + side * 0.7
                line(ctx, [(mx, my), (mx + r * 0.3 * math.cos(b), my + r * 0.3 * math.sin(b))], WHITE,
                     max(1.5, r * 0.08), a)
    glow(ctx, x, y, r * 1.3, SKY, 0.25 * a)


def blizzard(ctx, t, n=70, a=0.75, wind=1.0):
    for i in range(n):
        sp = 300 + 300 * rnd(i, 2.2)
        x = (rnd(i, 1.3) * (W + 400) - t * sp * wind) % (W + 400) - 200
        y = (rnd(i, 4.1) * H + t * sp * 0.4) % H
        line(ctx, [(x, y), (x + 26 * wind, y - 8)], WHITE, 2 + 3 * rnd(i, 7.7), a)


def glacier(ctx, t, dim=0.0):
    snowy(ctx, t)
    if dim > 0:
        rgba(ctx, NAVY, dim)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()


def thermometer(ctx, x, y, h, level, t):
    """Wall thermometer; level 1 = warm (full), 0 = minus 50 (almost empty)."""
    rrect(ctx, x - 36, y - h - 30, 72, h + 90, 36)
    rgba(ctx, hexc("#101826"), 0.8)
    ctx.fill()
    rrect(ctx, x - 12, y - h, 24, h, 12)
    rgba(ctx, WHITE, 0.9)
    ctx.fill()
    col = mix(SKY, RED, level)
    fill = h * (0.06 + 0.9 * level)
    rrect(ctx, x - 8, y - fill, 16, fill, 8)
    rgba(ctx, col)
    ctx.fill()
    circle(ctx, x, y + 18, 26, col)
    for k in range(6):
        line(ctx, [(x + 14, y - h + k * h / 6), (x + 26, y - h + k * h / 6)], hexc("#8899AA"), 3)
    if level < 0.2:
        text(ctx, "-50", x, y - h - 70, 54, SKY, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=8)


def stopwatch(ctx, x, y, r, frac, label, c=GOLD):
    circle(ctx, x, y, r + 10, hexc("#101826"), 0.85)
    ctx.arc(x, y, r, 0, math.tau)
    rgba(ctx, WHITE, 0.9)
    ctx.set_line_width(7)
    ctx.stroke()
    if frac > 0:
        ctx.move_to(x, y)
        ctx.arc(x, y, r - 8, -math.pi / 2, -math.pi / 2 + math.tau * clamp(frac))
        ctx.close_path()
        rgba(ctx, c, 0.45)
        ctx.fill()
    rrect(ctx, x - 14, y - r - 26, 28, 18, 4)
    rgba(ctx, WHITE, 0.9)
    ctx.fill()
    text(ctx, label, x, y + 4, r * 0.55, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=6)


# ============================================================ scenes

class Utaro(Cued):
    def beats(self, d):
        return {"u": self.cue("UTARO", d * 0.5)}

    def events(self, d):
        return [(0.02, "whoosh"), (self.beats(d)["u"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        glacier(ctx, t, 0.25)
        thermometer(ctx, 150, 760, 380, 1 - ease_out_cubic(clamp(t / max(0.4, b["u"]))), t)
        z = 1.0 + 0.06 * t / max(0.5, d)
        hand(ctx, 620, 1060, 1.12 * z, t, glove=clamp((t - b["u"] + 0.15) / 0.6), tremble=0.6)
        blizzard(ctx, t)


class Sunn(Cued):
    def beats(self, d):
        return {"s": self.cue("SUNN", d * 0.65)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["s"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        glacier(ctx, t, 0.35)
        k = clamp(t / max(0.5, b["s"]))
        hand(ctx, 620, 1060, 1.12, t, frost=0.35 * k, glove=1.0, tremble=1.0 - k)
        tingle = (1 - k) * (0.5 + 0.5 * math.sin(t * 30))
        for (bx, by), (tx, ty) in _tips():                                 # pins-and-needles flickers
            px, py = 620 + tx * 1.12, 1060 + ty * 1.12
            for j in range(3):
                a0 = -math.pi / 2 + (j - 1) * 0.6
                line(ctx, [(px + 30 * math.cos(a0), py + 30 * math.sin(a0)),
                           (px + 50 * math.cos(a0) + 6, py + 50 * math.sin(a0)),
                           (px + 70 * math.cos(a0), py + 70 * math.sin(a0))], GOLD, 4, tingle)
        stopwatch(ctx, 880, 330, 95, k, "1:00" if k >= 1 else f"0:{int(60 * k):02d}")
        blizzard(ctx, t, a=0.5)


class Khoon(Cued):
    def beats(self, d):
        return {"dil": self.cue("DIL", d * 0.2), "kam": self.cue("KAM", d * 0.8)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["dil"], "thud"), (b["kam"], "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.RadialGradient(540, 760, 80, 540, 760, 900)
        g.add_color_stop_rgb(0, *hexc("#13284A"))
        g.add_color_stop_rgb(1, *hexc("#050A16"))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for k in range(14):                                                # scan grid
            line(ctx, [(k * 80, 150), (k * 80, 1250)], SKY, 1, 0.12)
            line(ctx, [(0, 150 + k * 80), (W, 150 + k * 80)], SKY, 1, 0.12)
        # torso outline with heart, arm runs right to the hand
        ctx.save()
        ctx.translate(250, 760)
        rrect(ctx, -190, -330, 330, 640, 120)
        rgba(ctx, NAVY, 0.9)
        ctx.fill_preserve()
        rgba(ctx, SKY, 0.8)
        ctx.set_line_width(5)
        ctx.stroke()
        circle(ctx, -25, -420, 90, NAVY, 0.9)
        ctx.arc(-25, -420, 90, 0, math.tau)
        rgba(ctx, SKY, 0.8)
        ctx.stroke()
        for k in range(5):                                                 # ribs
            ctx.arc(-25, -170 + k * 55, 120, math.pi * 1.1, math.pi * 1.9)
            rgba(ctx, WHITE, 0.35)
            ctx.set_line_width(8)
            ctx.stroke()
        ctx.restore()
        cut = clamp((t - b["kam"] + 0.4) / 0.9)
        flow = 1 - 0.8 * cut
        beat = 1 + 0.12 * max(0.0, math.sin(t * 7)) ** 6
        hx, hy = 270, 680
        if t > b["dil"] - 0.2:                                             # warm shield round the core
            ring = clamp((t - b["dil"] + 0.2) / 0.5)
            ctx.arc(hx, hy, 150 + 10 * math.sin(t * 3), 0, math.tau)
            rgba(ctx, GOLD, 0.7 * ring)
            ctx.set_line_width(8)
            ctx.stroke()
            glow(ctx, hx, hy, 260, hexc("#FFB060"), 0.3 * ring)
        glow(ctx, hx, hy, 120 * beat, RED, 0.6)
        ctx.save()                                                         # heart
        ctx.translate(hx, hy)
        ctx.scale(beat, beat)
        ctx.move_to(0, 40)
        ctx.curve_to(-70, -10, -50, -70, 0, -35)
        ctx.curve_to(50, -70, 70, -10, 0, 40)
        rgba(ctx, RED)
        ctx.fill()
        ctx.restore()
        line(ctx, [(hx + 30, hy), (340, 700)], RED, 12)                    # artery to the arm
        for k in range(5):
            u = (t * 0.9 + k / 5) % 1
            circle(ctx, lerp(hx + 30, 340, u), lerp(hy, 700, u), 7, hexc("#FF8A80"))
        hand(ctx, 770, 700, 0.75, t, xray=1.0, flow=flow, glove=1.0, ang=math.pi / 2, frost=0.4 * cut)


class Barf(Cued):
    def beats(self, d):
        return {"b": self.cue("BARF", d * 0.65)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["b"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        glacier(ctx, t, 0.55)
        hand(ctx, 260, 1240, 0.7, t, frost=0.55, glove=1.0)
        cx, cy, r = 600, 760, 360
        tip = (260 + (-27) * 0.7, 1240 - 300 * 0.7)
        line(ctx, [tip, (cx - r * 0.75, cy + r * 0.66)], WHITE, 4, 0.6)    # magnifier leader line
        ctx.save()
        ctx.arc(cx, cy, r, 0, math.tau)
        ctx.clip()
        ctx.rectangle(cx - r, cy - r, 2 * r, 2 * r)
        rgba(ctx, hexc("#E9A9A0"))
        ctx.fill()
        for i in range(28):                                                # skin cells
            px = cx - r + 2 * r * rnd(i, 3.1)
            py = cy - r + 2 * r * rnd(i, 8.4)
            rr = 46 + 22 * rnd(i, 1.9)
            circle(ctx, px, py, rr, hexc("#F4C4B8"))
            ctx.arc(px, py, rr, 0, math.tau)
            rgba(ctx, hexc("#C47A70"))
            ctx.set_line_width(4)
            ctx.stroke()
            circle(ctx, px + 8, py - 6, rr * 0.25, hexc("#B05A64"), 0.8)
        grow = clamp((t - b["b"] + 0.8) / 1.4)
        for i in range(16):                                                # ice crystals between the cells
            px = cx - r * 0.85 + 1.7 * r * rnd(i, 6.6)
            py = cy - r * 0.85 + 1.7 * r * rnd(i, 9.2)
            crystal(ctx, px, py, 55 * clamp(grow * 1.4 - rnd(i, 4.4) * 0.4), t)
        rgba(ctx, SKY, 0.18 * grow)
        ctx.rectangle(cx - r, cy - r, 2 * r, 2 * r)
        ctx.fill()
        ctx.restore()
        ctx.arc(cx, cy, r, 0, math.tau)
        rgba(ctx, WHITE)
        ctx.set_line_width(12)
        ctx.stroke()
        stopwatch(ctx, 900, 300, 85, 0.5, "5:00")


class Pathar(Cued):
    def beats(self, d):
        return {"s": self.cue("SAKHT", d * 0.75)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["s"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        glacier(ctx, t, 0.4)
        k = clamp(t / max(0.5, b["s"]))
        hand(ctx, 600, 1080, 1.12, t, frost=0.55 + 0.45 * k, glove=1.0, ice=k)
        if t > b["s"]:                                                     # hard knock flash
            u = t - b["s"]
            glow(ctx, 600, 760, 260, WHITE, 0.6 * math.exp(-u * 4))
        stopwatch(ctx, 880, 320, 95, 1.0, "10:00", c=SKY)
        blizzard(ctx, t, a=0.6)


def scale_beam(ctx, x, y, t, tip):
    """Balance scale: small bullet on the left pan, big snowflake on the right; tip 0..1 sinks the right pan."""
    ang = 0.32 * ease_out_cubic(clamp(tip))
    line(ctx, [(x, y), (x, y + 330)], hexc("#C8CCD4"), 14)
    rrect(ctx, x - 90, y + 320, 180, 26, 8)
    rgba(ctx, hexc("#C8CCD4"))
    ctx.fill()
    dx, dy = 230 * math.cos(ang), 230 * math.sin(ang)
    line(ctx, [(x - dx, y - dy), (x + dx, y + dy)], GOLD, 12)
    circle(ctx, x, y, 16, GOLD)
    for sx, sy, right in ((x - dx, y - dy, False), (x + dx, y + dy, True)):
        line(ctx, [(sx, sy), (sx - 60, sy + 120)], WHITE, 3, 0.8)
        line(ctx, [(sx, sy), (sx + 60, sy + 120)], WHITE, 3, 0.8)
        ctx.save()
        ctx.translate(sx, sy + 120)
        ctx.scale(1, 0.25)
        ctx.arc(0, 0, 80, 0, math.pi)
        ctx.restore()
        rgba(ctx, GOLD)
        ctx.fill()
        if right:
            crystal(ctx, sx, sy + 70, 60, t)
        else:
            rrect(ctx, sx - 9, sy + 84, 18, 34, 5)
            rgba(ctx, GOLD)
            ctx.fill()
            ctx.arc(sx, sy + 84, 9, math.pi, 0)
            rgba(ctx, hexc("#C86A3A"))
            ctx.fill()


class Mausam(Cued):
    def beats(self, d):
        return {"m": self.cue("MAUSAM", d * 0.6)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["m"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        glacier(ctx, t, 0.15)
        for i in range(4):                                                 # roped patrol on the glacier
            x = 160 + i * 230 + 30 * t
            jawan(ctx, x, 1180, 0.55, t + i, "stand")
        pts = [(160 + i * 230 + 30 * t + 20, 1030) for i in range(4)]
        line(ctx, pts, hexc("#E2483A"), 4, 0.9)
        scale_beam(ctx, 540, 430, t, (t - b["m"] + 0.3) / 0.8)
        blizzard(ctx, t, a=0.6, wind=1.3)
        if t > d - 0.45:                                                   # loop back into the hook's first frame
            ctx.push_group()
            Utaro().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.45)) / 0.45))


SCENES = [Utaro, Sunn, Khoon, Barf, Pathar, Mausam]
SCENE_CLASSES = {"utaro": Utaro, "sunn": Sunn, "khoon": Khoon, "barf": Barf, "pathar": Pathar, "mausam": Mausam}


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
        "Siachen Mein Dastane Utaro To Kya Hota Hai? 10 Minute Ka Sach #shorts",
        "Minus 50 Mein 10 Minute Bina Dastane: Ungliyon Ke Andar Kya Hota Hai? #shorts",
        "Siachen: Goli Se Kam, Mausam Se Zyada #shorts",
    ],
    "title": "Siachen Mein Dastane Utaro To Kya Hota Hai? 10 Minute Ka Sach #shorts",
    "thumb_text": "DASTANE UTARO TO",
    "queries": ["siachen glacier frostbite", "siachen minus 50", "frostbite kaise hota hai", "siachen soldiers"],
    "description": (
        "Siachen mein dastane utaro to kya hota hai? Minus 50 ki thand aur tez hawa mein khuli khaal 10 minute "
        "ya usse bhi kam mein jam sakti hai (frostbite). Pehle ungliyan sunn hoti hain, phir shareer dil aur "
        "andar ke angon ko bachane ke liye haath-pair ka khoon kam kar deta hai, aur khaal ke andar barf jamne "
        "lagti hai. Isiliye Siachen par 1984 se ab tak zyadatar Bharatiya jawan dushman ki goli se nahi, mausam "
        "aur pahad se shaheed hue hain.\n\n"
        "Tum minus 50 mein bina dastane kitne minute tik paoge? Comment mein likho.\n\n"
        "Sources: NWS/NOAA wind chill chart, Lok Sabha data (Business Standard), Al Jazeera.\n\n"
        "#Shorts #Siachen #IndianArmy #Frostbite #RealityShift"
    ),
    "tags": [
        "siachen", "siachen glacier", "frostbite", "siachen soldiers", "minus 50 degree", "indian army siachen",
        "what happens if", "reality shift", "science shorts",
    ],
    "hashtags": ["#Shorts", "#Siachen", "#IndianArmy"],
    "pinned_comment": "Siachen ka sabse bada dushman kaun - THAND, OXYGEN ki kami ya BARFILA TOOFAN? Aur tum "
                      "minus 50 mein bina dastane kitne minute tik paoge? 👇",
}


def thumbnail(ctx):
    glacier(ctx, 0.5, 0.3)
    glow(ctx, 560, 1250, 420, SKY, 0.35)
    hand(ctx, 560, 1420, 1.25, 0.5, frost=0.9, xray=0.0, glove=1.0, ice=0.9)
    stopwatch(ctx, 880, 800, 110, 1.0, "10:00", c=SKY)
    blizzard(ctx, 0.5, a=0.5)
    text(ctx, "DASTANE UTARO TO", 540, 250, 104, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=18)
    text(ctx, "10 MINUTE MEIN", 540, 390, 110, SKY, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "SIACHEN -50", 540, 520, 76, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    text(ctx, "REALITY SHIFT", 540, 1780, 42, WHITE, a=0.75)


def main() -> None:
    from core import upload_kit
    story = importlib.import_module("shorts.siachen_dastane")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
