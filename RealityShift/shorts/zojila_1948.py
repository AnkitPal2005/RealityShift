"""Reality Shift Short - "Zoji La 1948: 11,500 Feet Par Tank Kaise Pahunche?" (~30 s, 8 scenes). PAPER CUT-OUT.

Length: ~30 s (user, 28 Dec 2026: an RS Short made the same way as DR's ravan_kuber_1). Labels carry the text, no subtitles.

  1. hook   - A Stuart tank breaks over the snow crest and fires; the enemy post's shocked face
  2. band   - The pass between two peaks, bunkers on both sides, the Ladakh road blocked; two attacks bounce back
  3. dav    - Maj Gen Thimayya at the map; a paper tank slides up the pass
  4. raat   - Night convoy: turretless hulls crawl past under the moon, turrets under cover on a lorry
  5. sapper - Madras Sappers cut the cliff; the track grows; a 20-day counter
  6. vaar   - 1 NOV, snowfall: tanks climb in line, fire, a bunker goes up, the enemy runs
  7. jeet   - Tanks on the pass with the tricolour; the altitude marker
  8. end    - The tank commander asks; paper poll card

Facts: see SOURCES. NOT used because only one source has it: Thimayya riding in the leading tank.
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
from shorts.walong_1962 import bunker, ground, paper_poly, peaks, pine, raider, sangar

TOPIC = "ZOJI LA 1948 TANKS AT 11500 FEET OPERATION BISON"
OUTPUTS = {"edge": "zojila_1948_short.mp4", "files": "zojila_1948_short.mp4"}
LEGO = {"header": "paper_stamp", "caption": "none", "transition": "paper_rip", "palette": "glacier", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.30
TAIL_PAD = 0.25
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 98
MUSIC_STYLE = "march"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 33.0

SAFFRON = hexc("#FFA53A")
GREEN = hexc("#5FE08A")
RED = hexc("#FF6A5A")
GOLD = hexc("#FFD166")
SKY = hexc("#8FD8FF")

SOURCES = [
    "The Tribune, 2 Nov 2023, 'When tanks drove on snow at Zoji La', quoting the MoD official history 'History of Operations "
    "in Jammu and Kashmir, 1947-48': 11,553 ft; two well-planned attacks had failed by October 1948; turrets removed and "
    "carried separately; 1 November attack under light snowfall; no army had used tanks that high before.",
    "The Week, 31 Oct 2026, serial of Ajay Singh's book: 77 Para Brigade's two assaults failed; the move was made purely by "
    "night; Madras Sappers widened about 8 km of track in 20 days; the enemy fled in panic; Kargil entered on 23 November.",
    "Wikipedia, 'Operation Bison (Jammu & Kashmir 1948)': 7 Light Cavalry Stuart tanks, Maj Gen K. S. Thimayya, 1-24 Nov 1948, "
    "then the highest altitude at which armour had fought.",
    "Asian Age, 4 May 2016, on 7 Light Cavalry under Rajinder Singh 'Sparrow': turrets removed, night move out of Srinagar.",
]


def _s(key, visual, vo, mood="tell", accent=GOLD):
    return {"key": key, "accent": accent, "text": "", "visual": visual, "vo": [(mood, vo)]}


SPEC = [
    _s("hook", "A tank breaks over the snow crest and fires; the enemy post's shocked face",
       [("साढ़े ग्यारह हज़ार फीट की बर्फ में,", "SAADHE GYARAH HAZAAR FEET KI BARF MEIN,"),
        ("दुश्मन के सामने अचानक टैंक आ गए!", "DUSHMAN KE SAAMNE ACHAANAK TANK AA GAYE!")], "hook", RED),
    _s("band", "The pass with bunkers on both sides, the Ladakh road blocked; two attacks bounce back",
       [("साल अड़तालीस। ज़ोजी ला पर दुश्मन जमा था,", "SAAL ADTALEES. ZOJI LA PAR DUSHMAN JAMA THA,"),
        ("लद्दाख का रास्ता बंद।", "LADAKH KA RAASTA BAND."),
        ("हमारे दो हमले नाकाम हो चुके थे।", "HAMARE DO HAMLE NAAKAAM HO CHUKE THE.")], "build", RED),
    _s("dav", "Thimayya at the map; a paper tank slides up the pass",
       [("तब जनरल थिमैया ने दांव खेला—", "TAB GENERAL THIMAYYA NE DAAV KHELA—"),
        ("टैंक पहाड़ पर चढ़ेंगे!", "TANK PAHAAD PAR CHADHENGE!")], "punch", SAFFRON),
    _s("raat", "Night convoy of turretless hulls, turrets under cover on a lorry",
       [("टैंकों के टरेट उतारे गए,", "TANKON KE TURRET UTAARE GAYE,"),
        ("और सिर्फ रात में, चुपचाप आगे बढ़ाया।", "AUR SIRF RAAT MEIN, CHUPCHAAP AAGE BADHAAYA.")], "low", SKY),
    _s("sapper", "Sappers cut the cliff; the track grows; 20-day counter",
       [("मद्रास सैपर्स ने चट्टान काटी,", "MADRAS SAPPERS NE CHATTAAN KAATI,"),
        ("बीस दिन में रास्ता बना दिया।", "BEES DIN MEIN RAASTA BANA DIYA.")], "tell", GOLD),
    _s("vaar", "1 November, snowfall: tanks climb and fire, a bunker goes up, the enemy runs",
       [("एक नवंबर, गिरती बर्फ।", "EK NOVEMBER, GIRTI BARF."),
        ("टैंक गरजे,", "TANK GARJE,"),
        ("और दुश्मन मोर्चे छोड़कर भागा!", "AUR DUSHMAN MORCHE CHHODKAR BHAAGA!")], "punch", RED),
    _s("jeet", "Tanks on the pass with the tricolour; the altitude marker",
       [("इतनी ऊंचाई पर, दुनिया में पहले कभी टैंक नहीं लड़े थे।",
         "ITNI OONCHAAI PAR, DUNIYA MEIN PEHLE KABHI TANK NAHI LADE THE.")], "tell", GREEN),
    _s("end", "The tank commander asks; paper poll card",
       [("आप होते, तो ये दांव खेलते?", "AAP HOTE, TO YE DAAV KHELTE?")], "ask", GOLD),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"TANK": GOLD, "LADAKH": SKY, "THIMAYYA": SAFFRON, "TURRET": SKY, "DUSHMAN": RED, "BARF": SKY}

# ============================================================ framing + cast
FG = 1640
STUART = (hexc("#A4A86A"), hexc("#6C7240"), hexc("#30351C"))

fg.WHO.setdefault("thimayya", {"skin": fg.TAN, "cloth": fg.OLIVE, "hat": "peaked", "hatc": fg.OLIVE, "band": "#B3202A",
                               "tache": "#1C1614", "hair": "#1E1A1C", "age": 0.45, "rank": True, "iris": "#3A2414", "medals": 3})
fg.WHO.setdefault("zj_tanker", {"skin": fg.DEEP, "cloth": fg.OLIVE, "hat": "beret",
                                "hatc": (hexc("#3A3A3E"), hexc("#18181C"), hexc("#050507")), "tache": "#17131C",
                                "hair": "#17131C", "age": 0.25, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("zj_sapper", {"skin": fg.DEEP, "cloth": fg.KHAKI, "hat": "helmet", "hatc": fg.OLIVE, "tache": "#17131C",
                                "hair": "#17131C", "age": 0.2, "iris": "#3A2414", "medals": 0})


def _ease(u):
    return ease_out_cubic(clamp(u))


def piece(ctx, fn, x, tq, s=1.0, enter=None, side=-1, seed=0, a=1.0, w=330, h=1100, feet=FG):
    pc.piece(ctx, fn, x, feet, tq, enter=enter, side=side, seed=seed, a=a, bbox=(x - w * s, feet - h * s, 2 * w * s, h * s + 60))


# ============================================================ props
def stuart(ctx, x, y, s=1.0, flip=False, ang=0.0, fire=0.0, turret=True, hatch=None, roll=0.0, snow=0.0):
    """M5 Stuart light tank, side view, nose to +x, tracks on y=0. turret=False = the stripped hull under a tarpaulin."""
    L, B, D = STUART
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(ang)
    if turret:
        ctx.save()
        ctx.translate(-10, -196)
        if hatch:
            hatch(ctx)
        line(ctx, [(90, -52), (330, -58)], D, 20)
        line(ctx, [(90, -55), (328, -61)], B, 11)
        form(ctx, [(60, -84), (118, -76), (118, -30), (60, -24)], B, D, (60, -84), (118, -24), k=0.08, w=1.4)
        form(ctx, [(-110, 4), (-122, -60), (-92, -104), (40, -108), (88, -72), (92, 4)], mix(L, (1, 1, 1), 0.1), D, (0, -108), (0, 4),
             k=0.09, w=1.8, blobs=[(-40, -92, 60, 10, hexc("#DCE0A8"), 0.6)])
        form(ctx, [(-70, -104), (-66, -130), (2, -132), (8, -106)], B, D, (0, -132), (0, -104), k=0.05, w=1.2)
        circle(ctx, -20, -52, 24, (0.96, 0.94, 0.86))
        circle(ctx, -20, -52, 19, mix(B, D, 0.4))
        text(ctx, "7", -20, -51, 32, (0.96, 0.94, 0.86), font=CAPTION_FONT, bold=False)
        ctx.restore()
    form(ctx, [(-236, -92), (-226, -186), (-70, -206), (96, -202), (214, -142), (238, -92)], L, D, (0, -206), (0, -92), k=0.04, w=1.8,
         blobs=[(-60, -190, 120, 10, hexc("#DCE0A8"), 0.5)])
    line(ctx, [(-220, -140), (206, -140)], D, 2.4, 0.6)
    for rx in range(-190, 190, 54):
        circle(ctx, rx, -152, 4, D)
    if not turret:                                                             # tarpaulin roped over the empty turret ring
        form(ctx, [(-150, -190), (-120, -240), (-30, -256), (60, -246), (104, -194)], hexc("#A89468"), hexc("#4A3C22"), (0, -256), (0, -190),
             k=0.14, w=1.6)
        for rx in (-84, -10, 60):
            line(ctx, [(rx, -250), (rx - 8, -192)], hexc("#E0D0A0"), 4)
    form(ctx, [(-262, -58), (-214, -104), (206, -104), (262, -66), (214, -4), (-206, 0)], hexc("#3A3A34"), hexc("#0E0E0C"), (0, -104), (0, 0),
         k=0.1, w=1.6)
    for k in range(18):                                                        # moving track links
        q = ((k / 18) + roll) % 1
        line(ctx, [(-206 + 420 * q, -8), (-196 + 420 * q, 2)], hexc("#6A6A60"), 7)
        line(ctx, [(214 - 420 * q, -106), (204 - 420 * q, -98)], hexc("#6A6A60"), 7)
    for wx in (-128, -44, 44, 128):
        circle(ctx, wx, -42, 36, hexc("#1A1C14"))
        circle(ctx, wx, -42, 28, B)
        for j in range(5):
            an = j * math.tau / 5 + roll * math.tau
            line(ctx, [(wx, -42), (wx + 24 * math.cos(an), -42 + 24 * math.sin(an))], D, 5)
        circle(ctx, wx, -42, 8, D)
    for wx, r in ((212, 32), (-214, 28)):
        circle(ctx, wx, -62, r, hexc("#1A1C14"))
        circle(ctx, wx, -62, r * 0.7, B)
    if snow > 0:
        paper_poly(ctx, [(-226, -184), (-150, -204), (-60, -210), (-66, -198), (-140, -192), (-220, -174)], "#F6FAFF", shadow=0, edge=False, down=False,
                   a=snow)
    ctx.restore()


def gun_flash(ctx, x, y, s, ang, f, flip=False):
    """Muzzle flash outside the cut-out: muzzle at rig (322, -256)."""
    if f <= 0:
        return
    d = -1 if flip else 1
    rx, ry = 330 * math.cos(ang) + 256 * math.sin(ang), 330 * math.sin(ang) - 256 * math.cos(ang)
    mx, my = x + d * rx * s, y + ry * s
    glow(ctx, mx + d * 40 * s, my, 360 * s * f, hexc("#FFB23A"), 0.9 * f)
    for k in range(9):
        an = ang + (k - 4) * 0.2
        ln = (260 if k % 2 == 0 else 150) * s * f
        ctx.move_to(mx, my - 18 * s)
        ctx.line_to(mx + d * ln * math.cos(an), my + ln * math.sin(an))
        ctx.line_to(mx, my + 18 * s)
        ctx.close_path()
        rgba(ctx, hexc("#FFE48A" if k % 2 else "#FF9A2A"))
        ctx.fill()
    circle(ctx, mx + d * 20 * s, my, 44 * s * f, hexc("#FFFBE0"))


def lorry(ctx, x, y, s, tq):
    """1940s army lorry carrying two turrets under a cover; nose to +x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    L, B, D = STUART
    form(ctx, [(-300, -90), (110, -90), (110, -130), (-300, -130)], B, D, (0, -130), (0, -90), k=0.02, w=1.4)
    for tx in (-210, -50):
        form(ctx, [(tx - 74, -130), (tx - 66, -200), (tx - 20, -236), (tx + 40, -228), (tx + 74, -180), (tx + 76, -130)], hexc("#B09C70"), hexc("#4A3C22"),
             (0, -236), (0, -130), k=0.14, w=1.6)
        line(ctx, [(tx - 40, -222), (tx - 50, -130)], hexc("#E6D8A8"), 4)
        line(ctx, [(tx + 34, -228), (tx + 40, -130)], hexc("#E6D8A8"), 4)
    form(ctx, [(110, -80), (110, -260), (210, -260), (240, -176), (330, -160), (336, -80)], L, D, (0, -260), (0, -80), k=0.05, w=1.6)
    form(ctx, [(134, -240), (200, -240), (218, -180), (134, -180)], hexc("#A8C8D8"), hexc("#3A5668"), (0, -240), (0, -180), k=0.04, w=1.2)
    for wx in (-220, -120, 250):
        circle(ctx, wx, -46, 48, hexc("#14140F"))
        circle(ctx, wx, -46, 24, B)
        for j in range(4):
            an = tq * 4 + j * math.tau / 4
            circle(ctx, wx + 14 * math.cos(an), -46 + 14 * math.sin(an), 4, D)
    ctx.restore()


def hatch_man(tq, mood="firm", pose="stand", s=0.44):
    """The commander standing in the turret hatch (turret coordinates)."""
    def draw(c):
        c.save()
        c.rectangle(-300, -600, 600, 480)
        c.clip()
        person(c, -32, 170, s, tq, "zj_tanker", pose=pose, mood=mood)
        c.restore()
    return draw


def pickaxe_arms(ctx, tq, phase=0.0):
    """Arms for pose='none': a pickaxe swung over the shoulder and down to the rock on +x. Returns the strike 0..1."""
    u = (tq * 1.6 + phase) % 1
    sw = _ease(u / 0.35) if u < 0.35 else 1 - (u - 0.35) / 0.65
    a = lerp(-1.9, 0.25, sw)

    def draw():
        gx, gy = 120, -640 + 60 * sw
        ex, ey = gx + 260 * math.cos(a), gy + 260 * math.sin(a)
        line(ctx, [(gx - 60 * math.cos(a), gy - 60 * math.sin(a)), (ex, ey)], hexc("#8A5A2E"), 15)
        nx, ny = -math.sin(a), math.cos(a)
        ctx.move_to(ex - 100 * nx - 24 * math.cos(a), ey - 100 * ny - 24 * math.sin(a))
        ctx.curve_to(ex + 24 * math.cos(a), ey + 24 * math.sin(a), ex + 24 * math.cos(a), ey + 24 * math.sin(a),
                     ex + 100 * nx - 24 * math.cos(a), ey + 100 * ny - 24 * math.sin(a))
        stroke(ctx, hexc("#4A525C"), 22)
        pp = fg.WHO["zj_sapper"]
        fg.sleeve(ctx, pp, (88, -676), (150, -600), (gx + 50 * math.cos(a), gy + 50 * math.sin(a)), "fist", 1)
        fg.sleeve(ctx, pp, (-88, -676), (20, -580), (gx - 20 * math.cos(a), gy - 20 * math.sin(a)), "fist", -1)
    return draw, sw


def snow(ctx, tq, n=60, seed=6, a=0.95, wind=60):
    pc.bits(ctx, tq, n=n, seed=seed, cols=("#FFFFFF", "#E4EEF8"), fall=260, drift=wind, size=(4, 10), a=a)


def cross(ctx, x, y, r, u):
    for k, d in enumerate((-1, 1)):
        q = _ease((u - 0.1 * k) / 0.14)
        if q > 0:
            for w, c in ((r * 0.44, pc.PAPER), (r * 0.30, hexc("#E0201E"))):
                line(ctx, [(x - d * r, y - r), (x - d * r + 2 * d * r * q, y - r + 2 * r * q)], c, w)


# ============================================================ paper worlds
def pass_day(ctx, tq, storm=0.0):
    """Zoji La by day: a snow saddle between two great faces; storm greys it."""
    cols = tuple(mix(hexc(a), hexc(b), storm) for a, b in zip(("#3E78B4", "#74A8D4", "#B4D4EA", "#E6F0F6"), ("#4E5C70", "#73829A", "#9DACBE", "#C6D0DA")))
    pc.paper_sky(ctx, cols, seed=151, top=120, span=900)
    if storm < 0.5:
        pc.disc(ctx, 560, 500, 78, "#FFF0B8")
    peaks(ctx, 1130, mix(hexc("#7C96B8"), hexc("#76849A"), storm), 152, n=5, h=(240, 480))
    for sgn, pts in ((-1, [(-420, 260), (-120, 420), (60, 560), (190, 800), (330, 1010), (470, 1190)]),
                     (1, [(610, 1190), (760, 980), (880, 740), (1010, 520), (1200, 360), (1500, 240)])):
        paper_poly(ctx, pts, mix(hexc("#54688A"), hexc("#4E5A6E"), storm), shadow=0.32)
        for k in range(4):                                                     # torn snow ledges on each face
            y = 720 + 130 * k
            x = (lerp(-60, 250, k / 3) if sgn < 0 else lerp(1000, 790, k / 3))
            paper_poly(ctx, [(x - 120, y), (x, y - 22), (x + 110, y + 14), (x + 30, y + 34), (x - 70, y + 26)], "#F4F8FC", shadow=0.15, edge=False,
                       down=False)
    pc.torn_layer(ctx, 1190, mix(hexc("#EAF2FA"), hexc("#D2DCE8"), storm), seed=153, amp=22, jag=4, shadow=0.25)
    pc.torn_layer(ctx, 1400, mix(hexc("#D6E4F2"), hexc("#BCCAD8"), storm), seed=154, amp=18, jag=5, shadow=0.25)
    pc.torn_layer(ctx, 1640, mix(hexc("#BCD0E4"), hexc("#A2B2C4"), storm), seed=155, amp=12, jag=5, shadow=0.3)


def pass_map(ctx, tq):
    """Staff map: Srinagar - Zoji La - Kargil - Leh, a road and contour lines on kraft paper."""
    ctx.set_source_rgb(*hexc("#E4CF9C"))
    ctx.rectangle(-900, -900, W + 1800, H + 1800)
    ctx.fill()
    r = random.Random(161)
    for k in range(9):                                                         # contour rings
        cx, cy = r.uniform(80, 1000), r.uniform(560, 1500)
        for j in range(4):
            ctx.save()
            ctx.translate(cx, cy)
            ctx.rotate(k)
            ctx.scale(1.5, 1)
            ctx.arc(0, 0, 34 + 30 * j, 0, math.tau)
            ctx.restore()
            stroke(ctx, hexc("#B08A50"), 2.4, 0.55)


ROAD = [(150, 1240), (330, 1130), (520, 930), (720, 800), (930, 640)]


def road_at(u):
    u = clamp(u) * (len(ROAD) - 1)
    i = min(int(u), len(ROAD) - 2)
    f = u - i
    return lerp(ROAD[i][0], ROAD[i + 1][0], f), lerp(ROAD[i][1], ROAD[i + 1][1], f)


def night_road(ctx, tq):
    """The Kashmir valley at night: moon, pines sliding past, a road with a parapet."""
    pc.paper_sky(ctx, ("#070B1C", "#0E1734", "#18264C", "#263A64"), seed=171, top=140, span=900)
    r = random.Random(172)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(150, 900)
        circle(ctx, x, y, r.uniform(1.5, 4), (1, 0.97, 0.88), 0.4 + 0.5 * abs(math.sin(tq * 2 + x)))
    glow(ctx, 800, 590, 300, hexc("#CFE0FF"), 0.35)
    pc.disc(ctx, 800, 590, 80, "#F0EEDA")
    peaks(ctx, 1120, "#2A3C62", 173, n=4, h=(200, 380), snowcol="#A8BCDC")
    pc.torn_layer(ctx, 1120, "#1A2A44", seed=174, amp=16, jag=4, shadow=0.3)
    for k in range(9):                                                         # trees sliding by: the convoy is moving
        x = (k * 190 - tq * 170) % 1710 - 260
        pine(ctx, x, 1270 + 14 * (k % 3), 300 + 50 * (k % 3), col="#12243A", snow=0.5)
    pc.torn_layer(ctx, 1270, "#22324E", seed=175, amp=8, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1650, "#3A4660", seed=176, amp=6, jag=4, shadow=0.35)
    for k in range(8):
        x = (k * 200 - tq * 420) % 1600 - 260
        paper_poly(ctx, [(x, 1770), (x + 90, 1764), (x + 84, 1800), (x - 4, 1804)], "#8492AC", shadow=0.2, down=False)


def cliff(ctx, tq, done):
    """A sheer rock face over a gorge; the cut track grows from the left to `done` (0..1)."""
    pc.paper_sky(ctx, ("#E8A468", "#F2C08A", "#F8DCB0", "#D8DCE4"), seed=181, top=120, span=900)
    pc.disc(ctx, 220, 560, 84, "#FFE9A8")
    peaks(ctx, 1200, "#93A2BC", 182, n=4, h=(260, 480))
    face = [(260, 1500), (300, 1180), (400, 900), (480, 620), (640, 460), (900, 380), (1500, 300)]
    paper_poly(ctx, face, "#7A6458", shadow=0.35)
    r = random.Random(183)
    for k in range(22):                                                        # strata and cracks
        x, y = r.uniform(460, 1080), r.uniform(560, 1360)
        line(ctx, [(x, y), (x + r.uniform(50, 130), y + r.uniform(-30, 14))], hexc("#54423A"), r.uniform(4, 9), 0.7)
    for k in range(5):
        x, y = 560 + 120 * k, 560 + 70 * (k % 3)
        paper_poly(ctx, [(x - 60, y), (x, y - 18), (x + 70, y + 8), (x, y + 24)], "#F4F8FC", shadow=0.12, edge=False, down=False)
    pc.torn_layer(ctx, 1440, "#4C5A74", seed=184, amp=10, jag=5, shadow=0.35)
    x1 = lerp(120, 1250, done)                                                 # the ledge
    top = [(-300, 1470)] + [(x, 1470 - (x + 300) * 0.09 + r.uniform(-4, 4)) for x in range(-200, int(x1), 60)] + [(x1, 1470 - (x1 + 300) * 0.09)]
    paper_poly(ctx, top + [(x1 + 20, 1620), (-300, 1720)], "#D8B27A", shadow=0.4, down=False)
    pc.torn_layer(ctx, 1690, "#2E3A52", seed=185, amp=14, jag=6, shadow=0.4)


def altitude_board(ctx, x, y, s=1.0):
    """Painted road board on two posts."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for px in (-130, 130):
        line(ctx, [(px, 0), (px, -330)], hexc("#5A3A1E"), 20)
    form(ctx, [(-210, -350), (210, -350), (210, -150), (-210, -150)], hexc("#FFD84A"), hexc("#E0A81E"), (0, -350), (0, -150), k=0.02, w=5,
         edge=hexc("#1A1410"))
    text(ctx, "ZOJI LA", 0, -298, 68, (0.08, 0.06, 0.05), font=CAPTION_FONT, bold=False)
    text(ctx, "11,553 FT", 0, -208, 78, hexc("#C81E1A"), font=CAPTION_FONT, bold=False)
    ctx.restore()


# ============================================================ scenes
class Hook(Cued):
    """Frame 0: a tank rearing over the snow crest, gun firing; DUSHMAN: the enemy post's shocked close-up, the tank behind."""
    accent = RED

    def beats(self, d):
        return {"d": self.cue("DUSHMAN", d * 0.48)}

    def events(self, d):
        b = self.beats(d)
        return [(0.0, "boom"), (b["d"], "thud"), (b["d"] + 0.7, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        if tq < b["d"]:
            up = _ease(tq / 1.0)
            fire = max(0.0, 1 - tq * 2.6) + (max(0.0, 1 - (tq - 1.1) * 3) if tq > 1.1 else 0)
            sx, sy = pc.shake(tq, 0.0 if tq < 1.1 else 1.1, amp=26, decay=5)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1300, lerp(1.12, 1.03, up), k=0.3)
            pass_day(ctx, tq, storm=0.7)
            tx, ty, an = lerp(410, 450, up), lerp(1560, 1500, up), lerp(-0.26, -0.14, up)
            piece(ctx, lambda: stuart(ctx, tx, ty, 1.5, ang=an, hatch=hatch_man(tq), roll=tq * 0.8, snow=1), tx, tq, s=1.5, w=420, h=760, feet=ty + 60, seed=1)
            gun_flash(ctx, tx, ty, 1.5, an, clamp(fire))
            ground(ctx, [(-400, 1640), (0, 1590), (260, 1540), (560, 1500), (820, 1530), (1500, 1660)], "#E8F0F8", seed=3)
            pc.bits(ctx, tq, n=26, seed=4, cols=("#FFFFFF", "#D8E6F4"), fall=-240, drift=90, size=(8, 22), y0=1300, y1=1700)
            ctx.restore()
            snow(ctx, tq)
            pc.label(ctx, 540, 330, ["11,500", "FEET", "PAR"], t + 0.3, red=("11,500",), size=108, seed=1)
            pc.label(ctx, 540, 490, ["TANK?!"], t - 0.45, red=("TANK?!",), size=120, bg="#FFF2D0", seed=2)
        else:
            u = tq - b["d"]
            sx, sy = pc.shake(tq, b["d"] + 0.7, amp=20)
            ctx.save()
            ctx.translate(sx, sy)
            pc.cam(ctx, 600, 1050, lerp(1.12, 1.3, clamp(u / 2)), k=0.25)
            pass_day(ctx, tq, storm=0.7)
            tx = lerp(330, 380, clamp(u / 2))
            piece(ctx, lambda: stuart(ctx, tx, 1230, 0.72, ang=-0.05, hatch=hatch_man(tq), roll=tq), tx, tq, s=0.72, w=420, h=760, feet=1250, seed=1)
            gun_flash(ctx, tx, 1230, 0.72, -0.05, max(0.0, 1 - (u - 0.7) * 3) if u > 0.7 else 0)
            for k, (x, s) in enumerate(((330, 0.98), (760, 1.1))):
                piece(ctx, lambda x=x, s=s: person(ctx, x, 1900, s, tq + x, "snow_pak", pose="cheer" if x > 500 else "stand", mood="fear", shiver=1.0,
                                                   flip=x > 500), x, tq, s=s, feet=1900, seed=5 + k, enter=b["d"] - 0.2, side=1 if k else -1)
            sangar(ctx, 540, 1900, 1300, 330, seed=7)
            ctx.restore()
            snow(ctx, tq)
            pc.pulse(ctx, u / 0.6, a=0.5)
            pc.label(ctx, 540, 330, ["DUSHMAN", "HAIRAAN!"], u, red=("HAIRAAN!",), size=108, seed=3)
            pc.tear_in(ctx, u, col="#4E5C70")
        pc.grain(ctx)


class Band(Cued):
    """Bunkers on both shoulders of the pass; LADAKH: a road sign and a red barrier; DO HAMLE: two arrows rise and are crossed."""
    accent = RED

    def beats(self, d):
        return {"l": self.cue("LADAKH", d * 0.42), "h": self.cue("HAMLE", d * 0.64)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["l"], "thud"), (b["h"] + 0.35, "boom"), (b["h"] + 0.95, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["h"]
        flash = abs(math.sin(tq * 7)) if u < 0 else 1.0
        ctx.save()
        pc.cam(ctx, 540, 1100, lerp(1.0, 1.14, clamp(tq / d)), k=0.2)
        pass_day(ctx, tq, storm=0.25)
        paper_poly(ctx, [(430, 1900), (500, 1500), (520, 1330), (536, 1200), (556, 1200), (590, 1330), (650, 1500), (780, 1900)], "#C8A878", shadow=0.2,
                   down=False)
        bunker(ctx, 230, 1130, 330, 220, tq, fire=flash)
        bunker(ctx, 860, 1110, 330, 230, tq, fire=1 - flash if u < 0 else 1.0)
        for k, (x, fl) in enumerate(((240, False), (850, True))):
            raider(ctx, x, 945, 0.52, tq * 0.4, seed=k, run=0.15, flip=fl)
        if tq > b["l"]:                                                        # the barrier drops across the road
            q = _ease((tq - b["l"]) / 0.3)

            def bar():
                ctx.save()
                ctx.translate(330, 1400)
                ctx.rotate(lerp(-1.2, 0, q))
                for k in range(8):
                    ctx.rectangle(k * 58, -26, 58, 52)
                    rgba(ctx, hexc("#E0201E") if k % 2 == 0 else (1, 1, 1))
                    ctx.fill()
                ctx.restore()
                line(ctx, [(322, 1520), (322, 1360)], hexc("#3A2A20"), 26)
            pc.cutout(ctx, bar, edge=6)
        if u > 0:                                                              # two assaults up the slope, both broken
            for k, x in enumerate((330, 770)):
                v = u - 0.6 * k
                if v <= 0:
                    continue
                q = _ease(v / 0.35)
                y1 = lerp(1800, 1500, q)

                def arrow(x=x, y1=y1):
                    form(ctx, [(x - 34, 1840), (x - 34, y1 + 70), (x - 84, y1 + 70), (x, y1 - 40), (x + 84, y1 + 70), (x + 34, y1 + 70), (x + 34, 1840)],
                         hexc("#FFB44A"), hexc("#D8701A"), (0, y1), (0, 1840), k=0.02, w=2)
                pc.cutout(ctx, arrow, edge=6)
                cross(ctx, x, 1620, 110, v - 0.35)
                aw.blast(ctx, x, 1500, clamp((v - 0.3) / 1.3), s=0.5)
        ctx.restore()
        snow(ctx, tq, n=26)
        if u < 0:
            pc.label(ctx, 540, 330, ["ZOJI", "LA,", "1948"], t - 0.1, red=("1948",), size=104, seed=4)
            pc.label(ctx, 540, 480, ["LADAKH", "KA", "RAASTA", "BAND"], t - b["l"], red=("BAND",), size=70, bg="#FFF2D0", seed=5)
        else:
            pc.label(ctx, 540, 330, ["2", "HAMLE", "NAAKAAM"], u, red=("2", "NAAKAAM"), size=104, seed=6)
        pc.grain(ctx)


class Dav(Cued):
    """Thimayya beside the staff map, calm; TANK: he points, a paper tank slides up the road to the pass."""
    accent = SAFFRON

    def beats(self, d):
        return {"t": self.cue("TANK", d * 0.55)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["t"], "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u = tq - b["t"]
        ctx.save()
        pc.cam(ctx, 540, 1000, lerp(1.0, 1.1, clamp(tq / d)), k=0.0)
        pass_map(ctx, tq)
        ctx.move_to(*ROAD[0])
        for q in ROAD[1:]:
            ctx.line_to(*q)
        stroke(ctx, hexc("#8A4A1E"), 12)
        ctx.set_dash([22, 16])
        ctx.move_to(*ROAD[0])
        for q in ROAD[1:]:
            ctx.line_to(*q)
        stroke(ctx, hexc("#FFF2D0"), 4)
        ctx.set_dash([])
        for (x, y), dx, dy, nm in ((ROAD[0], 70, 80, "SRINAGAR"), (ROAD[2], -130, -115, "ZOJI LA"), (ROAD[4], -30, -80, "LEH")):
            circle(ctx, x, y, 22, hexc("#D8281E"))
            pc.paper_label(ctx, x + dx, y + dy, nm.split(), size=46, bg=hexc("#FFF6DC"), seed=len(nm), red=("ZOJI", "LA"))
        q = clamp(u / 0.7) if u > 0 else 0
        px, py = road_at(0.06 + 0.23 * _ease(q))
        if u > -0.05:
            pc.cutout(ctx, lambda: stuart(ctx, px, py + 24, 0.62, ang=-0.42, roll=tq), edge=6)
        piece(ctx, lambda: person(ctx, 760, 1990, 1.2, tq, "thimayya", pose="behind" if u < 0 else "point", mood="calm" if u < 0 else "firm", flip=True),
              760, tq, s=1.2, feet=1990, seed=8)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["GENERAL", "THIMAYYA"], t - 0.1, red=("THIMAYYA",), size=100, seed=7)
        else:
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.6, 0.1), a=0.45)
            pc.label(ctx, 540, 330, ["TANK", "PAHAAD", "PAR!"], u, red=("TANK",), size=108, seed=8)
        pc.grain(ctx)


class Raat(Cued):
    """TURRET: men lift a covered turret off a hull; SIRF RAAT: the stripped convoy and the lorry crawl past under the moon."""
    accent = SKY

    def beats(self, d):
        return {"r": self.cue("RAAT", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.25, "thud"), (b["r"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        ctx.save()
        if tq < b["r"]:
            lift = _ease((tq - 0.2) / 0.9)
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.05, clamp(tq / b["r"])), k=0.2)
            night_road(ctx, 0.0)
            glow(ctx, 540, 1300, 620, hexc("#FFC46A"), 0.3)
            piece(ctx, lambda: stuart(ctx, 520, FG, 1.35, turret=False if lift > 0.02 else True), 520, tq, s=1.35, w=420, h=600, feet=FG, seed=1)
            hy = lerp(0, -330, lift)
            if lift > 0.02:
                line(ctx, [(500, 300), (500, 1230 + hy)], hexc("#D8C8A0"), 8)

                def tur():
                    ctx.save()
                    ctx.rectangle(-200, 0, 1500, 1375 + hy)
                    ctx.clip()
                    ctx.translate(0, hy)
                    stuart(ctx, 520, FG, 1.35)
                    ctx.restore()
                pc.cutout(ctx, tur, edge=6)
            for x, fl in ((165, False), (915, True)):
                piece(ctx, lambda x=x, fl=fl: person(ctx, x, 1760, 0.78, tq + x, "zj_tanker", pose="cheer", mood="strain", flip=fl), x, tq, s=0.78, feet=1760, seed=9)
            ctx.restore()
            pc.label(ctx, 540, 330, ["TURRET", "UTAARE"], t - 0.1, red=("TURRET",), size=108, seed=9)
        else:
            u = tq - b["r"]
            pc.cam(ctx, 540, 1350, lerp(1.1, 1.0, clamp(u / 1.8)), k=0.1)
            night_road(ctx, tq)
            mv = lerp(-160, 90, clamp(u / 2.4))
            for k, (x, y, s) in enumerate(((820, 1400, 0.62), (420, 1430, 0.66))):
                bob = 4 * math.sin(tq * 9 + k)
                piece(ctx, lambda x=x, y=y, s=s, bob=bob: stuart(ctx, x + mv, y + bob, s, turret=False, roll=tq), x + mv, tq, s=s, w=420, h=500, feet=y + 20,
                      seed=10 + k)
            piece(ctx, lambda: lorry(ctx, 480 + mv, 1700 + 5 * math.sin(tq * 9), 1.25, tq), 480 + mv, tq, s=1.25, w=400, h=420, feet=1720, seed=12)
            glow(ctx, 480 + mv + 440, 1560, 200, hexc("#FFE0A0"), 0.4)
            ctx.restore()
            pc.label(ctx, 540, 330, ["SIRF", "RAAT", "MEIN"], u, red=("RAAT",), size=108, seed=10)
            pc.label(ctx, 540, 480, ["CHUPCHAAP..."], u - 0.6, size=72, bg="#FFF2D0", seed=11)
            pc.tear_in(ctx, u, col="#070B1C")
        pc.grain(ctx)


class Sapper(Cued):
    """Sappers swing pickaxes at the sheer face, chips fly, the ledge grows; BEES: a day counter runs to 20."""
    accent = GOLD

    def beats(self, d):
        return {"b": self.cue("BEES", d * 0.5)}

    def events(self, d):
        b = self.beats(d)
        return [(0.2 + 0.6 * k, "thud") for k in range(3)] + [(b["b"], "whoosh"), (b["b"] + 0.9, "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        done = lerp(0.42, 0.62, clamp(tq / b["b"])) if tq < b["b"] else lerp(0.62, 1.0, _ease((tq - b["b"]) / 1.0))
        ctx.save()
        pc.cam(ctx, 540, 1250, lerp(1.08, 1.0, clamp(tq / d)), k=0.2)
        cliff(ctx, tq, done)
        for k, (x, y, s) in enumerate(((165, 1540, 0.78), (480, 1530, 0.88))):
            arms, sw = pickaxe_arms(ctx, tq, 0.45 * k)
            piece(ctx, lambda x=x, y=y, s=s, arms=arms: person(ctx, x, y, s, tq + k, "zj_sapper", pose="none", mood="strain", arms=arms), x, tq, s=s, w=460,
                  feet=y, seed=13 + k)
            if sw > 0.85:                                                      # rock chips on the strike
                hx, hy = x + 370 * s, y - 520 * s
                glow(ctx, hx, hy, 90, hexc("#FFE08A"), 0.7)
                r = random.Random(int(tq * 12) + k)
                for _ in range(9):
                    an, ln = r.uniform(-2.6, 0.4), r.uniform(30, 130)
                    circle(ctx, hx + ln * math.cos(an), hy + ln * math.sin(an), r.uniform(5, 13), hexc("#C8AC94"))
        if tq > b["b"] + 0.5:                                                  # the first hull already tries the new road
            v = _ease((tq - b["b"] - 0.5) / 0.8)
            x = lerp(1250, 850, v)
            piece(ctx, lambda: stuart(ctx, x, 1395, 0.56, ang=0.09, flip=True, turret=False, roll=tq), x, tq, s=0.56, w=420, h=500, feet=1410, seed=16)
        ctx.restore()
        pc.bits(ctx, tq, n=18, seed=17, cols=("#C8AC94", "#8A7464"), fall=160, size=(4, 10), y0=800, y1=1700)
        if tq < b["b"]:
            pc.label(ctx, 540, 330, ["MADRAS", "SAPPERS"], t - 0.1, red=("SAPPERS",), size=104, seed=12)
        else:
            n = int(lerp(1, 20, clamp((tq - b["b"]) / 0.9)))
            pc.label(ctx, 540, 330, [str(n), "DIN", "MEIN", "RAASTA"], tq - b["b"] + 0.3, red=(str(n),), size=100, seed=13)
        pc.grain(ctx)


class Vaar(Cued):
    """Tanks climb out of the snowfall; GARJE: the lead tank fires, the bunker goes up; MORCHE: the enemy runs."""
    accent = RED

    def beats(self, d):
        return {"g": self.cue("GARJE", d * 0.40), "m": self.cue("MORCHE", d * 0.62)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (b["g"], "boom"), (b["g"] + 0.25, "boom"), (b["m"], "whoosh")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        tq = pc.step(t)
        u, v = tq - b["g"], tq - b["m"]
        sx, sy = pc.shake(tq, b["g"], amp=30, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        if v < 0:
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.12, clamp(tq / b["m"])), k=0.2)
            pass_day(ctx, tq, storm=1.0)
            bunker(ctx, 880, 1120, 340, 240, tq, fire=abs(math.sin(tq * 9)) if u < 0.2 else 0)
            if u > 0.15:
                glow(ctx, 880, 1010, 420, hexc("#FF8A2A"), max(0, 0.9 - u))
                aw.blast(ctx, 880, 1060, clamp((u - 0.15) / 1.2), s=1.1)
            fr = clamp(1 - u * 3) if u > 0 else 0
            adv = 60 * clamp(tq / b["m"])
            for k, (x, y, s, sc) in enumerate(((560, 1330, 0.52, 21), (250, 1430, 0.72, 22), (330, 1690, 1.25, 23))):
                piece(ctx, lambda x=x, y=y, s=s, k=k: stuart(ctx, x + adv, y, s, ang=-0.12, roll=tq, snow=1, hatch=hatch_man(tq) if k else None),
                      x + adv, tq, s=s, w=420, h=760, feet=y + 40, seed=sc)
                gun_flash(ctx, x + adv, y, s, -0.12, fr)
        else:
            pc.cam(ctx, 540, 1250, lerp(1.05, 1.16, clamp(v / 1.6)), k=0.2)
            pass_day(ctx, tq, storm=1.0)
            aw.smoke(ctx, tq, 860, 1050, 60, -420, n=14, r=80, col="#2A2624", a=0.8, fire=True)
            bunker(ctx, 860, 1130, 340, 200, tq, col="#2E2622")
            x0 = lerp(-60, 90, clamp(v / 1.8))
            piece(ctx, lambda: stuart(ctx, x0, 1440, 0.8, ang=-0.04, hatch=hatch_man(tq), roll=tq, snow=1), x0, tq, s=0.8, w=420, h=760, feet=1460, seed=22)
            for k, (x, y, s) in enumerate(((520, 1400, 0.72), (700, 1500, 0.95), (430, 1640, 1.15), (820, 1720, 1.3))):
                xx = x + 260 * v
                pc.piece(ctx, lambda xx=xx, y=y, s=s, k=k: raider(ctx, xx, y, s, tq, seed=k, flip=False), xx, y, tq, seed=30 + k,
                         bbox=(xx - 200 * s, y - 540 * s, 440 * s, 580 * s))
            for x in (300, 610):                                               # rifles left behind in the snow
                fg.rifle(ctx, x, 1790, 0.2, 0.9)
        ctx.restore()
        snow(ctx, tq, n=80, wind=130)
        if u < 0:
            pc.label(ctx, 540, 330, ["1", "NOVEMBER", "1948"], t - 0.1, red=("1948",), size=100, seed=14)
        elif v < 0:
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.5, 0.1), a=0.55)
            pc.label(ctx, 540, 330, ["TANK", "GARJE!"], u, red=("GARJE!",), size=122, seed=15)
        else:
            pc.label(ctx, 540, 330, ["DUSHMAN", "BHAAGA!"], v, red=("BHAAGA!",), size=112, seed=16)
            pc.tear_in(ctx, v, col="#73829A")
        pc.grain(ctx)


class Jeet(Cued):
    """Clear dawn on the pass: tanks, the tricolour, cheering jawans, the altitude board; PEHLE: push in on the board."""
    accent = GREEN

    def beats(self, d):
        return {"p": self.cue("PEHLE", d * 0.45)}

    def events(self, d):
        b = self.beats(d)
        return [(0.02, "whoosh"), (min(b["p"], d * 0.45), "boom")]

    def draw(self, ctx, t, d):
        b = self.beats(d)
        bp = b["p"] if b["p"] > 0.3 else d * 0.45                              # one caption chunk: the cue sits at 0
        tq = pc.step(t)
        push = _ease((tq - bp) / 0.8)
        ctx.save()
        pc.cam(ctx, lerp(540, 600, push), lerp(1200, 1300, push), lerp(1.0, 1.08, push), k=0.5 * push)
        pass_day(ctx, tq)
        pc.rays(ctx, 560, 500, 20, 1500, "#FFF0B8", "#FFFFFF", rot=tq * 0.1, a=0.22)
        for k, (x, y, s) in enumerate(((760, 1290, 0.42), (330, 1330, 0.5))):
            piece(ctx, lambda x=x, y=y, s=s: stuart(ctx, x, y, s, snow=1), x, tq, s=s, w=420, h=700, feet=y + 10, seed=40 + k)
        flag(ctx, 250, 1330, 1.35, tq)
        piece(ctx, lambda: stuart(ctx, 330, 1600, 1.15, hatch=hatch_man(tq, mood="smile", pose="cheer"), snow=1), 330, tq, s=1.15, w=420, h=860, feet=1620, seed=1)
        piece(ctx, lambda: person(ctx, 930, 1650, 0.74, tq, "jawan2", pose="cheer", mood="smile", flip=True), 930, tq, s=0.74, feet=1650, seed=43)
        pc.cutout(ctx, lambda: altitude_board(ctx, 760, 1800, 1.08), edge=6)
        ctx.restore()
        pc.bits(ctx, tq, n=26, seed=18, cols=("#FF9933", "#FFFFFF", "#138808"), fall=120, drift=40)
        if tq < bp:
            pc.label(ctx, 540, 330, ["ITNI", "OONCHAAI", "PAR"], t - 0.1, red=("OONCHAAI",), size=100, seed=17)
        else:
            pc.label(ctx, 540, 330, ["DUNIYA", "MEIN", "PEHLI", "BAAR"], tq - bp, red=("PEHLI", "BAAR"), size=92, seed=18)
        pc.grain(ctx)


class End(Cued):
    """The commander looks up from beside his tank; the paper poll card drops: HAAN / NAHI."""
    accent = GOLD

    def beats(self, d):
        return {"q": 0.15}

    def events(self, d):
        return [(0.15, "whoosh"), (0.8, "tick")]

    def draw(self, ctx, t, d):
        tq = pc.step(t)
        ctx.save()
        pc.cam(ctx, 540, 1350, lerp(1.0, 1.08, clamp(tq / d)), k=0.0)
        pass_day(ctx, tq)
        piece(ctx, lambda: stuart(ctx, 330, 1540, 1.2, snow=1), 330, tq, s=1.2, w=420, h=700, feet=1560, seed=1)
        piece(ctx, lambda: person(ctx, 800, 1960, 1.05, tq, "thimayya", pose="behind", mood="smile", flip=True), 800, tq, s=1.05, feet=1960, seed=8)
        ctx.restore()
        snow(ctx, tq, n=30)
        lego.ending(sys.modules[__name__], ctx, t, t - 0.05, t - 0.6, question=("AAP YE DAAV", "KHELTE?"), options=("HAAN", "NAHI"), y=560)
        pc.grain(ctx)


SCENES = [Hook(), Band(), Dav(), Raat(), Sapper(), Vaar(), Jeet(), End()]
SCENE_CLASSES = {"hook": Hook, "band": Band, "dav": Dav, "raat": Raat, "sapper": Sapper, "vaar": Vaar, "jeet": Jeet, "end": End}

UPLOAD = {
    "titles": [
        "Zoji La 1948: 11,500 Feet Par Tank Kaise Pahunche? #shorts",
        "1948: Barf Ke Pahaad Par Tank Dekh Dushman Kyun Bhaaga? #shorts",
        "Zoji La 1948: Tank Ke Turret Kyun Utaare Gaye? #shorts",
    ],
    "thumb_text": "PAHAAD PAR TANK",
    "queries": ["zoji la 1948", "zoji la tank", "operation bison 1948"],
    "description": (
        "Zoji La 1948: 11,500 feet ki barf mein tank kaise pahunche? Operation Bison ki kahani.\n"
        "Zoji La par tank isliye chadhe kyunki Ladakh ka raasta band tha aur do hamle naakaam ho chuke the. Major General "
        "K. S. Thimayya ke plan par 7 Light Cavalry ke Stuart tank turret utaarkar raat mein aage badhe, Madras Sappers ne "
        "chattaan kaatkar raasta banaya, aur 1 November 1948 ko hamla hua. Isi abhiyaan mein November ke ant tak Kargil bhi "
        "wapas aaya.\n\n"
        "Sources: The Tribune (2 Nov 2023, MoD ki official history se), The Week (31 Oct 2026), Operation Bison (Wikipedia). "
        "Darre ki oonchaai 11,553 feet batayi gayi hai.\n\n"
        "Aap hote, to ye daav khelte? Comment mein haan ya nahi likhiye."
    ),
    "tags": ["zoji la", "zoji la 1948", "operation bison", "stuart tank", "general thimayya", "7 light cavalry", "madras sappers",
             "ladakh 1948", "indian army", "ज़ोजी ला", "reality shift"],
    "hashtags": ["#Shorts", "#ZojiLa", "#IndianArmy"],
    "pinned_comment": "Turret utaare, raat mein chale, 20 din mein pahaad kaata. Aap hote, to ye daav khelte? Haan ya nahi?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.04, k=0.0)
    pass_day(ctx, 0.5, storm=0.35)
    piece(ctx, lambda: stuart(ctx, 410, 1510, 1.25, ang=-0.16, hatch=hatch_man(0.5), snow=1), 410, 0.0, s=1.25, w=420, h=860, feet=1560, seed=1)
    gun_flash(ctx, 410, 1510, 1.25, -0.16, 0.68)
    ground(ctx, [(-400, 1660), (0, 1600), (260, 1545), (560, 1500), (820, 1530), (1500, 1660)], "#E8F0F8", seed=3)
    ctx.restore()
    snow(ctx, 0.5, n=50)
    g = cairo.LinearGradient(0, 0, 0, 600)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.8)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 600)
    ctx.fill()
    for s, y, size, c, sw in (("PAHAAD PAR", 215, 160, (1, 1, 1), 16), ("TANK?!", 400, 210, hexc("#FFD23A"), 22)):
        w = text_width(ctx, s, size, font=CAPTION_FONT, bold=False)
        if w > 1000:
            size *= 1000 / w
        text(ctx, s, 540, y, size, c, font=CAPTION_FONT, bold=False, stroke=(0, 0, 0), stroke_w=sw)
    pc.cutout(ctx, lambda: altitude_board(ctx, 790, 1840, 1.05), edge=6)
    pc.grain(ctx)


def main() -> None:
    import importlib
    from core import upload_kit
    story = importlib.import_module("shorts.zojila_1948")
    engine.make_frame = lego.frame_maker(story)
    eng = sys.argv[sys.argv.index("--engine") + 1] if "--engine" in sys.argv else "files"
    final = engine.render(story, eng)
    upload_kit.build(story, final, sum(s["dur"] for s in engine.SCENES))


if __name__ == "__main__":
    main()
