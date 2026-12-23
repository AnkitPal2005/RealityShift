"""Angad Ka Pair: Ravan Ki Sabha Mein Ek Pair, Aur Poori Lanka Haar Gayi (~57 s, 8 scenes). PAPER CUT-OUT, sigma story.

Look = the approved Bhishma Short (memory: bhishma-short-style): paper cut-out pieces (core/papercut.py), big
murti-standard characters (purush + own heads in p.HEADS, NO clones), camera on every shot, no bottom subtitles,
FULL_BLEED. Arc (user, 22 Dec 2026: ~60 s, "full sigma", max characters and scenes):

  1. hook    - Extreme close-up: Angad's foot slams into the golden floor, cracks; tilt up to his calm face
  2. doot    - Night seashore camp: Shri Ram, Lakshman, Hanuman, vanar sena; Angad bows and is sent as shanti doot
  3. hansi   - Lanka sabha: Ravan (das sir) laughs from his throne, courtiers jeer; Angad walks in alone
  4. bali    - Paper flashback on parchment: Bali flies the four seas with Ravan pressed under his arm
  5. shart   - Angad plants his foot, hands on hips: the wager; gold ring of light around the foot
  6. koshish - Warriors kneel and heave one after another (YODDHA counter), thrown back; Meghnad fails too
  7. charan  - Ravan himself kneels for the foot; Angad draws it back and points toward Shri Ram
  8. bharosa - Dawn seashore: Angad bows to Shri Ram, who blesses him; the question to the viewer; loops to 1
"""

import math
from pathlib import Path
import sys

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import cairo

from core.katha import *  # noqa: F401,F403
from core import murti as m
from core import papercut as pc
from core import parivar as p
from core import hastinapur as hp
from core.devta import gem
from core.engine import circle, ease_in_out, line, rgba
from core.hastinapur import NAMASTE, purush
from core.murti import GOLD, GOLD_D, GOLD_L, form, mix, mukut, soft, stroke

from kathas.geeta_niyam_01_phone import GOLD_A
from kathas.hanuman_sindoor import RAM_ROBE, head_hanuman, head_shriram, hanuman, shriram  # registers their cast

# ============================================================ settings
TOPIC = "ANGAD KA PAIR RAVAN KI SABHA MEIN KOI HILA NA SAKA"
OUTPUTS = {"edge": "angad_pair_short.mp4", "files": "angad_pair_short.mp4"}
MUSIC_STYLE = "tension"
MUSIC_BPM = 92
MUSIC_VOLUME = 0.14
TAIL_PAD = 0.25
MAX_GAP = 0.30
KIKI_PAUSE_MS = 150
FULL_BLEED = True


def _no_caption(ctx, sc, tl, hot):
    """No bottom subtitles (user, 22 Dec 2026): torn-paper labels carry the on-screen text."""


CAPTION_FN = _no_caption

SOURCES = [
    "Ramcharitmanas, Lanka Kand (Angad-Ravan samvad): Shri Ram sends Angad as envoy; Angad plants his foot and "
    "wagers 'jau mam charan sakasi sath taari, phirahin Ramu Sita main haari'; Meghnad (Indrajit) and other "
    "warriors fail to move it; Ravan comes himself and Angad says 'mam pad gahen na tor ubaara, gahasi na Ram "
    "charan sath jaai'.",
    "Valmiki Ramayana, Uttara Kanda 34: Vali seizes Ravana, holds him under his arm and carries him over the "
    "four oceans during his sandhya worship.",
    "Valmiki Ramayana, Yuddha Kanda 41: Angad goes to Ravana as Rama's envoy. The foot episode is Tulsidas' "
    "telling (Ramcharitmanas); Valmiki's Angad instead leaps onto the palace roof.",
]

SPEC = [
    {"key": "hook", "text": "", "visual": "Close-up: Angad's foot slams the golden floor, cracks; tilt up to his calm face",
     "vo": [("punch", [("रावण की भरी सभा में...", "RAVAN KI BHARI SABHA MEIN..."),
                       ("एक वानर ने पैर जमा दिया।", "EK VANAR NE PAIR JAMA DIYA."),
                       ("और पूरी लंका,", "AUR POORI LANKA,"),
                       ("उसे हिला तक नहीं पाई।", "USE HILA TAK NAHI PAAYI.")], 0.10)]},
    {"key": "doot", "text": "", "visual": "Night seashore camp: Shri Ram sends Angad as envoy; Lakshman, Hanuman, vanar sena",
     "vo": [("tell", [("युद्ध से पहले,", "YUDDH SE PEHLE,"),
                      ("श्री राम ने बाली के बेटे अंगद को,", "SHRI RAM NE BALI KE BETE ANGAD KO,"),
                      ("शांति दूत बनाकर लंका भेजा।", "SHANTI DOOT BANAKAR LANKA BHEJA.")], 0.08)]},
    {"key": "hansi", "text": "", "visual": "Lanka sabha: ten-headed Ravan laughs before his throne; Angad walks in alone",
     "vo": [("build", [("रावण ठहाका मारकर हंसा—", "RAVAN THAHAKA MAARKAR HANSA—"),
                       ("एक बंदर? मेरी सभा में?", "EK BANDAR? MERI SABHA MEIN?")], 0.08)]},
    {"key": "bali", "text": "", "visual": "Parchment flashback: Bali flies the four seas with Ravan pressed under his arm",
     "vo": [("low", [("अंगद मुस्कुराया...", "ANGAD MUSKURAYA..."),
                     ("वही बंदर, जिसके पिता बाली ने,", "WAHI BANDAR, JISKE PITA BALI NE,"),
                     ("तुम्हें बगल में दबाकर", "TUMHE BAGAL MEIN DABAKAR"),
                     ("चारों समंदर घुमाया था।", "CHAARON SAMANDAR GHUMAYA THA.")], 0.08)]},
    {"key": "shart", "text": "", "visual": "Angad plants his foot, hands on hips: the wager; ring of gold light at the foot",
     "vo": [("punch", [("फिर अंगद ने पैर जमा दिया।", "PHIR ANGAD NE PAIR JAMA DIYA."),
                       ("कोई मेरा पैर हिला दे,", "KOI MERA PAIR HILA DE,"),
                       ("तो श्री राम लौट जाएंगे...", "TO SHRI RAM LAUT JAAYENGE..."),
                       ("और मैं सीता माता को हार जाऊंगा।", "AUR MAIN SITA MATA KO HAAR JAAUNGA.")], 0.10)]},
    {"key": "koshish", "text": "", "visual": "Warriors kneel and heave one by one, thrown back; Meghnad fails; YODDHA counter",
     "vo": [("fast", [("एक-एक कर योद्धा आए...", "EK-EK KAR YODDHA AAYE..."),
                      ("खींचा, धकेला, पसीने छूट गए।", "KHEENCHA, DHAKELA, PASEENE CHHOOT GAYE."),
                      ("मेघनाद भी हारा।", "MEGHNAD BHI HAARA."),
                      ("पैर टस से मस नहीं हुआ।", "PAIR TAS SE MAS NAHI HUA.")], 0.10)]},
    {"key": "charan", "text": "", "visual": "Ravan kneels for the foot; Angad draws it back and points toward Shri Ram",
     "vo": [("whisper", [("तब खुद रावण झुका, पैर पकड़ने।", "TAB KHUD RAVAN JHUKA, PAIR PAKADNE.")], 0.10),
            ("punch", [("अंगद ने पैर खींच लिया—", "ANGAD NE PAIR KHEENCH LIYA—"),
                       ("मेरे नहीं, श्री राम के चरण पकड़ो।", "MERE NAHI, SHRI RAM KE CHARAN PAKDO."),
                       ("वही बचाएंगे।", "WAHI BACHAAYENGE.")], 0.10)]},
    {"key": "bharosa", "text": "", "visual": "Dawn seashore: Angad bows, Shri Ram blesses; question card; loops to the hook",
     "vo": [("warm", [("ताकत शरीर में नहीं, भरोसे में होती है।", "TAAKAT SHAREER MEIN NAHI, BHAROSE MEIN HOTI HAI."),
                      ("जिसके साथ राम हों, उसे कौन हिलाए?", "JISKE SAATH RAM HON, USE KAUN HILAAYE?")], 0.08),
            ("ask", [("आपका भरोसा कौन है?", "AAPKA BHAROSA KAUN HAI?"),
                     ("नीचे लिखिए।", "NEECHE LIKHIYE.")], 0.04)]},
]

DELIVERY, SCRIPT, NARRATION = script_of(SPEC)
HOT = hot_words({"RAVAN": hexc("#FF8A80"), "ANGAD": hexc("#69F0AE"), "RAM": GOLD_A, "PAIR": GOLD_A,
                 "BALI": GOLD_A, "MEGHNAD": hexc("#FF8A80"), "CHARAN": GOLD_A, "BHAROSA": GOLD_A})

# ============================================================ framing (same standard as the Bhishma Short)
FG = 1660          # feet of foreground figures; the face + chest sit above y ~1220 at s >= 0.9


def head_y(s, feet=FG):
    return feet - 800 * s


# ============================================================ cast: own heads + colours in the murti/parivar kit
ANGAD_SKIN = (hexc("#E2B07E"), hexc("#B27646"), hexc("#5E3418"))
ANGAD_ROBE = (hexc("#A6E886"), hexc("#3E9A3A"), hexc("#14461A"))
BALI_SKIN = (hexc("#F0C27A"), hexc("#C08A3A"), hexc("#6A4214"))
LAKSHMAN_SKIN = (hexc("#F8D6B0"), hexc("#DCA67A"), hexc("#8A5636"))
LAKSHMAN_ROBE = (hexc("#FFE78E"), hexc("#E0A420"), hexc("#7A4E06"))
RAVAN_SKIN = (hexc("#E4A878"), hexc("#B47246"), hexc("#5C3018"))
MEGHNAD_SKIN = (hexc("#DFA274"), hexc("#AE6C42"), hexc("#562C16"))
MEGHNAD_ROBE = (hexc("#C49AE8"), hexc("#6A3A9A"), hexc("#2A1046"))
YODDHA_SKINS = ((hexc("#D89C6E"), hexc("#A4663C"), hexc("#4E2A12")),
                (hexc("#CE9064"), hexc("#9A5C34"), hexc("#48260E")),
                (hexc("#E0A678"), hexc("#B0703E"), hexc("#522C14")))
YODDHA_ROBES = ((hexc("#E07A5A"), hexc("#9A2E1E"), hexc("#46100A")),
                (hexc("#8AA0B8"), hexc("#3E5470"), hexc("#16222E")),
                (hexc("#D8A050"), hexc("#94601C"), hexc("#46280A")))


def _swap_head(who_skin, fn):
    """head_hanuman reads its skin from CAST['hanuman']: draw it with another vanar's skin."""
    def head(ctx, t):
        keep = p.CAST["hanuman"]
        p.CAST["hanuman"] = (who_skin, p.SARI, p.BLOUSE)
        try:
            fn(ctx, t)
        finally:
            p.CAST["hanuman"] = keep
    return head


def head_lakshman(ctx, t):
    head_shriram(ctx, t)                                   # same Raghuvanshi tilak + plain mukut (no mor-pankh)
    gem(ctx, 0, -96, 7, hexc("#2E9E5A"))                   # his own green crown stone


def _tripundra(ctx):
    for k in range(3):
        line(ctx, [(-22, -44 + 7 * k), (22, -44 + 7 * k)], hexc("#FFF6E8"), 3.2)
    circle(ctx, 0, -37, 4.2, hexc("#D81E24"))


def _moustache(ctx, col=hexc("#120A0A"), big=1.0):
    for d in (-1, 1):
        form(ctx, [(0, 24), (d * 14 * big, 22), (d * 32 * big, 30), (d * 40 * big, 22), (d * 36 * big, 36), (d * 16 * big, 34), (0, 32)],
             mix(col, (0.3, 0.2, 0.2), 0.3), col, (0, 20), (0, 38), k=0.12, w=0.8)


def _long_hair(ctx, hi=hexc("#2A1C1C"), lo=hexc("#0C0606")):
    for d in (-1, 1):
        form(ctx, [(d * 32, -44), (d * 56, -26), (d * 62, 10), (d * 70, 50), (d * 60, 90), (d * 44, 80), (d * 42, 30), (d * 36, 0)],
             hi, lo, (-60, -40), (60, 80), w=1.0)


def head_ravan(ctx, t):
    """Lankesh: long black hair, Shaiva tripundra, heavy moustache, tall golden mukut with a red stone."""
    _long_hair(ctx)
    _tripundra(ctx)
    _moustache(ctx, big=1.15)
    for d in (-1, 1):
        circle(ctx, d * 50, 26, 5, GOLD_L)
        ctx.new_sub_path()
        ctx.arc(d * 50, 40, 10, 0, math.tau)
        stroke(ctx, GOLD_L, 4.5)
    m.fringe(ctx, hexc("#2A1C1C"), hexc("#0C0606"))
    mukut(ctx, h=150, stone="#D81E24")


def head_ravan_side(ctx, t):
    _long_hair(ctx)
    _tripundra(ctx)
    _moustache(ctx, big=1.0)
    m.fringe(ctx, hexc("#2A1C1C"), hexc("#0C0606"))
    mukut(ctx, h=104, stone="#B8142A")


def head_meghnad(ctx, t):
    _long_hair(ctx, hexc("#24182E"), hexc("#0A0610"))
    _tripundra(ctx)
    m.fringe(ctx, hexc("#24182E"), hexc("#0A0610"))
    mukut(ctx, h=118, stone="#8A3AE0")


def head_yoddha(ctx, t):
    """Lanka warrior: iron helmet with a spike and cheek guards, thick moustache (no royal mukut)."""
    _moustache(ctx, big=1.05)
    form(ctx, [(-60, -18), (-62, -60), (-40, -96), (0, -110), (40, -96), (62, -60), (60, -18), (40, -30), (0, -36), (-40, -30)],
         hexc("#9AA4B4"), hexc("#2E3644"), (-50, -100), (50, -20), k=0.14, w=1.6,
         blobs=[(-24, -78, 18, 14, (1, 1, 1), 0.35)])
    line(ctx, [(0, -110), (0, -158)], hexc("#C8CED8"), 6)
    circle(ctx, 0, -160, 7, GOLD_L)
    for d in (-1, 1):
        form(ctx, [(d * 52, -24), (d * 62, -22), (d * 60, 26), (d * 50, 30)], hexc("#7E8898"), hexc("#262C38"), (d * 50, -20), (d * 62, 30), w=1.0)


p.CAST.update({
    "angad": (ANGAD_SKIN, p.SARI, p.BLOUSE),
    "bali": (BALI_SKIN, p.SARI, p.BLOUSE),
    "lakshman": (LAKSHMAN_SKIN, p.SARI, p.BLOUSE),
    "ravan": (RAVAN_SKIN, p.SARI, p.BLOUSE),
    "ravan_side": (RAVAN_SKIN, p.SARI, p.BLOUSE),
    "meghnad": (MEGHNAD_SKIN, p.SARI, p.BLOUSE),
    "yoddha0": (YODDHA_SKINS[0], p.SARI, p.BLOUSE),
    "yoddha1": (YODDHA_SKINS[1], p.SARI, p.BLOUSE),
    "yoddha2": (YODDHA_SKINS[2], p.SARI, p.BLOUSE),
})
p.HEADS.update({
    "angad": _swap_head(ANGAD_SKIN, head_hanuman),
    "bali": _swap_head(BALI_SKIN, head_hanuman),
    "lakshman": head_lakshman,
    "ravan": head_ravan,
    "ravan_side": head_ravan_side,
    "meghnad": head_meghnad,
    "yoddha0": head_yoddha, "yoddha1": head_yoddha, "yoddha2": head_yoddha,
})
hp.KINGS.add("ravan")                                      # Ravan wears the royal kavach + cape

HIPS = ((-176, -580), (-84, -470), (176, -580), (84, -470))           # sigma stance: fists on the hips
PULL = ((96, -470), (210, -300), (150, -470), (236, -300))            # kneeling, both hands low and forward
BLESS = ((-126, -570), (-110, -464), (132, -620), (150, -748))        # right hand raised, palm open
POINT = ((-126, -570), (-110, -464), (176, -720), (290, -790))        # right arm flung out toward Shri Ram
LAUGH = ((-150, -640), (-120, -760), (150, -640), (120, -760))        # both fists up, head thrown back


def tail(ctx, x, y, s, t, skin, flip=False, lift=0.0):
    """Low vanar tail from behind the hip, curling up at the tip at knee-to-waist height (never at shoulder
    height, where it reads as a third arm)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    sway = 12 * math.sin(t * 2.2)
    fur = tuple(mix(c, (0.15, 0.08, 0.04), 0.25) for c in skin)
    pts = [(30, -430), (130, -360), (210 + sway, -250), (290 + sway, -260 - 120 * lift), (300 + sway * 1.3, -360 - 160 * lift),
           (255 + sway * 1.3, -410 - 170 * lift)]
    m.tube(ctx, pts, [12, 11, 10, 9, 8, 7], fur, layers=10, edge=1.4)
    ctx.restore()


def angad(ctx, x, s, t, mood="firm", joints=HIPS, kinds=("fist", "fist"), flip=False, feet=FG, down=False):
    tail(ctx, x, feet, s, t, ANGAD_SKIN, flip=not flip)
    purush(ctx, x, feet, s, t, "angad", mood=mood, robe=ANGAD_ROBE, border=GOLD_L, joints=joints, kinds=kinds,
           flip=flip, down=down)


def lakshman(ctx, x, s, t, mood="firm", flip=False):
    def bow(c):
        c.new_path()
        c.move_to(106, -900)
        c.curve_to(192, -640, 192, -400, 106, -160)
        c.set_source_rgb(*GOLD_D[:3])
        c.set_line_width(13)
        c.stroke()
        c.set_source_rgb(*GOLD_L[:3])
        c.set_line_width(7)
        c.stroke()
    purush(ctx, x, FG, s, t, "lakshman", mood=mood, robe=LAKSHMAN_ROBE, border=GOLD_L, front=bow, flip=flip)


def ravan(ctx, x, s, t, mood="anger", joints=None, kinds=("relaxed", "relaxed"), flip=False, down=False, feet=FG):
    """Das sir: four heads to his right, five to his left, behind the main one, then the body over their necks."""
    ctx.save()
    ctx.translate(x, feet + (226 * s if down else 0))
    ctx.scale(-s if flip else s, s)
    for k, side in ((1, -1), (2, -1), (3, -1), (4, -1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1)):
        hx = side * (78 + 74 * (k - 1))
        hy = -800 + 26 * k
        sc = 0.80 - 0.035 * k
        ctx.save()
        ctx.translate(hx, hy)
        ctx.rotate(side * 0.05 * k + 0.015 * math.sin(t * 1.4 + k))
        ctx.scale(sc, sc)
        p.face(ctx, t + k * 0.37, "ravan_side", mood)
        ctx.restore()
    ctx.restore()
    purush(ctx, x, feet, s, t, "ravan", mood=mood, joints=joints, kinds=kinds, flip=flip, down=down)


def meghnad(ctx, x, s, t, mood="anger", joints=None, kinds=("relaxed", "relaxed"), flip=False, down=False, shiver=0.0):
    purush(ctx, x, FG, s, t, "meghnad", mood=mood, robe=MEGHNAD_ROBE, border=GOLD_L, joints=joints, kinds=kinds,
           flip=flip, down=down, shiver=shiver)


def yoddha(ctx, i, x, s, t, mood="anger", joints=None, kinds=("relaxed", "relaxed"), flip=False, down=False, shiver=0.0):
    purush(ctx, x, FG, s, t, f"yoddha{i}", mood=mood, robe=YODDHA_ROBES[i], border=hexc("#2A1A10"), joints=joints,
           kinds=kinds, flip=flip, down=down, shiver=shiver)


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, wide=1.0, feet=FG):
    """A cut-out figure: clip box sized from the rig (feet at y=0, crown ~-1010), so masks stay cheap."""
    w = 300 * s * wide
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w, feet - 1060 * s, 2 * w, 1060 * s + 30))


# ============================================================ paper worlds
def _ease(u):
    return ease_out_cubic(clamp(u))


def camp_night(ctx, tq, dawn=0.0):
    sky = tuple(tuple(lerp(a, b, dawn) for a, b in zip(hexc(c1), hexc(c2)))
                for c1, c2 in zip(("#05081A", "#0B1232", "#142048", "#1E2C5A"), ("#3A1E3E", "#8A3A44", "#D0703E", "#F2A85A")))
    pc.paper_sky(ctx, sky, seed=31, top=140, span=900)
    if dawn < 0.5:
        r = __import__("random").Random(3)
        for _ in range(30):
            x, y = r.uniform(0, W), r.uniform(120, 760)
            circle(ctx, x, y, r.uniform(2, 4.5), (1, 0.96, 0.85), (1 - dawn * 2) * (0.5 + 0.5 * math.sin(tq * 3 + x)))
    glow(ctx, 820, 420, 260, (1, 0.95, 0.8) if dawn < 0.5 else GOLD_A, 0.25)
    pc.disc(ctx, 820, 420, 70, "#F4EED8" if dawn < 0.5 else "#F6C65A")
    # Lanka across the water: golden towers on the far shore
    for i, (x, h, w) in enumerate(((640, 190, 60), (720, 280, 70), (800, 220, 56), (880, 330, 80), (970, 240, 64), (1040, 170, 50))):
        ctx.move_to(x - w / 2, 1000)
        ctx.line_to(x - w / 2, 1000 - h * 0.7)
        ctx.line_to(x, 1000 - h)
        ctx.line_to(x + w / 2, 1000 - h * 0.7)
        ctx.line_to(x + w / 2, 1000)
        ctx.close_path()
        ctx.set_source_rgb(*mix(hexc("#3A2A10"), hexc("#C8902E"), 0.35 + 0.4 * dawn))
        ctx.fill()
    for k, (y, c) in enumerate(((1000, "#14305A"), (1060, "#1C4274"), (1120, "#26568E"))):       # the sea, wave by wave
        pc.torn_layer(ctx, y + 6 * math.sin(tq * 2 + k), mix(hexc(c), hexc("#E8905A"), 0.3 * dawn), seed=40 + k + int(tq * 4) % 3,
                      amp=10, wave=0.02, jag=3, shadow=0.2)
    pc.torn_layer(ctx, 1200, mix(hexc("#3A3020"), hexc("#B88A50"), dawn), seed=47, amp=14, jag=4)   # sand
    # the vanar sena on the dunes: heads with round ears
    r = __import__("random").Random(9)
    for i in range(16):
        x = 20 + i * 70 + r.uniform(-14, 14)
        y = 1230 + r.uniform(-10, 10)
        for dx, dy, c in ((5, 6, (0.04, 0.02, 0.02, 0.45)), (0, 0, None)):
            ctx.arc(x + dx, y + dy, 26, 0, math.tau)
            ctx.arc(x - 26 + dx, y - 4 + dy, 9, 0, math.tau)
            ctx.new_sub_path()
            ctx.arc(x + 26 + dx, y - 4 + dy, 9, 0, math.tau)
            ctx.rectangle(x - 30 + dx, y + 10 + dy, 60, 80)
            if c:
                ctx.set_source_rgba(*c)
            else:
                ctx.set_source_rgb(*mix(hexc("#2A2018"), hexc("#7A5A3A"), dawn))
            ctx.fill()
    pc.torn_layer(ctx, 1500, mix(hexc("#2A2216"), hexc("#9A7040"), dawn), seed=49, amp=12, jag=5, shadow=0.35)


def lanka_sabha(ctx, tq, throne=True, red=0.0):
    """Golden Lanka darbar: black-gold wall, cut-out golden arches and pillars, torches, the tiered throne."""
    ctx.set_source_rgb(*mix(hexc("#1A0C06"), hexc("#3A0606"), red))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for cx in (140, 540, 940):
        for dx, dy, c in ((10, 12, (0.03, 0.01, 0.0, 0.55)), (-5, -5, (*pc.PAPER, 0.4)), (0, 0, None)):
            ctx.move_to(cx - 150 + dx, 1500 + dy)
            ctx.line_to(cx - 150 + dx, 640 + dy)
            ctx.arc(cx + dx, 640 + dy, 150, math.pi, 0)
            ctx.line_to(cx + 150 + dx, 1500 + dy)
            ctx.close_path()
            if c:
                ctx.set_source_rgba(*c)
            else:
                ctx.set_source_rgb(*hexc("#0C0603"))
            ctx.fill()
    for px in (340, 740):
        for dx, c in ((10, (0.03, 0.01, 0, 0.55)), (-4, (*pc.PAPER, 0.6)), (0, None)):
            ctx.rectangle(px - 46 + dx, 300, 92, 1220)
            if c:
                ctx.set_source_rgba(*c)
            else:
                ctx.set_source_rgb(*hexc("#B8862C"))
            ctx.fill()
        for y in (380, 900, 1420):
            rgba(ctx, hexc("#FFE08A"))
            ctx.rectangle(px - 52, y, 104, 18)
            ctx.fill()
    for tx in (140, 940):                                   # torches
        fl = 1 + 0.12 * math.sin(tq * 14 + tx)
        glow(ctx, tx, 560, 220 * fl, hexc("#FF9A3A"), 0.5)
        line(ctx, [(tx, 720), (tx, 600)], hexc("#5A3A1A"), 10)
        ctx.move_to(tx - 22, 600)
        ctx.curve_to(tx - 26, 560, tx - 6, 530 - 20 * fl, tx, 500 - 26 * fl)
        ctx.curve_to(tx + 6, 530 - 20 * fl, tx + 26, 560, tx + 22, 600)
        ctx.close_path()
        ctx.set_source_rgb(*hexc("#FFB23A"))
        ctx.fill()
    if throne:                                              # stepped golden sinhasan behind Ravan
        for k, (w, y, c) in enumerate(((520, 760, "#8A1418"), (440, 820, "#D4A03A"), (380, 860, "#8A1418"))):
            for dx, dy, cc in ((10, 12, (0.03, 0.01, 0, 0.55)), (-5, -5, (*pc.PAPER, 0.7)), (0, 0, None)):
                ctx.move_to(780 - w / 2 + dx, 1500 + dy)
                ctx.line_to(780 - w / 2 + dx, y + 80 + dy)
                ctx.curve_to(780 - w / 2 + dx, y + dy, 780 + w / 2 + dx, y + dy, 780 + w / 2 + dx, y + 80 + dy)
                ctx.line_to(780 + w / 2 + dx, 1500 + dy)
                ctx.close_path()
                if cc:
                    ctx.set_source_rgba(*cc)
                else:
                    ctx.set_source_rgb(*hexc(c))
                ctx.fill()
    r = __import__("random").Random(8)                      # courtiers in rows (dark paper)
    for row, (y, c) in enumerate(((1470, "#1E0E08"), (1530, "#120804"))):
        for i in range(12):
            x = 20 + i * 94 + (47 if row else 0)
            hh = r.uniform(0.9, 1.1)
            ctx.arc(x, y - 70 * hh, 34, 0, math.tau)
            ctx.rectangle(x - 48, y - 46 * hh, 96, 120)
            ctx.set_source_rgb(*hexc(c))
            ctx.fill()
            ctx.move_to(x - 22, y - 100 * hh)
            ctx.line_to(x, y - 132 * hh)
            ctx.line_to(x + 22, y - 100 * hh)
            ctx.close_path()
            ctx.set_source_rgb(*hexc("#6A4A1A"))
            ctx.fill()
    pc.torn_layer(ctx, 1560, mix(hexc("#5A3A12"), hexc("#5A0E0A"), red), seed=52, amp=8, jag=4, shadow=0.4)    # golden floor


def floor_crack(ctx, x, y, u, s=1.0):
    """Paper cracks running out from the planted foot."""
    if u <= 0:
        return
    r = __import__("random").Random(77)
    for k in range(9):
        ang = math.pi + (k / 8) * math.pi + r.uniform(-0.12, 0.12)
        ang = ang if k % 2 else -ang
        ln = (120 + r.uniform(0, 200)) * s * u
        pts = [(x, y)]
        for j in range(1, 5):
            q = j / 4
            pts.append((x + math.cos(ang) * ln * q + r.uniform(-12, 12) * s, y + abs(math.sin(ang)) * ln * q * 0.25 + r.uniform(-5, 5) * s))
        line(ctx, pts, hexc("#1A0A04"), 7 * s)
        line(ctx, [(a + 2, b - 2) for a, b in pts], hexc("#FFE08A"), 2 * s, 0.7)


def parchment(ctx, tq):
    ctx.set_source_rgb(*hexc("#E8D2A0"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(4):                                     # the four seas, as wavy ink bands
        y = 520 + k * 260
        for j in range(3):
            ctx.move_to(-40, y + j * 24)
            for x in range(-40, W + 80, 40):
                ctx.line_to(x, y + j * 24 + 10 * math.sin(x * 0.03 + tq * 2 + k + j))
            stroke(ctx, hexc("#7A5A30"), 3, 0.55)
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.7)
    g.add_color_stop_rgba(0, 0.3, 0.18, 0.05, 0)
    g.add_color_stop_rgba(1, 0.3, 0.18, 0.05, 0.6)
    ctx.set_source(g)
    ctx.paint()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0 = the foot hitting the floor (cracks, dust, kick), tilt up to Angad's calm face, then pull wide on a
    whole sabha that has already lost: fallen warriors and a furious Ravan."""

    def beats(self, d):
        return {"l": self.cue("LANKA", d * 0.55), "h": self.cue("HILA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["l"], "whoosh"), (b["h"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        AX, AS = 400, 1.0
        foot = (AX - 34 * AS, FG - 20)
        tilt = _ease((tq - 0.7) / 0.9)                   # foot -> face
        wide = _ease((tq - b["l"]) / 0.6)                # face -> whole sabha
        fx = lerp(foot[0], AX, tilt)
        fy = lerp(foot[1], head_y(AS) + 60, tilt)
        z = lerp(lerp(2.6, 1.9, tilt), 1.0, wide)
        k = 1.0 - wide
        sx, sy = pc.shake(tq, 0.0, amp=26, decay=5)
        hx2, hy2 = pc.shake(tq, b["h"], amp=16)
        ctx.save()
        ctx.translate(sx + hx2, sy + hy2)
        pc.cam(ctx, fx, fy, z, k=k)
        lanka_sabha(ctx, tq)
        piece(ctx, lambda: ravan(ctx, 800, 0.82, tq, mood="anger"), 800, tq, s=0.82, wide=2.4, seed=2)
        for i, x in enumerate((120, 640)):              # warriors already thrown down around him
            piece(ctx, lambda i=i, x=x: yoddha(ctx, i, x, 0.78, tq, mood="shock", down=True, joints=PULL, kinds=("open", "open"),
                                               flip=x > AX), x, tq, s=0.78, seed=10 + i)
        floor_crack(ctx, *foot, clamp(tq / 0.25), s=1.2)
        piece(ctx, lambda: angad(ctx, AX, AS, tq, mood="firm"), AX, tq, s=AS, seed=1)
        pc.bits(ctx, tq, n=26, seed=6, cols=("#FFD27A", "#C8902E", "#FFF2D0"), fall=-110, drift=40, size=(5, 12),
                y0=FG - 400, y1=FG + 40, a=max(0.0, 1 - tq * 0.8))
        ctx.restore()
        pc.pulse(ctx, (tq - b["h"]) / 0.6, col=(1.0, 0.8, 0.3), a=0.4)
        pc.label(ctx, 540, 330, ["EK", "PAIR"], t - 0.15, red=("PAIR",), size=100, seed=1)
        pc.label(ctx, 540, 470, ["POORI", "LANKA", "HAARI"], t - b["h"], red=("HAARI",), size=74, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Doot(Cued):
    def beats(self, d):
        return {"a": self.cue("ANGAD", d * 0.45), "s": self.cue("SHANTI", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["a"], "ghanti"), (b["s"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        pan = _ease((tq - b["a"] + 0.2) / 0.7)
        ctx.save()
        pc.cam(ctx, lerp(380, 600, pan), 900, lerp(1.12, 1.0, pan), k=0.0)
        camp_night(ctx, tq)
        glow(ctx, 300, head_y(0.95) + 40, 300, GOLD_A, 0.30)
        piece(ctx, lambda: hanuman(ctx, 110, FG, 0.80, tq, amt=0.0, mood="smile", gada=True), 110, tq, s=0.80, wide=1.3, seed=4)
        piece(ctx, lambda: lakshman(ctx, 520, 0.84, tq), 520, tq, s=0.84, wide=1.3, seed=5)
        piece(ctx, lambda: shriram(ctx, 300, FG, 0.95, tq, mood="calm", joints=BLESS, kinds=("relaxed", "open")), 300, tq,
              s=0.95, wide=1.4, seed=3)
        piece(ctx, lambda: angad(ctx, 830, 0.92, tq, mood="firm", joints=NAMASTE, kinds=(None, None), flip=True), 830, tq,
              s=0.92, enter=b["a"] - 0.3, side=1, seed=6)
        pc.bits(ctx, tq, n=16, seed=7, cols=("#FFF2D0", "#F3CD72"), fall=30, drift=20, size=(3, 6), a=0.7)
        ctx.restore()
        pc.label(ctx, 540, 330, ["SHANTI", "DOOT"], t - b["s"], red=("DOOT",), size=96, seed=3)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Hansi(Cued):
    def beats(self, d):
        return {"h": self.cue("THAHAKA", d * 0.15), "b": self.cue("BANDAR", d * 0.60)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "boom"), (b["b"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        laugh = math.sin(tq * 9) * 6 * clamp((tq - b["h"]) / 0.3)
        ctx.save()
        pc.cam(ctx, 780, head_y(1.0) + 80, 1.0 + 0.45 * _ease((tq - b["h"]) / 0.4) - 0.40 * _ease((tq - b["b"]) / 0.5),
               k=_ease((tq - b["h"]) / 0.4) * (1 - _ease((tq - b["b"]) / 0.5)))
        lanka_sabha(ctx, tq)
        ctx.save()
        ctx.translate(0, laugh)
        piece(ctx, lambda: ravan(ctx, 780, 1.0, tq, mood="joy", joints=LAUGH, kinds=("fist", "fist")), 780, tq, s=1.0,
              wide=2.4, seed=2)
        ctx.restore()
        piece(ctx, lambda: meghnad(ctx, 1010, 0.80, tq, mood="smile", flip=True), 1010, tq, s=0.80, seed=8)
        piece(ctx, lambda: angad(ctx, 200, 0.92, tq, mood="calm", joints=None, kinds=("relaxed", "relaxed")), 200, tq,
              s=0.92, enter=0.0, side=-1, seed=1)
        ctx.restore()
        pc.label(ctx, 540, 330, ["EK", "BANDAR?"], t - b["b"], red=("BANDAR?",), size=96, seed=4)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Bali(Cued):
    """Sepia paper flashback: Bali sweeps across the four seas with Ravan pinned under his arm."""

    def beats(self, d):
        return {"b": self.cue("BALI", d * 0.35), "s": self.cue("SAMANDAR", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["b"], "boom"), (b["s"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        parchment(ctx, tq)
        fly = clamp(tq / max(d, 0.5))
        bx = lerp(820, 300, ease_in_out(fly))               # sweeps across the middle of the frame, not off it
        by = 1420 - 120 * math.sin(fly * math.pi * 2)
        ink = hexc("#3A2410")

        def bali_fig():
            ctx.save()
            ctx.translate(bx, by)
            ctx.rotate(-0.25)
            ctx.translate(-bx, -by)
            tail(ctx, bx, by, 1.15, tq, BALI_SKIN, flip=True, lift=1.0)
            ravan(ctx, bx + 230, 0.50, tq, mood="shock", feet=by - 330, flip=True)
            purush(ctx, bx, by, 1.15, tq, "bali", mood="smile", robe=ANGAD_ROBE, joints=((-140, -600), (-90, -760), (180, -560), (250, -430)),
                   kinds=("fist", "fist"))
            ctx.restore()

        m.silhouette(ctx, bali_fig, ink, rim=hexc("#C8902E"))
        # Angad remembering, small and calm in the corner (present day, in colour)
        piece(ctx, lambda: angad(ctx, 170, 0.70, tq, mood="smile", joints=HIPS), 170, tq, s=0.70, seed=1, feet=1180)
        pc.label(ctx, 540, 330, ["BALI", "KA", "BETA"], t - b["b"], red=("BALI",), size=92, bg="#FFF2D0", seed=5)
        pc.label(ctx, 540, 470, ["4", "SAMANDAR"], t - b["s"], red=("4",), size=70, seed=6)
        pc.tear_in(ctx, t, col="#3A2410")
        pc.grain(ctx)


class Shart(Cued):
    def beats(self, d):
        return {"p": self.cue("JAMA", d * 0.10), "r": self.cue("LAUT", d * 0.55), "s": self.cue("SITA", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(b["p"] + 0.1, "boom"), (b["r"], "shimmer"), (b["s"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        hit = b["p"] + 0.15
        AX, AS = 540, 1.12
        foot = (AX - 34 * AS, FG - 20)
        up = _ease((tq - b["r"]) / 0.8)
        sx, sy = pc.shake(tq, hit, amp=22, decay=5)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, AX, lerp(FG - 250, head_y(AS) + 120, up), lerp(1.45, 1.15, up), k=1.0)
        lanka_sabha(ctx, tq, throne=False)
        ring = _ease((tq - hit) / 0.5)
        if ring > 0:
            glow(ctx, *foot, 260 * ring, GOLD_A, 0.55)
            ctx.save()
            ctx.translate(*foot)
            ctx.scale(1, 0.28)
            for r_, a_ in ((180 * ring, 0.9), (240 * ring, 0.5)):
                ctx.arc(0, 0, r_, 0, math.tau)
                stroke(ctx, GOLD_L, 8, a_)
            ctx.restore()
        floor_crack(ctx, *foot, _ease((tq - hit) / 0.3), s=1.4)
        piece(ctx, lambda: angad(ctx, AX, AS, tq, mood="firm"), AX, tq, s=AS, seed=1)
        pc.bits(ctx, tq, n=20, seed=8, cols=("#FFD27A", "#FFF2D0"), fall=-80, drift=30, size=(4, 9), y0=FG - 500, y1=FG + 40,
                a=clamp(ring))
        ctx.restore()
        pc.pulse(ctx, (tq - b["s"]) / 0.7, col=(1.0, 0.85, 0.45), a=0.45)
        pc.label(ctx, 540, 330, ["PAIR", "HILAO"], t - hit, red=("HILAO",), size=100, seed=7)
        pc.label(ctx, 540, 470, ["SHART:", "SITA", "MATA"], t - b["s"], red=("SITA", "MATA"), size=66, bg="#FFF2D0", seed=8)
        pc.grain(ctx)


class Koshish(Cued):
    """Three warriors and then Meghnad kneel and heave at the foot, shake, and are flung back one by one."""

    def beats(self, d):
        return {"k": self.cue("KHEENCHA", d * 0.30), "m": self.cue("MEGHNAD", d * 0.62), "t": self.cue("TAS", d * 0.82)}

    def events(self, d):
        b = self.beats(d)
        n = b["m"] / 3
        return [(0.3 + i * n, "thud") for i in range(3)] + [(b["m"] + 0.3, "boom"), (b["t"], "shankh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        AX, AS = 640, 1.0
        slot = b["m"] / 3                                  # each warrior gets a third of the time before Meghnad
        who = min(3, int(tq / max(slot, 0.1))) if tq < b["m"] else 3
        local = (tq - who * slot) if who < 3 else (tq - b["m"])
        span = slot if who < 3 else max(b["t"] - b["m"], 0.8)
        strain = clamp(local / (span * 0.7))
        thrown = _ease((local - span * 0.7) / (span * 0.3))
        kx, ky = pc.shake(tq, who * slot + span * 0.7, amp=14)
        ctx.save()
        ctx.translate(kx, ky)
        pc.cam(ctx, 460, FG - 420, 1.12 + 0.05 * strain, k=0.4)
        lanka_sabha(ctx, tq, throne=False, red=0.3 * strain)
        for i in range(min(who, 3)):                       # the ones already thrown lie back at the edge
            piece(ctx, lambda i=i: yoddha(ctx, i, 60 + 90 * i, 0.70, tq, mood="sad", down=True), 60 + 90 * i, tq, s=0.70, seed=20 + i)
        wx = 330 - 260 * thrown
        rot = -0.5 * thrown
        shiv = 1.2 * strain * (1 - thrown)
        if who < 3:
            fn = lambda: yoddha(ctx, who, wx, 0.95, tq, mood="anger", down=True, joints=PULL, kinds=("fist", "fist"), shiver=shiv)
        else:
            fn = lambda: meghnad(ctx, wx, 0.98, tq, mood="anger", down=True, joints=PULL, kinds=("fist", "fist"), shiver=shiv)
        ctx.save()
        ctx.translate(wx, FG)
        ctx.rotate(rot)
        ctx.translate(-wx, -FG)
        piece(ctx, fn, wx, tq, s=0.98, seed=30 + who)
        ctx.restore()
        piece(ctx, lambda: angad(ctx, AX, AS, tq, mood="smile"), AX, tq, s=AS, seed=1)
        pc.bits(ctx, tq, n=14, seed=9, cols=("#BFE6FF", "#FFFFFF"), fall=160, drift=10, size=(3, 6),
                y0=FG - 800, y1=FG - 300, a=strain * 0.8)                      # sweat
        ctx.restore()
        n = who + 1 if who < 3 else None
        if n:
            pc.label(ctx, 540, 330, ["YODDHA", str(n)], 1.0, red=(str(n),), size=96, bg="#FFF2D0", rot=0.03 * (n % 2 * 2 - 1), seed=n)
        else:
            pc.label(ctx, 540, 330, ["MEGHNAD", "BHI", "HAARA"], t - b["m"], red=("HAARA",), size=80, seed=9)
        pc.label(ctx, 540, 470, ["TAS", "SE", "MAS", "NAHI"], t - b["t"], red=("NAHI",), size=66, seed=10)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Charan(Cued):
    """Ravan himself kneels for the foot; Angad steps back, points toward Shri Ram, slam-in on CHARAN."""

    def beats(self, d):
        return {"j": self.cue("JHUKA", d * 0.15), "k": self.cue("KHEENCH", d * 0.42), "c": self.cue("CHARAN", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(b["j"], "thud"), (b["k"], "whoosh"), (b["c"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        kneel = _ease((tq - b["j"]) / 0.6)
        back = _ease((tq - b["k"]) / 0.35)
        slam = _ease((tq - b["c"]) / 0.3)
        AX = 700 + 60 * back
        kx, ky = pc.shake(tq, b["c"], amp=16)
        ctx.save()
        ctx.translate(kx, ky)
        pc.cam(ctx, AX, head_y(1.05) + 100, 1.0 + 0.55 * slam, k=slam)
        lanka_sabha(ctx, tq, red=0.5 * slam)
        piece(ctx, lambda: ravan(ctx, 330, 0.95, tq, mood="shock" if back > 0.5 else "anger", down=kneel > 0.5,
                                 joints=PULL if kneel > 0.5 else None, kinds=("open", "open")), 330, tq, s=0.95, wide=2.4, seed=2)
        piece(ctx, lambda: angad(ctx, AX, 1.05, tq, mood="firm", joints=POINT if back > 0.5 else HIPS,
                                 kinds=("fist", "relaxed") if back > 0.5 else ("fist", "fist"), flip=True), AX, tq, s=1.05, seed=1)
        ctx.restore()
        pc.pulse(ctx, (tq - b["c"]) / 0.7, a=0.5)
        pc.label(ctx, 540, 330, ["RAM", "KE", "CHARAN", "PAKDO"], t - b["c"], red=("CHARAN",), size=84, seed=11)
        pc.tear_in(ctx, t)
        pc.grain(ctx)


class Bharosa(Cued):
    def beats(self, d):
        return {"r": self.cue("JISKE", d * 0.40), "q": self.cue("AAPKA", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["r"], "shankh"), (b["q"], "ghanti")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = _ease((tq - b["r"]) / 0.6)
        ctx.save()
        pc.cam(ctx, 420, head_y(1.0) + 100, 1.0 + 0.10 * clamp(tq / max(d, 0.1)), k=0.0)
        camp_night(ctx, tq, dawn=1.0)
        pc.rays(ctx, 330, head_y(1.02), 20, 1500, "#E8B04A", "#F3CD72", rot=tq * 0.15, a=0.10 + 0.30 * u)
        glow(ctx, 330, head_y(1.02), 360, GOLD_A, 0.25 + 0.2 * u)
        piece(ctx, lambda: lakshman(ctx, 90, 0.82, tq), 90, tq, s=0.82, wide=1.3, seed=5)
        piece(ctx, lambda: hanuman(ctx, 980, FG, 0.82, tq, amt=0.0, mood="joy", gada=True, flip=True), 980, tq, s=0.82, wide=1.3, seed=4)
        piece(ctx, lambda: shriram(ctx, 330, FG, 1.02, tq, mood="smile", joints=BLESS, kinds=("relaxed", "open")), 330, tq,
              s=1.02, wide=1.4, seed=3)
        piece(ctx, lambda: angad(ctx, 700, 0.96, tq, mood="bhav", joints=NAMASTE, kinds=(None, None), flip=True), 700, tq,
              s=0.96, seed=1)
        pc.bits(ctx, tq, n=30, seed=11, cols=("#FFD86A", "#F3CD72", "#FF9A3A", "#FFF2D0"), fall=140, drift=40, a=u)
        ctx.restore()
        pc.label(ctx, 540, 330, ["KAUN", "HILAAYE?"], t - b["r"], red=("HILAAYE?",), size=96, seed=12)
        pc.label(ctx, 540, 470, ["AAPKA", "BHAROSA?"], t - b["q"], red=("BHAROSA?",), size=70, bg="#FFF2D0", seed=13)
        pc.tear_in(ctx, t)
        pc.grain(ctx)
        if t > d - 0.42:
            v = clamp((t - (d - 0.42)) / 0.42)
            ctx.push_group()
            Hook().draw(ctx, 0.0, d)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(v)


SCENES = [Hook, Doot, Hansi, Bali, Shart, Koshish, Charan, Bharosa]
SCENE_CLASSES = {"hook": Hook, "doot": Doot, "hansi": Hansi, "bali": Bali, "shart": Shart, "koshish": Koshish,
                 "charan": Charan, "bharosa": Bharosa}

UPLOAD = {
    "titles": [
        "Angad Ka Pair: 1 Pair Aur Poori Lanka Haar Gayi #shorts",
        "Ravan Ki Sabha Mein Angad Ka Pair Koi Kyun Nahi Hila Paya? #shorts",
        "Angad Ne Ravan Se Kaha: Mere Nahi, Ram Ke Charan Pakdo #shorts",
    ],
    "thumb_text": "KOI NAHI HILA!",
    "queries": ["angad ka pair", "angad ravan samvad", "angad ka pair kyun nahi hila"],
    "description": (
        "Angad ka pair Ravan ki sabha mein koi kyun nahi hila paya? Angad ravan samvad ki poori kahani. "
        "Yuddh se pehle Shri Ram ne Bali ke bete Angad ko shanti doot bana kar Lanka bheja. Ravan ne mazaak udaya, "
        "par Angad ne yaad dilaya ki unke pita Bali ne Ravan ko bagal mein daba kar chaaron samandar ghumaya tha. "
        "Phir Angad ne pair jama diya: koi hila de to Shri Ram laut jaayenge. Yoddha aaye, Meghnad aaya, koi hila na saka. "
        "Jab Ravan khud jhuka, Angad ne kaha: mere nahi, Shri Ram ke charan pakdo.\n\n"
        "Sources: Ramcharitmanas Lanka Kand (Angad-Ravan samvad); Valmiki Ramayana Uttara Kanda 34 (Bali aur Ravan). "
        "Pair wala prasang Tulsidas ji ki Ramcharitmanas se hai; Valmiki Ramayana mein Angad ka doot-karm alag tarah se aata hai.\n\n"
        "Aapka sabse bada bharosa kaun hai? Comment mein likhiye."
    ),
    "tags": ["angad ka pair", "angad ravan samvad", "ramcharitmanas", "ramayan shorts", "lanka kand",
             "divya rahasya", "jai shri ram", "angad"],
    "hashtags": ["#Shorts", "#Ramayan", "#DivyaRahasya"],
    "pinned_comment": "Ravan ke paas sena thi, Angad ke paas Ram ka bharosa. Aapke hisaab se asli taakat kya hai? 🙏",
}


def thumbnail(ctx):
    AX, AS = 560, 1.15
    ctx.save()
    pc.cam(ctx, AX, head_y(AS) + 260, 1.05, k=0.5)
    lanka_sabha(ctx, 0.5)
    piece(ctx, lambda: ravan(ctx, 860, 0.82, 0.5, mood="shock"), 860, 0.0, s=0.82, wide=2.4, seed=2)
    piece(ctx, lambda: yoddha(ctx, 0, 230, 0.9, 0.5, mood="anger", down=True, joints=PULL, kinds=("fist", "fist")), 230, 0.0, s=0.9, seed=3)
    floor_crack(ctx, AX - 34 * AS, FG - 20, 1.0, s=1.4)
    glow(ctx, AX - 34 * AS, FG - 20, 260, GOLD_A, 0.5)
    piece(ctx, lambda: angad(ctx, AX, AS, 0.5, mood="firm"), AX, 0.0, s=AS, seed=1)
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
    big("KOI NAHI", 205, 140, (1.0, 1.0, 1.0), 16)
    big("HILA!", 360, 170, GOLD_A, 22)
    pc.grain(ctx)


if __name__ == "__main__":
    run(__file__)
