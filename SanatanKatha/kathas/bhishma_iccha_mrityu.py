"""Mahabharat Mein Bhishma Pitamah Ne Apni Mrityu Khud Kyun Chuni? (~24s, 5 scenes, loop). PAPER CUT-OUT look.

Every figure is a cut-out paper piece (white cut edge, lifted shadow), every backdrop is torn paper layers,
motion is stop-motion (core/papercut.py, 12 poses a second) and banners are torn-paper labels.

  1. hook     - Close-up on his face as arrows rain in, pull out to the whole shaiya, label "58 RAATEIN", slam-in on KYUN
  2. vardaan  - Flashback: paper sunburst behind Bhishma in namaste, label "ICCHA MRITYU"
  3. intezaar - Time-lapse: stars wheel, RAAT 1->58 counter, paper sun climbs north, Yudhishthir steps in
  4. sabha    - Paper Hastinapur sabha: Bhishma stands silent, Draupadi in namaste (nothing graphic)
  5. sawaal   - Shaiya + diya at dusk, the question to the viewer, cross-fading back into Scene 1
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core import papercut as pc
from core.devta import ink, smooth
from core.engine import circle, line, rgba, rrect
from core import murti as m
from core import parivar as p
from core.hastinapur import NAMASTE
from core.kurukshetra import shield_prop, stuck_arrow, wheel

from kathas.daadi_morpankh import FEET
from kathas.geeta_niyam_01_phone import GOLD_A

# Characters follow the shaded art standard (core/murti.py, 16 Dec 2026), then get cut out as paper pieces.
# Draupadi: the parivar woman rig in a red-gold saree (registered here, nothing else changes).
p.CAST.setdefault("draupadi", ((hexc("#F2C29A"), hexc("#CF9068"), hexc("#7A472E")),
                               (hexc("#EE4C60"), hexc("#B01A30"), hexc("#4E0814")),
                               (hexc("#FFD86A"), hexc("#D0962A"), hexc("#6A4208"))))
p.WOMEN.add("draupadi")


def bhishma(ctx, x, y, s, t, pose="stand", mood="calm", flip=False):
    m.arjun(ctx, x, y, s, t, pose=pose, mood=mood, flip=flip, who="bhishma")


def yudhishthir(ctx, x, y, s, t, pose="namaste"):
    m.arjun(ctx, x, y, s, t, pose=pose, mood="calm", who="yudhishthir")


def draupadi(ctx, x, y, s, t, flip=False):
    skin = p.CAST["draupadi"][0]
    p.maa(ctx, x, y, s, t, pose="stand", mood="sad", flip=flip, who="draupadi", joints=NAMASTE, kinds=(None, None),
          front=lambda c: m.joined_hands(c, 0, -616, skin, 1.12))

# arrows standing out of his body (x offset, length, lean) - canon, nothing graphic
_BODY_ARROWS = ((-200, 120, -0.30), (-150, 150, -0.12), (-95, 135, 0.10), (-40, 160, -0.20),
                (15, 140, 0.18), (70, 150, -0.05), (110, 120, 0.28))


def shaiya(ctx, x, y, s, t, n=99):
    """Bhishma (murti rig) lying on the bed of arrows, head to the right. No glow inside: cut out as one piece."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for ax in range(-220, 250, 34):                      # the arrow bed
        line(ctx, [(ax, 0), (ax + 12, -165)], hexc("#C8A860"), 7)
        circle(ctx, ax + 12, -168, 6, hexc("#F3CD72"))
    ctx.save()                                           # the shaded rig, turned to lie along the bed
    ctx.translate(-225, -222)
    ctx.rotate(math.pi / 2)
    bhishma(ctx, 0, 0, 0.47, t, pose="stand", mood="bhakti")
    ctx.restore()
    for ax, ln, ang in _BODY_ARROWS[:n]:
        stuck_arrow(ctx, ax, -262, ln, ang + 0.03 * math.sin(t * 1.3 + ax), w=6)
    ctx.restore()


TOPIC = "MAHABHARAT MEIN BHISHMA PITAMAH NE APNI MRITYU KHUD KYUN CHUNI"
OUTPUTS = {"edge": "bhishma_iccha_mrityu_short.mp4", "files": "bhishma_iccha_mrityu_short.mp4"}
MUSIC_STYLE = "puranik"
MUSIC_BPM = 80
MUSIC_VOLUME = 0.14
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150


def _no_caption(ctx, sc, tl, hot):
    """User, 22 Dec 2026: no bottom subtitles on this Short (the torn-paper labels carry the on-screen text)."""


CAPTION_FN = _no_caption
FULL_BLEED = True          # user, 22 Dec 2026: every scene paints its own ground to the bottom edge, show it

SOURCES = [
    "Mahabharata Adi Parva (Sambhava Parva): Devavrata's vow of lifelong celibacy for Satyavati; "
    "Shantanu grants him the boon of dying only when he wills (iccha mrityu).",
    "Mahabharata Bhishma Parva: Bhishma falls on the 10th day and lies on the bed of arrows, "
    "choosing to wait for Uttarayana.",
    "Mahabharata Shanti Parva & Anushasana Parva: Bhishma teaches Yudhishthira raj-dharma from the shaiya; "
    "Anushasana Parva (KM Ganguli trans. ~sec. 167-168): Bhishma says he has lain there 58 nights. "
    "Some recensions count the days differently.",
    "Mahabharata Sabha Parva (Dyuta Parva): in the dice-hall Bhishma answers Draupadi that dharma is subtle "
    "and does not stop the insult. 'Waqt chook gaye' is the traditional reading of that answer.",
    "Bhagavad Gita 8.24: Uttarayana named as the path of those who do not return (tradition's reason for the wait).",
]

SPEC = [
    {
        "key": "hook",
        "text": "",
        "visual": "Paper cut-out Kurukshetra dusk: Bhishma on the bed of arrows; torn label 58 RAATEIN",
        "vo": [
            ("build", [("हम अपनी मौत का दिन नहीं चुन सकते।", "HUM APNI MAUT KA DIN NAHI CHUN SAKTE.")], 0.15),
            ("punch", [("भीष्म ने चुना...", "BHISHMA NE CHUNA..."),
                       ("और अट्ठावन रातें बाणों पर काटीं।", "AUR 58 RAATEIN BAANON PAR KAATEIN."),
                       ("क्यों?", "KYUN?")], 0.10),
        ],
    },
    {
        "key": "vardaan",
        "text": "",
        "visual": "Flashback gold wash: Bhishma in namaste, divine light falls; ribbon ICCHA MRITYU",
        "vo": [
            ("tell", [("पिता की खुशी के लिए,", "PITA KI KHUSHI KE LIYE,"),
                      ("उम्र भर शादी न करने की कसम खाई...", "UMAR BHAR SHAADI NA KARNE KI KASAM KHAYI..."),
                      ("बदले में मिला, इच्छा मृत्यु का वरदान।", "BADLE MEIN MILA, ICCHA MRITYU KA VARDAAN.")], 0.08),
        ],
    },
    {
        "key": "intezaar",
        "text": "",
        "visual": "Night to dawn: the sun climbs north (Uttarayan); Yudhishthir stands at the shaiya to learn",
        "vo": [
            ("awe", [("बाणों पर गिरे...", "BAANON PAR GIRE..."),
                     ("पर उत्तरायण का इंतज़ार किया।", "PAR UTTARAYAN KA INTEZAAR KIYA."),
                     ("और युधिष्ठिर को राजधर्म सिखाया।", "AUR YUDHISHTHIR KO RAJDHARM SIKHAYA.")], 0.08),
        ],
    },
    {
        "key": "sabha",
        "text": "",
        "visual": "Dim Hastinapur sabha: Bhishma stands silent, Draupadi in namaste; ribbon WAQT CHUNA... AWAAZ NAHI",
        "vo": [
            ("low", [("मौत का वक्त चुन लिया...", "MAUT KA WAQT CHUN LIYA..."),
                     ("पर भरी सभा में,", "PAR BHARI SABHA MEIN,"),
                     ("बोलने का वक्त चूक गए।", "BOLNE KA WAQT CHOOK GAYE.")], 0.10),
        ],
    },
    {
        "key": "sawaal",
        "text": "",
        "visual": "Bed of arrows with a diya at dusk; the question card, loops back into Scene 1",
        "vo": [
            ("ask", [("आप कब चुप रह गए थे?", "AAP KAB CHUP REH GAYE THE?"),
                     ("नीचे ज़रूर लिखिए।", "NEECHE ZAROOR LIKHIYE.")], 0.04),
        ],
    },
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "BHISHMA": hexc("#E0E6F0"), "58": GOLD_A, "KYUN": hexc("#FF8A80"),
    "ICCHA": GOLD_A, "VARDAAN": GOLD_A, "UTTARAYAN": GOLD_A,
    "YUDHISHTHIR": hexc("#82C4FF"), "RAJDHARM": GOLD_A,
    "CHOOK": hexc("#FF8A80"), "CHUP": hexc("#FF8A80"),
})


# ---------------------------------------------------------------- framing
# Big-character framing (user, 22 Dec 2026: "thode bade character"): standing figures are foreground pieces with
# feet at FG and scale SB, so face + chest sit above the caption band (CAP_Y 1220-1360) and the band only crosses
# the knees. The bed of arrows sits on the horizon HZ, just above the band; the band and below is foreground
# battlefield, so no part of the frame is ever empty.
HZ = 1190
FG = 1660
SB = 1.06
SH_S = 1.30


def head_of(x, s=SB, feet=FG):
    return x, feet - 805 * s


def shaiya_head(x, s=SH_S):
    return x + 153 * s, HZ - 10 - 222 * s


def arrow_base(x, i, s=SH_S):
    ax, ln, ang = _BODY_ARROWS[i]
    return x + ax * s, HZ - 10 - 262 * s, ln * s, ang


# ---------------------------------------------------------------- paper backdrops

DUSK = ("#24101C", "#3E1626", "#5E2230", "#8A3432", "#B4523A")
NIGHT = ("#060818", "#0C1030", "#141A40", "#1E2450", "#2A2E58")
DAWN = ("#3A1E3E", "#6A2E44", "#A2463E", "#D0703E", "#EFA250")


def _mix(a, b, u):
    ca, cb = hexc(a), hexc(b)
    return tuple(ca[i] + (cb[i] - ca[i]) * u for i in range(3))


def _banners(ctx, tq, y, xs, cols):
    for i, x in enumerate(xs):
        h = 170 + 34 * (i % 3)
        line(ctx, [(x, y), (x, y - h)], hexc("#1A0E0C"), 6)
        wave = 12 * math.sin(tq * 3 + i)
        for inset, col in ((0, pc.PAPER), (5, hexc(cols[i % len(cols)]))):
            ctx.move_to(x + inset * 0.6, y - h + inset)
            ctx.line_to(x + 84 - inset * 2.2, y - h + 26 + wave)
            ctx.line_to(x + inset * 0.6, y - h + 56 - inset)
            ctx.close_path()
            ctx.set_source_rgb(*col)
            ctx.fill()


def _stars(ctx, tq, a, spin=0.0):
    r = __import__("random").Random(5)
    for _ in range(34):
        x, y, s = r.uniform(-200, W + 200), r.uniform(-300, 1000), r.uniform(5, 11)
        ang = spin * tq                                   # time-lapse: the sky wheels about the pole star
        cx, cy = 540, 260
        x, y = cx + (x - cx) * math.cos(ang) - (y - cy) * math.sin(ang), cy + (x - cx) * math.sin(ang) + (y - cy) * math.cos(ang)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(math.pi / 4 * (int(tq * 4) % 2))
        for _k in range(4):
            ctx.rotate(math.pi / 2)
            ctx.move_to(0, -s)
            ctx.line_to(s * 0.3, 0)
            ctx.line_to(-s * 0.3, 0)
            ctx.close_path()
        ctx.set_source_rgba(1, 0.95, 0.8, a)
        ctx.fill()
        ctx.restore()


def kuru_paper(ctx, tq, sky=DUSK, sun=(540, 560), sun_a=1.0, stars=0.0, spin=0.0):
    pc.paper_sky(ctx, sky, seed=2, top=150, span=1000)
    if stars > 0:
        _stars(ctx, tq, stars, spin)
    if sun:
        glow(ctx, sun[0], sun[1], 320, GOLD_A, 0.24 * sun_a)
        pc.disc(ctx, sun[0], sun[1], 96, "#F6C65A", a=sun_a)
    pc.torn_layer(ctx, 1040, "#2B1B30", seed=3, amp=38)
    _banners(ctx, tq, 1090, (70, 290, 800, 1010), ("#C8402E", "#E0A030", "#3E7AC0", "#C8402E"))
    pc.torn_layer(ctx, 1120, "#3A2438", seed=5, amp=26)
    pc.torn_layer(ctx, HZ - 34, "#3B2A22", seed=9, amp=8, jag=4)


def battlefield_fg(ctx, tq, left=True, right=True):
    """Near foreground under the caption band: a darker torn strip with big cut-out props."""
    pc.torn_layer(ctx, 1395, "#24170F", seed=14, amp=16, jag=6, shadow=0.4)

    def props():
        if left:
            shield_prop(ctx, 170, 1690, 100, rot=-0.35)
            for x, y, ln, ang in ((90, 1560, 220, -0.42), (300, 1620, 240, 0.25), (420, 1760, 200, -0.15)):
                stuck_arrow(ctx, x, y, ln, ang, w=10)
        if right:
            wheel(ctx, 880, 1700, 150, ang=0.4 + 0.02 * math.sin(tq), sq=0.42)
            for x, y, ln, ang in ((680, 1600, 230, 0.35), (1010, 1540, 210, -0.3), (760, 1790, 190, 0.1)):
                stuck_arrow(ctx, x, y, ln, ang, w=10)

    pc.cutout(ctx, props, edge=6, bbox=(0, 1300, W, H - 1300))


def sabha_paper(ctx, tq):
    ctx.set_source_rgb(*hexc("#2A0E14"))
    ctx.rectangle(-80, -80, W + 160, H + 160)
    ctx.fill()
    for cx in (180, 540, 900):                            # cut-out arches
        for dx, dy, c in ((10, 12, (0.05, 0.02, 0.02, 0.5)), (-5, -5, (*pc.PAPER, 0.5)), (0, 0, None)):
            ctx.move_to(cx - 140 + dx, 1460 + dy)
            ctx.line_to(cx - 140 + dx, 700 + dy)
            ctx.arc(cx + dx, 700 + dy, 140, math.pi, 0)
            ctx.line_to(cx + 140 + dx, 1460 + dy)
            ctx.close_path()
            if c:
                ctx.set_source_rgba(*c)
            else:
                ctx.set_source_rgb(*hexc("#14060A"))
            ctx.fill()
    for px in (360, 720):                                 # pillars
        for dx, c in ((9, (0.05, 0.02, 0.02, 0.5)), (-4, (*pc.PAPER, 0.7)), (0, None)):
            ctx.rectangle(px - 38 + dx, 380, 76, 1100)
            if c:
                ctx.set_source_rgba(*c)
            else:
                ctx.set_source_rgb(*hexc("#6A3424"))
            ctx.fill()
    for lx in (180, 540, 900):                            # hanging lamps
        swing = 8 * math.sin(tq * 1.6 + lx)
        line(ctx, [(lx, 0), (lx + swing, 430)], hexc("#C8A860"), 3)
        glow(ctx, lx + swing, 450, 140, GOLD_A, 0.38)
        pc.disc(ctx, lx + swing, 450, 22, "#F3CD72", lift=4)
    r = __import__("random").Random(8)                    # rows of courtiers, dark paper heads
    for row, (y, c) in enumerate(((1450, "#1A0A0E"), (1500, "#100608"))):
        for i in range(12):
            x = 30 + i * 92 + (46 if row else 0)
            hh = r.uniform(0.9, 1.1)
            ctx.arc(x, y - 66 * hh, 33, 0, math.tau)
            ctx.rectangle(x - 46, y - 44 * hh, 92, 110)
            ctx.set_source_rgb(*hexc(c))
            ctx.fill()
    pc.torn_layer(ctx, 1520, "#3A1A14", seed=12, amp=8, jag=5)


# ---------------------------------------------------------------- pieces

def _bhishma(ctx, x, tq, pose, enter=None, side=-1, flip=False, s=SB, mood="calm"):
    pc.piece(ctx, lambda: bhishma(ctx, x, FG, s, tq, pose=pose, mood=mood, flip=flip),
             x, FG, tq, enter=enter, side=side, seed=3, bbox=(x - 280 * s, FG - 1010 * s, 560 * s, 1010 * s + 20))


def _shaiya(ctx, x, tq, s=SH_S, a=1.0, n=99):
    pc.piece(ctx, lambda: shaiya(ctx, x, HZ - 10, s, tq, n=n), x, HZ - 10, tq, sway=0.002, seed=1, a=a,
             bbox=(x - 260 * s - 40, HZ - 470 * s, 520 * s + 80, 480 * s))


def _ease(u):
    return ease_out_cubic(clamp(u))


# ---------------------------------------------------------------- scenes

HITS = (0.20, 0.36, 0.52, 0.68, 0.84, 1.00, 1.16)        # the rain of arrows, one per pose step or two


class Hook(Cued):
    """Opens ON a close-up of the Pitamah's face while arrows rain into him, pulls out to the whole shaiya,
    then slams back in on KYUN. Motion from the very first frame: nothing to scroll past."""

    def beats(self, d):
        return {"r": self.cue("58", d * 0.45), "k": self.cue("KYUN", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (HITS[0], "arrow"), (HITS[2], "arrow"), (HITS[4], "arrow"), (HITS[6], "arrow"),
                (b["k"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        n = sum(1 for h in HITS if tq >= h)
        sx = sy = 0.0
        for h in HITS:
            dx, dy = pc.shake(tq, h, amp=10)
            sx, sy = sx + dx, sy + dy
        kx, ky = pc.shake(tq, b["k"], amp=18)
        hx, hy = shaiya_head(540)
        out = _ease((tq - 1.35) / 0.7)                    # pull out after the rain
        back = _ease((tq - b["k"]) / 0.35)                # slam back in on KYUN
        z = lerp(1.55, 1.0, out) + 0.42 * back
        k = lerp(1.0, 0.0, out) + 0.8 * back
        ctx.save()
        ctx.translate(sx + kx, sy + ky)
        pc.cam(ctx, hx - 190, hy - 70, z, k=min(k, 1.0))
        kuru_paper(ctx, tq)
        _shaiya(ctx, 540, tq, n=n)
        for i, h in enumerate(HITS):                      # arrows in flight, coming down along their own shafts
            u = (tq - (h - 0.24)) / 0.24
            if 0 <= u < 1:
                bx, by, ln, ang = arrow_base(540, i)
                far = (1 - u) * 620
                stuck_arrow(ctx, bx + math.sin(ang) * far, by - math.cos(ang) * far, ln, ang, w=8)
        battlefield_fg(ctx, tq)
        pc.bits(ctx, tq, n=22, seed=4, cols=("#FF9A3A", "#E8402E", "#FFD27A"), fall=-70, drift=40, size=(5, 11))
        ctx.restore()
        pc.pulse(ctx, (tq - b["k"]) / 0.6)
        pc.label(ctx, 540, 330, ["58", "RAATEIN"], t - b["r"], red=("58",), size=96, seed=3)
        pc.grain(ctx)


class Vardaan(Cued):
    def beats(self, d):
        return {"v": self.cue("ICCHA", d * 0.70)}

    def events(self, d):
        return [(0.02, "whoosh"), (self.beats(d)["v"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease((tq - b["v"]) / 0.6)
        hx, hy = head_of(540)
        ctx.save()
        pc.cam(ctx, hx, hy, 1.0 + 0.10 * clamp(tq / max(d, 0.1)) + 0.08 * u, k=0.0)
        pc.paper_sky(ctx, ("#120E26", "#1A1534", "#241C42", "#2E234C"), seed=4, top=150, span=1200)
        pc.rays(ctx, hx, hy, 22, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.12 + u * 1.4, a=0.16 + 0.55 * u)
        glow(ctx, hx, hy, 420, GOLD_A, 0.22 + 0.30 * u)
        pc.disc(ctx, hx, hy, 175 + 40 * u, "#F6D27A", a=0.55 + 0.45 * u)
        pc.torn_layer(ctx, 1480, "#3A2A3A", seed=7, amp=12, jag=5)
        _bhishma(ctx, 540, tq, "namaste", enter=0.0, side=-1)
        if u > 0:
            pc.bits(ctx, tq, n=34, seed=9, cols=("#FFD86A", "#F3CD72", "#FF9A3A", "#FFF2D0"), fall=180, drift=50, a=u)
        ctx.restore()
        pc.pulse(ctx, (tq - b["v"]) / 0.5, col=(1.0, 0.85, 0.45), a=0.55)
        pc.label(ctx, 540, 330, ["ICCHA", "MRITYU"], t - b["v"], red=("MRITYU",), size=92, seed=5)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Intezaar(Cued):
    """Time-lapse: stars wheel, the sky changes sheet by sheet, the paper sun swings north, and a RAAT counter
    races 1 -> 58. Yudhishthir steps into the foreground to learn."""

    def beats(self, d):
        return {"u": self.cue("UTTARAYAN", d * 0.35), "y": self.cue("YUDHISHTHIR", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["u"], "shimmer"), (b["y"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        run = clamp(tq / max(b["y"], 0.5))
        p = math.floor(run * 10) / 10
        sky = tuple(_mix(a, c, p) for a, c in zip(NIGHT, DAWN))
        sun = (lerp(980, 560, p), lerp(1060, 560, p))
        pan = _ease((tq - b["y"] + 0.2) / 0.6)
        ctx.save()
        pc.cam(ctx, lerp(740, 540, pan), 860, lerp(1.18, 1.0, pan), k=lerp(0.6, 0.0, pan))
        kuru_paper(ctx, tq, sky=sky, sun=sun, sun_a=0.35 + 0.65 * p, stars=max(0.0, 1 - p * 1.5), spin=0.5)
        _shaiya(ctx, 700, tq, s=1.15)
        battlefield_fg(ctx, tq, left=False)
        ctx.restore()
        pc.piece(ctx, lambda: yudhishthir(ctx, 250, FG, 1.0, tq), 250, FG, tq,
                 enter=b["y"], side=-1, seed=6, bbox=(250 - 280, FG - 1010, 560, 1030))
        raat = 1 + int(57 * ease_out_cubic(clamp(tq / max(b["y"] - 0.2, 0.5))))
        pc.label(ctx, 540, 500, ["RAAT", str(raat)], 1.0, red=(str(raat),), size=78, bg="#FFF2D0",
                 rot=0.02 * math.sin(raat), seed=raat)
        pc.label(ctx, 540, 330, ["UTTARAYAN"], t - b["u"], size=92, seed=6)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Sabha(Cued):
    """Wide on the silent sabha, then a hard push onto Bhishma's face on CHOOK with a red pulse."""

    def beats(self, d):
        return {"c": self.cue("CHOOK", d * 0.70)}

    def events(self, d):
        return [(0.02, "thud"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["c"]) / 0.35)
        hx, hy = head_of(290)
        kx, ky = pc.shake(tq, b["c"], amp=12)
        ctx.save()
        ctx.translate(kx, ky)
        pc.cam(ctx, hx, hy + 120, 1.0 + 0.06 * clamp(tq / max(d, 0.1)) + 0.72 * push, k=push)
        sabha_paper(ctx, tq)
        pc.piece(ctx, lambda: draupadi(ctx, 820, FG, 1.0, tq, flip=True), 820, FG, tq,
                 seed=9, bbox=(820 - 280, FG - 1010, 560, 1030))
        _bhishma(ctx, 290, tq, "stand", mood="bhakti")
        pc.bits(ctx, tq, n=18, seed=12, cols=("#F3CD72", "#FFF2D0"), fall=25, drift=20, size=(3, 6), a=0.6)
        ctx.restore()
        pc.pulse(ctx, (tq - b["c"]) / 0.8, a=0.55)
        pc.label(ctx, 540, 330, ["WAQT", "CHUNA...", "AWAAZ", "NAHI"], t - b["c"], red=("AWAAZ", "NAHI"),
                 size=66, seed=8)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Sawaal(Cued):
    def beats(self, d):
        return {"q": self.cue("CHUP", d * 0.30)}

    def events(self, d):
        return [(0.02, "whoosh"), (self.beats(d)["q"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 900, 1.0 + 0.08 * clamp(tq / max(d, 0.1)), k=0.0)
        kuru_paper(ctx, tq)
        _shaiya(ctx, 640, tq, s=1.2)
        battlefield_fg(ctx, tq, left=False)
        glow(ctx, 210, 1120, 300, hexc("#FFB04A"), 0.45 + 0.08 * math.sin(tq * 9))
        dv.diya(ctx, 210, 1190, 1.8, tq)
        pc.bits(ctx, tq, n=20, seed=4, cols=("#FF9A3A", "#FFD27A"), fall=-60, drift=30, size=(4, 9))
        ctx.restore()
        pc.label(ctx, 540, 330, ["AAP", "KAB", "CHUP", "RAHE?"], t - b["q"], red=("CHUP",), size=82, seed=9)
        pc.tear_in(ctx, t)
        pc.grain(ctx)
        if t > d - 0.42:
            u = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(u)


SCENES = [Hook, Vardaan, Intezaar, Sabha, Sawaal]
SCENE_CLASSES = {"hook": Hook, "vardaan": Vardaan, "intezaar": Intezaar, "sabha": Sabha, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Bhishma Pitamah Ne Apni Mrityu Khud Kyun Chuni? | Mahabharat Rahasya #shorts",
        "Bhishma 58 Raatein Baanon Par Kyun Lete Rahe? #shorts",
        "Iccha Mrityu Ka Rahasya | Bhishma Pitamah | Divya Rahasya #shorts",
    ],
    "thumb_text": "MRITYU KHUD CHUNI?",
    "queries": ["bhishma pitamah ne mrityu kyun chuni", "bhishma iccha mrityu", "bhishma baan shaiya uttarayan"],
    "description": (
        "Bhishma Pitamah ne apni mrityu khud kyun chuni, aur baan shaiya par Uttarayan tak kyun ruke? Pita Shantanu ki khushi ke liye unhone umar bhar "
        "brahmacharya ki pratigya li, aur badle mein mila iccha mrityu ka vardaan. Kurukshetra ke dasve din "
        "baanon ki shaiya par gire, par Uttarayan tak ruke aur Yudhishthir ko raj-dharma sikhaya.\n\n"
        "Par jo maut ka waqt chun sakte the, wo Draupadi ki sabha mein bolne ka waqt chook gaye.\n\n"
        "Sources: Mahabharat Adi Parva, Bhishma Parva, Shanti & Anushasana Parva, Sabha Parva. "
        "58 raatein Anushasana Parva mein Bhishma ki apni ginti hai; kuch sanskaranon mein din alag gine gaye hain.\n\n"
        "Aap kab chup reh gaye the? Comment mein likhiye."
    ),
    "tags": [
        "bhishma pitamah", "bhishma iccha mrityu", "mahabharat rahasya", "baan shaiya",
        "uttarayan bhishma", "divya rahasya", "mahabharat shorts",
    ],
    "hashtags": ["#Shorts", "#Mahabharat", "#DivyaRahasya"],
    "pinned_comment": (
        "Bhishma maut ka waqt chun sakte the, par sabha mein bol nahi paaye. "
        "Aapke hisaab se unki sabse badi galti kya thi? 🙏"
    ),
}


def thumbnail(ctx):
    hx, hy = shaiya_head(540)
    ctx.save()
    pc.cam(ctx, hx - 160, hy, 1.25, k=0.35)
    kuru_paper(ctx, 0.5)
    _shaiya(ctx, 540, 0.0)
    battlefield_fg(ctx, 0.5)
    ctx.restore()
    pc.label(ctx, 540, 1560, ["58", "RAATEIN"], 1.0, red=("58",), size=130, seed=3)

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.70)
    g.add_color_stop_rgba(0.75, 0, 0, 0, 0.45)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("BHISHMA NE MRITYU", 205, 118, (1.0, 1.0, 1.0), 15)
    big("KHUD KYUN CHUNI?", 345, 128, GOLD_A, 20)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
