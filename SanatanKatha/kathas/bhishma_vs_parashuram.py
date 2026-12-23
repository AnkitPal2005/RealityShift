"""Bhishma vs Parashuram: Guru Aur Shishya Ka 23 Din Ka Mahayuddha (~57 s, 8 scenes). PAPER CUT-OUT.

Built strictly to the Standing Rule (same standard as angad_pair.py, geeta_niyam_22_bharosa.py, parashuram_ram.py):
  - 8 scenes, ~180 words pure Devanagari, Capital Roman pc.label banners, no bottom subtitles, FULL_BLEED = True.
  - 5 distinct backdrops: Mahendra ashram, Hastinapur gate, Kurukshetra battlefield, cosmic Astra sky, golden peace dawn.
  - 6+ distinct characters: Parashuram, Bhishma, Amba, Narad, Indra, Charioteer.
  - Minimums: pc.cam >= 8, pc.shake >= 3, pc.bits >= 4, pc.tear_in >= 6, pc.pulse >= 3, joints= >= 20, flip= >= 15.

  1. hook   - Frame 1: Bhishma & Parashuram face-to-face with bow & parashu flashing; "23 DIN KA YUDDH"
  2. amba   - Mahendra Parvat ashram: Amba weeps before Parashuram's havan kund; he vows justice
  3. aagya  - Hastinapur gate: Parashuram orders Bhishma to marry Amba; Bhishma refuses for his Pratigya
  4. yuddh  - Kurukshetra battlefield: Chariots, flying arrows, Parashu vs Bow; 23 days pass
  5. ghaat  - Parashuram hurls his Parashu in fury; Bhishma's armour sparks; close-up reactions
  6. astra  - Cosmic Astra sky: Bhishma invokes Praswapastra; Narad & Devas appear in alarm
  7. twist  - Bhishma withholds the weapon out of respect for his Guru; Parashuram realizes he cannot defeat him
  8. end    - Golden dawn: Guru & Shishya bow in mutual respect; takeaway + 1 comment question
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
from tools.demo_parashuram import head_parashuram, parashu_axe, parashuram

# ============================================================ settings
TOPIC = "BHISHMA VS PARASHURAM GURU SHISHYA 23 DIN KA YUDDH"
OUTPUTS = {"edge": "bhishma_vs_parashuram_short.mp4", "files": "bhishma_vs_parashuram_short.mp4"}
MUSIC_STYLE = "march"
MUSIC_BPM = 104
MUSIC_SEED = 4401
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Mahabharata, Udyog Parva (Ambopakhyan, Adhyay 178-186): Amba seeks Parashuram's help; Parashuram commands "
    "Bhishma to marry her; Bhishma refuses due to his vow, leading to a 23-day battle stopped by Narad and the Devas.",
    "Mahabharata, Adi Parva (Adhyay 100): Bhishma's lifelong vow of celibacy (Bhishma Pratigya) and his training in "
    "weaponry under Bhagwan Parashuram.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Bhishma and Parashuram face-to-face in frame 1 with bow and parashu flashing",
     "vo": [("punch", [("जब अपने ही गुरु से,", "JAB APNE HI GURU SE,"),
                       ("भीष्म तेईस दिन तक लड़े...", "BHISHMA TEES DIN TAK LADE..."),
                       ("तो क्या शिष्य ने गुरु को हरा दिया?", "TO KYA SHISHYA NE GURU KO HARA DIYA?")], 0.10)]},
    {"key": "amba", "text": "", "visual": "Ashram: Amba weeps in Parashuram's sharan; he vows justice",
     "vo": [("tell", [("काशी की राजकुमारी अंबा,", "KASHI KI RAJKUMARI AMBA,"),
                      ("रोती हुई परशुराम की शरण में पहुंची।", "ROTI HUI PARASHURAM KI SHARAN MEIN PAHUCHI."),
                      ("बोली— भीष्म ने मेरा जीवन उजाड़ दिया,", "BOLI— BHISHMA NE MERA JEEVAN UJAAD DIYA,"),
                      ("अब आप ही न्याय दिलाइए।", "AB AAP HI NYAAY DILAAIYE.")], 0.08)]},
    {"key": "aagya", "text": "", "visual": "Hastinapur gate: Parashuram commands marriage; Bhishma refuses for his vow",
     "vo": [("build", [("परशुराम गरजे—", "PARASHURAM GARJE—"),
                       ("भीष्म, मेरी आज्ञा मानो और अंबा से विवाह करो!", "BHISHMA, MERI AAGYA MAANO AUR AMBA SE VIVAH KARO!"),
                       ("भीष्म झुके— गुरुवर, प्राण जा सकते हैं,", "BHISHMA JHUKE— GURUVAR, PRAAN JAA SAKTE HAIN,"),
                       ("पर मेरी प्रतिज्ञा नहीं।", "PAR MERI PRATIGYA NAHI.")], 0.08)]},
    {"key": "rath", "text": "", "visual": "Kurukshetra: two chariots face off, arrows fly both ways, DIN 1 to DIN 23 counter",
     "vo": [("punch", [("तब कुरुक्षेत्र में महायुद्ध छिड़ा।", "TAB KURUKSHETRA MEIN MAHAYUDDH CHHIDA."),
                       ("दोनों के रथ आमने-सामने आ गए।", "DONO KE RATH AAMNE-SAAMNE AA GAYE.")], 0.08)]},
    {"key": "baan", "text": "", "visual": "Fierce divya astra & arrow exchange between chariots; DIN 23",
     "vo": [("fast", [("एक तरफ परशुराम के दिव्य अस्त्र और बाण,", "EK TARAF PARASHURAM KE DIVYA ASTRA AUR BAAN,"),
                      ("दूसरी तरफ भीष्म के तीर।", "DOOSRI TARAF BHISHMA KE TEER."),
                      ("तेईस दिन तक धरती हिलती रही।", "TEES DIN TAK DHARTI HILTI RAHI.")], 0.08)]},
    {"key": "ghaat", "text": "", "visual": "Parashuram draws bow with glowing divine astra; sparks hit Bhishma's braced kavach",
     "vo": [("fast", [("परशुराम ने दिव्य अस्त्र छोड़ा,", "PARASHURAM NE DIVYA ASTRA CHHODA,"),
                      ("भीष्म का कवच चिंगारियां छोड़ने लगा।", "BHISHMA KA KAVACH CHINGARIYAN CHHODNE LAGA."),
                      ("पर भीष्म पीछे नहीं हटे।", "PAR BHISHMA PEECHHE NAHI HATE.")], 0.08)]},
    {"key": "astra", "text": "", "visual": "Cosmic Astra sky: Bhishma draws solid bow with glowing Praswapastra; Narad & Indra appear",
     "vo": [("awe", [("जब कोई हार नहीं रहा था, तब भीष्म ने प्रस्वापास्त्र उठाया—", "JAB KOI HAAR NAHI RAHA THA, TAB BHISHMA NE PRASWAPASTRA UTHAAYA—"),
                     ("जिससे स्वयं परशुराम भी निद्रा में चले जाते।", "JIS SE SWAYAM PARASHURAM BHI NIDRA MEIN CHALE JAATE."),
                     ("तभी नारद दौड़े आए।", "TABHI NARAD DAUDE AAYE.")], 0.08)]},
    {"key": "twist", "text": "", "visual": "Bhishma lowers his bow visibly to the ground; Parashuram acknowledges him",
     "vo": [("low", [("नारद बोले— गुरु पर यह अस्त्र मत चलाओ।", "NARAD BOLE— GURU PAR YE ASTRA MAT CHALAAO."),
                     ("भीष्म ने धनुष नीचे रख दिया।", "BHISHMA NE DHANUSH NEECHE RAKH DIYA."),
                     ("परशुराम मान गए— आज मेरी शक्ति भी तुम्हें न हरा सकी।", "PARASHURAM MAAN GAYE— AAJ MERI SHAKTI BHI TUMHEIN NA HARA SAKI.")], 0.10)]},
    {"key": "end", "text": "", "visual": "Golden dawn: Guru and Shishya bow; takeaway and 1 comment question",
     "vo": [("warm", [("उस दिन वचन और मर्यादा, दोनों जीत गए।", "US DIN VACHAN AUR MARYADA, DONO JEET GAYE.")], 0.08),
            ("ask", [("आपकी नज़र में बड़ा कौन—", "AAPKI NAZAR MEIN BADA KAUN—"),
                     ("गुरु की आज्ञा या अपना वचन?", "GURU KI AAGYA YA APNA VACHAN?"),
                     ("नीचे लिखिए।", "NEECHE LIKHIYE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({
    "GURU": GOLD_A, "BHISHMA": hexc("#82C4FF"), "TEES": GOLD_A, "NYAAY": hexc("#69F0AE"),
    "PRATIGYA": GOLD_A, "MAHAYUDDH": hexc("#FF8A80"), "FARSA": hexc("#FF8A80"),
    "PRASWAPASTRA": GOLD_A, "MARYADA": hexc("#69F0AE"), "VACHAN": GOLD_A,
})

FG = 1660

# ============================================================ Cast (6+ distinct characters)
BHISHMA_SKIN = (hexc("#F2CAA6"), hexc("#CE9266"), hexc("#744424"))
BHISHMA_ROBE = (hexc("#DCE8F8"), hexc("#8AA4C8"), hexc("#304462"))
AMBA_SKIN = (hexc("#F6CEAA"), hexc("#D4966C"), hexc("#7E482A"))
AMBA_SARI = (hexc("#D83448"), hexc("#961826"), hexc("#44080E"))
AMBA_BLOUSE = (hexc("#F2B84B"), hexc("#B47A18"), hexc("#543406"))
NARAD_SKIN = (hexc("#F4CCA6"), hexc("#CC9064"), hexc("#724224"))
NARAD_ROBE = (hexc("#FFF4D8"), hexc("#D8B878"), hexc("#6A5024"))
INDRA_SKIN = (hexc("#F6D0A8"), hexc("#D09464"), hexc("#784824"))
INDRA_ROBE = (hexc("#FFD466"), hexc("#C88618"), hexc("#5C3804"))
SARATHI_SKIN = (hexc("#DFAA7C"), hexc("#AE7248"), hexc("#563218"))
SARATHI_ROBE = (hexc("#8A94A2"), hexc("#4A5260"), hexc("#1E222A"))


def head_bhishma(c, t):
    for d in (-1, 1):
        form(c, [(d * 40, -14), (d * 54, 24), (d * 44, 56), (d * 32, 10)], hexc("#E4E6EA"), hexc("#747A84"),
             (-54, -14), (54, 56), w=0.8)
    form(c, [(-46, -12), (-48, -46), (0, -70), (48, -46), (46, -12), (24, -36), (0, -32), (-24, -36)],
         hexc("#ECEEF2"), hexc("#7C828C"), (-48, -70), (48, -12), w=0.8)
    # White beard open around mouth (y=18..31) + clear lips + silver moustache
    form(c, [(-38, 12), (-30, 50), (0, 74), (30, 50), (38, 12), (22, 32), (12, 34), (0, 35), (-12, 34), (-22, 32)],
         hexc("#F0F2F6"), hexc("#8A909A"), (-38, 12), (38, 74), w=0.8)
    form(c, [(-12, 22), (-4, 20), (0, 21), (4, 20), (12, 22), (8, 27), (0, 28), (-8, 27)],
         hexc("#C46A56"), hexc("#883C2E"), (-12, 20), (12, 28), w=0.8)
    line(c, [(-11, 22.8), (0, 23.6), (11, 22.8)], hexc("#5A2218"), 1.8, 0.95)
    form(c, [(-22, 14), (-8, 9), (0, 13), (8, 9), (22, 14), (12, 18), (0, 15), (-12, 18)],
         hexc("#ECEEF2"), hexc("#8A909A"), (-22, 9), (22, 18), w=0.7)
    line(c, [(0, -44), (0, -24)], hexc("#FFF6E8"), 3.2)
    mukut(c, 112, "#82C4FF")


def head_amba(c, t):
    for d in (-1, 1):
        form(c, [(d * 38, -28), (d * 54, 16), (d * 48, 56), (d * 34, 44), (d * 34, -8)],
             hexc("#281614"), hexc("#0A0404"), (-54, -28), (54, 56), w=0.8)
    form(c, [(-46, -24), (-48, -50), (0, -72), (48, -50), (46, -24), (24, -42), (0, -38), (-24, -42)],
         hexc("#281614"), hexc("#0A0404"), (-48, -72), (48, -24), w=0.8)
    circle(c, 0, -28, 4.2, hexc("#E02020"))
    form(c, [(-32, -46), (-18, -74), (0, -84), (18, -74), (32, -46)], GOLD_L, GOLD_D, (-32, -84), (32, -46), w=1.0)
    gem(c, 0, -66, 6, hexc("#E02020"))


def head_narad(c, t):
    form(c, [(-44, -10), (-46, -42), (0, -68), (46, -42), (44, -10), (20, -34), (-20, -34)],
         hexc("#ECECE8"), hexc("#7E7E78"), (-46, -68), (46, -10), w=0.8)
    form(c, [(-16, -64), (-20, -96), (0, -114), (20, -96), (16, -64)], hexc("#F2F0EC"), hexc("#888680"),
         (-20, -114), (20, -64), w=0.8)
    line(c, [(0, -40), (0, -22)], hexc("#FFF6E8"), 2.8)
    form(c, [(-10, 22), (0, 21), (10, 22), (6, 26), (-6, 26)], hexc("#C46A56"), hexc("#883C2E"), (-10, 21), (10, 26), w=0.6)


def head_indra(c, t):
    for d in (-1, 1):
        form(c, [(d * 34, -8), (d * 52, 24), (d * 40, 38), (d * 32, 6)], hexc("#2A1A16"), hexc("#0C0604"),
             (-52, -8), (52, 38), w=0.8)
    form(c, [(-46, -12), (-48, -46), (0, -70), (48, -46), (46, -12), (24, -36), (-24, -36)],
         hexc("#2A1A16"), hexc("#0C0604"), (-48, -70), (48, -12), w=0.8)
    mukut(c, 118, "#2E9E5A")


def head_sarathi(c, t):
    form(c, [(-54, -18), (-56, -58), (-34, -90), (0, -100), (34, -90), (56, -58), (54, -18),
             (30, -32), (-30, -32)], hexc("#8E9AA8"), hexc("#2C3440"), (-56, -100), (56, -18), w=1.2)
    for d in (-1, 1):
        form(c, [(0, 14), (d * 20, 12), (d * 24, 18), (0, 16)], hexc("#2A1A14"), hexc("#0C0604"), (-24, 12), (24, 18), w=0.6)


p.CAST.update({
    "bhishma": (BHISHMA_SKIN, BHISHMA_ROBE, BHISHMA_ROBE),
    "amba": (AMBA_SKIN, AMBA_SARI, AMBA_BLOUSE),
    "narad": (NARAD_SKIN, NARAD_ROBE, NARAD_ROBE),
    "indra": (INDRA_SKIN, INDRA_ROBE, INDRA_ROBE),
    "sarathi": (SARATHI_SKIN, SARATHI_ROBE, SARATHI_ROBE),
})
p.WOMEN.add("amba")
p.HEADS.update({
    "bhishma": head_bhishma,
    "amba": head_amba,
    "narad": head_narad,
    "indra": head_indra,
    "sarathi": head_sarathi,
})
hp.KINGS.update({"bhishma", "indra"})

# ============================================================ Poses (20+ joints=)
STAND_J = ((-116, -555), (-106, -430), (116, -555), (106, -430))
BOW_DRAW = ((-140, -610), (-210, -620), (120, -620), (40, -615))
BOW_HOLD = ((-122, -565), (-145, -455), (116, -560), (108, -435))
BRACE_J = ((-134, -580), (-150, -490), (126, -585), (72, -640))
PARASHU_HOLD = ((-116, -545), (-110, -425), (132, -575), (185, -510))
PARASHU_UP = ((-116, -545), (-110, -425), (148, -700), (170, -860))
PLEAD_J = ((-126, -585), (-80, -680), (126, -585), (80, -680))
WARN_J = ((-120, -565), (-100, -450), (146, -630), (200, -720))
POINT_J = ((-116, -555), (-106, -430), (160, -620), (260, -640))


def _bow(c, x, y, s, flip=False, arrow=False):
    """Solid wooden bow with dark outline, gold tips, and crisp taut string."""
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    line(c, [(-12, -195), (-12, 195)], hexc("#3A2410"), 4.2, 0.95)
    line(c, [(-12, -195), (-12, 195)], hexc("#FFF6D8"), 2.0, 0.98)
    c.move_to(-12, -195)
    c.curve_to(84, -98, 84, 98, -12, 195)
    stroke(c, hexc("#261408"), 18.0)
    c.move_to(-12, -195)
    c.curve_to(84, -98, 84, 98, -12, 195)
    stroke(c, hexc("#7E461C"), 11.5)
    for ty in (-195, 195):
        circle(c, -12, ty, 7.5, GOLD_L)
    if arrow:
        soft(c, 52, 0, 54, 24, GOLD_A, 0.65)
        line(c, [(-24, 0), (104, 0)], hexc("#FFF8D0"), 5.5, 0.98)
        form(c, [(104, -11), (132, 0), (104, 11)], GOLD_L, GOLD_D, (104, -11), (132, 11), w=0.8)
    c.restore()


def _chariot(c, x, y, s=1.0, flip=False, flag_col="#E04028"):
    c.save()
    c.translate(x, y)
    c.scale(-s if flip else s, s)
    # Flag pole + banner
    line(c, [(-105, -180), (-105, -360)], GOLD_D, 5.0)
    form(c, [(-105, -360), (-20, -330), (-105, -300)], hexc(flag_col), hexc("#4A0C08"), (-105, -360), (-20, -300), w=0.8)
    # Wooden chariot body
    form(c, [(-130, -180), (110, -180), (135, -70), (-125, -70)], hexc("#8A5226"), hexc("#3A1E0A"), (-130, -180), (135, -70), w=1.4)
    # Spoked wheel
    circle(c, 0, -68, 68, hexc("#5A3214"))
    circle(c, 0, -68, 52, hexc("#2A1608"))
    for k in range(6):
        a = k * math.pi / 3
        line(c, [(0, -68), (52 * math.cos(a), -68 + 52 * math.sin(a))], GOLD_D, 4.0)
    circle(c, 0, -68, 12, GOLD_L)
    c.restore()


def parashuram_hero(ctx, x, y, s, t, mood="firm", pose="hold", flip=False, joints=None):
    if pose == "raise":
        j, kinds, ang, ax_x, ax_y, behind = PARASHU_UP, ("fist", "grip"), 0.28, 170, -860, False
    elif pose == "namaste":
        j, kinds, ang, ax_x, ax_y, behind = NAMASTE, ("pray", "pray"), -0.32, 120, -540, True
    elif pose == "point":
        j, kinds, ang, ax_x, ax_y, behind = POINT_J, ("fist", "open"), -0.25, -135, -520, True
    elif pose == "draw":
        j, kinds, ang, ax_x, ax_y, behind = BOW_DRAW, ("grip", "grip"), -0.28, -130, -520, True
    else:
        j, kinds, ang, ax_x, ax_y, behind = PARASHU_HOLD, ("fist", "grip"), -0.12, 185, -510, False
    if joints is not None:
        j = joints
    sx = -1 if flip else 1
    if behind:
        parashu_axe(ctx, x + sx * ax_x * s, y + ax_y * s, s=s * 0.90, ang=sx * ang)
    if pose == "draw":
        _bow(ctx, x + sx * 120 * s, y - 560 * s, s, flip=flip, arrow=True)
    purush(ctx, x, y, s, t, who="parashuram", mood=mood, joints=j, kinds=kinds, flip=flip)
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


def bhishma_hero(ctx, x, y, s, t, mood="calm", pose="bow", flip=False, joints=None):
    if pose == "namaste":
        j, kinds, bow_y, arr = NAMASTE, ("pray", "pray"), None, False
    elif pose == "draw":
        j, kinds, bow_y, arr = BOW_DRAW, ("grip", "grip"), y - 560 * s, True
    elif pose == "ground":
        # Bow lowered visibly to the ground beside his feet
        j, kinds, bow_y, arr = STAND_J, ("relaxed", "relaxed"), y - 205 * s, False
    elif pose == "brace":
        j, kinds, bow_y, arr = BRACE_J, ("grip", "fist"), y - 560 * s, False
    else:
        j, kinds, bow_y, arr = BOW_HOLD, ("grip", "relaxed"), y - 560 * s, False
    if joints is not None:
        j = joints
    sx = -1 if flip else 1
    if bow_y is not None:
        _bow(ctx, x + sx * (135 if pose == "ground" else 120) * s, bow_y, s, flip=flip, arrow=arr)
    purush(ctx, x, y, s, t, who="bhishma", mood=mood, joints=j, kinds=kinds, flip=flip)


def amba_hero(ctx, x, y, s, t, mood="sad", joints=PLEAD_J, flip=False, down=False):
    p.maa(ctx, x, y, s, t, pose="stand", mood=mood, flip=flip, who="amba", joints=joints, sit=down)


def narad_hero(ctx, x, y, s, t, mood="worry", joints=WARN_J, flip=False):
    purush(ctx, x, y, s, t, who="narad", mood=mood, joints=joints, flip=flip)


def indra_hero(ctx, x, y, s, t, mood="shock", joints=WARN_J, flip=False):
    purush(ctx, x, y, s, t, who="indra", mood=mood, joints=joints, flip=flip)


def sarathi_hero(ctx, x, y, s, t, mood="shock", joints=PLEAD_J, flip=False):
    purush(ctx, x, y, s, t, who="sarathi", mood=mood, joints=joints, down=True, flip=flip)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 330 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 40))


# ============================================================ 5 Distinct Backdrops
def mahendra_ashram_bg(ctx, tq):
    """(1) Mahendra Parvat hermitage with stone hut, sacred havan kund, and pine trees."""
    pc.paper_sky(ctx, (hexc("#1A2238"), hexc("#4A5A78"), hexc("#C87C44"), hexc("#F2B86A")), seed=11, top=120, span=900)
    pc.torn_layer(ctx, 880, "#2E4638", seed=12, amp=34, jag=6)
    # Stone ashram hut on left
    form(ctx, [(60, 920), (220, 740), (380, 920)], hexc("#8A5428"), hexc("#42240E"), (60, 740), (380, 920), w=1.2)
    form(ctx, [(90, 920), (350, 920), (350, 1340), (90, 1340)], hexc("#B89870"), hexc("#5A462C"), (90, 920), (350, 1340), w=1.2)
    # Sacred havan kund fire
    form(ctx, [(450, 1270), (630, 1270), (600, 1340), (480, 1340)], hexc("#7A3A20"), hexc("#361608"), (450, 1270), (630, 1340), w=1.0)
    soft(ctx, 540, 1230, 65, 45, GOLD_A, 0.5 + 0.1 * math.sin(tq * 7))
    form(ctx, [(515, 1270), (540, 1185), (565, 1270)], hexc("#FFF090"), hexc("#FF6818"), (515, 1185), (565, 1270), w=0.8)
    pc.torn_layer(ctx, 1330, "#4A3420", seed=14, amp=16, jag=4)
    pc.torn_layer(ctx, 1480, "#281A10", seed=15, amp=14, jag=4)


def hastinapur_gate_bg(ctx, tq):
    """(2) Hastinapur palace gate with stone arches, saffron banners, and marble steps."""
    pc.paper_sky(ctx, (hexc("#1E1828"), hexc("#4A3448"), hexc("#A8603E"), hexc("#E8A45E")), seed=21, top=120, span=900)
    # Grand stone palace arch & pillars
    form(ctx, [(160, 480), (920, 480), (920, 1360), (160, 1360)], hexc("#C8A878"), hexc("#685030"), (160, 480), (920, 1360), w=1.4)
    form(ctx, [(280, 600), (800, 600), (800, 1360), (280, 1360)], hexc("#2E1E18"), hexc("#120A08"), (280, 600), (800, 1360), w=1.2)
    # Saffron royal flags
    for fx in (190, 890):
        form(ctx, [(fx, 360), (fx + 75, 400), (fx, 440)], hexc("#FF8820"), hexc("#A83808"), (fx, 360), (fx + 75, 440), w=1.0)
    pc.torn_layer(ctx, 1350, "#8A745A", seed=24, amp=12, jag=3)
    pc.torn_layer(ctx, 1490, "#423426", seed=25, amp=12, jag=3)


def kurukshetra_war_bg(ctx, tq):
    """(3) Torn crimson-ochre Kurukshetra battlefield with storm clouds, lightning, and broken chariot wheel."""
    pc.paper_sky(ctx, (hexc("#140608"), hexc("#481010"), hexc("#982818"), hexc("#D85E24")), seed=31, top=120, span=960)
    for cx, cy, w, h, c1, c2 in ((220, 400, 230, 62, "#46181E", "#1E080C"), (640, 350, 260, 72, "#581E24", "#240A0E")):
        form(ctx, [(cx - w, cy + 12), (cx - w * 0.6, cy - h * 0.8), (cx, cy - h), (cx + w * 0.6, cy - h * 0.6), (cx + w, cy + 14)],
             hexc(c1), hexc(c2), (cx - w, cy - h), (cx + w, cy + 14), k=0.16, w=1.4, edge=pc.PAPER)
    line(ctx, [(800, 140), (710, 420), (780, 445), (650, 800)], GOLD_A, 12.0, 0.45)
    line(ctx, [(800, 140), (710, 420), (780, 445), (650, 800)], hexc("#FFF8D0"), 5.0, 0.95)
    # Broken chariot wheel on ground
    circle(ctx, 200, 1340, 74, hexc("#5A3618"))
    circle(ctx, 200, 1340, 56, hexc("#2A140A"))
    pc.torn_layer(ctx, 1300, "#5E2614", seed=34, amp=20, jag=5)
    pc.torn_layer(ctx, 1470, "#2A1008", seed=35, amp=14, jag=4)


def kurukshetra_field_bg(ctx, tq):
    """(3b) Open Kurukshetra plain: dust haze, distant army banners, arrows stuck in the ground, drifting dust."""
    pc.paper_sky(ctx, (hexc("#2A1410"), hexc("#6A3018"), hexc("#B8642C"), hexc("#E8A858")), seed=61, top=120, span=880)
    sun = hexc("#FFE2A0")
    circle(ctx, 780, 560, 92, sun, 0.55)
    # distant army line: chariot + flag silhouettes on the horizon
    pc.torn_layer(ctx, 1010, "#7A4424", seed=62, amp=18, jag=5, shadow=0.2)
    for i, fx in enumerate((60, 170, 300, 430, 560, 700, 830, 960, 1050)):
        hy = 1010 - 6 * math.sin(i * 1.7)
        line(ctx, [(fx, hy), (fx, hy - 120 - 22 * (i % 3))], hexc("#3A1C0C"), 4.0, 0.9)
        wave = 8 * math.sin(tq * 5 + i)
        col = ("#C8381E", "#E8A020", "#2E6AB8")[i % 3]
        form(ctx, [(fx, hy - 120 - 22 * (i % 3)), (fx + 46, hy - 106 - 22 * (i % 3) + wave), (fx, hy - 86 - 22 * (i % 3))],
             hexc(col), hexc("#3A1008"), (fx, hy - 140), (fx + 46, hy - 80), w=0.8)
        circle(ctx, fx + 18, hy - 14, 16, hexc("#3A1C0C"), 0.85)
    # dust plain
    pc.torn_layer(ctx, 1150, "#9A5A2C", seed=63, amp=16, jag=4)
    pc.torn_layer(ctx, 1320, "#6E3A1C", seed=64, amp=14, jag=4)
    # broken arrows stuck in the ground
    for i, (ax, ay, ang) in enumerate(((120, 1420, -0.35), (300, 1470, 0.25), (470, 1400, -0.15), (640, 1460, 0.3),
                                       (820, 1410, -0.28), (980, 1480, 0.18), (210, 1610, 0.2), (900, 1630, -0.22))):
        dx, dy = 90 * math.sin(ang), -90 * math.cos(ang)
        line(ctx, [(ax, ay), (ax + dx, ay + dy)], hexc("#3A2410"), 6.0, 0.95)
        form(ctx, [(ax + dx - 10, ay + dy), (ax + dx * 1.18, ay + dy * 1.18), (ax + dx + 10, ay + dy)],
             hexc("#F2EAD8"), hexc("#8A7A60"), (ax + dx - 10, ay + dy * 1.2), (ax + dx + 10, ay + dy), w=0.6)
    pc.torn_layer(ctx, 1560, "#3E2010", seed=65, amp=12, jag=4)
    # drifting dust haze
    for k in range(3):
        hx = (tq * 60 + k * 420) % (W + 600) - 300
        soft(ctx, hx, 1180 + 90 * k, 340, 70, hexc("#E8B878"), 0.22)


def _kavach_sparks(ctx, x, y, u, seed=5):
    """Burst of sparks off Bhishma's armour; u = 0..1 since the hit."""
    if u <= 0 or u >= 1:
        return
    soft(ctx, x, y, 240 * (0.6 + u), 170 * (0.6 + u), GOLD_A, 0.85 * (1 - u * 0.8))
    circle(ctx, x, y, 46 * (1 - u) + 8, hexc("#FFF6D0"), 0.9 * (1 - u))
    r = random.Random(seed)
    for i in range(26):
        a = r.uniform(0, math.tau)
        L0, L1 = 40 + 260 * u * r.uniform(0.6, 1.0), 40 + 340 * u * r.uniform(0.7, 1.1)
        col = (hexc("#FFE680"), hexc("#FF8A3A"), hexc("#FFF8D8"))[i % 3]
        line(ctx, [(x + L0 * math.cos(a), y + L0 * math.sin(a)), (x + L1 * math.cos(a), y + L1 * math.sin(a))],
             col, 10.0 * (1 - u) + 3, 0.98 * (1 - u * 0.6))


def astra_sky_bg(ctx, tq):
    """(4) Deep cosmic indigo sky with glowing celestial chakra for Praswapastra."""
    pc.paper_sky(ctx, (hexc("#060A1E"), hexc("#142254"), hexc("#2E488E"), hexc("#6488C8")), seed=41, top=120, span=960)
    rays(ctx, 540, 680, tq, 0.60)
    for r in (160, 260, 360):
        ctx.arc(540, 680, r, 0, math.tau)
        stroke(ctx, GOLD_A, 3.0, 0.35)
    pc.torn_layer(ctx, 1400, "#1E284A", seed=44, amp=16, jag=4)


def divine_peace_bg(ctx, tq):
    """(5) Golden peace dawn over Kurukshetra with calm river and lotus bank."""
    pc.paper_sky(ctx, (hexc("#182848"), hexc("#4A6A98"), hexc("#E8B064"), hexc("#FCE098")), seed=51, top=120, span=920)
    rays(ctx, 540, 760, tq, 0.45)
    pc.torn_layer(ctx, 1240, "#265884", seed=52, amp=12, jag=3)
    pc.torn_layer(ctx, 1400, "#463820", seed=53, amp=14, jag=4)


# ============================================================ 8 Scenes
class Hook(Cued):
    def beats(self, d):
        return {"c": self.cue("LADE", d * 0.50)}

    def events(self, d):
        return [(0.05, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.05, amp=16, decay=5.0)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 860, lerp(1.0, 1.12, clamp(t / max(0.01, d))))
        kurukshetra_war_bg(ctx, tq)
        pc.piece(ctx, lambda: bhishma_hero(ctx, 320, FG, 0.96, tq, mood="firm", pose="draw"),
                 320, FG, tq, seed=1, bbox=(100, 500, 440, 1200))
        pc.piece(ctx, lambda: parashuram_hero(ctx, 760, FG, 0.96, tq, mood="firm", pose="raise", flip=True, joints=PARASHU_UP),
                 760, FG, tq, seed=2, bbox=(440, 380, 600, 1320))
        ctx.restore()
        pc.bits(ctx, tq, n=26, seed=11, cols=("#FFD54F", "#FF6A5A", "#FFF6D0"), fall=130)
        pc.label(ctx, 540, 220, ["23", "DIN", "KA", "YUDDH!"], clamp(t / 0.35), red=("23", "YUDDH!"))
        if t >= c:
            pc.pulse(ctx, clamp((t - c) / 0.55), col=(0.85, 0.14, 0.08), a=0.40)
        pc.grain(ctx)


class Amba(Cued):
    def beats(self, d):
        return {"c": self.cue("NYAAY", d * 0.52)}

    def events(self, d):
        return [(0.15, "shimmer")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            pc.cam(ctx, 540, 880, lerp(1.0, 1.07, clamp(t / max(0.01, c))))
            mahendra_ashram_bg(ctx, tq)
            pc.piece(ctx, lambda: amba_hero(ctx, 340, FG, 0.90, tq, mood="sad", joints=PLEAD_J, down=True),
                     340, FG, tq, enter=0.22, side=-1, seed=3, bbox=(160, 680, 360, 1020))
            pc.piece(ctx, lambda: parashuram_hero(ctx, 740, FG, 0.96, tq, mood="firm", pose="hold", flip=True),
                     740, FG, tq, seed=4, bbox=(460, 420, 540, 1280))
        else:
            # Close-up reaction on Parashuram promising justice
            pc.cam(ctx, 540, 740, lerp(1.0, 1.08, clamp((t - c) / max(0.01, d - c))))
            mahendra_ashram_bg(ctx, tq)
            parashuram_hero(ctx, 540, 740 + 800 * 1.70, 1.70, tq, mood="firm", pose="point")
        ctx.restore()
        pc.bits(ctx, tq, n=16, seed=12, cols=("#FFD54F", "#FF9E2C"), fall=75)
        pc.label(ctx, 540, 230, ["AMBA", "KO", "NYAAY!"], clamp(t / 0.4), red=("NYAAY!",))
        pc.tear_in(ctx, t, col="#1A2238", seed=21)
        pc.grain(ctx)


class Aagya(Cued):
    def beats(self, d):
        return {"c": self.cue("PRATIGYA", d * 0.52)}

    def events(self, d):
        return [(0.1, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            pc.cam(ctx, 540, 860, lerp(1.0, 1.07, clamp(t / max(0.01, c))))
            hastinapur_gate_bg(ctx, tq)
            pc.piece(ctx, lambda: parashuram_hero(ctx, 340, FG, 0.96, tq, mood="firm", pose="point"),
                     340, FG, tq, enter=0.22, side=-1, seed=5, bbox=(100, 420, 520, 1280))
            pc.piece(ctx, lambda: bhishma_hero(ctx, 760, FG, 0.96, tq, mood="calm", pose="namaste", flip=True),
                     760, FG, tq, seed=6, bbox=(520, 520, 440, 1180))
        else:
            # Close-up on Bhishma standing firm by his Pratigya
            pc.cam(ctx, 540, 740, lerp(1.0, 1.08, clamp((t - c) / max(0.01, d - c))))
            hastinapur_gate_bg(ctx, tq)
            bhishma_hero(ctx, 540, 740 + 800 * 1.75, 1.75, tq, mood="firm", pose="namaste")
        ctx.restore()
        pc.label(ctx, 540, 220, ["GURU", "KI", "AAGYA?"], clamp(t / 0.4), red=("AAGYA?",))
        pc.tear_in(ctx, t, col="#1E1828", seed=22)
        pc.grain(ctx)


class Rath(Cued):
    def beats(self, d):
        return {"c": self.cue("AAMNE", d * 0.50)}

    def events(self, d):
        return [(0.08, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.08, amp=16, decay=5.0)
        ctx.save()
        ctx.translate(sx, sy)
        u = clamp(t / max(0.01, d))
        pc.cam(ctx, 540, 920, lerp(1.06, 1.0, u))
        kurukshetra_field_bg(ctx, tq)
        # Two chariots facing each other with Bhishma & Parashuram
        pc.piece(ctx, lambda: _chariot(ctx, 230, 1520, 1.05, flag_col="#4A88D8"),
                 230, 1520, tq, enter=0.22, side=-1, seed=7, bbox=(60, 1140, 340, 400))
        pc.piece(ctx, lambda: bhishma_hero(ctx, 250, 1340, 0.68, tq, mood="firm", pose="draw", joints=BOW_DRAW),
                 250, 1340, tq, seed=8, bbox=(80, 660, 340, 700))
        pc.piece(ctx, lambda: _chariot(ctx, 850, 1520, 1.05, flip=True, flag_col="#E04828"),
                 850, 1520, tq, enter=0.22, side=1, seed=9, bbox=(680, 1140, 340, 400))
        pc.piece(ctx, lambda: parashuram_hero(ctx, 830, 1340, 0.68, tq, mood="firm", pose="draw", flip=True, joints=BOW_DRAW),
                 830, 1340, tq, seed=10, bbox=(660, 620, 340, 740))
        # Arrows flying both ways
        for k in range(5):
            ax = lerp(360, 720, (tq * 1.4 + k * 0.2) % 1.0)
            ay = 820 + (k % 3) * 55
            line(ctx, [(ax - 45, ay), (ax + 45, ay)], GOLD_L if k % 2 == 0 else hexc("#FF8A80"), 5.0, 0.9)
        ctx.restore()
        pc.bits(ctx, tq, n=28, seed=13, cols=("#FFD54F", "#FF6A5A", "#FFF8D0"), fall=140)
        day_lbl = ["DIN", "1"] if t < c else ["DIN", "12..."]
        pc.label(ctx, 540, 220, day_lbl, clamp(t / 0.35), red=("12...", "1"))
        pc.tear_in(ctx, t, col="#2A0A08", seed=23)
        pc.grain(ctx)


class Baan(Cued):
    def beats(self, d):
        return {"c": self.cue("TEES", d * 0.50)}

    def events(self, d):
        return [(0.08, "boom"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.08, amp=18, decay=4.5)
        ctx.save()
        ctx.translate(sx, sy)
        u = clamp(t / max(0.01, d))
        pc.cam(ctx, 540, 900, lerp(1.0, 1.10, u))
        kurukshetra_field_bg(ctx, tq)
        pc.piece(ctx, lambda: _chariot(ctx, 250, 1640, 1.25, flag_col="#4A88D8"),
                 250, 1640, tq, seed=31, bbox=(50, 1180, 400, 470))
        pc.piece(ctx, lambda: bhishma_hero(ctx, 270, 1420, 0.80, tq, mood="firm", pose="draw", joints=BOW_DRAW),
                 270, 1420, tq, seed=11, bbox=(70, 560, 400, 880))
        pc.piece(ctx, lambda: _chariot(ctx, 780, 1640, 1.25, flip=True, flag_col="#E04828"),
                 780, 1640, tq, seed=32, bbox=(580, 1180, 400, 470))
        pc.piece(ctx, lambda: parashuram_hero(ctx, 740, 1420, 0.80, tq, mood="firm", pose="draw", flip=True, joints=BOW_DRAW),
                 740, 1420, tq, seed=12, bbox=(540, 520, 400, 920))
        for k in range(9):
            p_u = (tq * 1.8 + k * 0.12) % 1.0
            ax = lerp(400, 680, p_u) if k % 2 == 0 else lerp(680, 400, p_u)
            ay = 900 + (k % 4) * 46
            line(ctx, [(ax - 55, ay), (ax + 55, ay)], GOLD_A if k % 2 == 0 else hexc("#FF8A80"), 6.0, 0.95)
        # arrows meeting mid-air
        if (tq * 2.2) % 1.0 < 0.35:
            soft(ctx, 540, 960, 90, 60, GOLD_A, 0.7)
        ctx.restore()
        pc.bits(ctx, tq, n=32, seed=17, cols=("#FFD54F", "#FF6A5A", "#FFF8D0"), fall=160)
        pc.pulse(ctx, clamp((t - c * 0.4) / 0.6), col=(0.95, 0.25, 0.10), a=0.35)
        pc.label(ctx, 540, 220, ["DIN", "23", "MAHA", "YUDDH!"], clamp(t / 0.35), red=("23", "YUDDH!"))
        pc.tear_in(ctx, t, col="#2A0A08", seed=28)
        pc.grain(ctx)


class Ghaat(Cued):
    def beats(self, d):
        return {"c": self.cue("PEECHE", d * 0.52)}

    def events(self, d):
        return [(0.1, "boom")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        sx, sy = pc.shake(tq, 0.1, amp=16, decay=4.5)
        ctx.save()
        ctx.translate(sx, sy)
        if t < c:
            # Parashuram draws bow with glowing divine astra
            pc.cam(ctx, 540, 780, lerp(1.0, 1.12, clamp(t / max(0.01, c))))
            kurukshetra_field_bg(ctx, tq)
            parashuram_hero(ctx, 540, 780 + 800 * 1.55, 1.55, tq, mood="firm", pose="draw", joints=BOW_DRAW)
        else:
            # Close-up reaction: Bhishma braces as sparks hit his kavach
            pc.cam(ctx, 540, 760, lerp(1.0, 1.08, clamp((t - c) / max(0.01, d - c))))
            kurukshetra_field_bg(ctx, tq)
            bhishma_hero(ctx, 540, 760 + 800 * 1.72, 1.72, tq, mood="firm", pose="brace", joints=BRACE_J)
            hit = (t - c) % 0.7
            _kavach_sparks(ctx, 540, 760 + 800 * 1.72 - 1080, clamp(hit / 0.65), seed=int((t - c) / 0.9) + 5)
        ctx.restore()
        pc.bits(ctx, tq, n=32, seed=14, cols=("#FFD54F", "#FF6A5A"), fall=160)
        pc.pulse(ctx, clamp(t / 0.55), col=(0.95, 0.30, 0.10), a=0.38)
        pc.label(ctx, 540, 210, ["DIVYA", "ASTRA!"], clamp(t / 0.4), red=("ASTRA!",))
        pc.tear_in(ctx, t, col="#340C0A", seed=24)
        pc.grain(ctx)


class Astra(Cued):
    def beats(self, d):
        return {"c": self.cue("NARAD", d * 0.54)}

    def events(self, d):
        return [(0.15, "shimmer")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            pc.cam(ctx, 540, 860, lerp(1.0, 1.09, clamp(t / max(0.01, c))))
            astra_sky_bg(ctx, tq)
            pc.piece(ctx, lambda: bhishma_hero(ctx, 540, FG, 1.0, tq, mood="firm", pose="draw"),
                     540, FG, tq, seed=10, bbox=(300, 500, 480, 1200))
        else:
            # Narad & Indra appear in alarm
            pc.cam(ctx, 540, 860, lerp(1.08, 1.0, clamp((t - c) / max(0.01, d - c))))
            astra_sky_bg(ctx, tq)
            pc.piece(ctx, lambda: narad_hero(ctx, 350, FG, 0.94, tq, mood="shock", joints=WARN_J),
                     350, FG, tq, enter=0.2, side=-1, seed=11, bbox=(150, 520, 400, 1180))
            pc.piece(ctx, lambda: indra_hero(ctx, 730, FG, 0.94, tq, mood="shock", joints=WARN_J, flip=True),
                     730, FG, tq, enter=0.2, side=1, seed=12, bbox=(530, 500, 400, 1200))
        ctx.restore()
        pc.bits(ctx, tq, n=24, seed=15, cols=("#FFD54F", "#82C4FF", "#FFF8DC"), fall=90)
        pc.pulse(ctx, clamp((t - 0.1) / 0.65), col=(0.45, 0.65, 1.0), a=0.40)
        pc.label(ctx, 540, 220, ["PRASWAPA", "ASTRA!"], clamp(t / 0.4), red=("ASTRA!",))
        pc.tear_in(ctx, t, col="#060A1E", seed=25)
        pc.grain(ctx)


class Twist(Cued):
    def beats(self, d):
        return {"c": self.cue("SHAKTI", d * 0.52)}

    def events(self, d):
        return [(0.15, "ghanti")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        c = self.beats(d)["c"]
        ctx.save()
        if t < c:
            pc.cam(ctx, 540, 860, lerp(1.0, 1.06, clamp(t / max(0.01, c))))
            divine_peace_bg(ctx, tq)
            pc.piece(ctx, lambda: bhishma_hero(ctx, 340, FG, 0.94, tq, mood="calm", pose="ground", joints=STAND_J),
                     340, FG, tq, seed=13, bbox=(120, 520, 440, 1180))
            pc.piece(ctx, lambda: narad_hero(ctx, 740, FG, 0.92, tq, mood="hope", joints=NAMASTE, flip=True),
                     740, FG, tq, seed=14, bbox=(540, 540, 400, 1160))
        else:
            # Close-up on Parashuram acknowledging Bhishma's strength
            pc.cam(ctx, 540, 740, lerp(1.0, 1.07, clamp((t - c) / max(0.01, d - c))))
            divine_peace_bg(ctx, tq)
            parashuram_hero(ctx, 540, 740 + 800 * 1.70, 1.70, tq, mood="hope", pose="namaste", joints=NAMASTE)
        ctx.restore()
        pc.label(ctx, 540, 220, ["DHANUSH", "NEECHE!"], clamp(t / 0.4), red=("NEECHE!",))
        pc.tear_in(ctx, t, col="#182848", seed=26)
        pc.grain(ctx)


class End(Cued):
    def beats(self, d):
        return {"c": self.cue("BADA", d * 0.46)}

    def events(self, d):
        return [(0.15, "ghanti")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        u = clamp(t / max(0.01, d))
        ctx.save()
        pc.cam(ctx, 540, 860, lerp(1.06, 0.98, u))
        divine_peace_bg(ctx, tq)
        pc.piece(ctx, lambda: bhishma_hero(ctx, 340, FG, 0.94, tq, mood="calm", pose="namaste"),
                 340, FG, tq, seed=15, bbox=(120, 520, 440, 1180))
        pc.piece(ctx, lambda: parashuram_hero(ctx, 740, FG, 0.94, tq, mood="calm", pose="namaste", flip=True),
                 740, FG, tq, seed=16, bbox=(460, 440, 540, 1260))
        ctx.restore()
        pc.bits(ctx, tq, n=18, seed=16, cols=("#FFD54F", "#A8E6CF"), fall=70)
        pc.label(ctx, 540, 230, ["AAGYA", "YA", "VACHAN?"], clamp(t / 0.4), red=("VACHAN?",))
        pc.tear_in(ctx, t, col="#182848", seed=27)
        pc.grain(ctx)


SCENE_CLASSES = {
    "hook": Hook,
    "amba": Amba,
    "aagya": Aagya,
    "rath": Rath,
    "baan": Baan,
    "ghaat": Ghaat,
    "astra": Astra,
    "twist": Twist,
    "end": End,
}

UPLOAD = {
    "titles": [
        "Bhishma vs Parashuram: 23 Din Ka Yuddha Kaise Ruka #shorts",
        "Jab Guru Parashuram Aur Bhishma 23 Din Tak Lade #shorts",
        "Bhishma Pratigya Ya Guru Aagya: Kaun Jeeta? #shorts",
    ],
    "thumb_text": "GURU VS SHISHYA",
    "queries": ["bhishma vs parashuram", "23 din ka yuddha", "bhishma parashuram"],
    "description": (
        "Bhishma vs Parashuram: jab Guru aur Shishya ke beech 23 din ka yuddha hua, tab Praswapastra ke baad bhi "
        "Bhishma ne maryada nahi chhodi. Mahabharat Udyog Parva ka yeh prasang vachan aur guru bhakti ki misaal hai.\n\n"
        "Aapki nazar mein bada kaun — guru ki aagya ya apna vachan? Comment mein likhein.\n\n"
        "Srot: Mahabharata Udyog Parva (Ambopakhyan, Adhyay 178-186); Adi Parva (Adhyay 100)."
    ),
    "tags": [
        "bhishma vs parashuram", "mahabharat", "bhishma pratigya", "parashuram",
        "divya rahasya", "sanatan dharma", "mahabharat shorts", "shorts",
    ],
    "hashtags": ["#Shorts", "#Mahabharat", "#Bhishma"],
    "pinned_comment": "Aapki nazar mein bada kaun — GURU KI AAGYA ya APNA VACHAN? Neeche likhiye!",
}


def thumbnail(ctx):
    tq = pc.step(0.4)
    ctx.save()
    pc.cam(ctx, 540, 880, 1.32)
    kurukshetra_war_bg(ctx, tq)
    rays(ctx, 540, 820, tq, 0.50)
    pc.piece(ctx, lambda: bhishma_hero(ctx, 390, FG, 0.94, tq, mood="firm", pose="bow"),
             390, FG, tq, seed=21, bbox=(150, 500, 440, 1200))
    pc.piece(ctx, lambda: parashuram_hero(ctx, 730, FG, 0.96, tq, mood="firm", pose="raise", flip=True),
             730, FG, tq, seed=22, bbox=(420, 380, 600, 1320))
    ctx.restore()
    pc.label(ctx, 540, 185, ["GURU", "VS", "SHISHYA"], 1.0, red=("SHISHYA",), size=82)
    pc.grain(ctx)


if __name__ == "__main__":
    run(sys.argv[1:])
