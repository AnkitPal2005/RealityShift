"""Reality Shift Short: INS Vikrant Ka Credit - BJP Ko Ya Congress Ko? (~22s, 5 scenes).

Balanced, date-based answer (one-time party-topic exception approved by the user, 3 Dec 2026): no real politician is
drawn, every government gets the same plate style, the debate question lives in the hook and pinned comment.

Verified facts:
- Design work on the Indigenous Aircraft Carrier (IAC-1 / Project 71) began in 1999 (Vajpayee-led NDA government).
- Keel laid at Cochin Shipyard on 28 February 2009 (Manmohan Singh-led UPA government).
- Floated out / launched 12 August 2013 (UPA) - not narrated, shown as a dock detail only.
- Commissioned into the Indian Navy as INS Vikrant on 2 September 2022 (Modi-led NDA government).
- India's first indigenously designed and built aircraft carrier; 1999 -> 2022 = 23 years.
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
from shorts.vikrant import draw_carrier_wake, draw_ins_vikrant, draw_mig29k, ocean_surface

TOPIC = "INS VIKRANT CREDIT BJP CONGRESS 1999 2009 2022 TEEN SARKAREIN"
OUTPUTS = {"edge": "vikrant_credit_short.mp4", "files": "vikrant_credit_short.mp4"}
LEGO = {"header": "intel", "caption": "chip", "transition": "shutter", "palette": "amber", "ending": "prompt"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 88
MUSIC_STYLE = "pulse"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 30.0

SAFFRON = hexc("#FF9933")
CONG_BLUE = hexc("#3FA9F5")
NAVY = hexc("#1F3B73")
GOLD = hexc("#FFD166")
CYAN = hexc("#5FD3FF")
GREEN = hexc("#138808")
WHITE = (1.0, 1.0, 1.0)
BLUEPRINT = hexc("#0E3A66")
MONO = "Consolas"

SOURCES = [
    "Indian Navy / Cochin Shipyard Ltd: IAC-1 (Project 71) design from 1999, keel laid 28 Feb 2009, "
    "floated out 12 Aug 2013.",
    "PIB (Ministry of Defence), 2 Sep 2022: INS Vikrant commissioned - India's first indigenous aircraft carrier.",
]

SPEC = [
    {
        "key": "hook",
        "accent": GOLD,
        "text": "",
        "visual": "INS Vikrant at sea; saffron 'BJP?' and blue 'CONGRESS?' plates on a tipping credit scale",
        "vo": [("hook", [("आई एन एस विक्रांत बना तो", "INS VIKRANT BANA TO"),
                         ("क्रेडिट बीजेपी को मिले", "CREDIT BJP KO MILE"),
                         ("या कांग्रेस को।", "YA CONGRESS KO.")])],
    },
    {
        "key": "y1999",
        "accent": SAFFRON,
        "text": "",
        "visual": "Blueprint table: carrier outline draws itself line by line; stamp 1999 + VAJPAYEE SARKAR plate",
        "vo": [("build", [("उन्नीस सौ निन्यानवे में", "1999 MEIN"),
                          ("वाजपेयी सरकार के समय", "VAJPAYEE SARKAR KE SAMAY"),
                          ("इसका डिजाइन शुरू हुआ।", "ISKA DESIGN SHURU HUA.")])],
    },
    {
        "key": "y2009",
        "accent": CONG_BLUE,
        "text": "",
        "visual": "Cochin dry dock at night: crane lowers the first keel block, welding sparks; stamp 2009 + MANMOHAN SARKAR",
        "vo": [("build", [("दो हजार नौ में", "2009 MEIN"),
                          ("मनमोहन सरकार के समय", "MANMOHAN SARKAR KE SAMAY"),
                          ("इसकी नींव रखी गई।", "ISKI NEENV RAKHI GAYI.")])],
    },
    {
        "key": "y2022",
        "accent": SAFFRON,
        "text": "",
        "visual": "Carrier at sea, naval ensign rises, MiG-29K launches off the ski-jump; stamp 2022 + MODI SARKAR",
        "vo": [("tell", [("दो हजार बाईस में", "2022 MEIN"),
                         ("मोदी सरकार ने इसे", "MODI SARKAR NE ISE"),
                         ("नौसेना में शामिल किया।", "NAUSENA MEIN SHAMIL KIYA.")])],
    },
    {
        "key": "payoff",
        "accent": GOLD,
        "text": "",
        "visual": "Timeline 1999-2009-2022 lights up dot by dot, '23 SAAL' counter, carrier sails into sunset; loop",
        "vo": [("punch", [("तीन सरकारें और तेईस साल लगे", "TEEN SARKAREIN AUR 23 SAAL LAGE"),
                          ("तब भारत को अपना", "TAB BHARAT KO APNA"),
                          ("देसी कैरियर मिला।", "DESI CARRIER MILA.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "INS": GOLD, "VIKRANT": GOLD, "CREDIT": GOLD, "BJP": SAFFRON, "CONGRESS": CONG_BLUE,
    "1999": SAFFRON, "VAJPAYEE": SAFFRON, "DESIGN": CYAN, "2009": CONG_BLUE, "MANMOHAN": CONG_BLUE,
    "NEENV": CYAN, "2022": SAFFRON, "MODI": SAFFRON, "NAUSENA": CYAN, "TEEN": GOLD, "23": GOLD,
    "SAAL": GOLD, "DESI": GREEN, "CARRIER": GOLD,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".,?!")] = HOT[_k]


# ============================================================ helpers
def plate(ctx, label, sub, x, y, c, u, w=420):
    """Same-style government / year plate for every side (balanced)."""
    if u <= 0:
        return
    k = ease_out_back(clamp(u))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -w / 2, -62, w, 124, 16)
    rgba(ctx, hexc("#0B1220"), 0.88)
    ctx.fill()
    rrect(ctx, -w / 2, -62, w, 124, 16)
    rgba(ctx, c)
    ctx.set_line_width(5)
    ctx.stroke()
    text(ctx, label, 0, -12, 58, c, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=10)
    if sub:
        text(ctx, sub, 0, 38, 30, WHITE, font=MONO, bold=True)
    ctx.restore()


def year_stamp(ctx, year, x, y, c, u):
    if u <= 0:
        return
    k = 1.0 + 0.6 * (1 - ease_out_cubic(clamp(u * 2)))
    a = clamp(u * 3)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.08)
    ctx.scale(k, k)
    rrect(ctx, -170, -70, 340, 140, 12)
    rgba(ctx, c, 0.9 * a)
    ctx.set_line_width(9)
    ctx.stroke()
    text(ctx, year, 0, 0, 104, c, font=CAPTION_FONT, a=a, stroke=(0, 0, 0), stroke_w=10)
    ctx.restore()


def credit_scale(ctx, x, y, t, tilt):
    """Balance scale: left pan saffron (BJP?), right pan blue (CONGRESS?)."""
    line(ctx, [(x, y), (x, y + 260)], hexc("#B0BEC5"), 12)
    rrect(ctx, x - 90, y + 250, 180, 24, 8)
    rgba(ctx, hexc("#B0BEC5"))
    ctx.fill()
    circle(ctx, x, y, 18, GOLD)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    line(ctx, [(-330, 0), (330, 0)], hexc("#CFD8DC"), 12)
    ctx.restore()
    for side, c, lab in ((-1, SAFFRON, "BJP?"), (1, CONG_BLUE, "CONGRESS?")):
        px = x + side * 330 * math.cos(tilt)
        py = y + side * 330 * math.sin(tilt)
        line(ctx, [(px, py), (px - 60, py + 120)], hexc("#CFD8DC"), 3)
        line(ctx, [(px, py), (px + 60, py + 120)], hexc("#CFD8DC"), 3)
        ctx.move_to(px - 90, py + 120)
        ctx.curve_to(px - 70, py + 170, px + 70, py + 170, px + 90, py + 120)
        ctx.close_path()
        rgba(ctx, c, 0.95)
        ctx.fill()
        glow(ctx, px, py + 140, 130, c, 0.35)
        text(ctx, lab, px, py + 210, 50, c, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=10)


def blueprint_bg(ctx, t):
    ctx.rectangle(-80, -80, W + 160, H + 160)
    rgba(ctx, BLUEPRINT)
    ctx.fill()
    for i in range(-2, 30):
        line(ctx, [(i * 45, -80), (i * 45, H + 80)], hexc("#2A6BA8"), 1.5, 0.45)
        line(ctx, [(-80, i * 70), (W + 80, i * 70)], hexc("#2A6BA8"), 1.5, 0.45)
    rgba(ctx, (0, 0, 0), 0.25)
    ctx.rectangle(-80, 1150, W + 160, H)
    ctx.fill()


CARRIER_OUTLINE = [(120, 980), (180, 1060), (900, 1060), (990, 940), (930, 940), (880, 900), (160, 900), (120, 980)]
ISLAND = [(640, 900), (640, 790), (700, 760), (760, 790), (760, 900)]


def draw_partial(ctx, pts, u, c, w):
    """Draw the first u (0..1) of a polyline's length."""
    segs = list(zip(pts, pts[1:]))
    total = sum(math.dist(a, b) for a, b in segs)
    left = total * clamp(u)
    ctx.move_to(*pts[0])
    pen = pts[0]
    for a, b in segs:
        L = math.dist(a, b)
        if left <= 0:
            break
        f = min(1.0, left / L)
        pen = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        ctx.line_to(*pen)
        left -= L
    rgba(ctx, c)
    ctx.set_line_width(w)
    ctx.stroke()
    if 0 < u < 1:
        circle(ctx, pen[0], pen[1], 10, WHITE)
        glow(ctx, pen[0], pen[1], 50, WHITE, 0.6)


def dock_bg(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0B1020"), (0.5, "#1C2540"), (0.62, "#2A2A3A"), (1.0, "#141418")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for i in range(30):                                         # night sky stars
        circle(ctx, (i * 137) % W, 120 + (i * 61) % 420, 2, WHITE, 0.4 + 0.3 * math.sin(t * 3 + i))
    ctx.rectangle(-80, 1040, W + 160, 160)                     # dry dock walls
    rgba(ctx, hexc("#3A3F4A"))
    ctx.fill()
    for k in range(8):
        line(ctx, [(-80, 1060 + 18 * k), (W + 80, 1060 + 18 * k)], hexc("#2A2E38"), 3)
    for x in (60, 1020):                                        # flood lights
        line(ctx, [(x, 1040), (x, 520)], hexc("#555B66"), 10)
        circle(ctx, x, 520, 18, hexc("#FFF2C0"))
        glow(ctx, x, 560, 300, hexc("#FFF2C0"), 0.25)


def crane(ctx, t, drop):
    line(ctx, [(880, 1040), (880, 330)], hexc("#F2B705"), 22)       # tower
    for k in range(9):
        line(ctx, [(868, 1040 - 78 * k), (892, 1000 - 78 * k)], hexc("#C48F00"), 4)
    line(ctx, [(880, 330), (300, 330)], hexc("#F2B705"), 20)        # jib
    line(ctx, [(880, 330), (960, 360)], hexc("#F2B705"), 16)
    rrect(ctx, 930, 340, 70, 60, 6)
    rgba(ctx, hexc("#555B66"))
    ctx.fill()
    by = lerp(560, 960, ease_in_out(drop))                          # keel block on the hook
    line(ctx, [(520, 340), (520, by - 60)], hexc("#B0BEC5"), 4)
    rrect(ctx, 360, by - 60, 320, 90, 6)
    rgba(ctx, hexc("#607D8B"))
    ctx.fill()
    for k in range(5):
        line(ctx, [(380 + 60 * k, by - 60), (380 + 60 * k, by + 30)], hexc("#455A64"), 4)


def sparks(ctx, x, y, t, a=1.0):
    for i in range(14):
        u = (t * 2.2 + i / 14) % 1
        ang = -math.pi / 2 + (i - 7) * 0.22
        r = 30 + 160 * u
        circle(ctx, x + r * math.cos(ang), y + r * math.sin(ang) + 120 * u * u, 4 * (1 - u) + 1,
               hexc("#FFD27A"), a * (1 - u))
    glow(ctx, x, y, 90, hexc("#FFF2C0"), 0.7 * a)


def ensign(ctx, x, y, t, rise):
    """Indian naval ensign rising on a mast (white field, red cross, tricolour canton)."""
    line(ctx, [(x, y), (x, y - 330)], hexc("#CFD8DC"), 8)
    fy = y - 40 - 260 * ease_in_out(rise)
    ctx.save()
    ctx.translate(x + 4, fy)
    wave = 6 * math.sin(t * 6)
    rrect(ctx, 0, -60 + wave * 0.2, 170, 110, 4)
    rgba(ctx, WHITE)
    ctx.fill()
    ctx.rectangle(75, -60, 18, 110)
    rgba(ctx, hexc("#C62828"))
    ctx.fill()
    ctx.rectangle(0, -14, 170, 18)
    ctx.fill()
    for k, c in enumerate((SAFFRON, WHITE, GREEN)):
        ctx.rectangle(4, -56 + 14 * k, 62, 14)
        rgba(ctx, c)
        ctx.fill()
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    def beats(self, d):
        return {"bjp": self.cue("BJP", d * 0.35), "cong": self.cue("CONGRESS", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh", 0.5), (b["bjp"], "tick", 0.6), (b["cong"], "tock", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ocean_surface(ctx, t, sunset=True)
        sway = math.sin(t * 1.8) * 12
        draw_carrier_wake(ctx, 540 + sway, 1240, 1.05, t)
        draw_ins_vikrant(ctx, 540 + sway, 1200, 1.10, t, jet_on_deck=True)
        if t < b["bjp"]:
            tilt = 0.0
        elif t < b["cong"]:
            tilt = 0.18 * ease_out_back(clamp((t - b["bjp"]) / 0.4))       # BJP side dips
        else:
            tilt = 0.18 - 0.36 * ease_out_back(clamp((t - b["cong"]) / 0.4))   # Congress side dips
        tilt += 0.03 * math.sin(t * 3)
        credit_scale(ctx, 540, 360, t, -tilt)
        text(ctx, "CREDIT KISKA?", 540, 250, 76, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=14)


class Y1999(Cued):
    def beats(self, d):
        return {"vaj": self.cue("VAJPAYEE", d * 0.3), "design": self.cue("DESIGN", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "beep", 0.45), (b["vaj"], "pop", 0.5), (b["design"], "tick", 0.45)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        blueprint_bg(ctx, t)
        u = clamp((t - 0.1) / max(0.8, d - 0.4))
        draw_partial(ctx, CARRIER_OUTLINE, u * 1.2, WHITE, 6)
        draw_partial(ctx, ISLAND, (u - 0.5) * 2.2, WHITE, 5)
        if u > 0.75:
            for k in range(6):                                       # deck markings
                xx = 220 + 110 * k
                line(ctx, [(xx, 975), (xx + 50, 975)], hexc("#BFE3FF"), 4, clamp((u - 0.75) * 4))
        text(ctx, "IAC-1 / PROJECT 71", 540, 1110, 40, hexc("#BFE3FF"), font=MONO, bold=True, a=clamp(u * 3))
        year_stamp(ctx, "1999", 540, 420, SAFFRON, clamp(t / 0.5))
        plate(ctx, "VAJPAYEE SARKAR", "DESIGN SHURU", 540, 620, SAFFRON, clamp((t - b["vaj"]) / 0.4), w=600)


class Y2009(Cued):
    def beats(self, d):
        return {"man": self.cue("MANMOHAN", d * 0.3), "neenv": self.cue("NEENV", d * 0.65)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "beep", 0.45), (b["man"], "pop", 0.5), (b["neenv"], "boom", 0.55)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        dock_bg(ctx, t)
        drop = clamp((t - 0.2) / max(0.6, b["neenv"] - 0.2))
        crane(ctx, t, drop)
        landed = t >= b["neenv"]
        if landed:
            u = clamp((t - b["neenv"]) / 0.4)
            glow(ctx, 520, 960, 260, hexc("#FFF2C0"), 0.45 * (1 - u))
            sparks(ctx, 380, 940, t, a=1.0)
            sparks(ctx, 660, 940, t + 0.3, a=1.0)
        year_stamp(ctx, "2009", 540, 420 + 0, CONG_BLUE, clamp(t / 0.5))
        plate(ctx, "MANMOHAN SARKAR", "KEEL / NEENV", 540, 620, CONG_BLUE, clamp((t - b["man"]) / 0.4), w=600)


class Y2022(Cued):
    def beats(self, d):
        return {"modi": self.cue("MODI", d * 0.3), "shamil": self.cue("SHAMIL", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "beep", 0.45), (b["modi"], "pop", 0.5), (b["shamil"], "whoosh", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ocean_surface(ctx, t, sunset=False)
        draw_carrier_wake(ctx, 540, 1250, 1.15, t)
        draw_ins_vikrant(ctx, 540, 1210, 1.20, t, jet_on_deck=False)
        rise = clamp((t - b["shamil"] + 0.3) / 0.8)
        ensign(ctx, 860, 960, t, rise)
        lt = clamp((t - b["shamil"]) / 1.2)                           # MiG-29K off the ski-jump on 'shamil'
        if lt > 0:
            draw_mig29k(ctx, lerp(300, -60, lt), lerp(1000, 700, lt), 0.55 + 0.3 * lt, t, afterburner=True,
                        angle_deg=-14.0)
        year_stamp(ctx, "2022", 540, 420, SAFFRON, clamp(t / 0.5))
        plate(ctx, "MODI SARKAR", "NAVY MEIN SHAMIL", 540, 620, SAFFRON, clamp((t - b["modi"]) / 0.4), w=600)


class Payoff(Cued):
    def beats(self, d):
        return {"teen": self.cue("TEEN", 0.1), "desi": self.cue("DESI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["teen"] + 0.1, "tick", 0.5), (b["teen"] + 0.5, "tick", 0.5), (b["teen"] + 0.9, "tick", 0.5),
                (b["desi"], "shimmer", 0.7)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ocean_surface(ctx, t, sunset=True)
        draw_carrier_wake(ctx, 540, 1250, 1.10, t)
        draw_ins_vikrant(ctx, 540, 1210, 1.15, t, jet_on_deck=True)
        x0, x1, ty = 160, 920, 560                                      # 1999 -> 2009 -> 2022 timeline
        prog = clamp((t - b["teen"]) / 1.4)
        line(ctx, [(x0, ty), (x1, ty)], hexc("#455A64"), 10)
        line(ctx, [(x0, ty), (lerp(x0, x1, prog), ty)], GOLD, 10)
        for i, (yr, c, fx) in enumerate((("1999", SAFFRON, 0.0), ("2009", CONG_BLUE, 0.435), ("2022", SAFFRON, 1.0))):
            on = prog >= fx - 0.01
            px = lerp(x0, x1, fx)
            circle(ctx, px, ty, 26 if on else 18, c if on else hexc("#455A64"))
            if on:
                glow(ctx, px, ty, 70, c, 0.5)
            text(ctx, yr, px, ty + 70, 46, c if on else hexc("#90A4AE"), font=CAPTION_FONT, stroke=(0, 0, 0),
                 stroke_w=8)
        years = int(round(23 * prog))
        text(ctx, f"{years} SAAL", 540, 410, 110, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)
        desi = clamp((t - b["desi"]) / 0.5)
        if desi > 0:
            glow(ctx, 540, 1100, 420, GOLD, 0.35 * desi)
            text(ctx, "MADE IN INDIA", 540, 720, 64, GREEN, font=CAPTION_FONT, a=desi, stroke=(1, 1, 1), stroke_w=8)
        if t > d - 0.45 and d > 0.6:                                   # loop into frame 0
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENE_CLASSES = {"hook": Hook, "y1999": Y1999, "y2009": Y2009, "y2022": Y2022, "payoff": Payoff}

UPLOAD = {
    "titles": [
        "INS Vikrant Ka Credit BJP Ko Ya Congress Ko? Tareekhein Dekho #shorts",
        "Vikrant Kisne Banaya? Vajpayee, Manmohan Ya Modi #shorts",
        "1999, 2009, 2022: INS Vikrant Ka Asli Credit Kiska? #shorts",
    ],
    "thumb_text": "CREDIT KISKA?",
    "queries": [
        "ins vikrant credit bjp congress",
        "ins vikrant kisne banaya",
        "ins vikrant history hindi",
    ],
    "description": (
        "INS Vikrant credit BJP ko ya Congress ko? Jawab tareekhon mein hai:\n"
        "1999 - Vajpayee sarkar ke samay design ka kaam shuru (Project 71 / IAC-1)\n"
        "2009 - Manmohan sarkar ke samay Cochin Shipyard mein keel (neenv) rakhi gayi\n"
        "2013 - pehli baar paani mein utra\n"
        "2022 - Modi sarkar ne Indian Navy mein shamil kiya\n\n"
        "Teen sarkarein aur 23 saal - tab Bharat ko apna pehla desi aircraft carrier mila.\n\n"
        "Sources: Indian Navy, Cochin Shipyard Ltd, PIB (Ministry of Defence, 2 Sep 2022)\n\n"
        "#Shorts #INSVikrant #IndianNavy #RealityShift"
    ),
    "tags": [
        "ins vikrant", "ins vikrant credit", "ins vikrant kisne banaya", "bjp vs congress defence",
        "indian navy aircraft carrier", "vajpayee manmohan modi", "reality shift", "defence shorts hindi",
    ],
    "hashtags": ["#Shorts", "#INSVikrant", "#RealityShift"],
    "pinned_comment": (
        "Faisla aapka: INS Vikrant ka sabse bada credit kisko? 1999 design (Vajpayee), 2009 neenv (Manmohan) "
        "ya 2022 Navy mein shamil (Modi)? Apna jawab tareekh ke saath likho - galiyaan nahi, sirf tark 🇮🇳"
    ),
}


def thumbnail(ctx):
    ocean_surface(ctx, 1.0, sunset=True)
    draw_carrier_wake(ctx, 540, 1250, 1.2, 1.0)
    draw_ins_vikrant(ctx, 540, 1200, 1.25, 1.0, jet_on_deck=True)
    credit_scale(ctx, 540, 520, 1.0, -0.12)
    text(ctx, "INS VIKRANT", 540, 190, 104, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "CREDIT KISKA?", 540, 320, 92, WHITE, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=16)
    text(ctx, "REALITY SHIFT", 540, 1800, 40, CYAN, a=0.85)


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
    story = importlib.import_module("shorts.vikrant_credit")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
