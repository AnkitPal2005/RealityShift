"""Reality Shift Short - "Operation Raahat 2015: Yemen Se 5,600 Log" . PAPER CUT-OUT, 10 scenes.

  1. hook   - Shells over a Yemeni city; Indians trapped in the street
  2. april  - Map of the Arabian Sea; APRIL 2015
  3. bheje  - Warships and aircraft leave India
  4. adan   - Aden harbour under fire: INS Mumbai cannot come alongside
  5. naav   - People ride small boats out to the ship
  6. sana   - Eighteen special flights from Sana'a
  7. kul    - 5,600 people safe on the deck
  8. videshi- 960 of them from other countries
  9. madad  - Many countries write to India
 10. end    - Home; Operation Raahat; one word

Facts: see SOURCES. No party to the war is blamed or named.
"""

from core import delivery
from shorts.jan27_kit import *  # noqa: F401,F403
from shorts.bhuj_1971 import naari
from shorts.chabahar import LAND
from shorts.garibpur_1971 import flag
from shorts.walong_1962 import calendar, peaks

TOPIC = "OPERATION RAAHAT YEMEN 2015 INDIAN NAVY EVACUATION INS MUMBAI"
OUTPUTS = {"edge": "operation_raahat_2015_short.mp4", "files": "operation_raahat_2015_short.mp4"}
LEGO = {"header": "paper_stamp", "caption": "paper_none", "transition": "paper_rip", "palette": "kraft", "ending": "paper"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.40
TAIL_PAD = 0.22
END_HOLD = 1.6
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 94
MUSIC_STYLE = "tension"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 38.0

SOURCES = [
    "Wikipedia, 'Operation Raahat': April 2015, Indian Navy ships and Air India / Air Force aircraft; more than 5,600 people brought out, "
    "4,640 Indians and 960 nationals of 41 other countries; 18 special flights from Sana'a; many governments asked India for help.",
    "Wikipedia, 'Operation Raahat', section on Aden: on 4 April INS Mumbai could not enter the harbour because of shelling and people were "
    "brought to her in small boats.",
]

SPEC = [
    spec("hook", "Shells over a Yemeni city; Indians trapped in the street",
         [("यमन में गोले बरस रहे थे।", "YEMEN MEIN GOLE BARAS RAHE THE."),
          ("और वहां फंसे थे, हज़ारों भारतीय।", "AUR WAHAN PHANSE THE, HAZAARON BHARATIYA.")], "hook", RED),
    spec("april", "Map of the Arabian Sea; April 2015",
         [("अप्रैल, दो हज़ार पंद्रह।", "APRIL, DO HAZAAR PANDRAH.")], "tell", GOLD),
    spec("bheje", "Warships and aircraft leave India",
         [("भारत ने, नौसेना के जहाज़", "BHARAT NE, NAUSENA KE JAHAAZ"), ("और विमान भेज दिए।", "AUR VIMAAN BHEJ DIYE.")], "build", SKY),
    spec("adan", "Aden harbour under fire: INS Mumbai cannot come alongside",
         [("अदन में गोलाबारी इतनी थी,", "ADEN MEIN GOLABAARI ITNI THI,"),
          ("कि आईएनएस मुंबई किनारे नहीं लग सका।", "KI INS MUMBAI KINAARE NAHI LAG SAKA.")], "build", RED),
    spec("naav", "People ride small boats out to the ship",
         [("तब लोगों को,", "TAB LOGON KO,"), ("छोटी नावों में बैठाकर, जहाज़ तक लाया गया।", "CHHOTI NAAVON MEIN BITHAAKAR, JAHAAZ TAK LAAYA GAYA.")], "tell", GOLD),
    spec("sana", "Eighteen special flights from Sana'a",
         [("सना से, अठारह खास उड़ानें भरी गईं।", "SANAA SE, ATHAARAH KHAAS UDAANEIN BHARI GAYIN.")], "tell", SKY),
    spec("kul", "5,600 people safe on the deck",
         [("कुल पांच हज़ार छह सौ लोग, सुरक्षित निकाले गए।", "KUL PAANCH HAZAAR CHHEH SAU LOG, SURAKSHIT NIKAALE GAYE.")], "punch", GREEN),
    spec("videshi", "960 of them from other countries",
         [("उनमें नौ सौ साठ, दूसरे देशों के थे।", "UNMEIN NAU SAU SAATH, DOOSRE DESHON KE THE.")], "tell", GOLD),
    spec("madad", "Many countries write to India",
         [("कई देशों ने, भारत से मदद मांगी थी।", "KAI DESHON NE, BHARAT SE MADAD MAANGI THI.")], "tell", SAFFRON),
    spec("end", "Home; Operation Raahat; one word",
         [("नाम था, ऑपरेशन राहत।", "NAAM THA, OPERATION RAAHAT."),
          ("इस ऑपरेशन के लिए, एक शब्द लिखिए।", "IS OPERATION KE LIYE, EK SHABD LIKHIYE.")], "ask", SAFFRON),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"YEMEN": RED, "MUMBAI": SKY, "RAAHAT": SAFFRON}

# ============================================================ cast
def _c(a, b, c):
    return hexc(a), hexc(b), hexc(c)


BLUECAMO = _c("#8AA0B8", "#4E6680", "#1E2C3C")
fg.WHO.setdefault("or_nurse", {"skin": fg.DEEP, "cloth": _c("#D8F0F2", "#8CC8CE", "#3E767E"), "hat": "bun", "hair": "#1A1418", "age": 0.0, "iris": "#3A2212", "woman": True, "medals": 0})
fg.WHO.setdefault("or_worker", {"skin": fg.DEEP, "cloth": _c("#F2A04A", "#C86A1E", "#5E2C0A"), "hat": "hair", "tache": "#17131C", "hair": "#17131C", "age": 0.3, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("or_uncle", {"skin": fg.TAN, "cloth": _c("#E8E4DA", "#BDB6A6", "#6A6454"), "hat": "hair", "tache": "#A8A29A", "hair": "#A8A29A", "age": 0.8, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("or_kid", {"skin": fg.TAN, "cloth": _c("#FF9AAE", "#D84A6A", "#701A30"), "hat": "hair", "hair": "#17131C", "age": 0.0, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("or_captain", {"skin": fg.TAN, "cloth": fg.NAVY, "hat": "peaked", "hatc": fg.NAVY, "band": "#151A28", "tache": "#2A2420", "hair": "#2A2420", "age": 0.45, "rank": True,
                                 "iris": "#3A2414", "medals": 3})
fg.WHO.setdefault("or_sailor", {"skin": fg.DEEP, "cloth": BLUECAMO, "hat": "beret", "hatc": _c("#3A4A6A", "#1A2640", "#080E1C"), "hair": "#17131C", "age": 0.05, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("or_pilot", {"skin": fg.FAIR, "cloth": _c("#FFFFFF", "#DCE4EE", "#8492A8"), "hat": "peaked", "hatc": _c("#3A4A6A", "#1A2640", "#080E1C"), "band": "#E8B84A", "hair": "#2A2420",
                               "age": 0.3, "rank": True, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("or_vid1", {"skin": _c("#FBDCC4", "#E4B294", "#96604A"), "cloth": _c("#7AB0E0", "#3A78B4", "#123A60"), "hat": "hair", "hair": "#C89A4A", "beard": "#C89A4A", "tache": "#C89A4A",
                              "age": 0.3, "iris": "#4A7A9A", "medals": 0})
fg.WHO.setdefault("or_vid2", {"skin": _c("#B07C56", "#7E5236", "#3C2214"), "cloth": _c("#F2D04A", "#C89A1E", "#5E440A"), "hat": "hair", "hair": "#0E0A0C", "age": 0.1, "iris": "#2A1A10", "medals": 0})
fg.WHO.setdefault("or_vid3", {"skin": fg.FAIR, "cloth": _c("#C89AE0", "#8A52AA", "#3E1E54"), "hat": "bun", "hair": "#5A3A2A", "age": 0.1, "iris": "#4A5A3A", "woman": True, "medals": 0})


def saree(ctx, x, y, s, tq, who="bhuj_a", sari="yellow", seed=0, **kw):
    piece(ctx, lambda: naari(ctx, x, y, s, tq + seed, who=who, sari=sari, **kw), x, y, tq, s=s, seed=seed)


def bag(ctx, x, y, s, col="#8A3A2A"):
    """A suitcase."""
    def fn():
        rrect(ctx, x - 70 * s, y - 100 * s, 140 * s, 100 * s, 14 * s)
        rgba(ctx, hexc(col))
        ctx.fill()
        for dx in (-34, 34):
            line(ctx, [(x + dx * s, y - 98 * s), (x + dx * s, y - 2 * s)], mix(hexc(col), (0, 0, 0), 0.4), 9 * s)
        ctx.new_path()
        ctx.arc(x, y - 100 * s, 28 * s, math.pi, 0)
        stroke(ctx, hexc("#2A1A12"), 9 * s)
    pc.cutout(ctx, fn, edge=5)


# ============================================================ props
def warship(ctx, x, y, s, tq, flip=False, num="D62"):
    """Grey guided-missile destroyer in profile, bow to +x, waterline on y."""
    ctx.save()
    ctx.translate(x, y + 5 * math.sin(tq * 1.6))
    ctx.scale(-s if flip else s, s)
    ctx.rotate(0.008 * math.sin(tq * 1.3))
    A, B, C = hexc("#C4CED8"), hexc("#8896A4"), hexc("#3E4A58")
    for pts in ([(-250, -84), (-250, -170), (-120, -170), (-110, -84)], [(-90, -84), (-84, -214), (150, -214), (190, -150), (200, -84)], [(-40, -210), (-30, -274), (96, -274), (120, -210)]):
        form(ctx, pts, A, B, (0, -280), (0, -84), k=0.02, w=2)
    for px in (-190, -20):                                                     # funnels
        form(ctx, [(px - 34, -168), (px - 26, -262), (px + 26, -262), (px + 34, -168)], B, C, (0, -262), (0, -168), k=0.03, w=2)
    for k in range(6):
        rrect(ctx, -20 + 20 * k, -256, 13, 15, 2)
        rgba(ctx, hexc("#FFE6A0"))
        ctx.fill()
    line(ctx, [(60, -274), (60, -450)], C, 10)
    for yy, w in ((-420, 34), (-380, 50), (-330, 40)):
        line(ctx, [(60 - w, yy), (60 + w, yy)], C, 6)
    a = tq * 2.4
    line(ctx, [(60 - 44 * math.cos(a), -452), (60 + 44 * math.cos(a), -452)], B, 14)
    form(ctx, [(226, -84), (236, -130), (290, -130), (306, -84)], B, C, (0, -130), (0, -84), k=0.05, w=2)
    line(ctx, [(290, -112), (370, -128)], C, 10)
    form(ctx, [(-430, -84), (440, -84), (520, -104), (440, 12), (-410, 12)], A, C, (0, -104), (0, 12), k=0.02, w=2.4)
    line(ctx, [(-412, 4), (440, 4)], hexc("#8A2A22"), 14)
    text(ctx, num if not flip else "", 330, -36, 52, (1, 1, 1), font=CAPTION_FONT, bold=False)
    line(ctx, [(-410, -84), (-410, -200)], C, 6)
    ctx.restore()
    d = -1 if flip else 1
    fx, fy = x - d * 410 * s, y - 200 * s
    for k, c in enumerate(("#FF9933", "#FFFFFF", "#138808")):
        ctx.move_to(fx, fy + 22 * s * k)
        for i in range(1, 6):
            ctx.line_to(fx - d * 18 * s * i, fy + 22 * s * k + 5 * s * math.sin(tq * 6 + i))
        for i in range(5, -1, -1):
            ctx.line_to(fx - d * 18 * s * i, fy + 22 * s * (k + 1) + 5 * s * math.sin(tq * 6 + i))
        ctx.close_path()
        rgba(ctx, hexc(c))
        ctx.fill()


def airliner(ctx, x, y, s, ang=0.0, flip=False, grey=False):
    """Side view: a white passenger jet with a red band (grey=True: a military transport). Nose to +x."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    ctx.rotate(ang)
    A, C = (hexc("#C8D0D8"), hexc("#5E6A78")) if grey else ((1, 1, 1), hexc("#A8B4C4"))
    red = hexc("#D8301E") if not grey else hexc("#4A5664")
    form(ctx, [(-330, -30), (-420, -190), (-350, -190), (-240, -50)], red, mix(red, (0, 0, 0), 0.4), (0, -190), (0, -30), k=0.04, w=2)
    form(ctx, [(-410, -16), (-300, -50), (260, -58), (350, -34), (384, 0), (340, 24), (240, 36), (-250, 34)], A, C, (0, -58), (0, 36), k=0.12, w=2)
    line(ctx, [(-300, 0), (330, 0)], red, 9)
    for k in range(16):
        rrect(ctx, -230 + 30 * k, -34, 14, 17, 6)
        rgba(ctx, hexc("#3A5A78"))
        ctx.fill()
    form(ctx, [(300, -44), (340, -30), (300, -22)], hexc("#3A5A78"), hexc("#122438"), (300, -44), (340, -22), k=0.05, w=1.4)
    for ex in ((-10,) if not grey else (-60, 70)):
        form(ctx, [(ex - 50, 48), (ex + 50, 46), (ex + 56, 80), (ex - 44, 84)], A, C, (0, 46), (0, 84), k=0.12, w=2)
    form(ctx, [(60, 8), (-150, 116), (-196, 116), (-70, 8)], A, C, (0, 8), (0, 116), k=0.03, w=2)
    form(ctx, [(-330, -14), (-420, 34), (-446, 34), (-400, -14)], A, C, (0, -14), (0, 34), k=0.03, w=1.6)
    ctx.restore()


def dinghy(ctx, x, y, s, tq, riders, seed=0, flip=False):
    """A wooden boat with people seated in it; the hull hides their legs."""
    bob = 9 * math.sin(tq * 3 + seed)

    def fn():
        n = len(riders)
        for k, w in enumerate(riders):
            px = x + (k - (n - 1) / 2) * 118 * s
            if w.startswith("sari"):
                naari(ctx, px, y + 330 * s + bob, 0.58 * s, tq + k, who="bhuj_b", sari=w[5:], mood="fear")
            else:
                person(ctx, px, y + 330 * s + bob, 0.58 * s, tq + k, w, pose="stand", mood="fear" if k % 2 else "firm")
        ctx.save()
        ctx.translate(x, y + bob)
        ctx.scale(-s if flip else s, s)
        form(ctx, [(-300, -30), (270, -30), (350, -74), (270, 90), (-250, 90)], hexc("#C87A3A"), hexc("#5A2E12"), (0, -74), (0, 90), k=0.05, w=2)
        line(ctx, [(-292, -16), (284, -16)], hexc("#F2C27A"), 14)
        line(ctx, [(-270, 34), (290, 30)], hexc("#3E1E0C"), 5)
        ctx.restore()
    pc.cutout(ctx, fn, edge=6)


def splash(ctx, x, y, u, s=1.0):
    """A shell falling in the water: a white column that rises and drops."""
    if not 0 < u < 1:
        return
    h = 330 * s * math.sin(math.pi * min(1, u * 1.15))
    paper_poly(ctx, [(x - 60 * s, y), (x - 34 * s, y - h * 0.6), (x - 44 * s, y - h * 0.9), (x - 8 * s, y - h * 0.75), (x + 6 * s, y - h), (x + 26 * s, y - h * 0.7), (x + 50 * s, y - h * 0.8),
                     (x + 36 * s, y - h * 0.4), (x + 66 * s, y)], "#F2FAFE", shadow=0.15, down=False)


def shell(ctx, x0, y0, x1, y1, u):
    if not 0 < u < 1:
        return
    x, y = lerp(x0, x1, u), lerp(y0, y1, u * u)
    for k in range(5):
        v = max(0, u - 0.04 * k)
        glow(ctx, lerp(x0, x1, v), lerp(y0, y1, v * v), 60 - 8 * k, hexc("#FF9A3A"), 0.6 - 0.1 * k)
    circle(ctx, x, y, 15, hexc("#FFF2C0"))


# ============================================================ paper worlds
def tower(ctx, x, y, w, floors, c, lit=0.5, seed=0):
    """A Yemeni tower house: brown brick, white zigzag bands, arched fan windows."""
    h = 118 * floors
    r = random.Random(seed)
    paper_poly(ctx, [(x, y), (x + 8, y - h), (x + w - 8, y - h), (x + w, y)], c, shadow=0.3, down=False)
    white = mix(hexc("#FFF6E4"), c, 0.12)
    for f in range(floors):
        yy = y - 118 * (f + 1)
        pts = [(x + 12 + (w - 24) * k / 12, yy + (8 if k % 2 else 22)) for k in range(13)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        stroke(ctx, white, 5)
        n = max(2, int(w / 70))
        for k in range(n):
            wx, wy = x + w * (k + 0.5) / n, yy + 96
            ctx.new_path()
            ctx.arc(wx, wy - 38, 17, math.pi, 0)
            ctx.line_to(wx + 17, wy)
            ctx.line_to(wx - 17, wy)
            ctx.close_path()
            rgba(ctx, hexc("#FFD27A") if r.random() < lit else hexc("#3A2418"))
            ctx.fill_preserve()
            stroke(ctx, white, 5)


def city(ctx, tq, night=1.0, seed=711):
    """An old Yemeni city under a dark sky (night=1) or by day (night=0)."""
    cols = tuple(mix(hexc(a), hexc(b), night) for a, b in zip(("#4E9CCC", "#8CC8E0", "#D0E8EA", "#FFF0C8"), ("#1E1226", "#4A1E2E", "#8E3A2E", "#D8743A")))
    pc.paper_sky(ctx, cols, seed=seed, top=120, span=900)
    peaks(ctx, 1080, mix(hexc("#B89A7A"), hexc("#4A2A34"), night), seed + 1, n=5, h=(140, 300), snow=0)
    r = random.Random(seed + 2)
    for row, (y, k0) in enumerate(((1180, 0.45), (1330, 0.18))):
        x = -60 - 70 * row
        k = 0
        while x < 1150:
            w = r.uniform(120, 200)
            tower(ctx, x, y, w, r.randint(2, 5), mix(mix(hexc("#C88A5A"), hexc("#A86A40"), r.random()), hexc("#3A1C24"), k0 * night + 0.15 * night), lit=0.35 + 0.4 * night, seed=seed + 10 * row + k)
            x += w + 4
            k += 1
    pc.torn_layer(ctx, 1330, mix(hexc("#D8B488"), hexc("#6A3E36"), night), seed=seed + 4, amp=8, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1700, mix(hexc("#B8906A"), hexc("#3E2228"), night), seed=seed + 5, amp=10, jag=5, shadow=0.34)


def geo(lon, lat):
    """Lon 38-84, lat 34-4 to the screen."""
    return (lon - 40.0) * 27.0 - 20, 1660 - (lat - 5.0) * 36.0


def sea_map(ctx, tq):
    ctx.set_source_rgb(*hexc("#5E9EC0"))
    ctx.paint()
    for k in range(26):
        x, y = rnd(k, 1) * 1080, 700 + rnd(k, 2) * 1200
        ctx.move_to(x, y)
        ctx.curve_to(x + 26, y - 18 + 4 * math.sin(tq * 2 + k), x + 52, y + 18, x + 78, y)
        stroke(ctx, hexc("#A8D0E4"), 5, 0.7)
    paper_poly(ctx, [geo(a, b) for a, b in LAND], "#EBD29A", shadow=0.35, down=False)
    yem = [(42.8, 16.4), (43.2, 13.3), (43.5, 12.7), (45.0, 12.8), (47.5, 13.6), (49.0, 14.5), (52.2, 15.6), (53.1, 16.6), (52.0, 19.0), (49.0, 18.6), (47.0, 17.0), (44.0, 17.4)]
    paper_poly(ctx, [geo(a, b) for a, b in yem], "#E0704A", shadow=0.2, down=False)
    ind = [(68.2, 23.7), (70.0, 22.9), (69.1, 22.4), (70.6, 20.9), (72.2, 21.6), (72.8, 20.4), (72.9, 19.0), (73.3, 17.0), (74.4, 14.3), (74.8, 12.9), (76.3, 9.9), (77.5, 8.1), (79.0, 9.3), (79.8, 11.9),
           (80.2, 15.5), (82.3, 16.6), (90, 22), (90, 36), (78, 35), (74.5, 32.5), (73.4, 29.9), (70.1, 26.6), (71.1, 24.4)]
    paper_poly(ctx, [geo(a, b) for a, b in ind], "#F2A54A", shadow=0.25, down=False)


def sea(ctx, tq, storm=0.0, y0=1130):
    """Open sea in torn paper waves; storm turns it to harbour dusk."""
    cols = tuple(mix(hexc(a), hexc(b), storm) for a, b in zip(("#4AA0D8", "#88C8E8", "#C8E8F0", "#FFF2CC"), ("#2A1A2E", "#5E2A34", "#A84A34", "#E8924A")))
    pc.paper_sky(ctx, cols, seed=731, top=120, span=900)
    pc.disc(ctx, 820, 620, 78, mix(hexc("#FFF4C0"), hexc("#FFB45A"), storm))
    return cols


def waves(ctx, tq, y0, storm=0.0, n=4, seed=741, step=120):
    for k in range(n):
        c = mix(mix(hexc("#3E8EC0"), hexc("#12446E"), k / max(1, n - 1)), hexc("#2A2038"), 0.55 * storm)
        off = 40 * math.sin(tq * 1.2 + k * 1.3)
        pts = [(-300 + 60 * i + off, y0 + step * k + 16 * math.sin(i * 1.1 + k)) for i in range(29)]
        paper_poly(ctx, pts, c, shadow=0.28)


def quay(ctx, tq):
    """Aden: burning port sheds and a crane on the left, dark rock behind."""
    paper_poly(ctx, [(-400, 1130), (-60, 900), (90, 780), (240, 880), (420, 940), (560, 1060), (660, 1130)], "#4A2A34", shadow=0.3, down=False)
    for x, w, h in ((-40, 190, 150), (170, 170, 110)):
        paper_poly(ctx, [(x, 1190), (x, 1190 - h), (x + w / 2, 1150 - h), (x + w, 1190 - h), (x + w, 1190)], "#6A4438", shadow=0.3, down=False)
    line(ctx, [(390, 1190), (390, 880)], hexc("#2A1A20"), 16)
    line(ctx, [(300, 900), (540, 850)], hexc("#2A1A20"), 13)
    line(ctx, [(520, 856), (520, 960)], hexc("#2A1A20"), 4)
    paper_poly(ctx, [(-400, 1180), (440, 1180), (440, 1290), (-400, 1290)], "#5A4A4E", shadow=0.35, down=False)


def deck(ctx, tq):
    """On the warship's deck: rail, grey superstructure, sea horizon."""
    sea(ctx, tq)
    waves(ctx, tq, 1010, n=2, step=90)
    paper_poly(ctx, [(640, 1360), (640, 700), (780, 700), (800, 560), (1500, 560), (1500, 1360)], "#A8B4C0", shadow=0.35, down=False)
    for k in range(3):
        rrect(ctx, 830 + 90 * k, 640, 64, 50, 8)
        rgba(ctx, hexc("#2E4458"))
        ctx.fill()
    rrect(ctx, 850, 960, 120, 300, 20)
    rgba(ctx, hexc("#7E8C9A"))
    ctx.fill_preserve()
    stroke(ctx, hexc("#4A5866"), 6)
    pc.torn_layer(ctx, 1330, "#7E8C98", seed=751, amp=2, jag=2, shadow=0.3)
    pc.torn_layer(ctx, 1700, "#66747F", seed=752, amp=2, jag=2, shadow=0.3)
    for k in range(9):
        line(ctx, [(20 + 80 * k, 1330), (20 + 80 * k, 1160)], hexc("#EEF2F6"), 9)
    for y in (1160, 1230):
        line(ctx, [(-300, y), (660, y)], hexc("#EEF2F6"), 8)


def airport(ctx, tq):
    """Sana'a by day: tower houses and brown hills behind a runway."""
    city(ctx, tq, night=0.0, seed=761)
    pc.torn_layer(ctx, 1340, "#8E9298", seed=766, amp=4, jag=3, shadow=0.3)
    for k in range(6):
        x = (k * 260 - tq * 300) % 1560 - 260
        paper_poly(ctx, [(x, 1560), (x + 130, 1560), (x + 122, 1586), (x - 8, 1586)], "#F6F0E0", shadow=0.1, edge=False, down=False)
    pc.torn_layer(ctx, 1730, "#B89468", seed=767, amp=8, jag=5, shadow=0.3)


def pier(ctx, tq):
    """Home port: sea, palms, a pier with paper garlands."""
    sea(ctx, tq)
    waves(ctx, tq, 1060, n=2, step=80)
    pc.cutout(ctx, lambda: warship(ctx, 520, 1180, 0.92, tq), edge=6)
    pc.torn_layer(ctx, 1290, "#D8C29A", seed=771, amp=4, jag=3, shadow=0.35)
    for k in range(12):
        line(ctx, [(-30 + 100 * k, 1330), (-60 + 105 * k, 1690)], hexc("#B8A078"), 4, 0.8)
    pc.torn_layer(ctx, 1720, "#B89C6E", seed=772, amp=5, jag=4, shadow=0.3)


# ============================================================ scenes
class Hook(Shot):
    """Frame 0: shells streak over the tower houses; PHANSE: the trapped Indians hold each other."""
    CUES = {"p": ("PHANSE", 0.45)}
    EV = (("0", 0.0, "boom"), ("0", 0.7, "boom"), ("0", 1.3, "boom"), ("p", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["p"]
        sx, sy = pc.shake(tq, 0.0 if tq < 0.7 else (0.7 if tq < 1.3 else 1.3), amp=18, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        if u < 0:
            pc.cam(ctx, 540, 1100, lerp(1.0, 1.08, clamp(tq / b["p"])), k=0.2)
            city(ctx, tq)
            for k, (x, at) in enumerate(((760, 0.0), (240, 0.7), (560, 1.3))):
                v = tq + 0.12 - at
                aw.blast(ctx, x, 1010 + 60 * (k % 2), clamp(v / 1.3), s=0.85) if v > 0 else None
            for k in range(4):
                shell(ctx, 1150 - 260 * k, 460, 760 - 230 * k, 1100, (tq * 1.1 + 0.28 * k + 0.4) % 1)
            for k, (w, x, y, s) in enumerate((("or_worker", 330, 1650, 0.60), ("or_nurse", 560, 1690, 0.64), ("or_uncle", 780, 1660, 0.60))):
                man(ctx, w, x, y, s, tq, pose="cheer" if k == 0 else "stand", mood="fear", walk=True, flip=k == 0, seed=k)
        else:
            pc.cam(ctx, 540, 1150, lerp(1.12, 1.0, ease(u / 0.9)), k=0.2)
            city(ctx, tq)
            aw.smoke(ctx, tq, 860, 1150, 120, -520, n=14, r=80, col="#2A1E24", a=0.7, fire=True)
            shell(ctx, 1150, 420, 700, 1100, (tq * 0.9) % 1)
            man(ctx, "or_uncle", 170, 1760, 0.88, tq, mood="fear", seed=1, shiver=0.6)
            man(ctx, "or_worker", 910, 1760, 0.92, tq, mood="fear", flip=True, seed=2, shiver=0.6)
            saree(ctx, 390, 1800, 0.92, tq, sari="yellow", seed=3, mood="fear")
            man(ctx, "or_nurse", 700, 1810, 0.94, tq, mood="fear", seed=4, shiver=0.6)
            man(ctx, "or_kid", 550, 1840, 0.56, tq, mood="fear", seed=5, shiver=0.8)
            bag(ctx, 230, 1850, 1.3)
            bag(ctx, 850, 1860, 1.2, "#2E5A7A")
            pc.tear_in(ctx, u, col="#4A1E2E")
        ctx.restore()
        pc.bits(ctx, tq, n=24, seed=5, cols=("#FFB44A", "#FF7A2A", "#8A7A74"), fall=130, drift=50, size=(4, 11))
        if u < 0:
            pc.label(ctx, 540, 330, ["YEMEN,", "2015"], t + 0.3, red=("YEMEN,",), size=120, seed=1)
        else:
            pc.label(ctx, 540, 330, ["HAZAARON", "BHARATIYA", "PHANSE"], u, red=("PHANSE",), size=80, seed=2)


class April(Shot):
    """The Arabian Sea in paper: YEMEN pinned, INDIA pinned; the leaf APRIL 2015."""
    EV = (("0", 0.1, "thud"), ("0", 0.5, "tick"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(tq / d)), k=0.2)
        sea_map(ctx, tq)
        ax, ay = geo(45.0, 12.8)
        mx, my = geo(72.9, 19.0)
        pin(ctx, ax, ay, tq, u=tq - 0.2)
        pc.paper_label(ctx, ax + 40, ay - 110, ["YEMEN"], size=72, bg=hexc("#FFF6DC"), red=("YEMEN",), seed=3)
        pin(ctx, mx, my, tq, col="#1E6A3A", u=tq - 0.45)
        pc.paper_label(ctx, mx - 30, my - 120, ["BHARAT"], size=66, bg=hexc("#FFF6DC"), seed=4)
        polyline(ctx, [(mx, my), (700, 1290), (480, 1390), (ax, ay)], clamp((tq - 0.6) / 0.9), "#FFFFFF", 10, dash=[26, 18])
        ctx.restore()
        pc.cutout(ctx, lambda: calendar(ctx, 540, lerp(100, 480, ease(tq / 0.35)), 1.25, "APR", "2015", year="YEMEN SANKAT", red=True), edge=5)


class Bheje(Shot):
    """JAHAAZ: two warships cut the waves; VIMAAN: jets overhead; the captain points the way."""
    CUES = {"v": ("VIMAAN", 0.5)}
    EV = (("0", 0.0, "whoosh"), ("v", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["v"]
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(tq / d)), k=0.2)
        sea(ctx, tq)
        if u > -0.1:
            q = clamp((u + 0.1) / 1.6)
            pc.cutout(ctx, lambda: airliner(ctx, lerp(-300, 760, ease(q)), 800 - 120 * q, 0.72, ang=-0.10), edge=6)
            pc.cutout(ctx, lambda: airliner(ctx, lerp(-600, 330, ease(q)), 1000 - 90 * q, 0.5, ang=-0.10, grey=True), edge=5)
        waves(ctx, tq, 1180, n=1)
        go = 110 * clamp(tq / d)
        pc.cutout(ctx, lambda: warship(ctx, 700 + go, 1260, 0.62, tq + 1, num="F43"), edge=5)
        waves(ctx, tq, 1290, n=1, seed=1)
        pc.cutout(ctx, lambda: warship(ctx, 440 + go, 1500, 1.05, tq), edge=6)
        for k in range(6):                                                     # bow wave
            fg.soft(ctx, 950 + go - 60 * k, 1510 + 8 * math.sin(tq * 9 + k), 90, 34, (1, 1, 1), 0.75)
        waves(ctx, tq, 1550, n=3, step=130)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["NAUSENA", "KE", "JAHAAZ"], t - 0.1, red=("NAUSENA",), size=96, seed=5)
        else:
            pc.label(ctx, 540, 330, ["AUR", "VIMAAN!"], u, red=("VIMAAN!",), size=112, seed=6)


class Adan(Shot):
    """Aden: the port burns, shells raise columns of water around INS Mumbai; NAHI: a red stop bar on the quay."""
    CUES = {"i": ("INS", 0.45)}
    EV = (("0", 0.1, "boom"), ("0", 0.9, "boom"), ("i", 0.0, "thud"), ("i", 0.9, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["i"]
        sx, sy = pc.shake(tq, 0.1 if tq < 0.9 else 0.9, amp=14, decay=4)
        ctx.save()
        ctx.translate(sx, sy)
        z = ease(u / 0.8)
        pc.cam(ctx, lerp(440, 600, z), 1200, lerp(1.08, 1.0, z), k=0.4)
        sea(ctx, tq, storm=1.0)
        quay(ctx, tq)
        aw.smoke(ctx, tq, 60, 1040, 60, -560, n=14, r=80, col="#241820", a=0.8, fire=True)
        aw.smoke(ctx, tq, 260, 1080, 40, -420, n=10, r=60, col="#241820", a=0.7, fire=True)
        for k in range(3):
            shell(ctx, 1100, 420 + 60 * k, 60 + 180 * k, 1080, (tq * 0.9 + 0.33 * k) % 1)
        waves(ctx, tq, 1290, storm=1.0, n=1)
        splash(ctx, 380, 1370, (tq * 0.8) % 1, 1.0)
        splash(ctx, 960, 1380, (tq * 0.8 + 0.5) % 1, 0.8)
        pc.cutout(ctx, lambda: warship(ctx, lerp(760, 690, clamp(tq / 1.2)), 1560, 0.96, tq, flip=True), edge=6)
        text(ctx, "INS MUMBAI", 690, 1538, 50, (1, 1, 1), font=CAPTION_FONT, bold=False)
        waves(ctx, tq, 1600, storm=1.0, n=3, step=120)
        splash(ctx, 200, 1700, (tq * 0.8 + 0.25) % 1, 1.2)
        if u > 0.35:                                                           # stop bar over the quay
            q = ease((u - 0.35) / 0.25)
            for a, bb in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
                for wd, c in ((52, "#FFF8EA"), (34, "#E0201E")):
                    line(ctx, [(250 + 90 * a[0], 1235 + 90 * a[1]), (250 + 90 * lerp(a[0], bb[0], q), 1235 + 90 * lerp(a[1], bb[1], q))], hexc(c), wd)
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["ADEN", "PAR", "GOLABAARI"], t - 0.1, red=("GOLABAARI",), size=88, seed=7)
        else:
            pc.label(ctx, 540, 330, ["KINAARA", "BAND!"], u, red=("BAND!",), size=112, seed=8)


class Naav(Shot):
    """Three crowded boats ride out over the swell to the grey side of the ship; a sailor reaches down."""
    CUES = {"c": ("CHHOTI", 0.3)}
    EV = (("0", 0.0, "whoosh"), ("c", 0.0, "whoosh"))

    def paint(self, ctx, t, tq, d, b):
        q = clamp(tq / d)
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.07, q), k=0.2)
        sea(ctx, tq, storm=0.55)
        waves(ctx, tq, 1130, storm=0.5, n=1)
        dinghy(ctx, 160 + 130 * q, 1190, 0.52, tq, ("or_uncle", "sari_pink", "or_worker"), seed=2)
        waves(ctx, tq, 1225, storm=0.45, n=1, seed=3)
        paper_poly(ctx, [(760, 2300), (700, 1060), (1500, 1040), (1500, 2300)], "#A4B0BC", shadow=0.45, down=False)     # ship's side
        paper_poly(ctx, [(690, 1060), (690, 1020), (1500, 1000), (1500, 1040)], "#66747F", shadow=0.3, down=False)
        for k in range(5):
            line(ctx, [(720 + 90 * k, 1020), (720 + 90 * k, 900)], hexc("#EEF2F6"), 8)
        line(ctx, [(690, 900), (1500, 890)], hexc("#EEF2F6"), 8)
        for k in range(9):                                                     # rope ladder
            line(ctx, [(770, 1090 + 70 * k), (860, 1090 + 70 * k)], hexc("#F2D8A0"), 11)
        for x in (772, 858):
            line(ctx, [(x, 1050), (x, 1680)], hexc("#C89A50"), 8)
        p = fg.WHO["or_sailor"]

        def reach():
            fg.sleeve(ctx, p, (-88, -676), (-190, -610), (-250, -500 + 14 * math.sin(tq * 5)), "open", 1)
            fg.sleeve(ctx, p, (88, -676), (118, -560), (106, -446), "fist", 1)
        ctx.save()
        ctx.rectangle(400, 200, 900, 830)
        ctx.clip()
        piece(ctx, lambda: person(ctx, 850, 1290, 0.80, tq, "or_sailor", pose="none", mood="speak", arms=reach), 850, 1290, tq, s=0.80, seed=4)
        man(ctx, "or_captain", 1010, 1290, 0.74, tq, pose="point", mood="firm", flip=True, seed=5)
        ctx.restore()
        waves(ctx, tq, 1440, storm=0.4, n=1)
        dinghy(ctx, lerp(200, 420, ease(q)), 1590, 1.0, tq, ("or_nurse", "or_kid", "sari_yellow", "or_worker"), seed=1)
        waves(ctx, tq, 1680, storm=0.4, n=2, step=120)
        ctx.restore()
        pc.label(ctx, 540, 330, ["CHHOTI", "NAAVEIN,", "BADA", "KAAM"], t - 0.1, red=("CHHOTI", "NAAVEIN,"), size=80, seed=9)


class Sana(Shot):
    """The jet lifts off past the tower houses; the counter runs to 18; the pilot salutes."""
    EV = (("0", 0.0, "whoosh"), ("0", 1.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        q = clamp(tq / d)
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, q), k=0.2)
        airport(ctx, tq)
        up = ease((q - 0.25) / 0.75)
        pc.cutout(ctx, lambda: airliner(ctx, lerp(330, 720, q), lerp(1480, 860, up), 0.98, ang=-0.20 * clamp(q * 3 - 0.4)), edge=6)
        man(ctx, "or_pilot", 190, 1860, 0.80, tq, pose="salute", mood="smile", seed=3)
        man(ctx, "or_uncle", 860, 1870, 0.72, tq, pose="cheer", mood="smile", flip=True, seed=4)
        ctx.restore()
        n = int(lerp(1, 18, clamp(tq / 1.0)))
        pc.label(ctx, 540, 330, [str(n), "UDAANEIN"], t - 0.05, red=(str(n),), size=122, seed=10)


class Kul(Shot):
    """On deck: the crowd safe under the tricolour, the counter to 5,600."""
    EV = (("0", 0.0, "whoosh"), ("0", 1.1, "boom"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.10, 1.0, ease(tq / 1.2)), k=0.2)
        deck(ctx, tq)
        flag(ctx, 90, 1330, 1.7, tq)
        for k, (w, x, y, s) in enumerate((("or_sailor", 960, 1560, 0.70), ("or_worker", 170, 1590, 0.70), ("or_uncle", 390, 1570, 0.66), ("or_captain", 760, 1600, 0.76))):
            man(ctx, w, x, y, s, tq, pose="salute" if w == "or_captain" else "cheer", mood="smile", seed=k)
        saree(ctx, 290, 1830, 0.86, tq, sari="yellow", seed=3, mood="smile", pose="cheer")
        man(ctx, "or_nurse", 780, 1850, 0.90, tq, pose="cheer", mood="smile", seed=6)
        man(ctx, "or_kid", 540, 1870, 0.62, tq, pose="cheer", mood="smile", seed=7)
        ctx.restore()
        petals(ctx, tq, n=20)
        n = int(5600 * ease(tq / 1.1) / 100) * 100
        pc.label(ctx, 540, 330, [f"{n:,}", "LOG", "SURAKSHIT"], t - 0.05, red=(f"{n:,}",), size=92, seed=11)


class Videshi(Shot):
    """A paper globe turns; people of other lands around it, each with a coloured pennant."""
    EV = (("0", 0.0, "whoosh"), ("0", 0.6, "tick"), ("0", 1.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(tq / d)), k=0.2)
        pc.paper_sky(ctx, ("#3A2A6A", "#5E4A9A", "#8E7AC4", "#C8B4E4"), seed=781, top=120, span=1100)
        gx, gy, gr = 540, 900, 310
        glow(ctx, gx, gy, 520, hexc("#FFF2D0"), 0.5)
        pc.disc(ctx, gx, gy, gr, "#4A9CC8")
        ctx.save()
        ctx.new_path()
        ctx.arc(gx, gy, gr - 3, 0, math.tau)
        ctx.clip()
        for k in range(8):                                                     # lands sliding over the globe
            x = gx - 700 + (k * 210 + tq * 130) % 1400
            y = gy - 180 + 130 * (k % 4)
            r = random.Random(790 + k)
            pts = [(x + r.uniform(70, 125) * math.cos(a * math.tau / 11), y + r.uniform(50, 90) * math.sin(a * math.tau / 11)) for a in range(11)]
            paper_poly(ctx, pts, ("#8AC05A", "#E8B84A", "#6AA84A", "#F0955A")[k % 4], shadow=0.2, down=False)
        ctx.restore()
        pc.torn_layer(ctx, 1420, "#6A4E9E", seed=782, amp=10, jag=4, shadow=0.3)
        pc.torn_layer(ctx, 1740, "#4E3880", seed=783, amp=10, jag=5, shadow=0.32)
        for k in range(16):                                                    # bunting
            x = -20 + 75 * k
            y = 560 + 60 * math.sin(k / 15 * math.pi)
            w = 8 * math.sin(tq * 6 + k)
            paper_poly(ctx, [(x, y), (x + 60, y + 4), (x + 30 + w, y + 74)], ("#F2503A", "#FFD23A", "#3AB07A", "#3A8AE0", "#FFFFFF")[k % 5], shadow=0.15, edge=False, down=False)
        for k, (w, x, y, s) in enumerate((("or_vid1", 210, 1790, 0.92), ("or_vid2", 870, 1790, 0.92), ("or_vid3", 540, 1850, 0.96))):
            man(ctx, w, x, y, s, tq, pose="cheer" if k != 1 else "stand", mood="smile", seed=k, enter=0.05 + 0.15 * k, side=-1 if x < 540 else 1)
        ctx.restore()
        n = int(960 * ease(tq / 0.9) / 10) * 10
        pc.label(ctx, 540, 330, [str(n), "VIDESHI", "BHI"], t - 0.05, red=(str(n),), size=108, seed=12)


class Madad(Shot):
    """Letters fly in from every side and land on India's desk; the officer nods."""
    EV = (("0", 0.0, "whoosh"), ("0", 0.5, "tick"), ("0", 0.9, "tick"), ("0", 1.3, "tick"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.06, clamp(tq / d)), k=0.2)
        ctx.set_source_rgb(*hexc("#2E5A5A"))
        ctx.paint()
        for k in range(8):
            paper_poly(ctx, [(-100 + 160 * k, 480), (40 + 160 * k, 480), (40 + 160 * k, 1500), (-100 + 160 * k, 1500)], ("#37696A", "#316061")[k % 2], shadow=0.0, edge=False, down=False)
        paper_poly(ctx, [(330, 1150), (330, 640), (750, 640), (750, 1150)], "#EBD29A", shadow=0.35, down=False)
        flag(ctx, 372, 1130, 1.12, tq)
        man(ctx, "or_captain", 540, 1880, 0.98, tq, pose="show", mood="firm", seed=2)
        paper_poly(ctx, [(-300, 1600), (1400, 1600), (1400, 1680), (-300, 1680)], "#8A5A34", shadow=0.45, down=False)
        paper_poly(ctx, [(-300, 1680), (1400, 1680), (1400, 2300), (-300, 2300)], "#6A4224", shadow=0.0, edge=False, down=False)
        for k in range(10):
            q = clamp((tq - 0.14 * k) / 0.6)
            if q <= 0:
                continue
            sx, sy = ((-160, 700 + 90 * k) if k % 2 else (1240, 620 + 80 * k))
            ex, ey = 150 + 87 * k, 1590 - 22 * (k % 3)
            e = ease(q)
            c = ("#3A8AE0", "#F2503A", "#3AB07A", "#FFD23A", "#A86AD8")[k % 5]

            def env(c=c):
                line(ctx, [(-72, -44), (0, 14), (72, -44)], hexc("#B8A888"), 6)
                circle(ctx, 0, 12, 15, hexc(c))
            paper_card(ctx, lerp(sx, ex, e), lerp(sy, ey, e) - 260 * math.sin(math.pi * e), 150, 96, "#FFF8EA", rot=(1 - e) * (3 if k % 2 else -3) + 0.12 * ((k % 3) - 1), body=env)
        ctx.restore()
        pc.label(ctx, 540, 330, ["BHARAT,", "MADAD", "KARO!"], t - 0.1, red=("BHARAT,",), size=92, seed=13)


class End(Shot):
    """The pier at home: families off the ship; OPERATION RAAHAT; IS OPERATION: the card."""
    CUES = {"i": ("IS OPERATION", 0.45)}
    EV = (("0", 0.0, "boom"), ("i", 0.0, "whoosh"), ("i", 0.7, "tick"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["i"]
        ctx.save()
        pc.cam(ctx, 540, 1250, lerp(1.0, 1.05, clamp(tq / d)), k=0.1)
        pier(ctx, tq)
        man(ctx, "or_sailor", 120, 1720, 0.76, tq, pose="salute", mood="smile", seed=2)
        man(ctx, "or_captain", 960, 1740, 0.80, tq, pose="salute", mood="smile", flip=True, seed=3)
        saree(ctx, 330, 1840, 0.84, tq, sari="yellow", seed=3, mood="smile")
        man(ctx, "or_nurse", 740, 1850, 0.86, tq, pose="cheer", mood="smile", seed=4)
        man(ctx, "or_kid", 540, 1870, 0.62, tq, pose="cheer", mood="smile", seed=5)
        bag(ctx, 210, 1880, 1.1)
        ctx.restore()
        petals(ctx, tq)
        if u < 0:
            pc.label(ctx, 540, 330, ["OPERATION", "RAAHAT"], t - 0.1, red=("RAAHAT",), size=112, seed=14)
        else:
            ending(__name__, ctx, t, ("RAAHAT KE LIYE", "EK SHABD?"), at=b["i"], suggestions=("GARV", "SALAAM", "JAI HIND"))


SCENES = [Hook(), April(), Bheje(), Adan(), Naav(), Sana(), Kul(), Videshi(), Madad(), End()]
SCENE_CLASSES = {s["key"]: type(o) for s, o in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Operation Raahat: Yemen Se 5,600 Log Kaise Nikaale? #shorts",
        "Yemen 2015: INS Mumbai Kinaare Kyun Nahi Laga? #shorts",
        "Operation Raahat 2015: 960 Videshi Bhi Bachaaye #shorts",
    ],
    "thumb_text": "5,600 LOG BACHAAYE",
    "queries": ["operation raahat", "operation raahat yemen", "ins mumbai yemen 2015"],
    "description": (
        "Operation Raahat: April 2015 mein Yemen se 5,600 log surakshit nikaale gaye.\n"
        "Yemen mein gole baras rahe the aur hazaaron Bharatiya phanse the. Bharat ne Nausena ke jahaaz aur vimaan bheje. Aden mein "
        "golabaari itni thi ki INS Mumbai kinaare nahi lag saka, isliye logon ko chhoti naavon mein jahaaz tak laaya gaya. Sana'a "
        "se 18 khaas udaanein bhari gayin. Nikaale gaye logon mein 960 doosre deshon ke the, aur kai deshon ne Bharat se madad "
        "maangi thi.\n\n"
        "Source: Operation Raahat (Wikipedia).\n\n"
        "Is operation ke liye ek shabd comment mein likhiye."
    ),
    "tags": ["operation raahat", "yemen evacuation 2015", "ins mumbai", "indian navy", "yemen 2015", "air india evacuation", "aden",
             "indian navy rescue", "sanaa", "ऑपरेशन राहत", "reality shift"],
    "hashtags": ["#Shorts", "#OperationRaahat", "#IndianNavy"],
    "pinned_comment": "5,600 log, jinmein 960 doosre deshon ke. Is operation ke baare mein pehle pata tha: haan ya nahi? Ek shabd bhi likhiye.",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.0, k=0.0)
    sea(ctx, 0.5, storm=1.0)
    quay(ctx, 0.5)
    aw.smoke(ctx, 0.5, 100, 1040, 60, -520, n=14, r=80, col="#241820", a=0.8, fire=True)
    waves(ctx, 0.5, 1290, storm=0.8, n=1)
    pc.cutout(ctx, lambda: warship(ctx, 640, 1440, 1.0, 0.5, flip=True), edge=6)
    waves(ctx, 0.5, 1490, storm=0.6, n=1)
    dinghy(ctx, 500, 1700, 1.25, 0.5, ("or_nurse", "or_kid", "sari_yellow", "or_worker"), seed=1)
    waves(ctx, 0.5, 1790, storm=0.6, n=1)
    ctx.restore()
    headline(ctx, (("5,600 LOG", 205, 190, "#FFFFFF"), ("YEMEN SE GHAR!", 395, 170, "#FFD23A")))
    pc.grain(ctx)


def main() -> None:
    run("operation_raahat_2015")


if __name__ == "__main__":
    main()
