"""Reality Shift Short - "Bhuj 1971: 300 Auraton Ne Runway Kaise Banaya?" (~46 s, 9 scenes). PAPER CUT-OUT.

  1. hook   - A Sabre screams over the airstrip; women carry rubble below; close-up
  2. bam    - 8 December night: bombs break the runway; a jet stands grounded
  3. gaon   - The officer has too few workers; the women of Madhapar walk in
  4. saree  - Saris turn from bright to green; seen from above the enemy's gunsight finds nothing
  5. siren  - The siren turns; the women dive into the bushes, eyes peek out, a Sabre passes
  6. raat   - Night, empty plates, one lantern; one woman gets up and works on
  7. gobar  - The patched strip is plastered over
  8. udaan  - 72-hour counter; on day four a jet lifts off over the cheering women
  9. end    - The question card

Facts: see SOURCES. The women are nameless drawn types, not portraits. The aircraft that took off is not named in the
sources, so neither narration nor labels name a type.
"""

import math
import random
import sys

import cairo

from core import airwar as aw
from core import delivery
from core import engine
from core import figures as fg
from core import lego
from core import papercut as pc
from core.engine import *  # noqa: F401,F403
from core.figures import form, mix, person, stroke
from shorts.chabahar import Cued
from shorts.garibpur_1971 import flag
from shorts.walong_1962 import paper_poly

TOPIC = "BHUJ AIRSTRIP 1971 MADHAPAR 300 WOMEN REBUILT RUNWAY 72 HOURS"
OUTPUTS = {"edge": "bhuj_1971_short.mp4", "files": "bhuj_1971_short.mp4"}
LEGO = {"header": "paper_tag", "caption": "none", "transition": "paper_fold", "palette": "kraft", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = None
TAIL_PAD = 0.45
TRIM = {"thresh": 0.006, "keep": 0.12, "keep_tail": 0.30}
MUSIC_BPM = 106
MUSIC_STYLE = "pulse"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}   # the user wants the 46 s take at its own speed (29 Dec 2026)
KIKI_PAUSE_MS = 150
MAX_SECONDS = 48.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "The Better India, 1 Mar 2019, 'In 1971, 300 Bhuj Women Risked Their Lives to Revive a Bombed Airstrip in 3 Days': night of "
    "8 December, Sabres, more than 14 napalm bombs; 300 villagers, mostly women, from Madhapar; pale green saris; siren and bushes; "
    "strip covered with cow dung; first night hungry; 72 hours; combat aircraft took off on day four at 4 pm.",
    "NewsBharati, 16 Dec 2021, '1971 Indo-Pak war: How 300 Bhuj women risked their lives to rebuild a dysfunctional airstrip in "
    "72 hours': the same sequence, Sqn Ldr Vijay Karnik in charge of the airfield.",
    "ThePrint (May 2025), 'In Bhuj, clouds of war brought back 1971 memories, when hundreds of women rebuilt IAF runway by hand': "
    "hide at the first siren, resume at the second, green sarees to avoid being spotted (read through a search summary only).",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "A Sabre screams over the airstrip while women carry rubble; close-up of one of them",
       [("सिर पर दुश्मन के जहाज़,", "SIR PAR DUSHMAN KE JAHAAZ,"),
        ("और नीचे तीन सौ औरतें रनवे बना रही थीं!", "AUR NEECHE TEEN SAU AURATEIN RUNWAY BANA RAHI THIN!")], "hook", RED),
    _s("bam", "8 December night: bombs break the runway; a jet stands grounded behind a crater",
       [("आठ दिसंबर, इकहत्तर।", "AATH DECEMBER, IKHATTAR."),
        ("भुज का रनवे बमों से टूट गया,", "BHUJ KA RUNWAY BAMON SE TOOT GAYA,"),
        ("हमारे जहाज़ उड़ नहीं सकते थे।", "HAMARE JAHAAZ UD NAHI SAKTE THE.")], "build", RED),
    _s("gaon", "An officer with two workers at a huge crater; the women of Madhapar walk in",
       [("मज़दूर कम थे।", "MAZDOOR KAM THE."),
        ("तब माधापर गांव की औरतें आगे आईं।", "TAB MADHAPAR GAON KI AURATEIN AAGE AAYIN.")], "punch", SAFFRON),
    _s("saree", "Bright saris turn green; from above the gunsight finds nothing",
       [("हरी साड़ियां पहनीं,", "HARI SAADIYAN PEHNIN,"),
        ("ताकि ऊपर से दिखें नहीं।", "TAAKI OOPAR SE DIKHEIN NAHI.")], "low", GREEN),
    _s("siren", "The siren turns; women hide in the bushes, eyes peek out; a Sabre passes",
       [("सायरन बजता,", "SIREN BAJTA,"),
        ("तो झाड़ियों में छिप जातीं।", "TO JHAADIYON MEIN CHHIP JAATIN.")], "build", RED),
    _s("raat", "Night, empty plates, a lantern; one woman gets up and goes on working",
       [("पहली रात भूखी सोईं,", "PEHLI RAAT BHOOKHI SOYIN,"),
        ("पर काम नहीं छोड़ा।", "PAR KAAM NAHI CHHODA.")], "low", SKY),
    _s("gobar", "The women plaster the patched strip; it melts into the desert",
       [("रनवे पर गोबर लीप दिया,", "RUNWAY PAR GOBAR LEEP DIYA,"),
        ("दुश्मन से छिपाने के लिए।", "DUSHMAN SE CHHIPAANE KE LIYE.")], "tell", GOLD),
    _s("udaan", "A 72-hour counter; a jet lifts off over the cheering women",
       [("बहत्तर घंटे में रनवे तैयार!", "BAHATTAR GHANTE MEIN RUNWAY TAIYAAR!"),
        ("और चौथे दिन, हमारे जहाज़ फिर उड़े!", "AUR CHAUTHE DIN, HAMARE JAHAAZ PHIR UDE!")], "punch", GREEN),
    _s("end", "The oldest of them looks at us; the question card",
       [("इन वीरांगनाओं को, आप एक शब्द में क्या कहेंगे?", "IN VEERANGANAON KO, AAP EK SHABD MEIN KYA KAHENGE?")], "ask", GOLD),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"RUNWAY": GOLD, "AURATEIN": SAFFRON, "DUSHMAN": RED, "HARI": GREEN, "SIREN": RED}

# ============================================================ cast
IAF = (hexc("#8FA8C8"), hexc("#5B7698"), hexc("#26374E"))


def _w(skin, hair, age):
    return {"skin": skin, "cloth": IAF, "hat": "bun", "hair": hair, "age": age, "iris": "#3A2212", "woman": True, "medals": 0}


fg.WHO.setdefault("bhuj_a", _w(fg.TAN, "#17131C", 0.05))
fg.WHO.setdefault("bhuj_b", _w(fg.DEEP, "#17131C", 0.25))
fg.WHO.setdefault("bhuj_c", _w(fg.FAIR, "#1E1618", 0.0))
fg.WHO.setdefault("bhuj_dadi", _w(fg.TAN, "#B8B2AC", 1.0))
fg.WHO.setdefault("bhuj_officer", {"skin": fg.TAN, "cloth": IAF, "hat": "peaked", "hatc": IAF, "band": "#141A2A", "tache": "#1C1614",
                                   "hair": "#1E1A1C", "age": 0.3, "rank": True, "iris": "#3A2414", "medals": 1})
fg.WHO.setdefault("bhuj_worker", {"skin": fg.DEEP, "cloth": fg.KHAKI, "hat": "turban",
                                  "hatc": (hexc("#F6EFE0"), hexc("#D8CCB4"), hexc("#8A7C62")), "tache": "#17131C", "hair": "#17131C",
                                  "age": 0.4, "iris": "#3A2414", "medals": 0})

SARI = {"red": ("#F2604E", "#C42A2A", "#661018"), "yellow": ("#FFD468", "#E09A1E", "#7E4A0A"), "blue": ("#6FA6E8", "#2E62B4", "#122E62"),
        "pink": ("#F78AB4", "#CC3E7C", "#6A1440"), "green": ("#B4D69A", "#7DA864", "#3C5A30"), "white": ("#FFFDF4", "#DCD4C0", "#8C8068")}
SARI = {k: tuple(hexc(c) for c in v) for k, v in SARI.items()}
CREW = (("bhuj_a", "red"), ("bhuj_b", "yellow"), ("bhuj_c", "blue"), ("bhuj_dadi", "pink"))


def _ease(u):
    return ease_out_cubic(clamp(u))


def tagari(ctx, x, y, s=1.0, fill="#8A8078"):
    """Iron pan heaped with rubble; (x, y) = its base."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    r = random.Random(5)
    form(ctx, [(-92, -48), (-60, -92), (-10, -112), (44, -98), (90, -48)], mix(hexc(fill), (1, 1, 1), 0.3), mix(hexc(fill), (0, 0, 0), 0.4), (0, -110),
         (0, -40), k=0.12)
    for _ in range(11):
        circle(ctx, r.uniform(-66, 66), r.uniform(-84, -54), r.uniform(8, 16), mix(hexc(fill), (0, 0, 0), r.uniform(0, 0.45)))
    form(ctx, [(-112, -56), (112, -56), (74, 0), (-74, 0)], hexc("#7A8490"), hexc("#23282F"), (-90, -50), (90, 0), k=0.05, w=2)
    line(ctx, [(-114, -56), (114, -56)], hexc("#A8B2BC"), 8)
    ctx.restore()


def naari(ctx, x, y, s, tq, who="bhuj_a", sari="red", pose="stand", mood="firm", flip=False, walk=False, kneel=False, load=False, **fk):
    """A Kutchi village woman in a sari with the pallu over her head. Rig units as figures.person: feet at 0, head at -792.
    sari: key of SARI or a (light, base, dark) tuple. pose: stand | carry | cheer | work | hip | plate."""
    p = fg.WHO[who]
    L, B, D = SARI[sari] if isinstance(sari, str) else sari
    zari = hexc("#F2C24A")
    sk = p["skin"]
    st = math.sin(tq * 7.5 + x * 0.01) if walk else 0.0
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    if kneel:
        form(ctx, [(-150, 0), (-178, -70), (-130, -210), (-66, -300), (62, -300), (150, -220), (232, -110), (246, -10), (200, 0)], mix(L, B, 0.4), D,
             (-120, -300), (170, 0), k=0.14, w=1.8, blobs=[(-60, -190, 60, 90, L, 0.5), (150, -40, 90, 30, D, 0.6)])
        for k in range(4):
            ctx.move_to(-40 + 26 * k, -290)
            ctx.curve_to(-30 + 50 * k, -190, -30 + 66 * k, -90, -60 + 80 * k, -16)
            stroke(ctx, D, 3, 0.55)
        line(ctx, [(-152, -12), (212, -12)], zari, 9)
        work = 0.10 * math.sin(tq * 7 + x)
        ctx.translate(0, -280)
        ctx.rotate(0.42 + work if pose == "work" else 0.05)
        ctx.translate(0, 440)
    else:
        for d in (-1, 1):                                                      # feet with anklets
            fx = d * 38 + 22 * st * d
            form(ctx, [(fx - 24, -26), (fx + 12, -30), (fx + 44, -8), (fx + 40, 2), (fx - 26, 2)], sk[1], sk[2], (0, -30), (0, 4), k=0.12, w=1.4)
            line(ctx, [(fx - 24, -30), (fx + 16, -32)], hexc("#D8DCE4"), 6)
        sw = 12 * st
        form(ctx, [(-60, -470), (60, -470), (88, -330), (112 + sw, -40), (106 + sw, -22), (-106 + sw, -22), (-112 + sw, -40), (-88, -330)], mix(L, B, 0.3), D,
             (-90, -460), (110, -20), k=0.07, w=1.8, blobs=[(-46, -260, 26, 170, L, 0.5), (84, -200, 34, 190, D, 0.55)])
        for k in range(6):                                                     # pleats
            ctx.move_to(-8 + 9 * k, -452)
            ctx.curve_to(-14 + 13 * k, -320, -26 + 20 * k + sw, -160, -34 + 25 * k + sw, -30)
            stroke(ctx, D, 2.6, 0.6)
        line(ctx, [(-108 + sw, -36), (108 + sw, -36)], zari, 12)
        line(ctx, [(-104 + sw, -54), (104 + sw, -54)], mix(D, (0, 0, 0), 0.2), 4)
        ctx.translate(0, 3 * abs(st) + 2 * math.sin(tq * 1.9 + len(who)))
    # pallu behind the head and back
    form(ctx, [(-66, -760), (-74, -836), (-46, -896), (0, -910), (46, -896), (74, -836), (66, -760), (98, -690), (112, -560), (84, -470), (-84, -470),
               (-112, -560), (-98, -690)], mix(B, D, 0.35), D, (-80, -880), (90, -480), k=0.15, w=1.8)
    blouse = mix(D, hexc("#7A2A3A"), 0.35)

    def arm(sh, el, wr, kind, side):
        ang = math.atan2(wr[1] - el[1], wr[0] - el[0]) + math.pi / 2
        fg.hand(ctx, wr[0], wr[1], ang, sk, kind, 1.0, side)
        fg.tube(ctx, [sh, (lerp(sh[0], el[0], 0.7), lerp(sh[1], el[1], 0.7)), el, (lerp(el[0], wr[0], 0.4), lerp(el[1], wr[1], 0.4)), wr],
                [24, 21, 19, 17, 11], sk, 10)
        m = (lerp(sh[0], el[0], 0.55), lerp(sh[1], el[1], 0.55))
        fg.tube(ctx, [sh, m], [28, 25], (mix(blouse, (1, 1, 1), 0.25), blouse, mix(blouse, (0, 0, 0), 0.4)), 8)
        nx, ny = math.cos(ang), math.sin(ang)
        for j, c in enumerate(("#F2C24A", "#D83A40", "#F2C24A", "#2E8A4E")):   # bangles
            q = 0.80 - 0.07 * j
            bx, by = lerp(el[0], wr[0], q), lerp(el[1], wr[1], q)
            line(ctx, [(bx - 15 * nx, by - 15 * ny), (bx + 15 * nx, by + 15 * ny)], hexc(c), 5)
    lsh, rsh = (-80, -678), (80, -678)
    if pose == "stand":
        arm(lsh, (-112, -560), (-100, -446), "relaxed", 1)
        arm(rsh, (112, -560), (100, -446), "relaxed", -1)
    elif pose == "carry":
        arm(lsh, (-114, -562), (-98 + 12 * st, -450), "relaxed", 1)
    elif pose == "hip":
        arm(lsh, (-150, -580), (-70, -486), "fist", 1)
        arm(rsh, (150, -580), (70, -486), "fist", -1)
    form(ctx, [(-24, -722), (-76, -704), (-90, -672), (-74, -600), (-58, -520), (-60, -440), (60, -440), (58, -520), (74, -600), (90, -672), (76, -704), (24, -722)],
         mix(blouse, (1, 1, 1), 0.28), mix(blouse, (0, 0, 0), 0.35), (-80, -700), (80, -450), k=0.13, w=1.8)
    drape = [(-4, -716), (74, -712), (94, -676), (72, -600), (34, -530), (62, -480), (64, -430), (-66, -430), (-66, -500), (-54, -560), (-30, -630)]
    form(ctx, drape, L, mix(B, D, 0.5), (-60, -700), (80, -440), k=0.10, w=1.8, blobs=[(20, -640, 34, 40, L, 0.6), (56, -520, 26, 80, D, 0.4)])
    for k in range(4):
        ctx.move_to(14 + 18 * k, -708)
        ctx.curve_to(8 + 16 * k, -640, -24 + 16 * k, -560, -56 + 20 * k, -470)
        stroke(ctx, D, 2.4, 0.5)
    ctx.move_to(-4, -716)
    ctx.curve_to(-14, -670, -42, -600, -62, -510)
    stroke(ctx, zari, 8)
    if pose == "carry":
        tagari(ctx, 0, -898, 1.0)
        arm(rsh, (160, -780), (100, -912), "fist", -1)
    elif pose == "cheer":
        w = 10 * math.sin(tq * 8 + x)
        arm(lsh, (-150, -760), (-128 + w, -890), "open", 1)
        arm(rsh, (150, -760), (128 + w, -890), "open", -1)
    elif pose == "work":
        w = 26 * math.sin(tq * 7 + x)
        arm(lsh, (-20, -560), (120 + w, -470), "relaxed", 1)
        arm(rsh, (150, -590), (210 + w, -500), "relaxed", 1)
    elif pose == "plate":
        arm(lsh, (-104, -566), (-34, -520), "relaxed", 1)
        arm(rsh, (104, -566), (34, -520), "relaxed", -1)
        ctx.save()
        ctx.translate(0, -540)
        ctx.scale(1, 0.38)
        circle(ctx, 0, 0, 92, hexc("#6E7884"))
        circle(ctx, 0, -6, 84, hexc("#D4DCE4"))
        circle(ctx, 0, -2, 66, hexc("#A4AEBA"))
        ctx.restore()
    ctx.save()
    ctx.translate(0, -792)
    ctx.scale(1.08, 1.08)
    ctx.save()                                                                 # the neck ends in a round neckline, not a square one
    ctx.rectangle(-200, -200, 400, 262)
    ctx.move_to(-30, 61)
    ctx.curve_to(-26, 96, 26, 96, 30, 61)
    ctx.close_path()
    ctx.clip()
    fg.face(ctx, tq, who, mood, **fk)
    ctx.restore()
    circle(ctx, 0, -25, 5, hexc("#C8202E"))
    ctx.new_sub_path()
    ctx.arc(-9, 23, 5.5, 0.4, math.tau - 0.6)
    stroke(ctx, hexc("#FFD868"), 1.8)
    hood = [(-54, 60), (-62, 20), (-64, -34), (-44, -82), (0, -100), (44, -82), (64, -34), (62, 20), (54, 60), (47, 20), (46, -26), (28, -53), (0, -62),
            (-28, -53), (-46, -26), (-47, 20)]
    form(ctx, hood, L, mix(B, D, 0.45), (-50, -90), (60, 40), k=0.15, w=1.6, blobs=[(-26, -76, 26, 14, L, 0.8)])
    fg.smooth(ctx, [(-49, 54), (-50, 20), (-49, -26), (-30, -57), (0, -66), (30, -57), (49, -26), (50, 20), (49, 54)], closed=False, k=0.15)
    stroke(ctx, zari, 5)
    ctx.restore()
    if pose == "duck":                                                         # both hands clapped over the head
        arm(lsh, (-168, -770), (-58, -872), "relaxed", 1)
        arm(rsh, (168, -770), (58, -872), "relaxed", -1)
    ctx.restore()


def woman(ctx, x, y, s, tq, seed=0, enter=None, side=-1, tilt_w=1.0, **kw):
    """naari as a paper puppet."""
    w, h = 330 * s * tilt_w, 1080 * s
    pc.piece(ctx, lambda: naari(ctx, x, y, s, tq, **kw), x, y, tq, enter=enter, side=side, seed=seed, bbox=(x - w, y - h, 2 * w, h + 40))


def man(ctx, x, y, s, tq, who, seed=0, enter=None, side=-1, **kw):
    pc.piece(ctx, lambda: person(ctx, x, y, s, tq, who, **kw), x, y, tq, enter=enter, side=side, seed=seed,
             bbox=(x - 330 * s, y - 1000 * s, 660 * s, 1040 * s))


# ============================================================ paper worlds
HZ = 1130


def rw(v, u):
    """Runway plane: v 0 horizon .. 1 frame bottom, u -1..1 across."""
    return 540 + u * lerp(46, 900, v), lerp(HZ, 1920, v)


def crater(ctx, v, u, r, fill=0.0, seed=1, hot=0.0):
    x, y = rw(v, u)
    r = r * lerp(0.25, 1.35, v)
    rr = random.Random(seed)
    ang = [i * math.tau / 15 for i in range(15)]
    rim = [(x + r * 1.28 * math.cos(a) * rr.uniform(0.86, 1.12), y + r * 0.46 * math.sin(a) * rr.uniform(0.86, 1.14)) for a in ang]
    paper_poly(ctx, rim, "#8C6E50" if fill < 1 else "#7A7268", shadow=0.3 * (1 - fill), edge=fill < 0.5, down=False)
    if fill < 1:
        paper_poly(ctx, [(x + (px - x) * 0.76, y + (py - y) * 0.70 + 4) for px, py in rim], "#1C1410", shadow=0, edge=False, down=False)
        if hot:
            glow(ctx, x, y, r * 1.1, hexc("#FF6A1A"), 0.6 * hot)
    if 0 < fill < 1:
        k = 0.74 * math.sqrt(fill)
        paper_poly(ctx, [(x + (px - x) * k, y + (py - y) * k) for px, py in rim], "#A89A88", shadow=0, edge=False, down=False)


SKIES = {"day": ("#4C90C8", "#86BCDC", "#C8DEE4", "#F2E6C6"), "dusk": ("#4A2440", "#A83E3E", "#E87A3A", "#FFC46A"),
         "night": ("#060A1C", "#0E1838", "#1C2A54", "#33406E"), "dawn": ("#5A6EB0", "#D08AA0", "#F8B070", "#FFE2A0")}
LANDS = {"day": ("#C2A06A", "#D8B67C", "#6E6E70"), "dusk": ("#7A4A3A", "#A8683E", "#544A4C"), "night": ("#1E2844", "#2C3856", "#262C3C"),
         "dawn": ("#B07E58", "#D2A068", "#67646A")}


def strip(ctx, tq, mood="day", cover=0.0, hangar=True):
    """The Bhuj airstrip: low Kutch hills, scrub, a runway running to the horizon. cover = plastered over 0..1 from the horizon down."""
    pc.paper_sky(ctx, SKIES[mood], seed=201, top=120, span=960)
    hill, land, tar = LANDS[mood]
    if mood == "night":
        r = random.Random(202)
        for _ in range(44):
            circle(ctx, r.uniform(0, W), r.uniform(150, 940), r.uniform(1.5, 4), (1, 0.97, 0.88), 0.4 + 0.5 * abs(math.sin(tq * 2 + r.random() * 9)))
    else:
        pc.disc(ctx, 800 if mood != "dusk" else 270, 760 if mood != "day" else 560, 86, "#FFF0B8" if mood != "dusk" else "#FFD27A")
    paper_poly(ctx, [(-500, 1080), (-100, 1010), (160, 1060), (420, 1000), (640, 1070), (900, 1010), (1200, 1060), (1600, 1030)], hill, shadow=0.25)
    if hangar:
        paper_poly(ctx, [(60, 1140), (60, 1050), (110, 1010), (200, 998), (290, 1010), (340, 1050), (340, 1140)], mix(hexc(hill), hexc("#404A44"), 0.6),
                   shadow=0.25, down=False)
        paper_poly(ctx, [(120, 1140), (120, 1062), (280, 1062), (280, 1140)], "#14161A", shadow=0, edge=False, down=False)
        paper_poly(ctx, [(930, 1140), (930, 960), (900, 960), (900, 905), (1000, 905), (1000, 960), (970, 960), (970, 1140)],
                   mix(hexc(hill), hexc("#C8C0A8"), 0.4), shadow=0.2, down=False)
    pc.torn_layer(ctx, HZ - 6, land, seed=203, amp=6, jag=4, shadow=0.25)
    a, b, c, d = rw(0, -1), rw(0, 1), rw(1.5, 1), rw(1.5, -1)
    paper_poly(ctx, [a, b, c, d], tar, shadow=0.2, down=False)
    for k in range(9):
        v0 = (k / 9) ** 1.7
        v1 = v0 + 0.05 + 0.05 * k / 9
        q = [rw(v0, -0.035), rw(v0, 0.035), rw(v1, 0.035), rw(v1, -0.035)]
        paper_poly(ctx, q, mix(hexc("#F6F0DC"), hexc(tar), 0.45 if mood == "night" else 0.1), shadow=0, edge=False, down=False)
    if cover > 0:
        v = 1.5 * cover
        r = random.Random(204)
        n = 12
        edge = [(lerp(rw(v, 1)[0], rw(v, -1)[0], i / n), rw(v, 0)[1] + r.uniform(-22, 22)) for i in range(n + 1)]
        paper_poly(ctx, [a, b] + edge, mix(hexc(land), hexc("#6E5228"), 0.45), shadow=0.12, down=False)
        for _ in range(110):                                                   # hand strokes in the plaster
            q = r.uniform(0.03, 1.2)
            if q < v - 0.03:
                x, y = rw(q, r.uniform(-0.9, 0.9))
                w = lerp(8, 90, q)
                ctx.move_to(x - w, y)
                ctx.curve_to(x - w * 0.4, y - w * 0.28, x + w * 0.4, y - w * 0.28, x + w, y)
                stroke(ctx, mix(hexc("#5A3E1A"), hexc(land), r.random() * 0.8), lerp(2, 9, q), 0.6)


def bush(ctx, x, y, s, seed=0, col="#5E8242"):
    """A round scrub bush (base at y), 220 s wide each side, 260 s high."""
    r = random.Random(seed)
    lobes = [(r.uniform(-150, 150), r.uniform(-170, -50), r.uniform(62, 88)) for _ in range(13)]
    lobes += [(-160, -56, 62), (160, -56, 62), (-70, -60, 74), (70, -60, 74), (0, -170, 80)]

    def art():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        ctx.rectangle(-400, -500, 800, 500)
        ctx.clip()
        for j, (lx, ly, rad) in enumerate(sorted(lobes, key=lambda q: q[1])):
            c = mix(hexc(col), (0, 0, 0), 0.10 + 0.035 * (j % 6))
            circle(ctx, lx, ly, rad, mix(c, (0, 0, 0), 0.35))
            circle(ctx, lx - 4, ly - 5, rad - 5, c)
            for k in range(7):
                a, q = r.uniform(0, math.tau), r.uniform(0.1, 0.75) * rad
                px, py = lx + q * math.cos(a), ly + q * math.sin(a)
                line(ctx, [(px, py), (px + 9, py - 17)], mix(c, (1, 1, 0.7), 0.35), 6)
        ctx.restore()
    pc.cutout(ctx, art, edge=6)


def huts(ctx, tq):
    """Kutch village: round white-painted bhungas with thatched cones."""
    pc.paper_sky(ctx, SKIES["dawn"], seed=211, top=120, span=960)
    pc.disc(ctx, 540, 820, 120, "#FFE9A0")
    pc.rays(ctx, 540, 820, 18, 1300, "#FFE9A0", "#FFFFFF", rot=tq * 0.08, a=0.18)
    paper_poly(ctx, [(-500, 1120), (0, 1050), (400, 1090), (800, 1040), (1600, 1110)], "#B87E58", shadow=0.25)
    for x, y, s in ((130, 1290, 1.0), (930, 1270, 0.95), (420, 1210, 0.55), (700, 1205, 0.5)):
        paper_poly(ctx, [(x - 150 * s, y), (x - 156 * s, y - 180 * s), (x + 156 * s, y - 180 * s), (x + 150 * s, y)], "#E8C8A0", shadow=0.3, down=False)
        for k in range(9):
            xx = x + (-128 + 32 * k) * s
            paper_poly(ctx, [(xx - 11 * s, y - 128 * s), (xx, y - 150 * s), (xx + 11 * s, y - 128 * s)], ("#C8342E", "#FFFFFF", "#2E6AB4")[k % 3], shadow=0, edge=False,
                       down=False)
        paper_poly(ctx, [(x - 34 * s, y), (x - 34 * s, y - 104 * s), (x + 34 * s, y - 104 * s), (x + 34 * s, y)], "#4A2A1A", shadow=0, edge=False, down=False)
        paper_poly(ctx, [(x - 205 * s, y - 160 * s), (x, y - 400 * s), (x + 205 * s, y - 160 * s)], "#A87A3E", shadow=0.3, down=False)
        for k in range(7):
            line(ctx, [(x, y - 385 * s), (x + (-170 + 57 * k) * s, y - 168 * s)], hexc("#6E4A1E"), 4 * s, 0.6)
    pc.torn_layer(ctx, 1280, "#D8A468", seed=213, amp=10, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1600, "#C28A50", seed=214, amp=12, jag=5, shadow=0.3)


def from_above(ctx, tq, scroll=0.0, green=1.0):
    """Straight down on the strip: scrub, the runway band, the women as small round saris."""
    ctx.set_source_rgb(*hexc("#CDB078"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(221)
    paper_poly(ctx, [(330, -400), (760, -400), (760, 2400), (330, 2400)], "#8E8468", shadow=0.25, down=False)
    for k in range(12):
        ctx.rectangle(536, -200 + 220 * k + scroll % 220, 18, 110)
        rgba(ctx, hexc("#D8CDA8"), 0.8)
        ctx.fill()

    def tuft(x, y, rad, c):
        pts = [(x + rad * math.cos(i * math.tau / 13) * r.uniform(0.76, 1.1), y + rad * math.sin(i * math.tau / 13) * r.uniform(0.76, 1.1)) for i in range(13)]
        paper_poly(ctx, pts, c, shadow=0.3, edge=False, down=False)
        circle(ctx, x - rad * 0.2, y - rad * 0.22, rad * 0.42, mix(hexc(c) if isinstance(c, str) else c, (1, 1, 0.8), 0.22))
    for _ in range(46):
        x = r.choice((r.uniform(-60, 300), r.uniform(790, 1140), r.uniform(330, 760)))
        y = (r.uniform(0, 2300) + scroll) % 2300 - 150
        tuft(x, y, r.uniform(36, 74), r.choice(("#7DA864", "#6E9A56", "#8CB46E")))
    for k in range(15):                                                        # women: sari, head, shadow
        x, y = r.uniform(300, 800), (r.uniform(0, 2300) + scroll) % 2300 - 150
        c = mix(SARI[("red", "yellow", "blue", "pink")[k % 4]][1], SARI["green"][1], green)
        x += 6 * math.sin(tq * 5 + k)
        soft = mix(c, (0, 0, 0), 0.25)
        fg.soft(ctx, x + 22, y + 26, 60, 46, (0, 0, 0), 0.4)
        circle(ctx, x, y, 44, soft)
        circle(ctx, x - 3, y - 4, 37, c)
        circle(ctx, x, y - 2, 19, mix(c, (1, 1, 1), 0.28))


def gunsight(ctx, x, y, tq):
    """The enemy pilot's view: dark cockpit frame and a hunting sight ring."""
    ctx.save()
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    ctx.rectangle(-300, -300, W + 600, H + 600)
    ctx.move_to(90, 640)
    ctx.curve_to(170, 520, 910, 520, 990, 640)
    ctx.line_to(1010, 1500)
    ctx.curve_to(860, 1640, 220, 1640, 70, 1500)
    ctx.close_path()
    rgba(ctx, hexc("#11161A"), 0.96)
    ctx.fill_preserve()
    stroke(ctx, hexc("#4A5A5E"), 16)
    ctx.restore()
    for w, c in ((14, hexc("#3A0A08")), (7, hexc("#FF5A3A"))):
        ctx.new_sub_path()
        ctx.arc(x, y, 150, 0, math.tau)
        stroke(ctx, c, w)
        for k in range(4):
            a = k * math.tau / 4
            line(ctx, [(x + 105 * math.cos(a), y + 105 * math.sin(a)), (x + 200 * math.cos(a), y + 200 * math.sin(a))], c, w)
    circle(ctx, x, y, 9, hexc("#FF5A3A"))


def siren(ctx, x, y, s, tq):
    """Horn siren on a pole with sound arcs."""
    def art():
        line(ctx, [(x, y), (x, y - 640 * s)], hexc("#4A3A2C"), 22 * s)
        for d in (-1, 1):
            form(ctx, [(x + d * 20 * s, y - 680 * s), (x + d * 170 * s, y - 770 * s), (x + d * 178 * s, y - 560 * s), (x + d * 20 * s, y - 630 * s)], hexc("#FF7A5A"),
                 hexc("#8A1414"), (x, y - 760 * s), (x, y - 560 * s), k=0.06, w=3)
        circle(ctx, x, y - 655 * s, 52 * s, hexc("#C8241E"))
        circle(ctx, x - 12 * s, y - 668 * s, 20 * s, hexc("#FF9A80"))
    pc.cutout(ctx, art, edge=6)
    for d in (-1, 1):
        for k in range(3):
            q = (tq * 1.7 + k / 3) % 1
            ctx.new_sub_path()
            r = (200 + 260 * q) * s
            if d > 0:
                ctx.arc(x, y - 665 * s, r, -0.5, 0.5)
            else:
                ctx.arc(x, y - 665 * s, r, math.pi - 0.5, math.pi + 0.5)
            stroke(ctx, hexc("#FFF2D0"), 16 * s, 1 - q)


def lantern(ctx, x, y, s, tq):
    glow(ctx, x, y - 70 * s, 520 * s, hexc("#FFB04A"), 0.5 + 0.06 * math.sin(tq * 9))

    def art():
        ctx.new_sub_path()
        ctx.arc(x, y - 150 * s, 44 * s, math.pi, 0)
        stroke(ctx, hexc("#5A6068"), 7 * s)
        form(ctx, [(x - 34 * s, y - 140 * s), (x + 34 * s, y - 140 * s), (x + 48 * s, y - 80 * s), (x + 36 * s, y - 30 * s), (x - 36 * s, y - 30 * s), (x - 48 * s, y - 80 * s)],
             hexc("#FFF6C8"), hexc("#FFB23A"), (x, y - 140 * s), (x, y - 30 * s), k=0.12, w=2)
        rrect(ctx, x - 48 * s, y - 34 * s, 96 * s, 34 * s, 6)
        rgba(ctx, hexc("#7A2A1E"))
        ctx.fill()
        rrect(ctx, x - 38 * s, y - 158 * s, 76 * s, 20 * s, 5)
        rgba(ctx, hexc("#7A2A1E"))
        ctx.fill()
    pc.cutout(ctx, art, edge=5)


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: a Sabre low over the strip, bombs on the horizon, women crossing with rubble; TEEN SAU: her face."""
    accent = RED

    def beats(self, d):
        return {"n": self.cue("NEECHE", d * 0.40)}

    def events(self, d):
        return [(0.0, "whoosh"), (0.45, "boom"), (self.beats(d)["n"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["n"]
        ctx.save()
        if u < 0:
            sx, sy = pc.shake(tq, 0.45, amp=24)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1100, lerp(1.10, 1.02, _ease(tq / 1.0)), k=0.1)
            strip(ctx, tq, "dusk")
            aw.blast(ctx, 830, 1140, clamp((tq + 0.25) / 1.6), s=0.8)
            aw.blast(ctx, 160, 1150, clamp((tq - 0.45) / 1.5), s=0.6)
            crater(ctx, 0.30, 0.25, 210, seed=3, hot=1)
            jx = lerp(400, 700, clamp(tq / 1.5))
            pc.cutout(ctx, lambda: aw.sabre(ctx, jx, 740, 1.16, tq, ang=0.05, bombs=True), edge=7)
            for k, (x, y, s) in enumerate(((250, 1500, 0.52), (800, 1560, 0.58), (520, 1840, 0.80))):
                who, sr = CREW[k]
                woman(ctx, x + 60 * tq, y, s, tq, seed=k + 1, who=who, sari="green", pose="carry", mood="strain" if k else "firm", walk=True)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SIR", "PAR", "DUSHMAN"], t + 0.3, red=("DUSHMAN",), size=104, seed=1)
        else:
            pc.cam(ctx, 520, 1080, lerp(1.0, 1.10, clamp(u / 2.5)), k=0.1)
            strip(ctx, tq, "dusk")
            jx = lerp(-200, 1400, clamp(u / 1.8))
            pc.cutout(ctx, lambda: aw.sabre(ctx, jx, 720, 0.6, tq, ang=0.03), edge=5)
            for k, (x, y, s) in enumerate(((130, 1450, 0.44), (930, 1470, 0.46), (330, 1400, 0.36), (760, 1390, 0.34))):
                who, sr = CREW[(k + 1) % 4]
                woman(ctx, x, y, s, tq, seed=k + 5, who=who, sari="green", pose="work" if k < 2 else "carry", kneel=k < 2, flip=x > 540, mood="strain", walk=k > 1)
            woman(ctx, 540, 2190, 1.36, tq, seed=9, enter=b["n"] - 0.25, who="bhuj_a", sari="green", pose="carry", mood="firm", sweat=0.8)
            ctx.restore()
            pc.label(ctx, 540, 300, ["300", "AURATEIN"], u, red=("300",), size=120, seed=2)
            pc.label(ctx, 540, 445, ["RUNWAY", "PAR!"], u - 0.6, size=84, bg="#FFF2D0", seed=3)
            pc.tear_in(ctx, u, col="#4A2440")
        pc.grain(ctx)


class Bam(Cued):
    """Night raid: Sabres cross, bombs fall, the strip breaks; JAHAAZ: a jet stuck behind the crater, crossed."""
    accent = RED

    def beats(self, d):
        return {"r": self.cue("RUNWAY", d * 0.30), "j": self.cue("JAHAAZ", d * 0.68)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["r"], "boom"), (b["r"] + 0.4, "boom"), (b["r"] + 0.85, "boom"), (b["j"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u, v = tq - b["r"], tq - b["j"]
        HITS = ((0.12, -0.25, 200, 0.85), (0.27, 0.30, 220, 0.4), (0.55, -0.10, 250, 0.0))
        ctx.save()
        if v < 0:
            sx, sy = pc.shake(tq, b["r"], amp=30, decay=3)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.10, clamp(tq / b["j"])), k=0.15)
            strip(ctx, tq, "night")
            for cv, cu, cr, dl in HITS:
                if u > dl + 0.1:
                    crater(ctx, cv, cu, cr, seed=int(cr), hot=1)
            for k in range(3):
                x = lerp(-250, 1500, clamp(tq / max(0.5, b["j"]))) - 330 * k
                pc.cutout(ctx, lambda x=x, k=k: aw.sabre(ctx, x, 660 + 90 * k, 0.72 - 0.08 * k, tq, ang=0.04, bombs=u < 0), edge=5)
            for k, (cv, cu, cr, dl) in enumerate(HITS):
                x, y = rw(cv, cu)
                q = (u - dl + 0.6) / 0.7
                if 0 < q < 1:
                    pc.cutout(ctx, lambda x=x, y=y, q=q: aw.bomb(ctx, x - 180 * (1 - q), lerp(700, y, q * q), 0.75, 0.5 + 0.9 * q), edge=5)
                if u > dl + 0.1:
                    glow(ctx, x, y - 60, 560, hexc("#FF8A2A"), max(0, 0.8 - (u - dl)))
                    aw.blast(ctx, x, y, clamp((u - dl - 0.1) / 1.3), s=0.6 + cv)
            ctx.restore()
            if u < 0:
                pc.label(ctx, 540, 330, ["8", "DECEMBER", "1971"], t - 0.1, red=("1971",), size=100, seed=4)
            else:
                pc.label(ctx, 540, 330, ["BHUJ", "RUNWAY", "TOOTA!"], u, red=("TOOTA!",), size=100, seed=5)
        else:
            pc.cam(ctx, 540, 1300, lerp(1.0, 1.08, clamp(v / 2)), k=0.1)
            strip(ctx, tq, "night")
            aw.smoke(ctx, tq, 760, 1130, 80, -480, n=14, r=70, col="#2A2430", a=0.7)
            for cv, cu, cr, _ in HITS:
                crater(ctx, cv, cu, cr, seed=int(cr), hot=0.5)
            pc.piece(ctx, lambda: aw.gnat(ctx, 520, 1640, 1.35, tq, gear=True, burn=False), 520, 1770, tq, seed=2, sway=0.0)
            man(ctx, 930, 1800, 0.62, tq, "bhuj_officer", seed=6, pose="behind", mood="sad", flip=True)
            for k, dd in enumerate((-1, 1)):
                q = _ease((v - 0.35 - 0.12 * k) / 0.16)
                if q > 0:
                    for w, c in ((58, pc.PAPER), (38, hexc("#E0201E"))):
                        line(ctx, [(520 - dd * 200, 1380), (520 - dd * 200 + 2 * dd * 200 * q, 1380 + 400 * q)], c, w)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JAHAAZ", "ZAMEEN", "PAR"], v, red=("ZAMEEN",), size=100, seed=6)
            pc.tear_in(ctx, v, col="#0E1838")
        pc.grain(ctx)


class Gaon(Cued):
    """An officer and two workers beside a huge hole; TAB: the women walk out of the village into the sun."""
    accent = SAFFRON

    def beats(self, d):
        return {"g": self.cue("MADHAPAR", d * 0.36)}

    def events(self, d):
        return [(0.02, "whoosh"), (self.beats(d)["g"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["g"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1300, lerp(1.0, 1.05, clamp(tq / b["g"])), k=0.1)
            strip(ctx, tq, "day")
            crater(ctx, 0.12, -0.3, 200, seed=11)
            for k, x in enumerate((190, 860)):
                man(ctx, x, 1540, 0.62, tq + k, "bhuj_worker", seed=12 + k, pose="stand", mood="sad", flip=x > 540)
            crater(ctx, 0.62, 0.0, 330, seed=13)
            man(ctx, 540, 2010, 0.98, tq, "bhuj_officer", seed=15, pose="behind", mood="fear")
            ctx.restore()
            pc.label(ctx, 540, 330, ["MAZDOOR", "KAM"], t - 0.05, red=("KAM",), size=118, seed=7)
        else:
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.10, clamp(u / 2.4)), k=0.1)
            huts(ctx, tq)
            step_in = lerp(60, 0, clamp(u / 1.6))
            for k, (x, y, s, i) in enumerate(((330, 1480, 0.50, 2), (740, 1480, 0.50, 1), (120, 1620, 0.66, 3), (950, 1620, 0.66, 0))):
                woman(ctx, x, y - step_in, s, tq + k, seed=20 + k, who=CREW[i][0], sari=CREW[i][1], pose="carry", walk=True)
            woman(ctx, 320, 1880 - step_in, 0.98, tq, seed=25, enter=b["g"] - 0.2, who="bhuj_b", sari="yellow", pose="hip", mood="firm", walk=True)
            woman(ctx, 760, 1900 - step_in, 1.02, tq + 1, seed=26, enter=b["g"] - 0.1, side=1, who="bhuj_a", sari="red", pose="carry", mood="smile", walk=True)
            ctx.restore()
            pc.bits(ctx, tq, n=18, seed=27, cols=("#F0D8A0", "#D8A468"), fall=-50, drift=60, size=(4, 10), y0=1300, y1=1900)
            pc.label(ctx, 540, 330, ["MADHAPAR", "KI", "AURATEIN"], u, red=("AURATEIN",), size=92, seed=8)
            pc.tear_in(ctx, u, col="#C28A50")
        pc.grain(ctx)


class Saree(Cued):
    """The colour of the saris wipes to green; TAAKI: through the enemy sight, only scrub."""
    accent = GREEN

    def beats(self, d):
        return {"o": self.cue("OOPAR", d * 0.45)}

    def events(self, d):
        return [(0.25, "whoosh"), (self.beats(d)["o"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["o"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.07, clamp(tq / b["o"])), k=0.1)
            strip(ctx, tq, "day", hangar=False)
            for x, y, s in ((60, 1380, 0.9), (1010, 1370, 1.0)):
                bush(ctx, x, y, s, seed=int(x))
            wipe = lerp(-150, 1250, clamp((tq - 0.2) / 0.75))
            for k, (x, y, s, i) in enumerate(((210, 1800, 0.90, 1), (870, 1800, 0.90, 2), (540, 1930, 1.08, 0))):
                q = clamp((wipe - x) / 160 + 0.5)
                col = tuple(mix(p1, p2, q) for p1, p2 in zip(SARI[CREW[i][1]], SARI["green"]))
                woman(ctx, x, y, s, tq + k, seed=30 + k, who=CREW[i][0], sari=col, pose="hip" if k == 2 else "stand", mood="firm")
            ctx.restore()
            pc.label(ctx, 540, 330, ["HARI", "SAREE"], t - 0.05, red=("HARI",), size=124, bg="#CDE8A8", seed=9)
        else:
            from_above(ctx, tq, scroll=u * 130)
            ctx.restore()
            gx, gy = 540 + 190 * math.sin(u * 2.3), 1060 + 170 * math.sin(u * 1.7 + 1)
            gunsight(ctx, gx, gy, tq)
            pc.label(ctx, 540, 330, ["KUCH", "DIKHA?"], u - 0.1, red=("DIKHA?",), size=116, seed=10)
            pc.tear_in(ctx, u, col="#11161A")
        pc.grain(ctx)


class Siren(Cued):
    """The siren turns, the women run; JHAADIYON: bushes with eyes, a Sabre crosses."""
    accent = RED

    def beats(self, d):
        return {"j": self.cue("JHAADIYON", d * 0.38)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "alarm"), (b["j"], "thud"), (b["j"] + 0.4, "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["j"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1150, lerp(1.06, 1.0, _ease(tq / 0.8)), k=0.1)
            strip(ctx, tq, "dusk", hangar=False)
            siren(ctx, 540, 1540, 1.15, tq)
            for k, (x, y, s) in enumerate(((200, 1700, 0.74), (880, 1700, 0.74), (430, 1900, 0.9))):
                fl = x < 540
                woman(ctx, x + (-1 if fl else 1) * 210 * tq, y, s, tq + k, seed=40 + k, who=CREW[k][0], sari="green", pose="duck", mood="fear", flip=fl, walk=True)
            ctx.restore()
            pc.pulse(ctx, (tq * 1.5) % 1, a=0.45)
            pc.label(ctx, 540, 330, ["SIREN!"], t - 0.02, red=("SIREN!",), size=140, seed=11)
        else:
            pc.cam(ctx, 540, 1300, lerp(1.0, 1.08, clamp(u / 1.6)), k=0.1)
            strip(ctx, tq, "dusk", hangar=False)
            jx = lerp(-300, 1250, clamp((u - 0.1) / 1.5))
            pc.cutout(ctx, lambda: aw.sabre(ctx, jx, 760, 0.95, tq, ang=0.02, bombs=True), edge=6)
            down = _ease(u / 0.35)
            for k, (x, y, s) in enumerate(((250, 1560, 0.72), (820, 1540, 0.72), (180, 1880, 1.0), (560, 1900, 1.05), (930, 1880, 1.0))):
                hy = y + lerp(380, 530, down) * s
                ctx.save()
                ctx.rectangle(-400, -400, 1900, y + 400 - 6)
                ctx.clip()
                woman(ctx, x, hy, s, tq + k, seed=50 + k, who=CREW[k % 4][0], sari="green", pose="stand", mood="fear", look=(0.25 * math.sin(tq * 2 + k), -0.35))
                ctx.restore()
                bush(ctx, x, y + 60 * s, 1.05 * s, seed=60 + k)
            ctx.restore()
            pc.label(ctx, 540, 330, ["JHAADIYON", "MEIN"], u, red=("JHAADIYON",), size=108, bg="#CDE8A8", seed=12)
            pc.tear_in(ctx, u, col="#4A2440")
        pc.grain(ctx)


class Raat(Cued):
    """Empty plates by one lantern; KAAM: she kneels at the hole and goes on."""
    accent = SKY

    def beats(self, d):
        return {"k": self.cue("KAAM", d * 0.52)}

    def events(self, d):
        return [(0.3, "tick"), (self.beats(d)["k"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["k"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1400, lerp(1.0, 1.08, clamp(tq / b["k"])), k=0.1)
            strip(ctx, tq, "night", hangar=False)
            glow(ctx, 540, 1560, 800, hexc("#FFB04A"), 0.35)
            woman(ctx, 220, 1590, 0.80, tq, seed=70, who="bhuj_c", sari="green", pose="plate", mood="sad", kneel=True)
            woman(ctx, 860, 1590, 0.80, tq + 1, seed=71, who="bhuj_b", sari="green", pose="plate", mood="sad", kneel=True, flip=True)
            woman(ctx, 600, 1850, 1.12, tq + 2, seed=72, who="bhuj_dadi", sari="green", pose="plate", mood="sad", kneel=True, look=(0, 0.5))
            lantern(ctx, 210, 1800, 1.25, tq)
            ctx.restore()
            pc.label(ctx, 540, 330, ["PEHLI", "RAAT", "BHOOKHI"], t - 0.05, red=("BHOOKHI",), size=100, seed=13)
        else:
            pc.cam(ctx, 560, 1450, lerp(1.0, 1.10, clamp(u / 1.5)), k=0.1)
            strip(ctx, tq, "night", hangar=False)
            crater(ctx, 0.20, 0.35, 220, fill=0.6, seed=14)
            crater(ctx, 0.60, 0.22, 300, fill=lerp(0.25, 0.8, clamp(u / 1.5)), seed=15)
            glow(ctx, 760, 1600, 620, hexc("#FFB04A"), 0.35)
            woman(ctx, 160, 1500, 0.56, tq, seed=73, who="bhuj_c", sari="green", pose="carry", mood="strain", walk=True)
            woman(ctx, 900, 1480, 0.50, tq + 1, seed=74, who="bhuj_b", sari="green", pose="work", mood="strain", kneel=True, flip=True, tilt_w=1.4)
            woman(ctx, 330, 1840, 1.05, tq, seed=75, who="bhuj_a", sari="green", pose="work", mood="firm", kneel=True, tilt_w=1.5, sweat=0.8)
            lantern(ctx, 930, 1800, 1.0, tq)
            ctx.restore()
            pc.label(ctx, 540, 330, ["KAAM", "NAHI", "RUKA"], u, red=("NAHI", "RUKA"), size=112, seed=16)
            pc.tear_in(ctx, u, col="#0E1838")
        pc.grain(ctx)


class Gobar(Cued):
    """The plaster spreads down the strip from the horizon; DUSHMAN: from above the runway is gone."""
    accent = GOLD

    def beats(self, d):
        return {"c": self.cue("CHHIPAANE", d * 0.55)}

    def events(self, d):
        return [(0.05, "whoosh"), (self.beats(d)["c"], "thud")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["c"]
        cover = lerp(0.12, 0.72, clamp(tq / (b["c"] + 0.4)))
        if u > 0:
            cover = lerp(cover, 1.0, _ease(u / 0.7))
        ctx.save()
        pc.cam(ctx, 540, 1350, lerp(1.07, 1.0, clamp(tq / d)), k=0.1)
        strip(ctx, tq, "day", cover=cover)
        if u > 0.2:
            jx = lerp(1350, -350, clamp((u - 0.2) / 1.5))
            pc.cutout(ctx, lambda: aw.sabre(ctx, jx, 700, 0.62, tq, flip=True), edge=5)
            text(ctx, "?", jx + 40, 560, 170, hexc("#E0201E"), font=CAPTION_FONT, bold=False, stroke=(1, 1, 1), stroke_w=14)
        for k, (x, y, s, i, fl) in enumerate(((415, 1330, 0.42, 1, False), (690, 1360, 0.42, 2, True), (820, 1700, 0.82, 3, True), (240, 1850, 1.0, 0, False))):
            woman(ctx, x, y, s, tq + 0.4 * k, seed=80 + k, who=CREW[i][0], sari="green", pose="work", kneel=True, flip=fl, mood="strain" if k % 2 else "firm", tilt_w=1.5)
        pc.cutout(ctx, lambda: tagari(ctx, 560, 1870, 1.15, fill="#6A4E22"), edge=6)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["GOBAR", "KA", "LEP"], t - 0.05, red=("GOBAR",), size=118, seed=17)
        else:
            pc.label(ctx, 540, 330, ["RUNWAY", "GAAYAB!"], u, red=("GAAYAB!",), size=118, seed=18)
        pc.grain(ctx)


class Udaan(Cued):
    """The hour counter runs to 72, the last hole closes; CHAUTHE: a jet lifts off over the cheering women."""
    accent = GREEN

    def beats(self, d):
        return {"u": self.cue("CHAUTHE", d * 0.42)}

    def events(self, d):
        b = self.beats(d)
        return [(0.1, "tick"), (0.5, "tick"), (0.95, "boom"), (b["u"], "whoosh"), (b["u"] + 0.5, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["u"]
        ctx.save()
        if u < 0:
            q = clamp(tq / 0.95)
            pc.cam(ctx, 540, 1300, lerp(1.0, 1.07, clamp(tq / b["u"])), k=0.1)
            strip(ctx, tq, "dawn")
            crater(ctx, 0.14, -0.3, 200, fill=clamp(q * 1.6), seed=21)
            crater(ctx, 0.50, 0.12, 330, fill=clamp(q * 1.02), seed=22)
            woman(ctx, 200, 1730, 0.84, tq, seed=90, who="bhuj_b", sari="green", pose="work" if q < 1 else "cheer", kneel=q < 1, mood="strain" if q < 1 else "smile",
                  tilt_w=1.5)
            woman(ctx, 890, 1760, 0.88, tq, seed=91, who="bhuj_a", sari="green", pose="work" if q < 1 else "cheer", kneel=q < 1, flip=True,
                  mood="strain" if q < 1 else "smile", tilt_w=1.5)
            ctx.restore()
            pc.label(ctx, 540, 340, [str(int(lerp(1, 72, q))), "GHANTE"], t + 0.3, red=(str(int(lerp(1, 72, q))),), size=140, seed=19)
        else:
            sx, sy = pc.shake(tq, b["u"] + 0.5, amp=16)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(u / 2.5)), k=0.1)
            strip(ctx, tq, "dawn")
            pc.rays(ctx, 800, 760, 20, 1500, "#FFF0B8", "#FFFFFF", rot=tq * 0.1, a=0.22)
            q = clamp(u / 2.4)
            jx, jy = lerp(120, 760, _ease(q)), lerp(1130, 700, _ease(q))
            aw.smoke(ctx, tq, jx - 340, jy + 90, -260, 130, n=10, r=30, col="#F4EEE4", a=0.55, fire=False)
            pc.cutout(ctx, lambda: aw.gnat(ctx, jx, jy, 1.12, tq, ang=-0.22, gear=u < 0.7), edge=7)
            flag(ctx, 690, 1560, 1.5, tq)
            for k, (x, y, s, i) in enumerate(((330, 1500, 0.48, 2), (600, 1490, 0.46, 1), (170, 1720, 0.72, 3), (880, 1760, 0.78, 1), (520, 1920, 0.98, 0))):
                woman(ctx, x, y, s, tq + 0.3 * k, seed=95 + k, who=CREW[i][0], sari="green", pose="cheer", mood="smile")
            ctx.restore()
            pc.bits(ctx, tq, n=30, seed=28, cols=("#FF9933", "#FFFFFF", "#138808"), fall=130, drift=40)
            pc.label(ctx, 540, 330, ["DIN", "4:", "UDAAN!"], u, red=("UDAAN!",), size=124, seed=20)
            pc.tear_in(ctx, u, col="#D08AA0")
        pc.grain(ctx)


class End(Cued):
    """Three generations on the runway they built; the question card drops."""
    accent = GOLD

    def beats(self, d):
        return {"q": 0.15}

    def events(self, d):
        return [(0.15, "whoosh"), (0.8, "tick")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1400, lerp(1.0, 1.07, clamp(tq / d)), k=0.0)
        strip(ctx, tq, "dawn", hangar=False)
        woman(ctx, 200, 1850, 0.84, tq, seed=100, who="bhuj_c", sari="green", pose="carry", mood="smile")
        woman(ctx, 880, 1850, 0.84, tq + 1, seed=101, who="bhuj_b", sari="green", pose="hip", mood="smile")
        woman(ctx, 540, 1990, 1.02, tq + 2, seed=102, who="bhuj_dadi", sari="green", pose="hip", mood="smile")
        ctx.restore()
        lego.ending(sys.modules[__name__], ctx, t, t - 0.05, t - 0.6, question=("VEERANGANAON KO", "EK SHABD?"), suggestions=("NAMAN", "SHERNI", "JAI HIND"), y=560)
        pc.grain(ctx)


SCENES = [Hook(), Bam(), Gaon(), Saree(), Siren(), Raat(), Gobar(), Udaan(), End()]
SCENE_CLASSES = {"hook": Hook, "bam": Bam, "gaon": Gaon, "saree": Saree, "siren": Siren, "raat": Raat, "gobar": Gobar, "udaan": Udaan, "end": End}

UPLOAD = {
    "titles": [
        "Bhuj 1971: 300 Auraton Ne 72 Ghante Mein Runway Kaise Banaya? #shorts",
        "1971: Bhuj Runway Par Gobar Kyun Leepa Gaya? #shorts",
        "Bhuj 1971: Jab Gaon Ki Auraton Ne Runway Banaya #shorts",
    ],
    "thumb_text": "72 GHANTE",
    "queries": ["bhuj 1971", "bhuj runway 1971", "madhapar women"],
    "description": (
        "Bhuj runway 1971: Madhapar gaon ki kareeb 300 auraton ne bamon se toota runway 72 ghante mein kaise banaya?\n"
        "Bhuj 1971 ki Madhapar women ki sachchi kahani: hari saree, siren aur gobar ka lep.\n\n"
        "8 December 1971 ki raat Pakistani Sabre jets ne Bhuj ki airstrip par bam giraaye. Squadron Leader Vijay Karnik ke paas "
        "log kam the, tab Madhapar ke gaonwale, zyadatar auratein, madad ko aaye. Hari saree isliye ki oopar se dikhein nahi, siren "
        "bajte hi jhaadiyon mein chhipna, aur runway par gobar ka lep taaki dushman ko dikhe nahi. Chauthe din shaam 4 baje "
        "ladaku vimaan phir uda.\n\n"
        "Sources: The Better India (1 Mar 2019), NewsBharati (16 Dec 2021), jinmein un auraton ke interview hain. Kirdaar aur "
        "vimaan kalpanik chitran hain.\n\n"
        "In veeranganaon ko aap ek shabd mein kya kahenge? Comment mein likhiye."
    ),
    "tags": ["bhuj 1971", "bhuj runway 1971", "madhapar women", "bhuj airstrip", "1971 war", "vijay karnik", "indian air force",
             "madhapar veerangana", "भुज 1971", "माधापर", "reality shift"],
    "hashtags": ["#Shorts", "#Bhuj1971", "#IndianAirForce"],
    "pinned_comment": "Pehli raat bhookhi soyin, phir bhi 72 ghante mein runway taiyaar. In veeranganaon ke liye ek shabd likhiye 🙏",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.03, k=0.0)
    strip(ctx, 0.5, "dusk")
    aw.blast(ctx, 860, 1150, 0.35, s=0.9)
    pc.cutout(ctx, lambda: aw.sabre(ctx, 560, 770, 1.0, 0.5, ang=0.05, bombs=True), edge=7)
    woman(ctx, 170, 1640, 0.62, 0.3, seed=1, who="bhuj_b", sari="green", pose="carry", mood="strain")
    woman(ctx, 940, 1640, 0.62, 0.6, seed=2, who="bhuj_c", sari="green", pose="carry", mood="strain")
    woman(ctx, 540, 2130, 1.18, 0.5, seed=3, who="bhuj_a", sari="red", pose="carry", mood="firm")
    ctx.restore()
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    for s, y, size, c, sw in (("300 AURATEIN", 215, 170, (1, 1, 1), 16), ("72 GHANTE", 405, 215, hexc("#FFD23A"), 22)):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.bhuj_1971")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
