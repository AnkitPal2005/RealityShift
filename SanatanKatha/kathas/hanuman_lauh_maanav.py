"""Hanuman Ji Ke Saamne Lauh Maanav (~33 s, 9 scenes). PAPER CUT-OUT, imagined crossover fight, no contest at any point.

User's idea (28 Dec 2026): Hanuman ji against a red-gold iron-suit hero who has nothing to answer him with. The suit is this
channel's own drawing (crested helmet, hexagon core), no Marvel logo. The user chose to say "Iron Man" in the narration and label;
title and tags leave the name out, the description carries a not-affiliated line.

  1. hook    - Face-off; AUR YAHI: Hanuman ji's calm face
  2. repulsor - Palm beam splashes on his chest, falls as petals
  3. missile  - Shoulder missiles; the gada turns them to ash
  4. ghamasan - Fist against fist, then every punch stops on his palm
  5. ungli    - Unibeam from the chest; one finger stops it
  6. vajra    - Close-up through Indra's lightning
  7. poonch   - The tail coils round the suit, lifts it high and slams it down; the suit bursts
  8. sharan   - Unmasked, kneeling; Hanuman ji forgives him; RAM NAAM
  9. sawaal   - Viraat Hanuman ji over the sunrise; JAI SHRI RAM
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
from core import bajrang as bj
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core.engine import circle, line, rgba
from core.hastinapur import NAMASTE
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, soft, stroke

from kathas.eklavya_drona import _paper, jl
from kathas.geeta_niyam_01_phone import GOLD_A

# ============================================================ settings
TOPIC = "HANUMAN JI KE SAAMNE LAUH MAANAV KALPANIK YUDDH"
OUTPUTS = {"edge": "hanuman_lauh_maanav_short.mp4", "files": "hanuman_lauh_maanav_short.mp4"}
MUSIC_STYLE = "march"
MUSIC_BPM = 112
MUSIC_SEED = 4905
MUSIC_VOLUME = 0.14
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True
LENGTH_TEST_SECONDS = 34      # ~30 s per Short (user, 28 Dec 2026)
LENGTH_TEST_WORDS = 100


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles: torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Valmiki Ramayan, Kishkindha Kand, Sarga 66: as a child Hanuman was struck by Indra's vajra; Indra, seeing him unhurt by the "
    "blow, gave him the boon of death only at his own will (valmikiramayan.net, read 28 Dec 2026).",
    "Hanuman Chalisa: 'bhoot pishaach nikat nahin aavai, Mahaveer jab naam sunaavai' and 'Ram rasayan tumhare paasa' - his "
    "strength rests on Ram's name.",
    "Note: the fight is imagined and is no scripture story; the opening label and description say KALPANIK KATHA. The suit is an "
    "original design.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Face-off: calm Hanuman ji and the iron-suit man with a glowing palm; Hanuman ji's face",
     "vo": [("punch", [("आयरन मैन ने हनुमान जी को ललकारा,", "IRON MAN NE HANUMAN JI KO LALKAARA,"),
                       ("और यही उसकी भूल थी!", "AUR YAHI USKI BHOOL THI!")], 0.10)]},
    {"key": "repulsor", "text": "", "visual": "A repulsor beam from his palm splashes on Hanuman ji's chest and turns to petals",
     "vo": [("fast", [("उसने रिपल्सर बीम दागी।", "USNE REPULSOR BEAM DAAGI."),
                      ("हनुमान जी हिले तक नहीं।", "HANUMAN JI HILE TAK NAHI.")], 0.08)]},
    {"key": "missile", "text": "", "visual": "Shoulder missiles rain down; the swinging gada turns them all to ash",
     "vo": [("fast", [("फिर मिसाइलों की बौछार!", "PHIR MISSILON KI BAUCHHAAR!"),
                      ("गदा घूमी, और सब राख!", "GADA GHOOMI, AUR SAB RAAKH!")], 0.08)]},
    {"key": "ghamasan", "text": "", "visual": "Fist against fist at full speed; then every punch stops on Hanuman ji's open palm",
     "vo": [("punch", [("घमासान युद्ध छिड़ा।", "GHAMASAN YUDDH CHHIDA."),
                       ("उसका हर घूंसा हनुमान जी ने हथेली पर रोका।", "USKA HAR GHOONSA HANUMAN JI NE HATHELI PAR ROKA.")], 0.08)]},
    {"key": "ungli", "text": "", "visual": "Above the clouds: the unibeam from his chest stopped by one finger",
     "vo": [("fast", [("आखिर में छोड़ी यूनिबीम।", "AAKHIR MEIN CHHODI UNIBEAM."),
                      ("एक उंगली से रुक गई।", "EK UNGLI SE RUK GAYI.")], 0.08)]},
    {"key": "vajra", "text": "", "visual": "Hanuman ji's close-up while lightning breaks around him",
     "vo": [("low", [("जो इंद्र का वज्र सह गए,", "JO INDRA KA VAJRA SAH GAYE,"),
                     ("उनका लोहा क्या बिगाड़ता?", "UNKA LOHA KYA BIGAADTA?")], 0.08)]},
    {"key": "poonch", "text": "", "visual": "Hanuman ji's tail coils round the suit, lifts it and slams it down; it bursts into scraps",
     "vo": [("punch", [("बस पूंछ में लपेटकर पटका,", "BAS POONCH MEIN LAPETKAR PATKA,"),
                       ("और कवच चूर-चूर हो गया।", "AUR KAVACH CHOOR-CHOOR HO GAYA.")], 0.08)]},
    {"key": "sharan", "text": "", "visual": "The unmasked man kneels with folded hands; Hanuman ji blesses him",
     "vo": [("tell", [("वह घुटनों पर आ गया।", "VAH GHUTNON PAR AA GAYA.")], 0.08),
            ("awe", [("हनुमान जी बोले— शक्ति कवच में नहीं,", "HANUMAN JI BOLE— SHAKTI KAVACH MEIN NAHI,"),
                     ("राम नाम में है।", "RAM NAAM MEIN HAI.")], 0.10)]},
    {"key": "sawaal", "text": "", "visual": "Viraat Hanuman ji with his gada over the sunrise",
     "vo": [("ask", [("हनुमान जी के सामने कौन टिक सकता है?", "HANUMAN JI KE SAAMNE KAUN TIK SAKTA HAI?"),
                     ("जय श्री राम लिखो।", "JAI SHRI RAM LIKHO.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)

# No voice-over (user, 28 Dec 2026): the song is added in the YouTube app. Shot lengths in beats, for core/novoice.py.
SONG_BEATS = {"hook": [4, 2], "repulsor": [4, 3], "missile": [4, 4], "ghamasan": [4, 6], "ungli": [3, 4], "vajra": [3, 2], "poonch": [6, 4],
              "sharan": [3, 4, 3], "sawaal": [3, 4]}
HOT = hot_words({"HANUMAN": GOLD_A, "RAM": GOLD_A, "KAVACH": hexc("#FF8A80")})

FG = 1660
LABELS = False                # user, 28 Dec 2026: no text on screen at all


def label(*a, **kw):
    if LABELS:
        pc.label(*a, **kw)



def head_y(s, feet=FG):
    return feet - 800 * s


def _ease(u):
    return ease_out_cubic(clamp(u))


# ============================================================ cast
RED = (hexc("#FF7058"), hexc("#C41A24"), hexc("#4A0610"))
SUITG = (hexc("#FFE9A0"), hexc("#E0A42C"), hexc("#74480A"))
DARK = (hexc("#6A6E7C"), hexc("#34363F"), hexc("#121318"))
CORE = hexc("#9AF0FF")
MAN_SKIN = (hexc("#F0C49C"), hexc("#C48E62"), hexc("#6E4426"))


def head_man(ctx, t):
    """The man inside: short tousled hair, clean-shaven, a small bruise-free ordinary face."""
    hi, lo = hexc("#5A3A26"), hexc("#1E100A")
    form(ctx, [(-48, -14), (-54, -52), (-34, -84), (-8, -78), (10, -94), (36, -82), (54, -50), (48, -14), (38, -38), (16, -50), (-6, -42), (-34, -44)],
         hi, lo, (-40, -90), (40, -14), k=0.16, w=1.1)


p.CAST["man_lm"] = (MAN_SKIN, p.SARI, p.BLOUSE)
p.HEADS["man_lm"] = head_man

STAND = ((-126, -570), (-110, -464), (126, -570), (110, -464))
AIM = ((-150, -580), (-150, -460), (178, -660), (272, -690))
AIM2 = ((-190, -650), (-240, -700), (190, -650), (240, -700))
FLYP = ((-170, -590), (-214, -470), (170, -590), (214, -470))
BOUND = ((-116, -580), (-96, -470), (116, -580), (96, -470))


def hanu(ctx, x, s, t, mood="calm", joints=bj.HIPS, kinds=("fist", "fist"), flip=False, feet=FG, **kw):
    """Hanuman ji: the muscular rig (core/bajrang.py)."""
    bj.bajrang(ctx, x, feet, s, t, mood, joints, kinds, flip=flip, **kw)


def _plate(c, pts, col, y0, y1, k=0.1, w=1.6):
    form(c, pts, col[0], col[2], (pts[0][0], y0), (pts[len(pts) // 2][0], y1), k=k, w=w)


def suit(ctx, x, s, t, joints=STAND, kinds=("fist", "fist"), flip=False, feet=FG, down=False, fly=False, power=1.0, palm=0.0, bare=False,
         shock=False, rot=0.0, mood="sad", headless=False):
    """The iron-suit man, own design: red shell, gold thighs / forearms / face, a crested helmet and a hexagon core.
    power = brightness of core and eyes; palm = glow in the palms; bare = helmet gone, plates cracked."""
    R, G = (RED, SUITG) if power > 0.2 else (tuple(mix(c, (0.2, 0.2, 0.22), 0.45) for c in RED), tuple(mix(c, (0.25, 0.25, 0.25), 0.45) for c in SUITG))
    ctx.save()
    ctx.translate(x, feet + (226 * s if down else 0))
    ctx.scale(-s if flip else s, s)
    if rot:
        ctx.translate(0, -560)
        ctx.rotate(rot)
        ctx.translate(0, 560)
    # ---- legs
    for d in (-1, 1):
        if down:
            m.tube(ctx, [(d * 34, -446), (d * 62, -360), (d * 74, -262)], [40, 36, 30], G, layers=12)
            _plate(ctx, [(d * 40, -300), (d * 108, -300), (d * 112, -244), (d * 74, -222), (d * 38, -244)], R, -300, -222, k=0.16)
            continue
        kx, ax = (d * 40, d * 34) if fly else (d * 46, d * 50)
        m.tube(ctx, [(d * 34, -450), (kx, -350), (kx, -256)], [42, 38, 30], G, layers=12)
        m.tube(ctx, [(kx, -240), (ax + d * 4, -160), (ax, -60)], [31, 35, 27], R, layers=12)
        _plate(ctx, [(kx - 30, -276), (kx, -296), (kx + 30, -276), (kx + 26, -232), (kx, -214), (kx - 26, -232)], R, -296, -214, k=0.14)
        line(ctx, [(ax - 20, -128), (ax + 20, -128)], G[1], 8)
        if fly:                                              # pointed boots with a flame
            _plate(ctx, [(ax - 26, -70), (ax + 26, -70), (ax + 18, -4), (ax - 18, -4)], R, -70, 0)
            fl = 150 + 40 * math.sin(t * 40 + d)
            form(ctx, [(ax - 17, -4), (ax + 17, -4), (ax + 8, fl * 0.5), (ax, fl), (ax - 8, fl * 0.5)], hexc("#FFFFFF"), hexc("#FF8A1E"), (ax, 0), (ax, fl), w=0)
        else:
            _plate(ctx, [(ax - 28, -74), (ax + 28, -74), (ax + 34 + 10 * (d > 0), -8), (ax - 34 - 10 * (d < 0), -8)], R, -74, -8)
            line(ctx, [(ax - 38, -6), (ax + 38, -6)], G[2], 9)
    # ---- body
    _plate(ctx, [(-56, -474), (56, -474), (62, -430), (22, -392), (-22, -392), (-62, -430)], R, -474, -392)
    form(ctx, [(-60, -712), (60, -712), (116, -694), (104, -600), (72, -540), (62, -462), (-62, -462), (-72, -540), (-104, -600), (-116, -694)],
         R[0], R[2], (-90, -700), (90, -470), k=0.1, w=2, blobs=[(-52, -664, 40, 20, (1, 1, 1), 0.30)])
    for k in range(3):                                       # gold ribs
        y = -534 + 24 * k
        _plate(ctx, [(-50 + 3 * k, y), (50 - 3 * k, y), (46 - 3 * k, y + 17), (-46 + 3 * k, y + 17)], G, y, y + 17, k=0.04, w=1)
    for d in (-1, 1):
        line(ctx, [(d * 34, -706), (d * 62, -640), (d * 54, -556)], R[2], 3.5, 0.8)
        _plate(ctx, [(d * 44, -712), (d * 92, -706), (d * 84, -678), (d * 52, -684)], G, -712, -678, k=0.08, w=1)
    hx = [(33 * math.cos(math.pi / 6 + k * math.pi / 3), -626 + 33 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
    form(ctx, hx, G[0], G[2], (-30, -656), (30, -596), k=0.02, w=1.6)
    pul = power * (0.85 + 0.15 * math.sin(t * 9))
    form(ctx, [(x0 * 0.68, -626 + (y0 + 626) * 0.68) for x0, y0 in hx], mix(DARK[1], (1, 1, 1), pul), mix(DARK[2], CORE, pul), (0, -650), (0, -604), k=0.02, w=0.8)
    if power > 0.2:
        soft(ctx, 0, -626, 74, 74, CORE, 0.45 * pul)
    if bare:                                                 # cracks and lost plates: dark under-suit shows through
        for pts in ([(-96, -676), (-52, -690), (-58, -640), (-88, -620)], [(26, -560), (64, -574), (58, -508), (34, -520)]):
            form(ctx, pts, DARK[0], DARK[2], pts[0], pts[2], k=0.02, w=1.2)
        for pts in ([(-20, -700), (-34, -660), (-14, -640), (-40, -596)], [(70, -690), (50, -656), (74, -630)]):
            line(ctx, pts, hexc("#1A0408"), 4)
    # ---- head
    if not headless:
        ctx.save()
        ctx.translate(0, -800)
        ctx.rotate(0.02 * math.sin(t * 1.7))
        if bare:
            p.face(ctx, t, "man_lm", mood)
            _plate(ctx, [(-48, 74), (48, 74), (58, 100), (-58, 100)], R, 74, 100, k=0.1)
        else:
            _plate(ctx, [(-30, 50), (30, 50), (40, 96), (-40, 96)], DARK, 50, 96)
            form(ctx, [(-50, -6), (-56, -48), (-36, -84), (0, -96), (36, -84), (56, -48), (50, -6), (48, 34), (28, 62), (-28, 62), (-48, 34)], R[0], R[2],
                 (-44, -90), (46, 60), k=0.14, w=2, blobs=[(-24, -70, 20, 12, (1, 1, 1), 0.4)])
            form(ctx, [(-8, -92), (0, -132), (8, -92), (7, -44), (-7, -44)], G[0], G[2], (-8, -130), (8, -44), k=0.1, w=1.4)      # crest: ours
            form(ctx, [(-37, -34), (-10, -40), (0, -28), (10, -40), (37, -34), (39, 10), (24, 52), (-24, 52), (-39, 10)], G[0], G[2], (-34, -38), (34, 50),
                 k=0.06, w=1.6)
            for d in (-1, 1):
                h2 = 9 if shock else 4.5
                form(ctx, [(d * 9, -5 + h2 * 0.4), (d * 31, -12 - h2 * 0.5), (d * 32, -4 + h2 * 0.5), (d * 11, 3 + h2)], (1, 1, 1), CORE, (d * 20, -14), (d * 20, 6),
                     k=0.04, w=1.6, edge=hexc("#3A2006"))
                if power > 0.2:
                    soft(ctx, d * 20, -4, 24, 13, CORE, 0.65 * pul)
                line(ctx, [(d * 37, 12), (d * 20, 24), (d * 17, 50)], G[2], 2.6)
                circle(ctx, d * 51, -8, 10, G[2])
                circle(ctx, d * 51, -8, 7, G[1])
            line(ctx, [(-13, 34), (13, 34)], G[2], 4)
        ctx.restore()
    # ---- arms
    J = joints
    for i, d in ((0, -1), (2, 1)):
        el, wr = J[i], J[i + 1]
        sh = (d * 106, -676)
        m.tube(ctx, [sh, ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2), el], [32, 28, 24], R, layers=10)
        m.tube(ctx, [el, ((wr[0] + el[0]) / 2, (wr[1] + el[1]) / 2), wr], [24, 30, 23], G, layers=10)
        circle(ctx, el[0], el[1], 22, R[2])
        circle(ctx, el[0] - 2, el[1] - 2, 18, R[1])
        form(ctx, [(d * 74, -726), (d * 118, -734), (d * 152, -700), (d * 146, -650), (d * 108, -640), (d * 82, -676)], R[0], R[2], (d * 80, -730), (d * 146, -646), k=0.18,
             w=1.8, blobs=[(d * 106, -712, 18, 10, (1, 1, 1), 0.35)])
        ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
        kind = kinds[i // 2]
        if kind:
            m.hand(ctx, wr[0], wr[1], ang, R, kind, 1.25, d)
            if kind == "open":
                px, py = wr[0] + 26 * math.sin(ang), wr[1] - 26 * math.cos(ang)
                circle(ctx, px, py, 13, G[1])
                circle(ctx, px, py, 9, mix(DARK[1], (1, 1, 1), power))
                if palm > 0:
                    soft(ctx, px, py, 90 * palm, 90 * palm, CORE, 0.8 * palm)
    if kinds[0] is None:
        m.joined_hands(ctx, 0, J[1][1] - 10, R, 1.2)
    ctx.restore()


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG, tall=1.0):
    w, hgt = 330 * s * wide, 1080 * s * tall
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w, feet - hgt, 2 * w, hgt + 60))


def helmet(ctx, x, y, s, rot):
    """The empty helmet, tumbling."""
    def draw():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rot)
        ctx.scale(s, s)
        form(ctx, [(-50, -6), (-56, -48), (-36, -84), (0, -96), (36, -84), (56, -48), (50, -6), (48, 34), (28, 62), (-28, 62), (-48, 34)], RED[0], RED[2], (-44, -90),
             (46, 60), k=0.14, w=2)
        form(ctx, [(-8, -92), (0, -132), (8, -92), (7, -44), (-7, -44)], SUITG[0], SUITG[2], (-8, -130), (8, -44), k=0.1, w=1.4)
        form(ctx, [(-37, -34), (-10, -40), (0, -28), (10, -40), (37, -34), (39, 10), (24, 52), (-24, 52), (-39, 10)], SUITG[0], SUITG[2], (-34, -38), (34, 50), k=0.06, w=1.6)
        for d in (-1, 1):
            form(ctx, [(d * 9, -3), (d * 31, -14), (d * 32, -2), (d * 11, 6)], DARK[1], DARK[2], (d * 20, -14), (d * 20, 6), k=0.04, w=1.4)
        ctx.restore()
    pc.cutout(ctx, draw, bbox=(x - 150 * s, y - 150 * s, 300 * s, 300 * s))


def shards(ctx, u, x, y, n=34, seed=5, g=900):
    """Red and gold armour scraps thrown out from (x, y)."""
    r = random.Random(seed)
    for k in range(n):
        an, sp, sz = r.uniform(0, math.tau), r.uniform(280, 1100), r.uniform(18, 52)
        px, py = x + math.cos(an) * sp * u, y + math.sin(an) * sp * u - 320 * u + g * u * u * 0.6
        col = DARK if k % 9 == 0 else (RED, SUITG)[k % 2]
        pts = [(sz * r.uniform(0.6, 1.1) * math.cos(j * math.tau / 5), sz * r.uniform(0.5, 1.0) * math.sin(j * math.tau / 5)) for j in range(5)]
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(an + u * r.uniform(-9, 9))
        for off, c in ((6, (0.05, 0.02, 0.02)), (0, None)):
            ctx.save()
            ctx.translate(off, off)
            if c:
                ctx.move_to(*pts[0])
                for q in pts[1:]:
                    ctx.line_to(*q)
                ctx.close_path()
                ctx.set_source_rgba(*c, 0.35)
                ctx.fill()
            else:
                form(ctx, pts, col[0], col[2], (-sz, -sz), (sz, sz), k=0.02, w=3, edge=pc.PAPER)
            ctx.restore()
        ctx.restore()


def bolt(ctx, x0, y0, x1, y1, seed, w=16, col="#BFE8FF"):
    r = random.Random(seed)
    pts = [(x0, y0)]
    for k in range(1, 8):
        u = k / 8
        pts.append((lerp(x0, x1, u) + r.uniform(-60, 60), lerp(y0, y1, u) + r.uniform(-20, 20)))
    pts.append((x1, y1))
    for ww, c, a in ((w * 3.2, hexc(col), 0.25), (w, pc.PAPER, 1), (w * 0.55, hexc("#FFE45A"), 1)):
        line(ctx, pts, c, ww, a)


def beam(ctx, x0, y0, x1, y1, w, tq):
    for ww, c, a in ((w * 2.6, CORE, 0.25), (w * 1.6, hexc("#4AC8FF"), 0.7), (w, hexc("#D8FBFF"), 1), (w * 0.45, (1, 1, 1), 1)):
        line(ctx, [(x0, y0), (x1, y1)], c, ww * (1 + 0.10 * math.sin(tq * 50)), a)


# ============================================================ paper worlds
def peak(ctx, x, base, h, w, col, snow=None):
    def draw(sh):
        ctx.move_to(x - w, base)
        ctx.line_to(x - w * 0.46, base - h * 0.55)
        ctx.line_to(x - w * 0.34, base - h * 0.52)
        ctx.line_to(x, base - h)
        ctx.line_to(x + w * 0.30, base - h * 0.58)
        ctx.line_to(x + w * 0.44, base - h * 0.60)
        ctx.line_to(x + w, base)
        ctx.close_path()
        ctx.set_source_rgba(0.03, 0.02, 0.05, 0.35) if sh else ctx.set_source_rgb(*hexc(col))
        ctx.fill()
    _paper(ctx, draw, 6, 8)
    if snow:
        form(ctx, [(x - w * 0.18, base - h * 0.76), (x, base - h), (x + w * 0.16, base - h * 0.78), (x + w * 0.06, base - h * 0.80), (x, base - h * 0.72), (x - w * 0.07, base - h * 0.81)],
             hexc(snow), mix(hexc(snow), hexc(col), 0.3), (x, base - h), (x, base - h * 0.72), k=0.02, w=0)


def ran_ghaati(ctx, tq, heat=0.0):
    """A rocky mountain valley under a stormy violet-orange sky."""
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), heat) for a, b in zip(("#241A4A", "#5A2E6A", "#C2563E", "#FFB45A"), ("#3A0A12", "#8A1E1A", "#E85A22", "#FFC04A"))),
                 seed=301, top=120, span=880)
    pc.rays(ctx, 540, 1000, 24, 1500, "#FFB45A", "#FFE0A0", rot=tq * 0.07, a=0.2)
    for x, h, w, c in ((120, 520, 330, "#6A3A6A"), (930, 600, 380, "#6A3A6A"), (520, 380, 300, "#84486A")):
        peak(ctx, x, 1240, h, w, c, "#F4D8E0")
    pc.torn_layer(ctx, 1220, "#5A2E3E", seed=302, amp=26, jag=8, shadow=0.3)
    for x, h, w in ((30, 260, 190), (1060, 300, 210)):
        peak(ctx, x, 1470, h, w, "#48222E")
    pc.torn_layer(ctx, 1430, "#7A4438", seed=303, amp=16, jag=7, shadow=0.35)
    pc.torn_layer(ctx, 1600, "#4A2422", seed=304, amp=10, jag=6, shadow=0.4)


def megh_lok(ctx, tq, dawn=0.0):
    """Above the clouds: small mountain tops far below, layers of paper cloud."""
    pc.paper_sky(ctx, tuple(mix(hexc(a), hexc(b), dawn) for a, b in zip(("#123A78", "#2E74B4", "#7AB8DC", "#D8EEF4"), ("#7A2A4A", "#E0603A", "#FFB04A", "#FFE6A0"))),
                 seed=311, top=120, span=900)
    pc.rays(ctx, 540, 700, 26, 1700, "#FFFFFF", "#FFE9A8", rot=tq * 0.08, a=0.22)
    if dawn > 0:
        glow(ctx, 540, 760, 620, GOLD_A, 0.6 * dawn)
        pc.disc(ctx, 540, 760, 330, mix(hexc("#D8EEF4"), hexc("#FFE48A"), dawn))


def cloud_floor(ctx, tq, y=1420, col="#FFFFFF", low="#DCE8F2", seed=312):
    r = random.Random(seed)
    for row in range(2):
        c = low if row == 0 else col
        yy = y + 130 * row
        for k in range(10):
            pc.disc(ctx, -60 + 135 * k + (16 + 8 * row) * math.sin(tq * 0.9 + row * 2), yy + r.uniform(-30, 30), 96 + 18 * row, c, lift=5)
        ctx.rectangle(-900, yy + 40, W + 1800, 1600)
        rgba(ctx, hexc(c))
        ctx.fill()


def bhor(ctx, tq):
    """Quiet dawn after the fight: a hill with a small white temple and saffron flag, birds, grass."""
    pc.paper_sky(ctx, ("#6A9AC8", "#B8D0D8", "#FFE0B0", "#FFC890"), seed=321, top=120, span=880)
    glow(ctx, 540, 900, 520, GOLD_A, 0.6)
    pc.disc(ctx, 540, 900, 130, "#FFE48A")
    pc.rays(ctx, 540, 900, 24, 1400, "#FFE48A", "#FFF4D0", rot=tq * 0.06, a=0.25)
    pc.torn_layer(ctx, 1090, "#9ABE8A", seed=322, amp=60, wave=0.005, jag=4, shadow=0.2)
    form(ctx, [(780, 1080), (780, 960), (940, 960), (940, 1080)], hexc("#FFFFFF"), hexc("#D8C8B0"), (780, 0), (940, 0), k=0.02, w=2)
    form(ctx, [(776, 960), (800, 860), (860, 770), (920, 860), (944, 960)], hexc("#FFF6E4"), hexc("#D0B890"), (790, 0), (940, 0), k=0.14, w=2)
    form(ctx, [(836, 1080), (836, 1010), (860, 990), (884, 1010), (884, 1080)], hexc("#A85A2A"), hexc("#5A2A10"), (0, 990), (0, 1080), k=0.1, w=1)
    line(ctx, [(860, 772), (860, 690)], GOLD_D, 5)
    wv = 8 * math.sin(tq * 8)
    form(ctx, [(862, 690), (938, 708 + wv), (862, 736)], hexc("#FF8A2A"), hexc("#C8400A"), (862, 0), (938, 0), w=1)
    for k in range(5):
        bx, by = (200 + 90 * k + tq * 40) % 1100, 560 + 34 * math.sin(k * 2.0)
        f = 14 * math.sin(tq * 12 + k)
        line(ctx, [(bx - 24, by - f), (bx, by), (bx + 24, by - f)], hexc("#3A3A4A"), 5)
    pc.torn_layer(ctx, 1290, "#6EA060", seed=323, amp=26, jag=5, shadow=0.25)
    pc.torn_layer(ctx, 1580, "#4E8048", seed=324, amp=12, jag=9, shadow=0.35)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: palm already glowing at Hanuman ji, who just stands; AUR YAHI: his face, an amused calm."""

    def beats(self, d):
        return {"b": self.cue("AUR YAHI", d * 0.58)}

    def events(self, d):
        return [(0.0, "boom"), (0.3, "zap"), (self.beats(d)["b"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["b"]:
            pc.cam(ctx, 540, 1080, lerp(1.0, 1.12, clamp(tq / b["b"])), k=0.1)
            ran_ghaati(ctx, tq)
            piece(ctx, lambda: hanu(ctx, 290, 0.98, tq, mood="calm"), 290, tq, s=0.98, wide=1.1, seed=1)
            ch = 0.6 + 0.4 * math.sin(tq * 10)
            piece(ctx, lambda: suit(ctx, 865, 0.80, tq, joints=AIM, kinds=("fist", "open"), flip=True, palm=ch), 865, tq, s=0.80, wide=1.35, seed=2)
            glow(ctx, 625, 1105, 210, CORE, 0.5 * ch)
            pc.bits(ctx, tq, n=22, seed=3, cols=("#FFA21E", "#FFE08A", "#E8401A"), fall=-110, size=(4, 9))
            ctx.restore()
            label(ctx, 540, 320, ["HANUMAN", "JI", "VS", "IRON", "MAN"], t + 0.3, red=("VS",), size=88, seed=1)
            label(ctx, 540, 462, ["KALPANIK", "KATHA"], t + 0.3, size=62, bg="#FFF2D0", seed=2)
        else:
            u = tq - b["b"]
            pc.cam(ctx, 540, head_y(1.15) + 50, lerp(1.4, 1.65, _ease(u / 1.3)), k=1.0, ay=1010)
            ran_ghaati(ctx, tq, heat=0.6)
            pc.rays(ctx, 540, head_y(1.15), 22, 800, "#FFD24A", "#FFF4D0", rot=tq * 0.2, a=0.45)
            piece(ctx, lambda: hanu(ctx, 540, 1.10, 0.4 + u, mood="smile"), 540, tq, s=1.10, wide=1.1, seed=1)
            ctx.restore()
            label(ctx, 540, 330, ["BADI", "BHOOL!"], u, red=("BHOOL!",), size=130, seed=3)
            pc.tear_in(ctx, u, col="#5A2E6A")
        pc.grain(ctx)


class Repulsor(Cued):
    """Blue repulsor pulses leave his palm; HILE: they splash on Hanuman ji's chest and fall as petals, he has not moved."""

    def beats(self, d):
        return {"h": self.cue("HANUMAN JI HILE", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.08, "zap"), (0.45, "zap"), (0.85, "zap"), (b["h"], "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["h"]:
            sx, sy = pc.shake(tq, 0.1, amp=14, decay=1.0)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1040, lerp(1.0, 1.1, clamp(tq / b["h"])), k=0.1)
            ran_ghaati(ctx, tq, heat=0.5)
            piece(ctx, lambda: suit(ctx, 840, 0.84, tq, joints=AIM, kinds=("fist", "open"), flip=True, palm=1.0), 840, tq, s=0.84, wide=1.35, seed=2)
            piece(ctx, lambda: hanu(ctx, 250, 0.96, tq, mood="calm"), 250, tq, s=0.96, wide=1.1, seed=1)
            y0, hx = FG - 0.84 * 694, 330
            beam(ctx, 588, y0, hx, y0 + 10, 30, tq)
            for k in range(4):                               # rings riding down the beam
                v = (tq * 2.4 + k * 0.25) % 1
                ctx.save()
                ctx.translate(lerp(580, hx, v), y0 + 10 * v)
                ctx.scale(0.35, 1)
                ctx.arc(0, 0, 44 + 26 * v, 0, math.tau)
                ctx.restore()
                stroke(ctx, hexc("#E6FDFF"), 8, 0.9)
            glow(ctx, hx, y0 + 10, 240, CORE, 0.9)
            for k in range(12):                              # it only splashes on his chest
                an, rr = k * math.tau / 12 + 0.3, 50 + 120 * ((tq * 3 + k * 0.37) % 1)
                line(ctx, [(hx + rr * 0.55 * math.cos(an), y0 + 10 + rr * 0.55 * math.sin(an)), (hx + rr * math.cos(an), y0 + 10 + rr * math.sin(an))], hexc("#E6FDFF"), 7, 0.9)
            ctx.restore()
            label(ctx, 540, 330, ["REPULSOR", "BEAM!"], t - 0.1, red=("REPULSOR",), size=112, seed=4)
        else:
            u = tq - b["h"]
            pc.cam(ctx, 540, 960, lerp(1.22, 1.34, clamp(u / 1.5)), k=0.3)
            ran_ghaati(ctx, tq, heat=0.4)
            glow(ctx, 540, 960, 500, GOLD_A, 0.5)
            piece(ctx, lambda: hanu(ctx, 540, 1.05, tq, mood="calm"), 540, tq, s=1.05, wide=1.1, seed=1)
            pc.bits(ctx, tq, n=54, seed=6, cols=("#FF7A2A", "#FFD24A", "#F0566A", "#9AF0FF"), fall=260, size=(10, 20), y0=640)
            ctx.restore()
            label(ctx, 540, 330, ["HILE", "TAK", "NAHI!"], u, red=("NAHI!",), size=124, seed=5)
            pc.tear_in(ctx, u, col="#2E74B4")
        pc.tear_in(ctx, t, col="#5A2E6A")
        pc.grain(ctx)


def missile(ctx, x, y, ang, k, tq):
    """A small red-nosed missile pointing along ang, flame behind."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(k, k)
    fl = 60 + 24 * math.sin(tq * 50 + x)
    form(ctx, [(-44, -13), (-44 - fl * 0.6, -9), (-44 - fl, 0), (-44 - fl * 0.6, 9), (-44, 13)], hexc("#FFF3A0"), hexc("#FF5A0A"), (-44, 0), (-44 - fl, 0), w=0)
    for d in (-1, 1):
        form(ctx, [(-44, d * 12), (-56, d * 34), (-36, d * 34), (-14, d * 14)], RED[0], RED[2], (-50, 0), (-14, d * 34), k=0.03, w=1.4)
    form(ctx, [(-46, -16), (30, -16), (30, 16), (-46, 16)], hexc("#F4F4F6"), hexc("#7A7E8C"), (0, -16), (0, 16), k=0.03, w=2)
    form(ctx, [(28, -17), (52, -12), (72, 0), (52, 12), (28, 17)], RED[0], RED[2], (30, -16), (60, 16), k=0.12, w=2)
    ctx.restore()


class Missile(Cued):
    """Missiles pour out of both shoulders and arc over; GADA: the mace swings, every one of them bursts to ash."""

    def beats(self, d):
        return {"g": self.cue("GADA GHOOMI", d * 0.52)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "whoosh"), (0.45, "whoosh"), (0.8, "whoosh"), (b["g"], "whoosh"), (b["g"] + 0.12, "boom"), (b["g"] + 0.45, "thud"), (b["g"] + 0.8, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["g"]:
            pc.cam(ctx, 540, 1040, lerp(1.0, 1.1, clamp(tq / b["g"])), k=0.1)
            ran_ghaati(ctx, tq, heat=0.9)
            piece(ctx, lambda: hanu(ctx, 250, 0.96, tq, mood="calm", joints=bj.GADA, gada=True), 250, tq, s=0.96, wide=1.2, tall=1.15, seed=1)
            piece(ctx, lambda: suit(ctx, 840, 0.84, tq, joints=FLYP, kinds=("open", "open"), flip=True, palm=0.4), 840, tq, s=0.84, wide=1.35, seed=2)
            for k in range(9):
                side = -1 if k % 2 else 1
                x0, y0 = 840 + side * 92, FG - 0.84 * 735
                v = (tq - 0.05 - 0.13 * k) / 1.9             # none lands before the cut
                if v < 0:
                    continue
                P = (x0, y0), (x0 + side * 60 - 40, 700 - 26 * (k % 4)), (620, 600 + 40 * (k % 3)), (360, 1010 + 50 * (k % 4))
                pts = _bez(*P, min(v, 0.96), 12)
                for j, (qx, qy) in enumerate(pts[:-1]):      # smoke
                    circle(ctx, qx, qy, 9 + 1.4 * (12 - j), hexc("#FFF0DC"), 0.10 + 0.035 * j)
                missile(ctx, *pts[-1], math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0]), 1.0, tq)
                if v < 0.1:
                    glow(ctx, x0, y0, 130, hexc("#FFC04A"), 0.9)
            ctx.restore()
            label(ctx, 540, 330, ["MISSILE", "HAMLA!"], t - 0.1, red=("MISSILE",), size=120, seed=6)
        else:
            u = tq - b["g"]
            sx, sy = pc.shake(tq, b["g"] + 0.12, amp=30, decay=2)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1010, lerp(1.04, 1.14, clamp(u / 1.6)), k=0.2)
            ran_ghaati(ctx, tq, heat=0.9)
            hx, s = 320, 1.02
            rot = 0.85 + 0.85 * math.sin(u * 13 - 1.2) * clamp(1.5 - u)
            wx, wy = hx + s * 258, FG - s * 694
            for k in range(8):
                u0 = 0.10 + 0.13 * k
                px, py = 800 + 210 * math.sin(k * 2.4), 960 + 230 * math.cos(k * 1.7)
                if u < u0:                                   # still coming in from the upper right
                    v = clamp((u0 - u) / 0.6)
                    missile(ctx, px + 520 * v, py - 300 * v, math.atan2(300, -520), 1.0, tq)
                elif u < u0 + 0.28:
                    burst(ctx, px, py, 190 * (0.6 + 0.4 * _ease((u - u0) / 0.12)), tq, seed=k)
                else:                                        # a puff of ash
                    v = clamp((u - u0 - 0.28) / 0.9)
                    for j in range(4):
                        soft(ctx, px + 46 * math.cos(j * 1.6 + k), py + 40 * math.sin(j * 1.6 + k) + 120 * v, 70 + 40 * v, 60 + 30 * v, hexc("#4A4048"), 0.65 * (1 - v))
            for j in range(3):                               # the sweep of the mace
                ctx.arc(wx, wy, 250 + 46 * j, -math.pi / 2 + max(-0.1, rot - 1.0), -math.pi / 2 + rot)
                stroke(ctx, hexc("#FFF0B0"), 16 - 3 * j, 0.55 * clamp(1.4 - u))
            piece(ctx, lambda: hanu(ctx, hx, s, 0.3 + tq, mood="roar" if u < 0.9 else "smile", joints=bj.GADA, gada=True, gada_rot=rot), hx, tq, s=s, wide=2.0, tall=1.15, seed=1)
            pc.bits(ctx, tq, n=40, seed=8, cols=("#3A3238", "#6A5E62", "#FF8A2A"), fall=200, size=(6, 14))
            ctx.restore()
            label(ctx, 540, 330, ["SAB", "RAAKH!"], u, red=("RAAKH!",), size=134, seed=7)
            pc.tear_in(ctx, u, col="#C2563E")
        pc.tear_in(ctx, t, col="#8A1E1A")
        pc.grain(ctx)


class Ghamasan(Cued):
    """They charge and trade blows, fist against fist; USKA HAR: every punch dies on Hanuman ji's open palm, then he is shoved away."""
    FIRST, GAP = 0.32, 0.36

    def beats(self, d):
        return {"p": self.cue("USKA HAR", d * 0.34)}

    def hits(self, d):
        """Blow times: fist on fist, then punches on the palm, then the shove."""
        p = self.beats(d)["p"]
        a = [self.FIRST + self.GAP * k for k in range(8) if self.FIRST + self.GAP * k < p - 0.08]
        push = d - 0.62
        return a, [p + 0.28 + 0.38 * k for k in range(12) if p + 0.28 + 0.38 * k < push - 0.2], push

    def events(self, d):
        a, c, push = self.hits(d)
        return [(0.02, "whoosh")] + [(x, "boom" if k == 0 else "thud") for k, x in enumerate(a)] + [(x, "thud") for x in c] + [(push, "whoosh"), (push + 0.05, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        a, c, push = self.hits(d)
        hits = a if tq < b["p"] else c
        near = min(((abs(tq - x), x) for x in hits), default=(9, 0))[1]
        ext = clamp(1 - abs(tq - near) / 0.17)               # 1 at the blow, 0 when both arms are drawn back
        ago = tq - max((x for x in hits if x <= tq), default=-9)
        n = sum(x <= tq for x in hits)
        ctx.save()
        sx, sy = pc.shake(tq, tq - ago, amp=30, decay=7) if ago < 0.4 else (0, 0)
        ctx.translate(sx, sy)
        if tq < b["p"]:
            run = _ease(tq / self.FIRST)
            pc.cam(ctx, 600, 1060, lerp(1.0, 1.14, clamp(tq / b["p"])), k=0.2)
            ran_ghaati(ctx, tq, heat=1.0)
            speed_lines(ctx, tq, 700, 1500, n=12)
            hx, S, SS = lerp(-60, 240, run), 0.94, 0.82
            fx, fy = hx + S * 452, FG - S * 664
            ex, wy = clamp(ext if tq > self.FIRST else run), (fy - (FG - 60)) / SS
            mx = lerp(1300, 240 + S * 452 + SS * 306, run)
            piece(ctx, lambda: suit(ctx, mx, SS, tq, joints=((-170, -590), (-90, -640), (lerp(190, 178, ex), lerp(-600, -660, ex)), (lerp(130, 280, ex), wy)), flip=True, fly=True,
                                    shock=n > 1, rot=-0.10, feet=FG - 60), mx, 0.0, s=SS, wide=1.5, tall=1.3, feet=FG + 120, seed=2)
            piece(ctx, lambda: hanu(ctx, hx, S, 0.3 + tq, mood="roar", joints=jl(bj.WINDUP, bj.PUNCH, ex), fist=lerp(1.7, 2.2, ex), lean=0.07), hx, 0.0, s=S, wide=1.7, seed=1)
            if 0 <= ago < 0.2:
                burst(ctx, fx + 10, fy, 250 * (0.7 + 0.3 * _ease(ago / 0.1)), tq, seed=n)
            pc.bits(ctx, tq, n=30, seed=9, cols=("#FFA21E", "#FFE08A", "#E8401A"), fall=-160, size=(5, 12))
            ctx.restore()
            label(ctx, 540, 330, ["GHAMASAN", "YUDDH!"], t - 0.02, red=("GHAMASAN",), size=112, seed=20)
        else:
            u = tq - b["p"]
            pc.cam(ctx, 540, 1020, lerp(1.04, 1.12, clamp(u / 2.6)), k=0.2)
            ran_ghaati(ctx, tq, heat=0.6)
            hx, S, SS = 215, 0.98, 0.84
            low = hits.index(near) % 2 if hits else 0
            by = -590 if low else -720                       # the palm moves to meet each punch
            fl = _ease((tq - push) / 0.5)
            px, py = hx + S * 402, FG + S * by
            mx = px + SS * 272 + 480 * fl
            wy, ex = (py - (FG - 80)) / SS, ext if tq < push - 0.1 else 0.3
            piece(ctx, lambda: suit(ctx, mx, SS, tq, joints=((-170, -590), (-90, -640), (lerp(190, 178, ex), lerp(-600, (wy - 676) / 2, ex)), (lerp(120, 278, ex), lerp(-640, wy, ex)))
                                    if fl == 0 else AIM2, kinds=("fist", "fist") if fl == 0 else ("open", "open"), flip=True, fly=True, shock=True, rot=0.55 * fl,
                                    feet=FG - 80 - 160 * math.sin(math.pi * 0.6 * fl)), mx, 0.0, s=SS, wide=2.0, tall=1.6, feet=FG + 160, seed=2)
            piece(ctx, lambda: hanu(ctx, hx, S, 0.3 + tq, mood="smile", joints=(*bj.HIPS[:2], (246, -640 if not low else -600), (338, by)), kinds=("fist", "open")), hx, 0.0, s=S,
                  wide=1.6, seed=1)
            if 0 <= ago < 0.18 and fl == 0:
                for k in range(12):
                    an = k * math.tau / 12 + n
                    line(ctx, [(px + 60 * math.cos(an), py + 60 * math.sin(an)), (px + (120 + 300 * ago) * math.cos(an), py + (120 + 300 * ago) * math.sin(an))], hexc("#FFF0A0"), 11)
                pc.pulse(ctx, ago / 0.3, col=(1, 0.85, 0.4), a=0.25)
            if 0 < fl < 0.95:
                burst(ctx, px + 40, py, 260 * (0.7 + 0.3 * fl), tq, seed=2)
            ctx.restore()
            label(ctx, 540, 330, ["HAR", "GHOONSA", "BEKAAR!"], u, red=("BEKAAR!",), size=100, seed=21)
            pc.tear_in(ctx, u, col="#FFB45A")
        pc.tear_in(ctx, t, col="#C2563E")
        pc.grain(ctx)


class Ungli(Cued):
    """He pours everything into one beam; HANUMAN JI: it splashes apart on a single finger."""

    def beats(self, d):
        return {"r": self.cue("EK UNGLI", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "zap"), (0.3, "boom"), (b["r"], "thud"), (b["r"] + 0.15, "shimmer")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["r"]:
            q = clamp(tq / b["r"])
            sx, sy = pc.shake(tq, 0.25, amp=16, decay=1.2)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1000, lerp(1.25, 1.45, q), k=0.4)
            megh_lok(ctx, tq)
            cloud_floor(ctx, tq, y=1500)
            glow(ctx, 540, 1000, 700, CORE, 0.4 + 0.3 * q)
            piece(ctx, lambda: suit(ctx, 540, 1.06, tq, joints=jl(FLYP, AIM2, q * 3), kinds=("open", "open"), palm=0.5 + q), 540, tq, s=1.06, wide=1.3, seed=2)
            glow(ctx, 540, FG - 626 * 1.06, 90 + 130 * q, (1, 1, 1), 0.95)
            glow(ctx, 540, FG - 626 * 1.06, 150 + 200 * q, CORE, 0.6)
            for k in range(10):                              # energy streaming into the core
                an = k * math.tau / 10 + tq * 3
                rr = 460 * (1 - (tq * 2 + k * 0.13) % 1)
                cx, cy = 540 + rr * math.cos(an), FG - 626 * 1.06 + rr * math.sin(an)
                line(ctx, [(cx, cy), (540 + rr * 0.78 * math.cos(an), FG - 626 * 1.06 + rr * 0.78 * math.sin(an))], CORE, 9, 0.9)
            ctx.restore()
            label(ctx, 540, 330, ["UNIBEAM!"], t - 0.1, red=("UNIBEAM!",), size=140, seed=9)
        else:
            u = tq - b["r"]
            sx, sy = pc.shake(tq, b["r"], amp=22, decay=3)
            ctx.translate(sx, sy)
            pc.cam(ctx, 500, 1010, lerp(1.06, 1.18, clamp(u / 1.8)), k=0.15)
            megh_lok(ctx, tq, dawn=0.5)
            cloud_floor(ctx, tq, y=1520, col="#FFF4DC", low="#F4D8B0")
            s, hf = 1.04, FG + 100
            tip = bj.finger_tip(255, hf, s)
            piece(ctx, lambda: suit(ctx, 900, 0.58, tq, joints=FLYP, kinds=("open", "open"), fly=True, shock=u > 0.6, feet=tip[1] + 0.58 * 626), 925, tq, s=0.58,
                  wide=1.4, feet=tip[1] + 480, tall=1.3, seed=2)
            beam(ctx, 900, tip[1], tip[0] + 14, tip[1], 40, tq)
            glow(ctx, 900, tip[1], 130, CORE, 0.9)
            piece(ctx, lambda: hanu(ctx, 255, s, 0.4 + u, mood="calm", joints=bj.FINGER, finger=True, feet=hf), 255, tq, s=s, wide=1.25, feet=hf, seed=1)
            glow(ctx, tip[0], tip[1], 260, CORE, 0.9)
            for k in range(16):                              # the beam breaks into harmless splinters
                an = math.pi * (0.55 + 0.9 * k / 15)
                rr = 60 + 190 * ((tq * 3 + k * 0.37) % 1)
                line(ctx, [(tip[0] + 26 - rr * 0.6 * math.cos(an) * -1, tip[1] + rr * 0.6 * math.sin(an) * (-1 if k % 2 else 1)),
                           (tip[0] + 26 + rr * math.cos(an), tip[1] + rr * math.sin(an) * (-1 if k % 2 else 1))], hexc("#D8FBFF"), 8, 0.9)
            ctx.restore()
            label(ctx, 540, 330, ["SIRF", "1", "UNGLI!"], u, red=("1", "UNGLI!"), size=130, seed=10)
            pc.tear_in(ctx, u, col="#2E74B4")
        pc.tear_in(ctx, t, col="#FFB04A")
        pc.grain(ctx)


class Vajra(Cued):
    """Lightning breaks on Hanuman ji's shoulders in the dark; UNKA LOHA: the suit's own hands shake, its light flickers."""

    def beats(self, d):
        return {"l": self.cue("UNKA LOHA", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (0.45 * b["l"], "boom"), (b["l"], "zap")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["l"]:
            sx, sy = pc.shake(tq, 0.45 * b["l"], amp=20)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, head_y(1.15) + 90, lerp(1.2, 1.4, clamp(tq / b["l"])), k=1.0, ay=1060)
            pc.paper_sky(ctx, ("#0A1024", "#141E44", "#24366E", "#3A5698"), seed=331, top=200, span=1100)
            pc.rays(ctx, 540, head_y(1.15), 24, 1100, "#FFD24A", "#FFF4C8", rot=tq * 0.15, a=0.30)
            glow(ctx, 540, head_y(1.15), 520, GOLD_A, 0.6)
            step = int(tq * 6)
            for k in range(3):
                bolt(ctx, 180 + 330 * k + 60 * math.sin(step + k), 200, (250, 540, 830)[k], (900, 640, 900)[k], seed=step * 7 + k)
            piece(ctx, lambda: hanu(ctx, 540, 1.10, 0.2 + tq * 0.9, mood="firm"), 540, tq, s=1.10, wide=1.1, seed=1)
            for k in range(2):
                bolt(ctx, (120, 960)[k], 380, (400, 690)[k], 1010, seed=step * 11 + k + 50, w=11)
            ctx.restore()
            label(ctx, 540, 330, ["INDRA", "KA", "VAJRA", "SAHA"], t - 0.1, red=("VAJRA",), size=100, seed=11)
        else:
            u = tq - b["l"]
            pc.cam(ctx, 540, head_y(1.1) + 70, lerp(1.5, 1.66, clamp(u / 1.2)), k=1.0, ay=1040)
            ran_ghaati(ctx, tq)
            fl = 0.25 + 0.75 * (int(tq * 9) % 3 > 0)
            jit = 5 * math.sin(tq * 60)
            piece(ctx, lambda: suit(ctx, 540 + jit, 1.1, tq, joints=((-120, -600), (-52, -660), (120, -600), (52, -660)), kinds=("open", "open"), power=fl, shock=True), 540, tq,
                  s=1.1, wide=1.2, seed=2)
            ctx.restore()
            label(ctx, 540, 330, ["LOHA", "KYA", "KAREGA?"], u, red=("LOHA",), size=118, seed=12)
            pc.tear_in(ctx, u, col="#141E44")
        pc.tear_in(ctx, t, col="#FFB04A")
        pc.grain(ctx)


def burst(ctx, x, y, r0, tq, seed=0):
    """Comic impact star in torn paper: white, yellow and red."""
    for k, (rr, c) in enumerate(((1.0, pc.PAPER), (0.92, hexc("#E8301A")), (0.72, hexc("#FFC21E")), (0.46, hexc("#FFF8D8")))):
        r = random.Random(seed + 3)
        for i in range(28):
            an = i * math.tau / 28 + 0.12 * math.sin(tq * 9)
            q = r0 * rr * ((0.86 + 0.34 * r.random()) if i % 2 else 0.56)
            (ctx.line_to if i else ctx.move_to)(x + q * math.cos(an), y + q * math.sin(an))
        ctx.close_path()
        rgba(ctx, c)
        ctx.fill()


def speed_lines(ctx, tq, y0, y1, n=16, col="#FFF4D0"):
    r = random.Random(int(tq * 12))
    for _ in range(n):
        x, y, ln = r.uniform(-100, 900), r.uniform(y0, y1), r.uniform(160, 460)
        line(ctx, [(x, y), (x + ln, y)], hexc(col), r.uniform(4, 11), 0.75)


def _bez(p0, p1, p2, p3, q=1.0, n=10):
    out = []
    for i in range(n + 1):
        v = q * i / n
        a, b, c, e = (1 - v) ** 3, 3 * v * (1 - v) ** 2, 3 * v * v * (1 - v), v ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1]))
    return out


def _tuft(ctx, x, y, ang, k=1.0):
    """The dark brush at the end of the tail, pointing along ang."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(k, k)
    form(ctx, [(-14, -15), (26, -25), (74, 0), (26, 25), (-14, 15)], *bj.FUR, (0, -24), (40, 24), k=0.2, w=1.2)
    ctx.restore()


def tail_grip(ctx, bx, by, cx, cy, s, rot, q=1.0, n=4):
    """Hanuman ji's tail from (bx, by) out to a suit whose waist is at (cx, cy); q = 0..1 reach first, then n coils."""
    co, si = math.cos(rot), math.sin(rot)

    def at(x, y):
        return cx + s * (x * co - y * si), cy + s * (x * si + y * co)
    rows = [78 - 50 * k for k in range(n)]
    start = at(-150, rows[0] + 10)
    lead = clamp(q / 0.45)
    pts = _bez((bx, by), (bx + 170, by + 210), (start[0] - 190, start[1] + 150), start, lead)
    wraps = clamp((q - 0.45) / 0.55) * n

    def draw():
        m.tube(ctx, pts, [lerp(29, 23, i / (len(pts) - 1)) for i in range(len(pts))], bj.SKIN, layers=12, edge=1.6)
        end = (pts[-2], pts[-1])
        for k in range(n):
            f = clamp(wraps - k)
            if f <= 0:
                break
            arc = [at(-150 * math.cos(math.pi * f * j / 8), rows[k] + 10 - 26 * f * j / 8 + 24 * math.sin(math.pi * f * j / 8)) for j in range(9)]
            m.tube(ctx, arc, [23 - 1.6 * k] * 9, bj.SKIN, layers=11, edge=1.6)
            end = (arc[-2], arc[-1])
        if wraps >= n:                                       # the free end flicks out past the last coil
            fl = [at(146, rows[-1] - 14), at(196, rows[-1] - 40), at(214, rows[-1] - 96)]
            m.tube(ctx, fl, [18, 16, 13], bj.SKIN, layers=10, edge=1.6)
            end = (fl[-2], fl[-1])
        _tuft(ctx, *end[1], math.atan2(end[1][1] - end[0][1], end[1][0] - end[0][0]), 0.9)
    pc.cutout(ctx, draw, bbox=(-60, 380, 1240, 1440))


class Poonch(Cued):
    """Hands on hips, smiling: the tail reaches out, coils round the suit, lifts it high; AUR KAVACH: slammed to the ground, scraps."""

    def beats(self, d):
        k = self.cue("AUR KAVACH", d * 0.42)
        return {"l": 0.48 * k, "k": k}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["l"], "whoosh"), (b["k"], "boom"), (b["k"] + 0.06, "thud"), (b["k"] + 0.7, "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["k"]
        HX, S, SS = 270, 1.0, 0.76
        fall = 0.20                                          # seconds from the top to the ground
        ctx.save()
        sx, sy = pc.shake(tq, b["k"], amp=46, decay=3.5)
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 1040, lerp(1.0, 1.08, clamp(tq / d)) + 0.08 * clamp(1 - abs(u) / 0.25), k=0.1)
        ran_ghaati(ctx, tq, heat=0.7)
        q = clamp(tq / (0.92 * b["l"]))
        up = _ease((tq - b["l"]) / max(0.1, b["k"] - fall - b["l"]))
        dn = clamp((u + fall) / fall) ** 2
        gy = FG - 560 * SS                                   # waist height when he stands
        cx = lerp(lerp(800, 760, up), 770, dn)
        cy = lerp(lerp(gy, 850, up), FG - 70, dn)
        rot = lerp(lerp(0, -0.22 + 0.10 * math.sin(tq * 16), up), 1.45, dn)
        bx, by = HX + 40, FG - 430
        kick = 14 * math.sin(tq * 26) * up
        if u < 0.25:
            grab = q > 0.55
            piece(ctx, lambda: suit(ctx, cx, SS, tq, joints=((-128, -590), (-112 + kick, -470), (128, -590), (112 + kick, -470)) if grab else AIM2, kinds=("open", "open"),
                                    palm=0 if grab else 0.7, shock=True, power=1 - 0.5 * up, rot=rot, feet=cy + 560 * SS), cx, 0.0, s=SS, wide=2.4, tall=1.5, feet=cy + 560 * SS, seed=2)
            if u >= 0:
                burst(ctx, cx, cy, 480 * (0.75 + 0.25 * _ease(u / 0.15)), tq)
            tail_grip(ctx, bx, by, cx, cy, SS, rot, q)
        else:                                                # let go: he lies among the scraps, the tail swings back up
            piece(ctx, lambda: suit(ctx, 790, SS, tq, joints=AIM2, kinds=("open", "open"), power=0.0, bare=True, mood="shock", rot=1.45, feet=FG - 60 + 560 * SS), 790, 0.0, s=SS, wide=2.4,
                  tall=1.5, feet=FG - 60 + 560 * SS, seed=2)
            v, sw = _ease((u - 0.25) / 0.5), 22 * math.sin(tq * 4)
            tp = _bez((bx, by), (bx + 190, by + 190), (bx + lerp(420, 330, v), by + lerp(200, 40, v)), (bx + lerp(400, 250, v) + sw, by + lerp(120, -330, v)))

            def loose():
                m.tube(ctx, tp, [lerp(29, 14, i / (len(tp) - 1)) for i in range(len(tp))], bj.SKIN, layers=12, edge=1.6)
                _tuft(ctx, *tp[-1], math.atan2(tp[-1][1] - tp[-2][1], tp[-1][0] - tp[-2][0]))
            pc.cutout(ctx, loose, bbox=(150, 700, 850, 1000))
        if u >= 0:
            for k in range(7):                               # dust rolling out along the ground
                soft(ctx, 780 + (k - 3) * (70 + 150 * _ease(u / 0.8)), FG + 10, 120, 60, hexc("#E8C8A0"), 0.7 * clamp(1 - u / 1.3))
            shards(ctx, min(u * 0.62, 1.5), 790, FG - 130, n=70)
            helmet(ctx, max(700, 840 - 120 * u), min(FG + 120, 1420 - 900 * u + 1150 * u * u), 0.8, min(6 * u, 6.8))
        piece(ctx, lambda: hanu(ctx, HX, S, 0.3 + tq * 0.7, mood="firm" if tq < b["l"] else "smile", tail_on=False), HX, tq, s=S, wide=1.1, seed=1)
        ctx.restore()
        ctx.save()
        if 0 <= u < 0.1:                                     # one bright frame on contact
            ctx.rectangle(0, 0, W, H)
            ctx.set_source_rgba(1, 0.97, 0.85, 0.55)
            ctx.fill()
        if u < 0:
            label(ctx, 540, 330, ["BAS", "POONCH", "SE!"], t - 0.02, red=("POONCH",), size=128, seed=13)
        else:
            label(ctx, 540, 330, ["KAVACH", "CHOOR-CHOOR!"], u, red=("CHOOR-CHOOR!",), size=88, seed=14)
        ctx.restore()
        pc.tear_in(ctx, t, col="#5A2E6A")
        pc.grain(ctx)


class Sharan(Cued):
    """Dawn: the unmasked man kneels among the scraps; SHAKTI: the blessing; RAM NAAM: Hanuman ji's folded hands, eyes shut."""

    def beats(self, d):
        return {"s": self.cue("HANUMAN JI BOLE", d * 0.28), "r": self.cue("RAM NAAM", d * 0.72)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "thud"), (b["s"], "shimmer"), (b["r"], "shankh")]

    def scraps(self, ctx):
        r = random.Random(9)
        for k in range(9):
            sx, sy, sz = r.uniform(60, 1020), r.uniform(1690, 1800), r.uniform(18, 40)
            c = (RED, SUITG)[k % 2]
            form(ctx, [(sx - sz, sy), (sx - sz * 0.3, sy - sz * 0.7), (sx + sz, sy - sz * 0.2), (sx + sz * 0.5, sy + sz * 0.4)], c[0], c[2], (sx - sz, sy - sz), (sx + sz, sy), k=0.03,
                 w=2.5, edge=pc.PAPER)

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["s"]:
            pc.cam(ctx, 540, 1180, lerp(1.25, 1.38, clamp(tq / b["s"])), k=0.5, ay=1080)
            bhor(ctx, tq)
            drop = (1 - _ease(tq / 0.35)) * -110
            piece(ctx, lambda: suit(ctx, 540, 1.04, tq, joints=NAMASTE, kinds=(None, None), power=0.0, bare=True, down=True, feet=FG + drop), 540, tq, s=1.04, wide=1.1, feet=FG,
                  seed=2)
            self.scraps(ctx)
            helmet(ctx, 850, 1690, 0.9, 0.5)
            ctx.restore()
            label(ctx, 540, 330, ["GHAMAND", "TOOTA"], t - 0.1, red=("GHAMAND",), size=122, seed=15)
        elif tq < b["r"]:
            u = tq - b["s"]
            pc.cam(ctx, 540, 1060, lerp(1.0, 1.14, clamp(u / 2.4)), k=0.1)
            bhor(ctx, tq)
            piece(ctx, lambda: hanu(ctx, 320, 1.02, tq, mood="smile", joints=jl(bj.STAND, bj.BLESS, u / 0.6), kinds=("relaxed", "open")), 320, tq, s=1.02, wide=1.1, seed=1)
            piece(ctx, lambda: suit(ctx, 840, 0.80, tq, joints=NAMASTE, kinds=(None, None), power=0.0, bare=True, down=True, flip=True, mood="hope"), 840, tq, s=0.80, wide=1.1, seed=2)
            self.scraps(ctx)
            helmet(ctx, 960, 1720, 0.8, 0.5)
            ctx.restore()
            label(ctx, 540, 330, ["SHAKTI", "KAVACH", "MEIN", "NAHI"], u, red=("NAHI",), size=88, seed=16)
            pc.tear_in(ctx, u, col="#B8D0D8")
        else:
            u = tq - b["r"]
            pc.cam(ctx, 540, head_y(1.15) + 100, lerp(1.25, 1.4, clamp(u / 1.4)), k=1.0, ay=1070)
            bhor(ctx, tq)
            pc.rays(ctx, 540, head_y(1.15), 24, 900, "#FFD24A", "#FFF6D8", rot=tq * 0.15, a=0.5)
            piece(ctx, lambda: hanu(ctx, 540, 1.10, 3.13, mood="smile", joints=bj.NAMASTE, kinds=(None, None)), 540, tq, s=1.10, wide=1.1, seed=1)
            pc.bits(ctx, tq, n=26, seed=17, cols=("#FF8A2A", "#FFD24A", "#FFF2D0"), fall=140)
            ctx.restore()
            label(ctx, 540, 330, ["RAM", "NAAM", "MEIN!"], u, red=("RAM",), size=134, seed=17)
            pc.tear_in(ctx, u, col="#FFE0B0")
        pc.tear_in(ctx, t, col="#8A1E1A")
        pc.grain(ctx)


class Sawaal(Cued):
    """Viraat Hanuman ji with his gada before a huge rising sun; JAI SHRI RAM drops, petals pour."""

    def beats(self, d):
        return {"j": self.cue("JAI SHRI", d * 0.68)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["j"], "shankh"), (b["j"] + 0.1, "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["j"]
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.0, 1.10, clamp(tq / d)) + 0.05 * _ease(u / 0.3), k=0.0)
        megh_lok(ctx, tq, dawn=1.0)
        pc.rays(ctx, 540, 800, 28, 1400, "#FFD24A", "#FFF4C8", rot=tq * 0.14, a=0.35)
        s = 1.2
        piece(ctx, lambda: hanu(ctx, 520, s, 0.3 + tq * 0.8, mood="firm" if u < 0 else "smile", joints=bj.GADA, gada=True, feet=1960), 520, tq, s=s, wide=1.1, feet=1960, tall=1.15,
              seed=1)
        for x, h, w in ((70, 330, 230), (1010, 360, 250)):
            peak(ctx, x, 1760, h, w, "#A84A4A", "#FFF2DC")
        cloud_floor(ctx, tq, y=1640, col="#FFF4DC", low="#FFD8A0")
        pc.bits(ctx, tq, n=34, seed=18, cols=("#FF7A2A", "#FFD24A", "#F0566A", "#FFFFFF"), fall=200 if u > 0 else 90)
        ctx.restore()
        if u < 0:
            label(ctx, 540, 320, ["KAUN", "TIKEGA?"], t - 0.1, red=("TIKEGA?",), size=128, seed=18)
        else:
            label(ctx, 540, 320, ["JAI", "SHRI", "RAM"], u, red=("RAM",), size=146, seed=19)
        pc.tear_in(ctx, t, col="#FFE0B0")
        pc.grain(ctx)


SCENES = [Hook, Repulsor, Missile, Ghamasan, Ungli, Vajra, Poonch, Sharan, Sawaal]
SCENE_CLASSES = {"hook": Hook, "repulsor": Repulsor, "missile": Missile, "ghamasan": Ghamasan, "ungli": Ungli, "vajra": Vajra, "poonch": Poonch, "sharan": Sharan, "sawaal": Sawaal}

UPLOAD = {
    "titles": [
        "Hanuman Ji Ke Saamne Lohe Ka Kavach Kitni Der Tika? #shorts",
        "Hanuman Ji Ko Lalkaarna Kitna Bhaari Pada? #shorts",
        "Hanuman Ji Ki Poonch Aur Lohe Ka Kavach Choor #shorts",
    ],
    "thumb_text": "SIRF POONCH SE",
    "queries": ["hanuman ji ki shakti", "hanuman ji ke saamne kaun"],
    "description": (
        "Hanuman ji ki shakti ke saamne lohe ka kavach kitni der tika?\n"
        "Ek kalpanik katha. Batao, Hanuman ji ke saamne kaun tik sakta hai?\n\n"
        "Kavach wale yoddha ne repulsor beam, missile aur unibeam, sab chala diya. Hanuman ji ne missile gada se raakh ki, har ghoonsa hatheli par roka, unibeam ek ungli se roki aur poonch mein lapetkar kavach choor kar diya. Ant mein "
        "unhone use maaf karke samjhaya ki shakti kavach mein nahi, Ram naam mein hai.\n\n"
        "Dhyan dein: yeh yuddh poori tarah kalpanik hai, kisi granth ki katha nahi. Indra ke vajra ka prasang Valmiki Ramayan, "
        "Kishkindha Kand, Sarga 66 se hai. Iron Man Marvel ka character hai; is video ka Marvel se koi sambandh nahi hai.\n\n"
        "Comment mein Jai Shri Ram likhiye."
    ),
    "tags": ["hanuman ji", "hanuman", "hanuman ji ki shakti", "bajrangbali", "hanuman animation", "jai shri ram", "jai hanuman",
             "हनुमान जी", "बजरंगबली", "जय श्री राम", "divya rahasya"],
    "hashtags": ["#Shorts", "#Hanuman", "#DivyaRahasya"],
    "pinned_comment": "Shakti kavach mein nahi, Ram naam mein hai. Hanuman ji ke saamne kaun tik sakta hai? Jai Shri Ram 🙏",
}


def thumbnail(ctx):
    tq = 0.4
    ctx.save()
    pc.cam(ctx, 540, 1000, 1.02, k=0.0)
    ran_ghaati(ctx, tq)
    ft, ss, cx, cy, rot = FG + 100, 0.84, 800, 1060, 0.20
    piece(ctx, lambda: suit(ctx, cx, ss, tq, joints=((-128, -590), (-112, -470), (128, -590), (112, -470)), kinds=("open", "open"), shock=True, rot=rot, feet=cy + 560 * ss), cx, 0.0,
          s=ss, wide=2.2, tall=1.5, feet=cy + 560 * ss, seed=2)
    tail_grip(ctx, 310, ft - 1.08 * 430, cx, cy, ss, rot)
    piece(ctx, lambda: hanu(ctx, 270, 1.08, tq, mood="smile", tail_on=False, feet=ft), 270, 0.0, s=1.08, wide=1.1, feet=ft, seed=1)
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    for st, y, size, c, sw in (("SIRF", 200, 180, (1, 1, 1), 18), ("POONCH SE", 420, 240, GOLD_A, 22)):
        w = text_width(ctx, st, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, st, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
