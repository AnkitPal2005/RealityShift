"""Reality Shift Short: Mission Shakti (27 March 2019) - India's missile breaks a satellite in space.

Facts (see SOURCES): on 27 March 2019 DRDO's PDV Mk-II interceptor, launched from Dr APJ Abdul Kalam Island in
Odisha, hit an Indian satellite (believed to be Microsat-R) at about 283 km altitude in low Earth orbit with a direct
kinetic hit; the test window was 11:10-11:13 IST (about three minutes). A satellite in low orbit moves at ~7.8 km/s,
many times faster than a rifle bullet (~1 km/s). The low orbit was chosen so the debris would decay and burn up
within weeks. India became the fourth country after the US, Russia and China to test an anti-satellite weapon.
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
from shorts.chabahar import Cued, LAND

TOPIC = "MISSION SHAKTI ASAT 2019 PDV MK2 MICROSAT-R SATELLITE HIT FOURTH COUNTRY ODISHA"
OUTPUTS = {"edge": "mission_shakti_short.mp4"}
LEGO = {"header": "radar", "caption": "typewriter", "transition": "shutter", "palette": "intel", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45            # natural breaths, no speed-up
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 104           # >= 6 away from Ghazi (86)
MUSIC_STYLE = "tension"   # ghazi pulse, pokhran tension (once in the last three)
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
FIRE = hexc("#FF7A2A")
CYAN = hexc("#5FD3FF")
PANEL = hexc("#2A4A9A")

SOURCES = [
    "Wikipedia - Mission Shakti: https://en.wikipedia.org/wiki/Mission_Shakti",
    "CSIS Missile Threat - India Conducts Successful ASAT Test: "
    "https://missilethreat.csis.org/india-conducts-successful-asat-test/",
    "Space.com - India's ASAT test debris: https://www.space.com/india-anti-satellite-weapon-test-debris.html",
]

# Script v1 (28 Nov): 5 Kiki lines, 54 words. Lines 3 and 4 each span two scenes (one Kiki line, no "।" at the
# scene break). No leader names (no party politics). The fourth-country line is the last story beat.
SPEC = [
    {"key": "hook", "accent": RED, "text": "",
     "visual": "Frame 0: missile streaking up at a satellite above Earth's curve; it hits on TOD and the satellite bursts",
     "vo": [("hook", [("मिशन शक्ति में", "MISSION SHAKTI MEIN"),
                      ("भारत की मिसाइल ने", "BHARAT KI MISSILE NE"),
                      ("अंतरिक्ष में उड़ता सैटेलाइट", "ANTARIKSH MEIN UDTA SATELLITE"),
                      ("तोड़ दिया।", "TOD DIYA.")])]},
    {"key": "tez", "accent": CYAN, "text": "",
     "visual": "Race over Earth: a rifle bullet with speed lines vs the satellite flashing past it many times faster",
     "vo": [("build", [("वो सैटेलाइट गोली से", "WO SATELLITE GOLI SE"),
                       ("कई गुना तेज", "KAI GUNA TEZ"),
                       ("घूम रहा था।", "GHOOM RAHA THA.")])]},
    {"key": "apna", "accent": SAFFRON, "text": "",
     "visual": "Close-up: India's own small satellite with a tricolour; a red aim ring locks onto it",
     "vo": [("tell", [("निशाना अपना ही", "NISHANA APNA HI"),
                      ("सैटेलाइट था", "SATELLITE THA")])]},
    {"key": "malba", "accent": FIRE, "text": "",
     "visual": "Debris pieces fall towards Earth and burn up as orange streaks in the glowing atmosphere",
     "vo": [("tell", [("ताकि मलबा जल्दी", "TAAKI MALBA JALDI"),
                       ("नीचे गिरकर जल जाए।", "NEECHE GIRKAR JAL JAYE.")])]},
    {"key": "odisha", "accent": GOLD, "text": "",
     "visual": "Daylight, Abdul Kalam Island off Odisha: the interceptor lifts off its pad in fire and smoke",
     "vo": [("build", [("ओडिशा से", "ODISHA SE"),
                       ("मिसाइल छूटी", "MISSILE CHHOOTI")])]},
    {"key": "takkar", "accent": RED, "text": "",
     "visual": "Wide arc: the missile's path climbs from the coast to the orbit line while a three-minute ring sweeps; "
               "direct hit on TAKKAR",
     "vo": [("punch", [("तो सिर्फ तीन मिनट में", "TO SIRF TEEN MINUTE MEIN"),
                       ("सीधी टक्कर हुई।", "SEEDHI TAKKAR HUI.")])]},
    {"key": "end", "accent": SAFFRON, "text": "",
     "visual": "Earth from space with India glowing; four orbit rings light up one by one, the fourth in tricolour",
     "vo": [("punch", [("और भारत ऐसा करने वाला", "AUR BHARAT AISA KARNE WAALA"),
                       ("दुनिया का चौथा देश", "DUNIYA KA CHAUTHA DESH"),
                       ("बन गया।", "BAN GAYA.")])]},
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {
    "SHAKTI": SAFFRON, "MISSION": SAFFRON, "BHARAT": SAFFRON, "MISSILE": RED, "SATELLITE": CYAN, "TOD": RED,
    "DIYA.": RED, "GOLI": GOLD, "TEZ": CYAN, "APNA": SAFFRON, "MALBA": FIRE, "JAL": FIRE, "ODISHA": GOLD,
    "CHHOOTI": RED, "TEEN": GOLD, "MINUTE": GOLD, "TAKKAR": RED, "CHAUTHA": SAFFRON, "DESH": SAFFRON,
}


# ============================================================ space, Earth, satellite, missile

def space(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 1250)
    g.add_color_stop_rgb(0, *hexc("#01030A"))
    g.add_color_stop_rgb(0.6, *hexc("#06102A"))
    g.add_color_stop_rgb(1, *hexc("#0C1E44"))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()
    for k in range(70):
        circle(ctx, (k * 131 + 17) % W, 180 + (k * 71) % 1000, 1.5 + rnd(k, 1) * 1.5, WHITE,
               0.3 + 0.4 * abs(math.sin(t * 1.5 + k)))


def project(lon, lat, lon0=80.0, lat0=20.0):
    """Orthographic projection -> unit-disc x, y (y down) and whether the point faces us."""
    la, lo, la0 = math.radians(lat), math.radians(lon - lon0), math.radians(lat0)
    x = math.cos(la) * math.sin(lo)
    y = math.cos(la0) * math.sin(la) - math.sin(la0) * math.cos(la) * math.cos(lo)
    front = math.sin(la0) * math.sin(la) + math.cos(la0) * math.cos(la) * math.cos(lo) > 0
    return x, -y, front


INDIA = [(68.2, 23.7), (70.0, 22.9), (72.6, 21.4), (73.3, 17.0), (74.8, 12.9), (76.3, 9.9), (77.5, 8.1),
         (79.9, 10.3), (80.3, 13.1), (82.3, 16.6), (85.8, 19.8), (88.2, 21.8), (89.0, 26.0), (92.0, 25.0),
         (95.0, 28.0), (88.0, 28.0), (81.0, 30.5), (78.0, 35.0), (74.5, 34.5), (72.5, 30.0), (70.0, 28.0)]


def earth(ctx, cx, cy, r, t, india=0.0, spin=0.0, atmo=1.0, lat0=20.0):
    """Earth disc centred on India (orthographic), land from the shared map outline; india 0..1 lights India up."""
    glow(ctx, cx, cy, r * 1.12, hexc("#5FB8FF"), 0.35 * atmo)
    g = cairo.RadialGradient(cx - r * 0.35, cy - r * 0.35, r * 0.1, cx, cy, r)
    g.add_color_stop_rgb(0, *hexc("#3A8AD8"))
    g.add_color_stop_rgb(1, *hexc("#0A2A5A"))
    ctx.arc(cx, cy, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()
    ctx.save()
    ctx.arc(cx, cy, r, 0, math.tau)
    ctx.clip()
    lon0 = 80.0 + spin
    for poly, col in ((LAND, hexc("#3E7A46")), (INDIA, hexc("#4E9A52"))):
        first = True
        for lon, lat in poly:
            x, y, _ = project(lon, lat, lon0, lat0)
            if first:
                ctx.move_to(cx + r * x, cy + r * y)
                first = False
            else:
                ctx.line_to(cx + r * x, cy + r * y)
        ctx.close_path()
        rgba(ctx, col)
        ctx.fill()
    if india > 0:
        first = True
        for lon, lat in INDIA:
            x, y, _ = project(lon, lat, lon0, lat0)
            (ctx.move_to if first else ctx.line_to)(cx + r * x, cy + r * y)
            first = False
        ctx.close_path()
        g2 = cairo.LinearGradient(0, cy - r * 0.35, 0, cy + r * 0.05)
        g2.add_color_stop_rgb(0, *SAFFRON)
        g2.add_color_stop_rgb(0.5, *WHITE)
        g2.add_color_stop_rgb(1, *INDIA_GREEN)
        ctx.save()
        ctx.clip()
        ctx.set_source(g2)
        ctx.paint_with_alpha(0.9 * india)
        ctx.restore()
        ix, iy, _ = project(79.0, 21.0, lon0, lat0)
        glow(ctx, cx + r * ix, cy + r * iy, r * 0.5, GOLD, 0.45 * india)
    for k in range(4):                                       # cloud bands drifting
        y = cy - r * 0.6 + k * r * 0.4
        x = cx - r + ((t * 30 + k * 200) % (2 * r + 300)) - 150
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(3.0, 0.5)
        circle(ctx, 0, 0, r * 0.12, WHITE, 0.18)
        ctx.restore()
    ctx.restore()
    ctx.arc(cx, cy, r, 0, math.tau)
    rgba(ctx, hexc("#8AD0FF"), 0.7 * atmo)
    ctx.set_line_width(5)
    ctx.stroke()


def limb(ctx, t, y_top=900, burn=0.0):
    """Earth's curve at the bottom of the frame (low-orbit view): atmosphere glow, ocean, a bit of coast."""
    cx, r = 540, 2200
    cy = y_top + r
    glow(ctx, cx, y_top + 40, 900, hexc("#5FB8FF"), 0.25)
    ctx.arc(cx, cy + 0, r + 40, 0, math.tau)
    rgba(ctx, hexc("#5FB8FF"), 0.18 + 0.25 * burn)
    ctx.fill()
    g = cairo.LinearGradient(0, y_top, 0, y_top + 400)
    g.add_color_stop_rgb(0, *hexc("#2E7AC8"))
    g.add_color_stop_rgb(1, *hexc("#0A2A5A"))
    ctx.arc(cx, cy, r, 0, math.tau)
    ctx.set_source(g)
    ctx.fill()
    ctx.save()
    ctx.arc(cx, cy, r, 0, math.tau)
    ctx.clip()
    for k in range(3):                                        # land and cloud patches sliding by
        x = (k * 420 - t * 40) % (W + 600) - 300
        ctx.save()
        ctx.translate(x, y_top + 90 + 40 * k)
        ctx.scale(2.6, 0.45)
        circle(ctx, 0, 0, 120, hexc("#3E7A46"), 0.9)
        ctx.restore()
        ctx.save()
        ctx.translate(x + 200, y_top + 60 + 30 * k)
        ctx.scale(3.0, 0.3)
        circle(ctx, 0, 0, 90, WHITE, 0.25)
        ctx.restore()
    ctx.restore()
    if burn > 0:
        ctx.arc(cx, cy, r + 30, math.pi * 1.3, math.pi * 1.7)
        rgba(ctx, FIRE, 0.35 * burn)
        ctx.set_line_width(26)
        ctx.stroke()


def satellite(ctx, x, y, s, t, tri=True, a=1.0, spin=0.0):
    """Small Indian satellite: gold-foil box, two blue solar wings, dish, a tricolour patch on the body."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.12 * math.sin(t * 0.9) + spin)
    ctx.scale(s, s)
    for side in (-1, 1):
        line(ctx, [(side * 30, 0), (side * 60, 0)], hexc("#9AA4B4"), 5, a)
        x0 = 60 if side > 0 else -200
        rrect(ctx, x0, -30, 140, 60, 3)
        rgba(ctx, PANEL, a)
        ctx.fill()
        for k in range(1, 4):
            line(ctx, [(x0 + 35 * k, -30), (x0 + 35 * k, 30)], hexc("#7AA0E0"), 2, 0.6 * a)
        line(ctx, [(x0, 0), (x0 + 140, 0)], hexc("#7AA0E0"), 2, 0.6 * a)
    g = cairo.LinearGradient(-34, -40, 34, 40)
    g.add_color_stop_rgb(0, *hexc("#F2D27A"))
    g.add_color_stop_rgb(1, *hexc("#B8902E"))
    ctx.set_source(g)
    rrect(ctx, -34, -40, 68, 80, 6)
    ctx.save()
    ctx.clip()
    ctx.paint_with_alpha(a)
    ctx.restore()
    if tri:
        for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
            rrect(ctx, -20, -24 + 12 * k, 40, 12, 0)
            rgba(ctx, c, a)
            ctx.fill()
        circle(ctx, 0, -6, 4, hexc("#1A2A8A"), a)
    line(ctx, [(0, 40), (0, 62)], hexc("#9AA4B4"), 4, a)
    ctx.arc(0, 74, 20, math.pi * 1.1, math.pi * 1.9)
    rgba(ctx, hexc("#E8E8E8"), a)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


def missile(ctx, x, y, ang, s, t, flame=1.0, stage2=True):
    """PDV interceptor: white body, black bands, cone nose; ang = flight direction (radians)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if flame > 0:
        fl = 90 + 30 * math.sin(t * 40)
        glow(ctx, -130, 0, 90 * flame, FIRE, 0.7 * flame)
        ctx.move_to(-110, -16)
        ctx.line_to(-110 - fl * flame, 0)
        ctx.line_to(-110, 16)
        ctx.close_path()
        rgba(ctx, hexc("#FFD27A"), flame)
        ctx.fill()
    length = 220 if stage2 else 150
    rrect(ctx, -110, -18, length, 36, 10)
    rgba(ctx, hexc("#F2F2EE"))
    ctx.fill()
    for bx in (-80, 0):
        line(ctx, [(bx, -18), (bx, 18)], hexc("#2A2A2A"), 6)
    nx = -110 + length
    ctx.move_to(nx, -18)
    ctx.line_to(nx + 56, 0)
    ctx.line_to(nx, 18)
    ctx.close_path()
    rgba(ctx, hexc("#2A2A2A"))
    ctx.fill()
    for side in (-1, 1):                                      # tail fins
        ctx.move_to(-110, side * 18)
        ctx.line_to(-140, side * 46)
        ctx.line_to(-80, side * 18)
        ctx.close_path()
        rgba(ctx, hexc("#C8C8C0"))
        ctx.fill()
    ctx.restore()


def burst(ctx, x, y, u, a=1.0):
    """Hit: white-hot flash, ring, flying fragments."""
    glow(ctx, x, y, 140 + 420 * u, hexc("#FFE6A0"), 0.9 * a * (1 - 0.7 * u))
    circle(ctx, x, y, 30 + 60 * (1 - u), WHITE, a * (1 - u))
    ctx.arc(x, y, 40 + 360 * u, 0, math.tau)
    rgba(ctx, hexc("#FFE6A0"), 0.7 * a * (1 - u))
    ctx.set_line_width(6)
    ctx.stroke()
    for k in range(22):
        ang = k * math.tau / 22 + 0.3 * rnd(k, 2)
        r = (80 + 360 * rnd(k, 3)) * u
        fx, fy = x + r * math.cos(ang), y + r * math.sin(ang)
        ctx.save()
        ctx.translate(fx, fy)
        ctx.rotate(ang + u * 6 * rnd(k, 4))
        rrect(ctx, -10, -5, 20 + 14 * rnd(k, 5), 10, 2)
        rgba(ctx, PANEL if k % 3 == 0 else hexc("#D8B060"), a * (1 - 0.5 * u))
        ctx.fill()
        ctx.restore()


# ============================================================ scenes

class Hook(Cued):
    def beats(self, d):
        return {"tod": self.cue("TOD", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["tod"], "boom")]

    def draw(self, ctx, t, d):
        hit = self.beats(d)["tod"]
        since = t - hit
        flash = math.exp(-since * 2.5) if since >= 0 else 0.0
        ctx.save()
        ctx.translate(14 * flash * math.sin(t * 60), 10 * flash * math.cos(t * 50))
        space(ctx, t)
        limb(ctx, t, y_top=930)
        sx, sy = lerp(820, 600, clamp(t / max(hit, 0.3))), 470
        mx0, my0 = 300, 1000
        u = clamp(0.45 + 0.55 * t / max(hit, 0.3)) ** 1.4        # frame 0: missile already high, closing in
        mx, my = lerp(mx0, sx, u), lerp(my0, sy, u)
        if since < 0:
            line(ctx, [(mx0, my0 + 80), (lerp(mx0, mx, 0.3), lerp(my0, my, 0.3)), (mx, my)], hexc("#E8E8F0"), 14,
                 0.35)                                          # exhaust trail
            satellite(ctx, sx, sy, 1.0, t)
            for r in (90, 130):                                 # aim rings closing on the satellite
                ctx.arc(sx, sy, r * (1.4 - 0.4 * u), 0, math.tau)
                rgba(ctx, RED, 0.8)
                ctx.set_line_width(4)
                ctx.stroke()
            missile(ctx, mx, my, math.atan2(sy - my, sx - mx), 0.9, t)
        else:
            line(ctx, [(mx0, my0 + 80), (sx, sy)], hexc("#E8E8F0"), 14, 0.25 * (1 - clamp(since)))
            burst(ctx, sx, sy, clamp(since / 1.2), a=1.0)
        ctx.restore()


class Tez(Cued):
    def beats(self, d):
        return {"tez": self.cue("TEZ", d * 0.45)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["tez"], "zap")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        space(ctx, t)
        limb(ctx, t * 3, y_top=980)
        u = clamp(t / max(d, 0.1))
        # lane 1: the satellite tears across, wrapping several times (many times faster)
        sx = (-250 + (W + 500) * ((t * 0.9) % 1.0)) if t > b["tez"] - 0.6 else lerp(-200, 300, clamp(t / 0.8))
        for k in range(8):
            line(ctx, [(sx - 230 - 40 * k, 470 + 8 * (k - 4)), (sx - 120 - 40 * k, 470 + 8 * (k - 4))], CYAN, 4,
                 0.5 - 0.05 * k)
        satellite(ctx, sx, 470, 0.85, t)
        # lane 2: a rifle bullet crawls along by comparison
        line(ctx, [(-100, 780), (W + 100, 780)], hexc("#2A3A5A"), 2, 0.6)
        bx = lerp(140, 380, u)
        for k in range(4):
            line(ctx, [(bx - 140 - 30 * k, 772 + 6 * k), (bx - 60 - 30 * k, 772 + 6 * k)], GOLD, 3, 0.45)
        ctx.save()
        ctx.translate(bx, 780)
        ctx.scale(1.6, 1.6)
        rrect(ctx, -34, -11, 46, 22, 4)
        rgba(ctx, hexc("#B8862E"))
        ctx.fill()
        ctx.move_to(12, -11)
        ctx.curve_to(40, -10, 44, 0, 46, 0)
        ctx.curve_to(44, 0, 40, 10, 12, 11)
        ctx.close_path()
        rgba(ctx, hexc("#D8A848"))
        ctx.fill()
        ctx.restore()


class Apna(Cued):
    def beats(self, d):
        return {"apna": self.cue("APNA", d * 0.35)}

    def events(self, d):
        return [(self.beats(d)["apna"], "beep"), (self.beats(d)["apna"] + 0.35, "beep")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        lock = ease_out_cubic(clamp((t - b["apna"]) / 0.6))
        space(ctx, t)
        earth(ctx, 540, 1500, 700, t, india=0.25, lat0=-32.0)
        glow(ctx, 540, 620, 360, SAFFRON, 0.18 + 0.12 * lock)
        satellite(ctx, 540, 620, 1.8 + 0.15 * clamp(t / max(d, 0.1)), t)
        if lock > 0:
            r = lerp(420, 230, lock)
            ctx.arc(540, 620, r, 0, math.tau)
            rgba(ctx, RED, 0.9 * lock)
            ctx.set_line_width(6)
            ctx.stroke()
            for k in range(4):
                ang = k * math.pi / 2 + 0.3 * (1 - lock)
                line(ctx, [(540 + (r - 40) * math.cos(ang), 620 + (r - 40) * math.sin(ang)),
                           (540 + (r + 40) * math.cos(ang), 620 + (r + 40) * math.sin(ang))], RED, 6, lock)


class Malba(Cued):
    def beats(self, d):
        return {"jal": self.cue("JAL", d * 0.7)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["jal"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        burn = clamp((t - b["jal"] + 0.4) / 0.6)
        space(ctx, t)
        limb(ctx, t, y_top=860, burn=burn)
        for k in range(18):                                     # fragments falling in arcs and burning up
            u = ((t + d * rnd(k, 6)) / max(d * 0.7, 0.5)) % 1.0
            x0 = 120 + 840 * rnd(k, 1)
            x = x0 + 160 * (rnd(k, 2) - 0.5) * u
            y = lerp(220 + 160 * rnd(k, 3), 900, u ** 1.5)
            hot = clamp((y - 640) / 200) * (0.4 + 0.6 * burn)
            line(ctx, [(x - 8, y - 70 - 160 * hot), (x, y)], FIRE, 5 + 8 * hot, 0.25 + 0.65 * hot)
            glow(ctx, x, y, 26 + 50 * hot, FIRE, 0.7 * hot)
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(t * 3 * (rnd(k, 4) - 0.5) * 4)
            rrect(ctx, -16, -8, 32, 16, 3)
            rgba(ctx, PANEL if k % 3 == 0 else hexc("#D8B060"), 1 - 0.8 * hot)
            ctx.fill()
            ctx.restore()


class Odisha(Cued):
    def beats(self, d):
        return {"chhooti": self.cue("CHHOOTI", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["chhooti"], "boom"), (self.beats(d)["chhooti"] + 0.2, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        lift = clamp((t - b["chhooti"]) / max(d - b["chhooti"], 0.6))
        shk = 8 * math.exp(-max(0.0, t - b["chhooti"]) * 3) if t > b["chhooti"] else 0.0
        ctx.save()
        ctx.translate(shk * math.sin(t * 60), 0)
        g = cairo.LinearGradient(0, 0, 0, 900)
        for c, at in (("#2A6AB8", 0.0), ("#6AAEE0", 0.6), ("#E8F0F4", 1.0)):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-200, -200, W + 400, 1300)
        ctx.fill()
        glow(ctx, 860, 300, 170, hexc("#FFF2C0"), 0.5)
        circle(ctx, 860, 300, 50, hexc("#FFF6D8"))
        ctx.rectangle(-200, 900, W + 400, 400)                  # Bay of Bengal
        rgba(ctx, hexc("#2A7AB0"))
        ctx.fill()
        for k in range(6):
            line(ctx, [(-100 + 220 * k + 20 * math.sin(t + k), 930 + 20 * (k % 3)),
                       (-10 + 220 * k + 20 * math.sin(t + k), 930 + 20 * (k % 3))], WHITE, 3, 0.4)
        ctx.move_to(-200, 1010)                                 # the island: sand strip + palms
        ctx.curve_to(200, 950, 800, 950, W + 200, 1010)
        ctx.line_to(W + 200, 1300)
        ctx.line_to(-200, 1300)
        ctx.close_path()
        rgba(ctx, hexc("#E4C890"))
        ctx.fill()
        for px in (90, 180, 900, 990):
            line(ctx, [(px, 1000), (px + 10, 860)], hexc("#5A3A22"), 9)
            for f in range(5):
                ang = -math.pi + f * math.pi / 4 + 0.1 * math.sin(t * 2 + px)
                line(ctx, [(px + 10, 860), (px + 10 + 60 * math.cos(ang), 860 + 40 * math.sin(ang) + 16)],
                     hexc("#3E8A4A"), 8)
        line(ctx, [(380, 1000), (380, 640)], hexc("#8A8A86"), 14)  # launch tower
        for k in range(6):
            line(ctx, [(380, 980 - 60 * k), (440, 950 - 60 * k)], hexc("#8A8A86"), 4)
        rrect(ctx, 440, 990, 200, 20, 3)
        rgba(ctx, hexc("#6A6A66"))
        ctx.fill()
        if t > b["chhooti"]:                                    # smoke clouds rolling out
            for k in range(10):
                u = clamp((t - b["chhooti"]) / 1.6)
                cxs = 540 + (k - 4.5) * 70 * (0.4 + u)
                circle(ctx, cxs, 990 - 30 * rnd(k, 2) * u, 50 + 60 * u * rnd(k, 3), hexc("#ECE8E0"), 0.85)
        my = lerp(870, 150, ease_in_out(lift) ** 1.3)
        missile(ctx, 540, my, -math.pi / 2, 0.95, t, flame=1.0 if t > b["chhooti"] else 0.0)
        ctx.restore()


class Takkar(Cued):
    def beats(self, d):
        return {"takkar": self.cue("TAKKAR", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "tick"), (d * 0.35, "tock"), (b["takkar"], "boom")]

    def draw(self, ctx, t, d):
        hit = self.beats(d)["takkar"]
        since = t - hit
        flash = math.exp(-since * 2.5) if since >= 0 else 0.0
        ctx.save()
        ctx.translate(12 * flash * math.sin(t * 60), 0)
        space(ctx, t)
        cx, cy, r = 540, 1500, 760                               # Earth arc and the orbit line
        earth(ctx, cx, cy, r, t, india=0.4, lat0=-30.0)
        ctx.arc(cx, cy, r + 300, math.pi * 1.15, math.pi * 1.85)
        ctx.set_dash([14, 10])
        rgba(ctx, CYAN, 0.6)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.set_dash([])
        u = clamp(t / max(hit, 0.3))
        hx, hy = cx + (r + 300) * math.cos(math.pi * 1.55), cy + (r + 300) * math.sin(math.pi * 1.55)
        lx, ly = 470, cy - r + 40                               # launch point on the coast
        pts = []
        for k in range(31):                                     # missile path: a curve up to the hit point
            v = k / 30 * u
            pts.append((lerp(lx, hx, v) - 140 * math.sin(math.pi * v), lerp(ly, hy, v ** 0.8)))
        if since < 0:
            line(ctx, pts, hexc("#FFE6A0"), 5, 0.8)
            px, py = pts[-1]
            qx, qy = pts[-2]
            missile(ctx, px, py, math.atan2(py - qy, px - qx), 0.45, t)
            ang = lerp(math.pi * 1.25, math.pi * 1.55, u)       # the satellite moving along its orbit
            satellite(ctx, cx + (r + 300) * math.cos(ang), cy + (r + 300) * math.sin(ang), 0.55, t)
        else:
            line(ctx, pts, hexc("#FFE6A0"), 5, 0.5 * (1 - clamp(since)))
            burst(ctx, hx, hy, clamp(since / 1.2))
        tx, ty, tr = 880, 300, 70                               # three-minute ring sweeping (no text)
        ctx.arc(tx, ty, tr, 0, math.tau)
        rgba(ctx, WHITE, 0.25)
        ctx.set_line_width(10)
        ctx.stroke()
        ctx.arc(tx, ty, tr, -math.pi / 2, -math.pi / 2 + math.tau * u)
        rgba(ctx, GOLD, 0.95)
        ctx.set_line_width(10)
        ctx.stroke()
        line(ctx, [(tx, ty), (tx + 50 * math.cos(-math.pi / 2 + math.tau * u),
                              ty + 50 * math.sin(-math.pi / 2 + math.tau * u))], GOLD, 5)
        ctx.restore()


class End(Cued):
    def beats(self, d):
        return {"chautha": self.cue("CHAUTHA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(d * 0.15, "tick"), (d * 0.28, "tick"), (d * 0.41, "tick"), (b["chautha"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        lit = ease_out_cubic(clamp((t - b["chautha"] + 0.1) / 0.6))
        space(ctx, t)
        cx, cy, r = 540, 660, 300
        for k in range(4):                                      # four orbit rings, the fourth in tricolour
            on = clamp((t - d * (0.15 + 0.13 * k)) / 0.3) if k < 3 else lit
            ctx.save()
            ctx.translate(cx, cy)
            ctx.rotate(-0.5 + k * 0.33)
            ctx.scale(1.0, 0.32)
            rr = r + 70 + 46 * k
            if k < 3:
                ctx.arc(0, 0, rr, 0, math.tau)
                ctx.restore()
                rgba(ctx, hexc("#9AA8C8"), 0.15 + 0.5 * on)
                ctx.set_line_width(5)
                ctx.stroke()
            else:
                for j, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
                    ctx.arc(0, 0, rr + (j - 1) * 9, 0, math.tau)
                    ctx.save()
                    ctx.identity_matrix()
                    rgba(ctx, c, 0.15 + 0.85 * on)
                    ctx.set_line_width(7)
                    ctx.stroke()
                    ctx.restore()
                ctx.restore()
        earth(ctx, cx, cy, r, t, india=lit, spin=0.0)
        glow(ctx, cx, cy - 60, 360, GOLD, 0.2 * lit)
        fade = clamp((t - (d - 0.45)) / 0.45)                   # loop: cross-fade into frame 0 of the hook
        if fade > 0:
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(fade)


SCENE_CLASSES = {"hook": Hook, "tez": Tez, "apna": Apna, "malba": Malba, "odisha": Odisha, "takkar": Takkar,
                 "end": End}

UPLOAD = {
    "titles": [
        "Bharat Ki Missile Ne Antariksh Mein Satellite Tod Diya #shorts",
        "Mission Shakti: Goli Se 8 Guna Tez Satellite Ko 3 Minute Mein Gira Diya #shorts",
        "Apna Hi Satellite Kyun Toda? Mission Shakti Ka Sach #shorts",
    ],
    "thumb_text": "MISSION SHAKTI",
    "queries": ["mission shakti", "india asat test", "anti satellite missile india"],
    "description": """Mission Shakti (27 March 2019) - Bharat ki missile ne antariksh mein udta satellite tod diya. DRDO ki PDV Mk-II interceptor missile
Odisha ke Dr APJ Abdul Kalam Island se chhooti aur lagbhag 283 km upar low Earth orbit mein ghoom rahe apne hi satellite
(Microsat-R) se seedhi takkar hui - sirf teen minute mein. Wo satellite goli se kai guna tez (lagbhag 7.8 km/s) ghoom
raha tha. Nishana apna hi satellite aur neechi orbit isliye chuni gayi taaki malba jaldi neeche girkar jal jaaye. Is
test ke baad Bharat America, Russia aur China ke baad aisa karne wala duniya ka chautha desh bana.

Debate: Antariksh mein aise test zaroori suraksha hain, ya space ka kachra (debris) badhane wala khatra?

Sources:
- Wikipedia: Mission Shakti
- CSIS Missile Threat: India Conducts Successful ASAT Test
- Space.com: India's ASAT test debris
""",
    "tags": ["mission shakti", "india asat test", "anti satellite missile india", "drdo", "pdv mk2",
             "asat missile", "space defence india", "reality shift", "defence shorts"],
    "hashtags": ["#Shorts", "#MissionShakti", "#DRDO"],
    "pinned_comment": "Mission Shakti: Antariksh mein aise test ZAROORI suraksha hain ya space debris ka KHATRA? "
                      "Aap kis taraf ho - comments mein likhein! 🇮🇳🚀",
}


def thumbnail(ctx):
    space(ctx, 0.5)
    limb(ctx, 0.5, y_top=1150)
    satellite(ctx, 620, 760, 1.5, 0.5)
    burst(ctx, 640, 760, 0.25, a=0.9)
    missile(ctx, 380, 1000, math.atan2(760 - 1000, 620 - 380), 1.2, 0.5)
    text(ctx, "MISSION SHAKTI", 540, 210, 120, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "SATELLITE TOD DIYA", 540, 340, 96, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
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
    story = importlib.import_module("shorts.mission_shakti")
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
