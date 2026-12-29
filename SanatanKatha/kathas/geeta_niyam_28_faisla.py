"""28 Din, 28 Geeta Niyam - Day 28 (LAST): Faisla Tumhara (~30 s, 7 scenes). PAPER CUT-OUT, sigma story.

Slot: Tue 29 Dec 2026. Day 27 ended with "kal: aakhri niyam". Not a repeat of Day 24 (Arjun breaks and rises): this one is
about the freedom Krishna leaves him at the end, Geeta 18.63.  Length: ~30 s (user, 28 Dec 2026).

  1. hook   - Kurukshetra dawn: Krishna and Arjun face each other; HUKM: Krishna's calm face, the word struck out
  2. sena   - The Kaurava front, Arjun small before it; LADUN: his face, two torn labels pull both ways
  3. virat  - The cosmic form: Krishna with rings of arms and light; AADESH: a tiny Arjun bows before him
  4. shlok  - Gold: Krishna smiles, palm leaves with 18.63; PHIR: his open hand to Arjun
  5. raasta - A fork in the road: Krishna points the way; CHALNA: Arjun walks it alone, seen from behind
  6. diye   - River ghat at night: 28 lamps light one by one, the heroes of past niyams; AAKHRI: the last lamp
  7. sawaal - Krishna close with a lamp among the lights: which niyam will you keep in the new year?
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
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.engine import circle, line, rgba
from core.murti import GOLD_L, form, mix, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_23_akelapan import meera
from kathas.geeta_niyam_24_himmat import cosmos, cross, kaurava_line, kuru
from kathas.geeta_niyam_25_waqt import nal
from kathas.geeta_niyam_26_karm import varad
from kathas.geeta_niyam_27_man import NAMASTE, golden, shuk

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 28 AAKHRI NIYAM APNA FAISLA KHUD LO GEETA 18.63"
OUTPUTS = {"edge": "geeta_niyam_28_faisla_short.mp4", "files": "geeta_niyam_28_faisla_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 96
MUSIC_SEED = 2829
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
KIKI_TEMPO = {"narrator": 1.05}   # the 29 Dec recording runs 33 s
FULL_BLEED = True
LENGTH_TEST_SECONDS = 33      # ~30 s (user, 28 Dec 2026)
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 18.63: 'iti te jnanam akhyatam ... vimrishyaitad asheshena yathecchasi tatha kuru' - this knowledge has been "
    "told to you; reflect on it fully, then do as you wish (holy-bhagavad-gita.org and vedabase.io, checked 29 Dec 2026).",
    "Bhagavad Gita 11.7 and 11.13: Arjuna sees the whole universe in one place in Krishna's cosmic form.",
    "Bhagavad Gita 1.28-1.47 and 2.6-2.7: Arjuna's confusion over whether to fight. Note: 18.64-18.66 follow with Krishna's "
    "loving advice to take refuge in Him; 18.63 leaves the decision to Arjuna.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Krishna and Arjun face each other at dawn; Krishna's calm face, HUKM struck out",
     "vo": [("build", [("पूरी गीता सुनाने के बाद,", "POORI GEETA SUNAANE KE BAAD,"),
                       ("श्री कृष्ण ने अर्जुन को,", "SHRI KRISHNA NE ARJUN KO,")], 0.06),
            ("punch", [("कोई हुक्म नहीं दिया!", "KOI HUKM NAHI DIYA!")], 0.10)]},
    {"key": "sena", "text": "", "visual": "Arjun before the Kaurava front; his torn face between two choices",
     "vo": [("tell", [("सामने विशाल सेना थी।", "SAAMNE VISHAAL SENA THI.")], 0.08),
            ("low", [("अर्जुन उलझन में था— लड़ूं, या लौट जाऊं?", "ARJUN ULJHAN MEIN THA— LADUN, YA LAUT JAAUN?")], 0.10)]},
    {"key": "virat", "text": "", "visual": "Krishna's cosmic form with rings of arms; a tiny Arjun bows",
     "vo": [("awe", [("जिनके विराट रूप में, पूरा ब्रह्मांड समाया था,", "JINKE VIRAAT ROOP MEIN, POORA BRAHMAAND SAMAAYA THA,")], 0.06),
            ("build", [("वो चाहते, तो बस आदेश दे देते।", "WO CHAAHTE, TO BAS AADESH DE DETE.")], 0.10)]},
    {"key": "shlok", "text": "", "visual": "Gold: Krishna smiles over palm leaves with 18.63; his open hand to Arjun",
     "vo": [("low", [("पर वो मुस्कुराकर बोले—", "PAR WO MUSKURAAKAR BOLE—"),
                     ("ज्ञान मैंने दे दिया। अब पूरा सोचो,", "GYAAN MAINE DE DIYA. AB POORA SOCHO,")], 0.06),
            ("awe", [("फिर जैसा चाहो, वैसा करो।", "PHIR JAISA CHAAHO, WAISA KARO.")], 0.12)]},
    {"key": "raasta", "text": "", "visual": "A fork in the road: Krishna points; Arjun walks on alone",
     "vo": [("tell", [("यानी भगवान रास्ता दिखाते हैं।", "YAANI BHAGWAN RAASTA DIKHAATE HAIN.")], 0.08),
            ("punch", [("चलना, हमें खुद पड़ता है।", "CHALNA, HAMEN KHUD PADTA HAI.")], 0.10)]},
    {"key": "diye", "text": "", "visual": "Night ghat: 28 lamps light one by one beside the heroes of past niyams",
     "vo": [("warm", [("अट्ठाईस दिन, अट्ठाईस नियम, पूरे हुए।", "ATTHAAIS DIN, ATTHAAIS NIYAM, POORE HUE.")], 0.08),
            ("punch", [("आखिरी नियम— अपना फैसला, सोचकर खुद लो।", "AAKHRI NIYAM— APNA FAISLA, SOCHKAR KHUD LO.")], 0.10)]},
    {"key": "sawaal", "text": "", "visual": "Krishna close among the lamps: which niyam will you keep in the new year",
     "vo": [("ask", [("नए साल में,", "NAYE SAAL MEIN,"),
                     ("आप कौन सा नियम निभाएंगे?", "AAP KAUN SA NIYAM NIBHAAENGE?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"KRISHNA": hexc("#82C4FF"), "ARJUN": hexc("#82C4FF"), "HUKM": hexc("#FF8A80"), "FAISLA": GOLD_A, "NIYAM": GOLD_A})

# ============================================================ framing + cast
FG = 1660
BLESS = ((-126, -570), (-110, -464), (136, -610), (150, -748))
OFFER = ((-126, -570), (-110, -464), (170, -600), (262, -590))      # open hand held out: "it is yours to decide"
POINT = ((-126, -570), (-110, -464), (170, -680), (270, -770))
LAMP = ((-122, -566), (-44, -560), (122, -566), (44, -560))


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


def krishna(ctx, x, s, t, joints=BLESS, kinds=("relaxed", "open"), flip=False, front=None, look=0.0, halo=0.6, feet=FG):
    m.krishna(ctx, x, feet, s, t, joints=joints, kinds=kinds, flip=flip, front=front, look=look, halo=halo)


def arjun(ctx, x, s, t, mood="calm", pose="stand", feet=FG, **kw):
    m.arjun(ctx, x, feet, s, t, pose=pose, mood=mood, **kw)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 330 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 60))


# ============================================================ props and worlds
def leaves(ctx, x, y, s, g):
    """Two palm-leaf strips on red threads with the verse of Gita 18.63."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k, txt in enumerate(("VIMRISHYAITAD ASHESHENA", "YATHECCHASI TATHA KURU")):
        yy = 124 * k
        form(ctx, [(-440, yy - 50), (440, yy - 54), (452, yy + 48), (-448, yy + 52)], mix(hexc("#F0D8A0"), hexc("#FFF2C0"), g), hexc("#C89A54"),
             (0, yy - 50), (0, yy + 50), k=0.03, w=2)
        text(ctx, txt, 0, yy, 62, hexc("#5A1E0A"), font=CAPTION_FONT, bold=False)
    for d in (-1, 1):
        line(ctx, [(d * 414, -90), (d * 414, 214)], hexc("#C81E24"), 6)
    ctx.restore()


def virat_arms(ctx, x, y, s, tq, u):
    """Rings of blessing arms and light behind Krishna; the ring opens like a fan with u."""
    for ring, (n, R) in enumerate(((10, 300), (14, 410))):
        for k in range(n):
            an = lerp(-math.pi / 2, -math.pi * 1.12 + math.pi * 1.24 * k / (n - 1), u) + 0.02 * math.sin(tq * 2 + k)
            c, si = math.cos(an), math.sin(an)
            q = s * (0.35 + 0.65 * u)
            m.arm(ctx, (x + 60 * s * c, y + 60 * s * si), (x + R * 0.6 * q * c - 20 * s * si, y + R * 0.6 * q * si + 20 * s * c),
                  (x + R * q * c, y + R * q * si), m.BLUE, r=(20 * s, 16 * s, 10 * s), kind="open", side=1 if c > 0 else -1, hs=0.95 * s)


def do_raaste(ctx, tq):
    """A fork in the road: a stormy, thorny left, a sunrise on the right, a wooden sign post at the split."""
    pc.paper_sky(ctx, (hexc("#3A3A72"), hexc("#8A5A8A"), hexc("#F0946A"), hexc("#FFD88A")), seed=281, top=110, span=960)
    glow(ctx, 850, 880, 360, hexc("#FFE08A"), 0.7)
    pc.disc(ctx, 850, 880, 92, "#FFE7A0")
    for k in range(3):
        cx, cy = 60 + 150 * k, 560 + 50 * (k % 2) + 6 * math.sin(tq + k)
        for dx, r in ((-60, 46), (0, 66), (62, 44)):
            pc.disc(ctx, cx + dx, cy, r, "#4A4668")
    pc.torn_layer(ctx, 1010, "#5A5A8A", seed=282, amp=40, jag=4)
    pc.torn_layer(ctx, 1110, "#4E7A56", seed=283, amp=18, jag=4)
    pc.torn_layer(ctx, 1250, "#3E6A44", seed=284, amp=12, jag=4)
    for far, col in ((((60, 1130), (110, 1130)), "#8A7668"), (((850, 1130), (900, 1130)), "#F6DCA0")):
        (ax, ay), (bx, by) = far

        def road(sh, ax=ax, ay=ay, bx=bx, by=by, col=col):
            ctx.save()
            if sh:
                ctx.translate(6, 8)
            ctx.move_to(ax, ay)
            ctx.curve_to(ax + 40, 1290, 400, 1350, 330, 1960)
            ctx.line_to(750, 1960)
            ctx.curve_to(680, 1350, bx + 20, 1290, bx, by)
            ctx.close_path()
            rgba(ctx, (0.05, 0.05, 0.05), 0.35) if sh else rgba(ctx, hexc(col))
            ctx.fill()
            ctx.restore()
        road(True)
        road(False)
    form(ctx, [(330, 1960), (380, 1580), (540, 1440), (700, 1580), (750, 1960)], hexc("#E8C894"), hexc("#C09A68"), (540, 1440), (540, 1960), k=0.1, w=0)
    for k in range(7):                                         # thorns on the dark side
        x = 30 + 62 * k
        for d in (-1, 1):
            line(ctx, [(x, 1330 + 24 * (k % 3)), (x + d * 26, 1250 + 20 * (k % 2))], hexc("#2A2430"), 7)

    def post():
        line(ctx, [(540, 1440), (540, 1080)], hexc("#7A4A22"), 24)
        for y, d in ((1110, -1), (1190, 1)):
            form(ctx, [(540 - d * 40, y - 34), (540 + d * 150, y - 34), (540 + d * 190, y), (540 + d * 150, y + 34), (540 - d * 40, y + 34)],
                 hexc("#D8A05A"), hexc("#A86A30"), (540, y - 34), (540, y + 34), k=0.02, w=2)
    pc.cutout(ctx, post, edge=5)


def lamp(ctx, x, y, s, tq, lit, seed=0):
    if lit > 0:
        glow(ctx, x, y - 20 * s, 95 * s, hexc("#FFB84A"), 0.6 * lit)
    p.diya(ctx, x, y, s, tq, lit=lit, halo=0.0, seed=seed)


def spots():
    """Places of the 28 lamps on the ghat steps: four rows of seven, nearest row last."""
    return [(90 + 150 * c + (26 if r % 2 else 0) * (1 if c < 6 else 0), 1500 + 104 * r, 0.44 + 0.07 * r) for r in range(4) for c in range(7)]


def ghat(ctx, tq, lit=28.0):
    """River ghat at night: temple spires over the water, stone steps, 28 lamps (lit = how many burn)."""
    pc.paper_sky(ctx, (hexc("#070B22"), hexc("#141C4A"), hexc("#2C3474"), hexc("#5A4A8A")), seed=285, top=120, span=900)
    r = random.Random(28)
    for k in range(50):
        circle(ctx, r.uniform(0, W), r.uniform(40, 820), r.uniform(1.5, 4), (1, 0.97, 0.86), 0.45 + 0.4 * math.sin(tq * 2.4 + k))
    glow(ctx, 850, 560, 260, hexc("#DCE4FF"), 0.5)
    pc.disc(ctx, 850, 560, 74, "#F4F2E6")
    for x, h, w in ((110, 420, 120), (270, 560, 150), (450, 380, 110), (700, 470, 130), (960, 520, 150)):
        def spire(x=x, h=h, w=w):
            form(ctx, [(x - w / 2, 1130), (x - w / 2, 1130 - h * 0.4), (x - w * 0.34, 1130 - h * 0.75), (x, 1130 - h), (x + w * 0.34, 1130 - h * 0.75),
                       (x + w / 2, 1130 - h * 0.4), (x + w / 2, 1130)], hexc("#4A3A78"), hexc("#1E1A48"), (x, 1130 - h), (x, 1130), k=0.08, w=1)
            line(ctx, [(x, 1130 - h), (x, 1085 - h)], hexc("#E8B84A"), 6)
            for j in range(2):
                circle(ctx, x, 1010 - 90 * j, 11, hexc("#FFCF6A"))
        pc.cutout(ctx, spire, edge=4)
    pc.torn_layer(ctx, 1120, "#23307A", seed=286, amp=6, jag=3)
    for k in range(26):                                        # lamp light on the river
        x, y = r.uniform(0, W), r.uniform(1150, 1370)
        w = 20 + 26 * (0.5 + 0.5 * math.sin(tq * 3 + k))
        line(ctx, [(x - w, y), (x + w, y)], hexc("#FFC86A"), 4, 0.15 + 0.45 * lit / 28)
    for k in range(5):
        pc.torn_layer(ctx, 1390 + 104 * k, mix(hexc("#8A7090"), hexc("#3A2C4C"), k / 5), seed=287 + k, amp=3, jag=2, shadow=0.4)


def lamps(ctx, tq, lit, skip=()):
    for i, (x, y, s) in enumerate(spots()):
        if i not in skip:
            lamp(ctx, x, y, s, tq, clamp(lit - i), seed=i)


def dim(ctx, a, col=(0.03, 0.03, 0.10)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: Krishna and Arjun face each other between the armies; HUKM: Krishna's calm face, the word struck out."""

    def beats(self, d):
        return {"h": self.cue("HUKM", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "shankh"), (b["h"], "boom"), (b["h"] + 0.45, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["h"]:
            pc.cam(ctx, 540, 1060, lerp(1.0, 1.12, clamp(tq / b["h"])), k=0.2)
            kuru(ctx, tq, warm=0.8)
            pc.rays(ctx, 330, 860, 20, 1200, "#FFE08A", "#FFF4D0", rot=tq * 0.15, a=0.25)
            piece(ctx, lambda: krishna(ctx, 310, 1.04, tq, look=0.5, halo=0.9, feet=FG + 60), 310, tq, s=1.04, wide=1.2, feet=FG + 60, seed=3)
            piece(ctx, lambda: arjun(ctx, 790, 1.0, tq, pose="namaste", feet=FG + 60, look=(-0.8, 0)), 790, tq, s=1.0, feet=FG + 60, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["POORI", "GEETA", "KE", "BAAD"], t + 0.3, red=("GEETA",), size=92, seed=1)
        else:
            u = tq - b["h"]
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 90, lerp(1.7, 2.0, clamp(u / 1.8)), k=1.0, ay=1130)
            kuru(ctx, tq, warm=1.0)
            pc.rays(ctx, 540, 860, 22, 900, "#FFE08A", "#FFF4D0", rot=tq * 0.2, a=0.4)
            piece(ctx, lambda: krishna(ctx, 540, s, tq, halo=1.0), 540, tq, s=s, wide=1.2, seed=3)
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
            pc.label(ctx, 540, 330, ["HUKM"], u + 0.2, size=170, seed=2)
            cross(ctx, 540, 330, 120, clamp((u - 0.35) / 0.4))
            pc.label(ctx, 540, 520, ["NAHI", "DIYA!"], u - 0.6, red=("NAHI",), size=100, bg="#FFF2D0", seed=3)
        pc.grain(ctx)


class Sena(Cued):
    """Arjun seen from behind before the Kaurava front; ARJUN: his worried face, two labels pull both ways."""

    def beats(self, d):
        return {"a": self.cue("ARJUN", d * 0.4), "l": self.cue("ARJUN", d * 0.4) + 1.1}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["a"], "whoosh"), (b["l"], "thud"), (b["l"] + 0.6, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["a"]:
            pc.cam(ctx, 540, 1060, lerp(1.0, 1.1, clamp(tq / b["a"])), k=0.2)
            kaurava_line(ctx, tq)
            piece(ctx, lambda: arjun(ctx, 540, 0.86, tq, back=True, feet=FG + 40), 540, tq, s=0.86, feet=FG + 40, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["VISHAAL", "SENA"], t - 0.05, red=("VISHAAL",), size=112, seed=4)
        else:
            u = tq - b["a"]
            s = 1.0
            side = math.sin((tq - b["l"]) * 4) if tq > b["l"] else 0
            pc.cam(ctx, 540, head_y(s) + 190, lerp(1.25, 1.4, clamp(u / 2.4)), k=1.0, ay=1130)
            kaurava_line(ctx, tq)
            dim(ctx, 0.45, (0.05, 0.02, 0.06))
            glow(ctx, 540, head_y(s) + 60, 420, hexc("#FFB46A"), 0.45)
            piece(ctx, lambda: arjun(ctx, 540, s, tq, mood="fear", shiver=0.2, look=(side, 0)), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["ARJUN", "ULJHAN", "MEIN"], u, red=("ULJHAN",), size=96, seed=5)
            v = t - b["l"]
            pc.label(ctx, 250, 1380, ["LADUN?"], v, red=("LADUN?",), size=108, seed=6)
            pc.label(ctx, 755, 1520, ["LAUT", "JAAUN?"], v - 0.6, size=88, bg="#FFF2D0", seed=7)
            pc.tear_in(ctx, u, col="#4A1020")
        pc.tear_in(ctx, t, col="#A2463E")
        pc.grain(ctx)


class Virat(Cued):
    """The cosmic form opens its ring of arms; AADESH: a tiny kneeling Arjun before it."""

    def beats(self, d):
        return {"w": self.cue("CHAAHTE", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (0.4, "boom"), (b["w"], "thud"), (b["w"] + 0.5, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        op = _ease((tq - 0.15) / 1.0)
        far = _ease((tq - b["w"]) / 0.8)
        ctx.save()
        pc.cam(ctx, 540, lerp(960, 1080, far), lerp(1.16, 0.96, far), k=0.0)
        cosmos(ctx, tq)
        s = 1.18
        glow(ctx, 540, 900, 620, GOLD_A, 0.55 * op)
        pc.cutout(ctx, lambda: virat_arms(ctx, 540, FG - 40 - 690 * s, s, tq, op), edge=5)
        piece(ctx, lambda: krishna(ctx, 540, s, tq, halo=1.0, feet=FG - 40), 540, tq, s=s, wide=1.2, feet=FG - 40, seed=3)
        if far > 0:
            piece(ctx, lambda: arjun(ctx, 850, 0.44, tq, mood="awe", down=1.0, pose="namaste", feet=1790), 850, tq, s=0.44, wide=1.2, feet=1790,
                  enter=b["w"], side=1, seed=1)
        ctx.restore()
        pc.bits(ctx, tq, n=24, seed=20, cols=("#FFD86A", "#FFF2D0", "#8AB4FF"), fall=-70, drift=40, size=(4, 10))
        if tq < b["w"]:
            pc.label(ctx, 540, 330, ["VIRAAT", "ROOP"], t - 0.1, red=("VIRAAT",), size=120, seed=8)
        else:
            pc.label(ctx, 540, 330, ["AADESH", "DE", "SAKTE", "THE"], t - b["w"], red=("AADESH",), size=88, seed=9)
        pc.tear_in(ctx, t, col="#1A0A14")
        pc.grain(ctx)


class Shlok(Cued):
    """Krishna in gold, the palm leaves rise; PHIR: he holds his open hand out to Arjun."""

    def beats(self, d):
        return {"g": self.cue("GYAAN", d * 0.25), "p": self.cue("PHIR", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["g"], "ghanti"), (b["p"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["p"]:
            up = _ease((tq - b["g"] + 0.2) / 0.6)
            pc.cam(ctx, 540, 960, lerp(1.0, 1.08, clamp(tq / b["p"])), k=0.0)
            golden(ctx, tq)
            glow(ctx, 540, 900, 460, GOLD_A, 0.5)
            piece(ctx, lambda: krishna(ctx, 540, 1.1, tq, halo=1.0, feet=FG + 60), 540, tq, s=1.1, wide=1.2, feet=FG + 60, seed=3)
            pc.cutout(ctx, lambda: leaves(ctx, 540, lerp(2060, 1480, up), 1.0, up), edge=6)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GEETA", "18.63"], t - 0.1, red=("18.63",), size=116, seed=10)
            pc.label(ctx, 540, 480, ["POORA", "SOCHO"], t - b["g"] - 0.9, red=("SOCHO",), size=84, bg="#FFF2D0", seed=11)
        else:
            u = tq - b["p"]
            q = _ease(u / 0.6)
            J = tuple((lerp(a[0], c[0], q), lerp(a[1], c[1], q)) for a, c in zip(BLESS, OFFER))
            pc.cam(ctx, 540, 1040, lerp(1.1, 1.24, clamp(u / 2.0)), k=0.2)
            golden(ctx, tq)
            piece(ctx, lambda: krishna(ctx, 300, 1.02, tq, joints=J, look=0.5, halo=1.0), 300, tq, s=1.02, wide=1.25, seed=3)
            piece(ctx, lambda: arjun(ctx, 800, 0.98, tq, mood="awe", pose="namaste", look=(-0.8, 0), shine=0.4 * q), 800, tq, s=0.98, seed=1)
            glow(ctx, 300 + 262 * 1.02, FG - 640, 130, GOLD_A, 0.8 * q)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JAISA", "CHAAHO"], u, red=("CHAAHO",), size=116, seed=12)
            pc.label(ctx, 540, 480, ["WAISA", "KARO"], u - 0.6, red=("KARO",), size=96, bg="#FFF2D0", seed=13)
            pc.tear_in(ctx, u, col="#8A4A14")
        pc.tear_in(ctx, t, col="#0A0A24")
        pc.grain(ctx)


class Raasta(Cued):
    """At the fork Krishna points to the bright road; CHALNA: Arjun walks up it, smaller with every step."""

    def beats(self, d):
        return {"c": self.cue("CHALNA", d * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh")] + [(b["c"] + 0.33 * k, "thud") for k in range(5)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["c"]:
            q = _ease(tq / 0.6)
            J = tuple((lerp(a[0], c[0], q), lerp(a[1], c[1], q)) for a, c in zip(BLESS, POINT))
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.08, clamp(tq / b["c"])), k=0.2)
            do_raaste(ctx, tq)
            piece(ctx, lambda: krishna(ctx, 270, 0.94, tq, joints=J, look=0.5, halo=0.9, feet=FG + 80), 270, tq, s=0.94, wide=1.25, feet=FG + 80, seed=3)
            piece(ctx, lambda: arjun(ctx, 760, 0.90, tq, look=(0.6, -0.4), feet=FG + 100), 760, tq, s=0.90, feet=FG + 100, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["RAASTA", "BHAGWAN", "KA"], t - 0.05, red=("RAASTA",), size=92, seed=14)
        else:
            u = clamp((tq - b["c"]) / max(1.0, d - b["c"]))
            s = lerp(0.92, 0.44, u)
            x, y = lerp(560, 800, u * u), lerp(FG + 120, 1330, u)
            pc.cam(ctx, lerp(540, 700, u), lerp(1080, 1040, u), lerp(1.0, 1.25, u), k=0.4)
            do_raaste(ctx, tq)
            hop = 12 * s * abs(math.sin((tq - b["c"]) * math.pi / 0.33))
            piece(ctx, lambda: arjun(ctx, x, s, tq, back=True, feet=y - hop), x, tq, s=s, feet=y, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["CHALNA", "KHUD", "HAI"], t - b["c"], red=("KHUD",), size=108, seed=15)
        pc.tear_in(ctx, t, col="#E09A3A")
        pc.grain(ctx)


class Diye(Cued):
    """The ghat: 28 lamps catch one after another by the heroes of past niyams; AAKHRI: the 28th, in close-up."""

    def beats(self, d):
        return {"a": self.cue("AAKHRI", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.3, "shimmer"), (b["a"], "ghanti"), (b["a"] + 0.5, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["a"]:
            lit = 27 * clamp(tq / max(0.8, b["a"] - 0.4))
            pc.cam(ctx, 540, 1140, lerp(1.0, 1.07, clamp(tq / b["a"])), k=0.1)
            ghat(ctx, tq, lit)
            for x, fn, sd in ((130, lambda c, x: shuk(c, x, 0.70, tq, joints=NAMASTE, kinds=(None, None), bowl=False, feet=1470, look=(0, 0)), 1),
                              (400, lambda c, x: meera(c, x, 0.68, tq, mood="smile", feet=1470), 2),
                              (680, lambda c, x: nal(c, x, 0.70, tq, mood="smile", feet=1470), 4),
                              (950, lambda c, x: varad(c, x, 0.70, tq, mood="smile", feet=1470), 5)):
                piece(ctx, lambda x=x, fn=fn: fn(ctx, x), x, tq, s=0.70, feet=1470, seed=sd)
            lamps(ctx, tq, lit)
            ctx.restore()
            pc.label(ctx, 540, 330, [str(max(1, round(lit))), "NIYAM"], t + 0.1, red=(str(max(1, round(lit))),), size=130, seed=16)
        else:
            u = tq - b["a"]
            on = _ease((u - 0.45) / 0.5)
            pc.cam(ctx, 540, 1140, lerp(1.0, 1.08, clamp(u / 2.6)), k=0.0)
            ghat(ctx, tq, 28)
            glow(ctx, 540, 1180, 560, hexc("#FFB84A"), 0.55 * on)
            piece(ctx, lambda: arjun(ctx, 540, 1.0, tq, mood="calm", shine=0.7 * on, look=(0, 0.8 * (1 - on)), feet=FG), 540, tq, s=1.0, seed=1)
            lamps(ctx, tq, 27, skip=(27,))
            pc.cutout(ctx, lambda: p.diya(ctx, 540, 1690, 1.9, tq, lit=on, halo=0.0), edge=6)
            glow(ctx, 540, 1620, 230, hexc("#FFD27A"), 0.75 * on)
            ctx.restore()
            pc.label(ctx, 540, 330, ["NIYAM", "28"], u, red=("28",), size=130, seed=17)
            pc.label(ctx, 540, 485, ["APNA", "FAISLA", "KHUD", "LO"], u - 0.7, red=("FAISLA",), size=84, bg="#FFF2D0", seed=18)
            pc.tear_in(ctx, u, col="#141C4A")
        pc.tear_in(ctx, t, col="#3E6A44")
        pc.grain(ctx)


class Sawaal(Cued):
    """Krishna close, a lamp in his hands, all 28 burning behind him: the question for the new year."""

    def beats(self, d):
        return {"k": self.cue("AAP", d * 0.35)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 130, lerp(1.4, 1.55, clamp(tq / d)), k=1.0, ay=1130)
        ghat(ctx, tq, 28)
        glow(ctx, 540, head_y(s) + 80, 420, GOLD_A, 0.5)
        piece(ctx, lambda: krishna(ctx, 540, s, tq, joints=LAMP, kinds=("relaxed", "relaxed"), halo=1.0,
                                   front=lambda c: p.diya(c, 0, -578, 0.7, tq, halo=0.4)), 540, tq, s=s, wide=1.2, seed=3)
        ctx.restore()
        pc.bits(ctx, tq, n=26, seed=22, cols=("#FFD86A", "#FFF2D0", "#FF9A2A"), fall=-90, drift=40, size=(4, 10), a=0.9)
        pc.label(ctx, 540, 330, ["NAYA", "SAAL"], t - 0.05, red=("NAYA",), size=124, seed=19)
        pc.label(ctx, 540, 480, ["AAPKA", "NIYAM", "KAUN", "SA?"], t - b["k"], red=("AAPKA",), size=84, bg="#FFF2D0", seed=20)
        pc.tear_in(ctx, t, col="#2C3474")
        pc.grain(ctx)


SCENES = [Hook, Sena, Virat, Shlok, Raasta, Diye, Sawaal]
SCENE_CLASSES = {"hook": Hook, "sena": Sena, "virat": Virat, "shlok": Shlok, "raasta": Raasta, "diye": Diye, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Geeta Ka Aakhri Niyam: Krishna Ne Hukm Kyun Nahi Diya? #shorts",
        "Krishna Ne Arjun Se Aakhir Mein Kya Kaha? Geeta 18.63 #shorts",
        "Apna Faisla Khud Lo | Geeta Niyam 28 #shorts",
    ],
    "thumb_text": "HUKM NAHI DIYA",
    "queries": ["geeta ka aakhri niyam", "krishna ne arjun se kya kaha", "geeta 18.63"],
    "description": (
        "Geeta ka aakhri niyam: poori Geeta sunaane ke baad Krishna ne Arjun ko hukm nahi diya, faisla us par chhoda. Geeta 18.63.\n"
        "Geeta Niyam 28 (28 Din, 28 Geeta Niyam ka aakhri din).\n\n"
        "Kurukshetra mein Arjun uljhan mein tha: ladun, ya laut jaaun? Krishna ne gyaan diya, viraat roop dikhaya, aur phir kaha: "
        "is par poora vichaar karo, phir jaisa chaaho waisa karo. Bhagwan raasta dikhaate hain, chalna hamen khud padta hai.\n\n"
        "Srot: Shrimad Bhagavad Gita 18.63; Arjun ki uljhan 1.28-1.47 aur 2.6-2.7; viraat roop 11.7 aur 11.13. Iske baad 18.64-18.66 "
        "mein Krishna prem se apni sharan mein aane ki salaah bhi dete hain.\n\n"
        "Naye saal mein aap kaun sa niyam nibhaaenge? Comment mein likhiye."
    ),
    "tags": ["geeta niyam 28", "geeta ka aakhri niyam", "bhagavad gita 18.63", "krishna arjun samvad", "krishna ne arjun se kya kaha", "geeta updesh",
             "28 din 28 geeta niyam", "गीता का आखिरी नियम", "कृष्ण अर्जुन संवाद", "गीता उपदेश", "divya rahasya", "naya saal sankalp"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#BhagavadGita"],
    "pinned_comment": "28 din, 28 niyam poore hue. 🪔 Naye saal mein aap kaun sa ek niyam nibhaaenge? Number likhiye 🙏",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 100, 2.1, k=1.0, ay=1190)
    kuru(ctx, tq, warm=0.6)
    pc.rays(ctx, 540, 860, 22, 900, "#FFE08A", "#FFF4D0", a=0.4)
    piece(ctx, lambda: krishna(ctx, 440, s, tq, look=0.4, halo=1.0), 440, 0.0, s=s, wide=1.2, seed=3)
    piece(ctx, lambda: arjun(ctx, 690, 0.86, tq, mood="awe", look=(-0.7, 0)), 690, 0.0, s=0.86, seed=1)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.85)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    for txt, y, size, c, sw in (("HUKM", 210, 220, (1, 1, 1), 18), ("NAHI DIYA!", 420, 200, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["GEETA", "NIYAM", "28"], 1.0, red=("28",), size=84, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
