"""Villain Ki Side, launch Short: Ab Haarne Wale Bolenge (~32 s, 8 scenes). PAPER CUT-OUT, series opener before Episode 1.

Slot: Wed 30 Dec 2026, before villain_01_shakuni. Script approved in chat, 29 Dec 2026.

  1. jeet   - A golden victory parade: flags, garlands, marigold rain
  2. haar   - Everything goes black; one lamp is left, three shapes stand behind it
  3. ravan  - Ten pairs of eyes open one by one in the dark, then the fire shows him
  4. dury   - His brothers stand behind him in rows and fade out, until he is alone
  5. paase  - Two dice drop; where they land the palace pillars crack and fall
  6. maafi  - The three walk toward the camera together
  7. himmat - Only their eyes in the dark
  8. naam   - The dice stop; Shakuni's face comes into the light
"""

import math
from pathlib import Path
import random
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core import papercut as pc
from core import parivar as p
from core.engine import circle, line, rgba
from core.hastinapur import purush
from core.murti import GOLD_D, GOLD_L, form, mix

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_25_waqt import paasa
from kathas.ravan_lauta import PROUD, SIDES, ravan
from kathas.villain_01_shakuni import DICE, FG, LIMP, dim, garland, kaksh, piece, shakuni

# ============================================================ settings
TOPIC = "VILLAIN KI SIDE LAUNCH AB HAARNE WALE BOLENGE RAVAN DURYODHAN SHAKUNI"
OUTPUTS = {"edge": "villain_00_launch_short.mp4", "files": "villain_00_launch_short.mp4"}
MUSIC_STYLE = "march"
MUSIC_BPM = 90
MUSIC_SEED = 3000
MUSIC_VOLUME = 0.14
TAIL_PAD = 0.25
END_HOLD = 1.1             # Shakuni's reveal and the series name stay readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Valmiki Ramayan, Yuddha Kand, Sarga 9 and 16: Ravan rejects Vibhishan's advice (valmikiramayan.net, read 28 Dec 2026).",
    "Mahabharata: Duryodhana, eldest of the hundred Kaurava brothers, who all die in the war; Shakuni plays the dice for him in the "
    "Sabha Parva (read via the Wikipedia articles 'Gandhari' and 'Shakuni', 29 Dec 2026).",
    "Note: the villains speaking for themselves is an imagined device; the series shows their mistake as well as their reason.",
]

SPEC = [
    {"key": "jeet", "text": "", "visual": "Golden victory parade with flags, garlands and marigold rain",
     "vo": [("open", [("आज तक तुमने,", "AAJ TAK TUMNE,"), ("सिर्फ जीतने वालों की कहानी सुनी है।", "SIRF JEETNE WALON KI KAHANI SUNI HAI.")], 0.12)]},
    {"key": "haar", "text": "", "visual": "All goes black; one lamp, three shapes behind it",
     "vo": [("punch", [("अब,", "AB,"), ("हारने वाले बोलेंगे।", "HAARNE WALE BOLENGE.")], 0.14)]},
    {"key": "ravan", "text": "", "visual": "Ten pairs of eyes open in the dark, then firelight shows Ravan",
     "vo": [("low", [("एक, जिसके दस सिर थे,", "EK, JISKE DAS SIR THE,"), ("पर उसने सुनी किसी की नहीं।", "PAR USNE SUNI KISI KI NAHI.")], 0.12)]},
    {"key": "dury", "text": "", "visual": "Duryodhan before rows of brothers who fade until he is alone",
     "vo": [("low", [("एक, जो सौ भाइयों में सबसे बड़ा था,", "EK, JO SAU BHAIYON MEIN SABSE BADA THA,"),
                     ("और अंत में अकेला रह गया।", "AUR ANT MEIN AKELA REH GAYA.")], 0.12)]},
    {"key": "paase", "text": "", "visual": "Two dice drop and the palace pillars crack and fall",
     "vo": [("low", [("और एक, जिसने बस पासे फेंके,", "AUR EK, JISNE BAS PAASE PHENKE,"), ("और पूरा कुल मिट गया।", "AUR POORA KUL MIT GAYA.")], 0.12)]},
    {"key": "maafi", "text": "", "visual": "Ravan, Duryodhan and Shakuni walk toward the camera",
     "vo": [("punch", [("हम माफी मांगने नहीं आए।", "HUM MAAFI MAANGNE NAHI AAYE.")], 0.12),
            ("tell", [("हम वो कहने आए हैं, जो हमने कभी कहा नहीं।", "HUM WO KEHNE AAYE HAIN, JO HUMNE KABHI KAHA NAHI.")], 0.12)]},
    {"key": "himmat", "text": "", "visual": "Only the three pairs of eyes in the dark",
     "vo": [("ask", [("सुनने की हिम्मत है?", "SUNNE KI HIMMAT HAI?")], 0.16)]},
    {"key": "naam", "text": "", "visual": "The dice stop and Shakuni's face comes into the light",
     "vo": [("low", [("तो पहला नाम...", "TO PEHLA NAAM..."), ("शकुनि।", "SHAKUNI.")], 0.20)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"RAVAN": hexc("#FF8A80"), "SHAKUNI": hexc("#FF8A80"), "HAARNE": hexc("#FF8A80")})


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


HIPS = ((-176, -580), (-84, -470), (176, -580), (84, -470))
WALK = ((-138, -560), (-124, -440), (138, -560), (124, -440))


def duryodhan(ctx, x, s, t, mood="firm", joints=HIPS, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "duryodhan", mood=mood, joints=joints, kinds=("fist", "fist"), **kw)


def shape(ctx, fn, col, bbox, a=1.0):
    """A figure as flat dark paper."""
    ctx.save()
    x, y, w, h = bbox
    ctx.rectangle(x, y, w, h)
    ctx.clip()
    ctx.push_group()
    fn()
    pat = ctx.pop_group()
    rgba(ctx, col, a)
    ctx.mask(pat)
    ctx.restore()


def eyes(ctx, x, y, s, op, t, col=(1.0, 0.72, 0.25), rot=0.0):
    """A pair of burning eyes; op 0..1 opens the lids."""
    if op <= 0:
        return
    if (t * 0.4 + x * 0.013) % 1 > 0.96:
        op *= 0.15
    glow(ctx, x, y, 60 * s, hexc("#FF5A1E"), 0.55 * op)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    for d in (-1, 1):
        ctx.move_to(d * 7, 5)
        ctx.curve_to(d * 12, -9 * op, d * 24, -13 * op, d * 33, -5)
        ctx.curve_to(d * 26, 8 * op, d * 14, 9 * op, d * 7, 5)
        ctx.close_path()
        rgba(ctx, col)
        ctx.fill()
        circle(ctx, d * 19, -1, 5.0 * op, hexc("#3A0606"))
        line(ctx, [(d * 4, -7), (d * 34, -19)], hexc("#7A1A0A"), 4)
    ctx.restore()


# ============================================================ paper worlds
def vijay(ctx, tq):
    """Victory day: gold rays, a city of white domes, rows of flags and a cheering crowd."""
    pc.paper_sky(ctx, ("#F09A2A", "#FFBE4A", "#FFDC82", "#FFF2C4"), seed=401, top=120, span=900)
    pc.rays(ctx, 540, 960, 26, 1600, "#FFF2B8", "#FFC84A", rot=tq * 0.16, a=0.5)
    pc.disc(ctx, 540, 900, 170, "#FFF6D0")

    def city():
        for x, w, h in ((60, 170, 330), (250, 200, 470), (540, 260, 620), (830, 200, 470), (1020, 170, 330)):
            form(ctx, [(x - w / 2, 1260), (x - w / 2, 1260 - h * 0.6), (x + w / 2, 1260 - h * 0.6), (x + w / 2, 1260)], hexc("#FFF8E6"), hexc("#E0B878"),
                 (x - w / 2, 0), (x + w / 2, 0), k=0.02, w=1.5)
            form(ctx, [(x - w * 0.46, 1260 - h * 0.6), (x - w * 0.5, 1260 - h * 0.78), (x, 1260 - h), (x + w * 0.5, 1260 - h * 0.78), (x + w * 0.46, 1260 - h * 0.6)],
                 hexc("#FFD86A"), hexc("#B8741A"), (x - w / 2, 1260 - h), (x + w / 2, 1260 - h * 0.6), k=0.2, w=1.5)
            line(ctx, [(x, 1260 - h), (x, 1200 - h)], hexc("#8A4A10"), 6)
            sw = 10 * math.sin(tq * 5 + x)
            form(ctx, [(x, 1200 - h), (x + 62, 1212 - h + sw), (x, 1232 - h)], hexc("#FF6A3A"), hexc("#B81E1E"), (x, 0), (x + 60, 0), k=0.06, w=1)
    pc.cutout(ctx, city, edge=5)
    pc.torn_layer(ctx, 1250, "#E8923A", seed=402, amp=8, jag=4)
    for row, (y, c, sc) in enumerate(((1390, "#B84A22", 0.8), (1520, "#7E2A1C", 1.0), (1690, "#4A1414", 1.25))):
        r = random.Random(403 + row)
        for k in range(12):
            x = -20 + 98 * k + (40 if row % 2 else 0)
            hop = 22 * abs(math.sin(tq * 5 + k * 1.7 + row))
            circle(ctx, x, y - 60 * sc - hop, 32 * sc, hexc(c))
            ctx.rectangle(x - 46 * sc, y - 34 * sc - hop, 92 * sc, 420)
            rgba(ctx, hexc(c))
            ctx.fill()
            for d in (-1, 1):
                line(ctx, [(x + d * 38 * sc, y - 20 * sc - hop), (x + d * (62 + 10 * r.random()) * sc, y - 140 * sc - hop)], hexc(c), 18 * sc)
    for k in range(3):
        garland(ctx, -20 + 373 * k, 353 + 373 * k, 480, 130, tq)


def andhera(ctx, tq, red=0.0):
    ctx.set_source_rgb(*mix(hexc("#07060C"), hexc("#260608"), red))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(3):
        pc.torn_layer(ctx, 700 + 380 * k, mix(mix(hexc("#0E0C16"), hexc("#06050A"), k / 2), hexc("#3A0A0A"), red * 0.7), seed=411 + k, amp=16, jag=4, shadow=0.3)


def mahal_stambh(ctx, tq, fall):
    """The hall of the Kurus: four pillars and a roof beam; fall 0..1 brings them down one after another."""
    ctx.set_source_rgb(*hexc("#3A1420"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    glow(ctx, 540, 900, 760, hexc("#FF8A3A"), 0.45)
    pc.torn_layer(ctx, 760, "#4E1C28", seed=421, amp=12, jag=4)
    pc.torn_layer(ctx, 1430, "#5A2A22", seed=422, amp=8, jag=4, shadow=0.4)
    beam = _ease((fall - 0.35) / 0.5)

    def roof():
        ctx.save()
        ctx.translate(0, 900 * beam * beam)
        ctx.rotate(0.10 * beam)
        form(ctx, [(-120, 520), (1200, 520), (1200, 620), (-120, 620)], hexc("#F0C46A"), hexc("#8A5418"), (0, 520), (0, 620), k=0.02, w=2)
        for k in range(14):
            circle(ctx, -60 + 96 * k, 570, 22, hexc("#A81E2E"))
        ctx.restore()
    for i, x in enumerate((120, 400, 680, 960)):
        q = clamp((fall - 0.13 * i) / 0.55)

        def pillar(x=x, q=q, i=i):
            for part, (y0, y1) in enumerate(((620, 1010), (1010, 1460))):
                ctx.save()
                d = -1 if i % 2 else 1
                if part == 0:
                    ctx.translate(x + d * 90 * q, y1 + 520 * q * q)
                    ctx.rotate(d * 1.25 * q)
                else:
                    ctx.translate(x, y1)
                    ctx.rotate(d * 0.06 * q)
                h = y1 - y0
                form(ctx, [(-52, -h), (-30, -h + 16 * q), (0, -h - 12 * q), (28, -h + 20 * q), (52, -h), (52, 0), (20, -14 * q), (-14, 10 * q), (-52, 0)],
                     hexc("#F4DDA6"), hexc("#94683A"), (-52, 0), (52, 0), k=0.02, w=2)
                for k in range(-2, 3):
                    line(ctx, [(k * 18, -h + 22), (k * 18, -14)], hexc("#A87A44"), 4, 0.7)
                ctx.restore()
        pc.cutout(ctx, pillar, edge=5)
        if 0 < q < 1:
            r = random.Random(430 + i)
            for k in range(9):
                a, v = r.uniform(0, math.tau), r.uniform(60, 240)
                circle(ctx, x + v * q * math.cos(a), 1010 + v * q * math.sin(a) + 260 * q * q, r.uniform(6, 16), hexc("#E8C88A"), 1 - q)
    pc.cutout(ctx, roof, edge=5)


# ============================================================ scenes
class Jeet(Cued):
    """Frame 0 is already the parade: gold, flags, marigold rain."""

    def beats(self, d):
        return {"j": self.cue("SIRF", d * 0.35)}

    def events(self, d):
        return [(0.0, "shankh"), (0.1, "ghanti"), (self.beats(d)["j"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.14, clamp(tq / d)), k=0.1)
        vijay(ctx, tq)
        ctx.restore()
        pc.bits(ctx, tq, n=60, seed=40, cols=("#FF8A1E", "#FFD24A", "#F0364A", "#FFF6E0"), fall=320, drift=40, size=(9, 20))
        pc.label(ctx, 540, 320, ["AAJ", "TAK"], t + 0.3, size=120, seed=41)
        pc.label(ctx, 540, 470, ["SIRF", "JEETNE", "WALE"], t - b["j"], red=("JEETNE",), size=118, bg="#FFF2D0", seed=42)
        pc.grain(ctx)


class Haar(Cued):
    """Cut to black. One lamp, and the outline of three men behind it."""

    def beats(self, d):
        return {"h": self.cue("HAARNE", d * 0.3)}

    def events(self, d):
        return [(0.0, "boom"), (self.beats(d)["h"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        up = _ease((tq - b["h"] + 0.1) / 0.7)
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        andhera(ctx, tq)
        glow(ctx, 540, 980, 820, hexc("#FF8A3A"), 0.9 * up)
        for x, s, ft, c, fn in ((540, 1.0, 1490, "#1C0E12", lambda c, xx, ss, tt, **k: ravan(c, xx, ss, tt, joints=PROUD, **k)), (250, 0.80, 1610, "#0B0609", duryodhan),
                                (830, 0.82, 1610, "#0B0609", lambda c, xx, ss, tt, **k: shakuni(c, xx, ss, tt, joints=LIMP, dice=False, **k))):
            shape(ctx, lambda x=x, s=s, fn=fn, ft=ft: fn(ctx, x, s, tq, feet=ft), hexc(c), (x - 520, 300, 1040, 1400), a=up)
        p.diya(ctx, 540, 1640, 2.0, tq, halo=0.8)
        ctx.restore()
        pc.label(ctx, 540, 330, ["AB"], t + 0.05, red=("AB",), size=150, seed=43)
        pc.label(ctx, 540, 500, ["HAARNE", "WALE", "BOLENGE"], t - b["h"], red=("HAARNE",), size=96, bg="#FFF2D0", seed=44)
        pc.grain(ctx)


class Ravan(Cued):
    """Ten pairs of eyes open one after another; PAR: fire behind, and he is there."""

    def beats(self, d):
        return {"p": self.cue("PAR", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.08 + (b["p"] - 0.3) * k / 10, "tick") for k in range(10)] + [(b["p"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s, x = 1.1, 540
        on = tq >= b["p"]
        ctx.save()
        z = lerp(1.18, 1.30, clamp(tq / b["p"])) if not on else lerp(1.32, 1.46, clamp((tq - b["p"]) / 2))
        pc.cam(ctx, 540, head_y(s) + (60 if not on else 90), z, k=1.0, ay=1000)
        andhera(ctx, tq, red=1.0 if on else 0.0)
        if not on:
            order = [(0, 1)] + sorted(SIDES, key=lambda q: (q[0], q[1]))
            for n, (k, side) in enumerate(order):
                op = clamp((tq - 0.05 - (b["p"] - 0.35) * n / 10) / 0.2)
                hx, hy = (x, head_y(s)) if k == 0 else (x + side * (78 + 74 * (k - 1)) * s, FG + (-800 + 26 * k) * s)
                eyes(ctx, hx, hy, (1.7 if k == 0 else 1.35 - 0.05 * k) * s, op, tq, rot=side * 0.05 * k if k else 0)
        else:
            u = tq - b["p"]
            pc.rays(ctx, 540, head_y(s), 22, 1200, "#FF7A2A", "#8A1410", rot=tq * 0.2, a=0.35)
            glow(ctx, 540, head_y(s) + 40, 620, hexc("#FF6A1E"), 0.7)
            piece(ctx, lambda: ravan(ctx, x, s, tq, mood="anger", joints=PROUD), x, tq, s=s, wide=1.5, seed=1)
            for k in range(9):
                ctx.save()
                ctx.translate(20 + 130 * k, 1500)
                p.flame(ctx, 230 + 70 * math.sin(k * 2.2), tq, seed=k)
                ctx.restore()
            pc.pulse(ctx, u / 0.5, col=(1.0, 0.35, 0.05), a=0.5)
        ctx.restore()
        if not on:
            n = min(10, 1 + int(max(0, tq - 0.05) / max(0.1, (b["p"] - 0.35)) * 10))
            pc.label(ctx, 540, 320, [str(n), "SIR"], t + 0.05, red=(str(n),), size=150, seed=45)
        else:
            pc.label(ctx, 540, 320, ["SUNI", "KISI", "KI", "NAHI"], tq - b["p"], red=("NAHI",), size=108, seed=46)
        pc.grain(ctx)


class Dury(Cued):
    """Rows of brothers behind him; AUR: they go, back row first, until the hall is empty."""

    def beats(self, d):
        return {"a": self.cue("AUR", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh")] + [(b["a"] + 0.16 * k, "soft_thud") for k in range(6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        gone = clamp((tq - b["a"]) / 1.2)
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.05, clamp(tq / b["a"])) + 0.16 * _ease((tq - b["a"]) / 1.6), k=0.3)
        pc.paper_sky(ctx, tuple(mix(hexc(c), hexc("#0A0A16"), 0.72 * gone) for c in ("#5A1A2A", "#A83A34", "#E8803A", "#FFC46A")), seed=441, top=120, span=900)
        glow(ctx, 540, 900, 560, hexc("#FFB04A") if gone < 0.5 else hexc("#8A9AD0"), 0.5)
        pc.torn_layer(ctx, 1180, mix(hexc("#6A2A24"), hexc("#12101C"), gone), seed=442, amp=12, jag=4)
        i = 0
        for row, (y, s, n) in enumerate(((1230, 0.42, 11), (1330, 0.52, 9), (1450, 0.64, 7))):
            for k in range(n):
                x = 540 + (k - (n - 1) / 2) * 1060 / (n - 0.4)
                a = 1 - clamp((gone * 30 - i) / 2.5)
                i += 1
                if a <= 0:
                    continue
                col = mix(hexc("#8A3A34"), hexc("#4A1420"), row / 2)
                ctx.save()
                ctx.translate(x, y - 40 * (1 - a))
                ctx.scale(s, s)
                form(ctx, [(-60, -700), (60, -700), (120, -640), (110, -420), (96, 20), (-96, 20), (-110, -420), (-120, -640)], (*col, a), (*mix(col, (0, 0, 0), 0.45), a),
                     (0, -700), (0, 0), k=0.08, w=0)
                circle(ctx, 0, -770, 58, col, a)
                form(ctx, [(-50, -800), (-46, -870), (-22, -840), (0, -900), (22, -840), (46, -870), (50, -800)], (*GOLD_L[:3], a), (*GOLD_D[:3], a), (0, -900), (0, -800),
                     k=0.02, w=0)
                ctx.restore()
        pc.torn_layer(ctx, 1520, mix(hexc("#4A1A1E"), hexc("#0C0A14"), gone), seed=443, amp=8, jag=4, shadow=0.4)
        piece(ctx, lambda: duryodhan(ctx, 540, 1.12, tq, mood="firm" if tq < b["a"] + 0.5 else "sad", joints=HIPS if tq < b["a"] + 0.5 else LIMP, feet=1720), 540, tq, s=1.12,
              feet=1720, seed=6)
        ctx.restore()
        if tq < b["a"]:
            pc.label(ctx, 540, 320, ["SAU", "BHAI"], t - 0.02, red=("SAU",), size=150, seed=47)
        else:
            pc.label(ctx, 540, 320, ["AKELA"], tq - b["a"] - 0.3, red=("AKELA",), size=160, bg="#FFF2D0", seed=48)
        pc.tear_in(ctx, t, col="#260608")
        pc.grain(ctx)


class Paase(Cued):
    """Two dice fall out of a hand; AUR POORA: the pillars of the house crack and come down."""

    def beats(self, d):
        return {"k": self.cue("POORA", d * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.62, "thud"), (0.78, "thud"), (b["k"], "boom"), (b["k"] + 0.35, "thud"), (b["k"] + 0.7, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fall = clamp((tq - b["k"]) / 1.5)
        ctx.save()
        ctx.translate(*pc.shake(tq, 0.62, amp=14))
        ctx.translate(*pc.shake(tq, b["k"], amp=26, decay=2.2))
        pc.cam(ctx, 540, 1160, lerp(1.0, 1.08, clamp(tq / d)), k=0.1)
        mahal_stambh(ctx, tq, fall)
        f = clamp(tq / 0.62)
        for k, (x, y, an) in enumerate(((370, 1600, -0.28), (720, 1680, 0.34))):
            yy = lerp(500, y, f * f)
            pc.cutout(ctx, lambda x=x, yy=yy, an=an, k=k: paasa(ctx, x, yy, 2.7, an + 7 * (1 - f), face=3 if k else 1), edge=6)
        ctx.restore()
        if tq < b["k"]:
            pc.label(ctx, 540, 320, ["BAS", "PAASE"], t - 0.02, red=("PAASE",), size=150, seed=49)
        else:
            pc.label(ctx, 540, 320, ["POORA", "KUL", "KHATAM"], tq - b["k"], red=("KHATAM",), size=108, seed=50)
        pc.tear_in(ctx, t, col="#12101C")
        pc.grain(ctx)


def trio(ctx, tq, s, feet, step_=0.0, mood="firm"):
    """Ravan stands behind, taller; the other two in front of him, below his row of heads."""
    for x, sc, dy, fn, sd, wide in ((540, 1.24, -190, lambda c, xx, ss, f: ravan(c, xx, ss, tq, mood=mood, joints=PROUD, feet=f), 2, 1.5),
                                    (262, 0.90, 0, lambda c, xx, ss, f: duryodhan(c, xx, ss, tq, mood=mood, joints=WALK, feet=f), 6, 1.0),
                                    (800, 0.92, 0, lambda c, xx, ss, f: shakuni(c, xx, ss, tq, mood="smirk", feet=f), 1, 1.1)):
        ss = sc * s
        xx = 540 + (x - 540) * s
        f = feet + dy * s - 16 * s * abs(math.sin(step_ + sd))
        piece(ctx, lambda fn=fn, xx=xx, ss=ss, f=f: fn(ctx, xx, ss, f), xx, tq, s=ss, wide=wide, feet=f, seed=sd)


class Maafi(Cued):
    """The three walk at us, footfall by footfall; HUM WO: they are close."""

    def beats(self, d):
        return {"w": self.cue("KEHNE", d * 0.45)}

    def events(self, d):
        return [(0.02 + 0.5 * k, "thud") for k in range(int(d / 0.5))]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = clamp(tq / d)
        s = lerp(0.70, 1.0, u)
        ctx.save()
        ctx.translate(0, 5 * math.sin(tq * math.tau / 0.5))
        andhera(ctx, tq, red=0.55)
        pc.rays(ctx, 540, 900, 20, 1500, "#8A1A14", "#3A0A0C", rot=tq * 0.08, a=0.4)
        glow(ctx, 540, 900, 700, hexc("#FF6A2A"), 0.5)
        trio(ctx, tq, s, lerp(1580, 1860, u), tq * math.pi / 0.5)
        ctx.restore()
        pc.bits(ctx, tq, n=30, seed=41, cols=("#FF8A2A", "#FFD24A", "#C81E1E"), fall=-160, drift=30, size=(4, 10))
        if tq < b["w"]:
            pc.label(ctx, 540, 320, ["MAAFI", "NAHI"], t - 0.02, red=("NAHI",), size=150, seed=51)
        else:
            pc.label(ctx, 540, 320, ["JO", "KABHI", "KAHA", "NAHI"], tq - b["w"], red=("KABHI",), size=108, bg="#FFF2D0", seed=52)
        pc.tear_in(ctx, t, col="#3A1420")
        pc.grain(ctx)


class Himmat(Cued):
    """The light goes; three pairs of eyes stay on us."""

    def beats(self, d):
        return {}

    def events(self, d):
        return [(0.0, "boom"), (0.55, "soft_thud"), (1.0, "soft_thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        z = lerp(1.0, 1.12, clamp(tq / d))
        ctx.save()
        pc.cam(ctx, 540, 980, z, k=0.0)
        andhera(ctx, tq)
        for x, y, s, a in ((540, 860, 3.3, 0.0), (270, 1180, 2.5, 0.25), (810, 1300, 2.5, 0.45)):
            eyes(ctx, x, y, s, clamp((tq - a) / 0.15), tq)
        ctx.restore()
        pc.label(ctx, 540, 320, ["HIMMAT", "HAI?"], t + 0.05, red=("HIMMAT",), size=160, seed=53)
        pc.grain(ctx)


class Naam(Cued):
    """Dice spin in the lamp's edge and stop; SHAKUNI: his face, and the series name."""

    def beats(self, d):
        return {"s": self.cue("SHAKUNI", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "tick"), (0.3, "tick"), (0.6, "tick"), (b["s"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        on = tq >= b["s"]
        ctx.save()
        if not on:
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.1, clamp(tq / b["s"])), k=0.0)
            andhera(ctx, tq)
            glow(ctx, 540, 1080, 460, hexc("#FF9A3A"), 0.6)
            q = _ease(tq / max(0.4, b["s"] - 0.15))
            for k, (x, y, an) in enumerate(((400, 1030, -0.3), (690, 1150, 0.3))):
                pc.cutout(ctx, lambda x=x, y=y, an=an, k=k: paasa(ctx, x, y, 2.9, an + 9 * (1 - q), face=3 if k else 0), edge=6)
        else:
            u = tq - b["s"]
            pc.cam(ctx, 540, head_y(s) + 80, lerp(2.4, 2.6, clamp(u / 1.5)), k=1.0, ay=1090)
            kaksh(ctx, tq)
            glow(ctx, 540, head_y(s), 300, hexc("#FFB04A"), 0.4)
            piece(ctx, lambda: shakuni(ctx, 540, s, tq, joints=DICE), 540, tq, s=s, seed=1)
        ctx.restore()
        if not on:
            pc.label(ctx, 540, 320, ["PEHLA", "NAAM"], t + 0.05, red=("PEHLA",), size=140, seed=54)
        else:
            pc.label(ctx, 540, 320, ["SHAKUNI"], tq - b["s"] + 0.05, red=("SHAKUNI",), size=170, seed=55)
            pc.label(ctx, 540, 1430, ["VILLAIN", "KI", "SIDE"], tq - b["s"] - 0.35, red=("VILLAIN",), size=128, bg="#FFF2D0", seed=56)
        pc.grain(ctx)


SCENES = [Jeet, Haar, Ravan, Dury, Paase, Maafi, Himmat, Naam]
SCENE_CLASSES = {"jeet": Jeet, "haar": Haar, "ravan": Ravan, "dury": Dury, "paase": Paase, "maafi": Maafi, "himmat": Himmat, "naam": Naam}

UPLOAD = {
    "titles": [
        "Ab Haarne Wale Bolenge: Ravan, Duryodhan, Shakuni #shorts",
        "Ravan Aur Duryodhan Ki Side Kisi Ne Suni? Nayi Series #shorts",
        "Villain Ki Side: Ravan, Duryodhan, Shakuni Khud Bolenge #shorts",
    ],
    "thumb_text": "HIMMAT HAI?",
    "queries": ["ravan duryodhan shakuni", "mahabharat ke villain", "ravan ki kahani"],
    "description": (
        "Ravan, Duryodhan, Shakuni: Ramayan aur Mahabharat ke villain ab apni kahani khud sunayenge.\n"
        "Nayi series Villain Ki Side: Ravan ki kahani, Duryodhan ki zidd, Shakuni ke paase.\n\n"
        "Aaj tak humne sirf jeetne walon ki kahani suni. Is series mein haarne wale bolenge: unki wajah bhi, aur unki galti bhi. "
        "Faisla aapka hoga. Pehla naam: Shakuni.\n\n"
        "Srot: Valmiki Ramayan (Yuddha Kand) aur Mahabharat. Kirdaaron ka khud bolna kalpanik andaaz hai.\n\n"
        "Aap sabse pehle kiski side sunna chahenge? Comment mein naam likhiye."
    ),
    "tags": ["villain ki side", "ravan", "duryodhan", "shakuni", "mahabharat ke villain", "ravan ki kahani", "ramayan mahabharat", "ravan duryodhan shakuni",
             "रावण", "दुर्योधन", "शकुनि", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahabharat", "#Ramayan"],
    "pinned_comment": "Aap sabse pehle kiski side sunna chahenge: Ravan, Duryodhan, Kansa ya Manthara? Naam likhiye 👇",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.0, k=0.0)
    andhera(ctx, tq, red=0.8)
    pc.rays(ctx, 540, 900, 20, 1500, "#A82A1A", "#3A0A0C", a=0.5)
    glow(ctx, 540, 900, 700, hexc("#FF6A2A"), 0.6)
    trio(ctx, tq, 0.94, 1880)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 620)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.88)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 620)
    ctx.fill()
    for txt, y, size, c, sw in (("HIMMAT", 210, 230, (1, 1, 1), 18), ("HAI?", 420, 230, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["VILLAIN", "KI", "SIDE"], 1.0, red=("VILLAIN",), size=100, seed=57)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
