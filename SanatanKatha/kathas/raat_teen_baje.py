"""Raat Ke Teen Baje: overthinking, and what Krishna told Arjun about the mind (~35 s, 9 scenes). PAPER CUT-OUT.

Slot: Fri 1 Jan 2027. Script given in chat 29 Dec 2026. A modern boy and Arjun share one problem.

  1. hook    - Top view of a bed, clock 3:00, eyes shut; DIMAAG: they snap open and thoughts burst out
  2. tabs    - Sitting up in the dark: LOG, HAAR, SAB: worry cards open around him like browser tabs, then dozens
  3. nayi    - Torn split: his face / Arjun's face, the same look
  4. arjun   - The chariot between two armies: Arjun turns to Krishna
  5. hawa    - A gale of paper ribbons: Arjun tries to hold the wind in his arms
  6. abhyas  - Krishna smiles; the mind is a kite gone wild, ABHYAAS: the string steadies it
  7. karm    - The boy waters a sapling; PHAL: the golden fruit floats up out of reach
  8. subah   - Night: the cards fold into birds and fly out; KAL: morning, one task, ticked
  9. sawaal  - His face at peace, a peacock feather on the pillow: what keeps you awake?
"""

from contextlib import contextmanager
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
from core.engine import circle, line, rgba, rrect
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.geeta_niyam_24_himmat import kuru, rath_back, rath_front

# ============================================================ settings
TOPIC = "RAAT KE TEEN BAJE OVERTHINKING MAN CHANCHAL HAI KRISHNA ARJUN GEETA 6.34"
OUTPUTS = {"edge": "raat_teen_baje_short.mp4", "files": "raat_teen_baje_short.mp4"}
MUSIC_STYLE = "divine"
MUSIC_BPM = 76
MUSIC_SEED = 3003
MUSIC_VOLUME = 0.13
TAIL_PAD = 0.25
END_HOLD = 0.9             # the closing question stays readable
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 42      # ~30-35 s planned; a slow take may run longer
LENGTH_TEST_WORDS = 110


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Bhagavad Gita 6.34: Arjuna says the mind is restless and 'more difficult to control than the wind' "
    "(holy-bhagavad-gita.org/chapter/6/verse/34, read 29 Dec 2026).",
    "Bhagavad Gita 6.35: Krishna agrees the mind is hard to restrain, 'but by practice and detachment, it can be controlled' "
    "(holy-bhagavad-gita.org/chapter/6/verse/35, read 29 Dec 2026).",
    "Bhagavad Gita 2.47: 'You have a right to perform your prescribed duties, but you are not entitled to the fruits of your actions' "
    "(holy-bhagavad-gita.org/chapter/2/verse/47, read 29 Dec 2026). The modern boy is imagined; this is not medical advice.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Bed from above, clock 3:00, eyes shut, then open with thoughts bursting out",
     "vo": [("open", [("रात के तीन बजे।", "RAAT KE TEEN BAJE."), ("आंखें बंद हैं,", "AANKHEN BAND HAIN,"),
                      ("दिमाग नहीं।", "DIMAAG NAHI.")], 0.10)]},
    {"key": "tabs", "text": "", "visual": "Worry cards open around him like browser tabs until they fill the room",
     "vo": [("build", [("लोग क्या कहेंगे?", "LOG KYA KAHENGE?"), ("हार गया तो?", "HAAR GAYA TO?"),
                       ("सब आगे निकल गए तो?", "SAB AAGE NIKAL GAYE TO?")], 0.10)]},
    {"key": "nayi", "text": "", "visual": "Torn split: the boy's face and Arjun's face with the same look",
     "vo": [("low", [("यह उलझन नई नहीं है।", "YEH ULJHAN NAYI NAHI HAI.")], 0.10)]},
    {"key": "arjun", "text": "", "visual": "The chariot between two armies: Arjun speaks to Krishna",
     "vo": [("tell", [("अर्जुन ने भी,", "ARJUN NE BHI,"), ("कृष्ण से यही कहा था।", "KRISHNA SE YAHI KAHA THA.")], 0.08)]},
    {"key": "hawa", "text": "", "visual": "A gale of paper ribbons; Arjun tries to hold the wind in his arms",
     "vo": [("build", [("मन को रोकना,", "MAN KO ROKNA,"), ("हवा को रोकने से भी कठिन है।", "HAWA KO ROKNE SE BHI KATHIN HAI.")], 0.10)]},
    {"key": "abhyas", "text": "", "visual": "Krishna smiles; a wild kite for the mind grows steady on its string",
     "vo": [("warm", [("कृष्ण ने डांटा नहीं।", "KRISHNA NE DAANTA NAHI."), ("बोले, मन चंचल है,", "BOLE, MAN CHANCHAL HAI,"),
                      ("पर अभ्यास से वश में आता है।", "PAR ABHYAAS SE VASH MEIN AATA HAI.")], 0.10)]},
    {"key": "karm", "text": "", "visual": "The boy waters a sapling; the golden fruit floats up out of reach",
     "vo": [("low", [("और एक बात, वे पहले ही कह चुके थे।", "AUR EK BAAT, WE PEHLE HI KEH CHUKE THE.")], 0.08),
            ("awe", [("तुम्हारा अधिकार कर्म पर है,", "TUMHARA ADHIKAAR KARM PAR HAI,"), ("फल पर नहीं।", "PHAL PAR NAHI.")], 0.12)]},
    {"key": "subah", "text": "", "visual": "Worry cards become birds and leave; morning, one task on the desk, ticked",
     "vo": [("warm", [("तो आज रात, फल की चिंता छोड़ दो।", "TO AAJ RAAT, PHAL KI CHINTA CHHOD DO."),
                      ("कल सुबह, बस एक काम।", "KAL SUBAH, BAS EK KAAM."), ("पूरे मन से।", "POORE MAN SE.")], 0.12)]},
    {"key": "sawaal", "text": "", "visual": "He sleeps in peace, a peacock feather on the pillow",
     "vo": [("ask", [("आपकी नींद,", "AAPKI NEEND,"), ("कौन सी बात उड़ाती है?", "KAUN SI BAAT UDAATI HAI?")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"KRISHNA": hexc("#82C4FF"), "ARJUN": hexc("#82C4FF"), "KARM": GOLD_A, "ABHYAAS": GOLD_A})

# ============================================================ framing
FG = 1660


def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast: a boy of today, in the parivar rig with his own clothes and hair
HOODIE = (hexc("#FF9A6A"), hexc("#D8502E"), hexc("#5E160C"))
PYJAMA = (hexc("#8A92B8"), hexc("#4A5280"), hexc("#1C2040"))
p.MOODS.setdefault("shut", (0.04, 0, 5, 0, 0.0, 2.2))
p.MOODS.setdefault("peace", (0.04, 1, 0, 0, 0.0, -3.4))


def _hoodie(ctx, t):
    L, B, D = HOODIE
    for d in (-1, 1):                                        # the hood lying behind the neck
        form(ctx, [(0, -716), (d * 40, -768), (d * 74, -752), (d * 82, -710), (d * 40, -690)], mix(B, D, 0.35), D, (0, -760), (0, -690), k=0.18, w=1.6)
    pts = [(-32, -728), (-84, -714), (-100, -684), (-84, -600), (-78, -520), (-80, -408), (80, -408), (78, -520), (84, -600), (100, -684), (84, -714), (32, -728)]
    form(ctx, pts, mix(B, L, 0.5), mix(B, D, 0.5), (-80, -700), (80, -440), k=0.12, w=1.8,
         blobs=[(-46, -640, 40, 54, L, 0.5), (74, -560, 30, 140, D, 0.7)])
    form(ctx, [(-50, -512), (50, -512), (66, -436), (-66, -436)], mix(B, L, 0.2), mix(B, D, 0.35), (0, -512), (0, -436), k=0.05, w=1.8)
    form(ctx, [(-82, -426), (82, -426), (80, -404), (-80, -404)], mix(B, D, 0.4), D, (0, -426), (0, -404), k=0.05, w=1.2)
    for d in (-1, 1):
        form(ctx, [(d * 3, -690), (d * 30, -744), (d * 48, -730), (d * 26, -686)], L if d < 0 else B, B if d < 0 else D, (-40, -740), (46, -684), k=0.08, w=1.4)
        line(ctx, [(d * 14, -694), (d * 17, -622 + 4 * math.sin(t * 2 + d))], hexc("#FFF2E0"), 4)
        circle(ctx, d * 17, -618 + 4 * math.sin(t * 2 + d), 4, hexc("#FFF2E0"))


def _bikhre_baal(ctx):
    """Bed hair: a thick mop with spikes going every way."""
    if _LIDS[0]:                                             # eyes truly shut: lids over the rig's eyes, lashes down
        light, base, dark = p.ANKIT_SKIN
        for d in (-1, 1):
            form(ctx, [(d * 4, -12), (d * 33, -12), (d * 34, 9), (d * 5, 9)], mix(base, light, 0.45), mix(base, dark, 0.18), (0, -12), (0, 9), k=0.3, w=0)
            ctx.move_to(d * 7, 1)
            ctx.curve_to(d * 13, 7, d * 26, 7, d * 32, 0)
            stroke(ctx, hexc("#1A0C0C"), 2.8)
            for j in range(4):
                lx = d * (14 + 5 * j)
                line(ctx, [(lx, 5), (lx + d * 2, 9)], hexc("#1A0C0C"), 1.4)
    hi, lo = hexc("#5A4038"), hexc("#140C0C")
    form(ctx, [(-48, -4), (-56, -36), (-62, -62), (-44, -66), (-46, -92), (-22, -84), (-10, -106), (6, -88), (26, -102), (32, -82), (54, -84), (50, -60), (64, -44),
               (54, -30), (49, -6), (43, -28), (30, -38), (18, -30), (6, -44), (-8, -30), (-20, -42), (-34, -28), (-43, -22)], hi, lo, (-40, -96), (44, -10), k=0.09, w=1.1)
    for k in range(9):
        x0 = -36 + 9 * k
        ctx.move_to(x0 * 0.8, -78 + abs(x0) * 0.2)
        ctx.curve_to(x0 - 4, -66, x0 - 6, -54, x0, -44)
        stroke(ctx, hexc("#8A6658"), 1.6, 0.5)


_LIDS = [False]


@contextmanager
def _clothes():
    old = p.SHIRT, p.shirt, p.JEANS, p.ankit_hair
    p.SHIRT, p.shirt, p.JEANS, p.ankit_hair = HOODIE, _hoodie, PYJAMA, _bikhre_baal
    try:
        yield
    finally:
        p.SHIRT, p.shirt, p.JEANS, p.ankit_hair = old


SIR_PAKDA = ((-150, -700), (-58, -812))          # both hands in his hair
REST = ((-124, -566), (-114, -450))
JHUKA = ((-118, -580), (-34, -520))              # both hands forward, on the lota / the pen


def yuva(ctx, x, s, t, mood="sad", joints=REST, down=False, feet=FG, front=None, flip=False, **kw):
    _LIDS[0] = mood in ("shut", "peace")
    with _clothes():
        p.ankit(ctx, x, feet, s, t, mood=mood, joints=joints, down=1.0 if down else 0.0, front=front, flip=flip, **kw)


def krishna(ctx, x, s, t, joints=None, kinds=("relaxed", "open"), feet=FG, look=0.0, halo=1.0, flip=False, front=None):
    m.krishna(ctx, x, feet, s, t, joints=joints or ((-126, -570), (-110, -464), (136, -610), (150, -748)), kinds=kinds, look=look, halo=halo, flip=flip, front=front)


def veer(ctx, x, s, t, mood="calm", joints=None, kinds=("open", "open"), feet=FG, **kw):
    """The Arjun rig with free arms: joints = (elbow, wrist, elbow, wrist), screen left arm first."""
    if joints is None:
        m.arjun(ctx, x, feet, s, t, mood=mood, **kw)
        return
    base, n = m.arm, [0]

    def arm(c, sh, el, wr, skin, **k):
        i = n[0] % 2
        n[0] += 1
        k.update(kind=kinds[i], side=-1 if i == 0 else 1)
        base(c, sh, joints[2 * i], joints[2 * i + 1], skin, **k)
    m.arm = arm
    try:
        m.arjun(ctx, x, feet, s, t, mood=mood, pose="stand", **kw)
    finally:
        m.arm = base


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    w = 330 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - 1100 * s, 2 * w, 1100 * s + 60))


def dim(ctx, a, col=(0.02, 0.02, 0.08)):
    ctx.set_source_rgba(*col, a)
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()


# ============================================================ props
def _icon(ctx, kind):
    ink = hexc("#2A2350")
    if kind == "log":                                        # two heads and a pointing hand
        for x in (-46, 40):
            circle(ctx, x, -22, 22, ink)
            form(ctx, [(x - 34, 46), (x - 26, 8), (x + 26, 8), (x + 34, 46)], ink, ink, (0, 0), (0, 46), k=0.1, w=0)
        line(ctx, [(-10, -48), (14, -48)], hexc("#D8202A"), 9)
        circle(ctx, 14, -48, 8, hexc("#D8202A"))
    elif kind == "haar":                                     # a cracked trophy
        form(ctx, [(-34, -50), (34, -50), (26, 0), (8, 16), (-8, 16), (-26, 0)], hexc("#FFD24A"), hexc("#B87A14"), (-30, -50), (30, 10), k=0.1, w=2)
        line(ctx, [(0, 14), (0, 34)], hexc("#B87A14"), 10)
        line(ctx, [(-24, 42), (24, 42)], hexc("#B87A14"), 13)
        line(ctx, [(6, -50), (-8, -28), (8, -14), (-4, 12)], ink, 6)
    elif kind == "aage":                                     # three runners going away and one left behind
        for x, y, q in ((62, -30, 0.55), (28, -12, 0.7), (-6, 6, 0.85)):
            circle(ctx, x, y - 20 * q, 12 * q, ink)
            line(ctx, [(x, y - 8 * q), (x - 6 * q, y + 18 * q), (x + 14 * q, y + 38 * q)], ink, 9 * q)
            line(ctx, [(x - 6 * q, y + 18 * q), (x - 24 * q, y + 34 * q)], ink, 9 * q)
        circle(ctx, -62, 4, 12, hexc("#D8202A"))
        line(ctx, [(-62, 16), (-62, 46)], hexc("#D8202A"), 11)
    else:
        for k in range(3):
            line(ctx, [(-50, -30 + 28 * k), (50 - 22 * (k % 2), -30 + 28 * k)], ink, 9, 0.6)


def card(ctx, x, y, s, ang, kind, txt, bar="#6A5AE0"):
    """A worry as an open browser tab: coloured bar with three dots, an icon and a line of text."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    for sh in (True, False):
        rrect(ctx, -170 + 8 * sh, -120 + 10 * sh, 340, 240, 22)
        rgba(ctx, (0.02, 0.02, 0.08) if sh else hexc("#FFF6E4"), 0.45 if sh else 1)
        ctx.fill()
    ctx.save()
    rrect(ctx, -170, -120, 340, 240, 22)
    ctx.clip()
    ctx.rectangle(-170, -120, 340, 48)
    rgba(ctx, hexc(bar))
    ctx.fill()
    ctx.restore()
    for k, c in enumerate(("#FF6A5A", "#FFD24A", "#5AD88A")):
        circle(ctx, -142 + 28 * k, -96, 9, hexc(c))
    for d in (-1, 1):
        line(ctx, [(134, -96 - 9 * d), (152, -96 + 9 * d)], (1, 1, 1), 5)
    ctx.save()
    ctx.translate(0, -4 if txt else 20)
    _icon(ctx, kind)
    ctx.restore()
    if txt:
        text(ctx, txt, 0, 86, 40, hexc("#D8202A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def ghadi(ctx, x, y, s, tq, txt="3:00"):
    """A digital bedside clock with red figures; the colon blinks."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for sh in (True, False):
        rrect(ctx, -170 + 8 * sh, -84 + 12 * sh, 340, 168, 30)
        rgba(ctx, (0, 0, 0) if sh else hexc("#241E3E"), 0.5 if sh else 1)
        ctx.fill()
    rrect(ctx, -148, -64, 296, 128, 18)
    rgba(ctx, hexc("#120A16"))
    ctx.fill()
    show = txt if int(tq * 2) % 2 == 0 else txt.replace(":", " ")
    text(ctx, show, 0, 0, 128, hexc("#FF3A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()
    glow(ctx, x, y, 260 * s, hexc("#FF3A3A"), 0.35)


def patang(ctx, x, y, ang, s=1.0, tq=0.0, wild=1.0):
    """The mind as a paper kite with a ribbon tail."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    pts = [(0, 90)]
    for k in range(1, 9):
        pts.append((26 * wild * math.sin(tq * 9 - k * 0.9) + 8 * math.sin(tq * 2 - k), 90 + 30 * k))
    ctx.move_to(*pts[0])
    for q in pts[1:]:
        ctx.line_to(*q)
    stroke(ctx, hexc("#FFF2D0"), 6)
    for k in (2, 4, 6, 8):
        tx, ty = pts[k]
        form(ctx, [(tx - 26, ty - 12), (tx, ty), (tx - 26, ty + 12)], hexc("#FFD24A"), hexc("#D8842A"), (tx - 26, ty), (tx, ty), k=0.02, w=1)
        form(ctx, [(tx + 26, ty - 12), (tx, ty), (tx + 26, ty + 12)], hexc("#FFD24A"), hexc("#D8842A"), (tx, ty), (tx + 26, ty), k=0.02, w=1)
    for pts2, a, b in (([(0, -120), (90, 0), (0, 0)], "#FF6AA0", "#C81E5E"), ([(0, -120), (-90, 0), (0, 0)], "#FFC24A", "#E07A1E"),
                       ([(0, 90), (90, 0), (0, 0)], "#5AC8E8", "#1E78B0"), ([(0, 90), (-90, 0), (0, 0)], "#9A6AF0", "#5A2AB0")):
        form(ctx, pts2, hexc(a), hexc(b), (0, -120), (0, 90), k=0.0, w=1.4)
    line(ctx, [(0, -120), (0, 90)], hexc("#4A2A18"), 5)
    line(ctx, [(-90, 0), (90, 0)], hexc("#4A2A18"), 5)
    ctx.restore()


def paudha(ctx, x, y, s, grow, tq):
    """A sapling in a clay pot; grow 0..1 lengthens the stem and opens the leaves."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    h = lerp(70, 230, grow)
    sway = 6 * math.sin(tq * 1.8)
    m.tube(ctx, [(0, -70), (sway * 0.4, -70 - h * 0.5), (sway, -70 - h)], [9, 7, 5], (hexc("#9AD86A"), hexc("#4E9A34"), hexc("#1E4A14")), layers=8)
    for k in range(5):
        q = clamp(grow * 1.6 - 0.14 * k + 0.25)
        yy, d = -70 - h * (0.28 + 0.18 * k), (1 if k % 2 else -1)
        if q > 0:
            form(ctx, [(sway * 0.6, yy), (d * 50 * q, yy - 46 * q), (d * 100 * q, yy - 34 * q), (d * 56 * q, yy + 4 * q)], hexc("#A8E87A"), hexc("#2E7A2A"),
                 (0, yy - 40), (d * 100, yy), k=0.18, w=1.4)
    form(ctx, [(-74, -78), (74, -78), (54, 30), (-54, 30)], hexc("#E88A5A"), hexc("#7A2E12"), (-70, 0), (70, 0), k=0.03, w=2)
    form(ctx, [(-86, -98), (86, -98), (82, -66), (-82, -66)], hexc("#F0A070"), hexc("#8A3A1A"), (-80, 0), (80, 0), k=0.03, w=2)
    ctx.restore()


def phal(ctx, x, y, r, tq):
    """The golden fruit of the deed, always a little too far."""
    glow(ctx, x, y, r * 3.0, GOLD_A, 0.7)
    form(ctx, [(x, y - r * 0.85), (x + r * 0.7, y - r), (x + r, y - r * 0.1), (x + r * 0.5, y + r * 0.9), (x, y + r * 0.8), (x - r * 0.5, y + r * 0.9), (x - r, y - r * 0.1),
               (x - r * 0.7, y - r)], hexc("#FFF0A0"), hexc("#D8842A"), (x - r, y - r), (x + r, y + r), k=0.17, w=2, blobs=[(x - r * 0.4, y - r * 0.4, r * 0.3, r * 0.4, (1, 1, 1), 0.8)])
    line(ctx, [(x, y - r * 0.8), (x + r * 0.12, y - r * 1.35)], hexc("#5A3414"), 8)
    form(ctx, [(x + r * 0.1, y - r * 1.2), (x + r * 0.6, y - r * 1.6), (x + r * 0.9, y - r * 1.25), (x + r * 0.5, y - r * 1.05)], hexc("#8AD86A"), hexc("#2E7A2A"),
         (x, y - r * 1.6), (x + r, y - r), k=0.18, w=1.4)


def mor_pankh(ctx, x, y, ang, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    line(ctx, [(0, 150), (0, -30)], hexc("#C8B06A"), 6)
    for k in range(13):
        for d in (-1, 1):
            yy = 110 - 13 * k
            line(ctx, [(0, yy), (d * (34 + 1.5 * k), yy - 26)], hexc("#3EA86A") if k % 2 else hexc("#1E8A7A"), 4.5)
    for rx, ry, c in ((50, 64, "#2E9A5A"), (38, 50, "#D8A83A"), (28, 36, "#2EB8C8"), (17, 22, "#1E2A8A")):
        ctx.save()
        ctx.translate(0, -60)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.restore()
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.restore()


# ============================================================ paper worlds
def bistar(ctx, tq, mood, look=(0, 0), wide=0.0, pankh=False):
    """The bed from above: checked sheet, a big pillow, his face, the blanket up to his chest."""
    ctx.set_source_rgb(*hexc("#1E1C48"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(-4, 16):
        ctx.rectangle(-900, 150 * k, W + 1800, 70)
        rgba(ctx, hexc("#2A2860"))
        ctx.fill()
        ctx.rectangle(150 * k, -900, 70, H + 1800)
        rgba(ctx, hexc("#35347A"), 0.5)
        ctx.fill()

    def pillow():
        form(ctx, [(110, 640), (180, 560), (540, 540), (900, 560), (970, 640), (990, 900), (960, 1190), (880, 1250), (540, 1262), (200, 1250), (120, 1190), (92, 900)],
             hexc("#C8CCF0"), hexc("#6A6CB0"), (200, 560), (880, 1240), k=0.12, w=2,
             blobs=[(540, 960, 260, 190, hexc("#5A5CA0"), 0.55), (260, 680, 120, 60, (1, 1, 1), 0.35)])
    pc.cutout(ctx, pillow, edge=6)
    s = 2.75
    piece(ctx, lambda: yuva(ctx, 540, s, tq, mood=mood, joints=REST, look=look, feet=970 + 796 * s), 540, tq, s=s, feet=970 + 796 * s, seed=1)
    if pankh:
        pc.cutout(ctx, lambda: mor_pankh(ctx, 860, 860, 0.45, 1.5), edge=5)
    pc.torn_layer(ctx, 1410 + 6 * math.sin(tq * 1.6), "#7A3A8A", seed=401, amp=22, jag=3, shadow=0.45)
    for k in range(3):
        pc.torn_layer(ctx, 1550 + 120 * k, mix(hexc("#6A3080"), hexc("#3A1850"), k / 2), seed=402 + k, amp=16, jag=3, shadow=0.25)


def kamra(ctx, tq, day=0.0):
    """His room from the front: a window over the city, a string of lights, posters, the bed's headboard."""
    ctx.set_source_rgb(*mix(hexc("#1C1844"), hexc("#F6C88A"), day))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(3):
        pc.torn_layer(ctx, 420 + 330 * k, mix(mix(hexc("#241F58"), hexc("#171438"), k / 2), mix(hexc("#FFD8A0"), hexc("#F0B070"), k / 2), day), seed=411 + k, amp=8, jag=3, shadow=0.18)
    x0, y0, w, h = 610, 480, 380, 480                        # the window
    ctx.save()
    ctx.rectangle(x0, y0, w, h)
    ctx.clip()
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), day) for a, b in zip(("#0A0C2A", "#141A4A", "#2A2A6A"), ("#7AC0F0", "#B8E0F0", "#FFE8B0"))), seed=414, top=540, span=420)
    if day < 0.5:
        pc.disc(ctx, 890, 590, 40, "#F6F0DC")
    else:
        glow(ctx, 800, 800, 260, hexc("#FFE08A"), 0.9)
        pc.disc(ctx, 800, 800, 70, "#FFE9A0")
    r = random.Random(415)
    for k in range(9):
        bx, bh = x0 - 10 + 46 * k, r.uniform(110, 280)
        ctx.rectangle(bx, y0 + h - bh, 42, bh)
        rgba(ctx, mix(hexc("#0C0E2C"), hexc("#C88A7A"), day))
        ctx.fill()
        for j in range(int(bh / 34)):
            if r.random() < 0.5:
                ctx.rectangle(bx + 8 + 16 * (j % 2), y0 + h - bh + 12 + 32 * j, 10, 14)
                rgba(ctx, hexc("#FFD27A"), 0.9 * (1 - 0.6 * day))
                ctx.fill()
    ctx.restore()
    for a, b in (((x0, y0), (x0 + w, y0)), ((x0, y0 + h), (x0 + w, y0 + h)), ((x0, y0), (x0, y0 + h)), ((x0 + w, y0), (x0 + w, y0 + h)),
                 ((x0 + w / 2, y0), (x0 + w / 2, y0 + h)), ((x0, y0 + h / 2), (x0 + w, y0 + h / 2))):
        line(ctx, [a, b], mix(hexc("#4A3E8A"), hexc("#FFF6E4"), day), 18)
    for k in range(12):                                      # fairy lights
        u = k / 11
        lx, ly = lerp(-20, 1100, u), 440 + 50 * math.sin(math.pi * 3 * u) ** 2
        c = hexc(("#FF7AA8", "#FFD24A", "#6AD8F0")[k % 3])
        if day < 0.5:
            glow(ctx, lx, ly, 60, c, 0.35 + 0.25 * math.sin(tq * 3 + k * 2))
        circle(ctx, lx, ly, 11, c)
    for px, py, c1, c2 in ((90, 560, "#E85A7A", "#5A1A6A"), (320, 620, "#3AB0B8", "#12406A")):       # two posters
        for sh in (True, False):
            ctx.rectangle(px + 6 * sh, py + 8 * sh, 180, 250)
            rgba(ctx, (0, 0, 0) if sh else mix(hexc(c1), hexc(c2), 0.5 * (1 - day)), 0.4 if sh else 1)
            ctx.fill()
        circle(ctx, px + 90, py + 100, 46, mix(hexc(c1), (1, 1, 1), 0.4), 0.8)
        line(ctx, [(px + 30, py + 190), (px + 150, py + 190)], (1, 1, 1), 10, 0.7)
        line(ctx, [(px + 50, py + 216), (px + 130, py + 216)], (1, 1, 1), 7, 0.5)


def palang(ctx, tq, day=0.0):
    """The blanket and mattress in front of him."""
    c1, c2 = mix(hexc("#7A3A8A"), hexc("#D87AB0"), day), mix(hexc("#3A1850"), hexc("#A84A80"), day)
    pc.torn_layer(ctx, 1500, c1, seed=421, amp=26, jag=3, shadow=0.45)
    for k in range(3):
        pc.torn_layer(ctx, 1610 + 100 * k, mix(c1, c2, (k + 1) / 3), seed=422 + k, amp=16, jag=3, shadow=0.25)


def maidan_hawa(ctx, tq):
    """Open plain under a bruised teal sky, grass bent flat by the wind."""
    pc.paper_sky(ctx, ("#1E3A5A", "#3A6A84", "#7AA8A0", "#E8D8A0"), seed=431, top=110, span=920)
    glow(ctx, 260, 940, 420, hexc("#FFE8A8"), 0.6)
    pc.torn_layer(ctx, 1080, "#4A7A6A", seed=432, amp=34, jag=4)
    pc.torn_layer(ctx, 1260, "#3A6A4E", seed=433, amp=16, jag=4)
    r = random.Random(434)
    for k in range(70):
        x, y = r.uniform(-40, W + 40), r.uniform(1300, 1900)
        b = 60 + 26 * math.sin(tq * 8 + x * 0.02)
        ctx.move_to(x, y)
        ctx.curve_to(x + 10, y - 40, x + b * 0.6, y - 60, x + b, y - 58)
        stroke(ctx, hexc("#7AB06A") if k % 2 else hexc("#24503A"), 6)


def hawa(ctx, tq, a=1.0, seed=5, front=False):
    """The wind itself: long curling paper ribbons rushing left to right."""
    r = random.Random(seed)
    for k in range(6 if front else 9):
        y = r.uniform(520, 1700)
        x = (r.uniform(0, 1800) + tq * r.uniform(900, 1300)) % 2300 - 700
        ln, c = r.uniform(380, 640), ("#FFFDF0", "#C8F0F0", "#FFE8B0")[k % 3]
        ctx.save()
        ctx.translate(x, y)
        for sh in (True, False):
            q = 8 if sh else 0
            ctx.move_to(q, q)
            ctx.curve_to(ln * 0.3, -60 + q, ln * 0.6, 60 + q, ln, q)
            ctx.curve_to(ln + 90, -30 + q, ln + 70, -120 + q, ln, -100 + q)
            ctx.curve_to(ln - 46, -86 + q, ln - 30, -34 + q, ln + 16, -48 + q)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            stroke(ctx, hexc("#12303A") if sh else hexc(c), 16, (0.3 if sh else 0.92) * a)
        ctx.restore()


def neela_gagan(ctx, tq):
    """Krishna's sky: peach clouds on turquoise, a green hill."""
    pc.paper_sky(ctx, ("#2A7AA8", "#5AB0C0", "#A8DCC8", "#FFF0C0"), seed=441, top=130, span=900)
    glow(ctx, 330, 900, 520, GOLD_A, 0.5)
    for k in range(5):
        cx, cy = (k * 290 + tq * 26) % 1500 - 200, 560 + 150 * (k % 3)
        for dx, rr in ((-66, 44), (0, 66), (70, 48)):
            pc.disc(ctx, cx + dx, cy, rr, "#FFE6D0", a=0.95, lift=5)
    pc.torn_layer(ctx, 1240, "#5AA85A", seed=442, amp=40, wave=0.004, jag=4)
    pc.torn_layer(ctx, 1480, "#3A8048", seed=443, amp=14, jag=4)


def baagh(ctx, tq):
    """A dawn garden for karm and phal: rose sky, terraces."""
    pc.paper_sky(ctx, ("#4A3A7A", "#A85A8A", "#F09A7A", "#FFE0A0"), seed=451, top=130, span=880)
    pc.rays(ctx, 720, 640, 22, 1500, "#FFE08A", "#FFF4D0", rot=tq * 0.12, a=0.26)
    pc.torn_layer(ctx, 1120, "#7A5A8A", seed=452, amp=40, jag=4)
    pc.torn_layer(ctx, 1290, "#4E8A5A", seed=453, amp=16, jag=4)
    pc.torn_layer(ctx, 1520, "#3A6A40", seed=454, amp=12, jag=4, shadow=0.35)


# ============================================================ scenes
CARDS = (("log", "LOG KYA KAHENGE?", 250, 1330, -0.12, "#E8486A"), ("haar", "HAAR GAYA TO?", 850, 1160, 0.10, "#E08A1E"),
         ("aage", "SAB AAGE...", 230, 760, 0.08, "#6A5AE0"))


class Hook(Cued):
    """Frame 0: his sleeping face from above and a red 3:00; DIMAAG: the eyes fly open, sparks and tabs shoot out."""

    def beats(self, d):
        return {"n": self.cue("DIMAAG", d * 0.66)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "tick"), (0.5, "tock"), (1.0, "tick"), (1.5, "tock"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["n"]
        op = u >= 0
        ctx.save()
        ctx.translate(*pc.shake(tq, b["n"], amp=14))
        pc.cam(ctx, 540, 1000, lerp(1.0, 1.10, clamp(tq / b["n"])) if not op else lerp(1.22, 1.30, clamp(u)), k=0.3, ay=1040)
        bistar(ctx, tq, "shock" if op else "shut", look=(0, -0.3))
        if op:                                               # what is going on in his head
            q = _ease(u / 0.5)
            for k in range(14):
                an = -math.pi * (0.04 + 0.92 * k / 13)
                r0, r1 = 250, 250 + (190 + 70 * (k % 3)) * q
                line(ctx, [(540 + r0 * math.cos(an), 930 + r0 * math.sin(an)), (540 + r1 * math.cos(an), 930 + r1 * math.sin(an))],
                     hexc(("#FFD24A", "#FF7AA8", "#6AD8F0")[k % 3]), 13)
            for k, (kind, x, y, an) in enumerate((("log", 200, 640, -0.3), ("haar", 890, 650, 0.28), ("aage", 150, 1020, -0.12), ("x", 940, 1050, 0.16))):
                card(ctx, lerp(540, x, q), lerp(850, y, q), 0.72 * q + 0.01, an, kind, "", bar=("#E8486A", "#E08A1E", "#6A5AE0", "#2EA88A")[k])
        ctx.restore()
        if not op:
            ghadi(ctx, 540, 360, 1.25, tq)
            pc.label(ctx, 540, 1480, ["AANKHEN", "BAND"], t - self.cue("AANKHEN", d * 0.35), size=112, bg="#FFF2D0", seed=1)
        else:
            pc.label(ctx, 540, 330, ["DIMAAG", "CHAALU"], u + 0.12, red=("DIMAAG",), size=136, seed=2)
        pc.grain(ctx)


class Tabs(Cued):
    """He sits up holding his head: each worry opens as a card, then copies of them fill the room."""

    def beats(self, d):
        return {"b": self.cue("HAAR", d * 0.36), "c": self.cue("SAB", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "pop"), (b["b"], "pop"), (b["c"], "pop")] + [(b["c"] + 0.4 + 0.12 * k, "tick") for k in range(6)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        s = 1.32
        feet = 2020
        ctx.save()
        pc.cam(ctx, 540, 1060, lerp(1.0, 1.10, clamp(tq / d)), k=0.1)
        kamra(ctx, tq)
        r = random.Random(77)
        n = int(26 * clamp((tq - b["c"] - 0.35) / max(0.5, d - b["c"] - 0.5)))
        for k in range(n):                                   # the flood of more tabs, behind him
            card(ctx, r.uniform(20, 1060), r.uniform(520, 1500), r.uniform(0.42, 0.62), r.uniform(-0.35, 0.35), ("log", "haar", "aage", "x")[k % 4], "",
                 bar=("#E8486A", "#E08A1E", "#6A5AE0", "#2EA88A")[k % 4])
        glow(ctx, 540, 980, 420, hexc("#8A9AFF"), 0.35)
        lk = ((-0.7, 0.5), (0.8, 0.2), (-0.8, -0.3))[0 if tq < b["b"] else 1 if tq < b["c"] else 2]
        piece(ctx, lambda: yuva(ctx, 540, s, tq, mood="shock" if tq > b["c"] else "sad", joints=SIR_PAKDA, down=True, feet=feet - 226 * s, look=lk, shiver=0.3), 540, tq,
              s=s, feet=feet - 226 * s, wide=1.1, seed=1)
        palang(ctx, tq)
        for (kind, txt, x, y, an, bar), at in zip(CARDS, (0.05, b["b"], b["c"])):
            u = tq - at
            if u >= 0:
                k = _ease(u / 0.25)
                card(ctx, x, y + 10 * math.sin(tq * 2 + x), lerp(0.3, 1.02, k), an + 0.25 * (1 - k), kind, txt, bar=bar)
        ctx.restore()
        pc.label(ctx, 540, 320, [f"{3 + n}", "TAB", "KHULE"] if n else ["OVERTHINKING"], t + 0.1, red=(f"{3 + n}", "OVERTHINKING"), size=124, seed=3)
        pc.tear_in(ctx, t, col="#35347A")
        pc.grain(ctx)


class Nayi(Cued):
    """A torn line down the middle: him at 3 a.m., Arjun on the field, one and the same look."""

    def events(self, d):
        return [(0.02, "whoosh"), (0.45, "boom")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        s = 1.0
        u = _ease((tq - 0.15) / 0.45)
        ctx.save()
        pc.cam(ctx, 540, head_y(s) + 60, lerp(1.9, 2.05, clamp(tq / d)), k=1.0, ay=1060)
        kamra(ctx, tq)
        piece(ctx, lambda: yuva(ctx, 424, s, tq, mood="sad", look=(0.2, 0)), 424, tq, s=s, seed=1)
        ctx.restore()
        r = random.Random(62)
        edge = [(lerp(1140, 540, u) + r.uniform(-14, 14), y) for y in range(-20, H + 60, 46)]
        ctx.save()
        ctx.move_to(W + 60, -40)
        for q in edge:
            ctx.line_to(*q)
        ctx.line_to(W + 60, H + 60)
        ctx.close_path()
        ctx.clip()
        pc.cam(ctx, 540, head_y(s) + 60, lerp(1.9, 2.05, clamp(tq / d)), k=1.0, ay=1060)
        kuru(ctx, tq, warm=0.3)
        piece(ctx, lambda: veer(ctx, 668, s, tq, mood="fear", pose="stand", look=(-0.2, 0)), 668, tq, s=s, seed=2)
        ctx.restore()
        line(ctx, edge, pc.PAPER, 12)
        pc.label(ctx, 270, 1500, ["AAJ"], t - 0.05, size=112, bg="#C8D0FF", seed=4)
        pc.label(ctx, 800, 1500, ["MAHABHARAT"], t - 0.55, size=76, seed=5)
        pc.label(ctx, 540, 320, ["ULJHAN", "NAYI", "NAHI"], t - 0.02, red=("ULJHAN",), size=116, seed=6)
        pc.tear_in(ctx, t, col="#241F58")
        pc.grain(ctx)


class ArjunRath(Cued):
    """The chariot halts between the armies; KRISHNA: Arjun, hands joined, looks up at him."""

    def beats(self, d):
        return {"k": self.cue("KRISHNA", d * 0.36)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shankh"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        z = _ease((tq - b["k"]) / 0.6)
        pc.cam(ctx, 540, lerp(1060, 960, z), lerp(1.0, 1.30, z) + 0.03 * tq / d, k=0.3, ay=1080)
        kuru(ctx, tq, warm=0.55)
        rath_back(ctx, 560, tq, 0.95)
        piece(ctx, lambda: krishna(ctx, 330, 0.98, tq, look=0.5, halo=0.9, feet=1500), 330, tq, s=0.98, wide=1.2, feet=1500, seed=3)
        piece(ctx, lambda: veer(ctx, 740, 0.94, tq, mood="fear", pose="namaste", look=(-0.9, -0.2), feet=1500), 740, tq, s=0.94, feet=1500, seed=2)
        rath_front(ctx, 560, tq, 1.0)
        ctx.restore()
        pc.label(ctx, 540, 320, ["ARJUN", "KA", "BHI", "YAHI", "HAAL"], t - 0.02, red=("ARJUN",), size=92, seed=7)
        pc.tear_in(ctx, t, col="#D8743E")
        pc.grain(ctx)


GHERA = ((-190, -650), (-270, -590), (190, -650), (270, -590))        # arms thrown wide to hold the wind
JAKAD = ((-150, -560), (-30, -620), (150, -560), (30, -640))          # they close on nothing


class Hawa(Cued):
    """MAN: ribbons of wind rush past him; HAWA: his arms close and hold nothing."""

    def beats(self, d):
        return {"h": self.cue("HAWA", d * 0.36)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.5, "whoosh"), (b["h"], "whoosh"), (b["h"] + 0.6, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        q = _ease((tq - b["h"]) / 0.35) * (1 - _ease((tq - b["h"] - 0.9) / 0.35))
        J = tuple((lerp(a[0], c[0], q), lerp(a[1], c[1], q)) for a, c in zip(GHERA, JAKAD))
        s, feet = 1.04, 1770
        ctx.save()
        pc.cam(ctx, 540, 1060, lerp(1.0, 1.10, clamp(tq / d)), k=0.3)
        ctx.rotate(0.012 * math.sin(tq * 5))
        maidan_hawa(ctx, tq)
        hawa(ctx, tq, seed=5)
        piece(ctx, lambda: veer(ctx, 540, s, tq, mood="fear", joints=J, look=(0.6 * math.sin(tq * 5), 0), shiver=0.35, feet=feet), 540, tq, s=s, wide=1.15, seed=2, feet=feet)
        hawa(ctx, tq + 0.3, seed=9, front=True)
        ctx.restore()
        pc.bits(ctx, tq * 4, n=18, seed=46, cols=("#A8D87A", "#FFE08A", "#E8A85A"), fall=30, drift=260, size=(8, 16))
        pc.label(ctx, 540, 320, ["MAN", "KO", "ROKNA"], t - 0.02, red=("MAN",), size=120, seed=8)
        pc.label(ctx, 540, 480, ["HAWA", "SE", "BHI", "KATHIN"], t - b["h"], red=("KATHIN",), size=100, bg="#FFF2D0", seed=9)
        pc.tear_in(ctx, t, col="#A06A3E")
        pc.grain(ctx)


DOR = ((-126, -570), (-110, -464), (160, -620), (196, -716))           # the hand that holds the string


class Abhyas(Cued):
    """Krishna's smile; MAN: the kite of the mind runs wild; ABHYAAS: the same string, a steady hand, and it flies straight."""

    def beats(self, d):
        return {"m": self.cue("CHANCHAL", d * 0.3), "a": self.cue("ABHYAAS", d * 0.58)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["m"], "whoosh"), (b["m"] + 0.5, "whoosh"), (b["a"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["m"]:
            s = 1.0
            pc.cam(ctx, 540, head_y(s) + 70, lerp(1.75, 1.95, clamp(tq / b["m"])), k=1.0, ay=1080)
            neela_gagan(ctx, tq)
            pc.rays(ctx, 540, 860, 22, 900, "#FFE08A", "#FFF4D0", rot=tq * 0.2, a=0.3)
            piece(ctx, lambda: krishna(ctx, 540, s, tq, halo=1.0), 540, tq, s=s, wide=1.2, seed=3)
            ctx.restore()
            pc.label(ctx, 540, 320, ["DAANTA", "NAHI"], t - 0.05, red=("NAHI",), size=128, seed=10)
        else:
            u = tq - b["m"]
            calm = _ease((tq - b["a"]) / 0.9)
            w = 1 - calm
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.06, clamp(u / 3)), k=0.1)
            neela_gagan(ctx, tq)
            kx = 800 + 150 * w * math.sin(tq * 5.2) + 14 * math.sin(tq * 1.2)
            ky = 800 + 130 * w * math.cos(tq * 7.1) + 10 * math.sin(tq * 1.7)
            ka = 0.9 * w * math.sin(tq * 6.3) + 0.12
            hx, hy = 330 + 196 * 1.06, FG - (716 + 26) * 1.06
            ctx.move_to(hx, hy)
            ctx.curve_to(hx + 60 + 130 * w * math.sin(tq * 6), hy + 60 * w, kx - 90 * w, ky + 170, kx, ky)
            stroke(ctx, hexc("#8A2A1E"), 6)
            pc.cutout(ctx, lambda: patang(ctx, kx, ky, ka, 1.45, tq, w), edge=5)
            piece(ctx, lambda: krishna(ctx, 330, 1.06, tq, joints=DOR, kinds=("relaxed", "fist"), look=0.5, halo=1.0), 330, tq, s=1.06, wide=1.2, seed=3)
            ctx.restore()
            if tq < b["a"]:
                pc.label(ctx, 540, 320, ["MAN", "CHANCHAL", "HAI"], u, red=("CHANCHAL",), size=112, seed=11)
            else:
                pc.label(ctx, 540, 320, ["ABHYAAS"], t - b["a"], red=("ABHYAAS",), size=150, seed=12)
                pc.label(ctx, 770, 1440, ["VASH", "MEIN"], t - b["a"] - 0.6, size=110, bg="#FFF2D0", seed=13)
            pc.tear_in(ctx, u, col="#5AB0C0")
        pc.tear_in(ctx, t, col="#3A6A84")
        pc.grain(ctx)


def lota(c, tq, pour=1.0):
    """The brass pot in both hands, tipped, water falling to +x."""
    c.save()
    c.translate(16, -540)
    c.rotate(0.75 * pour)
    form(c, [(-20, -56), (20, -56), (16, -36), (44, -8), (34, 34), (0, 44), (-34, 34), (-44, -8), (-16, -36)], hexc("#FFD98A"), hexc("#9A5A14"), (-40, -50), (40, 40), k=0.16, w=1.8,
         blobs=[(-16, -4, 12, 18, (1, 1, 1), 0.7)])
    form(c, [(-28, -66), (28, -66), (24, -52), (-24, -52)], GOLD_L, GOLD_D, (-28, 0), (28, 0), k=0.05, w=1.2)
    c.restore()


class Karm(Cued):
    """The boy waters a sapling with Krishna behind him; PHAL: the golden fruit drifts up and away, he goes on watering."""

    def beats(self, d):
        return {"k": self.cue("KARM", d * 0.42), "p": self.cue("PHAL", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["k"], "ghanti"), (b["p"], "shimmer"), (b["p"] + 0.3, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        g = _ease((tq - b["k"] + 0.3) / 1.6)
        up = _ease((tq - b["p"]) / 1.0)
        ctx.save()
        pc.cam(ctx, 540, 1080, lerp(1.0, 1.08, clamp(tq / d)), k=0.1)
        baagh(ctx, tq)
        kx = 250
        piece(ctx, lambda: krishna(ctx, kx, 0.96, tq, look=0.5, halo=0.9, feet=1560), kx, tq, s=0.96, wide=1.2, feet=1560, seed=3)
        px, py = 860, 1700
        phal(ctx, lerp(840, 880, up) + 8 * math.sin(tq * 2), lerp(1040, 800, up) + 10 * math.sin(tq * 1.5), 72, tq)
        paudha(ctx, px, py, 1.35, g, tq)
        s = 1.0
        yx, feet = 590, 1700
        for k in range(12):                                  # the water
            q = (tq * 2.2 + k / 12) % 1
            circle(ctx, lerp(yx + 64 * s, px - 14, q), feet - 226 * s + (-540 + 226) * s + 226 * s - 30 + 250 * q * q, 9, hexc("#BFEFFF"), 0.95)
        piece(ctx, lambda: yuva(ctx, yx, s, tq, mood="smile", joints=JHUKA, down=True, feet=feet, look=(0.7, 0.8), front=lambda c: lota(c, tq)), yx, tq, s=s, feet=feet, seed=1)
        ctx.restore()
        if tq < b["k"]:
            pc.label(ctx, 540, 320, ["GEETA", "2.47"], t - 0.05, red=("2.47",), size=124, seed=14)
        else:
            pc.label(ctx, 540, 320, ["KARM", "TUMHARA"], t - b["k"], red=("KARM",), size=124, seed=15)
            pc.label(ctx, 720, 490, ["PHAL", "NAHI"], t - b["p"], red=("NAHI",), size=108, bg="#FFF2D0", seed=16)
        pc.tear_in(ctx, t, col="#2A7AA8")
        pc.grain(ctx)


class Subah(Cued):
    """The cards shrink into paper birds and leave by the window; KAL: sunlight, a desk, one box to tick; POORE: the tick."""

    def beats(self, d):
        return {"k": self.cue("SUBAH", d * 0.5), "p": self.cue("POORE", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (0.5, "whoosh"), (1.0, "whoosh"), (b["k"], "ghanti"), (b["p"], "pop")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["k"]:
            s, feet = 1.32, 2020
            pc.cam(ctx, 540, 1060, lerp(1.08, 1.0, clamp(tq / b["k"])), k=0.1)
            kamra(ctx, tq)
            piece(ctx, lambda: yuva(ctx, 400, s, tq, mood="hope", joints=REST, down=True, feet=feet - 226 * s, look=(0.8, -0.5)), 400, tq, s=s, feet=feet - 226 * s, seed=1)
            palang(ctx, tq)
            r = random.Random(78)
            for k in range(11):                              # cards -> birds -> window
                at = 0.1 + 0.11 * k
                q = clamp((tq - at) / 0.95)
                x0, y0 = r.uniform(60, 1000), r.uniform(620, 1560)
                if q >= 1:
                    continue
                e = q * q * (3 - 2 * q)
                x, y = lerp(x0, 800, e) + 60 * math.sin(e * 5 + k), lerp(y0, 700, e)
                if q < 0.28:
                    card(ctx, x, y, 0.62 * (1 - q * 1.6), 0.1 * math.sin(k), ("log", "haar", "aage", "x")[k % 4], "", bar=("#E8486A", "#E08A1E", "#6A5AE0", "#2EA88A")[k % 4])
                else:
                    f = math.sin(tq * 16 + k)
                    z = lerp(1.25, 0.35, e)
                    ctx.save()
                    ctx.translate(x, y)
                    ctx.scale(z, z)
                    for dd in (-1, 1):
                        form(ctx, [(0, 0), (dd * 40, -34 * f - 14), (dd * 88, -46 * f), (dd * 38, 12)], hexc("#FFF9EC"), hexc("#C8C0E0"), (0, -40), (0, 20), k=0.1, w=1.5)
                    form(ctx, [(-10, 16), (0, -30), (10, 16), (0, 30)], hexc("#FFFDF6"), hexc("#B8B0D8"), (0, -30), (0, 30), k=0.1, w=1.5)
                    ctx.restore()
            ctx.restore()
            pc.label(ctx, 540, 320, ["CHINTA", "CHHOD", "DO"], t - 0.05, red=("CHHOD",), size=124, seed=17)
        else:
            u = tq - b["k"]
            s = 1.22
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.07, clamp(u / 2)), k=0.1)
            kamra(ctx, tq, day=1.0)
            pc.rays(ctx, 800, 800, 20, 1500, "#FFF4C0", "#FFE08A", rot=0.1 * tq, a=0.20)
            piece(ctx, lambda: yuva(ctx, 470, s, tq, mood="smile", joints=JHUKA, feet=1880, look=(0.3, 0.9)), 470, tq, s=s, feet=1880, seed=1)
            pc.torn_layer(ctx, 1390, "#B8703A", seed=461, amp=4, jag=3, shadow=0.45)
            pc.torn_layer(ctx, 1500, "#8A4A24", seed=462, amp=4, jag=3, shadow=0.3)

            def note():
                ctx.save()
                ctx.translate(540, 1530)
                ctx.rotate(-0.03)
                rrect(ctx, -330, -130, 660, 260, 16)
                rgba(ctx, hexc("#FFFBEA"))
                ctx.fill()
                for k in range(4):
                    line(ctx, [(-310, -70 + 60 * k), (310, -70 + 60 * k)], hexc("#A8C8E8"), 3)
                rrect(ctx, -280, -62, 124, 124, 16)
                stroke(ctx, hexc("#2A2350"), 12)
                q = clamp((tq - b["p"]) / 0.25)
                if q > 0:
                    pts = [(-256, 0), (-222, 38), (-136, -84)]
                    line(ctx, [pts[0], pts[1]] if q < 0.5 else pts, hexc("#1EA85A"), 26)
                text(ctx, "BAS 1 KAAM", 88, 0, 88, hexc("#2A2350"), font=CAPTION_FONT, bold=False)
                ctx.restore()
            pc.cutout(ctx, note, edge=5)
            ctx.restore()
            pc.label(ctx, 540, 320, ["KAL", "SUBAH"], u, red=("SUBAH",), size=140, seed=18)
            pc.label(ctx, 540, 480, ["POORE", "MAN", "SE"], t - b["p"], red=("MAN",), size=108, bg="#FFF2D0", seed=19)
            pc.tear_in(ctx, u, col="#241F58")
        pc.tear_in(ctx, t, col="#4A3A7A")
        pc.grain(ctx)


class Sawaal(Cued):
    """The bed from above again, his face at peace, a peacock feather by it; KAUN: the question."""

    def beats(self, d):
        return {"k": self.cue("KAUN", d * 0.34)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "shimmer"), (b["k"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.16, 1.04, clamp(tq / d)), k=0.3, ay=1040)
        bistar(ctx, tq, "peace", pankh=True)
        glow(ctx, 860, 860, 260, hexc("#8AE8D8"), 0.25)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=48, cols=("#FFE08A", "#C8D8FF", "#FFF2D0"), fall=-50, drift=30, size=(4, 9), a=0.8)
        pc.label(ctx, 540, 320, ["AAPKI", "NEEND"], t - 0.02, red=("NEEND",), size=136, seed=20)
        pc.label(ctx, 540, 490, ["KAUN", "SI", "BAAT", "UDAATI", "HAI?"], t - b["k"], red=("UDAATI",), size=88, bg="#FFF2D0", seed=21)
        pc.tear_in(ctx, t, col="#F0B070")
        pc.grain(ctx)


SCENES = [Hook, Tabs, Nayi, ArjunRath, Hawa, Abhyas, Karm, Subah, Sawaal]
SCENE_CLASSES = {"hook": Hook, "tabs": Tabs, "nayi": Nayi, "arjun": ArjunRath, "hawa": Hawa, "abhyas": Abhyas, "karm": Karm, "subah": Subah, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Raat 3 Baje Overthinking? Krishna Ka Jawab, Geeta 6.35 #shorts",
        "Overthinking Kaise Roke? Krishna Ne Arjun Se Kya Kaha #shorts",
        "Man Ko Shaant Kaise Kare? Arjun Ka Sawaal, Geeta 6.34 #shorts",
    ],
    "thumb_text": "DIMAAG CHAALU",
    "queries": ["overthinking kaise roke", "krishna overthinking", "geeta 6.35"],
    "description": (
        "Raat 3 baje overthinking kaise roke? Krishna ne Arjun ko Geeta 6.35 mein kya jawab diya.\n"
        "Krishna, overthinking aur Geeta: Arjun ne bhi kaha tha ki man ko rokna hawa ko rokne se bhi kathin hai.\n\n"
        "Krishna ne daanta nahi. Bole, man chanchal hai, par abhyaas aur vairagya se vash mein aata hai. Aur karm par adhikaar hai, phal par "
        "nahi. To aaj raat phal ki chinta chhodiye, kal subah bas ek kaam, poore man se.\n\n"
        "Srot: Shrimad Bhagavad Gita 6.34, 6.35 aur 2.47. Aaj ke zamaane wala ladka kalpanik hai. Agar neend ya chinta ki pareshani lambe "
        "samay se hai, to kisi apne se ya doctor se zaroor baat karein.\n\n"
        "Aapki neend kaun si baat udaati hai? Comment mein likhiye."
    ),
    "tags": ["overthinking kaise roke", "overthinking", "krishna overthinking", "geeta 6.35", "geeta 6.34", "man ko shaant kaise kare", "krishna arjun samvad",
             "geeta updesh", "karm karo phal ki chinta mat karo", "गीता उपदेश", "मन को शांत कैसे करें", "divya rahasya"],
    "hashtags": ["#Shorts", "#BhagavadGita", "#Overthinking"],
    "pinned_comment": "Raat ko sabse zyada kaun si baat sochte ho: career, rishte ya log kya kahenge? Ek shabd mein likhiye 👇",
}


def thumbnail(ctx):
    tq = 0.5
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.24, k=0.3, ay=1130)
    bistar(ctx, tq, "shock", look=(0, -0.2))
    for k, (kind, x, y, an) in enumerate((("log", 190, 760, -0.25), ("haar", 890, 760, 0.25), ("aage", 170, 1130, -0.12), ("x", 920, 1140, 0.14))):
        card(ctx, x, y, 0.80, an, kind, "", bar=("#E8486A", "#E08A1E", "#6A5AE0", "#2EA88A")[k])
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 640)
    g.add_color_stop_rgba(0, 0.03, 0.02, 0.12, 0.92)
    g.add_color_stop_rgba(1, 0.03, 0.02, 0.12, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 640)
    ctx.fill()
    for txt, y, size, c, sw in (("DIMAAG", 200, 220, (1, 1, 1), 18), ("CHAALU!", 420, 220, GOLD_A, 22)):
        w = text_width(ctx, txt, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, txt, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    ghadi(ctx, 540, 1690, 1.5, 0.0)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
