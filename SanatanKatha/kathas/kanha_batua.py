"""Kanha Ka Batua (Jab Bhagwan Bhes Badal Ke Aaye): a poor boy has no money for his mother's medicine, yet he
returns a wallet full of cash; at the address written inside an old baba is waiting, asks why he did not keep it
("Kanha dekh rahe hain"), smiles and puts maa's medicine in his fist - the boy turns, and in the baba's place Kanha
is playing the flute (~22 s, 5 scenes, loop ending, no spoken CTA). Kalpanik prerak katha.

Usage (from SanatanKatha/):
  python make.py kanha_batua --preview
  python make.py kanha_batua --kiki-split --check-voice
  python make.py kanha_batua --engine files
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core import engine, katha, upload_kit  # noqa: F401
from core.katha import *  # noqa: F401,F403
import core.devta as dv
from core.devta import smooth, ink, ell, limb, hand, eye, place, group, shade, sheen  # noqa: F401

from kathas.daadi_morpankh import boy, papa, GOLDEN, FEET
from kathas.maa_kangan import kanha_photo, flute_notes
from kathas.kanha_chai import morpankh
from kathas.beti_fees import cash, NOTE_COLS
from kathas.eklavya_krishna import sparkle_burst

TOPIC = "BHES BADAL KANHA KA BATUA DAWA KE PAISE NAHI BHARA BATUA LAUTAYA BUDHE BABA BANSURI"
OUTPUTS = {"edge": "kanha_batua_short.mp4"}
MUSIC_STYLE = "ambient"   # tender devotional; ram_pathar tension 104
MUSIC_BPM = 66            # >= 6 BPM away from every recent katha
MUSIC_VOLUME = 0.11
TAIL_PAD = 0.22           # same breath settings as papa_se_lada (27 Nov)
MAX_GAP = 0.25
SCENE_WHOOSH = False
SFX_SCALE = 0.5

BS = 0.72                 # the boy
BB = 0.72                 # the old baba (Kanha in disguise)
KS = 0.74                 # Kanha's true form
BABA_SKIN = hexc("#A8785A")
BABA_WHITE = hexc("#F1EEE6")
SHAWL = hexc("#3E4E86")    # indigo shawl (a quiet hint of Kanha's colour)
PAGDI = hexc("#F2B829")    # pitambar-yellow turban
SOURCES = [
    "Original fictional story (Kalpanik prerak katha) - no scripture or real-event claim; labelled in the description.",
    "Bhagwan testing a devotee in disguise is a common bhakti folk motif; Shri Krishna's form (mor-pankh, flute, "
    "pitambar) follows common iconography.",
]


def cam_begin(ctx, cx, cy, zoom, tx=W / 2, ty=H * 0.55):
    ctx.save()
    ctx.translate(tx, ty)
    ctx.scale(zoom, zoom)
    ctx.translate(-cx, -cy)


def cam_end(ctx):
    ctx.restore()


# =============================================================================
# Props
# =============================================================================
def batua(ctx, x, y, s=1.0, ang=0.0, notes=1.0, glow_a=0.0, a=1.0):
    """Fat brown leather wallet with notes sticking out (no text)."""
    if glow_a > 0:
        glow(ctx, x, y, 150 * s, GOLDEN, 0.55 * glow_a)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    for k in range(4):
        if notes <= 0:
            break
        cash(ctx, -24 + 16 * k, -34 - 10 * k * notes, -0.25 + 0.17 * k, 0.75, NOTE_COLS[k], a)
    rrect(ctx, -70, -40, 140, 84, 10)
    rgba(ctx, hexc("#6A3E22"), a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#3A2012"), a)
    ctx.set_line_width(4)
    ctx.stroke()
    line(ctx, [(-62, -30), (62, -30)], hexc("#8A5A34"), 3, a)
    rrect(ctx, 30, -10, 46, 28, 6)                           # clasp
    rgba(ctx, hexc("#4A2A16"), a)
    ctx.fill()
    circle(ctx, 60, 4, 5, hexc("#D8B060"), a)
    ctx.restore()


def dawa(ctx, x, y, s=1.0, glow_a=0.0, a=1.0):
    """Medicine box + tablet strip (green plus sign, no text)."""
    if glow_a > 0:
        glow(ctx, x, y, 140 * s, GOLDEN, 0.6 * glow_a)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -54, -36, 108, 72, 6)
    rgba(ctx, hexc("#F4F6F8"), a)
    ctx.fill_preserve()
    rgba(ctx, hexc("#8A9AA8"), a)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-30, -8, 24, 8)
    ctx.rectangle(-22, -16, 8, 24)
    rgba(ctx, hexc("#1EA05A"), a)
    ctx.fill()
    rrect(ctx, 4, -24, 40, 48, 4)
    rgba(ctx, hexc("#C8D0D8"), a)
    ctx.fill()
    for i in range(2):
        for j in range(3):
            circle(ctx, 16 + 16 * i, -14 + 14 * j, 5, hexc("#F2F4F6"), a)
    ctx.restore()


def parcha(ctx, x, y, ang=0.0, s=1.0):
    """Doctor's prescription slip (lines only)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -46, -60, 92, 120, 4)
    ink(ctx, hexc("#F8F6EE"), 2)
    for k in range(5):
        line(ctx, [(-34, -40 + 20 * k), (30 - 14 * (k % 2), -40 + 20 * k)], hexc("#5A7AA8"), 3, 0.8)
    ctx.restore()


def chemist_bg(ctx, t):
    """Late-evening chemist shop: teal walls, shelves of boxes, glowing green plus sign, Kanha's picture."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#0E2A30"), (0.5, "#1E4A50"), (1.0, "#0A1C20")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()
    for r in range(4):                                       # shelves
        yy = 360 + 150 * r
        line(ctx, [(-100, yy), (W + 100, yy)], hexc("#C8B08A"), 12)
        for k in range(14):
            c = ("#F4F6F8", "#9AD0E8", "#F2C46A", "#E89A8A", "#B8E0B0")[(k * 3 + r) % 5]
            bh = 60 + 30 * rnd(k, r)
            rrect(ctx, -60 + 82 * k, yy - bh - 6, 64, bh, 4)
            ink(ctx, hexc(c), 2)
    glow(ctx, 860, 250, 200, hexc("#3AFF8A"), 0.35 + 0.08 * math.sin(t * 6))   # neon plus sign
    ctx.rectangle(820, 230, 80, 40)
    ctx.rectangle(840, 210, 40, 80)
    rgba(ctx, hexc("#5AFFA0"))
    ctx.fill()
    kanha_photo(ctx, 230, 230, t, s=0.7, lit=0.7)
    ctx.rectangle(-200, FEET - 20, W + 400, H)               # floor
    rgba(ctx, hexc("#2A3A3C"))
    ctx.fill()


def counter(ctx, x, w=560):
    rrect(ctx, x - w / 2, FEET - 380, w, 380, 8)
    ink(ctx, hexc("#E8E2D4"), 4)
    rrect(ctx, x - w / 2 - 20, FEET - 400, w + 40, 34, 6)
    ink(ctx, hexc("#9A8A6A"), 3)
    ctx.rectangle(x - w / 2 + 20, FEET - 300, w - 40, 160)    # glass front
    rgba(ctx, hexc("#9AD0E8"), 0.35)
    ctx.fill()


def road_bg(ctx, t):
    """Evening road outside: purple dusk, street lamp, closed shops, a small roadside Kanha shrine."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#1A1440"), (0.4, "#5A3A7A"), (0.62, "#E07A6A"), (1.0, "#2A2030")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()
    for i in range(9):
        bh = 200 + 160 * rnd(i, 3)
        ctx.rectangle(-160 + 150 * i, 900 - bh, 140, bh + 100)
        rgba(ctx, hexc("#2A1E3A"))
        ctx.fill()
        for j in range(2):
            circle(ctx, -120 + 150 * i + 50 * j, 940 - bh, 6, hexc("#FFD27A"), 0.5 * rnd(i, j))
    line(ctx, [(900, FEET), (900, 380)], hexc("#2A2A34"), 14)   # street lamp
    line(ctx, [(900, 380), (800, 360)], hexc("#2A2A34"), 10)
    glow(ctx, 790, 380, 300, hexc("#FFE0A0"), 0.35)
    circle(ctx, 790, 380, 22, hexc("#FFF0C0"))
    # roadside shrine with Kanha
    rrect(ctx, 80, FEET - 420, 200, 420, 8)
    ink(ctx, hexc("#C86A3A"), 3)
    smooth(ctx, [(70, FEET - 420), (180, FEET - 540), (290, FEET - 420)], k=0.05)
    ink(ctx, hexc("#E89A4A"), 3)
    glow(ctx, 180, FEET - 300, 140, GOLDEN, 0.4)
    dv.krishna(ctx, 180, FEET - 170, 0.2, t, pose="flute", aura=False)
    dv.diya(ctx, 180, FEET - 150, 0.35, t)
    ctx.rectangle(-200, FEET - 20, W + 400, H)
    rgba(ctx, hexc("#3A3440"))
    ctx.fill()
    for k in range(8):
        rrect(ctx, -100 + 170 * k, FEET + 60, 90, 12, 4)
        rgba(ctx, hexc("#E8E2D4"), 0.6)
        ctx.fill()


def kadamb(ctx, x, y, t, s=1.0):
    """Kadamb tree with round golden flower balls (Kanha's tree)."""
    line(ctx, [(x, y), (x + 10 * s, y - 520 * s)], hexc("#5A3A22"), 46 * s)
    for k in range(9):
        ang = math.pi * (0.1 + 0.8 * k / 8)
        cx = x + 260 * s * math.cos(ang)
        cy = y - 560 * s - 170 * s * math.sin(ang)
        circle(ctx, cx, cy, 150 * s, hexc("#2E6A3A") if k % 2 else hexc("#3A7A44"))
    for k in range(14):
        circle(ctx, x - 260 * s + 520 * s * rnd(k, 1), y - 760 * s + 300 * s * rnd(k, 2), 16 * s,
               hexc("#F2C83A"))
        circle(ctx, x - 260 * s + 520 * s * rnd(k, 1), y - 760 * s + 300 * s * rnd(k, 2), 9 * s, hexc("#FFE89A"))


def gali_bg(ctx, t, glow_a=0.0):
    """Old Vrindavan-style lane at dawn: rose sky, haveli with arches and a blue door, kadamb tree, tulsi."""
    g = cairo.LinearGradient(0, 0, 0, H)
    for at, c in ((0.0, "#F4A6B0"), (0.35, "#FFD0A8"), (0.6, "#FFE8C8"), (1.0, "#C89A72")):
        g.add_color_stop_rgb(at, *hexc(c))
    ctx.set_source(g)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    ctx.fill()
    glow(ctx, 200, 260, 220, hexc("#FFF2D0"), 0.6)
    circle(ctx, 200, 260, 60, hexc("#FFF6E0"))
    for k in range(6):                                       # birds
        bx = (k * 190 + t * 40) % (W + 200) - 100
        by = 200 + 60 * rnd(k, 3)
        line(ctx, [(bx - 14, by - 6), (bx, by), (bx + 14, by - 6)], hexc("#6A4A5A"), 3)
    # haveli wall
    rrect(ctx, 420, FEET - 900, 820, 900, 4)
    ink(ctx, hexc("#E8B88A"), 4)
    for k in range(3):
        ax = 500 + 200 * k
        smooth(ctx, [(ax - 50, FEET - 620), (ax - 50, FEET - 700), (ax, FEET - 760), (ax + 50, FEET - 700),
                     (ax + 50, FEET - 620)], k=0.05)
        rgba(ctx, hexc("#8A5A4A"))
        ctx.fill()
    # blue door with marigold toran
    rrect(ctx, 640, FEET - 460, 230, 460, 6)
    ink(ctx, hexc("#2E6AA8"), 5)
    line(ctx, [(755, FEET - 460), (755, FEET)], hexc("#1E4A7A"), 5)
    for k in range(10):
        circle(ctx, 650 + 23 * k, FEET - 470 + 12 * math.sin(k / 9 * math.pi), 9,
               hexc("#FF8A1E") if k % 2 else hexc("#FFC21E"))
    kadamb(ctx, 220, FEET, t, s=0.9)
    # tulsi chaura with diya
    rrect(ctx, 960, FEET - 170, 140, 170, 6)
    ink(ctx, hexc("#D86A3A"), 3)
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * 0.32
        line(ctx, [(1030, FEET - 170), (1030 + 80 * math.cos(ang), FEET - 170 + 90 * math.sin(ang))],
             hexc("#2E7A3A"), 7)
        circle(ctx, 1030 + 80 * math.cos(ang), FEET - 170 + 90 * math.sin(ang), 12, hexc("#3A9A4A"))
    dv.diya(ctx, 1030, FEET - 176, 0.3, t)
    ctx.rectangle(-200, FEET - 20, W + 400, H)               # brick lane
    rgba(ctx, hexc("#B07A5A"))
    ctx.fill()
    for k in range(12):
        line(ctx, [(-200 + 120 * k, FEET - 20), (-280 + 120 * k, H)], hexc("#8A5A42"), 3, 0.5)
    if glow_a > 0:
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, GOLDEN, 0.18 * glow_a)
        ctx.fill()


# =============================================================================
# The old baba = Kanha in disguise: yellow pagdi with a tiny mor-pankh tucked in, white beard, indigo shawl,
# cream kurta-dhoti, wooden lathi. pose: stand | talk | give. smile 0..1.
# =============================================================================
def baba(ctx, x, y, s, t, pose="stand", smile=0.6, flip=False, a=1.0, feather=1.0):
    def draw():
        place(ctx, x, y, s, t, flip)
        for side in (-1, 1):                                 # dhoti legs + chappal
            limb(ctx, [(side * 44, -320), (side * 50, -30)], BABA_WHITE, 54)
            ell(ctx, side * 56, -14, 42, 15)
            ink(ctx, hexc("#6A3E22"))
        if pose in ("stand", "talk"):                        # lathi in the screen-left hand
            line(ctx, [(-170, -10), (-176, -640)], hexc("#7A4E2A"), 16)
            circle(ctx, -176, -646, 14, hexc("#6A3E1E"))
        smooth(ctx, [(-124, -540), (124, -540), (140, -260), (-140, -260)], k=0.12)   # kurta
        ink(ctx, hexc("#EDE4CC"))
        smooth(ctx, [(-130, -548), (-50, -556), (60, -556), (130, -548), (150, -380), (110, -300), (60, -480),
                     (-60, -480), (-110, -300), (-150, -380)], k=0.12)                 # indigo shawl
        ink(ctx, SHAWL, 3)
        for k in range(6):                                   # shawl border dots
            circle(ctx, -100 + 40 * k, -488, 5, hexc("#F2B829"), 0.9)
        L, R = (-120, -520), (120, -520)
        if pose == "talk":
            arms = [(L, (-170, -420), (-176, -400)), (R, (190, -440), (200, -560 + 8 * math.sin(t * 3)))]
        elif pose == "give":
            arms = [(L, (-150, -400), (-120, -300)), (R, (180, -430), (290, -440))]
        else:
            arms = [(L, (-170, -420), (-176, -400)), (R, (150, -400), (140, -300))]
        for sh, el, hd in arms:
            limb(ctx, [sh, el, hd], hexc("#EDE4CC"), 44)
            hand(ctx, *hd, BABA_SKIN, 22)
        rrect(ctx, -26, -600, 52, 60, 14)
        ink(ctx, BABA_SKIN)
        for side in (-1, 1):
            ell(ctx, side * 88, -680, 15, 24)
            ink(ctx, BABA_SKIN)
        ell(ctx, 0, -686, 88, 98)
        ink(ctx, BABA_SKIN)
        sheen(ctx, -30, -730, 30, 18, 0.1)
        for side in (-1, 1):                                 # kind wrinkled eyes
            if smile > 0.7:
                ctx.arc(side * 32, -690, 15, math.pi * 1.1, math.pi * 1.9)
                rgba(ctx, hexc("#2A1A10"))
                ctx.set_line_width(6)
                ctx.stroke()
            else:
                eye(ctx, side * 32, -694, 16, 19, t, seed=31, iris=hexc("#2A1A10"), skin=BABA_SKIN, lid=0.35)
            line(ctx, [(side * 12, -726), (side * 48, -732)], BABA_WHITE, 7)
            line(ctx, [(side * 58, -676), (side * 70, -668)], shade(BABA_SKIN, 0.7), 2)
        line(ctx, [(0, -690), (-6, -664), (4, -660)], shade(BABA_SKIN, 0.65), 4)
        line(ctx, [(-10, -744), (0, -772), (10, -744)], hexc("#F4F0E0"), 4)          # small Vaishnav tilak
        smooth(ctx, [(-74, -664), (-60, -600), (0, -540), (60, -600), (74, -664), (36, -646), (0, -650),
                     (-36, -646)], k=0.12)                   # white beard
        ink(ctx, BABA_WHITE, 2)
        smooth(ctx, [(-40, -654), (0, -664), (40, -654), (28, -642), (0, -648), (-28, -642)])
        ink(ctx, hexc("#FBFAF6"), 2)
        if smile > 0:
            ctx.arc(0, -640, 20, 0.2 * math.pi, 0.8 * math.pi)
            rgba(ctx, hexc("#7A3A2A"), smile)
            ctx.set_line_width(5)
            ctx.stroke()
        # yellow pagdi, the mor-pankh tucked in on the side
        if feather > 0:
            ctx.save()
            ctx.translate(58, -800)
            ctx.scale(1.7, 1.7)
            morpankh(ctx, 0, 0, 1.0, 0.35, t)
            ctx.restore()
        smooth(ctx, [(-96, -740), (-90, -800), (-40, -836), (40, -836), (90, -800), (96, -740), (0, -752)], k=0.15)
        ink(ctx, PAGDI, 3)
        for k in range(3):
            line(ctx, [(-86, -760 - 22 * k), (86, -790 - 14 * k)], hexc("#D89A1A"), 4, 0.8)
        ctx.restore()
    group(ctx, a, draw)


def boy_hand(x, s, flip=False):
    """World position of the boy's hands in pose 'offer' (where a held prop goes)."""
    return x + (-1 if flip else 1) * 160 * s, FEET - 455 * s


# =============================================================================
# Script (27 Nov rules): 5 lines, 59 words, loop ending (no spoken CTA - CTA test control); the Kanha reveal is the
# last story line.
# =============================================================================
SPEC = [
    {"key": "batua", "text": "BHARA BATUA",
     "visual": "Chemist counter: chemist shakes his head, the boy shows empty pockets with maa's prescription; cut "
               "to the dusk road by a small Kanha shrine: he holds a fat wallet full of notes and snaps it shut",
     "vo": [("build", [("दवा के पैसे नहीं थे", "DAWA KE PAISE NAHI THE"),
                       ("फिर भी कान्हा के भक्त ने", "PHIR BHI KANHA KE BHAKT NE"),
                       ("भरा बटुआ लौटा दिया।", "BHARA BATUA LAUTA DIYA.")], 0.04)]},

    {"key": "pata", "text": "BUDHE BABA",
     "visual": "Dawn Vrindavan-style lane, kadamb tree, blue door: the boy walks in with the wallet; an old baba "
               "with a lathi and yellow pagdi is standing at the door",
     "vo": [("tell", [("बटुए में लिखे पते पर", "BATUE MEIN LIKHE PATE PAR"),
                      ("पहुंचा तो एक बूढ़े बाबा", "PAHUNCHA TO EK BOODHE BABA"),
                      ("खड़े मिले।", "KHADE MILE.")], 0.04)]},

    {"key": "sawal", "text": "KANHA DEKH RAHE",
     "visual": "Two-shot: baba asks gently, the boy folds his hands and answers; a mor-pankh peeks from the pagdi",
     "vo": [("tell", [("बाबा ने पूछा कि", "BABA NE POOCHHA KI"),
                      ("रख क्यों नहीं लिया तो वो बोला", "RAKH KYON NAHI LIYA TO WO BOLA"),
                      ("कान्हा देख रहे हैं।", "KANHA DEKH RAHE HAIN.")], 0.04)]},

    {"key": "dawa", "text": "MAA KI DAWA",
     "visual": "Close-up: baba smiles, places maa's medicine into the boy's hand, golden glow",
     "vo": [("awe", [("बाबा मुस्कुराए और", "BABA MUSKURAYE AUR"),
                     ("उसकी मुट्ठी में", "USKI MUTTHI MEIN"),
                     ("माँ की दवा रख दी।", "MAA KI DAWA RAKH DI.")], 0.04)]},

    {"key": "kanha", "text": "KANHA",
     "visual": "The boy walks off, turns back: in a burst of light the baba becomes Kanha playing the flute under "
               "the kadamb tree, flute notes; cross-fade into the hook",
     "vo": [("awe", [("वो मुड़ा तो बाबा की जगह", "WO MUDA TO BABA KI JAGAH"),
                     ("बांसुरी बजाते कान्हा", "BANSURI BAJATE KANHA"),
                     ("खड़े थे।", "KHADE THE.")], 0.0)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "DAWA": hexc("#9BE07A"), "PAISE": hexc("#FF5A5A"), "KANHA": hexc("#7AB8FF"), "BHAKT": GOLD_HI,
    "BATUA": GOLD_HI, "LAUTA": hexc("#9BE07A"), "BABA": hexc("#FFD27A"), "KYON": hexc("#FF8A5A"),
    "DEKH": hexc("#7AB8FF"), "MUSKURAYE": GOLD_HI, "MUTTHI": GOLD_HI, "MAA": hexc("#FF9AC0"),
    "MUDA": hexc("#9AD0FF"), "BANSURI": GOLD_HI,
})


# =============================================================================
# Scenes
# =============================================================================
class Batua(Cued):
    def beats(self, d):
        return {"phir": self.cue("PHIR", d * 0.38), "lauta": self.cue("LAUTA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "tick"), (b["phir"], "whoosh"), (b["phir"] + 0.3, "shimmer"), (b["lauta"], "pick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        if t < b["phir"]:                                    # chemist: no money
            z = lerp(1.06, 1.14, clamp(t / max(b["phir"], 0.5)))
            cam_begin(ctx, W / 2, FEET - 290, z, W / 2, H * 0.5)
            chemist_bg(ctx, t)
            papa(ctx, 790, FEET - 120, 0.7, t, pose="stand", mood="neutral", flip=True)   # chemist behind counter
            counter(ctx, 790)
            dawa(ctx, 700, FEET - 430, 1.0)
            boy(ctx, 300, FEET, BS, t, pose="drop", mood="sad", look=(0.8, 0.0))
            for side in (-1, 1):                             # pockets turned out
                ell(ctx, 300 + side * 80 * BS, FEET - 300 * BS, 22, 30)
                ink(ctx, hexc("#F2F2EE"), 2)
            parcha(ctx, 300 + 105, FEET - 330 * BS, 0.2, 0.8)
            cam_end(ctx)
            return
        u = clamp((t - b["phir"]) / 0.5)
        shut = t > b["lauta"]
        road_bg(ctx, t)
        hx, hy = boy_hand(560, BS)
        boy(ctx, 560, FEET, BS, t, pose="offer", mood="shock" if not shut else "neutral",
            look=(0.6, 0.6) if not shut else (-0.8, -0.2))
        batua(ctx, hx, hy - 10, 1.0, ang=-0.1, notes=0.0 if shut else 1.0, glow_a=0.5 * u)
        if 0 < u < 1:
            sparkle_burst(ctx, hx, hy, u, c=GOLDEN, n=10, r=120)


class Pata(Cued):
    def beats(self, d):
        return {"baba": self.cue("BOODHE", d * 0.55)}

    def events(self, d):
        return [(0.1, "soft_thud"), (self.beats(d)["baba"], "dingdong")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        walk = ease_out_cubic(clamp(t / max(b["baba"], 0.6)))
        gali_bg(ctx, t)
        app = ease_out_cubic(clamp((t - b["baba"] + 0.3) / 0.5))
        baba(ctx, 760, FEET, BB, t, pose="stand", smile=0.5, flip=True, a=app)
        x = lerp(-120, 300, walk)
        walking = walk < 0.97
        boy(ctx, x, FEET, BS, t * 0.6 if walking else t, pose="run" if walking else "offer",
            mood="neutral" if walking else "shock", look=(0.8, 0.0))
        if not walking:
            hx, hy = boy_hand(x, BS)
            batua(ctx, hx, hy - 10, 0.9, notes=0.3)


class Sawal(Cued):
    def beats(self, d):
        return {"bola": self.cue("BOLA", d * 0.55), "kanha": self.cue("KANHA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["bola"], "pop"), (b["kanha"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        ans = t > b["bola"]
        z = lerp(1.15, 1.28, ease_in_out(clamp(t / max(d, 0.5))))
        cam_begin(ctx, 540, FEET - 190, z, W / 2, H * 0.5)
        gali_bg(ctx, t)
        baba(ctx, 780, FEET, BB, t, pose="talk" if not ans else "stand", smile=0.4 if not ans else 0.8, flip=True)
        boy(ctx, 300, FEET, BS, t, pose="namaste" if ans else "offer", mood="neutral", look=(0.8, -0.2))
        if not ans:
            hx, hy = boy_hand(300, BS)
            batua(ctx, hx, hy - 10, 0.9, notes=0.3)
        if t > b["kanha"]:                                   # the mor-pankh in the pagdi glows
            glow(ctx, 780 - 58 * BB, FEET - 800 * BB, 70, GOLDEN, 0.7 * clamp((t - b["kanha"]) / 0.4))
        cam_end(ctx)


class Dawa(Cued):
    def beats(self, d):
        return {"mutthi": self.cue("MUTTHI", d * 0.45), "dawa": self.cue("DAWA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(b["mutthi"], "whoosh"), (b["dawa"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        give = ease_in_out(clamp((t - b["mutthi"] + 0.2) / 0.7))
        cam_begin(ctx, 540, FEET - 360, 1.45, W / 2, H * 0.48)
        gali_bg(ctx, t, glow_a=0.4 * give)
        baba(ctx, 700, FEET, BB, t, pose="give", smile=1.0, flip=True)
        boy(ctx, 380, FEET, BS, t, pose="offer", mood="cry" if give > 0.9 else "shock", look=(0.8, -0.1))
        bx, by = 700 - 290 * BB, FEET - 440 * BB
        hx, hy = boy_hand(380, BS)
        dawa(ctx, lerp(bx, hx + 10, give), lerp(by - 20, hy - 20, give), 0.9, glow_a=0.4 + 0.6 * give)
        if give >= 1.0:
            sparkle_burst(ctx, hx, hy - 20, clamp((t - b["dawa"]) / 0.8), c=GOLDEN, n=12, r=120)
        cam_end(ctx)


class Kanha(Cued):
    def beats(self, d):
        return {"muda": self.cue("MUDA", 0.2), "kanha": self.cue("BANSURI", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(b["muda"] + 0.3, "whoosh"), (b["kanha"], "shimmer"), (b["kanha"] + 0.4, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        rev = ease_out_cubic(clamp((t - b["kanha"] + 0.3) / 0.7))
        gali_bg(ctx, t, glow_a=rev)
        if rev < 1:
            baba(ctx, 640, FEET, BB, t, pose="stand", smile=1.0, flip=True, a=1 - rev)
        if rev > 0:
            glow(ctx, 640, FEET - 380, 460, GOLDEN, 0.55 * rev)
            dv.krishna(ctx, 640, FEET, KS, t, pose="flute", a=rev)
            flute_notes(ctx, 760, FEET - 620, t, a=rev)
            dv.petals(ctx, t, n=18, seed=41, a=0.7 * rev)
        if 0 < rev < 1:
            sparkle_burst(ctx, 640, FEET - 400, rev, c=GOLDEN, n=18, r=260)
        turned = t > b["muda"] + 0.4
        walk = ease_out_cubic(clamp(t / max(b["muda"] + 0.4, 0.5)))
        x = lerp(330, 230, walk)
        boy(ctx, x, FEET, BS, t, pose="namaste" if rev > 0.6 else ("run" if not turned else "drop"),
            mood="cry" if rev > 0.6 else ("neutral" if not turned else "shock"),
            look=(0.8, -0.2), flip=not turned)
        dawa(ctx, x - 20, FEET - 330 * BS, 0.6) if rev <= 0.6 else None
        xf = clamp((t - (d - 0.45)) / 0.45)
        if xf > 0:
            ctx.push_group()
            Batua().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(xf)


SCENE_CLASSES = {"batua": Batua, "pata": Pata, "sawal": Sawal, "dawa": Dawa, "kanha": Kanha}

UPLOAD = {
    "titles": [
        "Dawa Ke Paise Nahi The... Phir Bhi Bhara Batua Lauta Diya #shorts",
        "Bhara Batua Lautaya... Darwaze Par Khade The Kanha #shorts",
        "Usne Batua Lautaya... Budhe Baba Asal Mein Kaun The? #shorts",
    ],
    "thumb_text": "BABA KAUN?",
    "queries": [
        "krishna ki kahani",
        "kanha ji ki kahani",
        "imaandari ki kahani",
    ],
    "description": """
Kanha ji ki kahani: maa ki dawa ke paise nahi the, phir bhi Kanha ke ek bhakt ne raste mein mila bhara batua lauta diya.
Batue mein likhe pate par pahuncha to ek budhe baba khade the. Baba ne poochha - rakh kyun nahi liya? Wo bola - Kanha
dekh rahe hain. Baba muskuraye aur uski mutthi mein maa ki dawa rakh di... aur jab wo muda, to wahan kaun khada tha,
wo aap khud dekhiye.

Kalpanik prerak katha. Jai Shri Krishna.

Aap hote to kya karte - batua lautate, ya maa ki dawa ke liye rakh lete? Comment mein likhiye.
""",
    "tags": [
        "krishna ki kahani", "kanha ji ki kahani", "jai shri krishna", "imaandari ki kahani", "bhagwan bhes badal ke",
        "prerak katha", "emotional story hindi", "bhakti story", "divya rahasya", "kalpanik katha", "shorts",
    ],
    "hashtags": ["#Shorts", "#JaiShriKrishna", "#Kanha"],
    "pinned_comment": "Aap hote to kya karte - bhara batua lautate, ya maa ki dawa ke liye rakh lete? 🙏 Sach sach "
                      "likho. Aur agar ghar mein koi beemar hai to unka naam likho, hum sab milke Kanha ji se unke "
                      "liye prarthana karenge. Jai Shri Krishna",
}


def thumbnail(ctx):
    gali_bg(ctx, 0.5, glow_a=0.5)
    glow(ctx, 760, FEET - 380, 460, GOLDEN, 0.5)
    dv.krishna(ctx, 790, FEET, KS, 0.5, pose="flute", a=0.55)
    baba(ctx, 760, FEET, BB, 0.5, pose="talk", smile=0.9, flip=True, a=0.85)
    boy(ctx, 280, FEET, BS, 0.5, pose="offer", mood="shock", look=(0.8, -0.1))
    hx, hy = boy_hand(280, BS)
    batua(ctx, hx, hy - 10, 1.1, notes=1.0, glow_a=0.8)
    text(ctx, "BHARA BATUA LAUTAYA", 540, 1330, 100, hexc("#FFFFFF"), font=CAPTION_FONT, bold=False,
         stroke=(0, 0, 0), stroke_w=18)
    text(ctx, "BABA KAUN THE?", 540, 1470, 118, hexc("#7AB8FF"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0),
         stroke_w=20)
