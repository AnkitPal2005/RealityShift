"""Parashuram vs Shri Ram: Shiv Dhanush Bhang -> Parashuram-Lakshman-Ram Samvad (~56 s, 8 scenes). PAPER CUT-OUT.

Built to the exact standard of kathas/angad_pair.py and kathas/geeta_niyam_22_bharosa.py:
  - 12 FPS stop-motion (pc.step), pc.piece cut-outs, pc.torn_layer worlds, pc.cam moves, pc.shake, pc.bits,
    pc.tear_in transitions, pc.pulse, no bottom subtitles (CAPTION_FN = _no_caption), FULL_BLEED = True.
  - 8 scenes, ~180 words Devanagari narration, Capital Roman torn-paper labels, sigma twist + reaction shots.
  - Cast: Parashuram (with Parashu), Shri Ram, Lakshman, Raja Janak, Sita (with jaimala), Vishwamitra, 3 seated kings.
  - 5 distinct backdrops: Janakpuri sabha, stormy red sky, Lakshman-Parashuram face-off, golden Vaishnav tej,
    and Mahendra Parvat forest departure.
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
from core.engine import circle, ease_in_out, ease_out_cubic, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_15_sapna import rays
from kathas.hanuman_sindoor import RAM_ROBE, shriram
from tools.demo_parashuram import BEARD_COL, HAIR_DARK, PARA_ANG, PARA_DHOTI, PARA_SKIN, head_parashuram, parashu_axe

# ============================================================ settings
TOPIC = "SHIV DHANUSH PARASHURAM AUR SHRI RAM KA SAMVAD"
OUTPUTS = {"edge": "parashuram_ram_short.mp4", "files": "parashuram_ram_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 86
MUSIC_SEED = 3108
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Shri Ramcharitmanas, Bal Kand (Dhanush Bhang & Parashuram-Lakshman-Ram samvad, doha 267-285): Shri Ram breaks "
    "the Shiv Dhanush at Janakpuri; Parashuram arrives in wrath, debates Lakshman, and recognizes Shri Hari when "
    "Ram strings the Vaishnav Dhanush.",
    "Valmiki Ramayana, Bal Kand (sarga 74-76): Parashuram challenges Shri Ram with the Vaishnava bow, his pride is "
    "humbled, and he departs to Mahendra Parvat.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Parashuram on frame 0 with flashing parashu; broken Shiv Dhanush cracking behind him",
     "vo": [("punch", [("जिसके फरसे से इक्कीस बार धरती कांपी थी...", "JISKE FARSE SE IKKEES BAAR DHARTI KAANPI THI..."),
                       ("आज उसके गुरु शिव का धनुष,", "AAJ USKE GURU SHIV KA DHANUSH,"),
                       ("एक पल में टूट गया।", "EK PAL MEIN TOOT GAYA.")], 0.10)]},
    {"key": "sabha", "text": "", "visual": "Janakpuri swayamvar sabha: Janak, Sita with jaimala, seated kings, Ram breaks bow",
     "vo": [("tell", [("जनकपुरी की भरी सभा में,", "JANAKPURI KI BHARI SABHA MEIN,"),
                      ("श्री राम ने शिव धनुष उठाया,", "SHRI RAM NE SHIV DHANUSH UTHAAYA,"),
                      ("और बीच से तोड़ दिया।", "AUR BEECH SE TOD DIYA."),
                      ("सीता जी वरमाला लिए खड़ी थीं...", "SITA JI VARMALA LIYE KHADI THEEN..."),
                      ("तभी आसमान गरजा।", "TABHI AASMAAN GARJA.")], 0.08)]},
    {"key": "aagman", "text": "", "visual": "Stormy red sky: whip pan to Parashuram roaring; seated kings cower in fear",
     "vo": [("build", [("बिजली सी कड़की,", "BIJLI SI KADKI,"),
                       ("और परशु उठाए आ गए स्वयं भगवान परशुराम।", "AUR PARASHU UTHAAYE AA GAYE SWAYAM BHAGWAN PARASHURAM."),
                       ("राजाओं के पसीने छूट गए—", "RAJAAON KE PASEENE CHHOOT GAYE—"),
                       ("मेरे गुरु का धनुष किसने तोड़ा?", "MERE GURU KA DHANUSH KISNE TODA?")], 0.08)]},
    {"key": "lakshman", "text": "", "visual": "Face-off two-shot: Lakshman smirks with hand on waist; Parashuram glares",
     "vo": [("tell", [("लक्ष्मण मुस्कुराए—", "LAKSHMAN MUSKURAAYE—"),
                      ("बचपन में हमने बहुत धनुष तोड़े,", "BACHPAN MEIN HAMNE BAHUT DHANUSH TODE,"),
                      ("तब तो इतना क्रोध न आया।", "TAB TO ITNA KRODH NA AAYA."),
                      ("इस पुराने धनुष पर इतनी ममता क्यों?", "IS PURAANE DHANUSH PAR ITNI MAMTA KYON?")], 0.08)]},
    {"key": "krodh", "text": "", "visual": "Parashuram raises Parashu in fury with sparks; Lakshman smirks again",
     "vo": [("punch", [("परशुराम का क्रोध भड़क उठा,", "PARASHURAM KA KRODH BHADAK UTHA,"),
                       ("फरसा हवा में लहराया—", "FARSA HAWA MEIN LEHRAAYA—"),
                       ("यही परशु है जिसने क्षत्रियों का घमंड चूर किया।", "YAHI PARASHU HAI JISNE KSHATRIYON KA GHAMAND CHOOR KIYA."),
                       ("बालक, मौत को न्योता मत दे!", "BAALAK, MAUT KO NYAUTA MAT DE!")], 0.08)]},
    {"key": "shanti", "text": "", "visual": "Lakshman smiles, Vishwamitra calms; Ram steps forward in NAMASTE",
     "vo": [("low", [("लक्ष्मण फिर मुस्कुराए...", "LAKSHMAN PHIR MUSKURAAYE..."),
                     ("पर तभी श्री राम आगे आए।", "PAR TABHI SHRI RAM AAGE AAYE."),
                     ("हाथ जोड़कर कोमल स्वर में बोले—", "HAATH JODKAR KOMAL SWAR MEIN BOLE—"),
                     ("नाथ, धनुष तोड़ने वाला आपका ही कोई दास होगा।", "NAATH, DHANUSH TODNE WAALA AAPKA HI KOI DAAS HOGA.")], 0.08)]},
    {"key": "vaishnav", "text": "", "visual": "Golden divine backdrop: Vaishnav Dhanush flies to Ram; pulse of light; Parashuram stunned",
     "vo": [("awe", [("परशुराम ने अपना वैष्णव धनुष दिया।", "PARASHURAM NE APNA VAISHNAV DHANUSH DIYA."),
                     ("राम के छूते ही धनुष खुद खिंच गया...", "RAM KE CHHOOTE HI DHANUSH KHUD KHINCH GAYA..."),
                     ("और दिव्य तेज देख परशुराम पहचान गए—", "AUR DIVYA TEJ DEKH PARASHURAM PEHCHAAN GAYE—"),
                     ("ये स्वयं श्री हरि हैं।", "YE SWAYAM SHRI HARI HAIN.")], 0.10)]},
    {"key": "van", "text": "", "visual": "Mahendra Parvat forest path: Parashuram bows in NAMASTE and departs; Ram blesses",
     "vo": [("warm", [("क्रोध, शांति के आगे झुक गया।", "KRODH, SHAANTI KE AAGE JHUK GAYA."),
                      ("परशुराम नमन कर महेंद्र पर्वत लौट गए।", "PARASHURAM NAMAN KAR MAHENDRA PARVAT LAUT GAYE.")], 0.08),
            ("ask", [("आपकी असली ताकत क्या है—", "AAPKI ASLI TAAKAT KYA HAI—"),
                     ("क्रोध या शांति?", "KRODH YA SHAANTI?"),
                     ("नीचे लिखिए।", "NEECHE LIKHIYE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "FARSE": GOLD_A, "DHANUSH": GOLD_A, "PARASHURAM": hexc("#FF8A80"), "TODA": hexc("#FF8A80"),
    "KRODH": hexc("#FF8A80"), "PARASHU": GOLD_A, "SHAANTI": hexc("#69F0AE"),
    "VAISHNAV": GOLD_A, "HARI": GOLD_A, "MAHENDRA": hexc("#69F0AE"),
})

FG = 1660

# ============================================================ Cast & Heads
LAKSH_SKIN = (hexc("#F4CAA4"), hexc("#D09466"), hexc("#784824"))
LAKSH_ROBE = (hexc("#F7D47A"), hexc("#D69224"), hexc("#6E3C06"))
JANAK_SKIN = (hexc("#E8B488"), hexc("#BA7A4E"), hexc("#663A1E"))
JANAK_ROBE = (hexc("#FFF2CC"), hexc("#D4A84E"), hexc("#6A4814"))
SITA_SKIN = (hexc("#F7CFA8"), hexc("#D89A6E"), hexc("#824C2C"))
SITA_SARI = (hexc("#E83848"), hexc("#A81828"), hexc("#4A0810"))
SITA_BLOUSE = (hexc("#FFD466"), hexc("#C88A20"), hexc("#684008"))
VISHWA_SKIN = (hexc("#E4B084"), hexc("#B47448"), hexc("#60341A"))
VISHWA_ROBE = (hexc("#F09848"), hexc("#B85818"), hexc("#542006"))
RAJA_SKINS = (
    (hexc("#DDA476"), hexc("#A86C42"), hexc("#542E14")),
    (hexc("#E8B688"), hexc("#B67C4E"), hexc("#5C3418")),
    (hexc("#D49668"), hexc("#9E6036"), hexc("#4E2810")),
)
RAJA_ROBES = (
    (hexc("#9C58A8"), hexc("#5E2468"), hexc("#280C2E")),
    (hexc("#4A88B8"), hexc("#1E4E78"), hexc("#0A2038")),
    (hexc("#489868"), hexc("#1E5E38"), hexc("#0A2816")),
)


def head_lakshman(c, t):
    for d in (-1, 1):
        form(c, [(d * 34, -6), (d * 56, 28), (d * 42, 42), (d * 34, 4)], hexc("#2A1C16"), hexc("#0C0806"),
             (-56, -6), (56, 42), w=0.8)
    form(c, [(-46, -12), (-48, -46), (0, -70), (48, -46), (46, -12), (24, -36), (0, -32), (-24, -36)],
         hexc("#2A1C16"), hexc("#0C0806"), (-48, -70), (48, -12), w=0.8)
    line(c, [(0, -42), (0, -24)], hexc("#FFF6E8"), 3.0)
    mukut(c, 96, "#2E9E5A")


def head_janak(c, t):
    for d in (-1, 1):
        form(c, [(d * 36, -6), (d * 52, 24), (d * 42, 40), (d * 32, 8)], hexc("#9898A0"), hexc("#3A3A42"),
             (-52, -6), (52, 40), w=0.8)
    form(c, [(-34, 14), (-26, 44), (0, 58), (26, 44), (34, 14), (20, 28), (0, 30), (-20, 28)],
         hexc("#B8B8C0"), hexc("#505058"), (-34, 14), (34, 58), w=0.8)
    form(c, [(-10, 22), (0, 21), (10, 22), (6, 26), (-6, 26)], hexc("#C46A56"), hexc("#883C2E"), (-10, 21), (10, 26), w=0.6)
    form(c, [(-22, 13), (0, 12), (22, 13), (12, 17), (-12, 17)], hexc("#A8A8B0"), hexc("#585860"), (-22, 12), (22, 17), w=0.6)
    mukut(c, 114, "#2E7EDC")


def head_sita(c, t):
    # Hair cap above forehead + side locks behind ears (keep face open!)
    for d in (-1, 1):
        form(c, [(d * 38, -28), (d * 54, 16), (d * 48, 56), (d * 34, 44), (d * 34, -8)],
             hexc("#281614"), hexc("#0A0404"), (-54, -28), (54, 56), w=0.8)
    form(c, [(-46, -24), (-48, -50), (0, -72), (48, -50), (46, -24), (24, -42), (0, -38), (-24, -42)],
         hexc("#281614"), hexc("#0A0404"), (-48, -72), (48, -24), w=0.8)
    circle(c, 0, -28, 4.5, hexc("#E02020"))
    form(c, [(-36, -46), (-22, -78), (0, -90), (22, -78), (36, -46)], GOLD_L, GOLD_D, (-36, -90), (36, -46), w=1.0)
    gem(c, 0, -70, 7, hexc("#E02020"))


def head_vishwamitra(c, t):
    for d in (-1, 1):
        form(c, [(d * 42, -14), (d * 54, 24), (d * 44, 54), (d * 32, 12)], hexc("#C8C2BC"), hexc("#5A544E"),
             (-54, -14), (54, 54), w=0.8)
    form(c, [(-46, -10), (-50, -44), (-32, -76), (0, -86), (32, -76), (50, -44), (46, -10),
             (34, -34), (0, -44), (-34, -34)], hexc("#D0CAC4"), hexc("#605A54"), (-48, -86), (48, -10), w=0.8)
    form(c, [(-20, -78), (-24, -112), (0, -134), (24, -112), (20, -78)], hexc("#C8C2BC"), hexc("#5A544E"),
         (-24, -134), (24, -78), w=0.8)
    for ty in (-40, -34, -28):
        line(c, [(-13, ty), (13, ty)], hexc("#FFF6E8"), 2.0, 0.9)
    form(c, [(-36, 12), (-28, 48), (0, 70), (28, 48), (36, 12), (20, 30), (0, 32), (-20, 30)],
         hexc("#D4CEC8"), hexc("#68625C"), (-36, 12), (36, 70), w=0.8)
    form(c, [(-10, 22), (0, 21), (10, 22), (6, 26), (-6, 26)], hexc("#C46A56"), hexc("#883C2E"), (-10, 21), (10, 26), w=0.6)


def head_raja0(c, t):
    for d in (-1, 1):
        form(c, [(0, 14), (d * 20, 12), (d * 24, 18), (0, 16)], hexc("#2A1A14"), hexc("#0C0604"), (-24, 12), (24, 18), w=0.6)
    form(c, [(-54, -18), (-56, -56), (-32, -88), (0, -96), (32, -88), (56, -56), (54, -18),
             (28, -32), (0, -36), (-28, -32)], hexc("#D85038"), hexc("#7A1A10"), (-56, -96), (56, -18), w=1.2)
    gem(c, 0, -64, 7, GOLD_A)


def head_raja1(c, t):
    form(c, [(-30, 16), (-20, 44), (0, 52), (20, 44), (30, 16), (14, 28), (-14, 28)],
         hexc("#382820"), hexc("#120A08"), (-30, 16), (30, 52), w=0.6)
    form(c, [(-56, -16), (-52, -62), (-18, -94), (24, -88), (54, -54), (54, -16), (0, -34)],
         hexc("#2E78B8"), hexc("#0E2A48"), (-56, -94), (56, -16), w=1.2)
    gem(c, 12, -62, 7, hexc("#FFF2CC"))


def head_raja2(c, t):
    for d in (-1, 1):
        form(c, [(0, 15), (d * 24, 10), (d * 28, 19), (0, 17)], hexc("#4A3A34"), hexc("#18100C"), (-28, 10), (28, 19), w=0.6)
    form(c, [(-50, -16), (-46, -58), (0, -92), (46, -58), (50, -16), (26, -34), (-26, -34)],
         hexc("#D4A030"), hexc("#6A4808"), (-50, -92), (50, -16), w=1.2)
    line(c, [(0, -92), (0, -124)], hexc("#FFF6D0"), 4.0)


p.CAST.update({
    "lakshman": (LAKSH_SKIN, LAKSH_ROBE, LAKSH_ROBE),
    "janak": (JANAK_SKIN, JANAK_ROBE, JANAK_ROBE),
    "sita": (SITA_SKIN, SITA_SARI, SITA_BLOUSE),
    "vishwamitra": (VISHWA_SKIN, VISHWA_ROBE, VISHWA_ROBE),
    "raja0": (RAJA_SKINS[0], RAJA_ROBES[0], RAJA_ROBES[0]),
    "raja1": (RAJA_SKINS[1], RAJA_ROBES[1], RAJA_ROBES[1]),
    "raja2": (RAJA_SKINS[2], RAJA_ROBES[2], RAJA_ROBES[2]),
})
p.WOMEN.add("sita")
p.HEADS.update({
    "lakshman": head_lakshman,
    "janak": head_janak,
    "sita": head_sita,
    "vishwamitra": head_vishwamitra,
    "raja0": head_raja0, "raja1": head_raja1, "raja2": head_raja2,
})
hp.KINGS.add("janak")

# ============================================================ Poses (20+ joints=)
STAND_JOINTS = ((-116, -555), (-106, -430), (116, -555), (106, -430))
SMIRK_HIP = ((-172, -575), (-86, -468), (116, -565), (146, -455))
PARASHU_HOLD = ((-116, -545), (-110, -425), (132, -575), (185, -510))
PARASHU_UP = ((-116, -545), (-110, -425), (148, -700), (170, -860))
SHIVER_COWER = ((-128, -595), (-72, -680), (128, -595), (72, -680))
DUCK_POSE = ((-140, -610), (-40, -760), (140, -610), (40, -760))
COVER_FACE = ((-110, -620), (-26, -770), (110, -620), (26, -770))
BLESS_R = ((-118, -560), (-106, -445), (136, -630), (156, -758))
GIVE_BOW = ((-116, -555), (-104, -440), (162, -600), (240, -610))
WORRY_POSE = ((-116, -565), (-62, -640), (116, -565), (62, -640))
GARLAND_POSE = ((-120, -560), (-74, -490), (120, -560), (74, -490))


def parashuram_hero(ctx, x, y, s, t, mood="firm", pose="hold", flip=False):
    if pose == "raise":
        joints, kinds, ang, ax_x, ax_y, behind = PARASHU_UP, ("fist", "grip"), 0.28, 170, -860, False
    elif pose == "namaste":
        # Rest the parashu behind the far shoulder so it never covers his face
        joints, kinds, ang, ax_x, ax_y, behind = NAMASTE, ("pray", "pray"), -0.32, 120, -540, True
    elif pose == "give":
        joints, kinds, ang, ax_x, ax_y, behind = GIVE_BOW, ("fist", "open"), 0.12, -135, -480, True
    else:
        joints, kinds, ang, ax_x, ax_y, behind = PARASHU_HOLD, ("fist", "grip"), -0.12, 185, -510, False
    sx = -1 if flip else 1
    if behind:
        parashu_axe(ctx, x + sx * ax_x * s, y + ax_y * s, s=s * 0.90, ang=sx * ang)
    purush(ctx, x, y, s, t, who="parashuram", mood=mood, joints=joints, kinds=kinds, flip=flip)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    for i in range(13):
        u = i / 12
        mx = lerp(-44, 44, u)
        my = -695 + 115 * math.sin(u * math.pi)
        circle(ctx, mx, my, 7.2, hexc("#7A3412"))
        circle(ctx, mx - 2, my - 2, 2.4, hexc("#D8844A"), 0.7)
    ctx.restore()
    if not behind:
        parashu_axe(ctx, x + sx * ax_x * s, y + ax_y * s, s=s * 0.95, ang=sx * ang)


def lakshman_hero(ctx, x, y, s, t, mood="smile", pose="hip", flip=False):
    joints = SMIRK_HIP if pose == "hip" else STAND_JOINTS
    purush(ctx, x, y, s, t, who="lakshman", mood=mood, joints=joints, flip=flip)


def janak_hero(ctx, x, y, s, t, mood="worry", joints=WORRY_POSE, flip=False):
    purush(ctx, x, y, s, t, who="janak", mood=mood, joints=joints, flip=flip)


def sita_hero(ctx, x, y, s, t, mood="hope", jaimala=True, flip=False):
    def _mala(c):
        if jaimala:
            for i in range(15):
                u = i / 14
                gx = lerp(-70, 70, u)
                gy = -485 + 65 * math.sin(u * math.pi)
                circle(c, gx, gy, 9.0, hexc("#FF9E2C") if i % 2 == 0 else hexc("#FFF4D0"))
    p.maa(ctx, x, y, s, t, pose="stand", mood=mood, flip=flip, who="sita",
          joints=GARLAND_POSE, front=_mala)


def vishwamitra_hero(ctx, x, y, s, t, mood="calm", joints=BLESS_R, flip=False):
    purush(ctx, x, y, s, t, who="vishwamitra", mood=mood, joints=joints, flip=flip)


def raja_seated(ctx, i, x, y, s, t, mood="shock", joints=SHIVER_COWER, shiver=0.0, flip=False):
    purush(ctx, x, y, s, t, who=f"raja{i}", mood=mood, joints=joints, down=True, shiver=shiver, flip=flip)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 330 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 40))


# ============================================================ 5 Distinct Backdrops
def sabha_bg(ctx, tq, wrath=0.0):
    """(a) Janakpuri swayamvar sabha with throne, marigold garlands, and glowing diyas."""
    sky = (hexc("#26120C"), hexc("#4A2214"), hexc("#8C4820"), hexc("#C87A36"))
    if wrath > 0:
        sky = (hexc("#1E0808"), hexc("#541410"), hexc("#9E2E16"), hexc("#D05824"))
    pc.paper_sky(ctx, sky, seed=11, top=120, span=900)
    # Royal throne arch at center
    form(ctx, [(340, 540), (740, 540), (760, 1340), (320, 1340)], hexc("#8A4E20"), hexc("#3A1C08"), (320, 540), (760, 1340), w=1.4)
    form(ctx, [(380, 620), (700, 620), (700, 1260), (380, 1260)], hexc("#B82828"), hexc("#540C0C"), (380, 620), (700, 1260), w=1.0)
    # Hanging marigold toran garlands
    for gx in range(120, 980, 140):
        for k in range(7):
            u = k / 6
            circle(ctx, gx + u * 140, 290 + 42 * math.sin(u * math.pi), 10, GOLD_A if k % 2 == 0 else hexc("#FF7828"))
    # Glowing brass diyas along the sabha platform
    for dx in (150, 310, 770, 930):
        soft(ctx, dx, 1310, 48, 32, GOLD_A, 0.35 + 0.1 * math.sin(tq * 6 + dx))
        form(ctx, [(dx - 22, 1320), (dx + 22, 1320), (dx + 14, 1338), (dx - 14, 1338)], GOLD_L, GOLD_D, (dx - 22, 1320), (dx + 22, 1338), w=0.8)
        circle(ctx, dx, 1312, 7, hexc("#FFF6B0"))
    pc.torn_layer(ctx, 1320, "#6E3A1C", seed=14, amp=16, jag=4)
    pc.torn_layer(ctx, 1480, "#3C1E10", seed=15, amp=14, jag=4)


def storm_bg(ctx, tq):
    """(b) Stormy torn red-crimson sky with crisp paper storm clouds, lightning, and solid floor."""
    pc.paper_sky(ctx, (hexc("#120406"), hexc("#380A0E"), hexc("#7A1614"), hexc("#B8321A")), seed=21, top=120, span=960)
    # Crisp paper cut-out storm clouds
    for cx, cy, w, h, c1, c2 in (
        (210, 410, 230, 62, "#46181E", "#1E080C"),
        (600, 360, 270, 74, "#581E24", "#240A0E"),
        (900, 440, 220, 60, "#42161C", "#1A060A"),
    ):
        form(ctx, [(cx - w, cy + 12), (cx - w * 0.65, cy - h * 0.7), (cx - w * 0.15, cy - h),
                   (cx + w * 0.35, cy - h * 0.8), (cx + w * 0.8, cy - h * 0.3), (cx + w, cy + 14)],
             hexc(c1), hexc(c2), (cx - w, cy - h), (cx + w, cy + 14), k=0.16, w=1.4, edge=pc.PAPER)
    # Jagged paper lightning bolt
    line(ctx, [(790, 140), (695, 430), (770, 455), (620, 840)], GOLD_A, 14.0, 0.45)
    line(ctx, [(790, 140), (695, 430), (770, 455), (620, 840)], hexc("#FFF8D0"), 6.0, 0.95)
    pc.torn_layer(ctx, 1280, "#461410", seed=24, amp=22, jag=6)
    pc.torn_layer(ctx, 1460, "#240A08", seed=25, amp=16, jag=5)


def faceoff_bg(ctx, tq):
    """(c) Split two-shot backdrop: cool indigo-gold (Lakshman) vs fiery crimson (Parashuram)."""
    ctx.rectangle(-200, -200, 740, H + 400)
    ctx.set_source_rgb(*hexc("#182442"))
    ctx.fill()
    ctx.rectangle(540, -200, 740, H + 400)
    ctx.set_source_rgb(*hexc("#4A1412"))
    ctx.fill()
    pts = [(540 + 18 * math.sin(y * 0.02 + tq), y) for y in range(-100, H + 200, 40)]
    line(ctx, pts, pc.PAPER, 8.0, 0.95)
    pc.torn_layer(ctx, 1440, "#281A18", seed=33, amp=16, jag=5)


def vaishnav_bg(ctx, tq):
    """(d) Radiant golden temple glow backdrop for Vaishnav Dhanush reveal."""
    pc.paper_sky(ctx, (hexc("#141838"), hexc("#364478"), hexc("#D4963A"), hexc("#FCE078")), seed=41, top=120, span=960)
    # Temple shikhara & pillars silhouette in golden glow
    form(ctx, [(420, 460), (540, 290), (660, 460), (680, 1420), (400, 1420)],
         hexc("#D89E44"), hexc("#6E4618"), (400, 290), (680, 1420), w=1.0)
    rays(ctx, 540, 740, tq, 0.65)
    pc.torn_layer(ctx, 1420, "#4A3214", seed=44, amp=16, jag=4)


def shanti_bg(ctx, tq):
    """Calm twilight courtyard for Ram's gentle response."""
    pc.paper_sky(ctx, (hexc("#0E1832"), hexc("#1E345E"), hexc("#3E648E"), hexc("#8AB0C8")), seed=61, top=120, span=940)
    pc.torn_layer(ctx, 1340, "#263448", seed=62, amp=16, jag=4)
    pc.torn_layer(ctx, 1480, "#161E2C", seed=63, amp=14, jag=4)


def parvat_bg(ctx, tq):
    """(e) Mahendra Parvat forest path for Parashuram's departure."""
    pc.paper_sky(ctx, (hexc("#142238"), hexc("#2E4E6E"), hexc("#6E9E88"), hexc("#E8B86A")), seed=51, top=120, span=920)
    pc.torn_layer(ctx, 920, "#26424A", seed=52, amp=38, wave=0.008, jag=6)
    pc.torn_layer(ctx, 1140, "#1E362A", seed=53, amp=26, wave=0.01, jag=5)
    # Winding forest path on the ground
    form(ctx, [(580, 1420), (740, 1280), (880, 1280), (920, 1420)], hexc("#8E7248"), hexc("#4A3820"), (580, 1280), (920, 1420), w=0.8)
    pc.torn_layer(ctx, 1420, "#2A2418", seed=54, amp=14, jag=4)


def broken_dhanush(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-210, 20), (-140, -24), (-40, -14), (-16, 6), (-120, 10), (-195, 36)],
         GOLD_L, GOLD_D, (-210, -24), (-16, 36), w=1.6)
    form(ctx, [(210, 20), (140, -24), (40, -14), (16, 6), (120, 10), (195, 36)],
         GOLD_L, GOLD_D, (16, -24), (210, 36), w=1.6)
    for ang in (-0.8, -0.3, 0.4, 0.9):
        line(ctx, [(0, 0), (34 * math.sin(ang), -36 * math.cos(ang))], GOLD_A, 3.0, 0.9)
    ctx.restore()


def vaishnav_bow(ctx, x, y, s=1.0):
    """Crisp curved Vaishnav Dhanush with dark outline, golden wood, and taut string (glow goes behind it)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # Taut golden-white bowstring
    line(ctx, [(-10, -175), (-10, 175)], hexc("#6E3C08"), 5.0, 0.95)
    line(ctx, [(-10, -175), (-10, 175)], hexc("#FFF8DC"), 2.4, 0.98)
    # Curved bow stave with dark rim + bright gold core
    ctx.move_to(-10, -175)
    ctx.curve_to(82, -92, 82, 92, -10, 175)
    stroke(ctx, hexc("#5A2C06"), 18.0)
    ctx.move_to(-10, -175)
    ctx.curve_to(82, -92, 82, 92, -10, 175)
    stroke(ctx, GOLD_L, 11.0)
    circle(ctx, 56, 0, 10, hexc("#D82020"))
    ctx.restore()


# ============================================================ 8 Scenes
class Hook(Cued):
    def beats(self, d):
        return {"c": self.cue("DHANUSH", d * 0.48)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.05, amp=16, decay=5.0)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 520, 860, lerp(1.0, 1.12, clamp(t / max(0.01, d))))
        sabha_bg(ctx, tq, wrath=0.6)
        rays(ctx, 540, 820, tq, 0.45)
        pc.piece(ctx, lambda: broken_dhanush(ctx, 540, 1460, 1.35), 540, 1460, tq, seed=1, bbox=(180, 1340, 720, 240))
        pc.piece(ctx, lambda: parashuram_hero(ctx, 515, FG, 1.02, tq, mood="firm", pose="raise"),
                 515, FG, tq, seed=2, bbox=(180, 360, 780, 1360))
        ctx.restore()
        pc.bits(ctx, tq, n=22, seed=11, cols=("#FFD54F", "#FF6A5A", "#FFF6D0"), fall=120)
        pc.label(ctx, 540, 220, ["SHIV", "DHANUSH", "TOOTA!"], clamp(t / 0.35), red=("TOOTA!",))
        if t >= c:
            pc.pulse(ctx, clamp((t - c) / 0.55), col=(0.85, 0.12, 0.08), a=0.40)
        pc.grain(ctx)


class Sabha(Cued):
    def beats(self, d):
        return {"c": self.cue("VARMALA", d * 0.55)}

    def events(self, d):
        return [(0.15, "shimmer"), (self.beats(d)["c"], "boom")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            pc.cam(ctx, 540, 920, lerp(1.0, 1.07, clamp(t / max(0.01, c))))
            sabha_bg(ctx, tq)
            pc.piece(ctx, lambda: broken_dhanush(ctx, 540, 1500, 1.15), 540, 1500, tq, seed=3, bbox=(240, 1400, 600, 200))
            pc.piece(ctx, lambda: janak_hero(ctx, 210, FG, 0.84, tq, mood="joy", joints=BLESS_R),
                     210, FG, tq, seed=4, bbox=(40, 660, 340, 1040))
            pc.piece(ctx, lambda: shriram(ctx, 500, FG, 0.92, tq, mood="smile"),
                     500, FG, tq, seed=5, bbox=(300, 560, 400, 1140))
            pc.piece(ctx, lambda: sita_hero(ctx, 830, FG, 0.86, tq, mood="hope", jaimala=True, flip=True),
                     830, FG, tq, seed=6, bbox=(650, 660, 360, 1040))
        else:
            pc.cam(ctx, 830, 820, lerp(1.0, 1.55, clamp((t - c) / max(0.01, d - c))))
            sabha_bg(ctx, tq)
            pc.piece(ctx, lambda: sita_hero(ctx, 830, FG, 0.88, tq, mood="shock", jaimala=True, flip=True),
                     830, FG, tq, seed=6, bbox=(650, 660, 360, 1040))
        ctx.restore()
        pc.bits(ctx, tq, n=18, seed=12, cols=("#FFD54F", "#FF9E2C", "#FFF6D0"), fall=70)
        pc.label(ctx, 540, 250, ["JANAKPURI", "SABHA"], clamp(t / 0.4), red=("JANAKPURI",))
        pc.tear_in(ctx, t, col="#1E0E0A", seed=21)
        pc.grain(ctx)


class Aagman(Cued):
    def beats(self, d):
        return {"c": self.cue("RAJAAON", d * 0.50)}

    def events(self, d):
        return [(0.08, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.08, amp=18, decay=5.5)
        ctx.save()
        ctx.translate(sx, sy)
        if t < c:
            # Whip pan from right to center on Parashuram's entry
            whip = lerp(780, 520, ease_out_cubic(clamp(t / 0.45)))
            pc.cam(ctx, whip, 840, lerp(1.04, 1.12, clamp(t / max(0.01, c))))
            storm_bg(ctx, tq)
            pc.piece(ctx, lambda: parashuram_hero(ctx, 515, FG, 1.04, tq, mood="firm", pose="raise"),
                     515, FG, tq, enter=0.25, side=-1, seed=7, bbox=(180, 360, 780, 1360))
        else:
            # Reaction shot: 3 distinct seated kings cowering in fear on solid floor!
            pc.cam(ctx, 540, 1020, lerp(1.0, 1.08, clamp((t - c) / max(0.01, d - c))))
            storm_bg(ctx, tq)
            king_poses = (DUCK_POSE, COVER_FACE, SHIVER_COWER)
            for i, rx in enumerate((220, 540, 860)):
                pc.piece(ctx, lambda idx=i, px=rx: raja_seated(ctx, idx, px, FG, 0.88, tq, mood="shock",
                                                               joints=king_poses[idx], shiver=0.8),
                         rx, FG, tq, seed=30 + i, bbox=(rx - 180, 740, 360, 960))
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=13, cols=("#FF6A5A", "#FFD54F"), fall=130)
        pc.label(ctx, 540, 250, ["KISNE", "TODA?"], clamp(t / 0.4), red=("TODA?",))
        pc.tear_in(ctx, t, col="#260A08", seed=22)
        pc.grain(ctx)


class LakshmanFaceoff(Cued):
    def beats(self, d):
        return {"c": self.cue("MAMTA", d * 0.55)}

    def events(self, d):
        return [(0.15, "whoosh")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            pc.cam(ctx, 540, 860, lerp(1.0, 1.06, clamp(t / max(0.01, c))))
            faceoff_bg(ctx, tq)
            pc.piece(ctx, lambda: lakshman_hero(ctx, 310, FG, 0.94, tq, mood="smile", pose="hip"),
                     310, FG, tq, enter=0.22, side=-1, seed=8, bbox=(100, 540, 420, 1160))
            pc.piece(ctx, lambda: parashuram_hero(ctx, 760, FG, 0.94, tq, mood="firm", pose="hold", flip=True),
                     760, FG, tq, enter=0.22, side=1, seed=9, bbox=(460, 420, 560, 1280))
        else:
            # Close-up push-in on Lakshman smirking (scale ~1.7)
            pc.cam(ctx, 540, 740, lerp(1.0, 1.08, clamp((t - c) / max(0.01, d - c))))
            faceoff_bg(ctx, tq)
            lakshman_hero(ctx, 540, 740 + 800 * 1.75, 1.75, tq, mood="smile", pose="hip")
        ctx.restore()
        pc.label(ctx, 540, 250, ["LAKSHMAN", "KA", "JAWAB"], clamp(t / 0.4), red=("JAWAB",))
        pc.tear_in(ctx, t, col="#141C32", seed=23)
        pc.grain(ctx)


class Krodh(Cued):
    def beats(self, d):
        return {"c": self.cue("BAALAK", d * 0.54)}

    def events(self, d):
        return [(0.1, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.1, amp=14, decay=4.5)
        ctx.save()
        ctx.translate(sx, sy)
        if t < c:
            # Parashuram raises his Parashu in the sabha while Lakshman smirks
            pc.cam(ctx, 500, 860, lerp(1.0, 1.06, clamp(t / max(0.01, c))))
            sabha_bg(ctx, tq, wrath=0.85)
            rays(ctx, 420, 780, tq, 0.45)
            pc.piece(ctx, lambda: parashuram_hero(ctx, 380, FG, 0.96, tq, mood="firm", pose="raise"),
                     380, FG, tq, seed=8, bbox=(100, 380, 620, 1340))
            pc.piece(ctx, lambda: lakshman_hero(ctx, 790, FG, 0.94, tq, mood="smile", pose="hip", flip=True),
                     790, FG, tq, seed=11, bbox=(590, 540, 400, 1160))
        else:
            # Push-in keeping Parashuram + raised Parashu cleanly below top label
            pc.cam(ctx, 480, 880, lerp(1.0, 1.24, clamp((t - c) / max(0.01, d - c))))
            sabha_bg(ctx, tq, wrath=1.0)
            rays(ctx, 480, 760, tq, 0.55)
            parashuram_hero(ctx, 480, FG, 1.02, tq, mood="firm", pose="raise")
        ctx.restore()
        pc.bits(ctx, tq, n=28, seed=14, cols=("#FFD54F", "#FF6A5A", "#FFF8D0"), fall=150)
        pc.label(ctx, 540, 210, ["PARASHU", "UTHA!"], clamp(t / 0.4), red=("UTHA!",))
        pc.tear_in(ctx, t, col="#340C0A", seed=24)
        pc.grain(ctx)


class Shanti(Cued):
    def beats(self, d):
        return {"c": self.cue("DAAS", d * 0.52)}

    def events(self, d):
        return [(0.15, "ghanti")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            # Clean 2-shot so Ram's bow and Parashuram's axe never overlap
            pc.cam(ctx, 540, 860, lerp(1.0, 1.07, clamp(t / max(0.01, c))))
            shanti_bg(ctx, tq)
            pc.piece(ctx, lambda: shriram(ctx, 320, FG, 0.96, tq, mood="calm", joints=NAMASTE, kinds=("pray", "pray")),
                     320, FG, tq, enter=0.22, side=-1, seed=16, bbox=(100, 520, 440, 1180))
            pc.piece(ctx, lambda: parashuram_hero(ctx, 770, FG, 0.94, tq, mood="hope", pose="hold", flip=True),
                     770, FG, tq, seed=17, bbox=(490, 420, 520, 1280))
        else:
            # Close-up on Shri Ram in NAMASTE
            pc.cam(ctx, 540, 740, lerp(1.0, 1.07, clamp((t - c) / max(0.01, d - c))))
            shanti_bg(ctx, tq)
            shriram(ctx, 540, 740 + 800 * 1.75, 1.75, tq, mood="calm", joints=NAMASTE, kinds=("pray", "pray"))
        ctx.restore()
        pc.label(ctx, 540, 230, ["SHANTI", "SE", "JAWAB"], clamp(t / 0.4), red=("SHANTI",))
        pc.tear_in(ctx, t, col="#121A3C", seed=25)
        pc.grain(ctx)


class Vaishnav(Cued):
    def beats(self, d):
        return {"c": self.cue("HARI", d * 0.50)}

    def events(self, d):
        return [(0.15, "shimmer"), (self.beats(d)["c"], "ghanti")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            # Bow clearly flies from Parashuram's hand (x=650) to Ram's hand (x=420)
            u = clamp(t / max(0.01, c))
            pc.cam(ctx, 540, 860, lerp(1.0, 1.08, u))
            vaishnav_bg(ctx, tq)
            pc.piece(ctx, lambda: shriram(ctx, 320, FG, 0.94, tq, mood="smile", joints=BLESS_R),
                     320, FG, tq, seed=18, bbox=(120, 540, 400, 1160))
            bx = lerp(650, 420, ease_in_out(u))
            by = 1040 - 70 * math.sin(u * math.pi)
            soft(ctx, bx, by, 140, 220, GOLD_A, 0.38)
            pc.piece(ctx, lambda: vaishnav_bow(ctx, bx, by, 1.25),
                     bx, by, tq, seed=19, bbox=(bx - 140, by - 220, 280, 440))
            pc.piece(ctx, lambda: parashuram_hero(ctx, 780, FG, 0.92, tq, mood="shock", pose="give", flip=True),
                     780, FG, tq, seed=20, bbox=(490, 440, 540, 1260))
        else:
            # Ram strings the Vaishnav bow in golden temple glow; Parashuram bows in awe
            u = clamp((t - c) / max(0.01, d - c))
            pc.cam(ctx, 540, 840, lerp(1.14, 1.0, u))
            vaishnav_bg(ctx, tq)
            soft(ctx, 430, 1040, 140, 220, GOLD_A, 0.42)
            pc.piece(ctx, lambda: shriram(ctx, 330, FG, 0.96, tq, mood="joy", joints=BLESS_R),
                     330, FG, tq, seed=18, bbox=(120, 520, 420, 1180))
            pc.piece(ctx, lambda: vaishnav_bow(ctx, 430, 1040, 1.30),
                     430, 1040, tq, seed=19, bbox=(290, 820, 280, 440))
            pc.piece(ctx, lambda: parashuram_hero(ctx, 760, FG, 0.94, tq, mood="hope", pose="namaste", flip=True),
                     760, FG, tq, seed=20, bbox=(480, 440, 520, 1260))
        ctx.restore()
        pc.bits(ctx, tq, n=28, seed=15, cols=("#FFD54F", "#FFF8DC", "#82C4FF"), fall=90)
        pc.pulse(ctx, clamp((t - c * 0.5) / 0.65), col=(1.0, 0.85, 0.25), a=0.45)
        pc.label(ctx, 540, 230, ["VAISHNAV", "TEJ!"], clamp(t / 0.4), red=("TEJ!",))
        pc.tear_in(ctx, t, col="#1E2850", seed=26)
        pc.grain(ctx)


class Van(Cued):
    def beats(self, d):
        return {"c": self.cue("TAAKAT", d * 0.46)}

    def events(self, d):
        return [(0.15, "ghanti")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            u = clamp(t / max(0.01, c))
            pc.cam(ctx, 540, 860, lerp(1.0, 1.06, u))
            parvat_bg(ctx, tq)
            pc.piece(ctx, lambda: shriram(ctx, 320, FG, 0.94, tq, mood="smile", joints=BLESS_R),
                     320, FG, tq, seed=21, bbox=(120, 540, 400, 1160))
            pc.piece(ctx, lambda: parashuram_hero(ctx, 720, FG, 0.94, tq, mood="calm", pose="namaste", flip=True),
                     720, FG, tq, seed=22, bbox=(440, 440, 540, 1260))
        else:
            # Pull-out as Parashuram turns and walks away toward the Mahendra Parvat path
            u = clamp((t - c) / max(0.01, d - c))
            pc.cam(ctx, 540, 860, lerp(1.06, 0.96, u))
            parvat_bg(ctx, tq)
            pc.piece(ctx, lambda: shriram(ctx, 320, FG, 0.94, tq, mood="smile", joints=BLESS_R),
                     320, FG, tq, seed=21, bbox=(120, 540, 400, 1160))
            px = lerp(720, 845, ease_in_out(u))
            ps = lerp(0.94, 0.80, ease_in_out(u))
            pc.piece(ctx, lambda: parashuram_hero(ctx, px, FG - 40 * u, ps, tq, mood="calm", pose="hold", flip=False),
                     px, FG - 40 * u, tq, seed=22, bbox=(px - 280, 440, 540, 1260))
        ctx.restore()
        pc.bits(ctx, tq, n=16, seed=16, cols=("#FFD54F", "#A8E6CF"), fall=65)
        pc.label(ctx, 540, 230, ["KRODH", "YA", "SHAANTI?"], clamp(t / 0.4), red=("SHAANTI?",))
        pc.tear_in(ctx, t, col="#142238", seed=27)
        pc.grain(ctx)


SCENE_CLASSES = {
    "hook": Hook,
    "sabha": Sabha,
    "aagman": Aagman,
    "lakshman": LakshmanFaceoff,
    "krodh": Krodh,
    "shanti": Shanti,
    "vaishnav": Vaishnav,
    "van": Van,
}

UPLOAD = {
    "titles": [
        "Shiv Dhanush Bhang: Parashu Utha Parashuram Samvad #shorts",
        "Parashu Utha Par Ram Ki Shanti Jeet Gayi #shorts",
        "Lakshman Parashuram Samvad Ka Asli Rahasya #shorts",
    ],
    "thumb_text": "PARASHU UTHA!",
    "queries": ["parashuram ram samvad", "shiv dhanush bhang", "parashu utha"],
    "description": (
        "Shiv Dhanush bhang ke baad jab parashu utha, tab Janakpuri sabha mein Parashuram Ram samvad hua. "
        "Lakshman ke teekhe shabdon aur Shri Ram ki vinamrata ka prasang.\n\n"
        "Aapki asli taakat kya hai — krodh ya shanti? Comment mein likhein.\n\n"
        "Srot: Shri Ramcharitmanas Bal Kand (doha 267-285); Valmiki Ramayana Bal Kand (sarga 74-76)."
    ),
    "tags": [
        "parashuram ram samvad", "shiv dhanush bhang", "ramcharitmanas", "lakshman parashuram",
        "divya rahasya", "sanatan dharma", "ramayan shorts", "shorts",
    ],
    "hashtags": ["#Shorts", "#Parashuram", "#JaiShriRam"],
    "pinned_comment": "Aapki asli taakat kya hai — KRODH ya SHAANTI? Neeche likhiye!",
}


def thumbnail(ctx):
    tq = pc.step(0.4)
    ctx.save()
    pc.cam(ctx, 540, 880, 1.32)
    storm_bg(ctx, tq)
    rays(ctx, 540, 820, tq, 0.50)
    pc.piece(ctx, lambda: shriram(ctx, 360, FG, 0.96, tq, mood="calm", joints=NAMASTE, kinds=("pray", "pray")),
             360, FG, tq, seed=21, bbox=(150, 520, 420, 1180))
    pc.piece(ctx, lambda: parashuram_hero(ctx, 720, FG, 0.98, tq, mood="firm", pose="raise", flip=True),
             720, FG, tq, seed=22, bbox=(420, 380, 600, 1320))
    ctx.restore()
    pc.label(ctx, 540, 185, ["PARASHU", "UTHA!"], 1.0, red=("UTHA!",), size=86)
    pc.grain(ctx)


if __name__ == "__main__":
    run(sys.argv[1:])
