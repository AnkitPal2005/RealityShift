"""Villain Ki Side, Episode 5: Main Ashwatthama Hoon (~36 s, 8 scenes). PAPER CUT-OUT, the villain tells it himself.

Slot: Sun 3 Jan 2027. Script given in chat 29 Dec 2026.

  1. hook     - A lone cloaked walker before a huge moon; MUJHE: his face under the hood, the dark hollow where the gem was
  2. jhooth   - The battlefield passes the rumour from mouth to mouth, torn slip after torn slip
  3. drona    - Drona lays down his bow; AUR USI: white light, only the bow and his beads are left
  4. shok     - The son arrives alive, gem shining, too late: he kneels by his father's bow
  5. shivir   - Night camp: tents, torches, his shadow growing over the cloth, his eyes
  6. paanch   - Five beds, five lamps; SUBAH: five empty beds, thin smoke, grey dawn
  7. shaap    - Krishna's raised hand, the gem leaves his brow; TEEN: he walks as forest, fort and city pass
  8. sawaal   - His face between two memories: his father's hand / five dead lamps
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
from core.devta import gem
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_24_himmat import DRONA_ROBE, bow
from kathas.villain_01_shakuni import REST, _ease, dim, head_y, piece

# ============================================================ settings
TOPIC = "VILLAIN KI SIDE 5 MAIN ASHWATTHAMA HOON DRONA KA BETA TEEN HAZAAR SAAL"
OUTPUTS = {"edge": "villain_05_ashwatthama_short.mp4", "files": "villain_05_ashwatthama_short.mp4"}
MUSIC_STYLE = "ambient"
MUSIC_BPM = 60
MUSIC_SEED = 3005
MUSIC_VOLUME = 0.14
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42
LENGTH_TEST_WORDS = 110


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Mahabharata, Drona Parva: a false report of Ashwatthama's death makes Drona lay down his arms, and he is killed "
    "(en.wikipedia.org/wiki/Ashvatthama, read 29 Dec 2026).",
    "Mahabharata, Sauptika Parva: Ashwatthama's night attack on the camp, in which Draupadi's five sons die; he loses the gem on his "
    "forehead and Krishna's curse is to wander alone for 3,000 years (en.wikipedia.org/wiki/Sauptika_Parva, read 29 Dec 2026).",
    "Note: the first-person voice and the pictures of his wandering are imagined; the night attack is shown only through symbols.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "A lone cloaked walker before a huge moon; then his face under the hood",
     "vo": [("open", [("मैं अश्वत्थामा हूं।", "MAIN ASHWATTHAMA HOON."), ("मुझे मौत नहीं मिली।", "MUJHE MAUT NAHI MILI."),
                      ("उससे बड़ी सज़ा मिली।", "USSE BADI SAZA MILI.")], 0.14)]},
    {"key": "jhooth", "text": "", "visual": "The rumour passes across the battlefield on torn slips of paper",
     "vo": [("tell", [("युद्ध में एक झूठ फैला।", "YUDDH MEIN EK JHOOTH PHAILA."), ("अश्वत्थामा मारा गया।", "ASHWATTHAMA MAARA GAYA.")], 0.14)]},
    {"key": "drona", "text": "", "visual": "Drona lays down his bow; white light; only the bow and his beads are left",
     "vo": [("low", [("यह सुनकर मेरे पिता द्रोण ने,", "YEH SUNKAR MERE PITA DRONA NE,"), ("शस्त्र रख दिए।", "SHASTRA RAKH DIYE."),
                     ("और उसी पल, उनका वध हो गया।", "AUR USI PAL, UNKA VADH HO GAYA.")], 0.16)]},
    {"key": "shok", "text": "", "visual": "The son arrives alive and too late, and kneels beside his father's bow",
     "vo": [("low", [("मैं ज़िंदा था।", "MAIN ZINDA THA."), ("और मेरे पिता, मेरे ही शोक में चले गए।", "AUR MERE PITA, MERE HI SHOK MEIN CHALE GAYE.")], 0.14)]},
    {"key": "shivir", "text": "", "visual": "Night camp: tents, torches, his shadow growing over the cloth",
     "vo": [("build", [("बदले की आग में,", "BADLE KI AAG MEIN,"), ("मैं रात को शत्रु के शिविर में घुसा।", "MAIN RAAT KO SHATRU KE SHIVIR MEIN GHUSA.")], 0.14)]},
    {"key": "paanch", "text": "", "visual": "Five beds with five lamps; at dawn five empty beds and thin smoke",
     "vo": [("low", [("वहां द्रौपदी के पांच बेटे थे।", "WAHAN DRAUPADI KE PAANCH BETE THE."), ("सुबह, उनमें से कोई नहीं बचा।", "SUBAH, UNMEIN SE KOI NAHI BACHA.")], 0.18)]},
    {"key": "shaap", "text": "", "visual": "Krishna raises his hand, the gem leaves the brow; then he walks as ages pass",
     "vo": [("punch", [("तब कृष्ण ने शाप दिया।", "TAB KRISHNA NE SHAAP DIYA."), ("तीन हज़ार साल भटकोगे।", "TEEN HAZAAR SAAL BHATKOGE."), ("अकेले।", "AKELE.")], 0.16)]},
    {"key": "sawaal", "text": "", "visual": "His face between his father's hand and five dead lamps",
     "vo": [("ask", [("मेरा दर्द सच्चा था।", "MERA DARD SACHCHA THA."), ("पर क्या, मेरा बदला सही था?", "PAR KYA, MERA BADLA SAHI THA?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"ASHWATTHAMA": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF"), "DRONA": GOLD_A})

FG = 1660

# ============================================================ cast (keys suffixed _v5)
AS_SKIN = (hexc("#E6B286"), hexc("#B27A4E"), hexc("#56301A"))
AW_SKIN = (hexc("#C8B09C"), hexc("#8E7462"), hexc("#3A2A24"))
AS_ROBE = (hexc("#F07A4A"), hexc("#A8301A"), hexc("#3E0A08"))
AW_ROBE = (hexc("#8A8C96"), hexc("#4E505C"), hexc("#1A1B24"))
CLOAK = (hexc("#5E6474"), hexc("#1B1E2A"))
MANI = hexc("#38C8F0")
STATE = {"mani": 1.0}         # 1 = the gem sits on the young man's brow, 0 = only the mark; every draw sets it first

p.MOODS.setdefault("tired", (0.36, 0.5, 6.0, 0.5, 0.0, 2.8))


def _mark(ctx, a=1.0):
    """The hollow the gem left: a dark star with a dull ember edge. No wound is drawn."""
    form(ctx, [(0, -52), (8, -42), (15, -35), (8, -28), (0, -17), (-8, -28), (-15, -35), (-8, -42)], mix(hexc("#6A2A1E"), hexc("#2A1014"), 0.5), hexc("#0E0508"),
         (0, -52), (0, -17), k=0.06, w=1.2)
    for k in range(5):
        an = k * math.tau / 5 + 0.3
        line(ctx, [(13 * math.cos(an), -35 + 13 * math.sin(an)), (22 * math.cos(an), -35 + 19 * math.sin(an))], hexc("#5A241C"), 1.6, 0.7 * a)


def head_ashw(ctx, t):
    """Young Ashwatthama: thick loose black hair in a half knot, light beard, red war-band, the blue gem on his brow."""
    hi, lo = hexc("#3E3236"), hexc("#0B080C")
    for d in (-1, 1):
        form(ctx, [(d * 32, -56), (d * 58, -40), (d * 66, 0), (d * 78, 46), (d * 84, 96), (d * 62, 104), (d * 50, 60), (d * 44, 10)], hi, lo, (-70, -40), (70, 100), w=1)
        for k in range(3):
            ctx.move_to(d * (50 + 5 * k), -20)
            ctx.curve_to(d * (60 + 5 * k), 20, d * (54 + 6 * k), 50, d * (64 + 5 * k), 92)
            stroke(ctx, hexc("#6A5A60"), 1.6, 0.6)
    form(ctx, [(-16, -84), (-24, -112), (0, -130), (26, -114), (16, -84)], hi, lo, (0, -130), (0, -84), k=0.2, w=1)
    line(ctx, [(-17, -88), (17, -88)], hexc("#C82A2A"), 8)
    form(ctx, [(-47, -14), (-54, -50), (-34, -84), (0, -94), (34, -84), (54, -50), (47, -14), (32, -52), (0, -60), (-32, -52)], hi, lo, (-44, -90), (44, -14), k=0.16, w=1)
    form(ctx, [(-43, 4), (-40, 32), (-24, 53), (0, 60), (24, 53), (40, 32), (43, 4), (33, 27), (17, 43), (0, 46), (-17, 43), (-33, 27)], hi, lo, (-40, 0), (40, 60), k=0.14, w=0.8)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 14, 22), (d * 31, 27), (d * 14, 32), (0, 30)], hi, lo, (0, 20), (0, 34), w=0.6)
        circle(ctx, d * 49, 24, 5, GOLD_L)
    if STATE["mani"] > 0.02:
        glow(ctx, 0, -36, 34, MANI, 0.55 * STATE["mani"])
        form(ctx, [(0, -54), (15, -37), (0, -19), (-15, -37)], GOLD_L, GOLD_D, (0, -54), (0, -19), k=0.08, w=1.1)
        gem(ctx, 0, -37, 9, MANI)
    else:
        _mark(ctx)


def head_bhatka(ctx, t):
    """The wanderer: long ash-grey hair and beard, a ragged hood, the empty mark on his brow."""
    hi, lo = hexc("#B4B2B8"), hexc("#4A4850")
    for d in (-1, 1):
        form(ctx, [(d * 34, -44), (d * 50, -20), (d * 54, 20), (d * 66, 70), (d * 58, 128), (d * 44, 92), (d * 42, 20)], hi, lo, (-60, -40), (60, 110), w=1)
    form(ctx, [(-44, 0), (-43, 36), (-34, 70), (-22, 108), (-10, 96), (0, 134), (11, 98), (22, 112), (34, 70), (43, 36), (44, 0), (33, 27), (17, 44), (0, 47), (-17, 44), (-33, 27)],
         hi, lo, (-40, 0), (40, 130), k=0.10, w=1)
    for k in range(-3, 4):
        line(ctx, [(k * 9, 54 - abs(k) * 4), (k * 8, 92 - abs(k) * 7)], hexc("#76747C"), 1.6, 0.7)
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 22), (d * 32, 30), (d * 36, 44), (d * 16, 34), (0, 31)], hi, lo, (0, 20), (0, 44), w=0.7)
    form(ctx, [(-47, -20), (-44, -52), (0, -66), (44, -52), (47, -20), (32, -48), (0, -56), (-32, -48)], hi, lo, (-44, -60), (44, -20), k=0.16, w=0.9)
    _mark(ctx)
    sw = 4 * math.sin(t * 1.8)
    form(ctx, [(-96, 118), (-84, 40), (-78, -30), (-54, -92), (0, -122), (54, -92), (78, -30), (84, 40), (96 + sw, 118), (62, 100), (57, 30), (54, -24), (34, -62), (0, -74),
               (-34, -62), (-54, -24), (-57, 30), (-62, 100)], *CLOAK, (-60, -110), (70, 100), k=0.13, w=1.8)
    for d in (-1, 1):
        for k in range(3):
            ctx.move_to(d * (22 + 12 * k), -100 + 12 * k)
            ctx.curve_to(d * (52 + 8 * k), -70 + 16 * k, d * (64 + 6 * k), 0, d * (64 + 8 * k), 80)
            stroke(ctx, hexc("#0E1018"), 2.6, 0.5)


p.CAST.update({"ashw_v5": (AS_SKIN, p.SARI, p.BLOUSE), "bhatka_v5": (AW_SKIN, p.SARI, p.BLOUSE)})
p.HEADS.update({"ashw_v5": head_ashw, "bhatka_v5": head_bhatka})

STAFF = ((-126, -570), (-110, -464), (150, -600), (176, -690))
SWORD = ((-140, -580), (-90, -480), (150, -600), (180, -520))
KNEEL = ((-130, -570), (-70, -440), (130, -570), (70, -440))
LAYBOW = ((-130, -560), (-70, -430), (130, -560), (70, -430))
SHAAP = ((-126, -570), (-110, -464), (164, -690), (230, -830))


def _sword(c, x, y, rot=2.5):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    form(c, [(-12, -26), (-15, -230), (2, -300), (16, -230), (12, -26)], hexc("#E8EEF8"), hexc("#5A6680"), (-16, 0), (16, 0), k=0.05, w=1.4)
    form(c, [(-40, -30), (40, -30), (34, -14), (-34, -14)], GOLD_L, GOLD_D, (0, -30), (0, -14), k=0.1, w=1.2)
    form(c, [(-8, -14), (8, -14), (8, 40), (-8, 40)], hexc("#6A2A1A"), hexc("#2A0C08"), (-8, 0), (8, 0), k=0.05, w=1)
    c.restore()


def ashw(ctx, x, s, t, mood="calm", joints=REST, kinds=("relaxed", "relaxed"), flip=False, down=False, feet=FG, look=(0, 0), sword=False, mani=1.0, tear=0.0, shiver=0.0):
    """The young warrior: red robe, leather straps with bronze plates."""
    STATE["mani"] = mani

    def front(c):
        for d in (-1, 1):
            form(c, [(d * 40, -728), (d * 90, -726), (d * 114, -684), (d * 104, -640), (d * 74, -660), (d * 52, -700)], hexc("#C88A4A"), hexc("#4A2410"), (0, -730), (0, -640), k=0.16, w=1.5)
            circle(c, d * 84, -690, 10, GOLD_L)
        if sword:
            _sword(c, joints[3][0], joints[3][1])
            m.hand(c, joints[3][0], joints[3][1], math.atan2(joints[3][1] - joints[2][1], joints[3][0] - joints[2][0]) + math.pi / 2, AS_SKIN, "fist", 1.0, 1)
    purush(ctx, x, feet, s, t, "ashw_v5", mood=mood, robe=AS_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, down=down, front=front, look=look, tear=tear, shiver=shiver)


def bhatka(ctx, x, s, t, mood="tired", flip=False, feet=FG, look=(0, 0), staff=True, tear=0.0):
    """The wanderer with his torn cloak and a staff."""
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(-s if flip else s, s)
    wv = 12 * math.sin(t * 1.6)
    hem = [(170 + wv, -96), (120 + wv, -46), (84 + wv, -92), (40, -40), (0, -88), (-44, -44), (-90 + wv, -90), (-130 + wv, -42), (-172 + wv, -100)]
    form(ctx, [(-70, -724), (70, -724), (136, -640), (156 + wv, -400)] + hem + [(-156 + wv, -400), (-136, -640)], *CLOAK, (-130, -700), (140, -100), k=0.07, w=1.8)
    ctx.restore()

    def front(c):
        for d in (-1, 1):
            form(c, [(d * 20, -722), (d * 96, -712), (d * 134, -640), (d * 138, -470), (d * 116, -380), (d * 92, -440), (d * 74, -560), (d * 44, -660)], *CLOAK,
                 (0, -720), (d * 130, -400), k=0.12, w=1.6)
        if staff:
            sx, sy = STAFF[3]
            line(c, [(sx + 10, sy - 330), (sx - 8, 6)], hexc("#22140C"), 24)
            line(c, [(sx + 8, sy - 330), (sx - 10, 6)], hexc("#8A6038"), 13)
            m.hand(c, sx, sy, 0.2, AW_SKIN, "fist", 1.1, 1)
    purush(ctx, x, feet, s, t, "bhatka_v5", mood=mood, robe=AW_ROBE, border=hexc("#2A2C38"), joints=STAFF if staff else REST, kinds=("relaxed", "fist"), flip=flip, front=front,
           look=look, tear=tear)


def drona(ctx, x, s, t, mood="sad", joints=LAYBOW, kinds=("open", "open"), down=False, feet=FG, look=(0, 0), tear=0.0, flip=False):
    purush(ctx, x, feet, s, t, "drona", mood=mood, robe=DRONA_ROBE, border=hexc("#7A1A0A"), joints=joints, kinds=kinds, down=down, look=look, tear=tear, flip=flip)


# ============================================================ paper worlds
def viraan(ctx, tq, drift=0.0):
    """The cold empty land: one enormous moon, black dead trees, ridges, snow."""
    pc.paper_sky(ctx, ("#0C1424", "#16283C", "#24465A", "#4A7A86"), seed=501, top=140, span=900)
    glow(ctx, 540, 900, 620, hexc("#D8F0F4"), 0.55)
    pc.disc(ctx, 540, 900, 330, "#E8F0EA")
    for x, y, r in ((430, 800, 50), (640, 980, 70), (600, 760, 28), (420, 1010, 34)):
        circle(ctx, x, y, r, hexc("#C8D8D4"), 0.7)
    pc.torn_layer(ctx, 1190, "#1E3A48", seed=502, amp=44, jag=4)
    for x, h, d in ((90, 620, 1), (1000, 700, -1)):
        x -= drift * 40
        for w, c in ((34, hexc("#0A121A")),):
            line(ctx, [(x, 1500), (x + 14 * d, 1500 - h * 0.5), (x - 6 * d, 1500 - h)], c, w)
        for k in range(6):
            yy = 1500 - h * (0.42 + 0.1 * k)
            sg = 1 if k % 2 else -1
            line(ctx, [(x + 6 * d, yy), (x + sg * (90 - 8 * k), yy - 80), (x + sg * (130 - 8 * k), yy - 170)], hexc("#0A121A"), 13 - k)
            line(ctx, [(x + sg * (90 - 8 * k), yy - 80), (x + sg * (150 - 8 * k), yy - 90)], hexc("#0A121A"), 7)
    pc.torn_layer(ctx, 1430, "#C8DCE0", seed=503, amp=22, jag=4)
    pc.torn_layer(ctx, 1640, "#8AA8B4", seed=504, amp=14, jag=4)


def snow(ctx, tq, n=60, a=0.9):
    r = random.Random(505)
    for _ in range(n):
        x, y, z = r.uniform(0, W), r.uniform(0, H), r.uniform(3, 9)
        circle(ctx, (x + 60 * math.sin(tq * 0.9 + y) - tq * 60) % W, (y + tq * 130 * z / 6) % H, z, (1, 1, 1), a)


def rann(ctx, tq, grey=0.0):
    """Kurukshetra in dust: ochre sky, a low copper sun, broken wheels and flags."""
    cols = ("#7A4A2A", "#B8763A", "#E0A858", "#F4D49A")
    pc.paper_sky(ctx, tuple(mix(hexc(c), hexc("#5A5E70"), grey) for c in cols), seed=511, top=130, span=900)
    pc.disc(ctx, 780, 820, 90, mix(hexc("#FFE0A0"), hexc("#C8CCD8"), grey))
    pc.torn_layer(ctx, 1080, mix(hexc("#A86A3A"), hexc("#4A4C5C"), grey), seed=512, amp=26, jag=4)
    r = random.Random(513)
    dark = mix(hexc("#4A2412"), hexc("#22242E"), grey)
    for k in range(6):
        x, an, ln = 60 + 190 * k + r.uniform(-30, 30), r.uniform(-0.3, 0.3), r.uniform(190, 330)
        tx, ty = x + ln * math.sin(an), 1190 - ln * math.cos(an)
        line(ctx, [(x, 1190), (tx, ty)], dark, 8)
        if k % 2:
            wv = 9 * math.sin(tq * 4 + k)
            form(ctx, [(tx, ty), (tx + 90, ty + 18 + wv), (tx + 58, ty + 42), (tx + 84, ty + 70 + wv), (tx, ty + 72)], mix(hexc("#D8432E"), hexc("#6A6472"), grey), dark, (tx, ty), (tx, ty + 70), w=1)

    def wheel():
        ctx.save()
        ctx.translate(180, 1290)
        ctx.scale(1, 0.92)
        for rr, w, c in ((130, 26, dark), (130, 14, mix(hexc("#A8642E"), hexc("#5A5C6C"), grey))):
            ctx.new_sub_path()
            ctx.arc(0, 0, rr, 0, math.tau)
            stroke(ctx, c, w)
        for k in range(10):
            if k != 3:
                line(ctx, [(0, 0), (122 * math.cos(k * 0.628), 122 * math.sin(k * 0.628))], mix(hexc("#8A4E22"), hexc("#4A4C5A"), grey), 11)
        circle(ctx, 0, 0, 26, mix(hexc("#D8A04A"), hexc("#7A7C8A"), grey))
        ctx.restore()
    pc.torn_layer(ctx, 1210, mix(hexc("#C88A4E"), hexc("#5A5C6C"), grey), seed=514, amp=12, jag=4)
    pc.cutout(ctx, wheel, edge=4)
    pc.torn_layer(ctx, 1400, mix(hexc("#A8683A"), hexc("#44465A"), grey), seed=515, amp=10, jag=4)
    pc.torn_layer(ctx, 1640, mix(hexc("#7E4A28"), hexc("#2E303E"), grey), seed=516, amp=8, jag=4)


def sainik(ctx, x, feet, s, tq, k, whisper=0.0, flip=False):
    """A foot soldier as a two-tone paper figure: helmet, shield, spear; leans over to whisper."""
    ctx.save()
    ctx.translate(x, feet)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(0.10 * whisper + 0.01 * math.sin(tq * 3 + k))
    c1, c2 = ((hexc("#C8584A"), hexc("#5A1814")), (hexc("#5A88B8"), hexc("#1A3254")), (hexc("#D8A04A"), hexc("#6A3E10")))[k % 3]
    line(ctx, [(96, 0), (96, -800)], hexc("#3A1E0E"), 12)
    form(ctx, [(82, -790), (96, -880), (110, -790)], hexc("#E8ECF4"), hexc("#6A7488"), (82, 0), (110, 0), w=1)
    for d in (-1, 1):
        form(ctx, [(d * 12, -300), (d * 60, -300), (d * 52, 0), (d * 16, 0)], hexc("#A87850"), hexc("#4A2A18"), (0, -300), (0, 0), k=0.04, w=1.4)
    form(ctx, [(-74, -590), (74, -590), (90, -260), (0, -230), (-90, -260)], c1, c2, (-70, -590), (80, -240), k=0.10, w=1.6)
    form(ctx, [(-50, -600), (50, -600), (56, -690), (30, -740), (-30, -740), (-56, -690)], hexc("#DCA276"), hexc("#8A5432"), (-50, -740), (50, -600), k=0.18, w=1.6)
    form(ctx, [(-64, -676), (-62, -736), (0, -790), (62, -736), (64, -676), (0, -696)], hexc("#D8DCE8"), hexc("#5A6278"), (-60, -790), (60, -676), k=0.18, w=1.6)
    line(ctx, [(0, -790), (0, -826)], c1, 14)
    for d in (-1, 1):
        circle(ctx, d * 21 + 8, -666, 10, hexc("#FFF6EA"))
        circle(ctx, d * 21 + 11, -665, 5.5, hexc("#1A0E0A"))
        line(ctx, [(d * 21 - 4, -683), (d * 21 + 20, -684)], hexc("#2A140C"), 5)
        form(ctx, [(12, -646), (12 + d * 18, -650), (12 + d * 36, -640), (12 + d * 16, -638), (12, -639)], hexc("#3E2418"), hexc("#160A06"), (0, -650), (0, -636), w=0.7)
    ctx.save()
    ctx.translate(12, -624)
    ctx.scale(1, 0.4 + 0.8 * abs(math.sin(tq * 9 + k)))
    circle(ctx, 0, 0, 10, hexc("#4A1210"))
    ctx.restore()
    circle(ctx, -58, -410, 84, c2)
    circle(ctx, -58, -410, 70, c1)
    circle(ctx, -58, -410, 18, GOLD_L)
    ctx.restore()


def mala(ctx, x, y, s=1.0):
    """Drona's rudraksha beads lying on the ground."""
    for k in range(22):
        an = k * math.tau / 22
        circle(ctx, x + 3 + 96 * s * math.cos(an), y + 5 + 34 * s * math.sin(an) + 6 * math.sin(3 * an), 14 * s, (0.1, 0.04, 0.02), 0.5)
        circle(ctx, x + 96 * s * math.cos(an), y + 34 * s * math.sin(an) + 6 * math.sin(3 * an), 12.5 * s, hexc("#7A3A1C"))
        circle(ctx, x - 3 + 96 * s * math.cos(an), y - 4 + 34 * s * math.sin(an) + 6 * math.sin(3 * an), 5 * s, hexc("#C8844E"))


def tambu(ctx, x, y, w, h, c1, c2, lit, tq, seed=0):
    """A war tent, lit from inside."""
    def cloth():
        form(ctx, [(x - w / 2, y), (x - w * 0.42, y - h * 0.5), (x - w * 0.07, y - h), (x + w * 0.07, y - h), (x + w * 0.42, y - h * 0.5), (x + w / 2, y)], c1, c2, (x, y - h), (x, y), k=0.07, w=2)
        for k in (-2, -1, 1, 2):
            line(ctx, [(x + k * w * 0.02, y - h), (x + k * w * 0.20, y)], c2, 5, 0.6)
        form(ctx, [(x, y - h * 0.72), (x + w * 0.13, y), (x - w * 0.13, y)], mix(hexc("#2A1420"), hexc("#FFC86A"), lit), mix(hexc("#0E0810"), hexc("#D8701E"), lit), (x, y - h * 0.7), (x, y), k=0.03, w=1.4)
    pc.cutout(ctx, cloth, edge=4)
    line(ctx, [(x, y - h), (x, y - h - 70)], GOLD_D, 6)
    wv = 7 * math.sin(tq * 4 + seed)
    form(ctx, [(x, y - h - 70), (x + 66, y - h - 54 + wv), (x, y - h - 34)], hexc("#5AA0E0"), hexc("#1A3E74"), (x, 0), (x + 66, 0), w=0.9)
    if lit > 0:
        glow(ctx, x, y - h * 0.3, w * 0.5, hexc("#FFB04A"), 0.5 * lit * (0.9 + 0.1 * math.sin(tq * 10 + seed)))


def shivir_raat(ctx, tq):
    pc.paper_sky(ctx, ("#080818", "#14122E", "#2A1A44", "#54284E"), seed=521, top=130, span=860)
    r = random.Random(522)
    for k in range(44):
        circle(ctx, r.uniform(0, W), r.uniform(50, 800), r.uniform(1.4, 3.4), (1, 0.96, 0.9), 0.4 + 0.4 * math.sin(tq * 2 + k))
    pc.torn_layer(ctx, 1070, "#1E1430", seed=523, amp=30, jag=4)
    for x, y, w, h, l in ((160, 1200, 300, 300, 0.5), (900, 1190, 320, 320, 0.6), (530, 1210, 280, 270, 0.4)):
        tambu(ctx, x, y, w, h, hexc("#8A5A7A"), hexc("#2E1838"), l, tq, x)
    pc.torn_layer(ctx, 1210, "#2C1A38", seed=524, amp=9, jag=4)


def kaksh_paanch(ctx, tq, dawn=0.0):
    """Inside the big tent: striped cloth walls; dawn turns lamp-gold to ash blue."""
    a, b = hexc("#A8502E"), hexc("#7A8AA4")
    ctx.set_source_rgb(*mix(a, b, dawn))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(-1, 9):
        c = mix(hexc("#C8743E" if k % 2 else "#8A3A24"), hexc("#A8B4C8" if k % 2 else "#66748E"), dawn)
        ctx.move_to(540, 180)
        ctx.line_to(-80 + 155 * k, 1220)
        ctx.line_to(-80 + 155 * (k + 1), 1220)
        ctx.close_path()
        rgba(ctx, c)
        ctx.fill()
    line(ctx, [(540, 180), (540, 1220)], mix(hexc("#4A2410"), hexc("#3E4658"), dawn), 22)
    if dawn > 0:
        ctx.move_to(420, 1220)
        ctx.line_to(540, 640)
        ctx.line_to(660, 1220)
        ctx.close_path()
        rgba(ctx, hexc("#E4ECF6"), dawn)
        ctx.fill()
        glow(ctx, 540, 1000, 420, hexc("#E8F0FF"), 0.6 * dawn)
    pc.torn_layer(ctx, 1200, mix(hexc("#6A2A1A"), hexc("#4A566E"), dawn), seed=531, amp=6, jag=4)
    pc.torn_layer(ctx, 1560, mix(hexc("#4A1A12"), hexc("#343E54"), dawn), seed=532, amp=6, jag=4)


BEDS = ((195, 1300, 0.76), (520, 1290, 0.76), (845, 1300, 0.76), (300, 1600, 1.04), (730, 1600, 1.04))


def bistar(ctx, x, y, s, tq, k, lit):
    """A low camp bed seen from its foot end, a neatly folded colour cloth, a crown on the pillow, a lamp beside it."""
    cols = (("#F06A5A", "#8A1C1C"), ("#FFC84A", "#A8641A"), ("#6AC08A", "#1C5E3A"), ("#6AA8E8", "#1C4680"), ("#C88AE0", "#5A2A7A"))[k]
    q = 1 - lit
    c1, c2 = (mix(hexc(c), hexc("#5E6A82"), 0.62 * q) for c in cols)

    def cot():
        for d in (-1, 1):
            line(ctx, [(x + d * 120 * s, y), (x + d * 120 * s, y + 74 * s)], mix(hexc("#6A3A18"), hexc("#3A4256"), q), 20 * s)
        form(ctx, [(x - 140 * s, y + 24 * s), (x - 112 * s, y - 120 * s), (x + 112 * s, y - 120 * s), (x + 140 * s, y + 24 * s)], mix(hexc("#FFF2DA"), hexc("#B8C2D4"), q),
             mix(hexc("#C8A888"), hexc("#76829A"), q), (x, y - 120 * s), (x, y + 24 * s), k=0.04, w=2)
        form(ctx, [(x - 138 * s, y + 26 * s), (x - 126 * s, y - 44 * s), (x + 126 * s, y - 44 * s), (x + 138 * s, y + 26 * s)], c1, c2, (x, y - 44 * s), (x, y + 26 * s), k=0.04, w=2)
        form(ctx, [(x - 78 * s, y - 92 * s), (x - 70 * s, y - 136 * s), (x + 70 * s, y - 136 * s), (x + 78 * s, y - 92 * s)], mix(hexc("#FFFFFF"), hexc("#CCD4E2"), q),
             mix(hexc("#D8C0B0"), hexc("#8A94AA"), q), (x, y - 136 * s), (x, y - 92 * s), k=0.18, w=1.6)
    pc.cutout(ctx, cot, edge=4)
    ctx.save()
    ctx.translate(x, y - 84 * s)
    ctx.scale(0.72 * s, 0.72 * s)
    m.mukut(ctx, h=86, stone="#C8283A")
    ctx.restore()
    p.diya(ctx, x + 172 * s, y + 46 * s, 0.86 * s, tq, lit=lit, halo=0.6, seed=k)


def yug(ctx, tq, u):
    """Three ages sliding past behind him: forest, fort, today's city."""
    span = 1500
    off = u * 2 * span
    r = random.Random(541)
    pc.paper_sky(ctx, tuple(mix(mix(hexc(a), hexc(b), clamp(u * 2)), hexc(c), clamp(u * 2 - 1)) for a, b, c in
                            zip(("#1E4A4A", "#3E7A62", "#8AB07A", "#D8DCA0"), ("#5A2E3E", "#A85A3E", "#E8A050", "#FFD890"), ("#0A0E26", "#1A1E4A", "#3A2E6E", "#7A4A8A"))),
                 seed=542, top=130, span=900)
    ctx.save()
    ctx.translate(-off, 0)
    for k in range(9):                                       # forest
        x, h = -120 + 170 * k, r.uniform(560, 760)
        line(ctx, [(x, 1420), (x, 1420 - h)], hexc("#2A2418"), 34)
        for j in range(4):
            pc.disc(ctx, x + r.uniform(-70, 70), 1420 - h + 70 * j - 60, r.uniform(80, 112), ("#2E6A46", "#1E5238", "#3E7E52")[j % 3], lift=5)

    def fort():
        for k in range(5):
            x, h = span + 60 + 230 * k, 420 + 120 * (k % 2)
            form(ctx, [(x - 95, 1420), (x - 78, 1420 - h), (x + 78, 1420 - h), (x + 95, 1420)], hexc("#D8925A"), hexc("#7A3A22"), (x - 90, 0), (x + 90, 0), k=0.02, w=1.6)
            for j in (-1, 0, 1):
                ctx.rectangle(x + 56 * j - 20, 1420 - h - 42, 40, 46)
                rgba(ctx, hexc("#C07A48"))
                ctx.fill()
            ctx.new_sub_path()
            ctx.arc(x, 1420 - h * 0.55, 24, math.pi, 0)
            ctx.line_to(x + 24, 1420 - h * 0.4)
            ctx.line_to(x - 24, 1420 - h * 0.4)
            rgba(ctx, hexc("#3A1810"))
            ctx.fill()
        ctx.rectangle(span - 40, 1190, 1120, 240)
        rgba(ctx, hexc("#A85E38"))
        ctx.fill()
    pc.cutout(ctx, fort, edge=4)

    def city():
        rr = random.Random(543)
        for k in range(9):
            x, w, h = 2 * span - 60 + 150 * k, 132, rr.uniform(380, 860)
            form(ctx, [(x, 1420), (x, 1420 - h), (x + w, 1420 - h), (x + w, 1420)], hexc("#3E4684"), hexc("#141A3E"), (x, 0), (x + w, 0), k=0.01, w=1.4)
            for a in range(3):
                for b in range(int(h / 62)):
                    if rr.random() < 0.62:
                        ctx.rectangle(x + 18 + 37 * a, 1420 - h + 26 + 60 * b, 22, 30)
                        rgba(ctx, hexc("#FFD87A"), 0.9)
                        ctx.fill()
    pc.cutout(ctx, city, edge=4)
    ctx.restore()
    pc.torn_layer(ctx, 1400, mix(mix(hexc("#4A6A42"), hexc("#A8683E"), clamp(u * 2)), hexc("#2A2C4A"), clamp(u * 2 - 1)), seed=544, amp=7, jag=4)
    pc.torn_layer(ctx, 1640, mix(mix(hexc("#2E4A32"), hexc("#7A4426"), clamp(u * 2)), hexc("#171A32"), clamp(u * 2 - 1)), seed=545, amp=7, jag=4)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: a hooded figure walks across a giant moon; MUJHE: the face; USSE: closer on the empty mark."""

    def beats(self, d):
        return {"m": self.cue("MUJHE", d * 0.3), "b": self.cue("USSE", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["m"], "thud"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["m"]:
            u = clamp(tq / b["m"])
            pc.cam(ctx, 540, 1080, lerp(1.08, 1.16, u), k=0.1)
            viraan(ctx, tq, tq)
            x = lerp(500, 570, u)
            piece(ctx, lambda: bhatka(ctx, x, 0.92, tq, feet=1600 - 8 * abs(math.sin(tq * 4)), look=(0.6, 0.3)), x, tq, s=0.92, feet=1600, seed=1)
            ctx.restore()
            snow(ctx, tq)
            pc.label(ctx, 540, 320, ["MAIN", "ASHWATTHAMA", "HOON"], t + 0.3, red=("ASHWATTHAMA",), size=82, seed=1)
        else:
            near = _ease((tq - b["b"]) / 0.4)
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + lerp(70, 20, near), lerp(2.5, 3.3, near) + 0.05 * (tq - b["m"]), k=1.0, ay=1080)
            viraan(ctx, tq, tq)
            dim(ctx, 0.25)
            piece(ctx, lambda: bhatka(ctx, 540, s, tq), 540, tq, s=s, seed=1)
            ctx.restore()
            snow(ctx, tq, n=36, a=0.8)
            if tq < b["b"]:
                pc.label(ctx, 540, 320, ["MAUT", "NAHI", "MILI"], t - b["m"], red=("NAHI",), size=120, seed=2)
            else:
                pc.label(ctx, 540, 320, ["USSE", "BADI", "SAZA"], t - b["b"], red=("SAZA",), size=128, bg="#FFF2D0", seed=3)
            pc.tear_in(ctx, tq - b["m"], col="#16283C")
        pc.grain(ctx)


class Jhooth(Cued):
    """Three soldiers pass it on; ASHWATTHAMA: the slips fill the sky, each one bigger."""

    def beats(self, d):
        return {"a": self.cue("ASHWATTHAMA", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh")] + [(b["a"] + 0.22 * k, "pop") for k in range(6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1150, 1.0 + 0.04 * tq, k=0.0)
        rann(ctx, tq)
        turn = int(tq * 2.4) % 3
        for k, (x, fl) in enumerate(((200, False), (540, False), (880, True))):
            pc.cutout(ctx, lambda x=x, k=k, fl=fl: sainik(ctx, x, 1700, 0.98, tq, k, whisper=1.0 if turn == k else 0.0, flip=fl), edge=6)
        ctx.restore()
        r = random.Random(52)
        for k in range(9):                                   # the rumour as flying slips
            v = tq - 0.35 - 0.24 * k
            if v > 0:
                x = 130 + 820 * ((k * 0.37 + 0.1) % 1) + 18 * math.sin(tq * 2 + k)
                y = lerp(960, 560 + 80 * (k % 4), _ease(v / 0.7)) + 8 * math.sin(tq * 3 + k)
                if tq < b["a"]:
                    pc.label(ctx, x, y, ["SUNA?"] if k % 2 else ["JHOOTH"], 1.0, size=50 + 5 * (k % 3), bg="#FFF2D0", rot=r.uniform(-0.2, 0.2), seed=60 + k)
        if tq < b["a"]:
            pc.label(ctx, 540, 320, ["EK", "JHOOTH"], t - 0.05, red=("JHOOTH",), size=142, seed=4)
        else:
            u = t - b["a"]
            for k, (y, sz, rot) in enumerate(((530, 52, 0.04), (670, 58, -0.05), (815, 64, 0.03))):
                pc.label(ctx, 540 + (-1) ** k * 50, y, ["ASHWATTHAMA", "MAARA", "GAYA"], u - 0.35 * k - 0.3, size=sz, bg="#FFF2D0", rot=rot, seed=70 + k)
            pc.label(ctx, 540, 320, ["ASHWATTHAMA", "MAARA", "GAYA"], u, red=("MAARA",), size=76, seed=5)
        pc.tear_in(ctx, t, col="#16283C")
        pc.grain(ctx)


class Drona(Cued):
    """He hears it; SHASTRA: the great bow goes down; AUR USI: white, then only the bow and the beads."""

    def beats(self, d):
        return {"s": self.cue("SHASTRA", d * 0.4), "v": self.cue("AUR USI", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"] + 0.35, "thud"), (b["v"], "boom"), (b["v"] + 0.9, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["v"]:
            s = 1.05
            f = _ease((tq - b["s"]) / 0.5)
            dn = f > 0.35
            pc.cam(ctx, 540, lerp(980, 1150, f), lerp(1.5, 1.15, f), k=0.5, ay=1060)
            rann(ctx, tq)
            piece(ctx, lambda: drona(ctx, 540, s, tq, mood="shock" if tq < b["s"] else "cry", joints=LAYBOW if f > 0 else ((-126, -570), (-60, -640), (150, -600), (170, -540)),
                                     kinds=("open", "open") if f > 0 else ("open", "fist"), down=dn, tear=clamp((tq - 0.5) / 1.2), look=(0, 0.6 * f)), 540, tq, s=s, wide=1.1, seed=4)
            pc.cutout(ctx, lambda: bow(ctx, lerp(730, 560, f), lerp(1090, 1700, f), 1.25, lerp(0.1, 1.5, f)), edge=4)
            ctx.restore()
            if tq < b["s"]:
                pc.label(ctx, 540, 320, ["PITA", "DRONA"], t - 0.02, red=("DRONA",), size=134, seed=6)
            else:
                pc.label(ctx, 540, 320, ["SHASTRA", "RAKH", "DIYE"], t - b["s"], red=("SHASTRA",), size=108, seed=7)
        else:
            u = tq - b["v"]
            pc.cam(ctx, 540, 1400, lerp(1.35, 1.2, clamp(u / 2)), k=0.4, ay=1150)
            rann(ctx, tq, grey=_ease(u / 0.8))
            glow(ctx, 540, 1500, 460, hexc("#E8F0FF"), 0.5)
            pc.cutout(ctx, lambda: bow(ctx, 560, 1560, 1.35, 1.5), edge=4)
            mala(ctx, 420, 1440, 1.1)
            for k in range(3):                               # his breath rising as light
                q = (tq * 0.35 + k / 3) % 1
                circle(ctx, 540 + 40 * math.sin(q * 6 + k), 1480 - 620 * q, 10 * (1 - q) + 3, hexc("#FFF6D8"), 0.9 * (1 - q))
            ctx.restore()
            if u < 0.5:
                dim(ctx, 1 - u / 0.5, col=(1, 0.98, 0.92))
            pc.label(ctx, 540, 320, ["USI", "PAL"], u - 0.2, red=("USI",), size=150, bg="#FFF2D0", seed=8)
        pc.tear_in(ctx, t, col="#B8763A")
        pc.grain(ctx)


class Shok(Cued):
    """He stands alive, the gem alight; AUR: on his knees by the bow, small under a grey sky."""

    def beats(self, d):
        return {"a": self.cue("AUR MERE", d * 0.32)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.25, "shimmer"), (b["a"] + 0.3, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["a"]:
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 60, lerp(2.4, 2.6, clamp(tq / b["a"])), k=1.0, ay=1090)
            rann(ctx, tq, grey=0.45)
            piece(ctx, lambda: ashw(ctx, 540, s, tq, mood="shock", look=(0.3, 0.7)), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["MAIN", "ZINDA", "THA"], t - 0.02, red=("ZINDA",), size=128, seed=9)
        else:
            u = tq - b["a"]
            pc.cam(ctx, 520, 1290, lerp(1.45, 1.15, _ease(u / 1.8)), k=0.5, ay=1130)
            rann(ctx, tq, grey=1.0)
            glow(ctx, 540, 1250, 420, hexc("#8AC8E8"), 0.35)
            piece(ctx, lambda: ashw(ctx, 540, 1.02, tq, mood="cry", joints=KNEEL, kinds=("open", "open"), down=True, look=(0, 0.9), tear=clamp(u / 1.2), shiver=0.35), 540, tq,
                  s=1.02, wide=1.1, seed=1)
            pc.cutout(ctx, lambda: bow(ctx, 540, 1740, 1.3, 1.5), edge=4)
            mala(ctx, 790, 1660, 0.9)
            ctx.restore()
            pc.label(ctx, 540, 320, ["MERE", "HI", "SHOK", "MEIN"], u - 0.1, red=("SHOK",), size=108, seed=10)
            pc.tear_in(ctx, u, col="#44465A")
        pc.tear_in(ctx, t, col="#E8E4DA")
        pc.grain(ctx)


class Shivir(Cued):
    """The fire in his eyes; MAIN: the sleeping camp and his shadow climbing the biggest tent."""

    def beats(self, d):
        return {"m": self.cue("MAIN RAAT", d * 0.32)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["m"], "whoosh")] + [(b["m"] + 0.4 + 0.4 * k, "soft_thud") for k in range(4)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["m"]:
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 10, lerp(3.0, 3.4, clamp(tq / b["m"])), k=1.0, ay=1050)
            pc.paper_sky(ctx, ("#1A0408", "#4A0A10", "#8A1C14", "#D8541E"), seed=551, top=600, span=500)
            for k in range(16):                              # two rows of fire behind him
                ctx.save()
                ctx.translate(335 + (52 * k if k < 9 else 60 * (k - 9) + 25), 1010 if k < 9 else 1060)
                p.flame(ctx, 170 + 50 * math.sin(k * 2.2 + tq * 3), tq, seed=k)
                ctx.restore()
            piece(ctx, lambda: ashw(ctx, 540, s, tq, mood="anger"), 540, tq, s=s, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["BADLE", "KI", "AAG"], t - 0.02, red=("AAG",), size=136, seed=11)
        else:
            u = tq - b["m"]
            v = clamp(u / max(1.0, d - b["m"]))
            pc.cam(ctx, 540, 1150, lerp(1.0, 1.12, v), k=0.1)
            shivir_raat(ctx, tq)
            tambu(ctx, 640, 1500, 760, 800, hexc("#D88A5A"), hexc("#5A2430"), 1.0, tq, 1)
            ctx.save()                                       # his shadow on the lit cloth
            ctx.move_to(260, 1500)
            ctx.line_to(321, 1100)
            ctx.line_to(587, 700)
            ctx.line_to(693, 700)
            ctx.line_to(959, 1100)
            ctx.line_to(1020, 1500)
            ctx.close_path()
            ctx.clip()
            m.silhouette(ctx, lambda: ashw(ctx, lerp(420, 640, v), lerp(0.62, 0.95, v), tq, joints=SWORD, sword=True, mani=0.05, feet=1640), (0.08, 0.02, 0.08, 0.86))
            ctx.restore()
            pc.torn_layer(ctx, 1500, "#24142E", seed=525, amp=8, jag=4)
            for x in (70, 1010):
                line(ctx, [(x, 1640), (x, 1400)], hexc("#2A140A"), 18)
                glow(ctx, x, 1360, 230, hexc("#FF9A3A"), 0.6)
                ctx.save()
                ctx.translate(x, 1405)
                p.flame(ctx, 120, tq, seed=x)
                ctx.restore()
            ax = lerp(60, 300, v)
            piece(ctx, lambda: ashw(ctx, ax, 0.92, tq, mood="anger", joints=SWORD, kinds=("fist", "fist"), sword=True, look=(0.8, 0), feet=1800 - 8 * abs(math.sin(tq * 5))), ax, tq,
                  s=0.92, wide=1.1, feet=1800, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 320, ["SHATRU", "KA", "SHIVIR"], u, red=("SHIVIR",), size=116, seed=12)
            pc.tear_in(ctx, u, col="#4A0A10")
        pc.tear_in(ctx, t, col="#2E303E")
        pc.grain(ctx)


class Paanch(Cued):
    """Five lamps by five beds; a shadow crosses and they go out; SUBAH: grey light, the beds are empty."""

    def beats(self, d):
        return {"s": self.cue("SUBAH", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["s"] - 0.75, "whoosh"), (b["s"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        dawn = _ease((tq - b["s"]) / 0.7)
        out = clamp((tq - (b["s"] - 0.75)) / 0.6)            # the shadow passes, left to right
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / d)), k=0.1)
        kaksh_paanch(ctx, tq, dawn)
        for k, (x, y, s) in enumerate(BEDS):
            lit = 1 - clamp((out * 1.3 - x / W) / 0.2)
            bistar(ctx, x, y, s, tq, k, lit)
        dk = out * (1 - dawn)
        if dk > 0:
            dim(ctx, 0.62 * dk, col=(0.05, 0.01, 0.06))
        if 0 < out < 1:
            ctx.push_group()
            m.silhouette(ctx, lambda: ashw(ctx, lerp(-260, 1340, out), 1.5, tq, mani=0.05, feet=1900), (0.04, 0.01, 0.05))
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.85)
        ctx.restore()
        if tq < b["s"]:
            pc.label(ctx, 540, 320, ["DRAUPADI", "KE", "PAANCH", "BETE"], t - 0.02, red=("PAANCH",), size=84, seed=13)
        else:
            pc.label(ctx, 540, 320, ["KOI", "NAHI", "BACHA"], t - b["s"] - 0.2, red=("NAHI",), size=124, bg="#FFF2D0", seed=14)
        pc.tear_in(ctx, t, col="#14122E")
        pc.grain(ctx)


class Shaap(Cued):
    """Krishna, hand raised, and the gem floating out of the brow; TEEN: ages pass, the count climbs to 3000; AKELE: only him."""

    def beats(self, d):
        return {"t": self.cue("TEEN", d * 0.36), "a": self.cue("AKELE", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (0.5, "shimmer"), (b["t"], "boom")] + [(b["t"] + 0.3 * k, "tick") for k in range(1, 7)] + [(b["a"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["t"]:
            g = _ease((tq - 0.3) / 0.9)
            pc.cam(ctx, 540, 1060, lerp(1.02, 1.1, clamp(tq / b["t"])), k=0.2)
            pc.paper_sky(ctx, ("#1A2444", "#3A4A7A", "#8A8AA8", "#F0C890"), seed=561, top=130, span=900)
            pc.rays(ctx, 330, 860, 20, 1400, "#FFF2C0", "#BFD8FF", rot=tq * 0.12, a=0.3)
            pc.torn_layer(ctx, 1230, "#5A5E80", seed=562, amp=20, jag=4)
            pc.torn_layer(ctx, 1560, "#3A3E5E", seed=563, amp=8, jag=4)
            piece(ctx, lambda: m.krishna(ctx, 300, 1700, 1.0, tq, joints=SHAAP, kinds=("relaxed", "open"), look=0.6, halo=1.0), 300, tq, s=1.0, wide=1.2, feet=1700, seed=3)
            piece(ctx, lambda: ashw(ctx, 800, 1.0, tq, mood="hollow", joints=KNEEL, down=True, look=(-0.6, -0.5), mani=0.0 if g > 0.05 else 1.0, feet=1700), 800, tq, s=1.0, feet=1700, seed=1)
            gx, gy = lerp(800, 610, g), lerp(1700 + 226 - 836, 900, g)
            if g > 0.05:
                glow(ctx, gx, gy, 170, MANI, 0.9)
                form(ctx, [(gx, gy - 36), (gx + 30, gy), (gx, gy + 36), (gx - 30, gy)], GOLD_L, GOLD_D, (gx, gy - 36), (gx, gy + 36), k=0.08, w=1.4)
                gem(ctx, gx, gy, 19, MANI)
            ctx.restore()
            pc.label(ctx, 540, 320, ["KRISHNA", "KA", "SHAAP"], t - 0.02, red=("SHAAP",), size=112, seed=15)
        else:
            u = clamp((tq - b["t"]) / max(1.0, b["a"] - b["t"] + 0.1))
            al = _ease((tq - b["a"]) / 0.5)
            pc.cam(ctx, 540, 1100, lerp(1.0, 0.94, al), k=0.0)
            yug(ctx, tq, u)
            if al > 0:
                dim(ctx, 0.55 * al, col=(0.02, 0.03, 0.09))
                glow(ctx, 540, 1100, 420, hexc("#C8DCF4"), 0.4 * al)
            piece(ctx, lambda: bhatka(ctx, 540, 1.05, tq, feet=1730 - 10 * abs(math.sin(tq * 5)) * (1 - al), look=(0.7 * (1 - al), 0.3)), 540, tq, s=1.05, feet=1730, seed=1)
            ctx.restore()
            if tq < b["a"]:
                n = str(int(3000 * clamp(u / 0.55) / 50) * 50)     # full count at 55 %, then 3000 holds until AKELE
                pc.label(ctx, 540, 320, [n, "SAAL"], t - b["t"] + 0.2, red=(n,), size=160, seed=16)
            else:
                pc.label(ctx, 540, 320, ["AKELE."], t - b["a"] + 0.05, red=("AKELE.",), size=180, bg="#FFF2D0", seed=17)
            pc.tear_in(ctx, tq - b["t"], col="#3A4A7A")
        pc.tear_in(ctx, t, col="#66748E")
        pc.grain(ctx)


class Sawaal(Cued):
    """His face in the middle: above on the left father and son at practice; PAR: on the right five dead lamps."""

    def beats(self, d):
        return {"p": self.cue("PAR KYA", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["p"], "boom"), (b["p"] + 0.7, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["p"]) / 0.5)
        s = 1.12
        ctx.save()
        pc.paper_sky(ctx, ("#0C1424", "#16283C", "#1E3648", "#2C4A5C"), seed=571, top=200, span=1000)

        def frame(x, y, fn, a, tint):
            if a <= 0:
                return
            ctx.save()
            ctx.translate(x, y + 60 * (1 - a))
            glow(ctx, 0, 0, 330, tint, 0.5 * a)

            def card():
                form(ctx, [(-226, -270), (222, -278), (230, 268), (-220, 274)], hexc("#FFF6E0"), hexc("#D8C8A4"), (0, -270), (0, 270), k=0.01, w=2)
                ctx.save()
                ctx.rectangle(-200, -246, 402, 494)
                ctx.clip()
                fn()
                ctx.restore()
            pc.cutout(ctx, card, edge=3)
            ctx.restore()

        def pita():
            ctx.set_source_rgb(*hexc("#F0B45A"))
            ctx.paint()
            pc.rays(ctx, 0, -60, 16, 500, "#FFE29A", "#F4C46E", a=0.7)
            ctx.rectangle(-240, 150, 480, 130)
            rgba(ctx, hexc("#A86A34"))
            ctx.fill()
            drona(ctx, -70, 0.46, tq, mood="smile", joints=((-126, -570), (-110, -464), (150, -560), (230, -600)), kinds=("relaxed", "open"), feet=250, look=(0.6, 0.4))
            ashw(ctx, 104, 0.32, tq, mood="joy", feet=250, look=(-0.7, -0.4))

        def diye():
            ctx.set_source_rgb(*hexc("#1A1626"))
            ctx.paint()
            for k in range(5):
                p.diya(ctx, -130 + 130 * (k % 3) + (65 if k > 2 else 0), -40 + 160 * (k // 3), 1.0, tq, lit=0.0, halo=0.0, seed=k)
        frame(270, 760, pita, _ease((tq + 0.15) / 0.4), hexc("#FFC86A"))
        frame(812, 760, diye, g, hexc("#D83A3A"))
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / d)), k=0.0)
        piece(ctx, lambda: bhatka(ctx, 540, s * 1.35, tq, staff=False, look=(lerp(-0.7, 0.7, g), -0.5), feet=2380, tear=clamp((tq - 0.4) / 1.6)), 540, tq, s=s * 1.35, feet=2380, seed=1)
        ctx.restore()
        snow(ctx, tq, n=30, a=0.7)
        pc.label(ctx, 540, 320, ["DARD", "SACHCHA", "THA"], t - 0.02, red=("DARD",), size=104, seed=18)
        pc.label(ctx, 540, 1470, ["BADLA", "SAHI", "THA?"], t - b["p"] - 0.1, red=("BADLA",), size=118, bg="#FFF2D0", seed=19)
        pc.tear_in(ctx, t, col="#171A32")
        pc.grain(ctx)


SCENES = [Hook, Jhooth, Drona, Shok, Shivir, Paanch, Shaap, Sawaal]
SCENE_CLASSES = {"hook": Hook, "jhooth": Jhooth, "drona": Drona, "shok": Shok, "shivir": Shivir, "paanch": Paanch, "shaap": Shaap, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Ashwatthama Ko 3000 Saal Ka Shaap Kyun Mila? Villain Ki Side 5 #shorts",
        "Ashwatthama: Dard Sachcha, Badla Galat? Villain Ki Side 5 #shorts",
        "Krishna Ne Ashwatthama Ko Shaap Kyun Diya? Uski Side Suno #shorts",
    ],
    "thumb_text": "MAUT NAHI MILI",
    "queries": ["ashwatthama ko shaap kyun mila", "ashwatthama aur krishna", "ashwatthama 3000 saal"],
    "description": (
        "Ashwatthama ko shaap kyun mila? Drona ke bete Ashwatthama aur Krishna ke 3000 saal ke shaap ki kahani, uski apni zubaani.\n"
        "Villain Ki Side, Episode 5: Ashwatthama.\n\n"
        "Yuddh mein jhooth phaila ki Ashwatthama maara gaya. Yeh sunkar pita Drona ne shastra rakh diye, aur usi pal unka vadh hua. "
        "Badle ki aag mein Ashwatthama raat ko shivir mein ghusa, aur subah Draupadi ke paanch bete nahi rahe. Tab Krishna ne shaap diya: "
        "teen hazaar saal akele bhatkoge.\n\n"
        "Srot: Mahabharat, Drona Parva aur Sauptika Parva. Ashwatthama ki zubaani wala andaaz kalpanik hai.\n\n"
        "Uska dard sachcha tha, par kya badla sahi tha? Comment mein likhiye."
    ),
    "tags": ["ashwatthama", "ashwatthama ki kahani", "ashwatthama ko shaap", "ashwatthama 3000 saal", "krishna ka shaap", "dronacharya", "sauptika parva",
             "villain ki side", "अश्वत्थामा", "अश्वत्थामा की कहानी", "महाभारत", "divya rahasya"],
    "hashtags": ["#Shorts", "#Mahabharat", "#Ashwatthama"],
    "pinned_comment": "Ashwatthama ka dard sachcha tha. Par kya uska badla sahi tha? Haan ya nahi, wajah ke saath likhiye 👇",
}


def thumbnail(ctx):
    tq, s = 0.5, 1.0
    ctx.save()
    pc.cam(ctx, 540, head_y(s) + 30, 3.0, k=1.0, ay=1170)
    viraan(ctx, tq)
    piece(ctx, lambda: bhatka(ctx, 540, s, tq, staff=False), 540, 0.0, s=s, seed=1)
    ctx.restore()
    snow(ctx, tq, n=40)
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.88)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for txt, y, size, c, sw in (("MAUT", 200, 230, GOLD_A, 20), ("NAHI MILI", 410, 200, (1, 1, 1), 20)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.label(ctx, 540, 1790, ["VILLAIN", "KI", "SIDE", "5"], 1.0, red=("VILLAIN",), size=92, seed=31)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
