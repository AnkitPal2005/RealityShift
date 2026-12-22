"""Kanha Aur Mohan, Episode 1: Topper Ne Zero Kyun Liya (~23 s, 6 scenes / 12 shots, loop).

Kalpanik prerak katha (Karm Aur Kripa pillar), flat toon kit core/toon.py (AGENTS.md #25 exception, 22 Dec 2026).
  1. hasi   - Raghav holds up a blank paper, Kanha photo on the wall -> classmates laugh, Raghav stays calm
  2. sir    - Sharma sir picks up Mohan's paper -> close-up: his eyes fill with tears
  3. likha  - sir shows the paper to the class -> close-up: "Raghav ko sab aata hai" in shaky writing
  4. raat   - night, home mandir, Mohan writes by the diya -> close-up: determined face, diya burns down
  5. mitaye - flashback: Mohan alone, the class laughs -> Raghav's hand erases his own right answers
  6. kanha  - Mohan asleep by the diya -> Bal Kanha appears and smiles, mor-pankh on the slate; loop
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
from core import toon as tn
from core.toon import INK, ell, fill_line, poly

TOPIC = "KANHA AUR MOHAN EP1 TOPPER NE JAANBOOJHKAR ZERO LIYA DOST KE LIYE"
OUTPUTS = {"edge": "kanha_mohan_01_zero_short.mp4", "files": "kanha_mohan_01_zero_short.mp4"}
FULL_BLEED = True          # every set is painted down to the bottom edge
VIGNETTE = 0.22            # bright toon look: lighter edge darkening than the shaded Shorts
MUSIC_STYLE = "puranik"
MUSIC_BPM = 82
MUSIC_VOLUME = 0.20
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Kalpanik prerak katha (fictional inspirational story) written for this channel; characters are original.",
    "Bhagavad Gita 2.47 (karm par adhikar) - Mohan learns by his own effort; Kanha appears only as a sign.",
    "Krishna-Sudama friendship (Bhagavata Purana, Skandha 10) - the friendship theme the story echoes.",
]

SPEC = [
    {"key": "hasi", "text": "", "visual": "Raghav holds up a blank test paper; the whole class laughs; Kanha photo on the wall",
     "vo": [("build", [("कान्हा के भक्त राघव ने", "KANHA KE BHAKT RAGHAV NE"), ("पेपर खाली छोड़ा,", "PAPER KHAALI CHHODA,"),
                       ("तो क्लास हंस पड़ी।", "TO CLASS HANS PADI.")], 0.04)]},
    {"key": "sir", "text": "", "visual": "Sharma sir picks up Mohan's paper; close-up of his eyes filling with tears",
     "vo": [("low", [("मोहन का पेपर देखा,", "MOHAN KA PAPER DEKHA,"), ("तो सर की आंखें", "TO SIR KI AANKHEIN"),
                     ("भर आईं।", "BHAR AAYIN.")], 0.04)]},
    {"key": "likha", "text": "", "visual": "Sir shows the paper; shaky handwriting: Raghav ko sab aata hai",
     "vo": [("awe", [("टेढ़े अक्षरों में", "TEDHE AKSHARON MEIN"), ("लिखा था,", "LIKHA THA,"),
                     ("राघव को सब आता है।", "RAGHAV KO SAB AATA HAI.")], 0.04)]},
    {"key": "raat", "text": "", "visual": "Night: Mohan writes on a slate by the diya of the home mandir, Bal Kanha murti on the shelf",
     "vo": [("low", [("मोहन रात भर", "MOHAN RAAT BHAR"), ("दीये के पास बैठा,", "DIYE KE PAAS BAITHA,"),
                     ("तो लिखना सीख गया।", "TO LIKHNA SEEKH GAYA.")], 0.04)]},
    {"key": "mitaye", "text": "", "visual": "Flashback: Mohan stands alone while the class laughs; Raghav erases his own right answers",
     "vo": [("low", [("मोहन अकेला", "MOHAN AKELA"), ("फेल ना हो,", "FAIL NA HO,"), ("इसलिए राघव ने", "ISLIYE RAGHAV NE"),
                     ("सही जवाब मिटा दिए।", "SAHI JAWAAB MITA DIYE.")], 0.04)]},
    {"key": "kanha", "text": "", "visual": "Mohan asleep by the diya; Bal Kanha appears, smiles and leaves a mor-pankh on the slate",
     "vo": [("awe", [("जिस दीये के पास", "JIS DIYE KE PAAS"), ("मोहन पढ़ता रहा,", "MOHAN PADHTA RAHA,"),
                     ("वहीं कान्हा", "WAHIN KANHA"), ("मुस्कुरा उठे।", "MUSKURA UTHE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({w: hexc("#E3261E") for w in (
    "KANHA", "KHAALI", "HANS", "AANKHEIN", "AKSHARON", "SAB", "RAAT", "SEEKH", "AKELA", "MITA", "MUSKURA")})

HOOK = ["TOPPER", "NE", "ZERO", "KYUN", "LIYA?"]
CAP_Y_TOON = 1330


# ============================================================ subtitles: torn paper label, one red keyword

def toon_caption(ctx, sc, tl, hot):
    cur = None
    for start, cap in sc["captions"]:
        if tl >= start - 0.03:
            cur = (start, cap)
    if cur is None:
        return
    start, cap = cur
    words = [w.strip(",.?!") for w in cap.split(" ")]
    red = {w for w in words if w in hot}
    ctx.select_font_face("Impact")
    size = 76
    ctx.set_font_size(size)
    tw = sum(ctx.text_extents(w).x_advance for w in words) + size * 0.28 * (len(words) - 1)
    size = min(size, size * 900 / (tw + size * 0.8))
    pop = ease_out_back(clamp((tl - start + 0.03) / 0.2))
    ctx.save()
    ctx.translate(540, CAP_Y_TOON)
    ctx.scale(max(0.01, pop), max(0.01, pop))
    tn.paper_label(ctx, 0, 0, words, red=red, size=size, rot=-0.015 + 0.03 * rnd(len(cap), 3), seed=len(cap))
    ctx.restore()


CAPTION_FN = toon_caption


def hook_label(ctx, t, hold=2.6):
    a = 1.0 - clamp((t - hold) / 0.25)
    if a <= 0:
        return
    ctx.push_group()
    tn.paper_label(ctx, 540, 330, HOOK, red=("ZERO",), size=74, bg=hexc("#FFD93B"), rot=-0.03, seed=5)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


# ============================================================ camera + small helpers

def camera(ctx, z, fx=540, fy=900, sx=540, sy=900):
    ctx.translate(sx, sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def bob(t, k=0.0, amp=5.0, sp=3.0):
    return amp * math.sin(t * sp + k)


def hand_font(ctx, size):
    ctx.select_font_face("Ink Free", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)


def tick(ctx, x, y, s=1.0, c=hexc("#D9261E")):
    ctx.move_to(x, y)
    ctx.line_to(x + 14 * s, y + 16 * s)
    ctx.line_to(x + 40 * s, y - 22 * s)
    ctx.set_source_rgb(*c)
    ctx.set_line_width(7 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def kanha_frame(ctx, x, y, s=1.0, shine=0.0):
    """Framed Bal Kanha picture with a marigold string (Bhagwan in every class scene)."""
    if shine > 0:
        glow(ctx, x, y, 200 * s, hexc("#FFE08A"), 0.6 * shine)
    w, h = 170 * s, 210 * s
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    fill_line(ctx, hexc("#C98A2E"), 10 * s)
    ctx.rectangle(x - w / 2 + 18 * s, y - h / 2 + 18 * s, w - 36 * s, h - 36 * s)
    ctx.set_source_rgb(*hexc("#FFE9B0"))
    ctx.fill()
    ctx.save()
    ctx.rectangle(x - w / 2 + 18 * s, y - h / 2 + 18 * s, w - 36 * s, h - 36 * s)
    ctx.clip()
    tn.bal_kanha(ctx, x, y + 260 * s, 0.33 * s, mood="proud", flute=True, glow=0.6)
    ctx.restore()
    for i in range(3):
        ell(ctx, x - w / 2 + 18 * s + i * 67 * s, y - h / 2 - 6 * s, 14 * s, 14 * s)
        fill_line(ctx, hexc("#F29A1E"), 3)


def desk(ctx, x, y, w=330, c="#B0703A"):
    poly(ctx, [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 36), (x - w / 2, y + 36)], hexc(c))
    for lx in (x - w / 2 + 20, x + w / 2 - 42):
        ctx.rectangle(lx, y + 36, 22, 150)
        fill_line(ctx, shade(hexc(c), 0.78), 6)


def paper(ctx, x, y, w, h, rot=0.0, lines=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.rectangle(-w / 2, -h / 2, w, h)
    fill_line(ctx, hexc("#FFFDF4"), 5)
    if lines:
        for k in range(1, int(h / 34)):
            ctx.move_to(-w / 2 + 8, -h / 2 + k * 34)
            ctx.line_to(w / 2 - 8, -h / 2 + k * 34)
            ctx.set_source_rgba(0.45, 0.65, 0.9, 0.5)
            ctx.set_line_width(2)
            ctx.stroke()
        ctx.move_to(-w / 2 + 40, -h / 2)
        ctx.line_to(-w / 2 + 40, h / 2)
        ctx.set_source_rgba(0.9, 0.3, 0.3, 0.6)
        ctx.stroke()
    ctx.restore()


def sepia(ctx, a=1.0):
    """Flashback look: desaturate, then warm."""
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_HSL_SATURATION)
    ctx.set_source_rgba(0.5, 0.5, 0.5, 0.85 * a)
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_MULTIPLY)
    ctx.set_source_rgba(1.0, 0.86, 0.66, a)
    ctx.paint()
    ctx.restore()


def petals(ctx, t, n=18, seed=2, a=1.0):
    for i in range(n):
        q = (t * (0.12 + 0.08 * rnd(i, seed)) + rnd(i, seed + 1)) % 1
        x = rnd(i, seed + 2) * W + 40 * math.sin(t * 1.5 + i)
        y = -40 + q * (H * 0.75)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(t * 2 + i)
        ell(ctx, 0, 0, 12, 7)
        ctx.set_source_rgba(*hexc("#F29A1E" if i % 2 else "#FFD15C"), a * math.sin(math.pi * q))
        ctx.fill()
        ctx.restore()


# ============================================================ sets (painted to the bottom edge)

def classroom(ctx, t, board=True, photo_shine=0.0):
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.set_source_rgb(*hexc("#CFE3D2"))
    ctx.fill()
    for i in range(6):                                   # faint wall stripes
        ctx.rectangle(-200 + i * 260, 0, 130, 1000)
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.fill()
    ctx.rectangle(-200, 980, W + 400, 260)               # dado
    ctx.set_source_rgb(*hexc("#E8B86A"))
    ctx.fill()
    ctx.rectangle(-200, 1240, W + 400, H)                # floor to the bottom edge
    ctx.set_source_rgb(*hexc("#B98B5E"))
    ctx.fill()
    for i in range(12):
        ctx.move_to(-200, 1300 + i * 60)
        ctx.line_to(W + 200, 1300 + i * 60)
        ctx.set_source_rgba(0.4, 0.25, 0.1, 0.22)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(860, 560, 170, 300)                    # window with a tree outside
    fill_line(ctx, hexc("#BFE6FA"), 9)
    ell(ctx, 945, 700, 70, 80)
    ctx.set_source_rgb(*hexc("#7CC36B"))
    ctx.fill()
    ctx.move_to(945, 560)
    ctx.line_to(945, 860)
    ctx.move_to(860, 710)
    ctx.line_to(1030, 710)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(7)
    ctx.stroke()
    if board:
        ctx.rectangle(80, 470, 520, 330)
        fill_line(ctx, hexc("#2F5A44"), 12)
        hand_font(ctx, 46)
        ctx.set_source_rgba(1, 1, 1, 0.85)
        for i, s in enumerate(["UNIT TEST", "1) 12 x 4 = ?", "2) 81 / 9 = ?"]):
            ctx.move_to(120, 545 + i * 72)
            ctx.show_text(s)
    kanha_frame(ctx, 720, 610, 0.9, shine=photo_shine)
    ctx.arc(430, 380, 50, 0, 2 * math.pi)                # clock
    fill_line(ctx, (1, 1, 1), 8)
    ctx.move_to(430, 380)
    ctx.line_to(430 + 30 * math.sin(t * 0.4), 380 - 30 * math.cos(t * 0.4))
    ctx.move_to(430, 380)
    ctx.line_to(452, 392)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(6)
    ctx.stroke()


def diya(ctx, x, y, s=1.0, t=0.0, burn=1.0):
    glow(ctx, x, y - 40 * s, 260 * s * (0.8 + 0.2 * burn), hexc("#FFB347"), 0.55)
    ctx.move_to(x - 46 * s, y - 14 * s)
    ctx.curve_to(x - 40 * s, y + 22 * s, x + 40 * s, y + 22 * s, x + 46 * s, y - 14 * s)
    ctx.close_path()
    fill_line(ctx, hexc("#C0602A"), 5 * s)
    f = (0.6 + 0.4 * burn) * (1 + 0.12 * math.sin(t * 13))
    ctx.move_to(x, y - 14 * s)
    ctx.curve_to(x - 16 * s, y - 34 * s * f, x - 4 * s, y - 60 * s * f, x, y - 74 * s * f)
    ctx.curve_to(x + 4 * s, y - 60 * s * f, x + 16 * s, y - 34 * s * f, x, y - 14 * s)
    ctx.set_source_rgb(*hexc("#FFD15C"))
    ctx.fill()


def night_room(ctx, t, burn=1.0, kanha_glow=0.4):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc("#1E2556"))
    g.add_color_stop_rgb(0.6, *hexc("#2E3A78"))
    g.add_color_stop_rgb(1, *hexc("#1A1E44"))
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.set_source(g)
    ctx.fill()
    ctx.rectangle(110, 380, 260, 300)                    # window, moon, stars
    fill_line(ctx, hexc("#0E1338"), 9)
    ell(ctx, 290, 450, 34, 34)
    ctx.set_source_rgb(*hexc("#FFF4C8"))
    ctx.fill()
    for i in range(7):
        circle(ctx, 130 + 220 * rnd(i, 1), 400 + 260 * rnd(i, 2), 3 + 2 * rnd(i, 3), (1, 1, 1),
               0.5 + 0.5 * math.sin(t * 3 + i))
    for i, (x, y) in enumerate([(470, 420), (600, 470), (520, 560), (650, 600)]):   # practice sheets on the wall
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(-0.1 + 0.2 * rnd(i, 4))
        ctx.rectangle(-48, -58, 96, 116)
        fill_line(ctx, hexc("#F7EFD9"), 4)
        ctx.move_to(-26, -20)
        ctx.curve_to(-10, -40, 10, 10, 24, -18)
        ctx.set_source_rgb(*INK)
        ctx.set_line_width(4)
        ctx.stroke()
        if i < 3:                                        # the early tries are crossed out
            ctx.move_to(-34, -36)
            ctx.line_to(34, 30)
            ctx.move_to(34, -36)
            ctx.line_to(-34, 30)
            ctx.set_source_rgb(*hexc("#D9261E"))
            ctx.set_line_width(6)
            ctx.stroke()
        ctx.restore()
    ctx.rectangle(-200, 1180, W + 400, H)                # floor + mat
    ctx.set_source_rgb(*hexc("#3A2A40"))
    ctx.fill()
    ctx.rectangle(60, 1320, 960, 420)
    ctx.set_source_rgb(*hexc("#6E3B4E"))
    ctx.fill()
    for i in range(8):
        ctx.rectangle(60, 1340 + i * 50, 960, 10)
        ctx.set_source_rgba(1, 0.85, 0.6, 0.18)
        ctx.fill()
    # home mandir shelf: Bal Kanha murti + diya
    ctx.rectangle(730, 820, 290, 30)
    fill_line(ctx, hexc("#8A5428"), 6)
    ctx.rectangle(760, 770, 230, 52)
    fill_line(ctx, hexc("#C8302E"), 5)
    tn.bal_kanha(ctx, 875, 770, 0.33, mood="proud", flute=True, glow=kanha_glow)
    diya(ctx, 800, 815, 0.7, t, burn)


def chowki(ctx, x, y, w=560, front=0):
    """Low study table; front > 0 adds a cloth panel that hides the legs of whoever sits behind it."""
    poly(ctx, [(x - w / 2, y), (x + w / 2, y), (x + w / 2 - 20, y + 46), (x - w / 2 + 20, y + 46)], hexc("#9A6234"))
    if front:
        poly(ctx, [(x - w / 2 + 20, y + 46), (x + w / 2 - 20, y + 46), (x + w / 2 - 6, y + 46 + front),
                   (x - w / 2 + 6, y + 46 + front)], hexc("#C8302E"))
        for k in range(5):
            ell(ctx, x - w / 2 + 70 + k * (w - 140) / 4, y + 46 + front * 0.55, 16, 16)
            fill_line(ctx, hexc("#F2B532"), 3)
        return
    for lx in (x - w / 2 + 30, x + w / 2 - 66):
        ctx.rectangle(lx, y + 46, 36, 120)
        fill_line(ctx, hexc("#7A4A24"), 6)


def slate(ctx, x, y, u=1.0, t=0.0, rot=-0.05, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.rectangle(-150, -46, 300, 92)
    fill_line(ctx, hexc("#B07A3E"), 6)
    ctx.rectangle(-134, -34, 268, 68)
    ctx.set_source_rgb(*hexc("#2B3036"))
    ctx.fill()
    hand_font(ctx, 40)
    s = "RAGHAV"
    ctx.set_source_rgba(1, 1, 1, 0.9)
    ctx.move_to(-110, 14)
    ctx.show_text(s[:max(0, min(len(s), int(u * len(s) + 0.5)))])
    ctx.restore()


# ============================================================ scenes

class Hasi(Cued):
    def beats(self, d):
        return {"l": max(1.4, self.cue("TO CLASS", d * 0.62) - 0.05)}

    def events(self, d):
        return [(0.05, "pop"), (self.beats(d)["l"], "dingdong")]

    def draw(self, ctx, t, d):
        lb = self.beats(d)["l"]
        if t < lb:                                        # wide: blank paper held high
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(clamp(t / lb))), 540, 1000, 540, 1000)
            classroom(ctx, t, photo_shine=0.5 + 0.3 * math.sin(t * 3))
            desk(ctx, 260, 1080)
            desk(ctx, 820, 1080)
            for i, (x, k) in enumerate([(150, 0), (930, 1)]):
                tn.classmate(ctx, x, 1250, 0.52, kind=k, mood="shock")
            tn.raghav(ctx, 540, 1250 + bob(t, amp=3), 0.86, mood="proud", arms=("hold", "up"))
            paper(ctx, 640, 640 + bob(t, amp=3), 210, 270, rot=0.06)
            hand_font(ctx, 44)
            ctx.set_source_rgb(*hexc("#D9261E"))
            ctx.move_to(590, 600)
            ctx.show_text("0 / 20")
            ctx.new_path()
            ctx.restore()
        else:                                             # the class laughs around calm Raghav
            u = t - lb
            ctx.save()
            camera(ctx, lerp(1.25, 1.18, ease_in_out(clamp(u / (d - lb)))), 540, 1000, 540, 1000)
            classroom(ctx, t, board=True)
            tn.raghav(ctx, 540, 1250, 0.8, mood="proud", arms=("down", "down"), look=(0.4, 0))
            for i, (x, k, fl) in enumerate([(170, 0, False), (330, 1, False), (760, 2, True), (920, 3, True)]):
                jump = abs(math.sin(t * 9 + i)) * 16
                tn.classmate(ctx, x, 1330 - jump, 0.62, kind=k, mood="happy_closed",
                             arms=("down", "up") if i % 2 else ("chest", "down"), flip=fl)
            ctx.restore()
        hook_label(ctx, t)


class Sir(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("TO SIR", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.3, "soft_thud"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        if t < c:                                         # sir lifts Mohan's paper off the desk
            u = ease_in_out(clamp(t / 0.9))
            ctx.save()
            camera(ctx, lerp(1.05, 1.12, ease_in_out(clamp(t / c))), 540, 1000, 540, 1000)
            classroom(ctx, t, photo_shine=0.3)
            desk(ctx, 330, 1100, w=380)
            tn.mohan(ctx, 250, 1290, 0.72, mood="sad", arms=("chest", "down"), look=(0.6, -0.2))
            tn.sharma_sir(ctx, 720, 1290 + bob(t, amp=2), 0.86, mood="calm", arms=("hold", "hold"), look=(-0.4, 0.4),
                          flip=True)
            paper(ctx, lerp(420, 700, u), lerp(1090, 760, u), 170, 220, rot=lerp(0.3, -0.05, u))
            ctx.restore()
        else:                                             # close-up: his eyes fill with tears
            u = clamp((t - c) / (d - c))
            classroom(ctx, t, board=False)
            ctx.rectangle(-200, -200, W + 400, H + 400)
            ctx.set_source_rgba(0.95, 0.9, 0.8, 0.35)
            ctx.fill()
            tn.sir_head(ctx, 540, 820, lerp(2.5, 2.7, ease_in_out(u)), mood="moved" if u > 0.25 else "sad",
                        look=(0, 0.6))
            paper(ctx, 540, 1700, 760, 420, rot=-0.03)


class Likha(Cued):
    def beats(self, d):
        return {"r": max(1.1, self.cue("RAGHAV KO", d * 0.5) - 0.25)}

    def events(self, d):
        return [(0.1, "whoosh"), (self.beats(d)["r"] + 0.2, "ghanti")]

    def draw(self, ctx, t, d):
        r = self.beats(d)["r"]
        if t < r:                                         # sir turns the paper to the class
            ctx.save()
            camera(ctx, lerp(1.0, 1.1, ease_in_out(clamp(t / r))), 540, 1000, 540, 1000)
            classroom(ctx, t, photo_shine=0.6)
            tn.sharma_sir(ctx, 540, 1250, 0.82, mood="moved", arms=("hold", "hold"))
            paper(ctx, 540, 1010, 280, 330)
            hand_font(ctx, 40)
            ctx.set_source_rgb(*hexc("#2B3A8A"))
            ctx.move_to(425, 990)
            ctx.show_text("Raghav ko...")
            tn.raghav(ctx, 170, 1360, 0.6, mood="shock", arms=("down", "down"), look=(0.7, -0.4))
            tn.mohan(ctx, 920, 1360, 0.52, mood="sad", arms=("chest", "down"), flip=True)
            ctx.restore()
        else:                                             # close-up: the shaky words write themselves
            u = clamp((t - r) / max(0.8, (d - r) * 0.75))
            ctx.rectangle(-200, -200, W + 400, H + 400)
            ctx.set_source_rgb(*hexc("#E9DCC0"))
            ctx.fill()
            ctx.save()
            camera(ctx, lerp(1.0, 1.06, ease_in_out(clamp((t - r) / (d - r)))), 540, 820, 540, 820)
            paper(ctx, 540, 820, 900, 1100, rot=-0.02)
            for k, (x, y) in enumerate([(220, 420), (520, 440)]):   # crossed-out first tries
                hand_font(ctx, 52)
                ctx.set_source_rgba(0.2, 0.25, 0.5, 0.55)
                ctx.move_to(x, y)
                ctx.show_text("Rgh" if k == 0 else "Ragav")
                ctx.move_to(x - 10, y - 16)
                ctx.line_to(x + 160, y - 22)
                ctx.set_source_rgb(*hexc("#D9261E"))
                ctx.set_line_width(5)
                ctx.stroke()
            for row, (s, y, rot) in enumerate([("Raghav ko", 700, -0.04), ("sab aata hai", 860, 0.03)]):
                q = clamp(u * 2 - row)
                ctx.save()
                ctx.translate(200, y)
                ctx.rotate(rot)
                hand_font(ctx, 116)
                ctx.rectangle(-20, -130, (ctx.text_extents(s).x_advance + 40) * q, 190)
                ctx.clip()
                for j, ch in enumerate(s):               # each letter a little crooked
                    ctx.save()
                    ctx.translate(sum(ctx.text_extents(c2).x_advance for c2 in s[:j]), 10 * math.sin(j * 1.7 + row))
                    ctx.rotate(0.06 * math.sin(j * 2.3))
                    ctx.move_to(0, 0)
                    ctx.set_source_rgb(*hexc("#22307A"))
                    ctx.show_text(ch)
                    ctx.restore()
                ctx.restore()
            if u > 0.9:                                   # a tiny flute doodle in the corner
                a = clamp((u - 0.9) / 0.1)
                ctx.save()
                ctx.translate(760, 1170)
                ctx.rotate(-0.3)
                ctx.rectangle(-80, -8, 160, 16)
                ctx.set_source_rgba(*hexc("#22307A"), a)
                ctx.set_line_width(4)
                ctx.stroke()
                ctx.restore()
                tn.mor_pankh(ctx, 860, 1220, 0.5 * a + 0.001, 0.5)
            ctx.restore()


class Raat(Cued):
    def beats(self, d):
        return {"c": max(1.2, self.cue("TO LIKHNA", d * 0.6) - 0.05)}

    def events(self, d):
        return [(0.1, "tick"), (0.6, "tock"), (self.beats(d)["c"], "shimmer")]

    def draw(self, ctx, t, d):
        c = self.beats(d)["c"]
        burn = 1.0 - 0.5 * clamp(t / d)                   # the diya burns down through the night
        if t < c:                                         # wide: the room, the mandir, Mohan at the chowki
            ctx.save()
            camera(ctx, lerp(1.0, 1.08, ease_in_out(clamp(t / c))), 600, 1000, 540, 1000)
            night_room(ctx, t, burn)
            tn.mohan(ctx, 470, 1440 + bob(t, amp=2, sp=1.5), 0.86, mood="sad", arms=("write", "write"), look=(0.3, 0.8))
            chowki(ctx, 470, 1120, front=330)
            slate(ctx, 470, 1100, u=clamp(t / c) * 0.5, t=t)
            ctx.restore()
        else:                                             # close-up: lit by the diya, he gets it right
            u = clamp((t - c) / (d - c))
            night_room(ctx, t, burn, kanha_glow=0.6)
            ctx.rectangle(-200, -200, W + 400, H + 400)
            ctx.set_source_rgba(0.08, 0.06, 0.2, 0.45)
            ctx.fill()
            glow(ctx, 760, 900, 700, hexc("#FFB347"), 0.35)
            tn.mohan_head(ctx, 480, 760, 2.3, mood="happy" if u > 0.55 else "angry", look=(0.2, 0.9))
            slate(ctx, 500, 1620, u=0.5 + 0.5 * u, t=t, rot=0.02, s=1.7)
            if u > 0.55:
                tick(ctx, 790, 1600, 1.6, hexc("#7CE07C"))


class Mitaye(Cued):
    def beats(self, d):
        return {"e": max(1.3, self.cue("ISLIYE", d * 0.5) - 0.05)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["e"] + 0.3, "pick")]

    def draw(self, ctx, t, d):
        e = self.beats(d)["e"]
        if t < e:                                         # flashback: Mohan alone, the class laughs
            ctx.save()
            camera(ctx, lerp(1.06, 1.14, ease_in_out(clamp(t / e))), 540, 1000, 540, 1000)
            classroom(ctx, t, photo_shine=0.2)
            tn.mohan(ctx, 760, 1260, 0.74, mood="cry", arms=("chest", "down"), flip=True)
            for i, (x, k) in enumerate([(150, 1), (300, 2), (450, 3)]):
                tn.classmate(ctx, x, 1360 - abs(math.sin(t * 9 + i)) * 12, 0.56, kind=k, mood="happy_closed",
                             arms=("up", "down"))
            ctx.restore()
            sepia(ctx)
        else:                                             # close-up: Raghav's hand erases his right answers
            u = clamp((t - e) / max(0.8, (d - e) * 0.8))
            classroom(ctx, t, board=False)
            ctx.rectangle(-200, -200, W + 400, H + 400)
            ctx.set_source_rgba(0.95, 0.9, 0.8, 0.3)
            ctx.fill()
            paper(ctx, 540, 860, 860, 760, rot=0.02)
            rows = ["12 x 4 = 48", "81 / 9 = 9", "7 x 8 = 56"]
            for i, s in enumerate(rows):
                y = 640 + i * 200
                hand_font(ctx, 84)
                ctx.set_source_rgb(*hexc("#22307A"))
                ctx.move_to(220, y)
                ctx.show_text(s)
                tick(ctx, 760, y - 30, 1.4)
                q = clamp(u * 3 - i)                       # eraser wipes row by row
                if q > 0:
                    ctx.rectangle(200, y - 90, 680 * q, 120)
                    ctx.set_source_rgb(*hexc("#FFFDF4"))
                    ctx.fill()
                    ctx.rectangle(200, y - 90, 680 * q, 120)
                    ctx.set_source_rgba(0.6, 0.55, 0.5, 0.15)
                    ctx.fill()
            row = min(2, int(u * 3))
            q = clamp(u * 3 - row)
            ex, ey = 220 + 660 * q, 600 + row * 200 + 14 * math.sin(t * 30)
            tn.limb(ctx, [(ex + 140, ey + 520), (ex + 60, ey + 180), (ex + 10, ey + 40)], tn.RAGHAV_SKIN, 70)
            ctx.save()
            ctx.translate(ex, ey)
            ctx.rotate(-0.25)
            ctx.rectangle(-60, -36, 120, 72)
            fill_line(ctx, hexc("#F28BA8"), 6)
            ctx.rectangle(-60, 0, 120, 36)
            fill_line(ctx, hexc("#4A7FD8"), 6)
            ctx.restore()
            ell(ctx, ex + 20, ey + 60, 46, 46)
            fill_line(ctx, tn.RAGHAV_SKIN)
            ctx.move_to(ex + 34, ey + 98)                   # red thread on his wrist
            ctx.line_to(ex + 84, ey + 128)
            ctx.set_source_rgb(*hexc("#D4202A"))
            ctx.set_line_width(12)
            ctx.stroke()
            sepia(ctx)


class Kanha(Cued):
    def beats(self, d):
        return {"k": max(1.3, self.cue("WAHIN", d * 0.55) - 0.1)}

    def events(self, d):
        return [(self.beats(d)["k"], "shimmer"), (self.beats(d)["k"] + 0.5, "ghanti")]

    def draw(self, ctx, t, d):
        k = self.beats(d)["k"]
        if t < k:                                         # Mohan asleep on the chowki by the diya
            ctx.save()
            camera(ctx, lerp(1.1, 1.2, ease_in_out(clamp(t / k))), 620, 1150, 540, 1000)
            night_room(ctx, t, 0.5)
            poly(ctx, [(330, 1300), (520, 1300), (540, 1170), (360, 1150)], hexc("#9AD6F5"))   # his back over the chowki
            chowki(ctx, 470, 1300)
            slate(ctx, 560, 1272, u=1.0, t=t)
            tn.mohan_head(ctx, 420, 1210, 0.62, mood="happy_closed", rot=-1.2)
            for i in range(3):                            # zzz
                q = (t * 0.6 + i / 3) % 1
                hand_font(ctx, 30 + 16 * q)
                ctx.set_source_rgba(1, 1, 1, math.sin(math.pi * q))
                ctx.move_to(300 - 40 * q, 1100 - 160 * q)
                ctx.show_text("z")
            ctx.restore()
        else:                                             # Bal Kanha appears beside the diya and smiles
            u = clamp((t - k) / (d - k))
            a = ease_in_out(clamp((t - k) / 0.6))
            ctx.save()
            camera(ctx, lerp(1.05, 1.12, ease_in_out(u)), 600, 1150, 540, 1000)
            night_room(ctx, t, 0.5, kanha_glow=1.0)
            glow(ctx, 760, 900, 800, hexc("#FFE08A"), 0.45 * a)
            poly(ctx, [(330, 1300), (520, 1300), (540, 1170), (360, 1150)], hexc("#9AD6F5"))
            chowki(ctx, 470, 1300)
            slate(ctx, 560, 1272, u=1.0, t=t)
            tn.mohan_head(ctx, 420, 1210, 0.62, mood="happy_closed", rot=-1.2)
            ctx.push_group()
            tn.bal_kanha(ctx, 790, 1300, 0.86, mood="happy_closed" if u > 0.35 else "proud", flute=False, glow=1.0)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
            tn.mor_pankh(ctx, 660, 1290, 0.6 * ease_out_back(clamp((t - k - 0.6) / 0.5)) + 0.001, -1.15)
            ctx.restore()
            petals(ctx, t, n=20, a=a)
        if t > d - 0.35:                                  # loop: fade into the hook frame
            ctx.push_group()
            Hasi().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Hasi, Sir, Likha, Raat, Mitaye, Kanha]
SCENE_CLASSES = {"hasi": Hasi, "sir": Sir, "likha": Likha, "raat": Raat, "mitaye": Mitaye, "kanha": Kanha}

UPLOAD = {
    "titles": [
        "Kanha Ke Bhakt Ne Zero Kyun Liya? Dost Ke Liye #shorts",
        "Topper Ne Paper Khaali Chhoda... Phir Kanha Muskuraye #shorts",
        "Dost Ke Liye Sahi Jawab Mita Diye... Phir Kanha Ne Dekha #shorts",
    ],
    "thumb_text": "ZERO KYUN LIYA?",
    "queries": ["kanha ke bhakt", "zero kyun liya", "dost ke liye"],
    "description": (
        "Kanha ke bhakt ne zero kyun liya? Dost ke liye. Kanha ki kahani, dosti ki kahani.\n"
        "Raghav class ka topper tha, phir bhi usne paper khaali kyun chhoda? Jab Sharma sir ne uske dost "
        "Mohan ka paper dekha, to unki aankhein bhar aayin. Mohan ne raat bhar mandir ke diye ke paas baithkar likhna "
        "seekha tha. Aur us raat diye ke paas Kanha muskura uthe.\n\n"
        "Kanha Aur Mohan - Episode 1. Kalpanik prerak katha (fictional inspirational story): mehnat Mohan ki, kripa Kanha ki.\n\n"
        "Aap Raghav ki jagah hote to kya karte: dost ke saath zero, ya apne poore number?"
    ),
    "tags": [
        "kanha ki kahani", "krishna kahani", "dosti ki kahani", "kanha aur mohan", "bal krishna", "prerak katha",
        "hindi kahani", "moral story hindi", "divya rahasya",
    ],
    "hashtags": ["#Shorts", "#Kanha", "#Dosti"],
    "pinned_comment": (
        "Raghav ne dost ke liye apne SAHI jawab mita diye. Sahi kiya ya galat? DOSTI pehle ya RESULT? "
        "Apna jawab likho, Episode 2 isi se banega 🙏 Jai Shri Krishna"
    ),
}


def thumbnail(ctx):
    """Cover: sir holds up the paper, Raghav in shock, Kanha photo glowing (final thumb comes from the image model)."""
    classroom(ctx, 0.0, board=False, photo_shine=1.0)
    tn.sharma_sir(ctx, 600, 1500, 1.0, mood="moved", arms=("hold", "hold"))
    paper(ctx, 600, 1090, 440, 400, rot=0.03)
    hand_font(ctx, 68)
    ctx.set_source_rgb(*hexc("#22307A"))
    for i, s in enumerate(["Raghav ko", "sab aata hai"]):
        ctx.move_to(410, 1070 + i * 92)
        ctx.show_text(s)
    ctx.new_path()
    tn.raghav_head(ctx, 230, 1380, 1.4, mood="shock", look=(0.8, -0.6))
    tn.paper_label(ctx, 540, 300, HOOK, red=("ZERO",), size=92, bg=hexc("#FFD93B"), rot=-0.03, seed=5)
