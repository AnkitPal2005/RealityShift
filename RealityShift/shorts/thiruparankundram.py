"""Reality Shift Short: Thiruparankundram Murugan Temple Deepathoon Supreme Court Case (~22s, 5 scenes).

Verified facts (Nov 2026):
- Dispute over lighting Karthigai Deepam atop the Deepathoon stone pillar on Thiruparankundram hill (Madurai, TN).
- CM C. Joseph Vijay's TVK government cited communal harmony/law-and-order and filed a review petition; the lamp
  was not lit at Deepathoon on 24 Nov 2026.
- BJP criticized the state government for defying the Supreme Court order and protested across Tamil Nadu.
- On 27 Nov 2026, the Supreme Court issued contempt notices to top TN officials, suspended the temple Board of
  Trustees, appointed two retired HC judges as receivers, and handed hill security to the CRPF.
- On 28 Nov 2026, Karthigai Deepam was lit at Deepathoon under CRPF protection.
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

TOPIC = "THIRUPARANKUNDRAM MURUGAN TEMPLE VIJAY BJP SUPREME COURT CRPF"
OUTPUTS = {"edge": "thiruparankundram_short.mp4", "files": "thiruparankundram_short.mp4"}
LEGO = {"header": "intel", "caption": "typewriter", "transition": "scan", "palette": "glacier", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 78
MUSIC_STYLE = "tension"
KIKI_PAUSE_MS = 150
MAX_SECONDS = 30.0

PAL = lego.PALETTES["glacier"]
SAFFRON = hexc("#FF9933")
GOLD = hexc("#FFD84D")
RED = hexc("#FF4D6D")
ICE = hexc("#9FE3FF")
KHAKI = hexc("#5B6342")
STONE = hexc("#4A4E69")
SKIN_M = hexc("#C68B59")
SKIN_L = hexc("#D6A074")
HAIR_DARK = hexc("#1B1924")
WHITE = (1.0, 1.0, 1.0)
GROUND_Y = 1080

SOURCES = [
    "The Hindu / India Today (Nov 2026): Thiruparankundram Deepathoon dispute, TVK govt review petition citing law & order, SC order (27 Nov) & lighting under CRPF (28 Nov).",
    "IndiaTimes / Print (Nov 2026): BJP protests criticizing TVK govt over non-compliance with Supreme Court directive.",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "Detailed CRPF guards in tactical gear flanking Thiruparankundram hill under Supreme Court scales",
        "vo": [("hook", [("सुप्रीम कोर्ट ने तमिलनाडु सरकार से", "SUPREME COURT NE TAMILNADU SARKAR SE"),
                         ("मंदिर की कमान छीनकर", "MANDIR KI KAMAAN CHHEENKAR"),
                         ("सीआरपीएफ को सौंप दी।", "CRPF KO SAUMP DI.")])],
    },
    {
        "key": "order",
        "accent": ICE,
        "text": "",
        "visual": "CM Vijay beside the unlit Deepathoon pillar with an administrative REVIEW/BLOCKED stamp",
        "vo": [("build", [("पहाड़ पर दीप जलाने का आदेश", "PAHAAD PAR DEEP JALANE KA AADESH"),
                          ("विजय सरकार ने खुलेआम टाल दिया।", "VIJAY SARKAR NE KHULEAAM TAAL DIYA.")])],
    },
    {
        "key": "politics",
        "accent": SAFFRON,
        "text": "",
        "visual": "PM Modi / BJP and CM Vijay face off over court order vs law-and-order",
        "vo": [("tell", [("बीजेपी ने इसे कोर्ट की अवमानना बताया", "BJP NE ISE COURT KI AVMAANNA BATAYA"),
                         ("और सरकार ने", "AUR SARKAR NE"),
                         ("शांति का हवाला दिया।", "SHANTI KA HAWALA DIYA.")])],
    },
    {
        "key": "judges",
        "accent": GOLD,
        "text": "",
        "visual": "Two retired High Court judges with silver hair & glasses beside golden scales and CONTEMPT NOTICE",
        "vo": [("punch", [("सख्त सुप्रीम कोर्ट ने", "SAKHT SUPREME COURT NE"),
                          ("अफसरों को तलब किया और", "AFSARON KO TALAB KIYA AUR"),
                          ("मंदिर बोर्ड हटा दिया।", "MANDIR BOARD HATA DIYA.")])],
    },
    {
        "key": "deepam",
        "accent": SAFFRON,
        "text": "",
        "visual": "Detailed CRPF guards stand guard as Karthigai Deepam blazes atop the Deepathoon pillar",
        "vo": [("punch", [("सीआरपीएफ के कड़े पहरे में", "CRPF KE KADE PAHRE MEIN"),
                          ("पहाड़ पर कार्तिक दीपम", "PAHAAD PAR KARTHIK DEEPAM"),
                          ("जलाया गया।", "JALAYA GAYA.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]

HOT = {
    "SUPREME": GOLD, "COURT": GOLD, "CHHEENKAR": RED, "CRPF": RED,
    "TAMILNADU": ICE, "VIJAY": ICE, "KHULEAAM": RED, "TAAL": RED,
    "BJP": SAFFRON, "AVMAANNA": RED, "SHANTI": ICE, "SAKHT": RED,
    "TALAB": RED, "HATA": RED, "KARTHIK": SAFFRON, "DEEPAM": GOLD, "JALAYA": SAFFRON,
}


# ============================================================ detailed character & bg helpers

def night_sky(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    g.add_color_stop_rgba(0.0, *hexc("#070B18"), 1.0)
    g.add_color_stop_rgba(0.6, *hexc("#121A36"), 1.0)
    g.add_color_stop_rgba(1.0, *hexc("#1E284A"), 1.0)
    ctx.rectangle(-80, 0, W + 160, GROUND_Y)
    ctx.set_source(g)
    ctx.fill()
    for i in range(36):
        sx = (i * 197 + 43) % W
        sy = 140 + (i * 113) % 520
        circle(ctx, sx, sy, 1.5 + (i % 2), WHITE, 0.35 + 0.25 * math.sin(t * 2 + i))


def draw_face(ctx, x, y, r, skin, t, mood="calm", look=(0.0, 0.0), stubble=False, glasses=False, moustache=False):
    """Expressive cartoon-realism face with ears, eyes, brows, nose, and mouth."""
    ctx.save()
    ctx.translate(x, y)
    # Neck
    rrect(ctx, -r * 0.32, r * 0.65, r * 0.64, r * 0.55, 8)
    rgba(ctx, skin, 0.92)
    ctx.fill()
    # Ears
    for side in (-1, 1):
        ctx.save()
        ctx.translate(side * r * 0.95, 0)
        ctx.scale(0.35, 0.55)
        circle(ctx, 0, 0, r * 0.55, skin)
        ctx.restore()
    # Head base
    ctx.save()
    ctx.scale(0.92, 1.05)
    circle(ctx, 0, 0, r, skin)
    ctx.restore()

    # Subtle stubble/beard jaw
    if stubble:
        ctx.arc(0, r * 0.12, r * 0.88, 0.18 * math.pi, 0.82 * math.pi)
        rgba(ctx, HAIR_DARK, 0.32)
        ctx.fill()

    # Eyes (sclera + iris + pupil + highlight)
    ex_off = r * 0.34
    ey_off = -r * 0.12
    er = r * 0.18
    blink = 0.15 if (int(t * 1.3) % 7 == 0 and (t * 1.3) % 1.0 < 0.08) else 1.0
    for side in (-1, 1):
        ex = side * ex_off
        ctx.save()
        ctx.translate(ex, ey_off)
        ctx.scale(1.0, blink)
        circle(ctx, 0, 0, er, WHITE)
        circle(ctx, look[0] * er * 0.35, look[1] * er * 0.35, er * 0.58, hexc("#2B1D14"))
        circle(ctx, look[0] * er * 0.35, look[1] * er * 0.35, er * 0.28, (0, 0, 0))
        circle(ctx, -er * 0.25, -er * 0.25, er * 0.18, WHITE)
        ctx.restore()

        # Eyebrow
        tilt = 0.16 * side if mood == "stern" else (-0.08 * side if mood == "speak" else 0.0)
        ctx.save()
        ctx.translate(ex, ey_off - er * 1.55)
        ctx.rotate(tilt)
        line(ctx, [(-er * 1.1, 0), (er * 1.1, 0)], HAIR_DARK, max(3.0, r * 0.09))
        ctx.restore()

        if glasses:
            ctx.arc(ex, ey_off, er * 1.45, 0, math.tau)
            rgba(ctx, GOLD, 0.9)
            ctx.set_line_width(2.5)
            ctx.stroke()
    if glasses:
        line(ctx, [(-ex_off + er * 1.45, ey_off), (ex_off - er * 1.45, ey_off)], GOLD, 2.5)

    # Nose
    line(ctx, [(0, -r * 0.04), (-r * 0.08, r * 0.22), (r * 0.06, r * 0.25)], hexc("#8C5835"), max(2.0, r * 0.06))

    # Moustache
    if moustache:
        ctx.move_to(-r * 0.32, r * 0.40)
        ctx.curve_to(-r * 0.12, r * 0.30, r * 0.12, r * 0.30, r * 0.32, r * 0.40)
        rgba(ctx, HAIR_DARK, 0.92)
        ctx.set_line_width(max(3.5, r * 0.11))
        ctx.stroke()

    # Mouth
    my = r * 0.52
    if mood == "speak":
        ctx.save()
        ctx.translate(0, my)
        ctx.scale(1.0, 0.55 + 0.25 * abs(math.sin(t * 8)))
        circle(ctx, 0, 0, r * 0.20, hexc("#5A1E1E"))
        ctx.restore()
    elif mood == "stern":
        line(ctx, [(-r * 0.24, my + 2), (0, my - 2), (r * 0.24, my + 2)], hexc("#5A2E1E"), max(2.5, r * 0.07))
    else:
        ctx.move_to(-r * 0.24, my)
        ctx.curve_to(-r * 0.08, my + r * 0.12, r * 0.08, my + r * 0.12, r * 0.24, my)
        rgba(ctx, hexc("#5A2E1E"), 0.9)
        ctx.set_line_width(max(2.5, r * 0.07))
        ctx.stroke()

    ctx.restore()


def hill_and_gopuram(ctx, t, lit=False):
    night_sky(ctx, t)
    pts = [(-80, GROUND_Y), (140, 820), (340, 650), (540, 560), (740, 640), (940, 810), (W + 80, GROUND_Y)]
    ctx.move_to(*pts[0])
    for px, py in pts[1:]:
        ctx.line_to(px, py)
    ctx.close_path()
    rgba(ctx, hexc("#1B2038"), 1.0)
    ctx.fill()

    gx, gy = 250, 840
    for tier in range(4):
        tw = 130 - tier * 24
        th = 42
        rrect(ctx, gx - tw / 2, gy - tier * th - th, tw, th, 4)
        rgba(ctx, hexc("#2B3252"), 0.95)
        ctx.fill()
        line(ctx, [(gx - tw / 2, gy - tier * th), (gx + tw / 2, gy - tier * th)], GOLD, 2, a=0.45)

    px, py = 540, 560
    rrect(ctx, px - 24, py - 150, 48, 155, 6)
    rgba(ctx, STONE, 1.0)
    ctx.fill()
    rrect(ctx, px - 36, py - 166, 72, 22, 5)
    rgba(ctx, hexc("#64698A"), 1.0)
    ctx.fill()

    if lit:
        pulse = 1.0 + 0.14 * math.sin(t * 7)
        glow(ctx, px, py - 210, 260 * pulse, SAFFRON, 0.55)
        glow(ctx, px, py - 200, 120 * pulse, GOLD, 0.8)
        ctx.move_to(px, py - 170)
        ctx.curve_to(px - 34, py - 210, px - 18, py - 265, px, py - 295 * (0.95 + 0.05 * pulse))
        ctx.curve_to(px + 18, py - 265, px + 34, py - 210, px, py - 170)
        rgba(ctx, SAFFRON, 0.98)
        ctx.fill()
        ctx.move_to(px, py - 174)
        ctx.curve_to(px - 16, py - 200, px - 8, py - 235, px, py - 255)
        ctx.curve_to(px + 8, py - 235, px + 16, py - 200, px, py - 174)
        rgba(ctx, GOLD, 1.0)
        ctx.fill()

    ctx.rectangle(-80, GROUND_Y, W + 160, H - GROUND_Y)
    rgba(ctx, PAL["panel"], 1.0)
    ctx.fill()


def crpf_guard(ctx, x, y, s, t, flip=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    for lx in (-24, 24):
        rrect(ctx, lx - 15, -135, 30, 130, 6)
        rgba(ctx, hexc("#3A402A"), 1.0)
        ctx.fill()
        rrect(ctx, lx - 17, -24, 36, 24, 6)
        rgba(ctx, hexc("#141619"), 1.0)
        ctx.fill()
    # Tactical jacket + vest
    rrect(ctx, -52, -285, 104, 155, 14)
    rgba(ctx, KHAKI, 1.0)
    ctx.fill()
    rrect(ctx, -40, -275, 80, 115, 8)
    rgba(ctx, hexc("#3C422B"), 0.95)
    ctx.fill()
    line(ctx, [(-52, -165), (52, -165)], hexc("#1B1E14"), 10)
    # Shoulder insignia
    circle(ctx, -36, -250, 7, GOLD)
    circle(ctx, 36, -250, 7, GOLD)
    # Arms + tactical shield
    rrect(ctx, -68, -278, 20, 110, 8)
    rgba(ctx, KHAKI, 1.0)
    ctx.fill()
    rrect(ctx, 48, -278, 20, 110, 8)
    rgba(ctx, KHAKI, 1.0)
    ctx.fill()
    rrect(ctx, 38, -265, 24, 135, 6)
    rgba(ctx, hexc("#1E242B"), 0.95)
    ctx.fill()
    line(ctx, [(50, -265), (50, -130)], ICE, 2, a=0.55)
    # Detailed face + Beret with crest
    draw_face(ctx, 0, -335, 42, SKIN_M, t, mood="stern", look=(0.3, 0.0), moustache=True)
    rrect(ctx, -44, -384, 90, 28, 13)
    rgba(ctx, hexc("#2A3220"), 1.0)
    ctx.fill()
    circle(ctx, 16, -370, 6, GOLD)
    ctx.restore()


def leader_vijay(ctx, x, y, s, t, mood="calm", flip=False):
    """Thalapathy Vijay cartoon likeness: voluminous swept quiff hair, neat moustache & chin beard, white shirt + veshti."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    # White veshti with gold border
    rrect(ctx, -50, -155, 100, 150, 8)
    rgba(ctx, hexc("#F4F6F9"), 1.0)
    ctx.fill()
    line(ctx, [(-50, -24), (50, -24)], GOLD, 5)
    # Crisp white shirt (top button open V-neck)
    rrect(ctx, -56, -295, 112, 145, 14)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    ctx.move_to(-18, -295)
    ctx.line_to(0, -262)
    ctx.line_to(18, -295)
    rgba(ctx, SKIN_M, 0.95)
    ctx.fill()
    line(ctx, [(-22, -295), (0, -262), (22, -295)], hexc("#CBD5E1"), 4)
    rrect(ctx, 18, -265, 22, 24, 3)
    rgba(ctx, hexc("#E2E8F0"), 1.0)
    ctx.fill()
    # Rolled-sleeve arms
    rrect(ctx, -74, -285, 22, 92, 9)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    rrect(ctx, -72, -198, 18, 32, 6)
    rgba(ctx, SKIN_M, 1.0)
    ctx.fill()
    rrect(ctx, 52, -285, 22, 92, 9)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    rrect(ctx, 54, -198, 18, 32, 6)
    rgba(ctx, SKIN_M, 1.0)
    ctx.fill()
    # Face + signature Vijay jawline beard & moustache
    draw_face(ctx, 0, -345, 44, SKIN_M, t, mood=mood, look=(0.25, 0.0), stubble=True, moustache=True)
    # Chin goatee / soul patch accent
    ctx.move_to(-12, -312)
    ctx.curve_to(-6, -296, 6, -296, 12, -312)
    rgba(ctx, HAIR_DARK, 0.88)
    ctx.fill()
    # Voluminous swept-up Vijay hair quiff
    ctx.move_to(-46, -356)
    ctx.curve_to(-52, -412, -10, -432, 24, -424)
    ctx.curve_to(54, -416, 52, -372, 44, -356)
    ctx.curve_to(20, -376, -16, -380, -46, -356)
    rgba(ctx, HAIR_DARK, 1.0)
    ctx.fill()
    ctx.restore()


def leader_modi(ctx, x, y, s, t, mood="speak", flip=False):
    """PM Modi cartoon likeness: swept silver hair, rimless glasses, full white beard, saffron Modi jacket over white kurta."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    # White churidar-kurta base
    rrect(ctx, -48, -145, 96, 140, 8)
    rgba(ctx, hexc("#F1F5F9"), 1.0)
    ctx.fill()
    rrect(ctx, -56, -295, 112, 160, 14)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    # Signature sleeveless saffron-gold Modi jacket (bandi)
    rrect(ctx, -52, -292, 104, 150, 12)
    rgba(ctx, SAFFRON, 0.96)
    ctx.fill()
    # Kurta collar peeking + jacket placket + pocket square
    rrect(ctx, -16, -295, 32, 24, 4)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    line(ctx, [(0, -270), (0, -145)], hexc("#C25E00"), 3)
    for by in (-250, -220, -190):
        circle(ctx, 0, by, 3.5, GOLD)
    rrect(ctx, 18, -264, 22, 12, 3)
    rgba(ctx, WHITE, 0.95)
    ctx.fill()
    # White kurta sleeves
    rrect(ctx, -74, -285, 22, 115, 9)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    rrect(ctx, 52, -285, 22, 110, 9)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    # Face + spectacles
    draw_face(ctx, 0, -345, 44, SKIN_L, t, mood=mood, look=(-0.3, 0.0), glasses=True)
    # Full white beard & white moustache
    beard_c = hexc("#F3F4F6")
    ctx.move_to(-40, -340)
    ctx.curve_to(-46, -292, -14, -282, 0, -282)
    ctx.curve_to(14, -282, 46, -292, 40, -340)
    ctx.curve_to(24, -326, -24, -326, -40, -340)
    rgba(ctx, beard_c, 0.98)
    ctx.fill()
    # White moustache
    ctx.move_to(-22, -326)
    ctx.curve_to(-8, -334, 8, -334, 22, -326)
    ctx.curve_to(10, -318, -10, -318, -22, -326)
    rgba(ctx, WHITE, 1.0)
    ctx.fill()
    # Re-draw expressive mouth on top of beard
    if mood == "speak":
        ctx.save()
        ctx.translate(0, -316)
        ctx.scale(1.0, 0.55 + 0.25 * abs(math.sin(t * 8)))
        circle(ctx, 0, 0, 8, hexc("#5A1E1E"))
        ctx.restore()
    else:
        line(ctx, [(-10, -316), (10, -316)], hexc("#5A2E1E"), 3)
    # Swept-back silver-white hair
    ctx.move_to(-42, -362)
    ctx.curve_to(-44, -404, 44, -404, 42, -362)
    ctx.curve_to(18, -378, -18, -378, -42, -362)
    rgba(ctx, hexc("#E5E7EB"), 1.0)
    ctx.fill()
    ctx.restore()


def justice_scales(ctx, x, y, s, t, tilt=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -60, 160, GOLD, 0.35)
    line(ctx, [(0, 90), (0, -110)], GOLD, 10)
    line(ctx, [(-55, 90), (55, 90)], GOLD, 14)
    ctx.save()
    ctx.translate(0, -100)
    ctx.rotate(tilt)
    line(ctx, [(-110, 0), (110, 0)], GOLD, 8)
    for sx in (-105, 105):
        line(ctx, [(sx, 0), (sx - 28, 70)], GOLD, 3)
        line(ctx, [(sx, 0), (sx + 28, 70)], GOLD, 3)
        rrect(ctx, sx - 36, 68, 72, 14, 6)
        rgba(ctx, GOLD, 0.95)
        ctx.fill()
    ctx.restore()
    ctx.restore()


# ============================================================ scenes

class Hook(Cued):
    def beats(self, d):
        return {"seal": self.cue("CRPF", d * 0.55)}

    def events(self, d):
        return [(0.05, "boom", 0.6), (self.beats(d)["seal"], "whoosh", 0.5)]

    def draw(self, ctx, t, d):
        hill_and_gopuram(ctx, t, lit=False)
        crpf_guard(ctx, 220, GROUND_Y, 1.08, t, flip=False)
        crpf_guard(ctx, 860, GROUND_Y, 1.08, t, flip=True)
        u = ease_out_back(clamp(t / 0.6))
        justice_scales(ctx, 540, 320, 0.9 * max(0.01, u), t, tilt=0.05 * math.sin(t * 2))


class Order(Cued):
    def beats(self, d):
        return {"stop": self.cue("NAHI", d * 0.6)}

    def events(self, d):
        return [(self.beats(d)["stop"], "thud", 0.6)]

    def draw(self, ctx, t, d):
        hill_and_gopuram(ctx, t, lit=False)
        leader_vijay(ctx, 250, GROUND_Y, 1.06, t, mood="stern", flip=False)
        b = self.beats(d)
        u = ease_out_back(clamp((t - b["stop"] * 0.4) / 0.35))
        if u > 0.01:
            ctx.save()
            ctx.translate(640, 440)
            ctx.rotate(-0.14)
            ctx.scale(u, u)
            rrect(ctx, -180, -56, 360, 112, 14)
            rgba(ctx, hexc("#1A0810"), 0.88)
            ctx.fill()
            rrect(ctx, -180, -56, 360, 112, 14)
            rgba(ctx, RED, 1.0)
            ctx.set_line_width(8)
            ctx.stroke()
            text(ctx, "BLOCKED", 0, 18, 66, RED, font=CAPTION_FONT, bold=False)
            ctx.restore()


class Politics(Cued):
    def beats(self, d):
        return {"bjp": self.cue("BJP", d * 0.25), "peace": self.cue("SHANTI", d * 0.75)}

    def events(self, d):
        return [(0.1, "whoosh", 0.5)]

    def draw(self, ctx, t, d):
        night_sky(ctx, t)
        ctx.rectangle(-80, GROUND_Y, W + 160, H - GROUND_Y)
        rgba(ctx, PAL["panel"], 1.0)
        ctx.fill()

        # Subtle split glow
        glow(ctx, 270, 720, 260, SAFFRON, 0.22)
        glow(ctx, 810, 720, 260, ICE, 0.22)

        leader_modi(ctx, 270, GROUND_Y, 1.12, t, mood="speak", flip=False)
        leader_vijay(ctx, 810, GROUND_Y, 1.12, t, mood="speak", flip=True)

        # Clean faction tags above each side
        rrect(ctx, 175, 470, 190, 56, 12)
        rgba(ctx, SAFFRON, 0.92)
        ctx.fill()
        text(ctx, "BJP", 270, 512, 36, hexc("#101018"), font=CAPTION_FONT, bold=False)

        rrect(ctx, 685, 470, 250, 56, 12)
        rgba(ctx, ICE, 0.92)
        ctx.fill()
        text(ctx, "VIJAY GOVT", 810, 512, 34, hexc("#101018"), font=CAPTION_FONT, bold=False)


class Judges(Cued):
    def beats(self, d):
        return {"takeover": self.cue("KAMAAN", d * 0.6)}

    def events(self, d):
        return [(0.15, "shimmer", 0.55)]

    def draw(self, ctx, t, d):
        night_sky(ctx, t)
        ctx.rectangle(-80, GROUND_Y, W + 160, H - GROUND_Y)
        rgba(ctx, PAL["panel"], 1.0)
        ctx.fill()

        for jx, fl in ((260, False), (820, True)):
            ctx.save()
            ctx.translate(jx, GROUND_Y)
            ctx.move_to(-85, 0)
            ctx.line_to(-55, -320)
            ctx.line_to(55, -320)
            ctx.line_to(85, 0)
            ctx.close_path()
            rgba(ctx, hexc("#161925"), 0.98)
            ctx.fill()
            rrect(ctx, -18, -315, 36, 48, 4)
            rgba(ctx, WHITE, 0.95)
            ctx.fill()
            draw_face(ctx, 0, -370, 44, SKIN_L, t, mood="stern", look=(-0.2 if fl else 0.2, 0.0), glasses=True)
            ctx.arc(0, -384, 44, math.pi, 0)
            rgba(ctx, hexc("#DCE3EA"), 0.96)
            ctx.fill()
            ctx.restore()

        justice_scales(ctx, 540, 540, 1.05, t, tilt=0.0)
        rrect(ctx, 355, 290, 370, 74, 14)
        rgba(ctx, RED, 0.92)
        ctx.fill()
        text(ctx, "CONTEMPT NOTICE", 540, 340, 42, WHITE, font=CAPTION_FONT, bold=False)


class Deepam(Cued):
    def beats(self, d):
        return {"light": self.cue("JALAYA", d * 0.5)}

    def events(self, d):
        return [(0.1, "shimmer", 0.8), (self.beats(d)["light"], "boom", 0.55)]

    def draw(self, ctx, t, d):
        hill_and_gopuram(ctx, t, lit=True)
        crpf_guard(ctx, 210, GROUND_Y, 1.06, t, flip=False)
        crpf_guard(ctx, 870, GROUND_Y, 1.06, t, flip=True)


SCENE_CLASSES = {
    "hook": Hook,
    "order": Order,
    "politics": Politics,
    "judges": Judges,
    "deepam": Deepam,
}

UPLOAD = {
    "titles": [
        "Supreme Court Ne Tamil Nadu Ke Mandir Mein CRPF Kyun Bheji... #shorts",
        "Murugan Temple Case: Vijay Sarkar vs BJP Aur Supreme Court Ka Faisla #shorts",
        "Court Ka Aadesh Na Maanne Par Temple Board Suspend! #shorts",
    ],
    "thumb_text": "MANDIR MEIN CRPF",
    "queries": [
        "thiruparankundram murugan temple supreme court",
        "thalapathy vijay bjp murugan temple case",
        "karthigai deepam deepathoon supreme court",
    ],
    "description": (
        "Madurai ke Thiruparankundram Murugan Temple (Deepathoon Karthigai Deepam) case mein bada Supreme Court action: "
        "CM Vijay ki TVK sarkar ne kanoon-vyavastha aur shanti ka hawala dekar Deepathoon par deep jalane ke aadesh par "
        "review petition daali, jabki BJP ne iska virodh kiya. 27 Nov 2026 ko Supreme Court ne afsaron ko contempt notice "
        "bheja, temple board suspend kiya, do retired HC judges ko receiver banaya aur CRPF ko suraksha saump di. "
        "28 Nov ko CRPF ki suraksha mein Deepam jalaya gaya.\n\n"
        "Sources:\n"
        "- The Hindu / India Today (Nov 2026)\n"
        "- Supreme Court of India Order (27 Nov 2026)\n\n"
        "#Shorts #SupremeCourt #MuruganTemple #TamilNadu #RealityShift"
    ),
    "tags": [
        "thiruparankundram murugan temple", "tamil nadu murugan temple case", "thalapathy vijay", "bjp tamil nadu",
        "supreme court crpf temple", "karthigai deepam deepathoon", "madurai murugan temple", "reality shift",
    ],
    "hashtags": ["#Shorts", "#SupremeCourt", "#TamilNadu"],
    "pinned_comment": (
        "Aapko kya lagta hai — shanti ka hawala dekar aadesh rokna sahi tha, ya Supreme Court ka "
        "CRPF aur judges bhejne ka faisla bilkul zaroori tha? Apni raay comments mein likhein!"
    ),
}


def thumbnail(ctx):
    hill_and_gopuram(ctx, 0.5, lit=True)
    crpf_guard(ctx, 230, GROUND_Y, 1.15, 0.5, flip=False)
    crpf_guard(ctx, 850, GROUND_Y, 1.15, 0.5, flip=True)
    text(ctx, "MANDIR MEIN CRPF", 540, 210, 112, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "SUPREME COURT ORDER", 540, 340, 84, RED, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=18)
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
    story = importlib.import_module("shorts.thiruparankundram")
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
