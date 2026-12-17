"""28 Din, 28 Geeta Niyam - Day 16: Krishna Ki Band Parchi (~23 s, 6 scenes / 14 shots, loop). 17 Dec 2026.

  1. parchi  - Shri Krishna holds a sealed note over Ankit -> the note in his blue palm
  2. naukri  - Ankit dances with his job letter -> the note lies in the home temple -> its cover: DUKH MEIN KHOLNA
  3. gayi    - stormy night: he walks in with his office box -> his tears
  4. khuli   - two hands break the thread -> the note opens: YE SAMAY BHI BEET JAYEGA
  5. jawab   - Shri Krishna speaks between a sunny sky and a stormy sky -> the night in the window turns into morning
  6. kal     - calm Ankit in the morning light -> four friends in shadow, one with red eyes: tomorrow's niyam; loop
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
from core.murti import GOLD_L, form, soft, stroke, tube

from kathas.geeta_niyam_01_phone import GOLD_A, SAFF
from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import backdrop, bolt_at, camera, flash, rays, shade, sparkle_burst, sparks

TOPIC = "28 DIN 28 GEETA NIYAM DAY 16 SUKH DUKH MEIN SAMAN BAND PARCHI"
OUTPUTS = {"edge": "geeta_niyam_16_parchi_short.mp4", "files": "geeta_niyam_16_parchi_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "puranik"    # sweet bansuri + santoor + tanpura
MUSIC_BPM = 74
MUSIC_SEED = 1716
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.75            # fast take: longer breath between lines keeps the Short above 20 s
MAX_GAP = 0.45

SOURCES = [
    "Bhagavad Gita 2.14 (matra-sparshas tu kaunteya: joy and sorrow come and go like summer and winter, bear them) - "
    "paraphrased in simple words.",
    "Bhagavad Gita 2.38 and 2.56 (the same mind in joy and sorrow, gain and loss).",
    "Original series: Divya Rahasya '28 Din, 28 Geeta Niyam' (Ankit is a fictional everyday character; the note is our own story).",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("parchi", "Shri Krishna holds a glowing sealed note over Ankit; close-up of the note in his palm",
       [("कृष्ण ने अंकित को,", "KRISHNA NE ANKIT KO,"), ("ये बंद पर्ची", "YE BAND PARCHI"), ("क्यों दी।", "KYUN DI.")], "build"),
    _s("naukri", "Ankit dances with his job letter; the note lies in the home temple; its cover",
       [("नौकरी लगते ही", "NAUKRI LAGTE HI"), ("मंदिर में पर्ची मिली,", "MANDIR MEIN PARCHI MILI,"), ("लिखा था", "LIKHA THA"), ("दुख में खोलना।", "DUKH MEIN KHOLNA.")]),
    _s("gayi", "A stormy night: Ankit comes home with his office box; close-up of his tears",
       [("अगले ही दिन", "AGLE HI DIN"), ("नौकरी चली गई,", "NAUKRI CHALI GAYI,"), ("तो वो रो पड़ा।", "TO VO RO PADA.")], "low"),
    _s("khuli", "His hands break the red thread; the note opens in golden light",
       [("उसने पर्ची खोली,", "USNE PARCHI KHOLI,"), ("तो लिखा था", "TO LIKHA THA"), ("ये समय भी", "YE SAMAY BHI"), ("बीत जाएगा।", "BEET JAYEGA.")], "awe"),
    _s("jawab", "Shri Krishna between a sunny and a stormy sky; the night in the window turns into morning",
       [("कृष्ण बोले", "KRISHNA BOLE"), ("सुख हो या दुख,", "SUKH HO YA DUKH,"), ("दोनों एक दिन", "DONO EK DIN"), ("चले जाते हैं।", "CHALE JAATE HAIN.")], "awe"),
    _s("kal", "Calm Ankit in the morning light; four friends in shadow, one with red eyes; cross-fade to scene 1",
       [("कल कृष्ण बताएंगे,", "KAL KRISHNA BATAYENGE,"), ("कौन सा दोस्त", "KAUN SA DOST"), ("छोड़ना है।", "CHHODNA HAI.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "KRISHNA": hexc("#82C4FF"), "ANKIT": hexc("#9AD0FF"), "PARCHI": GOLD_A, "BAND": SAFF, "KYUN": SAFF, "NAUKRI": hexc("#69F0AE"), "DUKH": hexc("#FF8A80"),
    "SUKH": hexc("#69F0AE"), "RO": hexc("#FF8A80"), "SAMAY": GOLD_A, "BEET": GOLD_A, "DOST": hexc("#FF8A80"), "CHHODNA": SAFF,
})

PAPER = (hexc("#FFF8DC"), hexc("#E6CF98"))
INK = hexc("#6A1A12")


# =============================================================================
# Props
# =============================================================================
def mor_pankh(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    line(ctx, [(0, 70), (0, -30)], hexc("#C8A040"), 3)
    for k in range(9):
        for d in (-1, 1):
            line(ctx, [(0, 50 - 10 * k), (d * (16 + k), 38 - 11 * k)], hexc("#2E8A4A"), 2, 0.85)
    for rx, ry, c in ((26, 34, "#2E9A52"), (19, 25, "#C8A030"), (13, 17, "#1FA0B8"), (7, 10, "#14206A")):
        m.smooth(ctx, [(0, -50 - ry), (rx, -50), (0, -50 + ry), (-rx, -50)], k=0.22)
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.restore()


def parchi(ctx, x, y, s, t, ang=0.0, words=False, halo=0.6, cut=0.0):
    """The sealed note: folded paper, red thread, one small peacock feather. cut 0..1 = the thread falls away."""
    glow(ctx, x, y, 230 * s, GOLD_L, halo)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-92, -58), (0, -62), (92, -57), (94, 0), (91, 58), (0, 61), (-93, 57), (-95, 0)], *PAPER, (-90, -60), (92, 60), k=0.03, w=2)
    form(ctx, [(-92, -58), (0, -62), (92, -57), (44, -16), (0, 4), (-44, -16)], hexc("#FFFDF0"), hexc("#D8BC7E"), (0, -62), (0, 6), k=0.03, w=1.8)
    if words:
        for k, w in enumerate(("DUKH MEIN", "KHOLNA")):
            text(ctx, w, -14, 20 + 25 * k, 25, INK, font=CAPTION_FONT, bold=False)
    if cut < 1:
        a = 1 - cut
        for dx in (-3, 3):
            line(ctx, [(dx + 60 - 40 * cut, -62 + 90 * cut), (dx + 60 + 30 * cut, 62 + 90 * cut)], hexc("#D81E34"), 4, a)
        circle(ctx, 60, -8 + 90 * cut, 9, hexc("#B01020"), a)
    mor_pankh(ctx, -58, -34, 0.62, -0.5 - cut)
    ctx.restore()


def khuli_parchi(ctx, x, y, s, t, u=1.0, ang=0.0):
    """The open note; the words light up as they are spoken (u = 0..1)."""
    glow(ctx, x, y, 330 * s, GOLD_L, 0.55 + 0.25 * u)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-150, -112), (0, -118), (150, -110), (154, 0), (149, 112), (0, 117), (-151, 111), (-155, 0)], *PAPER, (-150, -112), (154, 112), k=0.03, w=2)
    for yy in (-38, 38):                                                      # fold lines
        line(ctx, [(-152, yy), (152, yy + 2)], hexc("#B8965A"), 2, 0.55)
        soft(ctx, 0, yy + 8, 150, 8, hexc("#A88448"), 0.28)
    for k, (w, yy, size) in enumerate((("YE SAMAY BHI", -34, 40), ("BEET JAYEGA", 22, 46))):
        q = clamp(u * 2 - k)
        if q > 0:
            soft(ctx, 0, yy, 150 * q, 34, hexc("#FFC83A"), 0.45 * q)
            ctx.push_group()
            text(ctx, w, 0, yy, size, INK, font=CAPTION_FONT, bold=False)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(q)
    mor_pankh(ctx, 112, 92, 0.42, 0.9)
    ctx.restore()


def offer_letter(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(-52, -68), (52, -66), (54, 66), (-53, 68)], hexc("#FFFFFF"), hexc("#D0D6E4"), (-50, -66), (54, 66), k=0.02, w=1.6)
    text(ctx, "JOB", 0, -34, 38, hexc("#1E7A3C"), font=CAPTION_FONT, bold=False)
    for k in range(4):
        line(ctx, [(-36, -4 + 15 * k), (36 - 16 * (k % 2), -4 + 15 * k)], hexc("#8A94A8"), 4, 0.8)
    ctx.restore()


def office_box(ctx):
    """His desk in a cardboard box: a plant, files, a mug."""
    form(ctx, [(-30, -600), (-52, -650), (-38, -694), (-20, -650), (-6, -702), (2, -650), (22, -676), (12, -600)], hexc("#7CCB6A"), hexc("#1E5A2A"), (-40, -700), (20, -600), w=1.2)
    for k, c in enumerate(("#D8484E", "#3A78C8", "#E8B03A")):
        rrect(ctx, 24 + 15 * k, -664 + 8 * k, 13, 80, 2)
        rgba(ctx, hexc(c))
        ctx.fill_preserve()
        stroke(ctx, (0.1, 0.06, 0.05), 1.4)
    form(ctx, [(-88, -604), (88, -604), (80, -468), (-80, -468)], hexc("#D8A468"), hexc("#7A4C22"), (-80, -604), (84, -470), k=0.02, w=2)
    form(ctx, [(-94, -614), (94, -614), (92, -588), (-92, -588)], hexc("#EBC08A"), hexc("#A06A34"), (0, -614), (0, -588), k=0.02, w=1.8)
    line(ctx, [(-18, -560), (18, -560)], hexc("#4A2A10"), 9)
    for d in (-1, 1):                                                         # his fingers round the corners
        for k in range(4):
            tube(ctx, [(d * 96, -540 + 12 * k), (d * 70, -540 + 12 * k)], [7.4, 6.2], p.ANKIT_SKIN, 8, 1.2)


def petals_gold(ctx, t, n=46):
    """Confetti of joy."""
    cols = ("#FFD54F", "#FF8A80", "#69F0AE", "#82C4FF", "#FFFFFF")
    for k in range(n):
        q = (t * (0.35 + 0.3 * rnd(k, 1)) + rnd(k, 2)) % 1
        ctx.save()
        ctx.translate(rnd(k, 3) * W + 40 * math.sin(t * 3 + k), lerp(-60, 1700, q))
        ctx.rotate(t * 4 + k)
        ctx.scale(1, abs(math.sin(t * 5 + k)) + 0.15)
        rrect(ctx, -10, -7, 20, 14, 2)
        rgba(ctx, hexc(cols[k % 5]), 0.95)
        ctx.fill()
        ctx.restore()


def blue_palm(ctx, x, y, s):
    """Shri Krishna's open hand coming down from the right, wrist at (x, y)."""
    m.arm(ctx, (x + 190 * s, y + 560 * s), (x + 150 * s, y + 280 * s), (x, y), m.BLUE, r=(66 * s, 54 * s, 34 * s), kind="open", side=-1, hs=3.0 * s, armlet=False)


# =============================================================================
# Shots
# =============================================================================
def hook_wide(ctx, t):
    """Shri Krishna above the boy, the sealed note shining between them."""
    p.room(ctx, t, 0.75, 0.0, altar=0.0)
    glow(ctx, 660, 700, 760, hexc("#FFD27A"), 0.62)
    rays(ctx, 690, 720, t, 0.55)
    soft(ctx, 715, 1545, 210, 30, (0, 0, 0), 0.55)
    soft(ctx, 290, 1600, 230, 32, (0, 0, 0), 0.6)
    m.krishna(ctx, 715, 1535, 1.04, t, joints=((-146, -600), (-222, -628), (124, -570), (106, -466)), kinds=("open", "relaxed"), look=-0.6)
    p.ankit(ctx, 290, 1600, 1.06, t, pose="stand", mood="hope", look=(0.7, -0.6), lit=0.3, joints=((-132, -600), (-108, -690)), kind="open")
    parchi(ctx, 452, 800 + 8 * math.sin(t * 2.4), 1.12, t, -0.10, halo=0.85)
    sparks(ctx, t, 24, GOLD_L, a=0.8)


class Parchi(Cued):
    def beats(self, d):
        return {"c": max(1.4, self.cue("YE", d * 0.45) - 0.05)}

    def events(self, d):
        return [(0.05, "shimmer"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            ctx.save()
            camera(ctx, lerp(1.0, 1.07, ease_in_out(clamp(t / c))), 500, 860)
            hook_wide(ctx, t)
            ctx.restore()
            hook_text(ctx, t, "KRISHNA NE DI", "BAND PARCHI!", hold=c - 0.22, fade=0.2, y=196)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            backdrop(ctx, t, z=2.0, fx=600, dark=0.9, wind=0.0, veil=0.45)
            rays(ctx, 540, 760, t, 0.75)
            glow(ctx, 540, 780, 720, hexc("#FFC860"), 0.5)
            ctx.save()
            camera(ctx, lerp(1.0, 1.14, u), 540, 800)
            blue_palm(ctx, 600, 1130, 1.45)
            parchi(ctx, 560, 830 + 10 * math.sin(t * 2.6), 3.0, t, -0.08 + 0.03 * math.sin(t * 1.7), halo=0.7)
            ctx.restore()
            sparks(ctx, t, 30, GOLD_L)
        _film_grain(ctx, t)


class Naukri(Cued):
    def beats(self, d):
        a = max(1.0, self.cue("MANDIR", d * 0.28) - 0.05)
        return {"m": a, "l": max(a + 0.9, self.cue("LIKHA", d * 0.58) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "pop"), (b["m"], "ghanti"), (b["l"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["m"]:
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, clamp(t / b["m"])), 500, 900)
            p.room(ctx, t, 0.0, 0.0)
            hop = abs(math.sin(t * 7.5))
            soft(ctx, 420, 1590, 230 - 60 * hop, 30, (0, 0, 0), 0.55)
            w = 12 * math.sin(t * 7.5)
            ctx.save()
            ctx.translate(420, 1580 - 70 * hop)
            ctx.rotate(0.05 * math.sin(t * 7.5))
            p.ankit(ctx, 0, 0, 1.28, t, mood="joy", joints=((-156, -742 + w), (-142, -862 - w)), kind="fist",
                    front=lambda c: offer_letter(c, 148, -930 - w, 0.95, 0.14))
            ctx.restore()
            ctx.restore()
            petals_gold(ctx, t)
            flash(ctx, t, 0.0, "#FFF6D0", 0.5, 0.25)
        elif t < b["l"]:
            u = ease_in_out(clamp((t - b["m"]) / (b["l"] - b["m"])))
            ctx.save()
            camera(ctx, lerp(2.3, 2.9, u), 800, 600, 560, 820)
            p.room(ctx, t, 0.0, 0.0)
            parchi(ctx, 800, 664, 0.40, t, 0.05, halo=0.9)
            ctx.restore()
            sparks(ctx, t, 26, GOLD_L)
            flash(ctx, t, b["m"], "#FFF0C0", 0.5, 0.25)
        else:
            u = ease_in_out(clamp((t - b["l"]) / (d - b["l"])))
            backdrop(ctx, t, z=2.2, fx=780, fy=640, dark=0.0, wind=0.0, veil=0.35)
            glow(ctx, 540, 800, 760, hexc("#FFC860"), 0.5)
            s = lerp(3.7, 4.2, u)
            for d_ in (-1, 1):                                                                # his two hands hold it
                tube(ctx, [(540 + d_ * 620, 1500), (540 + d_ * 480, 1180), (540 + d_ * (96 * s + 10), 900)], [92, 78, 56], p.ANKIT_SKIN, 22, 2)
            parchi(ctx, 540, 830, s, t, 0.02 * math.sin(t * 2), words=True, halo=0.45)
            for d_ in (-1, 1):
                for k in range(3):
                    tube(ctx, [(540 + d_ * (98 * s), 840 + 44 * k), (540 + d_ * (80 * s), 832 + 44 * k)], [27, 22], p.ANKIT_SKIN, 12, 2)
            sparks(ctx, t, 18, GOLD_L)
        _film_grain(ctx, t)


class Gayi(Cued):
    HARD_CUT = True          # the dark must stay dark

    def beats(self, d):
        return {"c": max(1.3, self.cue("TO", d * 0.6) - 0.05)}

    def events(self, d):
        return [(0.1, "boom"), (0.5, "soft_thud"), (self.beats(d)["c"], "soft_thud")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:
            u = clamp(t / c)
            ctx.save()
            camera(ctx, lerp(1.06, 1.14, u), 560, 800)
            p.room(ctx, t, 1.0, 0.7, bolt_at(t, 0.15, 1.2))
            ctx.restore()
            soft(ctx, 470, 1690, 330, 44, (0, 0, 0), 0.6)
            p.ankit(ctx, 470, lerp(1560, 1660, u), lerp(1.22, 1.48, u), t, mood="sad", walk=0.7, look=(0, 0.9), joints=((-134, -580), (-100, -520)), kind=None, front=office_box)
            p.lamplight(ctx, 800, 620, 1350, dark=0.55)
            flash(ctx, t, 0.08, "#D8E6FF", 0.55, 0.22)
        else:
            u = ease_in_out(clamp((t - c) / (d - c)))
            backdrop(ctx, t, fx=760, fy=640, wind=0.7, bolt=bolt_at(t, c + 0.7), veil=0.3)
            s = lerp(2.5, 2.8, u)
            p.ankit(ctx, 500, 660 + 800 * s, s, t, pose="namaste", mood="cry", tear=clamp((t - c + 0.25) / 1.0), look=(0.5, 0.5), shiver=0.8, lit=0.2)
            soft(ctx, 1060, 620, 420, 600, hexc("#FFB04A"), 0.40)
            p.lamplight(ctx, 820, 720, 1400, dark=0.5)
        _film_grain(ctx, t)


class Khuli(Cued):
    HARD_CUT = True

    def beats(self, d):
        o = max(1.0, self.cue("TO", d * 0.34) - 0.05)
        return {"k": max(0.5, self.cue("KHOLI", d * 0.2)), "o": o, "w": max(o + 0.35, self.cue("YE", d * 0.55) - 0.05), "e": self.cue("JAYEGA", d * 0.85)}

    def events(self, d):
        b = self.beats(d)
        return [(b["k"], "whoosh"), (b["o"], "shimmer"), (b["w"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        near = t < b["o"]
        shade(ctx, "#0A0712", 1)
        backdrop(ctx, t, z=2.1, fx=680, dark=1.0, wind=0.3, veil=0.5)
        glow(ctx, 540, 820, 800, hexc("#FFB84A"), 0.40 if near else 0.65)
        if near:
            cut = ease_in_out(clamp((t - b["k"] + 0.15) / 0.4))
            s, hx = lerp(3.3, 3.6, clamp(t / b["o"])), 98
            draw = lambda: parchi(ctx, 540, 830, s, t, 0.015 * math.sin(t * 30) * (1 - cut), words=True, halo=0.4 + 0.5 * cut, cut=cut)
        else:
            rays(ctx, 540, 820, t, 0.85 * ease_in_out(clamp((t - b["o"]) / 0.5)))
            pop = ease_out_back(clamp((t - b["o"]) / 0.4))
            s, hx = lerp(2.2, 2.75, pop) + 0.25 * clamp((t - b["w"]) / (d - b["w"])), 158
            u = clamp((t - b["w"] + 0.1) / max(0.5, b["e"] - b["w"]))
            draw = lambda: khuli_parchi(ctx, 540, 830, s, t, u)
        for d_ in (-1, 1):
            tube(ctx, [(540 + d_ * 640, 1520), (540 + d_ * 520, 1220), (540 + d_ * (hx * s + 4), 930)], [92, 78, 56], p.ANKIT_SKIN, 22, 2)
        draw()
        for d_ in (-1, 1):
            for k in range(3):
                tube(ctx, [(540 + d_ * hx * s, 860 + 44 * k), (540 + d_ * (hx * s - 62), 852 + 44 * k)], [27, 22], p.ANKIT_SKIN, 12, 2)
        if near:
            for k in range(3):                                                                # his tears fall on the paper
                q = (t * 1.1 + k / 3) % 1
                soft(ctx, 470 + 80 * k, lerp(300, 790, q * q), 9, 14, (0.85, 0.94, 1), 0.9 * (1 - clamp(q * 8 - 7)))
        else:
            sparkle_burst(ctx, 540, 800, clamp((t - b["o"]) / 0.9), n=28, r=600)
            flash(ctx, t, b["o"], "#FFF6D0", 0.85, 0.35)
        sparks(ctx, t, 12 if near else 36, GOLD_L)
        _film_grain(ctx, t)


def two_skies(ctx, t):
    """Joy on one side, sorrow on the other, both drifting away."""
    for side, stops in ((0, ((0, "#2A8AD8"), (0.5, "#8AD0F2"), (0.75, "#FFE9A8"), (1, "#E8A04A"))), (1, ((0, "#0E1230"), (0.5, "#2E3A66"), (0.75, "#5A5A8A"), (1, "#1A1630")))):
        ctx.save()
        if side:
            ctx.move_to(620, -200)
            for k in range(41):
                y = -200 + 60 * k
                ctx.line_to(540 + 80 * math.cos(k * 0.14) + 14 * math.sin(y * 0.02 + t), y)
            ctx.line_to(1500, 2300)
            ctx.line_to(1500, -200)
            ctx.close_path()
            ctx.clip()
        g = cairo.LinearGradient(0, 0, 0, H)
        for at, c in stops:
            g.add_color_stop_rgb(at, *hexc(c)[:3])
        ctx.set_source(g)
        ctx.paint()
        if side:
            for k in range(60):
                q = (t * 1.6 + rnd(k, 1)) % 1
                x = 560 + 620 * rnd(k, 2)
                line(ctx, [(x, -60 + 2000 * q), (x + 12, 10 + 2000 * q)], hexc("#C0D6F4"), 3, 0.5)
            for k in range(5):
                cloud(ctx, 640 + 130 * k + (t * 26) % 60, 330 + 70 * rnd(k, 4), 0.9, hexc("#6A74A0"), hexc("#1A2040"), seed=k + 20)
        else:
            glow(ctx, 190, 420, 420, hexc("#FFF0A0"), 0.9)
            circle(ctx, 190, 420, 78, hexc("#FFF6C8"))
            for k in range(4):
                cloud(ctx, -60 + 170 * k + (t * 26) % 60, 620 + 80 * rnd(k, 3), 0.8, hexc("#FFFFFF"), hexc("#B8D8F0"), seed=k)
        ctx.restore()


class Jawab(Cued):
    def beats(self, d):
        return {"s": self.cue("SUKH", d * 0.25), "k": self.cue("DUKH", d * 0.42), "c": max(1.6, self.cue("DONO", d * 0.52) - 0.05)}

    def events(self, d):
        b = self.beats(d)
        return [(b["s"], "shimmer"), (b["k"], "soft_thud"), (b["c"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        c = b["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            two_skies(ctx, t)
            glow(ctx, 540, 700, 620, hexc("#FFE29A"), 0.5)
            s = lerp(1.62, 1.78, u)
            lift = 30 * math.sin(t * 2)
            m.krishna(ctx, 540, 680 + 800 * s, s, t, joints=((-146, -600), (-204, -690 + lift), (146, -600), (204, -690 - lift)), kinds=("open", "open"), mouth=0.25 + 0.25 * math.sin(t * 11))
            for d_, col, cue in ((-1, "#FFE066", b["s"]), (1, "#7AA0F0", b["k"])):            # joy in one palm, sorrow in the other
                q = ease_out_back(clamp((t - cue + 0.1) / 0.4))
                x, y = 540 + d_ * 208 * s, 680 + (800 - 790 - d_ * -lift) * s
                soft(ctx, x, y, 120 * q + 1, 120 * q + 1, hexc(col), 0.85)
                circle(ctx, x, y, max(0.1, 40 * q), hexc("#FFFBE0" if d_ < 0 else "#C8D8FF"), 0.95)
        else:
            v = clamp((t - c) / (d - c))
            u = ease_in_out(clamp(v * 1.35))
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, v), 500, 800)
            p.room(ctx, t, 1 - u, 0.0, altar=0.0)                                              # the night leaves the window
            soft(ctx, 205, 540, 620, 620, hexc("#FFD890"), 0.65 * u)
            for k in range(5):
                ctx.move_to(90 + 52 * k, 330)
                ctx.line_to(132 + 52 * k, 330)
                ctx.line_to(560 + 130 * k, 1700)
                ctx.line_to(420 + 130 * k, 1700)
                ctx.close_path()
                rgba(ctx, hexc("#FFE9A8"), 0.15 * u)
                ctx.fill()
            glow(ctx, 690, 660, 620, hexc("#FFD27A"), 0.55)
            soft(ctx, 690, 1545, 220, 30, (0, 0, 0), 0.5)
            m.krishna(ctx, 700, 1540, 1.16, t, joints=((-164, -640), (-246, -690), (124, -570), (106, -466)), look=-0.6)
            soft(ctx, 330, 1640, 250, 34, (0, 0, 0), 0.5)
            p.ankit(ctx, 340, 1640, 1.14, t, mood="sad" if u < 0.35 else "smile", tear=1 - 0.6 * u, look=(0.2, -0.4), lit=0.3, joints=((-130, -572), (-58, -600)), kind=None,
                    front=lambda cc: khuli_parchi(cc, 0, -596, 0.46, t, 1.0))
            ctx.restore()
            dv.petals(ctx, t, n=20, seed=21, a=0.8 * u)
            flash(ctx, t, c, "#FFF0C0", 0.5, 0.3)
        sparks(ctx, t, 18, GOLD_L)
        _film_grain(ctx, t)


def dost(ctx, x, y, s, t, bad=False, seed=0):
    """A friend as a dark cut-out; the bad one has burning eyes."""
    m.silhouette(ctx, lambda: p.ankit(ctx, x, y, s, t + seed, pose="stand", mood="calm"), hexc("#140E22") if not bad else hexc("#22060C"), hexc("#FFC87A") if not bad else hexc("#FF4A3A"), dx=-5, dy=-4)
    if bad:
        for d in (-1, 1):
            soft(ctx, x + d * 19 * s, y - 802 * s, 30, 20, hexc("#FF2A1A"), 0.9)
            m.smooth(ctx, [(x + d * 8 * s, y - 800 * s), (x + d * 20 * s, y - 808 * s), (x + d * 31 * s, y - 811 * s), (x + d * 20 * s, y - 798 * s)], k=0.12)
            rgba(ctx, hexc("#FFE08A"))
            ctx.fill()


class Kal(Cued):
    def beats(self, d):
        a = max(1.0, self.cue("KAUN", d * 0.45) - 0.05)
        return {"c": a, "b": max(a + 0.3, self.cue("CHHODNA", d * 0.75) - 0.1)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "shimmer"), (b["c"], "whoosh"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        c = b["c"]
        if t < c:
            u = ease_in_out(clamp(t / c))
            backdrop(ctx, t, z=1.6, fx=560, fy=640, dark=0.0, wind=0.0, veil=0.05)
            glow(ctx, 820, 560, 620, hexc("#FFD27A"), 0.6)
            m.krishna(ctx, 800, 560 + 800 * 1.45, 1.45, t, joints=((-140, -600), (-150, -700), (124, -570), (106, -466)), kinds=("open", "relaxed"), look=-0.5)
            s = lerp(1.95, 2.10, u)
            p.ankit(ctx, 330, 760 + 800 * s, s, t, pose="namaste", mood="smile", look=(0.6, -0.5), lit=0.25)
            dv.petals(ctx, t, n=16, seed=22, a=0.8)
        else:
            u = clamp((t - c) / (d - c))
            bad = t >= b["b"]
            g = cairo.LinearGradient(0, 0, 0, H)
            for at, col in ((0, "#1A1038"), (0.4, "#7A2E4A"), (0.6, "#FF9A4A"), (0.72, "#8A3A2A"), (1, "#180A10")):
                g.add_color_stop_rgb(at, *hexc(col)[:3])
            ctx.set_source(g)
            ctx.paint()
            ctx.save()
            camera(ctx, lerp(1.0, 1.12, ease_in_out(u)), 690 if bad else 540, 900)
            glow(ctx, 540, 1060, 640, hexc("#FFD08A"), 0.75)
            for k in range(5):
                cloud(ctx, 60 + 250 * k + 20 * math.sin(t * .5 + k), 420 + 90 * rnd(k, 2), 1.0, hexc("#E8866A"), hexc("#3A1A40"), seed=k + 31)
            form(ctx, [(-200, 1330), (200, 1290), (560, 1310), (900, 1285), (1300, 1330), (1300, 2100), (-200, 2100)], hexc("#4A2228"), hexc("#10060C"), (0, 1290), (0, 1900), k=0.12)
            for k, (x, s) in enumerate(((120, 0.98), (400, 1.06), (690, 1.04), (960, 0.96))):
                soft(ctx, x, 1506, 130, 20, (0, 0, 0), 0.6)
                dost(ctx, x, 1500, s, t, bad=bad and k == 2, seed=k)
            ctx.restore()
            flash(ctx, t, b["b"], "#FF5A3A", 0.4, 0.25)
        sparks(ctx, t, 18, GOLD_L)
        _film_grain(ctx, t)
        if t > d - 0.35:
            ctx.push_group()
            hook_wide(ctx, 0.0)
            hook_text(ctx, 0.0, "KRISHNA NE DI", "BAND PARCHI!", y=196)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Parchi, Naukri, Gayi, Khuli, Jawab, Kal]
SCENE_CLASSES = {"parchi": Parchi, "naukri": Naukri, "gayi": Gayi, "khuli": Khuli, "jawab": Jawab, "kal": Kal}

UPLOAD = {
    "titles": [
        "Krishna Ne Ankit Ko Band Parchi Kyun Di? | Geeta Niyam 16 #shorts",
        "Naukri Gayi... Phir Krishna Ki Parchi Khuli | Geeta Niyam 16 #shorts",
        "Krishna Ki Parchi Mein Kya Likha Tha? | Geeta Niyam 16 #shorts",
    ],
    "title": "Krishna Ne Ankit Ko Band Parchi Kyun Di? | Geeta Niyam 16 #shorts",
    "thumb_text": "BAND PARCHI",
    "queries": ["krishna geeta niyam", "sukh dukh geeta", "ye samay bhi beet jayega"],
    "description": (
        "Krishna Geeta Niyam 16: Krishna ne Ankit ko band parchi kyun di? Naukri lagne ki khushi mein use mandir mein ek parchi mili, jis par likha tha: "
        "dukh mein kholna. Agle hi din naukri chali gayi. Parchi ke andar jo likha tha, wahi Bhagavad Gita (2.14) bhi sikhati hai: "
        "sukh aur dukh mausam ki tarah aate hain aur chale jaate hain.\n\n"
        "Aaj ka niyam: khushi ho ya pareshani, ek gehri saans lein aur khud se kahein, ye samay bhi beet jayega.\n\n"
        "28 Din, 28 Geeta Niyam - Day 16. Kalpanik prerak katha: Ankit ek kalpanik kirdaar hai."
    ),
    "tags": ["geeta niyam", "krishna", "28 din 28 geeta niyam", "sukh dukh geeta", "ye samay bhi beet jayega", "naukri chali gayi", "bhagavad gita 2.14",
             "geeta gyan", "divya rahasya"],
    "hashtags": ["#Shorts", "#GeetaGyan", "#Krishna"],
    "pinned_comment": (
        "Naukri chali jaye to kya karoge: ghar par TURANT bataoge, ya NAYI MILNE KE BAAD? 🙏 Apna jawab aur wajah likho!"
    ),
}


def thumbnail(ctx):
    hook_wide(ctx, 0.4)
    hook_text(ctx, 0.0, "KRISHNA NE DI", "BAND PARCHI!", y=196)
    text(ctx, "GEETA NIYAM - DAY 16", 540, 1690, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
