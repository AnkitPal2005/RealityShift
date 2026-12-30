"""Villain Ki Side, Episode 4: Main Kansa Hoon (~32 s, 8 scenes). PAPER CUT-OUT, the villain tells it himself.

Slot: Sat 2 Jan 2027. Script given in chat 29 Dec 2026.

  1. hook    - Golden road out of Mathura: Kansa's face, then the whole wedding chariot with him at the reins
  2. vidaai  - Petals: he lays a hand of blessing over Devaki and smiles
  3. akash   - The sky tears open; AATHVI: a burning 8 hangs over the tiny chariot
  4. maut    - Devaki's face; MAUT: her shadow on the wall is a giant with a crown of peacock feathers
  5. kaid    - Bars drop before Devaki and Vasudeva; PITA: a second cell, old Ugrasena
  6. chheh   - Six empty cradles go dark one by one; PHIR: Vasudeva carries a glowing basket through the river
  7. saamne  - The arena: Krishna in the light at the gate, Kansa on his high throne
  8. sawaal  - Kansa alone between the beam from the sky and his own huge shadow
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
from core import hastinapur as hp
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.devta import gem
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_24_himmat import horse, rath_front
from kathas.krishna_dwarka_doobi import _veil
from kathas.villain_01_shakuni import REST, _ease, dim, garland, head_y, piece

# ============================================================ settings
TOPIC = "VILLAIN KI SIDE 4 MAIN KANSA HOON DEVAKI KA BHAI BHAVISHYAVANI"
OUTPUTS = {"edge": "villain_04_kansa_short.mp4", "files": "villain_04_kansa_short.mp4"}
MUSIC_STYLE = "puranik"
MUSIC_BPM = 82
MUSIC_SEED = 3004
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42
LENGTH_TEST_WORDS = 105


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavata Purana 10.1.30-34: Kansa himself drives Devaki's wedding chariot and a voice from the sky says her eighth child will "
    "kill him (vedabase.io/en/library/sb/10/1, read 29 Dec 2026).",
    "Bhagavata Purana 10.1.65-69: he chains Vasudeva and Devaki and imprisons his own father Ugrasena; 10.2.4-5: her six sons are "
    "killed (vedabase.io, read 29 Dec 2026).",
    "Bhagavata Purana 10.44.37-38: Krishna faces and ends Kansa in the arena at Mathura (vedabase.io, read 29 Dec 2026).",
    "Note: the first-person voice and his fear as he describes it are imagined.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Kansa's face at the reins, then the whole wedding chariot on a golden road",
     "vo": [("open", [("मैं कंस हूं।", "MAIN KANSA HOON."),
                      ("उस दिन, अपनी बहन का रथ मैं खुद चला रहा था।", "US DIN, APNI BEHEN KA RATH MAIN KHUD CHALA RAHA THA.")], 0.12)]},
    {"key": "vidaai", "text": "", "visual": "Petals fall as Kansa blesses his sister Devaki",
     "vo": [("warm", [("देवकी की विदाई थी।", "DEVAKI KI VIDAAI THI."), ("मैं खुश था।", "MAIN KHUSH THA.")], 0.12)]},
    {"key": "akash", "text": "", "visual": "The sky tears open and a burning 8 hangs over the tiny chariot",
     "vo": [("build", [("तभी आकाश से आवाज़ आई।", "TABHI AAKASH SE AAWAAZ AAYI."),
                       ("इसकी आठवीं संतान, तेरा काल बनेगी।", "ISKI AATHVI SANTAAN, TERA KAAL BANEGI.")], 0.14)]},
    {"key": "maut", "text": "", "visual": "Devaki's face; her shadow on the wall becomes a crowned giant",
     "vo": [("low", [("एक पल में, मुझे बहन नहीं,", "EK PAL MEIN, MUJHE BEHEN NAHI,"),
                     ("अपनी मौत दिखने लगी।", "APNI MAUT DIKHNE LAGI.")], 0.14)]},
    {"key": "kaid", "text": "", "visual": "Bars drop before Devaki and Vasudeva; then old Ugrasena behind bars",
     "vo": [("tell", [("मैंने उसे बेड़ियों में डाला।", "MAINE USE BEDIYON MEIN DAALA."),
                      ("अपने पिता को भी, कैद कर लिया।", "APNE PITA KO BHI, KAID KAR LIYA.")], 0.14)]},
    {"key": "chheh", "text": "", "visual": "Six empty cradles go dark; Vasudeva carries a glowing basket through the river",
     "vo": [("low", [("उसकी छह संतानें छीन लीं।", "USKI CHHEH SANTAANEN CHHEEN LI.")], 0.16),
            ("awe", [("फिर भी, कृष्ण बच गए।", "PHIR BHI, KRISHNA BACH GAYE.")], 0.14)]},
    {"key": "saamne", "text": "", "visual": "Krishna stands in the light of the arena gate before Kansa's throne",
     "vo": [("awe", [("और एक दिन,", "AUR EK DIN,"), ("वे मेरे ही सामने खड़े थे।", "WE MERE HI SAAMNE KHADE THE.")], 0.16)]},
    {"key": "sawaal", "text": "", "visual": "Kansa alone between the beam from the sky and his own huge shadow",
     "vo": [("ask", [("बताओ, मुझे भविष्यवाणी ने मिटाया,", "BATAAO, MUJHE BHAVISHYAVANI NE MITAAYA,"),
                     ("या मेरे डर ने?", "YA MERE DAR NE?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"KANSA": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF"), "KAAL": hexc("#FF8A80")})

FG = 1660

# ============================================================ cast (keys suffixed _v4)
KA_SKIN = (hexc("#D69A6E"), hexc("#9A5E38"), hexc("#42200F"))
KA_CAPE = (hexc("#5A4A9A"), hexc("#261A58"), hexc("#0A061E"))
DE_SKIN = (hexc("#F8D2AC"), hexc("#D8A274"), hexc("#865232"))
DE_SARI = (hexc("#FFD25A"), hexc("#E8901A"), hexc("#7A3A04"))
DE_BLOUSE = (hexc("#4AB88A"), hexc("#14765A"), hexc("#04342A"))
VA_SKIN = (hexc("#EEBC90"), hexc("#C08458"), hexc("#683C20"))
VA_ROBE = (hexc("#BFE2F6"), hexc("#5A9CCC"), hexc("#1C4468"))
UG_ROBE = (hexc("#E8DCC0"), hexc("#B09A70"), hexc("#50422A"))

p.MOODS.setdefault("dread", (1.0, 4, 5, 2.0, 1.6, 2.2))


def head_kansa(ctx, t):
    """Kansa: square black beard, horn-like moustache, heavy brow, a dark iron crown of gold-tipped spikes."""
    hi, lo = hexc("#3A2A2C"), hexc("#0A0608")
    for d in (-1, 1):
        form(ctx, [(d * 36, -44), (d * 56, -30), (d * 64, 8), (d * 76, 46), (d * 64, 84), (d * 46, 66), (d * 44, 20)], hi, lo, (-66, -40), (66, 80), w=1)
    form(ctx, [(-45, -2), (-48, 34), (-42, 66), (-24, 88), (-12, 78), (0, 92), (12, 78), (24, 88), (42, 66), (48, 34), (45, -2), (33, 27), (17, 44), (0, 47),
               (-17, 44), (-33, 27)], hi, lo, (-44, 0), (40, 88), k=0.10, w=1)
    for k in range(-3, 4):
        line(ctx, [(k * 9, 54 - abs(k) * 5), (k * 9.5, 78 - abs(k) * 4)], hexc("#5A4446"), 1.6, 0.6)
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 19), (d * 32, 23), (d * 50, 6), (d * 58, -14), (d * 57, 10), (d * 40, 32), (d * 14, 33), (0, 30)], hi, lo, (0, 0), (0, 34), k=0.14, w=0.8)
        ctx.new_sub_path()
        ctx.arc(d * 53, 34, 12, 0, math.tau)
        stroke(ctx, GOLD_D, 6)
        ctx.new_sub_path()
        ctx.arc(d * 53, 34, 12, 0, math.tau)
        stroke(ctx, GOLD_L, 3)
        line(ctx, [(d * 8, -30), (d * 34, -24)], lo, 7)
    m.fringe(ctx, hi, lo)
    for x, h, lean in ((-46, 70, -16), (46, 70, 16), (-26, 104, -8), (26, 104, 8), (0, 138, 0)):
        form(ctx, [(x - 16, -44), (x + lean * 0.4 - 11, -44 - h * 0.5), (x + lean, -44 - h), (x + lean * 0.4 + 11, -44 - h * 0.5), (x + 16, -44)],
             hexc("#6A6480"), hexc("#17131F"), (x - 14, 0), (x + 14, 0), k=0.08, w=1.3)
        form(ctx, [(x + lean * 0.75 - 6, -44 - h * 0.76), (x + lean, -46 - h), (x + lean * 0.75 + 6, -44 - h * 0.76)], GOLD_L, GOLD_D, (0, -44 - h), (0, -44 - h * 0.7), w=0.8)
    form(ctx, [(-58, -36), (-60, -60), (0, -74), (60, -60), (58, -36), (0, -50)], GOLD_L, GOLD_D, (0, -74), (0, -36), k=0.12, w=1.4)
    for x, y, r in ((-36, -53, 6), (0, -62, 9), (36, -53, 6)):
        gem(ctx, x, y, r, hexc("#D81E2A"))
    for d in (-1, 1):
        line(ctx, [(d * 5, -38), (d * 2, -24)], hexc("#D81E2A"), 3.6)


def head_devaki(ctx, t):
    _veil(ctx, DE_SARI, hexc("#C8203A"), hexc("#43343A"), hexc("#120C10"))
    line(ctx, [(0, -62), (0, -42)], GOLD_L, 3)
    gem(ctx, 0, -38, 5, hexc("#2E9E74"))


def head_vasudeva(ctx, t):
    """Gentle Yadava prince: short dark beard, white turban with a blue band and a pearl drop."""
    hi, lo = hexc("#3A2C26"), hexc("#100A08")
    form(ctx, [(-43, 4), (-40, 34), (-24, 56), (0, 63), (24, 56), (40, 34), (43, 4), (32, 28), (17, 43), (0, 47), (-17, 43), (-32, 28)], hi, lo, (-40, 0), (40, 60), k=0.14, w=0.8)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 14, 23), (d * 30, 29), (d * 14, 32), (0, 30)], hi, lo, (0, 20), (0, 34), w=0.6)
        circle(ctx, d * 49, 24, 5, GOLD_L)
    form(ctx, [(-55, -24), (-62, -62), (-38, -98), (0, -110), (38, -98), (62, -62), (55, -24), (30, -42), (0, -46), (-30, -42)],
         hexc("#FFFFFF"), hexc("#A8B0C8"), (-50, -100), (54, -24), k=0.17, w=1.4,
         inside=lambda: [(ctx.move_to(-62, -40 - 15 * k), ctx.curve_to(-20, -62 - 14 * k, 20, -50 - 14 * k, 62, -72 - 10 * k),
                          stroke(ctx, hexc("#3A78B8") if k == 1 else hexc("#8A92AC"), 5 if k == 1 else 2.4, 0.8)) for k in range(4)])
    circle(ctx, 0, -66, 8, GOLD_L)
    line(ctx, [(0, -38), (0, -24)], hexc("#F2B84B"), 4)


def head_ugrasena(ctx, t):
    """Old king Ugrasena: long white beard and hair, a thin plain circlet."""
    for d in (-1, 1):
        form(ctx, [(d * 34, -48), (d * 54, -34), (d * 60, 6), (d * 66, 56), (d * 50, 74), (d * 44, 24)], hexc("#F4F2EE"), hexc("#8A8A96"), (-60, -40), (60, 70), w=0.9)
    m.white_beard(ctx)
    m.fringe(ctx, hexc("#F4F2EE"), hexc("#9A9AA6"))
    form(ctx, [(-50, -44), (-50, -58), (0, -72), (50, -58), (50, -44), (0, -56)], GOLD, GOLD_D, (0, -72), (0, -44), k=0.12, w=1)


p.CAST.update({"kansa_v4": (KA_SKIN, p.SARI, p.BLOUSE), "devaki_v4": (DE_SKIN, DE_SARI, DE_BLOUSE), "vasudeva_v4": (VA_SKIN, p.SARI, p.BLOUSE),
               "ugrasena_v4": (VA_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"kansa_v4": head_kansa, "devaki_v4": head_devaki, "vasudeva_v4": head_vasudeva, "ugrasena_v4": head_ugrasena})
p.WOMEN.add("devaki_v4")
hp.KINGS.add("kansa_v4")

REINS = ((-140, -600), (-214, -640), (110, -580), (-20, -610))
ASHIRWAD = ((-126, -570), (-110, -464), (180, -690), (262, -760))
BACK = ((-150, -600), (-130, -740), (150, -600), (130, -740))
FISTS = ((-160, -590), (-96, -500), (160, -590), (96, -500))
SEATED = ((-140, -570), (-120, -440), (140, -570), (120, -440))
CHAINED = ((-120, -560), (-34, -520), (120, -560), (34, -520))
CARRY = ((-120, -800), (-84, -960), (120, -800), (84, -960))


def kansa(ctx, x, s, t, mood="firm", joints=REST, kinds=("fist", "fist"), flip=False, down=False, feet=FG, look=(0, 0), shiver=0.0):
    """The royal rig with his own night-violet cape and spiked iron shoulder plates."""
    def front(c):
        for d in (-1, 1):
            form(c, [(d * 40, -728), (d * 92, -738), (d * 128, -700), (d * 126, -650), (d * 90, -668), (d * 56, -700)], hexc("#7A7492"), hexc("#1A1526"),
                 (0, -740), (0, -650), k=0.14, w=1.5)
            for k in range(3):
                bx, by = d * (74 + 22 * k), -730 + 13 * k
                form(c, [(bx - 9, by + 4), (bx + d * 10, by - 36), (bx + 9, by + 6)], GOLD_L, GOLD_D, (0, by - 34), (0, by), w=0.9)
    keep, hp.WINE = hp.WINE, KA_CAPE
    try:
        purush(ctx, x, feet, s, t, "kansa_v4", mood=mood, joints=joints, kinds=kinds, flip=flip, down=down, front=front, look=look, shiver=shiver)
    finally:
        hp.WINE = keep


def devaki(ctx, x, s, t, mood="smile", joints=NAMASTE, kinds=("relaxed", "relaxed"), flip=False, feet=FG, **kw):
    p.maa(ctx, x, feet, s, t, pose="stand", who="devaki_v4", mood=mood, joints=joints, kinds=kinds, flip=flip, **kw)


def vasudeva(ctx, x, s, t, mood="calm", joints=REST, kinds=("relaxed", "relaxed"), flip=False, feet=FG, front=None, look=(0, 0)):
    purush(ctx, x, feet, s, t, "vasudeva_v4", mood=mood, robe=VA_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, front=front, look=look)


# ============================================================ paper worlds
def mathura(ctx, tq, roll=0.0, storm=0.0):
    """The road out of Mathura at the golden hour: domes and flags behind, fields sliding past. storm turns the sky violet."""
    a, b = ("#D86A2E", "#F09A3E", "#FFC46A", "#FFE6A8"), ("#1A0E36", "#3A1A5A", "#6A2A5E", "#B0503A")
    pc.paper_sky(ctx, tuple(mix(hexc(u), hexc(v), storm) for u, v in zip(a, b)), seed=401, top=130, span=880)
    if storm < 0.9:
        glow(ctx, 250, 760, 420, GOLD_A, 0.7 * (1 - storm))
        pc.disc(ctx, 250, 760, 96, "#FFF0B8", a=1 - storm)

    def city():
        for k, (x, w, h) in enumerate(((60, 150, 330), (250, 120, 230), (430, 170, 420), (650, 130, 280), (820, 160, 380), (1010, 140, 260))):
            c1, c2 = mix(hexc("#E8A868"), hexc("#4A2A5A"), storm), mix(hexc("#A8582E"), hexc("#1C0E30"), storm)
            form(ctx, [(x - w / 2, 1130), (x - w / 2, 1130 - h * 0.6), (x + w / 2, 1130 - h * 0.6), (x + w / 2, 1130)], c1, c2, (x - w / 2, 0), (x + w / 2, 0), k=0.01, w=1)
            form(ctx, [(x - w * 0.55, 1130 - h * 0.6), (x - w * 0.5, 1130 - h * 0.82), (x, 1130 - h), (x + w * 0.5, 1130 - h * 0.82), (x + w * 0.55, 1130 - h * 0.6)],
                 mix(hexc("#FFE0A0"), hexc("#6A3A6A"), storm), c2, (x - w / 2, 0), (x + w / 2, 0), k=0.2, w=1)
            line(ctx, [(x, 1130 - h), (x, 1070 - h)], c2, 5)
            wv = 8 * math.sin(tq * 5 + k)
            form(ctx, [(x, 1070 - h), (x + 58, 1084 - h + wv), (x, 1102 - h)], hexc("#E83A3A"), hexc("#7A0E14"), (x, 0), (x + 58, 0), w=0.8)
    pc.cutout(ctx, city, edge=4)
    pc.torn_layer(ctx, 1110, mix(hexc("#8AA04A"), hexc("#2A2040"), storm), seed=402, amp=16, jag=4)
    pc.torn_layer(ctx, 1290, mix(hexc("#C8A050"), hexc("#3A2444"), storm), seed=403, amp=9, jag=4)
    for k in range(9):                                       # roadside tufts sliding by
        x = (k * 190 + roll * 420) % (W + 300) - 150
        for j in (-1, 0, 1):
            line(ctx, [(x, 1400), (x + 18 * j, 1350)], mix(hexc("#5A7A2A"), hexc("#1C1430"), storm), 8)
    pc.torn_layer(ctx, 1480, mix(hexc("#D88A48"), hexc("#2A1836"), storm), seed=404, amp=6, jag=4, shadow=0.35)


def rath(ctx, tq, riders=True, mood="smile", dmood="smile", look=(-0.6, 0), y=0, gallop=1.0):
    """The whole wedding chariot facing left: horses, Kansa with the reins, the couple under a parasol."""
    ctx.save()
    ctx.translate(0, y)
    pole = 850
    line(ctx, [(pole, FG - 220), (pole, 620)], GOLD_D, 14)

    def chhatra():
        form(ctx, [(pole - 250, 660), (pole - 170, 560), (pole, 500), (pole + 170, 560), (pole + 250, 660), (pole, 636)], hexc("#F0485C"), hexc("#7A0A1E"), (0, 500), (0, 660), k=0.16, w=2)
        for k in range(9):
            circle(ctx, pole - 240 + 60 * k, 664 - 20 * math.sin(math.pi * k / 8), 12, GOLD_L)
    pc.cutout(ctx, chhatra, edge=5)
    if riders:
        piece(ctx, lambda: vasudeva(ctx, 940, 0.76, tq, mood="calm", feet=FG - 40, look=look), 940, tq, s=0.76, feet=FG - 40, seed=4)
        piece(ctx, lambda: devaki(ctx, 760, 0.76, tq, mood=dmood, feet=FG - 40, look=look), 760, tq, s=0.76, feet=FG - 40, seed=2)
    piece(ctx, lambda: kansa(ctx, 520, 0.90, tq, mood=mood, joints=REINS, feet=FG - 20, look=look), 520, tq, s=0.90, wide=1.1, feet=FG - 20, seed=1)
    rath_front(ctx, 720, tq, 0.78, spin=-tq * 5 * gallop)
    horse(ctx, 190, FG + 60, 0.92, tq, gallop, seed=1)
    for a, b in ((-0.0, 0), (30, 14)):
        line(ctx, [(520 - 200, FG - 590 + a), (0, FG - 330 + b)], hexc("#5A2410"), 6)
    ctx.restore()


def karagar(ctx, tq, u=1.0, cold=0.0):
    """A stone cell with one high window and a torch; bars() closes it."""
    ctx.set_source_rgb(*mix(hexc("#2A2432"), hexc("#141A2C"), cold))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(411)
    for j in range(13):
        for i in range(-1, 6):
            x, y = i * 236 + (118 if j % 2 else 0), 90 + j * 116
            c = mix(mix(hexc("#5A5060"), hexc("#3A3446"), r.random()), hexc("#26304A"), cold)
            form(ctx, [(x, y), (x + 224, y + r.uniform(-4, 4)), (x + 224, y + 106), (x, y + 106)], c, mix(c, (0, 0, 0), 0.4), (x, y), (x, y + 106), k=0.02, w=1.2)
    form(ctx, [(420, 640), (420, 520), (540, 440), (660, 520), (660, 640)], hexc("#9AB4F0"), hexc("#3A5AA0"), (0, 440), (0, 640), k=0.12, w=8)
    for k in range(3):
        line(ctx, [(480 + 60 * k, 450), (480 + 60 * k, 640)], hexc("#16121C"), 12)
    glow(ctx, 540, 900, 460, hexc("#A8BCF0"), 0.35)
    tx = 940 if cold < 0.5 else 130
    glow(ctx, tx, 800, 380, hexc("#FF9A3A"), 0.55)
    line(ctx, [(tx, 960), (tx, 820)], hexc("#3A2010"), 22)
    ctx.save()
    ctx.translate(tx, 820)
    p.flame(ctx, 120, tq, seed=3)
    ctx.restore()
    pc.torn_layer(ctx, 1540, mix(hexc("#2E2630"), hexc("#141828"), cold), seed=412, amp=7, jag=4, shadow=0.45)


def bars(ctx, u, rails=(560, 1120, 1680)):
    """The iron gate dropping from above, u 0..1."""
    y1 = lerp(-60, 1920, _ease(u))

    def gate():
        for k in range(8):
            x = 40 + 143 * k
            form(ctx, [(x - 17, -100), (x + 17, -100), (x + 17, y1 - 40), (x, y1), (x - 17, y1 - 40)], hexc("#8A8698"), hexc("#17141E"), (x - 17, 0), (x + 17, 0), k=0.01, w=1.4)
        for y in rails:
            if y1 > y + 60:
                form(ctx, [(-40, y - 16), (W + 40, y - 16), (W + 40, y + 16), (-40, y + 16)], hexc("#7A7688"), hexc("#141018"), (0, y - 16), (0, y + 16), k=0.01, w=1.4)
    pc.cutout(ctx, gate, edge=3)


def chain(ctx, x0, y0, x1, y1, sag, n=16):
    for k in range(n + 1):
        u = k / n
        x, y = lerp(x0, x1, u), lerp(y0, y1, u) + sag * math.sin(math.pi * u)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(math.pi / 2 * (k % 2) + 0.4)
        ctx.scale(1, 0.62)
        ctx.new_sub_path()
        ctx.arc(0, 0, 17, 0, math.tau)
        ctx.restore()
        stroke(ctx, hexc("#16121C"), 10)
        ctx.save()
        ctx.translate(x - 1, y - 2)
        ctx.rotate(math.pi / 2 * (k % 2) + 0.4)
        ctx.scale(1, 0.62)
        ctx.new_sub_path()
        ctx.arc(0, 0, 17, 0, math.tau)
        ctx.restore()
        stroke(ctx, hexc("#9A96A8"), 5)


def jhoola(ctx, x, y, s, tq, lit, seed):
    """One empty hanging cradle with a folded cloth; lit = its lamp still burns."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.07 * math.sin(tq * 1.6 + seed) * (0.3 + 0.7 * lit))
    ctx.scale(s, s)
    if lit > 0.02:
        glow(ctx, 0, 0, 210, hexc("#FFC05A"), 0.65 * lit)
    c = lambda v: mix(hexc("#2A2C44"), hexc(v), 0.25 + 0.75 * lit)  # noqa: E731
    for d in (-1, 1):
        line(ctx, [(d * 104, -20), (d * 40, -300), (d * 40, -900)], c("#C8963A"), 7)
        for k in range(4):
            circle(ctx, d * (104 - 16 * k), -20 - 70 * k, 8, c("#FF9A2A"))

    def cot():
        form(ctx, [(-124, -34), (-100, 50), (0, 78), (100, 50), (124, -34), (96, -14), (0, 0), (-96, -14)], c("#E8A04A"), c("#7A3A10"), (0, -30), (0, 78), k=0.14, w=2)
        form(ctx, [(-98, -14), (-50, -34), (0, -22), (50, -36), (98, -14), (0, 6)], c("#FFF6E4"), c("#C8A8B8"), (0, -36), (0, 6), k=0.18, w=1.4)
        for k in range(5):
            circle(ctx, -70 + 35 * k, 36 - 0.012 * (-70 + 35 * k) ** 2 + 18, 7, c("#E83A4E"))
    pc.cutout(ctx, cot, edge=4)
    ctx.restore()


def yamuna(ctx, tq):
    """The river at midnight in a storm, light coming only from the basket."""
    pc.paper_sky(ctx, ("#060A1E", "#101A3E", "#1E2C5E", "#34487E"), seed=421, top=120, span=900)
    r = random.Random(422)
    for k in range(46):
        x, y = (r.uniform(0, W) - tq * 220) % (W + 60) - 30, (r.uniform(0, 1500) + tq * 900) % 1500
        line(ctx, [(x, y), (x - 14, y + 54)], hexc("#A8C0F0"), 3, 0.35)
    pc.torn_layer(ctx, 1090, "#16264E", seed=423, amp=26, jag=4)
    for k, c in enumerate(("#20407A", "#1A3468")):
        pc.torn_layer(ctx, 1240 + 90 * k + 12 * math.sin(tq * 2.4 + k * 2), c, seed=424 + k, amp=24, wave=0.016, jag=3, shadow=0.3)


def rangbhoomi(ctx, tq):
    """The arena of Mathura: a blazing gate at the centre, banners, stands full of people."""
    pc.paper_sky(ctx, ("#3A1420", "#7A2A24", "#D0702E", "#FFC860"), seed=431, top=110, span=800)

    def wall():
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.rectangle(-300, 640, W + 600, 720)
        ctx.move_to(330, 1360)
        ctx.line_to(330, 900)
        ctx.curve_to(330, 740, 470, 700, 540, 640)
        ctx.curve_to(610, 700, 750, 740, 750, 900)
        ctx.line_to(750, 1360)
        ctx.close_path()
        rgba(ctx, hexc("#A84A30"))
        ctx.fill()
        ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    glow(ctx, 540, 1040, 620, hexc("#FFF0B0"), 0.9)
    pc.rays(ctx, 540, 1000, 24, 1500, "#FFF2C0", "#FFD068", rot=tq * 0.1, a=0.5)
    pc.cutout(ctx, wall, edge=4)
    r = random.Random(432)
    for row in range(3):                                     # the crowd in the stands
        for k in range(20):
            x = 20 + 56 * k + 26 * (row % 2)
            if 300 < x < 780:
                continue
            circle(ctx, x, 790 + 120 * row + 5 * math.sin(tq * 6 + k * 2 + row), 24, mix(hexc("#3A1420"), hexc("#7A3428"), r.random()))
        for x0, x1 in ((-60, 310), (770, 1140)):
            line(ctx, [(x0, 832 + 120 * row), (x1, 832 + 120 * row)], hexc("#D88A4A"), 16)
    for x in (120, 960):
        wv = 12 * math.sin(tq * 3 + x)
        form(ctx, [(x - 60, 420), (x + 60, 420), (x + 60 + wv, 760), (x + wv, 710), (x - 60 + wv, 760)], hexc("#5A4A9A"), hexc("#1A0E40"), (x - 60, 0), (x + 60, 0), k=0.04, w=1.6)
        line(ctx, [(x - 74, 420), (x + 74, 420)], GOLD_L, 12)
    pc.torn_layer(ctx, 1350, "#E0A860", seed=433, amp=7, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1600, "#A86A3A", seed=434, amp=7, jag=4, shadow=0.35)


def aath(ctx, x, y, size, u, tq):
    """The burning 8 in the sky."""
    if u <= 0:
        return
    glow(ctx, x, y, size * 1.1, hexc("#FFD86A"), 0.8 * u)
    for r, c in ((1.10, hexc("#FF7A1A")), (1.0, hexc("#FFF2B0"))):
        text(ctx, "8", x, y, size * r * (0.7 + 0.3 * _ease(u)) * (1 + 0.012 * math.sin(tq * 13)), c, font=CAPTION_FONT, bold=False, a=clamp(u * 1.6))


def bhavishya_chhaya(ctx, x, feet, s, tq, col=(0.05, 0.01, 0.05), rim=None):
    """The shadow of what is coming: Krishna with flute and feather as a flat dark shape."""
    m.silhouette(ctx, lambda: m.krishna(ctx, x, feet, s, tq, pose="flute", halo=0), col, rim=rim)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: his proud face in the low sun; US: the whole chariot, reins in his own hands."""

    def beats(self, d):
        return {"u": self.cue("US DIN", d * 0.3)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "shankh"), (b["u"], "whoosh")] + [(b["u"] + 0.3 * k, "soft_thud") for k in range(1, 7)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["u"]:
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 50, lerp(2.75, 3.05, clamp(tq / b["u"])), k=1.0, ay=1130)
            mathura(ctx, tq, tq)
            piece(ctx, lambda: kansa(ctx, 540, s, tq, mood="smirk", joints=REINS), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["MAIN", "KANSA", "HOON"], t + 0.3, red=("KANSA",), size=118, seed=1)
        else:
            u = tq - b["u"]
            pc.cam(ctx, 540, 1150, lerp(1.22, 1.0, _ease(u / 1.1)), k=0.1)
            mathura(ctx, tq, tq)
            ctx.save()
            ctx.translate(1010, FG)
            ctx.scale(0.86, 0.86)
            ctx.translate(-1010, -FG)
            rath(ctx, tq)
            ctx.restore()
            ctx.restore()
            pc.bits(ctx, tq, n=20, seed=40, cols=("#FFA21E", "#FFF2D0", "#F0566A"), fall=60, drift=80, size=(7, 14))
            pc.label(ctx, 540, 320, ["BEHEN", "KA", "RATH"], u, red=("BEHEN",), size=122, seed=2)
        pc.grain(ctx)


class Vidaai(Cued):
    """Under falling petals he lays his hand over her head; KHUSH: close, and the smile is real."""

    def beats(self, d):
        return {"k": self.cue("KHUSH", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["k"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.12
        near = _ease((tq - b["k"]) / 0.45)
        ctx.save()
        pc.cam(ctx, lerp(540, 500, near), lerp(1080, head_y(s) + 150, near), lerp(1.0, 1.45, near) + 0.03 * tq, k=lerp(0.2, 1.0, near), ay=1080)
        mathura(ctx, tq, 0.4)
        for k in range(4):
            garland(ctx, -60 + 300 * k, 240 + 300 * k, 470, 120, tq, cols=("#F0566A", "#FFD24A"))
        piece(ctx, lambda: devaki(ctx, 770, 0.98, tq, mood="smile", look=(-0.6, -0.1)), 770, tq, s=0.98, seed=2)
        piece(ctx, lambda: kansa(ctx, 350, s, tq, mood="smile", joints=ASHIRWAD, kinds=("relaxed", "open"), look=(0.7, 0.1)), 350, tq, s=s, wide=1.15, seed=1)
        ctx.restore()
        pc.bits(ctx, tq, n=46, seed=41, cols=("#F0566A", "#FFD24A", "#FFF2D0"), fall=170, drift=50, size=(9, 20))
        if tq < b["k"]:
            pc.label(ctx, 540, 320, ["DEVAKI", "KI", "VIDAAI"], t - 0.02, red=("DEVAKI",), size=114, seed=3)
        else:
            pc.label(ctx, 540, 320, ["MAIN", "KHUSH", "THA"], t - b["k"], red=("KHUSH",), size=124, seed=4)
        pc.tear_in(ctx, t, col="#D88A48")
        pc.grain(ctx)


class Akash(Cued):
    """The gold goes violet, light pours from a tear in the sky; ISKI: the burning 8, then his face looking up."""

    def beats(self, d):
        i = self.cue("ISKI", d * 0.42)
        return {"i": i, "f": i + max(0.9, (d - i) * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (0.5, "whoosh"), (b["i"], "boom"), (b["f"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["f"]:
            st = _ease(tq / 0.7)
            ctx.translate(*pc.shake(tq, b["i"], amp=16))
            pc.cam(ctx, 540, 1000, 1.0 + 0.03 * tq, k=0.0)
            mathura(ctx, tq, 0.4, storm=st)
            glow(ctx, 540, 620, 700, hexc("#FFE08A"), 0.6 * st)
            pc.rays(ctx, 540, 620, 18, 1500, "#FFF2C0", "#FFC24A", rot=tq * 0.12, a=0.34 * st)
            if tq < b["i"]:                                  # the tear of light
                w = 230 * _ease((tq - 0.2) / 0.7)
                r = random.Random(44)
                pts = [(540 - w * math.sin(math.pi * k / 9) + r.uniform(-20, 20), 440 + 48 * k) for k in range(10)]
                pts += [(540 + w * math.sin(math.pi * k / 9) + r.uniform(-20, 20), 440 + 48 * k) for k in range(9, -1, -1)]
                pc.cutout(ctx, lambda: form(ctx, pts, hexc("#FFFFFF"), hexc("#FFD86A"), (540, 440), (540, 900), k=0.02, w=0), edge=6)
            aath(ctx, 540, 700, 560, clamp((tq - b["i"]) / 0.4), tq)
            ctx.save()
            ctx.translate(540, 1600)
            ctx.scale(0.50, 0.50)
            ctx.translate(-540, -FG)
            rath(ctx, tq, mood="dread", dmood="shock", look=(0, -0.9), gallop=0.0)
            ctx.restore()
            ctx.restore()
            if tq < b["i"]:
                pc.label(ctx, 540, 320, ["AAKASHVANI"], t - 0.1, red=("AAKASHVANI",), size=130, seed=5)
            else:
                pc.label(ctx, 540, 320, ["AATHVI", "SANTAAN"], t - b["i"], red=("AATHVI",), size=122, seed=6)
        else:
            u = tq - b["f"]
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 40, lerp(2.3, 2.6, clamp(u / 1.4)), k=1.0, ay=1060)
            mathura(ctx, tq, 0.4, storm=1.0)
            glow(ctx, 540, head_y(s) - 220, 420, hexc("#FFD86A"), 0.7)
            piece(ctx, lambda: kansa(ctx, 540, s, tq, mood="dread", joints=BACK, kinds=("open", "open"), look=(0, -0.9), shiver=0.4), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["TERA", "KAAL"], u + 0.05, red=("KAAL",), size=160, bg="#FFF2D0", seed=7)
            pc.pulse(ctx, u / 0.6)
        pc.tear_in(ctx, t, col="#F09A3E")
        pc.grain(ctx)


class Maut(Cued):
    """She looks at her brother, frightened; APNI: he no longer sees her, only the giant her shadow has become."""

    def beats(self, d):
        return {"a": self.cue("APNI", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["a"], "boom"), (b["a"] + 0.7, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["a"]) / 0.7)
        ctx.save()
        pc.cam(ctx, 540, lerp(1010, 1080, g), lerp(1.55, 1.0, g), k=0.35)
        red = mix(hexc("#D88A4E"), hexc("#7A0E1C"), g)
        pc.paper_sky(ctx, (mix(red, (0, 0, 0), 0.35), red, mix(red, hexc("#FFB06A"), 0.3), mix(red, hexc("#FFC88A"), 0.5)), seed=441, top=200, span=900)
        if g > 0:
            glow(ctx, 540, 800, 620, hexc("#FF5A2A"), 0.6 * g)
            bhavishya_chhaya(ctx, 540, 1720, lerp(0.92, 1.05, g), tq, col=(0.07, 0.01, 0.06), rim=hexc("#FF8A3A"))
        pc.torn_layer(ctx, 1500, mix(hexc("#8A4A2E"), hexc("#26060E"), g), seed=442, amp=7, jag=4)
        piece(ctx, lambda: devaki(ctx, 540, lerp(1.0, 0.72, g), tq, mood="shock", joints=NAMASTE, look=(0.2, 0.3), feet=1720), 540, tq, s=1.0, feet=1720, seed=2)
        if g > 0:                                            # his back at the edge, the way he sees it
            piece(ctx, lambda: kansa(ctx, 150, 0.98, tq, mood="dread", joints=FISTS, look=(0.9, -0.5), shiver=0.5, feet=1850), 150, tq, s=0.98, feet=1850,
                  enter=b["a"], side=-1, seed=1)
        ctx.restore()
        if tq < b["a"]:
            pc.label(ctx, 540, 320, ["BEHEN", "NAHI"], t - 0.02, red=("NAHI",), size=140, seed=8)
        else:
            pc.label(ctx, 540, 320, ["APNI", "MAUT"], t - b["a"], red=("MAUT",), size=150, bg="#FFF2D0", seed=9)
        pc.tear_in(ctx, t, col="#1A0E36")
        pc.grain(ctx)


class Kaid(Cued):
    """The gate drops before Devaki and Vasudeva; APNE: a colder cell and his own father."""

    def beats(self, d):
        return {"p": self.cue("APNE PITA", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.35, "whoosh"), (0.75, "boom"), (b["p"] + 0.3, "whoosh"), (b["p"] + 0.7, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["p"]:
            ctx.translate(*pc.shake(tq, 0.75, amp=14))
            pc.cam(ctx, 540, 1050, 1.0 + 0.03 * tq, k=0.0)
            karagar(ctx, tq)
            piece(ctx, lambda: vasudeva(ctx, 826, 1.0, tq, mood="sad", joints=CHAINED, kinds=("fist", "fist"), look=(-0.6, 0.2)), 826, tq, s=1.0, seed=4)
            piece(ctx, lambda: devaki(ctx, 254, 0.98, tq, mood="cry", joints=CHAINED, tear=clamp(tq / 1.2)), 254, tq, s=0.98, seed=2)
            chain(ctx, 254, 1156, 826, 1142, 150, n=22)
            bars(ctx, (tq - 0.3) / 0.45)
            ctx.restore()
            pc.label(ctx, 540, 320, ["BEDIYON", "MEIN", "DAALA"], t - 0.1, red=("BEDIYON",), size=108, seed=10)
        else:
            u = tq - b["p"]
            ctx.translate(*pc.shake(tq, b["p"] + 0.7, amp=14))
            pc.cam(ctx, 540, 1040, lerp(1.25, 1.4, clamp(u / 2.2)), k=0.4)
            karagar(ctx, tq, cold=1.0)
            piece(ctx, lambda: purush(ctx, 540, FG, 1.0, tq, "ugrasena_v4", mood="sad", robe=UG_ROBE, border=hexc("#8A6A2A"), joints=CHAINED, kinds=("fist", "fist"), down=True,
                                      look=(-0.2, 0.5)), 540, tq, s=1.0, seed=5)
            chain(ctx, 506, FG - 294, 1080, 960, 60, n=18)
            bars(ctx, (u - 0.25) / 0.45, rails=(700, 1500))
            ctx.restore()
            pc.label(ctx, 540, 320, ["APNE", "PITA", "BHI"], u, red=("PITA",), size=126, seed=11)
            pc.tear_in(ctx, u, col="#2A2432")
        pc.tear_in(ctx, t, col="#26060E")
        pc.grain(ctx)


class Chheh(Cued):
    """Six empty cradles, six lights going out; PHIR: one basket of light crosses the river under Shesh's hoods."""

    def beats(self, d):
        return {"p": self.cue("PHIR", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        n = max(1.2, b["p"] - 0.35)
        return [(0.02, "whoosh")] + [(0.25 + (n - 0.3) * k / 6, "soft_thud") for k in range(6)] + [(b["p"], "shankh"), (b["p"] + 0.4, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["p"]:
            n = max(1.2, b["p"] - 0.35)
            out = 6 * clamp((tq - 0.25) / (n - 0.3))
            pc.cam(ctx, 540, 1100, 1.0 + 0.03 * tq, k=0.0)
            pc.paper_sky(ctx, tuple(mix(hexc(a), hexc("#0A0C1A"), 0.8 * out / 6) for a in ("#3A2A4E", "#543456", "#7A4452", "#9A5A4A")), seed=451, top=200, span=1100)
            pc.torn_layer(ctx, 1620, mix(hexc("#5A3440"), hexc("#0C0C18"), out / 6), seed=452, amp=7, jag=4)
            for k in range(6):
                jhoola(ctx, 200 + 340 * (k % 3), 960 + 440 * (k // 3), 1.12, tq, 1 - clamp(out - k), k)
            ctx.restore()
            pc.label(ctx, 540, 320, ["CHHEH", "SANTAANEN"], t + 0.05, red=("CHHEH",), size=122, seed=12)
        else:
            u = tq - b["p"]
            vx = lerp(470, 580, clamp(u / 2.4))
            s, feet = 1.02, 1790 + 8 * math.sin(tq * 3)
            pc.cam(ctx, 540, 1080, lerp(1.12, 1.0, _ease(u / 1.0)), k=0.1)
            yamuna(ctx, tq)
            bx, by = vx, feet - 990 * s
            glow(ctx, bx, by - 20, 560, hexc("#FFE08A"), 0.95)

            def shesh():
                for k in (-2, 2, -1, 1, 0):
                    an = k * 0.40
                    hx, hy = bx + 250 * math.sin(an), by + 110 - 330 * math.cos(an)
                    m.tube(ctx, [(bx + 250, by + 860), (bx + 230 + 10 * k, by + 220), (lerp(bx + 200, hx, 0.6), hy + 130), (hx, hy + 20)], [30, 27, 23, 18],
                           (hexc("#8AB8D0"), hexc("#3A6A94"), hexc("#12304E")), layers=6)
                    ctx.save()
                    ctx.translate(hx, hy)
                    ctx.rotate(an * 0.7 + 0.03 * math.sin(tq * 2 + k))
                    form(ctx, [(-24, 60), (-62, 10), (-46, -46), (0, -70), (46, -46), (62, 10), (24, 60)], hexc("#A8D0E4"), hexc("#2A5880"), (0, -70), (0, 60), k=0.18, w=1.6)
                    for e in (-1, 1):
                        circle(ctx, e * 17, -28, 6, hexc("#FFE27A"))
                    form(ctx, [(0, -8), (13, 12), (0, 34), (-13, 12)], GOLD_L, GOLD_D, (0, -8), (0, 34), w=0.8)
                    ctx.restore()
            pc.cutout(ctx, shesh, edge=5)

            def tokri(c):
                form(c, [(-120, -1004), (-92, -930), (92, -930), (120, -1004)], hexc("#E8B060"), hexc("#7A4212"), (0, -1004), (0, -930), k=0.08, w=1.8)
                for k in range(7):
                    line(c, [(-104 + 34 * k, -1000), (-88 + 29 * k, -934)], hexc("#8A5218"), 4)
                form(c, [(-112, -1002), (-60, -1040), (0, -1026), (62, -1044), (112, -1002), (0, -990)], hexc("#FFE27A"), hexc("#E09A1E"), (0, -1040), (0, -990), k=0.18, w=1.4)
                form(c, [(30, -1030), (54, -1090), (86, -1112), (78, -1066), (48, -1020)], hexc("#3AB08A"), hexc("#0E4A6A"), (30, -1030), (86, -1110), k=0.2, w=1)
                circle(c, 70, -1084, 9, hexc("#2E5EDC"))
            piece(ctx, lambda: vasudeva(ctx, vx, s, tq, mood="bhav", joints=CARRY, kinds=("open", "open"), front=tokri, feet=feet), vx, tq, s=s * 1.08, feet=feet, seed=4)
            for k in range(3):
                pc.torn_layer(ctx, 1480 + 110 * k + 14 * math.sin(tq * 2.8 + k * 1.7), ("#2A5490", "#1E4078", "#142C5A")[k], seed=426 + k, amp=22, wave=0.018, jag=3, shadow=0.3)
            ctx.restore()
            pc.label(ctx, 540, 320, ["KRISHNA", "BACH", "GAYE"], u, red=("KRISHNA",), size=102, seed=13)
            pc.tear_in(ctx, u, col="#0A0C1A")
        pc.tear_in(ctx, t, col="#141A2C")
        pc.grain(ctx)


class Saamne(Cued):
    """Kansa high on his throne from behind the crowd; WE: Krishna stands in the blazing gate, calm."""

    def beats(self, d):
        return {"w": self.cue("WE MERE", d * 0.36)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["w"], "shankh"), (b["w"] + 0.6, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["w"]:
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 340, lerp(1.45, 1.62, clamp(tq / b["w"])), k=1.0, ay=1080)
            pc.paper_sky(ctx, ("#1A0A2A", "#3A1444", "#6A2448", "#A84A3A"), seed=461, top=300, span=900)

            def gaddi():
                form(ctx, [(290, 1720), (270, 980), (360, 760), (540, 660), (720, 760), (810, 980), (790, 1720)], hexc("#6A6480"), hexc("#17131F"), (270, 0), (810, 0), k=0.1, w=2)
                form(ctx, [(340, 1700), (330, 1000), (420, 830), (540, 760), (660, 830), (750, 1000), (740, 1700)], hexc("#B82A3E"), hexc("#4A0614"), (0, 760), (0, 1700), k=0.1, w=2)
                for d2 in (-1, 1):
                    form(ctx, [(540 + d2 * 180, 1330), (540 + d2 * 262, 1330), (540 + d2 * 262, 1700), (540 + d2 * 180, 1700)], hexc("#8A84A4"), hexc("#1A1526"), (0, 1330), (0, 1700), k=0.05, w=1.6)
                    circle(ctx, 540 + d2 * 221, 1310, 46, GOLD_D)
                    circle(ctx, 540 + d2 * 218, 1306, 39, GOLD_L)
                    gem(ctx, 540 + d2 * 221, 1310, 17, hexc("#D81E2A"))
                    circle(ctx, 540 + d2 * 130, 770, 20, GOLD_L)
                circle(ctx, 540, 690, 24, GOLD_L)
            pc.cutout(ctx, gaddi, edge=5)
            form(ctx, [(330, 1500), (750, 1500), (770, 1700), (310, 1700)], hexc("#D83A4E"), hexc("#5A0A1A"), (0, 1500), (0, 1700), k=0.06, w=1.6)
            piece(ctx, lambda: kansa(ctx, 540, s, tq, mood="firm", joints=SEATED, down=True, feet=FG - 90, look=(0, 0.2)), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["PHIR", "EK", "DIN"], t - 0.02, red=("EK",), size=126, seed=14)
        else:
            u = tq - b["w"]
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.16, clamp(u / 2.0)), k=0.1)
            rangbhoomi(ctx, tq)
            glow(ctx, 540, 960, 420, hexc("#FFF6D0"), 0.8)
            piece(ctx, lambda: m.krishna(ctx, 540, 1620, 0.98, tq, pose="stand", halo=1.0), 540, tq, s=0.98, wide=1.2, feet=1620, seed=3)
            # Kansa's shoulder at the bottom corner, small against the light
            piece(ctx, lambda: kansa(ctx, 130, 0.92, tq, mood="dread", joints=BACK, kinds=("open", "open"), look=(0.9, 0), feet=1940, shiver=0.3), 130, tq, s=0.92, feet=1940,
                  enter=b["w"] + 0.35, side=-1, seed=1)
            ctx.restore()
            pc.bits(ctx, tq, n=22, seed=46, cols=("#FFE08A", "#FFF2D0", "#8AB4FF"), fall=-60, drift=40, size=(5, 11))
            pc.label(ctx, 540, 320, ["MERE", "SAAMNE"], u, red=("SAAMNE",), size=134, seed=15)
            pc.tear_in(ctx, u, col="#4A0614")
        pc.tear_in(ctx, t, col="#142C5A")
        pc.grain(ctx)


class Sawaal(Cued):
    """He stands alone: on one side the beam from the sky, on the other his own shadow, bigger than he is."""

    def beats(self, d):
        return {"y": self.cue("YA MERE", d * 0.6)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.5, "shimmer"), (b["y"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.0
        g = _ease((tq - b["y"]) / 0.6)
        ctx.save()
        pc.cam(ctx, 500, head_y(s) + lerp(210, 170, g), lerp(1.34, 1.56, clamp(tq / d)), k=1.0, ay=1130)
        pc.paper_sky(ctx, ("#120A26", "#22123E", "#3A1C4E", "#54284E"), seed=471, top=300, span=1000)
        for x, w0, a in ((330, 70, 0.30), (330, 34, 0.45)):          # the beam that spoke
            ctx.move_to(x - w0 * 0.6, -200)
            ctx.line_to(x + w0 * 0.6, -200)
            ctx.line_to(x + w0 * 3.6, 1700)
            ctx.line_to(x - w0 * 3.6, 1700)
            ctx.close_path()
            ctx.set_source_rgba(1.0, 0.86, 0.45, a * lerp(1.0, 0.45, g))
            ctx.fill()
        if g > 0:
            ctx.push_group()
            m.silhouette(ctx, lambda: kansa(ctx, 700, 1.42, tq, joints=BACK, kinds=("open", "open"), feet=FG + 330), (0.72, 0.03, 0.09), rim=hexc("#FF6A4A"))
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.92 * g)
        pc.torn_layer(ctx, 1480, "#1C0E2E", seed=472, amp=7, jag=4, shadow=0.4)
        piece(ctx, lambda: kansa(ctx, 470, s, tq, mood="hollow", joints=REST, look=(lerp(-0.6, 0.0, g), lerp(-0.5, 0.1, g))), 470, tq, s=s, seed=1)
        ctx.restore()
        pc.label(ctx, 540, 320, ["BHAVISHYAVANI?"], t - 0.05, size=120, seed=16)
        pc.label(ctx, 540, 1480, ["YA", "MERA", "DAR?"], t - b["y"], red=("DAR?",), size=128, bg="#FFF2D0", seed=17)
        pc.tear_in(ctx, t, col="#A86A3A")
        pc.grain(ctx)


SCENES = [Hook, Vidaai, Akash, Maut, Kaid, Chheh, Saamne, Sawaal]
SCENE_CLASSES = {"hook": Hook, "vidaai": Vidaai, "akash": Akash, "maut": Maut, "kaid": Kaid, "chheh": Chheh, "saamne": Saamne, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Kansa Ne Behen Devaki Ko Kaid Kyun Kiya? Villain Ki Side 4 #shorts",
        "Kansa: Bhavishyavani Ya Dar? Villain Ki Side 4 #shorts",
        "Krishna Ke Mama Kansa Ki Side Suno | Villain Ki Side 4 #shorts",
    ],
    "thumb_text": "AATHVI SANTAAN",
    "queries": ["kansa ne behen devaki ko kaid kyun kiya", "kansa aur devaki", "kansa bhavishyavani"],
    "description": (
        "Kansa ne behen Devaki ko kaid kyun kiya? Krishna ke mama Kansa ki kahani, uski apni zubaani.\n"
        "Villain Ki Side, Episode 4: Kansa aur Devaki, ek bhavishyavani aur ek dar.\n\n"
        "Kansa apni behen Devaki ki vidaai ka rath khud chala raha tha. Tabhi aakashvani hui: iski aathvi santaan tera kaal banegi. "
        "Usne Devaki aur Vasudev ko bediyon mein daala, apne pita Ugrasen ko bhi kaid kiya. Phir bhi Krishna bach gaye, aur ek din "
        "Mathura ki rangbhoomi mein uske saamne khade the.\n\n"
        "Srot: Shrimad Bhagavat Puran, skandh 10, adhyay 1, 2 aur 44. Kansa ki zubaani wala andaaz kalpanik hai.\n\n"
        "Kansa ko bhavishyavani ne mitaaya, ya uske dar ne? Comment mein likhiye."
    ),
    "tags": ["kansa", "kansa ki kahani", "kansa aur devaki", "kansa bhavishyavani", "krishna janm katha", "devaki vasudev", "krishna aur kansa", "villain ki side",
             "कंस की कहानी", "देवकी", "कृष्ण जन्म", "divya rahasya"],
    "hashtags": ["#Shorts", "#Krishna", "#Kansa"],
    "pinned_comment": "Kansa ko kisne mitaaya: bhavishyavani ne, ya uske apne dar ne? Ek shabd mein likhiye 👇",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 40, 2.85, k=1.0, ay=1200)
    mathura(ctx, tq, 0.4, storm=1.0)
    glow(ctx, 540, head_y(s) - 120, 420, hexc("#FFB04A"), 0.7)
    piece(ctx, lambda: kansa(ctx, 540, s, tq, mood="dread", joints=BACK, kinds=("open", "open"), look=(0, -0.8)), 540, 0.0, s=s, seed=1)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.88)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for txt, y, size, c, sw in (("AATHVI", 210, 230, GOLD_A, 20), ("SANTAAN!", 420, 200, (1, 1, 1), 20)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["VILLAIN", "KI", "SIDE", "4"], 1.0, red=("VILLAIN",), size=92, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
