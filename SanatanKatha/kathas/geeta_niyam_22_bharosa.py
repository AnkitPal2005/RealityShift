"""28 Din, 28 Geeta Niyam - Day 22: Bhagwan Par Bharosa Rakhne Ka Phal (~57 s, 8 scenes). PAPER CUT-OUT, sigma story.

Slot: Wed 23 Dec 2026 (Divya Rahasya Geeta Niyam). Day 21 ended with "kal ka geeta niyam, bhagwan par bharosa rakhne
ka phal" - this episode answers it with the Puri parampara katha of Gita 9.22 ("yogakshemam vahamyaham").

Rebuilt 23 Dec 2026 in the Angad Short's look (user: "same as angad vali"): paper cut-out pieces (core/papercut.py),
big murti-standard characters with their own heads (no clones), camera on every shot, no bottom subtitles, FULL_BLEED,
~60 s full story with a twist. The earlier 25 s Rohan version is replaced.

  1. hook   - Close-up: red ink slashes one word in an open Gita, three strokes; cut to the same three red marks on
              a calm young Krishna's shoulder
  2. puri   - Puri at dawn (Jagannath shikhar, the sea): Pandit Arjun Mishra writes his teeka in a bare hut; empty matka
  3. shlok  - The page glows gold: YOGAKSHEMAM VAHAAMYAHAM, Shri Krishna rises in rays behind the book
  4. shak   - Pandit frowns and cuts the word three times (red pulse); he walks out with a begging bowl, people turn away
  5. patni  - His wife alone with empty pots; calm, she lights a diya: "jisne vachan diya hai, wahi nibhaayega"
  6. bojh   - Two boys (Krishna, Balram) bring heavy sacks of grain; push in on three red marks on the dark boy
  7. sach   - The pandit returns, opens the Gita: the same three lines glow; he falls to his knees in tears
  8. phal   - Golden courtyard: Krishna and Balram bless the couple; the question; the next-episode tease; loops to 1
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
from core.engine import circle, ease_in_out, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, smooth, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "28 DIN 28 GEETA NIYAM DAY 22 BHAGWAN PAR BHAROSA RAKHNE KA PHAL"
OUTPUTS = {"edge": "geeta_niyam_22_bharosa_short.mp4", "files": "geeta_niyam_22_bharosa_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 76
MUSIC_SEED = 2223
MUSIC_VOLUME = 0.13          # the user adds their own music on the phone: keep the bed modest
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles (user, 22 Dec 2026): torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 9.22: 'ananyash chintayanto mam ye janah paryupasate, tesham nityabhiyuktanam yogakshemam "
    "vahamyaham' - for those who worship Me with undivided devotion, I carry what they lack and preserve what they have.",
    "Parampara katha of Pandit Arjun Mishra of Puri (popular in Odia and Gaudiya Vaishnava tradition, retold in many "
    "Bhagavatam/Gita lectures): doubting the word 'vahami' (I carry), he struck it out; that day two boys brought "
    "grain to his home, and the dark boy bore three marks, which matched the strokes in his book. A devotional "
    "tradition, not part of the Gita text itself.",
    "Bhagavad Gita 18.66 (ma shuchah - do not grieve; take refuge in Me).",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Close-up: red ink cuts one word in an open Gita, three strokes; cut to the same marks on young Krishna",
     "vo": [("punch", [("एक पंडित ने गीता के एक शब्द को,", "EK PANDIT NE GEETA KE EK SHABD KO,"),
                       ("लाल स्याही से काट दिया।", "LAAL SYAAHI SE KAAT DIYA."),
                       ("अगले दिन... वही लकीरें,", "AGLE DIN... WAHI LAKEEREN,"),
                       ("भगवान के शरीर पर थीं।", "BHAGWAN KE SHAREER PAR THEEN.")], 0.10)]},
    {"key": "puri", "text": "", "visual": "Puri at dawn, Jagannath shikhar and sea; the pandit writes in a bare hut; empty matka",
     "vo": [("tell", [("पुरी के पंडित अर्जुन मिश्र,", "PURI KE PANDIT ARJUN MISHRA,"),
                      ("गीता पर टीका लिख रहे थे।", "GEETA PAR TEEKA LIKH RAHE THE."),
                      ("पर घर में,", "PAR GHAR MEIN,"),
                      ("अन्न का एक दाना नहीं था।", "ANN KA EK DAANA NAHI THA.")], 0.08)]},
    {"key": "shlok", "text": "", "visual": "The page glows gold, YOGAKSHEMAM VAHAAMYAHAM; Shri Krishna rises in rays behind the book",
     "vo": [("awe", [("तभी आया वो श्लोक—", "TABHI AAYA WO SHLOK—"),
                     ("योगक्षेमं वहाम्यहम्।", "YOGAKSHEMAM VAHAAMYAHAM."),
                     ("जो मुझ पर अनन्य भरोसा रखे,", "JO MUJH PAR ANANYA BHAROSA RAKHE,"),
                     ("उसका बोझ मैं खुद उठाता हूँ।", "USKA BOJH MAIN KHUD UTHAATA HOON.")], 0.08)]},
    {"key": "shak", "text": "", "visual": "Pandit frowns, cuts the word three times; walks out with a begging bowl, people turn away",
     "vo": [("build", [("पंडित को शक हुआ—", "PANDIT KO SHAK HUA—"),
                       ("भगवान खुद बोझ उठाएंगे?", "BHAGWAN KHUD BOJH UTHAAYENGE?"),
                       ("उन्होंने वो शब्द काट दिया,", "UNHONE WO SHABD KAAT DIYA,"),
                       ("और भिक्षा मांगने निकल गए।", "AUR BHIKSHA MAANGNE NIKAL GAYE.")], 0.08)]},
    {"key": "patni", "text": "", "visual": "His wife alone with empty pots; calm, she lights a diya",
     "vo": [("low", [("घर में खाली बर्तन,", "GHAR MEIN KHAALI BARTAN,"),
                     ("पर पत्नी शांत रही।", "PAR PATNI SHAANT RAHI."),
                     ("दीया जलाकर बोली—", "DIYA JALAAKAR BOLI—"),
                     ("जिसने वचन दिया है, वही निभाएगा।", "JISNE VACHAN DIYA HAI, WAHI NIBHAAYEGA.")], 0.08)]},
    {"key": "bojh", "text": "", "visual": "Two boys bring heavy sacks of grain; push in on three red marks on the dark boy",
     "vo": [("fast", [("दोपहर में दो बालक आए,", "DOPAHAR MEIN DO BAALAK AAYE,"),
                      ("अनाज की भारी बोरियां लेकर।", "ANAAJ KI BHAARI BORIYAAN LEKAR."),
                      ("बोले— पंडित जी ने भेजा है।", "BOLE— PANDIT JI NE BHEJA HAI.")], 0.08),
            ("low", [("सांवले बालक के शरीर पर,", "SAANWLE BAALAK KE SHAREER PAR,"),
                     ("तीन लाल निशान थे।", "TEEN LAAL NISHAAN THE."),
                     ("मुस्कुराकर बोला— ये पंडित जी ने दिए हैं।", "MUSKURAAKAR BOLA— YE PANDIT JI NE DIYE HAIN.")], 0.10)]},
    {"key": "sach", "text": "", "visual": "The pandit returns, opens the Gita: the same three lines glow; he kneels in tears",
     "vo": [("whisper", [("पंडित लौटे, गीता खोली...", "PANDIT LAUTE, GEETA KHOLI..."),
                         ("वही तीन लाल लकीरें।", "WAHI TEEN LAAL LAKEEREN.")], 0.10),
            ("punch", [("आंखें भर आईं—", "AANKHEN BHAR AAYIN—"),
                       ("भगवान ने अपना वचन,", "BHAGWAN NE APNA VACHAN,"),
                       ("अपने शरीर पर उठाया था।", "APNE SHAREER PAR UTHAAYA THA.")], 0.10)]},
    {"key": "phal", "text": "", "visual": "Golden courtyard: Krishna and Balram bless the couple; question; next-episode tease; loop",
     "vo": [("warm", [("भरोसे का फल यही है—", "BHAROSE KA PHAL YAHI HAI—"),
                      ("तुम्हारा बोझ, वो खुद उठाता है।", "TUMHAARA BOJH, WO KHUD UTHAATA HAI.")], 0.08),
            ("ask", [("आपका सबसे भारी बोझ क्या है?", "AAPKA SABSE BHAARI BOJH KYA HAI?"),
                     ("नीचे बताइए।", "NEECHE BATAAIYE."),
                     ("कल का गीता नियम— अकेलेपन से बाहर कैसे निकलें।", "KAL KA GEETA NIYAM— AKELEPAN SE BAAHAR KAISE NIKLEN.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"GEETA": GOLD_A, "KAAT": hexc("#FF8A80"), "LAKEEREN": hexc("#FF8A80"), "BHAGWAN": hexc("#82C4FF"),
                 "BOJH": GOLD_A, "BHAROSA": GOLD_A, "VACHAN": GOLD_A, "NISHAAN": hexc("#FF8A80"), "KRISHNA": hexc("#82C4FF")})

# ============================================================ framing (same standard as the Bhishma / Angad Shorts)
FG = 1660          # feet of foreground figures; the face + chest sit above y ~1220 at s >= 0.9
INK_RED = hexc("#D8141E")


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast: own heads + colours in the murti/parivar kit
PANDIT_SKIN = (hexc("#ECBC90"), hexc("#C48656"), hexc("#6E4024"))
PANDIT_ROBE = (hexc("#FFF8E6"), hexc("#EADBB8"), hexc("#9A8456"))
PANDITAIN_SKIN = (hexc("#F0C29A"), hexc("#CC8E64"), hexc("#764428"))
PANDITAIN_SARI = (hexc("#FFC94E"), hexc("#E08A1C"), hexc("#7A3E06"))
PANDITAIN_BLOUSE = (hexc("#D8505A"), hexc("#9A1E2E"), hexc("#46080E"))
BALRAM_SKIN = (hexc("#FCE6D0"), hexc("#E2B896"), hexc("#94684A"))
BALRAM_ROBE = (hexc("#A6CCF6"), hexc("#3E78C8"), hexc("#143068"))
NAGAR_SKINS = ((hexc("#D89C6E"), hexc("#A4663C"), hexc("#4E2A12")),
               (hexc("#E4AE80"), hexc("#B47648"), hexc("#5A3218")))
NAGAR_ROBES = ((hexc("#E8D8A8"), hexc("#B89A5A"), hexc("#5A4418")),
               (hexc("#C8E0B0"), hexc("#6E9A4A"), hexc("#28441A")))


def head_pandit(ctx, t):
    """Puri pandit: shaven head with a shikha knot, Vaishnava urdhva-pundra tilak, grey stubble moustache."""
    light, base, dark = PANDIT_SKIN
    form(ctx, [(-48, -8), (-52, -40), (-36, -72), (0, -86), (36, -72), (52, -40), (48, -8), (40, -26), (24, -44), (0, -50), (-24, -44), (-40, -26)],
         mix(base, light, 0.65), mix(base, dark, 0.2), (-40, -80), (44, -20), k=0.15, w=1.0,
         blobs=[(-18, -66, 22, 12, light, 0.6)])
    for k in range(-5, 6):                                   # grey stubble at the sides
        circle(ctx, -46 + abs(k) * 0.3, -6 + k * 4, 1.2, hexc("#8A8A90"), 0.5)
        circle(ctx, 46 - abs(k) * 0.3, -6 + k * 4, 1.2, hexc("#8A8A90"), 0.5)
    form(ctx, [(-8, -84), (-12, -100), (0, -108), (12, -100), (8, -84)], hexc("#3A3034"), hexc("#0E0A0C"), (-10, -104), (10, -84), w=0.8)
    ctx.move_to(4, -104)
    ctx.curve_to(26, -116, 44, -104, 50, -86)               # the tied shikha falling back
    stroke(ctx, hexc("#1E1618"), 4)
    for d in (-1, 1):                                        # urdhva pundra: two white lines + red centre
        line(ctx, [(d * 9, -18), (d * 12, -54)], hexc("#FFF6E8"), 3.4)
    line(ctx, [(-9, -18), (9, -18)], hexc("#FFF6E8"), 3.0)
    line(ctx, [(0, -22), (0, -50)], hexc("#D81E24"), 3.2)
    for d in (-1, 1):
        form(ctx, [(0, 25), (d * 12, 24), (d * 26, 31), (d * 22, 34), (d * 9, 31), (0, 30)], hexc("#B8B4B0"), hexc("#6A6460"),
             (0, 24), (0, 36), w=0.6)


def head_balram(ctx, t):
    """Balram: fair, dark curls, plain golden mukut with a blue stone, round gold kundal."""
    m.fringe(ctx, hexc("#3A2A24"), hexc("#120A08"))
    for d in (-1, 1):
        ctx.new_sub_path()
        ctx.arc(d * 50, 36, 9, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
    mukut(ctx, h=98, stone="#2E7EDC")


def head_pagdi(ctx, t):
    """Townsman: rust pagdi and a thick moustache."""
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14, 22), (d * 30, 28), (d * 36, 22), (d * 32, 34), (d * 14, 33), (0, 31)],
             hexc("#3A2A24"), hexc("#120A08"), (0, 20), (0, 36), k=0.12, w=0.8)
    form(ctx, [(-56, -20), (-58, -60), (-36, -92), (0, -100), (36, -92), (58, -60), (56, -20), (30, -34), (0, -38), (-30, -34)],
         hexc("#E87A4A"), hexc("#8A2E12"), (-50, -90), (50, -20), k=0.15, w=1.4)
    for k in range(4):
        ctx.move_to(-54, -30 - 16 * k)
        ctx.curve_to(-20, -50 - 14 * k, 20, -54 - 12 * k, 54, -34 - 16 * k)
        stroke(ctx, hexc("#7A2410"), 2.2, 0.6)


p.CAST.update({
    "pandit": (PANDIT_SKIN, p.SARI, p.BLOUSE),
    "panditain": (PANDITAIN_SKIN, PANDITAIN_SARI, PANDITAIN_BLOUSE),
    "balram": (BALRAM_SKIN, p.SARI, p.BLOUSE),
    "nagar0": (NAGAR_SKINS[0], p.SARI, p.BLOUSE),
    "nagar1": (NAGAR_SKINS[1], p.SARI, p.BLOUSE),
})
p.WOMEN.add("panditain")
p.HEADS.update({"pandit": head_pandit, "balram": head_balram, "nagar0": head_pagdi})

WRITE = ((-126, -570), (-110, -464), (150, -560), (230, -470))      # kneeling, right hand forward on the page
DOUBT = ((-126, -570), (-110, -464), (120, -600), (40, -720))       # hand to the chin
CUT = ((-126, -570), (-110, -464), (176, -620), (280, -560))        # arm flung out with the kalam
BOWL = ((-110, -560), (-40, -520), (110, -560), (40, -520))         # both hands low in front, holding the bowl
NO = ((-126, -570), (-110, -464), (150, -640), (220, -760))         # palm up: "nothing to give"
CARRY = ((-122, -600), (-64, -540), (122, -600), (64, -540))        # both arms round a sack at the chest
BLESS = ((-126, -570), (-110, -464), (132, -620), (150, -748))      # right hand raised, palm open
CRY = ((-120, -600), (-46, -760), (120, -600), (46, -760))          # both hands to the face


def pandit(ctx, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), down=False, flip=False, front=None, feet=FG, **kw):
    purush(ctx, x, feet, s, t, "pandit", mood=mood, robe=PANDIT_ROBE, border=hexc("#E0762A"), joints=joints, kinds=kinds,
           down=down, flip=flip, front=front, **kw)


def panditain(ctx, x, s, t, mood="calm", pose="stand", flip=False, joints=None, kinds=("relaxed", "relaxed"), front=None, sit=False, **kw):
    p.maa(ctx, x, FG + (m.SIT * s if sit else 0), s, t, pose=pose, mood=mood, flip=flip, who="panditain", joints=joints,
          kinds=kinds, front=front, sit=sit, **kw)


def balram(ctx, x, s, t, mood="smile", joints=None, kinds=("relaxed", "relaxed"), flip=False, front=None):
    purush(ctx, x, FG, s, t, "balram", mood=mood, robe=BALRAM_ROBE, border=GOLD_L, joints=joints, kinds=kinds, flip=flip, front=front)


def nagar(ctx, i, x, s, t, mood="calm", joints=None, kinds=("relaxed", "relaxed"), flip=False):
    purush(ctx, x, FG, s, t, f"nagar{i}", mood=mood, robe=NAGAR_ROBES[i], border=hexc("#5A3A1A"), joints=joints, kinds=kinds, flip=flip)


def marks(ctx, u=1.0):
    """The three red strokes, drawn across Krishna's right shoulder and chest (his local coordinates)."""
    for k in range(3):
        q = clamp(u * 3 - k)
        if q <= 0:
            continue
        x0, y0 = 14 + 6 * k, -690 + 30 * k                  # stays inside the chest/shoulder (torso half-width ~80)
        x1, y1 = lerp(x0, x0 + 58, q), lerp(y0, y0 + 22, q)
        line(ctx, [(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 3), (x1, y1)], hexc("#7A0A10"), 8)
        line(ctx, [(x0, y0 - 0.8), ((x0 + x1) / 2, (y0 + y1) / 2 - 3.8), (x1, y1 - 0.8)], INK_RED, 4.6)


def krishna_boy(ctx, x, s, t, joints=None, kinds=("relaxed", "relaxed"), front=None, mark=0.0, look=0.0, halo=0.0, flip=False, pose="stand"):
    """Shri Krishna as the dark boy (murti rig, small scale). mark 0..1 draws the three red strokes on him."""
    def front_all(c):
        if front:
            front(c)
        if mark > 0:
            marks(c, mark)
    m.krishna(ctx, x, FG, s, t, pose=pose, joints=joints, kinds=kinds, front=front_all, look=look, halo=halo, flip=flip)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    """A cut-out figure: clip box sized from the rig (feet at y=0, crown ~-1010), so masks stay cheap."""
    w = 300 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1080 * s, 2 * w, 1080 * s + 30))


# ============================================================ props
def _paper(ctx, draw, dx=8, dy=10, shadow=0.45):
    """Draw a path-building fn as paper: dark lift shadow, then the fill/stroke fn."""
    ctx.save()
    ctx.translate(dx, dy)
    draw(True)
    ctx.restore()
    draw(False)


def gita_book(ctx, x, y, s, t, cuts=0.0, gold=0.0, verse=False):
    """Open Gita on a wooden rehal. (x, y) = spine centre at the top of the stand. cuts 0..3 draws the red strokes
    across the one highlighted word; gold 0..1 makes the page glow; verse writes the Roman verse line."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for d in (-1, 1):                                        # the X-shaped rehal
        form(ctx, [(d * -230, 150), (d * -200, 170), (d * 230, -20), (d * 200, -40)], hexc("#A0642E"), hexc("#4A2610"),
             (-200, -40), (200, 170), k=0.05, w=1.2)
    if gold > 0:
        glow(ctx, 0, -40, 420, GOLD_A, 0.55 * gold)
    for d in (-1, 1):                                        # pages (paper with a lift)
        pts = [(0, 10), (d * 40, -6), (d * 300, -26), (d * 312, -232), (d * 40, -212), (0, -196)]
        ctx.save()
        ctx.translate(8, 12)
        smooth(ctx, pts, k=0.12)
        ctx.set_source_rgba(0.05, 0.02, 0.01, 0.45)
        ctx.fill()
        ctx.restore()
        page = mix(hexc("#F6E8C4"), hexc("#FFF4C8"), gold)
        form(ctx, pts, page, mix(page, hexc("#B08A4A"), 0.35), (0, -200), (d * 312, 0), k=0.12, w=1.4)
        r = random.Random(4 + d)
        for row in range(8):                                 # lines of text as ink squiggles
            yy = -190 + 22 * row + 4
            xa, xb = d * 56, d * 290
            xx = xa
            while (xx - xb) * d < 0:
                wl = r.uniform(20, 46) * d
                ctx.move_to(xx, yy)
                ctx.curve_to(xx + wl * 0.3, yy - 3, xx + wl * 0.6, yy + 3, xx + wl, yy)
                stroke(ctx, hexc("#5A3A20"), 2.4, 0.75)
                xx += wl + 10 * d
    # the word: highlighted block on the right page, row 5
    wx0, wx1, wy = 120, 250, -190 + 22 * 5 + 4
    rgba(ctx, (*GOLD_A[:3], 0.35 + 0.5 * gold))
    ctx.rectangle(wx0 - 6, wy - 13, wx1 - wx0 + 12, 24)
    ctx.fill()
    for k in range(3):
        q = clamp(cuts - k)
        if q <= 0:
            continue
        x0, y0 = wx0 - 10, wy - 12 + 9 * k
        x1, y1 = lerp(x0, wx1 + 12, q), lerp(y0, y0 + 6 - 3 * k, q)
        line(ctx, [(x0, y0), (x1, y1)], hexc("#7A0A10"), 6.5)
        line(ctx, [(x0, y0 - 0.6), (x1, y1 - 0.6)], INK_RED, 4.2)
    if verse:
        text(ctx, "YOGAKSHEMAM VAHAAMYAHAM", 0, -248, 34, GOLD_L if gold > 0.3 else hexc("#5A3A20"), font=CAPTION_FONT, bold=False,
             stroke=(0.2, 0.1, 0.02), stroke_w=5)
        text(ctx, "GEETA 9.22", 0, -292, 24, hexc("#FFF2D0"), font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=4)
    ctx.restore()


def kalam(ctx, x, y, ang, s=1.0):
    """Reed pen with a red-ink tip."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    form(ctx, [(0, 0), (8, -10), (150, -16), (154, -8), (150, 0), (8, 4)], hexc("#E8C88A"), hexc("#8A6A3A"), (0, -16), (150, 4), k=0.05, w=1.0)
    form(ctx, [(0, 0), (-18, -2), (8, -10)], INK_RED, hexc("#6A0A0E"), (-18, -10), (8, 0), k=0.0, w=0.6)
    ctx.restore()


def sack(ctx, x, y, s=1.0, tilt=0.0, open_=False):
    """Jute sack of grain, bottom centre at (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt)
    ctx.scale(s, s)
    pts = [(-86, 0), (-100, -80), (-88, -170), (-46, -214), (-24, -236), (24, -236), (46, -214), (88, -170), (100, -80), (86, 0)]
    form(ctx, pts, hexc("#E0BC7A"), hexc("#8A6430"), (-90, -220), (90, 0), k=0.14, w=1.8,
         blobs=[(-40, -130, 40, 60, hexc("#F4D9A0"), 0.6), (60, -60, 30, 60, hexc("#6A4A20"), 0.5)])
    for k in range(6):                                       # jute weave
        ctx.move_to(-90, -30 - 32 * k)
        ctx.curve_to(-30, -24 - 32 * k, 30, -24 - 32 * k, 90, -30 - 32 * k)
        stroke(ctx, hexc("#9A7238"), 1.6, 0.45)
    line(ctx, [(-30, -232), (30, -232)], hexc("#6A3A10"), 9)
    if open_:
        for k in range(18):
            circle(ctx, -24 + (k * 13) % 48, -240 - (k % 4) * 7, 5, hexc("#F6D46A"))
    else:
        form(ctx, [(-20, -236), (-34, -268), (0, -256), (34, -268), (20, -236)], hexc("#E0BC7A"), hexc("#8A6430"), (-30, -268), (30, -236), w=1.2)
    ctx.restore()


def grain_heap(ctx, x, y, s=1.0, u=1.0):
    if u <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * u)
    form(ctx, [(-200, 0), (-120, -60), (0, -110), (120, -60), (200, 0)], hexc("#F6D46A"), hexc("#B88A20"), (0, -110), (0, 0), k=0.2, w=1.2)
    r = random.Random(5)
    for _ in range(70):
        gx = r.uniform(-180, 180)
        gy = -r.uniform(0, 100 * (1 - abs(gx) / 200))
        circle(ctx, gx, gy, 3.2, hexc("#FFF0B0"), 0.8)
    ctx.restore()


def matka(ctx, x, y, s=1.0, tip=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tip)
    ctx.scale(s, s)
    form(ctx, [(-40, 0), (-92, -50), (-96, -110), (-60, -160), (-34, -170), (-38, -194), (38, -194), (34, -170), (60, -160), (96, -110), (92, -50), (40, 0)],
         hexc("#D8784A"), hexc("#6A2A12"), (-80, -170), (80, 0), k=0.18, w=1.6, blobs=[(-40, -110, 26, 40, hexc("#F4A070"), 0.6)])
    for k in range(3):
        ctx.move_to(-90, -96 + 12 * k)
        ctx.curve_to(-30, -86 + 12 * k, 30, -86 + 12 * k, 90, -96 + 12 * k)
        stroke(ctx, hexc("#FFF0D0"), 2.2, 0.55)
    soft(ctx, 0, -190, 30, 8, hexc("#1A0A04"), 1.0)          # empty: dark mouth
    ctx.restore()


def bowl(ctx, x=0, y=-500, s=1.0):
    """Brass begging bowl, held at (x, y) in the figure's coordinates."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-70, -10), (70, -10), (52, 34), (0, 46), (-52, 34)], GOLD_L, GOLD_D, (0, -10), (0, 46), k=0.2, w=1.4,
         blobs=[(-30, 6, 20, 10, (1, 1, 1), 0.5)])
    ctx.save()
    ctx.scale(1, 0.25)
    ctx.arc(0, -40, 70, 0, math.tau)
    rgba(ctx, hexc("#5A3A10"))
    ctx.fill()
    ctx.restore()
    ctx.restore()


# ============================================================ paper worlds
def puri_town(ctx, tq, warm=0.0, street=True):
    """Puri at dawn: the Jagannath shikhar with Nila Chakra and flag, the sea on the far side, paper rooftops."""
    sky = tuple(mix(hexc(a), hexc(b), warm) for a, b in zip(("#F6C886", "#F0A062", "#C8644E", "#6A3A5A"),
                                                           ("#FFE6A8", "#FFC874", "#F4A050", "#C8703E")))
    pc.paper_sky(ctx, sky[::-1], seed=61, top=120, span=900)
    glow(ctx, 260, 560, 300, hexc("#FFD27A"), 0.45)
    pc.disc(ctx, 260, 560, 84, "#FFE08A")
    for k, (y, c) in enumerate(((900, "#3E6E9A"), (950, "#4A82AE"))):              # the sea
        pc.torn_layer(ctx, y + 5 * math.sin(tq * 2 + k), hexc(c), seed=62 + k + int(tq * 4) % 3, amp=8, wave=0.02, jag=3, shadow=0.2)
    # the shikhar
    X, B = 760, 1060

    def temple(shadow):
        ctx.move_to(X - 120, B)
        ctx.line_to(X - 120, B - 120)
        ctx.curve_to(X - 118, B - 360, X - 80, B - 520, X - 46, B - 600)
        ctx.line_to(X + 46, B - 600)
        ctx.curve_to(X + 80, B - 520, X + 118, B - 360, X + 120, B - 120)
        ctx.line_to(X + 120, B)
        ctx.close_path()
        if shadow:
            ctx.set_source_rgba(0.05, 0.02, 0.02, 0.45)
        else:
            ctx.set_source_rgb(*hexc("#E8D6B8"))
        ctx.fill()

    _paper(ctx, temple)
    for k in range(9):                                       # horizontal bhumi bands
        y = B - 140 - 50 * k
        wv = 120 - 8 * k
        line(ctx, [(X - wv, y), (X + wv, y)], hexc("#B89A70"), 3, 0.6)
    ctx.save()
    ctx.translate(X, B - 616)
    ctx.scale(1, 0.4)
    ctx.arc(0, 0, 66, 0, math.tau)
    ctx.restore()
    rgba(ctx, hexc("#D8C2A0"))
    ctx.fill()
    line(ctx, [(X, B - 640), (X, B - 760)], hexc("#7A6040"), 4)
    ctx.new_sub_path()
    ctx.arc(X, B - 690, 26, 0, math.tau)                     # Nila Chakra
    stroke(ctx, hexc("#4A7AB0"), 6)
    for j in range(8):
        an = j * math.tau / 8
        line(ctx, [(X, B - 690), (X + 24 * math.cos(an), B - 690 + 24 * math.sin(an))], hexc("#4A7AB0"), 2.4)
    fl = 10 * math.sin(tq * 5)
    ctx.move_to(X, B - 760)
    ctx.curve_to(X + 60, B - 770 + fl, X + 110, B - 750 - fl, X + 150, B - 760 + fl)
    ctx.line_to(X + 120, B - 730)
    ctx.curve_to(X + 80, B - 735 - fl, X + 40, B - 720 + fl, X, B - 726)
    ctx.close_path()
    rgba(ctx, hexc("#E8302A"))
    ctx.fill()
    r = random.Random(14)                                    # rooftops
    for i in range(9):
        x = -40 + i * 140 + r.uniform(-20, 20)
        h = r.uniform(120, 210)

        def hut(shadow, x=x, h=h):
            ctx.move_to(x - 80, 1240)
            ctx.line_to(x - 80, 1240 - h)
            ctx.line_to(x, 1240 - h - 70)
            ctx.line_to(x + 80, 1240 - h)
            ctx.line_to(x + 80, 1240)
            ctx.close_path()
            if shadow:
                ctx.set_source_rgba(0.05, 0.02, 0.02, 0.4)
            else:
                ctx.set_source_rgb(*mix(hexc("#C8885A"), hexc("#8A5A3A"), (i % 3) / 3))
            ctx.fill()
        _paper(ctx, hut)
    if street:
        pc.torn_layer(ctx, 1240, hexc("#C89A62"), seed=66, amp=12, jag=4, shadow=0.35)
        pc.torn_layer(ctx, 1580, hexc("#A87A48"), seed=67, amp=10, jag=5, shadow=0.35)


def hut_inside(ctx, tq, dark=0.0, door=1.0):
    """Bare mud-wall room: lit doorway, alpana border, a low shelf with an empty matka."""
    wall = mix(hexc("#D8A068"), hexc("#4A2C1E"), dark)
    ctx.set_source_rgb(*wall)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(23)
    for _ in range(40):                                      # mud texture
        circle(ctx, r.uniform(-100, W + 100), r.uniform(0, 1500), r.uniform(20, 70), mix(wall, hexc("#2A1408"), 0.15), 0.25)

    def doorway(shadow):
        ctx.move_to(780, 1500)
        ctx.line_to(780, 700)
        ctx.curve_to(780, 600, 1000, 600, 1000, 700)
        ctx.line_to(1000, 1500)
        ctx.close_path()
        if shadow:
            ctx.set_source_rgba(0.05, 0.02, 0.01, 0.45)
        else:
            ctx.set_source_rgb(*mix(hexc("#3A2010"), hexc("#FFE6A0"), door * (1 - 0.6 * dark)))
        ctx.fill()
    _paper(ctx, doorway, dx=-8)
    if door > 0:
        glow(ctx, 890, 1000, 360, hexc("#FFE6A0"), 0.35 * door * (1 - dark))
    for x in (60, 360):                                      # small window with bars
        ctx.rectangle(x, 520, 160, 200)
        ctx.set_source_rgb(*mix(hexc("#7AA8D8"), hexc("#141C34"), dark))
        ctx.fill()
        for k in range(4):
            line(ctx, [(x + 32 * (k + 1), 520), (x + 32 * (k + 1), 720)], hexc("#5A3418"), 7)
    for k in range(22):                                      # alpana border (white rice paste)
        xx = k * 54
        circle(ctx, xx, 1250, 10, hexc("#FFF6E8"), 0.8)
        ctx.move_to(xx - 18, 1270)
        ctx.curve_to(xx - 6, 1290, xx + 6, 1290, xx + 18, 1270)
        stroke(ctx, hexc("#FFF6E8"), 3, 0.7)
    pc.torn_layer(ctx, 1300, mix(hexc("#9A6A40"), hexc("#2A180E"), dark), seed=71, amp=8, jag=4, shadow=0.4)
    pc.torn_layer(ctx, 1600, mix(hexc("#86582E"), hexc("#20120A"), dark), seed=72, amp=10, jag=5, shadow=0.4)


def golden(ctx, tq, a=1.0):
    pc.paper_sky(ctx, (hexc("#3A1A08"), hexc("#8A4A14"), hexc("#E09A3A"), hexc("#FFE08A")), seed=81, top=100, span=1100)
    pc.rays(ctx, 540, 640, 22, 1700, "#E8B04A", "#F3CD72", rot=tq * 0.12, a=0.35 * a)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: extreme close on one gold-highlighted word of the open Gita; the red kalam cuts it three times on KAAT.
    On BHAGWAN, whip to the young Krishna: the same three red lines on his shoulder, his face calm."""

    def beats(self, d):
        return {"k": self.cue("KAAT", d * 0.30), "w": self.cue("WAHI", d * 0.55), "b": self.cue("BHAGWAN", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["k"], "whoosh"), (b["k"] + 0.25, "thud"), (b["w"], "shimmer"), (b["b"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["b"]:
            cuts = 3 * _ease((tq - b["k"]) / 0.7)
            z = lerp(2.4, 2.0, clamp(tq / max(b["b"], 0.1)))
            sx, sy = pc.shake(tq, b["k"] + 0.25, amp=14)
            ctx.save()
            ctx.translate(sx, sy)
            hut_inside(ctx, tq, dark=0.55, door=0.3)
            pc.cam(ctx, 540 + 185 * 0.9, 860 - 82 * 0.9, z, k=1.0)
            gita_book(ctx, 540, 860, 0.9, tq, cuts=cuts, gold=0.4)
            if 0 < cuts < 3:                                 # the pen riding the stroke
                k = int(cuts)
                q = cuts - k
                kalam(ctx, 540 + 0.9 * lerp(110, 262, q), 860 + 0.9 * (-82 + 9 * k), -0.5, s=0.9)
            ctx.restore()
            pc.pulse(ctx, (tq - b["k"] - 0.25) / 0.6, a=0.45)
            pc.label(ctx, 540, 330, ["EK", "SHABD", "KATA"], t - b["k"], red=("KATA",), size=96, seed=1)
            pc.label(ctx, 540, 470, ["AGLE", "DIN..."], t - b["w"], size=70, bg="#FFF2D0", seed=2)
        else:
            u = tq - b["b"]
            ks = 0.88
            ctx.save()
            pc.cam(ctx, 540 + 80 * ks, FG - 690 * ks, lerp(1.9, 1.6, clamp(u / 1.2)), k=1.0)
            golden(ctx, tq, a=0.7)
            glow(ctx, 540, head_y(ks) + 40, 300, GOLD_A, 0.3)
            piece(ctx, lambda: krishna_boy(ctx, 540, ks, tq, mark=1.0, look=-0.1), 540, tq, s=ks, wide=1.4, seed=3)
            ctx.restore()
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
            pc.label(ctx, 540, 330, ["WAHI", "LAKEEREN"], 1.0, red=("LAKEEREN",), size=96, seed=1)
            pc.label(ctx, 540, 470, ["BHAGWAN", "PAR!"], u, red=("BHAGWAN",), size=78, bg="#FFF2D0", seed=3)
        pc.grain(ctx)


class Puri(Cued):
    """Dawn over Puri (temple, sea) slides down into the hut: the pandit kneels writing; push to the empty matka."""

    def beats(self, d):
        return {"g": self.cue("GHAR", d * 0.55), "d": self.cue("DAANA", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "ghanti"), (b["g"], "whoosh"), (b["d"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["g"]:
            u = clamp(tq / max(b["g"], 0.1))
            ctx.save()
            pc.cam(ctx, 620, lerp(820, 1100, u), lerp(1.05, 1.15, u), k=0.0)
            puri_town(ctx, tq)
            pc.bits(ctx, tq, n=14, seed=5, cols=("#FFF2D0", "#F3CD72"), fall=-30, drift=30, size=(3, 7), a=0.7)
            piece(ctx, lambda: pandit(ctx, 300, 0.95, tq, mood="calm", joints=NAMASTE, kinds=(None, None)), 300, tq, s=0.95,
                  enter=0.0, side=-1, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JAGANNATH", "PURI"], t - 0.1, red=("PURI",), size=88, seed=4)
            pc.label(ctx, 540, 470, ["PANDIT", "ARJUN", "MISHRA"], t - 0.6, size=62, bg="#FFF2D0", seed=5)
        else:
            u = tq - b["g"]
            push = _ease((tq - b["d"]) / 0.6)
            ctx.save()
            pc.cam(ctx, lerp(560, 230, push), lerp(1180, 1360, push), lerp(1.0, 1.7, push), k=push)
            hut_inside(ctx, tq)
            matka(ctx, 230, 1460, 1.15, tip=0.02 * math.sin(tq * 3))
            matka(ctx, 120, 1480, 0.8, tip=-0.25)
            gita_book(ctx, 720, 1330, 0.55, tq)
            piece(ctx, lambda: pandit(ctx, 520, 1.0, tq, mood="calm", joints=WRITE, kinds=("relaxed", "fist"), down=True,
                                      front=lambda c: kalam(c, 250, -470, -0.6)), 520, tq, s=1.0, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["GHAR", "KHAALI"], u, red=("KHAALI",), size=92, seed=6)
            pc.label(ctx, 540, 470, ["1", "DAANA", "NAHI"], t - b["d"], red=("NAHI",), size=72, bg="#FFF2D0", seed=7)
            pc.tear_in(ctx, u)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Shlok(Cued):
    """The book in close-up turns gold; the verse rises on the page; Shri Krishna appears in rays behind it."""

    def beats(self, d):
        return {"y": self.cue("YOGAKSHEMAM", d * 0.20), "b": self.cue("BHAROSA", d * 0.55), "o": self.cue("BOJH", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["y"], "shimmer"), (b["o"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["y"]) / 0.6)
        rise = _ease((tq - b["b"] + 0.3) / 0.9)
        ctx.save()
        pc.cam(ctx, 540, lerp(1240, 1000, rise), lerp(1.35, 1.0, rise), k=1.0)
        golden(ctx, tq, a=g)
        glow(ctx, 540, head_y(1.05) + 60, 420, GOLD_A, 0.45 * rise)
        if rise > 0:
            piece(ctx, lambda: m.krishna(ctx, 540, FG, 1.05, tq, pose="bless", look=0.0, halo=rise), 540, tq, s=1.05, wide=1.5, seed=3,
                  a=rise)
        gita_book(ctx, 540, 1420, 1.05, tq, gold=g, verse=g > 0.05)
        pc.bits(ctx, tq, n=26, seed=9, cols=("#FFD86A", "#FFF2D0", "#F3CD72"), fall=-60, drift=30, size=(4, 9), a=g)
        ctx.restore()
        pc.label(ctx, 540, 330, ["GEETA", "9.22"], t - 0.15, red=("9.22",), size=96, seed=8)
        pc.label(ctx, 540, 470, ["BOJH", "MAIN", "UTHAATA", "HOON"], t - b["o"], red=("BOJH",), size=64, bg="#FFF2D0", seed=9)
        pc.tear_in(ctx, t, col="#3A1A08")
        pc.grain(ctx)


class Shak(Cued):
    """Close on the doubting pandit (hand to chin); on KAAT his arm flings out and the page gets three red strokes
    (inset close-up); on BHIKSHA he walks a Puri street with a bowl past two townsmen who turn him away."""

    def beats(self, d):
        return {"s": self.cue("SHAK", d * 0.10), "k": self.cue("KAAT", d * 0.55), "x": self.cue("BHIKSHA", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(b["s"], "thud"), (b["k"], "whoosh"), (b["k"] + 0.3, "boom"), (b["x"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["x"]:
            cut = tq >= b["k"]
            cuts = 3 * _ease((tq - b["k"] - 0.1) / 0.6)
            sx, sy = pc.shake(tq, b["k"] + 0.3, amp=16)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 470, head_y(1.0) + 130, lerp(1.45, 1.25, clamp(tq / max(b["x"], 0.1))), k=1.0)
            hut_inside(ctx, tq, dark=0.3 + 0.3 * clamp(tq / max(b["k"], 0.1)))
            gita_book(ctx, 780, 1330, 0.55, tq, cuts=cuts)
            piece(ctx, lambda: pandit(ctx, 470, 1.0, tq, mood="anger" if cut else "firm", joints=CUT if cut else DOUBT,
                                      kinds=("relaxed", "fist"), down=True,
                                      front=(lambda c: kalam(c, 280, -560, -0.3)) if cut else None), 470, tq, s=1.0, seed=1)
            ctx.restore()
            if cut:                                          # inset: the page in close-up, three red strokes
                ctx.save()
                ctx.rectangle(80, 1250, 920, 420)
                ctx.clip()
                ctx.set_source_rgb(*hexc("#2A140A"))
                ctx.paint()
                gita_book(ctx, 540 - 185 * 2.2, 1500 + 82 * 2.2, 2.2, tq, cuts=cuts)
                ctx.restore()
                for w, c in ((14, (0.05, 0.02, 0.01)), (8, pc.PAPER)):
                    ctx.rectangle(80, 1250, 920, 420)
                    stroke(ctx, c, w)
            pc.pulse(ctx, (tq - b["k"] - 0.3) / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["SHAK?"], t - b["s"], red=("SHAK?",), size=110, seed=10)
            pc.label(ctx, 540, 470, ["SHABD", "KAAT", "DIYA"], t - b["k"], red=("KAAT",), size=70, bg="#FFF2D0", seed=11)
        else:
            u = tq - b["x"]
            walk = clamp(u / max(d - b["x"], 0.5))
            PX = lerp(180, 620, walk)
            ctx.save()
            pc.cam(ctx, PX, head_y(0.95) + 200, 1.1, k=0.6)
            puri_town(ctx, tq, warm=1.0)
            piece(ctx, lambda: nagar(ctx, 0, 360, 0.9, tq, mood="firm", joints=NO, kinds=("relaxed", "open"), flip=True), 360, tq,
                  s=0.9, seed=12)
            piece(ctx, lambda: nagar(ctx, 1, 900, 0.92, tq, mood="sad", flip=True), 900, tq, s=0.92, seed=13)
            ctx.save()
            ctx.translate(0, -abs(math.sin(tq * 6)) * 8)
            piece(ctx, lambda: pandit(ctx, PX, 0.95, tq, mood="sad", joints=BOWL, kinds=("relaxed", "relaxed"),
                                      front=lambda c: bowl(c, 0, -500, 1.0)), PX, tq, s=0.95, seed=1)
            ctx.restore()
            ctx.restore()
            pc.label(ctx, 540, 330, ["BHIKSHA", "BHI", "NAHI"], u, red=("NAHI",), size=86, seed=12)
            pc.tear_in(ctx, u)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Patni(Cued):
    """The wife alone with the empty pots, dim room. Calm, she lights a diya; the room warms on VACHAN (sigma beat)."""

    def beats(self, d):
        return {"p": self.cue("PATNI", d * 0.25), "d": self.cue("DIYA", d * 0.45), "v": self.cue("VACHAN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["d"], "ghanti"), (b["v"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        lit = _ease((tq - b["d"]) / 0.4)
        warm = _ease((tq - b["v"]) / 0.8)
        push = clamp(tq / max(d, 0.5))
        ctx.save()
        pc.cam(ctx, 520, head_y(1.0) + 160, lerp(1.0, 1.35, ease_in_out(push)), k=push)
        hut_inside(ctx, tq, dark=0.7 - 0.4 * warm, door=0.2)
        for i, (x, tip) in enumerate(((150, 0.0), (270, -0.3), (860, 0.15))):
            matka(ctx, x, 1530 + 20 * i, 0.9, tip=tip)
        glow(ctx, 520, 1340, 200 + 300 * warm, hexc("#FFB347"), 0.55 * lit)
        piece(ctx, lambda: panditain(ctx, 520, 1.0, tq, mood="calm" if warm < 0.5 else "smile", pose="hold", lit_lamp=lit,
                                     halo=0.4 * lit, lit=0.6 * lit), 520, tq, s=1.0, seed=1)
        pc.bits(ctx, tq, n=14, seed=15, cols=("#FFD27A", "#FF9A3A"), fall=-50, drift=20, size=(3, 6), y0=900, y1=1500, a=lit * 0.8)
        ctx.restore()
        pc.label(ctx, 540, 330, ["PATNI", "SHAANT"], t - b["p"], red=("SHAANT",), size=96, seed=13)
        pc.label(ctx, 540, 470, ["WAHI", "NIBHAAYEGA"], t - b["v"], red=("NIBHAAYEGA",), size=70, bg="#FFF2D0", seed=14)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Bojh(Cued):
    """Bright doorway: Balram and the dark boy walk in with sacks (thud, thud), set them down; on SAANWLE push in on
    the boy, the three red marks draw on NISHAAN; he smiles."""

    def beats(self, d):
        return {"o": self.cue("BORIYAAN", d * 0.18), "p": self.cue("BHEJA", d * 0.38), "s": self.cue("SAANWLE", d * 0.50),
                "n": self.cue("NISHAAN", d * 0.65), "m": self.cue("MUSKURAAKAR", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (b["o"], "thud"), (b["o"] + 0.35, "thud"), (b["s"], "shimmer"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        down = tq > b["p"]
        push = _ease((tq - b["s"]) / 0.7)
        mark = _ease((tq - b["n"]) / 0.6)
        KX, KS = 700, 0.86
        sx, sy = pc.shake(tq, b["o"], amp=12)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, lerp(540, KX + 60 * KS, push), lerp(1000, FG - 700 * KS, push), lerp(1.0, 2.1, push), k=push)
        hut_inside(ctx, tq, dark=0.0, door=1.0)
        grain_heap(ctx, 470, 1560, 1.0, _ease((tq - b["o"]) / 0.5))
        if down:
            sack(ctx, 330, 1570, 0.9, tilt=-0.08, open_=True)
            sack(ctx, 560, 1580, 0.9, tilt=0.06)
        piece(ctx, lambda: panditain(ctx, 160, 0.9, tq, mood="shock" if mark > 0.3 else "hope", joints=NAMASTE if tq > b["m"] else None,
                                     kinds=(None, None) if tq > b["m"] else ("relaxed", "relaxed"), pose="stand",
                                     front=(lambda c: m.joined_hands(c, 0, -616, PANDITAIN_SKIN, 1.12)) if tq > b["m"] else None),
              160, tq, s=0.9, seed=2)
        piece(ctx, lambda: balram(ctx, 930, 0.84, tq, mood="smile", joints=None if down else CARRY,
                                  front=None if down else (lambda c: sack(c, 0, -440, 0.95)), flip=True), 930, tq, s=0.84,
              enter=0.0, side=1, seed=4)
        piece(ctx, lambda: krishna_boy(ctx, KX, KS, tq, joints=None if down else CARRY, front=None if down else (lambda c: sack(c, 0, -440, 0.95)),
                                       mark=mark, look=-0.15, flip=True), KX, tq, s=KS, wide=1.4, enter=0.15, side=1, seed=3)
        ctx.restore()
        pc.pulse(ctx, (tq - b["n"]) / 0.6, a=0.45)
        if tq < b["s"]:
            pc.label(ctx, 540, 330, ["2", "BAALAK"], t - 0.2, red=("2",), size=100, seed=15)
            pc.label(ctx, 540, 470, ["BHAARI", "BORIYAAN"], t - b["o"], size=70, bg="#FFF2D0", seed=16)
        else:
            pc.label(ctx, 540, 330, ["3", "LAAL", "NISHAAN"], t - b["n"], red=("3", "NISHAAN"), size=92, seed=17)
            pc.label(ctx, 540, 470, ["PANDIT", "JI", "NE", "DIYE"], t - b["m"], red=("PANDIT",), size=62, bg="#FFF2D0", seed=18)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Sach(Cued):
    """Evening: the pandit returns with an empty bowl, sees the grain, opens the Gita - the three red lines glow
    where he struck them; the realisation; he kneels with his hands to his face while Krishna's form shines behind."""

    def beats(self, d):
        return {"k": self.cue("KHOLI", d * 0.15), "l": self.cue("LAKEEREN", d * 0.35), "a": self.cue("AANKHEN", d * 0.50),
                "v": self.cue("VACHAN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "thud"), (b["l"], "boom"), (b["v"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["a"]:
            z = _ease((tq - b["k"]) / 0.6)
            ctx.save()
            pc.cam(ctx, lerp(560, 540 + 185 * 1.3, z), lerp(1100, 1350 - 82 * 1.3, z), lerp(1.0, 2.2, z), k=z)
            hut_inside(ctx, tq, dark=0.5, door=0.5)
            grain_heap(ctx, 860, 1580, 0.9)
            gita_book(ctx, 540, 1350, 1.3, tq, cuts=3.0, gold=0.6 * _ease((tq - b["l"]) / 0.4))
            if z < 0.6:
                piece(ctx, lambda: pandit(ctx, 230, 0.95, tq, mood="shock", joints=BOWL, front=lambda c: bowl(c, 0, -500, 1.0)), 230, tq,
                      s=0.95, seed=1, a=1 - z / 0.6)
            ctx.restore()
            pc.pulse(ctx, (tq - b["l"]) / 0.7, a=0.5)
            pc.label(ctx, 540, 330, ["WAHI", "3", "LAKEEREN"], t - b["l"], red=("3",), size=92, seed=19)
        else:
            u = tq - b["a"]
            rise = _ease((tq - b["v"] + 0.2) / 0.8)
            ctx.save()
            pc.cam(ctx, 520, head_y(1.0) + 220, lerp(1.25, 1.05, clamp(u / 2.0)), k=1.0)
            hut_inside(ctx, tq, dark=0.6 - 0.4 * rise, door=0.3)
            pc.rays(ctx, 520, head_y(1.1) + 60, 20, 1500, "#E8B04A", "#F3CD72", rot=tq * 0.15, a=0.35 * rise)
            glow(ctx, 520, head_y(1.1) + 60, 380, GOLD_A, 0.4 * rise)
            if rise > 0:
                piece(ctx, lambda: krishna_boy(ctx, 680, 1.1, tq, pose="bless", mark=1.0, halo=rise), 680, tq, s=1.1, wide=1.5, seed=3,
                      a=0.85 * rise)
            piece(ctx, lambda: pandit(ctx, 380, 1.0, tq, mood="cry", joints=CRY, down=True, tear=clamp(u / 1.0)), 380, tq, s=1.0, seed=1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["VACHAN", "SHAREER", "PAR"], t - b["v"], red=("VACHAN",), size=80, seed=20)
            pc.tear_in(ctx, u, col="#2A140A")
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Phal(Cued):
    def beats(self, d):
        return {"t": self.cue("TUMHAARA", d * 0.20), "q": self.cue("AAPKA", d * 0.45), "k": self.cue("KAL", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["q"], "ghanti"), (b["k"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease((tq - b["t"]) / 0.6)
        ctx.save()
        pc.cam(ctx, 560, head_y(1.0) + 120, 1.0 + 0.10 * clamp(tq / max(d, 0.1)), k=0.0)
        puri_town(ctx, tq, warm=1.0)
        pc.rays(ctx, 640, head_y(1.0), 20, 1500, "#E8B04A", "#F3CD72", rot=tq * 0.15, a=0.15 + 0.3 * u)
        glow(ctx, 640, head_y(1.0), 360, GOLD_A, 0.3 + 0.2 * u)
        grain_heap(ctx, 540, 1640, 1.2)
        piece(ctx, lambda: balram(ctx, 900, 0.88, tq, mood="smile", flip=True), 900, tq, s=0.88, seed=4)
        piece(ctx, lambda: krishna_boy(ctx, 640, 1.0, tq, pose="bless", mark=1.0, halo=0.6 + 0.4 * u), 640, tq, s=1.0, wide=1.5, seed=3)
        piece(ctx, lambda: panditain(ctx, 140, 0.88, tq, mood="bhav", joints=NAMASTE, kinds=(None, None),
                                     front=lambda c: m.joined_hands(c, 0, -616, PANDITAIN_SKIN, 1.12)), 140, tq, s=0.88, seed=2)
        piece(ctx, lambda: pandit(ctx, 360, 0.92, tq, mood="bhav", joints=NAMASTE, kinds=(None, None), down=True), 360, tq, s=0.92, seed=1)
        pc.bits(ctx, tq, n=30, seed=11, cols=("#FFD86A", "#F3CD72", "#FF9A3A", "#FFF2D0"), fall=140, drift=40, a=u)
        ctx.restore()
        if tq < b["k"]:
            pc.label(ctx, 540, 330, ["BOJH", "WO", "UTHAATA", "HAI"], t - b["t"], red=("BOJH",), size=78, seed=21)
            pc.label(ctx, 540, 470, ["AAPKA", "BOJH?"], t - b["q"], red=("BOJH?",), size=78, bg="#FFF2D0", seed=22)
        else:
            pc.label(ctx, 540, 330, ["KAL:", "AKELAPAN"], t - b["k"], red=("AKELAPAN",), size=88, seed=23)
            pc.label(ctx, 540, 470, ["GEETA", "NIYAM", "23"], t - b["k"] - 0.2, red=("23",), size=66, bg="#FFF2D0", seed=24)
        pc.tear_in(ctx, t)
        pc.grain(ctx)
        if t > d - 0.42:
            v = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook, Puri, Shlok, Shak, Patni, Bojh, Sach, Phal]
SCENE_CLASSES = {"hook": Hook, "puri": Puri, "shlok": Shlok, "shak": Shak, "patni": Patni, "bojh": Bojh, "sach": Sach,
                 "phal": Phal}

UPLOAD = {
    "titles": [
        "Bhagwan Par Bharosa Ka Phal: Geeta 9.22 Ki Katha | Geeta Niyam 22 #shorts",
        "Pandit Ne Geeta Ka Shabd Kaata, Krishna Par Wahi Lakeeren #shorts",
        "Krishna Ne Khud Anaaj Ki Bori Uthayi? Geeta 9.22 Ki Sachchi Katha #shorts",
    ],
    "thumb_text": "WAHI 3 LAKEEREN",
    "queries": ["bhagwan par bharosa geeta niyam", "geeta 9.22 katha", "yogakshemam vahamyaham"],
    "description": (
        "28 Din, 28 Geeta Niyam — Day 22: Bhagwan par bharosa rakhne ka phal, Geeta 9.22 katha "
        "(yogakshemam vahamyaham).\n\n"
        "Puri ke Pandit Arjun Mishra Geeta par teeka likh rahe the, par ghar mein ann ka ek daana nahi tha. "
        "Geeta 9.22 'yogakshemam vahamyaham' par unhe shak hua ki Bhagwan khud bojh uthaayenge, to unhone wo shabd "
        "laal syahi se kaat diya. Usi din do baalak anaaj ki boriyaan le kar aaye, aur saanwle baalak ke shareer par "
        "teen laal nishaan the. Bhagwan par bharosa rakhne ka phal yahi hai: tumhara bojh wo khud uthaata hai.\n\n"
        "Kal ka Geeta Niyam: Akelepan se baahar kaise niklein.\n\n"
        "Srot: Shrimad Bhagavad Gita 9.22 aur 18.66. Pandit Arjun Mishra ki katha Puri ki bhakti-parampara ki katha hai, "
        "Geeta ke mool paath ka hissa nahi.\n\n"
        "Aapka sabse bhaari bojh kya hai? Comment mein likhiye."
    ),
    "tags": ["geeta niyam 22", "bhagwan par bharosa", "yogakshemam vahamyaham", "bhagavad gita 9.22", "shri krishna",
             "jagannath puri", "divya rahasya", "geeta updesh"],
    "hashtags": ["#Shorts", "#GeetaNiyam", "#JaiShriKrishna"],
    "pinned_comment": "Pandit ji ne shabd kaata, Bhagwan ne wahi bojh apne shareer par utha liya. Aapne kab mehsoos kiya ki koi aapka bojh utha raha hai? 🙏",
}


def thumbnail(ctx):
    KS = 1.15
    ctx.save()
    pc.cam(ctx, 640, head_y(KS) + 300, 1.3, k=1.0, ay=1060)
    golden(ctx, 0.5)
    glow(ctx, 640, head_y(KS) + 60, 380, GOLD_A, 0.45)
    piece(ctx, lambda: krishna_boy(ctx, 640, KS, 0.5, mark=1.0, look=-0.1, halo=0.8), 640, 0.0, s=KS, wide=1.4, seed=3)
    gita_book(ctx, 330, 1420, 0.62, 0.5, cuts=3.0, gold=0.3)
    ctx.restore()

    def big(s, y, size, c, sw, max_w=1000):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > max_w:
            size *= max_w / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)

    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.75)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 560)
    ctx.fill()
    big("WAHI 3", 205, 150, (1.0, 1.0, 1.0), 16)
    big("LAKEEREN!", 360, 150, hexc("#FF5A50"), 20)
    text(ctx, "GEETA NIYAM - DAY 22", 540, 1720, 62, GOLD_A, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
