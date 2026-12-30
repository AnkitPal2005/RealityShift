"""Reality Shift Short - "Jaswantgarh: Ek Sipahi Ke Naam Par Chauki" (Rifleman Jaswant Singh Rawat, Nuranang 1962). PAPER CUT-OUT, 8 scenes.

  1. chauki - The post that carries his name, prayer flags, snow
  2. aag    - 17 NOV 1962: a Chinese machine gun rakes the post
  3. teen   - Three men step forward, named one by one
  4. cheen  - They crawl up and take the gun
  5. mvc    - He falls; the Maha Vir Chakra
  6. katha  - Fireside legend of 72 hours; stamped: no firm proof
  7. sach   - Dawn at the Nuranang falls: the gun is silent; the truth is enough
  8. end    - Had you heard the name?

Facts: see SOURCES. The 72-hour story is told as a legend, not as history.
"""

from core import delivery
from shorts.jan27_kit import *  # noqa: F401,F403
from shorts.haifa_1918 import maxim, rocks
from shorts.walong_1962 import calendar, peaks, pine, sangar

TOPIC = "JASWANT SINGH RAWAT JASWANTGARH NURANANG 1962 MACHINE GUN"
OUTPUTS = {"edge": "jaswantgarh_1962_short.mp4", "files": "jaswantgarh_1962_short.mp4"}
LEGO = {"header": "paper_tag", "caption": "none", "transition": "paper_fold", "palette": "glacier", "ending": "paperpoll"}
FULL_BLEED = True

CLEAN_PUNCTUATION = False
MAX_GAP = 0.40
TAIL_PAD = 0.24
END_HOLD = 1.8
TRIM = {"thresh": 0.006, "keep": 0.08, "keep_tail": 0.15}
MUSIC_BPM = 80
MUSIC_STYLE = "ambient"
MUSIC_VOLUME = 0.12
EDGE_VOICE = "hi-IN-MadhurNeural"
EDGE_RATE = "+10%"
EDGE_PITCH = "+0Hz"
KIKI_TEMPO = {"narrator": 1.0}
KIKI_PAUSE_MS = 150
MAX_SECONDS = 40.0

SOURCES = [
    "Wikipedia, 'Jaswant Singh Rawat': 4 Garhwal Rifles, Battle of Nuranang, 17 November 1962; with Trilok Singh Negi and Gopal Singh "
    "Gusain he went for a Chinese medium machine gun and it was captured; Maha Vir Chakra; the post is named Jaswantgarh.",
    "Arunachal Times, 22 December 2019, on Jaswantgarh: the story of holding out alone for 72 hours is a legend without firm record; "
    "4 Garhwal Rifles received the battle honour Nuranang.",
]

SPEC = [
    spec("chauki", "The post that carries his name, prayer flags, snow",
         [("अरुणाचल में एक चौकी है,", "ARUNACHAL MEIN EK CHAUKI HAI,"),
          ("जिसका नाम एक सिपाही के नाम पर है।", "JISKA NAAM EK SIPAHI KE NAAM PAR HAI."),
          ("जसवंतगढ़।", "JASWANTGARH.")], "hook", GOLD),
    spec("aag", "17 November 1962: a Chinese machine gun rakes the post",
         [("सत्रह नवंबर, उन्नीस सौ बासठ।", "SATRAH NOVEMBER, UNNEES SAU BAASATH."),
          ("चीनी मशीन गन, हमारे मोर्चे पर आग बरसा रही थी।", "CHEENI MACHINE GUN, HAMARE MORCHE PAR AAG BARSA RAHI THI.")], "build", RED),
    spec("teen", "Three men step forward, named one by one",
         [("तीन जवान आगे बढ़े।", "TEEN JAWAN AAGE BADHE."),
          ("जसवंत सिंह रावत,", "JASWANT SINGH RAWAT,"),
          ("त्रिलोक सिंह नेगी,", "TRILOK SINGH NEGI,"),
          ("और गोपाल सिंह गुसाईं।", "AUR GOPAL SINGH GUSAIN.")], "tell", SAFFRON),
    spec("cheen", "They crawl up and take the gun",
         [("वे मशीन गन तक पहुंचे।", "WE MACHINE GUN TAK PAHUNCHE."),
          ("और उसे, छीन लिया।", "AUR USE, CHHEEN LIYA.")], "punch", GREEN),
    spec("mvc", "He falls; the Maha Vir Chakra",
         [("जसवंत सिंह शहीद हुए।", "JASWANT SINGH SHAHEED HUE."),
          ("उन्हें महावीर चक्र मिला।", "UNHE MAHAVIR CHAKRA MILA.")], "low", GOLD),
    spec("katha", "Fireside legend of 72 hours; stamped: no firm proof",
         [("लोककथा कहती है, वे बहत्तर घंटे अकेले लड़े।", "LOKKATHA KEHTI HAI, WE BAHATTAR GHANTE AKELE LADE."),
          ("इसका पक्का सबूत नहीं है।", "ISKA PAKKA SABOOT NAHI HAI.")], "tell", SKY),
    spec("sach", "Dawn at the Nuranang falls: the gun is silent; the truth is enough",
         [("पर यह पक्का है, कि वह मशीन गन चुप हो गई।", "PAR YE PAKKA HAI, KI WO MACHINE GUN CHUP HO GAYI."),
          ("सच भी, किसी कहानी से छोटा नहीं था।", "SACH BHI, KISI KAHAANI SE CHHOTA NAHI THA.")], "tell", GOLD),
    spec("end", "Had you heard the name?",
         [("क्या आपने पहले, जसवंतगढ़ का नाम सुना था?", "KYA AAPNE PEHLE, JASWANTGARH KA NAAM SUNA THA?")], "ask", GOLD),
]

DELIVERY = delivery.build(SPEC)
BREATHS = False
ROOM = 0
SCRIPT = [(s["key"], [chunk for _, chunks, *_ in s["vo"] for chunk in chunks]) for s in SPEC]
NARRATION = {key: " ".join(hi for hi, _ in chunks) for key, chunks in SCRIPT}
HOT = {"JASWANTGARH": GOLD, "JASWANT": SAFFRON}

# ============================================================ cast
WOOLEN = (hexc("#9CA070"), hexc("#686C44"), hexc("#2E301C"))
fg.WHO.setdefault("jg_jaswant", {"skin": fg.FAIR, "cloth": WOOLEN, "hat": "helmet", "hatc": fg.OLIVE, "tache": "#2A2018", "hair": "#17131C", "age": 0.0,
                                 "iris": "#4A3018"})
fg.WHO.setdefault("jg_trilok", {"skin": fg.DEEP, "cloth": WOOLEN, "hat": "helmet", "hatc": WOOLEN, "tache": "#17131C", "hair": "#17131C", "age": 0.4, "iris": "#3A2414"})
fg.WHO.setdefault("jg_gopal", {"skin": fg.TAN, "cloth": WOOLEN, "hat": "helmet", "hatc": fg.KHAKI, "hair": "#17131C", "age": 0.1, "iris": "#3A2414"})
fg.WHO.setdefault("jg_foe", {"skin": fg.FAIR, "cloth": fg.PARKA_K, "hat": "hood", "hatc": fg.PARKA_K, "hair": "#17131C", "age": 0.2, "iris": "#3A2414", "glove": fg.GLOVE})
CHUBA = (hexc("#B8504A"), hexc("#7E2A2A"), hexc("#360E10"))
fg.WHO.setdefault("jg_baba", {"skin": fg.TAN, "cloth": CHUBA, "hat": "hair", "tache": "#E8E4DC", "beard": "#E8E4DC", "hair": "#E8E4DC", "age": 1.0, "iris": "#3A2414", "medals": 0})
fg.WHO.setdefault("jg_child", {"skin": fg.FAIR, "cloth": (hexc("#6A8AC0"), hexc("#3A5A90"), hexc("#162A4A")), "hat": "hair", "hair": "#17131C", "age": 0.0, "iris": "#3A2414",
                               "medals": 0})
MUFF = {"jg_jaswant": "#C8402E", "jg_trilok": "#3E7A5A", "jg_gopal": "#D89A3A"}


def scarf(ctx, col):
    """A wool muffler: the three men stay easy to tell apart."""
    c = hexc(col)
    form(ctx, [(-58, -716), (0, -694), (58, -716), (62, -678), (0, -652), (-62, -678)], mix(c, (1, 1, 1), 0.25), mix(c, (0, 0, 0), 0.45), (0, -716), (0, -652), k=0.18, w=1.6)
    form(ctx, [(16, -672), (48, -676), (56, -570), (22, -566)], mix(c, (1, 1, 1), 0.2), mix(c, (0, 0, 0), 0.4), (0, -676), (0, -566), k=0.06, w=1.4)
    for k in range(4):
        line(ctx, [(26 + 8 * k, -568), (26 + 8 * k, -550)], c, 4)


def hero(ctx, who, x, y, s, tq, pose="guard", mood="firm", gun=None, fire=0.0, lean=0.0, **kw):
    arms = (lambda: aim_arms(ctx, fg.WHO[who], gun, recoil=fire)) if gun else kw.pop("arms", None)
    ent, side, seed = kw.pop("enter", None), kw.pop("side", -1), kw.pop("seed", 0)
    flip = kw.pop("flip", False)

    def fn():
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(lean)
        person(ctx, 0, 0, s, tq + seed, who, pose="none" if arms else pose, mood=mood, arms=arms, front=lambda: scarf(ctx, MUFF[who]), flip=flip, **kw)
        ctx.restore()
    piece(ctx, fn, x, y, tq, s=s, w=560 if not lean else 1000, h=1100, enter=ent, side=side, seed=seed, low=260 if lean else 70)


def crawler(ctx, who, x, y, s, tq, seed=0, mood="firm"):
    """Crawling along +x: seen from the shoulders, elbows working, legs trailing low behind."""
    p = fg.WHO[who]
    u = math.sin(tq * 7 + seed)

    def fn():
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(s, s)
        for d in (1, -1):                                                      # legs
            k = 40 * u * d
            fg.tube(ctx, [(-150, -110), (-330 + k, -70 - 26 * d), (-500 + k * 0.5, -44)], [58, 42, 28], p["cloth"], layers=8)
            form(ctx, [(-560 + k * 0.5, -70), (-490 + k * 0.5, -76), (-484 + k * 0.5, -16), (-566 + k * 0.5, -12)], hexc("#4A3A30"), hexc("#0E0A08"), (0, -76), (0, -12), k=0.1, w=1.4)
        form(ctx, [(-190, -170), (-40, -222), (110, -240), (150, -150), (100, -50), (-60, -34), (-190, -50)], p["cloth"][0], p["cloth"][2], (0, -240), (0, -30), k=0.17, w=1.8)
        line(ctx, [(-30, -220), (-10, -44)], hexc("#5A3A1E"), 20)
        fg.rifle(ctx, 250, -74 + 8 * u, -0.05, 0.95)
        fg.sleeve(ctx, p, (90, -190), (190 + 40 * u, -40), (270 + 40 * u, -84), "fist", 1)
        fg.sleeve(ctx, p, (40, -170), (90 - 40 * u, -30), (190 - 40 * u, -66), "fist", -1)
        ctx.save()
        ctx.translate(170, 480 + 6 * u)
        ctx.scale(0.98, 0.98)
        scarf(ctx, MUFF[who])
        ctx.translate(0, -792)
        ctx.scale(1.08, 1.08)
        fg.face(ctx, tq + seed, who, mood)
        ctx.restore()
        ctx.restore()
    piece(ctx, fn, x, y, tq, s=s, w=700, h=520, seed=seed)


# ============================================================ props
def snow(ctx, tq, n=46, wind=70, seed=6):
    pc.bits(ctx, tq, n=n, seed=seed, cols=("#FFFFFF", "#E4EEF8"), fall=230, drift=wind, size=(4, 10), a=0.95)


def prayer_flags(ctx, x0, y0, x1, y1, tq, sag=90):
    cols = ("#3A7AC8", "#FFFFFF", "#D8342A", "#3E9A4E", "#F2C230")
    pts = [(lerp(x0, x1, k / 14), lerp(y0, y1, k / 14) + sag * 4 * (k / 14) * (1 - k / 14)) for k in range(15)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    stroke(ctx, hexc("#4A3A2A"), 4)
    for k in range(14):
        (x, y), (x2, y2) = pts[k], pts[k + 1]
        w = 8 * math.sin(tq * 6 + k)
        paper_poly(ctx, [(x + 4, y), (x2 - 4, y2), (x2 - 6 + w, y2 + 58), (x + 6 + w, y + 58)], cols[k % 5], shadow=0.15, edge=False, down=False)


def mvc_medal(ctx, x, y, s=1.0, shine=0.0):
    """Maha Vir Chakra: silver five-pointed star with a domed gilt centre; ribbon half white, half orange."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for x0, c in ((-70, "#FFFFFF"), (0, "#F08A1E")):
        rrect(ctx, x0, -340, 70, 200, 2)
        rgba(ctx, hexc(c))
        ctx.fill()
    circle(ctx, 0, 0, 160, hexc("#6A727C"))
    g = cairo.RadialGradient(-50, -60, 10, 0, 0, 160)
    g.add_color_stop_rgb(0, *hexc("#FFFFFF"))
    g.add_color_stop_rgb(1, *hexc("#8E98A4"))
    ctx.set_source(g)
    ctx.new_path()
    ctx.arc(0, 0, 150, 0, math.tau)
    ctx.fill()
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = 138 if k % 2 == 0 else 62
        (ctx.line_to if k else ctx.move_to)(r * math.cos(a), r * math.sin(a))
    ctx.close_path()
    rgba(ctx, hexc("#C2CAD4"))
    ctx.fill_preserve()
    stroke(ctx, hexc("#6A727C"), 4)
    circle(ctx, 0, 0, 44, hexc("#A8741E"))
    circle(ctx, 0, 0, 34, hexc("#F2C24A"))
    if shine > 0:
        glow(ctx, -50, -70, 150, (1, 1, 1), 0.6 * shine)
    ctx.restore()


# ============================================================ paper worlds
def pass_post(ctx, tq):
    """Jaswantgarh today: snow peaks, a stone memorial hut with its name board, prayer flags."""
    pc.paper_sky(ctx, ("#3E82C0", "#78B2DA", "#B8DAEC", "#EEF6FA"), seed=511, top=120, span=900)
    pc.disc(ctx, 200, 620, 74, "#FFF4C4")
    peaks(ctx, 1130, "#88A2C4", 512, n=4, h=(260, 480))
    pc.torn_layer(ctx, 1130, "#5E7E6A", seed=513, amp=18, jag=4, shadow=0.25)
    for k in range(8):
        pine(ctx, -20 + 155 * k, 1230, 200 + 40 * (k % 3), col="#2E5A48", snow=0.6)
    pc.torn_layer(ctx, 1230, "#EEF4FA", seed=514, amp=12, jag=4, shadow=0.28)
    paper_poly(ctx, [(270, 1500), (270, 1170), (810, 1170), (810, 1500)], "#B8A48A", shadow=0.35, down=False)
    r = random.Random(515)
    for k in range(26):
        rrect(ctx, r.uniform(280, 740), r.uniform(1190, 1470), r.uniform(40, 66), 24, 8)
        rgba(ctx, mix(hexc("#A08A70"), hexc("#7E6A54"), r.random()))
        ctx.fill()
    paper_poly(ctx, [(220, 1180), (540, 1010), (860, 1180)], "#B03A2A", shadow=0.35, down=False)
    paper_poly(ctx, [(340, 1118), (540, 1010), (740, 1118), (700, 1128), (540, 1046), (380, 1128)], "#F6FAFE", shadow=0.0, edge=False, down=False)
    rrect(ctx, 480, 1300, 120, 200, 8)
    rgba(ctx, hexc("#4A2A18"))
    ctx.fill()
    glow(ctx, 540, 1400, 130, hexc("#FFC05A"), 0.7)
    paper_poly(ctx, [(320, 1284), (320, 1200), (760, 1200), (760, 1284)], "#1E4A34", shadow=0.3, down=False)
    text(ctx, "JASWANTGARH", 540, 1243, 66, (1, 0.95, 0.8), font=CAPTION_FONT, bold=False)
    prayer_flags(ctx, -30, 900, 540, 1010, tq)
    prayer_flags(ctx, 540, 1010, 1110, 880, tq + 1)
    pc.torn_layer(ctx, 1500, "#DCE8F2", seed=516, amp=10, jag=5, shadow=0.3)
    pc.torn_layer(ctx, 1730, "#C4D4E4", seed=517, amp=10, jag=5, shadow=0.3)


def slope(ctx, tq, dawn=0.0):
    """The Nuranang slope before sunrise: blue ranges, pines, a snow field climbing to the right."""
    cols = tuple(mix(hexc(a), hexc(b), dawn) for a, b in zip(("#141C38", "#24345C", "#3E5684", "#7088AC"), ("#33305E", "#7A4C78", "#D87E6A", "#F8C88A")))
    pc.paper_sky(ctx, cols, seed=521, top=130, span=900)
    peaks(ctx, 1090, mix(hexc("#2E4068"), hexc("#5E4A74"), dawn), 522, n=5, h=(220, 440), snowcol=mix(hexc("#B8CCE8"), hexc("#FFD8C0"), dawn))
    pc.torn_layer(ctx, 1090, mix(hexc("#24365A"), hexc("#4E3E62"), dawn), seed=523, amp=16, jag=4, shadow=0.28)
    for k in range(7):
        pine(ctx, 10 + 175 * k, 1240, 250 + 50 * (k % 3), col="#182A44", snow=0.5)
    pc.torn_layer(ctx, 1230, mix(hexc("#8EA4C6"), hexc("#D8B0B4"), dawn), seed=524, amp=12, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1490, mix(hexc("#A8BCD8"), hexc("#ECC8C0"), dawn), seed=525, amp=14, jag=5, shadow=0.3)
    pc.torn_layer(ctx, 1730, mix(hexc("#C2D2E6"), hexc("#F6DCD0"), dawn), seed=526, amp=12, jag=5, shadow=0.32)


def dusk(ctx, tq):
    pc.paper_sky(ctx, ("#3A2A52", "#7A4466", "#C86A60", "#F6B46A"), seed=531, top=120, span=980)
    pc.disc(ctx, 540, 1010, 150, "#FFE2A0")
    peaks(ctx, 1200, "#5A4468", 532, n=4, h=(180, 380), snowcol="#F2C4B0")
    pc.torn_layer(ctx, 1200, "#8A6E88", seed=533, amp=14, jag=4, shadow=0.3)
    pc.torn_layer(ctx, 1520, "#D8BCC0", seed=534, amp=14, jag=5, shadow=0.3)


def hearth(ctx, tq):
    """A village night: dark huts, stars, a fire in front."""
    pc.paper_sky(ctx, ("#0C1026", "#161E40", "#22305A", "#344674"), seed=541, top=140, span=1100)
    peaks(ctx, 1330, "#1E2A4C", 542, n=4, h=(160, 320), snowcol="#8EA4CC")
    for x, w in ((120, 300), (960, 320)):
        paper_poly(ctx, [(x - w / 2, 1480), (x - w / 2, 1290), (x + w / 2, 1290), (x + w / 2, 1480)], "#4A3428", shadow=0.3, down=False)
        paper_poly(ctx, [(x - w * 0.62, 1300), (x, 1180), (x + w * 0.62, 1300)], "#33241E", shadow=0.3, down=False)
        rrect(ctx, x - 30, 1350, 60, 56, 4)
        rgba(ctx, hexc("#FFC86A"))
        ctx.fill()
    pc.torn_layer(ctx, 1450, "#3A3448", seed=543, amp=10, jag=4, shadow=0.35)
    pc.torn_layer(ctx, 1760, "#28222E", seed=544, amp=8, jag=4, shadow=0.35)


def fire(ctx, x, y, s, tq):
    glow(ctx, x, y - 90 * s, 560 * s, hexc("#FF9A3A"), 0.5 + 0.06 * math.sin(tq * 14))
    for a in (-0.3, 0.3):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(a)
        rrect(ctx, -120 * s, -16 * s, 240 * s, 32 * s, 14 * s)
        rgba(ctx, hexc("#5A3418"))
        ctx.fill()
        ctx.restore()
    for c, k in (("#E8481E", 1.0), ("#FF9A2A", 0.72), ("#FFE27A", 0.42)):
        w = 20 * math.sin(tq * 12 + k * 5) * s
        h = (210 + 20 * math.sin(tq * 9 + k)) * s * k
        paper_poly(ctx, [(x - 90 * s * k, y - 14 * s), (x - 74 * s * k, y - h * 0.5), (x - 26 * s * k + w, y - h * 0.62), (x + w, y - h - 14 * s), (x + 30 * s * k + w, y - h * 0.55),
                         (x + 76 * s * k, y - h * 0.6), (x + 90 * s * k, y - 14 * s)], c, shadow=0.0, edge=k == 1.0, down=False)


def falls(ctx, tq):
    """Nuranang falls at sunrise: a white ribbon down a green cliff into a pool."""
    pc.paper_sky(ctx, ("#4A86B8", "#9AC4D8", "#F2DCB4", "#FFE9B8"), seed=551, top=120, span=900)
    pc.disc(ctx, 830, 640, 90, "#FFF2B8")
    sun_rays(ctx, tq, 830, 640, a=0.25)
    peaks(ctx, 1050, "#8AA0BC", 552, n=4, h=(200, 380))
    paper_poly(ctx, [(-400, 760), (0, 740), (200, 780), (330, 760), (560, 800), (640, 980), (700, 1250), (760, 1500), (-400, 1500)], "#4E7E4A", shadow=0.35, down=False)
    paper_poly(ctx, [(-400, 960), (60, 940), (150, 1100), (180, 1500), (-400, 1500)], "#3A6440", shadow=0.3, down=False)
    paper_poly(ctx, [(560, 960), (640, 1060), (740, 1500), (480, 1500), (520, 1200)], "#5E9052", shadow=0.25, down=False)
    paper_poly(ctx, [(270, 768), (380, 766), (420, 1100), (470, 1500), (190, 1500), (250, 1100)], "#F4FAFE", shadow=0.25, down=False)
    for k in range(16):
        q = (tq * 0.9 + k * 0.137) % 1
        x = 325 + (k % 5 - 2) * lerp(18, 48, q)
        line(ctx, [(x, 780 + 650 * q), (x + (k % 5 - 2) * 4, 850 + 650 * q)], hexc("#A8CCE4"), 8, 0.9)
    pc.torn_layer(ctx, 1470, "#7AB4CC", seed=553, amp=6, jag=3, shadow=0.25)
    for k in range(6):
        fg.soft(ctx, 200 + 60 * k, 1470 + 10 * math.sin(tq * 5 + k), 110, 50, (1, 1, 1), 0.7)
    pc.torn_layer(ctx, 1600, "#8AA85E", seed=554, amp=12, jag=5, shadow=0.3)
    pc.torn_layer(ctx, 1780, "#6A8A48", seed=555, amp=10, jag=5, shadow=0.3)


# ============================================================ scenes
class Chauki(Shot):
    """Frame 0: the post in the snow; NAAM: a sentry salutes, a figure in the light; JASWANTGARH: push in on the board."""
    CUES = {"n": ("JISKA", 0.35), "j": ("JASWANTGARH", 0.8)}
    EV = (("0", 0.0, "whoosh"), ("j", 0.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        v = tq - b["j"]
        z = ease(v / 0.5)
        ctx.save()
        pc.cam(ctx, 540, 1260, lerp(lerp(1.0, 1.06, clamp(tq / b["j"])), 1.42, z), k=0.35, ay=1050)
        pass_post(ctx, tq)
        man(ctx, "guard", 160, 1760, 0.80, tq, pose="salute", mood="firm", seed=2)
        man(ctx, "snow", 920, 1780, 0.82, tq, pose="guard", mood="calm", flip=True, seed=3)
        ctx.restore()
        snow(ctx, tq)
        if tq < b["n"]:
            pc.label(ctx, 540, 330, ["ARUNACHAL", "KI", "CHAUKI"], t + 0.3, red=("ARUNACHAL",), size=88, seed=1)
        elif v < 0:
            pc.label(ctx, 540, 330, ["EK", "SIPAHI", "KE", "NAAM", "PAR"], tq - b["n"], red=("SIPAHI",), size=78, seed=2)
        else:
            pc.pulse(ctx, v / 0.6, col=(1.0, 0.7, 0.2), a=0.35)
            pc.label(ctx, 540, 330, ["JASWANTGARH"], v, red=("JASWANTGARH",), size=116, seed=3)


class Aag(Shot):
    """Calendar 17 NOV 1962; CHEENI: the gun on the crest fires down on the trench."""
    CUES = {"c": ("CHEENI", 0.4)}
    EV = (("0", 0.1, "thud"), ("c", 0.0, "boom"), ("c", 0.6, "boom"), ("c", 1.2, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["c"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / b["c"])), k=0.2)
            slope(ctx, tq)
            for k, (w, x, y, s) in enumerate((("jg_trilok", 250, 1770, 0.80), ("jg_gopal", 830, 1770, 0.80), ("jg_jaswant", 540, 1800, 0.90))):
                hero(ctx, w, x, y, s, tq, seed=k)
            pc.cutout(ctx, lambda: sangar(ctx, 540, 1930, 1200, 300, seed=5), edge=5)
            pc.cutout(ctx, lambda: calendar(ctx, 540, lerp(100, 620, ease(tq / 0.35)), 1.3, "17", "NOV", year="1962", red=True), edge=5)
        else:
            sx, sy = pc.shake(tq, b["c"], amp=16, decay=1.6)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1200, lerp(1.10, 1.0, ease(u / 0.8)), k=0.2)
            slope(ctx, tq)
            paper_poly(ctx, [(420, 1230), (640, 1090), (820, 1060), (1500, 1040)], "#D8E2F2", shadow=0.4)
            foe(ctx, 920, 1290, 0.52, tq, seed=1, who="jg_foe", pose="stand", walk=False, flip=True, col="#1A1E30", rim="#B8CCE8")
            foe(ctx, 1040, 1300, 0.52, tq, seed=2, who="jg_foe", walk=False, flip=True, col="#1A1E30", rim="#B8CCE8")
            pc.cutout(ctx, lambda: maxim(ctx, 800, 1130, 0.72, tq), edge=5)
            f = flick(tq, 11)
            if f > 0.15:
                maxim(ctx, 800, 1130, 0.72, tq, fire=0.5 + 0.5 * f)
            streaks(ctx, tq, 520, 1010, 60, 1640, n=12, spread=300, seed=5)
            for k, (w, x, y, s) in enumerate((("jg_trilok", 130, 1890, 0.74), ("jg_jaswant", 400, 1910, 0.80))):
                hero(ctx, w, x, y, s, tq, seed=k, gun="rifle", fire=0.0, mood="strain")
            pc.cutout(ctx, lambda: sangar(ctx, 260, 1960, 860, 320, seed=5), edge=5)
            for k in range(4):                                                 # snow kicked up on the wall
                q = (tq * 2.3 + k * 0.27) % 1
                fg.soft(ctx, 90 + 170 * k, 1630 - 90 * q, 60 + 60 * q, 40 + 50 * q, (1, 1, 1), 0.8 * (1 - q))
            pc.tear_in(ctx, u, col="#24345C")
        ctx.restore()
        snow(ctx, tq)
        if u >= 0:
            pc.label(ctx, 540, 330, ["MACHINE", "GUN", "KI", "AAG"], u, red=("AAG",), size=92, seed=4)


class Teen(Shot):
    """The three step out of the line; each name lands on its man."""
    CUES = {"j": ("JASWANT", 0.25), "t": ("TRILOK", 0.5), "g": ("GOPAL", 0.75)}
    EV = (("0", 0.0, "whoosh"), ("j", 0.0, "thud"), ("t", 0.0, "thud"), ("g", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        foc = 540 if tq < b["j"] else (540 if tq < b["t"] else (250 if tq < b["g"] else 830))
        z = 1.0 if tq < b["j"] else 1.06
        pc.cam(ctx, lerp(540, foc, 0.25), 1200, z, k=0.2)
        slope(ctx, tq, dawn=0.35)
        now = "j" if tq >= b["j"] else None
        now = "t" if tq >= b["t"] else now
        now = "g" if tq >= b["g"] else now
        for w, x, y, s, k in (("jg_trilok", 230, 1760, 0.92, "t"), ("jg_gopal", 850, 1760, 0.92, "g"), ("jg_jaswant", 540, 1830, 1.06, "j")):
            up = 1.06 if now == k else 1.0
            if now == k:
                glow(ctx, x, y - 560 * s, 420, hexc("#FFE9A8"), 0.6)
            hero(ctx, w, x, y, s * up, tq, seed=ord(k) % 5, walk=tq < b["j"], enter=0.05 if k != "j" else None, side=-1 if x < 540 else 1)
        for k, x, y, nm in (("t", 235, 1560, ("TRILOK", "SINGH", "NEGI")), ("g", 845, 1560, ("GOPAL", "SINGH", "GUSAIN"))):
            if tq >= b[k]:
                pc.paper_label(ctx, x, y, nm[:1], size=62, bg=hexc("#FFF6DC"), red=nm[:1], seed=len(nm[0]))
                pc.paper_label(ctx, x, y + 82, nm[1:], size=42, bg=hexc("#FFF6DC"), seed=len(nm[2]))
        if tq >= b["j"]:
            pc.paper_label(ctx, 540, 1690, ["JASWANT"], size=70, bg=hexc("#FFF6DC"), red=("JASWANT",), seed=7)
            pc.paper_label(ctx, 540, 1780, ["SINGH", "RAWAT"], size=46, bg=hexc("#FFF6DC"), seed=8)
        ctx.restore()
        snow(ctx, tq, n=30)
        pc.label(ctx, 540, 330, ["3", "JAWAN", "AAGE", "BADHE"], t - 0.1, red=("3",), size=90, seed=5)


class Cheen(Shot):
    """They crawl under the fire; CHHEEN: Jaswant swings the captured gun round, the crew flees."""
    CUES = {"c": ("AUR USE", 0.5)}
    EV = (("0", 0.0, "whoosh"), ("c", 0.0, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["c"]
        ctx.save()
        if u < 0:
            pc.cam(ctx, 540, 1250, lerp(1.0, 1.06, clamp(tq / b["c"])), k=0.2)
            slope(ctx, tq, dawn=0.45)
            paper_poly(ctx, [(-400, 1720), (200, 1560), (520, 1420), (760, 1300), (1500, 1220)], "#C8C0D4", shadow=0.35)
            foe(ctx, 990, 1330, 0.6, tq, seed=1, who="jg_foe", pose="stand", walk=False, flip=True, col="#1A1E30", rim="#FFD8C0")
            pc.cutout(ctx, lambda: maxim(ctx, 900, 1290, 0.82, tq), edge=5)
            maxim(ctx, 900, 1290, 0.82, tq, fire=0.6 + 0.4 * flick(tq, 11))
            streaks(ctx, tq, 580, 1140, -200, 1080, n=8, spread=160, seed=5)
            go = 90 * clamp(tq / b["c"])
            crawler(ctx, "jg_gopal", 330 + go * 0.7, 1590, 0.52, tq, seed=3)
            crawler(ctx, "jg_trilok", 230 + go * 0.8, 1720, 0.64, tq, seed=2)
            crawler(ctx, "jg_jaswant", 420 + go, 1870, 0.86, tq, seed=1)
        else:
            sx, sy = pc.shake(tq, b["c"], amp=20)
            ctx.translate(sx, sy)
            pc.cam(ctx, 540, 1200, lerp(1.10, 1.0, ease(u / 0.7)), k=0.2)
            slope(ctx, tq, dawn=0.6)
            for k in range(3):
                foe(ctx, 800 + 100 * k + 130 * u, 1380 + 40 * k, 0.48 + 0.06 * k, tq, seed=k, who="jg_foe", pose="cheer", col="#1A1E30", rim="#FFD8C0")
            p = fg.WHO["jg_jaswant"]

            def arms():
                ctx.save()
                ctx.translate(20, -560)
                ctx.rotate(-0.10)
                ctx.scale(-0.92, 0.92)
                maxim(ctx, 0, 110, 1.0, tq)
                ctx.restore()
                fg.sleeve(ctx, p, (-88, -676), (-190, -560), (-120, -520), "fist", 1)
                fg.sleeve(ctx, p, (88, -676), (190, -600), (170, -500), "fist", -1)
            hero(ctx, "jg_trilok", 180, 1720, 0.82, tq, pose="cheer", mood="strain", seed=2)
            hero(ctx, "jg_gopal", 900, 1740, 0.82, tq, pose="cheer", mood="strain", seed=3)
            hero(ctx, "jg_jaswant", 520, 1860, 1.14, tq, mood="strain", seed=1, arms=arms)
            pc.tear_in(ctx, u, col="#C8C0D4")
        ctx.restore()
        snow(ctx, tq, n=30)
        if u < 0:
            pc.label(ctx, 540, 330, ["RENGTE", "HUE", "PAHUNCHE"], t - 0.1, red=("PAHUNCHE",), size=88, seed=6)
        else:
            pc.pulse(ctx, u / 0.6, col=(1.0, 0.6, 0.1), a=0.4)
            pc.label(ctx, 540, 330, ["GUN", "CHHEEN", "LI!"], u, red=("CHHEEN",), size=116, seed=7)


class Mvc(Shot):
    """Sunset: a rifle planted in the snow with his helmet and red muffler; MAHAVIR: the medal and his salute."""
    CUES = {"m": ("MAHAVIR", 0.5)}
    EV = (("0", 0.0, "whoosh"), ("m", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["m"]
        ctx.save()
        pc.cam(ctx, 540, 1250, lerp(1.0, 1.08, clamp(tq / d)), k=0.2)
        dusk(ctx, tq)
        hx = lerp(540, 330, ease(u / 0.5))

        def cross():
            ctx.save()
            ctx.translate(hx, 1610)
            ctx.scale(1.5, 1.5)
            ctx.save()
            ctx.rotate(math.pi / 2)
            fg.rifle(ctx, -130, 0, 0.0, 1.15)
            ctx.restore()
            form(ctx, [(-34, -300), (34, -300), (40, -270), (-40, -270)], hexc("#E0604A"), hexc("#7A1E14"), (0, -300), (0, -270), k=0.1, w=1.4)
            w = 14 * math.sin(tq * 4)
            form(ctx, [(20, -286), (60 + w, -262), (96 + w, -200), (70 + w, -190), (24, -260)], hexc("#E0604A"), hexc("#7A1E14"), (20, -286), (90, -190), k=0.12, w=1.4)
            form(ctx, [(-92, -306), (-80, -372), (0, -410), (80, -372), (92, -306)], fg.OLIVE[0], fg.OLIVE[2], (0, -410), (0, -306), k=0.18, w=2)
            form(ctx, [(-104, -316), (104, -316), (96, -294), (-96, -294)], fg.OLIVE[1], fg.OLIVE[2], (0, -316), (0, -294), k=0.06, w=1.4)
            ctx.restore()
        pc.cutout(ctx, cross, edge=6)
        paper_poly(ctx, [(hx - 260, 1880), (hx - 170, 1730), (hx - 60, 1660), (hx + 70, 1655), (hx + 190, 1740), (hx + 270, 1880), (hx, 1920)], "#EED8D8", shadow=0.25, down=False)
        if u > -0.02:
            pc.cutout(ctx, lambda: mvc_medal(ctx, 780, lerp(200, 1160, ease(u / 0.45)), 1.15, shine=0.5 + 0.5 * math.sin(tq * 4)), edge=6)
            hero(ctx, "jg_trilok", 760, 1960, 0.66, tq, pose="salute", mood="sad", flip=True, seed=2)
        ctx.restore()
        snow(ctx, tq, n=26, wind=20)
        if u < 0:
            pc.label(ctx, 540, 330, ["JASWANT", "SINGH", "RAWAT"], t - 0.1, red=("JASWANT",), size=88, seed=8)
        else:
            pc.label(ctx, 540, 330, ["MAHAVIR", "CHAKRA"], u, red=("MAHAVIR",), size=108, seed=9)


class Katha(Shot):
    """An old man tells it by the fire, the tale plays in the smoke above; SABOOT: the stamp NO FIRM PROOF."""
    CUES = {"s": ("SABOOT", 0.68)}
    EV = (("0", 0.0, "whoosh"), ("s", 0.1, "boom"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["s"] - 0.1
        sx, sy = pc.shake(tq, b["s"] + 0.1, amp=12)
        ctx.save()
        ctx.translate(sx, sy)
        pc.cam(ctx, 540, 1200, lerp(1.0, 1.05, clamp(tq / d)), k=0.1)
        hearth(ctx, tq)
        q = ease((tq - 0.25) / 0.6)
        if q > 0:                                                              # the tale, cut from pale paper
            ctx.save()
            ctx.translate(540, 1120)
            ctx.scale(q, q)
            ctx.translate(-540, -1120)
            pts = [(540 + (430 + 22 * math.sin(k * 2.1)) * math.cos(k * math.tau / 26), 800 + (300 + 20 * math.cos(k * 1.7)) * math.sin(k * math.tau / 26)) for k in range(26)]
            paper_poly(ctx, pts, "#E8DCC0", shadow=0.35, down=False)
            for x, y, r in ((560, 1150, 34), (580, 1220, 20)):
                pc.disc(ctx, x, y, r, "#E8DCC0", lift=4)
            foe(ctx, 540, 1060, 0.46, tq, seed=1, who="jg_jaswant", walk=False, col="#4A3A54", rim="#FFFFFF")
            for k in range(4):
                x = (210, 300, 780, 870)[k]
                foe(ctx, x, 1010 + 14 * (k % 2), 0.28, tq, seed=k, who="jg_foe", flip=x > 540, col="#A8988A", rim="#F6ECD8")
            text(ctx, "72 GHANTE?", 540, 590, 84, hexc("#7A2A1E"), font=CAPTION_FONT, bold=False)
            ctx.restore()
        man(ctx, "jg_baba", 250, 1850, 0.78, tq, pose="point", mood="speak", seed=4, talk=True)
        man(ctx, "jg_child", 830, 1850, 0.60, tq, pose="stand", mood="awe", flip=True, seed=5)
        fire(ctx, 560, 1790, 0.95, tq)
        ctx.restore()
        pc.bits(ctx, tq, n=20, seed=8, cols=("#FFB44A", "#FF7A2A"), fall=-160, drift=30, size=(4, 9), y0=1000, y1=1800)
        if u < 0:
            pc.label(ctx, 540, 330, ["LOKKATHA"], t - 0.1, red=("LOKKATHA",), size=108, seed=10)
        else:
            pc.label(ctx, 540, 330, ["PAKKA", "SABOOT", "NAHI"], u + 0.1, red=("NAHI",), size=98, seed=11)
            k = 1 + 0.8 * (1 - ease(u / 0.18))
            ctx.save()
            ctx.translate(560, 850)
            ctx.rotate(-0.18)
            ctx.scale(k, k)
            rrect(ctx, -330, -80, 660, 160, 16)
            stroke(ctx, hexc("#C8201A"), 12)
            text(ctx, "SABOOT NAHI", 0, 2, 104, hexc("#C8201A"), font=CAPTION_FONT, bold=False)
            ctx.restore()


class Sach(Shot):
    """Sunrise at the falls: the silent gun under snow and moss; SACH: the three together, larger than the tale."""
    CUES = {"s": ("SACH", 0.55)}
    EV = (("0", 0.0, "whoosh"), ("s", 0.0, "thud"))

    def paint(self, ctx, t, tq, d, b):
        u = tq - b["s"]
        ctx.save()
        pc.cam(ctx, 540, 1250, lerp(1.0, 1.07, clamp(tq / d)), k=0.2)
        falls(ctx, tq)
        if u < 0:
            pc.cutout(ctx, lambda: maxim(ctx, 610, 1810, 1.35, 0.0), edge=6)
            for k in range(3):                                                 # last curl of smoke from the muzzle
                q = (tq * 0.5 + k / 3) % 1
                fg.soft(ctx, 110 + 40 * math.sin(q * 6), 1560 - 260 * q, 40 + 70 * q, 40 + 60 * q, hexc("#E8E8EC"), 0.6 * (1 - q))
            bx, by = 535, 1352                                                 # a bird has settled on the gun shield

            def bird():
                form(ctx, [(bx - 46, by - 10), (bx - 10, by - 46), (bx + 34, by - 44), (bx + 44, by - 14), (bx + 10, by + 8)], hexc("#F2A03A"), hexc("#8A3E12"), (bx, by - 46), (bx, by + 8), k=0.18, w=1.4)
                circle(ctx, bx + 36, by - 50 + 4 * math.sin(tq * 5), 20, hexc("#3A5A9A"))
                circle(ctx, bx + 42, by - 54 + 4 * math.sin(tq * 5), 4, (1, 1, 1))
                line(ctx, [(bx + 54, by - 50 + 4 * math.sin(tq * 5)), (bx + 70, by - 46 + 4 * math.sin(tq * 5))], hexc("#2A1E14"), 6)
                line(ctx, [(bx - 44, by - 10), (bx - 92, by + 10)], hexc("#3A5A9A"), 14)
            pc.cutout(ctx, bird, edge=4)
        else:
            hero(ctx, "jg_trilok", 240, 1800, 0.92, tq, pose="attention", mood="calm", seed=2)
            hero(ctx, "jg_gopal", 840, 1800, 0.92, tq, pose="attention", mood="calm", seed=3)
            hero(ctx, "jg_jaswant", 540, 1880, 1.10, tq, pose="guard", mood="smile", seed=1)
            pc.tear_in(ctx, u, col="#4E7E4A")
        ctx.restore()
        if u < 0:
            pc.label(ctx, 540, 330, ["MACHINE", "GUN", "CHUP"], t - 0.1, red=("CHUP",), size=100, seed=12)
        else:
            pc.label(ctx, 540, 330, ["SACH", "CHHOTA", "NAHI", "THA"], u, red=("SACH",), size=88, seed=13)


class End(Shot):
    """Back at the post: a visiting child and an old villager, the sentry at the salute; the poll."""
    EV = (("0", 0.1, "whoosh"), ("0", 0.9, "tick"))

    def paint(self, ctx, t, tq, d, b):
        ctx.save()
        pc.cam(ctx, 540, 1350, lerp(1.0, 1.05, clamp(tq / d)), k=0.0)
        pass_post(ctx, tq)
        man(ctx, "guard", 190, 1850, 0.80, tq, pose="salute", mood="firm", seed=2)
        man(ctx, "jg_child", 600, 1880, 0.62, tq, pose="salute", mood="smile", flip=True, seed=5)
        man(ctx, "jg_baba", 900, 1850, 0.78, tq, pose="stand", mood="smile", seed=4)
        ctx.restore()
        snow(ctx, tq, n=30)
        ending(__name__, ctx, t, ("JASWANTGARH KA", "NAAM SUNA THA?"), at=0.15, options=("HAAN", "PEHLI BAAR"))


SCENES = [Chauki(), Aag(), Teen(), Cheen(), Mvc(), Katha(), Sach(), End()]
SCENE_CLASSES = {s["key"]: type(o) for s, o in zip(SPEC, SCENES)}

UPLOAD = {
    "titles": [
        "Jaswantgarh: Ek Sipahi Ke Naam Par Chauki Kyun Hai? #shorts",
        "Jaswant Singh Rawat 1962: Kya 72 Ghante Wali Kahaani Sach Hai? #shorts",
        "3 Jawan Aur Ek Cheeni Machine Gun | Nuranang 1962 #shorts",
    ],
    "thumb_text": "72 GHANTE: SACH YA KAHAANI?",
    "queries": ["jaswant singh rawat", "jaswantgarh", "jaswant singh rawat 72 ghante sach"],
    "description": (
        "Jaswantgarh: Arunachal ki woh chauki jiska naam Rifleman Jaswant Singh Rawat ke naam par hai.\n"
        "17 November 1962 ko Nuranang mein Cheeni machine gun hamare morche par aag barsa rahi thi. 4 Garhwal Rifles ke teen jawan, "
        "Jaswant Singh Rawat, Trilok Singh Negi aur Gopal Singh Gusain, aage badhe aur gun chheen li. Jaswant Singh ko Maha Vir "
        "Chakra mila. 72 ghante akele ladne wali baat lokkatha hai, uska pakka record nahi milta.\n\n"
        "Sources: Jaswant Singh Rawat (Wikipedia), Arunachal Times (22 December 2019).\n\n"
        "Kya aapne pehle Jaswantgarh ka naam suna tha? Comment mein bataiye."
    ),
    "tags": ["jaswant singh rawat", "jaswantgarh", "nuranang 1962", "4 garhwal rifles", "maha vir chakra", "1962 war", "arunachal pradesh",
             "trilok singh negi", "gopal singh gusain", "जसवंत सिंह रावत", "reality shift"],
    "hashtags": ["#Shorts", "#Jaswantgarh", "#GarhwalRifles"],
    "pinned_comment": "72 ghante ki kahaani ka pakka saboot nahi hai, par machine gun chheenna pakka hai. Jaswantgarh ka naam pehle suna tha?",
}


def thumbnail(ctx):
    ctx.save()
    pc.cam(ctx, 540, 1200, 1.0, k=0.0)
    slope(ctx, 0.5, dawn=0.6)
    for k, x in enumerate((90, 240, 860, 1000)):
        foe(ctx, x, 1400, 0.46, 0.3 * k, seed=k, who="jg_foe", flip=x > 540, col="#1A1E30", rim="#FFD8C0")
    hero(ctx, "jg_jaswant", 540, 2150, 1.6, 0.5, mood="firm", seed=1)
    ctx.restore()
    snow(ctx, 0.5)
    headline(ctx, (("72 GHANTE AKELA?", 200, 160, "#FFFFFF"), ("SACH KYA HAI?", 385, 170, "#FFD23A")))
    pc.grain(ctx)


def main() -> None:
    run("jaswantgarh_1962")


if __name__ == "__main__":
    main()
