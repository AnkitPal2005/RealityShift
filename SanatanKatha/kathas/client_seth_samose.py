"""CLIENT ORDER (18 Dec 2026): Seth Ke Samose (~30 s, 7 scenes / 14 shots). Not a Divya Rahasya Short.

Every person here is a new design made only for this client (no rig, face or costume of our own channels):
Seth (round face, gold glasses, maroon waistcoat), Pujari (saffron kurta, red tilak, hair bun), Chhotu (torn
yellow T-shirt), Amma (faded lilac sari), Baba (checked gamchha). The temple murti is a black-stone Krishna
murti in temple shringar, not our animated Krishna. No channel header (NO_HEADER), own music style.

  1. pahuncha - Seth walks up the temple steps -> hungry faces on the steps
  2. darshan  - Seth with folded hands before the murti -> pulls out a bundle of notes for the daan box
  3. nazar    - Chhotu's hungry eyes on the notes -> Seth's hand stops, his face softens
  4. tokri    - Seth puts the notes back -> the halwai's kadhai, Seth returns with a basket of samosas
  5. khilaya  - Seth feeds everyone with his own hands -> happy faces
  6. das      - ten rupees into the daan box -> the Pujari smiles
  7. daan     - the Pujari blesses Seth -> the murti glows; loop to frame 0
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core.engine import CAPTION_FONT, H, W, circle, clamp, ease_in_out, ease_out_back, glow, hexc, lerp, line, rgba, rnd, rrect, text  # noqa: F401
from core.hook_text import hook_text
from core import murti as m
import core.devta as dv
from core.devta import group, smooth
from core.kurukshetra import cached, stamp
from core.murti import form, mix, soft, stroke, tube

from kathas.geeta_niyam_07_fal import _film_grain
from kathas.geeta_niyam_15_sapna import rays, shade, sparkle_burst, sparks

CHANNEL = "client"          # policy history kept apart from our channels
NO_HEADER = True            # no channel name / diya row on a client video
TOPIC = "CLIENT SETH NE DAAN KI JAGAH GAREEBON KO SAMOSE KHILAYE"
OUTPUTS = {"edge": "client_seth_samose_short.mp4", "files": "client_seth_samose_short.mp4"}
FULL_BLEED = True
MUSIC_STYLE = "ambient"
MUSIC_BPM = 84
MUSIC_SEED = 1812
MUSIC_VOLUME = 0.12
SFX_SCALE = 0.6
TAIL_PAD = 0.35
MAX_GAP = 0.45
KIKI_PAUSE_MS = 0

SOURCES = [
    "Kalpanik prerak katha: kahani client ki di hui (order, 18 Dec 2026). Koi asli vyakti, jagah ya ghatna nahi.",
    "Script ki har line client ne padhkar OK ki (18 Dec 2026); koi number ya tathya-daava nahi, sirf kahani.",
]


def _s(key, visual, vo, mood="tell"):
    return {"key": key, "text": "", "visual": visual, "vo": [(mood, vo, 0.04)]}


SPEC = [
    _s("pahuncha", "Seth walks up the temple steps; hungry people sit on the steps",
       [("एक अमीर सेठ मंदिर पहुंचा,", "EK AMEER SETH MANDIR PAHUNCHA,"), ("तो सीढ़ियों पर", "TO SEEDHIYON PAR"),
        ("भूखे लोग बैठे मिले।", "BHOOKHE LOG BAITHE MILE.")], "build"),
    _s("darshan", "Seth prays before the murti, then pulls out a bundle of notes for the daan box",
       [("दर्शन के बाद", "DARSHAN KE BAAD"), ("उसने नोट निकाले,", "USNE NOTE NIKAALE,"), ("कि दान पेटी में डाल दे।", "KI DAAN PETI MEIN DAAL DE.")]),
    _s("nazar", "Chhotu's hungry eyes on the notes; Seth's hand stops",
       [("तभी एक भूखे बच्चे की नजर,", "TABHI EK BHOOKHE BACHCHE KI NAZAR,"), ("उसके हाथ पर टिक गई।", "USKE HAATH PAR TIK GAYI.")], "low"),
    _s("tokri", "Seth puts the notes back; samosas fry in the kadhai, he returns with a full basket",
       [("सेठ ने नोट वापस रखे,", "SETH NE NOTE WAAPAS RAKHE,"), ("और गरम समोसों की", "AUR GARAM SAMOSON KI"), ("टोकरी ले आया।", "TOKRI LE AAYA.")], "build"),
    _s("khilaya", "Seth feeds everyone with his own hands; the faces light up",
       [("सबको अपने हाथ से खिलाया,", "SABKO APNE HAATH SE KHILAYA,"), ("तो भूखे चेहरे", "TO BHOOKHE CHEHRE"), ("खिल उठे।", "KHIL UTHE.")], "awe"),
    _s("das", "Ten rupees into the daan box; the Pujari smiles",
       [("फिर उसने मंदिर में", "PHIR USNE MANDIR MEIN"), ("बस दस रुपये चढ़ाए,", "BAS DAS RUPAYE CHADHAYE,"),
        ("तो पुजारी मुस्कुराकर बोले।", "TO PUJARI MUSKURAKAR BOLE.")]),
    _s("daan", "The Pujari blesses Seth; the murti glows; cross-fade to scene 1",
       [("आज तुम्हारा दान,", "AAJ TUMHARA DAAN,"), ("सीधा भगवान तक", "SEEDHA BHAGWAN TAK"), ("पहुंच गया।", "PAHUNCH GAYA.")], "punch"),
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
SAFF = hexc("#FFB347")
GOLD_T = hexc("#FFD54A")
HOT = hot_words({
    "SETH": GOLD_T, "AMEER": GOLD_T, "BHOOKHE": hexc("#FF8A80"), "NOTE": hexc("#F48FB1"), "DAAN": GOLD_T, "BACHCHE": hexc("#82C4FF"),
    "NAZAR": hexc("#82C4FF"), "SAMOSON": SAFF, "TOKRI": SAFF, "KHILAYA": hexc("#69F0AE"), "KHIL": hexc("#69F0AE"), "DAS": GOLD_T,
    "PUJARI": SAFF, "BHAGWAN": GOLD_T, "SEEDHA": GOLD_T,
})

GOLD, GOLD_L, GOLD_D = hexc("#E2A93A"), hexc("#FFE9A6"), hexc("#7E520E")
HAIR = hexc("#1A1412")

# light, base, dark
SETH_SKIN = (hexc("#F2C8A2"), hexc("#D19A6C"), hexc("#704428"))
PUJ_SKIN = (hexc("#DDA878"), hexc("#AE7448"), hexc("#5A341C"))
CHOTU_SKIN = (hexc("#CF9A72"), hexc("#A06A44"), hexc("#50301A"))
AMMA_SKIN = (hexc("#CFA482"), hexc("#9C704E"), hexc("#4C3222"))
BABA_SKIN = (hexc("#BE8C66"), hexc("#8A5E3E"), hexc("#42281A"))

SILK = (hexc("#FFF8E8"), hexc("#EAD8B2"), hexc("#98805A"))
MAROON = (hexc("#C2526A"), hexc("#7E1C34"), hexc("#2C0612"))
PAJAMA = (hexc("#FFFFFF"), hexc("#E2E2DA"), hexc("#8E8E86"))
SAFF_K = (hexc("#FFD47A"), hexc("#F29A2C"), hexc("#8A4808"))
DHOTI_W = (hexc("#FFFFF6"), hexc("#E8E4D4"), hexc("#9A947E"))
STOLE = (hexc("#E8584A"), hexc("#A8221E"), hexc("#46080A"))
TEE = (hexc("#F4E08A"), hexc("#D2B448"), hexc("#6E5A1A"))
SHORTS = (hexc("#8A7A6A"), hexc("#5E5044"), hexc("#2A221C"))
LILAC = (hexc("#CEC0DC"), hexc("#9282AE"), hexc("#3E3254"))
GREY = (hexc("#D8D4C8"), hexc("#A8A294"), hexc("#4E4A40"))

# wide, brow lift, worry, mouth open, mouth bend (+ = corners down)
MOODS = {
    "calm": (0.50, 0, 0, 0.0, -0.6), "smile": (0.36, 1, 0, 1.0, -4.6), "joy": (0.42, 4, 0, 5.0, -5.6), "sad": (0.36, 0, 5, 0.0, 2.6),
    "hungry": (0.64, 2, 5, 0.6, 1.4), "shock": (1.0, 5, 2, 4.0, 0.6), "soft": (0.42, 2, 3.5, 0.0, -1.0), "pray": (0.0, 1, 0, 0.0, -1.6),
    "bhav": (0.66, 3, 2, 1.4, -3.4),
}


# =============================================================================
# Faces (one shared painter, every person has his own shape, eyes and hair)
# =============================================================================
def _seth_front(ctx, t, P):
    """Side-parted salt-and-pepper hair, thick moustache, gold round glasses, small red tilak, double chin."""
    form(ctx, [(-52, -14), (-56, -44), (-44, -72), (-12, -86), (24, -84), (48, -66), (56, -36), (52, -12), (46, -38), (30, -56), (-6, -58), (-30, -50),
               (-44, -34)], hexc("#5A5250"), hexc("#1E1A1A"), (-40, -80), (40, -30), k=0.16, w=1)
    for k in range(9):                                                        # combed to the side
        x0 = -40 + 10 * k
        ctx.move_to(-20, -80)
        ctx.curve_to(x0 * 0.5, -78, x0, -66, x0 + 6, -50 + abs(x0) * 0.1)
        stroke(ctx, hexc("#B8B0AA") if k % 3 == 0 else hexc("#3E3634"), 1.5, 0.6)
    for d in (-1, 1):                                                         # grey temples
        soft(ctx, d * 50, -20, 7, 16, hexc("#C8C2BC"), 0.8)
    form(ctx, [(0, 26), (-14, 24), (-28, 30), (-34, 40), (-24, 38), (-12, 34), (0, 33), (12, 34), (24, 38), (34, 40), (28, 30), (14, 24)],
         hexc("#4A4240"), hexc("#141010"), (0, 22), (0, 40), k=0.14, w=0.8)
    for d in (-1, 1):                                                         # gold round glasses
        ctx.new_sub_path()
        ctx.arc(d * 20, -2, 16, 0, math.tau)
        rgba(ctx, hexc("#FFFFFF"), 0.10)
        ctx.fill_preserve()
        stroke(ctx, GOLD, 2.6)
        line(ctx, [(d * 36, -4), (d * 50, -8)], GOLD, 2.4)
        line(ctx, [(d * 10, -12), (d * 4, -16)], hexc("#FFFFFF"), 1.6, 0.6)
    line(ctx, [(-5, -4), (5, -4)], GOLD, 2.4)
    circle(ctx, 0, -40, 4.6, hexc("#D81E2A"))
    ctx.move_to(-30, P["chin"] + 6)                                           # double chin
    ctx.curve_to(-12, P["chin"] + 16, 12, P["chin"] + 16, 30, P["chin"] + 6)
    stroke(ctx, P["skin"][2], 1.6, 0.45)


def _puj_back(ctx, t, P):
    circle(ctx, 0, -84, 22, HAIR)                                             # hair bun
    soft(ctx, -6, -92, 10, 6, hexc("#6A5A56"), 0.6)


def _puj_front(ctx, t, P):
    """Hair combed straight back into a bun, thin moustache, tall red tilak with a sandal base."""
    form(ctx, [(-44, -16), (-48, -46), (-34, -72), (0, -80), (34, -72), (48, -46), (44, -16), (40, -40), (24, -58), (0, -62), (-24, -58), (-40, -40)],
         hexc("#3A302E"), HAIR, (-30, -78), (30, -40), k=0.16, w=1)
    for k in range(-5, 6):
        ctx.move_to(k * 7, -60 + 0.2 * k * k)
        ctx.curve_to(k * 6.5, -70, k * 4, -76, k * 2, -80)
        stroke(ctx, hexc("#6A5A56"), 1.1, 0.5)
    form(ctx, [(-7, -22), (-5, -50), (0, -58), (5, -50), (7, -22), (0, -16)], hexc("#FFE2B8"), hexc("#E8B878"), (0, -58), (0, -16), k=0.12, w=0)
    line(ctx, [(0, -52), (0, -22)], hexc("#E0261E"), 3.4)
    for d in (-1, 1):
        form(ctx, [(0, 27), (d * 10, 26), (d * 22, 30), (d * 18, 32), (d * 8, 30)], hexc("#2E2624"), HAIR, (0, 26), (0, 32), w=0.4)


def _chotu_front(ctx, t, P):
    """Messy spiky hair and a smudge of dust on the cheek."""
    soft(ctx, 30, 22, 12, 8, hexc("#6A4A36"), 0.35)
    pts = [(-50, -4), (-54, -40), (-40, -70), (-10, -84), (20, -82), (46, -66), (54, -36), (50, -4)]
    spikes = []
    for k in range(11):
        x = 46 - 9.2 * k
        spikes += [(x, -30 - 10 * math.sin(k * 1.7)), (x - 4.6, -46 + 4 * math.cos(k))]
    form(ctx, pts + spikes, hexc("#3A2E2A"), HAIR, (-40, -80), (40, -30), k=0.08, w=1)
    for k in range(7):
        ctx.move_to(-30 + 10 * k, -80 + abs(k - 3) * 3)
        ctx.curve_to(-34 + 10 * k, -66, -26 + 9 * k, -54, -30 + 10 * k, -40)
        stroke(ctx, hexc("#6A5A54"), 1.2, 0.5)


def _amma_back(ctx, t, P):
    L, B, D = LILAC
    form(ctx, [(0, -96), (-56, -80), (-74, -30), (-80, 40), (-92, 112), (-50, 112), (-44, 44), (-42, -10), (0, -40), (42, -10), (44, 44), (50, 112), (92, 112),
               (80, 40), (74, -30), (56, -80)], B, D, (-60, -80), (60, 100), w=1.2)


def _amma_front(ctx, t, P):
    """White hair parted in the middle, a small nose stud, the faded pallu framing her face, years on her face."""
    for d in (-1, 1):
        form(ctx, [(0, -60), (d * 22, -62), (d * 42, -44), (d * 46, -8), (d * 40, 8), (d * 38, -18), (d * 28, -38), (d * 10, -48), (0, -50)],
             hexc("#F4F2EE"), hexc("#A8A4A0"), (-40, -60), (44, 0), k=0.15, w=0.9)
        for k in range(3):                                                    # wrinkles
            ctx.move_to(d * 30, 4 + 4 * k)
            ctx.curve_to(d * 34, 6 + 4 * k, d * 37, 8 + 4 * k, d * 40, 12 + 4 * k)
            stroke(ctx, P["skin"][2], 0.9, 0.35)
        ctx.move_to(d * 14, 24)
        ctx.curve_to(d * 18, 32, d * 20, 40, d * 18, 46)
        stroke(ctx, P["skin"][2], 1.1, 0.35)
    for j in range(3):
        ctx.move_to(-20, -32 + 5 * j)
        ctx.curve_to(-8, -35 + 5 * j, 8, -35 + 5 * j, 20, -32 + 5 * j)
        stroke(ctx, P["skin"][2], 0.9, 0.25)
    circle(ctx, 9, 17, 2.0, hexc("#E8E8F0"))
    L, B, D = LILAC
    edge = [(-54, 112), (-50, 40), (-50, -4), (-46, -42), (-26, -68), (0, -74), (26, -68), (46, -42), (50, -4), (50, 40), (54, 112)]
    outer = [(94, 112), (80, 34), (68, -28), (50, -80), (0, -98), (-50, -80), (-68, -28), (-80, 34), (-94, 112)]
    form(ctx, edge + outer, L, D, (-60, -90), (70, 90), k=0.15, w=1.2, blobs=[(-36, -70, 26, 18, hexc("#F0E8FA"), 0.5), (60, 40, 16, 60, D, 0.7)])
    form(ctx, [(44, -60), (62, -54), (62, -36), (44, -42)], hexc("#C8A868"), hexc("#7A6030"), (44, -60), (62, -36), k=0.05, w=0.8)   # a stitched patch
    for k in range(4):
        line(ctx, [(46 + 5 * k, -60 + 1.2 * k), (46 + 5 * k, -56 + 1.2 * k)], hexc("#3A2A1A"), 1, 0.6)


def _baba_front(ctx, t, P):
    """Grey stubble, drooping grey moustache, cheek hollows and a red-white checked gamchha tied round the head."""
    for k in range(70):
        an = math.pi * (0.08 + 0.84 * rnd(k, 3))
        r = 26 + 22 * rnd(k, 4)
        x, y = r * math.cos(an), 18 + r * math.sin(an) * 0.9
        if abs(x) < 40:
            circle(ctx, x, y, 1.0, hexc("#8E8A86"), 0.7)
    for d in (-1, 1):
        form(ctx, [(0, 26), (d * 12, 25), (d * 24, 32), (d * 26, 44), (d * 20, 40), (d * 10, 33)], hexc("#D0CCC6"), hexc("#7A766E"), (0, 24), (0, 44), w=0.6)
        soft(ctx, d * 30, 24, 9, 16, P["skin"][2], 0.35)
    band = [(-54, -22), (-56, -54), (-40, -84), (0, -96), (40, -84), (56, -54), (54, -22), (40, -40), (0, -52), (-40, -40)]

    def checks():
        for k in range(-6, 7):
            line(ctx, [(k * 16, -110), (k * 16 + 10, -10)], hexc("#C8282A"), 5, 0.55)
        for k in range(6):
            line(ctx, [(-70, -96 + 16 * k), (70, -92 + 16 * k)], hexc("#C8282A"), 4, 0.5)
    form(ctx, band, hexc("#FFFFFF"), hexc("#C8C0B8"), (-40, -96), (40, -30), k=0.15, w=1.2, inside=checks)
    form(ctx, [(46, -46), (70, -38), (78, -10), (64, -4), (52, -24)], hexc("#FFFFFF"), hexc("#B8B0A8"), (46, -46), (78, -4), k=0.15, w=1, inside=checks)


FACES = {
    "seth": dict(skin=SETH_SKIN, hw=50, chin=60, cheeks=1.0, ey=-2, ew=12.0, eg=20, iris=hexc("#4A2E18"), bw=4.6, front=_seth_front, back=None),
    "pujari": dict(skin=PUJ_SKIN, hw=41, chin=62, cheeks=0.0, ey=-4, ew=12.0, eg=18, iris=hexc("#3A2412"), bw=3.6, front=_puj_front, back=_puj_back),
    "chotu": dict(skin=CHOTU_SKIN, hw=46, chin=52, cheeks=0.15, ey=4, ew=15.0, eg=19, iris=hexc("#4A2A16"), bw=2.8, front=_chotu_front, back=None),
    "amma": dict(skin=AMMA_SKIN, hw=41, chin=54, cheeks=-0.4, ey=-2, ew=11.5, eg=18, iris=hexc("#3A2A20"), bw=2.4, front=_amma_front, back=_amma_back),
    "baba": dict(skin=BABA_SKIN, hw=42, chin=58, cheeks=-0.8, ey=-2, ew=11.0, eg=18, iris=hexc("#3A2618"), bw=3.4, front=_baba_front, back=None),
}


def chehra(ctx, t, who, mood="calm", look=(0, 0), talk=False, tear=0.0, lit=0.0):
    P = FACES[who]
    L, B, D = P["skin"]
    hw, chin, c, ey = P["hw"], P["chin"], P["cheeks"], P["ey"]
    wide, up, worry, op, bend = MOODS[mood]
    if talk:
        op = 1.0 + 4.0 * abs(math.sin(t * 10)) * (0.5 + 0.5 * math.sin(t * 3.7))
    if P["back"]:
        P["back"](ctx, t, P)
    for d in (-1, 1):                                                         # ears
        form(ctx, [(d * (hw - 6), -10), (d * (hw + 8), -16), (d * (hw + 9), 4), (d * (hw + 3), 20), (d * (hw - 4), 16)], B, D, (-hw, 0), (hw + 9, 20), w=1.1)
    pts = [(-hw + 4, -46), (-hw, -14), (-hw - 3 * c, 14), (-hw * 0.80 - 5 * c, 36), (-hw * 0.48, chin - 8), (-hw * 0.18, chin), (hw * 0.18, chin),
           (hw * 0.48, chin - 8), (hw * 0.80 + 5 * c, 36), (hw + 3 * c, 14), (hw, -14), (hw - 4, -46), (hw * 0.6, -70), (0, -78), (-hw * 0.6, -70)]
    blobs = [(-14, -40, 32, 18, L, 0.5), (-hw * 0.55, 18, 16, 11, L, 0.6), (hw * 0.55, 18, 14, 10, L, 0.3), (hw * 0.86, 14, 18, 46, D, 0.55),
             (-hw * 0.95, 20, 10, 34, D, 0.35), (-P["eg"], ey - 4, 17, 10, D, 0.32), (P["eg"], ey - 4, 17, 10, D, 0.38), (0, -64, 44, 16, D, 0.5),
             (-hw * 0.55, 20, 13, 8, (0.92, 0.36, 0.30), 0.22), (hw * 0.55, 20, 13, 8, (0.92, 0.36, 0.30), 0.22), (0, chin - 6, 16, 7, L, 0.3)]
    if c < 0:                                                                 # thin, hollow cheeks
        blobs += [(-hw * 0.62, 28, 10, 14, D, 0.35 * -c), (hw * 0.62, 28, 10, 14, D, 0.45 * -c)]
    form(ctx, pts, mix(B, L, 0.6), mix(B, D, 0.3), (-hw, -40), (hw, chin), k=0.16, w=1.5, blobs=blobs)
    blink = (t * 0.29 + rnd(len(who), 1)) % 1 > 0.965 and mood not in ("shock", "pray")
    for d in (-1, 1):
        x = d * P["eg"]
        if blink or mood == "pray":
            ctx.move_to(x - 11, ey)
            ctx.curve_to(x - 4, ey + 5, x + 4, ey + 5, x + 11, ey)
            stroke(ctx, hexc("#1A0C0C"), 2.2)
        else:
            m.eye(ctx, x, ey, d, P["iris"], wide, look, w=P["ew"])
            if tear > 0:
                soft(ctx, x, ey + 6, 12, 4, (0.95, 0.98, 1), 0.6 * tear)
        inner, outer = ey - 17 - worry - up, ey - 16 + worry * 0.6 - up
        th = P["bw"]
        ctx.move_to(d * 6, inner + 2)
        ctx.curve_to(d * 13, inner - th, d * 25, outer - 6, d * 34, outer + 2)
        ctx.curve_to(d * 25, outer - 1, d * 14, inner + 2, d * 6, inner + 2 + th)
        ctx.close_path()
        rgba(ctx, hexc("#2A2220") if who != "amma" and who != "baba" else hexc("#B8B2AC"))
        ctx.fill()
    nz = 0.8 if who == "chotu" else 1.0
    soft(ctx, 5, 10 * nz, 6, 16 * nz, D, 0.42)
    soft(ctx, -2, 4 * nz, 3.4, 16 * nz, L, 0.8)
    for d in (-1, 1):
        ctx.move_to(d * 8 * nz, 18 * nz)
        ctx.curve_to(d * 10 * nz, 22 * nz, d * 8 * nz, 26 * nz, d * 3, 25 * nz)
        stroke(ctx, D, 1.5)
    my = 38 if who != "chotu" else 31
    hwm = 13 if who == "seth" else 11
    if op > 0.3:
        ctx.move_to(-hwm, my + bend)
        ctx.curve_to(-5, my - 2, 5, my - 2, hwm, my + bend)
        ctx.curve_to(6, my + op * 1.9 + 1, -6, my + op * 1.9 + 1, -hwm, my + bend)
        rgba(ctx, hexc("#3A0E10"))
        ctx.fill()
        if op > 1:
            line(ctx, [(-6, my + 0.6), (6, my + 0.6)], hexc("#F4E8DC"), 2.2)
    ctx.move_to(-hwm - 1, my + bend)
    ctx.curve_to(-5, my - 3, 5, my - 3, hwm + 1, my + bend)
    stroke(ctx, hexc("#8A3A30"), 2.6)
    soft(ctx, 0, my + 4 + op * 1.6, 8, 3, hexc("#C0685A"), 0.7)
    if mood in ("smile", "joy", "bhav"):
        for d in (-1, 1):
            ctx.move_to(d * (hwm + 5), my - 8)
            ctx.curve_to(d * (hwm + 9), my - 5, d * (hwm + 9), my, d * (hwm + 6), my + 3)
            stroke(ctx, D, 1.3, 0.55)
    if tear > 0.3:
        for d in (-1, 1):
            q = clamp((tear - 0.3) / 0.7)
            line(ctx, [(d * (P["eg"] + 2), ey + 6), (d * (P["eg"] + 5), ey + 6 + 34 * q)], (0.90, 0.96, 1), 1.8, 0.5)
    P["front"](ctx, t, P)
    if lit > 0:
        ctx.save()
        smooth(ctx, pts, k=0.16)
        ctx.clip()
        soft(ctx, -30, 10, 70, 80, hexc("#FFC870"), 0.45 * lit)
        ctx.restore()


# =============================================================================
# Bodies
# =============================================================================
def baazu(ctx, sh, el, wr, cloth, skin, kind="relaxed", side=1, r=(26, 22, 18), cuff=0.72, hs=1.0, ring=False):
    """Sleeved arm: cloth to the cuff, bare wrist, hand."""
    cx, cy = lerp(el[0], wr[0], cuff), lerp(el[1], wr[1], cuff)
    tube(ctx, [sh, ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2), el, (cx, cy)], [r[0], r[0] * 0.96, r[1], r[2]], cloth, 14, 1.6)
    tube(ctx, [(cx, cy), wr], [r[2] * 0.62, r[2] * 0.56], skin, 10, 1.2)
    ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
    if kind:
        m.hand(ctx, wr[0], wr[1], ang, skin, kind, hs, side)
        if ring:
            ctx.save()
            ctx.translate(wr[0], wr[1])
            ctx.rotate(ang)
            circle(ctx, 3 * side, -30 * hs, 4.2, GOLD)
            circle(ctx, 3 * side, -30 * hs, 1.8, hexc("#D8323E"))
            ctx.restore()


def neck(ctx, skin, y0, y1, w=22):
    form(ctx, [(-w, y0), (w, y0), (w + 4, y1), (-w - 4, y1)], skin[1], skin[2], (0, y0), (0, y1), k=0.08, w=1.1, blobs=[(0, y0 + 10, w, 10, skin[2], 0.35)])


SETH_POSE = {
    "stand": ((-124, -560), (-114, -440), (124, -560), (114, -440)),
    "namaste": ((-120, -560), (-16, -606), (120, -560), (16, -606)),
    "notes": ((-124, -560), (-114, -440), (138, -560), (84, -640)),
    "pocket": ((-124, -560), (-114, -440), (110, -560), (40, -620)),
    "tokri": ((-112, -548), (-58, -478), (112, -548), (58, -478)),
    "give": ((-122, -552), (-80, -470), (150, -610), (196, -512)),
    "offer": ((-124, -560), (-114, -440), (150, -560), (226, -520)),
}


def seth(ctx, x, y, s, t, pose="stand", mood="calm", a=1.0, flip=False, walk=0.0, joints=None, front=None, lean=0.0, **kw):
    """The rich Seth: plump, cream silk kurta to the knee, white pajama, maroon Nehru waistcoat, gold chain and rings."""
    def draw():
        ctx.save()
        ctx.translate(x, y - abs(math.sin(t * 6)) * 8 * s * walk)
        ctx.scale(-s if flip else s, s)
        ctx.rotate(lean)
        for d in (1, -1):                                                     # pajama legs and shoes
            lift = max(0, d * math.sin(t * 6)) * 22 * walk
            tube(ctx, [(d * 36, -300), (d * 38, -160 - lift * 0.4), (d * 38, -40 - lift)], [32, 25, 21], PAJAMA, 14, 1.6)
            form(ctx, [(d * 38 - 22, -40 - lift), (d * 38 + 22, -40 - lift), (d * 46 + 30, -8 - lift), (d * 40 + 24, 6 - lift), (d * 38 - 24, 6 - lift)],
                 hexc("#8A4A26"), hexc("#2E140A"), (-30, -40), (60, 6), k=0.14, blobs=[(d * 38 + 10, -26 - lift, 14, 6, hexc("#E0A070"), 0.6)])
        neck(ctx, SETH_SKIN, -776, -712, 26)

        def kurta_folds():
            for k in range(-3, 4):
                ctx.move_to(k * 30, -420)
                ctx.curve_to(k * 32, -360, k * 34, -300, k * 36, -252)
                stroke(ctx, SILK[2], 3, 0.25)
            soft(ctx, -20, -500, 70, 60, SILK[0], 0.7)                         # the round belly catches light
            soft(ctx, 90, -420, 30, 140, SILK[2], 0.6)
        form(ctx, [(-34, -730), (-94, -712), (-106, -680), (-100, -600), (-104, -520), (-118, -430), (-112, -330), (-104, -250), (104, -250), (112, -330),
                   (118, -430), (104, -520), (100, -600), (106, -680), (94, -712), (34, -730)], SILK[0], SILK[1], (-100, -700), (100, -260), k=0.12,
             w=1.8, inside=kurta_folds)
        for d in (-1, 1):
            line(ctx, [(d * 106, -330), (d * 104, -254)], SILK[2], 2.2, 0.7)
        ctx.move_to(-46, -724)                                                # gold chain with a small pendant
        ctx.curve_to(-30, -640, 30, -640, 46, -724)
        stroke(ctx, GOLD_D, 6)
        ctx.move_to(-46, -724)
        ctx.curve_to(-30, -640, 30, -640, 46, -724)
        stroke(ctx, GOLD, 3.4)
        circle(ctx, 0, -654, 7, GOLD)
        circle(ctx, -2, -656, 2.6, GOLD_L)
        for d in (-1, 1):                                                     # waistcoat halves
            form(ctx, [(d * 28, -734), (d * 84, -718), (d * 100, -690), (d * 96, -600), (d * 100, -500), (d * 106, -410), (d * 8, -400), (d * 6, -520),
                       (d * 14, -620), (d * 30, -700)], MAROON[0] if d < 0 else MAROON[1], MAROON[1] if d < 0 else MAROON[2], (-90, -700), (90, -420),
                 k=0.1, w=1.8, blobs=[(d * 54, -650, 26, 40, MAROON[0], 0.5 if d < 0 else 0.2)])
            line(ctx, [(d * 8, -404), (d * 6, -520), (d * 14, -620), (d * 30, -700)], GOLD, 2.2, 0.8)
        rrect(ctx, -90, -520, 52, 8, 3)
        rgba(ctx, GOLD, 0.7)
        ctx.fill()
        for k in range(5):
            circle(ctx, 8, -600 + 44 * k, 5, GOLD)
            circle(ctx, 7, -601 + 44 * k, 2, GOLD_L)
        form(ctx, [(-34, -748), (34, -748), (38, -724), (-38, -724)], MAROON[0], MAROON[2], (0, -748), (0, -724), k=0.1, w=1.4)    # Nehru collar
        line(ctx, [(-36, -726), (36, -726)], GOLD, 2)
        ctx.save()
        ctx.translate(0, -822)
        ctx.rotate(0.016 * math.sin(t * 1.4))
        ctx.scale(1.18, 1.18)
        chehra(ctx, t, "seth", mood, **kw)
        ctx.restore()
        J = joints or SETH_POSE.get(pose, SETH_POSE["stand"])
        sh = 98
        if pose == "namaste" and not joints:
            baazu(ctx, (-sh, -690), J[0], J[1], SILK, SETH_SKIN, None)
            baazu(ctx, (sh, -690), J[2], J[3], SILK, SETH_SKIN, None)
            m.joined_hands(ctx, 0, -606, SETH_SKIN, 1.15)
        else:
            baazu(ctx, (-sh, -690), J[0], J[1], SILK, SETH_SKIN, "relaxed", 1 if not joints else -1, ring=True)
            baazu(ctx, (sh, -690), J[2], J[3], SILK, SETH_SKIN, "fist" if pose in ("notes", "pocket") else "relaxed", -1, ring=True)
        if pose == "notes":
            gaddi(ctx, J[3][0] + 6, J[3][1] - 36, 0.9, -0.3)
        elif pose == "pocket":
            gaddi(ctx, J[3][0] - 4, J[3][1] - 24, 0.8, -1.2)
        elif pose == "tokri":
            tokri(ctx, 0, -470, 1.0, t)
        elif pose == "give":
            tokri(ctx, -96, -440, 0.82, t)
            samosa(ctx, J[3][0] + 10, J[3][1] - 34, 0.8, 0.3)
        elif pose == "offer":
            note10(ctx, J[3][0] + 18, J[3][1] - 6, 0.9, 0.4)
        if front:
            front(ctx)
        ctx.restore()
    group(ctx, a, draw)


PUJ_POSE = {
    "stand": ((-118, -560), (-108, -450), (118, -560), (108, -450)),
    "bless": ((-118, -560), (-108, -450), (138, -600), (160, -726)),
    "thali": ((-112, -556), (-58, -520), (112, -556), (58, -520)),
}


def pujari(ctx, x, y, s, t, pose="stand", mood="smile", a=1.0, flip=False, **kw):
    """The temple Pujari: saffron kurta, white dhoti with a red border, red stole, rudraksha mala."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        for d in (-1, 1):                                                     # bare feet
            form(ctx, [(d * 34 - 20, -24), (d * 34 + 20, -24), (d * 42 + 26, -4), (d * 40 + 20, 6), (d * 34 - 22, 6)], PUJ_SKIN[0], PUJ_SKIN[2], (-20, -24), (40, 6), k=0.14)

        def pleats():
            for k in range(-4, 5):
                ctx.move_to(k * 14, -430)
                ctx.curve_to(k * 16, -300, k * 19, -150, k * 21, -30)
                stroke(ctx, DHOTI_W[2], 2.6, 0.35)
        form(ctx, [(-70, -450), (70, -450), (84, -240), (92, -24), (-92, -24), (-84, -240)], DHOTI_W[0], DHOTI_W[1], (-80, -400), (80, -40), k=0.1, inside=pleats)
        line(ctx, [(-90, -34), (90, -34)], hexc("#C8202A"), 9)
        line(ctx, [(-90, -42), (90, -42)], GOLD, 3)
        neck(ctx, PUJ_SKIN, -760, -716, 19)
        form(ctx, [(-28, -730), (-86, -712), (-96, -684), (-88, -600), (-84, -470), (-88, -380), (88, -380), (84, -470), (88, -600), (96, -684), (86, -712), (28, -730)],
             SAFF_K[0], SAFF_K[1], (-80, -700), (80, -400), k=0.12, w=1.8, blobs=[(-40, -640, 40, 50, SAFF_K[0], 0.6), (70, -520, 26, 120, SAFF_K[2], 0.5)])
        line(ctx, [(0, -722), (0, -620)], SAFF_K[2], 2.4, 0.7)
        for k in range(23):                                                   # rudraksha mala
            an = math.pi * k / 22
            bx, by = -50 * math.cos(an), -718 + 120 * math.sin(an) ** 0.9
            circle(ctx, bx, by, 6, hexc("#5A2A14"))
            circle(ctx, bx - 1.6, by - 1.6, 2.2, hexc("#A8683A"))
        form(ctx, [(-96, -712), (-60, -730), (-36, -726), (20, -600), (80, -470), (90, -400), (50, -396), (-20, -520), (-86, -630)], STOLE[0], STOLE[1],
             (-80, -700), (80, -420), k=0.12, w=1.6)
        for w, c in ((6, GOLD_D), (3.4, GOLD)):
            ctx.move_to(-36, -726)
            ctx.curve_to(0, -660, 40, -540, 90, -404)
            stroke(ctx, c, w)
        ctx.save()
        ctx.translate(0, -808)
        ctx.rotate(0.014 * math.sin(t * 1.3))
        chehra(ctx, t, "pujari", mood, **kw)
        ctx.restore()
        J = PUJ_POSE.get(pose, PUJ_POSE["stand"])
        baazu(ctx, (-88, -690), J[0], J[1], SAFF_K, PUJ_SKIN, "relaxed" if pose != "thali" else None, 1, r=(22, 19, 15))
        baazu(ctx, (88, -690), J[2], J[3], SAFF_K, PUJ_SKIN, "open" if pose == "bless" else ("relaxed" if pose != "thali" else None), -1, r=(22, 19, 15))
        if pose == "bless":
            soft(ctx, J[3][0], J[3][1] - 40, 60, 60, GOLD_L, 0.4 + 0.15 * math.sin(t * 4))
        if pose == "thali":
            thali(ctx, 0, -512, 1.0, t)
        ctx.restore()
    group(ctx, a, draw)


CHOTU_POSE = {
    "stand": ((-80, -360), (-74, -290), (80, -360), (74, -290)),
    "reach": ((-80, -360), (-74, -290), (96, -410), (130, -480)),
    "eat": ((-70, -380), (-30, -420), (70, -380), (26, -470)),
}


def chotu(ctx, x, y, s, t, pose="stand", mood="hungry", a=1.0, flip=False, **kw):
    """The hungry boy: torn faded yellow T-shirt with a hole, old brown shorts, bare feet, big eyes."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        for d in (-1, 1):
            tube(ctx, [(d * 26, -230), (d * 28, -120), (d * 28, -24)], [17, 13, 11], CHOTU_SKIN, 12, 1.3)
            form(ctx, [(d * 28 - 14, -26), (d * 28 + 14, -26), (d * 34 + 20, -6), (d * 32 + 14, 4), (d * 28 - 16, 4)], CHOTU_SKIN[0], CHOTU_SKIN[2], (-14, -26), (30, 4), k=0.14)
            soft(ctx, d * 28, -60, 10, 18, hexc("#6A4A36"), 0.3)                     # dusty shins
        form(ctx, [(-56, -330), (56, -330), (62, -210), (8, -204), (0, -250), (-8, -204), (-62, -210)], SHORTS[0], SHORTS[1], (-50, -330), (50, -210), k=0.1)
        neck(ctx, CHOTU_SKIN, -500, -462, 21)
        J = CHOTU_POSE.get(pose, CHOTU_POSE["stand"])
        arms = ((((-58, -448), J[0], J[1]), -1), (((58, -448), J[2], J[3]), 1))
        for (sh, el, wr), side in arms:
            tube(ctx, [sh, (lerp(sh[0], el[0], 0.5), lerp(sh[1], el[1], 0.5))], [15, 14], TEE, 10, 1.4)

        def tee():
            soft(ctx, -26, -420, 34, 40, TEE[0], 0.7)
            soft(ctx, 52, -360, 20, 70, TEE[2], 0.5)
            soft(ctx, 20, -330, 26, 12, hexc("#8A7A4A"), 0.4)                      # stain
        form(ctx, [(-22, -474), (-64, -462), (-80, -440), (-66, -400), (-64, -320), (-52, -300), (-30, -306), (-10, -296), (12, -306), (36, -298), (64, -306), (66, -400),
                   (80, -440), (64, -462), (22, -474)], TEE[0], TEE[1], (-60, -470), (60, -300), k=0.1, w=1.6, inside=tee)
        form(ctx, [(28, -404), (40, -410), (44, -396), (34, -388), (26, -392)], CHOTU_SKIN[1], CHOTU_SKIN[2], (26, -410), (44, -388), k=0.2, w=1.2, edge=TEE[2])  # the hole
        ctx.move_to(-22, -474)
        ctx.curve_to(-10, -458, 10, -458, 22, -474)
        stroke(ctx, TEE[2], 2.4)
        for (sh, el, wr), side in arms:
            mid = (lerp(sh[0], el[0], 0.46), lerp(sh[1], el[1], 0.46))
            tube(ctx, [mid, el, wr], [11, 10, 8], CHOTU_SKIN, 12, 1.2)
            m.hand(ctx, wr[0], wr[1], math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2, CHOTU_SKIN, "relaxed" if pose != "reach" or side < 0 else "open", 0.78, -side)
        if pose == "eat":
            samosa(ctx, 0, -478, 0.62, 0.2, bite=True)
        ctx.save()
        ctx.translate(0, -540)
        ctx.rotate(0.02 * math.sin(t * 1.6))
        chehra(ctx, t, "chotu", mood, **kw)
        ctx.restore()
        ctx.restore()
    group(ctx, a, draw)


def baithe(ctx, x, y, s, t, who, pose="bowl", mood="hungry", a=1.0, flip=False, **kw):
    """Amma or Baba sitting on a step: folded legs under the cloth, thin arms, a steel bowl or a leaf plate."""
    skin = AMMA_SKIN if who == "amma" else BABA_SKIN
    cloth = LILAC if who == "amma" else GREY

    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(-s if flip else s, s)
        for d in (-1, 1):
            form(ctx, [(d * 60 - 22, -26), (d * 60 + 22, -26), (d * 66 + 30, -4), (d * 62 + 20, 6), (d * 60 - 24, 6)], skin[0], skin[2], (-20, -26), (40, 6), k=0.14)

        def folds():
            for k in range(-4, 5):
                ctx.move_to(k * 30, -200)
                ctx.curve_to(k * 34, -140, k * 38, -80, k * 40, -14)
                stroke(ctx, cloth[2], 3, 0.3)
        form(ctx, [(-150, -12), (-162, -86), (-124, -196), (0, -226), (124, -196), (162, -86), (150, -12)], cloth[0], cloth[1], (-140, -200), (140, -20), k=0.15, w=1.8,
             inside=folds)
        form(ctx, [(-96, -120), (-56, -126), (-54, -84), (-94, -80)], hexc("#C8A868") if who == "amma" else hexc("#8A8478"), hexc("#7A6030"), (-96, -126), (-54, -80), k=0.05, w=1)
        neck(ctx, skin, -506, -440, 19)
        if who == "amma":
            form(ctx, [(-74, -200), (-86, -330), (-80, -430), (-36, -466), (36, -466), (80, -430), (86, -330), (74, -200)], hexc("#7A9A84"), hexc("#2E4A38"), (-70, -450), (70, -220), k=0.12)
            form(ctx, [(30, -470), (84, -440), (92, -300), (80, -196), (-60, -196), (-80, -260), (-20, -340), (10, -420)], cloth[0], cloth[2], (-40, -440), (90, -220), k=0.12, w=1.6)
        else:
            def kurta():
                for k in range(4):
                    ctx.move_to(-60 + 34 * k, -470)
                    ctx.curve_to(-62 + 34 * k, -380, -64 + 36 * k, -300, -66 + 38 * k, -200)
                    stroke(ctx, GREY[2], 2.4, 0.3)
            form(ctx, [(-24, -472), (-78, -458), (-90, -430), (-84, -330), (-80, -200), (80, -200), (84, -330), (90, -430), (78, -458), (24, -472)], GREY[0], GREY[1], (-70, -460),
                 (70, -220), k=0.12, w=1.6, inside=kurta)
            form(ctx, [(52, -452), (76, -446), (72, -410), (56, -420)], BABA_SKIN[1], BABA_SKIN[2], (52, -452), (76, -410), k=0.2, w=1, edge=GREY[2])   # torn shoulder
            tube(ctx, [(-150, -620), (-140, -300), (-130, -10)], [7, 7, 6], (hexc("#B88A58"), hexc("#7A5230"), hexc("#3A220E")), 8)     # walking stick
        J = {"bowl": ((-96, -330), (-40, -250), (96, -330), (40, -250)), "take": ((-96, -330), (-40, -250), (110, -380), (170, -450)),
             "eat": ((-96, -330), (-40, -250), (86, -360), (30, -500))}[pose]
        for (sh, el, wr), side in ((((-74, -446), J[0], J[1]), -1), (((74, -446), J[2], J[3]), 1)):
            tube(ctx, [sh, el, wr], [16, 13, 9], skin, 12, 1.2)
            m.hand(ctx, wr[0], wr[1], math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2, skin, "open" if pose == "take" and side > 0 else "relaxed", 0.86, -side)
        if pose in ("bowl", "take", "eat"):
            katori(ctx, 0, -236, 0.9, full=pose == "eat")
        if pose == "eat":
            samosa(ctx, 24, -512, 0.62, -0.2, bite=True)
        ctx.save()
        ctx.translate(0, -556)
        ctx.rotate(0.016 * math.sin(t * 1.2 + len(who)))
        chehra(ctx, t, who, mood, **kw)
        ctx.restore()
        ctx.restore()
    group(ctx, a, draw)


# =============================================================================
# Props
# =============================================================================
def samosa(ctx, x, y, s=1.0, ang=0.0, bite=False, steam=0.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    pts = [(-40, 24), (-6, -40), (0, -44), (6, -40), (40, 24), (0, 32)]
    if bite:
        pts = [(-40, 24), (-6, -40), (0, -44), (10, -36), (18, -30), (24, -18), (20, -6), (30, 0), (40, 24), (0, 32)]
    form(ctx, pts, hexc("#F6C46A"), hexc("#B8661E"), (-30, -40), (30, 30), k=0.14, w=1.4,
         blobs=[(-12, -6, 14, 22, hexc("#FFE3A0"), 0.7), (20, 14, 16, 12, hexc("#8A4410"), 0.5)])
    line(ctx, [(0, -42), (0, 30)], hexc("#A85A1A"), 2, 0.6)
    for k in range(7):                                                        # crimped edge
        circle(ctx, -38 + 6 * k, 24 - 10.5 * k, 2.2, hexc("#E8A048"))
    if bite:
        form(ctx, [(10, -36), (18, -30), (24, -18), (20, -6), (14, -16)], hexc("#F2E06A"), hexc("#9AAA3A"), (10, -36), (24, -6), k=0.2, w=0)   # aloo inside
        for k in range(3):
            circle(ctx, 14 + 3 * k, -24 + 5 * k, 2, hexc("#4A8A2A"))
    ctx.restore()
    if steam > 0:
        for k in range(3):
            q = (t * 0.6 + k / 3) % 1
            soft(ctx, x - 12 + 12 * k + 10 * math.sin(t * 3 + k), y - 50 * s - 90 * q * s, 12 * s, 20 * s, (1, 1, 1), 0.35 * steam * math.sin(math.pi * q))


def tokri(ctx, x, y, s, t):
    """Wicker basket heaped with hot samosas."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k, (sx, sy, an) in enumerate(((-60, -18, -0.4), (60, -18, 0.4), (-26, -30, -0.15), (26, -30, 0.2), (0, -52, 0.0), (-44, -44, -0.5), (44, -46, 0.5))):
        samosa(ctx, sx, sy, 0.62, an)

    def weave():
        for k in range(-8, 9):
            line(ctx, [(k * 14, 0), (k * 12, 86)], hexc("#7A4A1A"), 2.2, 0.5)
        for k in range(5):
            line(ctx, [(-120, 14 + 17 * k), (120, 14 + 17 * k)], hexc("#E8B86A"), 3, 0.45)
    form(ctx, [(-104, 0), (104, 0), (84, 82), (60, 92), (-60, 92), (-84, 82)], hexc("#D89A4A"), hexc("#7A4614"), (-90, 0), (90, 90), k=0.1, w=1.8, inside=weave)
    ctx.save()
    ctx.scale(1, 0.26)
    ctx.new_sub_path()
    ctx.arc(0, 0, 106, 0, math.pi)
    stroke(ctx, hexc("#8A5418"), 10)
    ctx.restore()
    ctx.restore()
    for k in range(4):
        q = (t * 0.5 + k / 4) % 1
        soft(ctx, x - 50 * s + 34 * k * s + 12 * math.sin(t * 2 + k), y - 70 * s - 140 * q * s, 18 * s, 30 * s, (1, 1, 1), 0.3 * math.sin(math.pi * q))


def gaddi(ctx, x, y, s, ang):
    """A thick bundle of notes with a paper band."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    for k in range(6, -1, -1):
        rrect(ctx, -70 + k * 1.5, -30 - k * 3, 140, 60, 4)
        rgba(ctx, hexc("#C77AA8") if k else hexc("#E8A6CC"))
        ctx.fill_preserve()
        stroke(ctx, hexc("#6A2A50"), 1, 0.6)
    circle(ctx, 30, -2, 14, hexc("#B05A8E"), 0.6)
    rrect(ctx, -14, -34, 28, 68, 3)
    rgba(ctx, hexc("#FFF6E0"))
    ctx.fill()
    text(ctx, "500", -42, 0, 20, hexc("#5A1A40"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def note10(ctx, x, y, s, ang, shine=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    if shine > 0:
        glow(ctx, 0, 0, 120, GOLD_L, 0.7 * shine)
    rrect(ctx, -56, -26, 112, 52, 4)
    g = cairo.LinearGradient(-56, 0, 56, 0)
    g.add_color_stop_rgb(0, *hexc("#E8A870"))
    g.add_color_stop_rgb(1, *hexc("#B86A38"))
    ctx.set_source(g)
    ctx.fill_preserve()
    stroke(ctx, hexc("#5A2A10"), 1.4)
    circle(ctx, 22, 0, 13, hexc("#9A4A20"), 0.5)
    text(ctx, "10", -28, 2, 26, hexc("#4A1A08"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def katori(ctx, x, y, s, full=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-50, -6), (50, -6), (40, 26), (-40, 26)], hexc("#F0F2F6"), hexc("#7A808A"), (-50, 0), (50, 26), k=0.2, w=1.4, blobs=[(-20, 6, 14, 10, (1, 1, 1), 0.8)])
    ctx.save()
    ctx.scale(1, 0.25)
    ctx.new_sub_path()
    ctx.arc(0, -24, 50, 0, math.tau)
    rgba(ctx, hexc("#3A3E46") if not full else hexc("#C8862E"))
    ctx.fill_preserve()
    stroke(ctx, hexc("#E8ECF2"), 4)
    ctx.restore()
    ctx.restore()


def thali(ctx, x, y, s, t):
    """Brass aarti plate with a lit diya, flowers and roli."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.save()
    ctx.scale(1, 0.3)
    ctx.new_sub_path()
    ctx.arc(0, 0, 92, 0, math.tau)
    g = cairo.RadialGradient(-20, -20, 10, 0, 0, 92)
    g.add_color_stop_rgb(0, *GOLD_L)
    g.add_color_stop_rgb(1, *GOLD_D)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()
    for k in range(8):
        an = k * math.tau / 8
        circle(ctx, 58 * math.cos(an), 17 * math.sin(an), 8, hexc("#FF9A1E") if k % 2 else hexc("#FFD02E"))
    circle(ctx, -30, 2, 9, hexc("#D81E2A"))
    diya(ctx, 16, -6, 0.9, t)
    ctx.restore()


def diya(ctx, x, y, s, t, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -30, 90, hexc("#FFB347"), 0.55 * a)
    form(ctx, [(-28, -4), (28, -4), (18, 12), (-18, 12)], hexc("#D88A4A"), hexc("#6A2E10"), (0, -4), (0, 12), k=0.2, w=1)
    fl = 1 + 0.08 * math.sin(t * 17)
    for k, c in ((1.0, "#FF7A1A"), (0.66, "#FFC23A"), (0.36, "#FFFCE0")):
        h = 34 * k * fl
        ctx.move_to(0, -4)
        ctx.curve_to(-9 * k, -h * 0.3, -3 * k + 2 * math.sin(t * 11), -h * 0.7, 2 * math.sin(t * 9), -h - 4)
        ctx.curve_to(4 * k, -h * 0.7, 9 * k, -h * 0.3, 0, -4)
        rgba(ctx, hexc(c), 0.95 * a)
        ctx.fill()
    ctx.restore()


def daan_peti(ctx, x, y, s, glow_a=0.0):
    """Red steel daan box with a brass slot."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow_a > 0:
        glow(ctx, 0, -110, 260, GOLD_L, 0.8 * glow_a)
    form(ctx, [(-96, -210), (96, -210), (100, 0), (-100, 0)], hexc("#D8423E"), hexc("#6A0E14"), (-90, -210), (90, 0), k=0.02, w=2,
         blobs=[(-50, -150, 40, 50, hexc("#FF8A7A"), 0.5)])
    form(ctx, [(-110, -230), (110, -230), (96, -206), (-96, -206)], hexc("#FFE08A"), GOLD_D, (0, -230), (0, -206), k=0.02, w=1.4)
    rrect(ctx, -50, -224, 100, 10, 4)
    rgba(ctx, hexc("#1A0A06"))
    ctx.fill()
    rrect(ctx, -70, -150, 140, 70, 8)
    rgba(ctx, GOLD, 0.9)
    ctx.fill()
    text(ctx, "DAAN", 0, -114, 40, hexc("#6A0E14"), font=CAPTION_FONT, bold=False)
    circle(ctx, 0, -40, 10, GOLD_D)
    ctx.restore()


def murti(ctx, x, y, s, t, lit=0.5):
    """White marble Krishna murti in temple shringar: gold mukut with a peacock feather, yellow poshak, marigold mala,
    pearl nose ring, gold flute. A statue, not an animated figure."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -380, 440, hexc("#FFE6A0"), 0.35 + 0.4 * lit)
    for k in range(26):                                                       # brass prabhavali with flame points
        an = math.pi + k * math.pi / 25
        cx, cy = 236 * math.cos(an), -330 + 262 * math.sin(an)
        ctx.save()
        ctx.translate(cx, cy)
        ctx.rotate(an + math.pi / 2)
        ctx.move_to(-9, 0)
        ctx.curve_to(-8, -14, -3, -22, 0, -30)
        ctx.curve_to(3, -22, 8, -14, 9, 0)
        ctx.close_path()
        rgba(ctx, GOLD)
        ctx.fill()
        ctx.restore()
    ctx.new_sub_path()
    ctx.save()
    ctx.translate(0, -330)
    ctx.scale(1, 262 / 222)
    ctx.arc(0, 0, 222, math.pi, 0)
    ctx.restore()
    stroke(ctx, GOLD, 12)
    for k in range(11):                                                       # lotus pedestal
        px = -110 + 22 * k
        form(ctx, [(px - 18, 0), (px, -54 + 10 * abs(k - 5) / 5), (px + 18, 0)], hexc("#FFD8E4"), hexc("#C8608A"), (px, -50), (px, 0), k=0.2, w=1)
    marble = (hexc("#FFFFFF"), hexc("#F2ECE6"), hexc("#B8AEA8"))

    def emb():
        for k in range(9):
            for j in range(4):
                circle(ctx, -100 + 25 * k + (12 if j % 2 else 0), -250 + 50 * j, 4, GOLD_L, 0.8)
    form(ctx, [(-60, -330), (60, -330), (118, -80), (128, -52), (-128, -52), (-118, -80)], hexc("#FFE878"), hexc("#C88A10"), (-80, -330), (90, -60), k=0.1, w=1.6, inside=emb)
    line(ctx, [(-126, -60), (126, -60)], hexc("#D8202A"), 10)
    line(ctx, [(-126, -68), (126, -68)], GOLD_L, 3)
    for d in (-1, 1):                                                         # long black tresses behind the shoulders
        form(ctx, [(d * 40, -560), (d * 66, -520), (d * 74, -440), (d * 70, -380), (d * 54, -390), (d * 50, -470)], hexc("#3A3238"), hexc("#0E0A0E"), (0, -560), (0, -380), k=0.16, w=1)
    form(ctx, [(-56, -440), (56, -440), (62, -330), (-62, -330)], marble[0], marble[2], (-50, -440), (50, -330), k=0.12, w=1.2)
    for d, (el, wr) in ((-1, ((-84, -372), (-40, -394))), (1, ((88, -378), (66, -404)))):
        tube(ctx, [(d * 60, -428), el, wr], [17, 14, 12], marble, 10, 1)
        circle(ctx, wr[0], wr[1], 12, marble[1])
        for k in range(2):                                                    # gold kangan
            circle(ctx, lerp(el[0], wr[0], 0.72 + 0.1 * k), lerp(el[1], wr[1], 0.72 + 0.1 * k), 13, GOLD, 0.0)
        line(ctx, [(lerp(el[0], wr[0], .75), lerp(el[1], wr[1], .75) - 12), (lerp(el[0], wr[0], .75), lerp(el[1], wr[1], .75) + 12)], GOLD, 5)
    tube(ctx, [(-112, -386), (132, -410)], [6.5, 6.5], (GOLD_L, GOLD, GOLD_D), 8)
    ctx.move_to(-44, -436)                                                    # gold necklace
    ctx.curve_to(-30, -400, 30, -400, 44, -436)
    stroke(ctx, GOLD, 5)
    for k in range(17):                                                       # marigold mala
        an = math.pi * k / 16
        bx, by = -66 * math.cos(an), -432 + 230 * math.sin(an)
        circle(ctx, bx, by, 11, hexc("#FF8A1A") if k % 2 else hexc("#FFC21E"))
        circle(ctx, bx - 3, by - 3, 4, hexc("#FFE08A"))
    form(ctx, [(-50, -478), (-54, -520), (-44, -556), (0, -570), (44, -556), (54, -520), (50, -478), (30, -446), (0, -438), (-30, -446)], marble[0], marble[1],
         (-40, -560), (40, -440), k=0.16, w=1.4, blobs=[(-26, -482, 14, 9, hexc("#FFB8B8"), 0.55), (26, -482, 14, 9, hexc("#FFB8B8"), 0.55),
                                                         (40, -500, 14, 40, marble[2], 0.45)])
    for d in (-1, 1):                                                         # makar kundal ear-rings
        circle(ctx, d * 56, -486, 9, GOLD)
        circle(ctx, d * 56, -486, 4, hexc("#D8323E"))
    for d in (-1, 1):                                                         # large gentle painted eyes
        ex = d * 22
        ctx.move_to(ex - 17, -510)
        ctx.curve_to(ex - 8, -526, ex + 10, -526, ex + 19, -512 - 2 * d)
        ctx.curve_to(ex + 8, -500, ex - 8, -500, ex - 17, -510)
        ctx.close_path()
        rgba(ctx, hexc("#FFFFFF"))
        ctx.fill_preserve()
        stroke(ctx, hexc("#1A1010"), 2.2)
        circle(ctx, ex + 1, -511, 7.5, hexc("#2A1A12"))
        circle(ctx, ex + 1, -511, 4, hexc("#000000"))
        circle(ctx, ex - 1.5, -514, 2.2, hexc("#FFFFFF"))
        ctx.move_to(ex - 15, -528)                                            # brows
        ctx.curve_to(ex - 6, -536, ex + 8, -536, ex + 17, -530)
        stroke(ctx, hexc("#2A1A12"), 2.6)
    soft(ctx, 3, -492, 5, 12, marble[2], 0.5)
    ctx.move_to(-13, -468)                                                    # soft smile
    ctx.curve_to(-6, -459, 6, -459, 13, -468)
    stroke(ctx, hexc("#D8404A"), 4.2)
    circle(ctx, 7, -480, 3.4, hexc("#FFFFFF"))                                # pearl nose ring
    for d in (-1, 1):                                                         # sandal U tilak with red line
        line(ctx, [(d * 7, -556), (d * 5, -532), (0, -526)], hexc("#FFE6B8"), 4)
    line(ctx, [(0, -552), (0, -530)], hexc("#E02A2A"), 3.4)
    form(ctx, [(-58, -556), (-66, -600), (-50, -628), (-34, -612), (-22, -660), (0, -690), (22, -660), (34, -612), (50, -628), (66, -600), (58, -556)],
         GOLD_L, GOLD_D, (-50, -680), (50, -556), k=0.12, w=1.6, blobs=[(-24, -610, 14, 30, (1, 1, 0.9), 0.6)])
    line(ctx, [(-58, -562), (58, -562)], GOLD_D, 4)
    for k in range(5):
        dv.gem(ctx, -36 + 18 * k, -578, 5, hexc("#2E9E74") if k % 2 else hexc("#D8323E"))
    dv.gem(ctx, 0, -640, 8, hexc("#2E7EDC"))
    ctx.save()                                                                # peacock feather
    ctx.translate(30, -660)
    ctx.rotate(0.45 + 0.03 * math.sin(t * 2))
    for k in range(16):
        line(ctx, [(0, -10 - 6 * k), (-22 + 3 * (k % 2), -30 - 6 * k)], hexc("#3E9A5A"), 2, 0.8)
        line(ctx, [(0, -10 - 6 * k), (22 - 3 * (k % 2), -30 - 6 * k)], hexc("#3E9A5A"), 2, 0.8)
    line(ctx, [(0, 0), (0, -120)], hexc("#E8E0B8"), 2.4)
    dv.ell(ctx, 0, -110, 18, 24)
    rgba(ctx, hexc("#2E8A4A"))
    ctx.fill()
    dv.ell(ctx, 0, -108, 12, 16)
    rgba(ctx, hexc("#C8A020"))
    ctx.fill()
    dv.ell(ctx, 0, -106, 8, 11)
    rgba(ctx, hexc("#1A50B8"))
    ctx.fill()
    circle(ctx, 0, -104, 4, hexc("#0A1A3A"))
    ctx.restore()
    ctx.restore()


# =============================================================================
# Places
# =============================================================================
STEP0, STEP_H = 1190, 100


def step_y(k):
    return STEP0 + k * STEP_H


def _mandir(c):
    g = cairo.LinearGradient(0, 0, 0, 1200)
    for at, col in ((0, "#5E9CDA"), (0.34, "#B8D6EE"), (0.62, "#F6D8A8"), (0.85, "#F2B47A")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.set_source(g)
    c.paint()
    soft(c, 880, 560, 300, 300, hexc("#FFF2C8"), 0.8)
    for k, (col, yy) in enumerate((("#7AA088", 1000), ("#4E7A5E", 1060))):  # far hills and trees
        c.move_to(-100, yy)
        for x in range(-100, W + 120, 40):
            c.line_to(x, yy - 50 * abs(math.sin(x / 90 + k * 3)) - 30 * math.sin(x / 37 + k))
        c.line_to(W + 100, 1300)
        c.line_to(-100, 1300)
        c.close_path()
        rgba(c, hexc(col))
        c.fill()
    for k in range(14):                                                       # peepal canopy on the left
        soft(c, 40 + 70 * rnd(k, 1) * 3, 520 + 380 * rnd(k, 2), 120, 100, hexc("#2E5A32") if k % 2 else hexc("#3E7A3E"), 0.95)
    tube(c, [(120, 1200), (130, 900), (150, 700)], [34, 26, 18], (hexc("#8A6A4A"), hexc("#5A3E28"), hexc("#2A1A10")), 10)
    stone = (hexc("#FFF6E2"), hexc("#E6D2AE"), hexc("#9A8260"))
    form(c, [(400, 770), (408, 640), (436, 500), (486, 392), (540, 350), (594, 392), (644, 500), (672, 640), (680, 770)], stone[0], stone[2], (420, 400), (680, 760), k=0.14, w=2,
         inside=lambda: ([(line(c, [(380, 380 + 34 * j), (700, 380 + 34 * j)], stone[2], 2, 0.5)) for j in range(12)],
                         [(line(c, [(540 + 40 * j, 352), (540 + 66 * j, 770)], stone[2], 2, 0.45)) for j in range(-3, 4)]))
    dv.ell(c, 540, 346, 54, 16)
    rgba(c, hexc("#E8D4AE"))
    c.fill_preserve()
    stroke(c, stone[2], 2)
    form(c, [(522, 336), (518, 300), (540, 270), (562, 300), (558, 336)], GOLD_L, GOLD_D, (520, 270), (560, 336), k=0.2, w=1.4)
    line(c, [(540, 270), (540, 150)], hexc("#6A4A2A"), 4)
    for sx in (330, 750):                                                     # side domes
        form(c, [(sx - 80, 770), (sx - 70, 700), (sx - 30, 650), (sx, 636), (sx + 30, 650), (sx + 70, 700), (sx + 80, 770)], stone[0], stone[2], (sx - 60, 640), (sx + 60, 770), k=0.16, w=1.6)
        form(c, [(sx - 8, 640), (sx, 610), (sx + 8, 640)], GOLD_L, GOLD_D, (sx, 610), (sx, 640), k=0.2, w=1)
    form(c, [(230, 770), (850, 770), (860, 1130), (220, 1130)], stone[0], stone[1], (230, 770), (850, 1130), k=0.02, w=2, blobs=[(800, 950, 80, 200, stone[2], 0.5)])
    for px in (270, 370, 710, 810):                                           # pillars
        form(c, [(px - 22, 800), (px + 22, 800), (px + 22, 1120), (px - 22, 1120)], stone[0], stone[2], (px - 22, 0), (px + 22, 0), k=0.02, w=1.4)
        rrect(c, px - 30, 790, 60, 18, 4)
        rgba(c, stone[1])
        c.fill()
    c.move_to(440, 1130)                                                      # glowing doorway
    c.line_to(440, 930)
    c.curve_to(440, 860, 640, 860, 640, 930)
    c.line_to(640, 1130)
    c.close_path()
    g = cairo.LinearGradient(0, 870, 0, 1130)
    g.add_color_stop_rgb(0, *hexc("#FFD27A"))
    g.add_color_stop_rgb(1, *hexc("#C8601E"))
    c.set_source(g)
    c.fill_preserve()
    stroke(c, stone[2], 6)
    soft(c, 540, 1040, 40, 70, hexc("#3A1A0A"), 0.7)                          # the murti far inside
    for k in range(15):                                                       # marigold toran
        x = 430 + 160 * k / 14 * 1.4
        yy = 880 + 22 * math.sin(math.pi * k / 14)
        circle(c, x - 60 + 30, yy, 9, hexc("#FF8A1A") if k % 2 else hexc("#FFC21E"))
    form(c, [(150, 1130), (930, 1130), (960, 1190), (120, 1190)], hexc("#EADCC0"), hexc("#A88E68"), (0, 1130), (0, 1190), k=0.02, w=1.6)
    for k in range(8):                                                        # the steps, down to the bottom edge
        y0 = step_y(k)
        g = cairo.LinearGradient(0, y0, 0, y0 + STEP_H)
        for at, col in ((0, "#F2E4C8"), (0.16, "#E0CCA8"), (0.2, "#B89C76"), (1, "#8E7454")):
            g.add_color_stop_rgb(at, *hexc(col))
        c.set_source(g)
        c.rectangle(-120, y0, W + 240, STEP_H)
        c.fill()
        line(c, [(-120, y0), (W + 120, y0)], hexc("#FFF8E8"), 3, 0.7)
        for j in range(5):
            x = rnd(j, k + 4) * W
            line(c, [(x, y0 + 30), (x + 20, y0 + 54), (x + 10, y0 + 80)], hexc("#6A5236"), 1.4, 0.35)
    for k in range(12):                                                       # fallen petals
        circle(c, rnd(k, 31) * W, step_y(int(rnd(k, 32) * 7)) + 10 + 6 * rnd(k, 33), 5, hexc("#FF9A2A") if k % 2 else hexc("#FF5A6A"), 0.8)
    for k, (cx, cy) in enumerate(((610, step_y(0) + 8), (640, step_y(0) + 6))):    # chappals left at the door
        dv.ell(c, cx, cy, 20, 7)
        rgba(c, hexc("#3A2A20"))
        c.fill()


def mandir(ctx, t):
    stamp(ctx, cached("client_mandir", _mandir))
    ph = t * 4
    ctx.move_to(540, 154)                                                     # saffron flag
    ctx.curve_to(600, 150 + 10 * math.sin(ph), 640, 176 + 8 * math.sin(ph + 1), 690, 186 + 12 * math.sin(ph + 2))
    ctx.curve_to(640, 196 + 8 * math.sin(ph + 1.6), 600, 206 + 10 * math.sin(ph + 0.6), 540, 216)
    ctx.close_path()
    rgba(ctx, hexc("#FF8A1A"))
    ctx.fill()
    glow(ctx, 540, 1020, 160, hexc("#FFB347"), 0.35 + 0.08 * math.sin(t * 7))
    for k in range(6):                                                        # birds
        bx = (200 + 140 * k + t * 40) % (W + 200) - 100
        by = 260 + 40 * math.sin(k * 2.1)
        f = 6 * math.sin(t * 9 + k)
        line(ctx, [(bx - 12, by - f), (bx, by), (bx + 12, by - f)], hexc("#3A3A4A"), 2.4, 0.7)


def _garbh(c):
    g = cairo.LinearGradient(0, 0, 0, 1150)
    for at, col in ((0, "#2A120A"), (0.5, "#5E2E16"), (1, "#3A1A0C")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.set_source(g)
    c.paint()
    for j in range(12):                                                       # stone blocks
        y = 90 * j
        line(c, [(0, y), (W, y)], hexc("#1E0C06"), 2, 0.5)
        for k in range(7):
            x = 180 * k + (90 if j % 2 else 0)
            line(c, [(x, y), (x, y + 90)], hexc("#1E0C06"), 2, 0.4)
    c.move_to(300, 1110)                                                      # carved golden frame round the sanctum
    c.line_to(300, 420)
    c.curve_to(300, 250, 780, 250, 780, 420)
    c.line_to(780, 1110)
    c.close_path()
    stroke(c, GOLD_D, 46)
    c.move_to(300, 1110)
    c.line_to(300, 420)
    c.curve_to(300, 250, 780, 250, 780, 420)
    c.line_to(780, 1110)
    c.close_path()
    stroke(c, GOLD, 30)
    for k in range(26):
        an = math.pi + k * math.pi / 25
        circle(c, 540 + 240 * math.cos(an), 420 + 160 * math.sin(an), 5, GOLD_L)
    c.move_to(318, 1100)
    c.line_to(318, 424)
    c.curve_to(318, 272, 762, 272, 762, 424)
    c.line_to(762, 1100)
    c.close_path()
    g = cairo.RadialGradient(540, 700, 40, 540, 700, 420)
    g.add_color_stop_rgb(0, *hexc("#B8202E"))
    g.add_color_stop_rgb(1, *hexc("#4A0610"))
    c.set_source(g)
    c.fill()
    for sx in (346, 734):                                                     # hanging marigold strings
        for k in range(18):
            circle(c, sx + 4 * math.sin(k), 300 + 40 * k, 12, hexc("#FF8A1A") if k % 2 else hexc("#FFC21E"))
    form(c, [(380, 1040), (700, 1040), (720, 1110), (360, 1110)], hexc("#FFF6E8"), hexc("#B8A68A"), (0, 1040), (0, 1110), k=0.02, w=1.6)
    line(c, [(360, 1108), (720, 1108)], GOLD, 5)
    g = cairo.LinearGradient(0, 1110, 0, H + 100)                             # marble floor
    g.add_color_stop_rgb(0, *hexc("#E8DCC6"))
    g.add_color_stop_rgb(1, *hexc("#A8906E"))
    c.rectangle(-100, 1110, W + 200, H)
    c.set_source(g)
    c.fill()
    for k in range(-8, 9):
        line(c, [(540 + 60 * k, 1110), (540 + 260 * k, H + 100)], hexc("#8A7254"), 2, 0.4)
    for j in range(9):
        y = 1110 + 14 * j * j
        line(c, [(-100, y), (W + 100, y)], hexc("#8A7254"), 2, 0.4)
    for sx in (190, 890):                                                     # brass lamp stands
        tube(c, [(sx, 1250), (sx, 900)], [9, 7], (GOLD_L, GOLD, GOLD_D), 8)
        dv.ell(c, sx, 1254, 50, 14)
        rgba(c, GOLD_D)
        c.fill()
        dv.ell(c, sx, 900, 40, 10)
        rgba(c, GOLD)
        c.fill()


def garbh(ctx, t, lit=0.5):
    stamp(ctx, cached("client_garbh", _garbh))
    murti(ctx, 540, 1040, 1.0, t, lit)
    for sx in (190, 890):
        diya(ctx, sx, 896, 1.2, t + sx)
    for sx in (430, 650):                                                     # temple bells
        line(ctx, [(sx, 250), (sx + 4 * math.sin(t * 2 + sx), 330)], GOLD_D, 3)
        ctx.save()
        ctx.translate(sx + 4 * math.sin(t * 2 + sx), 330)
        ctx.rotate(0.05 * math.sin(t * 2 + sx))
        form(ctx, [(-22, 50), (-18, 12), (-10, 0), (10, 0), (18, 12), (22, 50)], GOLD_L, GOLD_D, (-20, 0), (20, 50), k=0.1, w=1.4)
        ctx.restore()


def _dukaan(c):
    g = cairo.LinearGradient(0, 0, 0, 1200)
    for at, col in ((0, "#1E2440"), (0.3, "#6A3A20"), (1, "#8A4A22")):
        g.add_color_stop_rgb(at, *hexc(col))
    c.set_source(g)
    c.paint()
    for j in range(3):                                                        # shelves of sweets
        y = 420 + 190 * j
        rrect(c, 60, y + 120, 960, 18, 4)
        rgba(c, hexc("#4A2410"))
        c.fill()
        for k in range(9):
            x = 110 + 105 * k
            kind = (k + j) % 3
            for q in range(5):
                if kind == 0:
                    circle(c, x + 14 * (q % 3) - 14, y + 100 - 16 * (q // 3), 11, hexc("#F2A01E"))
                elif kind == 1:
                    rrect(c, x - 30 + 13 * q, y + 92, 12, 22, 2)
                    rgba(c, hexc("#F4EAD0") if q % 2 else hexc("#9AD08A"))
                    c.fill()
                else:
                    c.new_sub_path()
                    c.arc(x - 20 + 10 * q, y + 98, 14, 0, math.tau)
                    stroke(c, hexc("#FF8A1A"), 4)
    soft(c, 540, 300, 300, 120, hexc("#FFE0A0"), 0.5)
    line(c, [(540, 0), (540, 230)], hexc("#2A2A2A"), 3)
    circle(c, 540, 250, 24, hexc("#FFF4C8"))
    form(c, [(-100, 1160), (W + 100, 1160), (W + 100, H + 100), (-100, H + 100)], hexc("#B86A3A"), hexc("#4A200E"), (0, 1160), (0, 1900), k=0.02, w=0)   # brick stove
    for j in range(12):
        y = 1180 + 60 * j
        line(c, [(-100, y), (W + 100, y)], hexc("#3A1608"), 3, 0.6)
        for k in range(10):
            x = 120 * k + (60 if j % 2 else 0)
            line(c, [(x, y), (x, y + 60)], hexc("#3A1608"), 3, 0.5)


def dukaan(ctx, t, fry=1.0):
    stamp(ctx, cached("client_dukaan", _dukaan))
    for k in range(9):                                                        # fire under the kadhai
        x = 300 + 60 * k
        h = 90 + 40 * math.sin(t * 9 + k * 1.7)
        ctx.move_to(x - 26, 1300)
        ctx.curve_to(x - 20, 1300 - h * 0.5, x + 6 * math.sin(t * 7 + k), 1300 - h * 0.8, x, 1300 - h)
        ctx.curve_to(x + 8, 1300 - h * 0.6, x + 20, 1300 - h * 0.3, x + 26, 1300)
        rgba(ctx, hexc("#FF8A1A"), 0.9)
        ctx.fill()
    glow(ctx, 540, 1260, 420, hexc("#FF8A2A"), 0.5)
    ctx.save()                                                                # the kadhai
    ctx.translate(540, 1180)
    ctx.save()
    ctx.scale(1, 0.3)
    ctx.new_sub_path()
    ctx.arc(0, 0, 400, 0, math.pi)
    ctx.restore()
    ctx.curve_to(-380, 160, 380, 160, 400, 0)
    rgba(ctx, hexc("#1A1616"))
    ctx.fill()
    ctx.save()
    ctx.scale(1, 0.28)
    ctx.new_sub_path()
    ctx.arc(0, 0, 384, 0, math.tau)
    g = cairo.RadialGradient(-80, -100, 20, 0, 0, 384)
    g.add_color_stop_rgb(0, *hexc("#F2C24A"))
    g.add_color_stop_rgb(1, *hexc("#9A5A10"))
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()
    ctx.save()
    ctx.scale(1, 0.3)
    ctx.new_sub_path()
    ctx.arc(0, 0, 400, 0, math.tau)
    stroke(ctx, hexc("#4A4444"), 14)
    ctx.restore()
    for k in range(30):                                                       # bubbling oil
        q = (t * 1.6 + rnd(k, 1)) % 1
        circle(ctx, (rnd(k, 2) - 0.5) * 640, (rnd(k, 3) - 0.5) * 160, 3 + 6 * q, hexc("#FFE89A"), 0.7 * (1 - q))
    for k in range(9):
        sx, sy = (rnd(k, 5) - 0.5) * 560, (rnd(k, 6) - 0.5) * 120
        samosa(ctx, sx, sy - 14 + 4 * math.sin(t * 5 + k), 1.35, (rnd(k, 7) - 0.5) * 1.4)
    ctx.restore()
    for k in range(7):                                                        # steam
        q = (t * 0.45 + k / 7) % 1
        soft(ctx, 260 + 90 * k + 30 * math.sin(t + k), 1100 - 520 * q, 60, 90, (1, 1, 1), 0.22 * fry * math.sin(math.pi * q))


# =============================================================================
# Shots
# =============================================================================
def cam(ctx, z, fx, fy, sx=540, sy=None):
    ctx.translate(sx, fy if sy is None else sy)
    ctx.scale(z, z)
    ctx.translate(-fx, -fy)


def shadow(ctx, x, y, rx, a=0.45):
    soft(ctx, x, y, rx, rx * 0.16, (0.12, 0.06, 0.02), a)


def steps_people(ctx, t, mood="hungry", poses=("bowl", "bowl", "stand"), chotu_look=(0.5, -0.4)):
    shadow(ctx, 170, step_y(1) + 6, 170)
    baithe(ctx, 170, step_y(1) + 4, 0.78, t, "baba", poses[0], mood, look=(0.4, 0.2))
    shadow(ctx, 870, step_y(2) + 6, 170)
    baithe(ctx, 870, step_y(2) + 4, 0.82, t, "amma", poses[1], mood, look=(-0.5, 0.2))
    shadow(ctx, 690, step_y(2) + 6, 80)
    chotu(ctx, 690, step_y(2) + 4, 0.86, t, poses[2], mood, look=chotu_look)


def hook_wide(ctx, t, walk=1.0):
    mandir(ctx, t)
    steps_people(ctx, t)
    sx = lerp(330, 420, clamp(t / 3))
    shadow(ctx, sx, step_y(5) + 10, 120)
    seth(ctx, sx, step_y(5) + 8, 0.96, t, "stand", "calm", walk=walk, look=(0.6, -0.2))


def grain(ctx, t):
    _film_grain(ctx, t)


def cut_flash(ctx, t, at, c=(1, 0.95, 0.85), a=0.5, dur=0.25):
    if at <= t < at + dur:
        shade(ctx, "#FFF2D8", a * (1 - (t - at) / dur))


class Two(Cued):
    """Two shots per scene: A until the cue word, then B."""
    CUE = ("TO", 0.45)
    SFX_A, SFX_B = "whoosh", "shimmer"

    def cut(self, d):
        return max(0.8, min(d - 0.8, self.cue(self.CUE[0], d * self.CUE[1]) - 0.05))

    def events(self, d):
        return [(0.05, self.SFX_A), (self.cut(d), self.SFX_B)] if self.SFX_A else [(self.cut(d), self.SFX_B)]

    def draw(self, ctx, t, d):
        c = self.cut(d)
        if t < c:
            self.a(ctx, t, clamp(t / c))
        else:
            self.b(ctx, t, clamp((t - c) / max(0.1, d - c)))
            cut_flash(ctx, t, c)
        grain(ctx, t)


class Pahuncha(Two):
    CUE = ("TO", 0.45)
    SFX_A = None

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, lerp(1.0, 1.06, ease_in_out(u)), 540, 1100)
        hook_wide(ctx, t)
        ctx.restore()
        hook_text(ctx, t, "NOTON KI GADDI", "WAPAS KYUN RAKHI?", hold=2.6, fade=0.25, y=200)

    def b(self, ctx, t, u):
        ctx.save()
        cam(ctx, lerp(1.9, 2.05, ease_in_out(u)), lerp(820, 760, ease_in_out(u)), 1000, 540, 900)
        mandir(ctx, t)
        steps_people(ctx, t, chotu_look=(-0.2, -0.3))
        ctx.restore()
        shade(ctx, "#1A0A04", 0.10)


class Darshan(Two):
    CUE = ("NOTE", 0.4)

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, lerp(1.0, 1.05, ease_in_out(u)), 540, 1000)
        garbh(ctx, t, 0.6)
        shadow(ctx, 820, 1640, 130)
        seth(ctx, 820, 1636, 1.06, t, "namaste", "pray")
        ctx.restore()

    def b(self, ctx, t, u):
        ctx.save()
        cam(ctx, 1.6, 700, 1000, 540, 1000)
        garbh(ctx, t, 0.4)
        ctx.restore()
        shade(ctx, "#1A0804", 0.3)
        daan_peti(ctx, 900, 1780, 1.5)
        k = ease_out_back(clamp(u * 2.2))
        seth(ctx, 560, 2300, 2.0, t, "notes", "calm", look=(0.8, 0.4),
             joints=((-124, -560), (-114, -440), (138, -560), (lerp(110, 150, k), lerp(-520, -650, k))))


class Nazar(Two):
    CUE = ("USKE", 0.5)
    SFX_B = "soft_thud"

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, 2.4, 690, 960, 540, 700)
        mandir(ctx, t)
        ctx.restore()
        shade(ctx, "#2A1408", 0.35)
        s = lerp(3.1, 3.4, ease_in_out(u))
        chotu(ctx, 540, 760 + 560 * s, s, t, "stand", "hungry", look=(0.7, -0.8), tear=0.4)
        hx, hy = 880 + 14 * math.sin(t * 2), 380 + 8 * math.sin(t * 2.6)
        ctx.save()
        ctx.translate(hx, hy)
        ctx.scale(1.7, 1.7)
        baazu(ctx, (220, -260), (140, -120), (0, 0), SILK, SETH_SKIN, "fist", -1, ring=True)
        gaddi(ctx, -6, -36, 0.9, -0.3)
        ctx.restore()
        glow(ctx, hx, hy - 40, 220, hexc("#FFE0F0"), 0.25)

    def b(self, ctx, t, u):
        ctx.save()
        cam(ctx, 1.6, 560, 1000, 540, 1000)
        mandir(ctx, t)
        ctx.restore()
        shade(ctx, "#2A1408", 0.25)
        seth(ctx, 600, 2350, 2.1, t, "notes", "soft" if u > 0.3 else "shock", look=(-0.7, 0.7))
        chotu(ctx, 170, 1950, 1.5, t, "stand", "hungry", look=(0.8, -0.8))


class Tokri(Two):
    CUE = ("AUR", 0.45)

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, 1.4, 600, 1100)
        mandir(ctx, t)
        ctx.restore()
        shade(ctx, "#2A1408", 0.2)
        k = ease_in_out(clamp(u * 1.4))
        seth(ctx, 560, 2040, 1.75, t, "pocket" if k > 0.6 else "notes", "smile" if k > 0.6 else "soft", look=(-0.6, 0.4),
             joints=((-124, -560), (-114, -440), (lerp(138, 110, k), -560), (lerp(84, 34, k), lerp(-640, -600, k))))

    def b(self, ctx, t, u):
        if u < 0.5:
            dukaan(ctx, t)
            q = clamp(u * 2)
            ctx.save()                                                        # the halwai's jhara lifts samosas
            ctx.translate(lerp(900, 720, q), lerp(700, 980, math.sin(math.pi * q)))
            ctx.rotate(-0.6)
            line(ctx, [(0, 0), (260, -260)], hexc("#3A3A3A"), 10)
            dv.ell(ctx, 0, 0, 70, 26)
            rgba(ctx, hexc("#8A8A8A"))
            ctx.fill()
            samosa(ctx, -10, -20, 0.8, 0.2)
            samosa(ctx, 30, -14, 0.8, -0.3)
            ctx.restore()
        else:
            q = clamp(u * 2 - 1)
            ctx.save()
            cam(ctx, 1.25, 540, 1200)
            mandir(ctx, t)
            steps_people(ctx, t, "hungry", chotu_look=(-0.6, 0.2))
            x = lerp(170, 430, ease_in_out(q))
            shadow(ctx, x, step_y(5) + 10, 120)
            seth(ctx, x, step_y(5) + 8, 1.0, t, "tokri", "smile", walk=1.0, look=(0.6, 0))
            ctx.restore()


class Khilaya(Two):
    CUE = ("TO", 0.5)

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, 1.35, 700, 1200)
        mandir(ctx, t)
        shadow(ctx, 170, step_y(1) + 6, 170)
        baithe(ctx, 170, step_y(1) + 4, 0.78, t, "baba", "eat", "smile")
        shadow(ctx, 900, step_y(2) + 6, 170)
        baithe(ctx, 900, step_y(2) + 4, 0.82, t, "amma", "take", "bhav", look=(-0.6, -0.2))
        shadow(ctx, 720, step_y(2) + 6, 80)
        chotu(ctx, 720, step_y(2) + 4, 0.86, t, "reach", "bhav", flip=True, look=(0.6, -0.2))
        shadow(ctx, 470, step_y(3) + 10, 120)
        seth(ctx, 470, step_y(3) + 8, 1.0, t, "give", "smile", look=(0.6, 0.3), lean=0.05)
        ctx.restore()

    def b(self, ctx, t, u):
        ctx.save()
        cam(ctx, 2.0, 760, 1000, 540, 1000)
        mandir(ctx, t)
        ctx.restore()
        shade(ctx, "#2A1408", 0.2)
        s = 2.4
        baithe(ctx, 820, 1180 + 556 * s * 0.5, s * 0.5 * 1.6, t, "amma", "eat", "smile")
        chotu(ctx, 330, 900 + 560 * 2.6, 2.6, t, "eat", "joy" if u > 0.2 else "smile", look=(0.3, -0.2))
        sparks(ctx, t, 14, GOLD_L, a=0.6)


class Das(Two):
    CUE = ("PUJARI", 0.62)
    SFX_B = "ghanti"

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, 1.7, 700, 1200, 540, 1000)
        garbh(ctx, t, 0.6)
        ctx.restore()
        shade(ctx, "#1A0804", 0.25)
        q = ease_in_out(clamp(u * 1.3))
        daan_peti(ctx, 700, 1760, 1.7, glow_a=clamp(u * 2 - 1))
        seth(ctx, 330, 2300, 1.9, t, "offer", "pray" if u > 0.7 else "smile",
             joints=((-124, -560), (-114, -440), (150, -560), (lerp(220, 196, q), lerp(-480, -500, q))))
        note10(ctx, lerp(780, 700, q), lerp(1180, 1390, q), 2.3, lerp(0.4, 1.5, q), shine=0.8)

    def b(self, ctx, t, u):
        ctx.save()
        cam(ctx, 1.7, 540, 1000, 540, 960)
        garbh(ctx, t, 0.6)
        ctx.restore()
        shade(ctx, "#1A0804", 0.3)
        pujari(ctx, 540, 650 + 808 * 2.4, 2.4, t, "thali", "smile" if u > 0.2 else "calm", look=(-0.3, 0.2))


class Daan(Two):
    CUE = ("SEEDHA", 0.4)
    SFX_A = "ghanti"

    def a(self, ctx, t, u):
        ctx.save()
        cam(ctx, lerp(1.05, 1.12, ease_in_out(u)), 540, 1100)
        garbh(ctx, t, 0.7)
        shadow(ctx, 300, 1690, 120)
        pujari(ctx, 300, 1686, 1.02, t, "bless", "smile", talk=True, look=(0.6, 0))
        shadow(ctx, 790, 1700, 130)
        seth(ctx, 790, 1696, 1.06, t, "namaste", "bhav", look=(-0.6, -0.2), tear=0.5)
        ctx.restore()
        rays(ctx, 540, 600, t, 0.25)

    def b(self, ctx, t, u):
        ctx.save()
        cam(ctx, lerp(2.0, 2.3, ease_in_out(u)), 540, 620, 540, 760)
        garbh(ctx, t, 1.0)
        ctx.restore()
        rays(ctx, 540, 620, t, 0.5 * clamp(u * 2))
        sparkle_burst(ctx, 540, 600, clamp(u * 1.2), n=24, r=420)
        dv.petals(ctx, t, n=26, seed=4, a=0.85)

    def draw(self, ctx, t, d):
        super().draw(ctx, t, d)
        if t > d - 0.35:                                                      # loop: fade to the first frame
            ctx.push_group()
            ctx.save()
            hook_wide(ctx, 0.0, walk=0.0)
            ctx.restore()
            hook_text(ctx, 0.0, "NOTON KI GADDI", "WAPAS KYUN RAKHI?", y=200)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(clamp((t - (d - 0.35)) / 0.35))


SCENES = [Pahuncha, Darshan, Nazar, Tokri, Khilaya, Das, Daan]
SCENE_CLASSES = {sc["key"]: cls for sc, cls in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Ameer Seth Ne Daan Ki Jagah Gareebon Ko Samose Khilaye... Phir Pujari Ne Kya Kaha #shorts",
        "Mandir Mein 10 Rupaye Ka Daan Seedha Bhagwan Tak Kaise Pahuncha? #shorts",
    ],
    "thumb_text": "SEEDHA BHAGWAN TAK",
    "queries": ["sacha daan", "mandir daan kahani", "prerak kahani"],
    "description": (
        "Ek ameer seth mandir mein daan dene gaya, par seedhiyon par bhookhe log baithe the. Noton ki gaddi wapas rakhkar usne "
        "sabko garam samose khilaye, aur mandir mein bas 10 rupaye chadhaye. Tab pujari ji ne kaha: aaj tumhara daan seedha "
        "Bhagwan tak pahunch gaya.\n\nKalpanik prerak katha."
    ),
    "tags": ["sacha daan", "prerak kahani", "mandir", "daan ka mahatva", "hindi kahani", "moral story"],
    "hashtags": ["#Shorts", "#PrerakKahani", "#Daan"],
    "pinned_comment": "Aapke hisaab se sabse bada daan kya hai: mandir ki daan peti, ya kisi bhookhe ka pet bharna? Comment mein likho.",
}


def thumbnail(ctx):
    ctx.save()
    cam(ctx, 1.35, 700, 1200)
    mandir(ctx, 0.4)
    shadow(ctx, 900, step_y(2) + 6, 170)
    baithe(ctx, 900, step_y(2) + 4, 0.82, 0.4, "amma", "take", "bhav", look=(-0.6, -0.2))
    shadow(ctx, 720, step_y(2) + 6, 80)
    chotu(ctx, 720, step_y(2) + 4, 0.86, 0.4, "reach", "joy", flip=True, look=(0.6, -0.2))
    shadow(ctx, 470, step_y(3) + 10, 120)
    seth(ctx, 470, step_y(3) + 8, 1.0, 0.4, "give", "smile", look=(0.6, 0.3), lean=0.05)
    ctx.restore()
    hook_text(ctx, 0.0, "10 RUPAYE KA DAAN", "SEEDHA BHAGWAN TAK!", y=200)
    _film_grain(ctx, 0.5, step=10, alpha=0.03)


if __name__ == "__main__":
    run(__file__)
