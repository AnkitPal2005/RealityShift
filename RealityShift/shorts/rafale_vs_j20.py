"""Reality Shift Short: Rafale vs J-20 - Stealth Ya Combat Proven, Jung Mein Bhaari Kaun? (~22s, 5 scenes).

Verified facts:
- China's Chengdu J-20 is a stealth (low-observable) fighter, in PLAAF service since 2017; no combat record.
- Dassault Rafale (IAF, 36 jets from 2020) is a 4.5-generation, non-stealth fighter.
- Rafale carries the SPECTRA integrated electronic-warfare suite (radar warning + jamming).
- MBDA Meteor ramjet BVR missile: range beyond 100 km, large no-escape zone.
- French Rafales flew combat missions over Libya (2011), Mali (2013) and Iraq/Syria (Operation Chammal, 2014+).
The debate question (stealth vs combat-proven) is asked only in the pinned comment.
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

TOPIC = "RAFALE VS J20 STEALTH SPECTRA METEOR COMBAT PROVEN"
OUTPUTS = {"edge": "rafale_vs_j20_short.mp4", "files": "rafale_vs_j20_short.mp4"}
LEGO = {"header": "radar", "caption": "typewriter", "transition": "scan", "palette": "intel", "ending": "poll"}

CLEAN_PUNCTUATION = False
MAX_GAP = 0.45
TAIL_PAD = 0.35
TRIM = {"thresh": 0.006, "keep": 0.04, "keep_tail": 0.06}
MUSIC_BPM = 124
MUSIC_STYLE = "tension"
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+12%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 30.0

SAFFRON = hexc("#FF9933")
RED = hexc("#E2483A")
GOLD = hexc("#FFD166")
CYAN = hexc("#5FD3FF")
GREEN = hexc("#3DDC84")
WHITE = (1.0, 1.0, 1.0)
RAF_GREY = hexc("#8A96A3")
J20_GREY = hexc("#3B4250")
MONO = "Consolas"

SOURCES = [
    "Dassault Aviation / Indian Air Force: Rafale 4.5-gen fighter, SPECTRA EW suite, 36 IAF jets inducted 2020-22.",
    "MBDA: Meteor ramjet BVR air-to-air missile, range beyond 100 km.",
    "IISS Military Balance / US DoD China Military Power Report: J-20 stealth fighter in PLAAF service since 2017.",
    "French MoD: Rafale combat operations - Harmattan (Libya 2011), Serval (Mali 2013), Chammal (Iraq/Syria).",
]

SPEC = [
    {
        "key": "hook",
        "accent": RED,
        "text": "",
        "visual": "Radar scope: J-20 blip fades to a ghost (stealth) while the Rafale blip stays bright",
        "vo": [("hook", [("चीन का जे बीस", "CHINA KA J-20"),
                         ("रडार से छिप सकता है", "RADAR SE CHHIP SAKTA HAI"),
                         ("पर राफेल नहीं छिपता।", "PAR RAFALE NAHI CHHIPTA.")])],
    },
    {
        "key": "spectra",
        "accent": CYAN,
        "text": "",
        "visual": "Rafale fires SPECTRA jamming rings; enemy radar screen fills with static and fake blips",
        "vo": [("build", [("पर राफेल का स्पेक्ट्रा सिस्टम", "PAR RAFALE KA SPECTRA SYSTEM"),
                          ("दुश्मन के रडार को", "DUSHMAN KE RADAR KO"),
                          ("उलझा देता है।", "ULJHA DETA HAI.")])],
    },
    {
        "key": "meteor",
        "accent": GOLD,
        "text": "",
        "visual": "Meteor missile launches; distance ruler runs to 100+ KM toward a far target",
        "vo": [("build", [("और इसकी मीटियोर मिसाइल", "AUR ISKI METEOR MISSILE"),
                          ("सौ किलोमीटर से भी दूर", "100 KM SE BHI DOOR"),
                          ("वार करती है।", "VAAR KARTI HAI.")])],
    },
    {
        "key": "j20",
        "accent": RED,
        "text": "",
        "visual": "J-20 on a hangar apron, 'SERVICE 2017' card, combat counter stuck at 0",
        "vo": [("tell", [("जे बीस नया है", "J-20 NAYA HAI"),
                         ("और उसने आज तक", "AUR USNE AAJ TAK"),
                         ("कोई असली जंग नहीं लड़ी।", "KOI ASLI JANG NAHI LADI.")])],
    },
    {
        "key": "proven",
        "accent": SAFFRON,
        "text": "",
        "visual": "Rafale flies over a map strip; LIBYA, MALI, SYRIA mission badges light up; COMBAT PROVEN; loop",
        "vo": [("punch", [("राफेल लीबिया से सीरिया तक", "RAFALE LIBYA SE SYRIA TAK"),
                          ("असली जंग में", "ASLI JANG MEIN"),
                          ("उतर चुका है।", "UTAR CHUKA HAI.")])],
    },
]

DELIVERY = delivery.build(SPEC)
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "CHINA": RED, "J-20": RED, "RADAR": CYAN, "CHHIP": RED, "RAFALE": SAFFRON, "SPECTRA": CYAN,
    "DUSHMAN": RED, "ULJHA": CYAN, "METEOR": GOLD, "100": GOLD, "KM": GOLD, "VAAR": GOLD,
    "NAYA": RED, "ASLI": GOLD, "JANG": RED, "LIBYA": SAFFRON, "SYRIA": SAFFRON, "UTAR": SAFFRON,
}
for _k in list(HOT):
    HOT[_k.strip(PUNCT + ".,?!")] = HOT[_k]


# ============================================================ jets (top view, nose up = -y)
def _poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def rafale(ctx, x, y, s, ang=0.0, a=1.0, burner=0.0):
    """Rafale top view: close-coupled canards, cropped delta, twin engines, single fin."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if burner > 0:
        for sx in (-14, 14):
            glow(ctx, sx, 150, 40, hexc("#FFB347"), 0.8 * burner * a)
            _poly(ctx, [(sx - 9, 128), (sx + 9, 128), (sx, 128 + 70 * burner)])
            rgba(ctx, hexc("#FFD27A"), 0.9 * a)
            ctx.fill()
    _poly(ctx, [(0, -190), (14, -150), (22, -60), (150, 70), (150, 100), (30, 100), (28, 130), (-28, 130),
                (-30, 100), (-150, 100), (-150, 70), (-22, -60), (-14, -150)])      # fuselage + delta
    rgba(ctx, RAF_GREY, a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#2B323A"), a)
    ctx.set_line_width(3)
    ctx.stroke()
    for sx in (-1, 1):                                                              # canards
        _poly(ctx, [(sx * 18, -70), (sx * 80, -40), (sx * 80, -28), (sx * 20, -40)])
        rgba(ctx, hexc("#77838F"), a)
        ctx.fill()
    ell_ = (0, -120, 10, 30)
    ctx.save()
    ctx.translate(ell_[0], ell_[1])
    ctx.scale(ell_[2], ell_[3])
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#1E3A4C"), a)                                                   # canopy
    ctx.fill()
    for sx in (-1, 1):                                                              # IAF roundel on wings
        circle(ctx, sx * 95, 70, 13, SAFFRON, a)
        circle(ctx, sx * 95, 70, 8, WHITE, a)
        circle(ctx, sx * 95, 70, 4, hexc("#138808"), a)
    ctx.restore()


def j20(ctx, x, y, s, ang=0.0, a=1.0):
    """J-20 top view: long chined nose, canards, delta, twin canted fins (stealth shape)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    _poly(ctx, [(0, -230), (20, -170), (30, -60), (160, 80), (150, 110), (34, 110), (30, 150), (-30, 150),
                (-34, 110), (-150, 110), (-160, 80), (-30, -60), (-20, -170)])
    rgba(ctx, J20_GREY, a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#151820"), a)
    ctx.set_line_width(3)
    ctx.stroke()
    for sx in (-1, 1):
        _poly(ctx, [(sx * 26, -110), (sx * 100, -80), (sx * 98, -66), (sx * 28, -84)])     # canards
        rgba(ctx, hexc("#2E333F"), a)
        ctx.fill()
        _poly(ctx, [(sx * 30, 70), (sx * 70, 120), (sx * 64, 132), (sx * 26, 100)])          # canted fins
        rgba(ctx, hexc("#4A5262"), a)
        ctx.fill()
    ctx.save()
    ctx.translate(0, -150)
    ctx.scale(10, 34)
    ctx.arc(0, 0, 1, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#C8A040"), a)                                                   # gold canopy
    ctx.fill()
    ctx.restore()


def scope(ctx, x, y, r, t, static=0.0):
    circle(ctx, x, y, r + 14, hexc("#0A1A12"))
    circle(ctx, x, y, r, hexc("#06140C"))
    for k in (0.33, 0.66, 1.0):
        ctx.arc(x, y, r * k, 0, math.tau)
        rgba(ctx, GREEN, 0.35)
        ctx.set_line_width(2)
        ctx.stroke()
    line(ctx, [(x - r, y), (x + r, y)], GREEN, 1.5, 0.3)
    line(ctx, [(x, y - r), (x, y + r)], GREEN, 1.5, 0.3)
    sw = t * 2.2
    ctx.move_to(x, y)
    ctx.arc(x, y, r, sw - 0.5, sw)
    ctx.close_path()
    rgba(ctx, GREEN, 0.25)
    ctx.fill()
    line(ctx, [(x, y), (x + r * math.cos(sw), y + r * math.sin(sw))], GREEN, 3, 0.9)
    if static > 0:                                                                   # jamming noise
        for i in range(int(160 * static)):
            rr = r * math.sqrt(rnd(i + int(t * 20) * 7, 1))
            aa = math.tau * rnd(i + int(t * 20) * 7, 2)
            circle(ctx, x + rr * math.cos(aa), y + rr * math.sin(aa), 2.5, GREEN, 0.7 * static)


def blip(ctx, x, y, c, a, label):
    if a <= 0:
        return
    glow(ctx, x, y, 40, c, 0.6 * a)
    circle(ctx, x, y, 11, c, a)
    text(ctx, label, x, y - 34, 30, c, font=MONO, bold=True, a=a)


def sky(ctx, t, warm=False):
    g = cairo.LinearGradient(0, 0, 0, H)
    stops = (("#0B1A33", "#1E3D6B", "#5B86B8", "#A9C7E3") if not warm else
             ("#1A1030", "#5A2A4A", "#E07A3A", "#FFC27A"))
    for at, c in zip((0.0, 0.4, 0.75, 1.0), stops):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for i in range(7):                                                               # drifting clouds
        cx = (i * 190 + t * 60) % (W + 300) - 150
        cy = 300 + 180 * rnd(i, 3) + (i % 3) * 300
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(2.6, 0.7)
        glow(ctx, 0, 0, 90, WHITE, 0.10)
        ctx.restore()


def card(ctx, label, x, y, c, u, size=44, w=None):
    if u <= 0:
        return
    k = ease_out_back(clamp(u))
    w = w or (len(label) * size * 0.55 + 60)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -w / 2, -size * 0.85, w, size * 1.7, 12)
    rgba(ctx, hexc("#0B1220"), 0.88)
    ctx.fill()
    rrect(ctx, -w / 2, -size * 0.85, w, size * 1.7, 12)
    rgba(ctx, c)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, label, 0, 0, size, c, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=8)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    def beats(self, d):
        return {"chhip": self.cue("CHHIP", d * 0.35), "rafale": self.cue("RAFALE", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "beep", 0.5), (b["chhip"], "zap", 0.5), (b["rafale"], "beep", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sky(ctx, t)
        ghost = clamp((t - b["chhip"]) / 0.6)
        j20(ctx, 300, 560 + 10 * math.sin(t * 2), 0.95, ang=0.12, a=1.0 - 0.75 * ghost)
        rafale(ctx, 790, 600 + 10 * math.sin(t * 2 + 1), 0.95, ang=-0.12, burner=0.6)
        scope(ctx, 540, 1000, 190, t)
        blip(ctx, 460, 940, RED, 1.0 - ghost, "J-20")
        if ghost >= 1:
            ctx.arc(460, 940, 26, 0, math.tau)
            rgba(ctx, RED, 0.35 + 0.2 * math.sin(t * 8))
            ctx.set_line_width(2)
            ctx.set_dash([6, 6])
            ctx.stroke()
            ctx.set_dash([])
        blip(ctx, 620, 1050, SAFFRON, clamp((t - b["rafale"] + 0.2) / 0.3) if t > 0.4 else 1.0, "RAFALE")
        card(ctx, "STEALTH", 300, 300, RED, clamp((t - b["chhip"]) / 0.4), size=46)
        card(ctx, "NO STEALTH", 790, 300, SAFFRON, clamp((t - b["rafale"]) / 0.4), size=46)


class Spectra(Cued):
    def beats(self, d):
        return {"spectra": self.cue("SPECTRA", d * 0.25), "uljha": self.cue("ULJHA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["spectra"], "whoosh", 0.5), (b["uljha"], "zap", 0.7)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sky(ctx, t)
        on = clamp((t - b["spectra"]) / 0.4)
        rafale(ctx, 540, 520, 1.15, burner=0.5)
        for i in range(5):                                                           # jamming rings
            u = ((t * 0.9) + i / 5) % 1
            if on > 0:
                ctx.arc(540, 520, 120 + 520 * u, 0, math.tau)
                rgba(ctx, CYAN, 0.6 * (1 - u) * on)
                ctx.set_line_width(6)
                ctx.stroke()
        static = clamp((t - b["uljha"] + 0.3) / 0.5)
        scope(ctx, 540, 1050, 180, t, static=static)
        if static > 0:
            for k in range(4):                                                       # fake blips
                blip(ctx, 540 + 120 * math.cos(k * 1.7 + t), 1050 + 100 * math.sin(k * 2.3 + t), RED,
                     static * 0.9, "?")
        card(ctx, "SPECTRA EW", 540, 250, CYAN, on, size=50)
        card(ctx, "RADAR JAMMED", 540, 830, RED, static, size=44)


class Meteor(Cued):
    def beats(self, d):
        return {"meteor": self.cue("METEOR", d * 0.2), "km": self.cue("KM", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(b["meteor"], "whoosh", 0.7), (b["km"], "tick", 0.5)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sky(ctx, t)
        fly = clamp((t - b["meteor"]) / max(0.8, d - b["meteor"] - 0.2))
        rafale(ctx, 180, 1050, 0.62, ang=0.0, burner=0.4)
        mx, my = lerp(180, 900, ease_in_out(fly)), lerp(940, 380, ease_in_out(fly))
        tx, ty = 900, 380
        if fly > 0:
            ang = math.atan2(ty - 940, tx - 180)                                     # true flight angle
            line(ctx, [(180, 960), (mx, my)], WHITE, 6, 0.35)
            ctx.save()
            ctx.translate(mx, my)
            ctx.rotate(ang)
            rrect(ctx, -40, -8, 80, 16, 6)
            rgba(ctx, hexc("#E8ECEF"))
            ctx.fill()
            _poly(ctx, [(40, -8), (62, 0), (40, 8)])
            rgba(ctx, RED)
            ctx.fill()
            glow(ctx, -46, 0, 34, hexc("#FFB347"), 0.9)
            ctx.restore()
        j20(ctx, tx, ty, 0.42, ang=math.pi, a=0.9)                                   # far target
        ctx.arc(tx, ty, 70 + 6 * math.sin(t * 8), 0, math.tau)
        rgba(ctx, RED, 0.8)
        ctx.set_line_width(4)
        ctx.stroke()
        if fly >= 0.98:
            glow(ctx, tx, ty, 160, hexc("#FFD27A"), 0.7)
        km = int(round(100 * clamp((t - b["km"] + 0.6) / 0.8)))                     # distance ruler
        line(ctx, [(140, 1010), (940, 1010)], GOLD, 4, 0.6)
        for k in range(6):
            line(ctx, [(140 + 160 * k, 998), (140 + 160 * k, 1022)], GOLD, 4, 0.8)
        card(ctx, f"{km}+ KM" if km >= 100 else f"{km} KM", 540, 930, GOLD, 1.0 if t > b["km"] - 0.6 else 0.0,
             size=52, w=280)
        card(ctx, "METEOR BVR", 540, 250, GOLD, clamp((t - b["meteor"]) / 0.4), size=50)


class J20Scene(Cued):
    def beats(self, d):
        return {"naya": self.cue("NAYA", d * 0.2), "jang": self.cue("JANG", d * 0.7)}

    def events(self, d):
        b = self.beats(d)
        return [(b["naya"], "pop", 0.5), (b["jang"], "soft_thud", 0.6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in ((0.0, "#1A1F2B"), (0.55, "#2E3644"), (1.0, "#14171E")):
            g.add_color_stop_rgb(at, *hexc(c))
        ctx.set_source(g)
        ctx.rectangle(-80, -80, W + 160, H + 160)
        ctx.fill()
        for k in range(9):                                                           # apron markings
            line(ctx, [(-80, 760 + 70 * k), (W + 80, 760 + 70 * k)], hexc("#3C4554"), 3, 0.5)
        line(ctx, [(540, 380), (540, 1300)], hexc("#C8A040"), 6, 0.5)
        j20(ctx, 540, 820, 1.35)
        card(ctx, "SERVICE: 2017", 540, 260, CYAN, clamp((t - b["naya"]) / 0.4), size=46)
        hit = clamp((t - b["jang"]) / 0.4)
        card(ctx, "COMBAT: 0", 540, 820, RED, hit, size=72, w=440)
        if hit > 0:
            ctx.save()
            ctx.translate(540, 820)
            ctx.rotate(-0.12)
            rrect(ctx, -250, -70, 500, 140, 10)
            rgba(ctx, RED, 0.7 * hit)
            ctx.set_line_width(8)
            ctx.stroke()
            ctx.restore()


MISSIONS = (("LIBYA 2011", 250, 560), ("MALI 2013", 170, 860), ("SYRIA / IRAQ", 820, 600))


class Proven(Cued):
    def beats(self, d):
        return {"libya": self.cue("LIBYA", 0.1), "syria": self.cue("SYRIA", d * 0.3),
                "utar": self.cue("UTAR", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["libya"], "pop", 0.5), (b["libya"] + 0.4, "pop", 0.5), (b["syria"], "pop", 0.5),
                (b["utar"], "boom", 0.7)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        sky(ctx, t, warm=True)
        for k, (lab, mx, my) in enumerate(MISSIONS):                                 # mission badges
            on = clamp((t - b["libya"] - 0.4 * k) / 0.35) if k < 2 else clamp((t - b["syria"]) / 0.35)
            if on > 0:
                glow(ctx, mx, my, 120, SAFFRON, 0.45 * on)
                circle(ctx, mx, my, 16, SAFFRON, on)
                card(ctx, lab, mx, my - 70, WHITE, on, size=34)
        fx = lerp(-150, 1230, clamp(t / max(d, 0.1)))
        rafale(ctx, 540 + 0.0 * fx, 820 - 20 * math.sin(t * 2), 1.1, ang=0.0, burner=0.9)
        proven = clamp((t - b["utar"]) / 0.4)
        card(ctx, "COMBAT PROVEN", 540, 260, GOLD, proven, size=64, w=620)
        if proven > 0:
            glow(ctx, 540, 820, 380, GOLD, 0.3 * proven)
        if t > d - 0.45 and d > 0.6:                                                 # loop into frame 0
            alpha = clamp((t - (d - 0.45)) / 0.45)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(alpha)


SCENE_CLASSES = {"hook": Hook, "spectra": Spectra, "meteor": Meteor, "j20": J20Scene, "proven": Proven}

UPLOAD = {
    "titles": [
        "Rafale vs J-20: Stealth Ya Combat Proven, Jung Mein Bhaari Kaun? #shorts",
        "China Ka J-20 Radar Se Chhupta Hai... Phir Bhi Rafale Kyun Bhaari? #shorts",
        "J-20 Stealth vs Rafale SPECTRA: Asli Jung Kaun Jeetega? #shorts",
    ],
    "thumb_text": "RAFALE vs J-20",
    "queries": [
        "rafale vs j20",
        "rafale vs j20 hindi",
        "j20 stealth vs rafale spectra",
    ],
    "description": (
        "Rafale vs J-20: China ka J-20 stealth fighter radar se chhip sakta hai, par Rafale nahi chhipta. "
        "Phir bhi Rafale ke paas SPECTRA electronic warfare system hai jo dushman ke radar ko uljha deta hai, "
        "aur Meteor missile 100 km se bhi door vaar karti hai. J-20 (service 2017) ne aaj tak koi asli jung "
        "nahi ladi, jabki Rafale Libya, Mali aur Syria/Iraq mein combat kar chuka hai.\n\n"
        "Sources: Dassault Aviation, MBDA, IISS Military Balance, French MoD\n\n"
        "#Shorts #Rafale #J20 #IndianAirForce #RealityShift"
    ),
    "tags": [
        "rafale vs j20", "rafale vs j20 hindi", "j20 stealth fighter", "rafale spectra", "meteor missile",
        "indian air force rafale", "india vs china air force", "reality shift", "defence shorts hindi",
    ],
    "hashtags": ["#Shorts", "#Rafale", "#RealityShift"],
    "pinned_comment": (
        "Seedha sawaal: jung mein kya zyada kaam aayega - J-20 ka STEALTH ya Rafale ka COMBAT EXPERIENCE + "
        "SPECTRA? Comment mein sirf ek likho: STEALTH ya RAFALE ✈️"
    ),
}


def thumbnail(ctx):
    sky(ctx, 0.5, warm=True)
    j20(ctx, 290, 1000, 1.35, ang=0.15)
    rafale(ctx, 800, 1000, 1.35, ang=-0.15, burner=0.8)
    text(ctx, "VS", 545, 1000, 130, WHITE, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "RAFALE vs J-20", 540, 210, 110, GOLD, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "JUNG MEIN BHAARI KAUN?", 540, 340, 74, WHITE, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=14)
    text(ctx, "STEALTH", 290, 1400, 64, RED, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=12)
    text(ctx, "COMBAT PROVEN", 790, 1400, 64, SAFFRON, font=CAPTION_FONT, stroke=(0, 0, 0), stroke_w=12)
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
    story = importlib.import_module("shorts.rafale_vs_j20")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    write_alignment(final)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
