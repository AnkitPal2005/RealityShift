"""Reality Shift Short - "Battle of Garibpur 1971: Jang Se 12 Din Pehle" (~50 s, 8 scenes). PAPER CUT-OUT.

Slot: Wed 23 Dec 2026 (Reality Shift Battles & History). Rebuilt 23 Dec 2026 in the paper cut-out look (user: "paper cut
mai banani hai ye bhi"): core/papercut.py pieces with a white cut edge, torn-paper layers and labels, no subtitles
(LEGO caption "none"), camera on every shot, characters doing the story, 1971 olive uniforms.

  1. hook    - Fog. A PT-76 fires straight at camera, a Chaffee burns behind: 12 DIN PEHLE / 11 TANK KHATAM
  2. boyra   - Paper map of the Boyra salient; the CO points; a Sikh jawan of 14 Punjab, the 45 Cavalry tank commander
  3. khatra  - Enemy side: three tall Chaffees roll in, a Sabre's shadow sweeps over (red paper sky)
  4. kohra   - Torn fog strips drift; hull-down PT-76s behind bushes, the commander in the hatch, calm
  5. vaar    - A Chaffee looms out of the fog; FIRE: flash, shake, blast; tally of 11 tank stamps
  6. sabre   - Sabres dive on the position; little Gnats drop in, tracers, three Sabres go down in smoke
  7. twist   - A paper calendar: 21 NOV ... 3 DEC, "12 DIN" torn across; the CO calm
  8. end     - Dawn: PT-76 line, jawans on the tanks with the tricolour; paper question card

Facts (see SOURCES): 20-22 Nov 1971, Boyra salient (Jessore sector, then East Pakistan). 14 Punjab with C Squadron of
45 Cavalry (14 PT-76) beat back Pakistan's 107 Infantry Brigade with M24 Chaffee tanks on 21 Nov; 11 Chaffees were
destroyed or captured. On 22 Nov four IAF Gnats shot down three PAF F-86 Sabres (Battle of Boyra). War was declared
on 3 Dec 1971.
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
from core.figures import form, mix, person, soft, stroke
from shorts.chabahar import Cued

TOPIC = "BATTLE OF GARIBPUR 1971 INDIAN ARMY PT 76 TANKS VS SABRE JETS"
OUTPUTS = {"edge": "garibpur_1971_short.mp4", "files": "garibpur_1971_short.mp4"}
LEGO = {"header": "paper", "caption": "none", "transition": "tear", "palette": "kraft", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 104
MUSIC_STYLE = "march"
MUSIC_VOLUME = 0.12          # the user adds their own music on the phone: keep the bed modest
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 58.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")
WHITE = (1, 1, 1)

SOURCES = [
    "Battle of Garibpur, 20-21 November 1971 (Boyra salient, Jessore sector): 14 Punjab with C Squadron 45 Cavalry "
    "(PT-76) defeated the Pakistani 107 Infantry Brigade's attack with M24 Chaffee tanks; 11 Chaffees destroyed or "
    "captured. (Indian Army 45 Cavalry history; Maj Gen Ian Cardozo, 'The Bravest of the Brave'; contemporary accounts.)",
    "Battle of Boyra, 22 November 1971: four IAF Folland Gnats of No. 22 Squadron shot down three PAF F-86 Sabres over "
    "the Garibpur area; two Pakistani pilots were captured (IAF history, bharat-rakshak.com).",
    "India-Pakistan war formally began on 3 December 1971 (Government of India).",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "Fog; a PT-76 fires at camera, a Chaffee burns behind",
       [("जंग के ऐलान से बारह दिन पहले,", "JANG KE ELAAN SE BAARAH DIN PEHLE,"),
        ("चौदह छोटे भारतीय टैंकों ने,", "CHAUDAH CHHOTE BHARATIYA TANKON NE,"),
        ("कोहरे में दुश्मन के", "KOHRE MEIN DUSHMAN KE"),
        ("ग्यारह टैंक खत्म कर दिए।", "GYARAH TANK KHATAM KAR DIYE.")], "hook"),
    _s("boyra", "Paper map of Boyra; the CO points; Sikh jawan of 14 Punjab; 45 Cavalry tank commander",
       [("नवंबर इकहत्तर, पूर्वी सीमा पर बोयरा।", "NOVEMBER IKHATTAR, POORVI SEEMA PAR BOYRA."),
        ("चौदह पंजाब के जवान,", "CHAUDAH PUNJAB KE JAWAN,"),
        ("और पैंतालीस कैवेलरी के,", "AUR PAINTALEES CAVALRY KE,"),
        ("हल्के पीटी छिहत्तर टैंक।", "HALKE PT CHHIHATTAR TANK.")], "tell"),
    _s("khatra", "Three Chaffees roll in, a Sabre's shadow sweeps over, red paper sky",
       [("सामने दुश्मन की पूरी ब्रिगेड,", "SAAMNE DUSHMAN KI POORI BRIGADE,"),
        ("भारी शैफी टैंक,", "BHAARI CHAFFEE TANK,"),
        ("और ऊपर सेबर जेट्स का साया।", "AUR OOPAR SABRE JETS KA SAAYA.")], "build", RED),
    _s("kohra", "Torn fog strips; hull-down PT-76s; the commander in the hatch, calm",
       [("इक्कीस नवंबर की सुबह, घना कोहरा।", "IKKEES NOVEMBER KI SUBAH, GHANA KOHRA."),
        ("दुश्मन के टैंक आगे बढ़े...", "DUSHMAN KE TANK AAGE BADHE..."),
        ("भारतीय टैंक चुपचाप,", "BHARATIYA TANK CHUPCHAAP,"),
        ("घात लगाए बैठे थे।", "GHAAT LAGAAYE BAITHE THE.")], "low", SKY),
    _s("vaar", "A Chaffee looms out of the fog; FIRE; tally of 11 tank stamps",
       [("दुश्मन बिल्कुल पास आया... तब फायर!", "DUSHMAN BILKUL PAAS AAYA... TAB FIRE!"),
        ("कुछ ही देर में,", "KUCH HI DER MEIN,"),
        ("ग्यारह शैफी टैंक,", "GYARAH CHAFFEE TANK,"),
        ("या तो जल गए, या पकड़े गए।", "YA TO JAL GAYE, YA PAKDE GAYE.")], "punch", RED),
    _s("sabre", "Sabres dive; Gnats drop in; three Sabres go down",
       [("अगले दिन सेबर जेट्स बदला लेने आए।", "AGLE DIN SABRE JETS BADLA LENE AAYE."),
        ("पर वायुसेना के छोटे नैट विमानों ने,", "PAR VAYUSENA KE CHHOTE GNAT VIMAANON NE,"),
        ("तीन सेबर मार गिराए।", "TEEN SABRE MAAR GIRAAYE.")], "build", SKY),
    _s("twist", "Paper calendar 21 NOV ... 3 DEC, 12 DIN torn across; the CO calm",
       [("और ये सब हुआ,", "AUR YE SAB HUA,"),
        ("तीन दिसंबर के ऐलान से पहले।", "TEEN DECEMBER KE ELAAN SE PEHLE."),
        ("जंग शुरू होने से पहले ही,", "JANG SHURU HONE SE PEHLE HI,"),
        ("नतीजे की झलक मिल चुकी थी।", "NATEEJE KI JHALAK MIL CHUKI THI.")], "punch", SAFFRON),
    _s("end", "Dawn: PT-76 line, jawans with the tricolour; paper question card",
       [("चौदह हल्के टैंक, और ठंडा दिमाग।", "CHAUDAH HALKE TANK, AUR THANDA DIMAAG."),
        ("आपके हिसाब से,", "AAPKE HISAAB SE,"),
        ("इकहत्तर की जंग का असली मोड़ कौन सा था?", "IKHATTAR KI JANG KA ASLI MOD KAUN SA THA?"),
        ("नीचे लिखिए।", "NEECHE LIKHIYE.")], "ask", GREEN),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}

HOT = {
    "BAARAH": GOLD, "CHAUDAH": SAFFRON, "GYARAH": RED, "KOHRE": SKY, "BOYRA": GOLD, "CHAFFEE": RED,
    "SABRE": RED, "GNAT": SKY, "GHAAT": GREEN, "FIRE!": RED, "DECEMBER": GOLD, "DIMAAG": GREEN,
}

# ============================================================ framing + cast
FG = 1640                      # feet / track line of foreground pieces
OLIVE_TANK = (hexc("#8E9A60"), hexc("#5D6B3A"), hexc("#2A331A"))
CHAFFEE_COL = (hexc("#B8A878"), hexc("#7E7046"), hexc("#3A321C"))

fg.WHO.setdefault("tanker", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "beret",
                             "hatc": (hexc("#3A3A3E"), hexc("#18181C"), hexc("#050507")), "tache": "#17131C",
                             "hair": "#17131C", "age": 0.3, "iris": "#3A2414"})          # Armoured Corps: black beret
fg.WHO.setdefault("co71", {"skin": fg.DEEP, "cloth": fg.OLIVE, "hat": "peaked", "hatc": fg.OLIVE, "band": "#B3202A",
                           "tache": "#2A2420", "hair": "#3A3430", "age": 0.55, "rank": True, "iris": "#3A2414",
                           "medals": 2})                                                    # 1971 CO: olive, peaked cap


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a,
             bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 40))


# ============================================================ tanks (side view, nose to +x, tracks on y=0)
def _wheels(ctx, xs, r, col, y=-34):
    for x in xs:
        circle(ctx, x, y, r, col[2])
        circle(ctx, x, y, r * 0.72, col[1])
        circle(ctx, x, y, r * 0.22, col[2])


def pt76(ctx, x, y, s=1.0, flip=False, turret=0.0, fire=0.0, hatch=None):
    """PT-76: long boat-shaped amphibious hull, small flat turret, long 76 mm gun. hatch(ctx) draws the commander."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    L, B, D = OLIVE_TANK
    form(ctx, [(-300, -10), (290, -10), (280, -40), (-292, -40)], hexc("#2A2C26"), hexc("#0E100C"), (-300, -40), (290, 0), w=1.4)
    _wheels(ctx, range(-250, 260, 84), 30, (None, hexc("#4A4E3E"), hexc("#1A1C14")))
    form(ctx, [(-320, -60), (-300, -118), (210, -128), (330, -96), (310, -60)], L, D, (0, -128), (0, -60), k=0.04, w=1.6,
         blobs=[(-120, -110, 140, 12, hexc("#B8C488"), 0.6)])               # the boat hull
    line(ctx, [(-300, -84), (316, -82)], D, 2.4, 0.6)
    ctx.save()
    ctx.translate(-30, -126)
    ctx.rotate(turret)
    if hatch:
        hatch(ctx)
    form(ctx, [(-130, 0), (-118, -56), (110, -64), (150, -30), (140, 0)], mix(L, (1, 1, 1), 0.08), D, (0, -64), (0, 0), k=0.1, w=1.6,
         blobs=[(-40, -50, 70, 10, hexc("#C8D498"), 0.6)])
    form(ctx, [(-60, -56), (-56, -76), (-10, -78), (-6, -60)], B, D, (0, -78), (0, -56), w=1.0)       # cupola
    line(ctx, [(130, -30), (470, -36)], D, 16)
    line(ctx, [(130, -33), (470, -39)], B, 9)
    form(ctx, [(462, -50), (500, -50), (500, -22), (462, -22)], B, D, (462, -50), (500, -22), w=1.0)   # muzzle brake
    if fire > 0:
        soft(ctx, 540, -36, 160 * fire, 90 * fire, hexc("#FFF0B0"), fire)
        soft(ctx, 600, -36, 260 * fire, 140 * fire, hexc("#FF8A2A"), 0.8 * fire)
    ctx.restore()
    text(ctx, "45", -200, -84, 30, (0.96, 0.94, 0.86), font=CAPTION_FONT, bold=False)
    ctx.restore()


def chaffee(ctx, x, y, s=1.0, flip=True, burn=0.0, t=0.0):
    """M24 Chaffee: taller hull and turret, five road wheels, 75 mm gun. burn 0..1 blackens it and sets it on fire."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    L, B, D = tuple(mix(c, (0.08, 0.06, 0.05), 0.75 * burn) for c in CHAFFEE_COL)
    form(ctx, [(-260, -10), (250, -10), (270, -70), (-276, -70)], hexc("#2A2620"), hexc("#0E0C0A"), (-260, -70), (260, 0), w=1.4)
    _wheels(ctx, range(-210, 230, 104), 40, (None, hexc("#5A523E"), hexc("#1C1A12")), y=-42)
    form(ctx, [(-270, -80), (-250, -170), (180, -176), (280, -120), (270, -80)], L, D, (0, -176), (0, -80), k=0.04, w=1.6)
    form(ctx, [(-120, -170), (-100, -270), (100, -272), (150, -220), (140, -170)], mix(L, (1, 1, 1), 0.06), D, (0, -272), (0, -170), k=0.12, w=1.6)
    line(ctx, [(140, -226), (420, -232)], D, 18)
    line(ctx, [(140, -229), (420, -235)], B, 10)
    if burn > 0:
        aw.smoke(ctx, t, 0, -280, -40, -420, n=12, r=70, col="#1A1612", a=0.8 * burn, fire=True)
        glow(ctx, 0, -200, 220, hexc("#FF7A2A"), 0.6 * burn)
    ctx.restore()


# ============================================================ paper worlds
def sky(ctx, cols, seed=5):
    pc.paper_sky(ctx, tuple(hexc(c) for c in cols), seed=seed, top=120, span=1000)


def bengal(ctx, tq, fogged=0.6, red=0.0, dawn=0.0):
    """Flat Bengal border country in torn paper: misty sky, a sun disc, palm and bamboo silhouettes, paddy, marsh."""
    a = ("#C8C6B4", "#A8A894", "#7E8270", "#565C4C")
    b = ("#F2C086", "#E89A60", "#B86A48", "#5A3A3A")
    r = ("#E07A5A", "#B8443A", "#7A2424", "#3A1414")
    cols = tuple(mix(mix(hexc(x), hexc(y), dawn), hexc(z), red) for x, y, z in zip(a, b, r))
    pc.paper_sky(ctx, cols, seed=21, top=120, span=1000)
    pc.disc(ctx, 780, 560, 90, mix(mix(hexc("#F4EED8"), hexc("#FFD27A"), dawn), hexc("#FF8A6A"), red), a=0.9 - 0.4 * fogged)
    rr = random.Random(4)
    for i in range(14):                                          # palms and bamboo on the far line
        x = -60 + i * 90 + rr.uniform(-20, 20)
        h = rr.uniform(160, 300)
        c = mix(hexc("#3A4232"), cols[1], 0.55 * fogged)
        line(ctx, [(x, 1080), (x + 10, 1080 - h)], c, 9)
        for k in range(6):
            an = -math.pi / 2 + (k - 2.5) * 0.45
            ctx.move_to(x + 10, 1080 - h)
            ctx.curve_to(x + 10 + 60 * math.cos(an), 1080 - h + 40 * math.sin(an) - 20, x + 10 + 110 * math.cos(an),
                         1080 - h + 90 * math.sin(an) + 20, x + 10 + 130 * math.cos(an), 1080 - h + 120 * math.sin(an) + 60)
            stroke(ctx, c, 7)
    pc.torn_layer(ctx, 1080, mix(hexc("#56603E"), cols[2], 0.4 * fogged), seed=22, amp=10, jag=4, shadow=0.25)
    pc.torn_layer(ctx, 1260, mix(hexc("#6E7A44"), cols[2], 0.25 * fogged), seed=23, amp=12, jag=4, shadow=0.3)
    ctx.save()                                                   # a marsh pond
    ctx.translate(250, 1330)
    ctx.scale(1, 0.18)
    ctx.arc(0, 0, 220, 0, math.tau)
    ctx.restore()
    rgba(ctx, mix(hexc("#8AA4AE"), cols[0], 0.4), 0.85)
    ctx.fill()
    pc.torn_layer(ctx, 1500, mix(hexc("#7A6A40"), cols[3], 0.2), seed=24, amp=12, jag=5, shadow=0.35)
    pc.torn_layer(ctx, 1700, mix(hexc("#5A4A2A"), cols[3], 0.2), seed=25, amp=10, jag=5, shadow=0.4)


def fog_strips(ctx, tq, y0=700, y1=1600, a=0.55, n=7, seed=30):
    """Fog as torn white tissue paper drifting sideways."""
    r = random.Random(seed)
    for k in range(n):
        y = lerp(y0, y1, k / max(1, n - 1)) + r.uniform(-40, 40)
        x = ((r.uniform(0, 1600) + tq * (40 + 30 * r.random()) * (1 if k % 2 else -1)) % 2200) - 600
        w, h = r.uniform(700, 1200), r.uniform(70, 140)
        pts = []
        for i in range(13):
            pts.append((x + w * i / 12, y - h / 2 + r.uniform(-14, 14)))
        for i in range(13):
            pts.append((x + w - w * i / 12, y + h / 2 + r.uniform(-14, 14)))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        rgba(ctx, hexc("#F4F4EE"), a * (0.6 + 0.4 * r.random()))
        ctx.fill()


def bushes(ctx, x0, x1, y, seed=40, col="#3E5A2A"):
    r = random.Random(seed)
    x = x0
    while x < x1:
        rad = r.uniform(50, 90)
        for dx, dy, c in ((8, 10, (0.04, 0.05, 0.02)), (0, 0, None)):
            ctx.arc(x + dx, y + dy, rad, math.pi, 0)
            ctx.close_path()
            rgba(ctx, c if c else mix(hexc(col), (0.1, 0.15, 0.05), r.random() * 0.4), 0.55 if c else 1.0)
            ctx.fill()
        x += rad * 1.3


def boyra_map(ctx, tq, u=1.0):
    """Torn-paper map: the Boyra salient bulging into India, Garibpur marked, the Kabadak river."""
    ctx.set_source_rgb(*hexc("#E8D6A8"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    for k in range(30):                                       # survey grid
        line(ctx, [(-100 + 60 * k, 0), (-100 + 60 * k, H)], hexc("#C8B482"), 1.2, 0.5)
        line(ctx, [(0, 60 * k), (W, 60 * k)], hexc("#C8B482"), 1.2, 0.5)
    east = [(560, 200), (1180, 200), (1180, 1500), (640, 1500), (600, 1300), (420, 1220), (380, 1040), (470, 900),
            (610, 860), (600, 640), (540, 420)]
    ctx.move_to(*east[0])
    for p in east[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    rgba(ctx, hexc("#C8A86A"), 0.6)
    ctx.fill_preserve()
    ctx.set_dash([18, 10])
    stroke(ctx, hexc("#8A1A14"), 5)
    ctx.set_dash([])
    ctx.move_to(300, 300)                                       # Kabadak river
    ctx.curve_to(460, 600, 380, 900, 520, 1160)
    ctx.curve_to(620, 1320, 560, 1500, 700, 1700)
    stroke(ctx, hexc("#4A7AA8"), 9)
    if u > 0:
        k = _ease(u / 0.4)
        circle(ctx, 470, 1010, 18 + 40 * (1 - k), hexc("#D8281E"), 0.9)
        pc.paper_label(ctx, 470, 940, ["GARIBPUR"], red=(), size=44, bg=hexc("#FFF2D0"), seed=4)
    pc.paper_label(ctx, 860, 420, ["EAST", "PAKISTAN"], size=38, bg=hexc("#F2E2BE"), seed=5, rot=0.03)
    pc.paper_label(ctx, 230, 1380, ["INDIA"], red=("INDIA",), size=44, bg=hexc("#F2E2BE"), seed=6)
    pc.paper_label(ctx, 820, 1150, ["JESSORE"], size=36, bg=hexc("#F2E2BE"), seed=7)


def stamp_tank(ctx, x, y, s, crossed=0.0):
    """Small tank stamp for the tally; crossed 0..1 draws the red X."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    form(ctx, [(-50, 0), (50, 0), (56, -18), (-56, -18)], hexc("#3A321C"), hexc("#1A160C"), (0, -18), (0, 0), w=0.8)
    form(ctx, [(-26, -18), (-20, -40), (24, -40), (30, -18)], hexc("#5A5034"), hexc("#2A2414"), (0, -40), (0, -18), w=0.8)
    line(ctx, [(28, -30), (70, -32)], hexc("#2A2414"), 6)
    if crossed > 0:
        q = _ease(crossed)
        line(ctx, [(-50, -50), (lerp(-50, 60, q), lerp(-50, 14, q))], hexc("#D8281E"), 9)
        if q > 0.5:
            q2 = (q - 0.5) * 2
            line(ctx, [(60, -50), (lerp(60, -50, q2), lerp(-50, 14, q2))], hexc("#D8281E"), 9)
    ctx.restore()


def calendar(ctx, x, y, s, day, month, red=False, seed=1):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate((seed % 3 - 1) * 0.04)
    for dx, dy, c in ((12, 14, (0.04, 0.02, 0.01, 0.5)), (-6, -6, (0.98, 0.96, 0.9, 1)), (0, 0, None)):
        ctx.rectangle(-150 + dx, -170 + dy, 300, 340)
        if c:
            ctx.set_source_rgba(*c)
        else:
            ctx.set_source_rgb(*hexc("#FFF8EA"))
        ctx.fill()
    ctx.rectangle(-150, -170, 300, 80)
    ctx.set_source_rgb(*(hexc("#D8281E") if red else hexc("#3A4A2A")))
    ctx.fill()
    text(ctx, month, 0, -130, 52, (1, 1, 1), font=CAPTION_FONT, bold=False)
    text(ctx, day, 0, 40, 170, hexc("#1A1410"), font=CAPTION_FONT, bold=False)
    text(ctx, "1971", 0, 140, 40, hexc("#5A4A3A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


def flag(ctx, x, y, s, t):
    """Tricolour on a pole, waving (paper)."""
    line(ctx, [(x, y), (x, y - 420 * s)], hexc("#5A3A1A"), 8 * s)
    for k, c in enumerate(("#FF9933", "#FFFFFF", "#138808")):
        ctx.move_to(x, y - 420 * s + 50 * s * k)
        for i in range(1, 9):
            xx = x + 32 * s * i
            ctx.line_to(xx, y - 420 * s + 50 * s * k + 10 * s * math.sin(t * 4 + i * 0.8))
        for i in range(8, 0, -1):
            xx = x + 32 * s * i
            ctx.line_to(xx, y - 420 * s + 50 * s * (k + 1) + 10 * s * math.sin(t * 4 + i * 0.8))
        ctx.line_to(x, y - 420 * s + 50 * s * (k + 1))
        ctx.close_path()
        rgba(ctx, hexc(c))
        ctx.fill()
    ctx.new_sub_path()
    ctx.arc(x + 128 * s, y - 345 * s, 16 * s, 0, math.tau)
    stroke(ctx, hexc("#000080"), 2.5 * s)


def hatch_man(tq, who="tanker", mood="firm", pose="stand"):
    def draw(c):
        c.save()
        c.rectangle(-400, -1300, 800, 1240)
        c.clip()
        person(c, -34, 170, 0.5, tq, who, pose=pose, mood=mood)
        c.restore()
    return draw


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: fog, a PT-76 head-on to camera (nose towards us) fires; a Chaffee burns in the back; labels slam in."""
    accent = GOLD

    def beats(self, d):
        return {"c": self.cue("CHAUDAH", d * 0.30), "g": self.cue("GYARAH", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["c"], "whoosh"), (b["g"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        fire = max(0.0, 1 - tq * 3) + max(0.0, 1 - (tq - b["g"]) * 3) * (tq > b["g"])
        sx, sy = pc.shake(tq, 0.0, amp=24, decay=5)
        gx, gy = pc.shake(tq, b["g"], amp=18)
        ctx.save()
        ctx.translate(sx + gx, sy + gy)
        pc.cam(ctx, 560, 1380, lerp(1.45, 1.1, _ease(tq / 1.6)), k=1.0)
        bengal(ctx, tq, fogged=0.9)
        piece(ctx, lambda: chaffee(ctx, 860, 1270, 0.55, burn=1.0, t=tq), 860, tq, s=0.55, w=520, h=700, feet=1270, seed=3)
        fog_strips(ctx, tq, 900, 1400, a=0.5)
        bushes(ctx, -100, 1200, 1520, seed=41)
        piece(ctx, lambda: pt76(ctx, 400, FG, 1.3, fire=fire, hatch=hatch_man(tq)), 400, tq, s=1.3, w=560, h=760, seed=1)
        fog_strips(ctx, tq, 1500, 1800, a=0.35, n=3, seed=31)
        pc.bits(ctx, tq, n=24, seed=6, cols=("#FFD27A", "#8A7A5A", "#3A322A"), fall=-140, drift=40, size=(5, 12),
                y0=1100, y1=1700, a=max(0.0, 1 - tq * 0.6))
        ctx.restore()
        pc.pulse(ctx, (tq - b["g"]) / 0.6, a=0.45)
        pc.label(ctx, 540, 330, ["12", "DIN", "PEHLE"], t - 0.1, red=("12",), size=104, seed=1)
        pc.label(ctx, 540, 470, ["14", "TANK", "VS", "11"], t - b["c"], red=("11",), size=74, bg="#FFF2D0", seed=2)
        pc.grain(ctx)


class Boyra(Cued):
    """Map with the CO pointing at Garibpur; then the people: Sikh jawan of 14 Punjab + the 45 Cavalry commander."""
    accent = GOLD

    def beats(self, d):
        return {"p": self.cue("PUNJAB", d * 0.40), "c": self.cue("CAVALRY", d * 0.62), "t": self.cue("PT", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["p"], "thud"), (b["c"], "thud"), (b["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["p"]:
            ctx.save()
            pc.cam(ctx, 470, 1010, lerp(1.0, 1.35, _ease(tq / max(b["p"], 0.1))), k=_ease(tq / max(b["p"], 0.1)))
            boyra_map(ctx, tq, u=tq - 0.3)
            ctx.restore()
            piece(ctx, lambda: person(ctx, 900, 1900, 1.05, tq, "co71", pose="point", mood="firm", flip=True), 900, tq, s=1.05,
                  feet=1900, seed=2)
            pc.label(ctx, 540, 330, ["BOYRA", "1971"], t - 0.15, red=("1971",), size=96, seed=3)
        else:
            u = tq - b["p"]
            ctx.save()
            pc.cam(ctx, 540, 1150, lerp(1.08, 1.0, _ease(u / 1.0)), k=0.0)
            bengal(ctx, tq, fogged=0.3, dawn=0.2)
            piece(ctx, lambda: pt76(ctx, 700, 1500, 0.7, hatch=hatch_man(tq)), 700, tq, s=0.7, w=560, h=900, feet=1500, seed=4,
                  enter=b["t"] - 0.2, side=1)
            piece(ctx, lambda: person(ctx, 250, FG, 1.0, tq, "jawan2", pose="guard", mood="firm"), 250, tq, s=1.0, seed=5,
                  enter=b["p"], side=-1)
            piece(ctx, lambda: person(ctx, 560, FG + 40, 0.96, tq, "tanker", pose="behind", mood="calm"), 560, tq, s=0.96,
                  feet=FG + 40, seed=6, enter=b["c"], side=-1)
            ctx.restore()
            pc.label(ctx, 540, 330, ["14", "PUNJAB"], t - b["p"], red=("14",), size=96, seed=4)
            pc.label(ctx, 540, 470, ["45", "CAVALRY:", "14", "PT-76"], t - b["c"], red=("PT-76",), size=62, bg="#FFF2D0", seed=5)
            pc.tear_in(ctx, u)
        pc.grain(ctx)


class Khatra(Cued):
    """Red paper sky; three tall Chaffees roll in from the right one after another; a Sabre's shadow sweeps across."""
    accent = RED

    def beats(self, d):
        return {"c": self.cue("CHAFFEE", d * 0.40), "s": self.cue("SABRE", d * 0.70)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "boom"), (b["c"], "thud"), (b["s"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        jet = _ease((tq - b["s"]) / 0.9)
        ctx.save()
        pc.cam(ctx, 560, 1300, lerp(1.0, 1.12, clamp(tq / max(d, 0.1))), k=0.2)
        bengal(ctx, tq, fogged=0.2, red=0.65)
        for i, (x, s, fy) in enumerate(((880, 0.55, 1300), (620, 0.72, 1440), (300, 0.95, FG))):
            roll = 14 * math.sin(tq * 9 + i)
            piece(ctx, lambda x=x, s=s, fy=fy: chaffee(ctx, x, fy + roll * 0.1, s), x, tq, s=s, w=520, h=700, feet=fy, seed=10 + i,
                  enter=b["c"] - 0.9 + 0.35 * i, side=1)
        if jet > 0:
            sx_ = lerp(1300, -300, jet)
            aw.sabre(ctx, sx_, 480, 0.55, tq, ang=0.12, flip=True)
            soft(ctx, sx_ + 80, 1500, 260, 40, (0, 0, 0), 0.35)
        pc.bits(ctx, tq, n=20, seed=12, cols=("#8A6A4A", "#5A4A3A"), fall=-60, drift=30, size=(6, 14), y0=1300, y1=1750, a=0.8)
        ctx.restore()
        pc.label(ctx, 540, 330, ["POORI", "BRIGADE"], t - 0.1, red=("BRIGADE",), size=96, seed=6)
        pc.label(ctx, 540, 470, ["CHAFFEE", "+", "SABRE"], t - b["c"], red=("SABRE",), size=72, bg="#FFF2D0", seed=7)
        pc.grain(ctx)


class Kohra(Cued):
    """Dense torn-paper fog; hull-down PT-76s behind bushes; the commander in the hatch lifts his hand: wait."""
    accent = SKY

    def beats(self, d):
        return {"a": self.cue("AAGE", d * 0.35), "g": self.cue("GHAAT", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["a"], "thud"), (b["g"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        push = _ease((tq - b["g"] + 0.4) / 0.8)
        ctx.save()
        pc.cam(ctx, lerp(540, 470, push), lerp(1200, 1140, push), lerp(1.0, 1.55, push), k=push)
        bengal(ctx, tq, fogged=1.0)
        ap = clamp((tq - b["a"]) / max(d - b["a"], 0.5))
        if tq > b["a"]:
            piece(ctx, lambda: chaffee(ctx, lerp(1250, 980, ap), 1260, 0.42), lerp(1250, 980, ap), tq, s=0.42, w=520, h=700,
                  feet=1260, seed=13, a=0.55)
        fog_strips(ctx, tq, 760, 1380, a=0.55, n=7)
        for i, (x, s) in enumerate(((180, 0.62), (470, 0.85))):
            piece(ctx, lambda x=x, s=s, i=i: pt76(ctx, x, 1560, s, hatch=hatch_man(tq, mood="calm") if i else None), x, tq, s=s, w=560,
                  h=900, feet=1560, seed=14 + i)
        bushes(ctx, -100, 1250, 1580, seed=42, col="#2E4A22")
        fog_strips(ctx, tq, 1450, 1800, a=0.5, n=3, seed=33)
        ctx.restore()
        pc.label(ctx, 540, 330, ["21", "NOV", "KOHRA"], t - 0.1, red=("21",), size=92, seed=8)
        pc.label(ctx, 540, 470, ["GHAAT"], t - b["g"], red=("GHAAT",), size=90, bg="#FFF2D0", seed=9)
        pc.grain(ctx)


class Vaar(Cued):
    """A Chaffee looms big out of the fog; on FIRE the PT-76 flashes, shake, blast; the tally stamps 11 crossed tanks."""
    accent = RED

    def beats(self, d):
        return {"f": self.cue("FIRE", d * 0.22), "g": self.cue("GYARAH", d * 0.55), "j": self.cue("JAL", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        n = 11
        return [(b["f"], "boom"), (b["f"] + 0.15, "thud")] + [(b["g"] + 0.16 * k, "tick") for k in range(0, n, 3)]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        hit = tq - b["f"]
        sx, sy = pc.shake(tq, b["f"], amp=30, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        if tq < b["g"]:
            pc.cam(ctx, 560, 1300, lerp(1.0, 1.25, _ease(tq / max(b["f"], 0.1))), k=0.3)
            bengal(ctx, tq, fogged=0.7)
            cx = lerp(1150, 760, _ease(tq / max(b["f"], 0.1)))
            piece(ctx, lambda: chaffee(ctx, cx, 1460, 0.85, burn=_ease(hit / 0.5), t=tq), cx, tq, s=0.85, w=520, h=800, feet=1460, seed=16)
            aw.blast(ctx, cx, 1420, clamp(hit / 1.4), s=0.9)
            fog_strips(ctx, tq, 900, 1350, a=0.5 * (1 - _ease(hit / 0.8)), n=5)
            piece(ctx, lambda: pt76(ctx, 220, FG, 0.95, fire=max(0.0, 1 - hit * 3) if hit > 0 else 0.0, hatch=hatch_man(tq)), 220, tq,
                  s=0.95, w=560, h=800, seed=1)
        else:
            u = tq - b["g"]
            pc.cam(ctx, 540, 1000, 1.0, k=0.0)
            bengal(ctx, tq, fogged=0.3, red=0.25)
            for k in range(11):                               # the tally: 11 crossed tank stamps on torn paper
                row, col = divmod(k, 4)
                x, y = 220 + col * 210, 660 + row * 150
                if u > 0.12 * k:
                    pc.cutout(ctx, lambda x=x, y=y, k=k: stamp_tank(ctx, x, y, 1.4, crossed=(u - 0.12 * k - 0.1) / 0.3), edge=6)
            piece(ctx, lambda: person(ctx, 800, 1880, 0.82, tq, "tanker", pose="cheer", mood="smile", flip=True), 800, tq, s=0.82,
                  feet=1880, seed=17)
            piece(ctx, lambda: person(ctx, 260, 1880, 0.82, tq, "jawan2", pose="cheer", mood="smile"), 260, tq, s=0.82,
                  feet=1880, seed=18)
        ctx.restore()
        pc.pulse(ctx, (tq - b["f"]) / 0.6, a=0.5)
        if tq < b["g"]:
            pc.label(ctx, 540, 330, ["FIRE!"], t - b["f"], red=("FIRE!",), size=130, seed=10)
        else:
            pc.label(ctx, 540, 330, ["11", "CHAFFEE"], t - b["g"], red=("11",), size=100, seed=11)
            pc.label(ctx, 540, 470, ["JALE", "YA", "PAKDE"], t - b["j"], red=("PAKDE",), size=70, bg="#FFF2D0", seed=12)
        pc.grain(ctx)


class SabreFight(Cued):
    """Sabres dive with bombs; little Gnats drop in from the top; tracers; three Sabres trail smoke and fall."""
    accent = SKY

    def beats(self, d):
        return {"g": self.cue("GNAT", d * 0.45), "t": self.cue("TEEN", d * 0.75)}

    def events(self, d):
        b = self.beats(d)
        return [(0.05, "whoosh"), (b["g"], "whoosh"), (b["t"], "boom"), (b["t"] + 0.3, "boom"), (b["t"] + 0.6, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        gn = _ease((tq - b["g"] + 0.2) / 0.7)
        ctx.save()
        pc.cam(ctx, 540, 900, lerp(1.0, 1.1, clamp(tq / max(d, 0.1))), k=0.0)
        sky(ctx, ("#DCE6EE", "#B8CCE0", "#8AA8C8", "#5A7AA0"), seed=51)
        for k in range(5):                                       # paper clouds
            pc.disc(ctx, 120 + 230 * k, 1300 + 40 * (k % 2), 140, "#F4F6F8", a=0.9)
        pc.torn_layer(ctx, 1500, hexc("#6E7A44"), seed=52, amp=12, jag=4, shadow=0.3)
        for i in range(3):
            down = _ease((tq - b["t"] - 0.3 * i) / 0.9)
            x = lerp(1250 - 140 * i, 400 + 160 * i, clamp(tq / max(b["t"] + 0.3 * i, 0.1))) - 200 * down
            y = 420 + 220 * i + 900 * down * down
            ang = 0.25 + 0.9 * down
            if down > 0:
                aw.smoke(ctx, tq, x + 120, y - 20, 220, -60 - 200 * down, n=10, r=40, a=0.8)
            pc.cutout(ctx, lambda x=x, y=y, ang=ang: aw.sabre(ctx, x, y, 0.45, tq, ang=ang, flip=True, burn=False), edge=5)
            if 0 < down < 0.25:
                aw.blast(ctx, x, y, down * 4, s=0.4)
        if gn > 0:
            for i in range(2):
                gx = lerp(-300, 600 + 200 * i, gn) - 60 * i
                gy = 330 + 300 * i + 80 * math.sin(tq * 2 + i)
                pc.cutout(ctx, lambda gx=gx, gy=gy: aw.gnat(ctx, gx, gy, 0.55, tq, ang=0.05), edge=5)
                if tq > b["t"] - 0.4:
                    aw.tracers(ctx, tq, gx + 170, gy, gx + 650, gy + 140, n=8, spread=30, w=5)
        ctx.restore()
        pc.label(ctx, 540, 330, ["CHHOTA", "GNAT"], t - b["g"], red=("GNAT",), size=96, seed=13)
        pc.label(ctx, 540, 470, ["3", "SABRE", "DOWN"], t - b["t"], red=("3",), size=76, bg="#FFF2D0", seed=14)
        pc.grain(ctx)


class Twist(Cued):
    """A paper calendar: 21 NOV, then flips across to 3 DEC; a torn red strip '12 DIN PEHLE'; the CO calm in front."""
    accent = SAFFRON

    def beats(self, d):
        return {"d": self.cue("DECEMBER", d * 0.30), "j": self.cue("JANG", d * 0.55), "n": self.cue("NATEEJE", d * 0.78)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "tick"), (b["d"], "whoosh"), (b["j"], "thud"), (b["n"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        flip = _ease((tq - b["d"]) / 0.4)
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.0, 1.08, clamp(tq / max(d, 0.1))), k=0.0)
        ctx.set_source_rgb(*hexc("#3A2E22"))
        ctx.rectangle(-900, -900, W + 1800, H + 1800)
        ctx.fill()
        rr = random.Random(2)
        for _ in range(40):
            circle(ctx, rr.uniform(0, W), rr.uniform(0, H), rr.uniform(30, 90), hexc("#4A3A2A"), 0.3)
        pc.torn_layer(ctx, 1450, hexc("#5A4630"), seed=61, amp=10, jag=4, shadow=0.4)
        pc.cutout(ctx, lambda: calendar(ctx, 300, 850, 1.0, "21", "NOV", seed=1), edge=6)
        if flip > 0:
            ctx.save()
            ctx.translate(lerp(1300, 0, flip), 0)
            pc.cutout(ctx, lambda: calendar(ctx, 780, 850, 1.0, "3", "DEC", red=True, seed=2), edge=6)
            ctx.restore()
        piece(ctx, lambda: person(ctx, 540, 2080, 1.05, tq, "co71", pose="behind", mood="calm"), 540, tq, s=1.05, feet=2080, seed=19)
        if tq > b["j"]:
            q = _ease((tq - b["j"]) / 0.4)
            ctx.save()
            ctx.translate(540, 1100)
            ctx.rotate(-0.04)
            ctx.scale(q, 1)
            pc.paper_label(ctx, 0, 0, ["12", "DIN", "PEHLE"], red=("12",), size=84, bg=hexc("#FFD93B"), seed=15)
            ctx.restore()
        ctx.restore()
        pc.pulse(ctx, (tq - b["n"]) / 0.7, col=(1.0, 0.75, 0.2), a=0.4)
        pc.label(ctx, 540, 330, ["JANG", "SE", "PEHLE!"], t - 0.1, red=("PEHLE!",), size=96, seed=16)
        pc.grain(ctx)


class End(Cued):
    """Dawn: a line of PT-76s, jawans on them with the tricolour; paper question card; loops to the hook."""
    accent = GREEN

    def beats(self, d):
        return {"q": self.cue("AAPKE", d * 0.35), "c": self.cue("NEECHE", d * 0.80)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["q"], "tick"), (b["c"], "tick")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1300, lerp(1.12, 1.0, _ease(tq / 1.5)), k=0.0)
        bengal(ctx, tq, fogged=0.2, dawn=1.0)
        pc.rays(ctx, 780, 560, 18, 1400, "#F6C86A", "#FFE0A0", rot=tq * 0.1, a=0.25)
        for i, (x, s, fy) in enumerate(((880, 0.5, 1300), (620, 0.62, 1420))):
            piece(ctx, lambda x=x, s=s, fy=fy: pt76(ctx, x, fy, s), x, tq, s=s, w=560, h=900, feet=fy, seed=20 + i)
        piece(ctx, lambda: (flag(ctx, 560, 1330, 0.8, tq), pt76(ctx, 300, FG, 0.95, hatch=hatch_man(tq, mood="smile"))), 300, tq,
              s=0.95, w=640, h=1100, seed=22)
        piece(ctx, lambda: person(ctx, 880, FG + 40, 0.95, tq, "jawan2", pose="salute", mood="firm", flip=True), 880, tq, s=0.95,
              feet=FG + 40, seed=23)
        ctx.restore()
        if tq < b["q"]:
            pc.label(ctx, 540, 330, ["14", "HALKE", "TANK"], t - 0.1, red=("14",), size=92, seed=17)
            pc.label(ctx, 540, 470, ["THANDA", "DIMAAG"], t - 0.6, red=("DIMAAG",), size=76, bg="#FFF2D0", seed=18)
        lego.ending(sys.modules[__name__], ctx, t, t - b["q"], t - b["c"], question=("1971 KA", "ASLI MOD?"),
                    suggestions=("GARIBPUR", "LONGEWALA", "DHAKA"), y=640)
        pc.grain(ctx)


SCENES = [Hook(), Boyra(), Khatra(), Kohra(), Vaar(), SabreFight(), Twist(), End()]
SCENE_CLASSES = {"hook": Hook, "boyra": Boyra, "khatra": Khatra, "kohra": Kohra, "vaar": Vaar, "sabre": SabreFight,
                 "twist": Twist, "end": End}

UPLOAD = {
    "titles": [
        "Battle of Garibpur 1971: Jang Se 12 Din Pehle 14 Tank Ka Kamaal #shorts",
        "Garibpur 1971: 14 PT-76 Ne 11 Chaffee Khatam Kiye #shorts",
        "1971 War Shuru Hone Se Pehle Hi Garibpur Mein Kya Hua? #shorts",
    ],
    "thumb_text": "12 DIN PEHLE",
    "queries": ["battle of garibpur 1971", "pt 76 tank 1971", "battle of boyra gnat sabre"],
    "description": (
        "Battle of Garibpur 1971: jang ke elaan (3 December) se 12 din pehle, Boyra salient mein 14 Punjab aur 45 Cavalry "
        "ke 14 PT-76 tanks ne kohre mein ghaat laga kar dushman ke 11 Chaffee tank khatam kar diye ya pakad liye. "
        "Agle din, 22 November ki Battle of Boyra mein IAF ke Gnat ne 3 PAF Sabre jets giraye.\n\n"
        "Sources: 45 Cavalry / Indian Army history of the Battle of Garibpur; IAF history of the Battle of Boyra "
        "(22 Nov 1971).\n\n"
        "Aapke hisaab se 1971 ki jang ka asli mod kaunsa tha? Comment mein likhiye."
    ),
    "tags": ["battle of garibpur", "battle of boyra", "1971 war", "pt 76 tank", "indian army", "45 cavalry",
             "reality shift", "indian military history"],
    "hashtags": ["#Shorts", "#Garibpur1971", "#IndianArmy"],
    "pinned_comment": "Jang declare bhi nahi hui thi aur 14 halke tanks ne nateeja likh diya. Aapke hisaab se 1971 ka asli mod kaunsa tha?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 500, 1350, 1.25, k=1.0, ay=1180)
    bengal(ctx, 0.5, fogged=0.8)
    piece(ctx, lambda: chaffee(ctx, 900, 1270, 0.6, burn=1.0, t=0.5), 900, 0.0, s=0.6, w=520, h=700, feet=1270, seed=3)
    fog_strips(ctx, 0.5, 950, 1400, a=0.45)
    piece(ctx, lambda: pt76(ctx, 420, FG, 1.05, fire=0.9, hatch=hatch_man(0.5)), 420, 0.0, s=1.05, w=560, h=760, seed=1)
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
    big("12 DIN", 215, 160, (1.0, 1.0, 1.0), 16)
    big("PEHLE!", 380, 160, hexc("#FF5A50"), 20)
    text(ctx, "GARIBPUR 1971", 540, 1720, 66, GOLD, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=10)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.garibpur_1971")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
