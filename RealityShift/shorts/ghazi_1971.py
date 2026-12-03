"""Reality Shift Short: PNS Ghazi 1971 - the submarine sent to sink INS Vikrant sank itself off Visakhapatnam.

Facts (see SOURCES): in the 1971 war Pakistan sent the long-range submarine PNS Ghazi to the Bay of Bengal to find
and sink India's aircraft carrier INS Vikrant. The Indian Navy had quietly moved Vikrant towards the Andaman Islands,
while the old destroyer INS Rajput sailed off Visakhapatnam and generated heavy radio traffic as if she were Vikrant
(signals were also sent so that a big ship seemed to be in Vizag). Around midnight of 3/4 December 1971 a large
explosion was heard just outside Visakhapatnam harbour; Ghazi never returned. The cause is disputed: India credits
Rajput's depth charges, Pakistani accounts say an internal explosion or her own mines. The script stays neutral.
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

TOPIC = "PNS GHAZI 1971 SUBMARINE SANK VISAKHAPATNAM INS RAJPUT DECOY VIKRANT ANDAMAN"
OUTPUTS = {"edge": "ghazi_1971_short.mp4"}
LEGO = {"header": "intel", "caption": "speech", "transition": "scan", "palette": "glacier", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45            # natural breaths, no speed-up
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 86            # >= 6 away from Pokhran (96)
MUSIC_STYLE = "pulse"     # pokhran tension, khukri ambient; sonar-like pulse under the sea
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 35.0

PAL = lego.PALETTES["glacier"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
WHITE = (1.0, 1.0, 1.0)
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
FIRE = hexc("#FF7A2A")
CYAN = hexc("#5FD3FF")
SONAR = hexc("#7CFFD8")
HULL = hexc("#5E6B7A")
SUB = hexc("#1C2630")
SAND = hexc("#6A5A40")
SEA_Y = 760

SOURCES = [
    "Wikipedia - PNS Ghazi: https://en.wikipedia.org/wiki/PNS_Ghazi",
    "Wikipedia - Indo-Pakistani Naval War of 1971: https://en.wikipedia.org/wiki/Indo-Pakistani_Naval_War_of_1971",
    "WION - INS Vikrant, Rajput and trapping of PNS Ghazi: "
    "https://www.wionews.com/india-news/ins-vikrant-rajput-and-trapping-of-pns-ghazi-how-india-sank-pakistans-"
    "most-advanced-submarine-of-its-time-9002334",
    "The National Interest - Ghazi possibly sunk by her own mines (Pakistani view): "
    "https://nationalinterest.org/blog/buzz/submarine-crew-died-horrible-death-her-own-mines-188072",
]

# Script v1 (28 Nov): 5 Kiki lines, 62 words ("jordaar" cut for length). Lines 1, 4 and 5 each span two scenes (one Kiki line, no "।" at the
# scene break) so the picture changes every ~3 s. Cause of the sinking stays neutral (debate in the pinned comment).
SPEC = [
    {"key": "hook", "accent": RED, "text": "",
     "visual": "Frame 0: an orange blast blooms under the sea; then Ghazi prowls towards the dark carrier shape above",
     "vo": [("hook", [("गाजी पनडुब्बी", "GHAZI PANDUBBI"),
                      ("विक्रांत को डुबाने आई थी", "VIKRANT KO DUBAANE AAYI THI")])]},
    {"key": "doob", "accent": CYAN, "text": "",
     "visual": "The submarine tips nose-down, lights flicker out, it sinks in a column of bubbles",
     "vo": [("build", [("पर खुद समंदर में", "PAR KHUD SAMANDAR MEIN"),
                       ("डूब गई।", "DOOB GAYI.")])]},
    {"key": "radio", "accent": SONAR, "text": "",
     "visual": "Night Vizag harbour: the shore antenna sends radio rings; a glowing fake carrier outline appears",
     "vo": [("tell", [("नौसेना ने रेडियो पर", "NAUSENA NE RADIO PAR"),
                      ("झूठा संदेश फैलाया", "JHOOTHA SANDESH PHAILAYA"),
                      ("कि विक्रांत यहीं खड़ा है।", "KI VIKRANT YAHIN KHADA HAI.")])]},
    {"key": "andaman", "accent": GOLD, "text": "",
     "visual": "Daylight: the real INS Vikrant with jets on deck sails past green Andaman islands",
     "vo": [("tell", [("पर विक्रांत", "PAR VIKRANT"),
                      ("अंडमान जा चुका था।", "ANDAMAN JA CHUKA THA.")])]},
    {"key": "rajput", "accent": SONAR, "text": "",
     "visual": "Old destroyer Rajput at night throws big radio rings; a huge ghost carrier grows around her",
     "vo": [("build", [("राजपूत जहाज", "RAJPUT JAHAAZ"),
                       ("विक्रांत बनकर", "VIKRANT BANKAR"),
                       ("रेडियो पर बोलता रहा", "RADIO PAR BOLTA RAHA")])]},
    {"key": "jaal", "accent": RED, "text": "",
     "visual": "Under water Ghazi turns towards the signal; a glowing net closes in from all sides",
     "vo": [("build", [("तो गाजी", "TO GHAZI"),
                       ("जाल में फंस गई।", "JAAL MEIN PHANS GAYI.")])]},
    {"key": "dhamaka", "accent": FIRE, "text": "",
     "visual": "Midnight outside Vizag harbour: lighthouse sweeps, then a huge water column and flash, the city shakes",
     "vo": [("punch", [("तीन दिसंबर की आधी रात", "TEEN DECEMBER KI AADHI RAAT"),
                       ("बंदरगाह के बाहर धमाका हुआ", "BANDARGAAH KE BAAHAR DHAMAKA HUA")])]},
    {"key": "end", "accent": CYAN, "text": "",
     "visual": "Sea bed: the broken submarine lies in the sand, bubbles rise, silence; fades to frame 0",
     "vo": [("punch", [("तो गाजी", "TO GHAZI"),
                       ("कभी नहीं लौटी।", "KABHI NAHIN LAUTI.")])]},
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {
    "GHAZI": RED, "VIKRANT": GOLD, "DOOB": CYAN, "GAYI.": CYAN, "RADIO": SONAR, "JHOOTHA": RED,
    "YAHIN": GOLD, "ANDAMAN": GOLD, "RAJPUT": SAFFRON, "JAAL": RED, "PHANS": RED, "DECEMBER": FIRE,
    "AADHI": FIRE, "DHAMAKA": FIRE, "KABHI": CYAN, "NAHIN": CYAN, "LAUTI.": CYAN,
}


# ============================================================ places and props

def night_sky(ctx, t, horizon=SEA_Y, flash=0.0):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    g.add_color_stop_rgb(0, *hexc("#03070F"))
    g.add_color_stop_rgb(0.45, *hexc("#0B1830"))
    g.add_color_stop_rgb(0.85, *hexc("#1A2C4E"))
    g.add_color_stop_rgb(1, *hexc("#2A3A5A"))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, horizon + 200)
    ctx.fill()
    for k in range(40):
        circle(ctx, (k * 137 + 30) % W, 190 + (k * 83) % 480, 2, WHITE, 0.25 + 0.3 * math.sin(t * 2 + k))
    glow(ctx, 200, 300, 150, hexc("#F4EFD8"), 0.25)
    circle(ctx, 200, 300, 44, hexc("#F4EFD8"))
    circle(ctx, 216, 290, 40, hexc("#0B1830"))               # thin crescent
    if flash > 0:
        ctx.rectangle(-200, -200, W + 400, horizon + 200)
        rgba(ctx, FIRE, 0.35 * flash)
        ctx.fill()


def sea_top(ctx, t, y=SEA_Y, glint=1.0):
    """Night sea surface down to the bottom of the art zone."""
    g = cairo.LinearGradient(0, y, 0, 1300)
    g.add_color_stop_rgb(0, *hexc("#1A3050"))
    g.add_color_stop_rgb(1, *hexc("#050C18"))
    ctx.set_source(g)
    ctx.rectangle(-200, y, W + 400, H)
    ctx.fill()
    for k in range(9):
        yy = y + 14 + k * 34
        off = 60 * math.sin(t * 0.8 + k * 1.7)
        for j in range(4):
            x0 = -100 + j * 320 + off + k * 40
            line(ctx, [(x0, yy), (x0 + 90 - 6 * k, yy)], hexc("#6A8AB0"), 3, 0.25 * glint)


def harbour(ctx, t, beam=True, lights=1.0, flash=0.0):
    """Visakhapatnam at night: Dolphin's Nose hill with a lighthouse, city lights along the shore, a breakwater."""
    ctx.move_to(560, SEA_Y + 4)                                # Dolphin's Nose headland (right)
    ctx.curve_to(700, 520, 900, 470, 1280, 500)
    ctx.line_to(1280, SEA_Y + 4)
    ctx.close_path()
    rgba(ctx, shade(hexc("#1A2A24"), 1 + 1.5 * flash))
    ctx.fill()
    ctx.move_to(-200, SEA_Y + 4)                               # low hills behind the city (left)
    ctx.curve_to(0, 600, 220, 640, 420, SEA_Y + 4)
    ctx.close_path()
    rgba(ctx, shade(hexc("#14201C"), 1 + 1.5 * flash))
    ctx.fill()
    for k in range(26):                                        # city lights
        x = -60 + k * 22
        y = SEA_Y - 16 - 40 * rnd(k, 1)
        circle(ctx, x, y, 3.5, hexc("#FFD98A"), lights * (0.5 + 0.4 * math.sin(t * 3 + k)))
    lx, ly = 900, 470                                          # lighthouse
    rrect(ctx, lx - 14, ly - 90, 28, 90, 4)
    rgba(ctx, hexc("#D8D8D0"))
    ctx.fill()
    for k in range(3):
        rrect(ctx, lx - 14, ly - 80 + 28 * k, 28, 10, 0)
        rgba(ctx, RED)
        ctx.fill()
    circle(ctx, lx, ly - 98, 12, hexc("#FFF2B0"))
    if beam:
        ang = math.pi + 0.6 * math.sin(t * 1.3)
        ctx.move_to(lx, ly - 98)
        ctx.line_to(lx + 900 * math.cos(ang - 0.06), ly - 98 + 900 * math.sin(ang - 0.06))
        ctx.line_to(lx + 900 * math.cos(ang + 0.06), ly - 98 + 900 * math.sin(ang + 0.06))
        ctx.close_path()
        rgba(ctx, hexc("#FFF2B0"), 0.14)
        ctx.fill()
    line(ctx, [(380, SEA_Y + 10), (620, SEA_Y + 40)], hexc("#3A4450"), 10)   # breakwater


def underwater(ctx, t, depth=0.0, red=0.0):
    """Below the surface: blue gradient, light rays, drifting specks, sea bed at the bottom."""
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgb(0, *shade(hexc("#1E4E78"), 1 - 0.5 * depth))
    g.add_color_stop_rgb(0.5, *shade(hexc("#0C2846"), 1 - 0.5 * depth))
    g.add_color_stop_rgb(1, *hexc("#030A14"))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 200)
    ctx.fill()
    for k in range(5):                                         # light rays from the surface
        x = 120 + k * 220 + 30 * math.sin(t * 0.6 + k)
        ctx.move_to(x - 30, 150)
        ctx.line_to(x + 30, 150)
        ctx.line_to(x + 160, 1100)
        ctx.line_to(x + 40, 1100)
        ctx.close_path()
        rgba(ctx, hexc("#9AD8FF"), 0.05 * (1 - depth))
        ctx.fill()
    for k in range(40):                                        # floating specks
        x = (k * 97 + t * 12 * (1 + rnd(k, 2))) % (W + 100) - 50
        y = 200 + (k * 61 + t * 6) % 900
        circle(ctx, x, y, 2 + 2 * rnd(k, 3), hexc("#BFE8FF"), 0.25)
    if red > 0:
        ctx.rectangle(-200, -200, W + 400, H + 200)
        rgba(ctx, RED, 0.18 * red)
        ctx.fill()


def seabed(ctx, t, y=1080):
    ctx.move_to(-200, y)
    for j in range(14):
        ctx.line_to(-200 + j * 110, y - 18 * math.sin(j * 1.3) - 10)
    ctx.line_to(W + 200, H)
    ctx.line_to(-200, H)
    ctx.close_path()
    rgba(ctx, SAND)
    ctx.fill()
    for k, x in enumerate((90, 300, 820, 1000)):               # rocks and weeds
        circle(ctx, x, y + 10, 34 + 10 * k % 3, hexc("#3A3428"))
        for j in range(3):
            sw = 16 * math.sin(t * 1.5 + k + j)
            line(ctx, [(x + 20 * j - 20, y), (x + 20 * j - 20 + sw, y - 90 - 20 * j)], hexc("#2E5A3A"), 6, 0.9)


def ghazi(ctx, x, y, s, t, tilt=0.0, lights=1.0, broken=0.0, a=1.0):
    """The submarine, bow to the right: long dark hull, sail with periscope, bow and stern planes, propeller.
    broken 0..1 opens a crack amidships and shifts the stern half down (wreck on the sea bed)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(s, s)
    for part, (x0, x1) in enumerate(((-300, 20), (20, 300))):
        ctx.save()
        if broken > 0 and part == 0:
            ctx.translate(-30 * broken, 30 * broken)
            ctx.rotate(-0.18 * broken)
        ctx.push_group()
        rrect(ctx, -300, -42, 600, 84, 42)                     # hull (each half clips its side)
        rgba(ctx, SUB)
        ctx.fill()
        line(ctx, [(-270, 10), (270, 10)], hexc("#2C3A48"), 4)
        rrect(ctx, -70, -100, 120, 64, 14)                     # sail
        rgba(ctx, shade(SUB, 1.15))
        ctx.fill()
        line(ctx, [(-20, -100), (-20, -150)], hexc("#3A4856"), 6)   # periscope
        line(ctx, [(-20, -150), (4, -150)], hexc("#3A4856"), 6)
        line(ctx, [(-60, -74), (-104, -74)], hexc("#2C3A48"), 8)    # sail planes
        line(ctx, [(220, 6), (262, 26)], hexc("#2C3A48"), 8)        # bow plane
        ctx.move_to(-300, 0)                                    # stern fin
        ctx.line_to(-350, -46)
        ctx.line_to(-350, 46)
        ctx.close_path()
        rgba(ctx, SUB)
        ctx.fill()
        for k in range(5):                                      # portholes / hull lights
            circle(ctx, -180 + 90 * k, -8, 6, hexc("#FFD98A"), lights * (0.6 + 0.3 * math.sin(t * 4 + k)))
        ctx.pop_group_to_source()
        ctx.rectangle(x0 - (60 if part == 0 else 0), -200, x1 - x0 + (60 if part == 0 else 0), 400)
        ctx.clip()
        ctx.paint_with_alpha(a)
        ctx.restore()
    if broken > 0:                                             # jagged crack edge
        pts = [(20 + 10 * ((k % 2) * 2 - 1), -42 + 14 * k) for k in range(7)]
        line(ctx, pts, hexc("#0A0E12"), 6, broken * a)
    blade = t * 14                                             # propeller
    for k in range(3):
        ang = blade + k * math.tau / 3
        line(ctx, [(-352, 0), (-352 + 6 * math.cos(ang), 34 * math.sin(ang))], hexc("#8A7A5A"), 8, a * (1 - broken))
    ctx.restore()


def carrier(ctx, x, y, s, t, ghost=0.0, jets=True):
    """INS Vikrant side view (1971: straight flight deck, island, Sea Hawk jets). ghost > 0 = glowing dashed
    outline only (the fake Vikrant made of radio signals)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    hull = [(-380, -60), (390, -60), (430, -84), (360, 30), (-350, 30), (-380, -20)]
    deck = (-400, -84, 840, 26)
    island = (120, -200, 90, 116)
    if ghost > 0:
        glow(ctx, 0, -60, 420, SONAR, 0.18 * ghost)
        ctx.set_dash([18, 12], (t * 60) % 30)
        for shape in (hull,):
            ctx.move_to(*shape[0])
            for p in shape[1:]:
                ctx.line_to(*p)
            ctx.close_path()
        ctx.rectangle(*deck)
        ctx.rectangle(*island)
        rgba(ctx, SONAR, ghost)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.set_dash([])
        ctx.restore()
        return
    ctx.move_to(*hull[0])
    for p in hull[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    rgba(ctx, HULL)
    ctx.fill()
    line(ctx, [(-350, 18), (360, 18)], hexc("#3A4450"), 6)
    rrect(ctx, *deck, 4)
    rgba(ctx, hexc("#4A5462"))
    ctx.fill()
    line(ctx, [(-380, -72), (400, -72)], hexc("#E8E8E0"), 2, 0.7)
    rrect(ctx, *island, 8)
    rgba(ctx, hexc("#7A8696"))
    ctx.fill()
    for k in range(3):
        rrect(ctx, 132 + 26 * k, -186, 16, 12, 3)
        rgba(ctx, hexc("#FFE6A0"), 0.8)
        ctx.fill()
    line(ctx, [(165, -200), (165, -290)], hexc("#4A5462"), 7)   # mast
    line(ctx, [(130, -260), (200, -260)], hexc("#4A5462"), 5)
    if jets:                                                   # Sea Hawk jets parked on deck
        for k, jx in enumerate((-300, -180, -60, 300)):
            ctx.save()
            ctx.translate(jx, -96)
            ctx.move_to(-50, 0)
            ctx.line_to(46, 0)
            ctx.line_to(56, -8)
            ctx.line_to(-30, -14)
            ctx.close_path()
            rgba(ctx, hexc("#3A4A3A"))
            ctx.fill()
            ctx.move_to(-46, -2)
            ctx.line_to(-56, -26)
            ctx.line_to(-38, -10)
            ctx.close_path()
            ctx.fill()
            ctx.restore()
    wave = 4 * math.sin(t * 5)                                 # Indian naval ensign at the stern
    line(ctx, [(-360, -84), (-360, -170)], hexc("#3A3A3A"), 5)
    rrect(ctx, -430, -170 + wave, 70, 46, 2)
    rgba(ctx, WHITE)
    ctx.fill()
    line(ctx, [(-395, -170 + wave), (-395, -124 + wave)], RED, 6)
    line(ctx, [(-430, -147 + wave), (-360, -147 + wave)], RED, 6)
    for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
        rrect(ctx, -428, -168 + wave + 7 * k, 30, 7, 0)
        rgba(ctx, c)
        ctx.fill()
    ctx.restore()


def destroyer(ctx, x, y, s, t, lights=1.0):
    """INS Rajput (old WWII-era destroyer): low hull, one raked funnel with smoke, guns fore and aft, tall mast."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-300, -30)
    ctx.line_to(270, -30)
    ctx.line_to(320, -56)
    ctx.line_to(280, 30)
    ctx.line_to(-280, 30)
    ctx.close_path()
    rgba(ctx, hexc("#4E5A68"))
    ctx.fill()
    rrect(ctx, -110, -96, 190, 66, 6)
    rgba(ctx, hexc("#6A7686"))
    ctx.fill()
    rrect(ctx, 20, -140, 70, 46, 6)                            # bridge
    rgba(ctx, hexc("#7A8696"))
    ctx.fill()
    for k in range(3):
        rrect(ctx, 30 + 20 * k, -128, 12, 10, 2)
        rgba(ctx, hexc("#FFE6A0"), 0.9 * lights)
        ctx.fill()
    ctx.move_to(-70, -96)                                      # raked funnel
    ctx.line_to(-30, -96)
    ctx.line_to(-44, -170)
    ctx.line_to(-90, -170)
    ctx.close_path()
    rgba(ctx, hexc("#3A4450"))
    ctx.fill()
    for k in range(5):                                         # coal-grey smoke: an old ship
        u = (t * 0.4 + k / 5) % 1
        circle(ctx, -70 - 160 * u, -190 - 90 * u, 22 + 36 * u, hexc("#4A4A52"), 0.5 * (1 - u))
    for gx, d in ((170, 1), (-220, -1)):                       # gun turrets
        rrect(ctx, gx - 26, -62, 52, 32, 6)
        rgba(ctx, hexc("#5E6A7A"))
        ctx.fill()
        line(ctx, [(gx + 10 * d, -50), (gx + 70 * d, -62)], hexc("#3A4450"), 7)
    line(ctx, [(60, -140), (60, -300)], hexc("#3A4450"), 6)    # mast with radio aerials
    line(ctx, [(20, -270), (100, -270)], hexc("#3A4450"), 4)
    line(ctx, [(60, -300), (-250, -40)], hexc("#3A4450"), 2, 0.8)
    ctx.restore()


def radio_rings(ctx, x, y, t, a=1.0, c=SONAR, speed=1.0, max_r=620, n=4):
    for k in range(n):
        u = (t * 0.55 * speed + k / n) % 1
        ctx.arc(x, y, 30 + max_r * u, 0, math.tau)
        rgba(ctx, c, a * 0.75 * (1 - u))
        ctx.set_line_width(6 - 4 * u)
        ctx.stroke()
    glow(ctx, x, y, 60, c, 0.6 * a)


def bubbles(ctx, x, y, t, n=14, spread=60, rise=500, a=1.0):
    for k in range(n):
        u = (t * 0.7 + rnd(k, 7)) % 1
        bx = x + spread * (rnd(k, 8) - 0.5) * 2 + 10 * math.sin(t * 3 + k)
        circle(ctx, bx, y - rise * u, 4 + 8 * rnd(k, 9), hexc("#D8F2FF"), a * 0.55 * (1 - u))


def blast(ctx, x, y, u, a=1.0):
    """Underwater blast bloom: u 0..1 grows a hot core into a ring of bubbles."""
    glow(ctx, x, y, 120 + 380 * u, FIRE, 0.85 * a * (1 - 0.6 * u))
    circle(ctx, x, y, 40 + 90 * u, hexc("#FFE0A0"), a * (1 - u))
    for k in range(18):
        ang = k * math.tau / 18
        r = 60 + 300 * u
        circle(ctx, x + r * math.cos(ang), y + r * math.sin(ang), 10 + 14 * u, hexc("#D8F2FF"), 0.6 * a * (1 - u))


# ============================================================ scenes

class Hook(Cued):
    def beats(self, d):
        return {"vikrant": self.cue("VIKRANT", d * 0.45)}

    def events(self, d):
        return [(0.02, "boom"), (self.beats(d)["vikrant"], "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        flash = clamp(1 - t / 0.9)                             # frame 0 = the payoff blast, fading
        underwater(ctx, t)
        sea_line = 300
        ctx.rectangle(-200, -200, W + 400, sea_line + 200)     # bright surface seen from below
        rgba(ctx, hexc("#2E6A98"), 0.6)
        ctx.fill()
        lock = clamp((t - b["vikrant"]) / 0.5)
        ctx.save()                                             # the carrier's dark hull from below
        ctx.translate(lerp(640, 580, clamp(t / max(d, 0.1))), sea_line)
        rrect(ctx, -330, -20, 660, 70, 34)                     # keel shadow
        rgba(ctx, hexc("#0E1A26"), 0.95)
        ctx.fill()
        rrect(ctx, -300, -40, 600, 30, 10)
        rgba(ctx, hexc("#08121C"), 0.95)
        ctx.fill()
        glow(ctx, 0, 20, 360, hexc("#9AD8FF"), 0.12)
        ctx.restore()
        if lock > 0:                                           # Ghazi's periscope aim locks on the target
            cx = lerp(640, 580, clamp(t / max(d, 0.1)))
            for r in (70, 110):
                ctx.arc(cx, sea_line + 14, r * (1.6 - 0.6 * lock), 0, math.tau)
                rgba(ctx, RED, 0.8 * lock)
                ctx.set_line_width(4)
                ctx.stroke()
            line(ctx, [(cx - 150, sea_line + 14), (cx + 150, sea_line + 14)], RED, 3, 0.7 * lock)
        gx = lerp(470, 560, clamp(t / max(d, 0.1)))
        ghazi(ctx, gx, 800, 1.25, t, tilt=-0.05)
        line(ctx, [(gx - 25, 615), (lerp(640, 580, clamp(t / max(d, 0.1))), sea_line + 30)], RED, 3, 0.5 * lock)
        if flash > 0:
            blast(ctx, gx + 40, 790, 0.35 + 0.65 * (1 - flash), a=flash)


class Doob(Cued):
    def beats(self, d):
        return {"doob": self.cue("DOOB", d * 0.6)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["doob"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        u = ease_in_out(clamp(t / max(b["doob"] + 0.8, 0.5)))
        underwater(ctx, t, depth=0.5 * u)
        seabed(ctx, t, y=1100)
        x, y = 540, lerp(560, 920, u)
        bubbles(ctx, x - 40, y - 40, t, n=20, spread=120, rise=600)
        ghazi(ctx, x, y, 1.0, t, tilt=lerp(0.0, 0.55, u), lights=clamp(1 - u * 1.3 + 0.2 * math.sin(t * 20)))


class Radio(Cued):
    def beats(self, d):
        return {"jhooth": self.cue("JHOOTHA", d * 0.3), "vikrant": self.cue("VIKRANT", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["jhooth"], "beep"), (b["jhooth"] + 0.5, "beep"), (b["vikrant"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        night_sky(ctx, t)
        sea_top(ctx, t)
        harbour(ctx, t)
        ax, ay = 230, SEA_Y - 300                              # naval signal mast on the shore
        line(ctx, [(ax, SEA_Y - 60), (ax, ay)], hexc("#8A96A6"), 8)
        for k in range(4):
            line(ctx, [(ax - 40 + 8 * k, ay + 40 + 50 * k), (ax + 40 - 8 * k, ay + 40 + 50 * k)], hexc("#8A96A6"), 4)
        rrect(ctx, ax - 70, SEA_Y - 70, 140, 60, 6)            # signal hut with a lit window
        rgba(ctx, hexc("#2A3440"))
        ctx.fill()
        rrect(ctx, ax - 40, SEA_Y - 56, 40, 24, 3)
        rgba(ctx, hexc("#FFD98A"))
        ctx.fill()
        on = clamp((t - b["jhooth"] + 0.2) / 0.4)
        radio_rings(ctx, ax, ay, t, a=on, max_r=760)
        ghost = clamp((t - b["vikrant"] + 0.1) / 0.6)
        if ghost > 0:
            carrier(ctx, 620, SEA_Y + 70, 0.75, t, ghost=ghost)
        ghazi(ctx, 820, 1060, 0.45, t, a=0.55)                 # under the surface, listening
        if on > 0:
            radio_rings(ctx, 820, 1040, t * 1.3, a=0.5 * on, c=RED, max_r=120, n=3)


class Andaman(Cued):
    def beats(self, d):
        return {"andaman": self.cue("ANDAMAN", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["andaman"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rise = ease_out_cubic(clamp((t - b["andaman"] + 0.3) / 0.8))
        g = cairo.LinearGradient(0, 0, 0, SEA_Y)
        for c, at in (("#2A6AB8", 0.0), ("#6AAEE0", 0.55), ("#F4D8A8", 1.0)):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-200, -200, W + 400, SEA_Y + 200)
        ctx.fill()
        glow(ctx, 860, 330, 190, hexc("#FFF2C0"), 0.5)
        circle(ctx, 860, 330, 56, hexc("#FFF6D8"))
        for k, (ix, w, h) in enumerate(((150, 360, 150), (600, 260, 110), (980, 300, 130))):
            iy = SEA_Y + 6 + 120 * (1 - rise)
            ctx.move_to(ix - w / 2, iy)
            ctx.curve_to(ix - w / 3, iy - h, ix + w / 3, iy - h, ix + w / 2, iy)
            ctx.close_path()
            rgba(ctx, hexc("#2E6A3A"))
            ctx.fill()
            for j in range(3):                                 # palm trees
                px = ix - w / 4 + j * w / 4
                py = iy - h * 0.75
                line(ctx, [(px, iy - h * 0.4), (px + 8, py)], hexc("#5A3A22"), 6)
                for f in range(5):
                    ang = -math.pi + f * math.pi / 4 + 0.1 * math.sin(t * 2 + j)
                    line(ctx, [(px + 8, py), (px + 8 + 46 * math.cos(ang), py + 30 * math.sin(ang) + 14)],
                         hexc("#3E8A4A"), 6)
        g = cairo.LinearGradient(0, SEA_Y, 0, 1300)
        g.add_color_stop_rgb(0, *hexc("#2A8AB8"))
        g.add_color_stop_rgb(1, *hexc("#0A3A5E"))
        ctx.set_source(g)
        ctx.rectangle(-200, SEA_Y + 6, W + 400, H)
        ctx.fill()
        cx = lerp(380, 640, clamp(t / max(d, 0.1)))
        carrier(ctx, cx, SEA_Y + 90, 0.95, t)
        for k in range(4):                                     # wake
            line(ctx, [(cx - 420 - 50 * k, SEA_Y + 110 + 10 * k), (cx - 330 - 20 * k, SEA_Y + 110 + 10 * k)],
                 WHITE, 4, 0.6 - 0.12 * k)


class Rajput(Cued):
    def beats(self, d):
        return {"vikrant": self.cue("VIKRANT", d * 0.4), "radio": self.cue("RADIO", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["vikrant"], "shimmer"), (b["radio"], "beep"), (b["radio"] + 0.4, "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        night_sky(ctx, t)
        sea_top(ctx, t)
        ghost = ease_out_back(clamp((t - b["vikrant"] + 0.1) / 0.7))
        if ghost > 0:
            carrier(ctx, 540, SEA_Y + 70, 0.55 + 0.6 * ghost, t, ghost=clamp(ghost))
        x = 540 + 20 * math.sin(t * 0.7)
        destroyer(ctx, x, SEA_Y + 70, 0.9, t)
        on = clamp((t - b["vikrant"]) / 0.4)
        radio_rings(ctx, x + 54, SEA_Y + 70 - 270, t * (1.5 if t > b["radio"] else 1.0), a=max(0.35, on),
                    max_r=700)


class Jaal(Cued):
    def beats(self, d):
        return {"jaal": self.cue("JAAL", d * 0.45)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["jaal"], "zap"), (self.beats(d)["jaal"] + 0.4, "alarm")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        close = ease_out_cubic(clamp((t - b["jaal"] + 0.2) / 0.8))
        underwater(ctx, t, depth=0.3, red=close)
        seabed(ctx, t, y=1110)
        radio_rings(ctx, 980, 300, t, a=0.6, max_r=500)          # the signal pulling it in from above-right
        turn = ease_in_out(clamp(t / max(b["jaal"], 0.4)))
        ghazi(ctx, lerp(380, 520, turn), 720, 0.95, t, tilt=lerp(0.0, -0.25, turn))
        if close > 0:                                          # the net: two grids sliding in and meeting
            cx, cy = 540, 700
            r = lerp(900, 380, close)
            for k in range(-6, 7):
                off = k * 60
                line(ctx, [(cx - r, cy + off), (cx + r, cy + off)], SONAR, 3, 0.55 * close)
                line(ctx, [(cx + off, cy - r * 0.9), (cx + off, cy + r * 0.9)], SONAR, 3, 0.55 * close)
            ctx.arc(cx, cy, r, 0, math.tau)
            rgba(ctx, SONAR, 0.9 * close)
            ctx.set_line_width(8)
            ctx.stroke()


class Dhamaka(Cued):
    def beats(self, d):
        return {"dhamaka": self.cue("DHAMAKA", d * 0.75)}

    def events(self, d):
        return [(0.1, "tick"), (self.beats(d)["dhamaka"], "boom"), (self.beats(d)["dhamaka"] + 0.15, "thud")]

    def draw(self, ctx, t, d):
        hit = self.beats(d)["dhamaka"]
        since = t - hit
        flash = math.exp(-since * 2.5) if since >= 0 else 0.0
        ctx.save()
        ctx.translate(18 * flash * math.sin(t * 61), 12 * flash * math.cos(t * 53))
        night_sky(ctx, t, flash=flash)
        sea_top(ctx, t)
        harbour(ctx, t, beam=True, flash=flash)
        if since >= 0:                                         # water column a little out at sea
            u = clamp(since / 0.9)
            wx, wy = 420, SEA_Y + 60
            glow(ctx, wx, wy - 60, 400, FIRE, 0.8 * flash)
            h = 560 * ease_out_cubic(u)
            fade = 1 - 0.6 * clamp(since / 2.0)
            for k, (w, c, al) in enumerate(((150, "#BFDDF2", 0.75), (95, "#E8F4FF", 0.9), (45, "#FFFFFF", 0.95))):
                ctx.move_to(wx - w, wy)
                ctx.curve_to(wx - w * 0.5, wy - h * 0.5, wx - w * 1.1, wy - h * 0.9, wx - w * 0.3, wy - h)
                ctx.curve_to(wx, wy - h * 1.08, wx + w * 0.3, wy - h * 1.02, wx + w * 0.5, wy - h * 0.92)
                ctx.curve_to(wx + w * 1.1, wy - h * 0.8, wx + w * 0.5, wy - h * 0.4, wx + w, wy)
                ctx.close_path()
                rgba(ctx, hexc(c), al * fade)
                ctx.fill()
            glow(ctx, wx, wy - 20, 160, FIRE, 0.9 * flash)
            for k in range(10):                                # spray falling back
                sx = wx + 320 * (rnd(k, 5) - 0.5) * 2
                sy = wy - 420 * u + 300 * clamp(since - 0.6) ** 2
                circle(ctx, sx, sy, 10 + 8 * rnd(k, 6), WHITE, 0.6 * (1 - clamp(since / 2.2)))
        ctx.restore()


class End(Cued):
    def beats(self, d):
        return {"kabhi": self.cue("KABHI", d * 0.45)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["kabhi"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        settle = ease_out_cubic(clamp(t / max(b["kabhi"] + 0.6, 0.5)))
        underwater(ctx, t, depth=0.8)
        seabed(ctx, t, y=1080)
        ghazi(ctx, 540, lerp(980, 1040, settle), 1.0, t, tilt=0.12, lights=0.0, broken=settle)
        bubbles(ctx, 520, 1000, t * 0.6, n=10, spread=80, rise=700, a=0.8)
        glow(ctx, 540, 300, 260, hexc("#9AD8FF"), 0.15)
        fade = clamp((t - (d - 0.45)) / 0.45)                  # loop: cross-fade into frame 0 of the hook
        if fade > 0:
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(fade)


SCENE_CLASSES = {"hook": Hook, "doob": Doob, "radio": Radio, "andaman": Andaman, "rajput": Rajput,
                 "jaal": Jaal, "dhamaka": Dhamaka, "end": End}

UPLOAD = {
    "titles": [
        "Vikrant Ko Dubane Aayi Thi... Khud Doob Gayi PNS Ghazi #shorts",
        "PNS Ghazi 1971: Navy Ne Radio Par Jaal Bichha Diya #shorts",
        "Ek Purane Jahaz Ne Vikrant Banke Ghazi Ko Fasa Diya #shorts",
    ],
    "thumb_text": "PNS GHAZI 1971",
    "queries": ["pns ghazi", "ghazi submarine 1971", "ins vikrant 1971"],
    "description": """PNS Ghazi 1971 - Pakistan ki sabse taqatwar submarine INS Vikrant ko dubane Bay of Bengal aayi thi, par khud samandar mein doob gayi.
Indian Navy ne radio par jhootha sandesh phailaya ki Vikrant Visakhapatnam mein hi khada hai, jabki asal mein Vikrant
Andaman ki taraf ja chuka tha. Purana destroyer INS Rajput Vikrant banke radio par bolta raha aur Ghazi jaal mein
phas gayi. 3-4 December 1971 ki aadhi raat Vizag bandargaah ke baahar dhamaka hua - aur Ghazi kabhi nahi lauti.

Ghazi doobi kaise, is par aaj bhi do raay hain: India ke hisaab se INS Rajput ke depth charges, Pakistan ke hisaab se
andar ka dhamaka ya uski apni mines. Aap kya maante ho?

Sources:
- Wikipedia: PNS Ghazi
- Wikipedia: Indo-Pakistani Naval War of 1971
- WION: INS Vikrant, Rajput and trapping of PNS Ghazi
""",
    "tags": ["pns ghazi", "ghazi submarine 1971", "ins vikrant 1971", "ins rajput", "1971 war navy",
             "indian navy", "visakhapatnam", "reality shift", "defence shorts"],
    "hashtags": ["#Shorts", "#IndianNavy", "#PNSGhazi"],
    "pinned_comment": "PNS Ghazi ko INS RAJPUT ne duboya ya uski APNI mine ne? Aap kis taraf ho - "
                      "comments mein likhein! 🇮🇳⚓",
}


def thumbnail(ctx):
    underwater(ctx, 0.5, red=0.4)
    seabed(ctx, 0.5, y=1180)
    carrier(ctx, 540, 520, 0.9, 0.5, ghost=1.0)
    ghazi(ctx, 520, 960, 1.25, 0.5, tilt=0.35, lights=0.2)
    blast(ctx, 600, 940, 0.35, a=0.8)
    text(ctx, "PNS GHAZI 1971", 540, 210, 116, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "KHUD DOOB GAYI", 540, 340, 104, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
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
    story = importlib.import_module("shorts.ghazi_1971")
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
