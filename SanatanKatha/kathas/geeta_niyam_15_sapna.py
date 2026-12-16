"""28 Din, 28 Geeta Niyam - Day 15: Maa Ka Diya (~24s, 8 scenes / 15 shots, loop). New shaded art, 16 Dec 2026.

  1. diya    - Maa shelters one flame, Shri Krishna behind her, Ankit turning away -> his tears over the FAIL result
  2. geeta   - Shri Krishna above the clouds with the open Geeta -> his face: this niyam is for you
  3. bechne  - Ankit walks out with his tied-up books, Maa watching from behind
  4. aandhi  - The storm bursts through the window -> five lamps die one by one
  5. maa     - Two hands around a trembling flame -> Maa's face in its light
  6. jale    - The hands glow red -> Maa, crying, refuses to let go -> the books slip from Ankit's hand
  7. kanha   - Shri Krishna's hands close over hers -> the whole home lights up
  8. jud     - Maa's hand on his head -> Ankit with his open book, Shri Krishna behind them; loop
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import ease_in_out, ease_out_back, rnd  # noqa: F401
from core.hook_text import hook_text
from core import murti as m
from core import parivar as p
import core.devta as dv
from core.kurukshetra import cloud
from core.murti import GOLD_L, soft

from kathas.daadi_morpankh import FEET
from kathas.eklavya_krishna import sparkle_burst as _sparkle
from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain

TOPIC = "28 DIN 28 GEETA NIYAM DAY 15 APNE SAPNE PAR TIKNA"
OUTPUTS = {"edge": "geeta_niyam_15_sapna_short.mp4", "files": "geeta_niyam_15_sapna_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 66
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 150

SOURCES = [
    "Bhagavad Gita 2.41 (vyavasayatmika buddhir ekeha: the resolute mind is one-pointed, the irresolute mind has "
    "endless branches) - paraphrased in simple words.",
    "Bhagavad Gita 6.19 (a lamp that does not flicker in a windless place: the image of the steady mind).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday character).",
]

SPEC = [
    {
        "key": "diya", "text": "",
        "visual": "Maa shelters one flame with Shri Krishna behind her, Ankit turns away; close-up of his tears over a FAIL result",
        "vo": [("build", [("क्या आप बार बार फेल होकर,", "KYA AAP BAAR BAAR FAIL HOKAR,"),
                          ("अपना सपना छोड़ने वाले हो।", "APNA SAPNA CHHODNE WALE HO.")], 0.04)],
    },
    {
        "key": "geeta", "text": "",
        "visual": "Shri Krishna above dawn clouds with the open Geeta; close-up of his face",
        "vo": [("awe", [("तो आज का पंद्रहवां गीता नियम,", "TO AAJ KA 15VA GEETA NIYAM,"),
                        ("आपके लिए है।", "AAPKE LIYE HAI.")], 0.04)],
    },
    {
        "key": "bechne", "text": "",
        "visual": "Ankit walks towards us with his tied-up books, Maa watches from the home temple",
        "vo": [("tell", [("अंकित किताबें बेचने निकला,", "ANKIT KITABEIN BECHNE NIKLA,")], 0.04)],
    },
    {
        "key": "aandhi", "text": "",
        "visual": "The storm bursts through the window; five lamps die one by one",
        "vo": [("low", [("तो आंधी में", "TO AANDHI MEIN"),
                        ("सारे दीये बुझ गए।", "SAARE DIYE BUJH GAYE.")], 0.04)],
    },
    {
        "key": "maa", "text": "",
        "visual": "Darkness: two hands around the last flame, then Maa's face appears in its light",
        "vo": [("low", [("अंधेरे में माँ,", "ANDHERE MEIN MAA,"),
                        ("उसके नाम का दीया", "USKE NAAM KA DIYA"),
                        ("हाथों से बचा रही थी।", "HAATHON SE BACHA RAHI THI.")], 0.04)],
    },
    {
        "key": "jale", "text": "",
        "visual": "Her hands glow red; Maa cries but holds on; the books slip from Ankit's hand",
        "vo": [("awe", [("हाथ जल रहे थे,", "HAATH JAL RAHE THE,"),
                        ("पर वो बोली तेरा दीया", "PAR VO BOLI TERA DIYA"),
                        ("नहीं बुझने दूंगी।", "NAHI BUJHNE DOONGI.")], 0.04)],
    },
    {
        "key": "kanha", "text": "",
        "visual": "Shri Krishna's hands close over Maa's hands; the whole home lights up",
        "vo": [("awe", [("तब कान्हा बोले,", "TAB KANHA BOLE,"),
                        ("अपने सपने पर टिके रहो।", "APNE SAPNE PAR TIKE RAHO.")], 0.04)],
    },
    {
        "key": "jud", "text": "",
        "visual": "Maa's hand on Ankit's head; his book open, Shri Krishna behind them; cross-fade to Scene 1",
        "vo": [("punch", [("माँ के लिए जीतना है,", "MAA KE LIYE JEETNA HAI,"),
                          ("तो हमारे साथ जुड़ जाओ।", "TO HAMARE SAATH JUD JAO.")], 0.04)],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KANHA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "MAA": hexc("#FF9EB5"), "DIYA": GOLD_A, "FAIL": hexc("#FF8A80"),
    "SAPNA": hexc("#69F0AE"), "SAPNE": hexc("#69F0AE"), "15VA": SAFF, "GEETA": GOLD_A, "BECHNE": hexc("#FF8A80"),
    "AANDHI": hexc("#FF8A80"), "BUJH": hexc("#FF8A80"), "JAL": SAFF, "NAHI": hexc("#FF8A80"), "JEETNA": GOLD_A,
    "JUD": hexc("#69F0AE"),
})

FY = FEET + 10


def sparkle_burst(ctx, x, y, u, **kw):
    if u > 0:
        _sparkle(ctx, x, y, u, **kw)


def camera(ctx, z, fx=540, fy=700, sx=None, sy=None):
    """World point (fx, fy) lands on screen point (sx, sy) at zoom z."""
    ctx.translate(fx if sx is None else sx, fy if sy is None else sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def shade(ctx, c, a):
    ctx.rectangle(-400, -400, W + 800, H + 800)
    rgba(ctx, hexc(c), a)
    ctx.fill()


def flash(ctx, t, at, c, a, dur):
    if at <= t < at + dur:
        shade(ctx, c, a * (1 - (t - at) / dur))


def sparks(ctx, t, n, c, y0=1500, y1=250, seed=0, a=1.0):
    for i in range(n):
        q = (t * (0.22 + 0.2 * rnd(i, seed + 4)) + rnd(i, seed + 1)) % 1
        soft(ctx, rnd(i, seed + 2) * W + 24 * math.sin(t * 2 + i), lerp(y0, y1, q), 6 + 7 * rnd(i, seed + 3), 6 + 7 * rnd(i, seed + 3), c,
             a * math.sin(math.pi * q))


def rays(ctx, x, y, t, a, n=26, r=1500):
    for k in range(n):
        an = k * math.tau / n + t * 0.10
        ctx.move_to(x, y)
        ctx.line_to(x + r * math.cos(an - .045), y + r * math.sin(an - .045))
        ctx.line_to(x + r * math.cos(an + .045), y + r * math.sin(an + .045))
        ctx.close_path()
        g = cairo.RadialGradient(x, y, 60, x, y, r * 0.75)
        g.add_color_stop_rgba(0, 1, 0.88, 0.50, 0.55 * a)
        g.add_color_stop_rgba(1, 1, 0.80, 0.40, 0)
        ctx.set_source(g)
        ctx.fill()


def backdrop(ctx, t, z=1.7, fx=700, fy=700, dark=1.0, wind=0.4, bolt=0.0, veil=0.25):
    """The room, closer and a little dimmed, behind a close-up."""
    ctx.save()
    camera(ctx, z, fx, fy, 540, 760)
    p.room(ctx, t, dark, wind, bolt)
    ctx.restore()
    shade(ctx, "#05060E", veil)


def bolt_at(t, *at):
    return max([clamp(1 - abs(t - x) / 0.16) for x in at] + [0])


# =============================================================================
# Shots
# =============================================================================
def hook_wide(ctx, t, bolt=0.0, maa_pose="hold"):
    """The payoff picture: one flame in Maa's palms, Shri Krishna shining behind her, her son turning away."""
    p.room(ctx, t, 1.0, 0.8, bolt, altar=0.0)
    glow(ctx, 600, 560, 640, hexc("#FFD27A"), 0.50)
    m.krishna(ctx, 560, 1440, 1.06, t, pose="bless", a=0.96)
    mx, my, ms = 780, 1600, 1.14
    p.lamplight(ctx, 640, 860, 1150, dark=0.42)
    soft(ctx, mx, my - 572 * ms, 430, 430, hexc("#FFA23A"), 0.45)
    p.maa(ctx, mx, my, ms, t, pose=maa_pose, mood="firm", tear=0.75, lit=0.9, wind=0.35 * math.sin(t * 5), halo=0.7)
    p.ankit(ctx, 250, 1500, 1.16, t, pose="carry", mood="sad", look=(-0.8, 0.7))
    sparks(ctx, t, 20, GOLD_L, a=0.7)


class Diya(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("APNA", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, ease_in_out(clamp(t / c))), 600, 800)
            hook_wide(ctx, t, bolt_at(t, 0.55))
            ctx.restore()
            hook_text(ctx, t, "BAAR BAAR", "FAIL HO RAHE HO?", hold=c - 0.22, fade=0.2, y=196)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            backdrop(ctx, t, wind=1.0, bolt=bolt_at(t, c + 0.9), fx=640)
            glow(ctx, 900, 560, 420, hexc("#FFC25A"), 0.35)
            s = lerp(2.15, 2.35, u)
            p.ankit(ctx, 540, 610 + 800 * s, s, t, pose="paper", mood="cry", tear=clamp((t - c + 0.2) / 1.2), look=(0, 0.9), shiver=0.7)
        _film_grain(ctx, t)


def heaven(ctx, t):
    """Dawn above the clouds, where Shri Krishna speaks the niyam."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0, "#141A52"), (0.30, "#5A3A86"), (0.52, "#E07A5A"), (0.68, "#FFC878"), (1, "#8A3A3A")):
        g.add_color_stop_rgb(at, *hexc(c)[:3])
    ctx.set_source(g)
    ctx.rectangle(-300, -300, W + 600, H + 600)
    ctx.fill()
    for k in range(70):
        circle(ctx, rnd(k, 1) * W, rnd(k, 2) * 560, 1.4 + 2 * rnd(k, 3), hexc("#FFF4D0"), 0.35 + 0.3 * math.sin(t * 2 + k))
    for k in range(6):
        cloud(ctx, -100 + 250 * k + 22 * math.sin(t * 0.5 + k), 880 + 90 * rnd(k, 5), 1.0 + 0.5 * rnd(k, 6), hexc("#FFE2B8"), hexc("#B0607A"), seed=k)


def geeta_clouds(ctx, t):
    for k in range(7):
        cloud(ctx, -60 + 200 * k + 30 * math.sin(t * 0.7 + k * 2), 1590 + 60 * (k % 2), 1.5, hexc("#FFF0D0"), hexc("#C87A78"), seed=k + 9)


class Geeta(Cued):
    def beats(self, d):
        return {"g": self.cue("GEETA", 0.6), "e": max(1.2, self.cue("AAPKE", d * 0.6) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(b["g"], "ghanti"), (b["e"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        heaven(ctx, t)
        near = t >= b["e"]
        rays(ctx, 540, 650, t, 0.8)
        if not near:
            z = lerp(1.0, 1.08, ease_in_out(clamp(t / b["e"])))
            ctx.save()
            camera(ctx, z, 540, 700)
            m.krishna(ctx, 540, 660 + 800 * 1.5, 1.5, t, pose="bless")
            geeta_clouds(ctx, t)
            u = ease_in_out(clamp((t - 0.05) / 0.7))
            glow(ctx, 540, 1060, 420, GOLD_L, 0.7 * u)
            p.open_book(ctx, 540, lerp(1330, 1120, u), 1.75, t, u)
            for k in range(34):                                                               # golden letters rise from the pages
                q = (t * 0.45 + rnd(k, 2)) % 1
                soft(ctx, 540 + (rnd(k, 1) - .5) * 400 * (1 + q), 1060 - 520 * q, 9, 9, GOLD_L, u * math.sin(math.pi * q))
            ctx.restore()
        else:
            u = clamp((t - b["e"]) / (d - b["e"]))
            s = lerp(2.15, 2.40, ease_in_out(u))
            m.krishna(ctx, 520, 750 + 800 * s, s, t, pose="bless")
            dv.petals(ctx, t, n=20, seed=15, a=0.9)
            flash(ctx, t, b["e"], "#FFF0C0", 0.7, 0.35)
        sparks(ctx, t, 26, GOLD_L)
        _film_grain(ctx, t)


class Bechne(Cued):
    def events(self, d):
        return [(0.1, "soft_thud"), (d * 0.55, "soft_thud")]

    def draw(self, ctx, t, d):
        u = clamp(t / d)
        ctx.save()
        camera(ctx, lerp(1.10, 1.22, u), 620, 760)
        p.room(ctx, t, 0.15, 0.05)
        soft(ctx, 800, 1196, 110, 20, (0, 0, 0), 0.5)
        p.maa(ctx, 800, 1190, 0.66, t, pose="stand", mood="sad")                              # she watches him go
        for k in range(4):
            p.diya(ctx, 560 + 66 * k, 1168, 0.40, t, seed=k)
        ctx.restore()
        soft(ctx, 360, 1760, 420, 60, (0, 0, 0), 0.6)
        s = lerp(1.15, 1.52, u)                                                               # he walks towards us
        p.ankit(ctx, 390, lerp(1500, 1625, u), s, t, pose="carry", mood="sad", walk=1.0, look=(0, 0.9))
        _film_grain(ctx, t)


class Aandhi(Cued):
    HARD_CUT = True          # the dark must stay dark

    def beats(self, d):
        return {"c": max(0.75, self.cue("SAARE", d * 0.4) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (0.3, "boom"), (self.beats(d)["c"] + 0.1, "whoosh")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            w = ease_out_back(clamp((t + 0.05) / 0.35))
            ctx.save()
            ctx.translate(12 * math.sin(t * 60) * clamp(1 - t / 0.7), 8 * math.cos(t * 52) * clamp(1 - t / 0.7))
            camera(ctx, lerp(1.5, 1.66, clamp(t / c)), 300, 620, 500, 760)
            p.room(ctx, t, lerp(0.35, 0.95, clamp(t / 0.5)), 1.15 * w, bolt_at(t, 0.28))
            ctx.restore()
            p.storm(ctx, t, 1.0, n=12, y0=360, y1=1500)
            flash(ctx, t, 0.22, "#D8E6FF", 0.6, 0.25)
        else:
            step = max(0.14, (d - c - 0.35) / 5)
            left = [1 - clamp((t - c - 0.10 - step * k) / 0.20) for k in range(5)]
            light = sum(left) / 5
            backdrop(ctx, t, z=2.1, fx=520, fy=640, wind=1.0, veil=0.45)
            m.form(ctx, [(-80, 1060), (1160, 1060), (1240, 2000), (-160, 2000)], hexc("#8A5230"), hexc("#1C0C06"), (200, 1060), (700, 1700), k=0.01, w=3)
            for k in range(6):
                line(ctx, [(-100, 1090 + 70 * k * (1 + .2 * k)), (560, 1096 + 70 * k * (1 + .2 * k)), (1200, 1088 + 70 * k * (1 + .2 * k))], hexc("#2A1208"), 3, 0.45)
            for k in range(5):
                x = 130 + 205 * k
                soft(ctx, x, 1146, 130, 26, (0, 0, 0), 0.6)
                soft(ctx, x, 1150, 200, 60, hexc("#FFB04A"), 0.6 * left[k])
                p.diya(ctx, x, 1100, 1.75, t, lit=left[k], wind=1.6, halo=0.6, seed=k)
            p.lamplight(ctx, 540 + 400 * (1 - light), 1000, 1300, dark=lerp(0.92, 0.25, light))
            p.storm(ctx, t, 1.0, n=3, y0=300, y1=900)
            flash(ctx, t, c, "#05060E", 0.6, 0.15)
        _film_grain(ctx, t)


def haath_close(ctx, t, y, s, hot=0.0, shake=0.0, **kw):
    """Maa's two hands around the flame, filling the frame, with her bangled wrists."""
    x = 540 + shake * 5 * math.sin(t * 43)
    for side in (-1, 1):
        wx, wy = x + side * 62 * s, y + 62 * s
        ex, ey = x + side * 190 * s, y + 250 * s
        p.tube(ctx, [(ex, ey), ((ex + wx) / 2, (ey + wy) / 2), (wx, wy)], [40 * s, 34 * s, 25 * s], p.MAA_SKIN, 22, 2)
        an = math.atan2(wy - ey, wx - ex)
        for k in range(6):
            q = 0.50 + 0.07 * k
            ctx.save()
            ctx.translate(lerp(ex, wx, q), lerp(ey, wy, q))
            ctx.rotate(an)
            rrect(ctx, -5 * s, -35 * s, 9 * s, 70 * s, 4 * s)
            g = cairo.LinearGradient(0, -35 * s, 0, 35 * s)
            for at, c in (((0, "#FF6A7A"), (0.4, "#D81E34"), (1, "#5A0612")) if k % 2 else ((0, "#FFEBA0"), (0.4, "#E8AE2E"), (1, "#7A4A0A"))):
                g.add_color_stop_rgb(at, *hexc(c)[:3])
            ctx.set_source(g)
            ctx.fill_preserve()
            m.stroke(ctx, hexc("#3A0608"), 2)
            ctx.restore()
    p.held_lamp(ctx, x, y, s, t, p.MAA_SKIN, hot=hot, **kw)


class Maa(Cued):
    HARD_CUT = True          # the dark must stay dark

    def beats(self, d):
        return {"c": max(0.8, self.cue("USKE", d * 0.3) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / c)
            shade(ctx, "#04050C", 1)
            glow(ctx, 540, 900, 760, hexc("#E07A1E"), 0.40 + 0.35 * u)
            ctx.save()
            camera(ctx, lerp(1.22, 1.0, ease_in_out(u)), 540, 900)
            haath_close(ctx, t, 930, 3.5, wind=1.1 * math.sin(t * 8) * (1 - u), lit=lerp(0.42 + 0.14 * math.sin(t * 22), 1.0, u))
            ctx.restore()
            p.lamplight(ctx, 540, 900, 1150, dark=0.8)
            p.storm(ctx, t, 0.9, n=0, y0=300, y1=1500)
        else:
            u = clamp((t - c) / (d - c))
            backdrop(ctx, t, fx=560, wind=0.8, bolt=bolt_at(t, c + 0.75), veil=0.4)
            glow(ctx, 850, 560, 520, hexc("#FFD27A"), 0.35 * ease_in_out(clamp(u * 2)))
            m.krishna(ctx, 850, 560 + 800 * 1.35, 1.35, t, pose="bless", a=0.50 * ease_in_out(clamp(u * 2)))
            s = lerp(1.95, 2.15, ease_in_out(u))
            p.maa(ctx, 470, 560 + 800 * s, s, t, pose="hold", mood="firm", lit=1.0, look=(0, 0.8), tear=0.35 * u, wind=0.5 * math.sin(t * 6), halo=0.8)
            p.lamplight(ctx, 490, 560 + 250 * s, 1200, dark=0.72)
            sparks(ctx, t, 14, hexc("#FFB04A"), y0=1000, a=0.8)
        _film_grain(ctx, t)


class Jale(Cued):
    HARD_CUT = True          # the dark must stay dark

    def beats(self, d):
        return {"m": max(0.7, self.cue("PAR", d * 0.28) - 0.05), "a": max(1.6, self.cue("NAHI", d * 0.65) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "soft_thud"), (b["a"] + 0.35, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["m"]:
            u = clamp(t / b["m"])
            hot = clamp(0.35 + u) * (0.85 + 0.15 * math.sin(t * 14))
            shade(ctx, "#0A0406", 1)
            glow(ctx, 540, 880, 800, hexc("#E0401A"), 0.65)
            ctx.save()
            camera(ctx, lerp(1.05, 1.22, u), 540, 900)
            haath_close(ctx, t, 940, 3.9, hot=hot, shake=1.0)
            for k in range(12):                                                               # heat and smoke off her skin
                q = (t * 0.7 + k / 12) % 1
                soft(ctx, 540 + (-1 if k % 2 else 1) * (230 + 30 * math.sin(k * 3 + q * 5)), 860 - 420 * q, 34 + 40 * q, 50 + 50 * q, hexc("#D8C0B8"), 0.20 * math.sin(math.pi * q))
            ctx.restore()
            p.lamplight(ctx, 540, 900, 1150, dark=0.7, tint=(1.0, 0.66, 0.46))
            sparks(ctx, t * 1.8, 34, hexc("#FF7A2A"), y0=1100, y1=200)
        elif t < b["a"]:
            u = ease_in_out(clamp((t - b["m"]) / (b["a"] - b["m"])))
            backdrop(ctx, t, z=2.2, fx=600, wind=0.8, veil=0.45)
            glow(ctx, 540, 620, 620, hexc("#FFB04A"), 0.35)
            s = lerp(3.3, 3.6, u)
            p.maa(ctx, 540, 660 + 800 * s, s, t, pose="hold", mood="cry", talk=True, tear=clamp((t - b["m"] + 0.15) / 1.1), lit=1.0, look=(-0.5, -0.1), shiver=0.5, hot=0.8)
            p.lamplight(ctx, 540, 980, 1250, dark=0.55)
            sparks(ctx, t, 16, hexc("#FF9A3A"), y0=1500)
        else:
            u = clamp((t - b["a"]) / (d - b["a"]))
            backdrop(ctx, t, z=1.9, fx=420, wind=0.8, bolt=bolt_at(t, b["a"] + 0.5), veil=0.3)
            s = lerp(2.35, 2.6, ease_in_out(u))
            p.ankit(ctx, 540, 640 + 800 * s, s, t, mood="shock" if u < 0.35 else "cry", tear=clamp((u - 0.15) / 0.7), look=(0.8, 0.1), lit=0.7)
            q = clamp((t - b["a"]) / 0.55)                                                    # the books slip away
            if q < 1:
                p.kitab(ctx, 820 + 40 * q, lerp(860, 1960, q * q), 2.0, 0.5 * q)
            soft(ctx, 1080, 900, 520, 700, hexc("#FFA23A"), 0.35)
            p.lamplight(ctx, 820, 860, 1400, dark=0.45)
        _film_grain(ctx, t)


def lit_home(ctx, t, gold=1.0, x=540, y=560):
    """Every lamp burns again and the whole room turns to gold."""
    p.room(ctx, t, 1.0 - 0.75 * gold, 0.0, altar=0.0)
    shade(ctx, "#E08A2A", 0.22 * gold)
    glow(ctx, x, y, 820, hexc("#FFD27A"), 0.65 * gold)
    rays(ctx, x, y, t, 0.75 * gold)


def floor_lamps(ctx, t, lit, y=1560):
    for k in range(7):
        x = 60 + 160 * k
        yy = y + 46 * abs(k - 3) ** 0.8
        soft(ctx, x, yy + 34, 90, 18, (0, 0, 0), 0.5)
        p.diya(ctx, x, yy, 1.05, t, lit=lit(k), halo=0.55, seed=k)


class Kanha(Cued):
    def beats(self, d):
        return {"c": max(0.95, self.cue("APNE", d * 0.4) - 0.05)}

    def events(self, d):
        return [(0.15, "ghanti"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = ease_in_out(clamp((t - 0.05) / 0.6))
            shade(ctx, "#120A14", 1)
            glow(ctx, 540, 900, 950, hexc("#FFB840"), 0.35 + 0.5 * u)
            rays(ctx, 540, 900, t, 0.9 * u)
            haath_close(ctx, t, 930, 3.1, hot=0.8 * (1 - u), outer=m.BLUE, outer_gap=lerp(150, 16, u))
            for side in (-1, 1):                                                              # his jewelled wrists
                x0, y0 = 540 + side * (3.1 * 1.3 * (66 + lerp(150, 16, u))), 930 + 3.1 * 1.3 * 70
                m.band(ctx, x0 + side * 20, y0 + 6, side * -0.75 + math.pi / 2, 92, 40, True)
            soft(ctx, 540, 800, 420, 460, hexc("#FFE29A"), 0.35 * u)
            sparkle_burst(ctx, 540, 820, clamp((t - 0.45) / 0.9), n=26, r=560)
            sparks(ctx, t, 40, GOLD_L, a=u)
            flash(ctx, t, 0.35, "#FFF0C0", 0.55, 0.35)
        else:
            u = clamp((t - c) / (d - c))
            ctx.save()
            camera(ctx, lerp(1.12, 1.0, ease_in_out(u)), 540, 800)
            lit_home(ctx, t, 1.0, 540, 590)
            m.krishna(ctx, 540, 590 + 800 * 1.26, 1.26, t, pose="bless")
            p.ankit(ctx, 225, 1440, 1.05, t, pose="namaste", mood="hope", tear=0.9, down=1, look=(0.6, -0.8), lit=0.5)
            p.maa(ctx, 800, 1660, 1.12, t, pose="hold", mood="smile", tear=0.8, lit=0.8, look=(-0.4, -0.4), halo=0.8)
            floor_lamps(ctx, t, lambda k: clamp((t - c - 0.06 * k) / 0.22), y=1600)
            ctx.restore()
            dv.petals(ctx, t, n=26, seed=15, a=0.9)
            sparks(ctx, t, 24, GOLD_L)
            flash(ctx, t, c, "#FFF0C0", 0.8, 0.4)
        _film_grain(ctx, t)


class Jud(Cued):
    def beats(self, d):
        return {"c": max(1.3, self.cue("TO", d * 0.5) - 0.05)}

    def events(self, d):
        return [(self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:                                                                             # her hand on his head
            u = ease_in_out(clamp(t / c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, u), 480, 700)
            lit_home(ctx, t, 0.9, 700, 520)
            s = 1.72
            p.ankit(ctx, 330, 660 + 800 * s, s, t, pose="hug", mood="smile", tear=0.85, look=(0.5, -0.2), lit=0.35)
            p.maa(ctx, 778, 760 + 800 * s, s, t, pose="sir", mood="smile", tear=0.7, look=(-0.8, -0.1), lit=0.35)
            ctx.restore()
        else:
            u = clamp((t - c) / (d - c))
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, ease_in_out(u)), 540, 700)
            lit_home(ctx, t, 1.0, 540, 600)
            m.krishna(ctx, 540, 600 + 800 * 1.28, 1.28, t, pose="bless")
            p.maa(ctx, 845, 1640, 1.08, t, pose="stand", mood="smile", look=(-0.5, 0), lit=0.4)
            p.ankit(ctx, 235, 1650, 1.12, t, pose="read", mood="smile", lit=0.4)
            floor_lamps(ctx, t, lambda k: 1.0, y=1600)
            ctx.restore()
            flash(ctx, t, c, "#FFF0C0", 0.5, 0.3)
        dv.petals(ctx, t, n=26, seed=16, a=0.9)
        sparks(ctx, t, 22, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "BAAR BAAR", "FAIL HO RAHE HO?", y=232)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Diya, Geeta, Bechne, Aandhi, Maa, Jale, Kanha, Jud]
SCENE_CLASSES = {"diya": Diya, "geeta": Geeta, "bechne": Bechne, "aandhi": Aandhi, "maa": Maa, "jale": Jale,
                 "kanha": Kanha, "jud": Jud}

UPLOAD = {
    "titles": [
        "Maa Ke Haath Jal Rahe The... Phir Krishna Ne Kya Kiya? | Geeta Niyam 15 #shorts",
        "Krishna Ne Ankit Ka Bujhta Diya Kyun Bachaya? | Geeta Niyam 15 #shorts",
        "Baar Baar Fail? Maa Ka Diya Aur Krishna Ka Jawab | Geeta Niyam 15 #shorts",
        "Baar Baar Fail Ho Rahe Ho? Krishna Ka Jawab | Geeta Niyam 15 #shorts",
    ],
    "title": "Maa Ke Haath Jal Rahe The... Phir Krishna Ne Kya Kiya? | Geeta Niyam 15 #shorts",
    "thumb_text": "BAAR BAAR FAIL",
    "queries": ["geeta niyam 15", "krishna ka jawab fail", "sapna geeta krishna"],
    "description": (
        "Kya aap bhi baar baar fail hokar apna sapna chhodne wale ho? Ankit apni kitabein bechne nikla tha. Aandhi mein "
        "ghar ke saare diye bujh gaye, par Maa uske naam ka ek diya apne haathon se bacha rahi thi. Haath jal rahe the, "
        "phir bhi usne diya nahi bujhne diya. Bhagavad Gita (2.41) kehti hai ki pakke iraade wala mann ek hi lakshya par "
        "tikta hai.\n\n"
        "Aaj ka niyam: apna ek sapna chunein aur aaj uske liye ek chhota kadam zaroor uthayein.\n\n"
        "28 Din, 28 Geeta Niyam - Day 15. Kalpanik prerak katha: Ankit ek kalpanik kirdaar hai.\n\n"
        "Comment mein 'Radhe Radhe' likhkar haajiri lagayein!"
    ),
    "tags": [
        "geeta niyam", "28 din 28 geeta niyam", "krishna ka jawab", "fail hone par kya kare", "maa ka pyar", "geeta gyan",
        "bhagavad gita 2.41", "radhe radhe", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Day 15 haajiri 🙏 Baar baar fail hone par aapko kisne sambhala: MAA ne ya PAPA ne? Unke liye ek line likho, "
        "'Radhe Radhe' ke saath!"
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.5)
    hook_text(ctx, 0.0, "BAAR BAAR", "FAIL HO RAHE HO?", y=150)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, hexc("#B71C1C"), 0.92)
    ctx.fill()
    rrect(ctx, 90, 1210, 900, 290, 36)
    rgba(ctx, GOLD_A)
    ctx.set_line_width(8)
    ctx.stroke()
    big("DAY 15", 1310, 150, (1.0, 1.0, 1.0), 16, max_w=820)
    big("28 DIN 28 GEETA NIYAM", 1435, 80, GOLD_A, 12, max_w=820)
    text(ctx, "DIVYA RAHASYA", 540, 1545, 38, GOLD_A, a=0.85)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
