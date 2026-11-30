"""Reality Shift Short: Pokhran 1998 (Operation Shakti) - how India hid the tests from US satellites.

Facts (see SOURCES): before the May 1998 tests at Pokhran, India worked around US spy-satellite passes: scientists
came to the site in Army uniforms, the heavy work was done at night, and equipment was put back in place before the
satellites came over. Dr APJ Abdul Kalam's code name was "Major General Prithviraj". The first three devices were
fired on 11 May 1998 at 3:45 PM; the US learned of it when India itself announced the tests (a widely reported CIA
intelligence failure).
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

TOPIC = "POKHRAN 1998 OPERATION SHAKTI HIDDEN FROM US SATELLITES KALAM PRITHVIRAJ"
OUTPUTS = {"edge": "pokhran_1998_short.mp4"}
LEGO = {"header": "radar", "caption": "chip", "transition": "shutter", "palette": "amber", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.25
TAIL_PAD = 0.22          # Bees Baar Reject processing (user, 27 Nov)
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 96            # >= 6 away from Khukri (80)
MUSIC_STYLE = "tension"   # khukri ambient
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.05}
KIKI_PAUSE_MS = 0
MAX_SECONDS = 35.0

PAL = lego.PALETTES["amber"]
SAFFRON = hexc("#FF9933")
INDIA_GREEN = hexc("#138808")
WHITE = (1.0, 1.0, 1.0)
GOLD = hexc("#FFD166")
RED = hexc("#E2483A")
SCAN = hexc("#5CFF8A")
OLIVE = hexc("#566442")
SAND = hexc("#D8A866")
SKIN = hexc("#B8845E")
CYAN = hexc("#5FD3FF")
GROUND_Y = 1080

SOURCES = [
    "Wikipedia - Pokhran-II: https://en.wikipedia.org/wiki/Pokhran-II",
    "Wikipedia - A. P. J. Abdul Kalam (code name 'Major General Prithviraj'): "
    "https://en.wikipedia.org/wiki/A._P._J._Abdul_Kalam",
]

# Script v1 (27 Nov): KikiVoice rules (AGENTS.md #18) - every line an event (action -> to/par -> result), no nukta
# words (nazar -> नजर, khabar -> खबर), no 1-2 word lines; the US finding out only from India's own announcement is
# the last story beat. Line 1 spans two scenes.
SPEC = [
    {"key": "hook", "accent": SCAN, "text": "",
     "visual": "A US spy satellite sweeps a green scan cone across the Thar desert at Pokhran",
     "vo": [("hook", [("अमेरिका के सैटेलाइट", "AMERICA KE SATELLITE"),
                      ("पोखरण देख रहे थे", "POKHRAN DEKH RAHE THE")])]},
    {"key": "khali", "accent": SCAN, "text": "",
     "visual": "The cone passes over the site: only empty dunes and camouflage nets",
     "vo": [("build", [("फिर भी उन्हें", "PHIR BHI UNHEN"),
                       ("कुछ नहीं दिखा।", "KUCHH NAHIN DIKHA.")])]},
    {"key": "vardi", "accent": OLIVE, "text": "",
     "visual": "Scientists swap white lab coats for Army uniforms and walk to the site like soldiers",
     "vo": [("tell", [("वैज्ञानिक सेना की वर्दी में आते थे", "VAIGYANIK SENA KI VARDI MEIN AATE THE"),
                      ("ताकि कोई पहचान ना सके।", "TAAKI KOI PEHCHAAN NA SAKE.")])]},
    {"key": "raat", "accent": GOLD, "text": "",
     "visual": "Night work at the shaft; the satellite appears and everything is put back before it passes",
     "vo": [("build", [("सैटेलाइट आने से पहले", "SATELLITE AANE SE PEHLE"),
                       ("हर मशीन वापस", "HAR MACHINE WAAPAS"),
                       ("जगह पर रख दी जाती।", "JAGAH PAR RAKH DI JAATI.")])]},
    {"key": "kalam", "accent": SAFFRON, "text": "",
     "visual": "Dr Kalam in an Army uniform and cap studies the plan in a tent",
     "vo": [("tell", [("डॉक्टर कलाम का कोड नाम था", "DOCTOR KALAM KA CODE NAAM THA"),
                      ("मेजर जनरल पृथ्वीराज।", "MAJOR GENERAL PRITHVIRAJ.")])]},
    {"key": "button", "accent": RED, "text": "",
     "visual": "11 May afternoon: a finger presses the button, the desert floor heaves and dust rises",
     "vo": [("punch", [("ग्यारह मई को", "GYAARAH MAI KO"),
                       ("बटन दबा और", "BUTTON DABA AUR"),
                       ("पूरी धरती हिल गई।", "POORI DHARTI HIL GAYI.")])]},
    {"key": "end", "accent": SAFFRON, "text": "",
     "visual": "US control room: operators freeze as the news from India's podium reaches their screens",
     "vo": [("punch", [("अमेरिका को खबर तब लगी", "AMERICA KO KHABAR TAB LAGI"),
                       ("जब भारत ने खुद", "JAB BHARAT NE KHUD"),
                       ("दुनिया को बताया।", "DUNIYA KO BATAYA.")])]},
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {
    "AMERICA": CYAN, "SATELLITE": SCAN, "POKHRAN": GOLD, "NAHIN": RED, "DIKHA.": RED, "VARDI": OLIVE,
    "PEHCHAAN": GOLD, "MACHINE": GOLD, "KALAM": SAFFRON, "PRITHVIRAJ.": SAFFRON, "BUTTON": RED, "DHARTI": RED,
    "HIL": RED, "KHABAR": CYAN, "BHARAT": SAFFRON, "BATAYA.": SAFFRON, "KHUD": SAFFRON,
}


# ============================================================ places and props

def desert(ctx, t, night=0.0, shake=0.0, heave=0.0):
    """Thar desert: sky (day or night), sun/moon, layered dunes, a few khejri trees."""
    ctx.save()
    if shake:
        ctx.translate(shake * math.sin(t * 61), shake * math.cos(t * 53))
    g = cairo.LinearGradient(0, 0, 0, GROUND_Y)
    if night > 0.5:
        stops = (("#060A1A", 0.0), ("#1A2244", 0.6), ("#3A3050", 1.0))
    else:
        stops = (("#5A9AD8", 0.0), ("#A8D0EE", 0.55), ("#F2D8A8", 1.0))
    for c, at in stops:
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-150, -150, W + 300, H + 300)
    ctx.fill()
    if night > 0.5:
        for k in range(36):
            circle(ctx, (k * 149 + 20) % W, 60 + (k * 89) % 560, 2, WHITE, 0.3 + 0.35 * math.sin(t * 2 + k))
        circle(ctx, 200, 260, 40, hexc("#F4EFD8"))
    else:
        glow(ctx, 860, 260, 200, hexc("#FFF2C0"), 0.5)
        circle(ctx, 860, 260, 62, hexc("#FFF6D8"))
    for k, (yb, c) in enumerate(((880, "#C89656"), (960, "#D8A866"), (1040, "#E4B676"))):
        ctx.move_to(-150, yb)
        for j in range(12):
            ctx.line_to(-150 + j * 130, yb - 40 * math.sin(j * 0.9 + k) - 20)
        ctx.line_to(W + 150, yb)
        ctx.line_to(W + 150, H + 150)
        ctx.line_to(-150, H + 150)
        ctx.close_path()
        col = hexc(c) if night < 0.5 else shade(hexc(c), 0.45)
        rgba(ctx, col)
        ctx.fill()
    for tx in (120, 950):
        line(ctx, [(tx, 1000), (tx, 900)], hexc("#5A3A22") if night < 0.5 else hexc("#2A1C14"), 10)
        circle(ctx, tx, 880, 46, hexc("#5A7A3A") if night < 0.5 else hexc("#22301A"))
    if heave > 0:                                             # the ground bulging over the shaft
        ctx.move_to(240, GROUND_Y)
        ctx.curve_to(400, GROUND_Y - 160 * heave, 680, GROUND_Y - 160 * heave, 840, GROUND_Y)
        ctx.close_path()
        rgba(ctx, shade(SAND, 0.9))
        ctx.fill()
    ctx.restore()


def satellite(ctx, x, y, s, t, cone=0.0, cone_x=540, cone_y=GROUND_Y):
    """Spy satellite with solar panels; cone > 0 draws its green scan beam down to (cone_x, cone_y)."""
    if cone > 0:
        ctx.move_to(x, y + 20 * s)
        ctx.line_to(cone_x - 230, cone_y)
        ctx.line_to(cone_x + 230, cone_y)
        ctx.close_path()
        rgba(ctx, SCAN, 0.18 * cone)
        ctx.fill()
        for k in range(3):                                    # scan lines moving down the beam
            u = (t * 0.8 + k / 3) % 1
            yy = lerp(y, cone_y, u)
            half = lerp(10, 230, u)
            line(ctx, [(lerp(x, cone_x, u) - half, yy), (lerp(x, cone_x, u) + half, yy)], SCAN, 3, 0.5 * cone)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(0.15 * math.sin(t * 0.8))
    for side in (-1, 1):
        rrect(ctx, (30 if side > 0 else -90), -18, 60, 36, 3)
        rgba(ctx, hexc("#2A4A8A"))
        ctx.fill()
        line(ctx, [(side * 20, 0), (side * 70, 0)], hexc("#9AA4B4"), 4)
    rrect(ctx, -22, -26, 44, 52, 6)
    rgba(ctx, hexc("#D8C080"))
    ctx.fill()
    circle(ctx, 0, 30, 9, hexc("#3A3A3A"))
    glow(ctx, 0, 30, 24, SCAN, 0.6)
    ctx.restore()


def net(ctx, x, y, w, h, a=1.0):
    """Sand-coloured camouflage net over a work site."""
    ctx.move_to(x - w / 2, y)
    ctx.curve_to(x - w / 4, y - h, x + w / 4, y - h, x + w / 2, y)
    ctx.close_path()
    rgba(ctx, hexc("#C8985A"), a)
    ctx.fill()
    for k in range(7):
        line(ctx, [(x - w / 2 + k * w / 6, y), (x, y - h * 0.75)], hexc("#A87A44"), 2, 0.6 * a)


def person(ctx, x, y, s, t, coat="army", hair="#1A1410", cap=True, walk=0.0, arm=0.0, flip=False):
    """Simple figure. coat: army | lab. walk > 0 swings the legs; arm 0..1 lifts the right arm forward."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    body = OLIVE if coat == "army" else hexc("#F2F2EE")
    sw = 18 * math.sin(t * 9) * walk
    for side in (-1, 1):
        rrect(ctx, side * 14 - 10 + side * sw * 0.5, -130, 20, 130, 6)
        rgba(ctx, shade(body, 0.8) if coat == "army" else hexc("#3A3A48"))
        ctx.fill()
    rrect(ctx, -34, -250, 68, 130, 12)
    rgba(ctx, body)
    ctx.fill()
    line(ctx, [(-30, -236), (-44, -170), (-40, -128)], body, 16)
    a = math.radians(80 - 80 * clamp(arm))
    line(ctx, [(30, -236), (30 + 80 * math.cos(a), -236 + 80 * math.sin(a))], body, 16)
    circle(ctx, 0, -282, 28, SKIN)
    circle(ctx, -10, -286, 3.5, hexc("#1A1A1A"))
    circle(ctx, 10, -286, 3.5, hexc("#1A1A1A"))
    if hair != "#1A1410":                                    # Dr Kalam: long white hair falling to the sides
        for side in (-1, 1):                                 # silver locks at the sides, face left clear
            ctx.save()
            ctx.translate(side * 30, -280)
            ctx.scale(1, 2.0)
            circle(ctx, 0, 0, 12, hexc(hair))
            ctx.restore()
        ctx.save()
        ctx.translate(0, -306)
        ctx.scale(2.4, 1)
        circle(ctx, 0, 0, 14, hexc(hair))                    # parted top
        ctx.restore()
        ctx.arc(0, -276, 9, 0.15 * math.pi, 0.85 * math.pi)  # warm smile
        rgba(ctx, hexc("#6A2A1A"))
        ctx.set_line_width(3)
        ctx.stroke()
    if cap and coat == "army":
        rrect(ctx, -30, -318, 60, 20, 6)
        rgba(ctx, shade(OLIVE, 0.75))
        ctx.fill()
        rrect(ctx, -34, -302, 68, 6, 2)
        rgba(ctx, shade(OLIVE, 0.6))
        ctx.fill()
    ctx.restore()


def crane(ctx, x, y, t, lower=0.0, a=1.0):
    """Small crane lowering a cylinder into the shaft (lower 0..1)."""
    line(ctx, [(x, y), (x, y - 330)], hexc("#E8B020"), 14, a)
    line(ctx, [(x, y - 330), (x + 230, y - 300)], hexc("#E8B020"), 12, a)
    hx = x + 220
    cy = lerp(y - 220, y + 40, lower)
    line(ctx, [(hx, y - 300), (hx, cy - 40)], hexc("#2A2A2A"), 3, a)
    rrect(ctx, hx - 26, cy - 40, 52, 80, 10)
    rgba(ctx, hexc("#8A9AAA"), a)
    ctx.fill()
    rrect(ctx, hx - 50, y - 6, 100, 18, 4)                    # shaft mouth
    rgba(ctx, hexc("#1A1410"), a)
    ctx.fill()


def podium(ctx, x, y, t):
    """India's press podium: tricolour, a cluster of microphones (no person drawn)."""
    for k, c in enumerate((SAFFRON, WHITE, INDIA_GREEN)):
        rrect(ctx, x - 140, y - 420 + 40 * k + 6 * math.sin(t * 3), 120, 40, 0)
        rgba(ctx, c)
        ctx.fill()
    circle(ctx, x - 80, y - 360 + 6 * math.sin(t * 3), 12, hexc("#1A2A8A"))
    line(ctx, [(x - 140, y - 420), (x - 140, y - 140)], hexc("#5A5A5A"), 6)
    rrect(ctx, x - 90, y - 220, 180, 220, 10)
    rgba(ctx, hexc("#6A3A1E"))
    ctx.fill()
    for k in range(5):
        mx = x - 60 + 30 * k
        line(ctx, [(mx, y - 220), (mx + 6 * (k - 2), y - 300)], hexc("#2A2A2A"), 5)
        circle(ctx, mx + 6 * (k - 2), y - 306, 12, hexc("#2A2A2A"))


def control_room(ctx, t, alert=0.0):
    """US satellite control room: dark, rows of screens; alert pulses everything red."""
    ctx.rectangle(-150, -150, W + 300, H + 300)
    rgba(ctx, hexc("#0A1018"))
    ctx.fill()
    for r in range(2):
        for c in range(3):
            x, y = 80 + c * 320, 300 + r * 260
            rrect(ctx, x, y, 280, 200, 8)
            rgba(ctx, hexc("#12283A"))
            ctx.fill()
            line(ctx, [(x + 20, y + 150), (x + 260, y + 60)], SCAN, 3, 0.6)
            if alert > 0:
                rrect(ctx, x, y, 280, 200, 8)
                rgba(ctx, RED, 0.45 * alert * (0.6 + 0.4 * math.sin(t * 10)))
                ctx.fill()
                circle(ctx, x + 140, y + 100, 26, RED, alert)
    rrect(ctx, -150, 900, W + 300, 60, 0)                       # desk
    rgba(ctx, hexc("#1A222C"))
    ctx.fill()


def operator(ctx, x, y, s, t, shock=0.0):
    """Seated operator from behind-side, headset; shock 0..1 leans back with hands up."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-0.15 * shock)
    rrect(ctx, -40, -200, 80, 150, 14)
    rgba(ctx, hexc("#3A4A6A"))
    ctx.fill()
    for side in (-1, 1):
        line(ctx, [(side * 36, -180), (side * (60 + 20 * shock), -130 - 110 * shock)], hexc("#3A4A6A"), 16)
        circle(ctx, side * (60 + 20 * shock), -130 - 110 * shock, 10, hexc("#E8B898"))
    circle(ctx, 0, -230, 30, hexc("#E8B898"))
    ctx.arc(0, -238, 34, math.pi, 2 * math.pi)
    rgba(ctx, hexc("#2A2A2A"))
    ctx.set_line_width(5)
    ctx.stroke()
    circle(ctx, 32, -232, 9, hexc("#2A2A2A"))
    ctx.restore()


# ============================================================ scenes

class Hook(Cued):
    def events(self, d):
        return [(0.1, "beep"), (d * 0.6, "beep")]

    def draw(self, ctx, t, d):
        desert(ctx, t)
        u = clamp(t / max(d, 0.1))
        satellite(ctx, lerp(260, 820, u), 380, 1.2, t, cone=1.0, cone_x=lerp(260, 820, u))


class Khali(Cued):
    def beats(self, d):
        return {"nahin": self.cue("NAHIN", d * 0.5)}

    def events(self, d):
        return [(self.beats(d)["nahin"], "tick")]

    def draw(self, ctx, t, d):
        desert(ctx, t)
        net(ctx, 540, GROUND_Y - 10, 360, 120)
        u = clamp(t / max(d, 0.1))
        satellite(ctx, lerp(380, 900, u), 360, 1.2, t, cone=1.0, cone_x=lerp(400, 880, u))


class Vardi(Cued):
    def beats(self, d):
        return {"vardi": d * 0.3}          # the VARDI chunk starts the scene, so swap a beat later (coats seen first)

    def events(self, d):
        return [(self.beats(d)["vardi"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sw = t > b["vardi"]
        walk = clamp((t - b["vardi"]) / max(d - b["vardi"], 0.5))
        desert(ctx, t)
        net(ctx, 900, GROUND_Y - 10, 300, 110)
        for i, x0 in enumerate((180, 360, 540)):
            x = x0 + 200 * walk
            person(ctx, x, GROUND_Y + 40, 1.25, t + i, coat="army" if sw else "lab", cap=sw, walk=1.0 if sw else 0.0)
            if sw and walk < 0.3:                              # the white coats drop to the sand
                rrect(ctx, x0 - 50, GROUND_Y + 20, 100, 24, 8)
                rgba(ctx, hexc("#F2F2EE"), 1 - walk / 0.3)
                ctx.fill()


class Raat(Cued):
    def beats(self, d):
        return {"wapas": self.cue("WAAPAS", d * 0.45)}

    def events(self, d):
        return [(0.1, "beep"), (self.beats(d)["wapas"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        back = ease_out_cubic(clamp((t - b["wapas"]) / 0.8))
        desert(ctx, t, night=1.0)
        crane(ctx, 300, GROUND_Y, t, lower=0.5, a=1.0 - back)
        net(ctx, 520, GROUND_Y - 10, 360, 120, a=back)
        for i, x in enumerate((180, 760, 900)):
            person(ctx, lerp(x, x + (300 if x > 500 else -300), back), GROUND_Y + 40, 1.0, t + i, coat="army",
                   walk=1.0 if back > 0 else 0.0, flip=x > 500)
        sx = lerp(-80, 260, clamp(t / max(d, 0.1)))            # the satellite creeping in at the top
        satellite(ctx, sx, 260, 0.9, t, cone=0.0)
        glow(ctx, sx, 260, 90, RED, 0.35 + 0.25 * math.sin(t * 8))


class Kalam(Cued):
    def beats(self, d):
        return {"prithvi": self.cue("PRITHVIRAJ", d * 0.65)}

    def events(self, d):
        return [(self.beats(d)["prithvi"], "soft_thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        lit = clamp((t - b["prithvi"] + 0.2) / 0.5)
        desert(ctx, t)
        ctx.move_to(60, GROUND_Y + 60)                          # tent
        ctx.line_to(540, 360)
        ctx.line_to(1020, GROUND_Y + 60)
        ctx.close_path()
        rgba(ctx, hexc("#6A7450"))
        ctx.fill()
        rrect(ctx, 300, 900, 480, 30, 6)                        # table with the plan
        rgba(ctx, hexc("#7A5030"))
        ctx.fill()
        rrect(ctx, 360, 880, 240, 24, 2)
        rgba(ctx, hexc("#C8DCEC"))
        ctx.fill()
        for k in range(4):
            line(ctx, [(370 + 50 * k, 886), (400 + 50 * k, 898)], hexc("#2A5A9A"), 2)
        glow(ctx, 540, 640, 300, GOLD, 0.3 * lit)
        person(ctx, 540, 1150, 1.6, t, coat="army", hair="#EEEEEE", cap=True, arm=0.6 * lit)


class Button(Cued):
    def beats(self, d):
        return {"daba": self.cue("BUTTON", d * 0.45), "hil": self.cue("HIL", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["daba"] + 0.3, "beep"), (b["hil"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["daba"] + 0.35:                                # close-up: the finger and the red button
            ctx.rectangle(-100, -100, W + 200, H + 200)
            rgba(ctx, hexc("#1A1E24"))
            ctx.fill()
            rrect(ctx, 290, 640, 500, 360, 20)
            rgba(ctx, hexc("#3A4250"))
            ctx.fill()
            press = clamp((t - b["daba"]) / 0.3)
            circle(ctx, 540, 820, 110, hexc("#6A1A1A"))
            circle(ctx, 540, 820 + 10 * press, 90, RED)
            glow(ctx, 540, 820, 200, RED, 0.3 + 0.5 * press)
            fy = lerp(560, 760, ease_out_cubic(clamp(t / max(b["daba"], 0.3))))
            rrect(ctx, 510, fy - 260, 60, 260, 28)
            rgba(ctx, SKIN)
            ctx.fill()
        else:
            hv = ease_out_cubic(clamp((t - b["hil"] + 0.2) / 0.5))
            shk = 16 * math.exp(-max(0.0, t - b["hil"]) * 3)
            desert(ctx, t, shake=shk, heave=hv)
            for k in range(9):                                  # dust column rising, no fireball (underground)
                u = clamp((t - b["hil"]) / 1.4)
                circle(ctx, 540 + 90 * math.sin(k * 1.7), GROUND_Y - 120 - 380 * u * (0.4 + 0.6 * k / 9),
                       60 + 50 * u, hexc("#C8A070"), 0.75 * hv * (1 - 0.4 * u))


class End(Cued):
    def beats(self, d):
        return {"bataya": self.cue("DUNIYA", d * 0.7)}

    def events(self, d):
        return [(0.1, "alarm"), (self.beats(d)["bataya"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        alert = clamp((t - b["bataya"] + 0.3) / 0.5)
        control_room(ctx, t, alert=0.25 + 0.75 * alert)
        operator(ctx, 300, 1160, 1.4, t, shock=alert)
        operator(ctx, 780, 1160, 1.4, t + 1, shock=alert)
        # India's announcement on the big centre screen
        rrect(ctx, 330, 300, 420, 470, 10)
        rgba(ctx, hexc("#1A2A3A"))
        ctx.fill()
        ctx.save()
        ctx.rectangle(330, 300, 420, 470)
        ctx.clip()
        podium(ctx, 560, 770, t)
        ctx.restore()
        glow(ctx, 540, 520, 300, SAFFRON, 0.3 * alert)


SCENE_CLASSES = {"hook": Hook, "khali": Khali, "vardi": Vardi, "raat": Raat, "kalam": Kalam,
                 "button": Button, "end": End}

UPLOAD = {
    "titles": [
        "America Ke Satellite Dekhte Reh Gaye... Bharat Ne Pokhran Kar Diya #shorts",
        "Pokhran 1998: Kalam Bane Major General Prithviraj #shorts",
        "CIA Ko Khabar Tak Nahi Lagi... Pokhran 1998 Ka Sach #shorts",
    ],
    "thumb_text": "POKHRAN 1998",
    "queries": ["pokhran 1998", "operation shakti", "abdul kalam pokhran"],
    "description": """Pokhran 1998 (Operation Shakti) aur Abdul Kalam ka plan: America ke spy satellite Pokhran par nazar rakhe hue the, phir bhi
unhe kuch nahi dikha. Vaigyanik Army ki vardi pehenkar aate the, bhaari kaam raat mein hota tha aur satellite aane se
pehle har machine waapas apni jagah rakh di jaati thi. Dr APJ Abdul Kalam ka code naam tha "Major General Prithviraj".
11 May 1998 ki dopahar pehle teen test hue - aur America ko khabar tab lagi jab Bharat ne khud duniya ko bataya.

Debate: Duniya se chhupakar test karna sahi tha, ya pabandiyon (sanctions) ka risk bahut bada tha?

Sources:
- Wikipedia: Pokhran-II
- Wikipedia: A. P. J. Abdul Kalam
""",
    "tags": ["pokhran 1998", "operation shakti", "abdul kalam pokhran", "pokhran 2", "major general prithviraj",
             "india nuclear test", "reality shift", "defence shorts", "cia failure"],
    "hashtags": ["#Shorts", "#Pokhran", "#OperationShakti"],
    "pinned_comment": "Pokhran 1998: Duniya se chhupakar test karna SAHI tha, ya sanctions ka RISK bahut bada tha? "
                      "Apni raay comments mein likhein! 🇮🇳",
}


def thumbnail(ctx):
    desert(ctx, 0.5, heave=0.8)
    for k in range(9):
        circle(ctx, 540 + 90 * math.sin(k * 1.7), GROUND_Y - 160 - 300 * (0.4 + 0.6 * k / 9), 90,
               hexc("#C8A070"), 0.7)
    satellite(ctx, 820, 520, 1.6, 0.5, cone=1.0, cone_x=540)
    text(ctx, "POKHRAN 1998", 540, 210, 118, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "AMERICA KO PATA NAHI", 540, 340, 92, WHITE, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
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
    story = importlib.import_module("shorts.pokhran_1998")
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
